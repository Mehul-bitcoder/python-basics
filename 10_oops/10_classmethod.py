class ChaiOrder:

    def __init__(self, tea_type, sweetness, size):
        self.tea_type = tea_type
        self.sweetness = sweetness
        self.size = size

    @classmethod
    def from_dict(cls, order_data):
        return cls(order_data["tea_type"], order_data["sweetness"], order_data["size"])

    @classmethod
    def from_str(cls, order_string):
        tea_type, sweetness, size = order_string.split(",")
        return cls(tea_type, sweetness, size)

    def summary(self):
        return (
            f"Order: {self.size} {self.tea_type} chai with {self.sweetness} sweetness."
        )


class ChaiUtils:
    @staticmethod
    def is_valid_size(size):
        return size in ["small", "medium", "large"]


order1 = ChaiOrder.from_dict(
    {"tea_type": "masala", "sweetness": "low", "size": "small"}
)

order2 = ChaiOrder.from_str("Green,low,large")

order3 = ChaiOrder("ginger", "low", "medium")

print(order1.summary())

print(ChaiUtils.is_valid_size("medium"))

print(order1.__dict__)
print(order2.__dict__)
print(order3.__dict__)
