def process_order(item, quantity):
    try:
        price = {"masala": 50}[item]
        cost = price * quantity
        print(f"Total cost for {quantity} {item} chai(s): {cost}")
    except KeyError:
        print(f"Sorry, we do not have {item} chai on the menu.")
    except TypeError:
        print("Quantity must be a number.")


process_order("masala", 3)

process_order("masala", None)
