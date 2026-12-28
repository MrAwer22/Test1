def require_role(required_role):
    def decorator(func):
        def wrapper(current_role, *args, **kwargs):
            if current_role == required_role:
                return func(current_role, *args, **kwargs)
            else:
                print(f"Ошибка: Требуется роль {required_role}, текущая: {current_role}")

        return wrapper

    return decorator


user_one = 'user'
user_two = 'admin'


@require_role("admin")
def admin_test(*args):
    print("Выполняется админский тест")
    return "Success"


admin_test(user_one)
print(admin_test(user_two))
