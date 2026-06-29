from functools import wraps


def my_decorator(func):
    @wraps(func)
    def wrapper():
        print("inside deorator, before function call")
        func()
        print("inside deorator, after function call")

    return wrapper


@my_decorator
def greet():
    print("hello world, i know to use python decorators!!!")


greet()
print(greet.__name__)
