# Kifaru SOC Lab — Evidence & Incident Response

## 1. Purpose

This document describes how security events detected in the Kifaru SOC Lab are validated, collected, preserved, documented, and linked to incident reports.

The workflow is designed to demonstrate practical SOC analyst activities including alert validation, evidence handling, integrity verification, incident documentation, and controlled incident closure.

## 2. SOC Investigation Workflow

The Kifaru workflow follows these stages:

**Detect → Validate → Collect Evidence → Verify Integrity → Document → Classify → Close**

### Detect

A detection rule identifies activity that meets a defined threshold.

- KIFARU-001 — Repeated HTTP 404 requests
- KIFARU-002 — Repeated failed SSH authentication
- KIFARU-003 — TCP port scanning

### Validate

The analyst reviews the alert and determines whether the observed activity is:

- Expected activity
- An authorized security test
- Suspicious activity requiring investigation

### Collect Evidence

Relevant logs and detection output are preserved as evidence files in the `evidence` directory.

### Verify Integrity

SHA-256 hashes are used to verify that transferred evidence or scripts have not changed during handling.

### Document

The event is recorded in an incident report containing the detection, investigation, evidence, and conclusion.

### Classify

The event is classified according to the investigation findings.

For the current Kifaru tests, the detected activity was authorized and intentionally generated as part of controlled security testing.

### Close

The incident is closed after the detection has been validated, evidence preserved, and the investigation documented.

---

## 3. Evidence Inventory

### KIFARU-001

**Detection:** Repeated HTTP 404 requests

**Evidence file:**

`evidence/KIFARU-2026-001.log`

**Incident report:**

`incident-reports/KIFARU-2026-001-Incident-Reports.md`

**Source:** Debian Nginx web-server logs

**Test source IP:** `192.168.56.101`

**Target IP:** `192.168.56.102`

**Result:** Detection successfully triggered after repeated HTTP 404 requests.

---

### KIFARU-002

**Detection:** Failed SSH authentication

**Evidence file:**

`evidence/KIFARU-2026-002.log`

**Additional test evidence:**

`evidence/KIFARU-2026-002-windowed-test.log`

**Incident report:**

`incident-reports/KIFARU-2026-002-Incident-Report.md`

**Source:** Debian SSH authentication logs

**Test source IP:** `192.168.56.101`

**Target IP:** `192.168.56.102`

**Result:** Detection successfully identified repeated failed SSH authentication attempts within the configured time window.

---

### KIFARU-003

**Detection:** TCP port scanning

**Evidence file:**

`evidence/KIFARU-2026-003.log`

**Incident report:**

`incident-reports/KIFARU-2026-003-Incident-Report.md`

**Source:** Kali network traffic

**Test source IP:** `192.168.56.101`

**Target IP:** `192.168.56.102`

**Result:** Detection successfully identified multiple unique TCP destination ports within the configured detection window.

---

## 4. Evidence Integrity

SHA-256 hashing was used to verify the integrity of transferred detection scripts. Original and transferred script hashes were compared to confirm that the files remained unchanged during transfer.

Evidence files are preserved in the project evidence directory. Integrity verification should be documented individually whenever matching original and transferred hashes have been recorded.

The verification process consisted of:

1. Identifying the original file on the Linux lab system.
2. Calculating its SHA-256 hash.
3. Transferring the file to the Windows project directory.
4. Calculating the SHA-256 hash of the transferred copy.
5. Comparing the original and transferred hashes.
6. Confirming that the hashes matched.

Matching hashes provide confidence that the transferred file was not altered during the transfer process.

## 5. Evidence Handling

Evidence was transferred between the lab systems over the isolated VirtualBox host-only network.

The relevant lab network is:

`192.168.56.0/24`

The systems involved were:

- Windows host — `192.168.56.1`
- Kali Linux — `192.168.56.101`
- Debian web server — `192.168.56.102`

The Kifaru evidence directory is:

`evidence/`

Evidence files are retained alongside their corresponding incident reports to maintain a clear relationship between the detected event and the investigation record.

## 6. Incident Response Record

Each Kifaru incident follows a consistent structure:

### Identification

Record:

- Detection rule
- Date and time
- Source IP
- Target IP
- Triggering activity
- Alert details

### Investigation

Determine:

- What generated the alert
- Which system generated the activity
- Which service or protocol was involved
- Whether the activity was expected or unauthorized
- Whether additional evidence supports the alert

### Evidence Preservation

Save relevant logs and detection output to the `evidence` directory.

Where appropriate, calculate and record SHA-256 hashes to support integrity verification.

### Classification

The analyst determines the nature of the event.

Current Kifaru detections were generated through authorized lab simulations and therefore are classified as controlled security tests rather than real-world compromises.

### Resolution

Document:

- Detection result
- Investigation result
- Evidence collected
- Final classification
- Recommended next action

## 7. Kifaru Incident Summary

| Incident | Detection | Result | Classification |
|---|---|---|---|
| KIFARU-001 | Repeated HTTP 404 | Detection triggered | Authorized simulation |
| KIFARU-002 | Failed SSH authentication | Detection triggered | Authorized simulation |
| KIFARU-003 | TCP port scan | Detection triggered | Authorized simulation |

## 8. Analyst Workflow Demonstrated

The Kifaru SOC Lab demonstrates the following practical workflow:

- Monitor security-relevant logs
- Define detection thresholds
- Generate controlled security events
- Validate alerts
- Identify source and target systems
- Collect supporting evidence
- Verify evidence integrity
- Create incident reports
- Classify security events
- Document investigation results
- Close controlled incidents

## 9. Evidence Storage Structure

```text
Kifaru-SOC-Lab/
├── evidence/
│   ├── KIFARU-2026-001.log
│   ├── KIFARU-2026-002.log
│   ├── KIFARU-2026-002-windowed-test.log
│   └── KIFARU-2026-003.log
│
├── incident-reports/
│   ├── KIFARU-2026-001-Incident-Reports.md
│   ├── KIFARU-2026-002-Incident-Report.md
│   └── KIFARU-2026-003-Incident-Report.md
│
└── documentation/
    ├── network-architecture.md
    ├── detection-rules.md
    └── evidence-and-incident-response.md
```

## 10. Conclusion

Kifaru demonstrates an end-to-end SOC investigation workflow rather than isolated detection scripts.

The lab connects detection engineering with evidence collection, integrity verification, incident reporting, and event classification.

All security activity documented in this project was intentionally generated within the authorized lab environment.