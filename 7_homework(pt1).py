def plus(a,b):
    return a+b

def minus(a,b):
    return a-b

def multiply(a,b):
    return a*b

def divide(a,b):
    return a/b

def square(a,b):
    return a**2, b**2

while True:

    a = int(input("Введите 1 число: "))
    b = int(input("Введите 2 число: "))


    checkpoint = input("Введите что-то одно(+,-,*,/,**2), для выхода введите (выход): ")

    match checkpoint:
        case "+":
            print("Вы выбрали сложение")
            print(plus(a,b))
        case "-":
            print("Вы выбрали вычитание")
            print(minus(a,b))
        case "*":
            print("Вы выбрали умножение")
            print(multiply(a,b))
        case "/":
            print("Вы выбрали деление")

            while b == 0:
                print("На ноль делить нельзя!")
                b = int(input("Повторно введите 2 число: "))

            print(divide(a,b))
        case "**2":
            print("Вы выбрали возведение в квадрат")
            print(square(a,b))
        case "выход":
            print("Вы выбрали выход из калькулятора")
            print("Выход из калькулятора")
            break
        case _:
            print("Неизвестная команда")

