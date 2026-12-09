import random


secret_number = random.randint(1, 50)

attempts = 0

print("===================================")
print("       NUMBER GUESSING GAME")
print("===================================")

print("\nI have selected a number between 1 and 50.")
print("Can you guess the secret number?")

while True:

    guess = int(input("\nEnter your guess: "))
    attempts += 1

    if guess < 1 or guess > 50:
        print("Please enter a number between 1 and 50!")

    elif guess < secret_number:
        print("Too Low! Try a Higher Number.")

    elif guess > secret_number:
        print("Too High! Try a Lower Number.")

    else:
        print("\nCongratulations! You guessed it!")
        print("Secret Number:", secret_number)
        print("Total Attempts:", attempts)
        print("Thanks for playing!")
        break

print("\n===================================")
