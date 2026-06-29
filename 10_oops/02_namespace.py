class Chai:
    origin = "India"


print(Chai.origin)  # Accessing class variable without creating an instance


Chai.is_hot = True  # Dynamically adding a new class variable
print(Chai.is_hot)  # Accessing the newly added class variable


# create object from class chai
masala_chai = Chai()
print(
    f"Masala chai is from {masala_chai.origin}"
)  # Accessing class variable through an instance
print(
    f"Is Masala chai hot? {masala_chai.is_hot}"
)  # Accessing dynamically added class variable through an instance


masala_chai.is_hot = False  # Creating an instance variable with the same name
print(f"Is Masala chai hot now? {masala_chai.is_hot}")
print(f"Is chai hot in general? {Chai.is_hot}")  # Class variable remains unchanged
