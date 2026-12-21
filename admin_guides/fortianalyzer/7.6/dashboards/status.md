---
product: "FortiAnalyzer"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/9b4333c5-e847-11f1-831c-8acd96f18539/FortiAnalyzer-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/7.6.9/administration-guide"
chapter: "Dashboards"
title: "Status"
pages: [52, 54]
---

# Status

<!-- page 52 -->

*Dashboards > Status* contains widgets that provide performance and status information and enable you to configure basic system settings.

The following widgets are available:

| **Widget** | **Description** |
|---|---|
| **System Information** | Displays basic information about the FortiAnalyzer system, such as up time and firmware version. You can also enable or disable Administrative Domains and adjust the operation mode. For more information, see System Information widget on page 54. From this widget you can manually update the FortiAnalyzer firmware to a different release. For more information, see Updating the system firmware on page 57. The widget fields will vary based on how the FortiAnalyzer is configured, for example, if ADOMs are enabled. |
| **System Resources** | Displays the real-time and historical usage status of the CPU, memory and hard disk. For more information, see System Resources widget on page 66. |
| **Widget** | **Description** |
| **License Information** | Displays whether the unit license is registered to FortiCloud, and if remote access from FortiCloud is enabled. Displays how many devices of the supported maximum are connected to the FortiAnalyzer unit. See License Information widget on page 66. From this widget you can purchase a license, add a license, or manually upload a license for VM systems. |
| **Unit Operation** | Displays status and connection information for the ports of the FortiAnalyzer unit. It also enables you to shutdown and restart the FortiAnalyzer unit or reformat a hard disk. For more information, see Unit Operation widget on page 77. |
| **Alert Message Console** | Displays log-based alert messages for both the FortiAnalyzer unit and connected devices. For more information, see Alert Messages Console widget on page 77. |
| **Log Receive Monitor** | Displays a real-time monitor of logs received. You can view data per device or per log type. For more information, see Log Receive Monitor widget on page 78. |
| **Insert Rate vs Receive Rate** | Displays the log insert and receive rates. For more information, see Insert Rate vs Receive Rate widget on page 78. The *Insert Rate vs Receive Rate* widget is hidden when the FortiAnalyzer is operating in Collector mode, and the SQL database is disabled. |
| **Log Insert Lag Time** | Displays how many seconds the database is behind in processing the logs. For more information, see Log Insert Lag Time widget on page 79. The *Log Insert Lag Time* widget is hidden when the FortiAnalyzer is operating in Collector mode, and the SQL database is disabled. |
| **Receive Rate vs Forwarding** **Rate** | Displays the *Receive Rate*, which is the rate at which FortiAnalyzer is receiving logs. When log forwarding is configured, the widget also displays the log forwarding rate for each configured server. For more information, see Receive Rate vs Forwarding Rate widget on page 79. |
| **Disk I/O** | Displays the disk utilization, transaction rate, or throughput as a percentage over time. For more information, see Disk I/O widget on page 80. |
| **Device widgets** | For example, widgets such as *Status*, *Disk Quota Usage*, and *Last Log Time*. These widgets display summary information for authorized devices. For more inforamtion, see Device widgets on page 80. |
| **FortiAnalyzer Cloud Status** | Displays the status of the FortiAnalyzer Cloud instance according to the connector. For more information, see FortiAnalyzer Cloud Status widget on page 80. |

<!-- page 53 -->

<!-- page 54 -->
