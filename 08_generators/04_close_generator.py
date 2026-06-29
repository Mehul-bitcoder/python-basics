def masala_chai():
    yield "masala chai"
    yield "ginger chai"


def imported_chai():
    yield "matcha chai"
    yield "oolong chai"


def full_menu():
    yield from masala_chai()
    yield from imported_chai()


for chai in full_menu():
    print(chai)


def chai_stall():
    try:
        while True:
            order = yield "Waiting for chai order"
    except:
        pass
        print("chai stall closed!! no more chai")


stall = chai_stall()
print(next(stall))
# stall.close()  # cleanup function
