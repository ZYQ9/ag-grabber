---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "Network"
title: "Cellular modems"
pages: [712, 733]
---

# Cellular modems

<!-- page 712 -->

The following topics include information about configuring and using cellular modems:

- Automatic LTE connection establishment on page 713

- Direct IP support for LTE/4G on page 713

- Cellular interface support for IPv6 on page 716

- Active SIM card switching on page 719

<!-- page 713 -->

- Airplane mode and LTE/BLE on page 727

- Upgrade modem firmware directly from FortiGuard on page 729

- External GNSS antenna for improved GPS accuracy on page 732

## Automatic LTE connection establishment

Establishing an LTE connection is now automated. When you insert a SIM card into FortiGate, FortiOS can obtain the Mobile Country Code (MCC) and Mobile Network Code (MNC) from the service provider's radio tower. FortiOS then uses the codes to look up the appropriate APN for the SIM card in a predefined table and automatically creates a wireless profile. Manual configuration is no longer needed, which simplifies the process of establishing an LTE connection.

## Direct IP support for LTE/4G

Direct IP is a public IP address that is assigned to a computing device, which allows the device to directly access the internet.

When an LTE modem is enabled in FortiOS, a DHCP interface is created. As a result, the FortiGate can acquire direct IP (which includes IP, DNS, and gateway) from the LTE network carrier.

Since some LTE modems require users to input the access point name (APN) for the LTE network, the LTE modem configuration allows you to set the APN.

LTE modems can only be enabled by using the CLI.

DHCP relay packet flow through the modem interface can be enabled from the CLI using the `dhcp-relay` command.

```
config system lte-modem
    set dhcp-relay enable
end
```

**To enable direct IP support using the CLI:**

**1.** Enable the LTE modem:

```
config system lte-modem
  set status enable
end
```

<!-- page 714 -->
**2.** Check that the LTE interface was created:

```
config system interface
  edit "wwan"
    set vdom "root"
    set mode dhcp
    set status down
    set distance 1
    set type physical
    set snmp-index 23
  next
end
```

Shortly after the LTE modem joins its carrier network, `wwan` is enabled and granted direct IP:

```
config system interface
    edit wwan
        get
name
                    : wwan
....
ip
                    : 100.112.75.43 255.255.255.248
....
status
                    : up
....
defaultgw
                    : enable
DHCP Gateway
                    : 100.112.75.41
Lease Expires
                    : Thu Feb 21 19:33:27 2019
dns-server-override : enable
Acquired DNS1
                    : 184.151.118.254
Acquired DNS2
                    : 70.28.245.227
....
```

PCs can reach the internet via the following firewall policy:

```
config firewall policy
  edit 5
    set name "LTE"
    set srcintf "port9"
    set dstintf "wwan"
    set srcaddr "all"
    set dstaddr "all"
    set action accept
    set schedule "always"
    set service "ALL"
    set utm-status enable
    set fsso disable
    set nat enable
  next
end
```

<!-- page 715 -->
### Sample LTE interface

When an LTE modem is enabled, you can view the LTE interface in the GUI and check the acquired IP, DNS, and gateway.

**To view the LTE interface in the GUI:**

**1.** Go to *Network > Interfaces*. **2.** Double-click the LTE interface (*wwan*) to view the properties. **3.** Look in the *Address* section to see the *Obtained IP/Netmask*, *Acquired DNS*, and *Default Gateway*. **4.** Click *Return*.

**To configure the firewall policy that uses the LTE interface:**

**1.** Go to *Policy & Objects > Firewall Policy*. **2.** Edit the LTE policy. **3.** In the *Outgoing Interface* field, select the interface (`wwan` in this example). **4.** Configure the rest of the policy as needed.

**5.** Click *OK*.

### Limitations

- Most LTE modems have a preset APN in their SIM card. Therefore, the APN does not need to be set in the FortiOS configuration. In cases where the internet cannot be accessed, consult with your carrier and set the APN in the LTE modem configuration (for example, inet.bell.ca):

```
config system lte-modem
  set status enable
  set apn "inet.bell.ca"
end
```

- Some models, such as the FortiGate 30E-3G4G, have built-in LTE modems. In this scenario, the LTE modem is enabled by default. The firewall policy via the LTE interface is also created by default. Once you plug in a

<!-- page 716 -->

SIM card, your network devices can connect to the internet.

**Sample FortiGate 30E-3G4G default configuration:**

```
config system lte-modem
  set status enable
  set extra-init ''
  set manual-handover disable
  set force-wireless-profile 0
  set authtype none
  set apn ''
  set modem-port 255
  set network-type auto
  set auto-connect disable
  set gpsd-enabled disable
  set data-usage-tracking disable
  set gps-port 255
end
config firewall policy
....
  edit 3
    set srcintf "internal"
    set dstintf "wwan"
    set srcaddr "all"
    set dstaddr "all"
    set action accept
    set schedule "always"
    set service "ALL"
    set nat enable
  next
end
```

## Cellular interface support for IPv6

The cellular interface of FG-40F-3G4G devices supports IPv6.

```
config system lte-modem
    set pdptype {IPv4 | IPv6 | IPv4v6}
end
```

| `pdptype` | Specify the Packet Data Protocol (PDP) for the cellular interface: • `IPv4`: use only IPv4. • `IPv6`: use only IPv6. • `IPv4v6`: use both IPv4 and IPv6 (default). |
|---|---|

<!-- page 717 -->

### Example

In this example, PDP type is set to IPv4v6 in the wireless profile.

**To use IPv4v6:**

**1.** On FortiGate-40F-3G4G, use the `execute lte-modem wireless-profile` command to create or modify a wireless profile with `pdptype` set to `IPv4v6`. See the 3G4G LTE Modem Operator's Manual for details. **2.** List all profiles. In the following example, `PDP_Type` is set to `3` to indicate support for both IPv4 and IPv6.

```
# execute lte-modem wireless-profile list
ID
     Type
           Name
                               APN
                                                    PDP_Type
                                                              Authen
                                                                      Username
 1
     0
                                  ota.bell.ca
                                                          3
                                                                            0
 2
     0
              Bell
                                  ota.bell.ca
                                                          3
                                                                            0
Profile Type:
    0 ==> QMI_WDS_PROFILE_TYPE_3GPP
Profile PDP type:
    0 ==> QMI_WDS_PDP_TYPE_IPV4
    1 ==> QMI_WDS_PDP_TYPE_PPP
    2 ==> QMI_WDS_PDP_TYPE_IPV6
    3 ==> QMI_WDS_PDP_TYPE_IPV4_OR_IPV6
Authentication:
    0 ==> QMI_WDS_AUTHENTICATION_NONE
    1 ==> QMI_WDS_AUTHENTICATION_PAP
    2 ==> QMI_WDS_AUTHENTICATION_CHAP
    3 ==> QMI_WDS_AUTHENTICATION_PAP|QMI_WDS_AUTHENTICATION_CHAP
```

**3.** Apply the correct profile. In the following example, profile 2 is selected. The `apn` setting must also match the `apn` setting in the selected profile.

```
config sys lte-modem
    set pdptype ipv4v6
    set force-wireless-profile 2
    set apn ota.bell.ca
end
```

**4.** Wait for the profile to take effect, and then check the data session information:

```
# diagose sys lte-modem data-session-info
LTE Modem data session information:
Interface name:
                       wwan
IPV4 connection:
                       QMI_WDS_CONNECTION_STATUS_CONNECTED
IPV6 connection:
                       QMI_WDS_CONNECTION_STATUS_CONNECTED
Profile ID:
                       2
Data profile name:
                       Bell
Profile type:
                       QMI_WDS_PROFILE_TYPE_3GPP
PDP context type:
                       QMI_WDS_PDP_TYPE_IPV4_OR_IPV6
APN name:
                       ota.bell.ca
-------------------------------------
IP:
                       10.34.139.21
IP gateway:
                       10.34.139.22
IP netmask:
                       255.255.255.252
Primary DNS:
                       161.216.153.1
Secondary DNS:
                       161.216.157.1
MTU:
                       1500
Link protocol:
                       QMI_WDA_LINK_LAYER_PROTOCOL_RAW_IP
-------------------------------------
IPv6:
                       2605:b100:93b:cf64:bd33:e6ba:b2ef:5e58
IPv6 prefix len:
                       64
IPv6 gateway:
                       2605:b100:93b:cf64:60c8:e41d:be4b:eaf5
IPv6 GW prefix len:
                       64
IPv6 PRI DNS:
                       2605:b100:880:9::1
IPv6 SEC DNS:
                       2605:b100:680:9::1
MTU:
                       1500
Link protocol:
                       QMI_WDA_LINK_LAYER_PROTOCOL_RAW_IP
Auto connect:
                       QMI_WDS_AUTOCONNECT_DISABLED
Network type:
                       Unknown WDS Bearer Tech
Network type(last):
                       Unknown WDS Bearer Tech
```

<!-- page 718 -->
**5.** Verify IPv4. In the following example, an IPv4 address is assigned to the wwan interface, and an IPv4 route is automatically added.

```
  # diagnose ip address list
  IP=192.168.2.111->192.168.2.111/255.255.255.0 index=5 devname=wan
  IP=127.0.0.1->127.0.0.1/255.0.0.0 index=13 devname=root
  IP=169.254.1.1->169.254.1.1/255.255.255.0 index=17 devname=fortilink
  IP=192.168.1.99->192.168.1.99/255.255.255.0 index=18 devname=lan
  IP=127.0.0.1->127.0.0.1/255.0.0.0 index=19 devname=vsys_ha
  IP=127.0.0.1->127.0.0.1/255.0.0.0 index=21 devname=vsys_fgfm
  IP=10.34.139.21->10.34.139.21/255.255.255.255 index=23 devname=wwan
  FortiGate-40F-3G4G # get router info routing-table all
  Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP
        O - OSPF, IA - OSPF inter area
        N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
        E1 - OSPF external type 1, E2 - OSPF external type 2
        i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area
        V - BGP VPNv4
        * - candidate default
  Routing table for VRF=0
S*
        0.0.0.0/0 [10/0] via 10.34.139.22, wwan, [1/0]
C
        10.34.139.21/32 is directly connected, wwan
```

<!-- page 719 -->
**6.** Verify IPv6. In the following example, an IPv6 address is assigned to the wwan interface, and an IPv6 route is automatically added.

```
# diagnose ipv6
                 address list
dev=13 devname=root flag=P scope=254 prefix=128 addr=::1 preferred=4294967295 valid=4294967295
cstamp=2861 tstamp=2861
dev=19 devname=vsys_ha flag=P scope=254 prefix=128 addr=::1 preferred=4294967295
valid=4294967295 cstamp=5231 tstamp=5231
dev=21 devname=vsys_fgfm flag=P scope=254 prefix=128 addr=::1 preferred=4294967295
valid=4294967295 cstamp=5875 tstamp=5875
dev=23 devname=wwan flag=P scope=0 prefix=64 addr=2605:b100:93b:cf64:bd33:e6ba:b2ef:5e58
preferred=4294967295 valid=4294967295 cstamp=102181 tstamp=102181
dev=23 devname=wwan flag=P scope=253 prefix=64 addr=fe80::8049:4eff:fefc:ea5e
preferred=4294967295 valid=4294967295 cstamp=102181 tstamp=102181
FortiGate-40F-3G4G # get router info6 routing-table database
IPv6 Routing Table
Codes: K - kernel route, C - connected, S - static, R - RIP, O - OSPF,
       IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2
       i - IS-IS, B - BGP, V - BGP VPNv6
       > - selected route, * - FIB route, p - stale info
Timers: Uptime
Routing table for VRF=0
S
     *> ::/0 [10/0] via 2605:b100:93b:cf64:60c8:e41d:be4b:eaf5, wwan, 00:09:20, [1024/0]
C
     *> ::1/128 via ::, root, 00:24:50
C
     *> 2605:b100:93b:cf64::/64 via ::, wwan, 00:09:20
```

## Active SIM card switching

FortiGates with a cellular modem and dual SIM card can switch in real time from the active SIM card to the passive SIM card when any of the following issues arise with the active SIM card:

- Ping link monitor fails. The SIM switch time depends on the link monitor parameters set.

- An active SIM card cannot be detected. The SIM switch time is about 20 seconds after the SIM card is no longer detected.

- A modem disconnection is detected, and a specified interval has elapsed. The SIM switch time occurs after the specified interval.

- The LTE modem traffic exceeds the specified data plan limit for the configured billing period.

SIM card switching events are captured in the FortiGate event log.

<!-- page 720 -->

In most cases, SIM cards come with the wireless carrier's APN, which is automatically retrieved at the first connection of the LTE modem. For these cases, you can use SIM cards for different wireless carriers in SIM slot 1 and slot 2. When one or both SIM cards require their APN settings to be configured on the FortiGate, then both SIM cards should be for the same wireless carrier because `config` `system lte-modem` currently only supports a single `set apn < apn >` setting.

The following command and options can be used to configure this feature:

```
config system lte-modem
    set data-usage-tracking {enable | disable}
    config sim-switch
        set by-sim-state {enable | disable}
        set by-connection-state {enable | disable}
        set by-link-monitor {enable | disable}
        set by-data-plan {enable | disable}
        set link-monitor <link-monitor-name>
        set sim-switch-log-alert-interval <interval>
        set sim-switch-log-alert-threshold <threshold>
        set modem-disconnection-time <integer>
    end
    config data-plan
        edit <id>
            set target-sim-slot {SIM-slot-1 | SIM-slot-2}
            set data-limit <integer>
            set data-limit-alert <integer>
            set billing-period {monthly | weekly | daily}
            set billing-date <integer>
            set billing-weekday {sunday | monday | tuesday | wednesday | thursday | friday |
saturday}
            set billing-hour <integer>
            set overage {enable | disable}
            set iccid <string>
            set delay-switch-time <time>
        next
    end
end
```

| `data-usage-tracking {enable` `\| disable}` | Enable tracking of data usage for the LTE modem: • `enable`: track data usage. • `disable`: do not track data usage. Must be enabled to configure SIM card switching based on data plan overage. |
|---|---|

> `config sim-switch`

| `by-sim-state {enable \|` `disable}` | Enable switching based on active SIM card state: • `enable`: switch to the passive SIM card whenever FortiGate cannot detect the active SIM card, such as when the active SIM card is ejected. • `disable`: do not switch SIM cards based on state. |
|---|---|

<!-- page 721 -->

| `by-connection-state {enable` `\| disable}` | Enable switching based on the connection state of the active SIM card: • `enable`: switch to the passive SIM card whenever FortiGate detects a modem signal loss after the `modem-disconnection-time` expires. • `disable`: do not switch SIM cards based on the connection state. |
|---|---|
| `by-link-monitor {enable \|` `disable}` | Enable switching when a configured link monitor fails: • `enable`: switch to the passive SIM card when a link monitor configured with `link-monitor-name` fails. • `disable`: do not switch SIM cards based on the failure of a configured link monitor. |
| `by-data-plan {enable \|` `disable}` | Enable switching of SIM cards on the LTE modem based on data plan limits: • `enable`: allow SIM card switching when `data-limit` is exceeded. • `disable`: do not switch SIM cards when `data-limit` is exceeded. |
| `link-monitor <link-monitor-` `name>` | Specify the name of the link monitor to use with `by-link-monitor`. |
| `sim-switch-log-alert-` `interval <interval>` | Identify what number of constant SIM card switch events will trigger an event log after the threshold in `sim-switch-log-alert-threshold` is met. |
| `sim-switch-log-alert-` `threshold` | Specify how many minutes to wait before creating an event log when the number of SIM card switches defined in `sim-switch-log-alert-interval` is met. |
| `modem-disconnection-time` `<integer>` | Specify how many seconds to wait before switching over to the passive SIM card when `by-connection-state` is enabled and a modem signal loss is detected. |

> `config data-plan`

| `target-sim-slot {sim-slot-1` `\| sim-slot-2}` | Specify which SIM slot to configure. |
|---|---|
| `data-limit <integer>` | Specify the data limit for the SIM slot, in MB (0 - 100000, 0 = unlimited data). |
| `data-limit-alert <integer>` | Specify at what percentage of used `data-limit` to trigger a log entry (1 - 99). |
| `billing-period {month \| week` `\| day}` | Specify the billing period. |
| `billing-date <integer>` | When `billing-period` is set to `monthly`, specify what day of the month the bill is issued (1 - 31). |
| `billing-weekday {sunday \|` `monday \| tuesday \|` `wednesday \| thursday \|` `friday \| saturday}` | When `billing-period` is set to `weekly` specify what day of the week the bill is issued. |
| `billing-hour <integer>` | When `billing-period` is set to `daily` specify what hour of the day the bill is issued (0 - 23). |
| `overage {enable \| disable}` | Disable data usage from exceeding the configured data limit: • `enable`: allow data usage to exceed the amount specified in `data-` `limit`. |
|  | • `disable`: do not allow data usage to exceed the amount specified in `data-limit`. When disabled, SIM cards are switched before the data limit is exceeded. Must be disabled to allow SIM card switching. |
| `iccid <string>` | Specify the Integrated Circuit Card Identification Number (ICCID) for the SIM card in 19 to 20 digits. |
| `delay-switch-time` `<integer:integer>` | Delay SIM card switch to a specified UTC time in format HH:MM. |

<!-- page 722 -->

### Example 1

In this example, automatic SIM card switching is disabled. When disabled, the SIM card only works in the default slot1, but you can manually switch the SIM card to slot2. Event logs include details about the SIM card switch.

**To manually switch a SIM card:**

**1.** Disable automatic SIM card switching:

```
config system lte-modem
    config sim-switch
        set by-sim-state disable
        set by-connection-state disable
        set by-link-monitor disable
        set sim-slot 1
    end
end
```

**2.** Manually switch the SIM card from slot1 to slot2, and run the following command:

```
# execute lte-modem sim-switch
```

The SIM card switch may take a few seconds. You can run `diagnose system lte-modem sim-info` to check the results. The following log is generated after unplugging an active SIM card:

```
7: date=2023-05-02 time=10:41:05 eventtime=1683049264795418820 tz="-0700" logid="0100046518"
type="event" subtype="system" level="information" vd="root" logdesc="LTE modem active SIM card
switch event" msg="LTE modem active SIM card slot changed to 2 by user."
```

### Example 2

In this example, automatic SIM card switching is enabled and configured to switch based on SIM state, connection state, or link monitor state, and it includes example event logs for each scenario.

<!-- page 723 -->

**To enable automatic SIM card switching by SIM state:**

**1.** Enable automatic SIM card switching by SIM state:

```
config system lte-modem
    config sim-switch
        set by-sim-state enable
    end
end
```

With this configuration, the second SIM card becomes active when the active SIM card is no longer detected, for example, if the active SIM card is ejected. The following event logs are generated:

```
5: date=2023-04-28 time=17:27:27 eventtime=1682728046989682780 tz="-0700" logid="0100046513"
type="event" subtype="system" level="information" vd="root" logdesc="LTE modem data link
connection event" msg="LTE modem data link changed from QMI_WDS_CONNECTION_STATUS_DISCONNECTED
to QMI_WDS_CONNECTION_STATUS_CONNECTED"
6: date=2023-04-28 time=17:27:17 eventtime=1682728036493684280 tz="-0700" logid="0100046512"
type="event" subtype="system" level="information" vd="root" logdesc="LTE modem SIM card state
event" msg="LTE modem SIM card change from QMI_UIM_CARD_STATE_ABSENT to QMI_UIM_CARD_STATE_
PRESENT"
7: date=2023-04-28 time=17:27:12 eventtime=1682728032589776580 tz="-0700" logid="0100046513"
type="event" subtype="system" level="information" vd="root" logdesc="LTE modem data link
connection event" msg="LTE modem data link changed from QMI_WDS_CONNECTION_STATUS_CONNECTED to
QMI_WDS_CONNECTION_STATUS_DISCONNECTED"
8: date=2023-04-28 time=17:27:11 eventtime=1682728031245682560 tz="-0700" logid="0100046512"
type="event" subtype="system" level="information" vd="root" logdesc="LTE modem SIM card state
event" msg="LTE modem SIM card change from QMI_UIM_CARD_STATE_PRESENT to QMI_UIM_CARD_STATE_
ABSENT"
```

**To enable automatic SIM card switching by connection state:**

**1.** Enable automatic SIM card switching by connection state:

```
config system lte-modem
    config sim-switch
        set by-connection-state enable
        set modem-disconnection-time 30
        set sim-switch-log-alert-interval 15
        set sim-switch-log-alert-threshold 5
    end
end
```

With this configuration, the second SIM card becomes active when the modem cannot establish a connection with the carrier through the active SIM card. For example, a FortiGate is in a room with poor signal quality. With this configuration, the SIM card switch is triggered after the modem is detected as disconnected for 30 seconds, and the following event log is generated:

<!-- page 724 -->

```
56: date=2023-05-01 time=11:14:56 eventtime=1682964896356933480 tz="-0700" logid="0100046519"
type="event" subtype="system" level="notice" vd="root" logdesc="LTE modem active SIM card
switched: modem disconnection detected" msg="LTE modem active SIM card slot changed to 2, due
to modem connection down."
66: date=2023-05-01 time=11:14:13 eventtime=1682964852964869400 tz="-0700" logid="0100046519"
type="event" subtype="system" level="notice" vd="root" logdesc="LTE modem active SIM card
switched: modem disconnection detected" msg="LTE modem active SIM card slot changed to 1, due
to modem connection down."
```

When poor signal quality causes SIM cards to frequently switch back and forth, and the flapping rate occurs more than five times within the configured 15 minute time period, an event log is triggered to record the flapping severity:

```
65: date=2023-05-01 time=11:14:13 eventtime=1682964853083194400 tz="-0700" logid="0100046521"
type="event" subtype="system" level="warning" vd="root" logdesc="LTE modem active SIM card
slot flipped back and forth in short time" msg="LTE modem switched SIM slot 8 times in last 15
minutes, which is greater than 5 times threshold."
```

**To enable automatic SIM card switching based on link monitor:**

**1.** Enable automatic SIM card switching by link monitor, and specify the link monitor:

```
config system lte-modem
    config sim-switch
        set by-link-monitor enable
        set link-monitor "modem"
        set sim-switch-log-alert-interval 15
        set sim-switch-log-alert-threshold 5
    end
    config system link-monitor
    edit "modem"
        set srcintf "wwan"
        set server "8.8.8.8"
        set interval 1000
        set probe-timeout 100
        set failtime 3
        set recoverytime 8
    next
end
```

With this configuration, the second SIM card becomes active when the link monitor detects the active SIM card exceeds the SLA. **2.** Check the link monitor status. In this example, the link monitor status is dead:

```
# diagnose system link-monitor status modem
Link Monitor: modem, Status: dead, Server num(1), cfg_version=7 HA state: local(dead), shared
(dead)
Flags=0x9 init log_downgateway, Create time: Fri Apr 28 16:34:56 2023
Source interface: wwan (19)
VRF: 0
Interval: 1000 ms
Service-detect: disable
Diffservcode: 000000
Class-ID: 0
  Peer: 8.8.8.8(8.8.8.8)
        Source IP(10.192.195.164)
        Route: 10.192.195.164->8.8.8.8/32, gwy(10.192.195.165)
        protocol: ping, state: dead
                Packet lost: 11.667%
                MOS: 4.353
                Number of out-of-sequence packets: 0
                Recovery times(5/8) Fail Times(1/3)
                Packet sent: 60, received: 56, Sequence(sent/rcvd/exp): 61/61/62
```

<!-- page 725 -->
The following event log is generated when the link-monitor status is dead:

```
15: date=2023-04-28 time=16:31:38 eventtime=1682724697936494139 tz="-0700" logid="0100046520"
type="event" subtype="system" level="notice" vd="root" logdesc="LTE modem active SIM card
switched: link monitor probe failure detected" msg="LTE modem active SIM card slot changed to
2, due to link monitor probe failures."
19: date=2023-04-28 time=16:31:13 eventtime=1682724673152506599 tz="-0700" logid="0100022932"
type="event" subtype="system" level="warning" vd="root" logdesc="Link monitor status warning"
name="modem" interface="wwan" probeproto="ping" msg="Link Monitor changed state from alive to
dead, protocol: ping."
```

### Example 3

In this example, data tracking and SIM card switching by data plan are enabled for the LTE modem. Each SIM card for the LTE modem is configured with a data plan.

When traffic causes data usage to surpass the configured data limit for one SIM card, the LTE modem disconnects, and the wwan interface loses its IP address and gateway. The idle SIM card becomes active, as long as it has available data to be used. After the SIM card switch completes, the LTE modem reconnects, and the wwan interface gains its IP address and gateway again.

**To configure SIM card switching by data plan overage:**

**1.** Enable data tracking for the LTE modem:

```
config system lte-modem
    set data-usage-tracking enable
end
```

**2.** Enable SIM card switching by data plan for the LTE modem:

```
config system lte-modem
    config sim-switch
        set by-data-plan enable
    end
end
```

<!-- page 726 -->
**3.** Configure a data plan for each SIM card on the LTE modem: In this example, SIM-slot-1 is configured with a data limit of 50 MB for a monthly bill issued on the 10th day of the month. SIM-slot-2 is configured is configured with a data limit of 60 MB for a monthly bill issued on the first day of the month. Data overage is disabled for both SIM card slots to allow the SIM cards to switch when the data limits are exceeded.

```
config system lte-modem
    config data-plan
        edit "1"
            set target-sim-slot SIM-slot-1
            set data-limit 50
            set billing-period monthly
            set overage disable
            set billing-date 10
        next
        edit "2"
            set target-sim-slot SIM-slot-2
            set data-limit 60
            set billing-period monthly
            set overage disable
            set billing-date 1
        next
    end
end
```

When the specified `data-limit` is exceeded while `overage` is disabled, the SIM card switch is triggered. When `overage` is enabled, the specified `data-limit` can be exceeded, and a SIM card switch is not triggered. Data usage is reset after the billing period passes.

**4.** Monitor data usage against the data limit:

```
# diagnose sys lte-modem data-usage
Estimated LTE Modem data usage in this billing cycle:
Active data plan:
                               1
Active SIM slot:
                               slot-1
Plan data limit:
                               60(MB)
Plan overage status:
                               disable
sim-switch.by-data-plan:
                               enable
Usage:
                               67(MB)
Usage percentage:
                               111.67%
Current time:
                               2023-07-20 16:16:38
Plan refresh time:
                               2023-08-05 01:00:00
=============================================
Idle data plan:
                               2
Idle SIM slot:
                               slot-2
Idle Plan data limit:
                               100(MB)
Idle Plan overage status:
                               disable
Idle Plan Usage:
                               78(MB)
Idle Plan Usage percentage:
                               78.00%
Idle Plan refresh time:
                               2023-08-10 01:00:00
```

<!-- page 727 -->
**5.** After the SIM card switch completes, view the active SIM card:

```
# diagnose sys lte-modem sim-info
LTE Modem SIM card information:
Active Slot: Slot 2
SIM state: QMI_UIM_CARD_STATE_PRESENT
ICCID: 89302370323035043340
IMSI: 302370605258650
Country: Canada
Network: Fido
SIM PIN status: Verified
```

## Airplane mode and LTE/BLE

Airplane mode is supported on FGR-70F-3G4G models to enable/disable radio frequency signals for the internal LTE modem and Bluetooth Low Energy (BLE) module:

```
config system global
    set airplane-mode {disable | enable}
end
```

By default airplane mode is disabled, and LTE and BLE radio frequency signals are transmitted. Airplane mode can be enabled with a CLI command followed by a reboot of the FortiGate. Once airplane mode is enabled, LTE and BLE radio frequency signals remain silent during normal operation of the FortiGate.

A specific BIOS version is required to ensure radio frequency signals remain silent for LTE and BLE modules when FortiGate is rebooted. This has been implemented for all FGR-70F-3G4G units.

| `airplane-mode {disable \|` `enable}` | Enable or disable airplane mode on FGR-70F-3G4G models: • `disable`: disable airplane mode, which means radio frequency signals of the internal LTE modem and BLE module are enabled and transmitted. • `enable`: enable airplane mode, which means radio frequency signals of the internal LTE modem and BLE module are turned off. |
|---|---|

<!-- page 728 -->

### Example

**To disable airplane mode:**

**1.** Disable airplane mode:

```
config system global
    ...
    set airplane-mode disable
    ...
end
```

Radio frequency signals of the LTE modem and BLE module are turned on. **2.** Use the following commands to verify the settings:

| `execute usb-device list` | Check the status of the LTE modem. |
|---|---|
| `diagnose test application` `lted 5` | Check the signal strength of the LTE modem. |
| `diagnose sys lte-modem` `modem-details` | Get detailed information about the LTE modem. |
| `diagnose sys lte-modem` `data-session-info` | Get session information about the LTE modem. |
| `diagnose bluetooth test_` `bt_conn` | Check the status of the BLE mode. |
| `diagnose bluetooth status` | Check the bluetooth status of the BLE mode. |

**To enable airplane mode:**

**1.** Enable airplane mode:

```
config system global
    ...
    set airplane-mode enable
    ...
Enabling airplane mode will turn off LTE modem and Bluetooth RF signals.
Do you want to continue? (y/n)y
end
```

**2.** Reboot the FortiGate.

```
execute reboot
This operation will reboot the system !
Do you want to continue? (y/n)y
```

The LTE modem and BLE module are disabled, and radio frequency signals are turned off. **3.** Show the configuration to confirm that airplane mode is enabled.

```
show full-configuration
config system global
    ...
    set airplane-mode enable
    ...
end
```

<!-- page 729 -->
**4.** Check the USB device list (`execute usb-device list`) to confirm that the modem is not displayed in the list. **5.** Check the signal strength to confirm that the modem is not found.

```
# diagnose test application lted 5
Modem device not currently connected! Please try again later...
```

**6.** Check the modem details to confirm that airplane mode is enabled, and the modem is not detected.

```
# diagnose sys lte-modem modem-details
LTE Modem detailed information:
system.global.airplane-mode:
                                  On
Modem detected:
                  No
```

**7.** Check the modem session information to confirm that the modem is not detected.

```
# diagnose sys lte-modem data-session-info
LTE Modem data session information:
Modem not detected!
```

**8.** Run a Bluetooth test to confirm that airplane mode is on and Bluetooth testing is not allowed.

```
# diagnose bluetooth test_bt_conn
It's on airplane mode now. Bluetooth testing is not allowed.
```

**9.** Check Bluetooth status to confirm that the BLE module is disabled.

```
# diagnose bluetooth status
Bluetooth Status: RESET BOOTLOADER
Connect State(0):
                   BLE_MODE_DISABLED
```

## Upgrade modem firmware directly from FortiGuard

LTE, 3G4G, and 5G modem firmware can be upgraded directly from the FortiGuard. This simplifies the process by eliminating the need for manual downloading and uploading, and offers users the flexibility to schedule the upgrade.

**To schedule modem firmware upgrades from FortiGuard in the GUI:**

**1.** Go to *Network > Interfaces*. **2.** Select the LTE, 3G4G, or 5G modem interface and click *Edit*.

<!-- page 730 -->

**3.** Click *Manage*. **4.** Set the *Method* as *FortiGuard*. **5.** Configure the upgrade schedule:

- *Never*: Disable modem firmware upgrades from FortiGuard.

- *One Time*: Schedule a date and time to upgrade the firmware from FortiGuard.

- *Recurring*: Schedule a recurring upgrade to the firmware from FortiGuard based on a set *Interval*, start date, and start time.

<!-- page 731 -->

**6.** Click *OK*.

**To schedule a one time LTE modem firmware upgrade from FortiGuard in the CLI:**

```
config system central-management
    set type fortiguard
    set ltefw-upgrade-time <YYYY-MM-DD HH:MM:SS>
end
```

**To schedule a one time 3G4G or 5G modem firmware upgrade from FortiGuard in the CLI:**

```
config system central-management
    set type fortiguard
    set modem-upgrade-time <YYYY-MM-DD HH:MM:SS>
end
```

**To schedule recurring 3G4G or 5G modem firmware upgrades from FortiGuard in the CLI:**

```
config system central-management
    set type fortiguard
    set ltefw-upgrade-time <YYYY-MM-DD HH:MM:SS>
    set ltefw-upgrade-frequency {everyHour | every12hour | everyDay | everyWeek}
end
```

**To schedule recurring LTE modem firmware upgrades from FortiGuard in the CLI:**

```
config system central-management
    set type fortiguard
    set modem-upgrade-time <YYYY-MM-DD HH:MM:SS>
    set modem-upgrade-frequency {everyHour | every12hour | everyDay | everyWeek}
end
```

**To disable LTE modem firmware upgrades from FortiGuard in the CLI:**

```
config system central-management
    set type fortiguard
    set allow-remote-lte-firmware-upgrade disable
end
```

**To disable 3G4G or 5G modem firmware upgrades from FortiGuard in the CLI:**

```
config system central-management
    set type fortiguard
    set allow-remote-modem-firmware-upgrade disable
end
```

<!-- page 732 -->
## External GNSS antenna for improved GPS accuracy

FortiOS supports an external, active Global Navigation Satellite System (GNSS) antenna on FWF-50G-5G, extending the existing GPS feature to enable stronger signal reception. The external BNSS improves GPS accuracy and reliability in environments where the built-in passive antenna is insufficient.

CLI:

```
config sys 5g modem
    config modem1
        set gps-antenna-type {passive | active}
   end
end
```

| **Option** | **Description** |
|---|---|
| `gps-antenna-type {passive` `\| active}` | GPS antenna type used on the GNSS port (default = passive). • `passive`: use the passive GPS antenna included with the device. • `active`: use an external, active GPS antenna. |

**To enable the active GPS antenna:**

**1.** Attach the external antenna to the GNSS port on the device. **2.** Enable GPS service and select the active GPS antenna:

```
config sys 5g modem
    config modem1
        set gps-service enable
        set gps-antenna-type active
   end
end
```

**3.** Retrieve GPS information:

```
# diagnose sys cellular-modem gps-info
--------------------
GPS information:
--------------------
Latitude: 49.259707
Longitude: -123.012287
UTC time: Tue Apr
                   7 22:26:17 2026
Local time: Tue Apr
                     7 15:26:17 2026
--------------------
```

When the GPS service is disabled and an active antenna is enabled, no location information is displayed:

```
# diagnose sys cellular-modem gps-
info
--------------------
GPS information:
--------------------
Modem GPS disabled
--------------------
```

<!-- page 733 -->
When the GPS service is enabled and a passive antenna is enabled, the GPS information may not be located:

```
# diagnose sys cellular-modem gps-info
--------------------
GPS information:
--------------------
Modem searching for GPS
--------------------
```
