bill = float(input("Total bill amount: "))
tip = float(input("What percentage tip would you like to give(%): "))
people = int(input("How many people to split the bill: "))
Average = (bill * ((100+tip)/100)) / people
print(f"Each person pays: {Average:.2f}")