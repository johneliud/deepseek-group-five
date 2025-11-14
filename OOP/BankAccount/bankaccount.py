class BankAccount:
    def __init__(self,account_holder,initial_balance=0):
        self.account_holder = account_holder
        self.balance = initial_balance

    def deposit(self, amount):
        self.balance+=amount
        print(f"deposited {amount}: , new_balance: {self.balance} ")


    def withdraw(self, amount):
        if amount > self.balance:
           print(f"Error: You cannot withdraw {amount}.Your current balance is {self.balance}")
        self.balance-=amount
        print(f"withdraw_amount {amount}:new balance: {self.balance}")


    def check_balance(self):
        print(f"account_holder {self.account_holder}:current balance: {self.balance}")

account=BankAccount("Grace Kavutu",10000)
print(f"account_balance {account.balance}")
account.deposit(1000)

account.withdraw(50000)

account.check_balance()