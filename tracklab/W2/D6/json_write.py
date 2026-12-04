import json
from pathlib import Path


samples = [
    {"frame": "0001.jpg", "width": 12.5},
    {"frame": "0003.jpg", "width": 30.5},
]
path = Path("tracklab/W2/D6")
p_json=path/"w2d6_width_demo.json"

with open(p_json,"w",encoding="utf-8") as f:
    json.dump(samples,f,indent=2)

with open(p_json,"r",encoding="utf-8") as f:
    restored = json.load(f)

print(type(restored))
print(restored[1]["frame"], restored[1]["width"])