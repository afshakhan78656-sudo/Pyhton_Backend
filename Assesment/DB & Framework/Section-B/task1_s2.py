menu = [
    ("Pizza", 200),
    ("Burger", 100),
    ("Sandwich", 80),
    ("Pasta", 150),
    ("Coffee", 50),
    ("Ice Cream", 60)
]

cart = []

print("----- MENU -----")

for i in range(len(menu)):
    print(i+1, menu[i][0], "-", menu[i][1])

while True:

    choice = input("Enter item number or done: ")

    if choice == "done":
        break

    choice = int(choice)

    if choice >= 1 and choice <= 6:
        cart.append(menu[choice-1])
        print("Item added")
    else:
        print("Invalid choice")


def calculate_total(cart):

    total = 0

    for i in cart:
        total = total + i[1]

    return total


total = calculate_total(cart)

if total > 600:
    rate = 18
elif total > 300:
    rate = 5
else:
    rate = 0

gst = total * rate / 100

final = total + gst

print("\n----- ORDER SUMMARY -----")

for i in cart:
    print(i[0], "-", i[1])

print("Base Total:", total)
print("GST Rate:", rate, "%")
print("GST Amount:", gst)
print("Final Amount:", final)