# OOP Architecture & Class Design Documentation

## 1. Clean Architecture Overview
The Banking System follows a **layered, single-responsibility OOP design**:
- **Domain Entities (`banking_system/accounts.py`, `banking_system/transaction.py`):** Encapsulate state, balance invariants, and immutable transaction records.
- **Domain Exceptions (`banking_system/exceptions.py`):** Express business-rule violations (`InsufficientFundsError`, `InvalidAmountError`, `AccountNotFoundError`) explicitly without mixing UI formatting into domain classes.
- **Application Service (`banking_system/bank.py`):** Coordinates account lifecycle, inter-account transfers, and JSON storage synchronization.
- **Presentation Layer (`main.py`):** Handles CLI prompts, numeric parsing, and user-facing output.

---

## 2. Class Diagram (Mermaid)

```mermaid
classDiagram
    class Bank {
        +str name
        +Path storage_path
        -dict~str, BankAccount~ _accounts
        +create_account(holder_name, account_type, initial_deposit) BankAccount
        +get_account(account_number) BankAccount
        +deposit(account_number, amount, note) Transaction
        +withdraw(account_number, amount, note) Transaction
        +transfer(from_acc_no, to_acc_no, amount) tuple~Transaction, Transaction~
        +list_accounts() list~BankAccount~
        +save_to_disk() void
        +load_from_disk() void
    }

    class BankAccount {
        <<abstract>>
        -str __account_number
        -str __holder_name
        -float __balance
        -list~Transaction~ __transactions
        +account_number() str
        +holder_name() str
        +balance() float
        +transactions() list~Transaction~
        +account_type()* str
        +deposit(amount, note) Transaction
        +withdraw(amount, note)* Transaction
        +to_dict() dict
    }

    class SavingsAccount {
        +float MIN_BALANCE = 1000.0
        +float INTEREST_RATE = 0.04
        +account_type() str
        +withdraw(amount, note) Transaction
        +apply_annual_interest() Transaction
    }

    class CurrentAccount {
        +float OVERDRAFT_LIMIT = 10000.0
        +account_type() str
        +withdraw(amount, note) Transaction
    }

    class Transaction {
        +str transaction_id
        +str tx_type
        +float amount
        +float balance_after
        +str note
        +str timestamp
        +to_dict() dict
        +from_dict(data)$ Transaction
    }

    class BankingError {
        <<exception>>
    }
    class InvalidAmountError
    class InsufficientFundsError
    class AccountNotFoundError

    Bank "1" *-- "0..*" BankAccount : manages
    BankAccount <|-- SavingsAccount : inherits
    BankAccount <|-- CurrentAccount : inherits
    BankAccount "1" *-- "0..*" Transaction : records
    BankingError <|-- InvalidAmountError
    BankingError <|-- InsufficientFundsError
    BankingError <|-- AccountNotFoundError
    BankAccount ..> BankingError : raises
```

---

## 3. ASCII Class Diagram

```text
+-----------------------------------+
|               Bank                |
+-----------------------------------+
| - _accounts: dict[str, BankAccount|
+-----------------------------------+
| + create_account()                |
| + deposit() / withdraw()          |
| + transfer()                      |
+-----------------+-----------------+
                  | 1..*
                  v
+-----------------------------------+         +-----------------------+
|      <<abstract>> BankAccount     | 1    *  |      Transaction      |
+-----------------------------------+-------->+-----------------------+
| - __account_number: str           |         | + transaction_id: str |
| - __holder_name: str              |         | + tx_type: str        |
| - __balance: float                |         | + amount: float       |
| - __transactions: list            |         | + balance_after: float|
+-----------------------------------+         | + timestamp: str      |
| + deposit(amount)                 |         +-----------------------+
| + withdraw(amount)*  [abstract]   |
+-----------------+-----------------+
                  ^
         +--------+--------+
         |                 |
+--------+--------+ +------+----------+
| SavingsAccount  | | CurrentAccount  |
+-----------------+ +-----------------+
| MIN_BALANCE=1000| | OVERDRAFT=10000 |
| + withdraw()    | | + withdraw()    |
| + apply_interest| +-----------------+
+-----------------+
```

---

## 4. How the Four Pillars of OOP Are Applied
1. **Abstraction:** `BankAccount` inherits from `abc.ABC` and marks `withdraw()` and `account_type` as `@abstractmethod`, preventing direct instantiation of incomplete base accounts.
2. **Encapsulation:** Sensitive fields (`__balance`, `__account_number`, `__transactions`) are private and exposed only through controlled `@property` getters (returning defensive copies of transaction lists) and validated methods (`deposit`, `withdraw`).
3. **Inheritance:** `SavingsAccount` and `CurrentAccount` extend `BankAccount`, reusing shared deposit, property, serialization, and ledger-recording logic without duplication.
4. **Polymorphism:** `Bank.withdraw()` and `Bank.transfer()` operate on the abstract `BankAccount` interface, automatically enforcing minimum-balance rules on `SavingsAccount` and overdraft limits on `CurrentAccount` at runtime.
