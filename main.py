import os

LINE = (
    "I didn't vanish, I eloped with a puddle: after rain stabbing me, wind "
    "flipping me inside-out until my ribs snapped, and you leaving me in "
    "taxis, it was the first thing that ever held me gently."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
