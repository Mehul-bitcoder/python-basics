# chai_order = "Tulsi tea"


# def process_order(order):
#     print(f"Preparing {order}")


# process_order(chai_order)
# print(chai_order)


chai = [1, 2, 3]


def add_chai(cup):
    cup[1] = 25


add_chai(chai)
print(chai)


def make_chai(tea, milk, sugar):
    print(f"Making chai with {tea}, {milk}, and {sugar} sugar.")


make_chai("tea", "whole milk", "2 spoons")  # positional arguments
make_chai(tea="green tea", sugar="1 spoon", milk="no milk")  # keyword arguments


def make_strong_chai(*ingredients, **extras):
    print("Ingredients:", ingredients)
    print("Extras:", extras)


make_strong_chai("tea", "milk", "sugar", spice="cardamom", temperature="hot")


# def chai_order(order=[]):
#     order.append("chai")
#     print(order)


def chai_order(order=None):
    if order is None:
        order = []
    # order.append("chai")
    print(order)


chai_order()
chai_order()
