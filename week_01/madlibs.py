#Madlibs game
#word game where you create a story
#by filling in blanks with random words
adjective1 =input("Enter an adjective1: ")
animal1=input("Enter an animal: ")
colour = input("Enter a colour: ")
noun =input("Enter a noun: ")
animal2 = input("Enter another  animal: ")
verb_ing = input("Enter a verb ending in _ing: ")
emotion = input("Enter an emotion: ")
verb = input("Enter a verb: ")
number =input("Enter a number: ")
plural_noun = input("Enter a plural noun: ")
company_name = input("Enter a company name: ")
food = input("Enter a food: ")
animal3 = input("Enter one more  animal: ")
adjective2 = input("Enter another adjective: ")

story = f""" 
The Crazy Day at Work
One Monday morning, I woke up feeling very {adjective1}. I decided to go to work riding my {animal1} instead of taking the bus.

When I arrived at the office, my manager was wearing a {colour} suit and shouting, "Where is my {noun}?"

Suddenly, a {animal2} jumped through the window and started {verb_ing} on the office desk.

Everyone was {emotion}, but I decided to {verb} because I thought it was part of a company training exercise.

After five minutes, the manager gave me {number} {plural_noun} and told me I was the new CEO of {company_name}.

I couldn't believe it! I celebrated by eating {food} and dancing with a {animal3}.

It was the most {adjective2} day of my life!
"""
print(story)