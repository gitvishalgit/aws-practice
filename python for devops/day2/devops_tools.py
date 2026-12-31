# Goal: Count how many lines contain INFO, WARNING, and ERROR
from pathlib import Path
import subprocess
import re
from collections import Counter

KNOWN_LEVEL = ("DEBUG","INFO","WARNING",'ERROR',"CRITICAL")
# A log level is an all-uppercase word (optionally with digit and underscore),
# eg: INFO, WARNING, TRACE, FATAL, ERROR_2 this lets us pick new levels 
# that are not hard coded above.
LEVEL_PATTERN = re.compile(r"\b[A-Z][A-Z0-9_]+\b")

def read_log_file(path):
    return Path(path).read_text(encoding="utf-8")

def count_log_level(text):
    counter= Counter({level:0 for level in KNOWN_LEVEL}) 
    for line in text.splitlines(): # return list of text ['2025-01-10 09:00:01 INFO Application started successfully',..]
        tokens = line.split() # INFO database con -> ["INFO","database","con"]
        for token in tokens:
            clean_token = token.strip("[]():")
            if LEVEL_PATTERN.fullmatch(clean_token):
                counter[clean_token] += 1 # counter[INFO]=3
                break
    return dict(counter)

def show_docker_container():
    return subprocess.run(
        ["docker", "ps", "-a"],
        capture_output=True,
        text=True
    )