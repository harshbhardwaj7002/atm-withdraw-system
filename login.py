from main import account

def login():
    acc_no = int(input("Enter Account Number: "))
    pin = int(input("Enter PIN: "))

    if acc_no in account and account[acc_no]["pin"] == pin:
        print(f"Welcome {account[acc_no]['name']}!")
        return acc_no
    else:
        print("Invalid details!")
        return None