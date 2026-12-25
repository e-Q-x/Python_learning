# Создаем словарь Python со вложенными типами: строками, числом, булевым значением, списком и None
import json
api_config = {
    "service_name": "Сервис авторизации",
    "port": 8080,
    "ssl_enabled": False,
    "max_login_attempts": 5,
    "allowed_origins": ["https://app.company.local", "*"],
    "backup_server": None,
}
with open("api_config.json", "w", encoding="utf-8") as file:
    json.dump(api_config, file, indent=4, ensure_ascii=False)

