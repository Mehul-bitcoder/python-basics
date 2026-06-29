class Chai:
    temperature = "hot"
    strength = "strong"


cutting_chai = Chai()

print(f"Cutting chai is usually served {cutting_chai.temperature}.")


cutting_chai.temperature = "cold"
cutting_chai.cup_size = "small"
print(f"After changing, {cutting_chai.temperature}.")
print(f"Class variable remains {Chai.temperature}.")
print(f"cup_size, {cutting_chai.cup_size}.")


del cutting_chai.temperature
del cutting_chai.cup_size
print(f"After deleting instance variable, {cutting_chai.temperature}.")
print(f"After deleting cup_size, {cutting_chai.cup_size}.")
