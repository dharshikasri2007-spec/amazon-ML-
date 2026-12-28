# Challenge 62 – Week 1: five conditional and loop exercises

# 1. Check whether a number is even or odd
num = int(input("1) Enter a number: "))
print("Even" if num % 2 == 0 else "Odd")

# 2. Classify a number as positive, negative or zero
num = int(input("2) Enter a number: "))
if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")

# 3. Find the sum of the first N natural numbers
n = int(input("3) Enter N: "))
if n < 1:
    print("Enter a positive integer")
else:
    total = 0
    for value in range(1, n + 1):
        total += value
    print("Sum:", total)

# 4. Print a multiplication table
n = int(input("4) Enter a number: "))
for value in range(1, 11):
    print(f"{n} x {value} = {n * value}")

# 5. Check whether a number is prime
n = int(input("5) Enter a number: "))
if n < 2:
    print("Not prime")
else:
    is_prime = True
    for divisor in range(2, int(n ** 0.5) + 1):
        if n % divisor == 0:
            is_prime = False
            break
    print("Prime" if is_prime else "Not prime")
