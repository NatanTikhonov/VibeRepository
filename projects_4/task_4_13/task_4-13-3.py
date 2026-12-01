# Факториал N! (блок-схема task_4-2-1)
n = int(input("N = "))

f = 1
i = 1
while i <= n:
    f = f * i
    i = i + 1

print(f"{n}! =", f)
