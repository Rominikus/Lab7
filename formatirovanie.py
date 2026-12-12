students=[
    ('Иван', 25, 4.5),
    ('Мария', 22, 4.85),
    ('Петр', 30, 4.2),
    ('Анна', 20, 4.95),
]

#Заголовок
print(f'{'':<10} {'':>8} {'':>8}')
print('-'*28)

#Данные
for name, age, gpa in students:
    print(f'{name:<10} {age:>8} {gpa:>8.2f}')

#Итого
print('-'*28)
avg_gpa=sum(s[2] for s in students)/len(students)
print(f'{'':<10} {'':>8} {avg_gpa:>8.2f}')