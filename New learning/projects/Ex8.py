# calculated_remainder = 17 % 5
# assert calculated_remainder == 2
# print("Первая внутренняя проверка пройдена")
# После запятой можно добавить пояснение для разработчика.
# calculated_total = 10 + 20
# assert calculated_total == 30, "Неверный результат учебного вычисления"
# print("Вторая внутренняя проверка пройдена")
# assert удобен в маленьком учебном примере для проверки ожидаемого
# результата уже известной операции.
status = None
assert type(status) is str, "сбой 1"
assert status == "redy", "TEST"
print("Статус соответствует внутреннему ожиданию")