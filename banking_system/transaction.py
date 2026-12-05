"""Transaction entity representing an immutable ledger entry."""

from datetime import datetime
import uuid


class Transaction:
    def __init__(
        self,
        tx_type: str,
        amount: float,
        balance_after: float,
        note: str = "",
        transaction_id: str | None = None,
        timestamp: str | None = None,
    ):
        self.transaction_id = transaction_id or f"TXN-{uuid.uuid4().hex[:8].upper()}"
        self.tx_type = tx_type.upper()
        self.amount = round(float(amount), 2)
        self.balance_after = round(float(balance_after), 2)
        self.note = note
        self.timestamp = timestamp or datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def to_dict(self) -> dict:
        return {
            "transaction_id": self.transaction_id,
            "tx_type": self.tx_type,
            "amount": self.amount,
            "balance_after": self.balance_after,
            "note": self.note,
            "timestamp": self.timestamp,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Transaction":
        return cls(
            tx_type=data["tx_type"],
            amount=data["amount"],
            balance_after=data["balance_after"],
            note=data.get("note", ""),
            transaction_id=data["transaction_id"],
            timestamp=data["timestamp"],
        )

    def __str__(self) -> str:
        note_str = f" | {self.note}" if self.note else ""
        return (
            f"{self.timestamp} | {self.transaction_id} | {self.tx_type:<12} | "
            f"Amount: {self.amount:>9.2f} | Balance: {self.balance_after:>10.2f}{note_str}"
        )
