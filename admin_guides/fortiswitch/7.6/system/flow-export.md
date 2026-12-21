---
product: "FortiSwitchOS"
version: "7.6.7"
guide: "FortiSwitchOS Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/9c663509-50a3-11f1-a33a-02356ffb40d9/FortiSwitchOS-7.6.7-Administration_Guide%E2%80%94Standalone_Mode.pdf"
source_page: "https://docs.fortinet.com/document/fortiswitch/7.6.7/fortiswitchos-administration-guide"
chapter: "System"
title: "Flow export"
pages: [116, 126]
---

# Flow export

<!-- page 116 -->

To see which models support this feature, refer to the FortiSwitch feature matrix.

<!-- page 117 -->

NOTE:

- Starting in FortiSwitchOS 7.0.0, you can use the CLI to configure multiple flow-export collectors, control how often the template is exported, and specify a Berkeley packet filter (BPF).

- Layer-2 flows for NetFlow version 1 and NetFlow version 5 are not supported.

- For 2xxE models and higher, flow export uses pseudorandom sampling (approximately 1 of x packets).

You can sample IP packets on a FortiSwitch unit and then export the data in NetFlow format or Internet Protocol Flow Information Export (IPFIX) format. Specifying the flow-tracking level controls which fields are exported:

| IPv4 or IPv6 | Flow-tracking level | Fields that are exported |
|---|---|---|
| IPv4 and IPv6 | MAC | • Source MAC Address • Destination MAC Address • First Switched Time • Last Switched Time • Bytes • Packets • Input Interface Index • Output Interface Index |
| IPv4 | IP | • Source IPv4 Address • Destination IPv4 Address • First Switched Time • Last Switched Time • Bytes • Packets • Input Interface Index • Output Interface Index |
| IPv6 | IP | • Source IPv6 Address • Destination IPv6 Address • First Switched Time • Last Switched Time • Bytes • Packets • Input Interface Index • Output Interface Index • IP Protocol Version |
| IPv4 or IPv6 | Flow-tracking level | Fields that are exported |
| IPv4 | Protocol | • Source IPv4 Address • Destination IPv4 Address • First Switched Time • Last Switched Time • Bytes • Packets • Input Interface Index • Output Interface Index • IP Protocol version • Protocol • TOS |
| IPv6 | Protocol | • Source IPv6 Address • Destination IPv6 Address • First Switched Time • Last Switched Time • Bytes • Packets • Input Interface Index • Output Interface Index • IP Protocol Version • Protocol • TOS |
| IPv4 | Port | • Source IPv4 Address • Destination IPv4 Address • First Switched Time • Last Switched Time • Bytes • Packets • Input Interface Index • Output Interface Index • IP Protocol version • Protocol • TOS • Source Port • Destination Port • TCP Flags |
| IPv4 or IPv6 | Flow-tracking level | Fields that are exported |
| IPv6 | Port | • Source IPv6 Address • Destination IPv6 Address • First Switched Time • Last Switched Time • Bytes • Packets • Input Interface Index • Output Interface Index • IP Protocol Version • Protocol • TOS • Source Port • Destination Port • TCP Flags |
| IPv4 | VLAN | • Source IPv4 Address • Destination IPv4 Address • First Switched Time • Last Switched Time • Bytes • Packets • Input Interface Index • Output Interface Index • IP Protocol version • Protocol • TOS • Source Port • Destination Port • TCP Flags • ICMP Type • Source VLAN ID |
| IPv4 or IPv6 | Flow-tracking level | Fields that are exported |
| IPv6 | VLAN | • Source IPv6 Address • Destination IPv6 Address • First Switched Time • Last Switched Time • Bytes • Packets • Input Interface Index • Output Interface Index • IP Protocol Version • Protocol • TOS • Source Port • Destination Port • TCP Flags • ICMP Type • Source VLAN ID |

<!-- page 118 -->

<!-- page 119 -->

<!-- page 120 -->

The maximum number of concurrent flows is defined by the FortiSwitch model. When this limit is exceeded, the oldest flow expires and is exported.

The following table describes the NetFlow template:

<!-- page 121 -->

The following table describes the IPFIX template:

To use flow export:

1. Enabling packet sampling on page 121 2. Configuring flow export on page 122 3. Viewing the flow-export data on page 125 4. Deleting the flow-export data on page 126

## Enabling packet sampling

To use flow export, you must first enable packet sampling for each switch port and trunk:

```
config switch interface
   edit <interface>
      set packet-sampler enabled
      set packet-sample-rate <0-99999>
   next
end
```

| Variable | Description | Default |
|---|---|---|
| packet-sampler {enabled \| disabled} | Enable or disable packet sampling for flow export. | disabled |
| packet-sample-rate <0-99999> | If packet-sampler is set to enabled, you can change the packet sample rate. | 512 |

<!-- page 122 -->

## Configuring flow export

Using the GUI:

1. Go to System > Flow Export > Configure. 2. Configure the collectors. a. Click +. b. In the Name field, enter the name of the collector. c. Required. In the IP field, enter the IPv4 address for the collector. When the value is “0.0.0.0” or blank, the feature is disabled. d. In the Port field, enter the port number for the collector. The default port for NetFlow is 2055; the default port for IPFIX is 4739. e. In the Transport dropdown list, select SCTP, TCP, or UDP for the transport of exported packets. 3. Configure the flow export options. a. In the Format drop-down list, select the format of the exported flow data as NetFlow version 1, NetFlow version 5, NetFlow version 9, or IPFIX sampling. NOTE: When the export format is NetFlow version 5, the sample rate used in the exported packets is derived from the lowest port number where sampling is enabled. Fortinet recommends that administrators using NetFlow version 5 set the sample rate consistently across all ports. b. In the Identity field, enter a unique number to identify which FortiSwitch unit the data originates from. If the identity is not specified, the “Burn in MAC” value is used instead (from the `get system status` command output). c. In the Level field, select the flow-tracking level from one of the following: —When you select IP, the FortiSwitch unit collects the source IP address and destination IP address from the sample packet. —When you select MAC, the FortiSwitch unit collects the source MAC address and destination MAC address from the sample packet. —When you select Port, the FortiSwitch unit collects the source IP address, destination IP address, source port, destination port, and protocol from the sample packet. —When you select Protocol, the FortiSwitch unit collects the source IP address, destination IP address, and protocol from the sample packet. —When you select VLAN, the FortiSwitch unit collects the source IP address, destination IP address, source port, destination port, protocol, and VLAN from the sample packet. d. In the Max Export Packet Size (Bytes) field, enter the maximum size of exported packets in the application level. 4. Configure the timeouts. a. In the General field, enter the general timeout in seconds for the flow session. b. In the ICMP field, enter the ICMP timeout for the flow session. c. In the Max field, enter the maximum number of seconds before the flow session times out. d. In the TCP field, enter the TCP timeout for the flow session. e. In the TCP FIN field, enter the TCP FIN flag timeout for the flow session. f. In the TCP RST field, enter the TCP RST flag timeout for the flow session. g. In the UDP field, enter the UDP timeout for the flow session. 5. Configure the aggregates. a. Select +. b. In the ID field, enter a number to identify the entry or use the default value. c. Required. In the IP/Netmask field, enter the IPv4 address and mask to match. All matching sessions are aggregated into the same flow.

<!-- page 123 -->

d. To add another entry, select +. 6. Select Update.

Using the CLI:

```
config system flow-export
   set filter <BPF_filter>
   set format {netflow1 | netflow5 | netflow9 | ipfix}
   set identity <hexadecimal>
   set level {ip | mac | port | proto | vlan}
   set max-export-pkt-size <512-9216 bytes>
   set template-export-period <1-60 minutes>
   set timeout-general <60-604800 seconds>
   set timeout-icmp <60-604800 seconds>
   set timeout-max <60-604800 seconds>
   set timeout-tcp <60-604800 seconds>
   set timeout-tcp-fin <60-604800 seconds>
   set timeout-tcp-rst <60-604800 seconds>
   set timeout-udp <60-604800 seconds>
   config collectors
      edit <collector_name>
         set ip <IPv4_address>
         set port <port_number>
         set transport {sctp | tcp | udp}
      end
   config aggregates
      edit <aggregate_ID>
         set ip <IPv4_address_mask>
      end
   end
```

| Variable | Description | Default |
|---|---|---|
| filter <string> | Specify the Berkeley packet filter (BPF) to use. For example, `set filter "host 33.33.33.2"`. | No default |
| format {netflow1 \| netflow5 \| netflow9 \| ipfix} | You can set the format of the exported flow data as NetFlow version 1, NetFlow version 5, NetFlow version 9, or IPFIX sampling. NOTE: When the export format is NetFlow version 5, the sample rate used in the exported packets is derived from the lowest port number where sampling is enabled. Fortinet recommends that administrators using NetFlow version 5 set the sample rate consistently across all ports. | netflow9 |
| identity <hexadecimal> | Required. Enter a unique number to identify which FortiSwitch unit the data originates from. The range of values is 0x00000000-0xFFFFFFFF. If `identity` is not specified, the “Burn in MAC” value is used instead (see `get system` `status`). | 0x00000000 |
| level {ip \| mac \| port \| proto \| vlan} | You can set the flow-tracking level to one of the following: - `ip`— The FortiSwitch unit collects the source IP address and destination IP address from the sample packet. | ip |
| Variable | Description | Default |
|  | • `mac`—The FortiSwitch unit collects the source MAC address and destination MAC address from the sample packet. • `port`—The FortiSwitch unit collects the source IP address, destination IP address, source port, destination port, and protocol from the sample packet. • `proto`—The FortiSwitch unit collects the source IP address, destination IP address, and protocol from the sample packet. • `vlan`—The FortiSwitch unit collects the source IP address, destination IP address, source port, destination port, protocol, and VLAN from the sample packet. |  |
| max-export-pkt-size <integer> | Set the maximum size in bytes of exported packets in the application level. The range of values is 512-9216. | 512 |
| template-export-period <1-60> | Set the number of minutes before the template is exported. | 5 |
| timeout-general <integer> | Set the general timeout in seconds for the flow session. The range of values is 60-604800. | 3600 |
| timeout-icmp <integer> | Set the ICMP timeout for the flow session. The range of values is 60-604800. | 300 |
| timeout-max <integer> | Set the maximum number of seconds before the flow session times out. The range of values is 60-604800. | 604800 |
| timeout-tcp <integer> | Set the TCP timeout for the flow session. The range of values is 60-604800. | 3600 |
| timeout-tcp-fin <integer> | Set the TCP FIN flag timeout for the flow session. The range of values is 60-604800. | 300 |
| timeout-tcp-rst <integer> | Set the TCP RST flag timeout for the flow session. The range of values is 60-604800. | 120 |
| timeout-udp <integer> | Set the UDP timeout for the flow session. The range of values is 60-604800. | 300 |

> config collectors

| <collector_name> | Enter the name of the flow-export collector. | No default |
|---|---|---|
| ip <IPv4_address> | Enter the IP address for the collector. The default is 0.0.0.0. Setting the value to “0.0.0.0” or “” disables this feature. The format is xxx.xxx.xxx.xxx. | 0.0.0.0 |
| port <port_number> | Enter the port number for the collector. The range of values is 0-65535. The default port for NetFlow is 2055; the default port for IPFIX is 4739. | 0 |
| Variable | Description | Default |
| transport {sctp \| tcp \| udp} | You can set exported packets to use UDP, TCP, or SCTP for transport. | udp |

> config aggregates

| <id> | Enter the identifier. | No default |
|---|---|---|
| <IPv4_address_mask> | Enter the IPv4 address and mask to match. All matching sessions are aggregated into the same flow. | No default |

<!-- page 124 -->

<!-- page 125 -->

For example:

```
config system flow-export
   config collectors
      edit "netflow-col-1"
         set ip 192.168.3.100
         set port 0
      next
      edit "netflow-col-2"
         set ip 192.168.4.100
         set port 2004
      next
   end
end
```

## Viewing the flow-export data

Using the GUI:

Go to System > Flow Export > Monitor.

Using the CLI:

You can display the flow-export data or raw data for a specified number of records or for all records. You can also display statistics for flow-export data.

```
get system flow-export-data flows {all | <count>} {ip | subnet | mac | all} <switch_interface_name>
get system flow-export-data flows-raw {all | <count>} {ip | subnet | mac | all} <switch_interface_
      name>
get system flow-export-data statistics
```

Layer-2 flows for netflow1 and netflow5 are not supported. For the output of the `get` `system flow-export-data statistics` command, the Incompatible Type field displays how many flows are not exported because they are not supported.

<!-- page 126 -->

## Deleting the flow-export data

Use the following commands to delete or expire all flow-export data:

```
diagnose sys flow-export delete-flows-all
diagnose sys flow-export expire-flows-all
```
