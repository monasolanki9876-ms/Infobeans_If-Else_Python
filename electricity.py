units=int(input("Enter no. of Units:"))
if units>=100:
    if units>=300:
        print("High Usage")
    else:    
        if units>=200:
            print("Moderate Usage")
        else:
            print("Normal Usage")
else:
    print("Low Usage")             
