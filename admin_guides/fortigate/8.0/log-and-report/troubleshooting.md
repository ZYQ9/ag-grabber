---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Log and Report"
title: "Troubleshooting"
pages: [5487, 5505]
---

# Troubleshooting

<!-- page 5487 -->

The following topics provide information about troubleshooting logging and reporting:

- Log-related diagnostic commands on page 5487

- Backing up log files or dumping log messages on page 5493

- SNMP OID for logs that failed to send on page 5495

- Logging for tunnel down on page 5498

## Log-related diagnostic commands

This topic contains examples of commonly used log-related diagnostic commands. Local logging is handled by the locallogd daemon, and remote logging is handled by the fgtlogd daemon.

### Log search debugging

The `diagnose debug application miglogd 0x1000` command is used is to show log filter strings used by the log search backend. It also shows which log files are searched.

**To run log search debugging:**

```
# diagnose debug application miglogd 0x1000
Debug messages will be on for 28 minutes.
# diagnose debug enable
# Files to be searched:
file_no=65422, start line=0, end_line=805
file_no=65423, start line=0, end_line=221
session ID=2, total logs=1028
back ground search. process ID=2913, session_id=2
 start line=1 view line=10 pre-fetch-pages=2
back ground search. next log file roll number is: 65422
ID=2, total=1028, checked=806, found=806
on-demand back ground search exit. process ID=2913, session_id=2, status=process_on-demand_pending
```

### Log filtering

The `execute log filter` command can be used to define and display specific log messages based on the parameters entered.

<!-- page 5488 -->

**To display all login system event logs:**

```
# execute log filter device disk
# execute log filter category event
# execute log filter field action login
# execute log display
Files to be searched:
file_no=65523, start line=0, end_line=237
file_no=65524, start line=0, end_line=429
file_no=65525, start line=0, end_line=411
file_no=65526, start line=0, end_line=381
file_no=65527, start line=0, end_line=395
file_no=65528, start line=0, end_line=458
file_no=65529, start line=0, end_line=604
file_no=65530, start line=0, end_line=389
file_no=65531, start line=0, end_line=384
session ID=1, total logs=3697
back ground search. process ID=26240, session_id=1
 start line=1
               view line=10
( action "login" )
ID=1, total=3697, checked=238, found=5
ID=1, total=3697, checked=668, found=13
ID=1, total=3697, checked=1080, found=23
ID=1, total=3697, checked=1462, found=23
ID=1, total=3697, checked=1858, found=23
ID=1, total=3697, checked=2317, found=54
ID=1, total=3697, checked=2922, found=106
ID=1, total=3697, checked=3312, found=111
ID=1, total=3697, checked=3697, found=114
```

### Checking the FortiGate to FortiAnalyzer connection

**To check the FortiGate to FortiAnalyzer connection status:**

```
# diagnose test application fgtlogd 1
faz: global , enabled
        server=172.16.200.251, realtime=3, ssl=1, state=connected
        server_log_status=Log is allowed.,
        src=, mgmt_name=FGh_Log_vdom1_172.16.200.251, reliable=0, sni_prefix_type=none,
        required_entitlement=none, region=ca-west-1,
        logsync_enabled:1, logsync_conn_id:65535, seq_no:0
                status: ver=6, used_disk=0, total_disk=0, global=0, vfid=0 conn_verified=Y
                SNs: last sn update:56 seconds ago.
                        Sn list:
                        (FAZ-VMTM2200****,age=56s)
                queue: qlen=0.
filter: severity=6, sz_exclude_list=0
         traffic virus webfilter ips emailfilter anomaly voip dlp app-ctrl waf dns ssh ssl file-
filter icap sctp-f
ilter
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
        server: global, id=0, ready=1, name=172.16.200.251 addr=172.16.200.251:514
        oftp-state=connected
```

<!-- page 5489 -->
**To collect debug information when FortiAnalyzer is enabled:**

```
# diagnose debug application fgtlogd 0x100
# <2026> __fgtlog_parse_featset()-1680: No featset data in login packet,init the device with
default value
<2026> __on_connect()-1620: oftp is ready.
<2026> __on_connect()-1621: status connected for global-faz.
<2026> _check_oftp_certificate()-206: checking sn:FAZVMSTM2200**** vs cert sn:FAZVMSTM2200****
<2026> _check_oftp_certificate()-208: Verified the certificate of peer (10.100.88.2) to match
sn=FAZVMSTM2200****
<2026> _faz_post_connection()-249: Certificate verification:enabled, Faz verified:1
<2026> _send_queue_item()-549: Disconnect global-faz until receiving disk usage response.
<2026> _send_queue_item()-555: type=0, cat=0, logcount=0, len=0
<2026> __on_pkt_recv()-1590: dev=global-faz type=252 pkt_len=1099
<2026> __on_pkt_recv()-1590: opt=204, opt_len=91
<2026> __on_pkt_recv()-1590: opt=252, opt_len=996
<2026> _process_hainfo_response()-1206: hainfo opt code=204
<2026> _faz_process_oftp_resp_hainfo_json()-447: ha mode: standalone
<2026> __is_sn_known()-315: MATCHED: idx:0 sn:FAZVMSTM2200****
<2026> _faz_process_oftp_resp_hainfo_json()-481: Received SN:FAZVMSTM2200**** should update:0
<2026> _process_hainfo_response()-1206: hainfo opt code=252
<2026> _faz_process_oftp_resp_hainfo_struct()-553: ha nmember:1 nvcluster:0 mode:1
<2026> __is_sn_known()-315: MATCHED: idx:0 sn:FAZVMSTM2200****
<2026> _faz_process_oftp_resp_hainfo_struct()-559: Received SN:FAZVMSTM2200**** should update:0
<2026> __on_pkt_recv()-1590: dev=global-faz type=1 pkt_len=1356
<2026> __on_pkt_recv()-1590: opt=12, opt_len=16
<2026> __on_pkt_recv()-1590: opt=51, opt_len=9
...
<2026> _build_ack()-867: global-faz ready to send data.
<2026> _process_response()-1152: checking opt code=81
<2026> _process_response()-1152: checking opt code=81
<2026> _process_response()-1152: checking opt code=81
...
<2026> _send_queue_item()-555: type=1, cat=0, logcount=0, len=0
<2026> _send_queue_item()-555: type=7, cat=0, logcount=0, len=58
<2026> _send_queue_item()-555: type=3, cat=10, logcount=1, len=790
<2026> _send_queue_item()-555: type=3, cat=10, logcount=1, len=807
<2026> __on_pkt_recv()-1590: dev=global-faz type=60 pkt_len=474
...
<2026> __on_pkt_recv()-1590: opt=80, opt_len=16
<2026> __on_pkt_recv()-1590: opt=7, opt_len=446
<2026> __on_pkt_recv()-1590: dev=global-faz type=11 pkt_len=37
...
<2026> _send_queue_item()-555: type=3, cat=0, logcount=1, len=1037
<2026> _send_queue_item()-555: type=3, cat=0, logcount=1, len=1033
```

<!-- page 5490 -->
**To check the FortiGate to FortiGate Cloud connection status:**

```
# diagnose test application fgtlogd 20
Home log server:
    Address: 173.243.132.57:514
Alternative log server:
    Address: 173.243.132.121:514
FazCloud log server:
    Address:
    oftp status: connected
Debug zone info:
    Server IP:
                        173.243.132.57
    Server port:
                        514
    Server status:
                        up
    Server log status:
                        enabled
    Log quota:
                        500000000MB
    Log used:
                        599MB
    Daily volume:
                        1000000MB
    FDS arch pause:
                        0
    fams archive pause: 0
```

### locallogd diagnostics

**To check real-time log statistics by log type since the locallogd daemon start:**

```
# diagnose test application locallogd 3
info for vdom: root
memory
traffic: logs=18289 len=15921725, Sun=0 Mon=18289 Tue=0 Wed=0 Thu=0 Fri=0 Sat=0
event: logs=286 len=115729, Sun=0 Mon=286 Tue=0 Wed=0 Thu=0 Fri=0 Sat=0
app-ctrl: logs=10018 len=7051278, Sun=0 Mon=10018 Tue=0 Wed=0 Thu=0 Fri=0 Sat=0
disk
traffic: logs=18289 len=15921725, Sun=0 Mon=18289 Tue=0 Wed=0 Thu=0 Fri=0 Sat=0 compressed=1620003
event: logs=280 len=112390, Sun=0 Mon=280 Tue=0 Wed=0 Thu=0 Fri=0 Sat=0 compressed=13157
app-ctrl: logs=10018 len=7051278, Sun=0 Mon=10018 Tue=0 Wed=0 Thu=0 Fri=0 Sat=0 compressed=836906
```

<!-- page 5491 -->
### fgtlogd diagnostics

**To check real-time log statistics by log type since the fgtlogd daemon start:**

```
# diagnose test application fgtlogd 3
info for vdom: root
faz
traffic: logs=11763 len=6528820, Sun=2698 Mon=3738 Tue=0 Wed=0 Thu=0 Fri=2523 Sat=2804
compressed=1851354
event: logs=2190 len=891772, Sun=500 Mon=400 Tue=0 Wed=0 Thu=0 Fri=786 Sat=504 compressed=713129
app-ctrl: logs=1 len=692, Sun=0 Mon=0 Tue=0 Wed=0 Thu=0 Fri=1 Sat=0 compressed=384
faz-cloud
traffic: logs=11763 len=6528820, Sun=2698 Mon=3738 Tue=0 Wed=0 Thu=0 Fri=2523 Sat=2804
event: logs=2190 len=891772, Sun=500 Mon=400 Tue=0 Wed=0 Thu=0 Fri=786 Sat=504
app-ctrl: logs=1 len=692, Sun=0 Mon=0 Tue=0 Wed=0 Thu=0 Fri=1 Sat=0
```

**To check the remote queue and see the maximum buffered memory size:**

```
# diagnose test application fgtlogd 41
cache maximum: 19569745(18MB) objects: 0 used: 0(0MB) allocated: 0(0MB)
VDOM:root
Memory queue for: global-faz
        queue:
                num:0 size:0(0MB) total size:0(0MB) max:19569745(18MB) logs:0
Confirm queue for: global-faz
        queue:
                num:0 size:0(0MB) total size:0(0MB) max:19569745(18MB) logs:0
Memory queue for: fds
        queue:
                num:0 size:0(0MB) total size:0(0MB) max:19569745(18MB) logs:0
Confirm queue for: fds
        queue:
                num:0 size:0(0MB) total size:0(0MB) max:19569745(18MB) logs:0
```

### miglogd diagnostics

The miglogd daemon includes a publisher/subscriber framework that separates functions into different daemons. The miglogd daemon is responsible for building and publishing logs, while device-related details are managed by subscriber daemons.

<!-- page 5492 -->

**To enable debugging the miglogd (log daemon) at the proper debug level:**

```
# diagnose debug application miglogd <integer>
# diagnose debug enable
```

**To display the status or statistics at the proper debug level:**

```
# diagnose test application miglogd <integer>
# diagnose debug enable
```

When using the preceding commands, press `Enter` after `diagnose debug application miglogd` or `diagnose test application miglogd` to view the list of available levels.

**To check log statistics to the local/remote log device since the miglogd daemon start:**

```
# diagnose test application miglogd 6
mem=4288, disk=4070, alert=0, alarm=0, sys=5513, faz=4307, webt=0, fds=0
interface-missed=208
```

**To check the miglogd daemon number:**

```
# diagnose test application miglogd 15
Main miglogd: ID=0, children=2, active-children=2
        ID=1, duration=70465.
        ID=2, duration=70465.
```

**To increase one miglogd child:**

```
# diagnose test application miglogd 13
# diagnose test application miglogd 15
Main miglogd: ID=0, children=3, active-children=3
        ID=1, duration=70486.
        ID=2, duration=70486.
        ID=3, duration=1.
```

**To decrease one miglogd child:**

```
# diagnose test application miglogd 14
# diagnose test application miglogd 15
Main miglogd: ID=0, children=2, active-children=2
        ID=1, duration=70604.
        ID=2, duration=70604.
```

<!-- page 5493 -->
## Backing up log files or dumping log messages

When a log issue is caused by a particular log message, it is very help to get logs from that FortiGate. This topic provides steps for using `execute log backup` or dumping log messages to a USB drive.

### Backing up full logs using execute log backup

This command backs up all disk log files and is only available on FortiGates with an SSD disk.

Before running `execute log backup`, we recommend temporarily stopping `miglogd` and `reportd`.

**To stop and kill miglogd and reportd:**

```
diagnose sys process daemon-auto-restart disable miglogd
diagnose sys process daemon-auto-restart disable reportd
```

Or

**1.** Determine the process, or thread, ID (PID) of `miglogd` and `reportd`:

```
# diagnose sys top 10 99
```

**2.** Kill each process:

```
# diagnose sys kill 9 <PID>
```

**To store the log file on a USB drive:**

**1.** Plug in a USB drive into the FortiGate. **2.** Run this command:

```
execute log backup local /usb/log.tar
```

**To restart miglogd and reportd:**

```
diagnose sys process daemon-auto-restart enable miglogd
diagnose sys process daemon-auto-restart enable reportd
```

### Dumping log messages

**To dump log messages:**

**1.** Enable log dumping for `miglogd` daemon:

```
(global) # diagnose test application miglogd 26 1
miglogd(1) log dumping is enabled
```

<!-- page 5494 -->
**2.** Display all `miglogd` dumping status:

```
global) # diagnose test application miglogd 26 0 255
miglogd(0) log dumping is disabled
miglogd(1) log dumping is enabled
miglogd(2) log dumping is disabled
(global) # diagnose test application miglogd 26 2
miglogd(2) log dumping is enabled
(global) # diagnose test application miglogd 26 0
miglogd(0) log dumping is enabled
(global) # diagnose test application miglogd 26 0 255
miglogd(0) log dumping is enabled
miglogd(1) log dumping is enabled
miglogd(2) log dumping is enabled
```

**3.** Let the FortiGate run and collect log messages. **4.** List the log dump files:

```
(global) # diagnose test application miglogd 33
2019-04-17 15:50:02
                             20828
                                        log-1-0.dat
2019-04-17 15:48:31
                              4892
                                        log-2-0.dat
```

**5.** Back up log dump files to the USB drive:

```
(global) # diagnose test application miglogd 34
Dumping file miglog1_index0.dat copied to USB disk OK.
Dumping file miglog2_index0.dat copied to USB disk OK.
```

**6.** Disable log dumping for `miglogd` daemon:

```
(global) # diagnose test application miglogd 26 0
miglogd(0) log dumping is disabled
(global) # diagnose test application miglogd 26 1
miglogd(1) log dumping is disabled
(global) # diagnose test application miglogd 26 2
miglogd(2) log dumping is disabled
(global) # diagnose test application miglogd 26 0 255
miglogd(0) log dumping is disabled
miglogd(1) log dumping is disabled
miglogd(2) log dumping is disabled
```

<!-- page 5495 -->
## SNMP OID for logs that failed to send

When a syslog server encounters low-performance conditions and slows down to respond, the buffered syslog messages in the kernel might overflow after a certain number of retransmissions, causing the overflowed messages to be lost. OIDs track the lost messages or failed logs.

SNMP query OIDs include log statistics for global log devices:

- FORTINET-FORTIGATE-MIB:fortinet.fnFortiGateMib.fgLog.fgLogDeviceNumber 1.3.6.1.4.1.12356.101.21.1.1

- FORTINET-FORTIGATE-MIB:fortinet.fnFortiGateMib.fgLog.fgLogDevices.fgLogDeviceTable.fgLogDeviceEntry.fgLogDeviceEntryIn dex 1.3.6.1.4.1.12356.101.21.2.1.1.1

- FORTINET-FORTIGATE-MIB:fortinet.fnFortiGateMib.fgLog.fgLogDevices.fgLogDeviceTable.fgLogDeviceEntry.fgLogDeviceEnabled 1.3.6.1.4.1.12356.101.21.2.1.1.2

- FORTINET-FORTIGATE-MIB:fortinet.fnFortiGateMib.fgLog.fgLogDevices.fgLogDeviceTable.fgLogDeviceEntry.fgLogDeviceName 1.3.6.1.4.1.12356.101.21.2.1.1.3

- FORTINET-FORTIGATE-MIB:fortinet.fnFortiGateMib.fgLog.fgLogDevices.fgLogDeviceTable.fgLogDeviceEntry.fgLogDeviceSentCo unt 1.3.6.1.4.1.12356.101.21.2.1.1.4

- FORTINET-FORTIGATE-MIB:fortinet.fnFortiGateMib.fgLog.fgLogDevices.fgLogDeviceTable.fgLogDeviceEntry.fgLogDeviceRelaye dCount 1.3.6.1.4.1.12356.101.21.2.1.1.5

- FORTINET-FORTIGATE-MIB:fortinet.fnFortiGateMib.fgLog.fgLogDevices.fgLogDeviceTable.fgLogDeviceEntry.fgLogDeviceCached Count 1.3.6.1.4.1.12356.101.21.2.1.1.6

- FORTINET-FORTIGATE-MIB:fortinet.fnFortiGateMib.fgLog.fgLogDevices.fgLogDeviceTable.fgLogDeviceEntry.fgLogDeviceFailedC ount 1.3.6.1.4.1.12356.101.21.2.1.1.7

- FORTINET-FORTIGATE-MIB:fortinet.fnFortiGateMib.fgLog.fgLogDevices.fgLogDeviceTable.fgLogDeviceEntry.fgLogDeviceDroppe dCount 1.3.6.1.4.1.12356.101.21.2.1.1.8

Where:

- fgLogDeviceNumber is the number of devices in the table.

- fgLogDeviceEnabled is either 1 or 0, indicating whether the device is enabled.

- fgLogDeviceName is the name of the device.

A FortiGate connected to a syslog server or FortiAnalyzer generates statistics that can be seen using the `diagnose test application syslogd` command:

```
(global) # diagnose test application syslogd 4
syslog=437, nulldev=0, webtrends=0, localout_ioc=258, alarms=0
global log dev statistics:
syslog 0: sent=222, failed=0, cached=0, dropped=0
syslog 1: sent=215, failed=0, cached=0, dropped=0
syslog 2: sent=95, failed=0, cached=0, dropped=0
```

The same statistics are also available in `snmpwalk/snmpget` on the OID 1.3.6.1.4.1.12356.101.21.

<!-- page 5496 -->

```
snmpwalk -v2c -c REGR-SYS 172.16.200.1 1.3.6.1.4.1.12356.101.21
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.1.1.0 = INTEGER: 9
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.1.0 = INTEGER: 0
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.1.1 = INTEGER: 1
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.1.2 = INTEGER: 2
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.1.3 = INTEGER: 3
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.1.4 = INTEGER: 4
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.1.5 = INTEGER: 5
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.1.6 = INTEGER: 6
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.1.7 = INTEGER: 7
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.1.8 = INTEGER: 8
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.2.0 = INTEGER: 1
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.2.1 = INTEGER: 1
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.2.2 = INTEGER: 1
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.2.3 = INTEGER: 0
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.2.4 = INTEGER: 1
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.2.5 = INTEGER: 1
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.2.6 = INTEGER: 0
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.2.7 = INTEGER: 0
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.2.8 = INTEGER: 0
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.3.0 = STRING: "syslog"
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.3.1 = STRING: "syslog2"
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.3.2 = STRING: "syslog3"
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.3.3 = STRING: "syslog4"
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.3.4 = STRING: "faz"
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.3.5 = STRING: "faz2"
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.3.6 = STRING: "faz3"
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.3.7 = STRING: "webtrends"
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.3.8 = STRING: "fds"
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.4.0 = Counter32: 254
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.4.1 = Counter32: 220
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.4.2 = Counter32: 95
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.4.3 = Counter32: 0
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.4.4 = Counter32: 282
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.4.5 = Counter32: 272
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.4.6 = Counter32: 0
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.4.7 = Counter32: 0
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.4.8 = Counter32: 0
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.5.0 = Counter32: 0
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.5.1 = Counter32: 0
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.5.2 = Counter32: 0
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.5.3 = Counter32: 0
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.5.4 = Counter32: 0
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.5.5 = Counter32: 0
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.5.6 = Counter32: 0
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.5.7 = Counter32: 0
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.5.8 = Counter32: 0
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.6.0 = Gauge32: 0
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.6.1 = Gauge32: 0
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.6.2 = Gauge32: 0
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.6.3 = Gauge32: 0
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.6.4 = Gauge32: 0
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.6.5 = Gauge32: 0
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.6.6 = Gauge32: 0
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.6.7 = Gauge32: 0
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.6.8 = Gauge32: 0
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.7.0 = Counter32: 139
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.7.1 = Counter32: 139
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.7.2 = Counter32: 73
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.7.3 = Counter32: 0
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.7.4 = Counter32: 0
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.7.5 = Counter32: 0
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.7.6 = Counter32: 0
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.7.7 = Counter32: 0
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.7.8 = Counter32: 0
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.8.0 = Counter32: 0
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.8.1 = Counter32: 0
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.8.2 = Counter32: 0
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.8.3 = Counter32: 0
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.8.4 = Counter32: 0
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.8.5 = Counter32: 0
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.8.6 = Counter32: 0
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.8.7 = Counter32: 0
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.8.8 = Counter32: 0
```

<!-- page 5497 -->
**To get the type of logging device that is attached to the FortiGate:**

```
root@PC05:/home/tester/autolib/trunk# snmpwalk -v2c -c REGR-SYS 172.16.200.1
1.3.6.1.4.1.12356.101.21.2.1.1.3
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.3.0 = STRING: "syslog"
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.3.1 = STRING: "syslog2"
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.3.2 = STRING: "syslog3"
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.3.3 = STRING: "syslog4"
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.3.4 = STRING: "faz"
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.3.5 = STRING: "faz2"
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.3.6 = STRING: "faz3"
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.3.7 = STRING: "webtrends"
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.3.8 = STRING: "fds"
```

**To get the present state of the logging device that is attached to the FortiGate:**

```
root@PC05:/home/tester/autolib/trunk# snmpwalk -v2c -c REGR-SYS 172.16.200.1
1.3.6.1.4.1.12356.101.21.2.1.1.2
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.2.0 = INTEGER: 1
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.2.1 = INTEGER: 1
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.2.2 = INTEGER: 1
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.2.3 = INTEGER: 0
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.2.4 = INTEGER: 0
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.2.5 = INTEGER: 0
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.2.6 = INTEGER: 0
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.2.7 = INTEGER: 0
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.2.8 = INTEGER: 0
```

<!-- page 5498 -->
**To get the failed log count value:**

```
root@PC05:/home/tester/autolib/trunk# snmpwalk -v2c -c REGR-SYS 172.16.200.1
1.3.6.1.4.1.12356.101.21.2.1.1.7
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.7.0 = Counter32: 139
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.7.1 = Counter32: 139
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.7.2 = Counter32: 73
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.7.3 = Counter32: 0
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.7.4 = Counter32: 0
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.7.5 = Counter32: 0
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.7.6 = Counter32: 0
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.7.7 = Counter32: 0
FORTINET-FORTIGATE-MIB::fnFortiGateMib.21.2.1.1.7.8 = Counter32: 0
```

## Logging for tunnel down

A `reason` field is available in IPsec event logs for tunnel negotiation failures and tunnel-down events, so administrators can identify the root cause of a disconnected IPsec tunnel from the logs alone.

When an established tunnel goes down and the peer is a FortiGate or FortiClient, a `IKEV2_DISCONNECT_REASON` vendor-specific notify payload carrying the connection and phase 1 error codes is sent to the peer, allowing the peer to surface the disconnect cause without requiring server-side IKE debugs — useful, for example, in SASE deployments where FortiClient is disconnected unexpectedly.

The `reason` field appears in the existing IPsec event log types (for example `IPsec phase 1 error`, `IPsec phase` `2 error`, `IPsec connection status changed`, and the `Progress IPsec phase 1` / `Progress IPsec phase 2` progress logs). No new log IDs are introduced.

### Reason reference

The following `reason` values may appear in the logs:

| `reason` **value** | **Log context** | **Meaning** |
|---|---|---|
| `probable PSK mismatch` / `probable` `preshared key mismatch` | Phase 1 negotiation error | Pre-shared key does not match between peers. |
| `authentication failed` | Phase 1 negotiation (IKE AUTH) | IKE authentication failed (certificate or PSK). |
| `no proposal chosen` | Phase 1 negotiation (SA_ INIT) | No IKE proposal matched between peers. |
| `peer SA proposal not match local` `policy` | Phase 1 error | Peer's SA proposal does not match local policy. |
| `TS_UNACCEPTABLE received` / `selectors mismatch` | Phase 2 negotiation | Traffic selectors (proxy ID) do not match between peers. |
| `reason` **value** | **Log context** | **Meaning** |
| `DPD timeout` | Tunnel-down / DPD | Dead Peer Detection timed out — peer is unresponsive. |
| `retransmission timeout` | Tunnel-down | IKE retransmissions exhausted; connection deleted. |
| `disconnected by peer` | Tunnel-down | Peer sent a delete for the last phase 1 SA. |
| `last phase1 down` | Tunnel-down | Last phase 1 SA went down (peer- initiated delete). |
| `gw flush` | Tunnel-down | Gateway-side flush of the tunnel (dial-up). |
| `tunnel flush` | Tunnel-down | Local tunnel flush. |

<!-- page 5499 -->

**To view the** `reason` **field in the GUI:**

**1.** Go to **Log & Report > System Events** and select **VPN Events**. **2.** Select any error-level log entry and click **Details**. **3.** Find the **Reason** in the **Action** section of the log details.

### Topology

<!-- page 5500 -->

### Example 1: Phase 1 down due to pre-shared key mismatch

This example demonstrates a site-to-site IPsec tunnel where phase 1 fails to negotiate because the pre-shared key (PSK) configured on the two peers does not match. The `reason` field in the log identifies the failure as a probable PSK mismatch.

### Configuration

FGTA:

```
config vpn ipsec phase1-interface
    edit "s2s"
        set interface "port9"
        set ike-version 2
        set peertype any
        set net-device disable
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set dhgrp 20 21
        set remote-gw 173.1.1.1
        set psksecret <password>
    next
end
config vpn ipsec phase2-interface
    edit "s2s"
        set phase1name "s2s"
        set proposal aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305
        set dhgrp 20 21
        set src-addr-type name
        set dst-addr-type name
        set src-name "s2s_local"
        set dst-name "s2s_remote"
    next
end
```

FGTD:

```
config vpn ipsec phase1-interface
    edit "s2s"
        set interface "port13"
        set ike-version 2
        set peertype any
        set net-device disable
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set dhgrp 20 21
        set remote-gw 11.101.1.1
        set psksecret <password>
    next
end
config vpn ipsec phase2-interface
    edit "s2s"
        set phase1name "s2s"
        set proposal aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305
        set dhgrp 20 21
        set src-addr-type name
        set dst-addr-type name
        set src-name "s2s_local"
        set dst-name "s2s_remote"
    next
end
```

<!-- page 5501 -->
### Results / output

On FGTA, filter the VPN logs for the `s2s` tunnel:

```
# execute log filter category 1
# execute log filter field subtype vpn
# execute log filter field vpntunnel s2s
# execute log display
34515 logs found.
10 logs returned.
2.0% of logs has been searched.
1: date=2026-07-15 time=11:22:29 eventtime=1784139749685998579 tz="-0700" logid="0101037124"
type="event" subtype="vpn" level="error" vd="root" logdesc="IPsec phase 1 error" msg="IPsec phase
1 error" action="negotiate" remip=11.101.1.1 locip=173.1.1.1 remport=500 locport=500
outintf="port13" cookies="3511502fa880dd83/b045c16f3c8c2860" user="11.101.1.1" group="N/A"
useralt="N/A" eapuser="N/A" eapauthgroup="N/A" assignip=N/A vpntunnel="s2s" status="negotiate_
error" reason="probable PSK mismatch" fctuid="N/A" advpnsc=0
2: date=2026-07-15 time=11:22:29 eventtime=1784139749685994181 tz="-0700" logid="0101037128"
type="event" subtype="vpn" level="error" vd="root" logdesc="Progress IPsec phase 1" msg="progress
IPsec phase 1" action="negotiate" remip=11.101.1.1 locip=173.1.1.1 remport=500 locport=500
outintf="port13" srccountry="United States" cookies="3511502fa880dd83/b045c16f3c8c2860"
user="11.101.1.1" group="N/A" useralt="N/A" eapuser="N/A" eapauthgroup="N/A" assignip=N/A
vpntunnel="s2s" status="failure" reason="probable PSK mismatch" init="remote" exch="AUTH"
dir="inbound" role="responder" result="ERROR" version="IKEv2" fctuid="N/A" advpnsc=0
```

The `reason="probable PSK mismatch"` field pinpoints the failure cause in both the `IPsec phase 1 error` (logid 0101037124) and the `Progress IPsec phase 1` (logid 0101037128) logs.

### Example 2: Phase 1 up but Phase 2 down due to selector mismatch

This example demonstrates a dial-up IPsec tunnel where phase 1 negotiates successfully but phase 2 fails because the traffic selectors (proxy IDs) do not match between the peers. The `reason` field reports `TS_` `UNACCEPTABLE received`, indicating a selector mismatch without requiring IKE debugs.

<!-- page 5502 -->

### Configuration

FGTA (dial-up client side, `tofgtd-dial`):

```
config vpn ipsec phase1-interface
    edit "tofgtd-dial"
        set type dynamic
        set interface "port1"
        set ike-version 2
        set authmethod signature
        set net-device disable
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set dhgrp 20 21
        set certificate "test1"
        set peer "tofgtd-dial_peer"
    next
end
config vpn ipsec phase2-interface
    edit "tofgtd-dial"
        set phase1name "tofgtd-dial"
        set proposal aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305
        set dhgrp 20 21
        set src-addr-type name
        set dst-addr-type name
        set src-name "tofgtd-dial_local"
        set dst-name "tofgtd-dial_remote"
    next
end
```

FGTD (gateway side, `tofgta-dy`):

```
config vpn ipsec phase1-interface
    edit "tofgta-dy"
        set interface "port1"
        set ike-version 2
        set authmethod signature
        set peertype any
        set net-device disable
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set dhgrp 20 21
        set remote-gw 172.16.200.1
        set certificate "test3"
    next
end
config vpn ipsec phase2-interface
    edit "tofgta-dy"
        set phase1name "tofgta-dy"
        set proposal aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305
        set dhgrp 20 21
        set src-addr-type name
        set dst-addr-type name
        set src-name "192.168.5.0"
        set dst-name "tofgta-dy_remote"
    next
end
```

<!-- page 5503 -->
### Results / output

On FGTD, confirm that phase 1 is established but phase 2 is not:

```
# diagnose vpn ike gateway list
vd: root/0
name: tofgta-dy
version: 2
interface: port1 7
addr: 172.16.200.4:500 -> 172.16.200.1:500
tun_id: 172.16.200.1/::172.16.200.1
remote_location: 0.0.0.0
network-id: 0
transport: UDP
created: 1619s ago
peer-id: C = CA, ST = BC, L = Burnaby, O = Fortinet, OU = QA, CN = test1
peer-id-auth: yes
pending-queue: 0
PPK: no
IKE SA: created 1/1
                     established 1/1
                                      time 10/10/10 ms
IPsec SA: created 0/1
  id/spi: 176872 1daabdd0fb23aaa3/0bacfbd003d6ff09
  direction: initiator
  status: established 1619-1619s ago = 10ms
  proposal: aes128-sha256-ecp384
  child: no
  ...
```

The `IPsec SA: created 0/1` line confirms phase 1 is up but no phase 2 SA has been established. The tunnel list shows the proxy IDs:

```
# diagnose vpn tunnel list
list all ipsec tunnel in vd 0
------------------------------------------------------
name=tofgta-dy ver=2 serial=3 172.16.200.4:0->172.16.200.1:0 nexthop=0.0.0.0 tun_id=172.16.200.1
tun_id6=::172.16.200.1 status=up dst_mtu=1500 weight=1 country=ZZ
bound_if=7 real_if=7 lgwy=static/1 tun=intf mode=auto/1 encap=none options[0x228]=npu frag-rfc
run_state=0 role=primary accept_traffic=0 overlay_id=0
proxyid_num=1 child_num=0 refcnt=7 ilast=43100552 olast=43100552 ad=/0
stat: rxp=0 txp=0 rxb=0 txb=0
dpd: mode=on-demand status=ok idle=20000ms retry=3 count=0 seqno=0
natt: mode=none draft=0 interval=0 remote_port=0
fec: egress=0 ingress=0
proxyid=tofgta-dy proto=0 sa=0 ref=1 serial=2
  src: 0:192.168.5.0-192.168.5.255:0
  dst: 0:11.102.1.0-11.102.1.255:0
```

<!-- page 5504 -->
Filter the VPN logs for the `tofgta-dy` tunnel:

```
# execute log filter category 1
# execute log filter field subtype vpn
# execute log filter field vpntunnel tofgta-dy
# execute log display
6500 logs found.
10 logs returned.
2.8% of logs has been searched.
1: date=2026-07-15 time=11:03:21 eventtime=1784138601371677236 tz="-0700" logid="0101037125"
type="event" subtype="vpn" level="error" vd="root" logdesc="IPsec phase 2 error" msg="IPsec phase
2 error" action="negotiate" remip=172.16.200.1 locip=172.16.200.4 remport=500 locport=500
outintf="port1" cookies="1daabdd0fb23aaa3/0bacfbd003d6ff09" user="C = CA, ST = BC, L = Burnaby, O
= Fortinet, OU = QA, CN = test1" group="N/A" useralt="C = CA, ST = BC, L = Burnaby, O = Fortinet,
OU = QA, CN = test1" eapuser="N/A" eapauthgroup="N/A" assignip=N/A vpntunnel="tofgta-dy"
status="negotiate_error" reason="TS_UNACCEPTABLE received" fctuid="N/A" advpnsc=0
2: date=2026-07-15 time=11:03:21 eventtime=1784138601371670153 tz="-0700" logid="0101037130"
type="event" subtype="vpn" level="error" vd="root" logdesc="Progress IPsec phase 2" msg="progress
IPsec phase 2" action="negotiate" remip=172.16.200.1 locip=172.16.200.4 remport=500 locport=500
outintf="port1" srccountry="Reserved" cookies="1daabdd0fb23aaa3/0bacfbd003d6ff09" user="C = CA, ST
= BC, L = Burnaby, O = Fortinet, OU = QA, CN = test1" group="N/A" useralt="C = CA, ST = BC, L =
Burnaby, O = Fortinet, OU = QA, CN = test1" eapuser="N/A" eapauthgroup="N/A" assignip=N/A
vpntunnel="tofgta-dy" status="failure" reason="TS_UNACCEPTABLE received" init="local" exch="AUTH"
dir="inbound" role="initiator" result="ERROR" version="IKEv2" fctuid="N/A" advpnsc=0
3: date=2026-07-15 time=11:03:21 eventtime=1784138601371665193 tz="-0700" logid="0101037128"
type="event" subtype="vpn" level="error" vd="root" logdesc="Progress IPsec phase 1" msg="progress
IPsec phase 1" action="negotiate" remip=172.16.200.1 locip=172.16.200.4 remport=500 locport=500
outintf="port1" srccountry="Reserved" cookies="1daabdd0fb23aaa3/0bacfbd003d6ff09" user="C = CA, ST
= BC, L = Burnaby, O = Fortinet, OU = QA, CN = test1" group="N/A" useralt="C = CA, ST = BC, L =
Burnaby, O = Fortinet, OU = QA, CN = test1" eapuser="N/A" eapauthgroup="N/A" assignip=N/A
vpntunnel="tofgta-dy" status="failure" reason="TS_UNACCEPTABLE received" init="local" exch="AUTH"
dir="inbound" role="initiator" result="ERROR" version="IKEv2" fctuid="N/A" advpnsc=0
```

The `reason="TS_UNACCEPTABLE received"` field appears across the `IPsec phase 2 error` (logid 0101037125), `Progress IPsec phase 2` (logid 0101037130), and `Progress IPsec phase 1` (logid 0101037128) logs, clearly indicating a traffic-selector (proxy ID) mismatch.

<!-- page 5505 -->
