age=int(input("Enter age:"))
weight=int(input("Enter Weight:"))
goal=input("Enter Goal(weightloss/musclegain):").lower()
if age>=18:
    if weight>=80:
        if goal=="weightloss":
            print("Cardio Plan")
        else:
            print("Strength Plan")
    else:
        print("General Fitness Plan")
else:
    print("Not Allowed")                    
