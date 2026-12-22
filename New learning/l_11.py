# Модуль 1. Тема 11.
# Это учебный файл, а не готовый продакшен-код.
# Преобразование типов.


# int() преобразует подходящую строку в целое число.
raw_retry_count = "3"
retry_count = int(raw_retry_count)

print(raw_retry_count)
print(type(raw_retry_count))
print(retry_count)
print(type(retry_count))


# float() преобразует подходящую строку в вещественное число.
raw_request_duration = "0.125"
request_duration = float(raw_request_duration)

print(request_duration)
print(type(request_duration))


# str() создает строковое представление значения.
response_code = 403
response_code_text = str(response_code)

print(response_code_text)
print(type(response_code_text))


# int() отбрасывает дробную часть float, а не округляет число.
measured_value = 3.9
truncated_value = int(measured_value)

print(measured_value)
print(truncated_value)


# Преобразование большого целого числа во float может потерять точность.
# Это особенно опасно для больших идентификаторов backend-систем.
large_identifier = 9_007_199_254_740_993
identifier_as_float = float(large_identifier)
restored_identifier = int(identifier_as_float)

print(large_identifier)
print(identifier_as_float)
print(restored_identifier)
print(large_identifier == restored_identifier)


# bool() преобразует значение в логическое.
# Пустая строка дает False, а любая непустая строка дает True.
print(bool(""))
print(bool("False"))
print(bool("0"))
print(bool(0))
print(bool(1))


# Поэтому bool() не разбирает смысл текста "False" или "0".
raw_feature_flag = "False"
unsafe_feature_flag = bool(raw_feature_flag)
production_feature_flag = raw_feature_flag == "true"

print(unsafe_feature_flag)
print(production_feature_flag)


# Не каждое значение можно преобразовать.
# Эти строки вызвали бы ValueError и оставлены комментариями,
# потому что обработка исключений изучается позже.
# int("")
# int("12.5")
# int("двенадцать")
# float("быстро")


# Успешное преобразование еще не означает допустимость значения.
raw_quantity = "-5"
quantity = int(raw_quantity)
print(quantity)


# Безопасность
# Риск: потеря точности способна изменить большой идентификатор, а
# bool("False") неожиданно дает True. Простое преобразование не проверяет
# диапазон, полномочия и бизнес-смысл внешнего значения.
#
# Небезопасно: пропускать идентификаторы через float, принимать bool(text)
# как настройку доступа или использовать int(text) без проверки диапазона.
#
# Продакшен: сохранять идентификатор в его точном типе, разбирать логические
# строки только по явным разрешенным значениям и после преобразования
# отдельно проверять диапазон и бизнес-правила. Служебные поля вроде роли
# или административного флага вообще не принимают от обычного клиента.
