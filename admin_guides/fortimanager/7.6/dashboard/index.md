---
product: "FortiManager"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/88744714-e847-11f1-831c-8acd96f18539/FortiManager-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/7.6.9/administration-guide"
chapter: "Dashboard"
title: "Dashboard"
pages: [66, 67]
---

# Dashboard

<!-- page 66 -->

*Dashboard* contains widgets that provide performance and status information and enable you to configure basic system settings.

The following widgets are available:

| **Widget** | **Description** |
|---|---|
| **System Information** | Displays basic information about the FortiManager system, such as up time and firmware version. You can also enable or disable Administrative Domains and FortiAnalyzer features. For more information, see System Information widget on page 68. From this widget you can manually update the FortiManager firmware to a different release. For more information, see Updating the system firmware on page 71. The widget fields will vary based on how the FortiManager is configured, for example, if ADOMs are enabled. |
| **System Resources** | Displays the real-time and historical usage status of the CPU, memory and hard disk. For more information, see System Resources widget on page 80. |
| **License Information** | Displays whether the unit license is registered to FortiCloud. Displays the devices being managed by the FortiManager unit and the maximum numbers of devices allowed. For more information, see License Information widget on page 81. From this widget you can add a license or manually upload a license for VM systems. |
| **Widget** | **Description** |
| **Unit Operation** | Displays status and connection information for the ports of the FortiManager unit. It also enables you to shutdown and restart the FortiManager unit or reformat a hard disk. For more information, see Unit Operation widget on page 87. |
| **Alert Message Console** | Displays log-based alert messages for both the FortiManager unit and connected devices. For more information, see Alert Messages Console widget on page 87. |
| **Log Receive Monitor** | Displays a real-time monitor of logs received. You can view data per device or per log type. For more information, see Log Receive Monitor widget on page 88. The *Log Receive Monitor* widget is available when *FortiAnalyzer Features* is enabled. |
| **Insert Rate vs Receive Rate** | Displays the log insert and receive rates. For more information, see Insert Rate vs Receive Rate widget on page 88. The *Insert Rate vs Receive Rate* widget is available when *FortiAnalyzer* *Features* is enabled. |
| **Log Insert Lag Time** | Displays how many seconds the database is behind in processing the logs. For more information, see Log Insert Lag Time widget on page 89. The *Log Insert Lag Time* widget is available when *FortiAnalyzer Features* is enabled. |
| **Receive Rate vs Forwarding** **Rate** | Displays the *Receive Rate*, which is the rate at which FortiManager is receiving logs. When log forwarding is configured, the widget also displays the log forwarding rate for each configured server. For more information, see Receive Rate vs Forwarding Rate widget on page 89. The *Receive Rate vs Forwarding Rate* widget is available when *FortiAnalyzer Features* is enabled. |
| **Disk I/O** | Displays the disk utilization, transaction rate, or throughput as a percentage over time. For more information, see Disk I/O widget on page 90. The *Disk I/O*widget is available when *FortiAnalyzer Features* is enabled. |
| **Device widgets** | For example, widgets such as *Connectivity*, *Device Config Status*, and *Firmware Status*. These widgets display summary information for authorized devices. For more inforamtion, see Device widgets on page 90. |

<!-- page 67 -->

## Sections

- [Customizing the dashboard](customizing-the-dashboard.md) (p. 67)
- [System Information widget](system-information-widget.md) (p. 68)
- [System Resources widget](system-resources-widget.md) (p. 80)
- [License Information widget](license-information-widget.md) (p. 81)
- [Unit Operation widget](unit-operation-widget.md) (p. 87)
- [Alert Messages Console widget](alert-messages-console-widget.md) (p. 87)
- [Log Receive Monitor widget](log-receive-monitor-widget.md) (p. 88)
- [Insert Rate vs Receive Rate widget](insert-rate-vs-receive-rate-widget.md) (p. 88)
- [Log Insert Lag Time widget](log-insert-lag-time-widget.md) (p. 89)
- [Receive Rate vs Forwarding Rate widget](receive-rate-vs-forwarding-rate-widget.md) (p. 89)
- [Disk I/O widget](disk-i-o-widget.md) (p. 90)
- [Device widgets](device-widgets.md) (p. 90)
- [Restart, shut down, or reset FortiManager](restart-shut-down-or-reset-fortimanager.md) (p. 91)
