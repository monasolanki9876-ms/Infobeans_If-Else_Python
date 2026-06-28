course=input("Enter course category:").lower()
type=input("Enter user type:").lower()
if course=="programming":
    if type=="student":
        print("Final course fee:",1000)
    elif type=="working professional":
        print("Final course fee:",500)
    else:
        print("Final course fee:",5000)    
elif course=="design":
    if type=="student":
        print("Final course fee:",800)
    elif type=="working professional":
        print("Final course fee:",400)
    else:
        print("Final course fee:",4000)   
elif course=="marketing":
    if type=="student":
        print("Final course fee:",600)
    elif type=="working professional":
        print("Final course fee:",300)
    else:
        print("Final course fee:",3000)                   
          
                 