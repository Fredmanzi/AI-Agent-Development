#program to ask user number and check
#whether number is positive,negative or zero
#check whether even or odd.
#print number multiplication table

#ask user a number
number = int(input("Enter a number: "))

#check whether number is positive of negative or zero
if number > 0:
    print("Number is positive")
elif number < 0:
    print("Number is negative")
else:
    print("Number is zero")

#check whether number is even or odd

if number % 2 == 0:
    print("Number is even")
else:
    print("Number is odd")

#print number multiplication table

for i in range(1,13):
    print(f"{number} x {i} = {i*number}")

