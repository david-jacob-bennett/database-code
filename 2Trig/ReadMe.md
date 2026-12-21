Crystal Data Parser: Excel to SQL Database

A Python tool that turns Excel spreadsheets from protein crystal X-ray diffraction experiments into a searchable SQLite database. It also matches each crystal to the pH of the solution it was grown in, since the spreadsheets did not record that information.

Background

During data collection at Stanford's synchrotron facility, crystal information was recorded in Excel files. These files were spread across many sheets and did not include the pH of each crystal's growth solution. This project consolidates that data into one database and fills in the missing pH values by cross-referencing a second database of harvested crystals.

What it does
Reads the Excel files and loads their contents into a table in a SQLite database (.db file).
Matches each crystal to its growth-solution pH using the harvest records in CrystalDex.db.
Generates plots from the combined data.
Project structure
main folder/
├── 2Trig/
│   ├── grab_excel_info.py    # reads the Excel files and builds the SQL database
│   ├── get_pH.py             # matches each crystal to its pH
│   ├── match_synonyms.py     # helper used by get_pH.py to match differently named entries
│   ├── 1TEL_pH_plot.py       # generates a plot from the database
│   ├── pH_hist.py            # generates a pH histogram from the database
│   └── (backups of the original Excel files)
└── CrystalDex.db             # external database, built by a coworker, of harvested crystals

CrystalDex.db is also a SQLite database. It was created by a lab coworker and is used here as the source of each crystal's harvest information.

Requirements
Python 3
SQLite (the database files are SQLite .db files, so no separate database server is needed)
Libraries: [list the libraries you import, e.g. pandas, openpyxl, matplotlib]
Usage

Run the scripts in this order from the 2Trig folder:

python grab_excel_info.py    # builds the database from the Excel files
python get_pH.py             # adds the pH for each crystal
python pH_hist.py            # optional: pH histogram
python 1TEL_pH_plot.py       # optional: 1TEL pH plot
Output

The database currently has one table containing all of the crystal information, with one row per crystal.

Data

The original spreadsheets and CrystalDex.db come from ongoing lab research and are not included in this repository.

Limitations and next steps
File paths are currently hardcoded, so the project only runs on the author's computer. Next step: switch to paths relative to the project folder so it runs anywhere.
Setup instructions and a small made-up sample input file would make it easier to run and test.
