import random
random_number = random.randint(1, 100)

def get_valid_input():
    while True:
        try:
            guess = int(input("Enter guess (1 - 100): "))
            return guess
        except ValueError:
            print("Invalid.\nTry Again.")

def return_result(guess, attempts):
    attempts += 1  # count the attempt
    
    if guess > random_number:
        print("Too high.")
    elif guess < random_number:
        print("Too low.")
    else:
        print(f"You guessed right! 🎉")
        print(f"You got it in {attempts} attempts.")
    
    return attempts  # return updated attempts

def main():
    attempts = 0
    while True:
        guess = get_valid_input()
        attempts = return_result(guess, attempts)
        if guess == random_number:
            print("Have a nice day 👋")
            break

if __name__ == "__main__":
    main()
