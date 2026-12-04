# KIFARU SOC LAB — NETWORK ARCHITECTURE

## 1. Overview

Kifaru SOC Lab uses an isolated VirtualBox host-only network to simulate a small organizational IT environment.

The network contains:
- A Windows host machine.
- A Kali Linux security workstation.
- A Debian Linux web server.

The environment supports controlled security testing, network monitoring, detection engineering and incident investigation.

The VirtualBox host-only network allows communication between the lab systems without directly bridging their lab traffic onto the normal Wi-Fi network.

## 2. Network Topology

```text
                 WINDOWS HOST
                  192.168.56.1
                       |
                       |
             VirtualBox Host-Only
                192.168.56.0/24
                       |
              +--------+--------+
              |                 |
              |                 |
          KALI LINUX        DEBIAN LINUX
        192.168.56.101    192.168.56.102
              |                 |
       Security Testing     Web Server
       Network Monitoring   Nginx
       Nmap / Scapy         Log Monitoring
                            Detection Scripts
```

### Network Devices

| Device | IP Address | Function |
|---|---|---|
| Windows Host | 192.168.56.1 | Host machine and SOC dashboard |
| Kali Linux | 192.168.56.101 | Security testing and network monitoring |
| Debian Linux | 192.168.56.102 | Web server and detection environment |

### Network Configuration

- Network type: VirtualBox Host-Only Adapter.
- Network address: `192.168.56.0/24`.
- Windows host adapter: `192.168.56.1`.
- Kali Linux: `192.168.56.101`.
- Debian Linux: `192.168.56.102`.

The Windows machine also uses a separate Wi-Fi interface for normal internet connectivity.

## 3. Windows Host

The Windows machine serves as the main host environment for the laboratory.

Its responsibilities include:

- Running Oracle VirtualBox.
- Hosting the Kali and Debian virtual machines.
- Maintaining the Kifaru SOC Lab project files.
- Running the Flask-based SOC monitoring dashboard.
- Monitoring Windows network connections using PowerShell.

The Windows host-only adapter uses:

`192.168.56.1`

### SOC Dashboard

The Flask dashboard runs on the Windows host and receives security alerts from the detection environment.

Dashboard components include:

- Flask application.
- SQLite database.
- HTML dashboard interface.
- Alert submission API.

Dashboard address:

`http://192.168.56.1:5000`

The dashboard provides centralized visibility of submitted security alerts.

## 4. Kali Linux Security Workstation

Kali Linux acts as the security testing and network monitoring workstation.

IP address:

`192.168.56.101`

Its responsibilities include:

- Generating controlled security events.
- Performing network discovery.
- Conducting authorized Nmap scans.
- Supporting TCP traffic monitoring.
- Testing detection capabilities.

Tools include:

- Nmap.
- Python.
- Scapy.
- Linux networking utilities.

Security testing is restricted to the authorized laboratory environment.

## 5. Debian Web Server

Debian Linux acts as the simulated organizational web server.

IP address:

`192.168.56.102`

Hostname:

`kifaru-web-01`

### Web Server Configuration

The server uses Nginx to host the Kifaru Technologies demonstration website.

Important configuration details:

| Component | Configuration |
|---|---|
| Web server | Nginx |
| Website root | `/var/www/kifaru` |
| Nginx configuration | `/etc/nginx/sites-enabled/kifaru` |
| Access log | `/var/log/nginx/kifaru_access.log` |
| Error log | `/var/log/nginx/kifaru_error.log` |

The Nginx access logs provide the primary source of web activity for several detection rules.

### Debian Monitoring Responsibilities

The Debian server supports:

- HTTP request monitoring.
- Failed login detection.
- SSH authentication monitoring.
- Suspicious web-request detection.
- Evidence collection.
- Automated detection services.

## 6. Security Monitoring and Detection

The laboratory implements seven detection rules.

| Rule | Detection Function | Environment |
|---|---|---|
| KIFARU-001 | Repeated HTTP 404 detection | Debian |
| KIFARU-002 | Failed SSH authentication detection | Debian |
| KIFARU-003 | TCP port-scan detection | Network monitoring |
| KIFARU-004 | Suspicious web-request detection | Debian |
| KIFARU-005 | Login brute-force detection | Debian |
| KIFARU-006 | External connection monitoring | Windows |
| KIFARU-007 | Process-to-external-connection monitoring | Windows |

### Alert Communication

The Debian detection scripts communicate with the Windows Flask dashboard through its API.

Dashboard endpoint:

`http://192.168.56.1:5000/api/alerts`

Alerts are submitted using HTTP POST requests with API authentication.

The dashboard stores received alerts in an SQLite database.

## 7. Security Event Generation

Controlled security events are generated to validate the detection rules.

Examples include:

- Repeated HTTP requests to nonexistent web paths.
- Failed SSH authentication attempts.
- TCP port scanning.
- Requests to sensitive web-server paths.
- Repeated login attempts against the web application.
- Windows external network connection monitoring.

These events are used to validate detection rules and investigation procedures.

The tests are authorized because they target systems belonging to the laboratory environment.

## 8. Network Security Boundary

The VirtualBox host-only network provides a controlled network segment for the laboratory environment.

The design allows communication between the Windows host and the virtual machines through the host-only adapter.

The lab network uses a separate interface from the Windows machine's normal Wi-Fi connection.

This separation helps prevent ordinary lab traffic from being directly bridged onto the home network.

The host-only network should not be confused with a complete security boundary against every possible host-level configuration or routing change.

## 9. Current Architecture Status

The current architecture successfully supports:

- Windows-to-VM host-only network communication.
- Linux-to-Linux network communication.
- Nginx web service hosting and monitoring.
- SSH authentication monitoring.
- Network traffic monitoring.
- Controlled security-event generation.
- Detection and evidence collection.
- Automated login brute-force monitoring.
- Windows process and network connection monitoring.
- Centralized alert presentation through the Flask dashboard.

## 10. Future Improvements

Potential future improvements include:

- Firewall event collection and analysis.
- Centralized log management.
- Improved detection accuracy.
- Additional incident response procedures.
- Expanded dashboard reporting.
- More advanced network monitoring.

## 11. Conclusion

Kifaru SOC Lab provides a simulated organizational network for practical cybersecurity training.

Its architecture combines Windows, Kali Linux and Debian Linux to demonstrate network monitoring, security event detection, incident investigation and evidence management.

The environment provides a practical foundation for developing and demonstrating junior SOC analyst skills.

---

**Project:** Kifaru SOC Lab
**Network:** VirtualBox Host-Only
**Network Range:** 192.168.56.0/24
**Focus:** Network Monitoring, Detection Engineering and Incident Response
