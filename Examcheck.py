at=int(input("Enter attendence:"))
med=(input("Medical cause Y/N:"))
if med=="Y":
    print("Allowed")
else:
    if at>=7575:
        print("Allowed")
    else:
        print("Not allowed")