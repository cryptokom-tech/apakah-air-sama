import os
import sys

LINE = "Tidak: air yang sama persis, begitu tumpah di lantai, langsung berubah dari minuman jadi penyesalan."

# Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
# not only white space, and the entry is one line.
if not LINE.strip() or len(LINE) > 140 or "\n" in LINE:
    sys.exit(1)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
