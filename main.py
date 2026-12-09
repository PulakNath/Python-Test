secret = 24
guess = int(input("Enter your guess: "))
i = 1
while i in range(1, 5):
    if guess > secret:
        print("Too high. Try again. You have", 5 - i, "guesses left.")
        i = i + 1
    elif guess < secret:
        print("Too low. Try again. You have", 5 - i, "guesses left.")
        i = i + 1
    elif guess == secret:
        print("Correct")
        break
    else:
        print("Incorrect. Try again. You have", 5 - i, "guesses left.")
        i = i + 1
    guess = int(input("Enter your guess: "))