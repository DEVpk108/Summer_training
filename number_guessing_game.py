import random

print("Welcome to the Number Guessing Game!")

lower_limit = int(input("Enter the lower limit of the range: "))
upper_limit = int(input("Enter the upper limit of the range: "))

secret_number = random.randint(lower_limit, upper_limit)

print(f"I have chosen a number between {lower_limit} and {upper_limit}.")
print("Try to guess it!")

attempts = 0
while True:
    guess = input("Enter your guess: ")
    if not guess.isdigit():
        print("Please enter a valid number!")
        continue
    guess = int(guess)
    attempts += 1
    if guess == secret_number:
        print(f"Correct! You guessed the number in {attempts} attempts.")
        break
    elif guess < secret_number:
        print("Too low! Try again.")
    else:
        print("Too high! Try again.")

print("\nThanks for playing! Here are your attempts listed:")
for i in range(1, attempts + 1):
    print(f"Attempt {i}")

print("Game Over!")
