
import random

print("===== NUMBER GUESSING GAME =====")

while True:
    print("\nChoose Difficulty:")
    print("1. Easy (1-20)")
    print("2. Medium (1-50)")
    print("3. Hard (1-100)")

    choice = input("Enter your choice: ")

    if choice == "1":
        maximum = 20
    elif choice == "2":
        maximum = 50
    elif choice == "3":
        maximum = 100
    else:
        print("Invalid choice!")
        continue

    secret_number = random.randint(1, maximum)
    attempts = 0

    print("\nGuess the number!")

    while True:
        try:
            guess = int(input("Enter your number: "))
            attempts += 1

            if guess < 1 or guess > maximum:
                print("Number is out of range!")

            elif guess < secret_number:
                print("Too Low! Try Again.")

            elif guess > secret_number:
                print("Too High! Try Again.")

            else:
                print("\nCongratulations! You Won!")
                print("Correct Number:", secret_number)
                print("Total Attempts:", attempts)
                break

        except ValueError:
            print("Please enter a valid number!")

    again = input("\nPlay Again? (yes/no): ").lower()

    if again != "yes":
        print("Thank You For Playing!")
        break
