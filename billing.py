units=int(input("Enter Units consumed:"))
if units<100:
    print("Total Electricity Bill:",units*5) 
elif 100<units<=200:
    print("Total Electricity Bill:",(units*5+((units-100)*7) ))
else:
    print("Total Electricity Bill:",(((units*5)+(units*7))+(units-200)*10))