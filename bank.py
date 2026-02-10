from account import Account
from storage import load_data, save_data

class Bank:
    def __init__(self):
        self.accounts = load_data()

    def generate_account_no(self):
        if not self.accounts:
            return 1001
        return self.accounts[-1]["account_no"] + 1

    def create_account(self, name):
        acc_no = self.generate_account_no()
        account = Account(acc_no, name)
        self.accounts.append(account.to_dict())
        save_data(self.accounts)
        print(f"\n✅ Account created successfully!")
        print(f"👉 Account Number: {acc_no}")

    def find_account(self, acc_no):
        for acc in self.accounts:
            if acc["account_no"] == acc_no:
                return acc
        return None

    def deposit(self, acc_no, amount):
        acc = self.find_account(acc_no)
        if acc:
            acc["balance"] += amount
            save_data(self.accounts)
            print("✅ Amount deposited successfully")
        else:
            print("❌ Account not found")

    def withdraw(self, acc_no, amount):
        acc = self.find_account(acc_no)
        if acc:
            if amount > acc["balance"]:
                print("❌ Insufficient balance")
            else:
                acc["balance"] -= amount
                save_data(self.accounts)
                print("✅ Amount withdrawn successfully")
        else:
            print("❌ Account not found")

    def show_account(self, acc_no):
        acc = self.find_account(acc_no)
        if acc:
            print("\n--- Account Details ---")
            print("Account No:", acc["account_no"])
            print("Name:", acc["name"])
            print("Balance:", acc["balance"])
        else:
            print("❌ Account not found")