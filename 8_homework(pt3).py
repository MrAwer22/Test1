import time


def timer(func):
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"{func.__name__} выполнился за {end_time - start_time} сек")
        return result

    return wrapper


@timer
def slow_test():
    time.sleep(1)
    return "OK"


print(slow_test())
