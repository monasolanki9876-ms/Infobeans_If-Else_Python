tax=int(input("Enter annual income:"))
if tax<250000 :
    print("No Tax")
elif tax<=500000 and tax>250000:
    print("Tax payable:",tax*(5/100))
elif tax<=1000000 and tax>500000:
    print("Tax payable:",tax*(20/100))
else:
    print("Tax payable:",tax*(30/100))    
