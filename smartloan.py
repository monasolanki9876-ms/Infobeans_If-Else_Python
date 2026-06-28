salary=int(input("Enter Salary:"))
score=int(input("Enter Credit Score:"))
loans=int(input("Enter Existing Loans:"))
if salary>=30000:
    if score>=750:
        if loans==0:
            print("Risk level:Low")
        elif loans<2:
            print("Risk level:medium") 
        else:
            print("Risk level:High")   
    elif score<750:
        if salary>=50000:
            if score>=650:
                 print("Risk level:medium")
            else:
                print("Risk level:High")
else:
    print("Not Eligible")

