---
product: "FortiAnalyzer"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/96349350-e847-11f1-831c-8acd96f18539/FortiAnalyzer-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/8.0.3/administration-guide"
chapter: "SIEM Collector"
title: "Log Forwarding"
pages: [575, 587]
---

# Log Forwarding

<!-- page 575 -->

You can forward logs from a FortiAnalyzer unit to another FortiAnalyzer unit, a syslog server, or a Common Event Format (CEF) server when you use the default forwarding mode in log forwarding. You can also forward logs via an output plugin, connecting to a public cloud service.

The *client* is the FortiAnalyzer unit that forwards logs to another device. The *server* is the FortiAnalyzer unit, syslog server, or CEF server that receives the logs.

In addition to forwarding logs to another unit or server, the client retains a local copy of the logs. The local copy of the logs is subject to the data policy settings for archived logs. See Log storage on page 51 for more information.

To see a graphical view of the log forwarding configuration, and to see details of the devices involved, go to *System Settings > Logging Topology*. For more information, see Logging Topology on page 518.

## Modes

FortiAnalyzer supports two log forwarding modes: forwarding (default), and aggregation.

### Forwarding

Logs are forwarded in real-time or near real-time as they are received. Forwarded content files include: DLP files, antivirus quarantine files, and IPS packet captures.

This mode can be configured in both the GUI and CLI.

### Aggregation

As FortiAnalyzer receives logs from devices, it stores them, and then forwards the collected logs at a specified time every day. To avoid duplication, the client only sends logs that are not already on the server.

FortiAnalyzer supports log forwarding in aggregation mode only between two FortiAnalyzer units. Syslog and CEF servers are not supported.

The client must provide super user log in credentials to get authenticated by the server to aggregate logs.

Aggregation mode can only be configured with the `log-forward` and `log-forward-service` CLI commands. See the *FortiAnalyzer CLI Reference* for more information.

The following table lists the differences between the two modes:

<!-- page 576 -->

|  | **Log Forwarding** | **Log Aggregation** |
|---|---|---|
| **Configuration Portal** | GUI or CLI | CLI |
| **Remote Server Type** | FortiAnalyzer Syslog/CEF/Forward via Output Plugin | FortiAnalyzer |
| **Device Filter Support** | Yes | Yes |
| **Log Filter Support** | Yes | No |
| **Log Archive Support** | Yes | Yes |
| **Server Port customization** | Yes (Except for FortiAnalyzer) | No |
| **Compression** | Yes (FortiAnalyzer only) | No |
| **Log Field Exclusion** | Yes | No |
| **Log Delay** | Real-time (max 5 minutes delay) | Max 1 day |
| **Log Data Masking** | Yes | No |
| **Meta-data synchronization** | Yes | No |
| **Secure channel support** | Yes (SSL as reliable connection) | Yes (rsync + SSH) |
| **Network bandwidth** | Normal (as log traffic received) | Peak hour as aggregation starts to finish |
| **Impact on remote** **FortiAnalyzer** | Normal (as log volume received) | Potentially large table (If there is a mix of incoming real- time and real-time logs.) |

## Configuring log forwarding

Forwarding mode only requires configuration on the client side. No configuration is needed on the server side. In aggregation mode, accepting the logs must be enabled on the FortiAnalyzer that is acting as the server.

### Forwarding mode

Forwarding mode can be configured in the GUI. No configuration is required on the server side.

<!-- page 577 -->

**To configure the client:**

**1.** Go to *System Settings > Advanced > Log Forwarding > Settings*. **2.** Click *Create New* in the toolbar. The *Create New Log Forwarding* pane opens.

**3.** Fill in the information as per the below table, then click *OK* to create the new log forwarding. The FortiAnalyzer device will start forwarding logs to the server.

| **Name** | Enter a name for the remote server. |
|---|---|
| **Status** | Set to *On* to enable log forwarding. Set to *Off* to disable log forwarding. |
| **Remote Server Type** | Select the type of remote server to which you are forwarding logs: • *FortiAnalyzer* • *Syslog* (this option can be used to foward logs to FortiSIEM and FortiSOAR) • *Syslog Pack* • *Common Event Format (CEF)* • *Forward via Output Plugin* |
| **Output Profile** | Select the output profile. You must configure output profiles to appear in the dropdown. For more information, see Output profiles on page 579. This option is only available when the server type is *Forward via Output* *Plugin*. |
| **Server FQDN/IP** | Enter the fully qualified domain name or IP for the remote server. This option is not available when the server type is *Forward via Output* *Plugin*. |
| **Server Port** | Enter the server port number. Default: 514. This option is only available when the server type is *Syslog*, *Syslog Pack*, or *Common Event Format (CEF)*. |
| **Compression** | Turn on to enable log message compression when the remote FortiAnalyzer also supports this format. If the remote FortiAnalyzer does not support compression, log messages will remain uncompressed. This option is only available when the server type is *FortiAnalyzer*. |
| **Reliable Connection** | Turn on to use TCP connection. Turn off to use UDP connection. |
|  | If you want to forward logs to a Syslog or CEF server, ensure this option is supported. RELP is not supported. If the connection goes down, logs are buffered and automatically forwarded when the connection is restored. The buffer limit is 12GB. This option is not available when the server type is *Forward via Output* *Plugin*. |
| **Sending Frequency** | Select when logs will be sent to the server: *Real-time*, *Every 1 Minute*, or *Every 5 Minutes* (default). This option is only available when the server type is *FortiAnalyzer*. |
| **Log Forwarding Filters** |  |

| **Device Filters** | Click *Select Device*, then select the devices whose logs will be forwarded. |
|---|---|
| **Log Filters** | Turn on to configure filter on the logs that are forwarded. Select *All* or *Any of the Following Conditions* in the *Log messages that* *match* field to control how the filters are applied to the logs. Add filters to the table by selecting the *Log Field*, *Match Criteria*, and *Value* for each filter. |
| **Enable Exclusions** | Turn on to configure filter on the logs that are forwarded. Add exclusions to the table by selecting the *Device Type* and *Log Type*. Then, add *Log Fields* to the *Exclusion List* by clicking *Fields* and specifying the excluded log fields in the *Select Log Field* pane. |
| **Enable Masking** | Turn on to enable log field masking. In the *Masking Data Fields*, select any data fields that should be masked during log forwarding. The remote server will receive logs with the selected field values masked. Configure a *Data Mask Key*. |

<!-- page 578 -->

When configuring *Log Forwarding Filters*, FortiAnalyzer does not support wildcard or subnet values for IP log field filters when using the *Equal to* and *Not equal to* operators. If wildcards or subnets are required, use *Contain* or *Not contain* operators with the regex filter. For example, the following text filter excludes logs forwarded from the 172.10.0.0/16 subnet:

```
srcip !~ "172\.10\.[0-9]+\.[0-9]+
```

Devices whose logs are being forwarded to another FortiAnalyzer device are added to the server as unauthorized devices. To authorize devices, see Authorizing devices on page 103.

When log forwarding to a syslog server, you can decode the attackconext field for IPS logs. This can only be done in the CLI by enabling `fwd-syslog-decode-b64` in the log forward configuration. See Decode the attackcontext field in IPS on page 345

<!-- page 579 -->

### Aggregation mode

Aggregation mode can only be configured using the CLI. Aggregation mode configurations are not listed in the GUI table, but still use a log forwarding ID number.

Use the following CLI command to see what log forwarding IDs have been used:

```
get system log-forward
```

**To configure the server:**

**1.** If required, create a new administrator with the *Super_User* profile. See Creating administrators on page 617. **2.** Enable log aggregation and, if necessary, configure the disk quota, with the following CLI commands:

```
config system log-forward-service
   set accept-aggregation enable
   set aggregation-disk-quota <quota>
end
```

**To configure the client:**

**1.** Open the log forwarding command shell:

```
config system log-forward
```

**2.** Create a new, or edit an existing, log forwarding entry:

```
edit <log forwarding ID>
```

**3.** Set the log forwarding mode to `aggregation`:

```
set mode aggregation
```

**4.** Set the server display name and IP address:

```
set server-name <string>
set server-ip <xxx.xxx.xxx.xxx>
```

**5.** Enter the user name and password of the super user administrator on the server:

```
set agg-user <string>
set agg-password <string>
```

**6.** If required, set the aggregation time from 0 to 23 hours (default: 0, or midnight):

```
set agg-time <integer>
```

**7.** Enter the following to apply the configuration and create the log aggregation:

```
end
```

The following line will be displayed to confirm the creation of the log aggregation:

```
check for cfg[<log forwarding ID>] svr_disp_name=<server-name>
```

For more information, see the *FortiAnalyzer CLI Reference*.

## Output profiles

You can use output profiles to configure log forwarding to public cloud services.

<!-- page 580 -->

You can create and manage these output profiles in *System Settings > Advanced > Log Forwarding > Output* *Profile*. Once created, you can use the output profile when configuring a client for log forwarding. See Configuring log forwarding on page 576.

**To create an output profile:**

**1.** Go to *System Settings > Advanced > Log Forwarding > Output Profile*. **2.** Click *Create New*. The *Create Output Profile* pane displays. **3.** Configure the following options:

| **Name** | Enter a name for the output profile. |
|---|---|
| **Type** | Select the public cloud service for the output profile. |
| **Configuration** | Click *Use Default* to use the default Fluentd configuration for the selected public cloud service. Alternatively, copy and paste the Fluentd configuration into this field for the selected public cloud service. |
| **Field** | Fields will automatically be added into the configuration if a keyword matches the placeholder in the configuration to provide encryption for you to hide the credentials. For example, a password placeholder in the configuration would be "`${password}`". In the field, you can define *Field*: `password`, *Value*: `actual_password`. |

**4.** Click *Validate and Save*.

**To edit an output profile:**

**1.** Go to *System Settings > Advanced > Log Forwarding > Output Profile*. **2.** Select the checkbox for the output profile. **3.** Click *Edit*. **4.** Edit the options as needed. **5.** Click *Validate and Save*.

**To clone an output profile:**

**1.** Go to *System Settings > Advanced > Log Forwarding > Output Profile*. **2.** Select the checkbox for the output profile. **3.** Click *Clone*. **4.** Edit the options to create the new output profile. **5.** Click *Validate and Save*.

**To export and import an output profile:**

**1.** In the FortiAnalyzer that you are exporting the output profile from, go to *System Settings > Advanced > Log* *Forwarding > Output Profile*. **2.** Select the checkbox for the output profile.

<!-- page 581 -->

**3.** Click *More > Export*. **4.** Select the export data type and click *OK*. **5.** In the FortiAnalyzer that you are imorting the output profile to, go to *System Settings > Advanced > Log* *Forwarding > Output Profile*. **6.** Click *More > Import*. **7.** Drag and drop or select the output profile file saved on the management computer. If there is a conflict with an existing output profile, you can select if the import file should be skipped, renamed, or if it should replace the existing output profile. **8.** Click *OK* to complete the import.

You can enable and troubleshoot Fluentd logging from the FortiAnalyzer CLI using the following commands:

```
diagnose sql fluentd log-tail
diagnose sql fluentd log-view
diagnose test application fwdplugind
```

For more information, see the FortiAnalyzer CLI Reference on the Fortinet Documents Library.

### Output profile example

The example below demonstrates how to configure an output profile for the Azure Monitor Log Ingestion API. You must create an application in the Azure portal, and then configure the corresponding output profile in FortiAnalyzer.

**To configure the log ingestion in the Azure portal:**

**1.** Login to your Azure portal: https://portal.azure.com. **2.** Create an application through App registration. **3.** Create a Log Analytics Workspace. **4.** Create a Data Collection Endpoint (DCE). **5.** Create a new custom table (Direct Ingest).

- When creating the table, if no data collection rule exists, select *Create a new data collection rule* to create one.

- For the required sample.json, prepare the content as `{"logtime": "2026-01-16T20:30:00Z","message": "hello logs ingestion"}`.

- For the transformation, use `source\n| extend TimeGenerated = todatetime(logtime)\n| project-away logtime\n`, which indicates:

- `extend TimeGenerated = todatetime(logtime)`: add a new column named `TimeGenerated` into the table with the value as `todatetime(logtime)`. This is mandatory since the Azure Logs Ingestion API requires the column `TimeGenerated`.

- `project-away logtime`: discard the column logtime.

- When creating a custom table, you must use the `_CL` suffix. For example, instead of naming the table "`apptest`", you must name it "`apptest_CL`".

- Complete the App Registration in which *Tenant ID* and *Client ID* are available. You must *Create Secret* to get `Client Secret(value)` for this application.

<!-- page 582 -->

- Add role `assignment(Monitoring Metrics Publisher)` to link the application with the DCR.

**To configure the FortiAnalyzer Fluentd in an Output Profile:**

**1.** Go to *System Settings > Advanced > Log Forwarding > Output Profile*. **2.** Click *Create New*. The *Create Output Profile* pane displays. **3.** Configure the following options:

| **Option** | **Description** |
|---|---|
| **Name** | Enter a name for the output profile. |
| **Type** | Select *Azure Logs Ingestion*. |
| **Configuration** | Click *Use Default* to use the default Fluentd configuration. The default configuration indicates that: `# The following six parameters are required.` `tenant_id #<TENANT_ID>` `client_id #<CLIENT_ID>` `client_secret #<CLIENT_SECRET>` `dce_url #<DCE_URL>` `dcr_id #<DCR_ID>` `table_name #<TABLE_NAME>` |
| **Field \| Value \| Action** | Configure the required parameters according to your Azure portal. For example: **Field** **Value** **TENANT_ID** Enter the tenant ID for the Azure portal. **CLIENT_ID** Enter the client ID for the Azure portal. **CLIENT_SECRET** Enter the client secret for the Azure portal. **DCE_URL** Enter the Data Collection Endpoint URL. **DCR_ID** Enter the Data Collection Rule ID. **TABLE_NAME** Enter the custom table name from the Azure portal. |

| **Field** | **Value** |
|---|---|
| **TENANT_ID** | Enter the tenant ID for the Azure portal. |
| **CLIENT_ID** | Enter the client ID for the Azure portal. |
| **CLIENT_SECRET** | Enter the client secret for the Azure portal. |
| **DCE_URL** | Enter the Data Collection Endpoint URL. |
| **DCR_ID** | Enter the Data Collection Rule ID. |
| **TABLE_NAME** | Enter the custom table name from the Azure portal. |

**4.** Click *Validate and Save*. **5.** You can now use this Output Profile in Log Forwarding from the FortiAnalyzer. For more information, see Configuring log forwarding on page 576.

<!-- page 583 -->

## Managing log forwarding

Log forwarding mode server entries can be edited and deleted using both the GUI and the CLI. Aggregation mode server entries can only be managed using the CLI. Entries cannot be enabled or disabled using the CLI.

**To enable or disable a log forwarding server entry:**

**1.** Go to *System Settings > Advanced > Log Forwarding > Settings*. **2.** Double-click on a server entry, right-click on a server entry and select *Edit*, or select a server entry then click *Edit* in the toolbar. The *Edit Log Forwarding* pane opens. **3.** Set the *Status* to *Off* to disable the log forwarding server entry, or set it to *On* to enable the server entry. Only the name of the server entry can be edited when it is disabled. **4.** Click *OK* to apply your changes.

**To edit a log forwarding server entry using the GUI:**

**1.** Go to *System Settings > Advanced > Log Forwarding > Settings*. **2.** Double-click on a server entry, right-click on a server entry and select *Edit*, or select a server entry then click *Edit* in the toolbar. The *Edit Log Forwarding* pane opens. **3.** Edit the settings as required, then click *OK* to apply your changes.

**To edit a log forwarding server entry using the CLI:**

**1.** Open the log forwarding command shell:

```
config system log-forward
```

**2.** Enter an existing entry using its log forwarding ID:

```
edit <log forwarding ID>
```

**3.** Edit the settings as required. See the *FortiAnalyzer CLI Reference* for information. **4.** Enter the following command to apply your changes:

```
end
```

**To delete a log forwarding server entry or entries using the GUI:**

**1.** Go to *System Settings > Advanced > Log Forwarding > Settings*. **2.** Select the entry or entries you need to delete. **3.** Click *Delete* in the toolbar, or right-click and select *Delete*. **4.** Click *OK* in the confirmation dialog box to delete the selected entry or entries.

**To delete a log forwarding server entry using the CLI:**

**1.** Open the log forwarding command shell:

```
config system log-forward
```

**2.** Delete an entry using its log forwarding ID:

```
delete <log forwarding ID>
```

The log forwarding server entry is immediately deleted. There is no confirmation.

<!-- page 584 -->

**To delete all log forwarding entries using the CLI:**

**1.** Enter the following CLI command:

```
config system log-forward
   purge
```

**2.** Enter `y` to delete all the entries.

```
This operation will clear all table!
Do you want to continue? (y/n)y
```

## Log forwarding buffer

When log forwarding is configured, FortiAnalyzer reserves space on the system disk as a buffer between the *fortilogd* and *logfwd* daemons. In the event of a connection failure between the log forwarding client and server (network jams, dropped connections, etc.), logs are cached as long as space remains available. When storage space is exceeded, older logs are deleted in favor of new logs.

The default log forward buffer size is 30% of the system reserved disk size, and can be increased to use up to 80% of the available reserved disk. Additional storage space is available by using the disk space reserved for ADOMs. When configuring the log forward buffer size above 80% of the reserved disk size, the space available for ADOMs is reduced.

For example, in a scenario where the FortiAnalyzer has a total disk size of 275 GB for the entire system, with a system reserved disk size of 50 GB and an ADOM disk space of 50 GB, the log forwarding buffer can be configured up to a maximum of 90 GB (80% of the 50 GB reserved disk size = 40 GB + 50 GB disk reserved for ADOMs = 90 GB total).

The size of the system reserved disk varies by platform and total available storage. See Disk space allocation on page 184.

The log forward buffer is shared between *fortilogd* for all *logfwd* servers. When changes are made to the log forward cache size, each server individually resets the log reading position to the latest one, and all logs currently in the log-forward disk cache are dropped.

**To change the log forward cache size:**

**1.** In the FortiAnalyzer CLI, enter the following commands:

```
config system global (global)#
set log-forward-cache-size [number (GB)]
```

**2.** When prompted, enter `Y` to confirm the change.

- When entering a number outside of the valid cache size range, an error with the valid range is displayed.

- When entering a number that uses storage from both the reserved disk size and available ADOM disk, a message displays to indicate that the cache will be allocated from the available disk quota and reserved space.

```
(global)# set log-forward-cache-size 50
Log-forward disk cache will be allocated from available disk quota and reserved space.
All logs currently in log-forward disk cache will be dropped.
Do you want to continue? (y/n)
```

<!-- page 585 -->
The `diagnose test application logfwd 3` CLI command can be used to display log positions for the last log buffered and last log sent, as well as determine the buffer lag-behind. See the FortiAnalyzer CLI Reference.

## Log forwarding to SOCaaS

FortiCloud SOCaaS provides scalable security operations services designed to help you maintain continuous Cyber Awareness and control of your Fortinet Security Fabric network. For more information, see SOCaaS in the Fortinet Document Library.

You can configure FortiAnalyzer to forward logs to SOCaaS. When the Fortinet SOC team is setting up the service, they will provide you with the server IP and port numbers that you need for the configuration.

In case of abrupt disconnection between your FortiAnalyzer and SOCaaS, logs will only be cached for the amount of time allowed based on the cache size available. Logs exceeding the available cache storage time are dropped. To avoid log dropping in such cases, we recommended that you configure a log buffer cache size that accommodates 24 hours of logs in your FortiAnalyzer using the following formula:

`Average Lograte * 200 * seconds in 1 day (86400) * 1.2 = Cache Size logfwd`

**To configure log forwarding to SOCaaS:**

**1.** Go *System Settings > Advanced > Log Forwarding*, and click *Create New*. The *Create New Log Forwarding* dialog displays. **2.** Configure the following mandatory settings:

| **Remote Server Type** | FortiAnalyzer |
|---|---|
| **Server FQDN/IP** | Enter the FQDN provided by the Fortinet SOC team. FQDNs are supported for log forwarding in FortiAnalyzer 7.0.0 and later. If you are using an earlier version of FortiAnalyzer, you can use the resolved IP address of the FQDN instead. |

> FQDNs are supported for log forwarding in FortiAnalyzer 7.0.0 and later. If you are using an earlier version of FortiAnalyzer, you can use the resolved IP address of the FQDN instead.

| **Reliable Connection** | On |
|---|---|
| **Sending Frequency** | Real-time |

**3.** (Optional) Configure the device filters. **a.** Under *Log Forwarding Filters*, click *Select Device*. **b.** Select the devices from the list and click *OK*. **4.** (Optional) Configure the log filters. This step is optional but is strongly recommended. **a.** Enable *Log Filters*. **b.** For *Log messages that match*, select *Any of the Following Conditions* and configure the following:

| **Log Field** | Select *Log Type* from the dropdown. |
|---|---|
| **Match Criteria** | Select *Equal to* from the dropdown. |
| **Value** | Select *Traffic*, *Event*, or *UTM* from the dropdown. |

<!-- page 586 -->

**5.** (Optional) Toggle *Enable Exclusions* to *ON*.

To exclude fields related to user privacy, create individual filters for the *Any* and *Traffic* log types, and one for each UTM subtype (*Antivirus*, *Application*, *DNS*, *Data Leak Prevention*, *Web* *Application Firewall*, *Email Filter*, *File Filter*, *Intrusion Prevention*, *SSH*, *SSL*, and *Web Filter*).

**a.** Configure the following exclusion criteria:

| **Device Type** | **Log Type** | **Exclusion List (Fields)** |
|---|---|---|
| FortiGate | Any | User |
| FortiGate | Traffic | Destination Unauthenticated User (dstunauthuser) Destination User (dstuser) Unauthenticated User (unauthuser) |
| FortiGate | Antivirus | Unauthenticated User (unauthuser) |
| FortiGate | Application | Unauthenticated User (unauthuser) |
| FortiGate | DNS | Unauthenticated User (unauthuser) |
| FortiGate | Data Leak Prevention | Unauthenticated User (unauthuser) |
| FortiGate | Email Filter | Unauthenticated User (unauthuser) |
| FortiGate | File Filter | Unauthenticated User (unauthuser) |
| FortiGate | Intrusion Prevention | Unauthenticated User (unauthuser) |
| FortiGate | SSH | Unauthenticated User (unauthuser) |
| FortiGate | SSL | Unauthenticated User (unauthuser) |
| FortiGate | Web Application Firewall | Unauthenticated User (unauthuser) |
| FortiGate | Web Filter | Unauthenticated User (unauthuser) |

**b.** Click *OK*. **6.** Repeat the step above for each exclusion filter type. **7.** Verify the settings are configured properly using the following command:

```
show system log-forward
```

**8.** To avoid log dropping in case of abrupt disconnection between your FortiAnalyzer and SOCaaS, configure a log buffer cache size that accommodates 24 hours of logs in your FortiAnalyzer device. See To configure the log buffer cache size:.

For more information about the log forwarding options, see Configuring log forwarding on page 576.

**To configure the log buffer cache size:**

**1.** Go to *Dashboards > Status*. **2.** Open the *Settings* for the *Insert Rate vs. Receive Rate* widget.

<!-- page 587 -->

**3.** From the *Time Period* dropdown, select *Last 24 Hours*. **4.** Click *OK*. **5.** View the graph details, and use the peak log rate as the number for the average lograte count. Use this average log rate to calculate the buffer cache size. The following table provides three example scenarios for calculating the log forwarding buffer cache size for a small, medium, and enterprise business:

| **Customer size** | **Average log rate** | **Calculation** | **Buffer cache** **size** |
|---|---|---|---|
| Small | 100 logs/sec | `100 * 200 * 86400 * 1.2` | 2GB |
| Medium | 1000 logs/sec | `1000 * 200 * 86400 * 1.2` | 20GB |
| Enterprise | 10000 logs/sec | `10000 * 200 * 86400 * 1.2` | 200GB |

For more information about sizing, see the FortiAnalyzer Architecture Guide. **6.** In the FortiAnalyzer CLI, set the log buffer cache size in GB using the following command:

```
config system global
   set log-forward-cache-size <integer>
```

**7.** When prompted, enter `Y` to confirm the change. For more information about log forwarding buffers and how log forwarding space allocation works, see Log forwarding buffer on page 584.
