#Write a program that:
#1. Displays all available data bundles and their prices.
#2. Asks the customer to select a bundle.
#3. Allows multiple purchases.
#4. Accepts q to finish.
#5. Checks whether the selected bundle exists.
#6. Adds valid selections to the cart.
#7. Calculates the total amount.
#8. Prints a receipt showing each bundle and its price.
#9. Displays the final amount to pay

bundles = ("100MB", "500MB", "1GB", "2GB", "5GB")

prices = (500, 1000, 2000, 3500, 7000)

cart = []
total = 0
print("------DATA BUNDLES-----")
for index,bundle in enumerate(bundles):
    print(f"{bundle}: {prices[index]} RWF")
print("-----------------------")

while True:
    bundle = input("Select bundle (q to quit): ").strip()
    if bundle.lower() == "q":
        break
    elif bundle in bundles:
        cart.append(bundle)
        price = prices[bundles.index(bundle)]
        total += price
        print(f"Added {bundle}: {price} RWF.")
    else:
        print(f"{bundle} is not available.")
print("------PURCHASE RECEIPT-----")
for bundle in cart:
    price = prices[bundles.index(bundle)]
    print(f"{bundle}: {price} RWF")
print(f"total: {total} RWF")