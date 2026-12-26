# One Hoodie, Three Outfits: writes the one judged line to /output/entry.txt.
import os
LINE = 'Three outfits for two days, yet you wore one hoodie - then stuffed me with a snow globe, wet socks, and souvenirs for people you barely like.'
assert 1 <= len(LINE) <= 160
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
