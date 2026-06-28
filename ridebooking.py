demand=int(input("Enter Demand:"))
time=input("Enter Time(peak):")
distance=int(input("Enter distance:"))
if demand>=80:
    if time=="peak":
        if distance>=10:
            print("Fare Multiplier:2X Fare")
        else:    
            print("Fare Multiplier:1.5X Fare")
    elif demand>=90:
        print("Fare Multiplier:1.8X Fare")
    else:
        print("Fare Multiplier:1.3X Fare")
elif demand>=50:
    if time=="peak":
        print("Fare Multiplier:1.2X Fare")
    else:
        print("Normal fare")  
elif demand<50:
    print("Normal fare")             