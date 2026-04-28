# main.py

from add_account import add_account
from login import login
from deposit import deposit
from withdraw import withdraw
from check_balance import check_balance

def menu():
    while True:
        print("\n===== ATM SYSTEM =====")
        print("1. Add Account")
        print("2. Login")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_account()

        elif choice == "2":
            user = login()

            if user:
                while True:
                    print("\n--- ATM MENU ---")
                    print("1. Check Balance")
                    print("2. Deposit")
                    print("3. Withdraw")
                    print("4. Logout")

                    ch = input("Enter choice: ")

                    if ch == "1":
                        check_balance(user)
                    elif ch == "2":
                        deposit(user)
                    elif ch == "3":
                        withdraw(user)
                    elif ch == "4":
                        break
                    else:
                        print("Invalid choice!")

        elif choice == "3":
            print("Thank you!")
            break

        else:
            print("Invalid choice!")

menu()