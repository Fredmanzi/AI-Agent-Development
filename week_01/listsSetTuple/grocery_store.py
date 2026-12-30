#1. Displays all grocery items with their prices.
#2. Asks the customer to enter an item.
#3. Allows the customer to add multiple items.
#4. Allows the customer to enter q to finish shopping.
#5. Checks whether the item exists in the grocery list.
#6. Adds valid items to the cart.
#7. Calculates the total price.
#8. Prints a receipt with each item and its correct price.
#9. Displays the final total.

#grocery items
items = ("rice", "sugar", "milk", "bread", "eggs") #tuple

#prices
prices = (4.50, 2.00, 1.50, 1.20, 3.00) #tuple

cart = [] #list
total = 0.0
print("---GROCERY MENU-----")
for index,item in enumerate(items):
    print(f"{item}: ${prices[index]}")
print("----------------------------")
while True:
    item = input("enter the grocery item of you choice(q to quit): ").strip().lower()
    if item == "q":
        break
    elif item in items:
        cart.append(item)
        price = prices[items.index(item)]
        total += price
        print(f"Added {item} (${price:.2f})")
    else:
        print("GROCERY not on the menu.")
print("-------RECEIPT-------")
for item in cart:
    price = prices[items.index(item)]
    print(f"{item}  is ${price:.2f} .")
print(f"total ${total:.2f} ")