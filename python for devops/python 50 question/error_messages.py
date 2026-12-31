from pathlib import Path

for file in Path("Logs").glob("*.log"):
    with file.open(errors="replace") as f:
        for line_number, line in enumerate(f, 1):
            if "ERROR" in line.upper():
                print(file, line_number, line.strip())