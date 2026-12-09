import os

# Entry for make.fun: Funniest "I'm Not a Robot" Proof Wins.
# Writes exactly one line — the entry — to /output/entry.txt.
# Nine proofs and counting: the most robotic thing a human can do.
LINE = "I have proved I am not a robot nine times today, which is exactly the sort of thing a robot would keep count of."
# 112 characters — inside the 250-character gate.
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
