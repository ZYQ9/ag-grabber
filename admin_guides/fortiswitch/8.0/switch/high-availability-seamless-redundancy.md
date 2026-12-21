---
product: "FortiSwitchOS"
version: "8.0.2"
guide: "FortiSwitchOS Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8593316c-d48a-11f1-8c5a-8e4c95ff11ac/FortiSwitchOS-8.0.2-Administration_Guide%E2%80%94Standalone_Mode.pdf"
source_page: "https://docs.fortinet.com/document/fortiswitch/8.0.2/fortiswitchos-administration-guide"
chapter: "Switch"
title: "High-Availability Seamless Redundancy"
pages: [436, 443]
---

# High-Availability Seamless Redundancy

<!-- page 436 -->

This section covers the following topics:

- Configuring the HSR settings on page 437

- Configuring the HSR ring on page 437

- Clearing the HSR statistics on page 438

- Troubleshooting HSR on page 438

- Configuration examples on page 439

- HSR operation details and limitations on page 442

High-Availability Seamless Redundancy (HSR) is defined in the international standard IEC 62439-3-2016 clause 5. HSR provides seamless communication with fault tolerance by duplicating every unicast frame sent in HSR networks. Although HSR can be used in different topologies such as ring, bus, and mesh, the most commonly used topology is a single ring topology. This document focuses on the HSR ring topology. A simple HSR network consists of doubly attached bridging nodes, each having two ring ports, interconnected by full-duplex links, as shown in the following figure:

The two ring ports are referred to as port A and port B or the ring port pair. HSR ring ports are always a pair of an odd-numbered switch port and an even-numbered switch port. The pair of switch ports are hard coded, for example, port1-port2, port3-port4,…port27-port28. Port A has a lower port number than port B.

Nodes within the ring must be HSR-capable bridging nodes to avoid the use of dedicated bridges. Each node has two ports operated in parallel, which are doubly attached nodes with HSR protocol (DANHs). Singly attached nodes (SANs), such as laptops or printers, cannot be attached directly to the ring. Instead, the SANs are attached through a redundancy box (RedBox).

A source DANH sends a frame (a “C” frame) passed from its upper layers, prefixes it with an HSR tag to identify frame duplicates, and sends the frame over each port (“A” frame and “B” frame). A destination DANH receives, in the fault-free

<!-- page 437 -->

state, two identical frames from each port within a certain interval and removes the HSR tag of the first frame before passing it to its upper layers.

The simplest HSR topology contains two switches with two links between them; the ports connected to these two links serve as the HSR ring ports.

## Configuring the HSR settings

Use the following commands to configure HSR settings:

```
config switch hsr settings
   set mac-da <0-255>
   set life-check-interval <2-60 seconds>
end
```

| Variable | Description | Default |
|---|---|---|
| mac-da <0-255> | Specify the last 8 bits of the HSR supervision frame MAC destination address (DA). | 0 |
| life-check-interval <2-60 seconds> | Specify how often (in seconds) the HSR supervision frame is generated for each MAC address in the VDAN table. | 2 |

## Configuring the HSR ring

Use the following commands to configure an HSR ring. You can configure a maximum of two HSR rings (or a combination of one HSR ring and one PRP channel) on a FortiSwitch unit.

```
config switch hsr ring
   edit {1 | 2}
       set status {enable | disable}
      set ring-port-pair <physical_port_pair>
      set redbox-mode hsr-san
      set vlan-id <1-4094>
      set vlan-id-cos <0-7>
      set vlan-id-tagged {enable | disable}
      set hsr-internal-vlan <VLAN_ID>
   next
end
```

| Variable | Description | Default |
|---|---|---|
| status {enable \| disable} | Enable or disable this HSR ring. | disable |
| ring-port-pair <physical_port_pair> | Select which port A and port B pair to use for this HSR ring. Enter `set ring-port-pair ?` to see the available physical port pairs. | No default |
| redbox-mode hsr-san | HSR-SAN is currenly the only RedBox operation mode supported. | hsr-san |
| Variable | Description | Default |
| vlan-id <1-4094> | Enter the VLAN identifier of the supervision frame. This option is available only when `vlan-id-tagged` is set to `enable`. | 1 |
| vlan-id-cos <0-7> | Enter the class of service (CoS) value to be set in the VLAN tag of the supervision frame. This option is available only when `vlan-id-tagged` is set to `enable`. | 0 |
| vlan-id-tagged {enable \| disable} | Enable or disable supervision frame VLAN ID tagging. | disable |
| hsr-internal-vlan <2-4094> | Assign all MAC addresses of this HSR ring to this internal VLAN ID. NOTE: If you are using an HSR ring and a PRP channel in your network, you need to change the default value so that each HSR ring and PRP channel is in a different internal VLAN. | No default |

<!-- page 438 -->

## Clearing the HSR statistics

To delete the HSR statistics from the FortiSwitch unit:

```
diagnose switch hsr clear
```

## Troubleshooting HSR

Use the following commands to troubleshoot your HSR configuration:

```
diagnose switch hsr {config | node-table | settings | stats | status | vdan-table}
```

| Variable | Description |
|---|---|
| config | Display the current HSR configuration. |
| node-table | Display the HSR node table. |
| settings | Display the current HSR settings. |
| stats | Display the HSR statistics. |
| status | Display the current HSR status. |
| vdan-table | Display the HSR virtual doubly attached node (VDAN) table. |

<!-- page 439 -->

## Configuration examples

### Example 1: Simple HSR topology with three switches

The following figure shows a simple HSR topology that contains three switches:

To configure SR24FPTF21000007:

```
config switch hsr ring
   edit 1
      set status enable
      set ring-port-pair port5-port6
      set hsr-internal-vlan 4093
   next
end
```

To configure SR24FPTF22000012:

```
config switch hsr ring
   edit 1
      set status enable
      set ring-port-pair port5-port6
      set hsr-internal-vlan 4093
   next
end
config switch interface
   edit "port9"
      set description "Interlink port"
      set native-vlan 4093
   next
end
```

To configure SR24FPTF22000018:

```
config switch hsr ring
   edit 1
      set status enable
      set ring-port-pair port5-port6
      set hsr-internal-vlan 4093
   next
end
config switch interface
   edit "port10"
      set description "Interlink port"
      set native-vlan 4093
   next
end
```

<!-- page 440 -->
### Example 2: Two HSR rings

The following topology contains two HSR rings. The QuadBox is a RedBox that interconnects two HSR rings. H1, H2, H3, H4, and H5 are intelligent electronic devices (IEDs).

This topology has the following connections:

- For FSW1:

- Interlink port (port1 connects to H1)

- Ring ports (Ring1 uses port7 and port8)

- For FSW2:

- Interlink port (port3 connects to H2; port4 connects to H4)

- Ring ports (Ring1 uses port7 and port8; Ring2 uses port9 and port10)

- For FSW3:

- Interlink port (port2 connects to H3)

- Ring ports (Ring1 uses port7 and port8)

- For FSW4:

- Interlink port (port5 connects to H5)

- Ring ports (Ring2 uses port9 and port10)

<!-- page 441 -->

- For FSW5:

- Interlink port (port6 connects to H6)

- Ring ports (Ring2 uses port9 and port10)

To configure FSW1:

```
config switch hsr ring
   edit 1
      set status enable
      set ring-port-pair port7-port8
      set hsr-internal-vlan 4093
   next
end
config switch interface
   edit "port1"
      set description "Interlink port FSW1 Ring1"
      set native-vlan 4093
   next
end
```

To configure FSW2:

```
config switch hsr ring
   edit 2
      set status enable
      set ring-port-pair port9-port10
      set hsr-internal-vlan 4093
   next
   edit 1
      set status enable
      set ring-port-pair port7-port8
      set hsr-internal-vlan 4092
   next
   end
config switch interface
   edit "port3"
      set description "Interlink port FSW2 Ring1"
      set native-vlan 4093
   next
   edit "port4"
      set description "Interlink port FSW2 Ring2"
      set native-vlan 4092
   next
end
```

To configure FSW3:

```
config switch hsr ring
   edit 1
      set status enable
      set ring-port-pair port7-port8
      set hsr-internal-vlan 4093
   next
end
config switch interface
   edit "port2"
      set description "Interlink port FSW3 Ring1"
      set native-vlan 4093
   next
end
```

<!-- page 442 -->
To configure FSW4:

```
config switch hsr ring
   edit 2
      set status enable
      set ring-port-pair port7-port8
      set hsr-internal-vlan 4092
   next
end
config switch interface
   edit "port5"
      set description "Interlink port FSW4 Ring2"
      set native-vlan 4092
   next
end
```

To configure FSW5:

```
config switch hsr ring
   edit 2
      set status enable
      set ring-port-pair port7-port8
      set hsr-internal-vlan 4092
   next
end
config switch interface
   edit "port6"
      set description "Interlink port FSW5 Ring2"
      set native-vlan 4092
   next
end
```

## HSR operation details and limitations

Review the following limitations before configuring HSR:

- Any physical port that is configured with the `hsr-internal-vlan` as the native VLAN becomes the interlink port; any nodes or hosts connected to this interlink port becomes VDANs.

- Interlink ports cannot be configured with allowed VLANs other than the `hsr-internal-vlan`.

- When the `hsr-internal-vlan` configuration is removed from the interlink port, the interlink port becomes a normal switch port.

- HSR supervision and data packets can be captured at ring ports with the help of a mirror and viewed for debugging purpose.

<!-- page 443 -->

- When an HSR ring is enabled, a static trunk is created with the ring ports as members.

- The recommended maximum number of nodes in one HSR ring is 512. Nodes are all the DANH and VDAN devices that can be connected to the ring at the same time. When a table is full, no new MAC address is learned in the HSR node table or VDAN table until there is a free entry in the table.

- HSR ring ports can only be configured in layer-2 mode. LACP and STP are disabled.

- When HSR is enabled, the `mac-aging-interval` (under `config switch global`) is changed to 60 seconds. When HSR is disabled, the `mac-aging-interval` is changed to the default value, 300.

- Layer-3 routing is not supported in HSR.

- Interlinks ports cannot be multiple members of a LAG.

- RSTP+ is not supported in HSR.

- HSR only allows static-isl and no auto-vlan to the FortiGate device.

- You cannot share interlink ports between RedBoxes.

- The HSR traffic load cannot exceed 90% of the bandwidth of the gigabit Ethernet interface channels.
