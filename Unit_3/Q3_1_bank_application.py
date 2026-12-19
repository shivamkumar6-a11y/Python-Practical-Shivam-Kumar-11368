# Name: <Shivam Kumar> | Roll No: <11368> | Unit: 3 | Question: 3.1
# Multi-Account Banking Application
from datetime import datetime


class BankAccount:
    total_accounts = 0          # class variables
    interest_rate = 4.0         # percent per annum

    def __init__(self, account_number, holder, opening_balance=0.0):
        self._account_number = account_number      # protected
        self.holder = holder
        self.__balance = opening_balance           # private
        self.history = []
        BankAccount.total_accounts += 1
        self._log("OPEN", opening_balance)

    @property
    def account_number(self):
        return self._account_number

    @property
    def balance(self):
        return self.__balance

    def _log(self, kind, amount):
        self.history.append((datetime.now().strftime("%d-%m-%Y %H:%M:%S"), kind, amount, self.__balance))

    def deposit(self, amount):
        if amount <= 0:
            return "Deposit must be positive."
        self.__balance += amount
        self._log("DEPOSIT", amount)
        return f"Deposited {amount:.2f}. New balance: {self.__balance:.2f}"

    def withdraw(self, amount):
        if amount <= 0:
            return "Withdrawal must be positive."
        if amount > self.__balance:                # overdraft protection
            return f"Insufficient funds. Available: {self.__balance:.2f}"
        self.__balance -= amount
        self._log("WITHDRAW", amount)
        return f"Withdrew {amount:.2f}. New balance: {self.__balance:.2f}"

    def transfer(self, other, amount):
        if other is self:
            return "Cannot transfer to the same account."
        if amount <= 0 or amount > self.__balance:
            return "Transfer failed: invalid amount or insufficient funds."
        self.__balance -= amount
        other._BankAccount__balance += amount      # same-class access to private field
        self._log("TRANSFER_OUT", amount)
        other._log("TRANSFER_IN", amount)
        return f"Transferred {amount:.2f} to {other.account_number}."

    def show_history(self):
        print(f"\nHistory for {self.account_number} ({self.holder})")
        for t, kind, amt, bal in self.history:
            print(f"  {t} | {kind:<13} | {amt:>10.2f} | bal {bal:>10.2f}")

    @classmethod
    def set_interest_rate(cls, rate):
        cls.interest_rate = rate

    @staticmethod
    def is_valid_account_number(number):
        return number.isdigit() and len(number) == 8


accounts = {}


def get_account(prompt="Account number: "):
    acc = accounts.get(input(prompt).strip())
    if acc is None:
        print("  Account not found.")
    return acc


def amount_input():
    try:
        return float(input("Amount: "))
    except ValueError:
        return -1


def main():
    while True:
        print("\n1.Create 2.Deposit 3.Withdraw 4.Transfer 5.Balance/History "
              "6.Set interest rate 7.Bank info 8.Exit")
        ch = input("Choice: ").strip()
        if ch == "1":
            num = input("New 8-digit account number: ").strip()
            if not BankAccount.is_valid_account_number(num):
                print("  Invalid account number (must be 8 digits).")
            elif num in accounts:
                print("  Account already exists.")
            else:
                name = input("Holder name: ")
                accounts[num] = BankAccount(num, name, max(amount_input(), 0))
                print("  Account created.")
        elif ch in ("2", "3"):
            acc = get_account()
            if acc:
                amt = amount_input()
                print(" ", acc.deposit(amt) if ch == "2" else acc.withdraw(amt))
        elif ch == "4":
            src, dst = get_account("From account: "), get_account("To account: ")
            if src and dst:
                print(" ", src.transfer(dst, amount_input()))
        elif ch == "5":
            acc = get_account()
            if acc:
                print(f"  Balance: {acc.balance:.2f}")
                acc.show_history()
        elif ch == "6":
            try:
                BankAccount.set_interest_rate(float(input("New rate %: ")))
            except ValueError:
                print("  Invalid rate.")
        elif ch == "7":
            print(f"  Total accounts: {BankAccount.total_accounts} | Interest rate: {BankAccount.interest_rate}%")
        elif ch == "8":
            break
        else:
            print("  Invalid choice.")


if __name__ == "__main__":
    main()
