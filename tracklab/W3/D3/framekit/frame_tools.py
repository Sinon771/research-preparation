def frame_name(record):
    return record["frame"]

if __name__ == "__main__":
    sample = {"frame": "0001.jpg"}
    print(frame_name(sample))