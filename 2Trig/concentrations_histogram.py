from matplotlib import pyplot as plt
import sqlite3
import re
from collections import Counter
from statistics import median

MG_ML_RE = re.compile(
    r'(\d+(?:\.\d+)?|\.\d+)'   # 12, 7.5, .5
    r'\s*mg(?:\s*/?\s*ml)?'    # mg, mg/ml, mg / mL, mg ml
    r'(?![a-z])',              # don't match MgCl2, MgSO4
    re.IGNORECASE,
)

def get_crystalcond_data() -> list:
    with sqlite3.connect('data.db') as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT crystalcond FROM data_table WHERE crystalcond LIKE '%mg/ml%'")
        rows = cursor.fetchall()
        return rows

def extract_concentration_vals(rows) -> list:
    concentrations = []
    for row in rows:
        row = str(row)
        row = row.strip('()').split(' ')
        
        mg_ml_re = re.compile(r'^\d*mg(/ml)?', re.IGNORECASE) # I will note that sometimes the concentration is just denoted as mg without the /ml 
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

def get_concentration(text):
    MG_ML_RE = re.compile(
    r'(\d+(?:\.\d+)?|\.\d+)'   # 12, 7.5, .5
    r'\s*mg(?:\s*/?\s*ml)?'    # mg, mg/ml, mg / mL, mg ml
    r'(?![a-z])',              # don't match MgCl2, MgSO4
    re.IGNORECASE,
)
    match = MG_ML_RE.search(str(text))
    return float(match.group(1)) if match else None

def plot_concentrations(concentrations):
    plt.hist(concentrations, bins=10)
    plt.xlabel('Concentration (mg/ml)')
    plt.ylabel('Frequency')
    plt.title('Concentration Histogram')
    plt.show()

def get_unique_proteins() -> list:
    with sqlite3.connect('crystal_info.db') as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT DISTINCT protein FROM data_table")
        rows = cursor.fetchall()
        conn.close()
        return rows

def build_protein_condition_dict() -> dict:
    proteins_and_concentrations = {}
    conn = sqlite3.connect('crystal_info.db')
    cursor = conn.cursor()
    protein_index = 7
    condition_index = 36
    for row in cursor.execute("SELECT * FROM data_table"):
        protein = row[protein_index]
        condition = row[condition_index]
        if protein is None or condition is None:
            continue

        conditions = proteins_and_concentrations.setdefault(protein, [])
        if condition not in conditions:
            conditions.append(condition)
    conn.close()
    return proteins_and_concentrations
    # I need to iterate through my database.
        #if protein is not in the database
            # add it and its concentration
        # if protein in database but concentration is not
            # add concentration
        # else continue

def change_dict_to_concentrations() ->dict:
    dict = build_protein_condition_dict()
    for key, vals in dict.items():
        new_vals = []
        for val in vals:
            conc = get_concentration(val)
            new_vals.append(conc)
        dict[key] = new_vals
    print(dict)
    return dict

DATE_RE = re.compile(r'\(?\b\d{1,2}[./-]\d{1,2}[./-]\d{2,4}\b\)?')

def clean_name(key):
    name = key.split(',')[0]        # drop crystal descriptions
    name = MG_ML_RE.sub('', name)   # drop concentrations
    name = DATE_RE.sub('', name)    # drop dates
    return ' '.join(name.split()).strip(' -_/').upper()

def plot_concentrations(data):
    grouped = {}
    for key, vals in data.items():
        for c in vals:
            if c is None:           # fall back to a concentration in the name
                c = get_concentration(key)
            if c is None:
                continue
            if c > 100:             # probably a typo, so report and skip it
                print(f"Check this entry: {key!r} -> {c}")
                continue
            grouped.setdefault(clean_name(key), []).append(c)

    names = sorted(grouped, key=lambda n: median(grouped[n]))
    fig, ax = plt.subplots(figsize=(10, max(4, 0.22 * len(names))))

    for y, name in enumerate(names):
        counts = Counter(grouped[name])
        ax.scatter(list(counts), [y] * len(counts),
                   s=[20 * n for n in counts.values()],
                   color='tab:blue', alpha=0.7)

    ax.set_yticks(range(len(names)), names, fontsize=7)
    ax.set_ylim(-1, len(names))
    ax.set_xscale('log')
    ticks = [0.2, 0.5, 1, 2, 5, 10, 20, 50]
    ax.set_xticks(ticks, [str(t) for t in ticks])
    ax.set_xlabel('Protein concentration (mg/mL); dot area = count')
    ax.grid(axis='both', alpha=0.3)
    fig.tight_layout()
    fig.savefig('concentrations.png', dpi=200)



def main():
    # concentrations = extract_concentration_vals(get_crystalcond_data())
    # plot_concentrations(concentrations)
    plot_concentrations(change_dict_to_concentrations())

if __name__ == "__main__":
    main()