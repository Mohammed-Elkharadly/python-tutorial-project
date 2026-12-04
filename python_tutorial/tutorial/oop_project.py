from tutorial.oop_project.bank_account import *

Sara = BankAccount(1000, "Sara")
John = BankAccount(1200, "John")

# Sara.deposit(390)
# Sara.withdraw(300)
# Sara.get_balance()

# print("*" * 60)

# John.deposit(630)
# John.withdraw(6000)
# John.get_balance()


# John.transfer(100, Sara)

Jim = InterestRewordsAccount(100, "Jim")

# Jim.get_balance()
# Jim.deposit(1200)
# Jim.get_balance()
# Jim.withdraw(200)
# Jim.get_balance()
# Jim.transfer(300, Sara)
# Jim.get_balance()

Blaz = SavingAccount(300, "Blaze")

Blaz.get_balance()
Blaz.deposit(1200)
Blaz.get_balance()
Blaz.withdraw(200)
Blaz.get_balance()
Blaz.transfer(300, Sara)
Blaz.get_balance()