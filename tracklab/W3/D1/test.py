"""
W3D1 独立练习：用 SampleLog 保存和读取样本记录

样本格式
    每条记录是一个字典，下面的 a 和 b 可以直接使用。
    frame 是图片文件名，类型为 str，包含扩展名。
    box 是包含四个数的列表，顺序为 [x, y, w, h]。
    x 和 y 是框左上角的坐标，w 和 h 是宽度和高度。样例中含有负坐标和小数。

练习要求
    1. 定义 SampleLog 类。在 __init__ 中让每个实例拥有自己的空列表。
    2. 实现 add(record) 方法，把一条完整记录追加到当前实例的列表末尾。
    3. 实现 get(index) 方法，按索引返回完整记录，以便调用者继续取 frame 或 box。
       索引从 0 开始，记录按加入顺序排列。本次练习只使用有效索引。

验收
    1. 创建实例 train，依次加入 a 和 b。用 get(1) 读回第二条记录，
       用 assert 核对它的 box 等于 [-5, 8, 12.5, 16]。
    2. 再创建实例 valid，只加入 b。分别打印 train 和 valid 中索引 0 的帧名。
       预期输出为两行：
       0001.jpg
       0002.jpg
"""

a = {"frame": "0001.jpg", "box": [2, 3, 10, 8]}
b = {"frame": "0002.jpg", "box": [-5, 8, 12.5, 16]}

# 在下面编写 SampleLog 类和验收代码。
class Samplelog:
    def __init__(self):
        self.frame_list=[]

    def add(self,record):
        self.frame_list.append(record)

    def get(self,index):
        return self.frame_list[index]

train=Samplelog()
train.add(a)
train.add(b)

valid=Samplelog()
valid.add(b)

print(train.get(0)["frame"])
print(valid.get(0)["frame"])