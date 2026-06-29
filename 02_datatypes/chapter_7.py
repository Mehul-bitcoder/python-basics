ingredients = ["water", "tea leaves", "sugar", "milk"]
ingredients.append("honey")
print("Ingredients:", ingredients)

ingredients.remove("sugar")
print("Ingredients after removing sugar:", ingredients)


spice_options = ["cinnamon", "cardamom", "ginger"]
chai_ingredients = ["water", "tea leaves", "milk"]
chai_ingredients.extend(spice_options)
print("Chai ingredients with spices:", chai_ingredients)
chai_ingredients.insert(2, "sugar")
print(f"Chai ingredients after adding sugar at index 2: {chai_ingredients}")

last_ingredient = chai_ingredients.pop()
print(f"Removed last ingredient: {last_ingredient}")
print("Final chai ingredients:", chai_ingredients)

# reverse the list
chai_ingredients.reverse()
print("Reversed chai ingredients:", chai_ingredients)

# sort the list
chai_ingredients.sort()
print("Sorted chai ingredients:", chai_ingredients)


# fint the max number in a list
numbers = [42, 7, 19, 73, 3]
print("Maximum number in the list:", max(numbers))
print("Minimum number in the list:", min(numbers))


base_liquids = ["water", "milk"]
extra_flavors = ["ginger", "saffron"]
all_ingredients = base_liquids + extra_flavors
print("All ingredients combined:", all_ingredients)


strong_tea = ["black tea", "water"] * 3
print("Strong tea ingredients:", strong_tea)


raw_spice_data = bytearray(b"CINNAMON")
raw_spice_data = raw_spice_data.replace(b"CINNA", b"CARDA")
print("Raw spice data:", raw_spice_data)
