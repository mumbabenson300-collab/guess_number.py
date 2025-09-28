import random

def guess_the_number():
    number_to_guess = random.randint(1, 50)
    attempts = 3
    guess = 2

    print("Welcome to the Guess-the-Number Game!")
    print("I'm thinking of a number between 1 and 50.")

    while guess != number_to_guess:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess < number_to_guess:
                print("Too low! Try again.")
            elif guess > number_to_guess:
                print("Too high! Try again.")
            else:
                print(f"🎉 Correct! The number was {number_to_guess}.")
                print(f"You guessed it in {attempts} attempts.")
        except ValueError:
            print("Please enter a valid number.")

if _name_ == "_main_":
    guess_the_number()
