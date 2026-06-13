# data/download_data.py
from pathlib import Path
import urllib.request
import pandas as pd

RAW = Path(__file__).resolve().parent / "raw"
RAW.mkdir(parents=True, exist_ok=True)

URL = ("https://raw.githubusercontent.com/parsh05/"
       "research_clv_segmentation_online_retail_ii/main/online_retail_data.xlsx")
xlsx_path = RAW / "online_retail_II.xlsx"

# 1. Download the Excel file (~44 MB), but only if we don't already have it
if not xlsx_path.exists():
    print("Downloading Online Retail II (~44 MB)… this may take a minute.")
    urllib.request.urlretrieve(URL, xlsx_path)
    print("Download complete.")
else:
    print("File already downloaded, skipping.")

# 2. The workbook has two yearly sheets. Read ALL of them and stack into one table.
print("Reading both sheets (Excel is slow — give it a minute or two)…")
sheets = pd.read_excel(xlsx_path, sheet_name=None)   # dict: {sheet_name: dataframe}
df = pd.concat(sheets.values(), ignore_index=True)

# 3. Save one combined CSV that the rest of the project will use
out = RAW / "online_retail_II.csv"
df.to_csv(out, index=False)

print("Shape:", df.shape)
print("Columns:", list(df.columns))
print(df.head())
print(f"Saved -> {out}")
