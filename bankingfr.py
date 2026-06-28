amount=int(input("Enter Amount:"))
location=input("Enter Location:")
device=input("Enter Device:")
transaction=int(input("Enter Transaction:"))
if amount>=50000:
    if location=="international":
        if device=="new":
            if transaction>3:
                print("High Risk(Blocked)")
            else:
                print("Medium Risk")    
        else:
            print("Medium Risk")            
    elif location=="domestic":
        if transaction>5:
            print("Medium Risk")    
        else:
            print("Low Risk")  
elif amount<50000:
    if device=="new":
        print("Medium Risk")    
    else:
        print("Low Risk")
        