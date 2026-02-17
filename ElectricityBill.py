unit=int(input("Enter the amount of units:"))
if unit<50:
    amount=unit*2.60
    surcharges=25
elif unit<100:
    amount=130+((unit-50)*3.25)
    surcharges=35
elif unit<200:
    amount=130+162.50+((unit-100)*5.26)
    surcharges=45
else:
    amount=130+162.50+526+((unit-200)*8.45)
    surcharges=75 
total=amount+surcharges
print("Electricity bill=%.2f" %total)