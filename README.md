# Improvement of "AI Adoption by Small and Medium-Sized Enterprises: OECD Discussion Paper for the G7" (Calvino, Bianchini, Lane, Montegu, Verger and Ancheva)

OECD, December 2025.

**What was improved, and how it was checked: see the report, [IMPROVEMENT-REPORT.md](IMPROVEMENT-REPORT.md).**

**Level since 31 December 2026.** The study as published: 3 of 6. With this improvement: 6 of 6. The level of the study as published went from 2 to 3: the OECD, its named author, posts the database that holds the adoption rates by firm size, and that counts as the authors' data. See the note of that date at the end of the report.

This repository holds one improvement made by the census of quantitative analyses of AI and the US economy: Python code, written from the paper
by the census project, that computes from public tables how many times as often large firms use AI as small ones in the United States, and the
shares of firms using AI by size in the OECD area. Everything is in `improved/`. It holds none of the authors' materials and no input tables.
It is not a product of the OECD, Eurostat or the US Census Bureau.

## Where to get the original materials

- **The paper**: https://doi.org/10.1787/426399c1-en. The authors published no code and no data file with it; the OECD's
  own database, below, holds the adoption rates by firm size. Section 2 of the report lists the
  places searched.
- **Business Trends and Outlook Survey** (public, US Census Bureau): https://www.census.gov/hfp/btos/data_downloads, workbooks "Employment Size
  Class" and "AI Core Questions". The copies of July 2025 are at the Internet Archive; the addresses are in `improved/inputs/SOURCES.tsv`.
- **OECD, ICT Access and Usage by Businesses** (public): the query and its copy of 16 July 2025 at the Internet Archive are in
  `improved/inputs/SOURCES.tsv`.
- **Eurostat, artificial intelligence by size class of enterprise** (public): https://ec.europa.eu/eurostat/databrowser/view/isoc_eb_ai.
- **Survey answers of the firms**: private, held by the Census Bureau and the other statistical offices.

## Running

Python 3.11 with numpy and openpyxl. From `improved/`, about one minute:

    python3 code/00_fetch.py              # downloads the public tables and compares their checksums
    python3 code/02_main_output.py        # the ratio for the United States
    python3 code/03_oecd_and_text.py      # OECD shares by firm size, numbers of the text, figures
    python3 code/04_checks.py             # list of checks
    python3 code/05_second_check.py       # the second check

More on each script is in `improved/README.md`.
