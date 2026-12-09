import random
number = random.randint(0,100)
response = int(input("Choose an integer between 0 and 100 "))
tries = 1
while response != number:
    if response < number:
        print("too low. ")
    elif response > number:
        print("too high. ")
    response = int(input("Try again: "))
    tries += 1
print("You are right!")
print("Number of tries: "+str(tries))