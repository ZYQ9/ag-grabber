---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "Setting up FortiManager"
title: "FortiAnalyzer features"
pages: [46, 48]
---

# FortiAnalyzer features

<!-- page 46 -->

FortiAnalyzer features can be used to view and analyze logs from devices with logging enabled that are managed by the FortiManager.

When FortiAnalyzer features are enabled by using the *System Settings* module, logs are stored on FortiManager and FortiAnalyzer features are configured on the FortiManager device. See Enable or disable FortiAnalyzer features on page 47.

<!-- page 47 -->

When a FortiAnalyzer is added to the FortiManager, logs are stored on FortiAnalyzer and log storage settings are configured on the FortiAnalyzer device. Managed devices with logging enabled send logs to the FortiAnalyzer. The FortiManager remotely accesses logs on the FortiAnalyzer unit and displays the information. See Add FortiAnalyzer or FortiAnalyzer BigData on page 155.

When FortiAnalyzer features are enabled on FortiManager, the following modules are available:

| **FortiView** | Enables *FortiView* and additional *Monitors*, including monitoring network traffic, WiFi security, and system performance. See the *FortiAnalyzer* *Administration Guide*. |
|---|---|
| **Log View** | View log messages from managed devices with logging enabled. You can view the traffic log, event log, or security log information. See the *FortiAnalyzer Administration Guide*. |
| **Incidents & Alerts** | View alerts from logs that you want to monitor. You can specify what log messages to display as events by configuring alert handlers. See the *FortiAnalyzer Administration Guide*. |
| **Reports** | Generate reports of data from logs. See the *FortiAnalyzer Administration* *Guide*. |

When FortiAnalyzer features are enabled, the following options are available on the *System Settings* module:

| **Dashboard widgets** | The following widgets can be added to the dashboard: *Log Receive* *Monitor*, *Insert Rate vs Receive Rate*, *Log Insert Lag Time*, *Receive Rate vs* *Forwarding Rate*, and *Disk I/O*. The *License Information* widget will include a *Logging* section. See Dashboard on page 67. |
|---|---|
| **Logging Topology** | View the logging topology. See Logging Topology on page 1165. |
| **Storage Info** | View and configure log storage policies. See the *FortiAnalyzer* *Administration Guide*. This pane is only available when ADOMs are enabled. |
| **Device Log Settings** | Configure device log file size, log rolling, and scheduled uploads to a server. As well, configure the automatic deletion of device log files, quarantined files, reports, and content archive files after a set period of time.See Device logs on page 1243. |

Various other settings and information will be included on the FortiManager when FortiAnalyzer features are enabled.

## Enable or disable FortiAnalyzer features

If FortiAnalyzer features are enabled, you cannot add FortiAnalyzer to FortiManager. Nor can you enable FortiManager HA.

When FortiAnalyzer is added to FortiManager, FortiAnalyzer features are automatically enabled to support the managed FortiAnalyzer unit, and cannot be disabled.

<!-- page 48 -->

Log forwarding, log fetching, and log aggregation are not supported on FortiManager, including when FortiAnalyzer features are enabled.

See Add FortiAnalyzer or FortiAnalyzer BigData on page 155 for more information.

**To enable or disable the FortiAnalyzer features from the GUI:**

**1.** Go to *Dashboard*. **2.** In the *System Information* widget, click the *FortiAnalyzer Features* toggle switch. The FortiManager will reboot to apply the change.

**To enable or disable the FortiAnalyzer features from the CLI:**

**1.** Log in to the FortiManager CLI. **2.** Enter the following commands:

```
config system global
       set faz-status {enable | disable}
end
```
