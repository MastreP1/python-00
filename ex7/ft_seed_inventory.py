def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    if unit == "packets" :
        print(seed_type," seeds: ",quantity," ",unit," available")
    elif unit == "grams":
        print(seed_type," seeds: ",quantity," ",unit," available")
    elif unit == "area":
        print(seed_type," seeds: ",quantity," ",unit," available")
    else:
        print("Unknown unit type")