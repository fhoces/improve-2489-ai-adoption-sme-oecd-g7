"""Download the public inputs into inputs/ (standard library only). Existing files are kept; use --again to replace them.
Every line of inputs/SOURCES.tsv gives address, date, version and sha256 of the files used for the published results.
A later download of a living table (names ending in _today, and the Eurostat table) can differ: the agencies revise them."""
import csv, hashlib, os, sys, time, urllib.request
from common import INP
B, C = "https://www.census.gov/hfp/btos/downloads/", "Employment%20Size%20Class.xlsx"
Q = ("https://sdmx.oecd.org/public/rest/data/OECD.STI.DEP,DSD_ICT_B@DF_BUSINESSES,1.0/.A.G14_B.PT_ENT."
     "N+M+K+L+J+H+I+G47+F+G46+C+_T.S_GE250+S50T249+S10T49+S_GE10?startPeriod=2012&dimensionAtObservation=AllDimensions")
FILES = {f"size_class_{t}.xlsx": f"https://web.archive.org/web/{t}id_/{B}{C}" for t in ("20250703172017", "20250717174014", "20250731201141")}
FILES |= {
    "size_class_today.xlsx": B + C,
    "ai_core_questions_today.xlsx": B + "AI%20Core%20Questions.xlsx",
    "oecd_archived_2025-07-16.xml": "https://web.archive.org/web/20250716084317id_/" + Q,
    "oecd_today.csv": Q + "&format=csvfile",
    "isoc_eb_ai.tsv": "https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/isoc_eb_ai/?format=TSV&compressed=false",
}
if __name__ == "__main__":
    known, p = {}, os.path.join(INP, "SOURCES.tsv")
    if os.path.exists(p): known = {r["file"]: r["sha256"] for r in csv.DictReader(open(p), delimiter="\t")}
    os.makedirs(INP, exist_ok=True)
    for name, url in FILES.items():
        p = os.path.join(INP, name)
        if not os.path.exists(p) or "--again" in sys.argv:
            r = urllib.request.Request(url, headers={"User-Agent": "python-urllib"})
            with urllib.request.urlopen(r, timeout=180) as x: body = x.read()
            with open(p, "wb") as f: f.write(body)
            time.sleep(2)
        h = hashlib.sha256(open(p, "rb").read()).hexdigest()
        print(name, os.path.getsize(p), h, "same file as in SOURCES.tsv" if h == known.get(name) else "DIFFERS from SOURCES.tsv")
