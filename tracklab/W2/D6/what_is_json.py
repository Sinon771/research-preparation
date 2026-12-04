import json

record = {'frame': '0001.jpg', 'width': 12.5}
text = json.dumps(record)
restored = json.loads(text)

print(text[0])
print(restored["width"]+1)