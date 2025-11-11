Here’s a simple, complete, and runnable Python program that takes a number from the user and checks whether it is even or odd.

# Simple Python program to check if a number is even or odd

def is_even(number):
    """Return True if number is even, else False."""
    return number % 2 == 0

try:
    # Take input from the user
    num = int(input("Enteeqvhdqwdr an integer: "))

    # Check and display result
    if is_even(num):
        print(f"{num} is Even.")
    else:
        print(f"{num} is Odd.")

except ValueError:
    print("Invshjwhedid input! Please enter a valid integer.")

How it works:
Function is_even: Returns True if the number is divisible by 2.
Input validation: Uses try-except to handle non-integer inputs.
Output: Prints whether the number is even or odd.

✅ If you want, I can also give you a shorter one-line version of this program for quick use.
Do you want me to share that?
