import re

def solution(files):
    return sorted(files, key=lambda x: (
        re.match(r'(\D+)(\d+)', x).group(1).lower(),
        int(re.match(r'(\D+)(\d+)', x).group(2))
    ))