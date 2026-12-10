import os

# The line this entry submits: a universal law of Chinese family group
# chats -- a one-cent red packet at 3 a.m. resurrects the entire family,
# including Dad, who claimed to be asleep hours ago.
LINE = "凌晨3点，爷爷在家族群发了个0.01元的红包，17个人秒醒——包括声称早就睡了的我爸。"


def write_entry():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    return path


if __name__ == "__main__":
    write_entry()
