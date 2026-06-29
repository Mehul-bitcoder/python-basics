snack = input("What snack would you like to eat? ").lower()

print(f"user said: {snack}")


if snack == "chips" or snack == "fries":
    print(f"You selected {snack}. Enjoy your crispy snack!")
else:
    print(f"{snack} is not available. Please choose chips or fries.")
