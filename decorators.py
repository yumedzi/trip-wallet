"""Small decorators that print what a function does."""
import time

def log_call(func):
    """Print the call and its result."""
    def wrapper(*args, **kwargs):
        print(f'calling {func.__name__}{args}')
        result = func(*args, **kwargs)
        print(f'{func.__name__} returned {result}')
        return result
    return wrapper

def timed(func):
    """Print how long the call took."""
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f'{func.__name__} took {round(elapsed, 4)} s')
        return result
    return wrapper
