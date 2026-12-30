menu = ("burger", "pizza", "fries", "chicken", "juice")
prices = (5.00, 8.50, 3.00, 6.50, 2.50)

cart = []
total = 0.0

#display menu
print("------------Our Menu-------------")
for index, item in enumerate(menu):
    print(f"{item}: ${prices[index]:.2f}")
print("---------------------------")
print("choose your favorite menu")
print("----------------------------")

while True:
    item = input("enter your favorite item on the menu(Q to quit): ").strip().lower()
    if item.lower() == "q":
        break
    elif item in menu:
        cart.append(item)
        price = prices[menu.index(item)]
        total += price
        print(f"Your order is {item}: ${price:.2f}")
    else:
        print("item not in menu")
print("----------RECEIPT----------")
for item in cart:
    price = prices[menu.index(item)]
    print(f"{item}: ${price:.2f}")
print(f"total ${total:.2f}")

