---
product: "FortiSwitchOS"
version: "8.0.2"
guide: "FortiSwitchOS Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8593316c-d48a-11f1-8c5a-8e4c95ff11ac/FortiSwitchOS-8.0.2-Administration_Guide%E2%80%94Standalone_Mode.pdf"
source_page: "https://docs.fortinet.com/document/fortiswitch/8.0.2/fortiswitchos-administration-guide"
chapter: "Switch"
title: "Parallel Redundancy Protocol"
pages: [443, 450]
---

# Parallel Redundancy Protocol

<!-- page 443 -->

This section covers the following topics:

- Configuring the PRP settings on page 444

- Configuring the PRP channel on page 444

- Clearing the PRP statistics on page 445

- Troubleshooting PRP on page 445

- Configuration examples on page 446

- PRP operation details and limitations on page 449

The Parallel Redundancy Protocol (PRP) is defined in the international standard IEC 62439-3-2016 clause 4. PRP provides seamless communication with fault tolerance by duplicating every unicast frame sent in PRP networks. You can use PRP in different topologies such as ring, bus, or meshed.

A doubly attached node with PRP (DANP) is attached to two independent local area networks (LANs) with similar topologies, named LAN_A and LAN_B, which operate in parallel. A source DANP sends the same frame over both LANs, and a destination DANP receives it from both LANs within a certain time, consumes the first frame, and discards the duplicate. If a LAN fails, a DANP destination continues to operate with the frames from the other LAN.

Uncritical nodes, such as laptops or printers, are usually attached to just one LAN as single attached nodes (SANs). SANs that need to communicate with each other must be on the same LAN. If a critical node without PRP capability needs to communicate with all other nodes, it can be attached to a redundancy box (RedBox). The RedBox allows the single interface node to be attached to both networks and communicate with all other nodes. Because a node behind a RedBox appears to be a doubly attached node (DAN) to the other nodes, it is called a virtual DAN (VDAN). The RedBox itself is a DANP and acts as a proxy on behalf of its VDANs. Because both LAN A and LAB B must be independent, any connections among DANs and RedBoxes are not allowed.

The simplest PRP topology configuration is two switches with two links between them; the ports connected to these two links serve as PRP channel ports. PRP channel ports are always a pair of an odd-numbered switch port and an even-numbered switch port. The pair of switch ports are hard coded, for example, port1-port2, port3-port4,…port27-port28.

<!-- page 444 -->

The following figure shows a PRP example of a general redundant network:

## Configuring the PRP settings

Use the following commands to configure PRP settings:

```
config switch prp settings
   set mac-da <0-255>
   set life-check-interval <2-60 seconds>
end
```

| Variable | Description | Default |
|---|---|---|
| mac-da <0-255> | Specify the last 8 bits of the PRP supervision frame MAC DA. | 0 |
| life-check-interval <2-60 seconds> | Specify how often (in seconds) the PRP supervision frame is generated for each MAC address in the VDAN table. | 2 |

## Configuring the PRP channel

Use the following commands to configure a PRP channel. You can configure a maximum of two PRP channels (or a combination of one HSR ring and one PRP channel) on an FSR-424F-POE.

```
config switch prp channel
   edit {1 | 2}
      set status {enable | disable}
      set channel-port-pair <physical_port_pair>
      set vlan-id <1-4094>
      set vlan-id-cos <0-7>
      set vlan-id-tagged {enable | disable}
      set prp-internal-vlan <2-4094>
   next
end
```

<!-- page 445 -->
| Variable | Description | Default |
|---|---|---|
| status {enable \| disable} | Enable or disable this PRP channel. | disable |
| channel-port-pair <physical_port_pair> | Select which port A and port B pair to use for this PRP channel. Enter `set channel-port-pair ?` to see the available physical port pairs. | No default |
| vlan-id <1-4094> | Enter the VLAN identifier of the supervision frame. This option is available only when `vlan-id-tagged` is set to `enable`. | 1 |
| vlan-id-cos <0-7> | Enter the class of service (CoS) value to be set in the VLAN tag of the supervision frame. This option is available only when `vlan-id-tagged` is set to `enable`. | 0 |
| vlan-id-tagged {enable \| disable} | Enable or disable supervision frame VLAN ID tagging. | disable |
| prp-internal-vlan <2-4094> | Assign all MAC addresses of this PRP channel to this internal VLAN ID. NOTE: If you are using an HSR ring and a PRP channel in your network, you need to change the default value so that each HSR ring and PRP channel is in a different internal VLAN. | No default |

## Clearing the PRP statistics

To delete the PRP statistics from the FortiSwitch unit:

```
diagnose switch prp clear
```

## Troubleshooting PRP

Use the following commands to troubleshoot your PRP configuration:

```
diagnose switch prp {config | node-table | settings | stats | status | vdan-table}
```

| Variable | Description |
|---|---|
| config | Display the current PRP configuration. |
| node-table | Display the PRP node table. |
| settings | Display the current PRP settings. |
| stats | Display the PRP statistics. |
| Variable | Description |
| status | Display the current PRP status. |
| vdan-table | Display the PRP VDAN table. |

<!-- page 446 -->

## Configuration examples

### Example 1: Simple PRP topology

The following figure shows a simple PRP topology. H1 and H2 are IEDs.

This topology has the following connections:

- For FSW1:

- Interlink port (port1 connects to H1).

- Channel ports(PRP Channel1 connects to port5 and port6)

- For FSW2:

- Interlink port (port2 connects to H2).

- Channel ports (PRP Channel1 connects to port5 and port6)

To configure FSW1:

```
config switch prp channel
   edit 1
      set status enable
      set channel-port-pair port3-port4
      set prp-internal-vlan 4093
   next
end
config switch interface
   edit "port1"
      set description "Interlink port FSW1 PRP1"
      set native-vlan 4093
   next
end
```

<!-- page 447 -->
To configure FSW2:

```
config switch prp channel
   edit 1
      set status enable
      set channel-port-pair port3-port4
      set prp-internal-vlan 4093
   next
end
config switch interface
   edit "port2"
      set description "Interlink port FSW2 PRP1"
      set native-vlan 4093
   next
end
```

### Example 2: Two PRP channels

The following topology contains two PRP channels. H1, H2, H3, and H4 are IEDs.

This topology has the following connections:

- For FSW1:

- Interlink port (port1 connects to H1).

- Channel ports (PRP Channel1 uses port5 and port6)

- For FSW2:

- Interlink port (port2 connects to H2; port3 connects to H3).

- Channel ports (PRP Channel1 uses port5 and port6; PRP Channel2 uses port7 and port8)

- For FSW3:

- Interlink port (port4 connects to H4).

- Channel ports(PRP Channel2 uses port7 and port8)

To configure FSW1:

```
config switch prp channel
   edit 1
      set status enable
      set channel-port-pair port5-port6
      set prp-internal-vlan 4093
   next
end
config switch interface
   edit "port1"
      set description "Interlink port FSW1 PRP1"
      set native-vlan 4093
   next
end
```

<!-- page 448 -->
To configure FSW2:

```
config switch prp channel
   edit 1
      set status enable
      set channel-port-pair port5-port6
      set prp-internal-vlan 4093
   next
   edit 2
      set status enable
      set channel-port-pair port7-port9
      set prp-internal-vlan 4092
   next
end
config switch interface
   edit "port2"
      set description "Interlink port FSW2 PRP1"
      set native-vlan 4093
   next
   edit "port3"
      set description "Interlink port FSW2 PRP2"
      set native-vlan 4092
   next
end
```

To configure FSW3:

```
config switch prp channel
   edit 2
      set status enable
      set channel-port-pair port7-port8
      set prp-internal-vlan 4092
   next
end
config switch interface
   edit "port4"
      set description "Interlink port FSW3 PRP2"
      set native-vlan 4092
   next
end
```

<!-- page 449 -->
## PRP operation details and limitations

Review the following limitations before configuring PRP:

- Any physical port that is configured with the `prp-internal-vlan` as the native VLAN becomes the interlink port; any nodes or hosts connected to this interlink port becomes VDANs.

- Interlink ports cannot be configured with allowed VLANs other than the `prp-internal-vlan`.

- When the `prp-internal-vlan` configuration is removed from the interlink port, the interlink port becomes a normal switch port.

- PRP supervision and data packets can be captured at ring ports with the help of a mirror and viewed for debugging purpose.

- When a PRP channel is enabled, a static trunk is created with the channel ports as members.

- The recommended maximum number of nodes in one PRP channel is 512. Nodes are all the DANH and VDAN devices that can be connected to the ring at the same time. When a table is full, no new MAC address is learned in the PRP node table or VDAN table until there is a free entry in the table.

- PRP channel ports can only be configured in layer-2 mode. LACP and STP are disabled.

- When PRP is enabled, the `mac-aging-interval` (under `config switch global`) is changed to 60 seconds. When PRP is disabled, the `mac-aging-interval` is changed to the default value, 300.

- Layer-3 routing is not supported in PRP.

- Interlinks ports cannot be multiple members of a LAG.

- RSTP+ is not supported in PRP.

- PRP only allows static-isl and no auto-vlan to the FortiGate device.

- You cannot share interlink ports between RedBoxes.

- The PRP traffic load cannot exceed 90% of the bandwidth of the gigabit Ethernet interface channels.

<!-- page 450 -->
