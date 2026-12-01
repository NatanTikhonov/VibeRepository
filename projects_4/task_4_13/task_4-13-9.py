# Сумма нечётных элементов массива (блок-схема task_4-3-3)
array = [4, -2, 7, 0, 5, -9, 3]
n = len(array)

s = 0
i = 0
while i < n:
    if array[i] % 2 != 0:
        s = s + array[i]
    i = i + 1

print("Массив:", array)
print("Сумма нечётных элементов:", s)
