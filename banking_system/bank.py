"""Bank service orchestrating account creation, operations, and JSON persistence."""

import json
from pathlib import Path
from .accounts import BankAccount, CurrentAccount, SavingsAccount
from .exceptions import AccountNotFoundError, BankingError, InvalidAmountError
from .transaction import Transaction


class Bank:
    def __init__(self, name: str, storage_path: Path | None = None):
        self.name = name
        self.storage_path = storage_path
        self._accounts: dict[str, BankAccount] = {}
        if self.storage_path and self.storage_path.exists():
            self.load_from_disk()

    def _generate_account_number(self) -> str:
        next_id = 1001 + len(self._accounts)
        while f"ACC{next_id}" in self._accounts:
            next_id += 1
        return f"ACC{next_id}"

    def create_account(self, holder_name: str, account_type: str, initial_deposit: float) -> BankAccount:
        clean_name = holder_name.strip()
        if not clean_name:
            raise BankingError("Account holder name cannot be empty.")

        acc_type = account_type.strip().upper()
        if acc_type == "SAVINGS" and initial_deposit < SavingsAccount.MIN_BALANCE:
            raise InvalidAmountError(
                f"Savings account requires at least {SavingsAccount.MIN_BALANCE:.2f} initial deposit."
            )

        acc_no = self._generate_account_number()
        if acc_type == "SAVINGS":
            account: BankAccount = SavingsAccount(acc_no, clean_name, initial_deposit)
        elif acc_type == "CURRENT":
            account = CurrentAccount(acc_no, clean_name, initial_deposit)
        else:
            raise BankingError("Invalid account type. Choose 'SAVINGS' or 'CURRENT'.")

        self._accounts[acc_no] = account
        self.save_to_disk()
        return account

    def get_account(self, account_number: str) -> BankAccount:
        acc_no = account_number.strip().upper()
        if acc_no not in self._accounts:
            raise AccountNotFoundError(f"Account '{acc_no}' was not found.")
        return self._accounts[acc_no]

    def deposit(self, account_number: str, amount: float, note: str = "Cash deposit") -> Transaction:
        account = self.get_account(account_number)
        tx = account.deposit(amount, note=note)
        self.save_to_disk()
        return tx

    def withdraw(self, account_number: str, amount: float, note: str = "Cash withdrawal") -> Transaction:
        account = self.get_account(account_number)
        tx = account.withdraw(amount, note=note)
        self.save_to_disk()
        return tx

    def transfer(self, from_acc_no: str, to_acc_no: str, amount: float) -> tuple[Transaction, Transaction]:
        if from_acc_no.strip().upper() == to_acc_no.strip().upper():
            raise BankingError("Source and destination accounts must be different.")
        source = self.get_account(from_acc_no)
        target = self.get_account(to_acc_no)
        debit_tx = source.withdraw(amount, note=f"Transfer to {target.account_number}")
        credit_tx = target.deposit(amount, note=f"Transfer from {source.account_number}")
        self.save_to_disk()
        return debit_tx, credit_tx

    def apply_interest_to_savings(self, account_number: str) -> Transaction:
        account = self.get_account(account_number)
        if not isinstance(account, SavingsAccount):
            raise BankingError("Interest accrual applies only to SAVINGS accounts.")
        tx = account.apply_annual_interest()
        self.save_to_disk()
        return tx

    def list_accounts(self) -> list[BankAccount]:
        return list(self._accounts.values())

    def save_to_disk(self) -> None:
        if not self.storage_path:
            return
        payload = {
            "bank_name": self.name,
            "accounts": [acc.to_dict() for acc in self._accounts.values()],
        }
        with open(self.storage_path, "w", encoding="utf-8") as f:
            json.dump(payload, f, indent=4)

    def load_from_disk(self) -> None:
        if not self.storage_path or not self.storage_path.exists():
            return
        with open(self.storage_path, "r", encoding="utf-8") as f:
            payload = json.load(f)

        self._accounts.clear()
        for item in payload.get("accounts", []):
            acc_type = item["account_type"].upper()
            if acc_type == "SAVINGS":
                acc: BankAccount = SavingsAccount(item["account_number"], item["holder_name"], 0.0)
            else:
                acc = CurrentAccount(item["account_number"], item["holder_name"], 0.0)
            acc._set_balance(item["balance"])
            txs = [Transaction.from_dict(t) for t in item.get("transactions", [])]
            acc._load_transactions(txs)
            self._accounts[acc.account_number] = acc
