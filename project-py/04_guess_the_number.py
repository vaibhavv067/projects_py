import random

number_to_guess = random.randint(1, 100)

while True:
    try:
        guess=int(input("Enter your number(1,100): "))
        if guess < number_to_guess:
            print("Its too low, Try again")

        elif guess > number_to_guess:
            print("Its too high, Try again")

        else:
            print("Congratulation your guess the corect number ")
            break
    except ValueError:
        print("your enter an error")