import random


# While - цикл с предусловием
# пока пользователь не введет правильный номер, ...

# while True:
#     print("I'm teapot!")


required_number = 7
user_number = random.randint(0, 10)

while required_number != user_number:
    user_number = random.randint(0, 10)
    print(f'Пользователь ввел число {user_number}')


iterations_count = 10
i = 0

while i < iterations_count:
    print(f"Текущаяя интерация: {i}")
    i += 1
    # i = i + 1


# For. Итерируем списки и словари

users = [
    {"name": "Oleg", "age": 32},
    {"name": "Sergey", "age": 24},
    {"name": "Stanislav", "age": 15},
    {"name": "Olga", "age": 45},
    {"name": "Maria", "age": 18},
]

from pprint import pprint

for user in users:
    print(f"Пользователь {user['name']} {user['age']} лет")


d = {
    "first": 1,
    "second": 2,
    "third": 3
}

for item in d:
    print(item)

    for item in d.keys():
        print(item)

    for item in d.values():
        print(item)

    for item in d.items():
        print(item)

    for (key, value) in d.items():
        print(f"Ключи: {key}, Значение: {value}")


# for i in range - цикл с итератором

print(list(range(5, 15, 2)))

integrations_count = 10

for i in range(3, integrations_count, 2):
    print(f"Текущая операция: {i}")


# Break/Continue/Else - прерывание цикла

for i in range(integrations_count):
    if i % 2 == 0:
        continue
        print("Я никогда не выполнюсь")

    if i > 7:
        break

    print(f"Точно нечетное значение: {i}")

for i in range(5):
     for j in range(5):
         print(i, j)
         if j == 3:
             continue

         if j == 4:
             break

     if i % 2 == 0:
         continue

# enumerate - возвращает пары (индекс, значение)


cities = ["Екатеринбург", "Москва", "Сочи"]



for i, city in enumerate(cities):
    print(f"{city} на {i + 1} месте по загрязнению")

