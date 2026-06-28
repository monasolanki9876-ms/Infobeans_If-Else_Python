experience=int(input("Enter Experience:"))
rating=int(input("Enter Rating:"))
projects=int(input("Enter Projects:"))
salary=int(input("Enter salary:"))
if experience>=5:
    if rating>=4:
        if projects>=3:
            if salary<50000:
                print("Promoted with 30 per. hike:,salary*(30/100)")
            else:
                print("Promoted with 30 per. hike:,salary*(20/100)")
        else:
            print("Promoted with 30 per. hike:,salary*(10/100)") 
    else:
        print("No promotion")
elif experience==5:
    print("Fast track promotion")        
else:
    print("No Promotion")         
