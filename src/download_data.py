"""Download the SMS Spam Collection dataset to data/raw/SMSSpamCollection.

Usage (from the project root sms-spam-classifier/, with .venv activated):
    python src/download_data.py

Data source: UCI Machine Learning Repository
https://archive.ics.uci.edu/dataset/228/sms+spam+collection
"""

import io
import urllib.request
import zipfile
from pathlib import Path

# ---- Config: keep all hard-coded values at the top so they are easy to change ----
URL = "https://archive.ics.uci.edu/static/public/228/sms+spam+collection.zip"
FILE_IN_ZIP = "SMSSpamCollection"  # the file we need inside the zip archive

# Path(__file__) is the location of this script: .../sms-spam-classifier/src/download_data.py
# .parent goes up to src/, and .parent again goes up to the project root.
# This way the paths are correct no matter which folder you run the script from.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_ROOT / "data" / "raw"
OUTPUT_FILE = RAW_DIR / FILE_IN_ZIP


def download(url: str) -> bytes:
    """Download a file and return its content as bytes."""
    print(f"Downloading: {url}")
    with urllib.request.urlopen(url, timeout=60) as response:
        data = response.read()
    print(f"Downloaded: {len(data) / 1024:.0f} KB")
    return data


def extract(zip_bytes: bytes, name: str) -> bytes:
    """Read one file out of a zip archive held in memory."""
    # io.BytesIO wraps bytes in a file-like object,
    # so we can open the zip without saving it to disk first.
    with zipfile.ZipFile(io.BytesIO(zip_bytes)) as zf:
        print(f"Files in the zip: {zf.namelist()}")
        return zf.read(name)


def check(path: Path) -> None:
    """Sanity check: count the messages and how many have each label."""
    counts = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            label = line.split("\t", 1)[0]  # each line is: label<TAB>message
            counts[label] = counts.get(label, 0) + 1

    total = sum(counts.values())
    print(f"\nData check: {total} messages in total")
    for label, n in sorted(counts.items()):
        print(f"  {label:>4}: {n:>5} ({n / total:.1%})")


def main() -> None:
    # Skip the download if the file is already there
    if OUTPUT_FILE.exists():
        print(f"Data already exists: {OUTPUT_FILE}")
    else:
        RAW_DIR.mkdir(parents=True, exist_ok=True)  # create the folder if needed
        zip_bytes = download(URL)
        content = extract(zip_bytes, FILE_IN_ZIP)
        OUTPUT_FILE.write_bytes(content)
        print(f"Saved to: {OUTPUT_FILE}")

    check(OUTPUT_FILE)


# Only run main() when this file is run directly,
# not when another file imports it.
if __name__ == "__main__":
    main()
