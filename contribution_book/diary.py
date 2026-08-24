from datetime import datetime
import os

DIARY_FILE = os.path.join("data", "diary.txt")

def write_diary(message):
    """
    Always add a new line at the bottom of the diary.
    Never delete old lines.
    """
    # Make sure the data folder exists
    os.makedirs("data", exist_ok=True)

    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"{now} | {message}\n"

    with open(DIARY_FILE, "a", encoding="utf-8") as f:
        f.write(line)