temp=int(input("Enter Temperature:"))
if temp<0:
    print("Weather condition:Freezing")
elif temp<=20:
    print("Weather condition:Cold")
elif temp<=35: 
    print("Weather condition:Warm")
else:
    print("Weather condition:Hot")           