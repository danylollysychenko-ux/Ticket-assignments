import random

def get_valid_input():
    """get the valid input from the user"""
    while True:
        try:
            guess = int(input("Enter guess (1 - 100): "))
            return guess
        except ValueError:
            print("Invalid.\nTry Again.")

def return_result(guess, attempts, random_number):
    """returns the condition if the input is valid"""
    attempts += 1

    if guess > random_number:
        print("Too high.\n")
    elif guess < random_number:
        print("Too low.\n")
    elif guess == random_number:
        print("You guessed right!")
        print(f"You got it in {attempts} tries.")
        print(f"The number was {guess}\n")
    
    return attempts

def play_again():
    """play again function that prompts the user to play again"""
    play_again = input("Wanna play again (y/n): ").lower().strip()
    if play_again == "y":
        main()
    else:
        print("Have a nice day")

def main():
    """everything put together in one main function"""
    random_number = random.randint(1,100)
    attempts = 0
    while True:
        guess = get_valid_input()
        attempts = return_result(guess, attempts, random_number)
        if guess == random_number:
            play_again()
            break




if "__main__" == __name__:
    main()