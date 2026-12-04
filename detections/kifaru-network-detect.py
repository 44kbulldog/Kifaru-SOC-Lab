from scapy.all import sniff, IP, TCP
from collections import defaultdict
from datetime import datetime
import time

# KIFARU SOC LAB - DETECTION RULE 003
# Detect suspicious TCP port scanning activity.

INTERFACE = "eth0"
TARGET_IP = "192.168.56.102"

PORT_THRESHOLD = 5
TIME_WINDOW = 300  # Five minutes in seconds

connection_attempts = defaultdict(list)
alert_status = defaultdict(bool)


def detect_port_scan(packet):

    if IP not in packet or TCP not in packet:
        return

    # Only inspect initial TCP connection attempts (SYN).
    tcp_flags = int(packet[TCP].flags)

    if not (tcp_flags & 0x02) or (tcp_flags & 0x10):
        return

    source_ip = packet[IP].src
    destination_ip = packet[IP].dst
    destination_port = packet[TCP].dport

    # Focus monitoring on the Debian web server.
    if destination_ip != TARGET_IP:
        return

    current_time = time.monotonic()

    connection_key = (source_ip, destination_ip)

    connection_attempts[connection_key].append(
        (destination_port, current_time)
    )

    # Remove connection attempts older than five minutes.
    recent_attempts = [
        (port, timestamp)
        for port, timestamp in connection_attempts[connection_key]
        if current_time - timestamp <= TIME_WINDOW
    ]

    connection_attempts[connection_key] = recent_attempts

    # Count unique destination ports.
    unique_ports = {
        port for port, timestamp in recent_attempts
    }

    # Generate an alert when the threshold is reached.
    if len(unique_ports) >= PORT_THRESHOLD:

        if not alert_status[connection_key]:

            timestamp = datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )

            print(
                f"\n[ALERT] {timestamp}\n"
                f"Possible TCP Port Scan Detected!\n"
                f"Source IP: {source_ip}\n"
                f"Target IP: {destination_ip}\n"
                f"Unique Ports: {len(unique_ports)}\n"
                f"Detection Window: 5 minutes\n"
                f"Rule: KIFARU-003\n"
            )

            alert_status[connection_key] = True

    else:
        alert_status[connection_key] = False


print("=" * 55)
print("       KIFARU SOC LAB - NETWORK MONITOR")
print("       Detection Rule 003")
print("=" * 55)
print(f"Monitoring Interface : {INTERFACE}")
print(f"Target Server        : {TARGET_IP}")
print(f"Port Threshold       : {PORT_THRESHOLD}")
print(f"Detection Window     : 5 Minutes")
print("=" * 55)
print("[STATUS] Network monitoring active...\n")


try:

    sniff(
        iface=INTERFACE,
        filter=f"tcp and dst host {TARGET_IP}",
        prn=detect_port_scan,
        store=False
    )

except KeyboardInterrupt:

    print("\n[KIFARU] Network monitoring stopped.")

except PermissionError:

    print("\n[ERROR] Root privileges required.")

except Exception as error:

    print(f"\n[ERROR] Monitoring failed: {error}")
