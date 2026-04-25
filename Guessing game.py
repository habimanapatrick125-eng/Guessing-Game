import random

# Main game loop (play again)
while True:
    number = random.randint(1, 100)
    attempts = 0
    max_attempts = 7

    print("\nGuess the number between 1 and 100")
    print("You have 7 attempts")

    while attempts < max_attempts:
        user_input = input("Enter your guess: ")

        # Handle invalid input
        if not user_input.isdigit():
            print("Invalid input! Please enter a number.")
            continue  # do NOT count attempt

        guess = int(user_input)

        # Check range
        if guess < 1 or guess > 100:
            print("Please enter a number between 1 and 100.")
            continue

        attempts += 1

        if guess > number:
            print("Too high")
        elif guess < number:
            print("Too low")
        else:
            print(f"Correct! You guessed in {attempts} attempts.")
            break

    else:
        # Runs only if loop finishes without 'break'
        print(f"Game Over! The number was {number}")

    # Ask to play again
    play_again = input("Play again? (yes/no): ").lower()
    if play_again != "yes":
        print("Goodbye!")
        break