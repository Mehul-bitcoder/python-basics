class OutOfIngredientsError(Exception):
    """Custom exception raised when ingredients are out of stock."""

    pass


def prepare_chai(milk, sugar):
    if milk <= 0 or sugar <= 0:
        raise OutOfIngredientsError("Cannot prepare chai: Out of ingredients.")
    return "Chai is prepared!"


print(prepare_chai(0, 50))
