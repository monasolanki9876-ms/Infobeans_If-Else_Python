salary=int(input("Enter Salary:"))
score=int(input("Enter Credit Score:"))
noofloans=int(input("Enter Existing loans:"))
if salary>=30000:
    if score>=750:
        if noofloans<2:
          print("Loan should be approved")
        else:
            print("Loan should be Rejected")  
else:
    print("Loan should be Rejected")
