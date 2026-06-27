import random
# List of predefined words
words = ["python", "apple", "rocket", "planet", "laptop"]
# Randomly choose a word
secret_word = random.choice(words)
# Store guessed letters
guessed_letters = []
# Count wrong guesses
wrong_guesses = 0
max_attempts = 6
print("=" * 40)
print("      WELCOME TO HANGMAN")
print("=" * 40)
# Main game loop
while wrong_guesses < max_attempts:
    # Display the word
    display_word = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "
    print("\nWord:", display_word)
    # Check if the player has guessed the whole word
    if "_" not in display_word:
        print("\n🎉 Congratulations! You guessed the word!")
        break
    # Take input from the user
    guess = input("Guess a letter: ").lower()
    # Input validation
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet letter.")
        continue
    # Check for duplicate guesses
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue
    # Store the guessed letter
    guessed_letters.append(guess)
    # Check if the guess is correct
    if guess in secret_word:
        print("✅ Correct!")
    else:
        wrong_guesses += 1
        print("❌ Wrong guess!")
        print(f"Remaining attempts: {max_attempts - wrong_guesses}")
# If the player loses
if wrong_guesses == max_attempts:
    print("\n💀 Game Over!")
    print("The word was:", secret_word)
print("\nThank you for playing Hangman!")