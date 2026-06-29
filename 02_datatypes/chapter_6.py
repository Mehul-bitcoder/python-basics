spices = ("cardamom", "cinnamon", "clove", "ginger", "nutmeg")
print("All spices:", spices.count(2))
# unpacking
(spice1, spice2, *other_spices) = spices
print("First spice:", spice1)
print("Second spice:", spice2)

# Extended unpacking:
print("Other spices:", other_spices)

# packing
ginger_ratio, cardmamom_ratio = 2, 1
print("Ginger to Cardamom ratio:", ginger_ratio, cardmamom_ratio)
ginger_ratio, cardmamom_ratio = cardmamom_ratio, ginger_ratio
print("After swapping - Ginger to Cardamom ratio:", ginger_ratio, cardmamom_ratio)

print(f"is turmeric in spices? { 'cardamom' in spices}")
