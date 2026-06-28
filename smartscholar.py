marks=int(input("Enter Marks:"))
income=int(input("Enter Income:"))
category=input("Enter Category:")
if marks>=85:
    if income<=300000:
        if category!="general":
            print("Full Scholarship")
        else:
            print("75 perc. scholarship")
    else:
        print("50 perc.scholarship")            
elif 70<marks<84:
    if income<=200000:
        print("50 perc. scholarship")  
    else:
        print("25 perc. scholarship")
elif marks<70:
    print("No Scholarship")                  