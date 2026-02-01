import random

def play_game():
    number = random.randint(1, 50)
    attempts = 5

    print("\n🎯 Number Guessing Game")
    print("Guess a number between 1 and 50")
    print(f"You have {attempts} attempts")

    while attempts > 0:
        try:
            guess = int(input("Enter your guess: "))
        except ValueError:
            print("❌ Please enter a valid number")
            continue

        if guess < number:
            print("Too low ⬆️")
        elif guess > number:
            print("Too high ⬇️")
        else:
            print("🎉 You guessed it correctly!")
            return

        attempts -= 1
        print(f"Attempts left: {attempts}")

    print(f"😢 Game Over! The number was {number}")

while True:
    play_game()
    again = input("Do you want to play again? (yes/no): ").lower()
    if again != "yes":
        print("Thanks for playing 👋")
        break
