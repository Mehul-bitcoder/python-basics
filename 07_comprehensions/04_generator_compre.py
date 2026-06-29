daily_sales = [
    5,
    10,
    12,
    3,
    7,
    9,
    15,
    1,
    4,
]


total_sales = sum(sale for sale in daily_sales if sale >= 5)

print(total_sales)  # This will print the generator object
