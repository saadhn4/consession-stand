menu = {"pizza": 3.00, "soda": 2.00, "chips": 1.00, "popcorn": 6.50, "candy": 1.80}

cart = []
total = 0

print("-----MENU-----")

for key, value in menu.items():
    print(f"{key:10}: {value}")

print("--------------")

while True:
    food = input("Select an item (q to exit): ").lower()

    if food == "q":
        break
    elif menu.get(food) is None:
        print("This item is not available")
    else:
        cart.append(food)

print("-----Your order-----")

for item in cart:
    total += menu.get(item)
    print(item, end=" ")

print()
print(f"Your total is ${total:.2f}")
print("---------------------")
