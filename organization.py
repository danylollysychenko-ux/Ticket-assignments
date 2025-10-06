import random
random_number = random.randint(1, 100)

def handle_comp_results(random_number, mid, low, high , attempts):
    if random_number > mid:
        print("Too low.")
        low = mid + 1

    elif random_number < mid:
        print("Too high")
        high = mid - 1

    else:
        print(f"Computer got the number {random_number} which is correct.")
        print(f"Attempts: {attempts}")
        return low, high, True
    
    print(f"{low} - {high}")
    return low, high , False
    

def comp():
    low = 1
    high = 100
    attempts = 0
    print(f"Answer: {random_number}")

    correct = False
    while not correct:
        attempts += 1
        mid = (low + high) // 2
        print(mid)
        low, high, correct = handle_comp_results(random_number, mid, low, high , attempts)

comp()