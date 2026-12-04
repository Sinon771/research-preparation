# W2D6 独立练习：生成图片标注清单
#
# 输入资源（绝对路径）
# 图片目录：E:/pyProject/DL_learning/tracklab/W2/D4/image_samples
# 标注文件：E:/pyProject/DL_learning/tracklab/W2/D5/test.txt
# 以本脚本所在目录为起点，相对路径分别是 ../D4/image_samples 和 ../D5/test.txt。
#
# 任务要求
# 1. 只扫描图片目录当前层的普通 .jpg 文件，扩展名比较时忽略大小写。
#    0020.JpG 是图片，archive.jpg 是目录。
# 2. 沿用 D5 的标注格式 frame,x,y,w,h。样例约定每个帧名至多出现一次。
#    用完整文件名配对，分别报告缺标注的图片和缺图片的标注。
# 3. 将成功配对的样本按帧名升序输出到 JSON 和 CSV。
#    JSON 每条包含 frame 和 box，box 是四个数的列表。
#    CSV 列名依次为 frame,x,y,w,h。
#
# 验收证据
# 1. 原始输入应得到 3 条成功配对、17 张图片缺标注、0 条标注缺图片。
#    0020.JpG 应出现在缺标注名单里。
# 2. 从两份清单读回 0002.jpg，用 assert 核对它的框是 [-5.0, 8.0, 12.5, 16.0]。
#    CSV 的四个坐标按数值核对。
# 3. 用标注副本，把其中一行的宽度改成 bad。程序应指出文件、行号和转换失败的原因，
#    并停止生成本次清单。保留报错和对应的输入行。
#
# 变化题
# 另用一份标注副本，把原来的三条标注倒序，再加入 0999.jpg,1,2,3,4。
# 两份清单的样本顺序和坐标应与原始运行一致，诊断应指出 0999.jpg 缺图片。

import csv
import json
from math import isfinite
from pathlib import Path


def list_image_names(directory):
    names = []
    for item in directory.iterdir():
        if item.is_file() and item.suffix.lower() == ".jpg":
            names.append(item.name)
    return sorted(names)


def parse_box(raw):
    fields = raw.strip().split(",")
    if len(fields) != 5:
        raise ValueError("标注必须恰好有 5 个字段")

    frame = fields[0].strip()
    if not frame:
        raise ValueError("图片名不能为空")

    x = float(fields[1])
    y = float(fields[2])
    w = float(fields[3])
    h = float(fields[4])
    box = [x, y, w, h]

    for coordinate in box:
        if not isfinite(coordinate):
            raise ValueError("框坐标必须是有限数值")
    if w <= 0 or h <= 0:
        raise ValueError(f"宽和高必须大于 0，实际是 w={w}, h={h}")

    return {"frame": frame, "box": box}


def load_boxes(path):
    labels = []
    with path.open("r", encoding="utf-8") as f:
        for line_no, raw in enumerate(f, start=1):
            try:
                label = parse_box(raw)
            except ValueError as exc:
                raise ValueError(
                    f"{path} 第 {line_no} 行标注无效，原文 {raw.rstrip()!r}，原因 {exc}"
                ) from exc
            labels.append(label)
    return labels


def match_boxes(image_names, labels):
    box_by_frame = {}
    for label in labels:
        box_by_frame[label["frame"]] = label["box"]

    records = []
    missing_labels = []
    for frame in image_names:
        if frame in box_by_frame:
            records.append({"frame": frame, "box": box_by_frame[frame]})
        else:
            missing_labels.append(frame)

    image_set = set(image_names)
    missing_images = []
    for frame in box_by_frame:
        if frame not in image_set:
            missing_images.append(frame)

    return records, missing_labels, sorted(missing_images)


def write_manifests(records, json_path, csv_path):
    with json_path.open("w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)

    with csv_path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["frame", "x", "y", "w", "h"])
        for record in records:
            x, y, w, h = record["box"]
            writer.writerow([record["frame"], x, y, w, h])


def check_outputs(records, json_path, csv_path):
    with json_path.open("r", encoding="utf-8") as f:
        json_records = json.load(f)
    assert json_records == records, "JSON 读回的记录与清单不一致"

    csv_records = []
    with csv_path.open("r", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            box = [float(row["x"]), float(row["y"]), float(row["w"]), float(row["h"])]
            csv_records.append({"frame": row["frame"], "box": box})
    assert csv_records == records, "CSV 读回的记录与清单不一致"


def run(image_dir, annotation_path, output_dir):
    image_names = list_image_names(image_dir)
    labels = load_boxes(annotation_path)
    records, missing_labels, missing_images = match_boxes(image_names, labels)

    json_path = output_dir / "manifest.json"
    csv_path = output_dir / "manifest.csv"
    write_manifests(records, json_path, csv_path)
    check_outputs(records, json_path, csv_path)

    print(f"成功配对 {len(records)} 条")
    print(f"缺标注 {len(missing_labels)} 张", missing_labels)
    print(f"缺图片 {len(missing_images)} 条", missing_images)
    return records


day_dir = Path(__file__).resolve().parent
week_dir = day_dir.parent

image_dir = week_dir / "D4" / "image_samples"
annotation_path = week_dir / "D5" / "test.txt"
records = run(image_dir, annotation_path, day_dir)

assert len(records) == 3
assert records[1] == {
    "frame": "0002.jpg",
    "box": [-5.0, 8.0, 12.5, 16.0],
}