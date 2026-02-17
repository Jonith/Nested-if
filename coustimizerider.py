print("Select your ride")
print("1.Bike")
print("2.Car")
choice=int(input("Enter choice:"))
if choice==1:
    print("What type of bike")
    print("1.Scooter")
    print("2.Scooty")
    choice1=int(input("Enter the type of model:"))
    if choice1==1:
        print("Scooter")
    else:
        print("scooty")
elif choice==2:
    print("What type of Car")
    print("1.XUV")
    print("2.Sedan")
    choice2=int(input("Enter the type of model:"))
    if choice2==1:
        print("XUV")
    else:
        print("Sedan")
else:
    print("Invalid Choice")