# В файле users.txt хранится список логинов (по одному на строке), но в нём также встречаются пустые строки и закомментированные записи, начинающиеся с символа #. Напишите скрипт, который прочитает файл и выведет общее количество активных пользователей.
# with open("users.txt", "r", encoding="utf-8") as users_txt:
#     count = 0
#     for line in users_txt:
#         valid_line = line.strip()
#         if valid_line:
#             if valid_line[0] != "#":
#                 count += 1
#                 print(valid_line)
#     print(f"Общие кол-во активный пользователей: {count}")

# В файле app.log записаны события работы сервера. Напишите скрипт, который найдёт все строки, содержащие слово ERROR, и выведет их на экран с указанием номера строки в файле (нумерация с 1).
# with open("app.log", "r", encoding="utf-8") as file_app:
#     count = 0
#     for line in file_app:
#         count += 1
#         valid_line = line.strip()
#         if "ERROR" == valid_line[0:5].upper():
#             print(f"{count}:{valid_line}")

# Аудит слабых паролей в конфигурации
# В файле env.conf хранятся переменные окружения в формате КЛЮЧ=ЗНАЧЕНИЕ. Напишите скрипт, который проверит файл и выведет предупреждение, если значение параметра DB_PASS пустое или равно небезопасному паролю 123456 / admin.

# with (open("env.conf", "r", encoding="utf-8") as file_evn):
#     for line in file_evn:
#         valid_line = line.strip()
#         # print(valid_line)
#         if valid_line.startswith("DB_PASS"):
#             key, valid_DB_PASS = valid_line.split("=", 1)
#             if (valid_DB_PASS != "" and
#                     valid_DB_PASS == "123456" and
#             len(valid_DB_PASS) > 5):
#                 print(f"Пароль:{valid_DB_PASS} не безопасный")


# Генерация файла robots.txt
# Чтобы поисковые роботы не индексировали служебные разделы бэкенда, сервер отдаёт файл robots.txt. Напишите скрипт, который создаст robots.txt с директивой User-agent: * и запретом (Disallow:) на разделы /admin/, /backup/ и /config/.
# restricted_paths = ["/admin/", "/backup/", "/config/"]
# with open("robots.txt", "w", encoding="utf-8") as file_robots:
#     file_robots.write("User-agent: *\n")
#     for i in restricted_paths:
#         file_robots.write(f"Disallow: {i}\n")
#
# # Экспорт списка правил файрвола
# # У вас есть список портов, которые необходимо закрыть от внешнего доступа: [21, 22, 23, 3389]. Напишите скрипт, который запишет их в файл firewall.rules с комментарием-заголовком # Blocked incoming ports и правилами вида DENY <порт> на каждой строке.
# port_list = [21, 22, 23, 3389]
# with open("firewall.rules", "w", encoding="utf-8") as file_firewall:
#     file_firewall.write("#Blocked incoming ports\n")
#     for i in port_list:
#         file_firewall.write(f"DENY <{i}>\n")

# В словаре endpoints хранятся маршруты бэкенда и их описания(например, {"/api/health": "Проверка статуса", "/api/login": "Авторизация", "/api/logout": "Выход"}).Сохраните этот справочник в файл routes.txt в формате маршрут — описание с помощью.writelines().
# Словарь с маршрутами бэкенда и их кратким описанием
# endpoints = {
#     "/api/health": "Проверка статуса",
#     "/api/login": "Авторизация",
#     "/api/logout": "Выход",
# }
# router_list = []
# for key, value in endpoints.items():
#     router_list.append(f"{key} - {value}\n")
# with open("routes.txt", "w", encoding="utf-8") as file_router:
#     file_router.writelines(router_list)


### Задание 3.1. Защита секрета для подписи токенов
# При первом развёртывании бэкенд сохраняет секретную строку для подписи пользовательских сессий в файл `jwt_secret.key`. Напишите скрипт, который создаст этот файл и запишет туда строку `jwt_prod_84a1c9f0e2b7`. При повторном запуске скрипт не должен перезаписывать ключ и не должен завершаться аварийно — вместо этого он должен вывести предупреждение.
# try:
#     with open("jwt_secret.key", "x", encoding="utf-8") as file_jwt_secret:
#         file_jwt_secret.write("jwt_prod_84a1c9f0e2b7\n")
# except FileExistsError:
#     print("Данный файл уже существует")

### Задание 3.3. Неизменяемый снимок ежедневного бэкапа
# Напишите функцию `create_backup_manifest(date_str, files_list)`, которая создаёт файл отчёта `backup_<дата>.txt` и записывает в него переданный список резервных файлов. Если отчёт за эту дату уже существует, перезаписывать его нельзя — функция должна вывести предупреждение. Проверьте работу функции, вызвав её дважды для одной и той же даты.
# def create_backup_manifest(date_str, files_list):
#     try:
#         with open(f"backup_{date_str}.txt", "x", encoding="utf-8") as file_backup:
#             file_backup.write(f"#Бэкап от {date_str}")
#             for i in files_list:
#                 valid_file_list = i.strip()
#                 file_backup.write(f"{valid_file_list}\n")
#     except FileExistsError:
#         print("Файл уже существует")

# Первый вызов: файл должен успешно создаться
# create_backup_manifest("2026-12-01", ["users.db", "server.conf", "master.key"])
# Второй вызов с той же датой: должна сработать защита от перезаписи
# create_backup_manifest("2026-12-01", ["empty.db"])


### Задание 4.1. Журнал HTTP-запросов сервера
# Напишите функцию `log_request(method, path, status_code)`, которая дописывает каждое обращение к бэкенду в файл `access.log` в формате `МЕТОД | ПУТЬ | СТАТУС`. Смоделируйте 4 разных запроса (включая успешный `200`, ненайденный `404` и ошибку сервера `500`).

# def log_request(method, path, status_code):
#     with open("access.log", "a", encoding="utf-8") as file_access:
#         file_access.write(f"{method} | {path} | {status_code}\n")
#
# log_request("GET", "/api/health", 200)
# log_request("POST", "/api/login", 200)
# log_request("GET", "/admin/secret", 404)
# log_request("POST", "/api/pay", 500)

### Задание 5.1. Удаление уволенного администратора
# В файле `admins.txt` хранятся email-адреса сотрудников с правами администратора (по одному на строке). Сотрудник `former@company.com` уволился — напишите скрипт, который удалит его адрес из `admins.txt`, сохранив всех остальных.
# cto@company.com
# former@company.com
# devops@company.com
admins_list = []
with open("admins.txt", "r", encoding="utf-8") as file_admins:
    for i in file_admins:
        valid_file_admins = i.strip()
        if valid_file_admins == "former@company.com":
            continue
        admins_list.append(f"{valid_file_admins}\n")
        print(i)
with open("admins.txt", "w", encoding="utf-8") as file_admins:
    file_admins.writelines(admins_list)

print(admins_list)