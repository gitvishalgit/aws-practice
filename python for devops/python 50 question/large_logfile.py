from pathlib import Path

log_dir = Path(r"Logs")

files = [
    file for file in log_dir.rglob("*")
    if file.is_file()
]

largest = sorted(
    files,
    key=lambda file: file.stat().st_size,
    reverse=True
)

for file in largest[:5]:
    size_mb = file.stat().st_size / 1024  # IN Binary KB
    print(f"{file.name}: {size_mb:.2f} KB")