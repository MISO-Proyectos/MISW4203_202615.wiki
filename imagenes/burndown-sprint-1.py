import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from datetime import date, timedelta
days=[date(2026,10,19)+timedelta(d) for d in range(14)]
labels=[d.strftime("%d-%b").replace("Oct","oct").replace("Nov","nov") for d in days]
x=list(range(14))
def ideal(total): return [total-total*i/13 for i in x]
# horas restantes al final de cada día (tarea Done = PR integrado a develop)
real_h=[42]*12+[33,0]   # 31-oct: #39 y #40 (T2+T3=9h); 1-nov: resto
real_p=[8]*13+[0]
fig,axs=plt.subplots(1,2,figsize=(13,4.8),dpi=150)
for ax,real,total,unit,ttl in [(axs[0],real_h,42,"Horas restantes","Horas de tareas (42 h)"),(axs[1],real_p,8,"Puntos restantes","Puntos de historia (8 pts)")]:
    fig.patch.set_facecolor("#fcfcfb"); ax.set_facecolor("#fcfcfb")
    ax.plot(x,ideal(total),color="#52514e",lw=2,ls=(0,(5,4)),label="Ideal")
    ax.plot(x,real,color="#2a78d6",lw=2,marker="o",ms=5,label="Real")
    ax.set_xticks(x); ax.set_xticklabels(labels,rotation=45,ha="right",fontsize=8,color="#52514e")
    ax.set_ylabel(unit,color="#52514e"); ax.set_ylim(0,total*1.12)
    ax.grid(axis="y",color="#e6e5e1",lw=0.8); ax.set_axisbelow(True)
    for s in ["top","right"]: ax.spines[s].set_visible(False)
    for s in ["left","bottom"]: ax.spines[s].set_color("#c3c2b7")
    ax.tick_params(colors="#52514e")
    ax.set_title(ttl,loc="left",fontsize=11,color="#0b0b0b",fontweight="bold")
    ax.annotate("Real",(x[-3],real[-3]),xytext=(-36,8),textcoords="offset points",color="#0b0b0b",fontsize=9)
    ax.annotate("Ideal",(x[3],ideal(total)[3]),xytext=(6,6),textcoords="offset points",color="#52514e",fontsize=9)
    ax.legend(frameon=False,fontsize=9,loc="lower left")
axs[0].annotate("31-oct: PR #39 y #40\n(HU01-T2 y T3)",(12,33),xytext=(-120,-30),textcoords="offset points",fontsize=8,color="#52514e",arrowprops=dict(arrowstyle="-",color="#c3c2b7"))
fig.suptitle("Sprint 1 · Burn down (19 oct – 1 nov 2026) · una tarea cuenta como terminada cuando su PR se integra a develop",fontsize=10,color="#52514e",x=0.01,ha="left")
fig.tight_layout(rect=(0,0,1,0.95))
fig.savefig("burndown-sprint-1.png",facecolor="#fcfcfb")
