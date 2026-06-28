amount=int(input("Enter purchase amount:"))
if amount>5000:
    print("Final Amount:",amount*(20/100))
elif amount>2000:
    print("Final Amount:",amount*(10/100))
else:
    print("Final Amount:",amount*(5/100))    