a=int(input("Enter Monthly Salary: "))
b=int(input("Working Days:"))
c=int(input("Working hours per Day:"))
if a>=30000:
    print("PF applicable")
if a>=50000:
    print("Bonus applicable")
salaryperday=(a/b)
salaryperhour=(salaryperday/c)
print("Salary per Day:",salaryperday)
print("Salary per Hour:",salaryperhour)
