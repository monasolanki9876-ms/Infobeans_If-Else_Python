stock=int(input("Enter Stock:"))
priority=input("Enter Priority(high/not high)").lower()
distance=int(input("Enter Distance:"))
if stock>=100:
    if priority=="high":
        if distance<=200:
            print("Dispatch immediately")
        else:
            print("Fast courier")
    elif priority!="high":
        if stock>=300:
            print("Bulk dispatch")
        else:
            print("Normal dispatch")                
elif stock<100:
    if stock>=50:
        if priority=="high":
            print("Partially dispatch")
        else:
            print("Hold")    
    else:
        print("Out of stock")
