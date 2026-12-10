import os

# The line this entry submits: at 3 a.m. uncle drops a lone "you up?"
# into the family chat and eleven people play dead -- until he adds
# "anyone free tomorrow", and the whole chat instantly replies
# "goodnight" in unison. Everyone was awake; nobody was available.
LINE = "凌晨三点小叔在家族群发了俩字：在吗。再无下文，11个人在线装死。update：他又补了句“明天谁有空”，十秒之内，全群齐刷刷回了一排“晚安”。"


def write_entry():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    return path


if __name__ == "__main__":
    write_entry()
