coffee_price = 3
pastry_price = 2.5

name = input("Enter your name: ")
coffee_quantity = int(input("Enter quantity of coffee: "))
pastry_quantity = int(input("Enter quantity of pastry: "))

total_coffee_cost = coffee_quantity * coffee_price
total_pastry_cost = pastry_price * pastry_price

grand_total = total_coffee_cost + total_pastry_cost

print(f"Hello {name} your total bill is ${grand_total}!")