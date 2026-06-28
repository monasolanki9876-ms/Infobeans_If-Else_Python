a=int(input("Enter Unit 1:"))
b=int(input("Enter Unit 2:"))
c=int(input("Enter Unit 3:"))
d=int(input("Enter Unit 4:"))
e=int(input("Enter Unit 5:"))
f=int(input("Enter Unit 6:"))
if a>b:
    if a>c:
        if a>d:
            if a>e:
                if a>f:
                    print("Highest Stock:,a")
                else:
                    print("Highest Stock:",f)    
            else:
                if e>f:
                    print ("Highest Stock:",e) 
                else:
                    print("Highest Stock:",f)
        else:
            if d>e:
                print("Highest Stock: ",d)
            else:
                print("Highest Stock:",e)     
    else:
        if c>d:
            print("Highest Stock:",c)
        else:
            print("Highest Stock:",d)             
else:
    if b>c:
        if b>d:
            if b>e:
                if b>f:
                    print("Highest Stock:",b)
                else:
                    print("Highest Stock:",f)
            else:
                if e>f:
                    print("Highest Stock:",e)
                else:
                    print("Highest Stock:",f)  
        else:
            if d>e:
                print("Highest Stock:",d) 
            else:
                print("Highest Stock:",e)
    else:
        if c>d:
            print("Highest Stock:",c)
        else:
            print("Highest Stock:",d) 

               
    
 
