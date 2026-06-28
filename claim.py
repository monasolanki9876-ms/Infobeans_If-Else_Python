age=int(input("Enter Policy Age:"))
claimamount=int(input("Enter Claim Amount:"))
type=input(" Enter Accident Type:").lower()
if age<2:
    if claimamount<50000:
        if type=="minor":
            print("Claim Status: Approve the claim")
        else:
            print("Claim Status:Approve it with inspection")
    elif claimamount<200000:
        if type=="major":
            print("Claim Status:Approved with invastigation")
        else:
             print("Claim Status:Reject")
    elif claimamount>200000:
        print("Claim Status:Reject")
elif age>2:
    if type=="minor":
        print("Claim Status:Rejected")
    else: 
        print("Claim Status:Pending Review")
