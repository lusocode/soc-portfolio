# soc-portfolio
# SOC Analyst Portfolio — Luis Ramos

**[EN]** · [ES](#portafolio-soc-analyst--luso-ramos)

I work as a SOC Analyst and built this lab to go beyond the alerts I handle at work. The idea was simple: set up a real environment, simulate the attacks, catch them, and write down what I learned. No CTFs, no pre-built labs — just a Mac M2, UTM, and enough free time on weekends.

The stack runs Wazuh 4.14 on Ubuntu ARM64 with a Windows 11 Pro VM as the target. Everything here comes from actual telemetry I generated and analyzed myself.

**Lab**
- SIEM: Wazuh 4.14 · Ubuntu 24.04 ARM64 · UTM
- Endpoint: Windows 11 Pro ARM64 · Wazuh agent v4.14.7
- Attack simulation: PowerShell / net.exe (no extra tools for the first projects)

---

## Projects

| # | Project | ATT&CK | Status |
|---|---------|--------|--------|
| 01 | [Password Spray Detection Lab](./01-password-spray-detection/) | T1110.003 | ✅ Done |
| 02 | Impossible Travel Alert Tuning | T1078 | 🔜 |
| 03 | Suspicious PowerShell Hunt | T1059.001 | 🔜 |
| 04 | Brute Force Investigation | T1110.001 | 🔜 |
| 05 | Phishing Triage Report | T1566 | 🔜 |
| 06 | Malware Sandbox Analysis | T1204 | 🔜 |
| 07 | Wazuh SIEM Build | — | 🔜 |
| 08 | Microsoft Sentinel Lab | — | 🔜 |
| 09 | Sigma Rule Pack | — | 🔜 |
| 10 | Splunk Detection Lab | — | 🔜 |
| 11 | IOC Enrichment Script | T1588 | 🔜 |
| 12 | RDP Abuse Detection | T1021.001 | 🔜 |
| 13 | Privilege Escalation Hunt | T1068 | 🔜 |
| 14 | Lateral Movement Detection | T1021 | 🔜 |
| 15 | MFA Fatigue Alert | T1621 | 🔜 |
| 16 | Ransomware Investigation Playbook | T1486 | 🔜 |
| 17 | DNS Tunneling Detection | T1071.004 | 🔜 |
| 18 | VPN Anomaly Detection | T1133 | 🔜 |
| 19 | Windows Log Triage | — | 🔜 |
| 20 | Linux Auth Log Hunt | T1078.003 | 🔜 |
| 21 | Insider Threat Use Case | T1078 | 🔜 |
| 22 | Incident Timeline Report | — | 🔜 |
| 23 | Alert Tuning Project | — | 🔜 |
| 24 | MITRE ATT&CK Mapping Pack | — | 🔜 |
| 25 | AI Assisted Alert Triage | — | 🔜 |

---

`Wazuh` `Windows Event Logs` `MITRE ATT&CK` `PowerShell` `NTLM` `Sysmon` `Microsoft Sentinel` `Splunk` `Sigma` `Python`

---

<a name="portafolio-soc-analyst--luso-ramos"></a>
# Portafolio SOC Analyst — Luis Ramos

**[ES]** · [EN](#soc-analyst-portfolio--luso-ramos)

Trabajo como SOC Analyst y monté este laboratorio para ir más allá de las alertas del trabajo. La idea era sencilla: tener un entorno real, simular los ataques, detectarlos y documentar lo que aprendí. Sin CTFs ni laboratorios prefabricados, solo un Mac M2, UTM y tiempo libre los fines de semana.

El stack corre Wazuh 4.14 sobre Ubuntu ARM64 con una VM de Windows 11 Pro como objetivo. Todo lo que hay aquí sale de telemetría real que yo mismo generé y analicé.

**Laboratorio**
- SIEM: Wazuh 4.14 · Ubuntu 24.04 ARM64 · UTM
- Endpoint: Windows 11 Pro ARM64 · Agente Wazuh v4.14.7
- Simulación de ataques: PowerShell / net.exe (sin herramientas extra en los primeros proyectos)

---

## Proyectos

| # | Proyecto | ATT&CK | Estado |
|---|---------|--------|--------|
| 01 | [Password Spray Detection Lab](./01-password-spray-detection/) | T1110.003 | ✅ Completado |
| 02 | Impossible Travel Alert Tuning | T1078 | 🔜 |
| 03–25 | En progreso... | — | 🔜 |

---

*Agosto 2026*
