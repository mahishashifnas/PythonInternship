import random
low=int(input("enter the lowest number:"))
high=int(input("enter the highest number:"))
secret_number= random.randint(low,high)
print(f"\nI have selected a number between {low} and {high}.Try to guess it!")
while True:
    guess = int(input("enter your guess:"))
    if guess < secret_number:
        print("too low!try again.")
    elif guess > secret_number:
        print("too high!try again.")
    else:
        print("congratulations! you guessed the correct number!")
        break