# Name: Rohit Pal
# Roll No: RU-25-11204
# Unit: 3
# Question: 3.1

"""Multi-Account Banking Application"""
from datetime import datetime


class BankAccount:
    total_accounts = 0
    interest_rate = 3.5          # percent

    def __init__(self, account_number, holder, initial_balance=0.0):
        if not BankAccount.validate_account_number(account_number):
            raise ValueError("Account number must be 8 digits.")
        if initial_balance < 0:
            raise ValueError("Initial balance cannot be negative.")
        self._account_number = account_number      # protected
        self.holder = holder
        self.__balance = float(initial_balance)    # private
        self.history = []
        BankAccount.total_accounts += 1
        self._log("OPEN", initial_balance)

    @property
    def balance(self):
        return self.__balance

    @property
    def account_number(self):
        return self._account_number

    def _log(self, kind, amount):
        self.history.append(f"{datetime.now():%Y-%m-%d %H:%M:%S} | {kind:<12}| {amount:>10.2f} | Bal: {self.__balance:.2f}")

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive.")
        self.__balance += amount
        self._log("DEPOSIT", amount)

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive.")
        if amount > self.__balance:                   # overdraft protection
            raise ValueError(f"Insufficient funds (balance {self.__balance:.2f}).")
        self.__balance -= amount
        self._log("WITHDRAW", amount)

    def transfer(self, other, amount):
        self.withdraw(amount)
        other.deposit(amount)
        self.history[-1] = self.history[-1].replace("WITHDRAW", "TRANSFER-OUT")
        other.history[-1] = other.history[-1].replace("DEPOSIT", "TRANSFER-IN")

    def add_interest(self):
        interest = self.__balance * BankAccount.interest_rate / 100
        self.__balance += interest
        self._log("INTEREST", interest)

    @classmethod
    def set_interest_rate(cls, rate):
        if rate < 0:
            raise ValueError("Rate cannot be negative.")
        cls.interest_rate = rate

    @staticmethod
    def validate_account_number(number):
        return isinstance(number, str) and number.isdigit() and len(number) == 8

    def __str__(self):
        return f"[{self._account_number}] {self.holder:<12} Balance: {self.__balance:,.2f}"


accounts = {}


def ask_amount(prompt):
    return float(input(prompt))


def find(prompt="Account number: "):
    acc = accounts.get(input(prompt).strip())
    if acc is None:
        raise KeyError("Account not found.")
    return acc


MENU = """
===== BANK MENU =====
1 Create account   2 Deposit   3 Withdraw   4 Transfer
5 Show account     6 History   7 Add interest   8 Change interest rate
9 Bank summary     0 Exit"""

while True:
    print(MENU)
    ch = input("Choice: ").strip()
    try:
        if ch == "1":
            num = input("New 8-digit account number: ").strip()
            if num in accounts:
                raise ValueError("Account already exists.")
            accounts[num] = BankAccount(num, input("Holder name: "), ask_amount("Opening balance: "))
            print("  Account created.")
        elif ch == "2":
            acc = find(); acc.deposit(ask_amount("Amount: ")); print(" ", acc)
        elif ch == "3":
            acc = find(); acc.withdraw(ask_amount("Amount: ")); print(" ", acc)
        elif ch == "4":
            src = find("From account: "); dst = find("To account: ")
            src.transfer(dst, ask_amount("Amount: ")); print(" ", src); print(" ", dst)
        elif ch == "5":
            print(" ", find())
        elif ch == "6":
            print(*find().history, sep="\n")
        elif ch == "7":
            acc = find(); acc.add_interest(); print(" ", acc)
        elif ch == "8":
            BankAccount.set_interest_rate(ask_amount("New rate %: ")); print("  Rate:", BankAccount.interest_rate)
        elif ch == "9":
            print(f"  Accounts: {BankAccount.total_accounts} | Interest rate: {BankAccount.interest_rate}%")
            for a in accounts.values():
                print(" ", a)
        elif ch == "0":
            break
        else:
            print("  Invalid choice.")
    except (ValueError, KeyError) as e:
        print("  Error:", e.args[0] if e.args else e)
