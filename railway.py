distance=int(input("Enter distance:"))
clas=input("Enter class:").lower()
if distance<=100:
    if clas=="sleeper":
        print("Total Fare:100")
    else:
        print("Total Fare:200")
elif distance<=500:
    if clas=="sleeper":
        print("Total Fare:300")           
    else:
        print("Total Fare:600")
else:
    if clas=="sleeper":
        print("Total Fare:500")
    else:
        print("Total Fare:1000")    