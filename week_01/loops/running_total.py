#Ask the user to enter numbers to add together.
# Keep adding each number to a total until the user enters 0 to stop,
# then print the final sum.

total = 0
number = int(input("Enter a number (0 to stop): "))

while number != 0:
    total += number
    number = int(input("Enter a number (0 to stop): "))

print(f"Final total: {total}")
