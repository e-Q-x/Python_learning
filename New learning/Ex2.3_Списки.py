# Задание 3. Соберите в новый список числа от 10 и больше.
# Ожидаемый результат: [10, 25, 11].
exercise_numbers = [3, 10, 7, 25, 1, 11]
exercise_large_numbers = []
for i in exercise_numbers:
    if i >= 10:
        exercise_large_numbers.append(i)
print(exercise_large_numbers)


# Задание 4. Проверьте, что каждый номер порта имеет точный тип int
# и находится в диапазоне от 1 до 65535.
# Для списка ниже итог должен быть False из-за значения True.
exercise_ports = [80, 443, True]
exercise_all_ports_are_valid = True

if type(exercise_ports) is list:
    for port in exercise_ports:
        if not (type(port) is int and 1 <= port <= 65535):
            exercise_all_ports_are_valid = False
            pass
        else:
            exercise_all_ports_are_valid = False
print(exercise_all_ports_are_valid)


# Задание 1. Выведите каждый уровень доступа на отдельной строке.
# Не обращайтесь к элементам по индексам вручную.
exercise_access_levels = ["guest", "user", "moderator"]
for out_text in exercise_access_levels:
    print(out_text)


# Задание 2. Посчитайте количество значений "warning".
# Ожидаемый результат: 3.
exercise_log_levels = [
    "info",
    "warning warning",
    "error",
    "warning",
    "warning",
]
exercise_warning_count = 0
for i in exercise_log_levels:
    i_valid = i.split()
    if "warning" in i_valid:
        exercise_warning_count += 1
        # print(exercise_warning_count)
print(exercise_warning_count)


# Выведите события вместе с номерами, начиная с 1.
# Создайте счетчик до цикла и увеличивайте его внутри цикла.

# Ожидаемый вывод:
# 1 | login_failed
# 2 | mfa_failed
# 3 | access_denied
event_queue = ["login_failed", "mfa_failed", "access_denied"]
event_number = 1
for out_text in event_queue:
    print(event_number, out_text, sep="|")
    event_number += 1



# Найдите общее и среднее время ответа.
# Перед делением проверьте, что список не пуст.
# Ожидаемый результат:
# Общее время: 800
# Среднее время: 200.0
response_times_ms = [120, 180, 300, 200]
total_response_time_ms = 0
for i in response_times_ms:
    total_response_time_ms += i
print(f"Общее время: {total_response_time_ms}")
if len(response_times_ms) >= 1:
    print(total_response_time_ms / len(response_times_ms))



# Посчитайте отдельно значения "success", "failed" и неизвестные значения.
# Неизвестным считается всё, что не равно "success" или "failed".
# Ожидаемый результат:
# Успешных: 3
# Неудачных: 2
# Неизвестных: 1
request_results = [
    "success",
    "failed",
    "success",
    "timeout",
    "failed",
    "success",
]
success_count = 0
failed_count = 0
unknown_count = 0

for i in request_results:
    if i == "success":
        success_count += 1
    elif i == "failed":
        failed_count += 1
    else:
        unknown_count += 1

print(f"Успешных: {success_count}\nНеудачных: {failed_count}\nОстальных: {unknown_count}")



# Соберите новый список, в котором каждое имя встречается только один раз.
# Исходный список не изменяйте.
#
# Ожидаемый результат:
# ["auth", "api", "database"]
component_names = ["auth", "api", "auth", "database", "api"]
unique_component_names = []
for i in component_names:
    if i not in unique_component_names:
        unique_component_names.append(i)
print(unique_component_names)



# Найдите самое длинное непустое название без max().
# Если встретятся названия одинаковой максимальной длины,
# оставьте первое из них.
# Ожидаемый результат:
# password-reset-service
service_titles = [
    "auth",
    "api-gateway",
    "",
    "password-reset-service",
    "incident-service",
]
longest_service_title = ""
for i in service_titles:
    if len(i) >= len(longest_service_title):
        longest_service_title = i
print(longest_service_title)
print(max(service_titles))


# Список считается допустимым для обработки, только если в нем не больше
# max_requested_id_count элементов. Каждый ID должен иметь точный тип int
# и находиться в диапазоне от 1000 до 1999 включительно.
#
# Требования:
# - допустимые ID добавлять в valid_unique_ids только один раз;
# - неверные значения добавлять в rejected_values;
# - повтор допустимого ID не добавлять второй раз, а учитывать
#   в duplicate_id_count;
# - значение True должно быть отклонено: type(True) is int дает False;
# - если сам список слишком большой, его элементы вообще не обрабатывать.
#
# Ожидаемый результат для данных ниже:
# Размер пакета допустим: True
# Допустимые уникальные ID: [1001, 1002]
# Отклоненные значения: [-5, True, 9999]
# Повторов допустимых ID: 1
requested_ids = [1001, 1001, -5, True, 1002, 9999]
max_requested_id_count = 20
minimum_allowed_id = 1_000
maximum_allowed_id = 1_999
rejected_values = []
valid_id = []
rejected_values = []
duplicate_id_count = 0
if len(requested_ids) < max_requested_id_count:
    valid_id_count = len(requested_ids) <= max_requested_id_count
#if len(requested_ids) < max_requested_id_count:
    # valid_id_count = True
    # pass
    for i in requested_ids:
        if type(i) is int:
            if i <= maximum_allowed_id and minimum_allowed_id <= i:
                if i not in valid_id:
                    valid_id.append(i)
                else:
                    duplicate_id_count += 1
            else:
        # for i in requested_ids:
        #     if i > maximum_allowed_id or i < minimum_allowed_id:
                rejected_values.append(i)
        else:
            rejected_values.append(i)

print(f"Размер пакета допустим: {valid_id_count}")
print(f"Допустимый ID: {valid_id}")
print(f"Отклоненные значения: {rejected_values}")
print(f"Повторов допустимых ID: {duplicate_id_count}")
