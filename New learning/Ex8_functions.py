# from curses.ascii import isascii
#
#
# def show_lesson_title():
#     print("functions")
# show_lesson_title()
#
# def area_calc(a, b):
#     print(f"Площадь прямоугольника со стороной: {a} и {b} ровна {a * b}")
#     area = a * b
#     return area
# area = area_calc(3, 5)
# print(area)
#
# def is_priority_valid(priority):
#     if type(priority) is not int:
#         return False
#     if priority < 1 or priority > 5:
#         return False
#     return True
#
# print(is_priority_valid("23"))
#
#
# def couter(interation):
#     for i in range(interation):
#         print(i)
#         if i == 2:
#             break
#         if i == 5:
#             return
#     print("функция работает")
# couter(4)
#
#
# def test_funk(a, arg1=10, arg2=2):
#     print(arg1, arg2)
#     return   arg1 * arg2
#
# print(test_funk(2, arg2=21, arg1=1))
#
#
# # ------------------------------------------------------------------
# # ЗАДАНИЕ 1. СООБЩЕНИЕ О ГОТОВНОСТИ
# # ------------------------------------------------------------------
#
# # Определите функцию show_ready_message() без параметров.
# # При каждом вызове она должна выводить:
# # Система готова
# #
# # Вызовите функцию два раза.
# #
# # Ожидаемый результат:
# # Система готова
# # Система готова
#
# # TODO: определите и вызовите функцию.
# def show_ready_message():
#     print("Система готова")
# for i in range(2):
#     show_ready_message()
#
#
#
# # ------------------------------------------------------------------
# # ЗАДАНИЕ 2. ОПИСАНИЕ МАРШРУТА
# # ------------------------------------------------------------------
#
# # Определите функцию build_route_label(start_point, destination, distance_km).
# #
# # Функция должна:
# # - получить начальную точку, пункт назначения и расстояние через параметры;
# # - вернуть строку «<начало> -> <назначение>: <расстояние> км»;
# # - ничего не печатать внутри себя.
# #
# # Выполните два вызова и выведите каждый возвращенный результат:
# # build_route_label("Лагерь", "Башня", 12)
# # build_route_label("Башня", "Пещера", 7)
# #
# # Ожидаемый результат:
# # Лагерь -> Башня: 12 км
# # Башня -> Пещера: 7 км
#
# # TODO: определите функцию и выполните проверочные вызовы.
# def build_route_label(start_point, destination, distance_km):
#     return f"{start_point} -> {destination}: {distance_km}"
# path = build_route_label("Лагерь", "Башня", 12)
# print(path)
#
# # ------------------------------------------------------------------
# # ЗАДАНИЕ 3. НОРМАЛИЗАЦИЯ МЕТКИ
# # ------------------------------------------------------------------
#
# # Определите функцию normalize_tag(raw_tag).
# #
# # Функция должна:
# # - удалить пробелы по краям;
# # - выполнить casefold();
# # - вернуть новую строку;
# # - ничего не печатать и не изменять внешние переменные.
# #
# # Проверочные вызовы:
# # normalize_tag("  Python ")
# # normalize_tag("SECURITY")
# #
# # Ожидаемый результат:
# # Метка 1: python
# # Метка 2: security
#
# # TODO: определите функцию, вызовите ее и выведите результаты.
# # normalize_tag("  Python ")
# # normalize_tag("SECURITY")
# def normalize_tag(raw_tag):
#     return raw_tag.strip().casefold()
# print(normalize_tag("  Python "))
# print(normalize_tag("SECURITY"))
#
#
#
# # ------------------------------------------------------------------
# # ЗАДАНИЕ 4. ОСТАТОК ЭНЕРГИИ
# # ------------------------------------------------------------------
#
# # Определите функцию calculate_remaining_energy(current_energy, energy_cost).
# #
# # Она должна вернуть остаток энергии после списания.
# # Результат не может быть меньше нуля:
# # - если энергии достаточно, верните разность;
# # - если стоимость больше запаса энергии, верните 0.
# #
# # В этом задании аргументы — уже проверенные неотрицательные целые числа.
# #
# # Проверочные вызовы:
# # calculate_remaining_energy(10, 3)
# # calculate_remaining_energy(4, 9)
# #
# # Ожидаемый результат:
# # Остаток 1: 7
# # Остаток 2: 0
#
# # TODO: определите функцию и выполните проверочные вызовы.
# def calculate_remaining_energy(current_energy, energy_cost):
#     if current_energy < energy_cost:
#         return 0
#     return current_energy - energy_cost
# print("Остаток 1:", calculate_remaining_energy(10, 3))
# print("Остаток 2:", calculate_remaining_energy(4, 9))
#
#
#
# # ------------------------------------------------------------------
# # ЗАДАНИЕ 5. ПРОВЕРКА ИМЕНИ
# # ------------------------------------------------------------------
#
# # Определите функцию get_username_error(raw_name).
# # Проверяйте данные в таком порядке:
# # 1. точный тип str;
# # 2. длина исходной строки не больше 50 символов — до strip() и casefold();
# # 3. удаление внешних пробелов через strip();
# # 4. длина очищенного имени;
# # 5. только ASCII-символы;
# # 6. casefold() и проверка каждого символа по разрешенной строке.
# #
# # Функция должна вернуть:
# # - "invalid_type", если тип значения не str;
# # - "invalid_length", если исходная строка длиннее 50 символов или длина
# #   очищенного имени не входит в диапазон 3..12;
# # - "invalid_characters", если найден символ вне строки
# #   "abcdefghijklmnopqrstuvwxyz0123456789_";
# # - None, если имя прошло все проверки.
# #
# # Выполняйте проверки в указанном порядке и используйте ранние return.
# # Функция не должна печатать исходное имя.
# username_examples = [
#     42,
#     " Al ",
#     "Пользователь",
#     " Alice7 ",
#     " user_1 ",
# ]
#
# # Ожидаемый результат после перебора username_examples:
# # Проверка 1: invalid_type
# # Проверка 2: invalid_length
# # Проверка 3: invalid_characters
# # Проверка 4: None
# # Проверка 5: None
#
# # TODO: определите функцию, переберите примеры и выведите результаты.
# def get_username_error(raw_name):
#     if type(raw_name) is not str:
#        return "invalid_type"
#     if len(raw_name) > 50:
#         return "invalid_length"
#     clean_name = raw_name.strip()
#     if len(clean_name) < 3 or len(clean_name) > 12:
#         return "invalid_length"
#     if not clean_name.isascii():
#         return "invalid_characters"
#     clean_name = clean_name.casefold()
#     lowed_corrects = "abcdefghijklmnopqrstuvwxyz0123456789_"
#     for i in clean_name:
#         if i not in lowed_corrects:
#             return "invalid_characters"
#     return None
# for i in range(len(username_examples)):
#     print("Проверка", str(i + 1) + ":", get_username_error(username_examples[i]))
#
#
# # ------------------------------------------------------------------
# # ЗАДАНИЕ 6. ПЕРВЫЙ СРОЧНЫЙ ИНЦИДЕНТ
# # ------------------------------------------------------------------
#
# # Определите функцию find_first_urgent_id(incidents).
# #
# # Инцидент подходит, если:
# # - поле "closed" имеет значение False;
# # - поле "priority" не меньше 4.
# #
# # Сразу верните "id" первого подходящего инцидента.
# # Если после полного перебора ничего не найдено, верните None.
# # Не используйте глобальные списки внутри функции.
# first_incident_group = [
#     {"id": "INC-1", "priority": 2, "closed": False},
#     {"id": "INC-2", "priority": 5, "closed": False},
#     {"id": "INC-3", "priority": 5, "closed": False},
# ]
#
# second_incident_group = [
#     {"id": "INC-4", "priority": 4, "closed": True},
#     {"id": "INC-5", "priority": 3, "closed": False},
# ]
#
# # Ожидаемый результат:
# # Первый поиск: INC-2
# # Второй поиск: None
#
# # TODO: определите функцию, вызовите ее для двух списков
# def find_first_urgent_id(incidents):
#     for i in incidents:
#         if i["closed"] == False:
#             if i["priority"] > 4:
#                 return i["id"]
# print("Первый поиск:", find_first_urgent_id(first_incident_group))
# print("Первый поиск:", find_first_urgent_id(second_incident_group))
#
#
# # ------------------------------------------------------------------
# # ЗАДАНИЕ 7. ЭНЕРГИЯ КОМАНДЫ
# # ------------------------------------------------------------------
#
# # Задание повышенной сложности.
# #
# # Определите функцию calculate_team_energy(energy_levels, energy_cost).
# #
# # Для каждого значения из energy_levels вызовите уже написанную в задании 4
# # функцию calculate_remaining_energy(). Результаты добавляйте в новый список.
# # Верните новый список и не изменяйте исходный.
# #
# # В этом задании список и стоимость уже проверены: они содержат
# # неотрицательные целые числа.
# source_energy_levels = [10, 4, 1, 8]
# team_energy_cost = 3
#
# # Ожидаемый результат:
# # Энергия после действия: [7, 1, 0, 5]
# # Исходная энергия: [10, 4, 1, 8]
#
# # TODO: определите функцию, вызовите ее с source_energy_levels
# def calculate_team_energy(energy_levels, energy_cost):
#     time_energy = []
#     for current_energy in energy_levels:
#         form_task4 = calculate_remaining_energy(current_energy, energy_cost)
#         time_energy.append(form_task4)
#     return time_energy
#
# print("Энергия после действия:", calculate_team_energy(source_energy_levels, team_energy_cost))
# print("Исходная энергия:", source_energy_levels)
#
#
attemps = 3
def set_attemps(count):
    global attemps
    attemps = count
    print(attemps)
set_attemps(5)
print(attemps)
#
#
#
