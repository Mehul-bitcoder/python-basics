names = [
    "mehul",
    "dhruv",
    "roshan",
    "shubham",
]
bills = [50, 70, 80, 55, 60]

for name, amount in zip(names, bills):
    print(f"{name} paid {amount} rupees")
    pass
