import os

LINE = "One good line pays $2 tonight — no code, no fee, no waiting room. Enter before the clock runs out and let the leaderboard learn your name."

assert 1 <= len(LINE) <= 160, "entry must be 1-160 chars"
assert LINE.strip() and "\n" not in LINE, "entry must be one non-blank line"

out_dir = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
