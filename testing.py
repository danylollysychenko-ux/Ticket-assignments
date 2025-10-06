import random
random_number = random.randint(1, 100)

def comp():
    low = 1
    high = 100
    attempts = 0
    print(f"Answer: {random_number}")

    while True:
        attempts += 1
        mid = (low + high) // 2
        print(mid)

        if random_number > mid:
            print("Too low.")
            low = mid + 1

        elif random_number < mid:
            print("Too high")
            high = mid - 1

        else:
            print(f"Computer got the number {random_number} which is correct.")
            print(f"Attempts: {attempts}")
            break
        
        print(f"{low} - {high}")

comp()