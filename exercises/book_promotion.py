# Buy three books, the cheapest one is free.
prices = [int(input(f"Book{i} Price:")) for i in range(1, 4)]
total = sum(prices)
cheapest = min(prices)

print(f"Summary:{total}")
print(f"Min Price:{cheapest}")
print(f"Real Price:{total - cheapest}")
