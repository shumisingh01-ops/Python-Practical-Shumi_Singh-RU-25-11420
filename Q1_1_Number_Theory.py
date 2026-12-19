# Name: YOUR NAME
# Roll Number: YOUR ROLL NUMBER
# Unit: 1 | Question: 1.1
# Menu-driven number theory and pattern program

import math

while True:
    print("\n--- NUMBER THEORY MENU ---")
    print("1. Prime check and prime factors")
    print("2. Armstrong and palindrome check")
    print("3. GCD and LCM")
    print("4. Numeric pyramid")
    print("5. Future option")
    print("0. Exit")

    choice = input("Enter your choice: ")

    if not choice.isdigit():
        print("Please enter a valid numeric choice.")
        continue

    choice = int(choice)

    if choice == 0:
        print("Program closed.")
        break

    elif choice == 1:
        n = int(input("Enter a positive integer: "))
        if n < 1:
            print("Enter a number greater than zero.")
            continue

        is_prime = n > 1
        factors = []
        temp = n
        divisor = 2

        while divisor <= temp:
            while temp % divisor == 0:
                factors.append(divisor)
                temp //= divisor
            divisor += 1

        if n > 1:
            for i in range(2, int(math.sqrt(n)) + 1):
                if n % i == 0:
                    is_prime = False
                    break
        else:
            is_prime = False

        print("Prime number:", is_prime)
        print("Prime factors:", factors if n > 1 else "Not defined")

    elif choice == 2:
        n = int(input("Enter a non-negative integer: "))
        if n < 0:
            print("Enter a non-negative number.")
            continue

        digits = str(n)
        power = len(digits)
        armstrong_sum = sum(int(d) ** power for d in digits)

        print("Armstrong number:", armstrong_sum == n)
        print("Palindrome number:", digits == digits[::-1])

    elif choice == 3:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        gcd = math.gcd(a, b)
        lcm = abs(a * b) // gcd if gcd != 0 else 0
        print("GCD:", gcd)
        print("LCM:", lcm)

    elif choice == 4:
        rows = int(input("Enter number of rows: "))
        for i in range(1, rows + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    elif choice == 5:
        pass  # Placeholder for a future feature
        print("This option will be added in a future version.")

    else:
        print("Invalid choice. Try again.")
        continue
