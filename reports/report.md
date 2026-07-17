# SOC Incident Report — sample_logs/auth.log
*Generated: 2026-07-18 00:32:57*

---

## 1. Executive Summary

This log analysis processed 144 lines and identified 144 security-relevant events. 56 were rated Critical and 8 were rated High. The most active source IP was 45.155.205.77. Immediate review of Critical and High severity events is recommended.

## 2. Threat Overview

- **Total log lines analyzed:** 144
- **Total security events detected:** 144
- **Critical severity events:** 56
- **High severity events:** 8
- **Medium severity events:** 3
- **Low severity events:** 35

**Top Attacking IPs:**

| IP Address | Event Count |
|---|---|
| 45.155.205.77 | 21 |
| 197.210.55.12 | 15 |
| 103.87.169.22 | 15 |
| 185.220.101.14 | 14 |
| 102.89.44.10 | 11 |

**Most Targeted Usernames:**

| Username | Event Count |
|---|---|
| deploy | 25 |
| ubuntu | 23 |
| david | 20 |
| backup | 20 |
| admin | 12 |

## 3. Detected Events

| Timestamp | IP Address | Username | Attack Type | Severity | MITRE Technique |
|---|---|---|---|---|---|
| Jan 15 02:29:28 | 198.51.100.23 | pi | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:29:29 | 198.51.100.23 | pi | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:32:57 | 198.51.100.23 | postgres | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:32:58 | 198.51.100.23 | postgres | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:35:08 | 198.51.100.23 | support | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:35:09 | 198.51.100.23 | support | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:37:16 | 198.51.100.23 | test | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:37:17 | 198.51.100.23 | test | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:39:24 | 198.51.100.23 | git | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:39:25 | 198.51.100.23 | git | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:39:32 | 185.220.101.14 | ubuntu | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:39:43 | 185.220.101.14 | root | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:39:47 | 185.220.101.14 | root | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:39:59 | 185.220.101.14 | oracle | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:40:00 | 185.220.101.14 | oracle | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:40:06 | 185.220.101.14 | ubuntu | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:40:12 | 185.220.101.14 | root | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:40:18 | 185.220.101.14 | ubuntu | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:40:25 | 185.220.101.14 | root | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:40:30 | 185.220.101.14 | test | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:40:31 | 185.220.101.14 | test | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:40:37 | 185.220.101.14 | ubuntu | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:40:51 | 45.155.205.77 | ubuntu | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:40:57 | 45.155.205.77 | admin | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:40:58 | 45.155.205.77 | admin | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:41:07 | 45.155.205.77 | admin | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:41:08 | 45.155.205.77 | admin | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:41:14 | 45.155.205.77 | ubuntu | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:41:20 | 45.155.205.77 | ubuntu | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:41:29 | 45.155.205.77 | root | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:41:35 | 45.155.205.77 | ubuntu | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:41:41 | 45.155.205.77 | oracle | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:41:42 | 45.155.205.77 | oracle | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:41:52 | 45.155.205.77 | test | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:41:53 | 45.155.205.77 | test | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:41:58 | 45.155.205.77 | admin | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:41:59 | 45.155.205.77 | admin | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:42:10 | 45.155.205.77 | admin | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:42:11 | 45.155.205.77 | admin | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:42:20 | 45.155.205.77 | ubuntu | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:42:28 | 45.155.205.77 | oracle | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:42:29 | 45.155.205.77 | oracle | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:42:41 | 103.87.169.22 | admin | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:42:42 | 103.87.169.22 | admin | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:42:46 | 103.87.169.22 | root | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:42:55 | 103.87.169.22 | admin | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:42:56 | 103.87.169.22 | admin | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:43:05 | 103.87.169.22 | oracle | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:43:06 | 103.87.169.22 | oracle | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:43:16 | 103.87.169.22 | test | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:43:17 | 103.87.169.22 | test | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:43:28 | 103.87.169.22 | oracle | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:43:29 | 103.87.169.22 | oracle | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:43:40 | 103.87.169.22 | root | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:43:44 | 103.87.169.22 | ubuntu | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:43:49 | 103.87.169.22 | ubuntu | SSH Brute Force | 🔴 Critical | T1110.001 - Brute Force: Password Guessing |
| Jan 15 02:23:46 | N/A | N/A | Privilege Escalation (sudo) | 🟠 High | T1548.003 - Abuse Elevation Control Mechanism: Sudo |
| Jan 15 02:26:25 | N/A | N/A | Privilege Escalation (sudo) | 🟠 High | T1548.003 - Abuse Elevation Control Mechanism: Sudo |
| Jan 15 02:27:27 | N/A | N/A | Privilege Escalation (sudo) | 🟠 High | T1548.003 - Abuse Elevation Control Mechanism: Sudo |
| Jan 15 02:45:52 | 185.220.101.14 | root | Root Login | 🟠 High | T1078.003 - Valid Accounts: Local Accounts |
| Jan 15 02:45:53 | N/A | root | Root Login | 🟠 High | T1078.003 - Valid Accounts: Local Accounts |
| Jan 15 02:47:10 | N/A | N/A | Privilege Escalation (sudo) | 🟠 High | T1548.003 - Abuse Elevation Control Mechanism: Sudo |
| Jan 15 07:07:14 | 197.210.55.12 | root | Root Login | 🟠 High | T1078.003 - Valid Accounts: Local Accounts |
| Jan 15 07:07:15 | N/A | root | Root Login | 🟠 High | T1078.003 - Valid Accounts: Local Accounts |
| Jan 15 07:07:32 | 203.0.113.77 | david | Failed Login | 🟡 Medium | T1110 - Brute Force |
| Jan 15 07:07:44 | 203.0.113.77 | david | Failed Login | 🟡 Medium | T1110 - Brute Force |
| Jan 15 07:08:02 | 203.0.113.77 | david | Failed Login | 🟡 Medium | T1110 - Brute Force |
| Jan 15 02:13:17 | N/A | david | Unknown / Unclassified | 🟢 Low | T1078 - Valid Accounts |
| Jan 15 02:14:53 | N/A | deploy | Unknown / Unclassified | 🟢 Low | T1078 - Valid Accounts |
| Jan 15 02:18:57 | N/A | backup | Unknown / Unclassified | 🟢 Low | T1078 - Valid Accounts |
| Jan 15 02:21:13 | N/A | ubuntu | Unknown / Unclassified | 🟢 Low | T1078 - Valid Accounts |
| Jan 15 02:40:39 | 185.220.101.14 | N/A | Unknown / Unclassified | 🟢 Low | T1078 - Valid Accounts |
| Jan 15 02:42:31 | 45.155.205.77 | N/A | Unknown / Unclassified | 🟢 Low | T1078 - Valid Accounts |
| Jan 15 02:43:51 | 103.87.169.22 | N/A | Unknown / Unclassified | 🟢 Low | T1078 - Valid Accounts |
| Jan 15 03:00:44 | N/A | deploy | Unknown / Unclassified | 🟢 Low | T1078 - Valid Accounts |
| Jan 15 03:15:56 | N/A | deploy | Unknown / Unclassified | 🟢 Low | T1078 - Valid Accounts |
| Jan 15 03:19:05 | N/A | david | Unknown / Unclassified | 🟢 Low | T1078 - Valid Accounts |
| Jan 15 03:22:22 | N/A | backup | Unknown / Unclassified | 🟢 Low | T1078 - Valid Accounts |
| Jan 15 03:26:58 | N/A | david | Unknown / Unclassified | 🟢 Low | T1078 - Valid Accounts |
| Jan 15 03:38:10 | N/A | deploy | Unknown / Unclassified | 🟢 Low | T1078 - Valid Accounts |
| Jan 15 03:49:24 | N/A | backup | Unknown / Unclassified | 🟢 Low | T1078 - Valid Accounts |
| Jan 15 03:59:59 | N/A | backup | Unknown / Unclassified | 🟢 Low | T1078 - Valid Accounts |
| Jan 15 04:06:05 | N/A | ubuntu | Unknown / Unclassified | 🟢 Low | T1078 - Valid Accounts |
| Jan 15 04:17:21 | N/A | backup | Unknown / Unclassified | 🟢 Low | T1078 - Valid Accounts |
| Jan 15 04:31:26 | N/A | deploy | Unknown / Unclassified | 🟢 Low | T1078 - Valid Accounts |
| Jan 15 04:39:32 | N/A | deploy | Unknown / Unclassified | 🟢 Low | T1078 - Valid Accounts |
| Jan 15 04:46:08 | N/A | deploy | Unknown / Unclassified | 🟢 Low | T1078 - Valid Accounts |
| Jan 15 05:01:40 | N/A | deploy | Unknown / Unclassified | 🟢 Low | T1078 - Valid Accounts |
| Jan 15 05:06:09 | N/A | ubuntu | Unknown / Unclassified | 🟢 Low | T1078 - Valid Accounts |
| Jan 15 05:16:14 | N/A | backup | Unknown / Unclassified | 🟢 Low | T1078 - Valid Accounts |
| Jan 15 05:30:37 | N/A | david | Unknown / Unclassified | 🟢 Low | T1078 - Valid Accounts |
| Jan 15 05:37:13 | N/A | david | Unknown / Unclassified | 🟢 Low | T1078 - Valid Accounts |
| Jan 15 05:42:32 | N/A | ubuntu | Unknown / Unclassified | 🟢 Low | T1078 - Valid Accounts |
| Jan 15 05:53:09 | N/A | ubuntu | Unknown / Unclassified | 🟢 Low | T1078 - Valid Accounts |
| Jan 15 05:56:16 | N/A | david | Unknown / Unclassified | 🟢 Low | T1078 - Valid Accounts |
| Jan 15 06:06:48 | N/A | deploy | Unknown / Unclassified | 🟢 Low | T1078 - Valid Accounts |
| Jan 15 06:12:14 | N/A | deploy | Unknown / Unclassified | 🟢 Low | T1078 - Valid Accounts |
| Jan 15 06:27:45 | N/A | david | Unknown / Unclassified | 🟢 Low | T1078 - Valid Accounts |
| Jan 15 06:41:18 | N/A | backup | Unknown / Unclassified | 🟢 Low | T1078 - Valid Accounts |
| Jan 15 06:47:23 | N/A | deploy | Unknown / Unclassified | 🟢 Low | T1078 - Valid Accounts |
| Jan 15 06:51:02 | N/A | david | Unknown / Unclassified | 🟢 Low | T1078 - Valid Accounts |
| Jan 15 07:02:09 | N/A | ubuntu | Unknown / Unclassified | 🟢 Low | T1078 - Valid Accounts |
| Jan 15 02:13:16 | 197.210.55.12 | david | Successful Login | ⚪ Info | T1078 - Valid Accounts |
| Jan 15 02:14:52 | 102.89.44.10 | deploy | Successful Login | ⚪ Info | T1078 - Valid Accounts |
| Jan 15 02:18:56 | 197.210.55.12 | backup | Successful Login | ⚪ Info | T1078 - Valid Accounts |
| Jan 15 02:21:12 | 197.210.55.12 | ubuntu | Successful Login | ⚪ Info | T1078 - Valid Accounts |
| Jan 15 03:00:43 | 197.210.55.12 | deploy | Successful Login | ⚪ Info | T1078 - Valid Accounts |
| Jan 15 03:15:55 | 102.89.44.10 | deploy | Successful Login | ⚪ Info | T1078 - Valid Accounts |
| Jan 15 03:19:04 | 154.113.16.5 | david | Successful Login | ⚪ Info | T1078 - Valid Accounts |
| Jan 15 03:22:21 | 154.113.16.5 | backup | Successful Login | ⚪ Info | T1078 - Valid Accounts |
| Jan 15 03:26:57 | 197.210.55.12 | david | Successful Login | ⚪ Info | T1078 - Valid Accounts |
| Jan 15 03:38:09 | 102.89.44.10 | deploy | Successful Login | ⚪ Info | T1078 - Valid Accounts |
| Jan 15 03:49:23 | 41.203.78.9 | backup | Successful Login | ⚪ Info | T1078 - Valid Accounts |
| Jan 15 03:59:58 | 41.203.78.9 | backup | Successful Login | ⚪ Info | T1078 - Valid Accounts |
| Jan 15 04:06:04 | 197.210.55.12 | ubuntu | Successful Login | ⚪ Info | T1078 - Valid Accounts |
| Jan 15 04:17:20 | 197.210.55.12 | backup | Successful Login | ⚪ Info | T1078 - Valid Accounts |
| Jan 15 04:31:25 | 197.210.55.12 | deploy | Successful Login | ⚪ Info | T1078 - Valid Accounts |
| Jan 15 04:39:31 | 197.210.55.12 | deploy | Successful Login | ⚪ Info | T1078 - Valid Accounts |
| Jan 15 04:46:07 | 154.113.16.5 | deploy | Successful Login | ⚪ Info | T1078 - Valid Accounts |
| Jan 15 05:01:39 | 41.203.78.9 | deploy | Successful Login | ⚪ Info | T1078 - Valid Accounts |
| Jan 15 05:06:08 | 102.89.44.10 | ubuntu | Successful Login | ⚪ Info | T1078 - Valid Accounts |
| Jan 15 05:16:13 | 41.203.78.9 | backup | Successful Login | ⚪ Info | T1078 - Valid Accounts |
| Jan 15 05:30:36 | 197.210.55.12 | david | Successful Login | ⚪ Info | T1078 - Valid Accounts |
| Jan 15 05:37:12 | 102.89.44.10 | david | Successful Login | ⚪ Info | T1078 - Valid Accounts |
| Jan 15 05:42:31 | 102.89.44.10 | ubuntu | Successful Login | ⚪ Info | T1078 - Valid Accounts |
| Jan 15 05:53:08 | 102.89.44.10 | ubuntu | Successful Login | ⚪ Info | T1078 - Valid Accounts |
| Jan 15 05:56:15 | 197.210.55.12 | david | Successful Login | ⚪ Info | T1078 - Valid Accounts |
| Jan 15 06:06:47 | 102.89.44.10 | deploy | Successful Login | ⚪ Info | T1078 - Valid Accounts |
| Jan 15 06:12:13 | 41.203.78.9 | deploy | Successful Login | ⚪ Info | T1078 - Valid Accounts |
| Jan 15 06:27:44 | 41.203.78.9 | david | Successful Login | ⚪ Info | T1078 - Valid Accounts |
| Jan 15 06:41:17 | 41.203.78.9 | backup | Successful Login | ⚪ Info | T1078 - Valid Accounts |
| Jan 15 06:47:22 | 102.89.44.10 | deploy | Successful Login | ⚪ Info | T1078 - Valid Accounts |
| Jan 15 06:51:01 | 154.113.16.5 | david | Successful Login | ⚪ Info | T1078 - Valid Accounts |
| Jan 15 07:02:08 | 102.89.44.10 | ubuntu | Successful Login | ⚪ Info | T1078 - Valid Accounts |
| Jan 15 07:15:18 | 154.113.16.5 | backup | Successful Login | ⚪ Info | T1078 - Valid Accounts |
| Jan 15 07:21:48 | 41.203.78.9 | backup | Successful Login | ⚪ Info | T1078 - Valid Accounts |
| Jan 15 07:31:28 | 197.210.55.12 | backup | Successful Login | ⚪ Info | T1078 - Valid Accounts |
| Jan 15 07:37:01 | 197.210.55.12 | david | Successful Login | ⚪ Info | T1078 - Valid Accounts |
| Jan 15 07:40:17 | 102.89.44.10 | backup | Successful Login | ⚪ Info | T1078 - Valid Accounts |
| Jan 15 07:49:52 | 154.113.16.5 | backup | Successful Login | ⚪ Info | T1078 - Valid Accounts |
| Jan 15 07:55:59 | 197.210.55.12 | backup | Successful Login | ⚪ Info | T1078 - Valid Accounts |
| Jan 15 07:59:35 | 154.113.16.5 | deploy | Successful Login | ⚪ Info | T1078 - Valid Accounts |
| Jan 15 08:04:57 | 154.113.16.5 | deploy | Successful Login | ⚪ Info | T1078 - Valid Accounts |
| Jan 15 08:14:14 | 154.113.16.5 | deploy | Successful Login | ⚪ Info | T1078 - Valid Accounts |

## 4. MITRE ATT&CK Mapping

| Technique ID | Technique Name | Occurrences |
|---|---|---|
| T1078 | Valid Accounts | 77 |
| T1110.001 | Brute Force: Password Guessing | 56 |
| T1548.003 | Abuse Elevation Control Mechanism: Sudo | 4 |
| T1078.003 | Valid Accounts: Local Accounts | 4 |
| T1110 | Brute Force | 3 |

## 5. Risk Ratings

| Severity | Count |
|---|---|
| 🔴 Critical | 56 |
| 🟠 High | 8 |
| 🟡 Medium | 3 |
| 🟢 Low | 35 |
| ⚪ Info | 42 |

## 6. Recommendations

- **SSH Brute Force:** Block or rate-limit the source IP at the firewall, enforce key-based SSH authentication, and enable fail2ban or an equivalent IPS.
- **Privilege Escalation (sudo):** Review sudoers policy, confirm the command executed was authorized, and audit for scope creep in sudo privileges.
- **Root Login:** Disable direct root SSH login (PermitRootLogin no) and require sudo from a named account instead.
- **Failed Login:** Monitor for repeated attempts from this source; consider account lockout policies and MFA.
- **Unknown / Unclassified:** Manually review this log entry; it did not match a known signature.
- **Successful Login:** Verify the login aligns with expected user behavior (time, source IP, geolocation). No action needed if expected.

## 7. SOC Analyst Notes

This report was generated automatically by AI-Security-Log-Analyzer. All Critical and High severity findings should be triaged first. Findings marked 'Unknown / Unclassified' should be manually reviewed, as they did not match an existing detection signature.

## 8. Conclusion

This analysis identified **64 Critical/High severity events** requiring immediate SOC attention. Prioritize source IP blocking and account hardening as outlined in the Recommendations section above.

---
*Report generated by [AI-Security-Log-Analyzer](https://github.com/) — for portfolio/demo purposes.*