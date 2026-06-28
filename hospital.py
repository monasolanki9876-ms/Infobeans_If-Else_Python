age=int(input("Enter Age:"))
severity=input("Enter Severity:")
ins=input("Enter Insurance:")
if severity=="critical":
    if age>=60:
        print("Immediate ICU")
    else:
        print("Emergency Ward")
elif severity=="moderate":
    if ins=="insured":
        print("Priority Treatment")
    else:
        print("General Queue")    
elif severity=="low":
    if age<10:
        print("Pediatric Priority")
    else:
        print("Wait")

