from functools import wraps


def logger(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"🚀 calling: {func.__name__}")
        result = func(*args, **kwargs)
        print(f"🚀 finised: {func.__name__}")
        return result

    return wrapper


@logger
def brew_chai(type, milk="no"):
    print(f"brewing a cup of {type} chai with {milk} milk")


brew_chai("masala", milk="yes")
