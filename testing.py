import random
low = 1
high = 100
random_guess = random.randint(1, 100)
computer_guess = random.randint(1, 100)

print(f"Answer {random_guess}")
print(f"Computer guessed {computer_guess}")
mid = (low + high) // 2
print(mid)