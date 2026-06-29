flavours = ["Ginger", "Out of Stock", "tulsi", "Discontinued", "Mint"]


for flavour in flavours:
    if flavour == "Out of Stock":
        continue
    if flavour == "Discontinued":
        print(f"item found:{flavour}")
        break
    print(f"item found:{flavour}")

print("out of loop")
