from main import account

def deposit(acc_no):
    amount = int(input("Enter amount to deposit: "))
    account[acc_no]["balance"] += amount
    print("Amount deposited successfully!")