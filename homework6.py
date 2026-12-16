#1 Zadanie
text = input("Введите текст: ")

for check in text:
     print(check)

#2 Zadanie
text2 = input("Введите текст: ")
glasnie = "aeyouioауяиюэоые"
podschet = 0

for kolichestvo in text2.lower():
    if kolichestvo in glasnie:
        podschet += 1

print(podschet)

#3 Zadanie
text3 = input("Введите тестовые названия: ")

for test in text3.split():
    print(f"Test Case: {test}")

#4 Zadanie
enter = input("Введите пароль: ")
password = "sigmaboy1488"
while True:
    if enter == password:
        break
    else:
        enter = input("Повторите попытку: ")

#5 Zadanie
for i in range(1,11):
    if i % 3 == 0:
        continue
    else:
        print(i)

#6 Zadanie
summa = 0
for i in range (1,101):
        summa += i

print(summa)

#7 Zadanie
list1 = ["google", "opera", "firefox"]
list2 = ["windows", "linux"]

for i in list1:
        for j in list2:
                print(f"{i} - {j}")

#8 Zadanie
text8 = input("Введите текст: ")

for index, char in enumerate(text8):
        print(f"{index} - {char}")

#9 Zadanie
text9 = input("Введите текст: ")
list9 = text9.split(" ")

for check in list9:
    if '@' in check:
        print("Есть @")
    else:
        print("Нет @")

#10 Zadanie
i = 10
while i >= 0:
    print(i)
    i -= 1

#11 Zadanie
text11 = input("Введите текст: ")

for result in text11.upper():
    print(result)

#12 Zadanie
text12 = int(input("Введите число больше 10: "))

while text12 <= 10:
    text12 = int(input("Введите число больше 10 еще раз: "))

print("Пройдено")

#13 Zadanie
text13 = input("Введите текст: ")
simvol = 0
for razdelenie in text13.split():
    if razdelenie != " ":
        simvol += 1

print(simvol)

#14 Zadanie
while True:
    for i in range (1,21):
        if i == 16:
            break
        else:
            print(i)
    break
