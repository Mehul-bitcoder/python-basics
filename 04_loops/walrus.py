# value = 13
# remainder = value % 5
# if remainder:
#     print(f"Not divisble , remainder is {remainder}")


value = 13
if remainder := value % 5:
    print(f"Not divisble , remainder is {remainder}")


available_cup_sizes = [
    "small",
    "medium",
    "large",
]


if (
    requested_size := input("Enter cup size (small, medium, large): ")
) in available_cup_sizes:
    print(f"Preparing {requested_size} cup of coffee")
else:
    print(f"Sorry, we don't have that size available.")

flavours = ["masala", "ginger", "lemone", "tulsi"]


while (
    flavour := input("Enter flavour (masala, ginger, lemone, tulsi): ")
) not in flavours:
    print(f"Sorry, we don't have that {flavour} available.")

print(f"Preparing {flavour} tea")
