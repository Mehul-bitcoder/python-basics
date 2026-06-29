class A:
    label = "A: normal blend"


class B(A):
    label = "B: masala blend"


class C(A):
    label = "C: tulsi blend"


class D(B, C):
    pass


cup = D()
print(cup.label)


class A:
    def show(self):
        print("A")


class B(A):
    def show(self):
        print("B")
        super().show()


class C(A):
    def show(self):
        print("C")
        super().show()


class D(B, C):
    def show(self):
        print("D")
        super().show()


D().show()
