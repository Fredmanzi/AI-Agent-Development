#Use a while loop to add up all the numbers from 1 to 10 (1 + 2 + 3 + ... + 10)
# and print the final result (55)
#Hint: You will need two variables before the loop: count = 1 and total = 0



total = 0  # 1. Start result at 0

# while count <= 10:  # 3. Include 10 (or use number != 11)
#  total += count
#  count += 1      # 2. Increase number by 1 each time

#print(total)        # 4. Un-indent to print only the final answer (55)

for num in range(1, 11):
    total += num
print(total)
