from matplotlib import pyplot as plt
import sqlite3
import re

def get_crystalcond_data():
    with sqlite3.connect('data.db') as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT crystalcond FROM data_table WHERE crystalcond LIKE '%mg/ml%'")
        rows = cursor.fetchall()
        return rows

# not quite working. Need to figure out the nonetype indexes I am getting. Then the next steps will be to plot the points.
def extract_concentration_vals(rows):
    concentrations = []
    for row in rows:
        row = str(row)
        row = row.strip('()').split(' ')
        print(row)
        mg_ml_re = re.compile(r'^\d*mg/ml', re.IGNORECASE)
        mg_ml_index = next(
            (i for i, val in enumerate(row) if mg_ml_re.match(val)),
            None,
        )
        print(mg_ml_index)
        if mg_ml_index is not None:
            if row[(mg_ml_index) - 1].isalnum():
                concentrations.append(float(row[(mg_ml_index) - 1]))
            elif row[int(mg_ml_index)][0].isalnum():
                concentrations.append(float(row[(mg_ml_index)][0]))
    print(concentrations)
    return concentrations

def main():
    return extract_concentration_vals(get_crystalcond_data())

if __name__ == "__main__":
    main()