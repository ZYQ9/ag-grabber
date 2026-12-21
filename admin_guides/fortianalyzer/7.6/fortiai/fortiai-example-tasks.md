---
product: "FortiAnalyzer"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/9b4333c5-e847-11f1-831c-8acd96f18539/FortiAnalyzer-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/7.6.9/administration-guide"
chapter: "FortiAI"
title: "FortiAI example tasks"
pages: [429, 441]
---

# FortiAI example tasks

<!-- page 429 -->

This topic includes examples for using the FortiAI chat to complete tasks in FortiAnalyzer. This is not a comprehensize list.

FortiAI will include suggested prompts after providing responses and when starting a new chat. For more examples, you can also prompt FortiAI to provide a list fo tasks it can help with.

This section is organized by use case category:

- Detection on page 430

- Response and mitigation on page 434

<!-- page 430 -->

## Detection

| **FortiAI use case** | **Description** | **Key features** | **Examples** |
|---|---|---|---|
| **Create detection** **from a suspicious** **log** | Creates a handler and rules from a specific log, then allows you to review and edit the handler configuration. | Create event handlers Edit event handlers | Creating an event handler on page 431 |
| **Understand** **existing detection** **coverage** | Shows which handlers are configured, explains their trigger logic, maps an alert to the handler, and then helps validate or adjust the handler configuration. | View and edit event handlers |  |
| **Hunt and** **prioritize threats** | Provides natural-language log stats, event summaries, and responses to questions about anomalies. | View log statistics View event summaries |  |
| **Visualize threats** **and build custom** **reports** | Generates pie and bar charts from log data, and builds custom charts and reports through a guided process. You work with FortiAI to select data sources, parameters, and chart types. | View log tables View charts and reports Create custom charts Create custom reports | Rendering charts on page 432 |
| **Check suspicious** **IPs** | Looks up external IP reputations in FortiGuard and VirusTotal. | Enrich indicators using FortiGuard and VirusTotal connectors | Performing security reputation checks on page 433 |

<!-- page 431 -->

### Creating an event handler

**1.** Prompt FortiAI to create an event handler connecting to the malicious IP identified above. Prompt FortiAI to continue with the task, as needed.

When the FortiAI assistant creates the event handler, it provides the event handler name and a summary of the rule configuration.

<!-- page 432 -->

**2.** After it is created, you can review and edit the event handler.

### Rendering charts

FortiAI can render charts to create visual representations of the log data. This can be done using pie charts or bar charts.

<!-- page 433 -->

You can aggregate and group data in these charts based on various fields in FortiAnalyzer. For example:

**1.** Prompt FortiAI to generate a pie chart based on source IPs that were connected to the malicious IP identified above.

### Performing security reputation checks

FortiAI can investigate external IP addresses for their security reputation using FortiGuard and VirusTotal.

<!-- page 434 -->

**1.** Prompt FortiAI to perform a security reputation check for an IP address.

**2.** If it is not provided in the initial response, you can then prompt FortiAI to provide mitigation recommendations.

## Response and mitigation

| **FortiAI use** **case** | **Description** | **Key features** | **Example** |
|---|---|---|---|
| **Investigate an** **incident** | Lists incidents, shows details and affected hosts, and takes follow-up questions in one chat thread. | List incidents Perform incident analysis Identify compromised hosts | Identifying incidents and compromised hosts on page 435 |
| **Create and** **update incidents** | Opens incidents with context filled in and adds notes and comments. | Create incidents Update incidents |  |
| **Post-incident** **review and** **compliance** **reporting** | Produces a detailed incident report by incident number, downloadable as a PDF, for review and compliance records. | Generate incident reports | Generating an incident report on page 437 |
| **Automate** **response** | Works with playbooks and connectors. | Playbook and connector integration |  |
| **FortiAI use** **case** | **Description** | **Key features** | **Example** |
| **Get mitigation** **advice** | Adds mitigation recommendations to threat lists and IP checks. | Mitigation and remediation recommendations | Performing log analysis and filtering on page 437 |
| **Contain an** **endpoint** | Quarantines an endpoint by IP address. | Endpoint quarantine | Quarantining an endpoint on page 440 |
| **Remediate** **exploits and** **trends** | Asks about exploits or vulnerabilities and plans mitigation from current trends. | Exploit and vulnerability queries Trend-based mitigation |  |

<!-- page 435 -->

### Identifying incidents and compromised hosts

FortiAI can create, update, and track incidents, including generating reports and adding notes to existing incidents. FortiAI can also identify the compromised hosts.

**1.** Prompt FortiAI to provide a list of incidents created in the past 24 hours.

<!-- page 436 -->

**2.** Prompt FortiAI to provide more details about a specific incident in the list.

**3.** Prompt FortiAI to list the affected endpoints for the incident.

<!-- page 437 -->

### Generating an incident report

**1.** Prompt FortiAI to produce an incident report for a specific incident number.

**2.** To save the incident report, click the download icon in the response.

### Performing log analysis and filtering

FortiAI can guide you through analyzing logs and applying filters to refine your search. You can filter using specific criteria such as IP addresses, event actions, threat types, and more. You can also apply filters based on

<!-- page 438 -->

time ranges.

<!-- page 439 -->

**1.** Prompt FortiAI to list the destination IP addresses for top threats in the past 7 days.

The FortiAI assistant responds with a list of the addresses, as well as a brief analysis and mitigation recommendations.

<!-- page 440 -->

### Quarantining an endpoint

FortiAI can help prevent and mitigate threats by quarantining endpoints using IP addresses.

<!-- page 441 -->

**1.** Prompt FortiAI to quarantine an endpoint using the IP address.
