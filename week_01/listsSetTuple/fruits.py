#Lists = [] ordered and changeable. duplicates OK
#set = {} unordered and immutable, but Add/Remove OK .No duplicates
#Tuple = () ordered and unchangeable . Duplicates OK .FASTER
#fruits = ["apple", "banana", "orange", "mango", "grape"]
#fruits ={"apple", "banana", "orange", "mango", "grape","coconut","banana"}
fruits = ("apple", "banana", "cherry","banana")

#}
#print(fruits)
print("apple" in fruits)
print(fruits.count("banana"))
#fruits.insert(5,"lemon")
#fruits.reverse()
for fruit in fruits:
    print(fruit)

