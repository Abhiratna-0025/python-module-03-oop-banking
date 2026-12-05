"""
Module 03 - Practice 01: Classes, Objects, Constructors, and Methods
"""


class BankCustomer:
    # Class attribute shared across all instances
    bank_name = "Codomax National Bank"
    total_customers = 0

    def __init__(self, customer_id: str, full_name: str, email: str):
        # Instance attributes initialized in constructor
        self.customer_id = customer_id
        self.full_name = full_name
        self.email = email
        BankCustomer.total_customers += 1

    # Instance method
    def get_profile(self) -> str:
        return f"[{self.customer_id}] {self.full_name} ({self.email}) - {self.bank_name}"

    # Class method operating on class state
    @classmethod
    def get_customer_count(cls) -> int:
        return cls.total_customers

    # Static utility method
    @staticmethod
    def is_valid_email(email: str) -> bool:
        return "@" in email and "." in email.split("@")[-1]

    def __str__(self) -> str:
        return self.get_profile()


if __name__ == "__main__":
    c1 = BankCustomer("CUST-01", "Abhiratna", "abhiratna@example.com")
    c2 = BankCustomer("CUST-02", "Sneha Sharma", "sneha@example.com")

    print(c1)
    print(c2)
    print("Valid email check:", BankCustomer.is_valid_email(c1.email))
    print("Total customers registered:", BankCustomer.get_customer_count())
