"""Checks of the calculation itself. Writes out/checks.txt."""
import io, contextlib
from common import *
L = []
def say(ok, s): L.append(("ok    " if ok else "MISS  ") + s)
rd = lambda p: list(csv.DictReader(open(p), delimiter="\t"))
m = rd(os.path.join(OUT, "main_output.tsv")); t = rd(os.path.join(OUT, "text_numbers.tsv")); f = rd(os.path.join(CHK, "figures_compared.tsv"))
say(m[0]["within 4 percent"] == "yes", f"MAIN OUTPUT, United States, large over small firms, computed: {m[0]['value']} against {m[0]['drawn in Figure A.2']} drawn (the paper prints no value)")
for r in m[1:4]: say(r["within 4 percent"] == "yes", f"same, {r['what']}: {r['value']}")
for r in m[4:]: L.append(f"      not used, {r['kind']}, {r['what']}: {r['value']} ({r['difference']}, within 4 percent: {r['within 4 percent']})")
for r in t:      # side numbers agree when they round to the printed digits or lie within 4 percent
    s = f"{r['kind']}, {r['number']}: {r['value']} against {r['paper']}"
    if r["kind"] in ("computed", "looked up"): say("yes" in (r["within 4 percent"], r["rounds to the paper"]), s)
    else: L.append("      not used, " + s + f" ({r['difference']})")
a = oecd_archived()
cells = [(k, p) for k, p in a.items() if k[0] == "OECD"]
n = sum(abs(oecd_average(a, k[1], k[2], k[3])[0] - p) < 1e-6 for k, p in cells)
say(n == len(cells), f"averaging rule against the OECD's own cells: {n} of {len(cells)} equal to six decimals")
_, u = oecd_average(a, 2024, window=4)
note = dict(COL=2020, ISR=2020, GBR=2020, JPN=2021, CHE=2021, USA=2021, AUS=2022, NZL=2022, CAN=2023, KOR=2023)
say({c: y for c, (y, _) in u.items() if y != 2024} == note, "newest year of each country equals the list in the note of Figure 2 (10 countries before 2024)")
b = {k: (999. if k[0] == "OECD" else v) for k, v in a.items()}
say(all(oecd_average(b, 2024, size=s)[0] == oecd_average(a, 2024, size=s)[0] for s in ("S_GE250", "S50T249", "S10T49")), "the OECD's own cells replaced by 999: the computed averages do not move")
for g in dict.fromkeys(r["figure"] for r in f):
    q = [r for r in f if r["figure"] == g]; bad = [r for r in q if r["agrees"] != "yes"]
    say(not bad, f"{g}: {len(q) - len(bad)} of {len(q)} drawn values within one pixel" + (f"; largest gap {max(abs(float(r['difference'])) for r in q):.2f} ({max(q, key=lambda r: abs(float(r['difference'])))['area']})" if bad else ""))
open(os.path.join(OUT, "checks.txt"), "w").write("\n".join(L) + "\n"); print("\n".join(L))
