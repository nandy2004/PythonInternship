import random

def number_guesser():
    print("Welcome to the Number Guesser Game!")

    # Take range from user
    lower = int(input("Enter the lower bound of the range: "))
    upper = int(input("Enter the upper bound of the range: "))

    # Generate random number
    secret_number = random.randint(lower, upper)

    print(f"I have selected a number between {lower} and {upper}. Can you guess it?")

    while True:
        guess = int(input("Enter your guess: "))
        
        if guess < secret_number:
            print("Too low! Try again.")
        elif guess > secret_number:
            print("Too high! Try again.")
        else:
            print(f"Congratulations! You guessed it right. The number was {secret_number}.")
            break
# Run the game
number_guesser()
