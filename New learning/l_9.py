# Модуль 1. Тема 9.
# Это учебный файл, а не готовый продакшен-код.
# Отсутствующее значение None.


# None обозначает отсутствие значения.
# Это отдельный объект со своим типом.
# None может означать «результат еще не установлен».
review_result = None

print(review_result)
print(type(review_result))


# None сравнивают через is и is not.
result_is_missing = review_result is None
result_is_present = review_result is not None

print(result_is_missing)
print(result_is_present)


# None не равен числу 0.
retry_count = 0
print(retry_count)
print(retry_count is None)


# None не равен False.
account_is_blocked = False
print(account_is_blocked)
print(account_is_blocked is None)


# None не равен пустой строке.
review_comment = ""
print(review_comment)
print(review_comment is None)


# В Python принято писать value is None, а не value == None.
# is прямо проверяет, является ли значение единственным объектом None.
# Вариант value == None не используется даже в демонстрационном коде,
# чтобы не закреплять нежелательный стиль.
closed_at = None
closed_at_is_missing = closed_at is None
print(closed_at_is_missing)

# Демонстрация того, почему стоит использовать опратор is
# class Spy:
#     def __eq__(self, other):
#         return True
#
# agent = Spy()
# print(agent == None, '- Ошибочный вывод')
# print(agent is None, '- Верный вывод')


# Практика backend: разные значения должны иметь разный смысл.
# None может означать «результат еще не установлен».
# Пустая строка может означать «комментарий установлен, но пуст».
# Ноль может быть настоящим количеством, а False - настоящим состоянием.
#
# scan_result = None
# finding_count = 0
# analyst_comment = ""
# report_is_public = False
#
# print(scan_result is None)
# print(finding_count is None)
# print(analyst_comment is None)
# print(report_is_public is None)


# Безопасность
# Использовать только оператор is при сравнении с None
