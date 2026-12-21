---
product: "FortiAnalyzer"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/96349350-e847-11f1-831c-8acd96f18539/FortiAnalyzer-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/8.0.3/administration-guide"
chapter: "Log View and Log Quota Management"
title: "Types of logs collected for each device"
pages: [160, 166]
---

# Types of logs collected for each device

<!-- page 160 -->

FortiAnalyzer can collect logs from the following device types: FortiADC, FortiAnalyzer, FortiAuthenticator, FortiCache, FortiCarrier, FortiCASB, FortiClient, FortiDDoS, FortiDeceptor, FortiEDR, FortiGate, FortiIsolator, FortiMail, FortiManager, FortiNAC, FortiNDR, FortiPAM, FortiProxy, FortiSandbox, FortiSOAR, FortiSRA, FortiWeb, and Syslog servers. Following is a description of the types of logs FortiAnalyzer collects from each type of device:

| **Device Type** | **Log Type** |
|---|---|
| **Fabric** | Normalized |
| **FortiADC** | Event, Intrusion Prevention, Traffic |
| **FortiAnalyzer** | Event, Application |
| **FortiAuthenticator** | Event |
| **FortiGate** | Traffic Security: Antivirus, Intrusion Prevention, Application Control, Web Filter, File Filter, DNS, Data Loss Prevention, Email Filter, Web Application Firewall, Vulnerability Scan, VoIP, FortiClient Event: Endpoint, HA, Compliance, System, Router, VPN, User, WAN Opt. & Cache, WiFi, FortiSASE |
| **Device Type** | **Log Type** |
|  | File Filter logs are sent when the File Filter sensor is enabled in the FortiOS Web Filter profile. You can enable the File Filter sensor in FortiOS at *Security Profiles > Web Filters*. |

> File Filter logs are sent when the File Filter sensor is enabled in the FortiOS Web Filter profile. You can enable the File Filter sensor in FortiOS at *Security Profiles > Web Filters*.

| **FortiCache** | Traffic, Event, Antivirus, Web Filter |
|---|---|
| **FortiCarrier** | Traffic, Event, GTP |
| **FortiCASB** | Data Loss Prevention |
| **FortiClient** | Traffic, Event, Vulnerability Scan |
| **FortiData** | Issue, Risk Record, Integration Event |
| **FortiDDoS** | Event, Intrusion Prevention |
| **FortiDeceptor** | Event |
| **FortiEDR** | Event: Audit, System Event, Security Event |
| **FortiHSM** | Event: System, HA |
| **FortiIsolator** | Traffic, Event |
| **FortiMail** | History, Event, Antivirus, Email Filter FortiMail logs support cross-log functionality. When viewing History, Event, Antivirus, or Email Filter logs from FortiMail, you can click on the Session ID to see correlated logs. For more information, see FortiMail correlated logs on page 180. |

> FortiMail logs support cross-log functionality. When viewing History, Event, Antivirus, or Email Filter logs from FortiMail, you can click on the Session ID to see correlated logs. For more information, see FortiMail correlated logs on page 180.

| **FortiManager** | Event |
|---|---|
| **FortiNAC** | Event |
| **FortiNDR** | Event, NDR, Netflow Attack: Attack Chain, Malware |
| **FortiPAM** | Data Loss Prevention, Event, Protocol, Secret, SSH, Traffic, Antivirus, Zero-Trust Network Access |
| **FortiProxy** | Traffic, Event, Antivirus, Web Filter |
| **FortiSandbox** | Malware, Network Alerts |
| **FortiSOAR** | Event |
| **FortiSRA** | Data Loss Prevention, Event, Protocol, Secret, SSH, Traffic, Antivirus, Zero-Trust Network Access |
| **FortiToken** | Event |
| **FortiWeb** | Attack, Event, Traffic |
| **Device Type** | **Log Type** |
|  | You can view a subset of FortiWEB packet logs which contain additional HTTP request information. See Viewing message details on page 166. |

> You can view a subset of FortiWEB packet logs which contain additional HTTP request information. See Viewing message details on page 166.

| **Syslog** | Generic |
|---|---|

<!-- page 161 -->

<!-- page 162 -->

The logs displayed on your FortiAnalyzer depends on the device type logging to it and the enabled features. ADOMs must be enabled to support non-FortiGate logging. In a Security Fabric ADOM, all device logs are displayed.

### Traffic logs

Traffic logs record the traffic flowing through your FortiGate unit. Since traffic needs firewall policies to properly flow through FortiGate, this type of logging is also called firewall policy logging. Firewall policies control all traffic attempting to pass through the FortiGate unit, between FortiGate interfaces, zones, and VLAN sub-interfaces.

**ZTNA logs**: FortiAnalyzer syncs unified ZTNA logs with FortiGate. ZTNA logs are a sub-type of FortiGate traffic logs, and can be viewed in *Log View > FortiGate > Traffic*. You can filter for ZTNA logs using the sub-type filter and optionally create a custom view for ZTNA logs. See Custom views on page 176.

### Security logs

Security logs (FortiGate) record all antivirus, web filtering, file filtering, application control, intrusion prevention, email filtering, data loss prevention, vulnerability scan, and VoIP activity on your managed devices.

### DNS logs

DNS logs (FortiGate) record the DNS activity on your managed devices.

### Event logs

Event logs record administration management and Fortinet device system activity, such as when a configuration changes, or admin login or HA events occur. Event logs are important because they record Fortinet device system activity which provides valuable information about how your Fortinet unit is performing. FortiGate event logs includes *System*, *Router*, *VPN*, *User*, and *WiFi* menu objects to provide you with more granularity when viewing and searching log data. The ForiSASE log subtype is also available; for more information, see "Filtering for event logs generated when FortiManager installs configuration to FortiSASE" in Filtering messages on page 169.

<!-- page 163 -->

### Application Logs

Application logs record playbook and incident activity on FortiAnalyzer. Logs are generated and stored separately for each ADOM. Application logs can only be viewed on the local FortiAnalyzer.

## Syslog logs

Syslog logs are standardized generic logs that can be sent from third-party or Fortinet devices to FortiAnalyzer. These logs can be used to collect information about system events, warnings, and other messages from the logging devices.

When syslog logs are sent to FortiAnalyzer, they can be viewed in *Log View > Logs > Fortinet Logs > Syslog*. The content of the syslog log is included unparsed in the *Message* field of *Log View*.

You can use wildcards (*) to filter *Log View* for information in the syslog logs. For example, if `hostname=<endpoint>` is included in the syslog log messages from a device, you can filter *Log View* by `Message=*hostname=example*` to return all logs from a specific endpoint. You must have knowledge of the syslog log format to filter effectively using this method.

Syslog logs are also supported in reports and alert handlers, but the use case is limited because the information is not parsed into normalized fields, such as source IP, timestamp, alert type, and so on. Instead, these objects would have to be configured using the limited fields populated for the logs in *Log View > Logs > Fortinet Logs >* *Syslog*.

With an appropriate log parser for the logging device in FortiAnalyzer, however, these syslog logs can be parsed, normalized, and inserted into the SIEM database (siemdb) as **fabric logs**. The table below briefly demonstrates the difference.

| **Log parser** **available?** | **Description** |
|---|---|
| No | The **syslog logs** can be viewed in *Log View > Logs > Fortinet Logs > Syslog*. These logs have limited use in reports and alert handlers because the information is not parsed into normalized fields, such as source IP, timestamp, alert type, and so on. Instead, the information from the syslog log is included unparsed in the *Message* field. |
| Yes | The syslog logs will be parsed, normalized, and inserted into the SIEM database (siemdb) as **fabric logs**. These logs can be viewed in *Log View > Logs > All*. You can use the normalized fields to effectively create reports and alert handlers for correlation and analysis. You can also leverage predefined dashboards, reports, and alert handlers when they are available for the fabric logs. For more information, see Fabric logs on page 165. |

### Configuring a device to send syslog logs

You can configure third-party devices and Fortinet devices to send syslog logs to FortiAnalyzer. To do so, you must add FortiAnalyzer as a syslog server for the device and configure it to send logs to FortiAnalyzer. The device will then appear in *Device Manager*, where it can be authorized and added to a Fabric ADOM.

<!-- page 164 -->

This topic provides a brief overview for configuring a device to send syslog logs to FortiAnalyzer. You must review the device's documentation to complete configuration properly on that device.

**To configure the device to send syslog logs to FortiAnalyzer:**

**1.** In the logging device, add FortiAnalyzer as a syslog server and configure the device to send logs to FortiAnalyzer. On FortiAnalyzer, the device will appear in *Device Manager* with the unauthorized devices. **2.** In FortiAnalyzer, go to *Device Manager* and authorize the logging device. If you are using ADOMs, add the syslog device to a Fabric ADOM.

If FortiAnalyzer does not have a log parser for this device, the logs will be available in *Log View > Logs > Fortinet* *Logs > Syslog*.

If FortiAnalyzer does have a log parser for this device, it will be automatically assigned to the device based on the log format and the logs will be available in *Log View > Logs > All*. For more information about fabric logs and log parsers, see Fabric logs on page 165.

For more information about log parsers, see Log parsers on page 165.

### Sending syslog logs over TLS

You can configure FortiAnalyzer to use an externally signed local (custom) certificate for OFTP connection between the syslog device and FortiAnalyzer for logging over TLS. Make sure to complete the config and check connection according to the syslog device you are using.

**To generate a certificate signing request from FortiAnalyzer:**

**1.** Go to *System Settings > Certificates > Local Certificates*. **2.** Click *Create New/Import > Generate CSR*. **3.** Enter the relevant information in the certificate signing request, and then click *OK*. **4.** Select the newly created CSR and click *Download*. **5.** To generate the certificate, sign the CSR with either a public CA or private CA. For example, you can use a FortiAuthenticator to sign the CSR. For more information, see the FortiAuthenticator Administration Guide. **6.** After signing the CSR, export and download the certificate. **7.** In FortiAnalyzer, import the signed certificate: **a.** Go to *System Settings > Certificates > Local Certificates*. **b.** Click *Create New/Import > Certificate*. **c.** In the *Type* field, select *Local Certificate*. **d.** In the *Certificate File* field, drag and drop or select the signed certificate. **e.** Click *OK*. **8.** The certificate status will change from *PENDING* to *OK* once the certificate is uploaded correctly.

**To configure the use of the local certificate and restart the OFTP daemon:**

**1.** Once the certificate has been imported, enter the following command in the FortiAnalyzer CLI to use the local certificate:

```
config system certificate oftp
   set mode local
   set local "<name of the certificate>"
end
```

<!-- page 165 -->
**2.** In the FortiAnalyzer CLI, enter the following command to restart the OFTP daemon:

```
diagnose test application oftpd 99
```

**3.** If a private CA was used, you must import the signed CA certificate in the logging device as well. **4.** Validate the connection status to FortiAnalyzer in the logging device. This step will vary according to the logging device. For generic steps to establish connection, see Configuring a device to send syslog logs above.

**To set the TCP port for receiving syslog over TLS:**

Enter the following command in the FortiAnalyzer CLI:

```
config system log settings
   set syslog-over-tls-port {514 | 6514}
end
```

| **Variable** | **Description** |
|---|---|
| syslog-over-tls-port {514 \| 6514} | Set the TCP port for receiving syslog over TLS: • `514`: Default port for syslog over TLS receiving (default). • `6514`: Port 6514 recommended by RFC 5425. |

## Fabric logs

Fabric logs are logs that have been parsed, normalized, and inserted into the FortiAnalyzer's SIEM database (siemdb). FortiAnalyzer can parse logs from third-party and Fortinet devices according to the log parsers available in FortiAnalyzer. The fabric logs from all devices in the fabric ADOM are visible within *Log View > Logs* *> All*.

Fabric logs enhance FortiAnalyzer's SIEM capabilities to analyze and correlate logs from many logging devices in the network. FortiAnalyzer can effectively generate reports and trigger alert handlers using the normalized fields of these fabric logs.

Imported log files and logs that are received prior to log parser assignment are not included in the SIEM database.

### Log parsers

Log parsers are required to parse, normalize, and insert logs into the siemdb as fabric logs. Enabled log parsers are assigned automatically to devices based on their logs using matching patterns. If the appropriate log parser is not available or enabled in FortiAnalyzer, the logs will not be parsed or inserted to the siemdb as fabric logs. Instead, you can find and use the logs only by their device and log type in the correct ADOM.

There are many predefined log parsers for third-party and Fortinet devices in FortiAnalyzer. The log parsers are automatically assigned to devices based on the format of the incoming logs. In addition, there are also predefined dashboards, reports, and alert handlers that utilize fabric logs from third-party and Fortinet devices.

<!-- page 166 -->

To review the list of built-in predefined log parsers and the normalized fields, see the Fabric Normalization Reference.

Further predefined log parsers, reports, and alert handlers are also available from FortiGuard when FortiAnalyzer has a valid license for the Security Automation Service. For a list of additional objects available through FortiGuard, see the SOC Automation Content Pack.

If there is no predefined log parser, you can configure a custom log parser for the device in FortiAnalyzer. See the FortiAnalyzer Custom Log Parsers document.

You can view, create, manage, and validate log parsers within FortiAnalyzer from *Incidents & Alerts > Log* *Parsers > Log Parsers*. For more information, see SIEM log parsers on page 437.

**Log parser reference documentation:**

- To review the list of built-in predefined log parsers and the normalized fields, see the Fabric Normalization Reference.

- To review the list of predefined log parsers available through FortiGuard, see the SOC Automation Content Pack.

- To create a custom log parsers, see the FortiAnalyzer Custom Log Parsers document.

- To manage existing log parsers, see SIEM log parsers on page 437 in this Administration Guide.
