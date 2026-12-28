import time

def retry(times = 3):
    def decorator(func):
        def wrapper(*args, **kwargs):
            for i in range(1, times + 1):
                res = func(*args, **kwargs)
                if res == "PASSED":
                    return res
                else:
                    print(f"Не успешно! Попытка номер: {i}")
            return "Попыток больше нет"
        return wrapper
    return decorator

@retry(times=2)
def flaky_test():
    if time.time() % 2 < 1:
        return "FAILURE"
    return "PASSED"

print(flaky_test())
