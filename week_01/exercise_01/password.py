# Write a program that asks the user to enter a password and checks the following:
# 1. At least 8 characters.
# 2. Contains at least one digit.
# 3. Contains at least one uppercase letter.
# 4. Contains at least one lowercase letter.

password = input("enter the password: ")
isdigit = False
isUpper = False
isLower = False

hasEightChar = len(password) >= 8

for char in password:
    if char.isdigit():
        isdigit = True
    if char.isupper():
        isUpper = True
    if char.islower():
        isLower = True
if isdigit and isUpper and isLower and hasEightChar:
    print("Password is valid")
else:
    print("Password is not valid")
    if not isdigit:
        print("Password must contain digits")
    if not isUpper:
        print("Password must contain uppercase letters")
    if not isLower:
        print("Password must contain lowercase letters")
    if not hasEightChar:
        print("Password must contain eight characters")








