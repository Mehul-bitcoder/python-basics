essential_spices = {"cinnamon", "cardamom", "cloves"}
opitonal_spices = {"ginger", "nutmeg", "cinnamon"}

all_spices = essential_spices | opitonal_spices
print("All spices (union):", all_spices)


common_spices = essential_spices & opitonal_spices
print("Common spices (intersection):", common_spices)

only_essential = essential_spices - opitonal_spices
print("Only essential spices (difference):", only_essential)

print(f"Is 'cardamom' an essential spice? {'cardamom' in essential_spices}")
