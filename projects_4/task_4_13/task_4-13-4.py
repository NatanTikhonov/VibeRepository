# Сумма первых N натуральных чисел (блок-схема task_4-2-2)
n = int(input("N = "))

s = 0
i = 1
while i <= n:
    s = s + i
    i = i + 1

print("Сумма:", s)
