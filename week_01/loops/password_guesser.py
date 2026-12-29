# The Challenge: Password & Username Login
# Ask the user for both inputs before the loop starts.
# Use a while loop with or to keep looping as long as either the username is wrong or the password is wrong.
# Inside the loop, print "Access denied. Try again." and ask for both inputs again.
# Once both match, exit the loop and print "Welcome, admin!"

username = input("enter the username: ")
password = input("enter the password: ")

while username !="admin" or password !="python123":
    print("Access denied. Try again.")
    username = input("enter the username ")
    password = input("enter the password ")

print("Welcome,admin")