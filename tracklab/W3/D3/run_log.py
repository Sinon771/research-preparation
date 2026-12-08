from framekit.logs import SequenceLog,FrameSubset

if __name__=="__main__":
    log=SequenceLog("walk")
    a = {"frame": "0001.jpg", "box": [2, 3, 10, 8]}
    b = {"frame": "0002.jpg", "box": [-5, 8, 12.5, 16]}
    log.add(a)
    log.add(b)
    indices=[1,0]
    result=FrameSubset(log,indices)
    for i in range(len(result)):
        record = result[i]
        print(record["frame"])

