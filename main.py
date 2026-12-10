import os

# The line this entry submits: Dad announces at 3 a.m. that he has found
# where Mum hides her private stash -- and Mum, instantly, replies with
# a live location pin. She heard everything, the sharing was never off,
# and Dad has been talking in front of an open microphone all along.
LINE = "凌晨三点我爸在家族群宣布：都起来，我找到你妈藏私房钱的地方了，我妈秒回了一个实时位置。"


def write_entry():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    return path


if __name__ == "__main__":
    write_entry()
