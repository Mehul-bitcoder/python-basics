from functools import wraps


def require_admin(func):
    @wraps(func)
    def wrapper(user_role):
        if user_role != "admin":
            print("❌ Access denied: Admins only!")
            return None
        return func(user_role)

    return wrapper


@require_admin
def access_sensitive_data(user_role):
    print("🔐 Accessing sensitive data...")


access_sensitive_data("guest")
access_sensitive_data("admin")
