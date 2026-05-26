# game 

name = input("Enter your name: ")

secret_number = 42
attempts_remaining = 5

for attempt in range(1, 5):

    guess = int(input("Guess the number: "))

    if guess == secret_number:
        print("Congratulations!", name, "you guessed correctly.")
        break

    elif guess < secret_number:
        print("The secret number is higher.")

    else:
        print("The secret number is lower.")

    attempts_remaining -= 1

score = (attempts_remaining + 1) * 10

print("Player name:", name)
print("Attempts used:", attempt)
print("Attempts remaining:", attempts_remaining)
print("Score:", score)