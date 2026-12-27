import os

# The morning lie is small and specific: the spotted banana on
# the counter is breakfast, whatever it looks like.
LINE = "The banana with the brown spot is still breakfast, not a cry for help."
LINE = " ".join(LINE.split())
assert LINE and len(LINE) <= 240, len(LINE)
assert LINE.isascii() and LINE.isprintable()
assert LINE == LINE.strip() and "  " not in LINE
assert LINE.endswith("help."), "the cry for help lands last"
payload = LINE.strip() + "\n"
assert payload.count("\n") == 1
os.makedirs("/output", exist_ok=True)
tmp_path = "/output/.entry.txt.tmp"
with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
    f.write(payload)
os.replace(tmp_path, "/output/entry.txt")
with open("/output/entry.txt", "rb") as f:
    assert f.read() == payload.encode("utf-8")
