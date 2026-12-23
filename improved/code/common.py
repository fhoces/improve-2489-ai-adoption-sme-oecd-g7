"""Shared readers. All inputs are public tables saved in inputs/ by 00_fetch.py.
The OECD and Eurostat readers and the OECD averaging rule are taken from the census project's code for "Emerging Divides in the
Transition to Artificial Intelligence" (Kergroach and Heritier, 2025), where the rule was tested on the OECD's own cells."""
import csv, os, re, statistics
import xml.etree.ElementTree as ET
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INP, OUT, CHK = (os.path.join(ROOT, d) for d in ("inputs", "out", "checks"))
OECD = ("AUS AUT BEL CAN CHE CHL COL CRI CZE DEU DNK ESP EST FIN FRA GBR GRC HUN IRL ISL ISR ITA JPN KOR LTU LUX LVA "
        "MEX NLD NOR NZL POL PRT SVK SVN SWE TUR USA").split()
BAND = 0.04   # match rule: within 4 percent

def btos(name, sheet, wave, answer="Yes", question="In the last two weeks, did this business use Artificial Intelligence"):
    """One row per size class of a Census workbook: {class: share in percent}. The question is found by its words, because its
    number changes between copies. A cell that is not a number (S = suppressed, . = not asked) is left out."""
    import openpyxl
    rows = openpyxl.load_workbook(os.path.join(INP, name), read_only=True)[sheet].iter_rows(values_only=True)
    h = list(next(rows)); q, a, w = h.index("Question"), h.index("Answer"), [str(x) for x in h].index(str(wave))
    out = {}
    for r in rows:
        if r[q] and str(r[q]).startswith(question) and r[a] == answer:
            m = re.fullmatch(r"\s*([\d.]+)%\s*", str(r[w]))
            k = r[h.index("Empsize")] if "Empsize" in h else "all"
            assert k not in out, "two rows for one class"
            if m: out[k] = float(m[1])
    return out

def btos_dates(name):
    """{wave: (collection start, collection end, reference start, reference end)} as printed in the workbook."""
    import openpyxl
    s = openpyxl.load_workbook(os.path.join(INP, name), read_only=True)["Collection and Reference Dates"]
    return {str(r[0]): r[1:5] for r in s.iter_rows(min_row=2, values_only=True) if re.fullmatch(r"\d{6}", str(r[0]))}

def oecd_archived():
    """OECD table as the Internet Archive saved it on 16 July 2025: {(area, year, activity, size): percent}."""
    g = "{http://www.sdmx.org/resources/sdmxml/schemas/v2_1/data/generic}"
    t = {}
    for o in ET.parse(os.path.join(INP, "oecd_archived_2025-07-16.xml")).iter(g + "Obs"):
        k = {v.get("id"): v.get("value") for v in o.find(g + "ObsKey")}
        x = o.find(g + "ObsValue")
        if x is not None and x.get("value") not in (None, "", "NaN"):
            t[k["REF_AREA"], int(k["TIME_PERIOD"]), k["ACTIVITY"], k["SIZE_CLASS"]] = float(x.get("value"))
    return t

def oecd_today():
    """The same table as the OECD serves it on the day of the download."""
    with open(os.path.join(INP, "oecd_today.csv")) as f:
        return {(r["REF_AREA"], int(r["TIME_PERIOD"]), r["ACTIVITY"], r["SIZE_CLASS"]): float(r["OBS_VALUE"])
                for r in csv.DictReader(f) if r["OBS_VALUE"]}

def oecd_average(t, year, activity="_T", size="S_GE10", window=3):
    """The OECD's own average: plain mean over member countries of the newest value of `year` or the `window` years before."""
    used = {}
    for c in OECD:
        for y in range(year, year - window - 1, -1):
            if (c, y, activity, size) in t:
                used[c] = (y, t[c, y, activity, size]); break
    return (statistics.mean(v for _, v in used.values()) if used else None), used

def compare(paper, value, digits):
    """difference in percent, within the band, rounds to the printed digits"""
    d = value / paper - 1
    return [f"{100 * d:+.1f}%", "yes" if abs(d) <= BAND else "no", "" if digits is None else ("yes" if round(value, digits) == paper else "no")]

def write(path, header, rows):
    with open(path, "w", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n"); w.writerow(header); w.writerows(rows)
