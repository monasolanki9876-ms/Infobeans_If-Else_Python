marks=int(input("Enter marks:"))
atten=int(input("Enter Attendance:"))
internal=int(input("Enter Internal:"))
if marks>=40:
    if atten>=75:
        if internal>=20:
            print("Result=Pass")
        else:
            print("Result=Grace Pass")
    else:
        print("Result=Detained")            
elif marks<40:
    if marks>=35:
        if internal>=25:
            print("Result=Reappear")
        else:print("Result=Fail")    