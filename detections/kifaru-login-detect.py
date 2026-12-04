import re
import subprocess
from collections import defaultdict
from datetime import datetime, timedelta

JOURNAL_COMMAND = [
    "journalctl", "-u", "ssh", "--no-pager", "-o", "short-iso"
]
THRESHOLD = 3

TIME_WINDOW_MINUTES = 5


def get_ssh_logs():
    result = subprocess.run(
        JOURNAL_COMMAND,
        capture_output=True,
        text=True,
        check=True
    )

    return result.stdout.splitlines()

def detect_failed_logins(logs):
    failed_attempts = defaultdict(list)
    current_time = datetime.now().astimezone()
    time_limit = current_time - timedelta(
        minutes=TIME_WINDOW_MINUTES
    )

    for line in logs:
        if "Failed password" not in line:
            continue

        parts = line.split(maxsplit=1)
        if len(parts) < 2:
            continue

        try:
            timestamp = datetime.fromisoformat(parts[0])
        except ValueError:
            continue

        match = re.search(
            r"from (\d{1,3}(?:\.\d{1,3}){3})", line
        )

        if match and time_limit <= timestamp <= current_time:
            ip_address = match.group(1)
            failed_attempts[ip_address].append(timestamp)

    return failed_attempts


def generate_alerts(failed_attempts):
    alert_found = False

    for ip_address, attempts in failed_attempts.items():
        count = len(attempts)

        if count >= THRESHOLD:
            print(
                f"[ALERT] {ip_address} generated {count} "
                f"failed SSH login attempts within "
                f"{TIME_WINDOW_MINUTES} minutes"
            )
            alert_found = True

    if not alert_found:
        print("[INFO] No suspicious SSH login activity detectecd.")


def main():
    logs = get_ssh_logs()
    failed_attempts = detect_failed_logins(logs)
    generate_alerts(failed_attempts)


if __name__ == "__main__":
    main()
