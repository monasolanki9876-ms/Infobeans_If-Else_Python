moisture=int(input("Enter Soil Moisture: "))
temp=int(input("Enter Temprature:"))
crop=input("Enter crop(wheat)")
rain=input("Enter Rainfall prediction(expected/unexpected):")
if moisture<=30:
    if temp>=35:
        if crop=="wheat":
            print("High water supply")
        else:
            print("Moderte water supply")  
        
    print("Moderte water supply")  
elif moisture<=60:
    if rain=="expected":
        print("Delay irrigation")
    else:
        print("Light irrigation")    
elif moisture>60:
    print("No Irrigation")
            