# # Модуль 1. Тема 8.
# # Это учебный файл, а не готовый продакшен-код.
# # Логические значения bool.
#
#
# # bool имеет два значения: True и False.
# service_is_available = True
# maintenance_is_active = False
#
# print(service_is_available)
# print(maintenance_is_active)
# print(type(service_is_available))
#
#
# # Операции сравнения возвращают логическое значение.
# print(5 == 5)
# print(5 != 7)
# print(3 < 10)
# print(3 <= 3)
# print(10 > 4)
# print(10 >= 11)
#
#
# # Строки тоже можно проверять на равенство и неравенство.
# actual_status = "ready"
# expected_status = "ready"
#
# status_matches = actual_status == expected_status
# status_differs = actual_status != expected_status
#
# print(status_matches)
# print(status_differs)
#
#
# # and возвращает True, только когда оба логических значения равны True.
# is_authenticated = True
# has_view_permission = True
# can_view_incident = is_authenticated and has_view_permission
#
# print(can_view_incident)


# or возвращает True, когда хотя бы одно значение равно True.
is_owner = False
is_administrator = True
can_view_as_privileged_user = is_owner or is_administrator

print(can_view_as_privileged_user)


# not меняет логическое значение на противоположное.
account_is_blocked = False
account_is_active = not account_is_blocked

print(account_is_active)


# Скобки делают составное правило понятнее.
has_delete_permission = False
can_delete_incident = (
    is_authenticated
    and account_is_active
    and has_delete_permission
)

print(can_delete_incident)

# КОРОТКОЕ ЗАМЫКАНИЕ
# Короткое замыкание означает, что Python вычисляет только необходимую
# часть выражения. После False оператор and уже не проверяет правую часть.
short_and_result = False and 10 // 0
print(short_and_result)

# После True оператор or тоже не проверяет правую часть.
short_or_result = True or 10 // 0
print(short_or_result)


# Безопасность
# Риск: факт входа пользователя не означает разрешение на любое действие.
# Проверка только is_authenticated может открыть удаление или просмотр
# чужого объекта пользователю без нужных полномочий.
#
# Небезопасно:
unsafe_can_delete = is_authenticated
print(unsafe_can_delete)

# Продакшен: доступ разрешается только после всех необходимых серверных
# проверок. Безопасное значение по умолчанию - False.
production_can_delete = False
production_can_delete = (
    is_authenticated
    and account_is_active
    and has_delete_permission
)
print(production_can_delete)

# Значения is_authenticated и has_delete_permission должен определять
# сервер из доверенного состояния. Логическое значение, присланное
# клиентом, не является доказательством личности или права доступа.
