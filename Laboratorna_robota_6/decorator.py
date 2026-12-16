from functools import wraps


def notify_about_start(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f'Увага, функція "{func.__name__}" працює!')
        return func(*args, **kwargs)

    return wrapper
