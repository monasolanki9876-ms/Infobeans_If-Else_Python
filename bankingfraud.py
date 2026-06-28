amount=int(input("Enter Transaction amount:"))
location=input("Enter location:").lower()
otp=input("Enter OTP(verified/not verified):").lower()
accage=int(input("Enter Account age:"))
if amount>=10000:
    if location=="international":
        if otp=="verified":
            print("Allowed")
        else:
            print("Blocked")
    elif location=="domestic":
        if amount>=50000:
            if accage>=2:
                print("Allow")
            else:
                print("Flagged")
        else:
            print("Allowed")
else:
    print("Allowed")