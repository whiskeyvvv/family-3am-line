import os

# The line this entry submits: one message that could genuinely land in a
# family group chat at 3 a.m. -- a parent, wide awake, deputizing everyone.
LINE = (
    "It's 3 a.m. and Mom just texted the family chat: 'Nobody move. "
    "The dog is staring at a corner of the kitchen and I need witnesses.'"
)


def write_entry():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    return path


if __name__ == "__main__":
    write_entry()
