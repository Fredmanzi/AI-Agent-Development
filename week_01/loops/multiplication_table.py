#Ask the user for a number (e.g., 4).
# Use a for loop to print its multiplication table from 1 to 10 (e.g., 4 x 1 = 4, 4 x 2 = 8, up to 4 x 10 = 40).
#Hint: Loop i through range(1, 11) and multiply num * i inside an f-string

number = int(input("Enter a number: "))

for i in range(1, 11):
    print(f"{number} x {i} = {number * i}")