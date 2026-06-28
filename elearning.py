subs=input("Enter Subscription(premium/basic):").lower()
progress=int(input("Enter Progress:"))
score=int(input("Enter Test score:"))
if subs=="premium":
    if progress>=80:
        if score>=70:
            print("Access Status:Unlock certificate")
        else:
            print("Access Status:Retry Test")
    else:
        print("Access Status:Complete your course")     
elif subs=="basic":
    if progress>=50:
        print("Access Status:Limited access")
    else:
        print("Access Status:Lock content")
else:
    print("Access Status:Deny")            
