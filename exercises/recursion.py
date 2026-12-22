def power_tower(n):
    """n ** (n-1) ** ... ** 1"""
    return n ** power_tower(n - 1) if n >= 1 else 1


def depreciate(value, rate, years):
    """Value left after losing `rate` of itself every year."""
    return value if years <= 0 else depreciate(value * (1 - rate), rate, years - 1)


if __name__ == "__main__":
    for n in range(1, 4):
        print(f"power_tower({n}) = {power_tower(n)}")
    for year in range(1, 5):
        print(f"year {year}: {depreciate(100, 0.10, year):.2f}")
