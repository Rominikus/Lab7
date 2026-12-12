import re

# Пример лог-файла (можно сохранить в log.txt)
log_text = """2026-11-07 14:23:01 [INFO] Пользователь вошёл в систему
2026-11-07 14:23:15 [ERROR] Не удалось подключиться к базе данных
2026-11-07 14:24:02 [WARNING] Медленный запрос
2026-11-07 14:25:10 [ERROR] Файл не найден: data.txt
2026-11-07 14:26:00 [INFO] Сессия завершена
2026-11-07 14:27:45 [ERROR] Превышено время ожидания ответа"""

# Регулярное выражение: дата, время, уровень ERROR и сообщение
pattern = re.compile(
    r'(\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}:\d{2})\s+\[ERROR\]\s+(.+)'
)

print("=== Найденные ошибки ===\n")
for match in pattern.finditer(log_text):
    timestamp = match.group(1)
    message = match.group(2)
    print(f"Время: {timestamp}")
    print(f"Ошибка: {message}\n")