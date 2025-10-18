import random

# Predefined list of words
words = ["apple", "banana", "orange", "grapes", "cherry"]


word = random.choice(words)
guessed_letters = []
tries = 6

print("🎯 Welcome to Hangman!")
print("_ " * len(word))

# Game loop
while tries > 0:
    guess = input("Guess a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("❌ Please enter a single valid letter.")
        continue

    if guess in guessed_letters:
        print("⚠️ You already guessed that letter!")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("✅ Good guess!")
    else:
        tries -= 1
        print(f"❌ Wrong guess! Tries left: {tries}")


    display_word = ""
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "
    print(display_word)

    # Check for win
    if "_" not in display_word:
        print("🎉 Congratulations! You guessed the word:", word)
        break
else:
    print("💀 You ran out of tries! The word was:", word)
