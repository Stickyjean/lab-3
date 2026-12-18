#задание 1
a = int(input("A: "))
b = int(input("B: "))
s = 0
for i in range(a, b + 1):
    s += i ** 2
print("Сумма квадратов:", s)

#задание 2
s = 0
x = int(input("Введите число: "))
while x % 2 == 0:
    s += x
    x = int(input("Введите число: "))
print("Сумма подряд идущих чётных:", s)


s = input("Введите строку: ")
count = s.count('.')
s = s.replace('.', '')
print("Строка без точек:", s)
print("Количество удаленных символов:", count)

# задание 1
n = int(input("Длина массива: "))
d = [int(input(f"Элемент {i}: ")) for i in range(n)]
s = sum(d[1::2])  # Сумма элементов с нечетными индексами (1, 3, 5...)
print("Массив D:", d)
print("Сумма:", s)

# задание 2
arr = [int(input(f"Элемент {i}: ")) for i in range(8)]
for i in range(len(arr)):
    if arr[i] < 15:
        arr[i] *= 2
print("Преобразованный массив:", arr)
