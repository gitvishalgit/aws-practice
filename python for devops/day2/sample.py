import re
from collections import Counter
from pathlib import Path
KNOWN_LEVEL = ("DEBUG","INFO","WARNING",'ERROR',"CRITICAL")
# A log level is an all-uppercase word (optionally with digit and underscore),
# eg: INFO, WARNING, TRACE, FATAL, ERROR_2 this lets us pick new levels 
# that are not hard coded above.
LEVEL_PATTERN = re.compile(r"\b[A-Z][A-Z0-9_]+\b")



def count_log_level(text):
    counter= Counter({level:0 for level in KNOWN_LEVEL})
    print(counter)
    for line in text.splitlines(): # return list of text ['2025-01-10 09:00:01 INFO Application started successfully',..]
        tokens = line.split() # INFO database con -> ["INFO","database","con"]
        # print(tokens)
        for token in tokens:
            clean_token = token.strip("[]():")
            print(clean_token)
            if LEVEL_PATTERN.fullmatch(clean_token):
                counter[clean_token] += 1 # counter[INFO]=3
                break
    return dict(counter)

def read_log_file(path):
    return Path(path).read_text(encoding="utf-8")

text=r"E:\aws remote repo\python for devops\day2\app2.log"
result = count_log_level(read_log_file(text))
print(result)