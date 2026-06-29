cup_size = input("choose your cup size (small, medium, large): ").lower()


if cup_size == "small":
    print(f"Price is 10 rupees")
elif cup_size == "medium":
    print(f"Price is 15 rupees")
elif cup_size == "large":
    print(f"Price is 20 rupees")
else:
    print(f"unknown cup size ")
