
import random

# List of 5 predefined words
words = ["python", "apple", "computer", "college", "cricket"]

# Randomly select a word
secret_word = random.choice(words)

# Variables
guessed_letters = []
attempts = 6

print("===== WELCOME TO HANGMAN GAME =====")

while attempts > 0:

    # Display the word with hidden letters
    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Remaining attempts:", attempts)

    # Check if player has guessed the word
    if all(letter in guessed_letters for letter in secret_word):
        print("Congratulations! You won!")
        break

    guess = input("Guess a letter: ").lower()

    # Check input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet!")
        continue

    if guess in guessed_letters:
        print("You already guessed this letter!")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print("Correct guess!")
    else:
        print("Wrong guess!")
        attempts -= 1

else:
    print("\nGame Over!")
    print("The correct word was:", secret_word)
