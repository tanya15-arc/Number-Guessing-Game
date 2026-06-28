from random import randint

print("=" * 40)
print("🎯 Welcome to the Number Guessing Game!")
print("Guess a number between 1 and 1000.")
print("=" * 40)

secret_number = randint(1, 1000)
attempts = 0

while True:
    try:
        guess = int(input("Enter your guess: "))
        attempts += 1

        if guess < 1 or guess > 1000:
            print("Please enter a number between 1 and 1000.")

        elif guess < secret_number:
            print("📈 Higher number please.")

        elif guess > secret_number:
            print("📉 Lower number please.")

        else:
            print(f"\n🎉 Congratulations!")
            print(f"You guessed the number in {attempts} attempt(s).")
            break

    except ValueError:
        print("❌ Please enter a valid integer.")
