import random

def play_hangman():
    words = ["cat", "dog", "sun", "pen", "hat", "bat", "car", "cup", "box", "toy"]
    word = random.choice(words)

    guessed_letters = set()
    display = ["_"] * len(word)

    max_attempts = 6
    attempts = 0

    print("🎮 Welcome to Hangman!")
    print(f"You have {max_attempts} attempts.\n")

    while attempts < max_attempts:
        print("Word:", " ".join(display))
        print("Guessed letters:", " ".join(sorted(guessed_letters)) if guessed_letters else "None")

        guess = input("Enter a letter: ").strip().lower()

        # Input validation
        if len(guess) != 1 or not guess.isalpha():
            print("⚠️ Enter ONLY one alphabet letter.\n")
            continue

        if guess in guessed_letters:
            print("⚠️ You already guessed that letter.\n")
            continue

        guessed_letters.add(guess)

        # Check guess
        if guess in word:
            print("✅ Correct!\n")
            for i in range(len(word)):
                if word[i] == guess:
                    display[i] = guess
        else:
            attempts += 1
            print(f"❌ Wrong! Attempts left: {max_attempts - attempts}\n")

        # Win condition
        if "_" not in display:
            print("🎉 You Win! The word was:", word)
            return

    # Lose condition
    print("💀 You Lose! The word was:", word)


# Run the game
play_hangman()