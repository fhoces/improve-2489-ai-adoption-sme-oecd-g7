"""Main output: how many times as often large firms use AI as small firms, United States, June 2025 (bar of Figure A.2; the paper prints no value).

COMPUTED   average of the last two waves of June 2025 for each size class, then large (250 or more employees) over small (20 to 49).
LOOKED UP  the four shares themselves: they are cells of the Census Bureau's published workbook. The answers of the firms are private.
The choice of table, waves, classes and match rule was written before any share was read: checks/rule-before-computing.md."""
import math
from common import *
JULY3, JULY17, JULY31, TODAY = ["size_class_%s.xlsx" % x for x in ("20250703172017", "20250717174014", "20250731201141", "today")]
E, SIZE = "Response Estimates", "Employment Size Estimates"
drawn = {(r["figure"], r["area"], r["item"]): float(r["drawn value"]) for r in csv.DictReader(open(os.path.join(CHK, "figure_readings.tsv")), delimiter="\t")}
target = drawn["Figure A.2", "USA", "ratio"]

def ratio(name, sheet, waves, big="G", small="D", **kw):
    t = [btos(name, sheet, w, **kw) for w in waves]
    return statistics.mean(x[big] for x in t) / statistics.mean(x[small] for x in t)

rows = []
def add(kind, what, v): rows.append([kind, what, f"{target:.4f}", f"{v:.4f}", *compare(target, v, None)[:2]])
J = ["202512", "202513"]
d = btos_dates(JULY3)
assert all(d[w][0][:2] == d[w][1][:2] == "06" for w in J)      # both waves were collected inside June
add("MAIN OUTPUT, computed", "waves collected in June 2025 (202512 and 202513), 250+ over 20-49 employees, copy of 3 July 2025", ratio(JULY3, E, J))
add("same, other copy", "copy of 17 July 2025", ratio(JULY17, E, J))
add("same, other copy", "copy of 31 July 2025", ratio(JULY31, E, J))
add("same, other copy", "Census site today, workbook AI Core Questions", ratio("ai_core_questions_today.xlsx", SIZE, J))
add("other choice", "waves by reference period in June (202513 and 202514), copy of 17 July 2025", ratio(JULY17, E, ["202513", "202514"]))
add("other choice", "last two waves in the copy of 31 July 2025 (202514 and 202515)", ratio(JULY31, E, ["202514", "202515"]))
for w in J: add("other choice", f"wave {w} alone", ratio(JULY3, E, [w]))
add("other choice", "mean of the two waves' ratios", statistics.mean(ratio(JULY3, E, [w]) for w in J))
add("other choice", "smaller firms of 10 to 19 employees", ratio(JULY3, E, J, small="C"))
add("other choice", "question on the next six months", ratio(JULY3, E, J, question="During the next six months, do you think this business will be using Artificial"))
add("other year", "December 2024 (202425 and 202426)", ratio(JULY3, E, ["202425", "202426"]))
add("other year", "December 2023 (202325 and 202326)", ratio(JULY3, E, ["202325", "202326"]))
write(os.path.join(OUT, "main_output.tsv"), ["kind", "what", "drawn in Figure A.2", "value", "difference", "within 4 percent"], rows)
for r in rows: print(*r, sep="\t")

# The four cells, with the Census Bureau's standard errors
cells = [[w, *d[w], lab, btos(JULY3, E, w)[k], btos(JULY3, "Response Standard Errors", w)[k]] for w in J for k, lab in (("G", "250 or more"), ("D", "20 to 49"))]
write(os.path.join(OUT, "main_output_cells.tsv"), ["wave", "collection start", "collection end", "reference start", "reference end", "employees", "share, percent (looked up)", "standard error (looked up)"], cells)
for c in cells: print(*c, sep="\t")
# Rough standard error of the ratio, if the four errors were independent (they need not be): the relative errors add in squares.
rel = 0
for lab in ("250 or more", "20 to 49"):
    c = [x for x in cells if x[5] == lab]
    rel += sum(x[7] ** 2 for x in c) / sum(x[6] for x in c) ** 2
print("rough standard error of the ratio:", round(float(rows[0][3]) * math.sqrt(rel), 2))
