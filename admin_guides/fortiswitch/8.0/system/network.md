---
product: "FortiSwitchOS"
version: "8.0.2"
guide: "FortiSwitchOS Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8593316c-d48a-11f1-8c5a-8e4c95ff11ac/FortiSwitchOS-8.0.2-Administration_Guide%E2%80%94Standalone_Mode.pdf"
source_page: "https://docs.fortinet.com/document/fortiswitch/8.0.2/fortiswitchos-administration-guide"
chapter: "System"
title: "Network"
pages: [17, 57]
---

# Network

<!-- page 17 -->

The following topics provide information about network settings:

- Management ports on page 18

- Overlapping subnets on page 25

- Switch virtual interfaces on page 25

- VXLAN interfaces on page 27

- Routed VLAN interfaces on page 48

- VRRP on page 51

<!-- page 18 -->

- Loopback on page 54

- IP conflict detection on page 56

- ARP timeout value on page 57

- Using SSH and the Telnet client on page 57

## Management ports

This section describes how to configure management ports on the FortiSwitch unit:

- Models without a dedicated management port on page 18

- Models with a dedicated management port on page 21

- Example configurations on page 23

You can use HTTP, HTTPS, Telnet, and SSH to manage FortiSwitch units.

SSHv2 is supported.

### Models without a dedicated management port

For FortiSwitch models without a dedicated management port, configure the internal interface as the management port.

For FortiSwitch models without a dedicated management port, the internal interface has a default VLAN ID of 1.

Using the GUI:

First start by editing the default internal interface’s configuration.

1. Go to System > Network > Interface > Physical, select Edit for the internal interface.

<!-- page 19 -->

2. In the IP/Netmask field, enter the IP address and netmask. 3. Select the appropriate protocols to connect to the interface for administrative access. 4. Optional. Select Add IP to add a secondary IP address for the internal interface. 5. Select Update to save your changes.

Next, create a new interface to be used for management.

1. Go to System > Network > Interface > VLAN and select Add VLAN to create a management VLAN.

<!-- page 20 -->

2. Give the interface an appropriate name. 3. Confirm that Interface is set to internal. 4. Set a VLAN ID. 5. In the IP/Netmask field, enter the IP address and netmask. 6. Select the appropriate protocols to connect to the interface for administrative access. 7. Optional. Select Add IP to add a secondary IP address for this VLAN. 8. Select Add.

Using the CLI:

```
config system interface
   edit internal
      set ip <IP_address_and_netmask>
      set allowaccess <access_types>
      set type physical
      set secondary-IP enable
         config secondaryip
            edit <id>
              set ip <IP_address_and_netmask>
              set allowaccess <access_types>
            next
         end
      next
   edit <vlan name>
      set ip <IP_address_and_netmask>
      set allowaccess <access_types>
      set interface internal
      set vlanid <VLAN id>
      set secondary-IP enable
         config secondaryip
            edit <id>
              set ip <IP_address_and_netmask>
              set allowaccess <access_types>
         end
      end
```

<!-- page 21 -->
### Models with a dedicated management port

For FortiSwitch models with a dedicated management port, configure the IP address and allowed access types for the management port.

For FortiSwitch models with a dedicated management port, the internal interface has a default VLAN identifier of 4094.

Using the GUI:

1. Go to System > Network > Interface > Physical, select Edit for the mgmt interface.

<!-- page 22 -->

2. In the ID field, enter a unique identifier from 1 to 65525. 3. In the IP/Netmask field, enter the IP address and netmask. 4. Select the appropriate protocols to connect to the interface for administrative access. 5. Optional. You can select Remove if you want to delete the default secondary IP address or select Add IP to add a secondary IP address for the management interface. 6. Select Update to save your changes.

Using the CLI:

```
config system interface
   edit mgmt
      set ip <IP_address_and_netmask>
      set allowaccess <access_types>
      set type physical
      set secondary-IP enable
         config secondaryip
            edit <id>
              set ip <IP_address_and_netmask>
              set allowaccess <access_types>
            next
         end
      next
   edit internal
      set type physical
   end
end
```

<!-- page 23 -->
### Example configurations

In this example, the internal interface is used as an inbound management interface. Also, the FortiSwitch unit has a default VLAN across all physical ports and its internal port.

Using the internal interface

Syntax

```
config system interface
   edit internal
      set ip 192.168.1.99 255.255.255.0
      set allowaccess ping https http ssh
      set type physical
   end
end
```

<!-- page 24 -->
In this example, an out-of-band management interface is used as the dedicated management port. You can configure the management port for local or remote access.

Out-of-band management

Port 1 used as an Dedicated Ethernet data port MGMT port Local Access

Router (192.168.0.10)

Remote Access

Option 1: management port with static IP

```
config system interface
   edit mgmt
      set mode static
      set ip 10.105.142.19 255.255.255.0
      set allowaccess ping https http ssh snmp telnet
      set type physical
   next
   edit internal
      set type physical
   end
end
// optional configuration to allow remote access to the management port
config router static
   edit 1
      set device mgmt
      set gateway 192.168.0.10
      set status enable
   end
```

Option 2: management port with IP assigned by DHCP

```
config system interface
   edit mgmt
      set mode dhcp
      set defaultgw enable // allows remote access
      set allowaccess ping https http ssh snmp telnet
      set type physical
   next
   edit internal
      set type physical
   end
```

<!-- page 25 -->
## Overlapping subnets

You can use the `set allow-subnet-inteface` command to allow two interfaces to include the same IP address in the same subnet. The command applies only between the mgmt interface and an internal interface.

Different interfaces cannot have overlapping IP addresses or subnets. The same IP address can be used on different switches.

For example:

```
config system global
   set admintimeout 480
   set allow-subnet-overlap enable
end
config system interface
   edit "mgmt"
      set ip 172.16.86.112 255.255.255.0
      set allowaccess ping https http ssh snmp telnet
      set type physical
      set alias "test"
      set snmp-index 27
   next
   edit "internal"
      set ip 10.0.1.112 255.255.255.0
      set allowaccess ping
      set type physical
      set alias "testing-2"
      set snmp-index 26
   next
end
```

## Switch virtual interfaces

A switch virtual interface (SVI) is a logical interface that is associated with a VLAN and supports routing and switching protocols.

You can assign an IP address to the SVI to enable routing between VLANs. For example, SVIs can route between two different VLANs connected to a switch (no need to connect through a layer-3 router).

<!-- page 26 -->

### Configuring a switch virtual interface

Using the GUI:

1. Go to System > Network > Interface > VLAN. 2. Select Add VLAN. 3. Enter a name for the interface. 4. Select internal from the Interface drop-down list. 5. Enter a VLAN identifier in the VLAN ID field. 6. Select Static for the mode and enter an IP address and netmask in the IP/Netmask field. 7. Select the administration status. 8. Select PING, SSH, and TELNET for the Access options. 9. Select Add.

Using the CLI:

Create a system interface. Give it an IP subnet and an associated VLAN:

```
config system interface
   edit <system interface name>
      set ip <IP address and mask>
      set vlanid <vlan>
      set allowaccess ping ssh telnet
```

### Example SVI configuration

The following is an example CLI configuration for SVI static routing.

In this configuration, Server-1 is connected to switch Port1, and Server-2 is connected to switch Port2. Port1 is a member of VLAN 4000, and Port2 is a member of VLAN 2. Port1 is the gateway for Server-1, and port2 is the gateway for Server-2.

For simplicity, assume that both port1 and port are on same switch.

1. Configure the native VLANs for Port 1 and Port 2:

```
config switch interface
   edit port1
      set native-vlan 4000
   edit port2
      set native-vlan 2
   end
```

2. Create L3 system interfaces that correspond to Port 1 (VLAN 4000) and Port 2 (VLAN 2):

```
config system interface
   edit vlan4000
      set ip 192.168.11.1/24
      set vlanid 4000
      set allowaccess ping ssh telnet
   next
      edit vlan2
         set ip 192.168.10.1/24
         set vlanid 2
         set allowaccess ping ssh telnet
   end
```

<!-- page 27 -->
### Viewing the SVI configuration

To display the status of the SVI configuration:

```
show system interface [ <system interface name> ]
```

## VXLAN interfaces

This section covers the following topics:

- Configuring VXLAN interfaces on page 28

- Creating an STP virtual root on page 30

- Using BGP EVPN with VXLAN on page 33

- Using ECMP routing with VXLAN interfaces on page 39

- Using DHCP snooping with VXLAN on page 40

- Using IGMP snooping with VXLAN on page 46

- Using QoS with VXLAN tunnels on page 47

You can use Virtual Extensible LAN (VXLAN) interfaces to send layer-2 traffic between FortiSwitch units over a layer-3 tunnel. VXLAN tunnels connect virtual tunnel endpoints (VTEPs) using VXLAN network identifiers (VNIs).

A FortiSwitch unit (VTEP) encapsulates traffic from a VNI and then sends it across the physical IP network using the VXLAN tunnel to another FortiSwitch unit (VTEP)

In the following configuration example, three VNIs connect four FortiSwitch units (VTEPs).

<!-- page 28 -->

The FortiSwitch units learn remote MAC addresses by flooding broadcast, unicast, and multicast packets to each `remote-ip` address to find out the MAC address associated with the tunnel source.

The following requirements apply to VXLAN tunnels:

- When you configure the VXLAN interface, the system interface defines the VXLAN tunnel destination, and the VXLAN tunnel destination must match the `remote-ip` setting of the VXLAN tunnel initiator.

- The IP address used for the VXLAN tunnel must be a static IP address and must be the primary IP address on the interface. If the primary IP address is static but the IP address has not been configured, no VXLAN tunnel is created.

- The `mode` for `config system interface` cannot be set to `dhcp`; otherwise, the results are unreliable.

- If you are using VXLAN with FortiLink, refer to Managing FortiSwitch units on VXLAN interfaces.

- The routing functionalities of the SVI created for the VXLANʼs access VLANs are not supported.

- IGMP snooping is not supported in VXLAN underlay networks.

- PIM is not supported in VXLAN underlay networks.

- For VXLAN access VLANs, IGMP snooping is supported by the 200 Series, FS-4xxE, FS-1xxx, FS-T1024E, FS-T1024F-FPOE, FS-2048F, FS-3xxx, and FSR-424F-POE models.

### Configuring VXLAN interfaces

To create a VXLAN tunnel:

1. Set the UDP port for the VXLAN tunnel destination.

The range of values is 1-65535. The default port is 4789.

2. Configure the VXLAN interface.

3. Check the VXLAN configuration.

<!-- page 29 -->

To set the VXLAN tunnel destination:

```
config switch global
   set vxlan-dport <1-65535>
end
```

For example:

```
config switch global
   set vxlan-dport 100
end
```

To configure the VXLAN interface:

```
config system vxlan
   edit <VXLAN_interface_name>
      set vni <1-16777215>
      set vlanid <1-4094>
      set interface <interface_name>
      set ip-version {ipv4-multicast | ipv4-unicast}
      set remote-ip <IPv4_address>
   next
end
```

| Variable | Description | Default |
|---|---|---|
| <VXLAN_interface_name> | Enter a name for the VXLAN interface | No default |
| vni <integer> | Required. Set the VXLAN network identifier (VNI). The range of values is 1-16777215. | 0 |
| vlanid <integer> | Required. Set the VLAN identifier that is mapped to the VNI. When `tunnel-loopback` is set, VLAN 4087 is reserved. | 0 |
| interface <interface_name> | Required. Enter the name of the outgoing interface for the VXLAN tunnel. Starting in FortiSwitchOS 7.2.1, you can specify a routed VLAN interface (RVI). | No default |
| ip-version {ipv4-multicast \| ipv4- unicast} | Required. Select the type of IPv4 address to use to communicate over the VXLAN tunnel. • `ipv4-multicast`—Use IPv4 multicast addressing over the VXLAN tunnel. • `ipv4-unicast`—Use IPv4 unicast addressing over the VXLAN tunnel. | ipv4-unicast |
| remote-ip <IPv4_address> | Required. Enter the source and destination IPv4 addresses of the VXLAN interface. The VXLAN tunnel destination must match the `remote-ip` setting of the VXLAN tunnel initiator. Starting in FortiSwitchOS 7.2.1, you can specify an RVI as the source or destination IPv4 address. | No default |

<!-- page 30 -->

For example, if you want to create the following two VXLAN tunnels:

To configure loopback 1.1.1.1: To configure loopback 2.2.2.2:

```
config system vxlan
                                                config system vxlan
   edit "vni.4094"
                                                   edit "vni.4094"
      set vni 4094
                                                      set vni 4094
      set vlanid 4094
                                                      set vlanid 4094
      set ip-version ipv4-unicast
                                                      set ip-version ipv4-unicast
      set remote-ip "2.2.2.2"
                                                      set remote-ip "1.1.1.1"
      set interface "loopback"
                                                      set interface "loopback"
   next
                                                   next
end
                                                end
config system interface
                                                config system interface
   edit "svi.10"
                                                   edit "svi.10"
      set ip 192.168.0.1
                                                      set ip 192.168.0.2
   next
                                                   next
   edit "loopback"
                                                   edit "loopback"
      set ip 1.1.1.1/32
                                                      set ip 2.2.2.2/32
   next
                                                   next
end
                                                end
```

To check the VXLAN configuration:

- `diagnose switch vxlan mac-address list <VXLAN_interface_name>`

- `get system interface vxlan`

### Creating an STP virtual root

Starting in FortiSwitchOS 7.2.1, you can prevent layer-2 loops between VTEPs. When the STP virtual root feature is enabled on all VTEPs in a VXLAN tunnel, the FortiSwitch units act as a single STP root so that no loops can form between any of the switches.

<!-- page 31 -->

For example, in the following topology, the user has accidentally configured a loop between switch E1 and switch E3:

<!-- page 32 -->

Using the STP virtual root feature, the loop between switch E1 and switch E3 is prevented:

For the STP virtual root feature to work correctly, the core of the network must be a routed layer-3 network that is not participating in the Spanning Tree Protocol. Commonly, the network is using routed interfaces instead that terminate the layer-2 network.

By default, the STP virtual root feature is disabled. After you enable this feature, the MAC address for the virtual STP root is set to 08:5B:0E:00:00:00 by default, and the STP instance priority is set to 0. If you want to use a different MAC address for the virtual STP root, you can configure any unicast MAC address, but the same MAC address must be configured on all VTEPs in the VXLAN tunnel. If there are different MAC addresses configured on the VTEPs, there will be an “ERROR: virtual-root enable, not root!” listed on the Switch > STP > Instances page.

The VTEPs must meet one of the following requirements to become an STP virtual root:

- Run IEEE 802.1s multiple Spanning Tree Protocol (MSTP) and belong to a Common and Internal Spanning Tree (CIST).

- Run IEEE 802.1s MSTP and are in the same MSTP region.

- Run IEEE 802.1D Spanning Tree Protocol (STP).

- Run IEEE 802.1w Rapid Spanning Tree Protocol (RSTP).

- Support interoperation with per-VLAN Rapid Spanning Tree (RPVST) with their roots within FortiSwitch units.

<!-- page 33 -->

If you are using an SVI that is associated with one or more VLANs on the network side, Fortinet recommends locating the network-side VLAN and the access-side VLAN on different STP instances.

To create the STP virtual root, configure the following commands on all VTEPs in a VXLAN tunnel:

```
config switch global
   set vxlan-stp-virtual-root enable
   set vxlan-stp-virtual-mac <MAC_address>
end
```

### Using BGP EVPN with VXLAN

You must have an advanced features license to use BGP routing.

Starting with FortiSwitchOS 7.4.0, you can use the Border Gateway Protocol (BGP) Ethernet Virtual Private Network (EVPN) with VXLAN.

BGP is a gateway protocol that enables the Internet to exchange routing information between autonomous systems. An EVPN extends BGP to advertise layer-2 MAC addresses and layer-3 IP addresses. EVPN uses overlay networks to add scalability and performance in the data center. This ensures workloads can be dynamically placed anywhere, removing traditional layer-3 boundaries of the physical infrastructure.

RFC 7432 describes BGP EVPN. For more information about BGP routing, see BGP routing on page 468.

BGP EVPN supports the following:

- ARP and ND suppression on page 35

- Duplicate address detection on page 36

- BGP EVPN multihoming on page 37

To use a BGP EVPN with VXLAN:

1. Enable the `set activate-evpn` command (under `config neighbor`, which is under `config router bgp`) to allow FortiSwitchOS to exchange layer-2 VNI information with its neighbor.

2. Configure EVPN. There are two mandatory settings for EVPN; all other settings are optional.

- Enable the `set activate-evpn` command (under `config neighbor`, which is under `config router bgp`).

- Enable the `set advertise-vni` command (under `config evpn`, which is under `config router bgp`). 3. Enable EVPN for the VXLAN using the `set evpn` command (under `config system vxlan`).

To enable the exchange of layer-2 VNI information and to configure EVPN:

```
config router bgp
   set as <MANDATORY_router_AS_number>
   set router-id <MANDATORY_IP_address>
   config neighbor
      edit "<IPv4_address>"
         set activate-evpn enable
          set attribute-unchanged-evpn as-path
         set remote-as <MANDATORY_1-4294967295>
         set route-reflector-client-evpn {disable | enable}
         set route-map-in-evpn <string>
         set route-map-out-evpn <string>
         set soft-reconfiguration-evpn {disable | enable}
         set update-source <interface_name>
      next
   end
   config evpn
      set advertise-vni enable
      config vni
         edit <VNI_ID>
            set export-rt <ASN:VNI_number or A.B.C.D.VNI_number>
            set import-rt <ASN:VNI_number or A.B.C.D.VNI_number>
            set rd <ASN:VNI_number or A.B.C.D.VNI_number>
         next
      end
   end
end
```

<!-- page 34 -->
For example:

```
config router bgp
   set as 60000
   set router-id 1.1.1.1
   config neighbor
      edit "2.2.2.2"
         set activate-evpn enable
         set remote-as 60000
         set update-source "loop1"
      next
   end
   config evpn
      set advertise-vni enable
   end
```

To enable EVPN for the VXLAN:

```
config system vxlan
   edit <VXLAN_interface_name>
      set vni <integer>
      set vlanid <integer>
      set interface <interface_name>
      set evpn enable
   next
end
```

For example:

```
config system vxlan
   edit "vx1"
      set vni 500
      set vlanid 50
      set interface "vlan12"
      set evpn enable
   next
end
```

<!-- page 35 -->
To check the BGP EVPN configuration:

- `get router info evpn vni detail`

- `get router info evpn vni <VNI_number>`

- `get router info bgp evpn statistics`

- `get router info bgp evpn summary`

- `get router info bgp evpn route {detail | type | vni}`

- `get router info bgp evpn vni <VNI_number>`

### ARP and ND suppression

Address Resolution Protocol (ARP) suppression works with BGP EVPN to allow a VTEP to reduce the flooding of ARP messages over a VXLAN tunnel with IPv4 addresses.

Neighbor Discovery (ND) suppression works with BGP EVPN to allow a VTEP to reduce the flooding of ND messages over a VXLAN tunnel with IPv6 addresses.

When ARP/ND suppression is enabled, the ARP or ND messages are filtered. The BGP EVPN sends this information to peers. When an ARP/ND request is received and a MAC-IP binding is available for the remote host, an ARP/ND reply is sent to the host. If no ARP/ND reply is sent, the ARP/ND traffic continues to its destination.

ARP/ND suppression only reduces the flooding of messages to known remote hosts. Unknown hosts are still flooded.

You need to configure an SVI for the VXLAN access VLAN before ARP/ND suppression can be enabled. This SVI does not support routing functionalities. Fortinet does not recommend changing this SVI's property.

To enable ARP/ND suppression:

```
config system vxlan
   edit <VXLAN_interface_name>
      set vni <integer>
      set vlanid <integer>
      set interface <interface_name>
      set evpn enable
      set arp-nd-supression enable
   next
end
```

For example:

```
config system vxlan
   edit "vx1"
      set vni 500
      set vlanid 50
      set interface "vlan12"
      set evpn enable
      set arp-nd-supression enable
   next
end
```

<!-- page 36 -->
To debug ARP/ND suppression:

- `diagnose switch vxlan arp-nd-cache show [<VLAN_ID>]`

- `diagnose switch vxlan arp-nd-cache clear-stats <VLAN_ID>`

- `get router info evpn arp-nd-cache vni [<VNI_number>]`

- `get router info evpn arp-nd-proxy-stats vni <VNI_number>`

### Duplicate address detection

Starting in FortiSwitchOS 7.4.1, FortiSwitchOS can detect duplicate MAC addresses in a BGP EVPN with VXLAN interfaces. Duplicate address detection is enabled by default for EVPN configurations.

You can use CLI commands to define how many times the same MAC address is detected moving in the network within a specified time period before it is identified as a duplicate MAC address. By default, MAC addresses that are detected moving five times within 300 seconds are identified as duplicate MAC addresses.

You can specify whether duplicate MAC addresses are locked (frozen) permanently or for a specific number of seconds. By default, duplicate MAC addresses are not locked (frozen).

FortiSwitchOS logs duplicate MAC addresses as errors, making it quicker to find and resolve problems in the network configuration.

To configure BGP EVPN with VXLAN interfaces, see Using BGP EVPN with VXLAN on page 33.

To configure duplicate address detection:

```
config router bgp
   set as <MANDATORY_router_AS_number>
   set router-id <MANDATORY_IP_address>
   config evpn
      set advertise-vni enable
      set dup-addr-detection {enable | disable}
      set dup-addr-freeze {disable | permanent | time}
      set dup-addr-freeze-time <30-3600 seconds>
      set dup-addr-max-moves <1-1000>
      set dup-addr-window-time <2-1800 seconds>
   end
end
```

For example:

```
config router bgp
   set as 100
   set router-id 1.0.48.2
   config neighbor
      edit "1.0.24.1"
         set activate-evpn enable
         set remote-as 100
         set update-source "loopback"
         set route-reflector-client-evpn enable
      next
      edit "1.0.48.1"
         set activate-evpn enable
         set remote-as 100
         set update-source "loopback"
         set route-reflector-client-evpn enable
      next
   end
   .
   .
   .
   config evpn
      set advertise-vni enable
      set dup-addr-freeze time
      set dup-addr-freeze-time 120
      set dup-addr-max-moves 3
      set dup-addr-window-time 120
   end
end
config system vxlan
   edit "vni1000"
      set vni 1000
      set vlanid 3
      set interface "loopback"
      set evpn enable
   next
end
```

<!-- page 37 -->
To view all duplicate MAC addresses:

```
get router info evpn mac vni dup-addr
```

To clear all duplicate MAC addresses:

```
execute router clear evpn dup-addr vni all
```

To clear duplicate MAC addresses in a specific VNI:

```
execute router clear evpn dup-addr vni <VNI_number>
```

To clear a specified MAC addresses in a specific VNI:

```
execute router clear evpn dup-addr vni <VNI_number> mac <MAC_address>
```

### BGP EVPN multihoming

Starting in FortiSwitchOS 7.6.2, BGP EVPN multihoming is supported. Multihoming allows a user device to be connected to multiple FortiSwitch units for redundancy. A customer-edge (CE) device can be connected to different provider-edge (PE) or leaf devices. If the PE device fails or the link between a PE device and a CE device fails, the EVPN service continues, and traffic is still forwarded to and from the multihomed device. BGP EVPN multihoming supports active-active redundancy only.

Multihoming uses BGP EVPN routes to discover Ethernet segments (ESs) and to forward traffic to those ESs. An ES is a group of switch links attached to the same server. A unique Ethernet segment ID (ESI) identifies each ES across the entire network.

<!-- page 38 -->

Multihoming requires the following:

- Specify the MAC address for the ES.

- Specify the ESI for a static or LACP link.

These two values are combined into a 10-byte ESI value.

You can also select a designated forwarder (DF) preference for each Ethernet segment. The EVPN VTEP with the highest DF preference number will forward flooded traffic from the VXLAN overlay to the local Ethernet segment. The range of values for the DF preference is 1-65,535 with a default value of 1.

You can also specify the number of seconds that a switch keeps synchronization MAC entries after the corresponding EVPN type-2 route has been deleted. By default, `evpn-mh-mac-holdtime` is 360 seconds, but you can select from 0 to 86,400 seconds.

To configure multihoming:

```
config switch trunk
   edit <trunk_name>
      set evpn-mh-es-sys-mac <MAC_addres>
      set evpn-mh-es-id <integer)
      set evpn-mh-es-df-pref <1-65535>
      set members <interface1 ... interfacen>
   next
end
config switch global
   set evpn-mh-mac-holdtime <0-86400>
end
```

<!-- page 39 -->
For example:

```
config switch trunk
   edit "trunk1"
      set evpn-mh-es-sys-mac 00:00:22:00:00:01
      set evpn-mh-es-id 2
      set members "port7"
   next
end
config switch global
   set evpn-mh-mac-holdtime 60
end
```

To view the MAC addresses for a specific VXLAN network identifier:

```
get router info evpn mac vni <VNI_number>
```

To get detailed information about Ethernet segments:

```
get router info evpn es detail
```

To display the EVPN route information for type-1 (Ethernet auto-discovery) routes:

```
get router info bgp evpn route type 1
```

To display the EVPN route information for type-4 (Ethernet segment) routes:

```
get router info bgp evpn route type 4
```

Notes:

- FS-1048E and FS-3032E do not support network-side Equal Cost Multi-Path (ECMP) with BGP EVPN multihoming.

- Only one multihoming trunk is supported per end host. Each multihoming trunk must terminate on a separate host switch.

- Spine-facing (uplink) interfaces must be configured as routed VLAN interfaces (RVIs) to avoid STP blocking.

### Using ECMP routing with VXLAN interfaces

Starting in FortiSwitchOS 7.41, you can use flow-based Equal Cost Multi-Path (ECMP) routing with VXLAN interfaces for load balancing. By using multiple routing paths at the same time, ECMP provides redundancy in case of network congestion or failures.

At the ingress VTEP, ECMP is always enabled by default and is not dependent on the VXLAN UDP source port.

For transit routers, you must specify a nonzero source UDP port. The default source UDP port is 0; the range of values is 1-65535. This setting is applied only when the VXLAN interface is created.

ECMP routing with VXLAN interfaces is supported only on known unicast traffic. Broadcast, unknown-unicast (BUM) traffic is not supported.

<!-- page 40 -->

To use ECMP routing:

```
config switch global
   set vxlan-sport <integer>
end
```

### Using DHCP snooping with VXLAN

VXLAN primarily extends layer-2 networks over the layer-3 infrastructure to overcome the limitations of traditional VLANs. The layer-3 network is responsible for delivering the virtualized layer-2 packets encapsulated in the VXLAN header through a layer-3 tunnel. From a layer-2 bridge point of view, it connects with the remote layer-2 bridge using a virtual wire going over the layer-3 tunnel. The layer-2 bridge views the connecting point as a switch virtual port.

Starting in FortiSwitchOS 7.4.3, a virtual switch port is created automatically when there is a VXLAN (VNI) associated with a VXLAN tunnel. This virtual switch port is per VXLAN (VNI) per tunnel. Like DHCP-snooping properties on a normal switch interface, you can configure DHCP-snooping properties on a virtual switch port. Currently, the parameters described in this section can be configured on a virtual switch port. The automatically created name of the virtual switch port is in the following format:

```
vni.<VNI_number>:<remote_end_VTEP_IP_address>
```

For example, if the VNI is 100 and the remote end of the VXLAN tunnel is at 1.1.1.1, the virtual port name is `vni.100:1.1.1.1`.

Starting in FortiSwitchOS 7.6.0, use the following format to configure a nondefault value for a virtual port:

```
vni.<VNI_number>:<IP_address>
```

A virtual port is deleted when the corresponding VXLAN configuration is deleted or when the corresponding VXLAN tunnel is down and the VXLAN configuration uses the default settings.

To configure DHCP snooping:

```
config switch virtual-port
   edit <virtual_port_name>
      set description <string>
      set dhcp-snooping {trusted | untrusted}
      set dhcp-snoop-learning-limit-check {enable | disable}
      set dhcp-snoop-learning-limit <1-16000>
   next
end
```

| Variable | Description | Default |
|---|---|---|
| <virtual_port_name> | Enter a name for the virtual port. | No default |
| description <string> | Enter a description for the virtual port. | No default |
| dhcp-snooping {trusted \| untrusted} | Set the virtual port to trusted or untrusted. | trusted |
| Variable | Description | Default |
| dhcp-snoop-learning-limit-check {enable \| disable} | Enable or disable whether there is a limit for how many IP addresses are in the DHCP-snooping binding database for this virtual port. The `set dhcp-snoop-learning-limit-check` command is available only when `dhcp-snooping` has been set to `untrusted`. | disable |
| dhcp-snoop-learning-limit <1- 16000> | Set the maximum number of IP addresses learned on this virtual port for the DHCP-snooping binding database. The `set dhcp-snoop-learning-limit` command is available only when `dhcp-snoop-learning-limit-check` is enabled. | 5 |

<!-- page 41 -->

For example:

```
config switch virtual-port
   edit vni.100:1.1.1.1
      set description "virtual port for VNI 100"
      set dhcp-snooping untrusted
      set dhcp-snoop-learning-limit-check enable
      set dhcp-snoop-learning-limit 100
   next
end
```

To display details about the DHCP-snooping client and server database:

```
get switch dhcp-snooping status
```

To display the details about the IPv6 DHCP-snooping server database:

```
get switch dhcp-snooping server6-db-details
```

To display the details about the IPv6 DHCP-snooping client database:

```
get switch dhcp-snooping client6-db-details
```

To list the available VXLAN virtual ports:

```
show switch virtual-port
```

<!-- page 42 -->
### Configuration example

In this example:

Switch1 has VNI 100 and VNI 200 with EVPN enabled.

- 

- Switch2 has VNI 100 and VNI 200 with EVPN enabled.

- Switch3 has VNI 100 with EVPN enabled.

There are two VXLAN tunnels:

- One between Switch1 and Switch2

- One between Switch2 and Switch3

There are two virtual ports on Switch1:

- vni.100:2.2.2.2

- vni.200:2.2.2.2

There are three virtual ports on Switch2:

- vni.100:1.1.1.1

- vni.100:3.3.3.3

- vni.200:1.1.1.1

There is one virtual port on Switch3:

- vni.100:2.2.2.2

<!-- page 43 -->

To configure the example topology:

1. Configure the loopbacks.

To configure Switch1:

```
config system interface
...
       edit "loopback1"
               set ip 1.1.1.1 255.255.255.255
               set allowaccess ping
               set type loopback
               set snmp-index 38
       next
...
```

To configure Switch2:

```
config system interface
...
       edit "loopback1"
               set ip 2.2.2.2 255.255.255.255
               set allowaccess ping
               set type loopback
               set snmp-index 38
       next
...
```

To configure Switch3:

```
config system interface
...
       edit "loopback1"
               set ip 3.3.3.3 255.255.255.255
               set allowaccess ping
               set type loopback
               set snmp-index 38
       next
...
```

2. Configure the VXLAN.

To configure Switch1:

```
config system vxlan
   edit "vx100"
      set vni 100
      set vlanid 100
      set interface "loopback1"
      set evpn enable
   next
   edit "vx200"
      set vni 200
      set vlanid 200
      set interface "loopback1"
      set evpn enable
   next
end
```

<!-- page 44 -->
To configure Switch2:

```
config system vxlan
   edit "vx100"
      set vni 100
      set vlanid 100
      set interface "loopback1"
      set evpn enable
   next
   edit "vx200"
      set vni 200
      set vlanid 200
      set interface "loopback1"
      set evpn enable
   next
end
```

To configure Switch3:

```
config system vxlan
   edit "vx100"
      set vni 100
      set vlanid 100
      set interface "loopback1"
      set evpn enable
   next
end
```

3. Configure DHCP snooping.

To configure Switch1:

```
config switch virtual-port
   edit "vni.100:2.2.2.2"
      set dhcp-snooping untrusted
   next
   edit "vni.200:2.2.2.2"
   next
end
```

To configure Switch2:

```
config switch virtual-port
   edit "vni.100:3.3.3.3"
   next
   edit "vni.100:1.1.1.1"
      set dhcp-snooping untrusted
      set dhcp-snoop-learning-limit-check enable
   next
   edit "vni.200:1.1.1.1"
      set dhcp-snooping untrusted
   next
end
```

<!-- page 45 -->
To configure Switch3:

```
config switch virtual-port
   edit "vni.100:2.2.2.2"
   next
end
```

4. Enable DHCP snooping for the VLANs used by the VXLAN.

To configure Switch1:

```
config switch vlan
   edit vlan100
      set dhcp-snooping enable
   next
   edit vlan200
      set dhcp-snooping enable
   next
end
```

To configure Switch2:

```
config switch vlan
   edit vlan100
      set dhcp-snooping enable
   next
   edit vlan200
      set dhcp-snooping enable
   next
end
```

To configure Switch3:

```
config switch vlan
   edit vlan100
      set dhcp-snooping enable
   next
end
```

5. Verify that your DHCP-snooping configuration is working correctly.

<!-- page 46 -->

### Using IGMP snooping with VXLAN

Refer to the FortiSwitch feature matrix to see which FortiSwitch models support this feature.

Starting in FortiSwitchOS 7.6.0, you can configure IGMP snooping on a VLAN that is connected by VXLAN tunnels.

When you are deploying the IGMP querier in the VXLAN fabric:

To ensure that multicast source traffic can reach all IGMP hosts in a VXLAN access VLAN on all remote VTEPs, you must place the multicast source and the IGMP querier on the same VTEP switch for the associated VXLAN access VLAN. Otherwise, only IGMP hosts located on the source VTEP and the IGMP querier VTEP can receive the multicast traffic.

To configure IGMP snooping on a VLAN that is connected by VXLAN tunnels:

```
config switch vlan
   edit <vlanid configured under "config system vxlan">
      set igmp-snooping {enable |disable}
      set igmp-snooping-proxy {enable | disable}
      set igmp-snooping-fast-leave {enable | disable}
   next
end
```

For example:

```
config switch vlan
   edit 200
      set igmp-snooping enable
      set igmp-snooping-proxy enable
      set igmp-snooping-fast-leave enable
   next
end
```

<!-- page 47 -->
### Limitations

- IPv6 addresses are not supported.

- The `config igmp-snooping-static-group` command (under `config switch vlan`) is not supported on virtual ports.

- The `set igmp-snooping-flood-reports` command (under `config switch interface`) is not supported on virtual ports. Instead, the command is applied to the corresponding access ports of the VXLAN.

- The `set mcast-snooping-flood-traffic` command (under `config switch interface`) is not supported on virtual ports or VXLAN access VLANs.

- The `set flood-unknown-multicast` command (under `config switch global`) is not supported on VXLAN access VLANs.

### Using QoS with VXLAN tunnels

Starting in FortiSwitchOS 7.4.3, you can add quality of service (QoS) capabilities to VXLAN traffic.

In a VXLAN tunnel, the DSCP values in the outer IP header of VXLAN-encapsulated packets determine the end-to-end QoS on a per-hop basis:

On the ingress VTEP, the DSCP value in the outer header can be copied from the original header or assigned a

- 

fixed value per configuration.

On the egress VTEP, the priority of decapsulated packets is determined by the DSCP value in the outer header.

- 

All VXLAN tunnels on a FortiSwitch unit must share the same QoS marking configuration for tunnel initiation.

On each FortiSwitch unit, you can configure the Dot1p map or DSCP map on the switch interfaces to determine the VXLAN trafficʼs queuing priorities. If both the Dot1p map and DSCP map are configured on the same switch interface, they apply to non-IP and IP traffic, respectively.

On the ingress VTEP, you can configure the mapping on the VXLAN access ports. You can configure different mappings on different access ports. Multiple VXLAN virtual ports under the same access port will inherit the same mapping.

On the transit node, VXLAN-encapsulated traffic is treated as regular IP packets for QoS.

On the egress VTEP, the Dot1p map or DSCP map, if configured, is enforced based on the outer header of VXLAN-encapsulated traffic.

To configure QoS for the VXLAN tunnel ingress:

```
config switch global
   set vxlan-qos-inner-to-outer {copy-to-outer | fixed}
   set vxlan-qos-dscp <0-63>
end
```

<!-- page 48 -->
| Variable | Description | Default |
|---|---|---|
| vxlan-qos-inner-to-outer {copy- to-outer \| fixed} | Select how the differential service code point (DSCP) is determined: • `copy-to-outer`—Copy the DSCP value from the inner header to the outer header. • `fixed`—Use a fixed DSCP value in the IP header of the outer encapsulation. Specify the fixed value with the `set` `vxlan-qos-dscp` command. | copy-to-outer |
| vxlan-qos-dscp <0-63> | Specify the fixed DSCP value in the IP header of the outer encapsulation. This command is available only when `vxlan-qos-inner-to-` `outer` is set to `fixed`. | 0 |

For example:

```
config switch global
   set vxlan-qos-inner-to-outer fixed
   set vxlan-qos-dscp 20
end
```

## Routed VLAN interfaces

A routed VLAN interface (RVI) is a physical port or trunk interface that supports layer-3 routing protocols. When the physical port or trunk is administratively down, the RVI for that physical port or trunk goes down as well. All RVIs use the same VLAN, 4095.

RVIs support ECMP, VRF, multiple IP addresses, IPv4 addresses, IPv6 addresses, BFD, VRRP, DHCP server, DHCP relay, RIP, OSPF, ISIS, BGP, and PIM.

Layer-2 protocols and most switch interface features are disabled on RVIs. When RVI is enabled, the following features are not available:

- 802.1X port mode

- 802.1X MAC-based security mode

- User-based (802.1X) VLAN assignment

- 802.1X enhancements, including MAB

- MAB reauthentication

- open-auth mode

- Support of the RADIUS accounting server

- Support of RADIUS CoA and disconnect messages

- EAP pass-through

- Network device detection

- DHCP snooping

- DHCP blocking

- Dynamic ARP inspection

- Access VLANs

- VLAN tag by ACL

<!-- page 49 -->

- IGMP snooping

- IGMP proxy

- IGMP querier

- Per-port maximum for learned MACs

- MAC learning limit

- Learning limit violation log

- set mac-violation-timer

- Sticky MAC

- Total MAC entries

- MSTP

- STP root guard

- STP BPDU guard

- 'forced-untagged' or 'force-tagged' setting on switch interfaces

- Private VLANs

- Multi-stage load balancing

- MAC/IP/protocol-based VLAN assignment

- Virtual wire

- Loop guard

- VLAN stacking (QinQ)

- VLAN mapping

- MCLAG

- STP support in MCLAGs

- IGMP snooping support in MCLAG

- Edge port

- Host quarantine on switch port

### Configuring an RVI

When you configure a trunk interface as an RVI, you must confgure a static MAC address to avoida disruption of adjacency when adding or removing a group of ports.

Using the CLI:

Create a system interface. Set the IP address and netmask, set the interface type to `physical`, and then assign the layer-2 interface.

```
config system interface
   edit <new_interface_name>
      set ip <IP_address_and_netmask>
      set type physical
      set l2-interface <existing_interface_name>
   next
end
```

<!-- page 50 -->
For example:

```
config system interface
   edit RVInew
      set ip 10.1.1.1 255.255.255.0
      set allowaccess ping
      set type physical
      set l2-interface port2
   next
end
```

### Configuring VRF for an RVI

Starting in FortiSwitchOS 7.2.1, you can configure port-based virtual routing and forwarding (VRF) for an RVI.

To configure VRF for an RVI:

```
config system interface
   edit <new_interface_name>
      set ip <IP_address_and_netmask>
      set type physical
      set l2-interface <port_name>
      set vrf <VRF_instance_name>
   next
end
```

For example:

```
config system interface
   edit "rvi1"
      set ip 192.168.10.1 255.255.255.0
      set allowaccess ping https http ssh telnet radius-acct
      set type physical
      set l2-interface "port15"
      set snmp-index 77
      set vrf "vrf2"
      config ipv6
         set ip6-address 192:168:10::1/64
         set ip6-allowaccess ping
         set dhcp6-information-request enable
      end
   next
end
```

### Viewing and editing RVIs

Use the following command to list which ports and trunks are RVIs:

```
diagnose ip router fwd l3-rvi-info
```

Use the following command to list MAC addresses, priorities, source ports, and flags for RVIs:

```
diagnose hardware switchinfo l2-station-table
```

Starting in FortiSwitchOS 8.0.0, the layer-2 interface for RVIs is now shown on the Switch > Interfaces page with a checkmark in the L2 Interface column.

<!-- page 51 -->

Starting in FortiSwitchOS 8.0.0, when you edit an RVI in the GUI, only the options that can be changed are displayed. In addition, you can now enable or disable the ARP monitor for RVIs in the GUI.

## VRRP

You must have an advanced features license to use VRRP.

The Virtual Router Redundancy Protocol (VRRP) uses virtual routers to control which physical routers are assigned to an access network. A VRRP group consists of a master router and one or more backup routers that share a virtual IP address. If the master router fails, the VRRP automatically assigns one of the backup routers without affecting network

<!-- page 52 -->

traffic. When the failed router is functioning again, it becomes the master router again. VRRP provides this redundancy without user intervention or additional configuration to any of the devices on the network.

To create a VRRP group, you need to create a VRRP virtual MAC address, which is a shared MAC address adopted by the VRRP master. The VRRP virtual MAC address feature is disabled by default. You must enable the VRRP virtual MAC address feature on all members of a VRRP group.

The VRRP master router sends VRRP advertisement messages to the backup routers. When the VRRP master router fails to send advertisement messages, the backup router with the highest priority takes over as the master router.

You cannot use the `set vrrp-virtual-mac enable` command with the `set allow-mac-move enable` command on the FS-6xxF models.

### Configuring VRRP

Using the GUI:

1. Go to System > Network > Interface > Physical. 2. Click Edit for the appropriate interface. 3. Click Add VRRP to add a virtual router.

- Enter the unique virtual router identifier (VRID).

- Enter the VRRP group number.

NOTE: Specifying the VRRP group number is optional. If you do not specify it, the value defaults to 0. If you want to change the VRRP group number to 0 for an existing VRRP entry, click Remove to delete the VRRP entry and re-enter the VRRP entry without specifying the VRRP group number.

- Enter the priority. If the highest priority value of 255 is entered, the virtual router becomes the master router.

- Select Preempt if you want the router to preempt the master virtual router if the priority changes.

- Enter the source virtual IP address that will be shared across the VRRP group.

- Enter one or two IP addresses that the master router must track. The maximum number of IP addresses is two. If these IP addresses cannot be reached by the master router, the priority of the master router changes to 0.

- Select Add VRRP to add each additional virtual router. 4. After filling in the fields for the virtual routers, click Update.

Using the CLI:

```
config system interface
   edit <VLAN name>
      set ip <IP address> <netmask>
      set allowaccess <access_types>
      set vrrp-virtual-mac enable
         config vrrp
            edit <VRRP router identifier>
              set adv-interval <seconds>
              set backup-vmac-fwd {enable | disable}
              set netmask <xxx.xxx.xxx.xxx>
              set preempt {enable | disable}
              set priority <priority_number>
              set start-time <seconds>
              set status {enable | disable}
              set version {2 | 3}
              set vrdst <IPv4_address>
              set vrgrp <VRRP_group_number>
              set vrip <IPv4_address>
            next
         end
      set snmp-index <index number>
      set vlanid <VLAN identifier>
      set interface "internal"
   next
end
```

<!-- page 53 -->
You can also configure VRRP using IPv6 with the `config ipv6` and `config vrrp6` commands under the `config system interface` command.

### Example of configuring VRRP using IPv4

In this example, the two FortiSwitch units, FSW-1 and FSW-2, function as both master and backup routers. For VRRP 10, FSW-1 is the master router, and FSW-2 is the backup router. For VRRP, FSW-1 is that standby router, and FSW-2 is the master router. This configuration allows the switches to balance the load and provide redundancy to each other. The downstream clients can split their gateways into two virtual routers, 10.10.10.255 and 10.10.20.255.

For the FSW-1 switch, VRID 10 has the highest priority of 255, so it is the master router; VRID 20 is the backup router.

```
config system interface
   edit "vlan-8"
      set ip 10.10.1.1 255.255.0.0
      set allowaccess ping https http ssh telnet snmp
      set vrrp-virtual-mac enable
      config vrrp
         edit 10
            set priority 255
            set vrip 10.10.10.255
         next
         edit 20
            set vrip 10.10.20.255
         next
      end
      set snmp-index 20
      set vlanid 8
      set interface "internal"
   next
end
```

For the FSW-2 switch, VRID 10 is the backup router; VRID 20 has the highest priority of 255, so it is the master router.

```
config system interface
   edit "vlan-8"
      set ip 10.10.1.2 255.255.0.0
      set allowaccess ping https http ssh telnet snmp
      set vrrp-virtual-mac enable
      config vrrp
         edit 10
            set vrip 10.10.10.255
         next
         edit 20
            set priority 255
            set vrip 10.10.20.255
         next
      end
      set snmp-index 20
      set vlanid 8
      set interface "internal"
   next
end
```

<!-- page 54 -->
### Checking the VRRP configuration

Using the GUI:

Go to Router > Config > Interface to see which interfaces have VRRP configured.

Go to Router > Monitor > VRRP to see the interface, source virtual IP address that is shared across the VRRP group, MAC address for the interface, and virtual router identifier for each VRRP configuration, as shown in the following figure.

Using the CLI:

```
get router info vrrp
```

## Loopback

A loopback interface is a special virtual interface created in software that is not associated with any hardware interface.

Dynamic routing protocols typically use a loopback interface as a reliable IP interface for routing updates. You can assign the loopback IP address to the router rather than the IP address of a specific hardware interface. Services (such as Telnet) can access the router using the loopback IP address, which remains available independent of hardware interfaces status.

No limit exists on the number of loopback interfaces you can create.

A loopback interface does not have an internal VLAN ID or a MAC addresses and usually has a /32 network mask.

Using the GUI:

1. Go to System > Network > Interface > Loopback. 2. Select Add Interface. 3. Enter a name for the loopback interface.

<!-- page 55 -->

4. Select Static for the mode and then enter the IP address and netmask in the IP/Netmask field. 5. Select the protocols allowed to access the loopback interface. 6. Select the administration status. 7. Select Add.

Using the CLI:

```
config system interface
   edit "loopback"
      set ip 172.168.20.1 255.255.255.255
      set allowaccess ping https http ssh telnet
      set type loopback
      set snmp-index 28
   next
end
```

## DNS

The domain name system (DNS) is used by devices to locate websites by mapping a domain name to a website’s IP address.

Starting in FortiSwitchOS 8.0.0, you can use DNS over Transport Layer Security (TLS). DNS over TLS (DoT) is a security protocol for encrypting and encapsulating DNS queries and responses over the TLS protocol. DoT increases user privacy and security by preventing eavesdropping and manipulation of DNS data using man-in-the-middle attacks. DNS over TLS uses port 853. All FortiSwitch models support DNS over TLS.

Before FortiSwitchOS 8.0.0, you could use cleartext DNS over UDP with port 53 or over TCP with port 53. By default, FortiSwitchOS uses cleartext DNS.

To use cleartext DNS:

```
config system dns
   set protocol cleartext
end
```

To use DNS over TLS:

```
config system dns
   set protocol dot
end
```

### Validating the CA certificate for the DNS server

Starting in FortiSwitchOS 8.0.0, when a Certificate Authority (CA) certificate is specified for the DNS server, FortiSwitchOS validates the certificate before establishing the connection between the FortiSwitch unit and the DNS server. If a CA certificate is not specified, no CA certificate validation is performed before the connection between the FortiSwitch unit and the DNS server is established.

To provide the CA certificate for the DNS server:

```
config system dns
   set server-ca-cert <CA_certificate_name>
end
```

<!-- page 56 -->
For example:

```
config system dns
   set primary 10.105.142.113
   set secondary 10.105.142.114
   set domain "."
   set server-ca-cert "CA_Cert_1.cer"
   set ip6-primary ::
   set ip6-secondary ::
   set protocol dot
   set dns-cache-limit 2
   set dns-cache-ttl 1800
   set cache-notfound-responses disable
   set source-ip 0.0.0.0
end
```

## IP conflict detection

IP conflicts can occur when two systems on the same network are using the same IP address. The FortiSwitch unit monitors the network for conflicts and raises a system log message and an SNMP trap when it detects a conflict.

The IP conflict detection feature provides two methods to detect a conflict. The first method relies on a remote device to send a broadcast ARP (Address Resolution Protocol) packet claiming ownership of a particular IP address. If the IP address in the source field of that ARP packet matches any of the system interfaces associated with the receiving FortiSwitch system, the system logs a message and raises an SNMP trap.

For the second method, the FortiSwitch unit actively broadcasts gratuitous ARP packets when any of the following events occurs:

System boot-up

- 

Interface status changes from down to up

- 

IP address change

- 

If a system is using the same IP address, the FortiSwitch unit receives a reply to the gratuitous ARP. If it receives a reply, the system logs a message.

### Configuring IP conflict detection

IP conflict detection is enabled on a global basis. The default setting is enabled.

Using the GUI:

1. Go to Network > Settings. 2. Select Enable IP Conflict Detection. 3. Select Apply.

Using the CLI:

```
config system global
   set detect-ip-conflict <enable|disable>
```

<!-- page 57 -->
### Viewing IP conflict detection

If the system detects an IP conflict, the system generates the following log message:

```
IP Conflict: conflict detected on system interface mgmt for IP address 10.10.10.1
```

## ARP timeout value

By default, ARP entries in the cache are removed after 180 seconds. Use the following commands to change the default ARP timeout value:

```
config system global
   set arp-timeout <seconds>
end
```

For example, to set the ARP timeout to 1,000 seconds:

```
config system global
   set arp-timeout 1000
end
```

## Using SSH and the Telnet client

Starting in FortiSwitchOS 6.2.0, you can use both IPv4 and IPv6 addresses with SSH and Telnet. If the IPv6 address is a link-local address, you must specify an output interface using %. For example:

```
execute ssh admin@fe80::926c:acff:fe7b:e059%vlan20 // vlan20 is the output interface.
execute ssh admin@172.20.120.122
execute ssh 1002::21
execute ssh 12.345.6.78
execute telnet fe80::926c:acff:fe7b:e059%vlan20 // vlan20 is the output interface.
execute telnet 1002::21
execute telnet 12.345.6.78
```

Starting in FortiSwitchOS 7.4.3, you can use the CLI to regenerate the SSH server keys:

```
execute ssh-regen-keys
```

After you enter the command, the SSH server restarts, and the current SSH connections are disconnected.
