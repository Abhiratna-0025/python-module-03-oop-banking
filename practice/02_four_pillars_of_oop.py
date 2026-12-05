"""
Module 03 - Practice 02: Encapsulation, Inheritance, Polymorphism, and Abstraction
"""

from abc import ABC, abstractmethod


# 1. ABSTRACTION: Abstract base class defining a strict contract
class AccountBase(ABC):
    def __init__(self, holder: str, initial_balance: float):
        self.holder = holder
        # 2. ENCAPSULATION: Private attribute protected via @property
        self.__balance = 0.0
        self.balance = initial_balance

    @property
    def balance(self) -> float:
        return self.__balance

    @balance.setter
    def balance(self, value: float) -> None:
        if value < 0:
            raise ValueError("Balance cannot be negative.")
        self.__balance = round(value, 2)

    @abstractmethod
    def withdraw(self, amount: float) -> None:
        """Each subclass implements its own withdrawal rules."""


# 3. INHERITANCE: Subclasses inherit from AccountBase
class StandardSavings(AccountBase):
    MIN_BALANCE = 500.0

    # 4. POLYMORPHISM: Overridden withdraw() behavior
    def withdraw(self, amount: float) -> None:
        if self.balance - amount < self.MIN_BALANCE:
            raise ValueError(f"Savings requires minimum balance of {self.MIN_BALANCE:.2f}")
        self.balance -= amount


class BusinessCurrent(AccountBase):
    OVERDRAFT_LIMIT = 5000.0

    # 4. POLYMORPHISM: Different withdrawal rule using the same method signature
    def withdraw(self, amount: float) -> None:
        if amount > self.balance + self.OVERDRAFT_LIMIT:
            raise ValueError("Exceeds overdraft limit.")
        self._AccountBase__balance = round(self.balance - amount, 2)


if __name__ == "__main__":
    accounts: list[AccountBase] = [
        StandardSavings("Abhiratna", 3000.0),
        BusinessCurrent("Rohan", 2000.0),
    ]

    for acc in accounts:
        acc.withdraw(2200.0)
        print(f"{acc.__class__.__name__} ({acc.holder}) -> Balance: {acc.balance:.2f}")
