print("WELCOME TO ZOHO CODING CHALLENGE")

# 1. Variables
name = input("Enter your name: ")
print("Hello", name)

# 2. Data Types
age = int(input("Enter your age: "))
print("Age:", age)

# 3. Arithmetic Operations
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)

# 4. Conditional Statement
if a > b:
    print("First number is greater")
elif a < b:
    print("Second number is greater")
else:
    print("Both numbers are equal")

# 5. Loop
print("Numbers from 1 to 10")

for i in range(1, 11):
    print(i)

print("ZOHO DAY 1 COMPLETED")
# ZOHO - DAY 2
# Python Problem Solving

# 1. Reverse a Number
num = int(input("Enter a number: "))
reverse = 0
temp = abs(num)

while temp > 0:
    digit = temp % 10
    reverse = reverse * 10 + digit
    temp //= 10

if num < 0:
    reverse = -reverse

print("Reversed number:", reverse)


# 2. Check Palindrome
word = input("\nEnter a word: ")

if word.lower() == word[::-1].lower():
    print("Palindrome")
else:
    print("Not a palindrome")


# 3. Find Factorial
n = int(input("\nEnter a number: "))

if n < 0:
    print("Factorial is not defined for negative numbers")
else:
    factorial = 1

    for i in range(1, n + 1):
        factorial *= i

    print("Factorial:", factorial)


print("\nZOHO DAY 2 COMPLETED")

# ZOHO - DAY 3
# Strings and Lists

# 1. String Operations
text = input("Enter a word: ")

print("Original:", text)
print("Uppercase:", text.upper())
print("Lowercase:", text.lower())
print("Reversed:", text[::-1])
print("Length:", len(text))


# 2. List Operations
numbers = [10, 25, 5, 40, 15]

print("\nOriginal list:", numbers)
print("Largest:", max(numbers))
print("Smallest:", min(numbers))
print("Sum:", sum(numbers))

# 3. Sorting
numbers.sort()
print("Sorted list:", numbers)


# 4. Search an Element
search = int(input("\nEnter a number to search: "))

if search in numbers:
    print("Element found!")
else:
    print("Element not found!")


# 5. Remove Duplicates
values = [1, 2, 2, 3, 4, 4, 5]

unique_values = list(set(values))

print("Original:", values)
print("Without duplicates:", sorted(unique_values))

print("\nZOHO DAY 3 COMPLETED!")
