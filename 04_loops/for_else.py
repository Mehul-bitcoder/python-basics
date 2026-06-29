names = [("mehul", 50), ("dhruv", 70), ("roshan", 73), ("shubham", 55)]


for name, amount in names:
    if amount > 75:
        print(f"{name} has paid more than 75 rupees.")
        break
else:
    print("No one has paid more than 75 rupees.")
