import random
import string
from collections import Counter

best_score = 0


# Number Guessing Game
def play_guessing_game():
    global best_score

    print("\n=== Number Guessing Game ===")
    print("Guess a number between 1 and 100.")
    print("You have 7 attempts.")
    print("Score: 100 points - 10 points per wrong guess.")

    secret_number = random.randint(1, 100)
    attempts = 0
    max_attempts = 7
    score = 100

    while attempts < max_attempts:
        try:
            guess = int(input(
                f"\nAttempt {attempts + 1}/{max_attempts} - Enter guess: "
            ))

            if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100.")
                continue

        except ValueError:
            print("Invalid input! Enter a whole number.")
            continue

        attempts += 1

        if guess < secret_number:
            print("Too low! Try higher.")
            score -= 10

        elif guess > secret_number:
            print("Too high! Try lower.")
            score -= 10

        else:
            print(f"\nCorrect! You guessed it in {attempts} attempts!")
            print("Your score:", score)

            if score > best_score:
                best_score = score
                print("New best score:", best_score)

            return

    print("\nGame over!")
    print("The number was:", secret_number)
    print("Your score:", score)
    print("Best score:", best_score)


# Word Frequency Analysis
def count_words(text):
    text = text.lower()
    text = text.translate(str.maketrans("", "", string.punctuation))
    words = text.split()

    return Counter(words)


# Word Counter Tool
def word_counter_tool():
    print("\n=== Word Counter Tool ===")

    filename = input("Enter text file name (example: sample.txt): ")

    try:
        with open(filename, "r", encoding="utf-8") as file:
            text_content = file.read()

        print("File read successfully!")

        counts = count_words(text_content)

        print("\n--- Word Count Results ---")
        print("Total words:", sum(counts.values()))
        print("Unique words:", len(counts))

        print("\nTop 10 Most Common Words:")

        for word, count in counts.most_common(10):
            print(f"{word}: {count}")

    except FileNotFoundError:
        print("File not found! Please check the file name.")

    except Exception as e:
        print("Error:", e)


# Main Menu
def main():
    while True:
        print("\n===== Project 02 =====")
        print("1. Number Guessing Game")
        print("2. Word Counter")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            play_guessing_game()

        elif choice == "2":
            word_counter_tool()

        elif choice == "3":
            print("Thank you for using the program!")
            break

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()