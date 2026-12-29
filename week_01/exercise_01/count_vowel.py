sentence =input("enter the sentence: ")
vowel_count = 0
for char in sentence:
    if char in "aeiouAEIOU":
        vowel_count +=1
print(f"vowels in sentence {vowel_count}")