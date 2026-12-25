import json
# api_conf = "api_config.json"
# try:
#     with open(api_conf, "r", encoding="utf-8") as file:
#         config = json.load(file)
#         print(config)
# except FileNotFoundError:
#     print("Ошибка файл не найден на диске")
# except json.JSONDecodeError as error:
#     print(f"Ошибка файл {api_conf} поврежден {error}")
# else:
#     print(f"Аудит конфигурации: {config['service_name']} (порт {config['port']})")
#     print(type(config))
#     if not config["ssl_enabled"]:
#         print("Риск, SSL отключен!")
#     if "*" in config["allowed_origins"]:
#         print("АПИ открыт для запросов любых сайтов")
#     if config["backup_server"] is None:
#         print("Резервный сервер бекап_сервер не настроен")
# player_j = {
#         "name": "Мира",
#         "coins": 50
# }
# with open("player.json", "w", encoding="utf-8") as file:
#     json.dump(player_j, file, indent=4, ensure_ascii=False)
#
# with open("player.json", "r", encoding="utf-8") as file:
#     read = json.load(file)
#     print(read)
#
# settings = {"name": "Мира",
#         "coins": 50}
# with open("settings.json", "w", encoding="utf-8") as file:
#     json.dump(settings, file, indent=2, ensure_ascii=False)

counts = 0
with open("inventory.json", "r", encoding="utf-8") as file:
    inventory = json.load(file)
    for i in inventory:
        counts += i["count"]
print(f"Всего предметов: {counts}")
        # print(counts)

