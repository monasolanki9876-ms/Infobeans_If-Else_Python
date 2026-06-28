age=int(input("Enter Age:"))
time=input("Enter show time(morning/evening):").lower()
daytype=input("Enter Day Type(weekday/weekend:)").lower()
if age<18:
    if time=="morning":
        print("Ticket Price is 100")
    else:
        print("Ticket Price is 150")
else:
    if time=="evening":
        if daytype=="weekend":
            print("Ticket price is 300")
        else:
            print("Ticket Price is 250")   
    else:
        print("Ticket Price is 200")         
          
