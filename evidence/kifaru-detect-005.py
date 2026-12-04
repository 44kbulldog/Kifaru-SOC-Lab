# Line 1
import re

# Line 3
LOG_FILE = "/var/log/nginx/kifaru_access.log"

# Line 5
LOGIN_THRESHOLD = 5

# Line 7
attempts_by_ip = {}

# Line 9
with open(LOG_FILE, "r") as file:
    for line in file:

        # Line 12
        match = re.search(
            r"^(\d+\.\d+\.\d+\.\d+).*\"POST /login HTTP/",
            line
        )

        # Line 15
        if match:
            source_ip = match.group(1)

            # Line 18
            if source_ip not in attempts_by_ip:
                attempts_by_ip[source_ip] = 0

            attempts_by_ip[source_ip] += 1

# Line 21
for source_ip, attempts in attempts_by_ip.items():
    if attempts >= LOGIN_THRESHOLD:
        print(
            f"[ALERT] Possible login brute-force from {source_ip}: "
            f"{attempts} POST /login attempts"
        )
    else:
        print(
            f"[INFO] {source_ip}: "
            f"{attempts} POST /login attempts"
        )
