samples = [
    {"frame": "0001.jpg", "width": 12.5},
    {"frame": "0003.jpg", "width": 30.5},
]

assert len(samples) == 2, "清单应该有两条记录"

second = samples[1]
assert second["frame"] == "0003.jpg", "第二条记录的帧名不符"
assert second["width"] == 30.5, f"第二张图的宽度实际为 {second['width']}"

print("样例检查通过")