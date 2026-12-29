#Ask the user to enter a number between 1 and 10.
#Keep asking them as long as the number is less than 1 or greater than 10.
# Once they enter a valid number, print "Thank you!"


number = int(input("enter number between 1 and 10: "))

while number < 1 or number > 10:
    print("Please enter a number between 1 and 10")
    number = int(input("enter number between 1 and 10: "))
print("Thank you for using this program")