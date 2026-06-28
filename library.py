members=input("Members active(yes/no):").lower()
book=int(input("Book issued:"))
if members=="yes":
    print("Entry allowed")
    if book<3:
      print("Can issue more books")    