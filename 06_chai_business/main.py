# import recipes.flavours

# print(recipes.flavours.elaichi_chai())
# print(recipes.flavours.ginger_chai())

# from recipes.flavours import elaichi_chai, ginger_chai
# print(elaichi_chai())
# print(ginger_chai())

# Fixed: use direct import since folder name starts with digit, preventing package execution.
from recipes.flavours import elaichi_chai, ginger_chai

print(elaichi_chai())
print(ginger_chai())
