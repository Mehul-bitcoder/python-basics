def add_vat(amount, vat_rate):
    return amount * (100 + vat_rate) / 100


# total_price = add_vat(500, 5)
# print(f"Total price including VAT is: {total_price}")


for item_price in [100, 200, 300]:
    print(f"Item price before VAT: {item_price}")
    print(f"Price including VAT: {add_vat(item_price, 5)}")
