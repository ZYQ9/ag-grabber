---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Log and Report"
title: "Log devices"
pages: [5387, 5411]
---

# Log devices

<!-- page 5387 -->

A log device is the destination that stores the log messages a FortiGate generates. The FortiGate can send logs to several devices at the same time, and each device can be given its own filters so that different log types and severity levels are directed to different destinations. See Log settings and targets on page 5376 for the settings that apply to all log devices, including log filters and free-style filters.

The FortiGate system memory and local disk are also log devices, and are configured in the same place. Local storage is described in Log settings and targets. The topics in this section cover the remote log devices: FortiAnalyzer, syslog servers, and the Fortinet cloud logging services.

When VDOMs are enabled, remote log devices can be configured globally, per VDOM using override settings, or both. Global settings apply to every VDOM that does not have an override configured. Each remote device type has its own override commands, described in the relevant topic.

The following topics provide information about remote log devices:

- Logging to FortiAnalyzer on page 5387

- Logging to syslog servers on page 5400

- Logging to FortiGate Cloud and FortiAnalyzer Cloud on page 5410

## Logging to FortiAnalyzer

The following topics provide instructions on logging to FortiAnalyzer:

- FortiAnalyzer log caching on page 5387

- Log buffer on FortiGates with an SSD disk on page 5390

- Configuring multiple FortiAnalyzers (or syslog servers) per VDOM on page 5392

- Configuring multiple FortiAnalyzers on a FortiGate in multi-VDOM mode on page 5393

- Switching to an alternate FortiAnalyzer if the main FortiAnalyzer is unavailable on page 5397

### FortiAnalyzer log caching

Reliable logging to FortiAnalyzer prevents lost logs when the connection between FortiOS and FortiAnalyzer is disrupted. When reliable mode is enabled:

**1.** Logs are cached in a FortiOS memory queue. **2.** FortiOS sends logs to FortiAnalyzer, and FortiAnalyzer uses `seq_no` to track received logs. **3.** After FortiOS sends logs to FortiAnalyzer, logs are moved to a confirm queue in FortiOS. **4.** FortiOS periodically queries FortiAnalyzer for the latest `seq_no` of the last log received, and clears logs from the confirm queue up to the `seq_no`. **5.** If the connection between FortiOS and FortiAnalyzer is disrupted, FortiOS resends the logs in the confirm queue to FortiAnalyzer when the connection is reestablished.

FortiAnalyzer 7.2.0 or later is required. FortiAnalyzer Cloud does not support reliable logging.

<!-- page 5388 -->

**To enable reliable mode:**

```
config log fortianalyzer setting
    set reliable enable
end
```

**To view the memory and confirm queues:**

**1.** Verify that log synchronization is enabled for FortiAnalyzer:

```
# diagnose test application fgtlogd 1
vdom-admin=0
mgmt=root
fortilog:
faz: global , enabled
    server=172.16.200.251, realtime=1, ssl=1, state=connected
    server_log_status=Log is allowed.,
    src=, mgmt_name=FGh_Log_root_172.16.200.251, reliable=1, sni_prefix_type=none,
    required_entitlement=none, region=ca-west-1,,
    logsync_enabled:1, logsync_conn_id:65535, seq_no:790
...
```

**2.** When a network disruption disconnects FortiOS from FortiAnalyzer and FortiOS continues to generate logs, the logs are cached in the memory queue.

- View the number of logs in the cache and queue:

```
# diagnose test application fgtlogd 41
cache maximum: 189516595(180MB) objects: 40 used: 27051(0MB) allocated: 29568(0MB)
VDOM:root
Memory queue for: global-faz
    queue:
        num:9 size:6976(0MB) total size:26068(0MB) max:189516595(180MB) logs:28
Confirm queue for: global-faz
    queue:
        num:29 size:19092(0MB) total size:27051(0MB) max:189516595(180MB) logs:7
# diagnose test application fgtlogd 30
VDOM:root
Memory queue for: global-faz
        queue:
                num:9 size:6976(0MB) total size:26068(0MB) max:189516595(180MB)
                        type:3, cat=1, log_count=1, seq_no=0, data len=359 size:435
                        type:3, cat=1, log_count=1, seq_no=0, data len=307 size:383
                        ......
                        type:3, cat=0, log_count=4, seq_no=0, data len=1347 size:1423
                        type:3, cat=4, log_count=1, seq_no=0, data len=653 size:729
                'total log count':28,
                                       'total data len':6292
Confirm queue for: global-faz
        queue:
                num:29 size:19092(0MB) total size:26068(0MB) max:189516595(180MB)
                        type:3, cat=1, log_count=1, seq_no=1, data len=290 size:366
                        type:3, cat=1, log_count=1, seq_no=2, data len=233 size:309
                        ......
                        type:3, cat=0, log_count=1, seq_no=28, data len=524 size:600
                        type:3, cat=1, log_count=1, seq_no=29, data len=307 size:383
                'total log count':76,
                                       'total data len':16888
```

<!-- page 5389 -->
There are nine OFTP items cached to the memory queue, and 29 OFTP items to send from FortiOS to FortiAnalyzer that are waiting for confirmation from FortiAnalyzer.

- Go to *Log & Report > Log Settings* to view the queue in the GUI:

**3.** Re-establish the connection between FortiOS and FortiAnalyzer and confirm that the queue has cleared by checking the `seq_no`, which indicates the latest confirmation log from FortiAnalyzer:

```
# diagnose test application fgtlogd 30
VDOM:root
Memory queue for: global-faz
    queue:
        num:0 size:0(0MB) total size:0(0MB) max:189516595(180MB)
        'total log count':0,
                              'total data len':0
Confirm queue for: global-faz
    queue:
        num:0 size:0(0MB) total size:0(0MB) max:189516595(180MB)
        'total log count':0,
                              'total data len':0
```

The queue has been cleared, meaning that FortiOS received confirmation from FortiAnalyzer and cleared the confirm queue.

<!-- page 5390 -->

```
# diagnose test application fgtlogd 1
vdom-admin=0
mgmt=root
fortilog:
faz: global ,
enabled
        server=172.16.200.251, realtime=1, ssl=1, state=connected
        server_log_status=Log is allowed.,
        src=, mgmt_name=FGh_Log_root_172.16.200.251, reliable=1, sni_prefix_type=none,
        required_entitlement=none, region=ca-west-1,
        logsync_enabled:1, logsync_conn_id:65535, seq_no:67
            status: ver=6, used_disk=0, total_disk=0, global=0, vfid=0 conn_verified=Y
            SNs: last sn update:38 seconds ago.
                Sn list:
               (FAZ-VMTM21000000,age=38s)
            queue: qlen=0.
```

OFTP items with a `seq_no` lower than 67 have been sent to FortiAnalyzer and were confirmed.

### Log buffer on FortiGates with an SSD disk

FortiGates with an SSD disk have a configurable log buffer. When the connection to FortiAnalyzer is unreachable, the FortiGate is able to buffer logs on disk if the memory log buffer is full. The logs queued on the disk buffer can be sent successfully once the connection to FortiAnalyzer is restored.

The queued logs are buffered to the memory first and then disk. If the total buffer is full, new logs will overwrite the old logs.

**To configure the log buffer:**

**1.** Allocate disk space (MB) to temporarily store logs to FortiAnalyzer:

```
config system global
    set faz-disk-buffer-size 200
end
```

**2.** Check the `fgtlogd` statistics. The 200 MB disk buffer has been set, and there are currently no logs buffered in memory or on disk when FortiAnalyzer is reachable:

```
# diagnose test application fgtlogd 41
cache maximum: 19569745(18MB) objects: 0 used: 0(0MB) allocated: 0(0MB)
   VDOM:root
Memory queue for: global-faz
        queue:
                num:0 size:0(0MB) total size:0(0MB) max:15375441(14MB) logs:0
        queue disk total size:0MB, max size:200MB
                total items:0
                        devid:-1-13-0-0
                        buffer path:/var/log/log/qbuf/13.0/0
                        saved size:0MB, lost files: 0
                        save roll:0 restore roll:0
Confirm queue for: global-faz
        queue:
                num:0 size:0(0MB) total size:0(0MB) max:15375441(14MB) logs:0
```

<!-- page 5391 -->
**3.** Disable the connection between the FortiGate and FortiAnalyzer. For example, delete the FortiGate from the FortiAnalyzer authorized device list. Assuming a massive number of logs (~ 300000) are recorded during this downtime, the logs will be queued in the memory buffer first. If the memory buffer is full, then the remaining logs will be queued on the disk buffer. **4.** Recheck the `fgtlogd` statistics. Currently, there are logs buffered in both memory and disk:

```
# diagnose test application fgtlogd 41
cache maximum: 19569745(18MB) objects: 14391 used: 10450754(9MB) allocated: 12089088(11MB)
   VDOM:root
Memory queue for: global-faz
        queue:
                num:14245 size:9306505(8MB) total size:10450754(9MB) max:15375441(14MB)
logs:14245
        queue disk total size:199MB, max size:200MB
                total items:321085
                        devid:-1-13-0-0
                        buffer path:/var/log/log/qbuf/13.0/0
                        saved size:199MB, lost files: 10
                        save roll:60 restore roll:10
Confirm queue for: global-faz
        queue:
                num:0 size:0(0MB) total size:10450754(9MB) max:15375441(14MB) logs:0
```

The overall `fgtlogd` statistics shows the total cached logs is the sum of the logs buffered in memory and on disk:

```
# diagnose test application fgtlogd 4
Queues in all miglogds: cur:1
                               total-so-far:727973
global log dev statistics:
faz=399411, faz_cloud=0, fds_log=399411
faz 0: sent=0, failed=0, cached=335480, dropped=0
Num of REST URLs: 0
```

**5.** Enable the connection between FortiAnalyzer and the FortiGate. **6.** After a while, check the `fgtlogd` statistics to confirm that all buffered logs are being sent to FortiAnalyzer successfully:

```
# diagnose test application fgtlogd 4
Queues in all miglogds: cur:1
                               total-so-far:727973
global log dev statistics:
faz=399411, faz_cloud=0, fds_log=399411
faz 0: sent=335487, failed=0, cached=0, dropped=0
Num of REST URLs: 0
# diagnose test application fgtlogd 41
cache maximum: 19569745(18MB) objects: 0 used: 0(0MB) allocated: 0(0MB)
VDOM:root
Memory queue for: global-faz
        queue:
                num:0 size:0(0MB) total size:0(0MB) max:15375441(14MB) logs:0
        queue disk total size:0MB, max size:200MB
                total items:0
                        devid:-1-13-0-0
                        buffer path:/var/log/log/qbuf/13.0/0
                        saved size:0MB, lost files: 10
                        save roll:60 restore roll:60
Confirm queue for: global-faz
        queue:
                num:0 size:0(0MB) total size:0(0MB) max:15375441(14MB) logs:0
```

<!-- page 5392 -->
### Configuring multiple FortiAnalyzers (or syslog servers) per VDOM

In a VDOM, multiple FortiAnalyzer and syslog servers can be configured as follows:

- Up to three override FortiAnalyzer servers

- Up to four override syslog servers

If the VDOM `faz-override` and/or `syslog-override` setting is enabled or disabled (default) before upgrading, the setting remains the same after upgrading.

If the override setting is disabled, the GUI displays the global FortiAnalyzer1 or syslog1 setting. If the override setting is enabled, the GUI displays the VDOM override FortiAnalyzer1 or syslog1 setting.

You can only use CLI to enable the override to support multiple log servers.

**To enable FortiAnalyzer and syslog server override under VDOM:**

```
config log setting
    set faz-override enable
    set syslog-override enable
end
```

When `faz-override` and/or `syslog-override` is enabled, the following CLI commands are available for configuring VDOM override:

**To configure VDOM override for FortiAnalyzer:**

**1.** Configure the FortiAnalyzer override settings:

```
config log fortianalyzer/fortianalyzer2/fortianalyzer3 override-setting
    set status enable
    set server "123.12.123.123"
    set reliable enable
end
```

**2.** Configure the override filters:

<!-- page 5393 -->

```
config log fortianalyzer/fortianalyzer2/fortianalyzer3 override-filter
    set severity information
    set forward-traffic enable
    set local-traffic enable
    set multicast-traffic enable
    set sniffer-traffic enable
    set anomaly enable
    set voip enable
    set dlp-archive enable
    set dns enable
    set ssh enable
    set ssl enable
end
```

**To configure VDOM override for a syslog server:**

**1.** Configure the syslog override settings:

```
config log syslogd/syslogd2/syslogd3/syslogd4 override-setting
    set status enable
    set server "123.12.123.12"
    set facility local1
end
```

**2.** Configure the override filters:

```
config log syslogd/syslogd2/syslogd3/syslogd4 override-filter
    set severity information
    set forward-traffic enable
    set local-traffic enable
    set multicast-traffic enable
    set sniffer-traffic enable
    set anomaly enable
    set voip enable
    set dns enable
    set ssh enable
    set ssl enable
end
```

### Configuring multiple FortiAnalyzers on a FortiGate in multi-VDOM mode

This topic shows a sample configuration of multiple FortiAnalyzers on a FortiGate in multi-VDOM mode.

In this example:

- The FortiGate has three VDOMs:

- Root (management VDOM)

- VDOM1

- VDOM2

<!-- page 5394 -->

- There are four FortiAnalyzers. These IP addresses are used as examples in the instructions below.

- FAZ1: `172.16.200.55`

- FAZ2: `172.18.60.25`

- FAZ3: `192.168.1.253`

- FAZ4: `192.168.1.254`

- Set up FAZ1 and FAZ2 under global.

- These two collect logs from the root VDOM and VDOM2.

- FAZ1 and FAZ2 must be accessible from management VDOM root.

- Set up FAZ3 and FAZ4 under VDOM1.

- These two collect logs from VDOM1.

- FAZ3 and FAZ4 must be accessible from VDOM1.

**To set up FAZ1 as global FortiAnalyzer 1 from the GUI:**

Prerequisite: FAZ1 must be reachable from the management root VDOM.

**1.** Go to *Global > Log & Report > Log Settings*. **2.** Enable *Send logs to FortiAnalyzer/FortiManager*. **3.** Enter the FortiAnalyzer IP. In this example: `172.16.200.55`. **4.** For *Upload option*, select *Real Time*. **5.** Click *Apply*.

**To set up FAZ2 as global FortiAnalyzer 2 from the CLI:**

Prerequisite: FAZ2 must be reachable from the management root VDOM.

```
config log fortianalyzer2 setting
    set status enable
    set server "172.18.60.25"
    set upload-option realtime
end
```

**To set up FAZ3 and FAZ4 as VDOM1 FortiAnalyzer 1 and FortiAnalyzer 2:**

Prerequisite: FAZ3 and FAZ4 must be reachable from VDOM1.

```
config log setting
   set faz-override enable
end
config log fortianalyzer override-setting
   set status enable
   set server "192.168.1.253"
   set upload-option realtime
end
config log fortianalyzer2 override-setting
   set status enable
   set server "192.168.1.254"
   set upload-option realtime
end
```

<!-- page 5395 -->
### Checking FortiAnalyzer connectivity

**To use the diagnose command to check FortiAnalyzer connectivity:**

**1.** Check the global FortiAnalyzer status:

```
FGTA(global) # diagnose test application fgtlogd 1
vdom-admin=1
mgmt=root
faz: global , enabled
        server=172.16.200.55, realtime=1, ssl=1, state=connected
        server_log_status=Log is allowed.,
        src=, mgmt_name=FGh_Log_root_172.16.200.55, reliable=0, sni_prefix_type=none,
        required_entitlement=none, region=ca-west-1,
        logsync_enabled:1, logsync_conn_id:65535, seq_no:0
                status: ver=6, used_disk=0, total_disk=0, global=0, vfid=0 conn_verified=Y
                SNs: last sn update:383 seconds ago.
                        Sn list:
                        (FAZ-VMTM2200****,age=383s)
                queue: qlen=0.
filter: severity=6, sz_exclude_list=0
         traffic virus webfilter ips emailfilter anomaly voip dlp app-ctrl waf dns ssh ssl
file-filter icap sctp-filter
subcategory:
        traffic: forward local multicast sniffer ztna
        anomaly:all subcategories are enabled.
        server: global, id=0, ready=1, name=172.16.200.55 addr=172.16.200.55:514
        oftp-state=connected
faz2: global , enabled
        server=172.18.60.25, realtime=3, ssl=1, state=connected
        server_log_status=Log is allowed.,
        src=, mgmt_name=FGh_Log_root_172.18.60.25, reliable=0, sni_prefix_type=none,
        required_entitlement=none, region=ca-west-1,
        logsync_enabled:1, logsync_conn_id:131071, seq_no:0
                status: ver=6, used_disk=0, total_disk=0, global=0, vfid=0 conn_verified=Y
                SNs: last sn update:383 seconds ago.
                        Sn list:
                        (FAZ-VMTM2201****,age=383s)
                queue: qlen=0.
filter: severity=6, sz_exclude_list=0
         traffic virus webfilter ips emailfilter anomaly voip dlp app-ctrl waf dns ssh ssl
file-filter icap sctp-filter
subcategory:
        traffic: forward local multicast sniffer ztna
        anomaly:all subcategories are enabled.
        server: global, id=1, ready=1, name=172.18.60.25 addr=172.18.60.25:514
        oftp-state=connected
```

<!-- page 5396 -->
**2.** Check the VDOM1 override FortiAnalyzer status:

```
FGTA(global) # diagnose test application fgtlogd 3101
vdom VDOM1: id=3
event filter:
         event
system vpn user router wireless wanopt endpoint ha security-rating fortiextender connector
sdwan cifs-auth-fail switch-controller rest-api webproxy
faz: vdom, enabled, override
        server=192.168.1.253, realtime=3, ssl=1, state=connected
        server_log_status=Log is allowed.,
        src=, mgmt_name=FGh_Log_VDOM1_192.168.1.253, reliable=0, sni_prefix_type=none,
        required_entitlement=none, region=ca-west-1,
        logsync_enabled:1, logsync_conn_id:3, seq_no:0
                status: ver=6, used_disk=0, total_disk=0, global=0, vfid=0 conn_verified=Y
                SNs: last sn update:16 seconds ago.
                        Sn list:
                        (FAZ-VMTM2200****,age=16s)
                queue: qlen=0.
filter: severity=6, sz_exclude_list=0
         traffic virus webfilter ips emailfilter anomaly voip dlp app-ctrl waf dns ssh ssl
file-filter icap sctp-filter
subcategory:
        traffic: forward local multicast sniffer ztna
        anomaly:all subcategories are enabled.
        server: vdom, id=0, ready=1, name=192.168.1.253 addr=192.168.1.253:514
        oftp-state=connected
faz2: vdom, enabled, override
        server=192.168.1.254, realtime=3, ssl=1, state=connected
        server_log_status=Log is allowed.,
        src=, mgmt_name=FGh_Log_VDOM1_192.168.1.254, reliable=0, sni_prefix_type=none,
        required_entitlement=none, region=ca-west-1,
        logsync_enabled:1, logsync_conn_id:65539, seq_no:0
                status: ver=6, used_disk=0, total_disk=0, global=0, vfid=0 conn_verified=Y
                SNs: last sn update:16 seconds ago.
                        Sn list:
                        (FAZ-VMTM2201****,age=16s)
                queue: qlen=0.
filter: severity=6, sz_exclude_list=0
         traffic virus webfilter ips emailfilter anomaly voip dlp app-ctrl waf dns ssh ssl
file-filter icap sctp-filter
subcategory:
        traffic: forward local multicast sniffer ztna
        anomaly:all subcategories are enabled.
        server: vdom, id=1, ready=1, name=192.168.1.254 addr=192.168.1.254:514
        oftp-state=connected
faz3: vdom, disabled, override
```

<!-- page 5397 -->
### Switching to an alternate FortiAnalyzer if the main FortiAnalyzer is unavailable

FortiOS supports switching to an alternate FortiAnalyzer if the main FortiAnalyzer is unavailable. Once the connectivity is restored, it will automatically fall back to the primary FortiAnalyzer.

The FortiAnalyzer units are required to operate in geo-redundant HA mode. See Geo-redundant HA for more information.

This feature can be used in multi-VDOM mode when FortiAnalyzer override settings are configured.

**To configure switching to an alternate FortiAnalyzer when the main FortiAnalyzer is unavailable:**

**1.** Ensure the FortiAnalyzer units are operating in geo-redundant HA mode. See Geo-redundant HA for more information. **2.** Configure primary and alternate FortiAnalyzer servers:

```
config log fortianalyzer setting
    set status enable
    set server "172.16.200.250"
    set alt-server "172.16.200.251"
    set fallback-to-primary enable
    set serial "FAZ-VMTM22000000" "FAZ-VMTM23000003"
end
```

**3.** Verify the primary and alternate FortiAnalyzer server IPs:

```
# diagnose test application fgtlogd 1
vdom-admin=1
mgmt=vdom1
fortilog:
faz: global , enabled
        server=172.16.200.250, alt-server=172.16.200.251, active-server=172.16.200.250,
realtime=3, ssl=1, state=connected
        server_log_status=Log is allowed.,
        src=, mgmt_name=FGh_Log_vdom1_172.16.200.250, reliable=0, sni_prefix_type=none,
        required_entitlement=none, region=ca-west-1,
        logsync_enabled:1, logsync_conn_id:65535, seq_no:0
        disconnect_jiffies:0
                status: ver=6, used_disk=0, total_disk=0, global=0, vfid=0 conn_verified=Y
                SNs: last sn update:11 seconds ago.
                        Sn list:
                        (FAZ-VMTM22000000,age=11s)
                                                       (FAZ-VMTM23000003,age=12s)
                queue: qlen=0.
filter: severity=6, sz_exclude_list=0
         traffic virus webfilter ips emailfilter anomaly voip dlp app-ctrl waf dns ssh ssl
file-filter icap sctp-filter virtual-patch
subcategory:
        traffic: forward local multicast sniffer ztna
        virus:all subcategories are enabled.
        webfilter:all subcategories are enabled.
        ips:all subcategories are enabled.
        emailfilter:all subcategories are enabled.
        anomaly:all subcategories are enabled.
        voip:all subcategories are enabled.
        dlp:all subcategories are enabled.
        app-ctrl:all subcategories are enabled.
        waf:all subcategories are enabled.
        dns:all subcategories are enabled.
        ssh:all subcategories are enabled.
        ssl:all subcategories are enabled.
        file-filter:all subcategories are enabled.
        icap:all subcategories are enabled.
        sctp-filter:all subcategories are enabled.
        virtual-patch:all subcategories are enabled.
        server: global, id=0, ready=1, name=172.16.200.250 addr=172.16.200.250:514
        oftp-state=connected
        primary oftp status:null
        probe oftp status:null, 442
```

<!-- page 5398 -->
The 172.16.200.250 server is currently active and acting as the primary FortiAnalyzer. **4.** Make the primary FortiAnalyzer server go down. The FortiGate will automatically connect to the alternate FortiAnalyzer server. **5.** Verify the FortiAnalyzer server status information:

```
# diagnose
            test application fgtlogd 1
vdom-admin=1
mgmt=vdom1
fortilog:
faz: global , enabled
        server=172.16.200.250, alt-server=172.16.200.251, active-server=172.16.200.251,
realtime=3, ssl=1, state=connected
        server_log_status=Log is allowed.,
        src=, mgmt_name=FGh_Log_vdom1_172.16.200.250, reliable=0, sni_prefix_type=none,
        required_entitlement=none, region=ca-west-1,
        logsync_enabled:1, logsync_conn_id:65535, seq_no:0
        disconnect_jiffies:0
                status: ver=6, used_disk=0, total_disk=0, global=0, vfid=0 conn_verified=Y
                SNs: last sn update:30 seconds ago.
                        Sn list:
                        (FAZ-VMTM22000000,age=30s)
                                                       (FAZ-VMTM23000003,age=31s)
                queue: qlen=0.
filter: severity=6, sz_exclude_list=0
         traffic virus webfilter ips emailfilter anomaly voip dlp app-ctrl waf dns ssh ssl
file-filter icap sctp-filter virtual-patch
subcategory:
        traffic: forward local multicast sniffer ztna
        virus:all subcategories are enabled.
        webfilter:all subcategories are enabled.
        ips:all subcategories are enabled.
        emailfilter:all subcategories are enabled.
        anomaly:all subcategories are enabled.
        voip:all subcategories are enabled.
        dlp:all subcategories are enabled.
        app-ctrl:all subcategories are enabled.
        waf:all subcategories are enabled.
        dns:all subcategories are enabled.
        ssh:all subcategories are enabled.
        ssl:all subcategories are enabled.
        file-filter:all subcategories are enabled.
        icap:all subcategories are enabled.
        sctp-filter:all subcategories are enabled.
        virtual-patch:all subcategories are enabled.
        server: global, id=0, ready=1, name=172.16.200.250 addr=172.16.200.250:514
        oftp-state=connected
        probe oftp status:null, 38
```

<!-- page 5399 -->
The 172.16.200.251 server is currently active and acting as the primary FortiAnalyzer. **6.** Restore the connection to the 172.16.200.250 server. The FortiGate will automatically reconnect to this FortiAnalyzer server. **7.** Verify the FortiAnalyzer server status information:

```
# diagnose test application fgtlogd 1
vdom-admin=1
mgmt=vdom1
fortilog:
faz: global , enabled
        server=172.16.200.250, alt-server=172.16.200.251, active-server=172.16.200.250,
realtime=3, ssl=1, state=connected
        server_log_status=Log is allowed.,
        src=, mgmt_name=FGh_Log_vdom1_172.16.200.250, reliable=0, sni_prefix_type=none,
        required_entitlement=none, region=ca-west-1,
        logsync_enabled:1, logsync_conn_id:65535, seq_no:0
        disconnect_jiffies:0
                status: ver=6, used_disk=0, total_disk=0, global=0, vfid=0 conn_verified=Y
                SNs: last sn update:11 seconds ago.
                        Sn list:
                        (FAZ-VMTM22000000,age=58s)
                                                       (FAZ-VMTM23000003,age=59s)
                queue: qlen=0.
filter: severity=6, sz_exclude_list=0
         traffic virus webfilter ips emailfilter anomaly voip dlp app-ctrl waf dns ssh ssl
file-filter icap sctp-filter virtual-patch
subcategory:
        traffic: forward local multicast sniffer ztna
        virus:all subcategories are enabled.
        webfilter:all subcategories are enabled.
        ips:all subcategories are enabled.
        emailfilter:all subcategories are enabled.
        anomaly:all subcategories are enabled.
        voip:all subcategories are enabled.
        dlp:all subcategories are enabled.
        app-ctrl:all subcategories are enabled.
        waf:all subcategories are enabled.
        dns:all subcategories are enabled.
        ssh:all subcategories are enabled.
        ssl:all subcategories are enabled.
        file-filter:all subcategories are enabled.
        icap:all subcategories are enabled.
        sctp-filter:all subcategories are enabled.
        virtual-patch:all subcategories are enabled.
        server: global, id=0, ready=1, name=172.16.200.250 addr=172.16.200.250:514
        oftp-state=connected
        primary oftp status:null
        probe oftp status:null, 530
```

<!-- page 5400 -->
The 172.16.200.250 server is currently active and acting as the primary FortiAnalyzer again.

**To manually switch from the primary to alternate FortiAnalyzer (and vice-versa):**

```
# execute log {fortianalyzer | fortianalyzer2 | fortianalyzer3} manual-failover
```

If the primary server is still up, the behavior resulting from running this command is based on the `fallback-to-primary` setting configured in the global FortiAnalyzer log settings.

- If `fallback-to-primary` is enabled (default), running `execute log fortianalyzer manual-failover` will switch to the alternate FortiAnalyzer, but it will switch back to the primary since it is not actually down.

- If `fallback-to-primary` is disabled, running `execute log fortianalyzer manual-failover` will switch to the alternate FortiAnalyzer, and it will not switch back to the primary.

## Logging to syslog servers

A FortiGate can send log messages to external syslog servers, which is the usual way to feed logs into a SIEM or a third-party log management platform. Up to four syslog servers can be configured, using the `config log` `syslogd`, `config log syslogd2`, `config log syslogd3`, and `config log syslogd4` commands. The same commands are used to send logs to FortiSIEM. See Log settings and targets on page 5376 for the base configuration.

<!-- page 5401 -->

Each syslog server is configured independently and has its own settings, filters, and log format. The `set format` option accepts `default`, `csv`, `cef`, `rfc5424`, `json`, and `custom`, so different servers can receive the same events in whichever format their collector expects. Setting `format` to `custom` lets you define exactly which fields are sent and how they are named, which is covered in Customizing log formats for syslog servers on page 5405.

Log filters determine which messages reach each server. Filters can be set by severity level and log type using `config log syslogd filter`, and narrowed further with free-style filters that match on individual log fields. See Log settings and targets for log filters and Configuring and debugging the free-style filter on page 5385 for field-level filtering.

When VDOMs are enabled, syslog servers configured globally apply to every VDOM that has no override. Enabling `syslog-override` under `config log setting` allows a VDOM to define its own syslog servers instead, and controls whether those logs are sourced from the management VDOM or from the VDOM itself. See Configuring multiple FortiAnalyzers (or syslog servers) per VDOM on page 5392 and Configuring syslog overrides for VDOMs on page 5401.

Syslog messages that the FortiGate fails to send are counted in the log device statistics and can be polled over SNMP. See SNMP OID for logs that failed to send on page 5495.

The following topics provide information about logging to syslog servers:

- Configuring syslog overrides for VDOMs on page 5401

- Customizing log formats for syslog servers on page 5405

### Configuring syslog overrides for VDOMs

Logs can be sent from non-management VDOMs to both global and VDOM-override syslog servers.

```
config log syslogd override-setting
    set use-management-vdom {enable | disable}
end
```

| **Command** | **Description** |
|---|---|
| `use-management-vdom {enable` `\| disable}` | Enable/disable use of management VDOM as source VDOM for logs sent to syslog server. • `enable`: Send logs through the management VDOM. • `disable`: Do not send logs through the management VDOM. |

When `use-management-vdom` is enabled under non-management VDOM, only the management VDOM is used to forward logs to configured syslog servers. Non-management VDOM override syslog servers must be reachable through the management VDOM.

### Example

This example covers the following scenarios:

- Non-management VDOM with use-management-vdom disabled on page 5402

- Non-management VDOM with use-management-vdom enabled on page 5402

<!-- page 5402 -->

- Non-management VDOM with mix of use-management-vdom enabled and disabled on page 5403

All scenarios use the following IP addresses:

- Global syslog server: 10.6.30.22

- Root VDOM gateway: 192.168.5.254

- Management VDOM (vdom1) gateway: 172.16.200.254

**Non-management VDOM with use-management-vdom disabled**

In this example, a global syslog server is enabled. For the root VDOM, an override syslog server is enabled with `use-management-vdom` disabled. For the management VDOM, an override syslog server is enabled. With this configuration, logs are sent to the following locations:

- All VDOMs, except the root and management VDOMs, send logs to the global syslog server (10.6.30.22).

- The root VDOM sends logs to its override syslog server at 192.168.5.44.

- The management VDOM sends logs to its override syslog server at 172.16.200.55.

**To configure syslog servers:**

**1.** Enable the global syslog server:

```
config log syslogd setting
    set status enable
    set server "10.6.30.22"
    set facility local6
end
```

**2.** For the root VDOM, enable an override syslog server and disable `use-management-vdom`:

```
config log syslogd override-setting
    set status enable
    set server "192.168.5.44"
    set use-management-vdom disable
    set facility local6
end
```

**3.** For the management VDOM (vdom1), enable an override syslog server:

```
config log syslogd override-setting
    set status enable
    set server "172.16.200.55"
    set facility local6
end
```

**Non-management VDOM with use-management-vdom enabled**

In this example, a global syslog server is enabled. For the root VDOM, an override syslog server and `use-management-vdom` are enabled. For the management VDOM, two override syslog servers are enabled. With this configuration, logs are sent to the following locations:

<!-- page 5403 -->

- All VDOMs, except root and management VDOMs, send logs to the global syslog server (10.6.30.22).

- The root VDOM cannot send logs to syslog servers because the servers are not reachable through the management VDOM. To send logs to 192.168.5.44, set *use-management-vdom* to *disable* for the root VDOM. Alternately, configure the root VDOM to use an override syslog server that is reachable through the management VDOM.

- The management VDOM sends logs to the override syslog server at 172.16.200.55.

**To configure syslog servers:**

**1.** Enable the global syslog server:

```
config log syslogd setting
    set status enable
    set server "10.6.30.22"
    set facility local6
end
```

**2.** For the root VDOM, enable an override syslog server and enable `use-management-vdom`:

```
config log syslogd override-setting
    set status enable
    set server "192.168.5.44"
    set use-management-vdom enable
    set facility local6
end
```

**3.** For the management VDOM, enable an override syslog server:

```
config log syslogd override-setting
    set status enable
    set server "172.16.200.55"
    set facility local6
end
```

**Non-management VDOM with mix of use-management-vdom enabled and disabled**

In this example, a global syslog server is enabled. For the root VDOM, three override syslog servers are enabled with a mix of `use-management-vdom` set to `enabled` and `disabled`. For the management VDOM, an override syslog server is enabled. With this configuration, logs are sent from non-management VDOMs to both global and VDOM-override syslog servers. The logs are sent to the following locations:

- All VDOMs, except the root and management VDOMs, send logs to the global syslog server (10.6.30.22).

- The root VDOM sends logs to the following syslog servers:

- For syslogd, logs are sent to the root VDOM override server at 192.168.5.44 because `use-management-vdom` is disabled.

- For syslogd2, logs are sent through the management VDOM to the root VDOM override server at 172.16.200.55 and to the syslog server reachable by the management VDOM because `use-management-vdom` is enabled.

- For syslogd3, logs are sent through the management VDOM to the root VDOM override syslog server at 10.6.30.22 and to the syslog server reachable by the management VDOM because `use-management-`

<!-- page 5404 -->

`vdom` is enabled.

- The management VDOM (vdom1) sends logs to the override syslog server at 172.16.200.55.

**To configure syslog servers:**

**1.** Enable the global syslog server:

```
config log syslogd setting
    set status enable
    set server "10.6.30.22"
    set facility local6
end
```

**2.** For root, configure three override syslog servers: **a.** For syslogd, enable an override syslog server and disable `use-management-vdom`:

```
config log syslogd override-setting
    set status enable
    set server "192.168.5.44"
    set use-management-vdom disable
    set facility local6
end
```

**b.** For syslog2, enable an override syslog server and enable `use-management-vdom`:

```
config log syslogd2 override-setting
    set status enable
    set server "172.16.200.55"
    set use-management-vdom enable
    set facility local6
end
```

**c.** For syslog3, enable an override syslog server and enable `use-management-vdom`:

```
config log syslogd3 override-setting
    set status enable
    set server "10.6.30.22"
    set use-management-vdom enable
end
```

**3.** For the management VDOM, configure an override syslog server:

```
config log syslogd override-setting
    set status enable
    set server "172.16.200.55"
    set facility local6
end
```

<!-- page 5405 -->
### Customizing log formats for syslog servers

You can configure and send custom log formats to syslog servers using custom-format and log-template configurations, allowing you to tailor syslog output to match the exact requirements of your external logging system.

Use the feature by:

**1.** Configuring the custom log format.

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

**2.** Configuring the syslog logging devices to use the custom log format.

```
config log syslogd setting
    set status enable
    set server <syslog_IP>
    set format {default | csv | cef | rfc5424 | json |custom}
    set custom-log-format <string>
en
```

Custom log formats can also be configured for syslogd2, syslogd3, and syslogd-override under multi-VDOM:

- For syslogd2 and syslogd3 and the `config log syslogd2 setting`/`config log syslogd3 setting` commands, set `format` to `custom`, and select the log format.

- For syslogd override under vdom, enable `syslog-override` under `config log setting`. Then set `format` as `custom`, and select log format under `config  log syslogd override-setting`.

This topic includes the following examples:

- Example 1: exclude fields on page 5405

- Example 2: configure specific categories, subtypes, and fields on page 5407

- Example 3: include UTM-related fields in traffic logs on page 5408

- Example 4: use wildcard syntax on page 5409

### Example 1: exclude fields

In this example, logs sent from FortiGate to a syslog server are customized as follows:

<!-- page 5406 -->

- The percentage (`%`) character indicates empty values in the logs.

- The “date”, “eventtime”, “time” and “tz” fields are excluded from the logs.

**To customize logs for syslog servers:**

**1.** Set the custom log format: The `empty-value-indicator` can be a single character symbol, such as `%`.

```
config log custom-format
    edit “test”
        set empty-value-indicator  “%”
        set field-exclusion-list  "date" "eventtime" "time" "tz"
    end
end
```

**2.** Set the log template:

```
config log syslogd setting
    set status enable
    set server "172.16.200.55"
    set  facility local6
    set format custom
    set custom-log-format “test”
end
```

**3.** Send logs to a syslog server. Logs received by the syslog server exclude “date”, “eventtime”, “time”, and “tz” fields.

- Traffic log example:

```
Feb
     3 10:03:31 172.16.200.2 devname=FGT-B-LOG devid=FG201FT920901892
                                                                      logid="0006000026"
type="traffic" subtype="http-transaction" level="notice" vd="vdom1" srcip=10.1.100.22
srcport=33012 dstip=172.16.200.55 dstport=80 sessionid=100663312 transid=100663315
action="accept" policyid=1 policytype="proxy-policy" poluuid="e66b90f6-008d-51f1-e5f4-
799c5495850b" url="http://172.16.200.55/" agent="curl/7.68.0" appcat="unscanned"
duration=0 reqlength=127 resplength=1145 rcvdbyte=1145 sentbyte=127 scheme="http"
hostname="172.16.200.55" resptype="normal" httpmethod="GET" statuscode="200"
reqtime=1770134611 resptime=1770134611 respfinishtime=1770134611
```

- UTM log example:

```
Feb
     2 15:31:47 172.16.200.2 devname=FGT-B-LOG devid=FG201FT920901892
                                                                      logid="0211008192"
type="utm" subtype="virus" eventtype="infected" level="warning" vd="vdom1" policyid=1
poluuid="2a0da664-90c8-51ef-c42e-31dd5cc56aea" policytype="policy" msg="File is infected."
action="blocked" service="HTTP" sessionid=1009 srcip=10.1.100.22 dstip=172.16.200.55
srcport=56586 dstport=80 srccountry="Reserved" dstcountry="Reserved" srcintf="port1"
srcintfrole="undefined" dstintf="port2" dstintfrole="undefined" srcuuid="85bf1200-90ae-
51ef-7a00-759244bb35e4" dstuuid="85bf1200-90ae-51ef-7a00-759244bb35e4" proto=6
direction="incoming" filename="eicar.com" checksum="6851cf3c" quarskip="No-skip"
virus="EICAR_TEST_FILE" viruscat="Virus" dtype="cached" itype="infected"
ref="https://fortiguard.com/encyclopedia/virus/2172" virusid=2172
url="http://172.16.200.55/virus/eicar.com" profile="av-test" agent="curl/7.68.0"
httpmethod="GET"
analyticscksum="275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f"
analyticssubmit="false" crscore=50 craction=2 crlevel="critical"
```

<!-- page 5407 -->
- Event log example:

```
Feb
     2 15:31:41 172.16.200.2 devname=FGT-B-LOG devid=FG201FT920901892
                                                                      logid="0100020025"
type="event" subtype="system" level="notice" vd="vdom1" logdesc="Report generated
successfully" msg="Report generation succeeded for layout:default."
file="/var/log/log/vdom1/report/generated/On-Demand-default-2026-02-02-123140/default.pdf"
filesize=272974 datarange="01-Feb-2026 12:00 To 02-Feb-2026 11:59" reporttype="On-demand"
processtime=0"
```

### Example 2: configure specific categories, subtypes, and fields

In this example, logs sent from FortiGate to a syslog server are customized as follows:

- The percentage (`%`) character indicates empty values in the logs.

- A log type category (`event`), subtype (`system`), and specific fields are configured for the logs.

FortiGate only sends logs for this category and subtype with the configured fields to the syslog server. This feature is supported for all categories.

**To customize logs for syslog servers:**

**1.** Configure a custom log format:

```
config log custom-format
    edit “test”
        set empty-value-indicator "%"
            config log-templates
                edit "1"
                   set category event
                   set subtypes "system"
                   set template “eve_type=$(subtype) eve_msg=$(msg) eve_vdom=$(vd) eve_
level=$(level) eve_status=$(status) eve_profile=$(profile)”
                next
            end
        next
    end
end
```

**2.** Set the log template:

```
config log syslogd setting
    set status enable
    set server "172.16.200.55"
    set  facility local6
    set format custom
    set custom-log-format “test”
end
```

**3.** Send logs to a syslog server.

<!-- page 5408 -->

Logs received by the syslog server only include logs configured in template, and fields with empty value display `%`.

```
Feb  2 16:00:55 172.16.200.2 eve_type="system" eve_msg="Administrator admin login failed from
https(10.6.30.254) because of invalid password" eve_vdom="vdom1" eve_level="alert" eve_
status="failed" eve_profile=%
Feb  2 16:01:12 172.16.200.2 eve_type="system" eve_msg="Edit system.global " eve_vdom="vdom1"
eve_level="information" eve_status=% eve_profile=%
```

### Example 3: include UTM-related fields in traffic logs

This example demonstrates how to include UTM-related fields in traffic logs. This feature is only available for traffic logs.

In this example, `category` is set to `traffic`, `subtype` is set to `forward`, and specific fields are configured for the logs FortiGate sends to a syslog server.

When a UTM field does not exist for the category, the `invalid log field name` error is displayed.

**To customize logs for syslog servers:**

**1.** Configure a custom log format:

```
config log custom-format
    edit "test"
        set empty-value-indicator ' '
        config log-templates
            edit "1"
                set category traffic
                set subtypes "forward"
                set template "type=$(type) subtype=$(subtype) http_status_code=$(statuscode)
url=$(virus.url) virus=$(virus.virus) agent=$(virus.agent) profile=$(virus.profile)"
            next
        end
    next
end
```

**2.** Set the log template:

```
config log syslogd setting
    set status enable
    set server "172.16.200.55"
    set  facility local6
    set format custom
    set custom-log-format “test”
end
```

**3.** Send logs to a syslog server. Logs received by the syslog server include selected traffic and UTM log fields.

<!-- page 5409 -->

```
Feb
     3 11:44:07 172.16.200.2 type="traffic" subtype="forward" http_status_code=
url="http://172.16.200.55/virus/eicar.com" virus="EICAR_TEST_FILE" agent="curl/7.68.0"
profile="av-test"
```

### Example 4: use wildcard syntax

This example demonstrates how to include `WILDCARD_SYNTAX: $(*)` in the template. Note:

- `$(*)` will be replaced by default-format log content.

- You can append additional UTM fields with the `WILDCARD_SYNTAX`.

- `$(*)` behaves like regular field in custom-format.log-templates and can include both prefixes and postfixes.

- Each template can only have one `WILDCARD_SYNTAX $(*)`. An error is displayed when more than one `$(*)` are used in the template.

**To customize logs for syslog servers:**

**1.** Configure a custom log format: When the custom log format has `exclusion-list` set, and the template is set for a specific category, then the template overrides the `exclusion-list` for the category.

```
config log custom-format
    edit "test"
        set field-exclusion-list "date" "eventtime" "time" "tz"
        set empty-value-indicator "%"
        config log-templates
            edit "1"
                set category traffic
                set subtypes "forward"
                set template "url=$(virus.url) virus=$(virus.virus) http_status_
code=$(statuscode) $(*) agent=$(virus.agent) profile=$(virus.profile)"
            next
        end
    next
end
```

**2.** Set the log template:

```
config log syslogd setting
    set status enable
    set server "172.16.200.55"
    set  facility local6
    set format custom
    set custom-log-format “test”
end
```

**3.** Send logs to a syslog server. Logs received by the syslog server includes all traffic log fields with selected UTM log fields.

```
Feb
     3 09:27:45 172.16.200.2 date=2026-02-03 time=09:27:45 devname=FGT-B-LOG
devid=FG201FT920901892 url="http://172.16.200.55/virus/eicar.com" virus="EICAR_TEST_FILE"
http_status_code=% eventtime=1770139665020444596 tz="-0800" logid="0000000013" type="traffic"
subtype="forward" level="notice" vd="vdom1" srcip=10.1.100.22 srcname="10.1.100.22"
srcport=40028 srcintf="port1" srcintfrole="undefined" dstip=172.16.200.55
dstname="172.16.200.55" dstport=80 dstintf="port2" dstintfrole="undefined"
srccountry="Reserved" dstcountry="Reserved" sessionid=5120 proto=6 action="close" policyid=1
policytype="policy" poluuid="2a0da664-90c8-51ef-c42e-31dd5cc56aea" policyname="B-out"
service="HTTP" trandisp="snat" transip=172.16.200.2 transport=40028 appcat="unscanned"
duration=30 sentbyte=1784 rcvdbyte=1242 sentpkt=31 rcvdpkt=6 utmaction="block" countav=1
crscore=50 craction=2 agent="curl/7.68.0" profile="av-test"
```

<!-- page 5410 -->
## Logging to FortiGate Cloud and FortiAnalyzer Cloud

FortiGate Cloud and FortiAnalyzer Cloud are Fortinet-hosted log devices. They store log messages off the FortiGate without requiring a FortiAnalyzer appliance or a self-managed syslog collector, and they appear as selectable log sources in the log viewer and on the *Reports* page alongside Memory, Disk, and FortiAnalyzer.

Both services are configured as remote log devices and are subject to the same log filters and severity settings as any other destination. See Log settings and targets on page 5376 for the settings that apply to all log devices.

### Configuring cloud logging

Logging to the Fortinet cloud service is enabled with the following command:

```
config log fortiguard setting
    set status enable
    set source-ip <source IP used to connect FortiCloud>
end
```

Log filters for the cloud log device are configured separately, in the same way as filters for FortiAnalyzer and syslog servers. See Log settings and targets.

### Limitations

- FortiAnalyzer Cloud does not support reliable logging. Reliable mode caches logs in a memory queue and resends them after a connection loss; this applies to FortiAnalyzer only. See FortiAnalyzer log caching on page 5387.

- Forward traffic logs retrieved from FortiGate Cloud do not contain the `utmref` field. Because that field populates the security event data, the summary panel in *Log Details* always reports that no security events were found when the log source is FortiGate Cloud. See Forward Traffic log page on page 5414.

### Viewing cloud logs and reports

Logs sourced from FortiGate Cloud and FortiAnalyzer Cloud use the same time frame options as FortiView: *5* *minutes*, *1 hour*, *24 hours*, or *7 days*. See Viewing event logs on page 5411.

<!-- page 5411 -->

Reports generated by FortiGate Cloud can be viewed and downloaded from the *FortiGate Cloud* tab on the *Reports* page, and the FortiGate Cloud portal can be launched from the same tab. See Reports page on page 5426.

CLI audit logs can also be uploaded to FortiGate Cloud. See Logs for the execution of CLI commands on page 5453.

### Troubleshooting

To check the connection status between the FortiGate and FortiGate Cloud, including the home and alternative log server addresses, the OFTP state, and the log quota:

```
# diagnose test application fgtlogd 20
```

For the full output and additional log diagnostics, see Log-related diagnostic commands on page 5487.
