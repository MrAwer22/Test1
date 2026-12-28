import time


def wait_with_retry_until(timeout=10, interval=0.5):
    def decorator(func):
        def wrapper(*args, **kwargs):
            start_time = time.time()
            attempts = 1
            while time.time() - start_time < timeout:
                result = func(*args, **kwargs)
                if result:
                    print(f"Попытка {attempts}: успешно")
                    print("Элемент найден")
                    return result
                else:
                    print(f"Попытка {attempts}: неуспешно")
                    attempts += 1
                    time.sleep(interval)
            print("Элемент не найден")
            return False

        return wrapper

    return decorator


@wait_with_retry_until(timeout=3, interval=0.5)
def element_visible():
    return time.time() % 3 > 2


element_visible()
