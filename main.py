
import random
import string
from collections import Counter


# -------------------------------
# 1. NUMBER GUESSING GAME
# -------------------------------

def guessing_game():

    best_score = 0

    while True:

        secret_number = random.randint(1, 100)
        attempts = 5
        score = 100

        print("\n--- Number Guessing Game ---")
        print("Guess a number between 1 and 100")
        print("You have 5 attempts.")

        while attempts > 0:

            try:
                guess = int(input("\nEnter your guess: "))

                if guess < 1 or guess > 100:
                    print("Please enter a number between 1 and 100.")
                    continue

            except ValueError:
                print("Invalid input! Enter a whole number.")
                continue

            attempts -= 1

            if guess == secret_number:
                print("Correct! You won!")
                print("Your score:", score)

                if score > best_score:
                    best_score = score

                break

            elif guess > secret_number:
                print("Too high!")

            else:
                print("Too low!")

            score -= 10
            print("Attempts remaining:", attempts)

        else:
            print("\nGame Over!")
            print("The secret number was:", secret_number)
            print("Your score:", score)

        print("Best score:", best_score)

        replay = input("\nPlay again? (yes/no): ").lower()

        if replay != "yes":
            break


# -------------------------------
# 2. WORD COUNTER
# -------------------------------

def word_counter():

    filename = "sample.txt"

    try:
        with open(filename, "r", encoding="utf-8") as file:
            text = file.read()

    except FileNotFoundError:
        print("Error: sample.txt file not found!")
        print("Please create the file in the same folder.")
        return

    # Convert text into lowercase
    text = text.lower()

    # Remove punctuation
    text = text.translate(str.maketrans("", "", string.punctuation))

    # Split text into words
    words = text.split()

    # Count words
    word_count = Counter(words)

    print("\n--- Word Counter ---")

    print("\nTop 10 Most Common Words:")
    print("-----------------------------")
    print(f"{'Word':<20}{'Count':>10}")
    print("-----------------------------")

    for word, count in word_count.most_common(10):
        print(f"{word:<20}{count:>10}")

    print("-----------------------------")
    print("Total words:", len(words))
    print("Unique words:", len(word_count))


# -------------------------------
# 3. MAIN MENU
# -------------------------------

def main():

    while True:

        print("\n============================")
        print("       PYTHON PROJECT")
        print("============================")
        print("1. Play Number Guessing Game")
        print("2. Count Words in a File")
        print("3. Quit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            guessing_game()

        elif choice == "2":
            word_counter()

        elif choice == "3":
            print("Thank you for using the program!")
            break

        else:
            print("Invalid choice! Please select 1, 2 or 3.")


# Start the program
if __name__ == "__main__":
    main()
