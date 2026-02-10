from bank import Bank

bank = Bank()

while True:
    print("\n===== BankLite Menu =====")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. View Account")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter name: ")
        bank.create_account(name)

    elif choice == "2":
        acc_no = int(input("Enter account number: "))
        amount = float(input("Enter amount: "))
        bank.deposit(acc_no, amount)

    elif choice == "3":
        acc_no = int(input("Enter account number: "))
        amount = float(input("Enter amount: "))
        bank.withdraw(acc_no, amount)

    elif choice == "4":
        acc_no = int(input("Enter account number: "))
        bank.show_account(acc_no)

    elif choice == "5":
        print("👋 Thank you for using BankLite")
        break

    else:
        print("❌ Invalid choice")