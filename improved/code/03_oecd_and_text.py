"""Second output and side checks: OECD shares by firm size (40, 20.4 and 11.9 percent), other numbers of the text, and the drawn figures.
COMPUTED = averaged, divided or subtracted here from country (or wave) values. LOOKED UP = one cell of a published table, nothing calculated."""
from common import *
arch, now = oecd_archived(), oecd_today()
drawn = {(r["figure"], r["area"], r["item"]): (float(r["drawn value"]), float(r["one pixel is worth"]))
         for r in csv.DictReader(open(os.path.join(CHK, "figure_readings.tsv")), delimiter="\t")}
rows = []
def add(where, what, kind, paper, v, digits, how): rows.append([where, what, kind, paper, f"{v:.3f}", *compare(paper, v, digits), how])

NAME = {"S_GE250": "250 or more", "S50T249": "50 to 249", "S10T49": "10 to 49", "S_GE10": "10 or more"}
SHARE = {"S_GE250": (40, 0), "S50T249": (20.4, 1), "S10T49": (11.9, 1)}
used_rows, avg = [], {}
for s, (p, dig) in SHARE.items():
    w = f"OECD 2024 or latest, {NAME[s]} employees"
    v3, u3 = oecd_average(arch, 2024, size=s); v4, u4 = oecd_average(arch, 2024, size=s, window=4); vn, un = oecd_average(now, 2024, size=s)
    avg[s] = v3
    add("page 10", w, "computed", p, v3, dig, f"mean of {len(u3)} countries, 2024 or the three years before (the OECD's rule), copy of 16 July 2025")
    add("page 10", w, "computed, other choice", p, v4, dig, f"mean of {len(u4)} countries, 2024 back to 2020 (the countries of Figure 2), copy of 16 July 2025")
    add("page 10", w, "computed, table of today", p, vn, dig, f"mean of {len(un)} countries, the OECD's rule, table served on 23 December 2026")
    add("page 10", w, "looked up", p, arch["OECD", 2024, "_T", s], dig, "the table's own OECD cell, copy of 16 July 2025")
    used_rows += [[s, c, y, f"{x:.4f}", "yes" if c in u3 else "only with 2020"] for c, (y, x) in u4.items()]
write(os.path.join(OUT, "oecd_countries_by_size.tsv"), ["size class", "country", "year used", "share, percent (looked up)", "in the default average"], used_rows)
g = avg["S_GE250"] / avg["S10T49"]
rows.append(["pages 6 and 10", "OECD, large over small firms", "computed", "more than 3", f"{g:.3f}", "", "yes" if g > 3 else "no", "", "from the two default averages above"])
for y, p, dig in ((2020, 5.6, 1), (2024, 14, 0)):
    v, u = oecd_average(arch, y); add("page 9", f"OECD {y}, 10 or more employees", "computed", p, v, dig, f"mean of {len(u)} countries, the OECD's rule, copy of 16 July 2025")
sec = lambda a, y: oecd_average(arch, y, a)[0]
for a, n, p, dig in (("J", "information and communication, 'almost 45'", 45, None), ("M", "professional services, 'more than 25'", 25, None), ("F", "construction", 7.2, 1), ("I", "accommodation and food", 7.8, 1), ("H", "transportation and storage", 9.2, 1)):
    add("page 12", f"OECD 2024, {n}", "computed", p, sec(a, 2024), dig, "the OECD's rule, copy of 16 July 2025")
for a, n, p in (("J", "information and communication", 20), ("M", "professional services", 13), ("G46", "wholesale trade, 'about 8'", 8)):
    add("page 13", f"OECD, points gained 2021 to 2024, {n}", "computed", p, sec(a, 2024) - sec(a, 2021), 0, "difference of two averages")
for a, n, p in (("H", "transportation and storage, 'about 60%'", 60), ("C", "manufacturing, 'about 70%'", 70)):
    add("page 13", f"OECD, percent gained 2021 to 2024, {n}", "computed", p, 100 * (sec(a, 2024) / sec(a, 2021) - 1), None, "ratio of two averages; the paper's words are round")

# Eurostat numbers of page 10: cells of the EU itself, only looked up
eu = {}
with open(os.path.join(INP, "isoc_eb_ai.tsv")) as f:
    h = f.readline().rstrip("\n").split("\t"); dims, yrs = h[0].split("\\")[0].split(","), [x.strip() for x in h[1:]]
    for line in f:
        k, *v = line.rstrip("\n").split("\t"); q = dict(zip(dims, k.split(",")))
        if q["geo"] == "EU27_2020" and q["unit"] == "PC_ENT" and q["nace_r2"] == "C10-S951_X_K" and (m := re.match(r"\s*([\d.]+)", v[yrs.index("2024")])):
            eu[q["indic_is"], q["size_emp"]] = float(m[1])
for ind, n, big, small in (("E_AI_TAR", "autonomous robots and vehicles", 7.2, .7), ("E_AI_TNLG", "natural language generation", 16.7, 4.6)):
    for s, p in (("GE250", big), ("10-49", small)):
        add("page 10", f"EU 2024, {n}, {s} employees", "looked up", p, eu[ind, s], 1, "cell of Eurostat isoc_eb_ai, table of 15 June 2026")
write(os.path.join(OUT, "text_numbers.tsv"), ["paper page", "number", "kind", "paper", "value", "difference", "within 4 percent", "rounds to the paper", "how"], rows)
for r in rows: print(*r, sep="\t")

# Drawn figures. "agrees": within one pixel, plus 0.05 where the table itself is rounded to one decimal.
fig = []
def chk(key, kind, v, slack=0.):
    p, px = drawn[key]; fig.append([*key, kind, f"{p:.3f}", f"{v:.3f}", f"{v - p:+.3f}", "yes" if abs(v - p) <= px + slack else "no"])
for y in range(2020, 2025): chk(("Figure 1", "OECD", str(y)), "computed", oecd_average(arch, y)[0])
for (f, c, i) in [k for k in drawn if k[0] == "Figure 2"]:
    if c == "OECD": chk((f, c, i), "computed", oecd_average(arch, 2024)[0]); continue
    y = next((y for y in range(2024, 2019, -1) if (c, y, "_T", "S_GE10") in arch), None)
    if y: chk((f, c, i), "looked up", arch[c, y, "_T", "S_GE10"])
    else: fig.append([f, c, i, "looked up", f"{drawn[f, c, i][0]:.3f}", "", "", "not in the table"])
for (f, a, y) in [k for k in drawn if k[0] == "Figure 4"]: chk((f, a, y), "computed", sec(a, int(y)))
Q, N = "ai_core_questions_today.xlsx", "National Estimates"
for y, w in ((2023, ("202325", "202326")), (2024, ("202425", "202426")), (2025, ("202512", "202513"))):
    chk(("Figure A.1", "USA", str(y)), "computed", statistics.mean(btos(Q, N, x)["all"] for x in w))
for c in ("FRA", "DEU", "ITA"):
    for y in (2023, 2024): chk(("Figure A.1", c, str(y)), "looked up", arch[c, y, "_T", "S_GE10"])
    chk(("Figure A.2", c, "ratio"), "computed", arch[c, 2024, "_T", "S_GE250"] / arch[c, 2024, "_T", "S10T49"])
chk(("Figure A.2", "USA", "ratio"), "computed", statistics.mean(btos("size_class_20250703172017.xlsx", "Response Estimates", w)["G"] for w in ("202512", "202513"))
    / statistics.mean(btos("size_class_20250703172017.xlsx", "Response Estimates", w)["D"] for w in ("202512", "202513")))
write(os.path.join(CHK, "figures_compared.tsv"), ["figure", "area", "item", "kind", "drawn", "this code", "difference", "agrees"], fig)
for f in dict.fromkeys(r[0] for r in fig):
    q = [r for r in fig if r[0] == f]; print(f, sum(r[-1] == "yes" for r in q), "of", len(q), "agree; not:", [(r[1], r[2], r[4], r[5]) for r in q if r[-1] != "yes"])
