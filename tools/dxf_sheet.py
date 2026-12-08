"""Overview sheet of every DXF flat pattern -> report/img/dxf_sheet.png (each panel auto-scaled)."""
import glob, os, sys, ezdxf
from ezdxf import path as epath
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
files = sorted(glob.glob(os.path.join(root, "out", "dxf", "*.dxf")))
n = len(files); cols = 4; rows = (n + cols - 1) // cols
fig, axs = plt.subplots(rows, cols, figsize=(18, 4.2 * rows))
for ax, f in zip(axs.flat, files):
    doc = ezdxf.readfile(f)
    for e in doc.modelspace():
        try:
            pts = list(epath.make_path(e).flattening(0.2))
        except Exception:
            continue
        if len(pts) > 1:
            ax.plot([q.x for q in pts], [q.y for q in pts], color="red" if e.dxf.layer == "CUT_OUTLINE" else "black", lw=0.7)
    ax.set_title(os.path.basename(f)[:-4].replace("_", " "), fontsize=9); ax.set_aspect("equal"); ax.axis("off")
for ax in list(axs.flat)[n:]: ax.axis("off")
fig.suptitle("NEER-1 — DXF flat patterns · red = CUT_OUTLINE, black = CUT_INNER · each panel auto-scaled", fontsize=13)
fig.tight_layout(); fig.savefig(os.path.join(root, "report", "img", "dxf_sheet.png"), dpi=90, facecolor="white")
print("ok")
