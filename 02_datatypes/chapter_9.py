chai_order = dict(type="Masala Tea", size="Large", sugar=3)
print(f"chai order {chai_order}")


chai_recipe = {}
chai_recipe["base"] = "black tea"
chai_recipe["liquid"] = "milk"

print(f"recipe base: {chai_recipe['base']}")
# print(f"recipe base: {chai_recipe.get('base')}")

del chai_recipe["liquid"]
print(f"recipe after deletion: {chai_recipe}")


# membership
print(f"is sugar in chai order: {'sugar' in chai_order}")

chai_order = dict(type="Ginger Tea", size="Medium", sugar=1)


# print(f"order keys : {chai_order.keys()}")
# print(f"order values : {chai_order.values()}")
# print(f"order items : {chai_order.items()}")

last_item = chai_order.popitem()
print(f"last item: {last_item}")


print(f"before update chai recipes {chai_recipe}")
extra_spices = {"cardamom": "crushed", "ginger": "sliced"}
chai_recipe.update(extra_spices)
print(f"new chai recipes {chai_recipe}")


customer_note = chai_order.get("size", "NO Note")
print(f"chai size is : {customer_note}")
