income=int(input("Enter Income:"))
score=int(input("Credit score:"))
employment=input("Enter Employement:")
debt=int(input("Enter Debt:"))
if income>=50000:
    if score>=750:
        if debt<20000:
            print("Premium Card")
        else:
            print("Gold Card")
    elif employment=="Government" and score>=650:
            print("Gold Card")
    else:
         print("Reject")         
