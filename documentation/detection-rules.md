# Kifaru SOC Lab — Detection Rules

## Overview

Kifaru SOC Lab currently implements three custom security detection rules written in Python.

The rules monitor web-server activity, SSH authentication events and network traffic. Each rule has been tested using controlled activity generated within the authorized laboratory environment.

---

## KIFARU-001 — Repeated HTTP 404 Detection

### Purpose

Detect repeated unsuccessful HTTP requests that may indicate endpoint enumeration, reconnaissance or other suspicious web activity.

### Data Source

Nginx access logs on the Debian web server.

### Detection Logic

The detection script:

1. Reads the Nginx access log.
2. Identifies HTTP responses with status code `404`.
3. Groups matching requests by source IP address.
4. Counts repeated failures.
5. Generates an alert when the configured threshold is reached.

### Alert Threshold

```text
3 or more HTTP 404 responses from the same source IP
```

### Controlled Test

Kali Linux generated repeated requests to the nonexistent `/admin` endpoint on the Kifaru web server.

The server returned HTTP `404` responses, which were recorded in the Nginx access logs.

### Observed Result

The detection identified repeated requests originating from:

```text
Source: 192.168.56.101
Target: 192.168.56.102
Endpoint: /admin
Response: HTTP 404
```

The resulting event was documented as **KIFARU-2026-001**.

### SOC Relevance

Repeated requests for nonexistent resources can provide an early indicator of web reconnaissance or endpoint discovery.

A SOC analyst should correlate this activity with other web-server events before determining whether it represents malicious activity.

---

## KIFARU-002 — Failed SSH Authentication Detection

### Purpose

Detect repeated failed SSH authentication attempts from the same source IP.

### Data Source

SSH authentication events retrieved using `journalctl`.

### Detection Logic

The Python detection script:

1. Retrieves SSH service logs.
2. Searches for `Failed password` events.
3. Extracts the source IP address.
4. Groups failed attempts by IP.
5. Examines events within a five-minute window.
6. Generates an alert when the threshold is reached.

### Alert Threshold

```text
3 or more failed SSH login attempts
within 5 minutes
```

### Controlled Test

Multiple unsuccessful SSH authentication attempts were generated from the Kali system against the Debian system.

### Observed Result

The detection identified repeated failed authentication activity originating from:

```text
Source: 192.168.56.101
Target: 192.168.56.102
```

The event was documented as **KIFARU-2026-002**.

### SOC Relevance

Repeated failed SSH authentication can indicate password guessing, brute-force activity or an incorrectly configured client.

A SOC analyst should investigate the source, timing, account targeted and surrounding authentication events before determining the severity.

---

## KIFARU-003 — TCP Port Scan Detection

### Purpose

Detect patterns of TCP SYN traffic that may indicate network reconnaissance or port scanning.

### Data Source

Live network traffic captured from the Kali network interface using Python and Scapy.

### Detection Logic

The detection script:

1. Monitors TCP traffic on the configured interface.
2. Filters traffic targeting the Kifaru Debian server.
3. Identifies TCP SYN attempts.
4. Tracks unique destination ports.
5. Maintains a five-minute detection window.
6. Generates an alert when the configured number of unique ports is reached.

### Alert Threshold

```text
5 or more unique destination ports
within 5 minutes
```

### Controlled Test

A controlled Nmap TCP SYN scan was performed from Kali against the Kifaru Debian web server.

The scan targeted ports 1–20.

### Observed Result

The detection generated an alert identifying:

```text
Source IP: 192.168.56.101
Target IP: 192.168.56.102
Unique Ports: 5
Detection Window: 5 minutes
Rule: KIFARU-003
```

The event was documented as **KIFARU-2026-003**.

### SOC Relevance

Port scanning is commonly associated with network reconnaissance.

A SOC analyst can use this type of detection to identify systems that are probing services within the monitored environment and correlate the activity with firewall, endpoint and authentication logs.

---

## Detection Engineering Approach

The Kifaru detection rules use a simple threshold-based approach.

```text
Log / Network Data
        │
        ▼
Python Detection Logic
        │
        ▼
Threshold Evaluation
        │
        ▼
Security Alert
        │
        ▼
Evidence Collection
        │
        ▼
Incident Documentation
```

This approach demonstrates the basic workflow of security monitoring and detection engineering.

## Evidence and Incident Response

Each detection has associated evidence and an incident report.

The investigation workflow is:

1. Detect suspicious activity.
2. Identify the source and target.
3. Validate the event.
4. Collect relevant evidence.
5. Calculate an SHA-256 hash for evidence integrity.
6. Document the investigation.
7. Record the detection result and response considerations.

## Important Classification

The security events documented in this project were generated as **authorized, controlled simulations** inside the Kifaru laboratory.

The detections demonstrate that the monitoring rules can identify the tested behavior. They should not be interpreted as evidence of an actual external compromise.