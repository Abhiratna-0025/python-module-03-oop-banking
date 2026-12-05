"""Custom domain exceptions for the Banking System."""


class BankingError(Exception):
    """Base exception for all banking domain errors."""


class InvalidAmountError(BankingError):
    """Raised when a deposit or withdrawal amount is non-positive or invalid."""


class InsufficientFundsError(BankingError):
    """Raised when an account lacks funds or breaches minimum balance/overdraft limits."""


class AccountNotFoundError(BankingError):
    """Raised when an account number does not exist in the bank registry."""
