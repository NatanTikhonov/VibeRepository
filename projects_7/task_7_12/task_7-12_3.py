import numpy as np
import matplotlib.pyplot as plt

# Данные 1: число студентов на 5 предметах по 12 месяцам, сумма растёт
np.random.seed(12)
months = ["Янв", "Фев", "Мар", "Апр", "Май", "Июн",
          "Июл", "Авг", "Сен", "Окт", "Ноя", "Дек"]
subjects = ["Математика", "Физика", "Химия", "История", "Биология"]
colors = ["#4C72B0", "#DD8452", "#55A868", "#C44E52", "#8172B2"]
start = np.array([20, 14, 12, 10, 8])     # значения в январе
growth = np.array([2.0, 1.5, 1.2, 0.8, 1.0])  # прирост в месяц
monthly = np.zeros((5, 12))
for i in range(5):
    monthly[i] = start[i] + growth[i] * np.arange(12) + np.random.normal(0, 1.5, 12)
monthly = np.round(monthly)

# Данные 2: сдали с первого раза и пересдавали (из примера урока)
first_try = np.array([32, 21, 18, 15, 14])
retake = np.array([8, 12, 6, 10, 5])

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(17, 6.5),
                               gridspec_kw={"width_ratios": [1.6, 1]})

# Временной stacked bar
x = np.arange(12)
bottom = np.zeros(12)
for i in range(5):
    ax1.bar(x, monthly[i], bottom=bottom, color=colors[i], edgecolor="white",
            width=0.7, label=subjects[i])
    bottom += monthly[i]

# Пунктир по итоговым значениям (накопленный bottom)
ax1.plot(x, bottom, color="black", linestyle="--", marker="o", markersize=4,
         label="Итого")
ax1.set_xticks(x)
ax1.set_xticklabels(months)
ax1.set_xlabel("Месяц")
ax1.set_ylabel("Количество студентов")
ax1.set_title("Студенты по предметам за год")
ax1.legend(loc="upper left", fontsize=9)
ax1.grid(axis="y", alpha=0.4)
print(f"Сумма: январь {bottom[0]:.0f}, декабрь {bottom[-1]:.0f}")

# Дивергентный bar: справа сдавшие, слева пересдавшие (отрицательные)
y = np.arange(5)
ax2.barh(y, first_try, color="#4C72B0", edgecolor="white", height=0.55,
         label="Сдали с первого раза")
ax2.barh(y, -retake, color="#E63946", edgecolor="white", height=0.55,
         label="Пересдавали")
for i in range(5):
    ax2.text(first_try[i] + 0.5, i, str(first_try[i]), va="center")
    ax2.text(-retake[i] - 0.5, i, str(retake[i]), va="center", ha="right")
ax2.axvline(0, color="black", lw=1.5)
ax2.set_yticks(y)
ax2.set_yticklabels(subjects)
ax2.invert_yaxis()
ax2.set_xlim(-18, 38)
ax2.set_xlabel("Количество студентов")
ax2.set_title("Сдали с первого раза и пересдавали")
ax2.legend(loc="lower right", fontsize=9)
ax2.grid(axis="x", alpha=0.4)

# Доля пересдач по каждому предмету
retake_share = retake / (first_try + retake) * 100
for i in range(5):
    print(f"{subjects[i]}: пересдач {retake_share[i]:.1f}%")
print("Наибольшая доля пересдач:", subjects[np.argmax(retake_share)])

plt.tight_layout()
plt.savefig("task_7-12_3.png", dpi=150)
plt.show()
