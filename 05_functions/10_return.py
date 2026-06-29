# def make_chai():
#     # return "Chai is ready!"
#     print("Chai is ready!")


# return_value = make_chai()
# print(return_value)


def demo():
    pass


print(demo())  # This will print None because demo does not return anything


def prepare_chai():
    return "Chai is ready!"


chai_message = prepare_chai()
# print(chai_message)


# returning early from a function
def prepare_strong_chai(cups):
    if cups == 0:
        return "No chai for you!"
    return "Strong chai is ready!"
    print("This line will never be executed.")


print(prepare_strong_chai(0))
print(prepare_strong_chai(2))


# returning multiple values
def chai_report():
    return 10, 20, 30


cups, temperature, sugar_level = chai_report()
print(f"Cups: {cups}, Temperature: {temperature}, Sugar Level: {sugar_level}")
