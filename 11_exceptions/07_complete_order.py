class InvalidChaiError(Exception):
    """Custom exception for invalid chai orders."""

    pass


def bill(chai_type, quantity):
    chai_menu = {"masala": 150, "ginger": 120, "cardamom": 130}
    try:
        if chai_type not in chai_menu:
            raise InvalidChaiError(f"chai is not available in the menu.")
        if not isinstance(quantity, int) or quantity <= 0:
            raise TypeError("Quantity must be a positive integer.")
        total_cost = chai_menu[chai_type] * quantity
        print(f"Total cost for {quantity} cups of {chai_type} chai(s): {total_cost}")
    except Exception as e:
        print(f"Error processing order: {e}")
    finally:
        print("Thank you for ordering from our chai shop.")


bill("masala", "2")
# bill("saffron", 2)
