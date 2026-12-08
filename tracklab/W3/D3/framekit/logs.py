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

