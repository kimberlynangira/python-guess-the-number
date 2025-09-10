import random

def guess_the_number_game():
    """A simple 'Guess the Number' game."""
    # The computer chooses a random number between 1 and 1000
    secret_number = random.randint(1, 1000)
    
    print("Welcome to the Guess the Number game!")
    print("I'm thinking of a number between 1 and 1000.")

    number_of_guesses = 0
    
    while True:
        try:
            guess = int(input("Enter your guess: "))
            number_of_guesses += 1
            
            if guess < secret_number:
                print("Your guess is too low. Try again!")
            elif guess > secret_number:
                print("Your guess is too high. Try again!")
            else:
                print(f"Congratulations! You guessed the number {secret_number} correctly!")
                print(f"It took you {number_of_guesses} guesses.")
                break
        except ValueError:
            print("Invalid input. Please enter a valid number.")

guess_the_number_game()