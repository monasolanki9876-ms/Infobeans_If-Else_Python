value=int(input("Enter Cart value:"))
type=input("Enter user type(premium/regular)").lower()
if value>=5000:
    if type=="premium":
        value=value*(20/100)
    else:
        value=value*(10/100) 
if value>=2000:
    value=value*(5/100)
print("Final Amount:",value)    

         
