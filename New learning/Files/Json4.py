#У нас есть файл users_db.json — реестр учётных записей бэкенда. У аналитика Марии случайно остались лишние права "delete_db", а её учётная запись попала под подозрение в утечке. Нужно срочно заблокировать Марию, отобрать у неё право на удаление базы и заодно зарегистрировать нового служебного бота "scanner_bot".
# Подготовка: создайте стартовый файл users_db.json с двумя пользователями ("admin" и "maria"), где у каждого указаны role, is_blocked и список permissions.
# Прочитайте users_db.json через with open(..., "r") и json.load().
# В памяти обновите словарь:
# поставьте "maria" статус "is_blocked": True;
# удалите "delete_db" из её списка permissions (если оно там есть);
# добавьте нового пользователя "scanner_bot" с ролью "service", "is_blocked": False и правами ["read_logs"].
# Перезапишите users_db.json обновлённым словарём через with open(..., "w") и json.dump().
import json

with open("user_db.json", "r", encoding="utf-8") as file:
    users = json.load(file)
    print(type(users))
if "maria" in users:
    users["maria"]["is_blocked"] = True
    if "delete_db" in users["maria"]["permissions"]:
        users["maria"]["permissions"].remove("delete_db")

users["scanner_bot"] = {
    "role": "service",
   "is_blocked": False,
   "permissions": [
     "read_logs"
   ]
}
print(users)

with open("user_db.json", "w", encoding="utf-8") as file:
    json.dump(users, file, indent=4, ensure_ascii=False)