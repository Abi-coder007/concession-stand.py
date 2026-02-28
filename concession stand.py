menu = {"pizza": 3.00,
        "burger": 2.00,
        "soda": 4.00,
        "popcorn": 3.00,
        "rice": 6.00}
cart = []
total = 0
print("---------- MENU ----------")
for key, value in menu.items():
    print(f"{key}: ${value:.2f}")
print("--------------------------")

while True:
    food = input("What would you like to order?")
    if food == "q":
        break
    elif menu.get(food) is not None:
        cart.append(food)

for food in cart:
    total += menu.get(food)
    print(food, end=" ")

print()
print(f"Total: ${total:.2f}")

'''
o/p
---------- MENU ----------
pizza: $3.00
burger: $2.00
soda: $4.00
popcorn: $3.00
rice: $6.00
--------------------------
What would you like to order?pizza
What would you like to order?burger
What would you like to order?soda
What would you like to order?q
pizza burger soda 
Total: $9.00
'''


