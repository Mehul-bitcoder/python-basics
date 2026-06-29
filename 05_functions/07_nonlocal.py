# Demonstration of nonlocal keyword in Python
# The nonlocal keyword is used to refer to variables in the nearest enclosing scope that is not global.


def update_order():
    chai_type = "Elaichi"

    def kitchen():
        nonlocal chai_type
        chai_type = "kesar"

    kitchen()
    print("after kitchen update", chai_type)


update_order()
