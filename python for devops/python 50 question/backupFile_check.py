from pathlib import Path

backup = Path("/backups/database.sql")

if backup.exists():
    print("Backup file exists")
    print("Size:", backup.stat().st_size)
else:
    print("Backup is missing")