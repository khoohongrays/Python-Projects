Weight = float(input("Weight: "))
Unit = input("(K)g or (L)bs: ")
if Unit=="K" or Unit=="k":
    Net = Weight * 2.204
    print("Weight in lbs: "+str(Net))
elif Unit=="L" or Unit=="l":
    Net = Weight / 2.204
    print("Weight in kg: "+str(Net))
else:
    print("You are not giving the right unit!! :p")
print("Have a nice day!")