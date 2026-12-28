import time
from functools import wraps


def count_exec_time(func):
    @wraps(func)
    def wrapper(*args):
        start_time = time.time()
        print(f"Выполняю {func.__name__} с аргументом {args[0]}")
        result = func(*args)
        end_time = time.time()
        print(f"Время выполнения: {end_time - start_time}")
        return result

    return wrapper


def cache_results(func):
    cache = {}

    @wraps(func)
    def wrapper(*args):
        if args in cache:
            return cache[args]
        else:
            result = func(*args)
            cache[args] = result
            return result

    return wrapper


@count_exec_time
@cache_results
def expensive_calculation(n):
    print(f"Вычисляем для {n}")
    time.sleep(1)
    return n * n


print(expensive_calculation(5))
print(expensive_calculation(5))
print(expensive_calculation(5))
print(expensive_calculation(6))
print(expensive_calculation(5))
