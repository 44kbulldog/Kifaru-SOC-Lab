# KIFARU-SOC-LAB
## Incident Report: KIFARU-2026-002

### 1. Incident Overview

| Field | Details |
|---|---|
| Incident ID | KIFARU-2026-002 |
| Incident Title | Repeated Failed SSH Authentication Attempts |
| Category | Authentication Monitoring |
| Severity | Low |
| Status | Investigated – Controlled Lab Simulation |
| Target System | Kifaru-Web-01 (Debian) |
| Target IP | 192.168.56.102 |
| Source IP | 192.168.56.101 |

### 2. Executive Summary

During a controlled security test, multiple unsuccessful SSH authentication attempts were generated from the Kali Linux testing machine against the Kifaru-Web-01 Debian server.

The attempts were recorded by the SSH service and detected using a custom Python monitoring script.

The detection rule identifies repeated failed SSH password attempts from the same IP address and generates an alert when the configured threshold of three attempts is reached.

### 3. Detection Details

**Detection Rule:** Repeated Failed SSH Authentication
**Detection threshold:** 3 failed attempts.
**Detection time window:** 5 minutes

**Log Source:** SSH system journal (`journalctl`)

**Detection Script:** `kifaru-login-detect.py`

**Configured Threshold:** 3 failed attempts

**Alert Format:**

`[ALERT] <IP address> generated <count> failed SSH login attempts`

The observed source IP was `192.168.56.101`.

### 4. Evidence Collected

The following evidence was preserved:

- `KIFARU-2026-002.log`
- SSH service journal records showing failed password attempts.
- Python detection script output showing the generated alert.

The evidence file was transferred from the Debian virtual machine to the Windows project directory.

SHA-256 verification confirmed that the transferred file matched the original.

### 5. Investigation Findings

- Multiple failed SSH password attempts were recorded.
- The attempts originated from the Kali testing machine.
- The target was the Debian web server.
- The custom Python detection script successfully identified the repeated failures.
- No successful login or system compromise was established by this test.
- The detector successfully indentified three failed SSH login attempts from 192.168.56.101 within five minutes.

### 6. Response and Mitigation

The following actions were performed:

1. Reviewed SSH authentication logs.
2. Identified the source IP address.
3. Developed and executed a Python detection script.
4. Generated an alert when the threshold was reached.
5. Preserved the detection output as evidence.
6. Verified evidence integrity using SHA-256.

### 7. Recommendations

- Monitor SSH authentication logs regularly.
- Investigate repeated failed login attempts.
- Use strong passwords and SSH key authentication.
- Restrict SSH access to trusted systems where practical.
- Consider rate-limiting tools such as Fail2ban.
- Improve detection by introducing time-based thresholds.

### 8. Conclusion

The controlled simulation demonstrated that the Kifaru SOC Lab can collect SSH authentication logs, identify repeated failed login attempts, generate automated alerts, and preserve investigation evidence.

This demonstrates a basic security monitoring and detection workflow relevant to Security Operations Centre activities.

---

**Project:** Kifaru Technologies – Home SOC Lab
**Incident Reference:** KIFARU-2026-002
**Environment:** Isolated VirtualBox Lab
