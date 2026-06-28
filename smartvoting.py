age=int(input("Enter Age:"))
id=input("Do you have ID(yes/no):").lower()
if age>= 18:
    if id=="yes":
        print("Eligible for Vote.")
    else: 
        print("You are not Eligible.")   
else:
    print("You are not eligible.")         