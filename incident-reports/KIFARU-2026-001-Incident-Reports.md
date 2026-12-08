# KIFARU TECHNOLOGIES

## Security Incident Report

**Incident ID:** KIFARU-2026-001
**Incident Title:** Repeated Requests to a Non-Existent Administrative Endpoint
**Environment:** Kifaru Technologies — Home SOC Lab
**Affected System:** Kifaru-Web-01
**Server IP:** 192.168.56.102
**Source IP:** 192.168.56.101
**Severity:** Low — Preliminary Assessment
**Status:** Detected and Under Investigation
**Date of Recorded Activity:** 31 October 2026

---

### 1. Executive Summary

The Kifaru SOC monitoring environment detected repeated HTTP requests originating from the internal host 192.168.56.101 and targeting the `/admin` endpoint on the organization's web server.

The web server returned HTTP 404 responses for all eight recorded requests, indicating that the requested resource was not found.

The activity was identified through a custom Python detection script that analyses Nginx access logs and generates alerts when repeated HTTP 404 responses exceed a configured threshold.

No successful access to the requested endpoint was established.

### 2. Detection Details

**Detection source:** Nginx access logs
**Detection tool:** Custom Python log analysis script
**Detection condition:** Three or more HTTP 404 responses from the same IP address.

The detection script identified:

* Source IP: 192.168.56.101
* Requested endpoint: `/admin`
* HTTP method: GET
* Total matching requests: 8
* HTTP response: 404 Not Found

### 3. Activity Timeline

The following timestamps were extracted from the Nginx access logs:

| Date            | Time (EAT) |
| --------------- | ---------- |
| 31 October 2026 | 17:19:36   |
| 31 October 2026 | 17:26:46   |
| 31 October 2026 | 19:45:22   |
| 31 October 2026 | 19:45:24   |
| 31 October 2026 | 19:45:25   |
| 31 October 2026 | 21:27:07   |
| 31 October 2026 | 21:27:08   |
| 31 October 2026 | 21:27:09   |

The records show repeated requests over several hours, including two clusters of requests occurring within approximately three seconds.

### 4. Technical Analysis

The source host repeatedly requested an administrative endpoint that was not available on the web server.

The server responded with HTTP 404, meaning the requested resource could not be found.

Potential explanations include:

* Manual endpoint discovery.
* Automated directory or path enumeration.
* Routine testing or scanning within the lab.

The available evidence does not establish the source user's intent or prove that a compromise occurred.

### 5. Evidence Collected

**Evidence file:** `KIFARU-2026-001.log`

**Evidence location:**
`Kifaru-SOC-Lab/evidence/`

**Original SHA-256 hash:**

`1C67B391E319137165A144C987B3CE7C6FDDD8809E8A80654C68B9A464C61252`

The evidence was transferred from Debian to Windows using a USB drive. SHA-256 verification confirmed that both copies matched.

### 6. Impact Assessment

Based on the available logs:

* Repeated access attempts were observed.
* All eight recorded requests returned HTTP 404.
* No successful access to the requested endpoint was established.
* No evidence of data exposure or system compromise was identified in this investigation.

### 7. Recommended Actions

1. Continue monitoring requests to administrative and sensitive endpoints.
2. Investigate the source host and establish whether the activity was authorized.
3. Configure rate limiting where appropriate.
4. Review Nginx access and error logs regularly.
5. Preserve relevant logs and record their SHA-256 hashes.
6. Consider additional detection rules for suspicious request patterns.

### 8. Conclusion

The Kifaru SOC monitoring system successfully identified repeated requests to a non-existent administrative endpoint.

The event demonstrates the ability to collect web server logs, analyse HTTP response patterns, identify repeated activity from a source IP, generate automated alerts, and preserve investigation evidence.

The event remains classified as low severity pending further investigation.

---

**Prepared by:** Kifaru SOC Analyst
**Project:** Kifaru Technologies — Home SOC Lab
**Incident Reference:** KIFARU-2026-001
