---
product: "FortiAnalyzer"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/96349350-e847-11f1-831c-8acd96f18539/FortiAnalyzer-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/8.0.3/administration-guide"
chapter: "FortiAI"
title: "FortiAI agents"
pages: [452, 458]
---

# FortiAI agents

<!-- page 452 -->

FortiAI on FortiAnalyzer supports the Model Context Protocol (MCP), which provides a structured framework for exposing FortiAnalyzer context and tools to the FortiAI assistant. AI skills are used to determine which tools to invoke, in what order, and how to synthesize the results for use in FortiAnalyzer. After prompting the FortiAI assistant, it will display which skills and tools are called to provide context and reference for the result.

The AI skills in FortiAnalyzer are displayed in *FortiAI > FortiAI Agents*. The top of the pane displays the FortiAnalyzer MCP connection status, the number of tools, and the number of FortiAnalyzer AI skills. You can use the search bar to find specific AI skills.

<!-- page 453 -->

## Trying AI skills in FortiAnalyzer

Click an AI skill to launch an interactive demo and to view the API reference for the skill.

In the *Try It* tab, you can run an interactive demo using values from your FortiAnalyzer. Select a sample and update the values. JSON errors will display below the text box to provide live feedback. Once you have updated the values, click *Run* to return the JSON output.

<!-- page 454 -->

After clicking *Run*, the right side of the *Try It* pane will display the results. You can view the results as a *Summary*, *Agent Graph*, or *Raw JSON*.

The *API Reference* tab includes the following information:

- Skill name and description

- Skill ID / MCP Endpoint

- MCP Tools used

- Input Schema

- Output Schema

<!-- page 455 -->

## List of AI skills in FortiAnalyzer

The AI skills in FortiAnalyzer are organized into the following three categories:

- Data Access & Retrieval

- Context & Enrichment

- Analysis & Investigation

### Data Access & Retrieval

The following skills can be used to fetch incidents, alerts, reports, and entities from FortiAnalyzer.

| **Name and Skill ID** | **Description** |
|---|---|
| **Asset Lookup Agent** `faz_skill_asset_lookup` | Resolves endpoint or device identity from hostname, or endpoint ID. Returns device profile including OS, associated users, risk score, and optionally a full CVE vulnerability inventory. |
| **Identity Lookup Agent** `faz_skill_identity_lookup` | Resolves a user identity from a username or numeric enduser ID in a single tool call. Returns core profile — groups, department, last login, and the list of associated endpoints registered to this user. For deeper enrichment (auth failures, VPN sessions, threat scoring) use the Identity Context skill. |
| **Name and Skill ID** | **Description** |
| **Report Retrieval Agent** `faz_skill_report_retrieval` | Lists up to 10 previously generated FortiAnalyzer reports and optionally fetches content per report. Supports three output formats: markdown (full report text as content field), pdf_url (download link for PDF), and html_url (download link for HTML). Based on output_format, each report object includes url or content (markdown). For markdown, results are limited to 1 report. |
| **Rule Lookup Agent** `faz_skill_rule_lookup` | Retrieves up to 5 FortiAnalyzer Alert Handlers by name or ID and returns its full definition. When rule names are specified, only those matched rules are returned, not the full handler rule list. Supports multi-rule lookup in a single call. |
| **Search Agent** `faz_skill_search` | Translates natural language or structured queries into ClickHouse SQL and searches across FortiAnalyzer logs. Returns the raw SQL query results verbatim for transparency, with no LLM reinterpretation of the data. |
| **Security Overview Agent** `faz_skill_security_` `overview` | Scans up to 60 incidents over a time window (breadth-first, list-only), selects the few that most deserve attention, enriches each with correlated alerts scoped to the affected endpoint or user, and optionally attaches raw triggering-log evidence. Produces a summarized security overview with ranked key highlights and recommended actions. |

<!-- page 456 -->

### Context & Enrichment

The following skills can be used to build entity profiles with threat intelligence and behavioral signals.

| **Name and Skill ID** | **Description** |
|---|---|
| **Application Context** `faz_skill_application_` `context` | Profiles application consumption for a given user — top applications by traffic, web categories, Shadow IT cloud apps with sanction status, and DLP events. Identifies policy violations, risky app usage, and data exfiltration risk. |
| **Behavior Context** `faz_skill_behavior_context` | Analyzes temporal event chains for a user or host to detect behavioral anomalies — reconnaissance sequences, credential abuse patterns, lateral movement chains — that no single signature would catch. |
| **Identity Context Agent** `faz_skill_identity_context` | Builds a comprehensive identity context beyond basic lookup — correlates identity with threat alerts, active sessions, device associations, and behavioral risk signals. Designed to answer "who is this person and how suspicious are they?" in a single call. |
| **Network Context** `faz_skill_network_context` | Provides network-layer context for an IP, subnet, or device — top traffic peers, geographic distribution of communications, anomalous traffic patterns, and optionally SD-WAN health metrics for the path. |
| **Name and Skill ID** | **Description** |
| **Risk Posture** `faz_skill_risk_posture` | User and Entity Behavior Analytics (UEBA) risk assessment. Aggregates endpoint vulnerability data, active threat detections, authentication anomalies, and behavioral signals into a composite risk score (0–100) with letter grade (A–F). Supports end users (by username or user ID) and endpoints (by hostname, IP, or endpoint ID). Returns top risk factors with MITRE ATT&CK tactic mapping. |
| **Threat Intel** `faz_skill_threat_intel` | Enriches a batch of indicators of compromise (IPs, domains, URLs) using VirusTotal reputation data and the FortiAnalyzer IOC feed from last 24h. Returns per-IOC verdicts with confidence scores, MITRE technique mappings, and related threat families. |

<!-- page 457 -->

### Analysis & Investigation

The following skills can be used to analyze, investigate, and respond faster to incidents.

| **Name and Skill ID** | **Description** |
|---|---|
| **Impact Analysis Agent** `faz_skill_impact_analysis` | Analyzes the scope of a confirmed or suspected compromise by tracing lateral movement, identifying all affected hosts and users, quantifying data exposure risk, and estimating the blast radius. Uses both SQL log correlation and FortiAnalyzer endpoint data. |
| **Investigation Agent** `faz_skill_investigation` | Conducts a structured multi-phase investigation starting from seed entities or an investigation subject. Gathers alerts, retrieves log evidence, enriches IOCs, profiles affected users and endpoints, and synthesizes findings into an attack chain with MITRE ATT&CK mapping. |
| **Investigation Summary Agent** `faz_skill_investigation_` `summary` | Synthesizes all available FortiAnalyzer telemetry for a given investigation scope into a comprehensive structured report. Covers incident timeline, IOC inventory, affected asset register, attack chain narrative, and prioritized remediation recommendations — ready for escalation or ticketing system ingestion. |
| **Root Cause Analysis Agent** `faz_skill_root_cause_` `analysis` | Determines the root cause of a security or operational incident by correlating alert triggers, endpoint data, and forensic SQL log analysis. Returns a causal chain showing the sequence of events leading to the observed symptom. |
| **Threat Hunting Agent** `faz_skill_threat_hunting` | Executes a targeted threat hunt based on a hypothesis, MITRE technique ID, or known IOCs. Runs multiple ClickHouse SQL queries designed to detect behavioral TTPs in FortiAnalyzer logs, correlates with the IOC feed, and enriches hits with VirusTotal. |
| **Triage Agent** `faz_skill_triage` | Performs rapid first-pass triage of a security alert or incident. Fetches the alert details, retrieves triggering logs, enriches found IOCs via VirusTotal, and returns a structured verdict (true_positive, false_positive, needs_ investigation, inconclusive) with recommended next steps and MITRE technique mapping. |

<!-- page 458 -->
