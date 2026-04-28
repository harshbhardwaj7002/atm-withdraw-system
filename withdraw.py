from main import account

def withdraw(acc_no):
    amount = int(input("Enter amount to withdraw: "))

    if amount <= account[acc_no]["balance"]:
        account[acc_no]["balance"] -= amount
        print("Withdraw successful ")
    else:
        print("Insufficient balance!")