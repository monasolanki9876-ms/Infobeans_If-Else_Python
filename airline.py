clas=input("Enter Class:")
distance=int(input("Enter Distance:"))
booking=input("Enter Booking(early):")
if clas=="business":
    if distance>1000:
        print("Ticket Price 8000")
    else:
        print("Ticket Price 5000")      
if clas=="economy":
    if distance>1000:
        if booking=="early":
         print("Ticket Price 4000")
        else:
         print("Ticket Price 5000") 
    else:
       print("Ticket Price 2500")