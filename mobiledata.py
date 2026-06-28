data=float(input("Enter daily data usage:"))
if data>3:
    print("Recommended Plan:Premium Plan")
elif data>1:
    print("Recommended Plan:Standard Plan")  
else:
    print("Recommended Plan:Basic Plan")      