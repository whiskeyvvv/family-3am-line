import os

# The funniest one-line review of adulthood.
# AM3, astra medium native draft; reviewed, wording kept verbatim.
LINE = (
    "Adulthood loses a star for the little \"Buy it again\" button "
    "under my dad's urn in my order history."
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
