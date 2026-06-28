amount=int(input("Enter Order Amount:"))
type=input("Enter Customer type: ")
paymethod=input("Enter Payment Method:")
if amount>=2000:
    if type=="VIP":
        if paymethod=="online":
            print("Free dessert and 20 perc. discount")
        else:
            print("Free dessert")
    else:
        if amount>=5000:
            print("15 perc. discount")          
        else:
             print("10 perc. discount")      
elif amount>=1000:
      if type=="VIP":
          print("10 perc. discount")
      else:
          print("5 perc. discount")    
else:
    print("No offer")






