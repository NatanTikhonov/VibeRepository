# Среднее арифметическое всех элементов массива (блок-схема task_4-3-1)
array = [4, -2, 7, 0, 5, -9, 3]
n = len(array)

s = 0
i = 0
while i < n:
    s = s + array[i]
    i = i + 1

avg = s / n
print("Массив:", array)
print("Среднее арифметическое:", avg)
