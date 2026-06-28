salary=int(input("Enter Salary:"))
experience=int(input("Enter years of Experience:"))
if experience>10:
    print("Bonus Amount:",(salary*(20/100)+salary))
elif experience>5:
    print("Bonus Amount:",(salary*(10/100)+salary))
elif experience>2:
    print("Bonus Amount:",(salary*(5/100)+salary))  
else:
    print("Bonus Amount:",salary)      