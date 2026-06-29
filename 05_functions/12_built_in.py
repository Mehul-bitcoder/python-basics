def make_chai():
    """Returns a string indicating that chai is ready."""
    return "Chai is ready!"


print(make_chai.__doc__)
print(make_chai.__name__)


def generate_bill(chai=0, samosa=0):
    """
    Generates a bill for the given number of chai and samosa.
    :param chai: Number of chai cups
    :param samosa: Number of samosas
    :return: Total bill amount
    """
    total = (chai * 10) + (samosa * 20)
    return total


help(generate_bill)
