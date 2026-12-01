# Минимальное из четырёх чисел (блок-схема task_4-1-1)
a = float(input("a = "))
b = float(input("b = "))
c = float(input("c = "))
d = float(input("d = "))

min_value = a
if b < min_value:
    min_value = b
if c < min_value:
    min_value = c
if d < min_value:
    min_value = d

print("Минимальное число:", min_value)
