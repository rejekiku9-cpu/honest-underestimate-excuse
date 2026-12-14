THE_EXCUSE = "I underestimated the task, then overestimated myself, in that order. I will have it to you by noon, and this time that estimate comes from having actually started."

import os
import sys
os.makedirs("/output", exist_ok=True)
try:
    with open("/output/entry.txt", "w", encoding="utf-8") as file_handle:
        file_handle.write(THE_EXCUSE)
except OSError as e:
    sys.exit(f"Failed to write /output/entry.txt: {e}")
print(THE_EXCUSE)