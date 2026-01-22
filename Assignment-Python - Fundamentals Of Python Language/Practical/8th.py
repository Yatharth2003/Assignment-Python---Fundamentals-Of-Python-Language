name=str(input("Enter your name: "))
age=int(input("Enter your age: "))
if age>=18:
    print("You Can Donate Blood")
    if bgroup:=input("Enter your blood group: ")=="A+":
        print("You are eligible for blood donation")
    else:
        print("You are not eligible for blood donation")
else:
    print("You cannot donate blood")