
# KIFARU SOC LAB
### Security Operations Centre (SOC) Home Lab

**A practical cybersecurity lab demonstrating security monitoring, detection engineering, network analysis, incident investigation and evidence management.**

---

## 1. Project Overview

Kifaru SOC Lab is a simulated small-business IT environment designed to demonstrate practical Security Operations Centre (SOC) skills.

The project uses multiple virtual machines to simulate an organizational network, generate controlled security events, monitor activity, identify suspicious behaviour and document investigation findings.

The lab demonstrates how a SOC analyst can:

- Monitor network and system activity.
- Identify suspicious security events.
- Investigate potential threats.
- Develop and test detection rules.
- Collect and preserve digital evidence.
- Document incidents and investigation findings.
- Present security events through a monitoring dashboard.

## SOC Dashboard

![Kifaru SOC Dashboard](screenshots/dashboard-overview.png)

## 2. Lab Environment

The environment consists of:

| Component | Description |
|---|---|
| Host machine | Windows |
| Virtualization | Oracle VirtualBox |
| Security workstation | Kali Linux |
| Web server | Debian Linux |
| Web server software | Nginx |
| Programming language | Python 3 |
| Network monitoring | Scapy |
| Network analysis | Nmap |
| Log analysis | Python and journalctl |
| Dashboard | Python Flask |
| Database | SQLite |
| Windows monitoring | PowerShell |

### Network Configuration

| Device | IP Address | Role |
|---|---|---|
| Windows host | 192.168.56.1 | Host machine and SOC dashboard |
| Kali Linux | 192.168.56.101 | Security testing and network monitoring |
| Debian Linux | 192.168.56.102 | Web server and authentication monitoring |

The virtual machines communicate through an isolated VirtualBox host-only network.

### Network Architecture

The lab uses the `192.168.56.0/24` network.

Kali Linux generates controlled security events against the Debian server. Detection scripts monitor relevant web-server, authentication and network activity.

The Windows host provides the SOC dashboard and additional endpoint network monitoring.

## 3. Detection Engineering

Seven detection rules have been developed and tested.

### KIFARU-001: HTTP 404 Detection

**Objective:** Identify repeated unsuccessful HTTP requests.

- Monitors Nginx access logs.
- Groups HTTP 404 responses by source IP.
- Generates an alert when an IP produces three or more failed requests.
- Demonstrated using requests to nonexistent web-server endpoints.

**Status:** Tested. Current implementation counts historical matching events rather than applying a rolling time window.

### KIFARU-002: SSH Authentication Monitoring

**Objective:** Identify repeated failed SSH authentication attempts.

- Reads SSH authentication events using `journalctl`.
- Extracts source IP addresses.
- Groups failed authentication attempts by source.
- Generates an alert after three or more failures within five minutes.
- Verified using controlled failed SSH login attempts.

**Status:** Verified.

### KIFARU-003: Network Port Scan Detection

**Objective:** Identify potential TCP port-scanning activity.

- Uses Python and Scapy.
- Monitors TCP SYN traffic.
- Tracks unique destination ports within a five-minute window.
- Generates an alert when five or more unique ports are targeted.
- Tested using a controlled Nmap scan against the lab web server.

**Status:** Verified.

### KIFARU-004: Suspicious Web Request Detection

**Objective:** Identify requests targeting sensitive system paths.

- Monitors Nginx access logs.
- Identifies suspicious requests involving paths such as `/etc/passwd` and `/etc/shadow`.
- Tracks log positions to process new events.
- Sends detected alerts to the SOC dashboard.

**Status:** Verified and integrated with the dashboard.

### KIFARU-005: Login Brute-Force Detection

**Objective:** Identify repeated login attempts against the web application.

- Continuously monitors Nginx access logs.
- Tracks login attempts by source IP.
- Uses a threshold of five attempts within five minutes.
- Generates alerts when the threshold is reached.
- Runs as a systemd service on Debian.
- Sends alerts to the Windows SOC dashboard.

**Status:** Automated and verified.

### KIFARU-006: External Network Connection Monitoring

**Objective:** Monitor outbound network connections from the Windows host.

- Uses PowerShell networking commands.
- Identifies established external connections.
- Displays source and destination IP addresses and ports.
- Provides visibility into outbound network activity.

**Status:** Functional. Legitimate application traffic can generate alerts.

### KIFARU-007: Process-to-External-Connection Monitoring

**Objective:** Associate Windows processes with their external network connections.

- Uses PowerShell.
- Retrieves established TCP connections.
- Identifies the associated process and process ID.
- Displays remote IP addresses and ports.
- Provides visibility into process-related network activity.

**Status:** Functional. Legitimate application connections can generate alerts.

### Detection Deployment

The detection scripts operate across the lab systems:

- **KIFARU-001:** Debian — Nginx access-log monitoring.
- **KIFARU-002:** Debian — SSH authentication monitoring.
- **KIFARU-003:** Network monitoring using Python and Scapy.
- **KIFARU-004:** Debian — suspicious web-request monitoring.
- **KIFARU-005:** Debian — automated login brute-force monitoring.
- **KIFARU-006:** Windows — external network connection monitoring.
- **KIFARU-007:** Windows — process-to-network connection monitoring.

Windows maintains project copies for documentation, version control and portfolio presentation.

## 4. SOC Monitoring Dashboard

Kifaru includes a Flask-based SOC monitoring dashboard hosted on the Windows machine.

The dashboard provides a central view of security alerts submitted by the detection scripts.

### Dashboard Features

- Receives security alerts through an API.
- Stores alert records in an SQLite database.
- Displays detected security events.
- Tracks alerts by detection rule.
- Displays alert information such as source IP and target IP.
- Automatically refreshes the dashboard.

The dashboard is accessible within the lab environment at:

`http://192.168.56.1:5000`

The dashboard is intended for the isolated lab network.

## 5. Incident Investigation

Incident reports document the investigation of detected security events.

The reports include:

- Detection rule and alert details.
- Source and destination IP addresses.
- Observed activity.
- Investigation findings.
- Evidence collected.
- Recommended response actions.

The security tests were conducted within the authorized lab environment.

These controlled simulations demonstrate detection capabilities; they do not represent confirmed attacks against an external organization.

## 6. Evidence Management

Kifaru maintains separate evidence files for detected events.

Evidence integrity is checked using SHA-256 cryptographic hashes.

The project includes evidence from:

- Repeated HTTP 404 requests.
- Failed SSH authentication attempts.
- TCP port scanning.
- Suspicious web requests.
- Login brute-force simulations.

The original detection scripts were transferred from their Linux virtual machines to the Windows project directory and verified using SHA-256 hashes.

Matching original and transferred script hashes confirmed that the scripts remained unchanged during transfer.

## 7. Project Structure

```text
Kifaru-SOC-Lab/
│
├── dashboard/
│   ├── app.py
│   ├── .env.example
│   └── templates/
│       └── index.html
│
├── detections/
│   ├── Rule-006/
│   │   └── kifaru-detect-006.ps1
│   ├── Rule-007/
│   │   └── kifaru-detect-007.ps1
│   ├── kifaru-login-detect.py
│   ├── kifaru-network-detect.py
│   └── kifaru_detect.py
│
├── documentation/
│   ├── detection-rules.md
│   ├── evidence-and-incident-response.md
│   └── network-architecture.md
│
├── evidence/
│   ├── integrity manifests
│   └── detection evidence scripts
│
├── incident-reports/
│   └── incident investigation reports
│
├── screenshots/
│   └── dashboard-overview.png
│
├── .gitattributes
├── .gitignore
└── README.md
```

## 8. Skills Demonstrated

- Security monitoring and event analysis.
- Python scripting and detection engineering.
- Linux system administration.
- Windows PowerShell monitoring.
- Network configuration and troubleshooting.
- Nginx web-server monitoring.
- SSH authentication log analysis.
- TCP network traffic analysis.
- Nmap-based security testing.
- Scapy-based packet monitoring.
- Incident investigation and reporting.
- Evidence preservation and SHA-256 integrity verification.
- Flask dashboard development.
- SQLite database integration.
- Virtual machine administration.
- Security event classification and documentation.

## 9. Future Development

Potential future improvements include:

- Improved detection accuracy and alert classification.
- More advanced network monitoring.
- Firewall event analysis.
- Additional web application security tests.
- Centralized log collection.
- Improved incident response procedures.
- Expanded dashboard reporting and visualization.

These are potential improvements and are not presented as completed components.

## 10. Disclaimer

Kifaru SOC Lab is an educational cybersecurity project.

All security testing is performed against systems owned or explicitly authorized for testing.

The project is designed for defensive security education, detection engineering, security monitoring and SOC skills development.

---

**Project:** Kifaru SOC Lab
**Focus:** Security Operations, Detection Engineering and Incident Response
**Environment:** Windows, Kali Linux, Debian Linux and VirtualBox
