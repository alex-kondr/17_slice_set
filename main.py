# print(my_string[:4])
# index = my_string.find(" ")
# # print(my_string[:index])
# index_2 = my_string.find(" ", index+1)
# print(index_2)

# my_string = "Дуже,чудова,морозна,свіжість,сьогодні"
# print(my_string.split(",", -1))

# delimeter = ","
# words = []
# index = 0
# while True:
#     start_index = index
#     index = my_string.find(delimeter, start_index+1)
#     if index == -1:
#         words.append(my_string[start_index+1:-1])
#         break

#     words.append(my_string[start_index:index].strip(delimeter))

# print(words)

# numbers = [1, 3, 4, 5, 6, 7, 8, 9, 10]
# print(numbers[1::2])

# my_string = ""
# my_list = []
# my_set = set([1, 2, 3, 4, 4, 4, 1, 1])
# print(my_set)

# my_set = set("my string my string")
# my_set.add("q")
# my_set.remove("y")

# if "o" in my_set:
#     my_set.remove("o")

# my_set.discard("o")

# print(my_set)



products_1 = set(["Сіль", "Цукор", "Шпроти", "Картопля"])
products_2 = set(["Крабові палички", "Хліб", "Сіль", "Картопля"])

all_products = products_1 | products_2 # об'єднання

uniq_products = products_1 ^ products_2 # symmetric_difference
uniq_products = products_1.symmetric_difference(products_2) # symmetric_difference

inter_products = products_1 & products_2
inter_products = products_1.intersection(products_2)

dif_products = products_1.difference(products_2)

# print(all_products)
# print(uniq_products)
# print(inter_products)
# print(dif_products)

# 1. Створити set
# 2. Додати новий елемент
# 3. Видалити із множини будь який елемент
# 4. Видалити будь який неіснуючий символ


# Дано список клієнтів, які купили товар А та список клієнтів, які купили товар В.
# Знайти:
# - клієнтів, які купили обидва товари А і B
# - створити один список клієнтів, шляхом операції об’єднання
# clients_a = {"Олександр", "Артем", "Дмитро", "Максим"}
# clients_b = {"Артем", "Матвій", "Єгор", "Дмитро"}

# clients_1 = clients_a & clients_b
# print(clients_1)

# print(clients_a | clients_b)

my_set = set(["1", "5", "2", "6", "7"])
# print(my_set)
# print(my_set)
# print(my_set)
# print(my_set)


my_set = set(["1", "5", "2", "6", "7"])
# print("2" in my_set)

# print(len(my_set))
# for char in my_set:
#     print(char)

# my_string = "Hello word!"
# for char in my_string:
#     print(char)

post_ukr = {'Київ', 'Фастів', 'Ірпінь', 'Боярка', 'Одеса'}
post_new = {'Київ', 'Фастів', 'Кагарлик', 'Узин', 'Ірпінь', 'Гатне', 'Боярка', 'Гостомель'}
user_city_min_lenth = 3

# city = input("Введіть назву міста для доставки товару > ")

# if len(city) >= user_city_min_lenth:
#     if city in post_ukr and city in post_new:
#         print("У Вашому місті доступна доставка такими службами: Укрпошта, Нова Пошта")
#     elif city in post_ukr:
#         print("У Вашому місті доступна доставка такими службами: Укрпошта")
#     elif city in post_new:
#         print("У Вашому місті доступна доставка такими службами: Нова Пошта")
#     else:
#         print("Доставки у Ваше місто немає.")
# else:
#     print("Ви ввели занадто коротке місто")


# Задано список туристичних ваучерів, в яких зазначено готель,
# прізвище власника, кількість подорожуючих.
# Підрахувати, скільки туристів їдуть в кожен з готелів.
clients = [
    ['White House', 'Іванов', 3],
    ['Shelter', 'Іванова', 5],
    ['Верховина', 'Іванова', 5],
    ['Буковель', 'Іванова', 5]
]
# for hotel, _, count in clients:
#     pass

# for client in clients:
#     print(f"Готель {client[0]}: к-ть подорожуючих {client[2]}")


# Напишіть програму, яка приймає список чисел та повертає новий список,
# що містить лише унікальні елементи вхідного.
# numbers = []
# numbers = list(set(numbers))


# Напишіть програму, яка приймає список рядків та повертає список,
# в якому кожен елемент — це рядок, який містить першу літеру кожного слова в вхідному рядку.

# chars = [word[0] for word in strings]

# Створіть програму, яка приймає список рядків та повертає список унікальних слів,
# які зустрічаються в цих рядках.
strings = ["е рядок, який містить", "аму, яка приймає список ряд", "му кожен елемент", "ного слова в вхідному рядку"]
uniq_word = set()
for string in strings:
    words = string.lower().split()
    # uniq_word.update(words)
    for word in words:
        uniq_word.add(word)

# print(uniq_word)


# Створіть програму, яка приймає список та повертає рядок,
# який містить всі елементи вхідного списку, розділені комами.
# print(str(strings).strip("[]"))

# Напишіть функцію, яка приймає два списки та повертає список,
# який містить елементи, які зустрічаються у обох вхідних списках.

numbers_1 = [1, 2, 5, 7, 0]
numbers_2 = [2, 7, 4, 6]

def new_list(list_1, list_2):
    numbers = set(list_1) & set(list_2)
    return list(numbers)




# Напишіть функцію, яка приймає список чисел та повертає список,
# в якому кожен елемент — це кількість входжень цього числа в вхідному списку.
numbers = [1, 2, 2, 1, 6, 7, 9, 7, 7]

def count_numbers(numbers: list):
    uniq_numbers = set(numbers)
    counts = []
    for uniq_number in uniq_numbers:
        count = 0
        for number in numbers:
            if uniq_number == number:
                count += 1

        counts.append(count)

    return counts


print(count_numbers(numbers))