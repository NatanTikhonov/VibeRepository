import numpy as np
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
from scipy.cluster import hierarchy

# Данные: 10 студентов × 6 предметов (генерация по образцу примера урока)
np.random.seed(7)
subjects = ["Мат", "Физ", "Хим", "Ист", "Биол", "Лит"]
students = [f"Студент {i + 1}" for i in range(10)]
raw = np.random.normal(65, 10, (10, 6))
raw[:4, :3] += 15    # студенты 1-4 сильнее в Мат, Физ, Хим
raw[6:, 3:] += 15    # студенты 7-10 сильнее в Ист, Биол, Лит
raw = np.clip(raw, 30, 100)

# z-score по строкам: (x - среднее строки) / std строки
row_mean = raw.mean(axis=1).reshape(10, 1)
row_std = raw.std(axis=1).reshape(10, 1)
z = (raw - row_mean) / row_std

# Иерархическая кластеризация строк и столбцов (метод Уорда)
row_link = hierarchy.linkage(z, method="ward")
col_link = hierarchy.linkage(z.T, method="ward")
row_order = hierarchy.leaves_list(row_link)
col_order = hierarchy.leaves_list(col_link)

# Переставляем матрицу и подписи в порядке листьев дендрограмм
z_sorted = z[row_order][:, col_order]
students_sorted = [students[i] for i in row_order]
subjects_sorted = [subjects[i] for i in col_order]

# Сетка: дендрограмма сверху, слева, heatmap, пустой столбец под подписи, colorbar
fig = plt.figure(figsize=(12, 9))
gs = GridSpec(2, 4, width_ratios=[1.2, 4, 0.8, 0.2], height_ratios=[1.2, 4],
              wspace=0.03, hspace=0.03)

# Дендрограмма столбцов сверху
ax_top = fig.add_subplot(gs[0, 1])
hierarchy.dendrogram(col_link, ax=ax_top, orientation="top", no_labels=True,
                     color_threshold=0, above_threshold_color="black")
ax_top.axis("off")

# Дендрограмма строк слева (ось Y переворачиваем, чтобы порядок совпал с imshow)
ax_left = fig.add_subplot(gs[1, 0])
hierarchy.dendrogram(row_link, ax=ax_left, orientation="left", no_labels=True,
                     color_threshold=0, above_threshold_color="black")
ax_left.invert_yaxis()
ax_left.axis("off")

# Heatmap
ax_hm = fig.add_subplot(gs[1, 1])
im = ax_hm.imshow(z_sorted, cmap="RdBu_r", vmin=-2, vmax=2, aspect="auto")
# числа в ячейках: белые на тёмных клетках (|z| > 1.5)
for i in range(10):
    for j in range(6):
        if abs(z_sorted[i, j]) > 1.5:
            text_color = "white"
        else:
            text_color = "black"
        ax_hm.text(j, i, f"{z_sorted[i, j]:.1f}", ha="center", va="center",
                   fontsize=9, color=text_color)
ax_hm.set_xticks(range(6))
ax_hm.set_xticklabels(subjects_sorted)
ax_hm.set_yticks(range(10))
ax_hm.set_yticklabels(students_sorted)
ax_hm.yaxis.tick_right()
for i in range(11):
    ax_hm.axhline(i - 0.5, color="white", lw=1)
for j in range(7):
    ax_hm.axvline(j - 0.5, color="white", lw=1)

# Шкала цвета
ax_cb = fig.add_subplot(gs[1, 3])
fig.colorbar(im, cax=ax_cb, label="z-score внутри строки")

fig.suptitle("Кластеризованная heatmap: 10 студентов × 6 предметов (z-score по строкам)",
             fontsize=13)

# Кластеры: режем дерево на 2 группы
row_clusters = hierarchy.fcluster(row_link, 2, criterion="maxclust")
col_clusters = hierarchy.fcluster(col_link, 2, criterion="maxclust")
print("Порядок студентов:", students_sorted)
print("Порядок предметов:", subjects_sorted)
for c in [1, 2]:
    print(f"Кластер студентов {c}:", [students[i] for i in range(10) if row_clusters[i] == c])
for c in [1, 2]:
    print(f"Кластер предметов {c}:", [subjects[j] for j in range(6) if col_clusters[j] == c])

plt.savefig("task_7-13_2.png", dpi=150)
plt.show()
