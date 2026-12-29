#ask user to enter number
try:
    number = int(input("Please enter a number: "))

    if number > 0:
        print("The number is positive")
    elif number < 0:
        print("The number is negative")
    else:
        print("The number is zero")


    #check even or odd
    if number % 2 == 0:
        print("The number is even")
    else:
        print("The number is odd")
except ValueError:
    print("Error:Please enter a valid whole number,not text")