import random
random_number = random.randint(1, 100)

def handle_comp_results(random_number, mid, low, high , comp_attempts):
    if random_number > mid:
        print("Too low.")
        low = mid + 1

    elif random_number < mid:
        print("Too high")
        high = mid - 1

    else:
        print(f"Computer got the number {random_number} which is correct.")
        print(f"Attempts: {comp_attempts}")
        return low, high, True
    
    print(f"{low} - {high}")
    return low, high, False
    
def comp(random_number, low, high, comp_attempts):
    comp_attempts += 1
    mid = (low + high) // 2
    print(mid)
    low, high, found = handle_comp_results(random_number, mid, low, high , comp_attempts)
    return low, high , comp_attempts, found

high = 100
low = 1
comp_attempts = 0
found = False
print(f"Answer: {random_number}")

low, high, comp_attempts, found = comp(random_number, low, high , comp_attempts)

if found:
    print("Found the number - by computer")