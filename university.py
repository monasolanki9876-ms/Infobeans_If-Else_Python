marks=int(input("Enter marks:"))
score=int(input("Enter Entrance score:"))
category=input("Enter Category:").lower()
if marks>=70:
    if score>=80:
        if category=="general":
            print("Admission Status:Admitted")
        else:
            print("Admission Status:Admitted with scholarship")
    elif marks>=85:
        print("Admission Status: Under management quota")        
    elif marks==None:
        print("Admission Status:Rejected") 
elif marks<70:
    if category!="general":
        if marks<=60:
            if score>=70:
                print("Admission Status:Waitlist")
else:
    print("Admission Status:Rejected")