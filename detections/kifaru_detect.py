import re
from collections import defaultdict
from pathlib import Path

LOG_FILE = Path("/var/log/nginx/kifaru_access.log")
THRESHOLD = 3

failed_requests = defaultdict(list)

with LOG_FILE.open("r", encoding="utf-8") as logs:
    for line in logs:
        match = re.search(
            r'^(\S+) \S+ \S+ \[([^\]]+)\] .*?"(GET|POST|PUT|DELETE) (\S+) HTTP/[^"]+" (\d{3})',
            line
        )

        if not match:
            continue

        ip, timestamp, method, path, status = match.groups()
        status = int(status)

        if status == 404:
            failed_requests[ip].append(timestamp)

for ip, timestamps in failed_requests.items():
    if len(timestamps) >= THRESHOLD:
        print(f"[ALERT] {ip} generated {len(timestamps)} failed requests (404)")
        for timestamp in timestamps:
            print(f"    Time: {timestamp}")
