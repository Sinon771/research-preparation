import csv
from pathlib import Path

samples = [
    {"frame": "0001.jpg", "width": 12.5},
    {"frame": "0003.jpg", "width": 30.5},
]
path = Path("tracklab/W2/D6")/"w2d6_width_demo.csv"

with open(path,"w",newline="") as f:
    writer = csv.DictWriter(f,fieldnames=["frame","width"])
    writer.writeheader()
    writer.writerows(samples)

with open(path,"r",newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        raw_width = row["width"]
        width = float(raw_width)
        print(row["frame"], type(raw_width), width + 1)    