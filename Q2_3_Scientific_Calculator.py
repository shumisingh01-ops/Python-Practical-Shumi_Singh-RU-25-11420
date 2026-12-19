# Name: YOUR NAME
# Roll Number: YOUR ROLL NUMBER
# Unit: 2 | Question: 2.3
# Fault-tolerant scientific calculator

import math

class NegativeSqrtError(Exception):
    pass

history = []

while True:
    print("\n--- SCIENTIFIC CALCULATOR ---")
    print("1.Add 2.Subtract 3.Multiply 4.Divide 5.Power")
    print("6.Square root 7.Logarithm 8.Sine 9.Cosine 0.Exit")
    choice = input("Choose operation: ")

    if choice == "0":
        break

    try:
        if choice in ["1", "2", "3", "4", "5"]:
            a = float(input("First number: "))
            b = float(input("Second number: "))
            if choice == "1":
                result = a + b
                symbol = "+"
            elif choice == "2":
                result = a - b
                symbol = "-"
            elif choice == "3":
                result = a * b
                symbol = "*"
            elif choice == "4":
                result = a / b
                symbol = "/"
            else:
                result = a ** b
                symbol = "**"
            expression = f"{a} {symbol} {b} = {result}"

        elif choice == "6":
            a = float(input("Enter number: "))
            if a < 0:
                raise NegativeSqrtError("Square root of a negative number is not real.")
            result = math.sqrt(a)
            expression = f"sqrt({a}) = {result}"

        elif choice == "7":
            a = float(input("Enter number (greater than 0): "))
            result = math.log(a)
            expression = f"log({a}) = {result}"

        elif choice == "8":
            a = float(input("Enter angle in degrees: "))
            result = math.sin(math.radians(a))
            expression = f"sin({a}) = {result}"

        elif choice == "9":
            a = float(input("Enter angle in degrees: "))
            result = math.cos(math.radians(a))
            expression = f"cos({a}) = {result}"
        else:
            print("Invalid choice.")
            continue

    except ValueError:
        print("Error: Please enter valid numeric input.")
    except ZeroDivisionError:
        print("Error: Division by zero is not allowed.")
    except OverflowError:
        print("Error: Result is too large.")
    except NegativeSqrtError as error:
        print("Error:", error)
    except (ValueError, ) as error:
        print("Math error:", error)
    else:
        print("Result:", result)
        history.append(expression)
    finally:
        print("Calculation attempt completed.")

print("\n--- VALID CALCULATION HISTORY ---")
for item in history:
    print(item)
