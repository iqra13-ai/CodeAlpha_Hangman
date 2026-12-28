import random

WORDS = ["python", "internship", "developer", "variable", "function"]
MAX_WRONG = 6


def display_word(word, guessed):
    result = ""
    for letter in word:
        if letter in guessed:
            result += letter + " "
        else:
            result += "_ "
    return result


def play():
    word = random.choice(WORDS)
    guessed = set()
    wrong = 0

    print("=== Hangman ===")

    while wrong < MAX_WRONG:
        print("\nWord:", display_word(word, guessed))
        print("Wrong guesses left:", MAX_WRONG - wrong)

        guess = input("Guess a letter: ").lower().strip()

        if len(guess) != 1:
            print("Please enter exactly one letter.")
            continue

        if not guess.isalpha():
            print("Numbers and symbols aren't allowed. Enter a letter.")
            continue

        if guess in guessed:
            print("You already guessed that.")
            continue

        guessed.add(guess)

        if guess in word:
            print("Good guess!")
            if all(letter in guessed for letter in word):
                print("\nYou won! The word was", word)
                return
        else:
            wrong += 1
            print("Wrong!")

    print("\nGame over! The word was", word)


play()