from main import account

def check_balance(acc_no):
    print(f"Balance: ₹{account[acc_no]['balance']}")