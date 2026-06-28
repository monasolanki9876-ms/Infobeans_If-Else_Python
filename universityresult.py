marks=int(input("Enter marks:"))
backlogs=int(input("Enter no. Of Backlogs:"))
project=int(input("Enter Projects"))
if marks>=75:
    if backlogs==0:
        if project>=80:
            print("First Class with Distinction")
        else:
            print("First Class")    
    else:
        print("First Class")
elif 60<marks<74:
    if backlogs<=2:
        print("Second Class")
    else:
        print("Pass Class")
elif 50<marks<59:
    print("Pass") 
else:
    print("Fail")                               