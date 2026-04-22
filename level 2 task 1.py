import random
secret_number=random.randint(1,100)
print("guess the number between 1 and 100!")
while True:
    guess=int(input("enter your guess"))
    if guess < secret_number:
        print("too low! try again.")
    elif guess > secret_number:
        print("too high! try again.")
    else:
        print("congratulations! you won the correct number!")
        break