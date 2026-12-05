"""Interactive CLI Entry Point for the Object-Oriented Python Banking System."""

from pathlib import Path
from banking_system import Bank, BankingError


def print_banner(bank_name: str) -> None:
    print("=" * 64)
    print(f"   {bank_name.upper()} — OOP BANKING SYSTEM")
    print("=" * 64)


def run_cli() -> None:
    storage_file = Path(__file__).resolve().parent / "bank_data.json"
    bank = Bank("Codomax National Bank", storage_path=storage_file)
    print_banner(bank.name)

    menu = """
1. Create New Account (Savings / Current)
2. Deposit Funds
3. Withdraw Funds
4. Transfer Funds
5. View Account Details
6. View Transaction History
7. Apply Annual Interest (Savings)
8. List All Bank Accounts
9. Exit
"""

    while True:
        print(menu)
        choice = input("Choose an option (1-9): ").strip()

        try:
            if choice == "1":
                name = input("Enter Account Holder Name: ")
                acc_type = input("Account Type (SAVINGS / CURRENT): ")
                initial = float(input("Enter Initial Deposit Amount: "))
                acc = bank.create_account(name, acc_type, initial)
                print(f"Account Created -> {acc}")

            elif choice == "2":
                acc_no = input("Enter Account Number (e.g., ACC1001): ")
                amount = float(input("Enter Deposit Amount: "))
                tx = bank.deposit(acc_no, amount)
                print(f"Deposit Successful -> {tx}")

            elif choice == "3":
                acc_no = input("Enter Account Number: ")
                amount = float(input("Enter Withdrawal Amount: "))
                tx = bank.withdraw(acc_no, amount)
                print(f"Withdrawal Successful -> {tx}")

            elif choice == "4":
                src = input("From Account Number: ")
                dst = input("To Account Number: ")
                amount = float(input("Enter Transfer Amount: "))
                debit_tx, _ = bank.transfer(src, dst, amount)
                print(f"Transfer Completed -> {debit_tx}")

            elif choice == "5":
                acc_no = input("Enter Account Number: ")
                acc = bank.get_account(acc_no)
                print("\n" + str(acc))

            elif choice == "6":
                acc_no = input("Enter Account Number: ")
                acc = bank.get_account(acc_no)
                history = acc.transactions
                if not history:
                    print("No transactions recorded for this account.")
                else:
                    print(f"\n--- Transaction History for {acc.account_number} ({acc.holder_name}) ---")
                    for tx in history:
                        print(tx)

            elif choice == "7":
                acc_no = input("Enter Savings Account Number: ")
                tx = bank.apply_interest_to_savings(acc_no)
                print(f"Interest Applied -> {tx}")

            elif choice == "8":
                accounts = bank.list_accounts()
                if not accounts:
                    print("No accounts registered yet.")
                else:
                    print("\n--- Registered Bank Accounts ---")
                    for acc in accounts:
                        print(acc)

            elif choice == "9":
                print("Thank you for using Codomax National Bank. Goodbye!")
                break

            else:
                print("Invalid choice. Please select a number between 1 and 9.")

        except ValueError:
            print("Input Error: Please enter a valid numeric amount.")
        except BankingError as err:
            print(f"Banking Error: {err}")


if __name__ == "__main__":
    run_cli()
