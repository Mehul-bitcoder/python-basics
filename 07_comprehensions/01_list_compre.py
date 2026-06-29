menu = [
    "masala chai",
    "ginger chai",
    "Iced lemon tea",
    "elaichi chai",
    "Iced peach tea",
]


iced_tea = [item for item in menu if "Iced" in item]

# The above line is equivalent to the following code:

# iced_tea = []
# for item in menu:
#     if "Iced" in item:
#         iced_tea.append(item) 


print(iced_tea)  # ['Iced lemon tea', 'Iced peach tea']
