def validate_params(types_dict):
    def decorator(func):
        def wrapper(**kwargs):
            for key, expected_type in types_dict.items():
                if key in kwargs:
                    if not isinstance(kwargs[key], expected_type):
                        return f"{key} должен быть {expected_type.__name__}"
            return func(**kwargs)

        return wrapper

    return decorator


@validate_params({"username": str, "age": int})
def create_user(**kwargs):
    return f"Пользователь {kwargs['username']} создан"


print(create_user(username="test", age=25))
print(create_user(username="test", age='25'))
