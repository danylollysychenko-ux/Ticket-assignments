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
        print("You guessed too high.\n")
    elif guess < random_number:
        print("You guessed too low.\n")
    
    return attempts

def play_again():
    """play again function that prompts the user to play again"""
    play_again = input("Wanna play again (y/n): ").lower().strip()
    if play_again == "y":
        main()
    else:
        print("Have a nice day")

def handle_comp_results(random_number, mid, low, high , comp_attempts):
    """Handles the binary logic and returns the low high and if it got the number"""
    if random_number > mid:
        print("Computer guessed too low.")
        low = mid + 1

    elif random_number < mid:
        print("Computer guessed too high.")
        high = mid - 1

    else:
        print(f"Computer got the number {random_number} which is correct.")
        return low, high, True
    
    return low, high, False
    
def comp(random_number, low, high, comp_attempts):
    """Computer guessed using binary logic"""
    comp_attempts += 1
    mid = (low + high) // 2
    print(f"Computer guessed {mid}.")
    low, high, found = handle_comp_results(random_number, mid, low, high , comp_attempts)
    return low, high , comp_attempts, found, mid

def display_results(comp_attempts, attempts):
    """Displays the final results for winner and loser"""
    print(f"Computer attempts: {comp_attempts}")
    print(f"Player attempts: {attempts}")

    if comp_attempts < attempts:
        print("Computer won the series.")
    elif comp_attempts > attempts:
        print(f"Player won the series.")
    else:
        print(f"It's a tie in attempts.")

def main():
    """everything put together in one main function"""
    random_number = random.randint(1,100)
    attempts = 0
    high = 100
    low = 1
    comp_attempts = 0
    found = False
    while True:

        guess = get_valid_input()
        attempts = return_result(guess, attempts, random_number)

        if guess == random_number:
            break
        
        low, high, comp_attempts, found, mid = comp(random_number, low, high , comp_attempts)
        mid = mid + 0

        if found:
            break
        
    display_results(comp_attempts, attempts)

    play_again()

if "__main__" == __name__:
    main()