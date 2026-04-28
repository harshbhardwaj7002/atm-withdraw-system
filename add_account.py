from main import account

def add_account():
    acc_no = int(input("Enter Account Number: "))

    if acc_no in account:
        print("Account already exists!")
        return

    name = input("Enter Name: ")
    pin = int(input("Enter PIN: "))
    balance = int(input("Enter Balance: "))

    account[acc_no] = {
        "name": name,
        "pin": pin,
        "balance": balance
    }

    print("Account added successfully! ")