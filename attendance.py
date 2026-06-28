ap=int(input("Enter attendance percentage:"))
if ap>=75:
    print("Status:Eligible")
elif ap>=60:
    print("Status:Eligible with warning")
else:
    print("Status:Not Eligible")        