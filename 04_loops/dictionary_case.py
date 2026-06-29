users = [
    {"id": 1, "total": 150, "coupon": "P20"},
    {"id": 2, "total": 80, "coupon": "P10"},
    {"id": 3, "total": 200, "coupon": "P15"},
]


discounts = {
    "P10": (0.5, 0),
    "P15": (0.7, 0),
    "P20": (0, 20),
}


for user in users:
    percent_off, amount_off = discounts.get(user["coupon"], (0, 0))
    discount = user["total"] * percent_off + amount_off
    print(f"User {user['id']} gets discount of {discount}")
