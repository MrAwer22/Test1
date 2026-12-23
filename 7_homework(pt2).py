test_results = [
    {"name": "login_test", "status": "passed", "duration": 2.1},
    {"name": "payment_test", "status": "failed", "duration": 3.5},
    {"name": "logout_test", "status": "passed", "duration": 1.2}
]

result = list(filter(lambda x: x["status"] == "passed", test_results))
print("Успешные тесты: ", result)

tests = [
    {"name": "complex_test", "duration": 5.2},
    {"name": "simple_test", "duration": 1.1},
    {"name": "medium_test", "duration": 3.4}
]

tests.sort(key=lambda x: x["duration"])
print("Тесты по времени выполнения: ",tests)

emails = ["test@gmail.com", "invalid-email", "user@company.ru", "no@domain"]

result2 = list(filter(lambda x: "@" in x and ".com" in x or ".ru" in x, emails))
print("Валидные email: ",result2)
