apple_price = 0.5
banana_price = 0.8

apple_quantity = int(input("Enter quantity of apples: "))
banana_quantity = int(input("Enter quantity of bananas: "))
total_apple_cost = apple_quantity * apple_price
total_banana_cost = banana_quantity * banana_price 
grand_total = total_apple_cost + total_banana_cost
print(f"Your total grocery bill is: ${grand_total}")