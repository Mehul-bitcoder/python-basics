def serve_chai():
    chai_type = "masala"
    print(f"Serving a cup of {chai_type} chai")


chai_type = "tulsi"
serve_chai()
print(f"outside scope... serving a cup of {chai_type} chai")


def outer_func():
    chai_order = "lemon"

    def inner_func():
        chai_order = "ginger"
        print(f"Inner: {chai_order}")

    inner_func()
    print(f"Outer: {chai_order}")


chai_order = "tulsi"
outer_func()
print(f"Global: {chai_order}")
