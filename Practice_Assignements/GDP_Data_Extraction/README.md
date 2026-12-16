# Top 10 Economies by GDP: Data Extraction and Processing

## Attribution and Disclaimer

This is a practice project based on the **"Practice Project: GDP Data extraction and processing"** lab by **Abhishek Gagneja**, part of the IBM Skills Network course material (Copyright © 2023 IBM Corporation).

The problem statement, data source and overall workflow come from that lab. The code and documentation in this repository are our own implementation and wording, written as our own approach to the same problem. This project is not affiliated with or endorsed by IBM or Skills Network, and all rights to the original lab remain with its authors.

## Problem

An international firm wants to expand into new countries. As a junior data engineer, the task is to write a script that produces a list of the **10 largest economies in the world**, in descending order of GDP, using GDP figures logged by the **International Monetary Fund (IMF)**.

Requirements:

- GDP values are expressed in **billion USD**, rounded to **2 decimal places**.
- The final result is saved to a CSV file.

## Data Source

An archived copy of the Wikipedia page "List of countries by GDP (nominal)":

```
https://web.archive.org/web/20230902185326/https://en.wikipedia.org/wiki/List_of_countries_by_GDP_%28nominal%29
```

The archived snapshot (2 September 2023) keeps the page layout and values stable, so the results are reproducible. The required table is the **fourth table** on the page (index 3), and its values are in **million USD**.

## Approach

1. **Extract**: `pandas.read_html` loads every table on the page; table index 3 is kept.
2. **Select**: Column positions replace the page's multi-level headers. Columns 0 (country) and 2 (IMF GDP estimate) are kept, along with rows 1 to 10. Row 0 is the world total, which is not a country.
3. **Transform**: GDP is converted to numbers, divided by 1000 (million → billion) and rounded to 2 decimals with `numpy.round`.
4. **Load**: The result is written to `Largest_economies.csv`.

## Requirements

- Python 3.9+
- `pandas`, `numpy`, `lxml`

```bash
pip install pandas numpy lxml
```

## Usage

```bash
python gdp_top10.py
```

Output: `Largest_economies.csv` with the columns:

| Column | Description |
|---|---|
| `Country` | Country name |
| `GDP (Billion USD)` | IMF GDP estimate in billion USD, 2 decimals |

## Implementation Notes

- `pd.to_numeric(..., errors="coerce")` is used instead of `astype(int)`, so malformed scraped values become `NaN` rather than crashing the script.
- The renamed column is kept in the final result. In the original lab's reference solution, the `rename()` result is not assigned back, so the column keeps the "Million USD" label.
- The CSV is written without the index column.

## Skills Practiced

- Web scraping with `pandas.read_html`
- DataFrame selection and slicing
- Unit conversion and rounding with NumPy
- Exporting data to CSV
