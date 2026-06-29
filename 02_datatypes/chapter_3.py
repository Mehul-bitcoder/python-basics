# Integer
green_tea_grams = 10
ginger_grams = 5
total_grams = green_tea_grams + ginger_grams
print("Total grams of ingredients:", total_grams)

only_green_tea = total_grams - ginger_grams
print("Only green tea grams:", only_green_tea)


milk_in_litres = 1
servings = 4
milk_per_serving = milk_in_litres / servings
print("Milk per serving in litres:", milk_per_serving)

total_tea_bags = 14
pots = 3
tea_bags_per_pot = total_tea_bags // pots
print("Tea bags per pot (integer division):", tea_bags_per_pot)

total_cardamom_seeds = 26
cardamom_seeds_per_cup = 4
remaining_seeds = total_cardamom_seeds % cardamom_seeds_per_cup
print("Remaining cardamom seeds after making cups:", remaining_seeds)

base_flavour = 3
scale_flavour_value = 3
enhance_flavour_value = base_flavour**scale_flavour_value
print(f"enhanced tea flower {enhance_flavour_value}")


total_tea_leaves_harvested = 1_000_000
print("Total tea leaves harvested:", total_tea_leaves_harvested)
