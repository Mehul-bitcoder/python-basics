favourite_tea = [
    "masala chai",
    "ginger chai",
    "elaichi chai",
    "lemon tea",
    "peach tea",
    "masala chai",
]

unique_favourite_tea = {tea for tea in favourite_tea}
# print(
#     unique_favourite_tea
# )  # {'lemon tea', 'masala chai', 'peach tea', 'elaichi chai', 'ginger chai'}


recipes = {
    "masala chai": ["ginger", "cardamom", "clove"],
    "Elaichi chai": ["tea", "milk", "sugar", "ginger"],
    "masala chai": ["ginger", "black pepper", "clove"],
}

print(recipes)  # dict_values([['ginger', 'black pepper', 'clove'], ['tea', 'milk', 'sugar', 'ginger']])

unique_recipes = {spice for ingredients in recipes.values() for spice in ingredients}
print(unique_recipes)
