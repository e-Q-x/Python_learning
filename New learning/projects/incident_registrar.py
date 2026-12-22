import time

max_title_characters = 80
max_comment_characters = 200
min_priority = 5
max_priority = 1
min_duration_seconds = 0.0
max_duration_seconds = 86_400.0
print("Подготовка регистратора...", end="")
time.sleep(1)
print("готово")
time.sleep(1)
print("Категории:", end=" ")
print("security", "availability", "data", sep=" | ")
print("")
# ------------------------------------------------------------------
# 1. НАЗВАНИЕ ИНЦИДЕНТА: ОБЯЗАТЕЛЬНОСТЬ И ДЛИНА
# ------------------------------------------------------------------
title_text = input("Введите название инцидента: ").strip()
title_is_present = title_text != ""
title_text_len = len(title_text) <= max_title_characters
title_is_valid = title_is_present and title_text_len
# if title_text != "" and len(title_text) <= max_title_characters:
#     title_is_valid = True
# else:
#     title_is_valid = False
# ------------------------------------------------------------------
# 2. КАТЕГОРИЯ: ТОЧНЫЙ СПИСОК РАЗРЕШЁННЫХ ЗНАЧЕНИЙ
# ------------------------------------------------------------------
category_text = input("Категория: (security/availability/data): ").strip()
# if category_text == "security" or category_text == "availability" or category_text == "data":
#     category_is_allowed = True
# else:
#     category_is_allowed = False

category_is_allowed = category_text == "security" or category_text == "availability" or category_text == "data"
print(category_is_allowed)

# ------------------------------------------------------------------
# 3. ПРИОРИТЕТ: СТРОКА -> INT -> ПРОВЕРКА ДИАПАЗОНА
# ------------------------------------------------------------------
priority = None
priority_text = input(f"Введите диапазон от {min_priority} до {max_priority}: ")
valid_priority_text = (
    len(priority_text) == 1
    and priority_text.isascii()
    and priority_text.isdecimal()
)
if valid_priority_text == True:
    checked_priority = int(priority_text)
    range_is_valid = min_priority <= checked_priority <= max_priority
    if range_is_valid == True:
        priority = checked_priority


# ------------------------------------------------------------------
# 4. ДЛИТЕЛЬНОСТЬ: СТРОКА -> FLOAT -> ПРОВЕРКА ДИАПАЗОНА
# ------------------------------------------------------------------
duration_seconds = None
duration_text = input("Введите длительность в секундах: ").strip()
valid_duration_format = (
    1 <= len(duration_text) <= 12
    and duration_text.isascii()
    and duration_text.count(".") <= 1
    and duration_text.replace(".", "", 1).isdecimal()
)
if valid_duration_format == True:
    checked_duration = float(duration_text)
    range_is_valid_duration = min_duration_seconds <= checked_duration <= max_duration_seconds
    if range_is_valid_duration == True:
        duration_seconds = checked_duration


# ------------------------------------------------------------------
# 5. ПУБЛИЧНОСТЬ: ЯВНЫЙ РАЗБОР ЛОГИЧЕСКОГО ТЕКСТА
# ------------------------------------------------------------------
report_is_public = None
not_correct = None
publicity_text = input("Отправляем да или нет: ?").lower().strip()
valid_publicity_format = publicity_text == "да" or publicity_text == "нет"
# valid_publicity_format = (
#     2 <= len(publicity_text) <= 3
#     and publicity_text.isalpha()
#     and publicity_text == "да"
# )
if valid_publicity_format:
    report_is_public = publicity_text == "да"


# ------------------------------------------------------------------
# 6. НЕОБЯЗАТЕЛЬНЫЙ КОММЕНТАРИЙ: NONE И ПУСТАЯ СТРОКА
# ------------------------------------------------------------------
comment_input = input("Введите комментарий: ")
valid_comment = len(comment_input) <= max_comment_characters
incident_comment = None
if valid_comment and comment_input != "":
    incident_comment = comment_input


# ------------------------------------------------------------------
# 7. ОБЩИЙ РЕЗУЛЬТАТ ВАЛИДАЦИИ
# ------------------------------------------------------------------
# Для приоритета и длительности None означает отказ предыдущих проверок.
# Для публичности важно писать is not None: значение False является
# корректным ответом пользователя и не должно отклонять карточку.

incident_is_valid = (
    title_is_valid
    and category_is_allowed
    and priority is not None
    and duration_seconds is not None
    and report_is_public is not None
    and valid_comment
)
print("проверка данных")
time.sleep(1)
if incident_is_valid:
    print("Проверка пройдена")
else:
    print("Проверка отклонена")


# ------------------------------------------------------------------
# 8. БЕЗОПАСНЫЕ СООБЩЕНИЯ ОБ ОШИБКАХ
# ------------------------------------------------------------------
if not title_is_present:
    print("Ошибка: название обязательно")
if not title_text_len:
    print("Ошибка: название длинее 80 символов")
if not category_is_allowed:
    print("Ошибка: неизвестная категория.")
if not priority:
    print("Ошибка: приоритет должен быть целым числом от 1 до 5.")
if not duration_seconds:
    print("Ошибка: длительность должна быть числом от 0 до 86400.")
if not report_is_public:
    print("Ошибка: публичность задаётся только словом «да» или «нет».")
if not incident_comment:
    print("Ошибка: комментарий длиннее 200 символов.")
assert min_priority < max_priority, "Ошибка в значениях"
assert min_duration_seconds < max_duration_seconds, "Перепутаны значения"