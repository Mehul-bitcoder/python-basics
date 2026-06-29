chai_menu = {"masala": 150, "ginger": 120, "cardamom": 130}

try:
    chai_menu["saffron"]  # KeyError
except KeyError:
    print(f"The requested chai type is not available in the menu.")
