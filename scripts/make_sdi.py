"""Prepare 02_clean/D5_SDI_clean.csv from the GBD 2023 SDI file downloaded from GHDx.

Input : 01_raw/IHME_GBD_2023_SDI_1950_2023_Y2025M10D12.CSV
        (GHDx record "Global Burden of Disease Study 2023 (GBD 2023) Socio-Demographic Index (SDI) 1950-2023";
        free sign-in required)
Output: 02_clean/D5_SDI_clean.csv with columns location_id, year, sdi (1990-2023, rounded to 4 decimals)
"""
import glob
import pandas as pd

src = glob.glob("01_raw/*SDI*.CSV") + glob.glob("01_raw/*SDI*.csv")
if not src:
    raise SystemExit("Put the GHDx SDI file in 01_raw/ first (see README).")
d = pd.read_csv(src[0])
cols = {c.lower(): c for c in d.columns}
year_col = next(cols[c] for c in cols if c.startswith("year"))
val_col = next(cols[c] for c in cols if c in ("mean_value", "sdi", "val", "value"))
out = (d.rename(columns={year_col: "year", val_col: "sdi"})[["location_id", "year", "sdi"]]
         .query("1990 <= year <= 2023"))
out["sdi"] = out["sdi"].round(4)
out.to_csv("02_clean/D5_SDI_clean.csv", index=False)
print(out.shape)
