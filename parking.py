type=int(input("Enter vehicle type:"))
time=int(input("Enter hours parked:"))
if type=="bike":
    print("Total Parking fee:",time*10)
elif type=="car":
    print("Total Parking fee:",time*20)
elif type=="bus":
    print("Total Parking fee:",time*50)