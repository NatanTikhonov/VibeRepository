import numpy as np
import matplotlib.pyplot as plt
from scipy.ndimage import uniform_filter1d

# Данные: три группы по 20 студентов, 16 недель
np.random.seed(11)
n_students = 20
n_weeks = 16
weeks = np.arange(1, n_weeks + 1)

# Группа A: высокая активность
group_a = (np.random.rand(n_students, n_weeks) < 0.80).astype(int)
# Группа B: средняя активность и всплеск на неделе 10
group_b = (np.random.rand(n_students, n_weeks) < 0.50).astype(int)
group_b[:, 9] = (np.random.rand(n_students) < 0.95).astype(int)
# Группа C: низкая активность
group_c = (np.random.rand(n_students, n_weeks) < 0.25).astype(int)

groups = [("Группа A (rate = 0.80)", group_a, "#55A868"),
          ("Группа B (rate = 0.50, всплеск на нед. 10)", group_b, "#DD8452"),
          ("Группа C (rate = 0.25)", group_c, "#C44E52")]

fig, axes = plt.subplots(2, 3, figsize=(18, 8), sharex=True,
                         gridspec_kw={"height_ratios": [3, 1.3]})

for col in range(3):
    title, events, color = groups[col]
    ax_r = axes[0][col]
    ax_p = axes[1][col]

    # Латентность: номер первой недели, когда студент пришёл
    first_event = np.zeros(n_students)
    for i in range(n_students):
        if events[i].sum() > 0:
            first_event[i] = np.argmax(events[i] == 1) + 1
        else:
            first_event[i] = n_weeks + 1   # ни разу не пришёл, ставим в конец
    order = np.argsort(first_event, kind="stable")
    events_sorted = events[order]

    # Raster, строки отсортированы по латентности
    for i in range(n_students):
        ax_r.vlines(weeks[events_sorted[i] == 1], i + 0.6, i + 1.4, color=color, lw=2)
    for i in range(n_students + 1):
        ax_r.axhline(i + 0.5, color="lightgray", lw=0.5)
    ax_r.set_ylim(0.5, n_students + 0.5)
    ax_r.set_yticks([1, 5, 10, 15, 20])
    ax_r.invert_yaxis()
    ax_r.set_title(title, fontsize=11)

    # PSTH и сглаженная линия (скользящее среднее по 3 неделям)
    psth = events.sum(axis=0)
    smooth = uniform_filter1d(psth.astype(float), size=3)
    ax_p.bar(weeks, psth, color=color, edgecolor="white", width=0.8)
    ax_p.plot(weeks, smooth, color="black", lw=2, label="Сглаженная")
    ax_p.set_ylim(0, n_students + 1)
    ax_p.set_xticks(weeks)
    ax_p.set_xlabel("Неделя")
    ax_p.grid(axis="y", alpha=0.4)

    # Насколько выражен всплеск на неделе 10
    other_weeks = np.delete(psth, 9)
    print(f"{title}: неделя 10 = {psth[9]}, в среднем в другие недели = "
          f"{other_weeks.mean():.1f}, отношение = {psth[9] / other_weeks.mean():.2f}")
    print(f"   латентность (первая неделя): {np.sort(first_event).astype(int)}")

axes[0][0].set_ylabel("Студент (сортировка по первому посещению)")
axes[1][0].set_ylabel("PSTH, чел.")
axes[1][0].legend(fontsize=9, loc="lower left")
fig.suptitle("Многоусловный raster plot + PSTH для трёх групп", fontsize=14)

plt.tight_layout()
plt.savefig("task_7-14_3.png", dpi=150)
plt.show()
