"""
Top 10 Economies by GDP (IMF estimates)

Attribution:
    Based on the "Practice Project: GDP Data extraction and processing" lab
    by Abhishek Gagneja, IBM Skills Network (Copyright (c) 2023 IBM Corporation).
    The task, data source and overall workflow come from that lab.

Disclaimer:
    The code below is our own implementation, written to solve the same
    problem in our own way. It is not the original course material and is
    not affiliated with or endorsed by IBM or Skills Network.
"""

import numpy as np
import pandas as pd

SOURCE_URL = (
    "https://web.archive.org/web/20230902185326/"
    "https://en.wikipedia.org/wiki/List_of_countries_by_GDP_%28nominal%29"
)
OUTPUT_FILE = "Largest_economies.csv"


def fetch_gdp_table(url: str) -> pd.DataFrame:
    """Download all tables on the page and return the IMF GDP table."""
    return pd.read_html(url)[3]


def clean_top_ten(raw: pd.DataFrame) -> pd.DataFrame:
    """Keep country + IMF GDP for the 10 largest economies, in billions USD."""
    raw = raw.copy()
    raw.columns = range(raw.shape[1])

    top = raw.loc[1:10, [0, 2]]
    top.columns = ["Country", "GDP (Million USD)"]

    millions = pd.to_numeric(top["GDP (Million USD)"], errors="coerce")
    top["GDP (Billion USD)"] = np.round(millions / 1000, 2)

    return top[["Country", "GDP (Billion USD)"]].reset_index(drop=True)


def main() -> None:
    result = clean_top_ten(fetch_gdp_table(SOURCE_URL))
    result.to_csv(OUTPUT_FILE, index=False)
    print(result)


if __name__ == "__main__":
    main()
