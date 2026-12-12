import re
from collections import Counter

print("=== Анализ текста: топ-10 самых частых слов ===\n")

# Получаем текст от пользователя
text = input("Введите текст для анализа:\n")

# Приводим к нижнему регистру, чтобы "Слово" и "слово" считались одинаково
text = text.lower()

# С помощью регулярки вытаскиваем все слова (буквы и цифры)
# \w+ означает "одно или более словесных символов"
words = re.findall(r'\w+', text)

# Считаем частоту каждого слова
word_freq = Counter(words)

# Выводим топ-10
print("\n--- Топ-10 самых частых слов ---")
top_10 = word_freq.most_common(10)

if not top_10:
    print("Текст пуст или не содержит слов.")
else:
    for i, (word, count) in enumerate(top_10, 1):
        print(f"{i:2}. {word:<15} — {count} раз(а)")

# Общая статистика для полноты
print(f"\nВсего слов в тексте: {len(words)}")
print(f"Уникальных слов: {len(word_freq)}")