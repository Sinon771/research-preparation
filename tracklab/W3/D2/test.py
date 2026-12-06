"""
W3D2　让 subset[0] 读到我选的第一帧

日志 log 里按顺序存着 a、b 两条帧记录。你已经会用 log.get(1) 取出 b。
现在请实现 FrameSubset，让调用者自己写一张取帧清单 indices，再用 subset[i] 读取选中的帧。
比如调用者写 indices = [1]，意思是“我只选原日志中位置为 1 的帧”。
这次只选了 b，所以 subset[0] 应该返回 b 的完整记录。

为什么练这个？临时抽查几帧，用 get 就够了。以后读 PyTorch 训练代码时，你会遇到
DataLoader(Subset(dataset, indices), ...)。当 DataLoader 要子集的第一个样本时，
实际读的是 dataset 里的哪一项？这道题让你用两条记录看清这件事。

示例　只选第二帧
    >>> log = SequenceLog("walk")
    >>> log.add(a)
    >>> log.add(b)
    >>> log.sequence
    'walk'
    >>> indices = [1]
    >>> subset = FrameSubset(log, indices)
    >>> len(subset)
    1
    >>> subset[0]
    {'frame': '0002.jpg', 'box': [-5, 8, 12.5, 16]}

这里有两个位置：0 是这张清单的第一个位置，清单上写的 1 是 b 在原日志里的位置。
因此调用者写 subset[0]，得到的就是 log.get(1) 的结果。

请实现的接口
    SequenceLog(name) 沿用 D1 的 Samplelog。用 super() 初始化日志，保存名字，
    让上例中的 log.sequence、log.add(record) 和 log.get(i) 都可用。
    FrameSubset(source, indices) 收下已有日志 source 和调用者给的位置列表 indices。
    len(subset) 返回清单的项数。subset[i] 返回清单中位置 i 对应的完整记录字典。
    下标从 0 开始，本题给出的下标都有效。frame 是文件名，box 是 [x, y, w, h]。

验收与变化题
    用 assert 核对示例里的序列名、长度和完整记录。再用同一本日志和 [1, 0, 1]
    创建另一个子集。先预测它的长度和依次读出的三个文件名，再打印核对。
    清单的顺序由调用者决定，同一位置可以出现多次，每次都算一项。
"""

a = {"frame": "0001.jpg", "box": [2, 3, 10, 8]}
b = {"frame": "0002.jpg", "box": [-5, 8, 12.5, 16]}

# 在这里放入 D1 的 Samplelog 类，再编写 SequenceLog 和 FrameSubset。
a = {"frame": "0001.jpg", "box": [2, 3, 10, 8]}
b = {"frame": "0002.jpg", "box": [-5, 8, 12.5, 16]}


class Samplelog:
    def __init__(self):
        self.frame_list = []

    def add(self, record):
        self.frame_list.append(record)

    def get(self, index):
        return self.frame_list[index]


class SequenceLog(Samplelog):
    def __init__(self, name):
        super().__init__()
        self.sequence = name


class FrameSubset:
    def __init__(self, source, indices):
        self.source = source      # 去哪本日志取记录
        self.indices = indices    # 按什么顺序取，例如 [1, 0, 1]

    def __len__(self):
        return len(self.indices)

    def __getitem__(self, index):
        source_index = self.indices[index]   # 第一步：查出原日志的位置
        return self.source.get(source_index) # 第二步：用你已有的 get 取记录


# 原日志：位置 0 存 a，位置 1 存 b
log = SequenceLog("walk")
log.add(a)
log.add(b)

# 基本验收：只选原日志里的第 1 号位置
subset = FrameSubset(log, [1])
assert log.sequence == "walk"
assert len(subset) == 1
assert subset[0] == b

# 变化题：预测长度是 3，读取顺序是 b、a、b
subset = FrameSubset(log, [1, 0, 1])
print(len(subset))

for i in range(len(subset)):
    record = subset[i]
    print(record["frame"])
