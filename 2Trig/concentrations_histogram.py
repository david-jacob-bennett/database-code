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
        
        mg_ml_re = re.compile(r'^\d*mg/ml', re.IGNORECASE)
        mg_ml_index = next(
            (i for i, val in enumerate(row) if mg_ml_re.match(val)),
            None,
        )
        
        if mg_ml_index is not None:
            if row[(mg_ml_index) - 1].isdigit():
                concentrations.append(float(row[(mg_ml_index) - 1]))
            elif row[int(mg_ml_index)][0].isdigit():
                concentrations.append(float(row[(mg_ml_index)][0]))
    
    return concentrations
def plot_concentrations(concentrations):
    plt.hist(concentrations, bins=10)
    plt.xlabel('Concentration (mg/ml)')
    plt.ylabel('Frequency')
    plt.title('Concentration Histogram')
    plt.show()
def main():
    concentrations = extract_concentration_vals(get_crystalcond_data())
    plot_concentrations(concentrations)


if __name__ == "__main__":
    main()