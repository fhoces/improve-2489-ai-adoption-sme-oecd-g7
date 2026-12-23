"""Second check, 23 December 2026: five questions about the results of the other scripts. Writes out/second_check.tsv.

1. Which two survey waves are "June 2025"? Both readings, for Figure A.2 and for the United States bars of Figure A.1.
2. How many other pairs of waves would pass the 4 percent rule?
3. What do the rounding and the sampling error of the four shares do to the ratio?
4. Is the size of the survey's own error larger than the 4 percent band?
5. Do the OECD's ready-made averages enter the computed shares, and what do other windows of years give?"""
import math, random, statistics
import openpyxl
from common import *
FILE, OLD, rows = "size_class_20250703172017.xlsx", "ai_core_questions_today.xlsx", []
def add(q, what, ours, against, note=""): rows.append([q, what, ours, against, note]); print(*rows[-1], sep="\t")
drawn = {(r["figure"], r["area"], r["item"]): float(r["drawn value"]) for r in csv.DictReader(open(os.path.join(CHK, "figure_readings.tsv")), delimiter="\t")}
bar = drawn["Figure A.2", "USA", "ratio"]
head = next(openpyxl.load_workbook(os.path.join(INP, OLD), read_only=True)["Employment Size Estimates"].iter_rows(values_only=True))
waves = sorted(str(x) for x in head if re.fullmatch(r"\d{6}", str(x)))
size = {w: btos(OLD, "Employment Size Estimates", w) for w in waves}
size = {w: (t["G"], t["D"]) for w, t in size.items() if "G" in t and "D" in t}
def ratio(*ws): return sum(size[w][0] for w in ws) / sum(size[w][1] for w in ws)

# 1. The day each wave came out is printed only in the live workbook
s = openpyxl.load_workbook(os.path.join(INP, "size_class_today.xlsx"), read_only=True)["Collection and Reference Dates"]
out = {str(r[3]): r[8] for r in s.iter_rows(min_row=2, values_only=True) if re.fullmatch(r"\d{6}", str(r[3]))}
d = btos_dates("size_class_20250717174014.xlsx")
for w in ("202512", "202513", "202514"):
    add(1, f"wave {w}", f"collected {d[w][0]} to {d[w][1]}", f"asks about {d[w][2]} to {d[w][3]}", f"published {out[w]:%m/%d/%Y}")
nat = {w: btos(OLD, "National Estimates", w)["all"] for w in ("202325", "202326", "202401", "202425", "202426", "202501", "202512", "202513", "202514")}
for label, sets in (("by collection date", (("202325", "202326"), ("202425", "202426"), ("202512", "202513"))),
                    ("by the period the question asks about", (("202326", "202401"), ("202426", "202501"), ("202513", "202514")))):
    add(1, f"Figure A.2, United States, {label}", f"{ratio(*sets[2]):.3f}", f"{bar:.3f} drawn", "waves " + " and ".join(sets[2]))
    for y, p in zip((2023, 2024, 2025), sets):
        add(1, f"Figure A.1, United States {y}, {label}", f"{statistics.mean(nat[w] for w in p):.2f}", f"{drawn['Figure A.1', 'USA', str(y)]:.2f} drawn", "waves " + " and ".join(p) + "; one pixel is 0.05, rounding of the shares up to 0.05")

# 2
ws = sorted(size); pairs = [(a, b, ratio(a, b)) for a, b in zip(ws, ws[1:])]
near = [p for p in pairs if abs(p[2] / bar - 1) <= BAND]
add(2, f"pairs of neighboring waves, {ws[0]} to {ws[-1]}, within 4 percent of the drawn bar", f"{len(near)} of {len(pairs)}", "", "; ".join(f"{a} and {b}: {r:.3f}" for a, b, r in near))
add(2, "the same, within 0.01 of the drawn bar", f"{sum(abs(p[2] - bar) <= .01 for p in pairs)} of {len(pairs)}", "", "; ".join(f"{a} and {b}: {r:.4f}" for a, b, r in pairs if abs(r - bar) <= .01))

# 3 and 4
J = ("202512", "202513"); G, D = (sum(size[w][i] for w in J) for i in (0, 1)); r = G / D
add(3, "ratio when each share is off by its rounding (0.05 points)", f"{(G - .1) / (D + .1):.3f} to {(G + .1) / (D - .1):.3f}", f"{bar:.3f} drawn")
se = [math.hypot(*(btos(FILE, "Response Standard Errors", w)[k] for w in J)) for k in "GD"]
e = r * math.hypot(se[0] / G, se[1] / D)
add(3, "standard error of the ratio, the four errors taken as independent", f"{e:.2f}", "", f"95 percent range {r - 1.96 * e:.2f} to {r + 1.96 * e:.2f}")
random.seed(1); x = sorted(random.gauss(G, se[0]) / random.gauss(D, se[1]) for _ in range(200000))
add(3, "the same by simulation, 200,000 draws", f"{statistics.pstdev(x):.2f}", "", f"95 percent range {x[5000]:.2f} to {x[195000]:.2f}")
add(4, "width of the 4 percent band, either way", f"{BAND * bar:.3f}", f"{1.96 * e:.3f}", "against the survey's error, either way")
add(4, "draws of the simulation that fall within 4 percent of the drawn bar", f"{100 * sum(abs(v / bar - 1) <= BAND for v in x) / len(x):.0f} percent", "", "a fresh sample of firms would often miss: the band tests the calculation, not the survey")

# 5
arch = oecd_archived(); clean = {k: v for k, v in arch.items() if k[0] in OECD}
paper = {"S_GE250": 40, "S50T249": 20.4, "S10T49": 11.9}
for z, p in paper.items():
    base = oecd_average(arch, 2024, size=z)[0]
    assert "OECD" not in OECD and oecd_average(clean, 2024, size=z)[0] == base
    add(5, f"{z}: computed with every area that is not a member country removed", f"{base:.3f}", f"{p} in the paper", "no change: only country shares enter")
    for n in range(5):
        v, u = oecd_average(clean, 2024, size=z, window=n)
        add(5, f"{z}: newest value of 2024 or the {n} years before", f"{v:.2f}", f"{p} in the paper", f"{len(u)} countries; difference {100 * (v / p - 1):+.1f}%")
write(os.path.join(OUT, "second_check.tsv"), ["question", "what", "this code", "against", "note"], rows)
