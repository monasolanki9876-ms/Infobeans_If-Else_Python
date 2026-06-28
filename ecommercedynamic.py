demand=int(input("Enter Demand:"))
stock=int(input("Enter Stock:"))
usertype=input("Enter Usertype:")
festival=input("Enter Festival:")
if demand>=80:
    if stock<50:
        if usertype=="premium":
            if festival=="yes":
                print(" Discount=20%")
            else:
                print(" Discount=10%")  
        else:
            print("No Discount")
    elif stock>=50:        
         print(" Discount=5%")
elif 40<demand<79:
    if festival=="yes":
         print(" Discount=10%")
    else:
        print("No Discount")
elif demand<40:
    if stock>200:
        print(" Discount=15%")
    else:
        print("No Discount")    
