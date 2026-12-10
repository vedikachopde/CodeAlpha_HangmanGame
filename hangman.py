import random

# List of predefined words
words = ["python", "computer", "program", "keyboard", "developer"]

# Select a random word
secret_word = random.choice(words)

# Initialize game variables
guessed_letters = []
incorrect_guesses = 0
max_attempts = 6

# Welcome message
print("======================================")
print("         WELCOME TO HANGMAN")
print("======================================")
print("Guess the secret word!")
print("The secret word has", len(secret_word), "letters.")
print("You have 6 incorrect attempts.")

# Start the game
while True:

    # Display the current word
    current_guess = ""

    for letter in secret_word:
        if letter in guessed_letters:
            current_guess += letter + " "
        else:
            current_guess += "_ "

    print("\nCurrent word:", current_guess)

    # Accept user input
    guess = input("\nEnter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single alphabet.")
        continue

    # Check duplicate guesses
    if guess in guessed_letters:
        print("You already guessed that letter. Try again.")
        continue

    # Store guessed letter
    guessed_letters.append(guess)

    # Check the guessed letter
    if guess in secret_word:
        print("Correct guess!")
    else:
        incorrect_guesses += 1
        print("Wrong guess!")
        print("Attempts remaining:", max_attempts - incorrect_guesses)

    # Check winning condition
    if all(letter in guessed_letters for letter in secret_word):
        print("\nCongratulations! You won!")
        print("The secret word was:", secret_word)
        break

    # Check losing condition
    if incorrect_guesses >= max_attempts:
        print("\nGAME OVER!")
        print("The correct word was:", secret_word)
        break

print("\nThank you for playing Hangman!")