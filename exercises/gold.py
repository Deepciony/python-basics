sell = float(input("Sell price per unit: "))
buy = float(input("Buy price per unit: "))
weight = float(input("Gold weight: "))

print(f"Sell money = {sell * weight}")
print(f"Buy money = {buy * weight}")
print(f"Difference = {abs(sell - buy) * weight}")
