class ChaiOrder:
    def __init__(self, type_, size):
        self.type = type_
        self.size = size

    def summary(self):
        return f"Order: {self.size} ml of {self.type} chai."


first_order = ChaiOrder("masala", 200)
print(first_order.summary())

second_order = ChaiOrder("ginger", 150)
print(second_order.summary())
