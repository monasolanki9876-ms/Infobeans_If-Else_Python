salary=int(input("Enter salary:"))
rating=int(input("Enter rating:"))
if rating==5 or salary<20000:
    print("Revised salary:",(salary*25/100)+2000)
elif rating==4 or salary<20000:
    print("Revised salary:",(salary*20/100)+2000) 
elif rating==3:
    print("Revised salary:",salary*10/100)
elif rating==1:
    print("Revised salary:",salary)           