# AI Adoption by Small and Medium-Sized Enterprises: code for the adoption gaps

Python code, written from the paper, for "AI adoption by small and medium-sized enterprises: OECD discussion paper for the G7" (OECD, December 2025,
https://doi.org/10.1787/426399c1-en). The authors published no code or data.

**Result.** Figure A.2 of the paper draws how many times as often large firms use AI as small firms. For the United States the bar stands at 1.668 (the paper prints
no value). From the Census Bureau's public tables this code gives **1.669**. Across the OECD the paper gives 40, 20.4 and 11.9 percent for large, medium and
small firms; the code gives **40.0, 20.4 and 11.9**.
The first match rests on reading "June 2025" by the dates of collection; by the period the survey asks about, the ratio is 1.53 and misses. The second is by construction: the averaging
rule was inferred from the OECD's own table. The answers of the firms are private: nothing here checks them. Read [IMPROVEMENT-REPORT.md](../IMPROVEMENT-REPORT.md) first.

## Scripts (folder `code/`)
| script | what it does | result |
|---|---|---|
| `00_fetch.py` | downloads the eight public files into `inputs/` and compares their sha256 with `inputs/SOURCES.tsv` | `inputs/` |
| `01_read_figures.py` | reads the drawn values of Figures 1, 2, 4, A.1 and A.2 from the paper's PDF (only to repeat the reading) | `checks/figure_readings.tsv` |
| `02_main_output.py` | the ratio for the United States, and what every other choice gives | `out/main_output.tsv`, `out/main_output_cells.tsv` |
| `03_oecd_and_text.py` | the OECD shares by firm size, other numbers of the text, the figures; each marked computed or looked up | `out/text_numbers.tsv`, `out/oecd_countries_by_size.tsv`, `checks/figures_compared.tsv` |
| `04_checks.py` | collects the checks | `out/checks.txt` |
| `05_second_check.py` | both readings of "June 2025", the survey's error, other windows of years for the OECD shares | `out/second_check.tsv` |

`common.py` holds the readers of the tables. `checks/rule-before-computing.md` is the match rule and the choice of table and date, written before any share was read.
`out/choices.tsv` lists the choices the paper leaves open, with the result of each other choice.

## Run
Python 3.11 with numpy 1.26 and openpyxl 3.1 (PyMuPDF 1.27 and Pillow 11 only for script 01). Under one minute.

    python3 code/00_fetch.py
    python3 code/02_main_output.py
    python3 code/03_oecd_and_text.py
    python3 code/04_checks.py
    python3 code/05_second_check.py

To repeat the reading of the figures first: `python3 code/01_read_figures.py <paper.pdf>`.

## Inputs
All public, no sign-in. `inputs/SOURCES.tsv` gives the address, the day of the download, the version and the sha256 of each file.
The main number uses the workbook "Employment Size Class" of the Business Trends and Outlook Survey as the Internet Archive saved it on 3 July 2025.
The OECD numbers use the table as saved on 16 July 2025. The paper read its sources in July 2025.

Sources of the values shown in the results: US Census Bureau, Business Trends and Outlook Survey; OECD, ICT Access and Usage by Businesses database;
Eurostat, table isoc_eb_ai. The averages and ratios are our calculations; the agencies are not responsible for them.
The OECD table's reader and averaging rule come from the census project's code for "Emerging Divides in the Transition to Artificial Intelligence".
