import os

LINE = "Sorry, my calendar reminder fired, but my brain filed it under 'future me's problem.'"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
