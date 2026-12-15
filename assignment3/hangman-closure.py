def make_hangman(secret_word):
    guesses = []

    def hangman_closure(letter):
        guesses.append(letter.lower())

        # Construct masked display
        displayed_word = "".join(
            char if char.lower() in guesses else "_" for char in secret_word
        )
        print(displayed_word)

        # Check if all unique alphabetic letters have been guessed
        is_solved = all(char.lower() in guesses for char in secret_word)
        return is_solved

    return hangman_closure


if __name__ == "__main__":
    secret = input("Enter the secret word: ").strip()
    hangman = make_hangman(secret)

    solved = False
    while not solved:
        guess = input("Guess a letter: ").strip()
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single valid letter.")
            continue
        solved = hangman(guess)

    print("Congratulations! You guessed the word!")