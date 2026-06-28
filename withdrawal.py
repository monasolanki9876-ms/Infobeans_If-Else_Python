balance=int(input("Enter account balance:"))
if balance<1000:
    print("Withdrawal not allowed")
elif balance<5000:
    print("Maximum withdrawal Limit:1000") 
else:
    print("Maximum withdrawal Limit:5000")       