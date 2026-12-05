"""Account hierarchy demonstrating Abstraction, Encapsulation, Inheritance, and Polymorphism."""

from abc import ABC, abstractmethod
from .exceptions import InsufficientFundsError, InvalidAmountError
from .transaction import Transaction


class BankAccount(ABC):
    """Abstract base class for all bank account types."""

    def __init__(self, account_number: str, holder_name: str, initial_balance: float = 0.0):
        if initial_balance < 0:
            raise InvalidAmountError("Initial balance cannot be negative.")
        self.__account_number = account_number
        self.__holder_name = holder_name
        self.__balance = round(float(initial_balance), 2)
        self.__transactions: list[Transaction] = []

        if self.__balance > 0:
            self._record_transaction("OPENING", self.__balance, "Initial account deposit")

    # --- Encapsulated Read-Only Properties ---
    @property
    def account_number(self) -> str:
        return self.__account_number

    @property
    def holder_name(self) -> str:
        return self.__holder_name

    @property
    def balance(self) -> float:
        return self.__balance

    @property
    def transactions(self) -> list[Transaction]:
        # Return a shallow copy to preserve encapsulation
        return list(self.__transactions)

    @property
    @abstractmethod
    def account_type(self) -> str:
        """Return account category label."""

    # --- Protected State Helpers ---
    def _set_balance(self, new_balance: float) -> None:
        self.__balance = round(float(new_balance), 2)

    def _record_transaction(self, tx_type: str, amount: float, note: str = "") -> Transaction:
        tx = Transaction(tx_type=tx_type, amount=amount, balance_after=self.__balance, note=note)
        self.__transactions.append(tx)
        return tx

    def _load_transactions(self, tx_list: list[Transaction]) -> None:
        self.__transactions = tx_list

    # --- Core Account Operations ---
    def deposit(self, amount: float, note: str = "Cash deposit") -> Transaction:
        if amount <= 0:
            raise InvalidAmountError("Deposit amount must be greater than zero.")
        self._set_balance(self.__balance + amount)
        return self._record_transaction("DEPOSIT", amount, note)

    @abstractmethod
    def withdraw(self, amount: float, note: str = "Cash withdrawal") -> Transaction:
        """Withdraw funds according to account-specific rules."""

    def to_dict(self) -> dict:
        return {
            "account_type": self.account_type,
            "account_number": self.__account_number,
            "holder_name": self.__holder_name,
            "balance": self.__balance,
            "transactions": [tx.to_dict() for tx in self.__transactions],
        }

    def __str__(self) -> str:
        return (
            f"[{self.account_type}] {self.account_number} | "
            f"Holder: {self.holder_name} | Balance: {self.balance:.2f}"
        )


class SavingsAccount(BankAccount):
    """Savings account enforcing minimum balance and supporting interest accrual."""

    MIN_BALANCE = 1000.0
    INTEREST_RATE = 0.04  # 4% annual

    @property
    def account_type(self) -> str:
        return "SAVINGS"

    def withdraw(self, amount: float, note: str = "Cash withdrawal") -> Transaction:
        if amount <= 0:
            raise InvalidAmountError("Withdrawal amount must be greater than zero.")
        if self.balance - amount < self.MIN_BALANCE:
            raise InsufficientFundsError(
                f"Cannot withdraw {amount:.2f}. SavingsAccount requires a minimum balance of {self.MIN_BALANCE:.2f}."
            )
        self._set_balance(self.balance - amount)
        return self._record_transaction("WITHDRAW", amount, note)

    def apply_annual_interest(self) -> Transaction:
        interest = round(self.balance * self.INTEREST_RATE, 2)
        if interest <= 0:
            raise InvalidAmountError("Balance must be positive to earn interest.")
        self._set_balance(self.balance + interest)
        return self._record_transaction("INTEREST", interest, f"Annual interest @ {self.INTEREST_RATE * 100:.1f}%")


class CurrentAccount(BankAccount):
    """Current account allowing overdraft up to a fixed limit."""

    OVERDRAFT_LIMIT = 10000.0

    @property
    def account_type(self) -> str:
        return "CURRENT"

    def withdraw(self, amount: float, note: str = "Cash withdrawal") -> Transaction:
        if amount <= 0:
            raise InvalidAmountError("Withdrawal amount must be greater than zero.")
        available_limit = self.balance + self.OVERDRAFT_LIMIT
        if amount > available_limit:
            raise InsufficientFundsError(
                f"Cannot withdraw {amount:.2f}. Available funds including overdraft: {available_limit:.2f}."
            )
        self._set_balance(self.balance - amount)
        return self._record_transaction("WITHDRAW", amount, note)
