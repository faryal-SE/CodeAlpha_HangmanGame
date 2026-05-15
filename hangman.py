import random

# List of words
words = ["python", "coding", "hangman", "computer", "software"]

# Hangman stages
hangman_stages = [
    r"""
    -----
    |   |
        |
        |
        |
        |
    --------""",
    r"""
    -----
    |   |
    O   |
        |
        |
        |
    --------""",
    r"""
    -----
    |   |
    O   |
    |   |
        |
        |
    --------""",
    r"""
    -----
    |   |
    O   |
   /|   |
        |
        |
    --------""",
    r"""
    -----
    |   |
    O   |
   /|\  |
        |
        |
    --------""",
    r"""
    -----
    |   |
    O   |
   /|\  |
   /    |
        |
    --------""",
    r"""
    -----
    |   |
    O   |
   /|\  |
   / \  |
        |
    --------"""
]

def play_hangman():
    word = random.choice(words)
    guessed_letters = []
    wrong_guesses = 0
    max_wrong = 6

    print("Welcome to Hangman!")
    print("You have 6 chances to guess the word.")

    while wrong_guesses < max_wrong:
        print(hangman_stages[wrong_guesses])
        
        display = ""
        for letter in word:
            if letter in guessed_letters:
                display += letter + " "
            else:
                display += "_ "
        print("\nWord:", display)
        print("Wrong guesses left:", max_wrong - wrong_guesses)
        print("Letters guessed:", ", ".join(guessed_letters))

        if "_" not in display:
            print("\nCongratulations! You guessed the word:", word)
            return

        guess = input("\nGuess a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter!")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter!")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print("Correct!")
        else:
            print("Wrong!")
            wrong_guesses += 1

    print(hangman_stages[6])
    print("\nGame Over! The word was:", word)

play_hangman()
