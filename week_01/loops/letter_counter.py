#Ask the user to type a word.
# Use a for loop to print each letter on its own line, and count how many total letters are in the word without using len().
#Hint: Loop directly over the string (for letter in word:) and add 1 to a count = 0 variable each time.
count = 0
word = input("Enter a word: ")
for letter in word:
    print(letter)
    count +=1
print(f"total letters: {count}")
