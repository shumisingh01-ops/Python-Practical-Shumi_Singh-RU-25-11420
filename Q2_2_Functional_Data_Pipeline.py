# Name: YOUR NAME
# Roll Number: YOUR ROLL NUMBER
# Unit: 2 | Question: 2.2
# Functional data pipeline and recursive toolkit

operations = 0

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def fibonacci(n):
    if n <= 0:
        return []
    if n == 1:
        return [0]
    sequence = fibonacci(n - 1)
    sequence.append(sequence[-1] + (sequence[-2] if len(sequence) > 1 else 1))
    return sequence

def recursive_sum(values):
    if not values:
        return 0
    return values[0] + recursive_sum(values[1:])

def greet(name="Student"):
    return "Hello, " + name

def show_details(name, course):
    return f"Name: {name}, Course: {course}"

def square(number):
    return number * number

while True:
    print("\n1. Factorial  2. Fibonacci  3. Recursive list sum")
    print("4. Data pipeline  5. Function arguments  0. Exit")
    choice = input("Choice: ")

    if choice == "0":
        break
    elif choice == "1":
        n = int(input("Enter a non-negative number: "))
        print("Factorial:", factorial(n))
        operations += 1
    elif choice == "2":
        n = int(input("How many Fibonacci terms? "))
        print("Fibonacci:", fibonacci(n))
        operations += 1
    elif choice == "3":
        nums = list(map(int, input("Enter numbers separated by spaces: ").split()))
        print("Sum:", recursive_sum(nums))
        operations += 1
    elif choice == "4":
        nums = list(map(int, input("Enter numbers separated by spaces: ").split()))
        clean = list(filter(lambda x: x >= 0, nums))
        evens = list(filter(lambda x: x % 2 == 0, clean))
        discounted = list(map(lambda x: round(x * 0.90, 2), evens))
        squared = list(map(lambda x: x ** 2, evens))
        print("After removing negatives:", clean)
        print("Even numbers:", evens)
        print("Values after 10% discount:", discounted)
        print("Squared even numbers:", squared)
        operations += 1
    elif choice == "5":
        print(greet())
        print(greet("Aarav"))  # Default argument overridden
        print(show_details(course="Python", name="Aarav"))  # Keyword arguments
        print("Local variable example: name exists only inside the function.")
        operations += 1
    else:
        print("Invalid choice.")

print("Total operations executed:", operations)
