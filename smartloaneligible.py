salary=int(input("Enter Salary:"))
age=int(input("Enter Age:"))
creditscore=int(input("Enter Credit Score:"))
emi=int(input("Enter EMI:"))
perc=(salary*(40/100))
if salary>=40000:
    if 21<age<60:
        if creditscore>=750:
            if emi<=perc:
                print("Approved at 8%")
            else:
                print("Approved at 10%")    
        elif creditscore>=650:
            print("Approved at 12%")
        else:
            print("Rejected")    
elif salary>=25000 and creditscore>=700:
    print("Approved at 13%")
else:
    print("Rejected")    
