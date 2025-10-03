import random
high = 100
low = 1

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

def computer_turn(computer_tries, random_guess_computer, random_number):
    computer_tries += 1

    if random_guess_computer > random_number:
        print("Computer guess is too high")
        return "too high", computer_tries
    elif random_guess_computer < random_number:
        print("Computer guess is too high")
        return "too low", computer_tries
    elif random_guess_computer == random_number:
        print(f"The computer took {computer_tries} to get the secret number of {random_number}")
        return "You guessed right", computer_tries

def binary_logic(comp_guess, result, high, low):
    if result == "too high":
        low = comp_guess + 1

    elif result == "too low":
        high = comp_guess - 1

    else:
        print("The computer guessed right.")

    print(f"Computer guess {comp_guess}")

    next_guess = (low + high) // 2
    return low, high, next_guess
    
def main():
    """everything put together in one main function"""
    random_number = random.randint(1,100)
    #random_guess_computer = random.randint(1,100)
    attempts = 0
    computer_tries = 0
    
    while True:
        global low, high
        comp_guess = (low + high) // 2
        guess = get_valid_input()
        attempts = return_result(guess, attempts, random_number)
        if guess == random_number:
            play_again()
            break

        result, computer_tries = computer_turn(computer_tries, comp_guess, random_number)
        if result == "correct":
            play_again()
            break

        low, high, comp_guess = binary_logic(comp_guess, result, high, low)

if "__main__" == __name__:
    main()