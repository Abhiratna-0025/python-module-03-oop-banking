# Module 03: Object-Oriented Python — Banking System

## Overview
This repository contains Object-Oriented Programming (OOP) practice modules, architectural documentation, and a complete **Python Banking System** built for **Module 03 (Object-Oriented Python)**.

## Project Structure

```text
python-module-03-oop-banking/
├── banking_system/
│   ├── __init__.py
│   ├── accounts.py        # BankAccount (ABC), SavingsAccount, CurrentAccount
│   ├── bank.py            # Bank service & JSON persistence
│   ├── exceptions.py      # Custom domain exceptions
│   └── transaction.py     # Transaction ledger model
├── docs/
│   └── ARCHITECTURE.md    # Mermaid + ASCII class diagrams & OOP design notes
├── practice/
│   ├── 01_classes_objects_methods.py
│   └── 02_four_pillars_of_oop.py
├── main.py                # Interactive CLI Banking System
├── .gitignore
├── requirements.txt
└── README.md
```

## Architecture Class Diagram

```mermaid
classDiagram
    class Bank {
        +str name
        -dict~str, BankAccount~ _accounts
        +create_account(holder_name, account_type, initial_deposit) BankAccount
        +deposit(account_number, amount) Transaction
        +withdraw(account_number, amount) Transaction
        +transfer(from_acc_no, to_acc_no, amount) tuple
    }

    class BankAccount {
        <<abstract>>
        -str __account_number
        -str __holder_name
        -float __balance
        -list~Transaction~ __transactions
        +deposit(amount) Transaction
        +withdraw(amount)* Transaction
    }

    class SavingsAccount {
        +float MIN_BALANCE = 1000.0
        +withdraw(amount) Transaction
        +apply_annual_interest() Transaction
    }

    class CurrentAccount {
        +float OVERDRAFT_LIMIT = 10000.0
        +withdraw(amount) Transaction
    }

    class Transaction {
        +str transaction_id
        +str tx_type
        +float amount
        +float balance_after
        +str timestamp
    }

    Bank "1" *-- "0..*" BankAccount
    BankAccount <|-- SavingsAccount
    BankAccount <|-- CurrentAccount
    BankAccount "1" *-- "0..*" Transaction
```

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) for full class specifications, exception hierarchy diagrams, and OOP design notes.

## Quick Start

```powershell
# 1. Create and activate virtual environment
python -m venv .venv
.venv\Scripts\Activate.ps1

# 2. Run OOP practice scripts
python practice/01_classes_objects_methods.py
python practice/02_four_pillars_of_oop.py

# 3. Launch the CLI Banking System
python main.py
```
