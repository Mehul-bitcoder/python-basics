import sys
from decimal import Decimal

is_boiling = True
stir_count = 5
total_ingredients = is_boiling + stir_count
print("Total ingredients (boolean + integer):", total_ingredients)


sugar_present = 0
print(f"is sugar present: {bool(sugar_present)}")

water_hot = True
tea_added = True
can_serve_tea = water_hot and tea_added
print(f"Can serve tea: {can_serve_tea}")


ideal_temperature_celsius = 95.50
current_temperature_celsius = 95.4999999999999999999999999
temperature_difference = ideal_temperature_celsius - current_temperature_celsius
print(
    f"Temperature difference: {ideal_temperature_celsius - current_temperature_celsius} Celsius"
)

print(sys.float_info)

val = 1 / 7
val2 = Decimal(1) / Decimal(7)
print("val", val)
print("val2", val2)
