# function types:
# pure function and impure function
# recursive funtion
# lambda function


# Pure Function
def pure_function(cups):
    return cups


result1 = pure_function(2)
print(result1)  # Output: 2


# Impure Function
total_cups = 0


# not recommended
def impure_function(cups):
    global total_cups
    total_cups += cups
    return total_cups


result2 = impure_function(2)
print(result2)  # Output: 2


# Recursive Function
def recursive_function(cups):
    print("Cups value at start:", cups)
    if cups <= 0:
        print("All done!")
        return
    print(f"Preparing cup {cups}")
    return recursive_function(cups - 1)


recursive_function(2)


chai_types = ["Masala", "Ginger", "Cardamom", "Kadak", "light"]

strong_chai = list(filter(lambda chai: chai != "Kadak" and chai != "light", chai_types))
print("strong_chai", strong_chai)  # Output: ['Kadak']
