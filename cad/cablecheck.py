"""Numeric clearance check between cable centre-lines (fast) + sweep validity."""
import sys, os, itertools
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import assembly
def samp(P):
    out = []
    for a, b in zip(P[:-1], P[1:]):
        a, b = np.array(a, float), np.array(b, float)
        for t in np.linspace(0, 1, 150):
            out.append(a + (b - a) * t)
    return np.array(out)
if __name__ == "__main__":
    import builtins
    R = assembly.build(with_cables=True)
    worst = []
    H = [samp(assembly.CABLE_PTS[h][0]) for h in assembly.CABLE_PTS if h.startswith("HARNESS")]
    fans = [np.array(assembly.CABLE_PTS[h][0][-1]) for h in assembly.CABLE_PTS if h.startswith("HARNESS")]
    def outside(S):
        keep = np.ones(len(S), bool)
        for h in H:
            keep &= np.linalg.norm(S[:, None, :] - h[None, :, :], axis=2).min(axis=1) > 9.0
        for f in fans:
            keep &= np.linalg.norm(S - f, axis=1) > 20.0
        return S[keep]
    names = list(assembly.CABLE_PTS)
    def intended(a, b):
        sa, sb = a.split("_")[-1], b.split("_")[-1]
        side = lambda n: ("P" if any(k in n for k in ("FL", "RL", "_P", "HARNESS_P", "DVL")) else "S")
        if "HARNESS" in a or "HARNESS" in b:
            return True   # feeders join / tails leave the harness by design
        if sa == "TAIL" and sb == "TAIL":
            return "near-fan"
        return False
    for a, b in itertools.combinations(names, 2):
        (pa, da), (pb, db) = assembly.CABLE_PTS[a], assembly.CABLE_PTS[b]
        it = intended(a, b)
        if it is True:
            continue
        A, B = outside(samp(pa)), outside(samp(pb))
        if len(A) == 0 or len(B) == 0:
            continue
        D = np.linalg.norm(A[:, None, :] - B[None, :, :], axis=2)
        i, j = np.unravel_index(D.argmin(), D.shape); d = D[i, j]
        need = (da + db) / 2
        worst.append((d - need, a, b, round(d, 2), need, A[i].round(1).tolist()))
    worst.sort()
    for w in worst[:8]:
        print(f"margin {w[0]:6.2f}  {w[1]} - {w[2]}  dist {w[3]} need {w[4]} at {w[5]}")

    print("cables built:", sum(1 for i in R if i.name.startswith("CABLE_")), "of", len(names))
