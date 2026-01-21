import random
x=int(input("enter a number for a range: "))
number_to_guess = random.randint(1, x)
while True:
    user_guess = int(input(f"Guess a number between 1 and {x}: "))
    if user_guess < number_to_guess:
        print("Too low! Try again.")
    elif user_guess > number_to_guess:
        print("Too high! Try again.")
    else:    
        print("You guessed it right!")
        break