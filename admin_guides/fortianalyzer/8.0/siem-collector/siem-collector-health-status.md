---
product: "FortiAnalyzer"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/96349350-e847-11f1-831c-8acd96f18539/FortiAnalyzer-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/8.0.3/administration-guide"
chapter: "SIEM Collector"
title: "SIEM Collector health status"
pages: [538, 539]
---

# SIEM Collector health status

<!-- page 538 -->

Go to *System Settings > SIEM Collector* to view the *Health Status* dashboard for the registered SIEM Collector.

The dashboard contains three widgets:

| **Widget** | **Description** |
|---|---|
| **Information** | Displays key details, including the status, version, CPU/Memory usage, process uptimes, and the SIEM Collector and Supervisor health. The registration time represents the time when the SIEM Collector was registered with the FortiSIEM Supervisor. The displayed version is the SIEM Collector version within the FortiAnalyzer. For CPU usage, memory usage, and minimum process uptime, you can click *View Details* to display CPU and memory consumption for individual SIEM Collector processes. |

> The registration time represents the time when the SIEM Collector was registered with the FortiSIEM Supervisor. The displayed version is the SIEM Collector version within the FortiAnalyzer.

| **Log Queue Status** | Displays the status of logs queued by the SIEM Collector. When uploading logs to the FortiSIEM Supervisor is busy, the logs are retained in the SIEM Collector's queue. The widget displays individual queue sizes for: • Windows Agents • Linux Agents • Configuration Data • Other Logs |
|---|---|

<!-- page 539 -->

| **Widget** | **Description** |
|---|---|
|  | The overall queue status is displayed as *Normal*, *Warning*, or *Critical* based on the configured SIEM Collector buffer limits. The queue-size limit and queue-file-count limit can be configured from the CLI using the following command: `config system soc collector` See CLI configuration on page 544. |
| **Logs per Second** | Displays statistics for: • Internal logs • External logs • Performance-monitor logs For each log type, the dashboard displays logs-per-second metrics for: • Last 3 minutes • Last 15 minutes • Last 30 minutes Hovering over the charts displays the actual metric value in a tooltip. |
