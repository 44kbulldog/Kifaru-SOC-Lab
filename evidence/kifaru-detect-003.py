# Line 1
import re

# Line 3
LOG_FILE = "/home/kishandi/kifaru-evidence/KIFARU-2026-003-portscan.log"

# Line 5
ports_by_ip = {}

# Line 7
with open(LOG_FILE, "r") as file:
    for line in file:

        # Line 10
        match = re.search(
            r"IP (\d+\.\d+\.\d+\.\d+)\.\d+ > "
            r"(\d+\.\d+\.\d+\.\d+)\.(\d+): Flags \[S\]",
            line
        )

        # Line 15
        if match:
            source_ip = match.group(1)
            destination_port = match.group(3)

            # Line 19
            if source_ip not in ports_by_ip:
                ports_by_ip[source_ip] = set()

            ports_by_ip[source_ip].add(destination_port)

# Line 22
for source_ip, ports in ports_by_ip.items():
    if len(ports) >= 10:
        print(
            f"[ALERT] Possible port scan from {source_ip}: "
            f"{len(ports)} different destination ports"
        )
    else:
        print(
            f"[INFO] {source_ip}: "
            f"{len(ports)} different destination ports"
        )
