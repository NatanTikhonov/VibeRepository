import numpy as np
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec

# Данные: посещаемость 20 студентов за 16 недель, вероятность прийти 0.75
np.random.seed(7)
n_students = 20
n_weeks = 16
weeks = np.arange(1, n_weeks + 1)
attend = (np.random.rand(n_students, n_weeks) < 0.75).astype(int)
attend[:, 7:9] = 0   # недели 8-9: каникулы, никого нет
attend[:, 15] = 1    # неделя 16: экзамен, пришли все

fig = plt.figure(figsize=(13, 9))
gs = GridSpec(2, 1, height_ratios=[3, 1], hspace=0.08)
ax_r = fig.add_subplot(gs[0])
ax_p = fig.add_subplot(gs[1], sharex=ax_r)

# Raster: вертикальный тик в каждую неделю, когда студент пришёл
for i in range(n_students):
    event_weeks = weeks[attend[i] == 1]
    ax_r.vlines(event_weeks, i + 0.6, i + 1.4, color="#4C72B0", lw=2.5)

# Разделители строк
for i in range(n_students + 1):
    ax_r.axhline(i + 0.5, color="lightgray", lw=0.6)

ax_r.axvspan(7.5, 9.5, color="#E63946", alpha=0.08, label="Каникулы")
ax_r.axvline(16, color="#E63946", lw=1.5, linestyle="--", label="Экзамен")
ax_r.set_ylim(0.5, n_students + 0.5)
ax_r.set_yticks(range(1, n_students + 1))
ax_r.set_yticklabels([f"Студент {i:02d}" for i in range(1, n_students + 1)], fontsize=8)
ax_r.invert_yaxis()   # студент 01 сверху
ax_r.set_ylabel("Студент")
ax_r.set_title("Raster plot посещаемости + PSTH")
ax_r.legend(loc="upper left", bbox_to_anchor=(1.0, 1.0))
ax_r.tick_params(labelbottom=False)

# PSTH: сколько студентов пришло в каждую неделю
psth = attend.sum(axis=0)
ax_p.bar(weeks, psth, color="#4C72B0", edgecolor="white", width=0.8)
ax_p.axvspan(7.5, 9.5, color="#E63946", alpha=0.08)
ax_p.axvline(16, color="#E63946", lw=1.5, linestyle="--")
ax_p.set_xticks(weeks)
ax_p.set_xlim(0.4, n_weeks + 0.6)
ax_p.set_xlabel("Неделя семестра")
ax_p.set_ylabel("Пришли, чел.")
ax_p.grid(axis="y", alpha=0.4)

# Неделя с максимальной посещаемостью без учёта экзамена
print("PSTH по неделям:", psth)
psth_no_exam = psth[:15]
best_week = np.argmax(psth_no_exam) + 1
print(f"Максимум без экзамена: неделя {best_week}, пришли {psth_no_exam.max()} из {n_students}")
print("Все недели с этим максимумом:", weeks[:15][psth_no_exam == psth_no_exam.max()])

plt.savefig("task_7-14_1.png", dpi=150, bbox_inches="tight")
plt.show()
