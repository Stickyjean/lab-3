'''#ЗАДАЧА 1
f1 = True
while f1:
    try:
        a = int(input('Введите число A: '))
        f1 = False
    except ValueError:
        print('ОШИБКА! Пожалуйста введите число')

f2 = True
while f2:
    try:
        b = int(input('Введите число B (B > A): '))
        if b > a:
            f2 = False
        else:
            print('B должно быть больше A!')
    except ValueError:
        print('ОШИБКА! Пожалуйста введите число')

s = 0
for i in range(a, b + 1):
    s = s + i ** 2

print(f'\nСумма квадратов чисел от {a} до {b} равна {s}')'''

'''#ЗАДАЧА 2
f3 = True
while f3:
    try:
        n = int(input('Введите кол-во чисел в последовательности: '))
        f3 = False
    except ValueError:
        print('ОШИБКА! Пожалуйста введите число')

sum = 0
active = 1   # 1 = пока чётные, 0 = чётные закончились
i = 0

while i < n:
    try:
        x = int(input(f'Введите {i+1}-е число: '))
        active = active * (1 - x % 2)   # станет 0 на первом нечётном
        sum = sum + x * active
        i = i + 1
    except ValueError:
        print('ОШИБКА! Пожалуйста введите число')

print(f'\nСумма чётных чисел в начале последовательности: {sum}')'''

#задача 3
s = input('Введите строку: ')
k = s.count('.')
s = s.replace('.', '')
print(f'\nСтрока без точек: {s}')
print(f'Количество удаленных символов: {k}')

#задача 4
f = True
while f:
    try:
        n = int(input('Введите длину массива D: '))
        f = False
    except ValueError:
        print('ОШИБКА! Пожалуйста введите число')

D = []
for i in range(n):
    while True:
        try:
            x = int(input(f'Элемент {i}: '))
            D.append(x)
            break
        except ValueError:
            print('ОШИБКА! Введите число')

s = 0
for i in range(1, n, 2):
    s += D[i]

print(f'\nМассив D: {D}')
print(f'Сумма элементов с нечетными индексами: {s}')


#задача 5
A = []
for i in range(8):
    while True:
        try:
            x = int(input(f'Элемент {i}: '))
            A.append(x)
            break
        except ValueError:
            print('ОШИБКА! Введите число')

for i in range(8):
    if A[i] < 15:
        A[i] = A[i] * 2

print(f'\nПреобразованный массив: {A}')