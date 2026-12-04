class BalanceExeption(Exception):
    pass


from typing import Any


class BankAccount:
    def __init__(self, initialAmount: int, accountName: str):
        self.balance: Any = initialAmount
        self.name: str = accountName

    def get_balance(self):
        print(f"Acount: {self.name}, Balance = ${self.balance:.2f}")

    def deposit(self, amount: int):
        try:
            if amount < 50:
                raise BalanceExeption("Minimum deposite is $50")
            self.balance += amount
            self.get_balance()
        except BalanceExeption as error:
            print(error)

    def withdraw(self, amount: int):
        try:
            if amount > self.balance:
                raise BalanceExeption(
                    f"Sorry Acount {self.name} only has a balance of ${self.balance}"
                )
            self.balance -= amount
            self.get_balance()
        except BalanceExeption as error:
            print(error)

    def transfer(self, amount: int, account: "BankAccount"):
        try:
            print("starting transfer.... 🚀")
            if amount > self.balance:
                raise BalanceExeption(
                    f"Sorry Acount {self.name} only has a balance of ${self.balance}"
                )
            self.get_balance()
            self.withdraw(amount)
            account.deposit(amount)
            print("Transfer completed! ✅️")
        except BalanceExeption as error:
            print("Transfer intrrupted ❌️", error)


class InterestRewordsAccount(BankAccount):
    # overwrite of deposit function
    def deposit(self, amount: int):
        try:
            if amount < 50:
                raise BalanceExeption("Sorry, Minimum deposite is $50")
            self.balance += amount * 1.05
        except BalanceExeption as error:
            print("deposite operation intrrupted ❌️", error)


class SavingAccount(InterestRewordsAccount):
    def __init__(self, initialAmount: int, accountName: str):
        super().__init__(initialAmount, accountName)
        self.fee = 5

    def withdraw(self, amount: int):
        try:
            if amount > (self.balance + self.fee):
                raise BalanceExeption(
                    f"Sorry Acount {self.name} only has a balance of ${self.balance}"
                )
            self.balance -= amount + self.fee
        except BalanceExeption as error:
            print("Withdraw intrrupted ❌️", error)
