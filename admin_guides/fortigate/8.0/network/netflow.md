---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Network"
title: "NetFlow"
pages: [939, 974]
---

# NetFlow

<!-- page 939 -->

NetFlow allows you to collect IP network traffic statistics for an interface, and then export those statistics for analysis. NetFlow samplers, that sample every packet, are configured per interface. Full NetFlow is supported through the information maintained in the firewall session.

**To configure NetFlow:**

```
config system netflow
    set active-flow-timeout <integer>
    set inactive-flow-timeout <integer>
    set template-tx-timeout <integer>
    set template-tx-counter <integer>
    set session-cache-size {min | default | max}
    config collectors
        edit <id>
            set collector-ip <IP address>
            set collector-port <port>
            set source-ip <IP address>
            set interface-select-method {auto | sdwan | specify}
            set interface <interface>
        next
    end
end
```

<!-- page 940 -->
The `source-ip-interface` and `source-ip` commands are unavailable for NetFlow configurations when `ha-direct` is enabled. (See config system ha in the CLI Reference guide). The `source-ip-interface` and `source-ip` commands are also mutually exclusive; they cannot be used at the same time, but one or the other can be used together with the *interface-select-method* command

| `active-flow-timeout` `<integer>` | Timeout to report active flows, in seconds (60 - 3600, default = 1800). |
|---|---|
| `inactive-flow-timeout` `<integer>` | Timeout for periodic report of finished flows, in seconds (10 - 600, default = 15). |
| `template-tx-timeout` `<integer>` | Timeout for periodic template flowset transmission, in seconds (60 - 86400, default = 1800). |
| `template-tx-counter` `<integer>` | Counter of flowset records, before resending a template flowset record (10 - 6000, default = 20). |
| `session-cache-size {min \|` `default \| max}` | Maximum RAM usage allowed for NetFlow session cache. • `min`: Up to 0.5% of system RAM. • `default`: Up to 1% of system RAM. • `max`: Up to 2% of system RAM. |
| `collector-ip <ip>` | Collector IPv4 or IPv6 address. |
| `collector-port <port>` | NetFlow collector port number (0 - 65535). |
| `source-ip <ip>` | Source IPv4 or IPv6 address, for communication with the NetFlow agent. |
| `interface-select-method` `{auto \| sdwan \|` `specify}` | Routing of the NetFlow messages is determined by the selected method. If neither `source-ip-interface` nor `source-ip` is configured, then the source address of the message is the IP address of the interface selected by the interface select method. See Local out traffic on page 1698 for details. |
| `source-ip-interface <name>` | Utilize the IP address of the specified interface as the source when sending out the NetFlow messages. Routing of the messages does not change based on this setting. The `source-ip-interface` is unavailable for NetFlow configurations when FortiGate is in transparent VDOM mode. |
| `interface <interface>` | The outgoing interface to reach the server. |

<!-- page 941 -->

**To configure NetFlow in a specific, non-management VDOM:**

```
config vdom
    edit <vdom>
        config system vdom-netflow
            set vdom-netflow enable
            config collectors
                edit <id>
                    set collector-ip <IP address>
                    set collector-port <port>
                    set source-ip <IP address>
                    set interface-select-method {auto | sdwan | specify}
                    set interface <interface>
                next
            end
        end
    next
end
```

The `vdom-netflow` command is only available for non-management VDOMs. The management VDOM utilizes the global NetFlow settings.

**To configure a NetFlow sampler on an interface:**

```
config system interface
    edit <interface>
        set netflow-sampler {disable | tx | rx | both}
    next
end
```

| `disable` | Disable the NetFlow protocol on this interface (default). |
|---|---|
| `tx` | Monitor transmitted traffic on this interface. |
| `rx` | Monitor received traffic on this interface. |
| `both` | Monitor transmitted/received traffic on this interface. |

**To configure a source interface for syslog:**

**1.** Configure the interface:

```
config system interface
    edit "loopback"
        set vdom "vdom1"
        set ip 10.10.10.2 255.255.255.0
        set allowaccess ping
        set type loopback
    next
end
```

<!-- page 942 -->
**2.** Configure the syslog device:

```
config log syslogd setting
    set status enable
    set server "172.16.200.55"
    set facility local6
    set source-ip-interface "loopback"
end
```

## Verification and troubleshooting

If data are not seen on the NetFlow collector after it has been configured, use the following sniffer commands to verify if the FortiGate and the collector are communicating:

- By collector port:

```
# diagnose sniffer packet 'port <collector-port>'
                                                  6 0 a
```

- By collector IP address:

```
# diagnose sniffer packet 'host <collector-ip>' 6 0 a
```

NetFlow uses the sflow daemon. The current NetFlow configuration can be viewed using test level 3 or 4:

```
# diagnose test application sflowd 3
# diagnose test application sflowd 4
Netflow Cache Stats:
vdoms=1 Collectors=1 Cached_intf=2 Netflow_enabled_intf=1 Live_sessions=0 Session cache max
count:71950
```

## NetFlow templates

NetFlow uses templates to capture and categorize the data that it collects. FortiOS supports the following NetFlow templates:

| **Name** | **Template ID** | **Description** |
|---|---|---|
| STAT_OPTIONS | 256 | Statistics information about exporter |
| SAMPLER_OPTIONS | 257 | Sampling information about exporter |
| APP_ID_OPTIONS | 258 | Application information |
| IPV4 | 259 | No NAT IPv4 traffic |
| **Name** | **Template ID** | **Description** |
| IPV6 | 260 | No NAT IPv6 traffic |
| ICMP4 | 261 | No NAT ICMPv4 traffic |
| ICMP6 | 262 | No NAT ICMPv6 traffic |
| IPV4_NAT | 263 | Source/Destination NAT IPv4 traffic |
| IPV4_AF_NAT | 264 | AF NAT IPv4 traffic (4->6) |
| IPV6_NAT | 265 | Source/Destination NAT IPv6 traffic |
| IPV6_AF_NAT | 266 | AF NAT IPv6 traffic (6->4) |
| ICMP4_NAT | 267 | Source/Destination NAT ICMPv4 traffic |
| ICMP4_AF_NAT | 268 | AF NAT ICMPv4 traffic (4->6) |
| ICMP6_NAT | 269 | Source/Destination NAT ICMPv6 traffic |
| ICMPv6_AF_NAT | 270 | AF NAT ICMPv6 traffic (6->4) |

<!-- page 943 -->

### 256 - STAT_OPTIONS

| **Description** | Statistics information about exporter |
|---|---|
| **Scope Field Count** | 1 |
| **Data Field Count** | 5 |
| **Option Scope Length** | 4 |
| **Option Length** | 28 |
| **Padding** | 0000 |

### Scope fields

| **Field #** | **Field** | **Type** | **Length** |
|---|---|---|---|
| 1 | System | System (1) | 2 |

### Data fields

| **Field #** | **Field** | **Type** | **Length** |
|---|---|---|---|
| 1 | TOTAL_BYTES_EXP | TOTAL_BYTES_EXP (40) | 8 |
| 2 | TOTAL_PKTS_EXP | TOTAL_PKTS_EXP (41) | 8 |
| 3 | TOTAL_FLOWS_EXP | TOTAL_FLOWS_EXP (42) | 8 |
| 4 | FLOW_ACTIVE_TIMEOUT | FLOW_ACTIVE_TIMEOUT (36) | 2 |
| **Field #** | **Field** | **Type** | **Length** |
| 5 | FLOW_INACTIVE_TIMEOUT | FLOW_INACTIVE_TIMEOUT (37) | 2 |
| 6 | SAMPLING_INTERVAL | SAMPLING_INTERVAL (34) | 4 |
| 7 | SAMPLING_ALGORITHM | SAMPLING_ALGORITHM (35) | 1 |

<!-- page 944 -->

### 257 - SAMPLER_OPTIONS

| **Description** | Sampling information about exporter |
|---|---|
| **Scope Field Count** | 1 |
| **Data Field Count** | 6 |
| **Option Scope Length** | 4 |
| **Option Length** | 24 |
| **Padding** | 0000 |

### Scope fields

| **Field #** | **Field** | **Type** | **Length** |
|---|---|---|---|
| 1 | System | System (1) | 2 |

### Data fields

| **Field #** | **Field** | **Type** | **Length** |
|---|---|---|---|
| 1 | FLOW_SAMPLER_ID | FLOW_SAMPLER_ID (48) | 1 |
| 2 | FLOW_SAMPLER_MODE | FLOW_SAMPLER_MODE (49) | 1 |
| 3 | FLOW_SAMPLER_RANDOM_ INTERVAL | FLOW_SAMPLER_RANDOM_ INTERVAL (50) | 4 |
| 4 | SAMPLING_INTERVAL | SAMPLING_INTERVAL (34) | 4 |
| 5 | SAMPLING_ALGORITHM | SAMPLING_ALGORITHM (35) | 1 |
| 6 | FLOW_SAMPLER_NAME | FLOW_SAMPLER_NAME (84) | 16 |

### 258 - APP_ID_OPTIONS

| **Description** | Application information |
|---|---|
| **Scope Field Count** | 1 |
| **Data Field Count** | 4 |
| **Option Scope Length** | 4 |
| **Option Length** | 16 |
| **Padding** | 0000 |

<!-- page 945 -->

### Scope fields

| **Field #** | **Field** | **Type** | **Length** |
|---|---|---|---|
| 1 | System | System (1) | 2 |

### Data fields

| **Field #** | **Field** | **Type** | **Length** |
|---|---|---|---|
| 1 | APPLICATION_ID | APPLICATION_ID (95) | 9 |
| 2 | APPLICATION_NAME | APPLICATION_NAME (96) | 64 |
| 3 | APPLICATION_DESC | APPLICATION_DESC (94) | 64 |
| 4 | applicationCategoryName | applicationCategoryName (372) | 32 |

### 259 - IPV4

| **Description** | No NAT IPv4 traffic |
|---|---|
| **Data Field Count** | 22 |

### Data fields

| **Field #** | **Field** | **Type** | **Length** |
|---|---|---|---|
| 1 | BYTES | BYTES (1) | 8 |
| 2 | OUT_BYTES | OUT_BYTES (23) | 8 |
| 3 | PKTS | PKTS (2) | 4 |
| 4 | OUT_PKTS | OUT_PKTS (24) | 4 |
| 5 | FIRST_SWITCHED | FIRST_SWITCHED (22) | 4 |
| 6 | LAST_SWITCHED | LAST_SWITCHED (21) | 4 |
| 7 | L4_SRC_PORT | L4_SRC_PORT (7) | 2 |
| 8 | L4_DST_PORT | L4_DST_PORT (11) | 2 |
| 9 | INPUT_SNMP | INPUT_SNMP (10) | 2 |
| **Field #** | **Field** | **Type** | **Length** |
| 10 | OUTPUT_SNMP | OUTPUT_SNMP (14) | 2 |
| 11 | PROTOCOL | PROTOCOL (4) | 1 |
| 12 | postIpDiffServCodePoint | postIpDiffServCodePoint (98) | 1 |
| 13 | IP_TOS | ipClassofService (5) | 1 |
| 14 | DST_TOS | postIpClassOfService (55) | 1 |
| 15 | APPLICATION_ID | APPLICATION_ID (95) | 9 |
| 16 | INTERNET_APPLICATION_ID | INTERNET_APPLICATION_ID (66) | 4 |
| 17 | FLOW_FLAGS | FLOW_FLAGS (65) | 2 |
| 18 | FORWARDING_STATUS | FORWARDING_STATUS (89) | 1 |
| 19 | flowEndReason | flowEndReason (136) | 1 |
| 20 | FLOW_SAMPLER_ID | FLOW_SAMPLER_ID (48) | 1 |
| 21 | IP_SRC_ADDR | IP_SRC_ADDR (8) | 4 |
| 22 | IP_DST_ADDR | IP_DST_ADDR (12) | 4 |

<!-- page 946 -->

### 260 - IPV6

| **Description** | No NAT IPv6 traffic |
|---|---|
| **Data Field Count** | 22 |

### Data fields

| **Field #** | **Field** | **Type** | **Length** |
|---|---|---|---|
| 1 | BYTES | BYTES (1) | 8 |
| 2 | OUT_BYTES | OUT_BYTES (23) | 8 |
| 3 | PKTS | PKTS (2) | 4 |
| 4 | OUT_PKTS | OUT_PKTS (24) | 4 |
| 5 | FIRST_SWITCHED | FIRST_SWITCHED (22) | 4 |
| 6 | LAST_SWITCHED | LAST_SWITCHED (21) | 4 |
| 7 | L4_SRC_PORT | L4_SRC_PORT (7) | 2 |
| 8 | L4_DST_PORT | L4_DST_PORT (11) | 2 |
| 9 | INPUT_SNMP | INPUT_SNMP (10) | 2 |
| 10 | OUTPUT_SNMP | OUTPUT_SNMP (14) | 2 |
| **Field #** | **Field** | **Type** | **Length** |
| 11 | PROTOCOL | PROTOCOL (4) | 1 |
| 12 | postIpDiffServCodePoint | postIpDiffServCodePoint (98) | 1 |
| 13 | IP_TOS | ipClassofService (5) | 1 |
| 14 | DST_TOS | postIpClassOfService (55) | 1 |
| 15 | APPLICATION_ID | APPLICATION_ID (95) | 9 |
| 16 | INTERNET_APPLICATION_ID | INTERNET_APPLICATION_ID (66) | 4 |
| 17 | FLOW_FLAGS | FLOW_FLAGS (65) | 2 |
| 18 | FORWARDING_STATUS | FORWARDING_STATUS (89) | 1 |
| 19 | flowEndReason | flowEndReason (136) | 1 |
| 20 | FLOW_SAMPLER_ID | FLOW_SAMPLER_ID (48) | 1 |
| 21 | IPV6_SRC_ADDR | IPV6_SRC_ADDR (27) | 16 |
| 22 | IPV6_DST_ADDR | IPV6_DST_ADDR (28) | 16 |

<!-- page 947 -->

### 261 - ICMP4

| **Description** | No NAT ICMPv4 traffic |
|---|---|
| **Data Field Count** | 20 |

### Data fields

| **Field #** | **Field** | **Type** | **Length** |
|---|---|---|---|
| 1 | BYTES | BYTES (1) | 8 |
| 2 | OUT_BYTES | OUT_BYTES (23) | 8 |
| 3 | PKTS | PKTS (2) | 4 |
| 4 | OUT_PKTS | OUT_PKTS (24) | 4 |
| 5 | FIRST_SWITCHED | FIRST_SWITCHED (22) | 4 |
| 6 | LAST_SWITCHED | LAST_SWITCHED (21) | 4 |
| 7 | INPUT_SNMP | INPUT_SNMP (10) | 2 |
| 8 | OUTPUT_SNMP | OUTPUT_SNMP (14) | 2 |
| 9 | ICMP_TYPE | ICMP_TYPE (32) | 2 |
| 10 | PROTOCOL | PROTOCOL (4) | 1 |
| 11 | SRC_TOS | SRC_TOS (5) | 1 |
| **Field #** | **Field** | **Type** | **Length** |
| 12 | DST_TOS | DST_TOS (55) | 1 |
| 13 | APPLICATION_ID | APPLICATION_ID (95) | 9 |
| 14 | INTERNET_APPLICATION_ID | INTERNET_APPLICATION_ID (66) | 4 |
| 15 | FLOW_FLAGS | FLOW_FLAGS (65) | 2 |
| 16 | FORWARDING_STATUS | FORWARDING_STATUS (89) | 1 |
| 17 | flowEndReason | flowEndReason (136) | 1 |
| 18 | FLOW_SAMPLER_ID | FLOW_SAMPLER_ID (48) | 1 |
| 19 | IP_SRC_ADDR | IP_SRC_ADDR (8) | 4 |
| 20 | IP_DST_ADDR | IP_DST_ADDR(12) | 4 |

<!-- page 948 -->

### 262 - ICMP6

| **Description** | No NAT ICMPv6 traffic |
|---|---|
| **Data Field Count** | 20 |

### Data fields

| **Field #** | **Field** | **Type** | **Length** |
|---|---|---|---|
| 1 | BYTES | BYTES (1) | 8 |
| 2 | OUT_BYTES | OUT_BYTES (23) | 8 |
| 3 | PKTS | PKTS (2) | 4 |
| 4 | OUT_PKTS | OUT_PKTS (24) | 4 |
| 5 | FIRST_SWITCHED | FIRST_SWITCHED (22) | 4 |
| 6 | LAST_SWITCHED | LAST_SWITCHED (21) | 4 |
| 7 | INPUT_SNMP | INPUT_SNMP (10) | 2 |
| 8 | OUTPUT_SNMP | OUTPUT_SNMP (14) | 2 |
| 9 | ICMP_TYPE | ICMP_TYPE (32) | 2 |
| 10 | PROTOCOL | PROTOCOL (4) | 1 |
| 11 | SRC_TOS | SRC_TOS (5) | 1 |
| 12 | DST_TOS | DST_TOS (55) | 1 |
| 13 | APPLICATION_ID | APPLICATION_ID (95) | 9 |
| 14 | INTERNET_APPLICATION_ID | INTERNET_APPLICATION_ID (66) | 4 |
| **Field #** | **Field** | **Type** | **Length** |
| 15 | FLOW_FLAGS | FLOW_FLAGS (65) | 2 |
| 16 | FORWARDING_STATUS | FORWARDING_STATUS (89) | 1 |
| 17 | flowEndReason | flowEndReason (136) | 1 |
| 18 | FLOW_SAMPLER_ID | FLOW_SAMPLER_ID (48) | 1 |
| 19 | IPV6_SRC_ADDR | IPV6_SRC_ADDR (27) | 16 |
| 20 | IPV6_DST_ADDR | IPV6_DST_ADDR (28) | 16 |

<!-- page 949 -->

### 263 - IPV4_NAT

| **Description** | Source/Destination NAT IPv4 traffic |
|---|---|
| **Data Field Count** | 26 |

### Data fields

| **Field #** | **Field** | **Type** | **Length** |
|---|---|---|---|
| 1 | BYTES | BYTES (1) | 8 |
| 2 | OUT_BYTES | OUT_BYTES (23) | 8 |
| 3 | PKTS | PKTS (2) | 4 |
| 4 | OUT_PKTS | OUT_PKTS (24) | 4 |
| 5 | FIRST_SWITCHED | FIRST_SWITCHED (22) | 4 |
| 6 | LAST_SWITCHED | LAST_SWITCHED (21) | 4 |
| 7 | L4_SRC_PORT | L4_SRC_PORT (7) | 2 |
| 8 | L4_DST_PORT | L4_DST_PORT (11) | 2 |
| 9 | INPUT_SNMP | INPUT_SNMP (10) | 2 |
| 10 | OUTPUT_SNMP | OUTPUT_SNMP (14) | 2 |
| 11 | PROTOCOL | PROTOCOL (4) | 1 |
| 12 | postIpDiffServCodePoint | postIpDiffServCodePoint (98) | 1 |
| 13 | IP_TOS | ipClassofService (5) | 1 |
| 14 | DST_TOS | postIpClassOfService (55) | 1 |
| 15 | APPLICATION_ID | APPLICATION_ID (95) | 9 |
| 16 | INTERNET_APPLICATION_ID | INTERNET_APPLICATION_ID(66) | 4 |
| 17 | FLOW_FLAGS | FLOW_FLAGS (65) | 2 |
| **Field #** | **Field** | **Type** | **Length** |
| 18 | FORWARDING_STATUS | FORWARDING_STATUS (89) | 1 |
| 19 | flowEndReason | flowEndReason (136) | 1 |
| 20 | FLOW_SAMPLER_ID | FLOW_SAMPLER_ID (48) | 1 |
| 21 | IP_SRC_ADDR | IP_SRC_ADDR (8) | 4 |
| 22 | IP_DST_ADDR | IP_DST_ADDR (12) | 4 |
| 23 | postNATSourceIPv4Address | postNATSourceIPv4Address (225) | 4 |
| 24 | postNATDestinationIPv4Address | postNATDestinationIPv4Address (226) | 4 |
| 25 | postNAPTSourceTransportPort | postNAPTSourceTransportPort (227) | 2 |
| 26 | postNAPTDestinationTransportPort | postNAPTDestinationTransportPort (228) | 2 |

<!-- page 950 -->

### 264 - IPV4_AF_NAT

| **Description** | AF NAT IPv4 traffic (4->6) |
|---|---|
| **Data Field Count** | 26 |

### Data fields

| **Field #** | **Field** | **Type** | **Length** |
|---|---|---|---|
| 1 | BYTES | BYTES (1) | 8 |
| 2 | OUT_BYTES | OUT_BYTES (23) | 8 |
| 3 | PKTS | PKTS (2) | 4 |
| 4 | OUT_PKTS | OUT_PKTS (24) | 4 |
| 5 | FIRST_SWITCHED | FIRST_SWITCHED (22) | 4 |
| 6 | LAST_SWITCHED | LAST_SWITCHED (21) | 4 |
| 7 | L4_SRC_PORT | L4_SRC_PORT (7) | 2 |
| 8 | L4_DST_PORT | L4_DST_PORT (11) | 2 |
| 9 | INPUT_SNMP | INPUT_SNMP (10) | 2 |
| 10 | OUTPUT_SNMP | OUTPUT_SNMP (14) | 2 |
| 11 | PROTOCOL | PROTOCOL (4) | 1 |
| 12 | postIpDiffServCodePoint | postIpDiffServCodePoint (98) | 1 |
| 13 | SRC_TOS | SRC_TOS (5) | 1 |
| **Field #** | **Field** | **Type** | **Length** |
| 14 | DST_TOS | DST_TOS (55) | 1 |
| 15 | APPLICATION_ID | APPLICATION_ID (95) | 9 |
| 16 | INTERNET_APPLICATION_ID | INTERNET_APPLICATION_ID (66) | 4 |
| 17 | FLOW_FLAGS | FLOW_FLAGS (65) | 2 |
| 18 | FORWARDING_STATUS | FORWARDING_STATUS (89) | 1 |
| 19 | flowEndReason | flowEndReason (136) | 1 |
| 20 | FLOW_SAMPLER_ID | FLOW_SAMPLER_ID (48) | 1 |
| 21 | IPV6_SRC_ADDR | IPV6_SRC_ADDR (27) | 16 |
| 22 | IPV6_DST_ADDR | IPV6_DST_ADDR (28) | 16 |
| 23 | postNATSourceIPv6Address | postNATSourceIPv6Address (281) | 16 |
| 24 | postNATDestinationIPv6Address | postNATDestinationIPv6Address (282) | 16 |
| 25 | postNAPTSourceTransportPort | postNAPTSourceTransportPort (227) | 2 |
| 26 | postNAPTDestinationTransportPort | postNAPTDestinationTransportPort (228) | 2 |

<!-- page 951 -->

### 265 - IPV6_NAT

| **Description** | Source/Destination NAT IPv6 traffic |
|---|---|
| **Data Field Count** | 26 |

### Data fields

| **Field #** | **Field** | **Type** | **Length** |
|---|---|---|---|
| 1 | BYTES | BYTES (1) | 8 |
| 2 | OUT_BYTES | OUT_BYTES (23) | 8 |
| 3 | PKTS | PKTS (2) | 4 |
| 4 | OUT_PKTS | OUT_PKTS (24) | 4 |
| 5 | FIRST_SWITCHED | FIRST_SWITCHED (22) | 4 |
| 6 | LAST_SWITCHED | LAST_SWITCHED (21) | 4 |
| 7 | L4_SRC_PORT | L4_SRC_PORT (7) | 2 |
| 8 | L4_DST_PORT | L4_DST_PORT (11) | 2 |
| 9 | INPUT_SNMP | INPUT_SNMP (10) | 2 |
| **Field #** | **Field** | **Type** | **Length** |
| 10 | OUTPUT_SNMP | OUTPUT_SNMP (14) | 2 |
| 11 | PROTOCOL | PROTOCOL (4) | 1 |
| 12 | postIpDiffServCodePoint | postIpDiffServCodePoint (98) | 1 |
| 13 | SRC_TOS | SRC_TOS (5) | 1 |
| 14 | DST_TOS | DST_TOS (55) | 1 |
| 15 | APPLICATION_ID | APPLICATION_ID (95) | 9 |
| 16 | INTERNET_APPLICATION_ID | INTERNET_APPLICATION_ID (66) | 4 |
| 17 | FLOW_FLAGS | FLOW_FLAGS (65) | 2 |
| 18 | FORWARDING_STATUS | FORWARDING_STATUS (89) | 1 |
| 19 | flowEndReason | flowEndReason (136) | 1 |
| 20 | FLOW_SAMPLER_ID | FLOW_SAMPLER_ID (48) | 1 |
| 21 | IP_SRC_ADDR | IP_SRC_ADDR (8) | 4 |
| 22 | IP_DST_ADDR | IP_DST_ADDR (12) | 4 |
| 23 | postNATSourceIPv6Address | postNATSourceIPv6Address (281) | 16 |
| 24 | postNATDestinationIPv6Address | postNATDestinationIPv6Address (282) | 16 |
| 25 | postNAPTSourceTransportPort | postNAPTSourceTransportPort (227) | 2 |
| 26 | postNAPTDestinationTransportPort | postNAPTDestinationTransportPort (228) | 2 |

<!-- page 952 -->

### 266 - IPV6_AF_NAT

| **Description** | AF NAT IPv6 traffic (6->4) |
|---|---|
| **Data Field Count** | 26 |

### Data fields

| **Field #** | **Field** | **Type** | **Length** |
|---|---|---|---|
| 1 | BYTES | BYTES (1) | 8 |
| 2 | OUT_BYTES | OUT_BYTES (23) | 8 |
| 3 | PKTS | PKTS (2) | 4 |
| 4 | OUT_PKTS | OUT_PKTS (24) | 4 |
| 5 | FIRST_SWITCHED | FIRST_SWITCHED (22) | 4 |
| **Field #** | **Field** | **Type** | **Length** |
| 6 | LAST_SWITCHED | LAST_SWITCHED (21) | 4 |
| 7 | L4_SRC_PORT | L4_SRC_PORT (7) | 2 |
| 8 | L4_DST_PORT | L4_DST_PORT (11) | 2 |
| 9 | INPUT_SNMP | INPUT_SNMP (10) | 2 |
| 10 | OUTPUT_SNMP | OUTPUT_SNMP (14) | 2 |
| 11 | PROTOCOL | PROTOCOL (4) | 1 |
| 12 | postIpDiffServCodePoint | postIpDiffServCodePoint (98) | 1 |
| 13 | SRC_TOS | SRC_TOS (5) | 1 |
| 14 | DST_TOS | DST_TOS (55) | 1 |
| 15 | APPLICATION_ID | APPLICATION_ID (95) | 9 |
| 16 | INTERNET_APPLICATION_ID | INTERNET_APPLICATION_ID (66) | 4 |
| 17 | FLOW_FLAGS | FLOW_FLAGS (65) | 2 |
| 18 | FORWARDING_STATUS | FORWARDING_STATUS (89) | 1 |
| 19 | flowEndReason | flowEndReason (136) | 1 |
| 20 | FLOW_SAMPLER_ID | FLOW_SAMPLER_ID (48) | 1 |
| 21 | IPV6_SRC_ADDR | IPV6_SRC_ADDR (27) | 16 |
| 22 | IPV6_DST_ADDR | IPV6_DST_ADDR (28) | 16 |
| 23 | postNATSourceIPv4Address | postNATSourceIPv4Address (225) | 4 |
| 24 | postNATDestinationIPv4Address | postNATDestinationIPv4Address (226) | 4 |
| 25 | postNAPTSourceTransportPort | postNAPTSourceTransportPort (227) | 2 |
| 26 | postNAPTDestinationTransportPort | postNAPTDestinationTransportPort (228) | 2 |

<!-- page 953 -->

### 267 - ICMPV4_NAT

| **Description** | Source/Destination NAT ICMPv4 traffic |
|---|---|
| **Data Field Count** | 24 |

### Data fields

| **Field #** | **Field** | **Type** | **Length** |
|---|---|---|---|
| 1 | BYTES | BYTES (1) | 8 |
| **Field #** | **Field** | **Type** | **Length** |
| 2 | OUT_BYTES | OUT_BYTES (23) | 8 |
| 3 | PKTS | PKTS (2) | 4 |
| 4 | OUT_PKTS | OUT_PKTS (24) | 4 |
| 5 | FIRST_SWITCHED | FIRST_SWITCHED (22) | 4 |
| 6 | LAST_SWITCHED | LAST_SWITCHED (21) | 4 |
| 7 | INPUT_SNMP | INPUT_SNMP (10) | 2 |
| 8 | OUTPUT_SNMP | OUTPUT_SNMP (14) | 2 |
| 9 | ICMP_TYPE | ICMP_TYPE (32) | 2 |
| 10 | PROTOCOL | PROTOCOL (4) | 1 |
| 11 | SRC_TOS | SRC_TOS (5) | 1 |
| 12 | DST_TOS | DST_TOS (55) | 1 |
| 13 | APPLICATION_ID | APPLICATION_ID (95) | 9 |
| 14 | INTERNET_APPLICATION_ID | INTERNET_APPLICATION_ID (66) | 4 |
| 15 | FLOW_FLAGS | FLOW_FLAGS (65) | 2 |
| 16 | FORWARDING_STATUS | FORWARDING_STATUS (89) | 1 |
| 17 | flowEndReason | flowEndReason (136) | 1 |
| 18 | FLOW_SAMPLER_ID | FLOW_SAMPLER_ID (48) | 1 |
| 19 | IP_SRC_ADDR | IP_SRC_ADDR (8) | 4 |
| 20 | IP_DST_ADDR | IP_DST_ADDR (12) | 4 |
| 21 | postNATSourceIPv4Address | postNATSourceIPv4Address (225) | 4 |
| 22 | postNATDestinationIPv4Address | postNATDestinationIPv4Address (226) | 4 |
| 23 | postNAPTSourceTransportPort | postNAPTSourceTransportPort (227) | 2 |
| 24 | postNAPTDestinationTransportPort | postNAPTDestinationTransportPort (228) | 2 |

<!-- page 954 -->

### 268 - ICMPV4_AF_NAT

| **Description** | AF NAT ICMPv4 traffic (4->6) |
|---|---|
| **Data Field Count** | 24 |

<!-- page 955 -->

### Data fields

| **Field #** | **Field** | **Type** | **Length** |
|---|---|---|---|
| 1 | BYTES | BYTES (1) | 8 |
| 2 | OUT_BYTES | OUT_BYTES (23) | 8 |
| 3 | PKTS | PKTS (2) | 4 |
| 4 | OUT_PKTS | OUT_PKTS (24) | 4 |
| 5 | FIRST_SWITCHED | FIRST_SWITCHED (22) | 4 |
| 6 | LAST_SWITCHED | LAST_SWITCHED (21) | 4 |
| 7 | INPUT_SNMP | INPUT_SNMP (10) | 2 |
| 8 | OUTPUT_SNMP | OUTPUT_SNMP (14) | 2 |
| 9 | ICMP_TYPE | ICMP_TYPE (32) | 2 |
| 10 | PROTOCOL | PROTOCOL (4) | 1 |
| 11 | SRC_TOS | SRC_TOS (5) | 1 |
| 12 | DST_TOS | DST_TOS (55) | 1 |
| 13 | APPLICATION_ID | APPLICATION_ID (95) | 9 |
| 14 | INTERNET_APPLICATION_ID | INTERNET_APPLICATION_ID (66) | 4 |
| 15 | FLOW_FLAGS | FLOW_FLAGS (65) | 2 |
| 16 | FORWARDING_STATUS | FORWARDING_STATUS (89) | 1 |
| 17 | flowEndReason | flowEndReason (136) | 1 |
| 18 | FLOW_SAMPLER_ID | FLOW_SAMPLER_ID (48) | 1 |
| 19 | IPV6_SRC_ADDR | IPV6_SRC_ADDR (27) | 16 |
| 20 | IPV6_DST_ADDR | IPV6_DST_ADDR (28) | 16 |
| 21 | postNATSourceIPv6Address | postNATSourceIPv6Address (281) | 16 |
| 22 | postNATDestinationIPv6Address | postNATDestinationIPv6Address (282) | 16 |
| 23 | postNAPTSourceTransportPort | postNAPTSourceTransportPort (227) | 2 |
| 24 | postNAPTDestinationTransportPort | postNAPTDestinationTransportPort (228) | 2 |

### 269 - ICMPV6_NAT

| **Description** | Source/Destination NAT ICMPv6 traffic |
|---|---|
| **Data Field Count** | 24 |

<!-- page 956 -->

### Data fields

| **Field #** | **Field** | **Type** | **Length** |
|---|---|---|---|
| 1 | BYTES | BYTES (1) | 8 |
| 2 | OUT_BYTES | OUT_BYTES (23) | 8 |
| 3 | PKTS | PKTS (2) | 4 |
| 4 | OUT_PKTS | OUT_PKTS (24) | 4 |
| 5 | FIRST_SWITCHED | FIRST_SWITCHED (22) | 4 |
| 6 | LAST_SWITCHED | LAST_SWITCHED (21) | 4 |
| 7 | INPUT_SNMP | INPUT_SNMP (10) | 2 |
| 8 | OUTPUT_SNMP | OUTPUT_SNMP (14) | 2 |
| 9 | ICMP_TYPE | ICMP_TYPE (32) | 2 |
| 10 | PROTOCOL | PROTOCOL (4) | 1 |
| 11 | SRC_TOS | SRC_TOS (5) | 1 |
| 12 | DST_TOS | DST_TOS (55) | 1 |
| 13 | APPLICATION_ID | APPLICATION_ID (95) | 9 |
| 14 | INTERNET_APPLICATION_ID | INTERNET_APPLICATION_ID (66) | 4 |
| 15 | FLOW_FLAGS | FLOW_FLAGS (65) | 2 |
| 16 | FORWARDING_STATUS | FORWARDING_STATUS (89) | 1 |
| 17 | flowEndReason | flowEndReason (136) | 1 |
| 18 | FLOW_SAMPLER_ID | FLOW_SAMPLER_ID (48) | 1 |
| 19 | IP_SRC_ADDR | IP_SRC_ADDR (8) | 4 |
| 20 | IP_DST_ADDR | IP_DST_ADDR (12) | 4 |
| 21 | postNATSourceIPv6Address | postNATSourceIPv6Address (281) | 16 |
| 22 | postNATDestinationIPv6Address | postNATDestinationIPv6Address (282) | 16 |
| 23 | postNAPTSourceTransportPort | postNAPTSourceTransportPort (227) | 2 |
| 24 | postNAPTDestinationTransportPort | postNAPTDestinationTransportPort (228) | 2 |

### 270 - ICMPV6_AF_NAT

| **Description** | AF NAT ICMPv6 traffic (6->4) |
|---|---|
| **Data Field Count** | 24 |

<!-- page 957 -->

### Data fields

| **Field #** | **Field** | **Type** | **Length** |
|---|---|---|---|
| 1 | BYTES | BYTES (1) | 8 |
| 2 | OUT_BYTES | OUT_BYTES (23) | 8 |
| 3 | PKTS | PKTS (2) | 4 |
| 4 | OUT_PKTS | OUT_PKTS (24) | 4 |
| 5 | FIRST_SWITCHED | FIRST_SWITCHED (22) | 4 |
| 6 | LAST_SWITCHED | LAST_SWITCHED (21) | 4 |
| 7 | INPUT_SNMP | INPUT_SNMP (10) | 2 |
| 8 | OUTPUT_SNMP | OUTPUT_SNMP (14) | 2 |
| 9 | ICMP_TYPE | ICMP_TYPE (32) | 2 |
| 10 | PROTOCOL | PROTOCOL (4) | 1 |
| 11 | SRC_TOS | SRC_TOS (5) | 1 |
| 12 | DST_TOS | DST_TOS (55) | 1 |
| 13 | APPLICATION_ID | APPLICATION_ID (95) | 9 |
| 14 | INTERNET_APPLICATION_ID | INTERNET_APPLICATION_ID (66) | 4 |
| 15 | FLOW_FLAGS | FLOW_FLAGS (65) | 2 |
| 16 | FORWARDING_STATUS | FORWARDING_STATUS (89) | 1 |
| 17 | flowEndReason | flowEndReason (136) | 1 |
| 18 | FLOW_SAMPLER_ID | FLOW_SAMPLER_ID (48) | 1 |
| 19 | IPV6_SRC_ADDR | IPV6_SRC_ADDR (27) | 16 |
| 20 | IPV6_DST_ADDR | IPV6_DST_ADDR (28) | 16 |
| 21 | postNATSourceIPv4Address | postNATSourceIPv4Address (225) | 4 |
| 22 | postNATDestinationIPv4Address | postNATDestinationIPv4Address (226) | 4 |
| 23 | postNAPTSourceTransportPort | postNAPTSourceTransportPort (227) | 2 |
| 24 | postNAPTDestinationTransportPort | postNAPTDestinationTransportPort (228) | 2 |

## NetFlow on FortiExtender and tunnel interfaces

NetFlow sampling is supported on FortiExtender and VPN tunnel interfaces.

<!-- page 958 -->

VPN tunnel interfaces can be IPsec, IP in IP, or GRE tunnels. NetFlow sampling is supported on both NPU and non-NPU offloaded tunnels.

### Examples

In the following examples, a FortiExtender and a VPN tunnel interface are configured with NetFlow sampling.

**To configure a FortiExtender interface with NetFlow sampling:**

**1.** Configure a FortiExtender interface with NetFlow sampling enabled for both transmitted and received traffic:

```
config system interface
    edit "fext-211"
        set vdom "root"
        set mode dhcp
        set type fext-wan
        set netflow-sampler both
        set role wan
        set snmp-index 8
        set macaddr 2a:4e:68:a3:f4:6a
    next
end
```

**2.** Check the NetFlow status and configuration: Device index 26 is the FortiExtender interface `fext-211`.

```
# diagnose test application sflowd 3
===== Netflow Vdom Configuration =====
Global collector:172.18.60.80:[2055] source ip: 0.0.0.0 active-timeout(seconds):60 inactive-
timeout(seconds):600
____ vdom: root, index=0, is master, collector: disabled (use global config) (mgmt vdom)
   |_ coll_ip:172.18.60.80[2055],src_ip:10.6.30.105,seq_num:300,pkts/time to next template:
18/29
   |_ exported: Bytes:3026268, Packets:11192, Sessions:290 Flows:482
   |____ interface:fext-211 sample_direction:both device_index:26 snmp_index:8
```

**3.** Check the network interface list:

```
# diagnose netlink interface list
...
if=fext-211 family=00 type=1 index=26 mtu=1500 link=0 master=0
ref=27 state=start present fw_flags=60000 flags=up broadcast run multicast
...
```

**4.** Check the session list for the FortiExtender interface and NetFlow flowset packet:

```
# diagnose sys session list
session info: proto=1 proto_state=00 duration=1732 expire=59 timeout=0 flags=00000000
socktype=0 sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255
state=may_dirty netflow-origin netflow-reply
statistic(bytes/packets/allow_err): org=145572/1733/1 reply=145572/1733/1 tuples=2
tx speed(Bps/kbps): 83/0 rx speed(Bps/kbps): 83/0
orgin->sink: org pre->post, reply pre->post dev=5->26/26->5 gwy=10.39.252.244/172.16.200.55
hook=post dir=org act=snat 172.16.200.55:61290->8.8.8.8:8(10.39.252.243:61290)
hook=pre dir=reply act=dnat 8.8.8.8:61290->10.39.252.243:0(172.16.200.55:61290)
misc=0 policy_id=1 auth_info=0 chk_client_info=0 vd=0
serial=00001298 tos=ff/ff app_list=0 app=0 url_cat=0
sdwan_mbr_seq=0 sdwan_service_id=0
rpdb_link_id=00000000 rpdb_svc_id=0 ngfwid=n/a
npu_state=0x040000
no_ofld_reason:
                 non-npu-intf
total session 1
```

<!-- page 959 -->
**5.** The flowset packet can be captured on UDP port 2055 by a packet analyzer, such as Wireshark:

**To configure a VPN tunnel interface with NetFlow sampling:**

**1.** Configure a VPN interface with NetFlow sampling enabled for both transmitted and received traffic:

```
config system interface
    edit "A-to-B_vpn"
        set vdom "vdom1"
        set type tunnel
        set netflow-sampler both
        set snmp-index 42
        set interface "port3"
    next
end
```

**2.** Configure the VPN tunnel:

<!-- page 960 -->

```
config vpn ipsec phase1-interface
    edit "A-to-B_vpn"
        set interface "port3"
        set peertype any
        set net-device disable
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set comments "VPN: A-to-B_vpn [Created by VPN wizard]"
        set wizard-type static-fortigate
        set remote-gw 10.2.2.2
        set psksecret ENC
    next
end
config vpn ipsec phase2-interface
    edit "A-to-B_vpn"
        set phase1name "A-to-B_vpn"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm
chacha20poly1305
        set comments "VPN: A-to-B_vpn [Created by VPN wizard]"
        set src-addr-type name
        set dst-addr-type name
        set src-name "A-to-B_vpn_local"
        set dst-name "A-to-B_vpn_remote"
    next
end
```

**3.** Check the NetFlow status and configuration: Device index 52 is the VPN interface `A-to-B_vpn`.

```
# diagnose test application sflowd 3
===== Netflow Vdom Configuration =====
Global collector:172.18.60.80:[2055] source ip: 0.0.0.0 active-timeout(seconds):60 inactive-
timeout(seconds):15
____ vdom: vdom1, index=1, is master, collector: disabled (use global config) (mgmt vdom)
   |_ coll_ip:172.18.60.80[2055],src_ip:10.1.100.1,seq_num:60,pkts/time to next template: 15/6
   |_ exported: Bytes:11795591, Packets:48160, Sessions:10 Flows:34
   |____ interface:A-to-B_vpn sample_direction:both device_index:52 snmp_index:42
```

**4.** Check the session list for the VPN interface and NetFlow flowset packet (unencapsulated traffic going through the VPN tunnel):

```
# diagnose sys session list
session info: proto=6 proto_state=01 duration=6 expire=3599 timeout=3600 flags=00000000
socktype=0 sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255
state=may_dirty npu netflow-origin netflow-reply
statistic(bytes/packets/allow_err): org=6433/120/1 reply=884384/713/1 tuples=2
tx speed(Bps/kbps): 992/7 rx speed(Bps/kbps): 136479/1091
orgin->sink: org pre->post, reply pre->post dev=10->52/52->10 gwy=10.2.2.2/10.1.100.22
hook=pre dir=org act=noop 10.1.100.22:43714->172.16.200.55:80(0.0.0.0:0)
hook=post dir=reply act=noop 172.16.200.55:80->10.1.100.22:43714(0.0.0.0:0)
pos/(before,after) 0/(0,0), 0/(0,0)
src_mac=00:0c:29:ac:ae:4f
misc=0 policy_id=5 auth_info=0 chk_client_info=0 vd=1
serial=00003b6c tos=ff/ff app_list=0 app=0 url_cat=0
sdwan_mbr_seq=0 sdwan_service_id=0
rpdb_link_id=00000000 rpdb_svc_id=0 ngfwid=n/a
npu_state=0x000001 no_offload
npu info: flag=0x82/0x00, offload=0/0, ips_offload=0/0, epid=0/0, ipid=0/0, vlan=0x0000/0x0000
vlifid=0/0, vtag_in=0x0000/0x0000 in_npu=0/0, out_npu=0/0, fwd_en=0/0, qid=0/0
no_ofld_reason:
                 disabled-by-policy
total session 1
```

<!-- page 961 -->
**5.** The flowset packet can be captured on UDP port 2055 by a packet analyzer, such as Wireshark:

## Allow multiple NetFlow collectors

FortiOS can be configured with a maximum of six NetFlow collectors. This also applies to multi-VDOM environments where a maximum of six NetFlow collectors can be used globally or on a per-VDOMs basis. This feature enables up to a maximum of six unique parallel NetFlow streams or transmissions per NetFlow sample to six different NetFlow collectors. The NetFlow collector configuration can only be configured in the CLI.

The `netflow` command is global, and utilized by the management VDOM. The `vdom-netflow` command is only available for non-management VDOMs.

```
config system {netflow | vdom-netflow}
    config collectors
        edit <id>
            set collector-ip <IP address>
            set collector-port <port>
            set source-ip <IP address>
            set interface-select-method {auto | sdwan | specify}
            set interface <interface>
        next
    end
end
```

<!-- page 962 -->
| `collector-ip` | Enter the IPv4 or IPv6 address of the NetFlow collector that NetFlow agents added to interfaces in this VDOM send NetFlow datagrams to. |
|---|---|
| `collector-port` | Enter the UDP port number used for sending NetFlow datagrams; only configure if it is required by the NetFlow collector or network configuration (0 - 65535, default = 6343). |
| `source-ip` | Enter the source IPv4 or IPv6 address for the NetFlow agent. |
| `interface-select-method` | Specify how to select the outgoing interface to reach the server. • `auto`: Set the outgoing interface automatically. • `sdwan`: Set the outgoing interface by SD-WAN or policy routing rules. • `specify`: Set the outgoing interface manually. |
| `interface <interface>` | Enter the outgoing interface to reach the server. |

If the `interface-select-method` is set to `auto`, the outgoing interface that is used to send the sampled NetFlow traffic to the NetFlow collector is decided by the routing table lookup.

### Example 1: Multiple NetFlow collectors in a non-VDOM environment

In this example, six NetFlow collectors are configured in a non-VDOM environment with NetFlow sampling on the port1 interface.

**To configure multiple NetFlow collectors:**

**1.** Configure the NetFlow collectors:

```
config system netflow
   config collectors
   set active-flow-timeout 60
   set template-tx-timeout 60
        edit 1
            set collector-ip 172.16.200.155
            set collector-port 2055
            set source-ip 172.16.200.6
            set interface-select-method specify
            set interface "port1"
        next
        edit 2
            set collector-ip 10.1.100.59
            set collector-port 2056
            set source-ip 10.1.100.6
            set interface-select-method specify
            set interface "port2"
        next
        edit 3
            set collector-ip 172.18.60.80
            set collector-port 2057
            set interface-select-method specify
            set interface "port1"
        next
        edit 4
            set collector-ip "172.18.60.1"
            set collector-port 2058
        next
        edit 5
            set collector-ip "172.18.60.3"
            set collector-port 2059
        next
        edit 6
            set collector-ip "172.18.60.4"
            set collector-port 2060
        next
    end
end
```

<!-- page 963 -->
**2.** Configure NetFlow sampling on port1:

```
config system interface
    edit port1
        set netflow-sampler both
    next
end
```

**3.** Verify the NetFlow diagnostics. **a.** Verify the NetFlow configuration status:

```
# diagnose test application sflowd 3
===== Netflow Vdom Configuration =====
Global collector(s) active-timeout(seconds):60 inactive-timeout(seconds):15
    Collector id:1: 172.16.200.155[2055] source IP:172.16.200.6
    Collector id:2: 10.1.100.59[2056] source IP:10.1.100.6
    Collector id:3: 172.18.60.80[2057] source IP:
    Collector id:4: 172.18.60.1[2058] source IP:
    Collector id:5: 172.18.60.3[2059] source IP:
    Collector id:6: 172.18.60.4[2060] source IP:
____ vdom: root, index=0, is master, collector: disabled (use global config) (mgmt vdom)
   |_ coll_ip:172.16.200.155:2056,src_ip:172.16.200.6
   |_ coll_ip:10.1.100.59:2057,src_ip:10.1.100.6
   |_ coll_ip:172.18.60.80:2058,src_ip:172.16.200.6
   |_ coll_ip:172.18.60.1:2058,src_ip:172.16.200.6
   |_ coll_ip:172.18.60.3:2059,src_ip:172.16.200.6
   |_ coll_ip:172.18.60.4:2060,src_ip:172.16.200.6
   |_ seq_num:13 pkts/time to next template: 16/29
   |_ exported: Bytes:2533746, Packets:3911, Sessions:70 Flows:70
   |_ active_intf: 1
   |____ interface:port1 sample_direction:both device_index:9 snmp_index:3
```

<!-- page 964 -->
**b.** Verify the sampled NetFlow traffic packet capture:

```
# diagnose sniffer packet any 'udp and port 2056 or 2057 or 2058' 4
filters=[udp and port 2056 or 2057 or 2058]
5.717060 port1 out 172.16.200.6.2472 -> 172.16.200.155.2055: udp 60
5.717068 port2 out 10.1.100.6.2472 -> 10.1.100.59.2056: udp 60
5.717075 port1 out 172.16.200.6.2472 -> 172.18.60.80.2057: udp 60
5.717078 port1 out 172.16.200.6.2472 -> 172.18.60.1.2058: udp 60
5.717081 port1 out 172.16.200.6.2472 -> 172.18.60.3.2059: udp 60
5.717085 port1 out 172.16.200.6.2472 -> 172.18.60.4.2060: udp 60
```

### Example 2: Multiple NetFlow collectors in a multi-VDOM environment

In this example, six NetFlow collectors are configured in a multi-VDOM environment globally and per VDOM. NetFlow sampling is on the port1 and port4 interfaces.

Please note it is not mandatory to set up per-VDOM NetFlow collectors in a multi-vdom environment. However, if you don’t enable per-VDOM collectors, the settings of the global NetFlow Collector will be used instead.

**To configure multiple NetFlow collectors:**

**1.** Configure the global NetFlow collectors:

```
config system netflow
   config collectors
   set active-flow-timeout 60
   set template-tx-timeout 60
        edit 1
            set collector-ip 172.16.200.155
            set collector-port 2055
            set source-ip 172.16.200.6
            set interface-select-method specify
            set interface "port1"
        next
        edit 2
            set collector-ip 10.1.100.59
            set collector-port 2056
            set source-ip 10.1.100.6
            set interface-select-method specify
            set interface "port2"
        next
        edit 3
            set collector-ip 172.18.60.80
            set collector-port 2057
            set interface-select-method specify
            set interface "port1"
        next
        edit 4
            set collector-ip "172.18.60.1"
            set collector-port 2058
        next
        edit 5
            set collector-ip "172.18.60.3"
            set collector-port 2059
        next
        edit 6
            set collector-ip "172.18.60.4"
            set collector-port 2060
        next
    end
end
```

<!-- page 965 -->
**2.** Configure the per-VDOM NetFlow collectors:

```
config system vdom-netflow
    set vdom-netflow enable
    config collectors
        edit 1
            set collector-ip "172.10.100.101"
            set collector-port 2059
        next
        edit 2
            set collector-ip "172.10.100.102"
            set collector-port 2060
        next
        edit 3
            set collector-ip "172.10.100.103"
            set collector-port 2061
        next
        edit 4
            set collector-ip "172.10.100.104"
            set collector-port 2062
        next
        edit 5
            set collector-ip "172.10.100.105"
            set collector-port 2063
        next
        edit 6
            set collector-ip "172.10.100.106"
            set collector-port 2064
        next
    end
end
```

**3.** Configure NetFlow sampling on port1 and port4:

<!-- page 966 -->

```
config system interface
    edit port1
        set netflow-sampler both
    next
    edit port4
        set netflow-sampler both
    next
end
```

In a multi-VDOM environment, ensure the interface selected for NetFlow sampling is in the same VDOM as the per-VDOM NetFlow collector. For global NetFlow collectors, the interface selected for NetFlow sampling should be in the management VDOM.

**4.** Verify the NetFlow diagnostics. **a.** Verify the NetFlow configuration status:

```
# diagnose test application sflowd 3
===== Netflow Vdom Configuration =====
Global collector(s) active-timeout(seconds):60 inactive-timeout(seconds):15
    Collector id:1: 172.16.200.155[2055] source IP:172.16.200.6
    Collector id:2: 10.1.100.59[2056] source IP:10.1.100.6
    Collector id:3: 172.18.60.80[2057] source IP:
    Collector id:4: 172.18.60.1[2058] source IP:
    Collector id:5: 172.18.60.3[2059] source IP:
    Collector id:6: 172.18.60.4[2060] source IP:
____ vdom: root, index=0, is master, collector: disabled (use global config) (mgmt vdom)
   |_ coll_ip:172.16.200.155:2056,src_ip:172.16.200.6
   |_ coll_ip:10.1.100.59:2057,src_ip:10.1.100.6
   |_ coll_ip:172.18.60.80:2058,src_ip:172.16.200.6
   |_ coll_ip:172.18.60.1:2058,src_ip:172.16.200.6
   |_ coll_ip:172.18.60.3:2059,src_ip:172.16.200.6
   |_ coll_ip:172.18.60.4:2060,src_ip:172.16.200.6
   |_ seq_num:13 pkts/time to next template: 16/29
   |_ exported: Bytes:2533746, Packets:3911, Sessions:70 Flows:70
   |_ active_intf: 1
   |____ interface:port1 sample_direction:both device_index:9 snmp_index:3
____ vdom: vdom1, index=1, is master, collector: enabled
   |_ coll_ip:172.10.100.101:2059,src_ip:20.1.100.111
   |_ coll_ip:172.10.100.102:2060,src_ip:20.1.100.111
   |_ coll_ip:172.10.100.103:2061,src_ip:20.1.100.111
   |_ coll_ip:172.10.100.104:2062,src_ip:20.1.100.111
   |_ coll_ip:172.10.100.105:2063,src_ip:20.1.100.111
   |_ coll_ip:172.10.100.106:2064,src_ip:20.1.100.111
   |_ seq_num:27 pkts/time to next template: 15/18
   |_ exported: Bytes:5040, Packets:60, Sessions:6 Flows:6
   |_ active_intf: 1
   |____ interface:port4 sample_direction:both device_index:12 snmp_index:6
```

**b.** Verify the sampled NetFlow traffic packet capture:

<!-- page 967 -->

```
# diagnose sniffer packet any 'udp and port 2059 or 2060 or 2061 or 2062 or 2063 or 2064'
4
filters=[udp and port 2059 or 2060 or 2061 or 2062 or 2063 or 2064]
7.005812 port4 out 20.1.100.111.2472 -> 172.10.100.101.2059: udp 60
7.005821 port4 out 20.1.100.111.2472 -> 172.10.100.102.2060: udp 60
7.005826 port4 out 20.1.100.111.2472 -> 172.10.100.103.2061: udp 60
7.005830 port4 out 20.1.100.111.2472 -> 172.10.100.104.2062: udp 60
7.005834 port4 out 20.1.100.111.2472 -> 172.10.100.105.2063: udp 60
7.005838 port4 out 20.1.100.111.2472 -> 172.10.100.106.2064: udp 60
```

## Netflow sampling

Netflow sampling counts the number of packets or bytes an interface has sampled. If the packet count for a session surpasses the configured threshold for transmitted or received traffic on a NetFlow-enabled interface, a NetFlow report is exported. This helps reduce the load on the collector.

```
config system interface
    edit <name>
        set netflow-sampler {tx | rx | both}
        set netflow-sample-rate <integer>
        set netflow-sampler-id <integer>
    next
end
```

| `netflow-sampler {tx \| rx \|` `both}` | Enable/disable NetFlow on this interface and set the data that NetFlow collects. |
|---|---|
| `netflow-sample-rate` `<integer>` | NetFlow sample rate. Sample one packet every configured number of packets (1 - 65535, default = 1, which means standard NetFlow where all packets are sampled). |
| `netflow-sampler-id <integer>` | NetFlow sampler ID. |

All sessions that hit the interface with NetFlow sampling configured are still reported to the exporter daemon (sflowd), which keeps a tally of the sampled packets and bytes. If the session has more ingress, egress, or both, packets than the configured threshold (`netflow-sample-rate`), then a NetFlow report is exported. The Netflow report includes rounded-up numbers of packets and bytes divided by the sampling rate.

In this example, FortiGate is connect on port2 to a NetFlow collector, NetFlow sampling is configured on port2 with a sampling rate of 100. It is assumed that policies are already configured. Packets are sent that hit the policy. If the number of packets is less than the sampling, then no flowset is sent to the collector. If the number of packets is more than the sampling rate, then a flowset is sent to the collector.

**To configure the interface and test sending different numbers of packets:**

**1.** Connect the FortiGate port2 interface to the NetFlow collector. **2.** Configure the interface:

<!-- page 968 -->

```
config system interface
    edit "port2"
        set vdom "root"
        set ip 10.1.100.6 255.255.255.0
        set allowaccess https ssh snmp http telnet
        set type physical
        set netflow-sampler both
        set netflow-sample-rate 100
        set netflow-sampler-id 99
        set alias "To_vlan20"
        set snmp-index 2
        config ipv6
            set ip6-address 2000:10:1:100::6/64
            set ip6-allowaccess https ssh http telnet
        end
        set speed 1000auto
    next
end
```

**3.** Send 80 ICMP packets to pass through port2. Because this is less than the sample rate of 100, the FortiGate does not send any flowsets to the collector after the session timeout.

```
# diagnose sys session list
session info: proto=1 proto_state=00 duration=114 expire=26 timeout=0 refresh_dir=both
flags=00000000 socktype=0 sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255
state=log may_dirty f00 netflow-origin netflow-reply
statistic(bytes/packets/allow_err): org=6720/80/1 reply=6720/80/1 tuples=2
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0
orgin->sink: org pre->post, reply pre->post dev=8->7/7->8 gwy=0.0.0.0/0.0.0.0
hook=post dir=org act=snat 10.1.100.41:20043->172.16.200.155:8(172.16.200.6:20043)
hook=pre dir=reply act=dnat 172.16.200.155:20043->172.16.200.6:0(10.1.100.41:20043)
misc=0 policy_id=44 pol_uuid_idx=8183 auth_info=0 chk_client_info=0 vd=0
serial=0001e4be tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
npu_state=0x000001 no_offload
no_ofld_reason:
                 disabled-by-policy
total session: 1
```

**4.** Send 105 ICMP packets to pass through port2. Because this is more than the sample rate of 100, the FortiGate sends one flowset packet to the collector after the session timeout.

```
# diagnose sys session list
session info: proto=1 proto_state=00 duration=110 expire=55 timeout=0 refresh_dir=both
flags=00000000 socktype=0 sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255
state=log may_dirty f00 netflow-origin netflow-reply
statistic(bytes/packets/allow_err): org=8820/105/1 reply=8820/105/1 tuples=2
tx speed(Bps/kbps): 78/0 rx speed(Bps/kbps): 78/0
orgin->sink: org pre->post, reply pre->post dev=8->7/7->8 gwy=0.0.0.0/0.0.0.0
hook=post dir=org act=snat 10.1.100.41:20072->172.16.200.155:8(172.16.200.6:20072)
hook=pre dir=reply act=dnat 172.16.200.155:20072->172.16.200.6:0(10.1.100.41:20072)
misc=0 policy_id=44 pol_uuid_idx=8183 auth_info=0 chk_client_info=0 vd=0
serial=0001e56f tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
npu_state=0x000001 no_offload
no_ofld_reason:
                 disabled-by-policy
total session: 1
```

<!-- page 969 -->
**5.** Check the flowset:

```
Octets: 88
Post Octets: 88
Packets: 1
Post Packets: 1
......
SamplerID: 99
Srcaddr: 10.1.100.41
Dstaddr: 172.16.200.155
......
```

Because the sample rate is 100, the flowset means: 88 * 100 = 8800 Bytes

- 

- 1 * 100 = 100 Packets This is basically equal to the actual value of 8820 bytes / 105 packets. This shows that after configuring the NetFlow sampling rate, the received flowsets have been reduced, and the flowsets' values are consistent with the actual values, although not exactly the same.

## Filter NetFlow sampling

Exclusion filters can be applied to NetFlow sampling based on criteria including source and destination IP addresses, source and destinations ports, and IP protocol. This enhances the relevance of collected data, streamlines data management processes, and reduces excess network traffic. Exclusion filters are defined globally, and up to 64 can be configured.

```
config system netflow
    config exclusion-filters
        edit <id>
            set source-ip <IP_address>
            set destination-ip <IP_address>
            set source-port <port>
            set destination-port <port>
            set protocol <protocol_ID>
        next
    end
end
```

<!-- page 970 -->
| `source-ip <IP_address>` | Session source address. |
|---|---|
| `destination-ip <IP_address>` | Session destination address. |
| `source-port <port>` | Session source port number or range. |
| `destination-port <port>` | Session destination port number or range. |
| `protocol <protocol_ID>` | Session IP protocol (0 - 255, default = 255, meaning any). |

In this example, IPv4-IPv4 and IPv6-IPv4 exclusion filters are configured on a FortiGate that is connected to a NetFlow connector. Packets are sent that hit the filters, then the session lists are checked for the NetFlow flag and the sessions are checked on the collector.

**To configure and test the NetFlow exclusion filters:**

**1.** Create NetFlow exclusion filters:

```
config system netflow
    set active-flow-timeout 60
    set template-tx-timeout 60
    config exclusion-filters
        edit 44
            set source-ip 10.1.100.41
            set destination-ip 172.16.200.155
        next
        edit 66
            set source-ip 2000:10:1:100::41
            set destination-ip 2000:172:16:200::155
        next
        edit 64
            set source-ip 2000:10:1:100::41
            set destination-ip 65:ff9b::ac10:c837
        next
        edit 46
            set source-ip 10.1.100.41
            set destination-ip 10.1.100.101
        next
    end
    config collectors
        edit 1
            set collector-ip "10.1.100.59"
        next
    end
end
```

**2.** Send packets to generate sessions. **3.** Check if the NetFlow flag is attached in the session/session6 list:

<!-- page 971 -->

- If there are two IPv4-IPv4 sessions, and only the first one matches filter ID 44:

```
# diagnose sys session list
session info: proto=1 proto_state=00 duration=17 expire=59 timeout=0 refresh_dir=both
flags=00000000 socktype=0 sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255
state=log may_dirty f00 netflow-origin netflow-reply
statistic(bytes/packets/allow_err): org=1512/18/1 reply=1512/18/1 tuples=2
tx speed(Bps/kbps): 84/0 rx speed(Bps/kbps): 84/0
orgin->sink: org pre->post, reply pre->post dev=8->7/7->8 gwy=0.0.0.0/0.0.0.0
hook=post dir=org act=snat 10.1.100.41:11165->172.16.200.155:8(172.16.200.6:11165)
hook=pre dir=reply act=dnat 172.16.200.155:11165->172.16.200.6:0(10.1.100.41:11165)
misc=0 policy_id=2 pol_uuid_idx=8173 auth_info=0 chk_client_info=0 vd=0
serial=000032e9 tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
npu_state=0x000001 no_offload
no_ofld_reason:
                 disabled-by-policy
session info: proto=1 proto_state=00 duration=16 expire=59 timeout=0 refresh_dir=both
flags=00000000 socktype=0 sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255
state=log may_dirty f00 netflow-origin netflow-reply
statistic(bytes/packets/allow_err): org=1428/17/1 reply=1428/17/1 tuples=2
tx speed(Bps/kbps): 86/0 rx speed(Bps/kbps): 86/0
orgin->sink: org pre->post, reply pre->post dev=8->7/7->8 gwy=0.0.0.0/0.0.0.0
hook=post dir=org act=snat 10.1.100.41:11166->172.16.200.55:8(172.16.200.6:11166)
hook=pre dir=reply act=dnat 172.16.200.55:11166->172.16.200.6:0(10.1.100.41:11166)
misc=0 policy_id=2 pol_uuid_idx=8173 auth_info=0 chk_client_info=0 vd=0
serial=000032ea tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
npu_state=0x000001 no_offload
no_ofld_reason:
                 disabled-by-policy
total session: 2
```

- If there are two IPv6-IPv4 (NAT64) sessions, and only the first one matches filter ID 64:

```
# diagnose sys session6 list
session6 info: proto=58 proto_state=00 duration=23 expire=59 timeout=0 refresh_dir=both
flags=00000000 sockport=0 socktype=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/0
state=log may_dirty netflow-origin netflow-reply
statistic(bytes/packets/allow_err): org=2392/23/0 reply=2392/23/0 tuples=2
tx speed(Bps/kbps): 102/0 rx speed(Bps/kbps): 102/0
orgin->sink: org pre->post, reply pre->post dev=8->43/43->8
hook=pre dir=org act=dnat 2000:10:1:100::41:11138->65:ff9b::ac10:c837:128
(65:ff9b::ac10:c837:11138)
hook=post dir=reply act=snat 65:ff9b::ac10:c837:11138->2000:10:1:100::41:129
(65:ff9b::ac10:c837:11138)
peer=172.16.201.8:1066->172.16.200.55:8 naf=1
hook=pre dir=org act=noop 172.16.201.8:1066->172.16.200.55:8(0.0.0.0:0)
hook=post dir=reply act=noop 172.16.200.55:1066->172.16.201.8:0(0.0.0.0:0)
misc=0 policy_id=4 pol_uuid_idx=8176 auth_info=0 chk_client_info=0 vd=0
serial=0000067e tos=ff/ff ips_view=9572 app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
npu_state=0x040001 no_offload
no_ofld_reason:
                 disabled-by-policy non-npu-intf
session6 info: proto=58 proto_state=00 duration=25 expire=59 timeout=0 refresh_dir=both
flags=00000000 sockport=0 socktype=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/0
state=log may_dirty netflow-origin netflow-reply
statistic(bytes/packets/allow_err): org=2600/25/0 reply=2600/25/0 tuples=2
tx speed(Bps/kbps): 103/0 rx speed(Bps/kbps): 103/0
orgin->sink: org pre->post, reply pre->post dev=8->43/43->8
hook=pre dir=org act=dnat 2000:10:1:100::41:11137->65:ff9b::ac10:c89b:128
(65:ff9b::ac10:c89b:11137)
hook=post dir=reply act=snat 65:ff9b::ac10:c89b:11137->2000:10:1:100::41:129
(65:ff9b::ac10:c89b:11137)
peer=172.16.201.8:1065->172.16.200.155:8 naf=1
hook=pre dir=org act=noop 172.16.201.8:1065->172.16.200.155:8(0.0.0.0:0)
hook=post dir=reply act=noop 172.16.200.155:1065->172.16.201.8:0(0.0.0.0:0)
misc=0 policy_id=4 pol_uuid_idx=8176 auth_info=0 chk_client_info=0 vd=0
serial=0000067d tos=ff/ff ips_view=9572 app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
npu_state=0x040001 no_offload
no_ofld_reason:
                 disabled-by-policy non-npu-intf
total session6: 2
```

<!-- page 972 -->
**4.** Check on the collector server. The FlowSets are received on collector for the session/session6 if they do not match the filters. If the sessions match the filter in the system NetFlow, then no FlowSets are received on the collector.

- IPv4-IPv4 FlowSets: Do not receive FlowSets that match exclusion filter ID 44:

Receive FlowSets that do not match any exclusion filters:

<!-- page 973 -->

- IPv6-IPv4 FlowSets: Do not receive FlowSets that match exclusion filter ID 64:

Receive FlowSets that do not match any exclusion filters:

<!-- page 974 -->
