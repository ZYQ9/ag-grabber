---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "Log and Report"
title: "Logging to FortiAnalyzer"
pages: [4622, 4634]
---

# Logging to FortiAnalyzer

<!-- page 4622 -->

The following topics provide instructions on logging to FortiAnalyzer:

- FortiAnalyzer log caching on page 4622

- Configuring multiple FortiAnalyzers (or syslog servers) per VDOM on page 4625

- Configuring multiple FortiAnalyzers on a FortiGate in multi-VDOM mode on page 4627

- Switching to an alternate FortiAnalyzer if the main FortiAnalyzer is unavailable on page 4630

## FortiAnalyzer log caching

Reliable logging to FortiAnalyzer prevents lost logs when the connection between FortiOS and FortiAnalyzer is disrupted. When reliable mode is enabled:

**1.** Logs are cached in a FortiOS memory queue. **2.** FortiOS sends logs to FortiAnalyzer, and FortiAnalyzer uses `seq_no` to track received logs. **3.** After FortiOS sends logs to FortiAnalyzer, logs are moved to a confirm queue in FortiOS. **4.** FortiOS periodically queries FortiAnalyzer for the latest `seq_no` of the last log received, and clears logs from the confirm queue up to the `seq_no`. **5.** If the connection between FortiOS and FortiAnalyzer is disrupted, FortiOS resends the logs in the confirm queue to FortiAnalyzer when the connection is reestablished.

FortiAnalyzer 7.2.0 or later is required. FortiAnalyzer Cloud does not support reliable logging.

<!-- page 4623 -->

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

<!-- page 4624 -->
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

<!-- page 4625 -->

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

## Configuring multiple FortiAnalyzers (or syslog servers) per VDOM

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

<!-- page 4626 -->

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

<!-- page 4627 -->
## Configuring multiple FortiAnalyzers on a FortiGate in multi-VDOM mode

This topic shows a sample configuration of multiple FortiAnalyzers on a FortiGate in multi-VDOM mode.

In this example:

- The FortiGate has three VDOMs:

- Root (management VDOM)

- VDOM1

- VDOM2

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

<!-- page 4628 -->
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

<!-- page 4629 -->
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

<!-- page 4630 -->
## Switching to an alternate FortiAnalyzer if the main FortiAnalyzer is unavailable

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

<!-- page 4631 -->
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

The 172.16.200.250 server is currently active and acting as the primary FortiAnalyzer.

<!-- page 4632 -->

**4.** Make the primary FortiAnalyzer server go down. The FortiGate will automatically connect to the alternate FortiAnalyzer server. **5.** Verify the FortiAnalyzer server status information:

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

The 172.16.200.251 server is currently active and acting as the primary FortiAnalyzer. **6.** Restore the connection to the 172.16.200.250 server. The FortiGate will automatically reconnect to this FortiAnalyzer server. **7.** Verify the FortiAnalyzer server status information:

<!-- page 4633 -->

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

The 172.16.200.250 server is currently active and acting as the primary FortiAnalyzer again.

**To manually switch from the primary to alternate FortiAnalyzer (and vice-versa):**

```
# execute log {fortianalyzer | fortianalyzer2 | fortianalyzer3} manual-failover
```

<!-- page 4634 -->
If the primary server is still up, the behavior resulting from running this command is based on the `fallback-to-primary` setting configured in the global FortiAnalyzer log settings.

- If `fallback-to-primary` is enabled (default), running `execute log fortianalyzer manual-failover` will switch to the alternate FortiAnalyzer, but it will switch back to the primary since it is not actually down.

- If `fallback-to-primary` is disabled, running `execute log fortianalyzer manual-failover` will switch to the alternate FortiAnalyzer, and it will not switch back to the primary.
