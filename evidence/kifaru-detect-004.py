# Line 1
import re

# Line 3
LOG_FILE = "/var/log/nginx/kifaru_access.log"

# Line 5
SUSPICIOUS_PATHS = [
    "/etc/passwd",
    "/etc/shadow",
    "/proc/",
    "/var/log/"
]

# Line 12
with open(LOG_FILE, "r") as file:
    for line in file:

        # Line 15
        match = re.search(r'"GET ([^ ]+) HTTP/', line)

        # Line 17
        if match:
            requested_path = match.group(1)

            # Line 20
            for suspicious_path in SUSPICIOUS_PATHS:
                if suspicious_path in requested_path:
                    source_ip = line.split()[0]

                    print(
                        f"[ALERT] Suspicious web request from "
                        f"{source_ip}: {requested_path}"
                    )
