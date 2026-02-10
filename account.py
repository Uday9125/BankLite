class Account:
    def __init__(self, account_no, name, balance=0):
        self.account_no = account_no
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            return False
        self.balance -= amount
        return True

    def to_dict(self):
        return {
            "account_no": self.account_no,
            "name": self.name,
            "balance": self.balance
        }