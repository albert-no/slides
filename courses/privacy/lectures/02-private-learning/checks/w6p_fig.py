"""Plot coordinates for w06-problems.html (package P6). Imported by w6p_check.py.

Run from the repo root:  python3 -I courses/privacy/lectures/02-private-learning/checks/w6p_fig.py
prints the SVG polyline/line coordinates that are pasted into the deck.
"""
import math

# ---- S19b: coordinate densities of P = N(0,1) and Q = N(0,4) (sigma0=1, sigma1=2) ----
# viewBox 1000 x 330; x in [-6,6] -> px = 80 + (x+6)*880/12 ; density v -> py = 290 - v*560
def dens(x, s):
    return math.exp(-x * x / (2 * s * s)) / math.sqrt(2 * math.pi * s * s)

def px19(x):
    return 80 + (x + 6) * 880 / 12

def py19(v):
    return 290 - v * 560

def poly19(s):
    pts = []
    for k in range(121):
        x = -6 + k * 0.1
        pts.append(f"{px19(x):.1f},{py19(dens(x, s)):.1f}")
    return " ".join(pts)

# ---- S20a: privacy loss L(x) = ln p(x)/q(x) for P = N(1,1), Q = N(0,1), d = 1 ----
# L(x) = ((x-0)^2 - (x-1)^2)/2 = x - 1/2 ; viewBox 1000 x 330
# x in [-3,4] -> px = 80 + (x+3)*880/7 ; L in [-4,4] -> py = 165 - L*35
def loss20(x):
    return ((x - 0.0) ** 2 - (x - 1.0) ** 2) / 2.0

def px20(x):
    return 80 + (x + 3) * 880 / 7

def py20(L):
    return 165 - L * 35

def poly20():
    pts = []
    for k in range(15):
        x = -3 + k * 0.5
        pts.append(f"{px20(x):.1f},{py20(loss20(x)):.1f}")
    return " ".join(pts)

if __name__ == "__main__":
    print("S19b P (sigma0=1):", poly19(1))
    print("S19b Q (sigma1=2):", poly19(2))
    print("S20a L:", poly20())
    for x in [-6, -4, -2, 0, 2, 4, 6]:
        print("S19b xtick", x, round(px19(x), 1))
    for v in [0, 0.2, 0.4]:
        print("S19b ytick", v, round(py19(v), 1))
    for x in [-3, -2, -1, 0, 1, 2, 3, 4]:
        print("S20a xtick", x, round(px20(x), 1))
    for L in [-3, -2, -1, 0, 1, 2, 3]:
        print("S20a ytick", L, round(py20(L), 1))
    print("S20a eps=1 crossing x=1.5 px", round(px20(1.5), 1), "py", py20(1))
