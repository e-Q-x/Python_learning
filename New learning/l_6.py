# Модуль 1. Тема 6.
# Это учебный файл, а не готовый продакшен-код.
# Decimal и точные десятичные расчеты.


# Decimal и ROUND_HALF_UP прямо входят в эту тему.
# Механизм import будет подробно изучаться позже в курсе.
from decimal import Decimal, ROUND_HALF_UP


# Decimal предназначен для десятичных расчетов, где важно предсказуемо
# хранить дробные значения, например для денежных сумм.
price = Decimal("19.90")
tax_rate = Decimal("0.20")

print(price)
print(tax_rate)
print(type(price))


# Decimal следует создавать из строки.
# Тогда десятичное значение переносится без погрешности float.
first_part = Decimal("0.1")
second_part = Decimal("0.2")
exact_result = first_part + second_part

print(exact_result)
print(exact_result == Decimal("0.3"))


# Небезопасный источник для Decimal - уже неточный float.
# Погрешность возникает до создания Decimal и сохраняется в результате.
decimal_from_float = Decimal(0.1)
decimal_from_string = Decimal("0.1")

print(decimal_from_float)
print(decimal_from_string)


# Практика backend: сервер сам вычисляет стоимость заказа.
unit_price = Decimal("149.90")
quantity = 3
subtotal = unit_price * quantity
vat_rate = Decimal("0.20")
vat_amount = subtotal * vat_rate
total_before_rounding = subtotal + vat_amount

print(subtotal)
print(vat_amount)
print(total_before_rounding)


# quantize() округляет Decimal до заданного десятичного шага.
# ROUND_HALF_UP явно задает правило: половина округляется вверх.
money_step = Decimal("0.01")
total = total_before_rounding.quantize(money_step, rounding=ROUND_HALF_UP)
print(total)


# Правило округления является частью бизнес-требований.
# В разных задачах оно может отличаться, поэтому полагаться на догадку нельзя.
first_half = Decimal("2.345").quantize(money_step, rounding=ROUND_HALF_UP)
second_half = Decimal("2.355").quantize(money_step, rounding=ROUND_HALF_UP)

print(first_half)
print(second_half)


# Безопасность
# Риск: создание Decimal из float возвращает уже искаженное значение,
# а доверие присланной клиентом итоговой сумме позволяет изменить платеж.


# Decimal решает задачу десятичной точности, но не выполняет авторизацию
# и полную валидацию. Отдельно проверяют валюту, диапазон, количество,
# доступ пользователя и допустимость операции. В базе данных денежному
# значению также нужен десятичный, а не вещественный тип столбца.
