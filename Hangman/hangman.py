
import random

# List of 5 predefined words
words = ["python", "apple", "school", "computer", "tiger"]

# Select a random word
secret_word = random.choice(words)

# Game variables
guessed_letters = []
incorrect_guesses = 0
max_attempts = 6

print("================================")
print("       WELCOME TO HANGMAN!")
print("================================")
print("Guess the hidden word one letter at a time.")
print("You have 6 incorrect attempts.\n")

# Main game loop
while incorrect_guesses < max_attempts:

    # Display the word
    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Incorrect guesses:", incorrect_guesses, "/", max_attempts)

    # Check win condition
    if all(letter in guessed_letters for letter in secret_word):
        print("\nCongratulations! You guessed the word!")
        print("The word was:", secret_word)
        break

    # Get player input
    guess = input("Enter a letter: ").lower().strip()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet letter!")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    guessed_letters.append(guess)

    # Check the guess
    if guess in secret_word:
        print("Correct guess!")
    else:
        incorrect_guesses += 1
        print("Wrong guess!")

# Lose condition
if incorrect_guesses == max_attempts:
    print("\nGame Over! You lost.")
    print("The correct word was:", secret_word)

print("\nThanks for playing Hangman!")
