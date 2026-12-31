# Improvement report: AI Adoption by Small and Medium-Sized Enterprises

| | |
|---|---|
| Study | AI Adoption by Small and Medium-Sized Enterprises: OECD Discussion Paper for the G7 |
| Authors | OECD, 2025; written by Flavio Calvino, Marco Bianchini, Marguerita Lane, Jose Montegu, Vincent Verger and Slavina Ancheva |
| Version used | PDF of December 2025, https://doi.org/10.1787/426399c1-en. Page numbers below are those of the PDF file |
| Census score before | 3 of 6 since 31 December 2026: the OECD, the named author, posts the database that holds the adoption rates by firm size; no code is published. Before that date: 2 of 6: code and data not published; the paper tabulates public surveys |
| Census score after | 6 of 6: our code computes the main number from a public table, within 4 percent; marks "our code", "survey shares as published by the agency", "compared with the value drawn in the figure" |
| Date | 23 December 2026 |
| Done by | Claude Opus 5.6 (claude-opus-5-6), under the census project's improvement protocol |
| Cost | 4.03 dollars at API list prices: 2.29 for the searches, the code and its checks and 1.74 for the second check and this repository |

## 1. Summary
The authors published no code, and no data file with the paper. This work adds code that computes, from public tables, how many times as often large firms use AI as small ones
in the United States: 1.669, against 1.668 drawn in the paper's Figure A.2. It also gives the paper's OECD shares by firm size, a match by construction (section 4). The answers of the firms are
private, so the code starts from the published share of each size class. With another reading of the survey's dates the ratio is 1.53 and misses (section 6).

## 2. What the authors published
The paper only. It names its sources and the month of the survey waves. Places searched:
- 22 December 2026: the publisher's page (it offers only the PDF), Zenodo, OSF, Hugging Face, GitHub, Crossref and two web searches (nothing).
- 23 December 2026: DataCite, which covers Harvard Dataverse, openICPSR, Zenodo and Dryad (no candidate); Zenodo (5 hits, all other works); GitHub by title, by
  the caption of Figure A.2, by the names of the first five authors, and in the OECD's account (nothing).

## 3. What was improved
- **The ratio for the United States** (`improved/code/02_main_output.py`). It averages the two waves of the Census Bureau's Business Trends and Outlook Survey that were
  collected in June 2025, for firms with 250 or more and with 20 to 49 employees, and divides.
- **The OECD shares by firm size** (`improved/code/03_oecd_and_text.py`): plain means over 31 member countries of the newest value in 2024 or the three years before.
  The paper does not state this rule. It was inferred from the OECD table's own average cells.
- **Other numbers of the text and the figures** (same script): Figures 1, 2 and 4, the bars of the United States, France, Germany and Italy in Figures A.1 and A.2, and 16 numbers of the text.

What is computed and what is only looked up:

| number | kind |
|---|---|
| ratio for the United States | computed; it stands ready-made in no table used here |
| the four shares behind it (14.2 and 12.5 percent; 7.9 and 8.1 percent) | looked up in the Census workbook |
| OECD shares of 40, 20.4 and 11.9 percent | computed from the country shares; the same averages also stand ready-made in the OECD table |
| OECD averages by year and by sector, and their changes | computed from the country shares |
| ratios of France, Germany and Italy | computed from two shares each |
| country shares; numbers for the European Union | looked up |

## 4. How it was checked
Two agents of the census project ran the checks on 23 December 2026: the one that wrote the code, and a second one in a fresh copy with new downloads. Their files are identical.
The second agent added `improved/code/05_second_check.py`; its results are in `improved/out/second_check.tsv`.
The match rule, the table, the waves and the size classes were written down before any share was read from the Census tables (`improved/checks/rule-before-computing.md`). The second agent confirmed the order from the log of the session: the rule was saved
nine seconds before the first share was printed. Until then only sheet names, column heads and the sheet of dates had been read. The drawn value was known.

| check | result |
|---|---|
| ratio, United States, the two waves collected in June 2025 | 1.669 against 1.668 drawn |
| the same, the two waves that ask about June 2025 | 1.528 against 1.668 drawn, a miss |
| waves collected in June, from two other copies of July 2025 and from the Census site in December 2026 | 1.669 each time |
| OECD, 250 or more employees | 40.0 against 40 |
| OECD, 50 to 249 employees | 20.4 against 20.4 |
| OECD, 10 to 49 employees | 11.9 against 11.9 |
| the same three with the 34 countries of Figure 2 | 37.8, 19.2 and 11.2, three misses |
| the same three on the table of December 2026 | 40.7, 20.8 and 12.1 |
| averaging rule against the OECD's own average cells | 69 of 69, equal to six decimals |
| the OECD's own averages removed, or replaced by a false value | computed shares unchanged |
| newest year of each country against the note of Figure 2 | same 10 countries, same years |
| Figure 1 | 3 of 5 values within one pixel (0.04 points), 5 of 5 within 0.05 |
| Figure 2, bars | 30 of 35 within one pixel (0.10 points), 35 of 35 within 0.12 |
| Figure 4 | 40 of 40 within 0.1 points |
| Figure A.1, four countries | 9 of 9 within 0.05 points |
| Figure A.2, France, Germany, Italy, United States | 4 of 4 within 0.002 |
| other numbers of the text, computed | 11 of 12 agree |
| other numbers of the text, looked up (EU) | 4 of 4 agree |

**What the match of the ratio means.** The 4 percent rule can fail here. One wave alone gives 1.80 or 1.54, the two waves that ask about June give 1.53, and December 2024
gives 2.12. All miss. Of the 53 pairs of neighboring waves from September 2023 to October 2025, 9 fall within 4 percent, and only the pair used here falls within 0.01.
So the match shows, with little doubt, which cells the authors divided. The rule is not sharp for every choice: small firms of 10 to 19 employees would give 1.66, and the question on future use 1.72. Both would pass.
The match does not show that the gap between large and small firms is 1.67. The survey's own error is about 0.3 either way, four to five times the 4 percent band (0.07). The two readings
of "June", 1.67 and 1.53, differ by less than that error.

**What the match of the OECD shares means.** Little. The three averages stand ready-made in the OECD table, and the paper's note to Figure 1 refers to the values as reported there.
The rule for the averages was inferred from those same cells. A rule that gives back the table's cells also gives back the paper's numbers, so this match is by construction.
The ready-made averages never enter the calculation.

Checks that fell short:
- The ratio with the waves that ask about June, and the OECD shares with the 34 countries of Figure 2, as in the table above.
- Figures 1 and 2: 7 of 40 drawn values are more than one pixel away, by at most 0.12 points.
- The share in transportation and storage grew by 63 percent between 2021 and 2024; the paper says "about 60%".

## 5. What it does not do
- It does not check the use of AI by firms. The answers are held by the Census Bureau and the other statistical offices.
- It does not say how large the gap is. From the Census Bureau's standard errors, the ratio lies between 1.37 and 1.97 (95 percent, errors taken as independent;
  the two waves ask different panels of firms). One wave alone moves it from 1.54 to 1.80.
- The survey question asked about AI "in producing goods or services". It was reworded later, so newer waves are not comparable.
- It leaves out the bars of Canada, Japan and the United Kingdom in Figures A.1 and A.2, Figure 3 except four values, the comparison with cloud computing (pages 9 and 10),
  Figure 8, and the results of the OECD's own survey of firms (Figures 9 to 12).

## 6. Choices the paper does not state
Details, with the result of each other choice, are in `improved/out/choices.tsv`. All were made before the calculation.
- **Which waves are "June 2025".** The paper says only that a year's figure is the average of its last two available waves, and that for 2025 this is the month of June (page 61). Each wave has two
  pairs of dates: when the answers were collected, and the two weeks before, which the question asks about.

  | reading | waves | collected | ask about | ratio | against 1.668 |
  |---|---|---|---|---|---|
  | by collection date (used) | 202512 and 202513 | 2 to 29 June | 19 May to 15 June | 1.669 | matches |
  | by the period asked about | 202513 and 202514 | 16 June to 13 July | 2 to 29 June | 1.528 | misses |

  The paper's words fit both. The first pair was the newest on the Census site from 3 to 16 July 2025 and the second from 17 July, and the paper read its sources in July.
  The words on December 2023 and December 2024 also fit both.
  For the first reading: the Census Bureau's data dictionary builds the name of a wave from the day its collection starts, so its last two waves of 2023 are the two collected in December.
  The paper's Figure A.1 agrees: the United States bar for 2023 is drawn at 4.92 percent. By collection date we get 4.90, by the period asked about 4.75. The bars for 2024 and 2025
  do not separate the readings beyond doubt (6.20 and 9.25 against 6.15 and 9.30; drawn 6.20 and 9.23). This evidence was found after the calculation.
  For 2025 itself, the drawn ratio is the only thing in the paper that settles it.
- **Which copy of the workbook.** The Internet Archive's copy of 3 July 2025, in which these two waves are the newest. The other copies give the same number.
- **How the OECD average is formed.** The paper says "unweighted average" and not how old a value may be. The OECD's own rule was used: up to three years before.
  The text says "in 2024 (or in the most recent available year)", which a reader could take as
  the 34 countries drawn in Figure 2. These go back to 2020. With them the shares would be 37.8, 19.2 and 11.2, and all three would miss.
  This choice was not blind: the rule, and its result of 40.0 for large firms, were already known from the project's work on another OECD paper.

## 7. How to get the data
All inputs are public and need no sign-in. `improved/code/00_fetch.py` downloads them and compares each file with the checksum in `improved/inputs/SOURCES.tsv`.
The repository holds none of these tables. The result files show some values of single countries, with their source. The agencies revise the live tables;
when a checksum differs, the script says so, and the results can differ too.
- US Census Bureau, Business Trends and Outlook Survey, workbook "Employment Size Class": the Internet Archive's copies of 3, 17 and 31 July 2025, and the live file (modified 14 December 2026).
- US Census Bureau, same survey, workbook "AI Core Questions", live file (modified 17 December 2025). It still holds the values of June 2025; the live "Employment Size Class" file does not.
- OECD, ICT Access and Usage by Businesses, version 1.0: the Internet Archive's copy of 16 July 2025, and the live table of 23 December 2026.
- Eurostat, table isoc_eb_ai (updated 15 June 2026).

## 8. How to run it
Python 3.11, numpy 1.26, openpyxl 3.1. From the folder `improved/`, about one minute:

    python3 code/00_fetch.py
    python3 code/02_main_output.py
    python3 code/03_oecd_and_text.py
    python3 code/04_checks.py
    python3 code/05_second_check.py

`python3 code/01_read_figures.py <paper.pdf>` repeats the reading of the figures. It needs the paper, PyMuPDF and Pillow. Its result is in `improved/checks/figure_readings.tsv`.

## 9. Files
- `improved/code/`: the scripts.
- `improved/out/`: results, choices and the list of checks.
- `improved/checks/`: the rule written before computing, readings of the figures, comparison with the drawings.
- `improved/inputs/SOURCES.tsv`: address, date, version and sha256 of each input.

## Note of 29 December 2026: the 10 percent match rule

On 29 December 2026 the project lead changed the census project's match rule: a re-run number matches when it is within 10 percent of the printed number and in the same direction. The condition that it also round to the printed digits was dropped, and a printed bound is compared as the printed number. The rules for a match stated in this file are those in force when it was written (within 4 percent, and in some cases rounding to the printed digits). Under the new rule the level of this study, 6 of 6, does not change.

## Note of 31 December 2026: the level of the study

Some levels of the census changed on this date, after a second assessment of its studies. Nothing in the code or the results of this repository changed. The level of the study as published went from 2 to 3: the OECD, its named author, posts the database that holds the adoption rates by firm size, and that counts as the authors' data. The database is the OECD's ICT Access and Usage by Businesses, which this code already reads. The level with this improvement stays at 6, and the improvement raises the study from 3 to 6.

31 December 2026: as published 2 to 3 of 6; with this improvement 6 of 6, unchanged.
