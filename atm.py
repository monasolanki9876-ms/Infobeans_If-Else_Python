balance=int(input("Enter Account Balance:"))
amount=int(input("Enter Withdrawal Amount:"))
pin=int(input("Enter PIN(correct/incorrect):")).lower()
if balance>=amount:
    if amount<=10000:
        if pin=="correct":
            print("Transaction Successfull")
        else:
            print("Invalid PIN")
    else:
        print("Limit Exedeeds")     
else:
    print("Insufficient Balance")               