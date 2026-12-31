import re,glob
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator
plt.rcParams.update({"font.family":["Liberation Sans","Arial","DejaVu Sans"],"font.size":9})
def rd(f):
    s=[];r=[]
    for l in open(f):
        m=re.match(r"\s+(\d+)\s+\S+/Diag\.\s+\S+\s+\S+\s+(\S+)\s+-\d",l)
        if m: s.append(int(m[1])); r.append(float(m[2]))
    return s,r
fig,ax=plt.subplots(figsize=(4.7,3.1))
for d,c,l in(("current_master","C3","Without GMIX_P (current CP2K master)"),("this_pull_request","C0","GMIX_P T (this pull request)")):
    for i in range(1,11):
        s,r=rd(f"outputs_{d}/run_{i}.out"); ax.semilogy(s,r,color=c,lw=0.9,label=l+", 10 runs" if i==1 else None)
ax.axhline(1e-10,color="k",ls="--",lw=0.9,label="EPS_SCF")
ax.set_title("H$_2$O, GAPW with Pulay mixing",fontsize=9); ax.set_xlabel("SCF step"); ax.set_ylabel("Density change per SCF step"); ax.xaxis.set_major_locator(MultipleLocator(10)); ax.set_xlim(0,60)
ax.grid(True,color="0.85",linewidth=0.5); ax.set_axisbelow(True)
ax.legend(frameon=True,fancybox=False,edgecolor="black",facecolor="white",framealpha=1,loc="upper right",fontsize=7.5)
fig.tight_layout(); fig.savefig("convergence.png",dpi=250)
