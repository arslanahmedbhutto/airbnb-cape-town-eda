"""Download the Inside Airbnb Cape Town snapshot used by the notebook (CC BY 4.0).

Run from the repo root:  python data/download.py
"""
from pathlib import Path
from urllib.request import urlretrieve

SNAPSHOT = "2026-09-23"
BASE = f"https://data.insideairbnb.com/south-africa/wc/cape-town/{SNAPSHOT}"
FILES = {
    "listings.csv.gz": f"{BASE}/data/listings.csv.gz",               # detailed listings (~90 columns)
    "listings_summary.csv": f"{BASE}/visualisations/listings.csv",   # summary listings (19 columns)
}

raw = Path(__file__).resolve().parent / "raw"
raw.mkdir(exist_ok=True)
for name, url in FILES.items():
    if not (raw / name).exists():
        print("downloading", url)
        urlretrieve(url, raw / name)
print("done:", sorted(p.name for p in raw.iterdir()))
