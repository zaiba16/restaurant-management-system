# Simple Restaurant Management System

menu = {
    "Burger": 120,
    "Pizza": 250,
    "Pasta": 180,
    "Coffee": 80,
    "Tea": 40
}

order = {}

print("🍽️ Welcome to Our Restaurant 🍽️")
print("\nMenu:")
for item, price in menu.items():
    print(f"{item}: ₹{price}")

while True:
    choice = input("\nEnter item name to order (or 'done' to finish): ").title()

    if choice == "Done":
        break

    if choice in menu:
        qty = int(input(f"Enter quantity of {choice}: "))
        order[choice] = order.get(choice, 0) + qty
        print(f"{choice} added to order.")
    else:
        print("Item not available!")

print("\n🧾 Bill Summary:")
total = 0
for item, qty in order.items():
    price = menu[item] * qty
    total += price
    print(f"{item} x {qty} = ₹{price}")

print(f"\nTotal Amount: ₹{total}")
print("Thank you! Visit again 😊")
