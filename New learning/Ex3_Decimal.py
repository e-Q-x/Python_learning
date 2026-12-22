from decimal import Decimal, ROUND_HALF_UP
price = Decimal("19.90")
print(price)
print(type(price))
first_duration = 0.1
first_duration = Decimal(str(first_duration))
second_duration = Decimal("0.2")
total_duration = first_duration + second_duration
print(total_duration)
expected_value = Decimal("0.3")
print(total_duration == expected_value)
decimal_from_float = Decimal(str(first_duration))
decimal_from_string = Decimal("0.1")

# Практика backend: сервер сам вычисляет стоимость заказа.
unit_price = Decimal("149.90")
quantity = 3
subtotal = unit_price * quantity
vat_rate = Decimal("0.20")
vat_amount = subtotal * vat_rate
total_before_rounding = subtotal + vat_amount

# print(subtotal)
# print(vat_amount)
print(total_before_rounding)
#
# print(decimal_from_float)
# print(type(decimal_from_string))
money_step = Decimal("0.01")
total = total_before_rounding.quantize(money_step, rounding=ROUND_HALF_UP)
print(total)