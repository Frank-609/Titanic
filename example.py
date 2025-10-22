from datetime import datetime

with open("status.txt", "a") as f:
    f.write(f"Updated on {datetime.now()}\n")
