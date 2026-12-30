#Write a Python program that:
#1. Displays all student marks.
#2. Calculates the total marks.
#3. Calculates the average marks.
#4. Finds the highest mark.
#5. Finds the lowest mark.
#6. Counts how many students passed (50 or above).
#7. Counts how many students failed (below 50)
#from week_01.loops.letter_counter import count

marks = [65, 40, 78, 90, 35, 55, 82, 48]

print("----- STUDENT MARKS ------")

for mark in marks:
    print(mark)

total = sum(marks)
average = total / len(marks)
highest = max(marks)
lowest = min(marks)

print("TOTAL MARKS:", total)
print("AVERAGE MARKS:", average)
print("HIGHEST MARK:", highest)
print("LOWEST MARK:", lowest)

passed = 0
failed = 0

for mark in marks:
    if mark >= 50:
        passed += 1
    else:
        failed += 1

print(f"Students passed: {passed}")
print(f"Students failed: {failed}")