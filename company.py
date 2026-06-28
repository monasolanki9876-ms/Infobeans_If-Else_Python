experience=int(input("Enter experience in years:"))
rating=int(input("Enter Rating:"))
salary=int(input("Enter Salary:"))
if experience>=5:
    if rating>=4:
        if salary<50000:
            salary=(salary*(20/100))
        else:
            salary=(salary*(10/100))
    else:
        salary=(salary*(5/100))
else:
    pass                   
print("Bonus:",salary)