def vigenere_encrypt(text, key):
    """Шифрует текст шифром Виженера."""
    result = []
    key = key.upper()
    key_index = 0
    
    for char in text:
        if char.isalpha():  # только буквы шифруем
            # Определяем базу (A=65 для заглавных, a=97 для строчных)
            base = ord('A') if char.isupper() else ord('a')
            
            # Сдвиг от текущей буквы ключа
            shift = ord(key[key_index % len(key)]) - ord('A')
            
            # Шифруем
            encrypted = chr((ord(char) - base + shift) % 26 + base)
            result.append(encrypted)
            
            key_index += 1  # переходим к следующей букве ключа
        else:
            result.append(char)  # не-буквы оставляем как есть
    
    return ''.join(result)


def vigenere_decrypt(text, key):
    """Расшифровывает текст шифром Виженера."""
    result = []
    key = key.upper()
    key_index = 0
    
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            shift = ord(key[key_index % len(key)]) - ord('A')
            
            # Расшифровка — обратный сдвиг
            decrypted = chr((ord(char) - base - shift) % 26 + base)
            result.append(decrypted)
            
            key_index += 1
        else:
            result.append(char)
    
    return ''.join(result)


# Интерактивная часть
print("=== Шифр Виженера ===\n")
text = input("Введите текст для шифрования: ")
key = input("Введите ключевое слово: ")

encrypted = vigenere_encrypt(text, key)
print(f"\nЗашифрованный текст: {encrypted}")

decrypted = vigenere_decrypt(encrypted, key)
print(f"Расшифрованный текст: {decrypted}")