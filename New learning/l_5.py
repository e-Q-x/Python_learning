# Модуль 1. Тема 5.
# Это учебный файл, а не готовый продакшен-код.
# Вещественные числа float.


# math.isclose прямо входит в эту тему.
# Устройство import будет подробно изучаться позже в курсе.
import math


# float хранит вещественные числа, то есть числа с дробной частью.
request_duration_seconds = 0.125
cpu_load = 0.73

print(request_duration_seconds)
print(cpu_load)
print(type(request_duration_seconds))


# С float доступны уже знакомые арифметические операции.
first_duration = 0.4
second_duration = 0.3
total_duration = first_duration + second_duration

print(total_duration)


# Многие десятичные дроби нельзя точно представить во внутреннем
# двоичном формате float. Поэтому результат может выглядеть неожиданно.
calculated_value = 0.1 + 0.2
expected_value = 0.3

print(calculated_value)
print(expected_value)
print(calculated_value == expected_value)


# Для приблизительного сравнения float используют math.isclose().
# Допустимая погрешность должна соответствовать смыслу задачи.
values_are_close = math.isclose(calculated_value, expected_value)
print(values_are_close, ' - values_are_close')


# round() округляет число до указанного количества знаков.
rounded_duration = round(1.23456, 3)
print(rounded_duration)


# round() не исправляет неточное двоичное представление float.
# Этот пример часто удивляет: результат равен 2.67, а не 2.68.
surprising_rounding = round(2.675, 2)
print(surprising_rounding)


# При значении ровно посередине round() округляет к ближайшему четному.
print(round(2.5))
print(round(3.5))


# Практика backend: float подходит для приблизительных измерений,
# например длительности запроса или загрузки процессора.
database_query_seconds = 0.018
response_build_seconds = 0.007
request_total_seconds = database_query_seconds + response_build_seconds

print(request_total_seconds)


# Безопасность
# Риск: float нельзя бездумно применять для денег, балансов и лимитов.
# Погрешность способна накопиться и привести к неверной сумме платежа,
# остатка или ограничения операции.
#
# Небезопасно:
unsafe_balance = 0.1 + 0.2
print(unsafe_balance)

# Продакшен: для простой фиксированной валюты сумму можно хранить
# целым количеством минимальных единиц, например копеек.
first_amount_kopecks = 10
second_amount_kopecks = 20
safe_balance_kopecks = first_amount_kopecks + second_amount_kopecks
print(safe_balance_kopecks)

# Для полноценных денежных расчетов нужен предназначенный для них
# десятичный тип и явно выбранное правило округления. Это тема l_6.py.
# Одного выбора типа недостаточно: сервер также проверяет валюту,
# диапазон суммы, права пользователя и бизнес-правила операции.
