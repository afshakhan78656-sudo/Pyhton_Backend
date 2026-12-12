cart = [("Pizza", 250),("Burger", 120),("Sandwich", 180),("Pasta", 200),("Fries", 100),("Paneer Tikka", 220)]

count = 0
subtotal = 0

for i,j in cart:
    if j > 150:
        print(i, j)
        count = count + 1
        subtotal = subtotal + j

print("Total Items:", count)
print("Subtotal:", subtotal)