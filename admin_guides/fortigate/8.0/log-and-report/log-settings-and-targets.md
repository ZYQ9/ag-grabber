---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Log and Report"
title: "Log settings and targets"
pages: [5376, 5387]
---

# Log settings and targets

<!-- page 5376 -->

Log settings determine what information is recorded in logs, where the logs are stored, and how often storage occurs. Log settings can be configured in the GUI and CLI. In the GUI, *Log & Report > Log Settings* provides the settings for local and remote logging.

*Log & Report > Log Settings* is organized into tabs:

- Global Settings on page 5376

- Local Logs on page 5377

- Threat Weight on page 5378

## Global Settings

Settings available in the *Global Settings* tab include:

> **UUIDs in Traffic Log**

| **Policy** | Define the use of policy UUIDs in traffic logs: • *Enable*: Policy UUIDs are stored in traffic logs. UUIDs can be matched for each source and destination that match a policy in the traffic log. See Source and destination UUID logging on page 5430 for more information. • *Disable*: Policy UUIDs are excluded from the traffic logs. |
|---|---|
| **Address** | Define the use of address UUIDs in traffic logs: • *Enable*: Address UUIDs are stored in traffic logs. When viewing *Forward* *Traffic* logs, a filter is automatically set based on UUID. • *Disable*: Address UUIDs are excluded from traffic logs. |

> **Log Settings**

| **Event Logging** | Define the allowed set of event logs to be recorded: • *All*: All event logs will be recorded. • *Customize*: Select specific event log types to be recorded. Deselect all options to disable event logging. |
|---|---|
| **Local Traffic** **Logging** | Define the allowed set of traffic logs to be recorded: • *All*: All traffic logs to and from the FortiGate will be recorded. • *Specify*: Select specific traffic logs to be recorded. Deselect all options to disable traffic logging. Local traffic logging is disabled by default due to the high volume of logs generated. Enable *Log local-in traffic* to log local traffic for local-in policies globally or per policy. See Local-in policy on page 2153. |
| **Syslog logging** | Enable/disable sending logs to a syslog server: • *Disable*: No logs are sent to a syslog server. • *Enable*: Select to specify the FQDN or IP address of the syslog server |

<!-- page 5377 -->

> and send logs to the syslog server.

> **Preferences**

| **Resolve** **Hostnames** | Define the translation of IP addresses to host names: • *Enable*: Two options are available: • *On log creation*: use hostnames that are resolved on log creation. This option enables the following CLI setting: `config log gui-display` `set resolve-ip enable` `end` • *When viewed*: IP addresses are translated to host names using reverse DNS lookup while the entries are fetched and viewed. If the DNS server is not available or is slow to reply, requests may time out. This option enables the following CLI setting: `config log gui-display` `set resolve-hosts enable` `end` • If both options are enabled in the CLI, then `resolve-ip` is preferred. • *Disable*: IP addresses are not translated to host names. Both CLI options are disabled. |
|---|---|
| **Resolve Unknown** **Applications** | Define the resolution of unknown applications: • *Enable*: Unknown applications are resolved using the Internet Service Database. • *Disable*: Unknown applications are not resolved. |
| **Download full** **geographic** **IP database** | Enable/disable downloading the full geographic database to support FortiView Countries: • *Enable*: Download the full geographic database. • *Disable*: Do not download the full geographic IP database. Conserves memory. |

## Local Logs

Settings available in the *Local Logs* tab include:

> **Local Logs**

| **Disk logging** | Define local log storage on the FortiGate: • *Enable*: Logs will be stored on a local disk. Local disk logging is not available in the GUI if the Security Fabric is enabled. When the Security Fabric is enabled, disk logging can still be configured on the root FortiGate in the CLI but is not available for downstream FortiGates. • *Disable*: Logs will be stored remotely to FortiAnalyzer/FortiManager or |
|---|---|

<!-- page 5378 -->

|  | to a Cloud logging device. |
|---|---|
| **Local Reports** | Define log reporting on the FortiGate: • *Enable*: Local reports will be available on the FortiGate. Reports can be reviewed in *Log & Report > Reports* in the *Local* tab. • *Disable*: Local reports will not be available on the FortiGate. |
| **Historical** **FortiView** | Define the presentation of log information on FortiView: • *Enable*: Historical log data will be available on a FortiView monitor. By default, logs older than seven days are deleted. Disk logging must be enabled. • *Disable*: Historical log data will not be available on FortiView. |
| **Disk Usage** | Presents the disk space used and the total disk space available on the disk. |
| **Disk Encryption** | Define whether or not the local log disk is encrypted: • *Enable*: The log disk is encrypted using the CLI command `execute` `formatlogdisk encrypt`. This action formats the log disk, which erases all existing log data, so back up or offload any logs that are still needed before proceeding. Disk encryption status can be confirmed at any time using the `get` `system status` command that reports the log disk encryption state as `Enable` or `Disable`. • *Disable*: The log disk is not encrypted. If an encrypted log disk is later reformatted using `execute formatlogdisk` without the `encrypt` argument, a warning prompt notifies the administrator that continuing will disable disk encryption. |

## Threat Weight

Threat weight helps aggregate and score threats based on user-defined severity levels. It adds several fields such as threat level (`crlevel`), threat score (`crscore`), and threat type (`craction`) to traffic logs. Threat weight logging is enabled by default and the settings can be customized. Threats can be viewed from the *Top Threats* FortiView dashboard.

**To configure threat weight settings:**

**1.** Go to *Log & Report > Log Settings* and select the *Threat Weight* tab. **2.** Adjust the settings as needed, such as individual weights per threat type and risk level values. **3.** Click *Apply*.

**To add the Top Threats monitor to the dashboard:**

**1.** In the tree menu, click *Dashboard* and in the FortiView section, click the *+* sign (*Add Monitor*). **2.** In the *Security* section, enable *Show More* and click *Top Threats*. **3.** Configure the settings as needed. **4.** Click *Add Monitor*.

<!-- page 5379 -->

**5.** Go to *Dashboard > Top Threats*. The *Top Threats* monitor displays threats based on the scores in the traffic logs.

**6.** Double-click a threat to view the summary. **7.** Click *Sources*, *Destinations*, *Countries/Regions*, or *Sessions* to view more information. Double-click an entry to view the log details.

## Configuring logs in the CLI

The FortiGate can store logs locally to its system memory or a local disk. Logs can also be stored externally on a storage device, such as FortiAnalyzer, FortiAnalyzer Cloud, FortiGate Cloud, or a syslog server.

### Disk logging

Disk logging must be enabled for logs to be stored locally on the FortiGate. By default, logs older than seven days are deleted from the disk. Log age can be configured in the CLI. Approximately 75% of disk space is available for log storage. Log storage space can be determined using the `diagnose sys logdisk usage` command.

<!-- page 5380 -->

**To configure local disk logging:**

```
config log disk setting
    set status enable
    set maximum-log-age <integer>
    set max-log-file-size <integer>
end
```

### Remote logging

The process to configure FortiGate to send logs to FortiAnalyzer or FortiManager is identical. Remote logging to FortiAnalyzer and FortiManager can be configured using both the GUI and CLI. When using the CLI, use the `config log fortianalyzer setting` command for both FortiAnalyzer and FortiManager.

If VDOMs are configured on the FortiGate, multiple FortiAnalyzers and syslog servers can be added globally. See Configuring multiple FortiAnalyzers (or syslog servers) per VDOM on page 5392 and Configuring multiple FortiAnalyzers on a FortiGate in multi-VDOM mode on page 5393 for more information.

**To configure remote logging to FortiAnalyzer:**

```
config log fortianalyzer setting
    set status enable
    set server <server_IP>
    set upload option {store-and-upload | realtime | 1-minute | 5-minute}
end
```

Remote logging can also be configured to FortiCloud, FortiSIEM, and syslog servers. Up to four syslog servers or FortiSIEM devices can be configured using the `config log syslogd` command and can send logs to syslog in CSV and CEF formats.

**To configure remote logging to FortiCloud:**

```
config log fortiguard setting
    set status enable
    set source-ip <source IP used to connect FortiCloud>
end
```

**To configure remote logging to a syslog server:**

```
config log syslogd setting
    set status enable
    set server <syslog_IP>
    set format {default | csv | cef | rfc5424 | json |custom}
    set custom-log-format <string>
end
```

<!-- page 5381 -->
**To configure a custom log format for logging to a syslog server:**

```
config log custom-format
    edit <name>
        set field-exclusion-list {date | devid | devname | eventtime | level | logid | slot |
subtype | time | type | tz | vd | vsn}
        empty-value-indicator <string>
        config log-templates
            edit <name>
                set category <string>
                set subtypes <string>
                set template <string>
            next
        end
    next
end
```

See Customizing log formats for syslog servers on page 5405 for examples.

### Log filters

Log filter settings can be configured to determine which logs are recorded to the FortiAnalyzer, FortiManager, and syslog servers. This allows certain logging levels and types of logs to be directed to specific log devices.

**To configure log filters for FortiAnalyzer:**

```
config log fortianalyzer filter
    set severity <level>
    set forward-traffic {enable | disable}
    set local-traffic {enable | disable}
    set multicast-traffic {enable | disable}
    set sniffer-traffic {enable | disable}
end
```

**To configure log filters for a syslog server:**

```
config log syslogd filter
    set severity <level>
    set forward-traffic {enable | disable}
    set local-traffic {enable | disable}
    set multicast-traffic {enable | disable}
    set sniffer-traffic {enable | disable}
end
```

### Email alerts

FortiGate events can be monitored at all times using email alerts. Email alerts send notifications to up to three recipients and can be triggered based on log event and severity level. Email alerts will be sent every five

<!-- page 5382 -->

minutes by default but this can be configured in the CLI.

**To configure email alerts:**

```
config alertemail setting
    set username <name>
    set mailto1 <email>
    set filter-mode {category | threshold}
    set email-interval <integer>
    set IPS-logs {enable | disable}
    set HA-logs {enable | disable}
    set antivirus-logs {enable | disable}
    set webfilter-logs {enable | disable}
    set log-disk-usage-warning {enable | disable}
end
```

### FortiTelemetry events

When enabled, the following events for FortiTelemetry are captured in the FortiOS system event log:

- FortiTelemetry agent discovered, online, or offline

- FortiTelemetry agent authorized, unauthorized, rejected, or deleted

- FortiGate connected to or disconnected from FortiTelemetry cloud server

- Telemetry tasks pushed to FortiTelemetry agents

**To enable telemetry event logging:**

```
config log eventfilter
    set telemetry enable
end
```

## Secure log upload

FortiGate logs can be uploaded in standard LZ4 log compression format to SFTP servers or Fortinet FLZ4 format to FTP servers.

### Example

This example describes how to:

- Upload log files in default file format to an SFTP server

- Enable a schedule to upload log files in standard LZ4 file format to an SFTP server

The default file format is Fortinet FLZ4. A third-party tool named *lz4_reader* can be used to decompress and convert FLZ4 log files to a readable .txt format. See Technical Tip: Transferring historical logs from a FortiGate hard disk to a FortiAnalyzer for more information.

<!-- page 5383 -->

The LZ4 file format is standard LZ4 compression. The standard Linux CLI tool named *lz4* can be used to decompress LZ4 files using `lz4 -d [log_filename].lz4`. The lz4 tool is a standard Linux CLI tool for LZ4 compression/decompression.

**To upload log files in default format to an SFTP server:**

**1.** On FortiGate, set SFTP server as the upload destination:

```
config log disk setting
    set status enable
    set upload enable
    set upload-destination sftp-server
    set uploadport 22
    set uploadpass *
    set uploaddir "fgtlog/sftp"
    set uploadip 172.16.200.55
    set uploaduser "pc5user2"
end
```

**2.** Run `execute log roll`. **3.** FortiGate uploads the log files to the SFTP server. The `diagnose debug application uploadd -1` command can be used to view upload activity. **4.** On the SFTP server, view the log files in the correct directory:

```
pc5user2@logging_pc05:/fgtlog/sftp# ls
elog.FG201FT920901892.vdom1.65508.20260303110938
mlog.FG201FT920901892.vdom1.65516.20260303110659
plog.FG201FT920901892.vdom1.65516.20260303110659
tlog.FG201FT920901892.vdom1.65505.20260303110938
```

**To upload log files in standard LZ4 format to an SFTP server:**

**1.** On FortiGate, set the file format to LZ4, set destination to SFTP server, and enable an upload schedule:

```
config log disk setting
    set status enable
    set upload enable
    set upload-destination sftp-server
    set upload-file-format lz4
    set uploadport 22
    set uploadpass *
    set uploaddir "fgtlog/sftp”
    set uploadsched enable
    set uploadtime 11:50
    set uploadip 172.16.200.55
    set uploaduser "pc5user2"
end
```

**2.** FortiGate uploads the log files to the SFTP server on schedule. FortiGate logs include upload details:

<!-- page 5384 -->

```
1: date=2026-03-09 time=11:51:06 eventtime=1773078605563616801 tz="-0700" logid="0100020108"
type="event" subtype="system" level="notice" vd="vdom1" logdesc="Log upload completed"
action="upload" status="completed" user="pc5user2" server="172.16.200.55" port=22 msg="Log
upload to SFTP completed on vdom vdom1"
2: date=2026-03-09 time=11:50:06 eventtime=1773078605080086909 tz="-0700" logid="0100032051"
type="event" subtype="system" level="notice" vd="vdom1" logdesc="Disk logs upload started"
ui="uploadd" action="upload" status="start" msg="Start uploading disk logs to SFTP from vdom
vdom1."
```

**3.** On the SFTP server, view the log files in the correct directory in standard LZ4 format:

```
pc5user2@logging_pc05:/fgtlog/sftp# ls
elog.FG201FT920901892.vdom1.65506.20260309115102.lz4
mlog.FG201FT920901892.vdom1.65515.20260309115102.lz4
plog.FG201FT920901892.vdom1.65515.20260309115102.lz4
tlog.FG201FT920901892.vdom1.65503.20260309115041
```

The `tlog` file is a tar package that includes traffic logs and most UTM logs:

```
pc5user2@logging_pc05:/fgtlog/sftp# tar –
xvf
      tlog.FG201FT920901892.vdom1.65503.20260309115041
tlog.65503.lz4
vlog.65503.lz4
wlog.65503.lz4
alog.65503.lz4
slog.65503.lz4
dlog.65503.lz4
rlog.65503.lz4
flog.65503.lz4
olog.65503.lz4
hlog.65503.lz4
ssllog.65503.lz4
fflog.65503.lz4
gclog.65503.lz4
sctplog.65503.lz4
vplog.65503.lz4
casblog.65503.lz4
```

**4.** View FTP server and SFTP server information using the following command:

```
# diagnose  test application uploadd 1
vdom_admin:1
have_disk:1
in_ha_mode:0
ha_vfid:3
mgmt_vfid:1
ha_direct:0
hamgmt_vfid:-1
global:
vdom:0-root
vdom:1-vdom1
        FTP info:0x7fe370f2a908 ip:172.16.200.55 port:21 override:1 sch:0x7fe370f2aa00
option:1 intf_sel:auto() vrf:0
                next_upload_time:2522399024
        ftp state:0 file:
        SFTP info:0x7fe370f2ac80 ip:172.16.200.55 port:22 override:1 sch:0x7fe370f2ad78
option:1 intf_sel:auto() vrf:0
                next_upload_time:85828
sftp: local: remote:/fgtlog/sftp
        server info:
                dst:172.16.200.55:22 src:0.0.0.0
                user:pc5user2 pass:*
                vdom:vdom1(1)
```

<!-- page 5385 -->
## Configuring and debugging the free-style filter

Free-style filters allow users to define a filter for logs that are captured to each individual logging device type. Filters can include log categories and specific log fields. The filters can be created as an inclusive list or exclusive list.

Free-style filters can also be used to filter logs that have been captured on logging devices already to narrow down the list of logs to view.

```
config log syslogd filter
    config free-style
        edit <id>
            set category <option>
            set filter <string>
            set filter-type {include | exclude}
        next
    end
end
```

| `category <option>` | Set the log category. The following options are available: `traffic`, `event`, `virus`, `webfilter`, `attack`, `spam`, `anomaly`, `voip`, `dlp`, `app-ctrl`, `waf`, `dns`, `ssh`, `ssl`, `file-filter`, `icap`, and `ztna`. |
|---|---|
| `filter <string>` | Enter the filter criteria. Multiple values can be added, for example: `set filter "logid <id> <id>"` |
| `filter-type {include` `\| exclude}` | Include/exclude logs that match the filter. |

Use the following commands to view the results when multiple fields are used:

```
# execute log filter free-style "logid <id> <id>"
# execute log filter free-style "srcip <IP_address> <IP_address>"
# execute log filter free-style "(logid <id>) or (srcip <IP_address> <IP_address>)"
# execute log filter free-style "(srcip <IP_address>) and (dstip <IP_address>)"
```

<!-- page 5386 -->
In this example, the free-style filter is set to filter log IDs 0102043039 and 0102043040. The source IPs, 192.168.2.5 and 192.168.2.205, are also checked.

**To configure the syslogd free-style filter with multiple values:**

```
config log syslogd filter
    config free-style
        edit 1
            set category event
            set filter "logid 0102043039 0102043040"
        next
    end
end
```

**To view the syslogd free-style filter results:**

```
# execute log filter free-style "logid 0102043039 0102043040"
# execute log filter dump
category: event
device: disk
start-line: 1
view-lines: 10
max-checklines: 0
HA member:
log search mode: on-demand
pre-fetch-pages: 2
Filter: logid 0102043039 0102043040
Oftp search string: (and (or logid=="0102043039" not-exact logid=="0102043040" not-exact))
# execute log filter free-style "(logid 0102043039) or (srcip 192.168.2.5 192.168.2.205)"
# execute log filter dump
category: event
device: disk
start-line: 1
view-lines: 10
max-checklines: 0
HA member:
log search mode: on-demand
pre-fetch-pages: 2
Filter: (logid 0102043039) or (srcip 192.168.2.5 192.168.2.205)
Oftp search string: (or (or (or srcip==192.168.2.5) (or srcip==192.168.2.205)) (or
logid=="0102043039" not-exact))
```

<!-- page 5387 -->
