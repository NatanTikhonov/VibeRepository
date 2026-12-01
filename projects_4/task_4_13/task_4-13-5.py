# Максимальное из N введённых чисел (блок-схема task_4-2-3)
n = int(input("Сколько чисел? N = "))

x = float(input("Число 1: "))
max_value = x
i = 2
while i <= n:
    x = float(input(f"Число {i}: "))
    if x > max_value:
        max_value = x
    i = i + 1

print("Максимальное число:", max_value)
