tea_prices = {
    "masala chai": 30,
    "ginger chai": 25,
    "elaichi chai": 35,
    "lemon tea": 20,
    "peach tea": 40,
}

print(tea_prices.items())


tea_prices_usd = {tea: price / 80 for tea, price in tea_prices.items()}
print(tea_prices_usd)  # {'masala chai': 0.375, 'ginger chai': 0.
