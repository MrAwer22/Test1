log_dict = {"DEBUG": 1, "INFO": 2}

LOG_LEVEL = "DEBUG"


def conditional_log(min_level="INFO"):
    def decorator(func):
        def wrapper(*args, **kwargs):
            res = func(*args, **kwargs)
            if log_dict[LOG_LEVEL] >= log_dict[min_level]:
                print(f"[{min_level}] {func.__name__} -> {res}")
            return res

        return wrapper

    return decorator


@conditional_log("DEBUG")
def debug_test():
    return "debug test"


debug_test()
