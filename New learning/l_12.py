# Модуль 1. Тема 12.
# Это учебный файл, а не готовый продакшен-код.
# Базовая валидация данных.


# Валидация проверяет, допустимы ли данные по правилам приложения.
# Преобразование типа является только одним из этапов.


# Проверка обязательности: значение не должно быть пустой строкой.
incident_title = "Подозрительный вход"
title_is_present = incident_title != ""

print(title_is_present)


# Проверка длины защищает правила поля и ограничивает объем данных.
title_length_is_valid = 1 <= len(incident_title) <= 120
title_is_valid = title_is_present and title_length_is_valid

print(len(incident_title))
print(title_length_is_valid)
print(title_is_valid)


# Проверка типа подтверждает, что программа получила ожидаемый тип.
retry_count = 3
retry_count_type_is_valid = type(retry_count) is int

print(retry_count_type_is_valid)


# bool и int имеют разный смысл. Строгая проверка type показывает,
# что логическое значение не является целым числом для этого поля.
wrong_retry_count = True
wrong_retry_count_type_is_valid = type(wrong_retry_count) is int

print(wrong_retry_count_type_is_valid)


# Проверка диапазона ограничивает минимальное и максимальное значение.
incident_priority = 3
priority_is_valid = 1 <= incident_priority <= 5

print(priority_is_valid)


# Allowlist перечисляет только разрешенные значения.
# Коллекции еще не изучены, поэтому список разрешений пока выражен
# несколькими явными сравнениями через or.
incident_category = "security"
category_is_allowed = (
    incident_category == "security"
    or incident_category == "availability"
    or incident_category == "data"
)

print(category_is_allowed)


# Этап 1. Получить внешнее значение.
# Здесь строка задана прямо в коде, чтобы пример запускался без ожидания ввода.
# В реальной CLI она могла бы быть получена через input().
raw_event_count = "25"

# Этап 2. До преобразования проверить ограничение размера строки.
raw_event_count_length_is_valid = 1 <= len(raw_event_count) <= 6
print(raw_event_count_length_is_valid)

# Этап 3. Преобразовать заранее подготовленный корректный пример.
# Без if и try/except этот учебный файл пока не умеет безопасно продолжить
# работу после произвольной ошибочной строки.
event_count = int(raw_event_count)

# Этап 4. Проверить тип и бизнес-диапазон после преобразования.
event_count_type_is_valid = type(event_count) is int
event_count_range_is_valid = 0 <= event_count <= 10_000
event_count_is_valid = (
    event_count_type_is_valid
    and event_count_range_is_valid
)

print(event_count_type_is_valid)
print(event_count_range_is_valid)
print(event_count_is_valid)


# Итоговая проверка объединяет независимые правила.
request_is_valid = (
    title_is_valid
    and priority_is_valid
    and category_is_allowed
    and raw_event_count_length_is_valid
    and event_count_is_valid
)

# Этап 5. Пока только показать результат проверки.
# Ветвление и контролируемое отклонение запроса изучаются позже.
print("Заявка прошла проверки", request_is_valid, sep=": ")


# Негативные примеры помогают увидеть границы правил.
empty_title = ""
empty_title_is_valid = empty_title != "" and 1 <= len(empty_title) <= 120

too_long_title = "A" * 121
too_long_title_is_valid = (
    too_long_title != ""
    and 1 <= len(too_long_title) <= 120
)

unknown_category = "admin"
unknown_category_is_allowed = (
    unknown_category == "security"
    or unknown_category == "availability"
    or unknown_category == "data"
)

negative_event_count = -1
negative_event_count_is_valid = (
    type(negative_event_count) is int
    and 0 <= negative_event_count <= 10_000
)

print(empty_title_is_valid)
print(too_long_title_is_valid)
print(unknown_category_is_allowed)
print(negative_event_count_is_valid)


# Безопасность
# Риск: использование внешнего значения сразу после int() или input()
# позволяет передать пустые, чрезмерные или запрещенные данные. Это может
# нарушить бизнес-правила или вызвать чрезмерное потребление ресурсов.
#
# Небезопасно:
# raw_role = "admin"
# trusted_role = raw_role
#
# Продакшен: на границе системы отдельно проверяют обязательность, размер,
# тип, диапазон и allowlist, а защищенные поля вычисляет сервер. Проверку
# выполняют до использования данных и возвращают контролируемую ошибку.
#
# Ограничение этого урока: здесь еще нет if и try/except, поэтому примеры
# только вычисляют True или False. Они подходят для изучения правил, но не
# являются готовым продакшен-валидатором. Полная защита также требует
# авторизации, лимитов ресурсов и проверки бизнес-инвариантов.
