import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from datetime import date, timedelta

# Sprint 2: 2 al 15 de noviembre de 2026 (14 días)
days = [date(2026, 11, 2) + timedelta(d) for d in range(14)]
labels = [d.strftime("%d-%b").replace("Nov", "nov") for d in days]
x = list(range(14))

TOTAL_H = 88   # 58 h de las 12 tareas de HU03-HU06 + 30 h de #62 a #67
TOTAL_P = 12


def ideal(total):
    return [total - total * i / 13 for i in x]


# Plan interno del cronograma: historias el 8 nov. (58 h) y manejo de recursos el 15 nov. (30 h)
plan_h = [88 - 58 * i / 6 for i in range(7)] + [30 - 30 * (i + 1) / 7 for i in range(7)]

# Horas restantes al final de cada día (hora Colombia). Una tarea está terminada cuando su PR
# se integra a develop; las de perfilamiento y la #67 cuando se cierra el issue.
# 8 nov.: PR #54, #56, #57 y #58 (HU05, HU03, HU04 y HU06: 58 h)
# 12 nov.: PR #68 (#62, 4 h), #69 y #70 (#63, 2 + 2 h)
# 14 nov.: PR #71 (#63 de HU04, 2 h)
# 15 nov.: PR #72 a #76 (#63, 2 h), #64, #65, #66 (4 h c/u) y #67 (6 h)
real_h = [88] * 6 + [30, 30, 30, 30, 22, 22, 20, 0]
real_p = [12] * 6 + [0] * 8

fig, axs = plt.subplots(1, 2, figsize=(13, 4.8), dpi=150)
fig.patch.set_facecolor("#fcfcfb")
for ax, real, total, unit, ttl, plan in [
    (axs[0], real_h, TOTAL_H, "Horas restantes", "Horas de tareas (88 h)", plan_h),
    (axs[1], real_p, TOTAL_P, "Puntos restantes", "Puntos de historia (12 pts)", None),
]:
    ax.set_facecolor("#fcfcfb")
    ax.plot(x, ideal(total), color="#52514e", lw=2, ls=(0, (5, 4)), label="Ideal")
    if plan:
        ax.plot(x, plan, color="#b0aea5", lw=1.6, ls=(0, (1, 2)), label="Plan del cronograma")
    ax.plot(x, real, color="#2a78d6", lw=2, marker="o", ms=5, label="Real")
    ax.set_xticks(x)
    ax.set_xticklabels(labels, rotation=45, ha="right", fontsize=8, color="#52514e")
    ax.set_ylabel(unit, color="#52514e")
    ax.set_ylim(0, total * 1.12)
    ax.grid(axis="y", color="#e6e5e1", lw=0.8)
    ax.set_axisbelow(True)
    for s in ["top", "right"]:
        ax.spines[s].set_visible(False)
    for s in ["left", "bottom"]:
        ax.spines[s].set_color("#c3c2b7")
    ax.tick_params(colors="#52514e")
    ax.set_title(ttl, loc="left", fontsize=11, color="#0b0b0b", fontweight="bold")
    ax.legend(frameon=False, fontsize=9, loc="lower left")

axs[0].annotate("8-nov (domingo): PR #54, #56,\n#57 y #58 (HU03 a HU06)", (6, 30), xytext=(20, 40),
                textcoords="offset points", fontsize=8, color="#52514e",
                arrowprops=dict(arrowstyle="-", color="#c3c2b7"))
axs[0].annotate("12-nov: PR #68, #69 y #70", (10, 22), xytext=(-150, -50), textcoords="offset points",
                fontsize=8, color="#52514e", arrowprops=dict(arrowstyle="-", color="#c3c2b7"))
axs[0].annotate("15-nov (domingo): PR #72 a #76\ny perfilamiento D1, D2 y D3", (13, 0), xytext=(-120, 150),
                textcoords="offset points", fontsize=8, color="#52514e",
                arrowprops=dict(arrowstyle="-", color="#c3c2b7"))
axs[1].annotate("8-nov: HU03 a HU06\nintegradas a develop", (6, 0), xytext=(15, 45), textcoords="offset points",
                fontsize=8, color="#52514e", arrowprops=dict(arrowstyle="-", color="#c3c2b7"))
fig.suptitle("Sprint 2 · Burn down (2 – 15 nov 2026) · una tarea cuenta como terminada cuando su PR se integra a develop",
             fontsize=10, color="#52514e", x=0.01, ha="left")
fig.tight_layout(rect=(0, 0, 1, 0.95))
fig.savefig("burndown-sprint-2.png", facecolor="#fcfcfb")
