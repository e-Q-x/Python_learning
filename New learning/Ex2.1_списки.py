# ------------------------------------------------------------------
# 1. ЗАЧЕМ НУЖЕН СПИСОК
# ------------------------------------------------------------------
# Без списка для каждого события потребовалась бы отдельная переменная.
first_event = "login_failed"
second_event = "access_denied"
third_event = "password_changed"
print(first_event)
print(second_event)
print(third_event)
# list хранит упорядоченную последовательность значений.
# Элементы записываются в квадратных скобках через запятую.
security_events = [
    "login_failed",
    "access_denied",
    "password_changed",
]
print(type(security_events))
empty_events = []
# empty_events = list()
print(len(security_events),len(empty_events),sep= "\n")
print(security_events)
print(security_events[-1])
security_events[0] = "new event"
security_events[0] = security_events[0] + " 25"
print(security_events)
print(empty_events.append('event'))
print(empty_events)
