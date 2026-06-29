class BaseChai:
    def __init__(self, type_):
        self.type = type_

    def prepare(self):
        return f"Preparing {self.type} chai...."


class MasalaChai(BaseChai):

    def somemethod(self):
        return self.prepare()

    def add_spices(self):
        return "Adding cardamom, ginger, and cloves."


masala_chai = MasalaChai("kawa")
# print(masala_chai.somemethod())
# # print(masala_chai.prepare())
# print(masala_chai.add_spices())

# composition


class ChaiShop:
    chai_cls = BaseChai

    def __init__(self):
        self.chai = self.chai_cls("regular")  # same as self.chai = BaseChai("regular")

    def serve(self):
        print(self.chai.prepare())
        print(f"serving {self.chai.type} chai in the shop")


class FancyChaiShop(ChaiShop):
    chai_cls = MasalaChai


shop = ChaiShop()
shop.serve()

fancy = FancyChaiShop()
fancy.serve()

print(fancy.chai.add_spices())
