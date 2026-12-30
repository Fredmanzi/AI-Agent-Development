#Build a program that displays a menu of snacks and prices,
# lets a user add items to their cart until they quit,
# and prints an itemized receipt with the total cost.

items = ("popcorn", "soda", "candy", "nachos", "water")
prices = (6.00, 3.50, 2.75, 5.25, 2.00)
cart = []
total = 0.0

print("--------- MENU ----------")
for index, item in enumerate(items):
    print(f"{item}: ${prices[index]:.2f}")
print("-------------------------")

while True:
    item = input("Enter item to buy (q to quit): ").strip().lower()
    if item == "q":
        break
    elif item in items:
        cart.append(item)
        price = prices[items.index(item)]
        total += price
        print(f"Added {item} (${price:.2f}) to your cart.")
    else:
        print("Item not on the menu.")

print("------ YOUR RECEIPT -----")
for item in cart:
    print(item)
print("-------------------------")
print(f"Your total is ${total:.2f}")





