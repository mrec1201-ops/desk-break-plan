# make.fun one-liner entry: writes the entry text to /output/entry.txt.
# No network; deterministic.
# Gate: 1-1000 chars; this text is about 330 chars.
import os
TEXT = "Day 1: neck rolls + shoulder shrugs, 5 min. Day 2: 20-20-20 eyes — every 20 min, look 20 feet away for 20 seconds. Day 3: standing desk stretch, hip flexors. Day 4: wrist circles + finger spreads. Day 5: walk the hallway, 5 min. Day 6: box breathing, 4-4-4-4. Day 7: full-body stretch, then do Day 1 again — you're a new person now."
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
p = os.path.join(out, "entry.txt")
with open(p, "w", encoding="utf-8", newline="") as f:
    f.write(TEXT)
os.chmod(p, 0o644)
