import random

words = ["python", "intern", "code", "alpha", "developer"]
secret_word = random.choice(words)

display = ["_"] * len(secret_word)
lives = 6
guessed_letters = []

print("🎯 Welcome to Hangman!")

while "_" in display and lives > 0:
    print("\nWord:", " ".join(display))
    print("Lives left:", lives)
    print("Guessed letters:", ", ".join(guessed_letters))

    guess = input("Guess a letter: ").lower()

    if guess in guessed_letters:
        print("⚠️ You already guessed that letter.")
        continue

    guessed_letters.append(guess)
    found = False

    for i in range(len(secret_word)):
        if secret_word[i] == guess:
            display[i] = guess
            found = True

    if not found:
        lives -= 1
        print("❌ Wrong guess!")

# Final result
if "_" not in display:
    print("\n🎉 Congratulations! You guessed the word:", secret_word)
else:
    print("\n💀 Game Over! The word was:", secret_word)
