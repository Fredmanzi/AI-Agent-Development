#Write a program that:
#1. Displays all available movies and their ticket prices.
#2. Asks the customer to select a movie.
#3. Allows the customer to select multiple movies.
#4. Accepts q to finish booking.
#5. Checks whether the selected movie exists.
#6. Adds valid selections to the cart.
#7. Calculates the total ticket cost.
#8. Displays a receipt with each movie and its price.
#9. Displays the final total.


movies = ("Avatar", "Black Panther", "Spider-Man", "Fast & Furious", "Batman")

prices = (8.00, 7.50, 6.50, 9.00, 7.00)

cart = []
total = 0.0

print("----CINEMA MENU------")
for index,movie in enumerate(movies):
    print(f"{movie}: ${prices[index]:.2f}")
print("-----------------------")

while True:
    movie = input("Enter movie name(Q to quit): ").strip()
    if movie.lower() == "q":
        break
    elif movie in movies:
        cart.append(movie)
        price = prices[movies.index(movie)]
        total += price
        print(f"Added {movie} to your cart.")
    else:
        print(" not on the list.")
print("--------RECEIPT ------")
for movie in cart:
    price = prices[movies.index(movie)]
    print(f" {movie} :${price:.2f}")
print(f"Total ${total:.2f}")