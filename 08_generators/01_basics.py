def serve_chai():
    yield "masala chai"
    yield "ginger chai"
    yield "elaichi chai"


chai_list = serve_chai()

for chai in chai_list:
    print(f"Serving {chai}")


def get_chai_list():
    return ["masala chai", "ginger chai", "elaichi chai"]


def get_chai_generator():
    yield "masala chai"
    yield "ginger chai"
    yield "elaichi chai"


print("Using List:", get_chai_list())

chai = get_chai_generator()
# print(chai) => only shows generator object reference
print(next(chai))  # Serving masala chai
print(next(chai))  # Serving ginger chai
print(next(chai))  # Serving elaichi chai
# print(next(chai))  # StopIteration Error
