---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "Log and Report"
title: "Advanced and specialized logging"
pages: [4634, 4672]
---

# Advanced and specialized logging

<!-- page 4634 -->

The following topics provide information on advanced and specialized logging:

- Logs for the execution of CLI commands on page 4634

- Log buffer on FortiGates with an SSD disk on page 4636

- Source and destination UUID logging on page 4638

- Configuring and debugging the free-style filter on page 4640

- Logging the signal-to-noise ratio and signal strength per client on page 4642

- RSSO information for authenticated destination users in logs on page 4645

- Destination user information in UTM logs on page 4648

- Message ID in UTM logs on page 4652

- Log fields for long-live sessions on page 4653

- Generate unique user name for anonymized logs on page 4655

- Configuring syslog overrides for VDOMs on page 4658

- Logging MAC address flapping events on page 4661

- Incorporating endpoint device data in the web filter UTM logs on page 4662

- Logging detection of duplicate IPv4 addresses on page 4663

- Including zone information fields in logs on page 4668

- Local in and local out logging on page 4671

## Logs for the execution of CLI commands

The `cli-audit-log` option records the execution of CLI commands in system event logs (log ID 44548). In addition to `execute` and `config` commands, `show`, `get`, and `diagnose` commands are recorded in the system event logs.

The `cli-audit-log` data can be recorded on memory or disk, and can be uploaded to FortiAnalyzer, FortiGate Cloud, or a syslog server.

**To enable the CLI audit log option:**

```
config system
global
    set cli-audit-log
enable
end
```

<!-- page 4635 -->
**To view system event logs in the GUI:**

**1.** Run the command in the CLI (`# show log fortianalyzer setting`). **2.** Go to *Log & Report > System Events*. **3.** Select *General System Events*. **4.** Select the log entry and click *Details*.

**To display the logs:**

```
# execute log filter device disk
# execute log filter category event
# execute log filter field subtype system
# execute log filter field logid 0100044548
# execute log display
```

**Sample log:**

```
1: date=2020-11-16 time=10:43:00 eventtime=1605552179970875703 tz="-0800" logid="0100044548"
type="event" subtype="system" level="information" vd="root" logdesc="Action performed"
user="admin" ui="jsconsole(2.0.225.112)" action="Show" msg="show log fortianalyzer setting"
2: date=2020-11-16 time=10:42:43 eventtime=1605552163502003054 tz="-0800" logid="0100044548"
type="event" subtype="system" level="information" vd="root" logdesc="Action performed"
user="admin" ui="jsconsole(2.0.225.112)" action="Get" msg="get sys status"
3: date=2020-11-16 time=09:47:04 eventtime=1605548824762387718 tz="-0800" logid="0100044548"
type="event" subtype="system" level="information" vd="root" logdesc="Action performed"
user="admin" ui="jsconsole(2.0.228.202)" action="Diagnose" msg="diagnose log test"
```

<!-- page 4636 -->
## Log buffer on FortiGates with an SSD disk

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

**3.** Disable the connection between the FortiGate and FortiAnalyzer. For example, delete the FortiGate from the FortiAnalyzer authorized device list. Assuming a massive number of logs (~ 300000) are recorded during this downtime, the logs will be queued in the memory buffer first. If the memory buffer is full, then the remaining logs will be queued on the disk buffer.

<!-- page 4637 -->

**4.** Recheck the `fgtlogd` statistics. Currently, there are logs buffered in both memory and disk:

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

<!-- page 4638 -->
## Source and destination UUID logging

The traffic log setting includes three UUID fields: Source UUID (srcuuid), Destination UUID (dstuuid), and Policy UUID (poluuid). It also includes two `internet-service` name fields: *Source Internet Service* (`srcinetsvc`) and *Destination Internet Service* (`dstinetsvc`).

### Log UUIDs

All policy types have a UUID field that is auto-generated by FortiOS when the policy is created, and can be viewed in the CLI using the show command. For example:

```
# show firewall policy 1
config firewall policy
    edit 1
        set name "client_yt_v4"
        set uuid f4fe48a4-938c-51ee-8856-3e84e3b24af4
        ...
    next
end
```

UUIDs can be matched for each source and destination that match a policy that is added to the traffic log. This allows the address objects to be referenced in log analysis and reporting.

As this may consume a significant amount of storage space, this feature is optional. By default, address UUID insertion is disabled.

**To enable address UUID insertion in traffic logs in the GUI:**

**1.** Go to *Log & Report > Log Settings*. **2.** Under *UUIDs in Traffic Log*, enable *Address*.

<!-- page 4639 -->

**3.** Click *Apply*.

**To enable address UUID insertion in traffic logs in the CLI:**

```
config system global
   set log-uuid-address enable
end
```

**Sample log**

```
date=2019-01-25 time=11:32:55 logid="0000000013" type="traffic" subtype="forward" level="notice"
vd="vdom1" eventtime=1528223575srcip=192.168.1.183 srcname="PC24" srcport=33709 srcintf="lan"
srcintfrole="lan" dstip=192.168.70.184 dstport=80 dstintf="wan1" dstintfrole="wan"
srcuuid="27dd503e 883c 51e7-ade1-7e015d46494f" dstuuid="27dd503e-883c-51e7-ade1-7e015d46494f"
poluuid="9e0fe24c-1808-51e8-1257-68ce4245572c" sessionid=5181 proto=6 action="client-rst"
policyid=4 policytype="policy" service="HTTP" trandisp="snat" transip=192.168.70.228
transport=33709 appid=38783 app="Wget" appcat="General.Interest" apprisk="low" applist="default"
duration=5 sentbyte=450 rcvdbyte=2305 sentpkt=6 wanin=368 wanout=130 lanin=130 lanout=130
utmaction="block" countav=2 countapp=1 crscore=50 craction=2 devtype="Linux PC" devcategory="None"
osname="Linux" mastersrcmac="00:0c:29:36:5c:c3" srcmac="00:0c:29:36:5c:c3" srcserver=0
utmref=65523-1018
```

### Internet service name fields

Traffic logs for `internet-service` include two fields: *Source Internet Service* and *Destination Internet Service*.

<!-- page 4640 -->

**To view the internet service fields using the GUI:**

**1.** Go to *Log & Report > Forward Traffic*. **2.** Double-click on an entry to view the *Log Details*. The *Source Internet Service* and *Destination Internet* *Service* fields are visible in the *Log Details* pane.

**Sample log**

```
date=2019-01-25 time=14:17:04 logid="0000000013" type="traffic" subtype="forward" level="notice"
vd="vdom1" eventtime=1548454622
srcip=10.1.100.11 srcport=51112 srcintf="port3" srcintfrole="undefined" dstip=172.217.14.228
dstport=80 dstintf="port1" dstintfrole="undefined" poluuid="af519380-2094-51e9-391c-b78e8edbddfc"
srcinetsvc="isdb-875099" dstinetsvc="Google.Gmail" sessionid=6930 proto=6 action="close"
policyid=2 policytype="policy" service="HTTP" dstcountry="United States" srccountry="Reserved"
trandisp="snat" transip=172.16.200.2 transport=51112 duration=11 sentbyte=398 rcvdbyte=756
sentpkt=6 rcvdpkt=4 appcat="unscanned" devtype="Router/NAT Device" devcategory="Fortinet Device"
mastersrcmac="90:6c:ac:41:7a:24" srcmac="90:6c:ac:41:7a:24" srcserver=0 dstdevtype="Unknown"
dstdevcategory="Fortinet Device" masterdstmac="08:5b:0e:1f:ed:ed" dstmac="08:5b:0e:1f:ed:ed"
dstserver=0
```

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

<!-- page 4641 -->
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

<!-- page 4642 -->
## Logging the signal-to-noise ratio and signal strength per client

The signal-to-noise ratio (`snr`) and signal strength (`signal`) are logged per client in the WiFi event and traffic logs.

When a WiFi client connects to a tunnel or local-bridge mode SSID on an FortiAP that is managed by a FortiGate, signal-to-noise ratio and signal strength details are included in WiFi event logs for local-bridge traffic statistics and authentication, and in forward traffic logs for tunnel traffic. This allows you to store and view clients' historical signal strength and signal-to-noise ratio information.

**To verify when a client is connecting to an SSID:**

**1.** Go to *Log & Report > System Events* and select *WiFi Events*. The *Signal* and *Signal/Noise* columns show the signal strength and signal-to-noise ratio for each applicable client.

<!-- page 4643 -->

**2.** WiFi event log messages include the `signal` and `snr` values:

```
date=2020-05-27 time=11:26:28 logid="0104043579" type="event" subtype="wireless"
level="notice" vd="vdom1" eventtime=1590603988877156921 tz="-0700" logdesc="Wireless client IP
assigned" sn="FP231ETF20000455" ap="FP231ETF20000455" vap="stability3" ssid="FOS_QA_Starr_
140E_Guest-11" radioid=1 user="N/A" group="N/A" stamac="1c:87:2c:b6:a8:49" srcip=11.10.80.2
channel=6 radioband="802.11n,g-only" signal=-45 snr=50 security="WPA2 Personal"
encryption="AES" action="client-ip-detected" reason="Reserved 0" mpsk="N/A" msg="Client
1c:87:2c:b6:a8:49 had an IP address detected (by DHCP packets)."
date=2020-05-27 time=11:26:11 logid="0104043573" type="event" subtype="wireless"
level="notice" vd="vdom1" eventtime=1590603970962702892 tz="-0700" logdesc="Wireless client
authenticated" sn="FP231ETF20000455" ap="FP231ETF20000455" vap="stability3" ssid="FOS_QA_
Starr_140E_Guest-11" radioid=1 user="N/A" group="N/A" stamac="1c:87:2c:b6:a8:49" srcip=0.0.0.0
channel=6 radioband="802.11n,g-only" signal=-45 snr=50 security="WPA2 Personal"
encryption="AES" action="client-authentication" reason="Reserved 0" mpsk="N/A" msg="Client
1c:87:2c:b6:a8:49 authenticated."
```

**To verify tunnel traffic when a client is connecting to a tunnel mode SSID:**

**1.** Go to *Log & Report > Forward Traffic*. The *Signal* and *Signal/Noise* columns show the signal strength and signal-to-noise ratio for each applicable client.

<!-- page 4644 -->

**2.** Forward traffic log messages include the `signal` and `snr` values:

```
date=2020-05-27 time=11:30:26 logid="0000000013" type="traffic" subtype="forward"
level="notice" vd="vdom1" eventtime=1590604226533016978 tz="-0700" srcip=11.10.80.2
srcname="WIFI23" srcport=53926 srcintf="stability3" srcintfrole="lan" srcssid="FOS_QA_Starr_
140E_Guest-11" apsn="FP231ETF20000455" ap="FP231ETF20000455" channel=6 radioband="802.11n,g-
only" signal=-31 snr=64 dstip=91.189.91.157 dstport=123 dstintf="wan1" dstintfrole="wan"
srccountry="United States" dstcountry="United States" sessionid=322069 proto=17
action="accept" policyid=13 policytype="policy" poluuid="7c14770c-1456-51e9-4c57-806e9c499782"
policyname="wmm" service="NTP" trandisp="snat" transip=172.16.200.111 transport=53926
appid=16270 app="NTP" appcat="Network.Service" apprisk="elevated" applist="g-default"
duration=180 sentbyte=76 rcvdbyte=76 sentpkt=1 rcvdpkt=1 utmaction="allow" countapp=1
osname="Linux" mastersrcmac="1c:87:2c:b6:a8:49" srcmac="1c:87:2c:b6:a8:49" srcserver=0
utmref=65534-66
```

**To verify local-bridge traffic statistics when a client is connecting to a local-bridge mode SSID:**

**1.** Go to *Log & Report > System Events* and select *WiFi Events*. The *Signal* and *Signal/Noise* columns show the signal strength and signal-to-noise ratio for each applicable client.

**2.** WiFi event log messages include the `signal` and `snr` values:

```
date=2020-05-26 time=17:48:57 logid="0104043687" type="event" subtype="wireless"
level="information" vd="vdom1" eventtime=1590540537841497433 tz="-0700" logdesc="Traffic stats
for station with bridge wlan" sn="FP231ETF20000455" ap="FP231ETF20000455" vap="wifi.fap.01"
ssid="FOS_QA_Starr-140E-LB-cap-2" srcip=10.128.100.4 user="N/A" stamac="00:1e:e5:df:b1:63"
signal=-53 snr=52 sentbyte=8970016 rcvdbyte=985910 nextstat=300 action="sta-wl-bridge-traffic-
stats" msg="Traffic stats for bridge ssid client 00:1e:e5:df:b1:63"
```

<!-- page 4645 -->
## RSSO information for authenticated destination users in logs

FortiGate can use RSSO accounting information from authenticated RSSO users to populate destination users and groups, along with source users and groups.

RSSO user login information can be forwarded by the RADIUS server to the FortiGate that is listening for incoming RADIUS accounting start messages on the RADIUS accounting port. Accounting start messages usually contain the IP address, user name, and user group information. FortiGate uses this information in traffic logs, which include *dstuser* and *dstgroup* fields for user and group destination information .

For instructions on configuring RSSO, see RADIUS single sign-on agent on page 4537.

The three following scenarios show traffic between pc1 and the internet, and pc1 and pc2.

### Scenario 1

In this scenario, RSSO user *test2* in group *rsso-grp1* is authenticated on pc1. Traffic flows from pc1 to the internet.

**Expected result:**

In the logs, user *test2* is shown as the source user in the *rsso-grp1* group.

<!-- page 4646 -->

**To verify the results:**

**1.** In the GUI, go to *Log & Report > Forward Traffic* and view the details of an entry with test2 as the source. **2.** In the *Source* section, *User* is *test2* and *Group* is the *rsso-grp1*.

**3.** The log message shows the user and group:

```
10: date=2020-05-25 time=15:34:43 logid="0000000013" type="traffic" subtype="forward"
level="notice" vd="vdom1" eventtime=1590446083718007055 tz="-0700" srcip=10.1.100.188
srcname="win7-2-A.Fortinet-FSSO.COM" srcport=56982 srcintf="port10" srcintfrole="undefined"
dstip=172.217.3.195 dstport=443 dstintf="port9" dstintfrole="undefined" srccountry="Reserved"
dstcountry="United States" sessionid=120651 proto=17 action="accept" policyid=1
policytype="policy" poluuid="d130f886-9ec6-51ea-206e-8c561c5244c6" policyname="pol1"
user="test2" group="rsso-grp1" authserver="vdom1" service="udp/443" trandisp="snat"
transip=172.16.200.1 transport=56982 duration=181 sentbyte=2001 rcvdbyte=1820 sentpkt=6
rcvdpkt=4 appcat="unscanned" sentdelta=0 rcvddelta=0 srchwvendor="VMware" osname="Windows"
srcswversion="7" mastersrcmac="00:0c:29:44:be:b9" srcmac="00:0c:29:44:be:b9" srcserver=0
```

### Scenario 2

In this scenario, RSSO user *test2* is authenticated on pc1. Traffic is initialized on pc2 (172.16.200.185) going to pc1 (10.1.100.188).

**Expected result:**

In the logs, user *test2* is shown as the destination user (`dstuser`). No destination group (`dstgroup`) is logged because no RSSO user is logged in on pc2, so the traffic from pc2 is unauthenticated.

**To verify the results:**

**1.** In the GUI, go to *Log & Report > Forward Traffic* and view the details of an entry with 172.16.200.185 (pc2) as the source.

<!-- page 4647 -->

**2.** In the *Other* section, *Destination User* is *test2* and no destination group is shown.

**3.** The log message shows the destination user:

```
1: date=2020-05-22 time=07:38:06 logid="0000000020" type="traffic" subtype="forward"
level="notice" vd="root" eventtime=1590158286585506922 tz="-0700" srcip=172.16.200.185
identifier=1 srcintf="port9" srcintfrole="undefined" dstip=10.1.100.188 dstintf="port10"
dstintfrole="undefined" srccountry="Reserved" dstcountry="Reserved" sessionid=4395 proto=1
action="accept" policyid=3 policytype="policy" poluuid="d4f18e1e-9c36-51ea-6ec0-3a354d5910ee"
policyname="pol2" dstuser="test2" dstauthserver="root" service="PING" trandisp="snat"
transip=10.1.100.1 transport=0 duration=128 sentbyte=7620 rcvdbyte=5220 sentpkt=127 rcvdpkt=87
appcat="unscanned" sentdelta=7620 rcvddelta=5220
```

### Scenario 3

In this scenario, RSSO user *test2* in group *rsso-grp1* is authenticated on pc1, and user *test3* in group *rsso-grp2* is authenticated on pc2. Traffic flows from pc2 to pc1.

**Expected result:**

In the logs, user *test3* is shown as the source user in the *rsso-grp1* group. User *test2* is shown as destination user (`dstuser`) in the *rsso-grp1* destination group (`dstgroup`). The destination group is logged because an RSSO user is logged in to pc2.

**To verify the results:**

**1.** In the GUI, go to *Log & Report > Forward Traffic* and view the details of an entry with 172.16.200.185 (pc2) as the source. **2.** In the *Source* section, *User* is *test3* and *Group* is the *rsso-grp2*. In the *Other* section, *Destination User* is *test2* and *Destination Group* is *rsso-grp1*.

<!-- page 4648 -->

**3.** The log message shows both the source and the destination users and groups:

```
8: date=2020-05-25 time=14:23:07 logid="0000000013" type="traffic" subtype="forward"
level="notice" vd="vdom1" eventtime=1590441786958007914 tz="-0700" srcip=172.16.200.185
srcport=64096 srcintf="port9" srcintfrole="undefined" dstip=10.1.100.188 dstport=80
dstintf="port10" dstintfrole="undefined" srccountry="Reserved" dstcountry="Reserved"
sessionid=112445 proto=6 action="close" policyid=3 policytype="policy" poluuid="5894c368-9eca-
51ea-fb4c-ec5a6c1d5043" policyname="pol2" user="test3" group="rsso-grp2" authserver="vdom1"
dstuser="test2" dstgroup="rsso-grp1" dstauthserver="vdom1" service="HTTP" trandisp="snat"
transip=10.1.100.1 transport=64096 duration=1 sentbyte=328 rcvdbyte=563 sentpkt=6 rcvdpkt=5
appcat="unscanned" dsthwvendor="VMware" dstosname="Windows" dstswversion="7"
masterdstmac="00:0c:29:44:be:b9" dstmac="00:0c:29:44:be:b9" dstserver=0
```

## Destination user information in UTM logs

The `dstuser` field in UTM logs records the username of a destination device when that user has been authenticated on the FortiGate.

In the following example topology, the user, bob, is authenticated on a client computer. The user, guest, is authenticated on the server. Log are collected for AV and IPS in flow inspection mode. Logs are collected for application control and web filter in proxy mode.

<!-- page 4649 -->

**To configure the RADIUS user and user groups:**

**1.** Configure the RADIUS server:

```
config user radius
    edit "Ubuntu_docker"
        set server "172.16.200.240"
        set secret ************
    next
end
```

**2.** Configure the local user:

```
config user local
    edit "guest"
        set type password
        set passwd ************
    next
end
```

**3.** Configure the RADIUS user groups:

```
config user group
    edit "RADIUS_User_Group"
        set member "Ubuntu_docker"
    next
    edit "Local_User"
        set member "guest"
    next
end
```

### Flow inspection mode

**To verify AV and IPS logs in flow mode:**

**1.** Configure the firewall policies:

```
config firewall policy
    edit 1
        set name "WAN_out"
        set srcintf "dmz"
        set dstintf "wan1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set ssl-ssh-profile "deep-inspection"
        set av-profile "g-default"
        set ips-sensor "sensor-11"
        set nat enable
        set groups "RADIUS_User_Group" "Local_User"
    next
    edit 3
        set name "WAN_in"
        set srcintf "wan1"
        set dstintf "dmz"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set nat enable
        set groups "RADIUS_User_Group" "Local_User"
    next
end
```

<!-- page 4650 -->
**2.** Verify the AV log:

```
date=2021-09-14 time=16:37:25 eventtime=1631662646131356720 tz="-0700" logid="0211008192"
type="utm" subtype="virus" eventtype="infected" level="warning" vd="vdom1" policyid=1
msg="File is infected." action="blocked" service="HTTP" sessionid=4613 srcip=10.1.100.72
dstip=172.16.200.75 srcport=60086 dstport=80 srcintf="dmz" srcintfrole="undefined"
dstintf="wan1" dstintfrole="undefined" srcuuid="877d43a4-c2f9-51eb-f78f-e09794924d8a"
dstuuid="877d43a4-c2f9-51eb-f78f-e09794924d8a" proto=6 direction="incoming"
filename="eicar.com" quarskip="Quarantine-disabled" virus="EICAR_TEST_FILE" viruscat="Virus"
dtype="av-engine" ref="http://www.fortinet.com/ve?vn=EICAR_TEST_FILE" virusid=2172
url="http://172.16.200.75/eicar.com" profile="g-default" user="bob" group="RADIUS_User_Group"
authserver="Ubuntu_docker" dstuser="guest" agent="Wget/1.17.1"
analyticscksum="275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f"
analyticssubmit="false" crscore=50 craction=2 crlevel="critical"
```

**3.** Verify the IPS log:

```
date=2021-09-14 time=16:56:06 eventtime=1631663765992499880 tz="-0700" logid="0419016384"
type="utm" subtype="ips" eventtype="signature" level="alert" vd="vdom1" severity="info"
srcip=10.1.100.72 srccountry="Reserved" dstip=172.16.200.75 srcintf="dmz"
srcintfrole="undefined" dstintf="wan1" dstintfrole="undefined" sessionid=7881 action="dropped"
proto=6 service="HTTP" policyid=1 attack="Eicar.Virus.Test.File" srcport=60092 dstport=80
direction="incoming" attackid=29844 profile="sensor-11"
ref="http://www.fortinet.com/ids/VID29844" user="bob" group="RADIUS_User_Group"
authserver="Ubuntu_docker" dstuser="guest" incidentserialno=17825794 attackcontextid="2/2"
attackcontext="dGVudC1MZW5ndGg6IDY4DQpLZWVwLUFsaXZlOiB0aW1lb3V0PTUsIG1heD0xMDANCkNvbm5lY3Rpb24
6IEtlZXAtQWxpdmUNCkNvbnRlbnQtVHlwZTogYXBwbGljYXRpb24veC1tc2Rvcy1wcm9ncmFtDQoNClg1TyFQJUBBUFs0X
FBaWDU0KFBeKTdDQyk3fSRFSUNBUi1TVEFOREFSRC1BTlRJVklSVVMtVEVTVC1GSUxFISRIK0gqPC9QQUNLRVQ+"
```

<!-- page 4651 -->
### Proxy inspection mode

**To verify application control and web filter logs in proxy mode:**

**1.** Configure the firewall policies:

```
config firewall policy
    edit 1
        set name "WAN_out"
        set srcintf "dmz"
        set dstintf "wan1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set ssl-ssh-profile "deep-inspection"
        set av-profile "g-default"
        set application-list "g-default"
        set webfilter-profile "1"
        set nat enable
        set groups "RADIUS_User_Group" "Local_User"
    next
    edit 3
        set name "WAN_in"
        set srcintf "wan1"
        set dstintf "dmz"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set inspection-mode proxy
        set logtraffic all
        set nat enable
        set groups "RADIUS_User_Group" "Local_User"
    next
end
```

**2.** Verify the application control log:

```
date=2021-09-14 time=17:05:45 eventtime=1631664345570951500 tz="-0700" logid="1059028704"
type="utm" subtype="app-ctrl" eventtype="signature" level="information" vd="vdom1" appid=38783
user="bob" group="RADIUS_User_Group" authserver="Ubuntu_docker" dstuser="guest"
srcip=10.1.100.72 dstip=172.16.200.75 srcport=60098 dstport=80 srcintf="dmz"
srcintfrole="undefined" dstintf="wan1" dstintfrole="undefined" proto=6 service="HTTP"
direction="outgoing" policyid=1 sessionid=10871 applist="g-default" action="pass"
appcat="General.Interest" app="Wget" hostname="172.16.200.75" incidentserialno=17825796
url="/eicar.com" msg="General.Interest: Wget," apprisk="low"
```

<!-- page 4652 -->
**3.** Verify the web filter log:

```
date=2021-09-14 time=17:14:46 eventtime=1631664886585770420 tz="-0700" logid="0315012546"
type="utm" subtype="webfilter" eventtype="urlfilter" level="information" vd="vdom1"
urlfilteridx=1 urlfilterlist="Auto-webfilter-urlfilter_caex0ojl5" policyid=1 sessionid=15251
user="bob" group="RADIUS_User_Group" authserver="Ubuntu_docker" dstuser="guest"
srcip=10.1.100.72 srcport=60106 srcintf="dmz" srcintfrole="undefined" srcuuid="877d43a4-c2f9-
51eb-f78f-e09794924d8a" dstip=172.16.200.75 dstport=80 dstintf="wan1" dstintfrole="undefined"
dstuuid="877d43a4-c2f9-51eb-f78f-e09794924d8a" proto=6 service="HTTP" hostname="172.16.200.75"
profile="1" action="passthrough" reqtype="direct" url="http://172.16.200.75/eicar.com"
sentbyte=149 rcvdbyte=0 direction="outgoing" msg="URL was allowed because it is in the URL
filter list"
```

## Message ID in UTM logs

FortiOS logs the message ID (`messageid`) field in UTM logs under the email filter, file filter, and DLP subtypes. The message ID can be used with FortiMail to locate an undesired email. The message ID can also be used with FortiAnalyzer to trace the email and locate the device that sent the undesired traffic.

**To view the message ID:**

**1.** Go to *Log & Report > Security Events* and select *Logs*. **2.** Set the filters to display the email filter, file filter, or DLP subtypes. In this example, the *Anti-Spam* and *Disk* filters are set to display an entry with the *Message ID* field.

**3.** Select the log, and click *Details*. The *Message ID* field is displayed.

Following are examples of the message ID (`messageid`) field in email filter, file filter, and DLP logs:

<!-- page 4653 -->

- Email filter logs:

```
1: date=2024-05-27 time=15:20:30 eventtime=1716848430551966694 tz="-0700" logid="0512020481"
type="utm" subtype="emailfilter" eventtype="email" level="information" vd="vdom1" policyid=1
poluuid="12c1682e-18a5-51ef-dc3d-459a4231c9e6" policytype="policy" sessionid=162
srcip=10.1.100.22 srcport=41344 srccountry="Reserved" srcintf="port21" srcintfrole="undefined"
srcuuid="f29a920a-18a4-51ef-4fca-8c6dc5db9e26" dstip=172.16.200.55 dstport=25
dstcountry="Reserved" dstintf="port17" dstintfrole="undefined" dstuuid="f29a920a-18a4-51ef-
4fca-8c6dc5db9e26" proto=6 service="SMTP" profile="730866" action="log-only"
from="testpc3@qa.fortinet.com" to="testpc3@qa.fortinet.com" sender="testpc3@qa.fortinet.com"
recipient="testpc3@qa.fortinet.com" messageid="<20240527222030.000384@spam_pc1>"
direction="outgoing" msg="general email log" subject="testcase215001" size="246"
attachment="no"
```

- File filter logs:

```
1: date=2024-05-27 time=18:52:21 eventtime=1716861141191537397 tz="-0700" logid="1900064001"
type="utm" subtype="file-filter" eventtype="file-filter" level="notice" vd="vdom1" policyid=1
poluuid="12c1682e-18a5-51ef-dc3d-459a4231c9e6" policytype="policy" sessionid=536
srcip=10.1.100.22 srcport=55966 srccountry="Reserved" srcintf="port21" srcintfrole="undefined"
srcuuid="f29a920a-18a4-51ef-4fca-8c6dc5db9e26" dstip=172.16.200.55 dstport=25
dstcountry="Reserved" dstintf="port17" dstintfrole="undefined" dstuuid="f29a920a-18a4-51ef-
4fca-8c6dc5db9e26" proto=6 service="SMTP" profile="msgId_test" direction="outgoing"
action="log-only" from="testpc3@qa.fortinet.com" to="testpc3@qa.fortinet.com"
sender="testpc3@qa.fortinet.com" recipient="testpc3@qa.fortinet.com"
messageid="<20240528015221.001679@spam_pc1>" subject="703400" attachment="no"
rulename="bannedFiles" filesize=105749 filetype="jpeg" msg="File was detected by file filter."
```

- DLP logs:

```
1: date=2024-05-28 time=11:59:50 eventtime=1716922790136310107 tz="-0700" logid="0954024576"
type="utm" subtype="dlp" eventtype="dlp" level="warning" vd="vdom1" ruleid=1 rulename="test_
exe" dlpextra="Sensor 'test' matching any: ('Test-Dictionary'=1) >= 1; match."
filtertype="sensor" filtercat="message" severity="medium" policyid=1 poluuid="12c1682e-18a5-
51ef-dc3d-459a4231c9e6" policytype="policy" sessionid=1976 epoch=1523674618 eventid=2
srcip=10.1.100.22 srcport=52998 srccountry="Reserved" srcintf="port21" srcintfrole="undefined"
srcuuid="f29a920a-18a4-51ef-4fca-8c6dc5db9e26" dstip=172.16.200.55 dstport=25
dstcountry="Reserved" dstintf="port17" dstintfrole="undefined" dstuuid="f29a920a-18a4-51ef-
4fca-8c6dc5db9e26" proto=6 service="SMTP" filetype="N/A" direction="outgoing" action="block"
from="testpc3@qa.fortinet.com" to="testpc3@qa.fortinet.com" sender="testpc3@qa.fortinet.com"
recipient="testpc3@qa.fortinet.com" messageid="<20240528185950.007871@spam_pc1>"
subject="731047" attachment="no" profile="testing"
```

## Log fields for long-live sessions

Logging of long-live session statistics can be enabled or disabled in traffic logs.

```
config log setting
     set long-live-session-stat {enable | disable}
end
```

When enabled, traffic logs include the following fields of statistics for long-live sessions:

<!-- page 4654 -->

| Duration delta (`durationdelta`) | Displays the time in seconds between the last session log and the current session log. |
|---|---|
| Sent packet delta (`sentpktdelta`) | Displays the number of sent packets. When the number of packets reported in the `sentpktdelta` field matches the number of packets reported in the `sentpkt` field, it shows no missing logs. |
| Received packet delta (`rcvdpktdelta`) | Displays the number of received packets. When the number of packets reported in the `rcvdpktdelta` field matches the number of packets reported in the `rcvdpkt` field, it shows no missing logs. |

The long-live session fields enhance the granularity and accuracy of traffic longs to aid troubleshooting and analysis.

### Example

In this example, logging is enabled for long-live session statistics. Log ID 20 includes the new fields for long-live sessions.

**To log long-live session statistics:**

**1.** Enable logging of long-live session statistics:

```
config log setting
     set long-live-session-stat enable
end
```

**2.** View information in the logs: In the following example, log fields are filtered for log ID 0000000020 to displays the new fields of data. The `sentpkt` field displays `205` packets, and the `rcvdpkt` field displays `1130` packets. The new fields (`sentpktdelta=205` and `rcvdpktdelta=1130`) display the same number of packets, which shows no logs have been lost. The `durationdelta` shows `120` seconds between the last session log and the current session log.

```
# execute log filter device Disk
# execute log filter category 0
# execute log filter field subtype forward
# execute log filter field logid 0000000020
# execute log display
1 logs found.
1 logs returned.
1: date=2023-12-07 time=14:19:59 eventtime=1701987599439429340 tz="-0800" logid="0000000020"
type="traffic" subtype="forward" level="notice" vd="vdom1" srcip=10.1.100.22 srcport=53540
srcintf="wan2" srcintfrole="undefined" dstip=172.16.200.55 dstport=80 dstintf="wan1"
dstintfrole="undefined" srccountry="Reserved" dstcountry="Reserved" sessionid=296 proto=6
action="accept" policyid=1 policytype="policy" poluuid="e538d622-53eb-51ee-8adc-f8fbb0f22fdd"
policyname="B-out" service="HTTP" trandisp="snat" transip=172.16.200.2 transport=53540
duration=120 sentbyte=10855 rcvdbyte=1397640 sentpkt=205 rcvdpkt=1130 appcat="unscanned"
sentdelta=10855 rcvddelta=1397640 durationdelta=120 sentpktdelta=205 rcvdpktdelta=1130
```

<!-- page 4655 -->
## Generate unique user name for anonymized logs

With the `anonymization-hash` option, user fields in logs can be anonymized by generating a hash based on the user name and salt value. The hash for the same user will generate the same hash value, allowing the anonymized user to be correlated between logs.

```
config log setting
    set user-anonymize enable
    set anonymization-hash <salt string>
end
```

### Example

In this example, user names are encrypted in traffic and event logs using the `anonymization-hash` option.

**To encrypt the user name for logs in the GUI:**

**1.** Configure the hash anonymization in the CLI:

```
config log setting
    set user-anonymize enable
    set anonymization-hash "random"
end
```

**2.** Configure a firewall policy with a user as a source: **a.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **b.** For *Source*, select a user. **c.** In the *Security Profiles* section, enable *AntiVirus* and select a profile. **d.** Configure the other settings as needed. **e.** Click *OK*. **3.** Verify the forward traffic log: **a.** Go to *Log & Report > Forward Traffic*. **b.** Select an entry and double-click to view the log details. The user name has a hashed value of e8557d12f6551b2d. **4.** Verify the antivirus traffic log:

<!-- page 4656 -->

**a.** Go to *Log & Report > AntiVirus*. **b.** Select an entry and double-click to view the log details. The user name has the same hashed value. Hovering over the user name displays a *No user information* tooltip. **5.** Verify the event log: **a.** Go to *Log & Report > Events > System Events*. **b.** Select an entry and double-click to view the log details. The administrative user has a hashed value of 6a4d668735f5517a.

**To encrypt the user name for logs in the CLI:**

**1.** Configure the hash anonymization:

```
config log setting
    set user-anonymize enable
    set anonymization-hash "random"
end
```

**2.** Configure a firewall policy with a user as a source:

```
config firewall policy
    edit 1
        set name "WAN_out"
        set srcintf "dmz"
        set dstintf "wan1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set srcaddr6 "all"
        set dstaddr6 "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set ssl-ssh-profile "deep-inspection"
        set av-profile "g-default"
        set nat enable
        set users "bob"
    next
end
```

**3.** Verify the forward traffic log. The user name has a hashed value of e8557d12f6551b2d:

```
date=2021-09-09 time=15:24:52 eventtime=1631226292981803646 tz="-0700" logid="0000000013"
type="traffic" subtype="forward" level="notice" vd="vdom1" srcip=10.1.100.72 srcport=33250
srcintf="dmz" srcintfrole="undefined" dstip=172.16.200.75 dstport=80 dstintf="wan1"
dstintfrole="undefined" srccountry="Reserved" dstcountry="Reserved" sessionid=383 proto=6
action="client-rst" policyid=1 policytype="policy" poluuid="12f6f924-c2fb-51eb-6e06-
3b997d55d5f4" policyname="WAN_out" user="e8557d12f6551b2d" dstuser="e8557d12f6551b2d"
service="HTTP" trandisp="snat" transip=172.16.200.7 transport=33250 duration=1 sentbyte=469
rcvdbyte=6331 sentpkt=6 rcvdpkt=8 appcat="unscanned" wanin=369 wanout=149 lanin=149 lanout=149
utmaction="block" countav=1 crscore=50 craction=2 srchwvendor="VMware" osname="Linux"
mastersrcmac="**:**:**:**:**:**" srcmac="**:**:**:**:**:**" srcserver=0 dsthwvendor="VMware"
dstosname="Linux" masterdstmac="**:**:**:**:**:**" dstmac="**:**:**:**:**:**" dstserver=0
utmref=0-28
```

<!-- page 4657 -->
**4.** Verify the antivirus traffic log. The user name has the same hashed value:

```
date=2021-09-09 time=15:24:51 eventtime=1631226291945007723 tz="-0700" logid="0211008192"
type="utm" subtype="virus" eventtype="infected" level="warning" vd="vdom1" policyid=1
msg="File is infected." action="blocked" service="HTTP" sessionid=383 srcip=10.1.100.72
dstip=172.16.200.75 srcport=33250 dstport=80 srcintf="dmz" srcintfrole="undefined"
dstintf="wan1" dstintfrole="undefined" srcuuid="877d43a4-c2f9-51eb-f78f-e09794924d8a"
dstuuid="877d43a4-c2f9-51eb-f78f-e09794924d8a" proto=6 direction="incoming"
filename="eicar.com" quarskip="File-was-not-quarantined" virus="EICAR_TEST_FILE"
viruscat="Virus" dtype="av-engine" ref="http://www.fortinet.com/ve?vn=EICAR_TEST_FILE"
virusid=2172 url="http://172.16.200.75/eicar.com" profile="g-default" user="e8557d12f6551b2d"
dstuser="e8557d12f6551b2d" agent="Wget/1.17.1" analyticssubmit="false" crscore=50 craction=2
crlevel="critical"
```

**5.** Verify the event log. The administrative user has a hashed value of 6a4d668735f5517a:

```
date=2021-09-09 time=09:59:09 eventtime=1631206750109938510 tz="-0700" logid="0100032001"
type="event" subtype="system" level="information" vd="vdom1" logdesc="Admin login successful"
sn="**********" user="6a4d668735f5517a" ui="https(10.6.30.254)" method="https"
srcip=10.6.30.254 dstip=10.6.30.107 action="login" status="success" reason="none"
profile="super_admin" msg="Administrator 6a4d668735f5517a logged in successfully from https
(10.6.30.254)"
```

If `user-anonymize` is enabled in the log settings and `anonymization-hash` is left blank, the user name is displayed as anonymous in the logs.

**Sample traffic log:**

```
date=2021-09-09 time=11:27:44 eventtime=1631212064444723180 tz="-0700" logid="0000000013"
type="traffic" subtype="forward" level="notice" vd="vdom1" srcip=10.1.100.72 srcport=33246
srcintf="dmz" srcintfrole="undefined" dstip=172.16.200.75 dstport=80 dstintf="wan1"
dstintfrole="undefined" srccountry="Reserved" dstcountry="Reserved" sessionid=1337 proto=6
action="client-rst" policyid=1 policytype="policy" poluuid="12f6f924-c2fb-51eb-6e06-3b997d55d5f4"
policyname="WAN_out" user="anonymous" dstuser="anonymous" service="HTTP" trandisp="snat"
transip=172.16.200.7 transport=33246 duration=1 sentbyte=469 rcvdbyte=6331 sentpkt=6 rcvdpkt=8
appcat="unscanned" wanin=369 wanout=149 lanin=149 lanout=149 utmaction="block" countav=1
crscore=50 craction=2 srchwvendor="VMware" osname="Linux" mastersrcmac="**:**:**:**:**:**"
srcmac="**:**:**:**:**:**" srcserver=0 dsthwvendor="VMware" dstosname="Linux"
masterdstmac="**:**:**:**:**:**" dstmac="**:**:**:**:**:**" dstserver=0 utmref=0-14
```

**Sample UTM log:**

```
date=2021-09-09 time=11:27:43 eventtime=1631212063400129220 tz="-0700" logid="0211008192"
type="utm" subtype="virus" eventtype="infected" level="warning" vd="vdom1" policyid=1 msg="File is
infected." action="blocked" service="HTTP" sessionid=1337 srcip=10.1.100.72 dstip=172.16.200.75
srcport=33246 dstport=80 srcintf="dmz" srcintfrole="undefined" dstintf="wan1"
dstintfrole="undefined" srcuuid="877d43a4-c2f9-51eb-f78f-e09794924d8a" dstuuid="877d43a4-c2f9-
51eb-f78f-e09794924d8a" proto=6 direction="incoming" filename="eicar.com" quarskip="File-was-not-
quarantined" virus="EICAR_TEST_FILE" viruscat="Virus" dtype="av-engine"
ref="http://www.fortinet.com/ve?vn=EICAR_TEST_FILE" virusid=2172
url="http://172.16.200.75/eicar.com" profile="g-default" user="anonymous" dstuser="anonymous"
agent="Wget/1.17.1" analyticssubmit="false" crscore=50 craction=2 crlevel="critical"
```

<!-- page 4658 -->
**Sample event log:**

```
date=2021-09-09 time=11:27:26 eventtime=1631212046861637260 tz="-0700" logid="0100032102"
type="event" subtype="system" level="alert" vd="vdom1" logdesc="Configuration changed"
user="anonymous" ui="jsconsole" msg="Configuration is changed in the anonymous session"
```

## Configuring syslog overrides for VDOMs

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

- Non-management VDOM with use-management-vdom disabled on page 4659

- Non-management VDOM with use-management-vdom enabled on page 4659

- Non-management VDOM with mix of use-management-vdom enabled and disabled on page 4660

All scenarios use the following IP addresses:

- Global syslog server: 10.6.30.22

- Root VDOM gateway: 192.168.5.254

- Management VDOM (vdom1) gateway: 172.16.200.254

<!-- page 4659 -->

### Non-management VDOM with use-management-vdom disabled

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

### Non-management VDOM with use-management-vdom enabled

In this example, a global syslog server is enabled. For the root VDOM, an override syslog server and `use-management-vdom` are enabled. For the management VDOM, two override syslog servers are enabled. With this configuration, logs are sent to the following locations:

- All VDOMs, except root and management VDOMs, send logs to the global syslog server (10.6.30.22).

- The root VDOM cannot send logs to syslog servers because the servers are not reachable through the management VDOM. To send logs to 192.168.5.44, set *use-management-vdom* to *disable* for the root VDOM. Alternately, configure the root VDOM to use an override syslog server that is reachable through the management VDOM.

- The management VDOM sends logs to the override syslog server at 172.16.200.55.

<!-- page 4660 -->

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

### Non-management VDOM with mix of use-management-vdom enabled and disabled

In this example, a global syslog server is enabled. For the root VDOM, three override syslog servers are enabled with a mix of `use-management-vdom` set to `enabled` and `disabled`. For the management VDOM, an override syslog server is enabled. With this configuration, logs are sent from non-management VDOMs to both global and VDOM-override syslog servers. The logs are sent to the following locations:

- All VDOMs, except the root and management VDOMs, send logs to the global syslog server (10.6.30.22).

- The root VDOM sends logs to the following syslog servers:

- For syslogd, logs are sent to the root VDOM override server at 192.168.5.44 because `use-management-vdom` is disabled.

- For syslogd2, logs are sent through the management VDOM to the root VDOM override server at 172.16.200.55 and to the syslog server reachable by the management VDOM because `use-management-vdom` is enabled.

- For syslogd3, logs are sent through the management VDOM to the root VDOM override syslog server at 10.6.30.22 and to the syslog server reachable by the management VDOM because `use-management-vdom` is enabled.

- The management VDOM (vdom1) sends logs to the override syslog server at 172.16.200.55.

<!-- page 4661 -->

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

## Logging MAC address flapping events

FortiOS logs MAC address flapping events when a device’s MAC address is learned on different interfaces within the MAC address table in transparent mode. The log provides comprehensive details about the event, such as the specific MAC address involved, the ports where the flapping occurred, and the exact time of the

<!-- page 4662 -->

event. This enhancement assists network administrators in quickly identifying and addressing related issues, thereby enhancing network stability and performance.

### Example

In this example, the end user initiates internet traffic from PC1, which has an authentic MAC address. Subsequently, the user generates internet traffic from PC2 using a packet manipulation tool, such as Scapy, but with the spoofed MAC address of PC1. This event is successfully identified and logged by FortiGate running in transparent (TP) mode.

**To view the logs:**

```
# execute log filter category 1
# execute log filter start-line 1
# execute log display
36 logs found.
10 logs returned.
1: date=2024-03-26 time=14:05:33 eventtime=1711487133347757075 tz="-0700" logid="0100022970"
type="event" subtype="system" level="information" vd="vdom1" logdesc="MAC flapping"
service="kernel" mac="00:0c:29:90:21:c3" src_int="port1" msg="The incoming port of MAC address
00:0c:29:90:21:c3 has been switched from port2 to port1"
```

## Incorporating endpoint device data in the web filter UTM logs

Endpoint device data, including hostname and MAC address, have been incorporated in the web filter UTM logs. Endpoint device data can be incorporated in the logs using the following:

```
config log setting
    set extended-utm-log {enable | disable}
end
```

To incorporate endpoint device data in the web filter UTM logs, ensure a firewall policy with a web filter profile is configured and *Device detection* is configured on the interfaces. *Device detection* can be configured in *Network > Interfaces* and the CLI.

<!-- page 4663 -->

When this command is enabled, the `srcmac` and `srcname` fields are included in the web filter UTM logs:

```
1: date=2024-04-04 time=09:34:31 eventtime=1712248470720798942 tz="-0700" logid="0316013056"
type="utm" subtype="webfilter" eventtype="ftgd_blk" level="warning" vd="vdom1" policyid=1
poluuid="9f550138-ed67-51ee-b593-e4c9c3cd549f" policytype="policy" sessionid=20910
srcip=10.1.100.123 srcport=59705 srccountry="Reserved" srcintf="port2" srcintfrole="undefined"
srcuuid="04df25b6-ed67-51ee-3006-8c2d12813f90" srcmac="00:0c:29:06:7e:5b" srcname="AVPC3"
dstip=52.201.199.27 dstport=443 dstcountry="United States" dstintf="port1" dstintfrole="undefined"
dstuuid="04df25b6-ed67-51ee-3006-8c2d12813f90" proto=6 httpmethod="GET" service="HTTPS"
hostname="www.httpbin.org" agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36
(KH" profile="webfilter" action="blocked" reqtype="referral"
url="https://www.httpbin.org/favicon.ico" referralurl="https://www.httpbin.org/" sentbyte=2088
rcvdbyte=5709 direction="outgoing" msg="URL belongs to a denied category in policy"
ratemethod="domain" cat=52 catdesc="Information Technology"
```

Likewise, the *Device* column is populated with the endpoint hostname information in the *Log & Report > Security* *Events > Logs* table:

When this command is disabled, the new fields are excluded from the web filter UTM logs and the *Device* column does not display the client hostname information. The command is disabled by default.

## Logging detection of duplicate IPv4 addresses

FortiOS can log each detection of duplicate IPv4 addresses on physical interfaces and VLAN interfaces in the event log under the new log ID 32701.

```
config system global
    set ip-conflict-detection {enable | disable}
end
```

| **Command** | **Description** |
|---|---|
| `ip-conflict-detection` `{enable \| disable}` | Enable/disable logging of IPv4 address conflict detection. |

FortiOS uses the following methods to detect duplicate IPv4 addresses, and can generate a log for each detection:

| **Detection method** | **Description** |
|---|---|
| Active | Detection of duplicate physical and VLAN IPv4 addresses on FortiGate is triggered when: |
| **Detection method** | **Description** |
|  | • FortiOS starts • The miglogd daemon restarts • A new physical interface is created • A physical interface status changes to up • A physical interface configuration changes • The `diagnose test app miglogd 55` command is run |
| Passive | Detection of duplicate IPv4 address on a client is triggered when a device connected to FortiGate attempts to use an IPv4 address that is already in use. FortiOS identifies duplicate IPv4 addresses by monitoring the Gratuitous ARP packet. When the source IP in the Gratuitous ARP packet is duplicated in the cache, but the source MAC address is different, then the IP address is considered a duplicate. In addition to physical interfaces, passive detection is also valid for VLAN. |

<!-- page 4664 -->

In addition, a packet can be sent to the SNMP host when the SNMP event is set to `interface`.

The `config system snmp community` command includes a new `interface` event:

```
config system snmp community
    edit 1
        set name "test"
        config hosts
            edit 1
                set ip 172.18.71.107 255.255.255.0
            next
        end
        config hosts6
            edit 1
            next
        end
        set events {interface}
    next
end
```

| **Command** | **Description** |
|---|---|
| `events {interface}` | Send a trap for interface events. |

The following new debug commands are also available:

| `diagnose test application` `miglogd 54` | Shows the cache for IPv4 address conflict detection. |
|---|---|
| `diagnose test application` `miglogd 55` | Executes an IPv4 address conflict detection. |

<!-- page 4665 -->

**To enable logging of IPv4 address conflicts:**

```
config system global
    set ip-conflict-detection enable
end
```

**To trigger an active detection and log of IPv4 conflicts:**

**1.** In FortiOS, go to *Network > Interfaces*, and double-click an interface, such as *wan1*, to open it for editing. **2.** In the *IP/Netmask* box, change the IP address from *172.16.200.2/24* to *172.16.200.55/24*. The following warning is displayed: *This IP address is already in use by device <MAC address>*.

**3.** Go to *Log & Report > System Events*. A *Duplicate IP address* log entry is displayed.

<!-- page 4666 -->

The same information is visible in the raw log

```
date=2024-04-30 time=18:08:56 eventtime=1714525736800388800 tz="-0700" logid="0100032701"
type="event" subtype="system" level="error" vd="vdom1" logdesc="Detected IP conflicts on FGT
interfaces." msg="Duplicate IP address 172.16.200.55 of MAC 02:42:ac:10:c8:37 was detected on
interface wan1, also in use by wan1 (e8:1c:ba:f2:65:b6)"
```

**To trigger a passive detection and log of IPv4 conflicts:**

**1.** On a client, change the interface. For example, change the interface from *192.168.5.44* to *192.168.5.100/24*.

**2.** Go to *Log & Report > System Events*. A *Duplicate IP address* log entry is displayed.

<!-- page 4667 -->

The same information is visible in the raw log

```
date=2024-04-30 time=18:00:08 eventtime=1714525207888886460 tz="-0700" logid="0100032701"
type="event" subtype="system" level="error" vd="vdom1" logdesc="Detected IP conflicts on FGT
interfaces." msg="Duplicate IP address 192.168.5.100 of MAC 00:0c:29:d3:30:4e was detected on
interface dmz, also in use by dmzVLAN (e8:1c:ba:f2:65:b4)"
```

**To configure SNMP traps for interfaces:**

**1.** Configure an SNMP host and set up an event trap for interface.

```
config system snmp community
    edit 1
        set name "test"
        config hosts
            edit 1
                set ip 172.16.200.55 255.255.255.0
            next
        end
        set events interface
    next
end
```

**To show the IPv4 address conflict detection cache:**

```
# diagnose test application miglogd 54
index
        IPv4 address
                        MAC
                                dev
                                        vlanid
50
        10.10.100.2
                        00:00:00:00:00:00
                                                Loopback2
58
        192.168.5.44
                        e8:1c:ba:f2:65:b4
                                                dmzVLAN 50
48
        10.255.1.1
                        00:00:00:00:00:00
                                                fortilink
51
        10.1.10.3
                        00:00:00:00:00:00
                                                Loopback3
8
        10.1.100.2
                        e8:1c:ba:f2:65:b7
                                                wan2
49
        10.10.10.2
                        00:00:00:00:00:00
                                                loopback
6
        10.6.30.107
                        e8:1c:ba:f2:65:b5
                                                mgmt
52
        192.168.100.99
                        e8:1c:ba:f2:65:bb
                                                lan
23
        10.2.2.2
                        e8:1c:ba:f2:65:c6
                                                x1
7
        172.16.200.2
                        e8:1c:ba:f2:65:b6
                                                wan1
```

<!-- page 4668 -->
**To execute an IPv4 address conflict detection:**

```
# diagnose test application miglogd 55
Sending probe for 10.10.100.2 via Loopback2.
Sending probe for 192.168.5.44 via dmzVLAN.
Sending probe for 10.255.1.1 via fortilink.
Sending probe for 10.1.10.3 via Loopback3.
Sending probe for 10.1.100.2 via wan2.
Sending probe for 10.10.10.2 via loopback.
Sending probe for 10.6.30.107 via mgmt.
Sending probe for 192.168.100.99 via lan.
Sending probe for 10.2.2.2 via x1.
Sending probe for 172.16.200.2 via wan1.
```

**To verify the trap has been sent:**

```
# diagnose debug application snmp -1
# diagnose debug enable
snmpd: queue is 2 entries long.
snmpd: queueing trap 8008000000000000@4295121097 (4295121097)
snmpd: queue is 3 entries long.
snmpd: dequeueing trap 8008000000000000@4295121097 (4295121097)
snmpd: sending to hosts: interface(1601)
snmpd: attempting v1 trap: interface(1601)
snmpd: trap from (172.16.200.1 -> 172.16.200.55)
snmpd: trap send(172.16.200.1:162 -> 172.16.200.55:162) bytes sent=264 total=264
snmpd: attempting v2c trap: interface(1601)
snmpd: get
               : system.3.0 -> () -> 0
snmpd: trap send(172.16.200.1:162 -> 172.16.200.55:162) bytes sent=288 total=288
```

## Including zone information fields in logs

Source and destination zone fields can be enabled for logs to enhance scalability and efficiency in log management. This reduces the need to search logs by individual interfaces within zones.

### CLI syntax

The *srczone* and *dstzone* fields can be enabled in logs using the following command:

```
config log setting
    set zone-name {enable | disable}
end
```

<!-- page 4669 -->
### Example

The following example demonstrates configuring zone information in a firewall policy and enabling it so that this information is displayed in the logs.

**To enable zone information fields in the logs:**

**1.** Enable the inclusion of the zone fields in logs:

```
config log setting
    set zone-name enable
end
```

**2.** Configure the zones:

```
config system zone
    edit "zone-1"
        set interface "port1" "port15"
    next
    edit "zone-2"
        set interface "port2" "port16"
    next
end
```

**3.** Apply the zones in a firewall policy:

```
config firewall policy
    edit 1
        set name "out"
        set srcintf "zone-1"
        set dstintf "zone-2"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set srcaddr6 "all"
        set dstaddr6 "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set av-profile "av"
        set logtraffic all
        set nat enable
    next
end
```

**4.** Review the traffic logs:

```
#execute log display
date=2025-05-29 time=11:51:21 eventtime=1748544681417779289 tz="-0700" logid="0000000013"
type="traffic" subtype="forward" level="notice" vd="vdom1" srcip=10.1.100.22 srcport=45970
srcintf="port1" srcintfrole="undefined" srczone="zone-1" dstip=172.16.200.44 dstport=22
dstintf="port2" dstintfrole="undefined" dstzone="zone-2" srccountry="Reserved"
dstcountry="Reserved" sessionid=2754 proto=6 action="close" policyid=1 policytype="policy"
poluuid="e12d3e48-3cb4-51f0-3e20-28d63a9401de" policyname="out" service="SSH" trandisp="snat"
transip=172.16.200.2 transport=45970 appcat="unscanned" duration=4 sentbyte=2621 rcvdbyte=2437
sentpkt=17 rcvdpkt=14
date=2025-05-29 time=11:52:15 eventtime=1748544734697773392 tz="-0700" logid="0000000013"
type="traffic" subtype="forward" level="notice" vd="vdom1" srcip=10.1.100.22 srcport=35680
srcintf="port1" srcintfrole="undefined" srczone="zone-1" dstip=172.16.200.55 dstport=80
dstintf="port2" dstintfrole="undefined" dstzone="zone-2" srccountry="Reserved"
dstcountry="Reserved" sessionid=2756 proto=6 action="close" policyid=1 policytype="policy"
poluuid="e12d3e48-3cb4-51f0-3e20-28d63a9401de" policyname="out" service="HTTP" trandisp="snat"
transip=172.16.200.2 transport=35680 appcat="unscanned" duration=30 sentbyte=1732
rcvdbyte=1972 sentpkt=30 rcvdpkt=8 utmaction="block" countav=1 crscore=50 craction=2
utmref=65528-28
```

<!-- page 4670 -->
**5.** Review the UTM logs:

```
#execute log display
date=2025-05-29 time=11:51:45 eventtime=1748544704623697175 tz="-0700" logid="0211008192"
type="utm" subtype="virus" eventtype="infected" level="warning" vd="vdom1" policyid=1
poluuid="e12d3e48-3cb4-51f0-3e20-28d63a9401de" policytype="policy" msg="File is infected."
action="blocked" service="HTTP" sessionid=2756 srcip=10.1.100.22 dstip=172.16.200.55
srcport=35680 dstport=80 srccountry="Reserved" dstcountry="Reserved" srcintf="port1"
srcintfrole="undefined" srczone="zone-1" dstintf="port2" dstintfrole="undefined"
dstzone="zone-2" srcuuid="85bf1200-90ae-51ef-7a00-759244bb35e4" dstuuid="85bf1200-90ae-51ef-
7a00-759244bb35e4" proto=6 direction="incoming" filename="eicar.com" checksum="6851cf3c"
quarskip="No-skip" virus="EICAR_TEST_FILE" viruscat="Virus" dtype="av-engine" itype="infected"
ref="https://fortiguard.com/encyclopedia/virus/2172" virusid=2172
url="http://172.16.200.55/virus/eicar.com" profile="av" agent="curl/7.68.0" httpmethod="GET"
analyticscksum="275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f"
analyticssubmit="false" crscore=50 craction=2 crlevel="critical"
```

**6.** Review the interface cache for zone information:

```
# diagnose test application miglogd 18
Network interface cache (version=6):
        ID=50, name=fortilink, phy=, role=undefined, vfid=0 type=2 detail=0
        ID=4, name=ha, phy=, role=undefined, vfid=0 type=0 detail=0
        ID=40, name=l2t.root, phy=, role=undefined, vfid=0 type=3 detail=0
        ID=44, name=l2t.vdom1, phy=, role=undefined, vfid=1 type=3 detail=0
        ID=48, name=l2t.vdom2, phy=, role=undefined, vfid=2 type=3 detail=0
        ID=3, name=mgmt, phy=, role=lan, vfid=1 type=0 detail=0
        ID=37, name=modem, phy=, role=undefined, vfid=0 type=0 detail=0
        ID=39, name=naf.root, phy=, role=undefined, vfid=0 type=3 detail=0
        ID=43, name=naf.vdom1, phy=, role=undefined, vfid=1 type=3 detail=0
        ID=47, name=naf.vdom2, phy=, role=undefined, vfid=2 type=3 detail=0
        ID=35, name=npu0_vlink0, phy=, role=undefined, vfid=0 type=0 detail=0
        ID=36, name=npu0_vlink1, phy=, role=undefined, vfid=0 type=0 detail=0
        ID=7, name=port1, phy=, role=undefined, vfid=1 type=0 detail=0, zone-name: zone-1,
zone_id:1, zone:zone-1
        ID=8, name=port2, phy=, role=undefined, vfid=1 type=0 detail=0, zone-name: zone-2,
zone_id:2, zone:zone-2
        ID=9, name=port3, phy=, role=undefined, vfid=0 type=0 detail=0
        ID=10, name=port4, phy=, role=undefined, vfid=0 type=0 detail=0
        ID=11, name=port5, phy=, role=undefined, vfid=2 type=0 detail=0
        ID=12, name=port6, phy=, role=undefined, vfid=0 type=0 detail=0
        ID=13, name=port7, phy=, role=undefined, vfid=0 type=0 detail=0
        ID=14, name=port8, phy=, role=undefined, vfid=0 type=0 detail=0
        ID=15, name=port9, phy=, role=undefined, vfid=0 type=0 detail=0
        ID=16, name=port10, phy=, role=undefined, vfid=0 type=0 detail=0
        ID=17, name=port11, phy=, role=undefined, vfid=0 type=0 detail=0
        ID=18, name=port12, phy=, role=undefined, vfid=0 type=0 detail=0
        ID=19, name=port13, phy=, role=undefined, vfid=0 type=0 detail=0
        ID=20, name=port14, phy=, role=undefined, vfid=0 type=0 detail=0
        ID=21, name=port15, phy=, role=undefined, vfid=1 type=0 detail=0, zone-name: zone-1,
zone_id:1, zone:zone-1
        ID=22, name=port16, phy=, role=undefined, vfid=1 type=0 detail=0, zone-name: zone-2,
zone_id:2, zone:zone-2
```

<!-- page 4671 -->
## Local in and local out logging

Traffic generated by the FortiGate (local out) or traffic destined for the FortiGate (local in) is not handled by the same policies as forward traffic (traffic that is intended to pass through the FortiGate).

While forward traffic is handled by the policies found in firewall policies, local in traffic is controlled using interface configuration, such as enabling or disabling Administrative access traffic (HTTPS, PING, SSH, and so on), as well as the local in policy. By default, local in policies exist to allow traffic enabled by interface settings and FortiGate services such as IPsec and central management. See Firewall policy on page 1796 and Local-in policy on page 1839.

Default local in policies do not have a policy ID and their logs will show `policyid=0`. This is not the same as the forward traffic firewall policies, where `policyid=0` is the implicit deny. User-defined local in policies will include a policy ID.

Local out logs are not filtered by the FortiGate and by default rely on routing table lookups to determine the egress interface that is used to initiate the connection. See Local out traffic on page 1435.

To enable local traffic logging and to review a sample local traffic log, see Traffic Logs > Local Traffic on page 4673.

### Logging local traffic per local-in policy

Starting in 7.6.0, local traffic logging can be configured for each local-in policy. This enables more precise and targeted logging by focusing on specific local-in policies that are most relevant to your needs.

Logging can be configured per local-in policy in the *Log & Report > Log Settings* page or by using the following commands:

<!-- page 4672 -->

```
config log setting
    set local-in-policy-log {enable | disable}
end
config firewall local-in-policy
    edit <id>
        set logtraffic {enable | disable}
    next
end
config firewall local-in-policy6
    edit <id>
        set logtraffic {enable | disable}
    next
end
```

For more information, see Logging local traffic per local-in policy on page 1849.
