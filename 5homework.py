#Блок 2

fullname = "Иванов Иван Иванович"
fullname = fullname.replace("Иванов Иван Иванович", 'Иванов И. И.')
print(fullname)

text = "We are python learners"
print(len(text.split()))

reverse_text = "We are python learners"
print(reverse_text[::-1])

no_space_text = "We are python learners"
print(no_space_text.replace(" ", ""))

change_text = "We are python learners"
print(change_text.replace("e", "*"))

#Блок 3

name = "Chuppa"
age = 67
height = 177.8
podpiska = True

print(type(name))
print(type(age))
print(type(height))
print(type(podpiska))

coffe_price = 250
croissant_price = 180
coffe_count = 2
croissant_count = 3
discount = 0.1
total = ((coffe_price * coffe_count) + (croissant_price * croissant_count)) * (1 - discount)
print(total)

num_1 = "15"
num_2 = "4.5"
num = int(num_1) + float(num_2)
print(num)

#Блок 4

shopping_list = ["молоко", "хлеб", "яблоки", "сыр"]
print(shopping_list[0::-1])
print(shopping_list[:2:-1])

shopping_list[1] = shopping_list[1].replace("хлеб", "батон")
print(shopping_list)

shopping_list.append("кофе")
print(shopping_list)

guests = ["Анна", "Иван", "Анна", "Олег", "Иван", "Мария"]
print(type(guests))
set =  {"Анна", "Иван", "Анна", "Олег", "Иван", "Мария"}
print(type(set))
print(set)
print(len(set))

product = {'brand':"apple", 'model':15, 'price':500, 'in_stock':4}
print(type(product))
print(product['brand'])
print(product['price'])
product["color"] = "black"
print(product)
