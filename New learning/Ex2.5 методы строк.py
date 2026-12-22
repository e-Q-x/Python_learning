incident_code = "INC-2026-0042"
incident_prefix = incident_code[:3]
print(incident_prefix)
incident_year = incident_code[4:8]
print(incident_year)
incident_number = incident_code[-4:]
print(incident_number)
print(incident_code[:100])
incident_step = incident_code[:-1:2]
print(incident_step)
#
#
# ###  Методы строк
#
mission_status = "pending"
# mission_status[0] = "P"# так нельзя!!!
display_status = "P" + mission_status[1:]
print(display_status)
#
#
raw_player_name = "  Explorer  "
raw_player_name = raw_player_name.strip()
print("После вызова без присваивания: >", raw_player_name, "<", sep="")
#
#
# strip() без аргументов удаляет пробельные символы только по краям.
# Внутренние пробелы сохраняются.
raw_category = "  SeCuRiTy  "
clean_category = raw_category.strip()
normalized_category = clean_category.casefold()
print("Исходная категория: >", raw_category, "<", sep="")
print("После strip: >", clean_category, "<", sep="")
print("После casefold: >", normalized_category, "<", sep="")
#
#
# Нормализованное значение удобно проверять по точному allowlist.
allowed_categories = ["security", "availability", "data"]
category_is_allowed = normalized_category in allowed_categories
print("Категория разрешена", category_is_allowed, sep=": ")


# Аргумент strip() означает набор отдельных символов по краям,
# а не точный суффикс. Поэтому этот прием удаляет не только ".txt".
file_name = "text.txt"
wrong_base_name = file_name.strip(".txt")
print("Исходное имя файла", file_name, sep=": ")
print("Ошибочный результат strip", wrong_base_name, sep=": ")
#
#
route_command = "move:north:fast"
# in отвечает на вопрос, содержится ли подстрока где-либо.
print("north" in route_command)
print("south" not in route_command)
#
#
# startswith() и endswith() проверяют начало и окончание.
print(route_command.startswith("move:"))
print(route_command.endswith(":fast"))
#
#
# count() возвращает количество неперекрывающихся совпадений.
event_message = "error|warning|error"
error_fragment_count = event_message.count("error")
print("Фрагментов error", error_fragment_count, sep=": ")
#
#
# find() нужен, когда важна позиция первого совпадения.
# Если совпадения нет, он возвращает -1.
first_separator_position = route_command.find(":")
missing_fragment_position = route_command.find("west")
print("Первое двоеточие", first_separator_position, sep=": ")
print("Отсутствующий фрагмент", missing_fragment_position, sep=": ")
#
#
# Нельзя проверять find() через bool(): позиция 0 является falsy,
# а значение -1 неожиданно является truthy.
text_at_start_position = "admin-panel".find("admin")
missing_text_position = "admin-panel".find("owner")
print(bool(text_at_start_position))
print(bool(missing_text_position))
if text_at_start_position != -1:
    print("naideno")
#
#
# Правильно сравнивать результат с -1 явно.
print(text_at_start_position != -1)
print(missing_text_position != -1)

# isascii() проверяет только принадлежность символов ASCII.

# Она не означает, что строка состоит из цифр.

print("port".isascii())
#
#
port_text = "8080"
# isdecimal() проверяет десятичные цифры, но для внешнего ASCII-формата
# ее применяют вместе с isascii() и ограничением длины.
port_format_is_valid = (
        1 <= len(port_text) <= 5
        and port_text.isascii()
        and port_text.isdecimal()
)
print("Формат порта допустим", port_format_is_valid, sep=": ")
print("".isdecimal())
# После преобразования отдельно проверялся бы числовой диапазон.
# Формат, преобразование и бизнес-правила не заменяют друг друга.
#
#
raw_inventory = "torch|rope|healing potion"
inventory_items = raw_inventory.split("|")
print(inventory_items)
print(type(inventory_items))
# split() без аргументов разделяет по группам пробельных символов.
raw_title = "  Ошибка   входа \tв   систему  "
title_words = raw_title.split()
print(title_words)
#
#
# Отсутствующий разделитель возвращает список из одного элемента.
# Поэтому перед индексом [1] нужно проверить количество частей.
command_without_argument = "status"
command_parts = command_without_argument.split(":", 1)
print(command_parts)
if len(command_parts) == 2:
    print("Аргумент", command_parts[1], sep=": ")
else:
    print("Аргумент команды отсутствует")
# Явный разделитель сохраняет пустые поля.
print("auth||failed".split("|"))
#
#
#
raw_inventory = " torch | rope | healing potion |  "
raw_inventory_items = raw_inventory.split("|")
clean_inventory_items = []
for raw_inventory_item in raw_inventory_items:
    clean_inventory_item = raw_inventory_item.strip()
    if clean_inventory_item == "":
        continue
    clean_inventory_items.append(clean_inventory_item)
readable_inventory = ", ".join(clean_inventory_items)
print(clean_inventory_items)
print(readable_inventory)
#
#
#
# replace() создает новую строку и без дополнительного ограничения
# заменяет все найденные совпадения.
legacy_label = "mission_status_in_progress"
readable_label = legacy_label.replace("_", " ")
print(legacy_label)
print(readable_label)
status_message = "ошибка: сеть; ошибка: база"
display_message = status_message.replace("ошибка", "ERROR", 1)
print(status_message)
print(display_message)
# replace() не является полной проверкой или универсальной очисткой.
# Он не защищает SQL, HTML, shell-команду, URL или формат журнала.



# Задание 1. Получите через срезы три части кода.
# Ожидается:
# exercise_prefix == "LVL"
# exercise_level_number == "07"
# exercise_level_kind == "BOSS"
exercise_level_code = "LVL-07-BOSS"

exercise_prefix = exercise_level_code[:3]
print(exercise_prefix)
exercise_level_number = exercise_level_code[4:6]
print(exercise_level_number)
exercise_level_kind = exercise_level_code[7:]
print(exercise_level_kind)



# Задание 2. Нормализуйте теги через for, strip() и casefold().
# Пустые строки пропускайте через continue. Повторы должны сохраниться.
# Ожидается: ["python", "python", "backend", "security"].
exercise_raw_tags = [
    " Python ",
    "PYTHON",
    "  Backend",
    "   ",
    "Security  ",
]
exercise_raw_tags_low = []
for i in exercise_raw_tags:
    exercise_raw_tags_str = i.strip().casefold()
    if exercise_raw_tags_str == "":
        continue
    else:
        exercise_raw_tags_low.append(exercise_raw_tags_str)

print(exercise_raw_tags_low)


# Задание 3. Найдите первое двоеточие через find() и срезами получите
# имя команды и все данные после него.
# Ожидается:
# exercise_command_name == "move"
# exercise_command_data == "north:fast"
exercise_route = "move:north:fast"
exercise_separator_position = None
exercise_command_name = None
exercise_command_data = None

exercise_separator_position = exercise_route.find(":")
exercise_command_name = exercise_route[:exercise_separator_position]
print(exercise_command_name)
exercise_command_data = exercise_route[exercise_separator_position + 1:]
print(exercise_command_data)



# Задание 4. Разделите строку, очистите непустые части и соберите их
# через ", ".join(...).
# Ожидается:
# exercise_inventory_items == ["torch", "rope", "healing potion"]
# exercise_inventory_text == "torch, rope, healing potion"
exercise_raw_inventory = " torch | rope | healing potion "
exercise_inventory_items = []
exercise_inventory_text = ""


for i in exercise_raw_inventory.split("|"):
    exercise_inventory_items.append(i.strip())
exercise_inventory_text = ", ".join(exercise_inventory_items)
print(exercise_inventory_text)


