"""Read the drawn values of the paper's figures. Needs the paper's PDF: python3 code/01_read_figures.py <pdf>. Writes checks/figure_readings.tsv.
Figure A.2 is made of drawn rectangles: its values are good to about 0.002. Figures 1, 2, 4 and A.1 are pictures: one pixel is worth 0.04 to 0.1 points.
Nothing here is an input of the calculation: the readings are only compared with it."""
import io, sys
import fitz, numpy as np
from PIL import Image
from common import *
pdf = fitz.open(sys.argv[1]); rows = []

# Figure A.2 (PDF page 62): seven blue rectangles; the axis runs from 0 to 5 over the height of the grey panel.
dr = pdf[61].get_drawings()
panel = next(d["rect"] for d in dr if d["fill"] and min(d["fill"]) > .9)
bars = sorted((i[1] for d in dr if d["fill"] and d["fill"][2] > .6 > d["fill"][0] for i in d["items"]), key=lambda r: r.x0)
for c, b in zip("CAN FRA DEU ITA JPN GBR USA".split(), bars, strict=True):
    rows.append(["Figure A.2", c, "ratio", f"{5 * (panel.y1 - b.y0) / (panel.y1 - panel.y0):.4f}", "0.002"])

def runs(mask):
    e = np.flatnonzero(np.diff(np.r_[0, mask.astype(int), 0])); return list(zip(e[::2], e[1::2]))

def picture(page, colours, anchors):
    """Bars of a picture: [(left edge, colour number, value)], and the worth of a pixel. anchors = {pixel row of a grid line: its value}."""
    x = pdf[page - 1].get_images()[0][0]
    im = np.asarray(Image.open(io.BytesIO(pdf.extract_image(x)["image"])).convert("RGB")).astype(int)
    slope, zero = np.polyfit(list(anchors), list(anchors.values()), 1)
    y0, out = int(round(-zero / slope)), []
    for n, col in enumerate(colours):
        m = np.abs(im - np.array(col)).max(2) <= 12
        for a, b in runs(m[y0 - 6]):
            if b - a < 8: continue
            edge = m[:, a + 1:a + 3].all(1); top = y0 - 6     # a black marker, up to 6 pixels high, may cross the bar
            while edge[top - 7:top].any(): top = next(y for y in range(top - 7, top) if edge[y])
            out.append((int(a), n, slope * (top - .5) + zero))
    return sorted(out), abs(slope)

BLUE, RED, LIGHT, DARK, PALE = (0, 107, 182), (222, 25, 32), (127, 168, 217), (31, 78, 121), (189, 215, 238)
b, px = picture(9, [BLUE], {45: 16, 101: 14, 268: 8, 324: 6, 380: 4, 480: .4})
for y, (_, _, v) in zip(range(2020, 2025), b, strict=True): rows.append(["Figure 1", "OECD", y, f"{v:.2f}", f"{px:.2f}"])
b, px = picture(11, [BLUE, RED], {254: 50, 352: 40, 547: 20, 645: 10})
F2 = ("KOR DNK SWE BEL FIN LUX NLD SVN NOR AUT DEU IRL OECD EST ESP CZE SVK FRA GRC CHE NZL LVA LTU PRT CAN ITA HUN COL POL USA TUR GBR ISR JPN AUS").split()
for c, (_, _, v) in zip(F2, b, strict=True): rows.append(["Figure 2", c, "10 or more", f"{v:.2f}", f"{px:.2f}"])
b, px = picture(13, [PALE, LIGHT, BLUE, DARK], {46.5: 50, 97.5: 45, 299.5: 25, 401: 15, 451.5: 10, 501.5: 5})
for i, (_, n, v) in enumerate(b): rows.append(["Figure 4", "C F G46 G47 H I J L M N".split()[i // 4], 2021 + n, f"{v:.2f}", f"{px:.2f}"])
b, px = picture(61, [LIGHT, BLUE, DARK], {42: 25, 136: 20, 230: 15, 324: 10, 418: 5})
LAB = [("CAN", 2024), ("CAN", 2025), ("FRA", 2023), ("FRA", 2024), ("DEU", 2023), ("DEU", 2024), ("ITA", 2023), ("ITA", 2024), ("JPN", 2023),
       ("JPN", 2024), ("GBR", 2023), ("GBR", 2024), ("GBR", 2025), ("USA", 2023), ("USA", 2024), ("USA", 2025)]
b = [x for x in b if x[2] < 24]
for (c, y), (_, n, v) in zip(LAB, b, strict=True):
    assert 2023 + n == y; rows.append(["Figure A.1", c, y, f"{v:.2f}", f"{px:.2f}"])
write(os.path.join(CHK, "figure_readings.tsv"), ["figure", "area", "item", "drawn value", "one pixel is worth"], rows)
print(len(rows), "values read")
