# is_debug_enabled = False
# config_file = open("server.conf", "r", encoding="utf-8")
# print(config_file)
# for line in config_file:
#     clean_line = line.strip().casefold()
#     if clean_line == "debug=true":
#         is_debug_enabled = True
#     print(clean_line)
# config_file.close()
# print(is_debug_enabled)

# В Задании 1 мы нашли небезопасный конфиг. Теперь бэкенду нужен скрипт, который сгенерирует эталонный
# защищённый конфиг secure_server.conf: сервис слушает только локальный адрес 127.0.0.1, использует
# защищённый порт 8443, отключает DEBUG и ограничивает число подключений до 50.
# Используя with open и режим "w", создайте файл secure_server.conf. Первой строкой запишите комментарий # Production Backend Configuration через .write(), а четыре параметра конфигурации (HOST, PORT, DEBUG, MAX_CONNECTIONS) запишите через .writelines().

# secure_settings = [
#     "HOST=127.0.0.1\n",
#     "PORT=8443\n",
#     "DEBUG=False\n",
#     "MAX_CONNECTIONS=50\n",
# ]
# with open("secure_server.conf", "w", encoding="utf-8") as config_file:
#     config_file.write("# Production Backend Configuration\n")
#     config_file.writelines(secure_settings)
# print("Конфигурация создана")


# Мы пишем часть инсталлятора бэкенда, которая создаёт файл master.key с секретным ключом. После написания скрипта обязательно запустите его два раза подряд: первый запуск должен создать ключ, а второй — поймать FileExistsError и доказать, что исходный ключ не пострадал.
# Напишите скрипт создания файла master.key в режиме "x" с ключом sk_live_9f8a7b6c5d4e3f2a1b0c. Если файл уже есть, программа не должна падать с ошибкой — вместо этого перехватите FileExistsError и выведите сообщение о том, что перезапись заблокирована.


# key_file_name = "master.key"
# secret_key = "sk_live_9f8a7b6c5d4e3f2a1b0c"
# try:
#     with open(key_file_name, "x", encoding="utf-8") as key_file:
#         key_file.write(secret_key + "\n")
#     print("Секретный ключ создан")
# except FileExistsError:
#     print("Файл уже существует")

# На бэкенде события авторизации обычно записывают в едином структурированном формате с понятным разделителем (например, |), чтобы их потом было удобно разбирать скриптами мониторинга. Сейчас мы наполним файл auth.log — он понадобится нам в финальном задании урока.
# Напишите функцию log_auth_event(timestamp, ip_address, username, status), которая открывает файл auth.log в режиме "a" и дописывает туда одну строку в формате время | IP | логин | статус. Вызовите функцию 6 раз: 1 успешный вход админа, 3 неудачные попытки подбора пароля (брутфорс) с внешнего IP 45.33.32.156, затем 1 опечатка и 1 успешный вход обычного сотрудника.


# Объявляем функцию, которая принимает все данные об одной попытке входа на сервер
# def log_auth_event(timestamp, ip_address, username, status):
#     # Собираем строку единого формата с разделителем " | " и обязательным переносом "\n"
#     log_entry = f"{timestamp} | {ip_address} | {username} | {status}\n"
#     # Открываем журнал в режиме "a": курсор встанет строго в конец файла, старые записи сохранятся
#     with open("auth.log", "a", encoding="utf-8") as log_file:
#         # Дописываем новую строку события в конец файла
#         log_file.write(log_entry)
#
# # Фиксируем обычный успешный вход администратора из офисной сети
# log_auth_event("2026-12-01 10:00:01", "192.168.1.10", "admin", "SUCCESS")
# # Фиксируем серию из 3 неудачных попыток подбора пароля с одного внешнего IP (брутфорс)
# log_auth_event("2026-12-01 10:01:12", "45.33.32.156", "root", "FAILED")
# log_auth_event("2026-12-01 10:01:15", "45.33.32.156", "root", "FAILED")
# log_auth_event("2026-12-01 10:01:19", "45.33.32.156", "admin", "FAILED")
# # Фиксируем случайную опечатку и последующий успешный вход обычного сотрудника
# log_auth_event("2026-12-01 10:02:05", "10.0.0.25", "dmitry", "FAILED")
# log_auth_event("2026-12-01 10:02:20", "10.0.0.25", "dmitry", "SUCCESS")
# # Выводим подтверждение, что все 6 событий добавлены в журнал
# print("Журнал auth.log успешно пополнен новыми событиями.")


#На сервере есть «белый список» доверенных IP-адресов (whitelist.txt), с которых разрешён доступ в админ-панель. У сотрудника с IP 203.0.113.42 украли рабочий ноутбук — нужно срочно отозвать его доступ, удалив этот адрес из файла.
### Условие задания 5 (Сложнее)
# 1. Подготовительный шаг: создайте файл `whitelist.txt` с тремя IP-адресами (`192.168.1.10`, `10.0.0.25`, `203.0.113.42`).
# 2. Прочитайте `whitelist.txt` в режиме `"r"` и соберите в список только те IP, которые **не равны** скомпрометированному `203.0.113.42`.
# 3. Перезапишите `whitelist.txt` в режиме `"w"` новым списком и выведите, сколько доверенных IP осталось.

# adres_ip = ["192.168.1.10""\n", "10.0.0.25""\n", "203.0.113.42""\n"]
# with open("whitelist.txt", "w", encoding="utf-8") as whitelist_file:
#     whitelist_file.writelines(adres_ip)
# ban_ip = "203.0.113.42"
# valid_ip = []
# with open("whitelist.txt", "r", encoding="utf-8") as whitelist_file_r:
#     for line in whitelist_file_r:
#         valid_line = line.strip()
#         if valid_line != ban_ip:
#             valid_ip.append(valid_line + "\n")
#         print(valid_line)
# with open("whitelist.txt", "w", encoding="utf-8") as whitelist_file:
#     whitelist_file.writelines(valid_ip)

# Используя журнал `auth.log` из Задания 4, напишите скрипт защиты, который задействует все четыре режима:
# 1. **Чтение (`"r"`):** построчно прочитайте `auth.log`, разбейте каждую строку по `" | "` и посчитайте в словаре количество статусов `FAILED` для каждого IP.
# 2. Отберите все IP, у которых набралось не менее `3` неудачных попыток.
# 3. **Перезапись (`"w"`):** запишите актуальный список этих IP в файл `blocked_ips.txt` (каждый IP с новой строки, без дубликатов).
# 4. **Безопасное создание (`"x"`):** создайте неизменяемый отчёт об инциденте `incident_2026-12-01.txt` со списком нарушителей и числом их попыток (перехватите `FileExistsError`, чтобы повторный запуск не уничтожил улики).
# 5. **Дописывание (`"a"`):** добавьте в конец файла `security_audit.log` одну итоговую строку о проведённой проверке и заблокированных IP.
MAX_FAILED_ATTEMPTS = 3
failed_by_ip = {}
with open("auth.log", "r", encoding="utf-8") as auth_file:
    for line in auth_file:
        valid_line = line.strip()
        if not valid_line:
            continue
        timestamp, ip_address, username, status = valid_line.split(" | ")
        if status == "FAILED":
            failed_by_ip[ip_address] = failed_by_ip.get(ip_address, 0) + 1
ip_to_block = []
for ip_address, attempts in failed_by_ip.items():
    if attempts >= MAX_FAILED_ATTEMPTS:
        ip_to_block.append(ip_address)
with open("blocked_ips.txt", "w", encoding="utf-8") as blocked_ips_file:
    for line in ip_to_block:
        blocked_ips_file.write(line + "\n")
    # blocked_ips_file.writelines(ip_to_block)
try:
    with open("incident_2026-12-01.txt", "x", encoding="utf-8") as incident_2026_12_01_file:
        incident_2026_12_01_file.write("Отчет об инциденте:\n")
        for line in ip_to_block:
            attempts = failed_by_ip[line]
            incident_2026_12_01_file.write(f"IP: {line} | неудачный попыток: {attempts}\n")
except FileExistsError:
    print("Отчет уже существует")

with open("security_audit.log", "a", encoding="utf-8") as security_audit_log:
    blocked_summary = ", ".join(ip_to_block) if ip_to_block else "нет"
    security_audit_log.write(f"[12.12.2026]проверка завершена. Заблокированно IP ({len(ip_to_block)}): {blocked_summary}\n")
print("Цикл анализа и защиты завершен")




































