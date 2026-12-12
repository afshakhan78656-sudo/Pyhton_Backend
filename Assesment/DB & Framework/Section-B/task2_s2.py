import random

menu = {
    "Pizza": {"price": 250, "category": "Main"},
    "Burger": {"price": 120, "category": "Main"},
    "Soup": {"price": 100, "category": "Starter"},
    "Fries": {"price": 80, "category": "Starter"},
    "Ice Cream": {"price": 90, "category": "Dessert"},
    "Coffee": {"price": 110, "category": "Beverage"}
}

budget = int(input("Enter your budget: "))


# 1. Budget Picks

print("\n--- Budget Picks ---")

for item in menu:
    price = menu[item]["price"]

    if price <= budget:
        print(item, "-", price)


# 2. Chef's Pick

print("\n--- Chef's Pick ---")

chef_pick = random.choice(list(menu.keys()))

print("Today's Special:", chef_pick)
print("Price:", menu[chef_pick]["price"])


# 3. Category Wise Menu

print("\n--- Category Wise Menu ---")

category = {}

for item in menu:

    cat = menu[item]["category"]

    if cat not in category:
        category[cat] = []

    category[cat].append(item)


for cat in category:

    total = 0

    print("\nCategory:", cat)

    for item in category[cat]:

        price = menu[item]["price"]

        print(item, "-", price)

        total = total + price

    average = total / len(category[cat])

    print("Average Price:", round(average, 2))