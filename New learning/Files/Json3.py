# Нашему бэкенду по сети пришла сырая JSON-строка raw_request с запросом на вход. В ней лежит пароль пользователя и подозрительное поле "requested_role": "superadmin" (попытка повышения привилегий). Нужно разобрать эту строку, проверить угрозу, замаскировать пароль и сохранить безопасную версию запроса одной строкой в журнал sanitized_requests.log.


# raw_request = '{"user": "oleg", "password": "MySecretPassword99", "ip": "91.198.174.192", "requested_role": "superadmin"}'
# Преобразуйте raw_request в словарь Python с помощью json.loads()
# Проверьте: если "requested_role" равно "superadmin", выведите тревогу о попытке повышения привилегий.
# Замените значение "password" на "***", чтобы секрет не попал в лог
# Превратите очищенный словарь обратно в компактную JSON-строку через json.dumps(..., ensure_ascii=False) и допишите её в конец файла sanitized_requests.log в режиме "a".
import json
raw_request = '{"user": "oleg", "password": "MySecretPassword99", "ip": "91.198.174.192", "requested_role": "superadmin", "admin": true}'
request_data = json.loads(raw_request)
print(request_data, type(request_data), type(raw_request))
if request_data['requested_role'] == 'superadmin':
    print("Угроза! Попытка повышения привилегий!")
if "password" in request_data:
    request_data["password"] = "***"
request_str = json.dumps(request_data, ensure_ascii=False)
print(request_str)

with open("sanitized_requests.log", "a", encoding="utf-8") as file:
    file.write(request_str + "\n")