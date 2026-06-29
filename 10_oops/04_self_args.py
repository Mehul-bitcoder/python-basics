class ChaiCup:
    size = 150  # in ml

    def description(self):
        return f"This chai cup holds {self.size} ml of chai."


small_cup = ChaiCup()
# Uses instance to call method
# print(small_cup.description())
print(ChaiCup.description(small_cup))  # Uses instance to call method


large_cup = ChaiCup()
large_cup.size = 300  # Shadowing class variable with instance variable
# print(large_cup.description())  # Uses instance to call method
print(ChaiCup.description(large_cup))  # Uses instance to call method
