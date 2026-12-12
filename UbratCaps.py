import re

text='Это тест и просто ТЕСТ!!!'
result=re.sub(r'тест', 'тест', text, flags=re.IGNORECASE)
print(result)