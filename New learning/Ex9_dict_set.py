player_as_list = ["Mira", 7, 80, True]
player = {
    "name": "Mira",
    "level": 7,
    "energy": 80,
    "online": True,
}
print("Количество полей", len(player), sep=": ")

# Пустые фигурные скобки создают пустой словарь.
empty_player = {}
print(empty_player)
print(type(empty_player))

# Ключи словаря уникальны, а значения могут повторяться.
# Если ключ записан дважды, останется последнее значение.
duplicate_key_record = {
    "status": "new",
    "status": "done",
}
print(duplicate_key_record)

# ------------------------------------------------------------------
# 2. ЧТЕНИЕ ЗНАЧЕНИЯ ПО КЛЮЧУ
# ------------------------------------------------------------------
# Квадратные скобки подходят, когда ключ обязателен и его наличие
# уже гарантировано структурой программы.
player_name = player["name"]
player_level = player["level"]
print("Имя", player_name, sep=": ")
print("Уровень", player_level, sep=": ")
# Отсутствующий ключ вызывает KeyError.
# Строка оставлена комментарием, чтобы урок выполнялся до конца.
# print(player["coins"])
# Оператор in для словаря проверяет ключи, а не значения.
print("energy" in player)
print("coins" in player)
print("Mira" in player)
print("Mira" in player.values())
print(player.values())
test = player.values()
print(type(test))
# print(player["coins"]) ошибка


# ------------------------------------------------------------------
# 3. GET: НЕОБЯЗАТЕЛЬНОЕ ПОЛЕ
# ------------------------------------------------------------------
# get() возвращает значение существующего ключа.
# Для отсутствующего ключа по умолчанию возвращается None.
coins = player.get("coins")
print(coins)
print(coins is None)
# Второй аргумент задает значение для отображения по умолчанию.
# Сам словарь при этом не изменяется.
display_title = player.get("title", "Без титула")
print("Титул", display_title, sep=": ")
print("title" in player)
# get() не различает отсутствующий ключ и существующий ключ со значением None.
# Для такого различия дополнительно используют оператор in.
player_profile = {
    "name": "Mira",
    "guild": None,
}
print(player_profile.get("guild"))
print(player_profile.get("region"))
print("guild" in player_profile)
print("region" in player_profile)
print(player_profile.get("guild", "без гильдии"))
# get() предотвращает KeyError, но не проверяет тип, диапазон,
# допустимость значения или право пользователя.


# ------------------------------------------------------------------
# 4. ДОБАВЛЕНИЕ И ИЗМЕНЕНИЕ ПОЛЕЙ
# ------------------------------------------------------------------
# Присваивание существующему ключу изменяет его значение.
player["energy"] = 65
# Присваивание новому ключу добавляет новую пару.
player["status"] = "active"
print(player)
print("Энергия", player["energy"], sep=": ")
print("Статус", player["status"], sep=": ")
# На первом уроке намеренно не используются update(), setdefault(),
# удаление ключей и объединение словарей.


# ------------------------------------------------------------------
# 5. ПЕРЕБОР СЛОВАРЯ
# ------------------------------------------------------------------
# Обычный for по словарю перебирает ключи.
for field_name in player:
    print("Поле", field_name, sep=": ")
# keys() тоже предоставляет ключи.
for field_name in player.keys():
    print("Ключ", field_name, sep=": ")
# values() предоставляет значения.
for field_value in player.values():
    print("Значение", field_value, sep=": ")
# items() предоставляет пары «ключ, значение».
for field_name, field_value in player.items():
    print(f"{field_name}: {field_value}")
# keys(), values() и items() предназначены для просмотра и перебора.
# Они не являются обычными списками. Нельзя добавлять или удалять ключи
# словаря во время перебора этого же словаря.


# ------------------------------------------------------------------
# 6. ПРАКТИЧЕСКИЙ ШАБЛОН: ПОДСЧЕТ ЧАСТОТ
# ------------------------------------------------------------------
collected_items = [
    "potion",
    "key",
    "potion",
    "map",
    "key",
    "potion",
]
item_counts = {}
for i in collected_items:
    current_count = item_counts.get(i, 0)
    item_counts[i] = current_count +1
print(item_counts)
# {'potion': 3, 'key': 2, 'map': 1}


# ------------------------------------------------------------------
# ЗАДАНИЕ 1. КАРТОЧКА ИГРОКА
# ------------------------------------------------------------------

# Получите значения по ключам. Затем:
# - увеличьте количество монет на 30;
# - добавьте поле "status" со значением "active";
# - выведите указанные поля отдельно.
#
# Ожидаемый результат:
# Имя: Mira
# Уровень: 3
# Монеты: 150
# Статус: active
player = {
    "name": "Mira",
    "level": 3,
    "coins": 120,
}

# TODO: измените словарь и выведите поля.
player["coins"] += 30
# player["status"] = "active"
# print("Имя:", player["name"])
# print("Уровень:", player["level"])
# print("Монеты:", player["coins"])
# print("Статус:", player["status"])

def call_key(dict):
    for i in player:
        print(player[i])

print(call_key(player))


# ------------------------------------------------------------------
# ЗАДАНИЕ 2. ОСТАТКИ ПРЕДМЕТОВ
# ------------------------------------------------------------------

# Для каждого имени из requested_items выведите количество предметов.
# Если ключ отсутствует, используйте значение 0 через get().
# Не добавляйте отсутствующий предмет в исходный словарь.
#
# Ожидаемый результат:
# potion: 3
# shield: 0
# key: 1
stock = {
    "potion": 3,
    "key": 1,
}
requested_items = ["potion", "shield", "key"]

# TODO: напишите цикл.
for item in requested_items:
    if item in stock:
        print(item, stock.get(item, 0), sep=":")
    # print(stock.get(item, 0))

# ------------------------------------------------------------------
# ЗАДАНИЕ 3. ЧАСТОТА СЛОВ
# ------------------------------------------------------------------

# Посчитайте, сколько раз встречается каждое слово.
# Для обновления счетчика используйте get() со значением 0.
# Выведите результат в порядке списка word_order.
# Не печатайте готовый словарь целиком.
#
# Ожидаемый результат:
# python: 3
# bug: 2
# test: 1
words = ["python", "bug", "python", "test", "bug", "python"]
word_order = ["python", "bug", "test"]
word_counts = {}

# TODO: сначала заполните word_counts, затем выведите значения.
for i in words:
    current_count = word_counts.get(i, 0)
    word_counts[i] = current_count + 1
# print(word_counts)

for key, value in word_counts.items():
    print(key, value, sep=":")

# ------------------------------------------------------------------
# 7. СПИСОК СЛОВАРЕЙ
# ------------------------------------------------------------------

# Список задает порядок нескольких объектов,
# а каждый словарь описывает один объект именованными полями.
quests = [
    {
        "title": "Найти карту",
        "completed": True,
    },
    {
        "title": "Открыть башню",
        "completed": False,
    },
    {
        "title": "Вернуться в лагерь",
        "completed": True,
    },
]
completed_quest_count = 0
open_quest_titles = []

for quest_number, quest in enumerate(quests, start=1):
    quest_title = quest["title"]
    quest_is_completed = quest["completed"]

    print(f"{quest_number}. {quest_title}: {quest_is_completed}")

    if quest_is_completed:
        completed_quest_count = completed_quest_count + 1
    else:
        open_quest_titles.append(quest_title)

print("Выполнено", completed_quest_count, sep=": ")
print("Открытые задания", open_quest_titles, sep=": ")


# Прямой доступ через [] здесь допустим, потому что учебные словари
# созданы программой и имеют известную структуру. Внешний список словарей
# потребовал бы ограничения размера и проверки каждой записи.

# ------------------------------------------------------------------
# 8. МНОЖЕСТВО: УНИКАЛЬНЫЕ ЗНАЧЕНИЯ
# ------------------------------------------------------------------

# set хранит уникальные значения без договоренного позиционного порядка.
ability_names = {
    "scan",
    "move",
    "scan",
    "repair",
}
print(ability_names)
print(type(ability_names))
print(len(ability_names))

# Пустое множество создается через set().
# Пустые фигурные скобки уже создают словарь.
empty_abilities = set()
empty_mapping = {}
print(type(empty_abilities))
print(type(empty_mapping))


# ------------------------------------------------------------------
# 9. ADD, IN И УДАЛЕНИЕ ПОВТОРОВ
# ------------------------------------------------------------------

known_locations = {"camp", "tower"}

# add() добавляет один элемент. Повторное добавление ничего не дублирует.
known_locations.add("cave")
known_locations.add("camp")
print("tower" in known_locations)
print("river" not in known_locations)
print("Известных мест", len(known_locations), sep=": ")

# Множество можно создать из списка, когда порядок и количество повторов
# не имеют значения.
visited_locations = ["camp", "tower", "camp", "cave", "tower"]
unique_visited_locations = set(visited_locations)

print("Всего посещений", len(visited_locations), sep=": ")
print("Уникальных мест", len(unique_visited_locations), sep=": ")


# Если требуется удалить повторы и сохранить первое появление,
# используется уже знакомая связка множества и списка.
event_ids = [104, 101, 104, 203, 101, 104]
seen_event_ids = set()
unique_event_ids = []
repeated_event_count = 0

for event_id in event_ids:
    if event_id in seen_event_ids:
        repeated_event_count = repeated_event_count + 1
        continue

    seen_event_ids.add(event_id)
    unique_event_ids.append(event_id)

print("ID без повторов", unique_event_ids, sep=": ")
print("Повторных ID", repeated_event_count, sep=": ")

# ------------------------------------------------------------------
# 10. ОПЕРАЦИИ НАД МНОЖЕСТВАМИ
# ------------------------------------------------------------------

scout_skills = {"map", "tracking", "first-aid"}
engineer_skills = {"repair", "first-aid", "electronics"}
# union() возвращает все уникальные элементы двух множеств.
all_team_skills = scout_skills.union(engineer_skills)
print(all_team_skills)

# intersection() возвращает общие элементы.
shared_skills = scout_skills.intersection(engineer_skills)
print(shared_skills)

# difference() возвращает элементы левого множества,
# отсутствующие в правом. Направление операции важно.
scout_only_skills = scout_skills.difference(engineer_skills)
engineer_only_skills = engineer_skills.difference(scout_skills)
print(scout_only_skills)
print(engineer_only_skills)

# issubset() проверяет, входят ли все требуемые элементы в доступный набор.
required_mission_skills = {"map", "repair"}
mission_has_required_skills = required_mission_skills.issubset(
    all_team_skills
)

# ------------------------------------------------------------------
# 11. СВЯЗКА DICT + SET: ALLOWLIST ПОЛЕЙ
# ------------------------------------------------------------------

# Allowlist — это явный набор разрешенных ключей.
# Словарь изображает уже разобранное тело внешнего запроса.
# Все его ключи и значения по-прежнему считаются недоверенными.
incoming_payload = {
    "title": "Suspicious login",
    "priority": 3,
    "category": "security",
    "is_admin": True,
}
allowed_field_names = {"title", "priority", "category"}
required_field_names = {"title", "priority"}
maximum_field_count = 10
# Сначала выполняется самая дешевая проверка размера структуры.
# В реальном HTTP-сервисе размер тела запроса дополнительно ограничивают
# еще до его разбора и создания словаря в памяти.
field_count_is_valid = len(incoming_payload) <= maximum_field_count
requested_field_names = set()
unexpected_field_names = set()
all_fields_are_allowed = False
all_required_fields_are_present = False
if field_count_is_valid:
    requested_field_names = set(incoming_payload.keys())
    unexpected_field_names = requested_field_names.difference(
        allowed_field_names
    )
    all_fields_are_allowed = requested_field_names.issubset(
        allowed_field_names
    )
    all_required_fields_are_present = required_field_names.issubset(
        requested_field_names
    )

payload_shape_is_valid = (
    field_count_is_valid
    and all_fields_are_allowed
    and all_required_fields_are_present
)

print("Лишнее поле is_admin", "is_admin" in unexpected_field_names, sep=": ")
print("Структура запроса допустима", payload_shape_is_valid, sep=": ")
# Безопасное значение по умолчанию — пустой результат.
# Неизвестные поля приводят к отклонению всего пакета.

selected_payload = {}
if payload_shape_is_valid:
    for field_name, field_value in incoming_payload.items():
        selected_payload[field_name] = field_value

    # owner_id получает доверенное серверное значение.
    authenticated_user_id = 42
    selected_payload["owner_id"] = authenticated_user_id

    print("Структура запроса принята")
else:
    print("Запрос отклонен из-за структуры полей")


print("Выбрано полей", len(selected_payload), sep=": ")


# Результат называется selected_payload, а не safe_payload:
# allowlist ключей еще не проверяет типы, длины, диапазоны и бизнес-правила.
# role, is_admin, owner_id, balance и права нельзя принимать от клиента.

# ------------------------------------------------------------------
# ------------------------------------------------------------------
# ------------------------------------------------------------------
# ------------------------------------------------------------------
# ------------------------------------------------------------------
# ------------------------------------------------------------------
# ЗАДАНИЕ 4. СПИСОК СЛОВАРЕЙ
# ------------------------------------------------------------------

# Добавьте в urgent_open_ids идентификаторы инцидентов, которые:
# - еще не закрыты;
# - имеют приоритет 4 или 5.
#
# Порядок должен совпадать с исходным списком.
#
# Ожидаемый результат:
# Срочные открытые инциденты: ['INC-102', 'INC-104']
incidents = [
    {"id": "INC-101", "priority": 2, "closed": False},
    {"id": "INC-102", "priority": 5, "closed": False},
    {"id": "INC-103", "priority": 4, "closed": True},
    {"id": "INC-104", "priority": 4, "closed": False},
]
urgent_open_ids = []
urgent_closed_ids = []
# TODO: переберите список словарей.
def search_incidents(incident):
    for i in incidents:
        if i["closed"] == False and i["priority"] in {4,5}:
            urgent_open_ids.append(i["id"])
    return urgent_open_ids
print("Срочные открытые инциденты:", search_incidents(incidents))

# ------------------------------------------------------------------
# ЗАДАНИЕ 5. УНИКАЛЬНЫЕ ПОСЕТИТЕЛИ
# ------------------------------------------------------------------

# Создайте множество уникальных имен. Само множество не печатайте,
# потому что порядок его элементов не гарантирован.
#
# Ожидаемый результат:
# Уникальных посетителей: 3
# anna была: True
# olga была: False
visitors = ["anna", "boris", "anna", "sergey", "boris"]

# TODO: создайте множество и выведите количество и проверки in.
set_visitors = set(visitors)
print("Уникальных посетителей:", len(set_visitors))
print("anna была:", "anna" in visitors)
print("olga была:", "olga" in visitors)

# ------------------------------------------------------------------
# ЗАДАНИЕ 6. УНИКАЛЬНЫЕ ТЕГИ В ПОРЯДКЕ ПОЯВЛЕНИЯ
# ------------------------------------------------------------------

# Сначала нормализуйте каждый тег через strip() и casefold().
# Затем создайте пустое множество seen_tags, пустой список unique_tags
# и счетчик repeated_tag_count.
#
# При первом появлении тега добавьте его и в seen_tags, и в unique_tags.
# При повторе увеличьте repeated_tag_count.
# Нельзя просто превращать множество обратно в список: исходный порядок
# появления элементов в результате не гарантируется.
#
# Ожидаемый результат:
# Уникальные теги: ['python', 'bug', 'testing', 'security']
# Повторных тегов: 2
raw_tags = [" Python ", "bug", "PYTHON", " testing ", "Bug", "security"]
seen_tags = set()
unique_tags = []
repeated_tag_count = 0

# TODO: напишите цикл.
for i in raw_tags:
    valid_raw = i.strip().casefold()
    if valid_raw in seen_tags:
        repeated_tag_count += 1
    seen_tags.add(valid_raw)
    if valid_raw not in unique_tags:
        unique_tags.append(valid_raw)

print("Повторных тегов:", repeated_tag_count)
# print(seen_tags)
print("уникальные теги:", unique_tags)

# ------------------------------------------------------------------
# ЗАДАНИЕ 7. ОПЕРАЦИИ НАД МНОЖЕСТВАМИ
# ------------------------------------------------------------------

# Получите общие, недостающие и все упомянутые разрешения через
# intersection(), difference() и union().
# Проверьте наличие "delete" в current_permissions и в результате
# difference() для недостающих разрешений.
# difference() разница
# union() союз
# intersection() пересечение
# Не печатайте множества целиком. Выведите только указанные свойства,
# чтобы результат не зависел от порядка элементов.
#
# Ожидаемый результат:
# Общих разрешений: 2
# Удаление доступно сейчас: False
# Удаление отсутствует: True
# Всего упомянуто: 4
current_permissions = {"read", "comment", "export"}
required_permissions = {"read", "export", "delete"}

# TODO: получите три результата и выведите len() и проверки in.
print("Общих разрешений:", len(current_permissions.intersection(required_permissions)))
print("Всего упомянуто:", len(current_permissions.union(required_permissions)))
print("Удаление доступно сейчас:", "delete" in current_permissions)
print("Удаление отсутствует:", "delete" in required_permissions.difference(current_permissions))

# ------------------------------------------------------------------
# ЗАДАНИЕ 8. ПРОВЕРКА ВНЕШНИХ ПОЛЕЙ
# ------------------------------------------------------------------

# Задание со звездочкой.
# Представьте, что incoming_profile получен от внешнего клиента.
# Клиенту разрешено изменять только поля из allowed_fields.
#
# Создайте новый словарь selected_profile.
# Переберите пары через items().
#
# Если ключ разрешен:
# - скопируйте его и значение в selected_profile.
#
# Если ключ не разрешен:
# - не копируйте его;
# - добавьте имя ключа в rejected_fields.
#
# Нельзя переносить весь incoming_profile через update().
# Значения role, balance и owner_id нельзя принимать от клиента.
#
# selected_profile — только промежуточный результат выбора полей, а не
# готовые безопасные данные. Если rejected_fields не пуст, строгий контракт
# требует отклонить весь запрос. Даже разрешенные значения еще нужно
# проверить по типу, длине, формату и бизнес-правилам.
#
# Ожидаемый результат:
# Разрешенных полей: 2
# Отклоненных полей: 3
# Поле role отклонено: True
# Поле balance отклонено: True
# Поле owner_id отклонено: True
# Все имена полей разрешены: False
incoming_profile = {
    "display_name": "Sergey",
    "city": "Moscow",
    "role": "admin",
    "balance": 1_000_000,
    "owner_id": 999,
}
allowed_fields = {"display_name", "city"}
selected_profile = {}
rejected_fields = []

# TODO: переберите incoming_profile.items(), заполните оба результата
# и выведите их размеры, проверки in и результат проверки имен полей.
for key, value in incoming_profile.items():
    if key in allowed_fields:
        selected_profile[key] = value
    else:
        rejected_fields.append(key)

print("Разрешенных полей:", len(selected_profile))
print("Отклоненных полей:", len(rejected_fields))
print("Поле role отклонено:", "role" in rejected_fields)
print("Поле balance отклонено:", "balance" not in selected_profile)
print("Поле owner_id отклонено:", "owner_id" not in selected_profile)
print("Все имена полей разрешены:", set(incoming_profile.keys()).issubset(allowed_fields))
if not rejected_fields:
    pass
else:
    print("Отклонить")

# ------------------------------------------------------------------
# САМОПРОВЕРКА
# ------------------------------------------------------------------

# 1. Что проверяет in для словаря: ключи или значения?
# 2. Чем чтение через [] отличается от get()?
# 3. Почему get() не является валидацией?
# 4. Что произойдет при присваивании по новому ключу?
# 5. Почему {} не является пустым множеством?
# 6. Что теряется при преобразовании списка в set?
# 7. Почему порядок множества нельзя использовать в интерфейсе?
# 8. Почему allowlist полей не проверяет значения и права пользователя?


# Безопасность
# В активных заданиях 1–8 риск несущественный: используются небольшие
# данные, заданные преподавателем прямо в коде.
#
# Внешний словарь может содержать служебные поля role, owner_id, is_admin
# или balance, неправильные типы, слишком много ключей и огромные значения.
#
# Последствие: mass assignment — автоматический перенос всех присланных
# полей во внутренний объект — может изменить чужой объект, повысить права,
# привести к утечке данных или расходу памяти. Удаление повторов через set
# может скрыть повтор критичной операции и ее исходный порядок.
#
# Небезопасно: переносить входной словарь целиком во внутреннюю модель,
# молча продолжать работу после запрещенного поля, считать get() валидацией
# или доверять набору прав из тела запроса.
#
# Продакшен: выбирать поля по точному allowlist, отдельно проверять тип,
# длину, диапазон и бизнес-правила каждого значения. Служебные поля и права
# получает сервер из доверенного состояния. После чтения ID отдельно
# проверяется разрешение текущего пользователя на конкретный объект.
# Для критичных операций также нужны лимиты, аудит, идемпотентность,
# транзакции и негативные тесты. Это локальное учебное ДЗ.