print("HackOn With Amazon - Week 1")
print("Programming Baseline Assessment")

# 1. Even or odd
n = 12
print("Even or odd:", "Even" if n % 2 == 0 else "Odd")

# 2. Largest of three numbers
print("Largest number:", max(10, 25, 15))

# 3. Sum of natural numbers
total = 0
for i in range(1, 11):
    total += i
print("Sum from 1 to 10:", total)

# 4. Factorial
factorial = 1
for i in range(1, 6):
    factorial *= i
print("Factorial of 5:", factorial)

# 5. Count vowels
word = "amazon"
count = 0
for letter in word:
    if letter in "aeiou":
        count += 1
print("Vowel count:", count)