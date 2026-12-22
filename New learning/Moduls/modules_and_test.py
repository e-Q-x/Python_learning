MIN_RETRY_COUNT = 0
MAX_RETRY_COUNT = 10
MAX_RAW_RETRY_LENGTH = 4
MIN_PRIORITY = 1
MAX_PRIORITY = 5

def parse_retry_count(raw_value):
    # Контракт:
    # - получает внешнее значение;
    # - возвращает int в диапазоне 0..10;
    # - при ожидаемых неправильных данных возвращает None.
    if type(raw_value) is not str:
        return None

    if len(raw_value) > MAX_RAW_RETRY_LENGTH:
        return None

    retry_count_text = raw_value.strip()

    if retry_count_text == "":
        return None

    try:
        retry_count = int(retry_count_text)
    except ValueError:
        return None

    if retry_count < MIN_RETRY_COUNT or retry_count > MAX_RETRY_COUNT:
        return None

    return retry_count