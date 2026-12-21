---
product: "FortiSwitchOS"
version: "8.0.2"
guide: "FortiSwitchOS Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8593316c-d48a-11f1-8c5a-8e4c95ff11ac/FortiSwitchOS-8.0.2-Administration_Guide%E2%80%94Standalone_Mode.pdf"
source_page: "https://docs.fortinet.com/document/fortiswitch/8.0.2/fortiswitchos-administration-guide"
chapter: "Router"
title: "Config"
pages: [450, 539]
---

# Config

<!-- page 450 -->

The following topics provide information about router configuration:

- Layer-2 network address translation on page 450

- Layer-3 routing in hardware on page 451

- Using layer-3 routing within an MCLAG on page 452

- Unicast reverse-path forwarding (uRPF) on page 468

- BGP routing on page 468

- IS-IS routing on page 490

- OSPF on page 495

- RIP on page 504

- Multicast on page 517

- Access lists on page 519

- Static and IPv6 static routing on page 521

- Link probes on page 525

- Virtual routing and forwarding on page 530

- Policy-based routing on page 533

- Key chains on page 536

## Layer-2 network address translation

Starting in FortiSwitchOS 8.0.0, FortiSwitchOS supports layer-2 software network address translation (NAT). You assign the source IPv4 address of a host to a virtual IP address. All the source IPv4 addresses must be contained in a VLAN, and all the virtual IP addresses must be contained in a VLAN. A maximum of 128 virtual IP entries are allowed.

Before configuring NAT:

- Create the VLANs.

- The host IP addresses and virtual IP addresses must already be in the routing table.

<!-- page 451 -->

When you select a virtual IP address range, make certain that it does not intersect with the physical addresses of the outside physical network. You do not want the same address to be included as the virtual IP address and the outside physical address.

To configure NAT:

```
config router nat
   edit <NAT_entry_name>
      set src-if <name_of_VLAN_containing_hosts>
      set type vip
      set vip-if <name_of_VLAN_containing_virtual_IP_addresses>
      config host-map
         edit <host_map_name>
            set mask <netmask_range>
            set src <IPv4_address_of_host>
            set vip <virtual_IPv4_address>
         next
      end
   next
end
```

For example, if you want to translate the IPv4 addresses of three hosts in the `inside.vid.10` VLAN and assign them three virtual IP addresses in the `outside.vid.20` VLAN:

```
config router nat
   edit “NAT”
      set type vip
      set src-if inside.vid.10
      set vip-if outside.vid.20
      config host-map
         edit 1
            set src 192.168.10.1
            set vip 192.168.20.1
         next
         edit 2
            set src 192.168.10.2
            set vip 192.168.20.2
         next
         edit 3
            set src 192.168.10.3
            set vip 192.168.20.3
         next
      end
   next
end
```

## Layer-3 routing in hardware

In FortiSwitchOS 3.3.0 and later, some FortiSwitch models support hardware-based layer-3 forwarding.

<!-- page 452 -->

To see which models support this feature, refer to the FortiSwitch feature matrix.

For FortiSwitch models that support Equal Cost Multi-Path (ECMP), forwarding for all ECMP routes is performed in hardware.

For switch models that support hardware-based layer-3 forwarding but do not support ECMP, only one route to each destination will be hardware-forwarded. If you configure multiple routes to the same destination, you can configure a priority value for each route. Only the route with highest priority will be forwarded by the hardware. If no priority values are assigned to the routes, the most recently configured route is forwarded by the hardware.

## Using layer-3 routing within an MCLAG

Starting in FortiSwitchOS 7.0.1, you can now use the Virtual Router Redundancy Protocol to make layer-3 routing in an MCLAG function as a single router.

Note:

- Only IPv4 addresses are supported. Starting in FortiSwitchOS 8.0.0, IPv4 and IPv6 addresses are supported.

- 250 switch virtual interfaces (SVIs) are supported.

- Both peer switches must be configured.

- Multicast (PIM) routing, policy-based routing (PBR), IS-IS routing, and RIP are not supported.

There are four use cases:

- One-tier MCLAG on page 452

- Two-tier MCLAG on page 454

- One-tier MCLAG with a southbound switch on page 455

- One-tier MCLAG without a northbound MCLAG trunk on page 456

### One-tier MCLAG

To use layer-3 routing for a one-tier MCLAG, you can use a combination of VRRP with static or dynamic routing (BGP or OSPF).

The following figure shows the scenario with VRRP and BGP.

<!-- page 453 -->

For a one-tier MCLAG topology:

- Core1 and Core2 are FortiSwitch units that form the MCLAG.

- Traffic flows between northbound and southbound routers through the MCLAG peer group. The two routers can be FortiSwitch units, but this is not mandatory

### Using VRRP and BGP

Enable VRRP on the switch virtual interfaces (SVIs) towards the northbound and southbound neighboring routers on both MCLAG peers. The VRRP IP address is used as the next hop or BGP neighbor in the northbound and southbound neighboring routers.

Always enable `vrrp-virtual-mac` for VRRP. Layer-3 lookup for the VRRP virtual MAC address on the VRRP backup is enabled automatically. By virtue of MCLAG and trunk hashing, ingress packets on the VRRP backup MCLAG core are routed without crossing the ICL if the appropriate route is available.

Enable external BGP (eBGP) between the northbound router and the MCLAG VRRP IP address of the northbound SVI and between the southbound router and the MCLAG VRRP IP address of the southbound SVI. Because the eBGP neighbor is the VRRP IP address, the router establishes a connection with only the VRRP master. Enable `ebgp-enforce-multihop` and set `ebgp-multihop-ttl` to 3.

Use internal BGP (iBGP) between the MCLAG cores across the ICL. The routes from the eBGP sessions are advertised to iBGP, and the VRRP backup obtains the appropriate routes and stores them in its routing table and hardware. This achieves northbound-southbound layer-3 routing in an MCLAG topology, avoiding traffic across the ICL and using active-active forwarding across the MCLAG cores.

### Using VRRP and OSPF

OSPF can also be used as the routing protocol between MCLAG peers and northbound/southbound routers. In this case, OSPF is also the IGP. It requires an active VRRP IP address in each MCLAG peer.

Use OSPF between the virtual router IP address and the router connecting the MCLAG core switches over an MCLAG link.

Always enable `vrrp-virtual-mac` for VRRP.

Configure two VRRP sessions on each SVI and configure the VRRP priorities so that there is a VRRP master on each MCLAG core.

<!-- page 454 -->

The layer-3 lookup for the VRRP virtual MAC address is automatically enabled on the VRRP backup. Because of MCLAG and trunk hashing, ingress packets on the VRRP backup core are routed without crossing the ICL if an appropriate route is available.

The result of this topology is northbound-southbound layer-3 routing in the MCLAG topology without traffic crossing the ICL, and active-active forwarding is used across MCLAG cores.

### Using VRRP, BGP (northbound), and OSPF (southbound)

- Start with the BGP configuration to configure MCLAG for nouthbound routing.

- Start with the OSPF configuration to configure MCLAG for sorthbound routing.

- In the OSPF configuration, include the BGP subnet used for northbound routing in both the OSPF network and OSPF interface configuration.

### Two-tier MCLAG

For layer-3 routing between MCLAG tiers, the configuration is similar for the tier-2 and tier-3 MCLAG peers. You can use a combination of VRRP with static or dynamic routing (BGP or OSPF). The following figure shows the scenario with VRRP and BGP.

For a two-tier MCLAG topology:

- Core1 and Core2 are FortiSwitch units that form the tier-1 MCLAG. Core3 and Core4 are FortiSwitch units that form the tier-2 MCLAG.

- Traffic flows between northbound and southbound routers through the MCLAG peer groups. The two routers can be FortiSwitch units, but this is not mandatory.

<!-- page 455 -->

### Using VRRP and BGP

Each MCLAG tier has two VRRP sessions:

- One VRRP session is on the SVI that connects the router and the two core switches.

- One VRRP session is on the SVI subnet that is common between the pairs of MCLAG switches. For this subnet, the virtual router IP address belongs to the same subnet on both MCLAG pairs.

Each session has a different `vrip` value. Each session has a different virtual route identifier (VRID).

Configure eBGP for Core1, Core2, Core3, Core4, the northbound AS, and the southbound AS. You need to enable `ebgp-enforce-multihop` and set `ebgp-multihop-ttl` to 3.

Configure iBGP for Core1, Core2, Core3, and Core4.

When you configure VRRP, enable `vrrp-virtual-mac`.

### Using VRRP and OSPF

Use OSPF between the virtual router IP address and the router connecting the MCLAG core switches over an MCLAG link and between the MCLAG tiers.

Always enable `vrrp-virtual-mac` for VRRP.

Configure two VRRP sessions on each SVI and configure the VRRP priorities so that there is a VRRP master on each MCLAG core.

The layer-3 lookup for the VRRP virtual MAC address is automatically enabled on the VRRP backup. Because of MCLAG and trunk hashing, ingress packets on the VRRP backup core are routed without crossing the ICL if an appropriate route is available.

The result of this topology is northbound-southbound layer-3 routing in the MCLAG topology without traffic crossing the ICL, and active-active forwarding is used across MCLAG cores.

### One-tier MCLAG with a southbound switch

<!-- page 456 -->

For this topology:

- Core1 and Core2 are FortiSwitch units that form the MCLAG.

- Traffic flows between the northbound router and the southbound hosts through the MCLAG peer group. The router can be a FortiSwitch unit, but this is not mandatory.

- The southbound switch or endpoint does not use eBGP with the MCLAG peer switches. The MCLAG SVI VRRP IP address is the default gateway for the endpoints.

### One-tier MCLAG without a northbound MCLAG trunk

For this topology:

- Core1 and Core2 are FortiSwitch units that form the MCLAG.

- Traffic flows between northbound and southbound routers through the MCLAG peer group. The two routers can be FortiSwitch units, but this is not mandatory.

- The northbound router does not form an MCLAG trunk with the peer switches; instead, each link has its own layer-3 interface and MSTP instance. The northbound SVIs on the MCLAG peers do not need VRRP.

- Make certain that the two VLANs are on two different MSTP instances to avoid STP loops.

### Using VRRP with static routing

Enable VRRP on the switch virtual interfaces (SVIs) towards the northbound and southbound neighboring routers on both MCLAG peers. The VRRP IP address is used as the next hop in the static routes in the northbound and southbound neighboring routers.

Configure static routes on both MCLAG peers pointing to the neighboring routers. In the case of tier-2 or tier-3 MCLAG, configure static routes on both MCLAG peers pointing to the VRRP IP address of the SVI on the adjacent MCLAG peers.

Always enable `vrrp-virtual-mac` for VRRP.

<!-- page 457 -->

### East-west traffic

For east-west traffic, where the eastbound router is connected to the east MCLAG and the westbound router is connected to the west MCLAG, traffic crosses the MCLAG ICL. Any routing protocol can be used between the routers and the FortiSwitch units; these routes can be redistributed to the FortiSwitch MCLAG peers using IGP (iBGP or OSPF).

### Configuration example (BGP and VRRP)

Use the following steps to configure layer-3 routing in a one-tier MCLAG using BGP and VRRP:

1. Configure the trunks on page 457 2. Configure the layer-3 SVIs on page 458 3. Configure the layer-2 switch interfaces on page 459 4. Configure the layer-3 routing on page 461

### Configure the trunks

To configure the northbound trunk on the northbound router:

```
config switch trunk
   edit "nb1"
      set mode lacp-active
      set members "port49" "port50"
   next
end
```

To configure the trunk for the FortiSwitch peer 1 (Core1):

```
config switch trunk
   edit "fsw2"
      set mode lacp-active
      set mclag-icl enable
      set members "port52" "port53"
   next
   edit "sb"
      set mode lacp-active
      set mclag enable
      set members "port26"
   next
   edit "nb"
      set mode lacp-active
      set mclag enable
      set members "port25"
   next
end
```

To configure the trunk for the FortiSwitch peer 2 (Core2):

```
config switch trunk
   edit "fsw1"
      set mode lacp-active
      set mclag-icl enable
   set members "port52" "port53"
   next
   edit "sb"
      set mode lacp-active
      set mclag enable
      set members "port15”
   next
   edit "nb"
      set mode lacp-active
      set mclag enable
      set members "port10"
   next
end
```

<!-- page 458 -->
To configure the trunk on the southbound router:

```
config switch trunk
   edit "sb1"
      set mode lacp-active
      set members "port4" "port5"
   next
end
```

### Configure the layer-3 SVIs

To configure the layer-3 SVI on the northbound router:

```
config system interface
   edit "nb1" <<<<< System interface used to connect to the MCLAG core VRRP IP address
      set ip 20.1.1.48 255.255.255.0
      set vlanid 20
   next
end
```

To configure the layer-3 SVI interfaces on FortiSwitch peer 1 (Core1):

```
config system interface
   edit "sb" <<<<<< connected to the southbound router
      set ip 100.1.1.21 255.255.255.0
      set vrrp-virtual-mac enable
      config vrrp
         edit 1
            set vrip 100.1.1.20
         next
      end
      set vlanid 100
   next
   edit "nb" <<<<<< connected to the northbound router
      set ip 20.1.1.11 255.255.255.0
      set vrrp-virtual-mac enable
      config vrrp
         edit 5
            set vrip 20.1.1.1
         next
      end
      set vlanid 20
   next
end
```

<!-- page 459 -->
To configure the layer-3 SVI on the FortiSwitch peer 2 (Core2):

```
config system interface
   edit "sb" <<<<<< connected to the southbound router
      set ip 100.1.1.22 255.255.255.0
      set vrrp-virtual-mac enable
      config vrrp
         edit 1
            set vrip 100.1.1.20
         next
      end
      set vlanid 100
   next
   edit "nb" <<<<<< connected to the northbound router
      set ip 20.1.1.12 255.255.255.0
      set vrrp-virtual-mac enable
      config vrrp
         edit 5
            set vrip 20.1.1.1
         next
      end
      set vlanid 20
   next
end
```

To configure the layer-3 SVI on the southbound router:

```
config system interface
   edit "sb" <<<<<< connected to MCLAG core switches VRRP IP address
      set ip 100.1.1.10 255.255.255.0
      set vlanid 100
   next
end
```

### Configure the layer-2 switch interfaces

To configure the layer-2 switch interfaces on the northbound router:

```
config switch interface
   edit "internal"
      set native-vlan 4094
      set allowed-vlans 20,4094
   next
   edit "nb1"
      set allowed-vlans 20
   next
end
```

To configure the layer-2 switch interfaces for FortiSwitch peer 1 (Core1):

```
config switch interface
   edit "internal"
      set native-vlan 4094
      set allowed-vlans 20,100,4094
   next
   edit "fsw2"
      set native-vlan 4094
      set allowed-vlans 1-4094
      set dhcp-snooping trusted
      set edge-port disabled
      set igmp-snooping-flood-reports enable
      set mcast-snooping-flood-traffic enable
   next
   edit "sb"
      set allowed-vlans 100
   next
   edit "nb"
      set allowed-vlans 20
   next
end
```

<!-- page 460 -->
To configure the layer-2 switch interfaces for FortiSwitch peer 2 (Core2):

```
config switch interface
   edit "internal"
      set native-vlan 4094
      set allowed-vlans 20,100,4094
   next
   edit "fsw1"
      set native-vlan 4094
      set allowed-vlans 1-4094
      set dhcp-snooping trusted
      set edge-port disabled
      set igmp-snooping-flood-reports enable
      set mcast-snooping-flood-traffic enable
   next
   edit "sb"
      set allowed-vlans 100
   next
   edit "nb"
      set allowed-vlans 20
   next
end
```

To configure the layer-2 switch interfaces on the southbound router:

```
config switch interface
   edit "internal"
      set native-vlan 4094
      set allowed-vlans 100,4094
   next
   edit "sb1"
      set allowed-vlans 100
   next
end
```

<!-- page 461 -->
### Configure the layer-3 routing

To configure the routing for the northbound router:

```
config router bgp
   set as 7
   set router-id 20.1.1.48
   config neighbor
      edit "20.1.1.1" >>>>> eBGP to the MCLAG peer VRRP IP address
         set ebgp-enforce-multihop enable
         set ebgp-multihop-ttl 3
         set remote-as 5
      next
   end
```

To configure the routing for the FortiSwitch peer 1 (Core1):

```
config router bgp
   set as 5
   set router-id 100.1.1.21
   config neighbor
      edit "20.1.1.48" >>>>> eBGP to the northbound router
         set ebgp-enforce-multihop enable
         set ebgp-multihop-ttl 3
         set remote-as 7
      next
      edit "100.1.1.22" >>>>> iBGP to MCLAG peer
         set remote-as 5
      next
      edit "100.1.1.10" >>>>> eBGP to the southbound router
         set ebgp-enforce-multihop enable
         set ebgp-multihop-ttl 3
         set remote-as 9
      next
   end
```

To configure the routing the FortiSwitch peer 2 (Core2):

```
config router bgp
   set as 5
   set router-id 100.1.1.22
   config neighbor
      edit "20.1.1.48" >>>>> eBGP to the northbound router
         set ebgp-enforce-multihop enable
         set ebgp-multihop-ttl 3
         set remote-as 7
      next
      edit "100.1.1.21" >>>>> iBGP to the MCLAG peer
         set remote-as 5
      next
      edit "100.1.1.10" >>>>> eBGP to the southbound router
         set ebgp-enforce-multihop enable
         set ebgp-multihop-ttl 3
         set remote-as 9
      next
   end
```

<!-- page 462 -->
To configure the routing for the southbound router:

```
config router bgp
   set as 9
   set router-id 100.1.1.10
   config neighbor
      edit "100.1.1.20" >>>>> eBGP to the MCLAG peer VRRP IP address
         set ebgp-enforce-multihop enable
         set ebgp-multihop-ttl 3
         set remote-as 5
      next
   end
```

### Configuration example (OSPF and VRRP)

Use the following steps to configure layer-3 routing in a one-tier MCLAG using OSPF and VRRP:

1. Configure the trunks on page 462 2. Configure the layer-3 SVIs on page 463 3. Configure the layer-2 switch interfaces on page 465 4. Configure the layer-3 routing on page 466

### Configure the trunks

To configure the northbound trunk on the northbound router:

```
config switch trunk
   edit "nb1"
      set mode lacp-active
      set members "port49" "port50"
   next
end
```

To configure the trunk for the FortiSwitch peer 1 (Core1):

```
config switch trunk
   edit "fsw2"
      set mode lacp-active
      set mclag-icl enable
      set members "port52" "port53"
   next
   edit "sb"
      set mode lacp-active
      set mclag enable
      set members "port26"
   next
   edit "nb"
      set mode lacp-active
      set mclag enable
      set members "port25"
   next
end
```

<!-- page 463 -->
To configure the trunk for the FortiSwitch peer 2 (Core2):

```
config switch trunk
   edit "fsw1"
      set mode lacp-active
      set mclag-icl enable
      set members "port52" "port53"
   next
   edit "sb"
      set mode lacp-active
      set mclag enable
      set members "port15”
   next
   edit "nb"
      set mode lacp-active
      set mclag enable
      set members "port10"
   next
end
```

To configure the trunk on the southbound router:

```
config switch trunk
   edit "sb1"
      set mode lacp-active
      set members "port4" "port5"
   next
end
```

### Configure the layer-3 SVIs

To configure the layer-3 SVI on the northbound router:

```
config system interface
   edit "nb1" <<<<< System interface used to connect to the MCLAG core VRRP IP address
      set ip 20.1.1.48 255.255.255.0
      set vlanid 20
   next
end
```

To configure the layer-3 SVI interfaces on FortiSwitch peer 1 (Core1):

```
config system interface
   edit "sb" <<<<<< connected to the southbound external router using VRRP
      set ip 100.1.1.21 255.255.255.0
      set vrrp-virtual-mac enable
      config vrrp
         edit 1
            set vrip 100.1.1.20
         next
         edit 3
            set priority 200
            set vrip 100.1.1.200
         next
      end
      set vlanid 100
   next
   edit "nb" <<<<<< connected to the northbound external router using VRRP
      set ip 20.1.1.11 255.255.255.0
      set vrrp-virtual-mac enable
      config vrrp
         edit 5
            set priority 200
            set vrip 20.1.1.1
         next
         edit 8
            set vrip 20.1.1.100
         next
      end
      set vlanid 20
   next
end
```

<!-- page 464 -->
To configure the layer-3 SVI on the FortiSwitch peer 2 (Core2):

```
config system interface
   edit "sb" <<<<<< connected to the southbound external router using VRRP
      set ip 100.1.1.22 255.255.255.0
      set vrrp-virtual-mac enable
      config vrrp
         edit 1
            set priority 200
            set vrip 100.1.1.20
         next
         edit 3
            set vrip 100.1.1.200
         next
      end
      set vlanid 100
   next
   edit "nb" <<<<<< connected to the northbound external router using VRRP
      set ip 20.1.1.12 255.255.255.0
      set vrrp-virtual-mac enable
      config vrrp
         edit 5
            set vrip 20.1.1.1
         next
         edit 8
            set priority 200
            set vrip 20.1.1.100
         next
      end
      set vlanid 20
   next
end
```

To configure the layer-3 SVI on the southbound router:

```
config system interface
   edit "sb" <<<<< System interface used to connect to the MCLAG core VRRP IP address
      set ip 100.1.1.48 255.255.255.0
      set vlanid 100
   next
end
```

<!-- page 465 -->
### Configure the layer-2 switch interfaces

To configure the layer-2 switch interfaces on the northbound router:

```
config switch interface
   edit "internal"
      set native-vlan 4094
      set allowed-vlans 20,4094
   next
   edit "nb1"
      set allowed-vlans 20
   next
end
```

To configure the layer-2 switch interfaces for FortiSwitch peer 1 (Core1):

```
config switch interface
   edit "internal"
      set native-vlan 4094
      set allowed-vlans 20,100,4094
   next
   edit "fsw2"
      set native-vlan 4094
      set allowed-vlans 1-4094
      set dhcp-snooping trusted
      set edge-port disabled
      set igmp-snooping-flood-reports enable
      set mcast-snooping-flood-traffic enable
   next
   edit "sb"
      set allowed-vlans 100
   next
   edit "nb"
      set allowed-vlans 20
   next
end
```

To configure the layer-2 switch interfaces for FortiSwitch peer 2 (Core2):

```
config switch interface
   edit "internal"
      set native-vlan 4094
      set allowed-vlans 20,100,4094
   next
   edit "fsw1"
      set native-vlan 4094
      set allowed-vlans 1-4094
      set dhcp-snooping trusted
      set edge-port disabled
      set igmp-snooping-flood-reports enable
      set mcast-snooping-flood-traffic enable
   next
   edit "sb"
      set allowed-vlans 100
   next
   edit "nb"
      set allowed-vlans 20
   next
end
```

<!-- page 466 -->
To configure the layer-2 switch interfaces on the southbound router:

```
config switch interface
   edit "internal"
      set native-vlan 4094
      set allowed-vlans 100,4094
   next
   edit "sb1"
      set allowed-vlans 100
   next
end
```

### Configure the layer-3 routing

To configure the routing for the northbound router:

```
config router ospf
   set router-id 20.1.1.48
   config area
      edit 0.0.0.100
      next
   end
   config interface
      edit "nb1"
      next
   end
   config network
      edit 1 <<< connected to the MCLAG core
         set area 0.0.0.100
         set prefix 20.1.1.0 255.255.255.0
      next
   end
end
```

To configure the routing for the FortiSwitch peer 1 (Core1):

```
config router ospf
   set router-id 100.1.1.21
   config area
      edit 0.0.0.100
      next
   end
   config interface
      edit "sb" <<<<<< to the southbound router
      next
      edit "nb" <<<<<< to the northbound router
      next
   end
   config network
      edit 100 <<<<<< to the southbound router
         set area 0.0.0.100
         set prefix 100.1.1.0 255.255.255.0
      next
      edit 20 <<<<<< to the northbound router
         set area 0.0.0.100
         set prefix 20.1.1.0 255.255.255.0
      next
   end
end
```

<!-- page 467 -->
To configure the routing the FortiSwitch peer 2 (Core2):

```
config router ospf
   set router-id 100.1.1.22
   config area
      edit 0.0.0.100
      next
   end
   config interface
      edit "sb"
      next
      edit "nb"
      next
   end
   config network
      edit 100 <<< to the southbound router
         set area 0.0.0.100
         set prefix 100.1.1.0 255.255.255.0
      next
      edit 20 <<< to the northbound router
         set area 0.0.0.100
         set prefix 20.1.1.0 255.255.255.0
      next
   end
end
```

To configure the routing for the southbound router:

```
config router ospf
   set router-id 100.1.1.48
   config area
      edit 0.0.0.100
      next
   end
   config interface
      edit "sb1"
      next
   end
   config network
      edit 1 <<< connected to the MCLAG core
         set area 0.0.0.100
         set prefix 100.1.1.0 255.255.255.0
      next
   end
end
```

<!-- page 468 -->
## Unicast reverse-path forwarding (uRPF)

RPF, also called anti-spoofing, prevents an IP packet from being forwarded if its source IP address does not belong to a locally attached subnet (local interface) or is not part of the routing between the FortiSwitch unit and another source (such as a static route, RIP, OSPF, or BGP).

In unicast RPF, the router not only looks up the destination information but it also looks up the source information to ensure that it exists. If no source is found, that packet is dropped because the router assumes it is an error or an attack on the network.

There are two uRPF modes:

- Strict—The packet must be received on the same interface that the router uses to forward the return packet. In this mode, asymmetric routing paths in the network might cause legitimate traffic to be dropped.

- Loose—The routing table must include the source IP address of the packet. If you disable the `src-check-allow-default` option, the packet is dropped if the source IP address is not found in the routing table. If you enable the `src-check-allow-default` option, the packet is allowed even if the source IP address is not found in the routing table, but the default route is found in the routing table.

By default, uRPF is disabled. You must enable it on each interface that you want protected.

```
config system interface
   edit <interface_name>
      set src-check {disable | loose | strict}
      set src-check-allow-default {enable | disable} // This option is available only when src-check
           is set to loose.
   end
```

## BGP routing

You must have an advanced features license to use BGP routing.

Border Gateway Protocol (BGP) contains two distinct subsets: internal BGP (iBGP) and external BGP (eBGP). iBGP is intended for use within your own networks. eBGP is used to connect many different networks together and is the main routing protocol for the Internet backbone. FortiSwitch units support iBGP, and eBGP only for communities.

BGP was first used in 1989. The current version, BGP-4, was released in 1995 and is defined in RFC 1771. That RFC has since been replaced by RFC 4271. The main benefits of BGP-4 are classless inter-domain routing and aggregate routes. BGP is the only routing protocol to use TCP for a transport protocol. Other routing protocols use UDP.

BGP makes routing decisions based on path, network policies, and rulesets instead of the hop-count metric as RIP does, or cost-factor metrics as OSPF does.

BGP-4+ supports IPv6. It was introduced in RFC 2858 and RFC 2545.

BGP is the routing protocol used on the Internet. It was designed to replace the old Exterior Gateway Protocol (EGP) which had been around since 1982, and was very limited. BGP enabled more networks to take part in the Internet backbone to effectively decentralize it and make the Internet more robust, and less dependent on a single ISP or backbone network.

Starting in FortiSwitchOS 7.6.0, RFC 5549 is supported for a simplified fabric configuration.

<!-- page 469 -->

This section covers the following topics:

- Parts and terminology of BGP on page 469

- How BGP works on page 478

- Troubleshooting BGP on page 481

- Configuring BGP on page 484

- Sample configuration on page 487

### Parts and terminology of BGP

In a BGP network, there are some terms that need to be explained before going ahead. Some parts of BGP are not explained here because they are common to other dynamic routing protocols. When determining your network topology, note that the number of available or supported routes is not set by the configuration but depends on the available memory on the FortiSwitch units.

This section covers the following topics:

- BGP and IPv6 on page 469

- Role of routers in BGP networks on page 469

- Speaker routers on page 470

- Peer routers or neighbors on page 470

- Route reflectors on page 473

- Confederations on page 474

- Network Layer Reachability Information on page 475

- BGP attributes on page 475

- AS_PATH on page 475

- MULTI_EXIT_DESC on page 476

- COMMUNITY on page 477

- NEXT_HOP on page 477

- ATOMIC_AGGREGATE on page 477

- ORIGIN on page 478

### BGP and IPv6

FortiSwitch units support IPv6 over BGP using the same `config router bgp` CLI command as IPv4 but different subcommands.

The main CLI keywords have IPv6 equivalents that are identified by the “6” on the end of the keyword, such as `config` `network6` or `set allowas-in6`. For more information about IPv6 BGP keywords, see the FortiSwitchOS CLI Reference.

### Role of routers in BGP networks

Dynamic routing has a number of different roles that routers can fill. BGP has a number of custom roles that routers can fill. These include speaker routers, peer routers or neighbors, and route reflectors.

<!-- page 470 -->

### Speaker routers

Any router that is configured for BGP is considered a BGP speaker. This means that a speaker router advertises BGP routes to its peers.

Any routers on the network that are not speaker routers are not treated as BGP routers.

### Peer routers or neighbors

In a BGP network, all neighboring BGP routers or peer routers are routers that are connected to a FortiSwitch unit. A FortiSwitch unit learns about all other routers through these peers.

You need to manually configure BGP peers on a FortiSwitch unit as neighbors. Otherwise, these routers are not seen as peers but simply as other routers on the network that do not support BGP. Optionally, you can use MD5 authentication to password-protect BGP sessions with those neighbors (see RFC 2385).

You can configure up to 1,000 BGP neighbors on a FortiSwitch unit. You can clear all or some BGP neighbor connections (sessions), using the `execute router clear bgp` CLI command.

For example, if you have 10 routes in the BGP routing table and you want to clear the specific route to IP address 10.10.10.1, enter the following CLI command:

```
execute router clear bgp ip 10.10.10.1
```

To remove all routes for autonomous system (AS) number 650001:

```
execute router clear bgp as 650001
```

To remove route flap dampening information for the 10.10.0.0/16 subnet:

```
execute router clear bgp dampening 10.10.0.0/16
```

Starting in FortiSwitchOS 8.0.0,. you can allow a BGP speaker to belong to multiple autonomous systems. This feature provides flexibility when networks are being reconfigured, as well as an additional layer of security when a company wants to protect their internal AS numbers.

You can specify the local AS number to be advertised to specific neighbors instead of the global AS number. The local AS number can be from 1 to 4,294,967,295. By default, the local AS number is prepended to AS_PATH for incoming updates. For outgoing updates, by default, the global AS number is added to AS_PATH first, and then the local AS number is appended. To change these defaults:

- Enable the `set local-as-no-prepend` command if you do not want to prepend the local AS number to AS_PATH for incoming updates.

- Enable the `set local-as-replace` command to replace the real (global) AS number with the local AS value in outgoing updates.

To prepend the local AS number to AS_PATh for incoming and outgoing updates:

```
config router bgp
   set as 65001
   set router-id 1.1.1.1
   config neighbor
      edit "10.0.0.2"
         set local-as 1500
         set local-as-no-prepend disable
         set local-as-replace disable
      next
   end
end
```

<!-- page 471 -->
To replace the global AS number with the local AS number in outgoing updates:

```
config router bgp
   set as 65001
   set router-id 1.1.1.1
   config neighbor
      edit "10.0.0.2"
         set local-as 1500
         set local-as-no-prepend enable
         set local-as-replace enable
      next
   end
end
```

In the following diagram, Router A is directly connected to five other routers in a network that contains 12 routers. These routers (the ones in the blue circle) are Router A’s peers or neighbors.

Router A and its five peer routers

As a minimum, when configuring BGP neighbors, you must enter their IP address and the AS number (ASN) (remote-as). This is all of the information the GUI allows you to enter for a neighbor.

The following BGP commands are related to neighbors:

```
config router bgp
   config neighbor
      edit "<IPv4_IPv6_address>"
         set activate {disable | enable}
         set activate6 {disable | enable}
         set activate-evpn {disable | enable}
         set advertisement-interval <0-600>
         set allowas-in-enable {disable | enable}
         set allowas-in <1-10>
         set allowas-in-enable6 {disable | enable}
         set allowas-in-enable-evpn {disable | enable}
         set allowas-in6 <1-10>
         set as-override {disable | enable}
         set as-override6 {disable | enable}
         set attribute-unchanged {as-path | MED | next-hop}
         set attribute-unchanged6 {as-path | MED | next-hop}
         set attribute-unchanged-evpn as-path
         set bfd {disable | enable}
         set capability-dynamic {disable | enable}
         set capability-orf {both | none | receive | send}
         set capability-orf6 {both | none | receive | send}
         set capability-default-originate {disable | enable}
         set capability-default-originate6 {disable | enable}
         set capability-extended-nexthop {disable | enable}
         set connect-timer <0-65535>
         set description <string>
         set distribute-list-in <string>
         set distribute-list-in6 <string>
         set distribute-list-out <string>
         set distribute-list-out6 <string>
         set dont-capability-negotiate {disable | enable}
         set ebgp-enforce-multihop {disable | enable}
         set ebgp-multihop-ttl <1-255>
         set ebgp-ttl-security-hops <1-254>
         set enforce-first-as {disable | enable}
         set filter-list-in <string>
         set filter-list-in6 <string>
         set filter-list-out <string>
         set filter-list-out6 <string>
         set holdtime-timer <0, 3-65535>
         set interface <interface_name>
         set keep-alive-timer <0-65535>
         set local-as <1-4294967295>
         set local-as-no-prepend {disable | enable}
         set local-as-replace {disable | enable}
         set maximum-prefix <1-4294967295>
         set maximum-prefix6 <1-4294967295>
         set next-hop-self {disable | enable}
         set next-hop-self6 {disable | enable}
         set override-capability {disable | enable}
         set passive {disable | enable}
         set password <string>
         set prefix-list-in <string>
         set prefix-list-in6 <string>
         set prefix-list-out <string>
         set prefix-list-out6 <string>
         set remote-as <MANDATORY_1-4294967295>
         set remove-private-as {disable | enable}
         set remove-private-as6 {disable | enable}
         set route-map-in <string>
         set route-map-in6 <string>
         set route-map-in-evpn <string>
         set route-map-out <string>
         set route-map-out6 <string>
         set route-map-out-evpn <string>
         set route-reflector-client {disable | enable}
         set route-reflector-client6 {disable | enable}
         set route-reflector-client-evpn {disable | enable}
         set route-server-client {disable | enable}
         set route-server-client6 {disable | enable}
         set send-community {both | disable | extended | standard}
         set send-community6 {both | disable | extended | standard}
         set shutdown {disable | enable}
         set soft-reconfiguration {disable | enable}
         set soft-reconfiguration6 {disable | enable}
         set soft-reconfiguration-evpn {disable | enable}
         set strict-capability-match {disable | enable}
         set unsuppress-map <string>
         set unsuppress-map6 <string>
         set update-source <interface_name>
         set weight <0-65535>
      end
   end
end
```

<!-- page 473 -->
### Route reflectors

Route reflectors (RRs) in iBGP concentrate route updates so other routers only need to talk to the RRs to get all of the updates. This results in smaller routing tables, fewer connections between routers, faster responses to network topology changes, and less administration bandwidth. iBGP RRs are defined in RFC 1966.

In an iBGP RR configuration, the AS is divided into different clusters that each include client and reflector routers. The client routers supply the reflector routers with the client’s route updates. The reflectors pass this information along to other RRs and border routers. Only the reflectors need to be configured, not the clients, because the clients find the closest reflector and communicate with it automatically. The reflectors communicate with each other as peers. A FortiSwitch unit can be configured as either reflectors or clients.

Because RRs are processing more than the client routers, the reflectors should have more resources to handle the extra workload.

Smaller networks running iBGP typically do not require RRs. However, RRs are a useful feature for large companies, where their AS may include 100 routers or more. For example, a full mesh 20 router configuration within an AS, there would have to be 190 unique iBGP sessions just for routing updates within the AS. The number of sessions jumps to 435 sessions for just 30 routers, or 4950 sessions for 100 routers. Based on these numbers, updating this many sessions will quickly consume the limited bandwidth and processing resources of the routers involved.

The following diagram illustrates how RRs can improve the situation when only six routers are involved. The AS without RRs requires 15 sessions between the routers. In the AS with RRs, the two RRs receive route updates from the reflector clients (unlabeled routers in the diagram) in their cluster, as well as other RRs, and pass them on to the border router. The RR configuration requires only six sessions. This example shows a reduction of 60% for the number of required sessions.

<!-- page 474 -->

Required sessions within an AS with and without RRs

The iBGP commands related to RRs include:

```
config router bgp
   config neighbor
      edit "<IPv4_IPv6_address>"
         set route-reflector-client {disable | enable}
         set route-reflector-client6 {disable | enable}
   end
end
```

### Confederations

Confederations were introduced to reduce the number of iBGP advertisements on a segment of the network and reduce the size of the routing tables. Confederations essentially break up an AS into smaller units. Confederations are defined in RFC 3065 and RFC 1965.

Within a confederation, all routers communicate with each other in a full mesh arrangement. Communications between confederations is more like inter-AS communications because many of the attributes are changed as they would be for BGP communications leaving the AS, or eBGP.

Confederations are useful when merging autonomous systems. Each AS being merged can easily become a confederation, which requires few changes. Any additional permanent changes can then be implemented over time, as required. After merging, if the border router becomes a route reflector, then each confederation only needs to communicate with one other router instead of five others.

Confederations and RRs perform similar functions: they both sub-divide large autonomous systems for more efficient operation. They differ in that route reflector clusters can include routers that are not members of a cluster, whereas routers in a confederation must belong to that confederation. Also, confederations place their confederation numbers in the AS_PATH attribute, making it easier to trace.

While confederations essentially create sub-autonomous systems, all the confederations within an AS appear as a single AS to external autonomous systems.

<!-- page 475 -->

Confederation related BGP commands include the following:

```
config router bgp
   set confederation-identifier <peerid_integer>
end
```

### Network Layer Reachability Information

Network Layer Reachability Information (NLRI) is unique to BGP-4. It is sent as part of the update messages sent between BGP routers and contains information necessary to supernet, or aggregate route, information. The NLRI includes the length and prefix that, when combined, are the address of the aggregated routes referred to.

There is only one NLRI entry per BGP update message.

### BGP attributes

Each route in a BGP network has a set of attributes associated with it. These attributes define the route and are modified, as required, along the route.

BGP can work well with mostly default settings, but if you're going to change settings you need to understand the roles of each attribute and how they affect those settings.

The BGP attributes include the ones listed in the following table.

| Attribute | Description |
|---|---|
| AS_PATH | A list of autonomous systems a route has passed through. For more information, see AS_PATH on page 475. |
| MULTI_EXIT_DESC (MED) | Which router to use to exit an AS with more than one external connection. For more information, see MULTI_EXIT_DESC on page 476. |
| COMMUNITY | Used to apply attributes to a group of routes. For more information, see COMMUNITY on page 477. |
| NEXT_HOP | Where the IP packets should be forwarded to, like a gateway in static routing. For more information, see NEXT_HOP on page 477. |
| ATOMIC_AGGREGATE | Used when routes have been summarized to tell downstream routers not to de- aggregate the route. For more information, see ATOMIC_AGGREGATE on page 477. |
| ORIGIN | Used to determine if the route is from the local AS or not. For more information, see ORIGIN on page 478. |
| LOCAL_PREF | Used only within an AS to select the best route to a location (like MED). |

Inbound policies on FortiSwitch units can change the NEXT-HOP, LOCAL-PREF, MED, and AS-PATH attributes of an internal BGP (iBGP) route for its local route selection purposes. However, outbound policies on the device cannot affect these attributes.

### AS_PATH

AS_PATH is the BGP attribute that keeps track of each AS that a route advertisement has passed through. AS_PATH is used by confederations and by external BGP (eBGP) to help prevent routing loops. A router knows there is a loop if it

<!-- page 476 -->

receives an AS_PATH with that router's AS in it. The diagram shows the route between Router A and Router B. The AS_ PATH from A to B would read 701,702,703 for each AS that the route passes through.

As of the beginning of 2010, the industry upgraded from 2-byte to 4-byte AS_PATHs. This upgrade was due to the imminent exhaustion of 2-byte AS_PATH numbers. FortiOS supports 4-byte AS_PATHs in its BGP implementation.

AS_PATH of 701,702, 703 between routers A and B

The BGP commands related to AS_PATH include the following:

```
config router bgp
   set bestpath-as-path-ignore {enable | disable}
end
```

### MULTI_EXIT_DESC

BGP autonomous systems can have one or more routers that connect them to other autonomous systems. For autonomous systems with more than one connecting router, the Multi-Exit Discriminator (MED) lists which router is best to use when leaving the AS. The MED is based on attributes, such as delay. It is a recommendation only, as some networks may have different priorities.

BGP updates advertise the best path to a destination network. When a FortiSwitch unit receives a BGP update, the FortiSwitch unit examines the MED attribute of potential routes to determine the best path to a destination network before recording the path in the local FortiSwitch routing table.

FortiSwitch units have the option to treat any routes without an MED attribute as the worst possible routing choice. This can be useful because a lack of MED information is a lack of routing information, which can be suspicious as a possible hacking attempt or an attack on the network. At best, it signifies an unreliable route to select.

The BGP commands related to MED include the following:

```
config router bgp
   set always-compare-med {enable | disable}
   set bestpath-med-confed {enable | disable}
   set bestpath-med-missing-as-worst {enable | disable}
   set deterministic-med {enable | disable}
   config neighbor
      edit "<IPv4_IPv6_address>"
         set attribute-unchanged [as-path] [med] [next-hop]
         set attribute-unchanged6 {as-path | MED | next-hop}
      end
   end
end
```

<!-- page 477 -->
### COMMUNITY

A community is a group of routes that have the same routing policies applied to them. This saves time and resources. A community is defined by the COMMUNITY attribute of a BGP route.

A FortiSwitch unit can set the COMMUNITY attribute of a route to assign the route to predefined paths (see RFC 1997). The FortiSwitch unit can examine the COMMUNITY attribute of learned routes to perform local filtering and/or redistribution.

The BGP commands related to COMMUNITY include the following:

```
config router bgp
   set send-community {both | disable | extended | standard}
   set send-community6 {both | disable | extended | standard}
end
```

### NEXT_HOP

The NEXT_HOP attribute says what IP address the packets should be forwarded to next. Each time the route is advertised, this value is updated. The NEXT_HOP attribute is much like a gateway in static routing.

FortiSwitch units allow you to change the advertising of the FortiSwitch unit’s IP address (instead of the neighbor’s IP address) in the NEXT_HOP information that is sent to iBGP peers. This is changed with the `config neighbor`, `set` `next-hop-self` command.

The BGP commands related to NEXT_HOP include the following:

```
config router bgp
   config neighbor
      edit "<IPv4_IPv6_address>"
         set attribute-unchanged [as-path] [med] [next-hop]
         set attribute-unchanged6 {as-path | MED | next-hop}
         set next-hop-self {enable | disable}
         set next-hop-self6 {disable | enable}
      next
   end
end
```

### ATOMIC_AGGREGATE

The ATOMIC_AGGREGATE attribute is used when routes have been summarized. It indicates which AS and which router summarize the routes. It also tells downstream routers not to de-aggregate the route. Summarized routes are routes with similar information that have been combined, or aggregated, into one route that is easier to send in updates for. When it reaches its destination, the summarized routes are split back up into the individual routes.

The FortiSwitch unit does not specifically set this attribute in the BGP router command, but it is used in the route map command.

The CLI commands related to ATOMIC_AGGREGATE include the following:

```
config router route-map
   edit <route_map_name>
      set protocol bgp
      config rule
         edit <route_map_rule_id>
            set set-aggregator-as <id_integer>
            set set-aggregator-ip <address_ipv4>
            set set-atomic-aggregate {enable | disable}
         end
      end
   end
```

<!-- page 478 -->
### ORIGIN

The ORIGIN attribute records where the route came from. The options can be iBGP, eBGP, or incomplete. This information is important because internal routes (iBGP) are, by default, higher priority than external routes (eBGP). However, incomplete ORIGINs are the lowest priority of the three.

The CLI commands related to ORIGIN include the following:

```
config router route-map
   edit <route_map_name>
      set protocol bgp
      config rule
         edit <route_map_rule_id>
            set match-origin {egp | igp | incomplete | none}
         end
      end
   end
```

### How BGP works

BGP is a link-state routing protocol and keeps link-state information about the status of each network link it has connected. A BGP router receives information from its peer routers that have been defined as neighbors. BGP routers listen for updates from these configured neighboring routers on TCP port 179.

A BGP router is a finite state machine with six various states for each connection. As two BGP routers discover each other and establish a connection, they go from the idle state and through the various states until they reach the established state. An error can cause the connection to drop and the state of the router to reset to either active or idle. These errors can be caused by TCP port 179 not being open, a random TCP port above port 1023 not being open, the peer address being incorrect, or the AS number being incorrect.

When BGP routers start a connection, they negotiate which (if any) optional features will be used, such as multiprotocol extensions, that can include IPv6 and VPNs.

This section covers the following topics:

- iBGP versus eBGP on page 479

- BGP path determination: Which route to use on page 479

- Decision phase 1 on page 480

- Decision phase 2 on page 480

- Decision phase 3 on page 481

- Aggregate routes and addresses on page 481

<!-- page 479 -->

### iBGP versus eBGP

When you read about BGP, you often see eBGP or iBGP mentioned. These are both BGP routing, but BGP used in different roles. eBGP involves packets crossing multiple autonomous systems, and iBGP involves packets that stay within a single AS. For example, the AS_PATH attribute is only useful for eBGP where routes pass through multiple autonomous systems.

These two modes are important because some features of BGP are used only for one of eBGP or iBGP. For example, both confederations and RRs are used only in iBGP.

FortiSwitch units have some commands that are specific to eBGP, including the following:

- automatically resetting the session information to external peers if the connection goes down:`set fast-external-failover {enable | disable}`

- setting an administrative distance for all routes learned from external peers (you must also configure local and internal distances if this is set):`set distance-external <distance_integer>`

- enforcing eBGP multihops and their TTL (number of hops): `set ebgp-enforce-multihop {enable | disable}` and `set ebgp-multihop-ttl <seconds_integer>`

### BGP path determination: Which route to use

Firstly, recall that the number of available or supported routes is not set by the configuration but depends on the available memory on the FortiSwitch unit. All learned routes and their attributes come into the BGP router in raw form. Before routes are installed in the routing table or are advertised to other routers, three levels of decisions must be made.

The three phases of BGP best path determination do not change. However, some manufacturers have added more information to the process, such as Cisco’s WEIGHT attribute, to allow an administrator to force one route’s selection over another.

There is one Adj-RIB-IN and Adj-RIB-OUT for each configured neighbor. They are updated when the FortiSwitch unit receives BGP updates or when the FortiSwitch unit sends out BGP updates.

<!-- page 480 -->

The three phases of a BGP routing decision

### Decision phase 1

At this phase, the decision is to calculate how preferred each route and its NRLI are the Adjacent Routing Information Base Incoming (Adj-RIBs-In) compared to the other routes. For internal routes (iBGP), policy information or LOCAL_ PREF is used. For external peer learned routes, it is based strictly on policy. These rules set up a list of which routes are most preferred going into Phase 2.

### Decision phase 2

Phase 2 involves installing the best route to each destination into the local Routing Information Base (Loc-RIB). Effectively, the Loc-RIB is the primary routing table. Each route from Phase 1 has their NEXT_HOP checked to ensure

<!-- page 481 -->

the destination is reachable. If it is reachable, the AS_PATH is checked for loops. After that, routes are installed based on the following decision process:

- If there is only one route to a location, it is installed.

- If there are multiple routes to the same location, use the most preferred route from Level 1.

- If there is a tie, break the tie based on the following, in descending order of importance: shortest AS_PATH, smallest ORIGIN number, smallest MED, eBGP over iBGP, smallest metric or cost for reaching the NEXT_HOP, BGP identifier, and lowest IP address.

Note that the new routes that are installed into the Loc-RIB are in addition to any existing routes in the table. Once Phase 2 is completed, the Loc-RIB will consist of the best of both the new and older routes.

### Decision phase 3

Phase 3 is route distribution or dissemination. This is the process of deciding which routes the router will advertise. If there is any route aggregation or summarizing, it happens here. Also, any route filtering from route maps happens here.

Once Phase 3 is complete, an update can be sent out to update the neighbor of new routes.

### Aggregate routes and addresses

BGP-4 allows classless routing, which uses netmasks as well as IP addresses. This classless routing allows the configuration of aggregate routes by stating the address bits the aggregated addresses have in common.

The ATOMIC_AGGREGATE attribute informs routers that the route has been aggregated and should not be de-aggregated. An associated AGGREGATOR attribute include the information about the router that did the aggregating including its AS.

The BGP commands associated with aggregate routes and addresses are the following:

```
config router bgp
   config aggregate-address
      edit <aggr_addr_id>
         set as-set {enable | disable}
         set prefix <address_ipv4mask>
         set summary-only {enable | disable}
      end
   end
   config aggregate-address6
      edit <aggr_addr_id>
         set prefix6 <address_ipv6mask>
         set summary-only {enable | disable}
      end
   end
```

### Troubleshooting BGP

There are some features in BGP that are used to deal with problems that may arise. Typically, the problems with a BGP network that has been configured involve routes going offline frequently. This is called route flap and causes problems for the routers using that route.

This section covers the following topics:

- Clearing routing table entries on page 482

- Route flap on page 482

<!-- page 482 -->

### Clearing routing table entries

To see if a new route is being properly added to the routing table, you can clear all or some BGP neighbor connections (sessions) using the `execute router clear bgp` command.

For example, if you have 10 routes in the BGP routing table and you want to clear the specific route to IP address 10.10.10.1, enter the following CLI command:

```
execute router clear bgp ip 10.10.10.1
```

To remove all routes for AS number 650001, enter the following CLI command:

```
execute router clear bgp as 650001
```

### Route flap

When routers or hardware along a route go offline and back online that is called a route flap. Flapping is the term that is used if these outages continue, especially if they occur frequently.

Route flap is a problem in BGP because each time a peer or a route goes down, all the peer routers that are connected to that out-of-service router advertise the change in their routing tables. This creates a lot of administration traffic on the network and the same traffic re-occurs when that router comes back online. If the problem is something like a faulty network cable that wobbles online and offline every 10 seconds, there could easily be an overwhelming amount of routing updates sent out unnecessarily.

Another possible reason for route flap occurs with multiple FortiSwitch units in HA mode. When an HA cluster fails over to the secondary unit, other routers on the network may see the HA cluster as being offline, resulting in route flap. While this does not occur often, or more than once at a time, it can still result in an interruption in traffic that is unpleasant for network users. The easy solution for this problem is to increase the timers on the HA cluster, such as TTL timers, so they do not expire during the failover process. Also, configuring graceful restart on the HA cluster helps with a smooth failover.

The first method of dealing with route flap is to check your hardware. If a cable is loose or bad, it can easily be replaced and eliminate the problem. If an interface on the router is bad, either avoid using that interface or swap in a functioning router. If the power source is bad on a router, either replace the power supply or use a power conditioning backup power supply. These quick and easy fixes can save you from configuring more complex BGP options. However, if the route flap is from another source, configuring BGP to deal with the outages will ensure your network users uninterrupted service.

Some methods of dealing with route flap in BGP include the following:

- Holdtime timer

- Dampening

- BFD

Holdtime timer

The first line of defense to a flapping route is the holdtime timer. This timer reduces how frequently a route going down will cause a routing update to be broadcast.

After it is activated, the holdtime timer does not allow the FortiSwitch unit to accept any changes to that route for the duration of the timer. If the route flaps five times during the timer period, only the first outage is recognized by the FortiSwitch unit. For the duration of the other outages, there will not be changes because the FortiSwitch unit is essentially treating this router as down. If the route is still flapping after the timer expires, it'll happen all over again.

Even if the route is not flapping (for example, if it goes down, comes up, and stays back up) the timer still counts down and the route is ignored for the duration of the timer. In this situation, the route is seen as down longer than it really is but

<!-- page 483 -->

there will be only the one set of route updates. This is not a problem in normal operation because updates are not frequent.

Also, the potential for a route to be treated as down when it is really up can be viewed as a robustness feature. Typically, you do not want most of your traffic being routed over an unreliable route. So if there is route flap going on, it is best to avoid that route if you can. This is enforced by the holdtime timer.

How to configure the holdtime timer

There are three different route flapping situations that can occur: the route goes up and down frequently, the route goes down and back up once over a long period of time, or the route goes down and stays down for a long period of time. These can all be handled using the holdtime timer.

For example, your network has two routes that you want to set the timer for. One is your main route (to 10.12.101.4) that all of your Internet traffic goes through, and it cannot be down for long if it is down. The second is a low speed connection to a custom network that is used infrequently (to 10.13.101.4). The timer for the main route should be fairly short (for example, 60 seconds). The second route timer can be left at the default because it is rarely used. In your BGP configuration, this looks like the following:

```
config router bgp
   config neighbor
      edit 10.12.101.4
         set holdtime-timer 60
      next
      edit 10.13.101.4
         set holdtime-timer 180
      next
   end
end
```

Dampening

Dampening is a method that is used to limit the amount of network problems due to flapping routes. With dampening, the flapping still occurs but the peer routers pay less and less attention to that route as it flaps more often. One flap does not start dampening, but the second flap starts a timer where the router will not use that route because it is considered unstable. If the route flaps again before the timer expires, the timer continues to increase. There is a period of time called the reachability half-life, after which a route flap will be suppressed for only half the time. This half-life comes into effect when a route has been stable for a while but not long enough to clear all the dampening completely. For the flapping route to be included in the routing table again, the suppression time must expire.

If the route flapping was temporary, you can clear the flapping or dampening from the FortiSwitch unit's cache by using one of the `execute router clear bgp` CLI commands:

```
execute router clear bgp dampening {<ip_address> | <ip/netmask>}
```

For example, to remove route flap dampening information for the 10.10.0.0/16 subnet, enter the following CLI command:

```
execute router clear bgp dampening 10.10.0.0/16
```

The BGP commands related to route dampening are the following:

```
config router bgp
   set dampening {enable | disable}
   set dampening-max-suppress-time <minutes_integer>
   set dampening-reachability-half-life <minutes_integer>
   set dampening-reuse <reuse_integer>
   set dampening-suppress <limit_integer>
end
```

<!-- page 484 -->
BFD

Bidirectional Forwarding Detection (BFD) is a protocol that you can use to quickly locate hardware failures in the network. Routers running BFD communicate with each other and if a timer runs out on a connection then that router is declared down. BFD then communicates this information to the routing protocol and the routing information is updated. For more information about BFD, see Bidirectional forwarding detection on page 528.

### Configuring BGP

Starting in FortiSwitchOS 7.2.2, the `set ebgp-requires-policy` command (under `config router bgp`) is set to `enable` by default, which prevents the BGP router from learning or advertising prefixes from or to its eBGP peers.

Configuring BGP on the FortiSwitch unit includes the following major steps:

1. Enter the BGP configuration mode on page 484. 2. Specify the ASN and router identifier on page 484. 3. Configure the BGP neighbors or neighbor groups on page 484. 4. Redistribute non-BGP routes on page 485. Advertise these non-BGP routes within BGP.

### Enter the BGP configuration mode

Enter the BGP configuration mode to access all of the BGP configuration commands:

```
# config router bgp
```

### Specify the ASN and router identifier

Specify the autonomous system number (ASN). For iBGP, the ASN needs to match the `remote-as` value in the neighbor router. For eBGP, the ASN differs from the `remote-as` value in the neighbor router. You also need to specify a fixed router identifier for the FortiSwitch unit. These two commands are mandatory.

```
# set as <ASN>
# set router-id <IP_address>
```

### Configure the BGP neighbors or neighbor groups

For iBGP, if the IP address of the BGP neighbor is a loopback address, you must use the `set` `update-source cmd` command to specify which interface address will be used as the source IP address in the outgoing BGP packet.

Starting in FortiSwitchOS 7.6.0, you can use a list of routed VLAN interfaces (RVIs) for a BGP neighbor group instead of IP addresses for BGP neighbors. Neighbor groups simplify network configuration in a dense BGP network by eliminating the need to specify IP addresses on BGP peering configurations and by eliminating the need to specify peer IP address or peer ASNs in BGP peering configurations. The configuration of a neighbor group is similar to the configuration of a neighbor. Instead of using the AS number for the neighbor with the `set remote-as` command, use `set remote-as` `internal` for iBGP or `set remote-as external` for eBGP.

<!-- page 485 -->

To configure a neighbor:

```
config neighbor
   edit "<IPv4_or_IPv6 address>"
      set remote-as <1-4294967295>
   end
```

To configure a neighbor group:

```
config neighbor-group
   edit <neighbor_group_name>
      set interface <RVI_interface_name(s)>
      set remote-as {internal | external}
   end
```

### Redistribute non-BGP routes

Redistribute non-BGP IPv4 or IPv6 routes within BGP:

```
config redistribute {connected | isis | ospf | rip | static}
   set status enable
   set route-map <string>
end
config redistribute6 {connected | isis | ospf | rip | static}
   set status {disable | enable}
   set route-map <string>
end
```

### Other BGP commands

### Clearing the BGP routes

Use the following commands to clear the BGP routes:

```
execute router clear bgp all
execute router clear bgp ip <IPv4_or_IPv6_address>
execute router clear bgp ipv6 <IPv4_or_IPv6_address>
execute router clear bgp as <AS_number>
execute router clear bgp dampening <IP_address>
```

### Checking the BGP configuration

The `get router info bgp` and `get router info6 bgp` commands have options to display different aspects of the BGP configuration and status.

For example:

```
get router info bgp neighbors
get router info bgp network
get router info6 bgp filter-list
get router info6 bgp route-map
```

<!-- page 486 -->
### Changing the maximum number of paths for ECMP

If you are using equal-cost multi-path (ECMP) routing with the eBGP or iBGP, the maximum number of paths is 1 by default. Use the following commands to change the default:

```
config router bgp
   set maximum-paths-ebgp <1-64>
   set maximum-paths-ibgp <1-64>
end
```

### Neighbor-group example

The following example shows how to use neighbor groups:

```
config router bgp
   set as 65534
   set router-id 2.2.2.2
   config neighbor-group
      edit "peer-group"
         set advertisement-interval 0
         set activate6 disable
         set capability-extended-nexthop enable
         set next-hop-self enable
         set soft-reconfiguration enable
         set remote-as "internal"
         set keep-alive-timer 3
         set holdtime-timer 9
         set interface "rvi10" "rvi20"
      next
   end
   config redistribute "connected"
      set status enable
   end
end
config system interface
   edit "rvi10"
      set allowaccess ping https http ssh telnet
      set type physical
      set l2-interface "port1"
   next
   edit "rvi20"
      set allowaccess ping https http ssh telnet
      set type physical
      set l2-interface "port2"
   next
end
```

<!-- page 487 -->
### Sample configuration

Here is an example of a BGP routing configuration:

### Configure system interfaces

Interface configuration for FortiSwitch 1:

```
config system interface
   edit mgmt
      set ip 10.105.7.9 255.255.255.0
      set allowaccess ping https http ssh telnet
      set type physical
   next
   edit internal
      set type physical
   next
   edit vlan20-p2
      set ip 192.168.2.100 255.255.255.0
      set allowaccess ping https http ssh telnet
      set vlanid 20
      set interface internal
   next
   edit vlan40-p4
      set ip 172.168.111.6 255.255.255.0
      set allowaccess ping https http ssh telnet
      set vlanid 40
      set interface internal
end
config switch interface
   edit "port2"
      set native-vlan 20
      set stp-state disabled
   next
   edit "port4"
      set native-vlan 40
      set stp-state disabled
   next
   edit "internal"
      set allowed-vlans 1,20, 40, 4094
      set stp-state disabled
   next
end
```

<!-- page 488 -->
### Internal BGP

In this example, the two neighboring switches are in the same autonomous system.

Configuration for FortiSwitch 1:

```
config router bgp
   set as 6500
   set router-id 1.2.3.4
      config neighbor
         edit "172.168.111.5"
            set remote-as 6500
         next
      end
      config network
         edit 1
            set prefix 192.168.2.0 255.255.255.0
         next
      end
      config redistribute "connected"
      end
   end
end
```

Configuration for FortiSwitch 2:

```
config router bgp
   set as 6500
   set router-id 5.6.7.8
      config neighbor
         edit "172.168.111.6"
            set remote-as 6500
         next
      end
      config network
         edit 1
            set prefix 10.50.2.0 255.255.255.0
         next
      end
      config redistribute "connected"
      end
   end
end
```

### External BGP

In this example, the two neighboring switches are in separate autonomous systems.

Configuration for FortiSwitch 1:

```
config router bgp
   set as 6500
   set router-id 1.2.3.4
   set ebgp-requires-policy disable
      config neighbor
         edit "172.168.111.5"
            set remote-as 7500
         next
      end
      config network
         edit 1
            set prefix 192.168.2.0 255.255.255.0
         next
      end
      config redistribute "connected"
      end
   end
end
```

<!-- page 489 -->
Configuration for FortiSwitch 2:

```
config router bgp
   set as 7500
   set router-id 5.6.7.8
   set ebgp-requires-policy disable
      config neighbor
         edit "172.168.111.6"
            set remote-as 6500
         next
      end
      config network
         edit 1
            set prefix 10.50.2.0 255.255.255.0
         next
      end
      config redistribute "connected"
      end
   end
end
```

### Checking the BGP configuration

To check the BGP status on the local switch:

```
# get router info bgp summary
```

To check the details about the BGP neighbors:

```
# get router info bgp neighbors
```

To check the routes learned by BGP, use the following command:

```
# get router info routing-table details
```

<!-- page 490 -->
## IS-IS routing

- You must have an advanced features license to use IS-IS routing.

- This feature is supported only on the SVI.

The Intermediate System to Intermediate System Protocol (IS-IS) allows routing of ISO’s OSI protocol stack Connectionless Network Service (CLNS). IS-IS is an Interior Gateway Protocol (IGP) that is not intended to be used between autonomous systems.

IS-IS is a link state protocol that is well-suited to smaller networks. It is in widespread use and has near universal support on routing hardware. It is quick to configure and works well if there are no redundant paths. However, IS-IS updates are sent out node-by-node, so it can be slow to find a path around network outages. IS-IS also lacks good authentication, cannot choose routes based on different quality-of-service methods, and can create network loops if you are not careful. IS-IS uses Djikstra’s algorithm to find the best path, like OSPF.

While OSPF is more widely known, IS-IS is a viable alternative to OSPF in enterprise networks and ISP infrastructures, largely due to its native support for IPv6 and its nondisruptive methods for splitting, merging, migrating, and renumbering network areas.

IS-IS uses type-length-value (TLV) parameters to carry information in Link-State PDUs (LSPs). The TLV field consists of one octet of type (T), one octet of length (L), and “L” octets of value (V). The LSP contains information about each router in an area and its connected interfaces. The complete sequence number PDU (CSNP) contains a list of all LSPs in the current LSDB.

<!-- page 491 -->

Using the GUI:

1. Go to Router > Config > ISIS > Settings.

2. In the Router ID field, enter the IPv4 address for the router identifier.

3. In the Type dropdown list, select how to distribute the default route into the levelʼs link-state packet (LSP): Level-1, Level-1-2, or Level-2 Only.

4. In the Default Information Metric field, enter the default information metric.

5. Under Nets, click + to configure the IS-IS network.

a. In the ID field, enter an integer identifier (1-63).

b. In the Net field, enter the IS-IS network.

c. To add another row, click + again.

NOTE: The maximum number of rows is 3.

6. Under Redistribute, select the Enable checkbox to redistribute connected, static, RIP, BGP, or OSPF routes within IS-IS and then enter the redistribution metric for each protocol that you enabled.

7. Click Update.

8. Go to Router > Config > ISIS > Interfaces.

<!-- page 492 -->

9. Click Configure for the IS-IS interface that you want to configure.

a. In the Circuit Type dropdown list, select the IS-IS circuit type to use for this interface:

- Select Level-1 for intra-area.

- Select Level-1-2 for both intra-area and inter-area.

- Select Level-2 for inter-area. b. Select the Passive Interface checkbox to set this interface as passive.

c. Select the Bidirectional Forwarding Detection checkbox to enable bidirectional forwarding detection (BFD).

d. Under Hello Authentication, select Password or MD5 from the Mode dropdown list.

NOTE: To use MD5 authentication, you must first configure a key chain. For more details, see Creating a key chain on page 537.

- If you selected Password for the authentication mode, enter the password in the Password field.

- If you selected MD5 for the authentication mode, select a key chain from the MD5 Key dropdown list.

e. Click Add.

10. Go to Router > Monitor > Routing to check your IS-IS configuration.

Using the CLI:

1. Enter the IS-IS configuration mode to access all of the IS-IS configuration commands:

```
# config router isis
```

2. Under the `config router isis` command, enable the `status` option for IPv4 traffic or the `status6` option for IPv6 traffic on the specified interface:

```
config interface
   edit <IS-IS interface name>
      set auth-keychain-hello <string>
      set auth-mode-hello {md5 | password}
      set auth-password-hello <password>
      set bfd {enable | disable}
      set bfd6 {enable | disable}
      set circuit-type {level-1 | level-1-2 | level-2}
      set csnp-interval-l1 <1-65535 seconds>
      set csnp-interval-l2 <1-65535 seconds>
      set hello-interval-l1 <1-65535 seconds; 0 to use 1-second hold time>
      set hello-interval-l2 <1-65535 seconds; 0 to use 1-second hold time>
      set hello-multiplier-l1 <2-100>
      set hello-multiplier-l2 <2-100>
      set hello-padding {disable | enable}
      set metric-l1 <1-63>
      set metric-l2 <1-63>
      set passive {disable | enable}
      set priority-l1 <0-127>
      set priority-l2 <0-127>
      set status {disable | enable}
      set status6 {disable | enable}
      set wide-metric-l1 <1-16777214>
      set wide-metric-l2 <1-16777214>
   end
```

<!-- page 493 -->
3. You can use BFD for the IS-IS routing protocol with IPv4 or IPv6 addresses:

```
config router isis
   config interface
      edit <IS-IS interface name>
         set bfd {enable| disable}
         set bfd6 {enable| disable}
      next
   end
end
```

For example, if you want to enable IPv4 BFD on vlan100:

```
config router isis
   config interface
      edit "vlan100"
         set bfd enable
      next
   end
end
```

4. Under the `config router isis` command, configure the IS-IS network:

```
config net
   edit <1-63>
      set <IS-IS net xx.xxxx. ... .xxxx.xx>
   end
```

5. Under the `config router isis` command, redistribute non-IS-IS routes within IS-IS for IPv4 traffic or for IPv6 traffic:

```
config redistribute {bgp | connected | ospf | rip | static}
   set status {disable | enable}
   set metric <0-4261412864>
   set metric-type {external | internal}
   set level {level-1 | level-1-2 | level-2}
   set routemap <string>
end
config redistribute6 {bgp6 | connected | ospf6 | ripng | static}
   set status {disable | enable}
   set metric <0-4261412864>
   set level {level-1 | level-1-2 | level-2}
   set routemap <string>
end
```

6. Check your IS-IS configuration:

```
get router info isis interface
get router info isis route
get router info isis summary
get router info isis topology
get router info6 isis interface
get router info6 isis route
get router info6 isis summary
get router info6 isis topology
```

<!-- page 494 -->
### Configuration examples

The following is an example of an IS-IS configuration for IPv4 traffic:

```
config router isis
   set default-information-metric 60
      config interface
         edit "vlan100"
            set circuit-type level-1
            set priority-l1 80
            set wide-metric-l1 200
         next
         edit "vlan102"
            set circuit-type level-2
         next
      end
      config net
         edit 1
            set net 49.0002.0000.0000.1048.00
      next
   end
   set metric-style wide
      config redistribute "connected"
            set status enable
         end
         config redistribute "rip"
         end
         config redistribute "ospf"
         end
         config redistribute "bgp"
         end
         config redistribute "static"
      end
   end
```

The following is an example of an IS-IS configuration for IPv6 traffic:

```
config router isis
   config interface
      edit "vlan10"
      next
   end
   config net
      edit 1
         set net 49.0000.0010.0100.1001.00
      next
   end
   config redistribute "connected"
   end
   config redistribute "rip"
   end
   config redistribute "ospf"
   end
   config redistribute "bgp"
   end
   config redistribute "static"
   end
   config redistribute6 "connected"
   end
   config redistribute6 "static"
   end
   config redistribute6 "ospf6"
   end
   config redistribute6 "ripng"
   end
end
```

<!-- page 495 -->
## OSPF

You must have an advanced features license to use OSPF routing.

Open shortest path first (OSPF) is a link-state interior routing protocol that is widely used in large enterprise organizations. OSPF provides routing within a single autonomous system (AS). This differs from BGP, which provides routing between autonomous systems.

An OSPF AS can contain only one area, or it can consist of a group of areas connected to a backbone area. A router connected to more than one area is an area border router (ABR). An autonomous system boundary router (ASBR) is located between an OSPF autonomous system and a non-OSPF network. Routing information is contained in a link-state database. Routing information is communicated between routers using link-state advertisements (LSAs).

The main benefit of OSPF is that it detects link failures in the network quickly and converges network traffic successfully within seconds without any network loops. Also, OSPF has features to control which routes are propagated to contain the size of the routing tables.

You can enable bidirectional forwarding detection (BFD) with OSPF. BFD is used to quickly locate hardware failures in the network. Routers running BFD communicate with each other, and, if a timer runs out on a connection, that router is declared to be down. BFD then communicates this information to OSPF, and the routing information is updated.

OSPF MIBs are not supported in this release.

For additional information about OSPF routing, see the OSPF section of the FortiOS Administration Guide.

### How OSPF works

### Areas

An OSPF implementation consists of one or more areas. An area consists of a group of contiguous networks. If you configure more than one area, Area Zero is always the backbone area. An ABR links one or more areas to the OSPF backbone area.

The FortiSwitch unit supports different types of areas—stub areas, Not So Stubby areas (NSSA), and regular areas. A stub area is an interface without a default route configured. NSSA is a type of stub area that can import AS external

<!-- page 496 -->

routes and send them to the backbone but cannot receive AS external routes from the backbone or other areas. All other areas are considered regular areas.

### Adjacencies

When an OSPF router boots up, it sends OSPF Hello packets to find neighbors on the same network. Neighbors exchange information, and the link-state databases of both neighbors are synchronized. At this point, these neighbors are said to be adjacent.

For two OSPF routers to become neighbors, the following conditions must be met:

- The subnet number and subnet mask for the interface must match in both routers.

- The Hello interval and Dead interval values must match.

- The routers must have the same OSPF area ID.

- If authentication is used, they must pass authentication checks.

In OSPF, routing protocol packets are only passed between adjacent routers.

### Route summarization

Using route summarization reduces the number of LSAs being sent between routers. OSPF offers two types of route summarization:

- Between areas through an ABR. This method summarizes routes in the area configuration.

```
config area
   edit <area_IPv4_address>
      config range
         edit <id>
            set prefix <xxx.xxx.xxx.xxx> <xxx.xxx.xxx.xxx>
         next
      end
   next
 end
```

- Between an OSPF AS and a non-OSPF network through an ASBR. This method summarizes external routes when you redistribute them.

```
config summary-address
   edit <id>
      set prefix <xxx.xxx.xxx.xxx> <xxx.xxx.xxx.xxx>
   next
end
```

### Graceful restart helper mode

Starting in FortiSwitchOS 6.4.3, the FortiSwitch unit enters the helper (neighbor) mode when a neighboring router sends a grace LSA before it restarts. The FortiSwitch unit keeps the restarting router in the forwarding path for OSPF routing, as long as there are no network topology changes. After the restarting router completes its graceful restart, the FortiSwitch unit exits the helper mode.

This feature is always enabled.

<!-- page 497 -->

### Database overflow protection

When the OSPF link-state database is large, some routers do not have enough resources to store the complete link-state database. To prevent database overflow, you can limit the number of AS-external-LSAs in the link-state database. When the maximum number of AS-external-LSAs is reached, the router deletes all AS-external-LSAs that it originated and stops originating AS-external-LSAs for the specified number of seconds.

By default, this feature is disabled.

Use the following commands to configure database overflow protection:

```
config router ospf
   set database-overflow enable
   set database-overflow-max-external-lsa <0-2147483647>
   set database-overflow-time-to-recover <0-65535>
end
```

### Reference bandwidth

Starting in FortiSwitchOS 8.0.0, you canspecify the open shortest path first (OSPF) reference bandwidth for routed VLAN interfaces (RVIs). When the reference bandwidth divided by the interface bandwidth is less than 1, the OSPF cost is set to 1. Lower interface bandwidths with the same reference bandwidth result in higher OSPF costs. By default, the OSPF reference bandwidth is set to 100 megabits per second. The range of values is 1-4,294,967. The OSPF reference bandwidth supports both IPv4 and IPv6.

The OSPF reference bandwidth value must be identical on all routers within the OSPF domain.

To set the OSPF reference bandwidth for IPv4:

```
config router ospf
   set auto-cost-ref-bandwidth <1-4294967>
end
```

For example:

```
config router ospf
   set auto-cost-ref-bandwidth 5000
end
```

To set the OSPF reference bandwidth for IPv6:

```
config router ospf6
   set auto-cost-ref-bandwidth <1-4294967>
end
```

### Network type

Starting in FortiSwitchOS 8.0.0, you can specify the network type of OSPF interfaces. By default, Ethernet links in OSPF form a broadcast network. Now, you can specify a point-to-point network or a point-to-multipoint network. For a point-to-point network or a point-to-multipoint network, no designated router or backup designated router election occurs, which simplifies OSPF and improves the OSPF performance.

<!-- page 498 -->

To select the network type in IPv4:

```
config router ospf
   config interface
      edit <OSPF_interface_name>
         set network-type {broadcast | point-to-point | point-to-multipoint}
      end
   end
```

To select the network type in IPv6:

```
config router ospf6
   config interface
      edit <OSPF_interface_name>
         set network-type {broadcast | point-to-point | point-to-multipoint}
      end
   end
```

### Configuring OSPF

If you want to use virtual routing and forwarding (VRF) with OSPF, you need to create a VRF instance before configuring OSPF. See Virtual routing and forwarding on page 530.

Using the GUI:

1. Create a switch virtual interface. See Switch virtual interfaces on page 25. 2. Go to Router > Config > OSPF > Settings. a. If you want to use a VRF instance, select it from the VRF dropdown list. b. Select the Enable checkbox. c. Enter a unique 32-bit number in dotted decimal format for the router identifier. NOTE: Without a router identifier, OSPF routing will not work. d. If you are going to advertise default routes within OSPF, configure the default route option and enter the routing metric (cost) for other routing protocols. e. If you want to redistribute non-OSPF routes, select Enabled under Connected, Static, RIP, BGP, or ISIS and then enter the routing metric in the Metric field. f. Select Update. 3. Go to Router > Config > OSPF > Areas, select the VRF instance or None, and then select Add OSPF Area. a. Enter the area IP address. b. Select if the area is a stub area, NSSA, or a regular area. c. Select Add. 4. Go to Router > Config > OSPF > Networks, select the VRF instance or None, and then select Add Network. a. Enter the network identifier. b. Enter the IP address and netmask, separated with a space. Use an IP address that includes the switch virtual interface. c. Select the area that you created. d. Select Add.

<!-- page 499 -->

5. Go to Router > Config > OSPF > Interfaces, select the VRF instance or None, and then select Configure OSPF Interface. a. Select the same type of authentication that you selected for the area. b. If you want static bidirectional forwarding detection, select Enable or Global. c. Enter the maximum transmission unit. d. Enter the cost. e. Enter the number of seconds between Hello packets being sent. f. Enter the number of seconds that a Hello packet is not received before the OSPF router decides that a neighbor has failed. g. Select Add.

Using the CLI:

Configuring OSPF using IPv4 on the FortiSwitch unit includes the following major steps:

1. Entering the OSPF configuration mode on page 499. 2. Setting the router identifier on page 499. Each router must have a unique 32-bit number. NOTE: Without a router identifier, OSPF routing will not work.

3. Creating an area on page 500. You must create at least one area.

4. Configuring the network on page 500. Attach one or more networks to each area.

5. Configuring the OSPF interface on page 500. 6. Redistributing non-OSPF routes on page 501. Advertise these non-OSPF routes within OSPF.

7. Checking the OSPF configuration on page 501.

- You can also configure OSPF using IPv6 with the `config router ospf6` command.

- Starting in FortiSwitchOS 7.0.0, OSPF supports VRF. To create multiple routing tables within the same router, use the `config vrf` command under `config router ospf`.

### Entering the OSPF configuration mode

Enter the OSPF configuration mode to access all of the OSPF configuration commands:

```
# config router ospf
```

### Setting the router identifier

Each router within an area must have a unique 32-bit number. The router identifier is written in dotted decimal format, but it is not an IPv4 address. NOTE: Without a router identifier, OSPF routing will not work.

```
set router-id <router-id>
```

For example:

```
# config router ospf
 (ospf) # set router-id 1.1.1.2
```

<!-- page 500 -->
### Creating an area

You must create at least one area. The area number is written in dotted decimal format (for example, configure area 100 as 0.0.0.100).

```
config area
   edit <area number>
      set shortcut (default | disable | enable)
      set type {nssa | regular | stub}
end
```

For example:

```
(ospf) # config area
(area) # edit 0.0.0.4
(0.0.0.4) # set type nssa
```

### Configuring the network

Use this subcommand to identify the OSPF-enabled interfaces. The prefix length in the interface must be equal or larger than the prefix length in the network statement.

```
config network
   edit <network number>
      set area <area>
      set prefix <network prefix> <mask>
```

For example:

```
(ospf) # config network
(network) # edit 1
(1) # set area 0.0.0.4
(1) # set prefix 10.1.1.0 255.255.255.0
```

### Configuring the OSPF interface

Configure interface-related OSPF settings. Enter a descriptive name for the OSPF interface name.

```
config interface
   edit <OSPF_interface_name>
      set priority <1-255>
```

For example:

```
(ospf) # config interface
(ospf-interface) # edit oi1
(oi1) # set priority 255
```

The following values must match for an adjacency to form:

- area type and number

- interface subnet and mask

- hello interval

- dead interval

<!-- page 501 -->

### Redistributing non-OSPF routes

Redistribute non-OSPF routes (directly connected or static routes) within OSPF:

```
config redistribute {bgp | connected | isis | rip | static}
   set status enable
   set metric <integer>
   set metric-type {1 | 2}
end
```

Add route summarization:

```
config summary-address
   edit <id>
      set prefix <xxx.xxx.xxx.xxx> <xxx.xxx.xxx.xxx>
   next
end
```

For example:

```
(ospf) # config redistribute connected
(connected) # set status enable
(connected) # end
(ospf) # config summary-address
(summary-address) # edit 1
new entry '1' added
(1) # set prefix 10.1.0.0 255.255.0.0
(1) # next
(summary-address) # end
```

### Checking the OSPF configuration

The `get router info ospf` command has options to display different aspects of the OSPF configuration and status. For example:

```
get router info ospf neighbor {<neighbor_ID> | all | detail | detail all | <interface_IP_address>}
get router info ospf database {brief | self-originate | router | network | summary | asbr-summary|
      external | nssa-external | opaque-link | opaque-area | opaque-as | max-age}
```

<!-- page 502 -->
### Example configuration

The following example shows a very simple OSPF network with one area. FortiSwitch 1 has one OSPF interface to FortiSwitch 2:

Configuring system interfaces

These are the same configuration steps as for static routing.

Switch 1

```
config system interface
   edit vlan10-p3
      set ip 30.1.1.1 255.255.255.0
      set allowaccess ping https http ssh telnet
      set vlanid 10
   next
   edit vlan40-p4
      set ip 10.11.101.1 255.255.255.0
      set allowaccess ping https http ssh telnet
      set vlanid 40
end
config switch interface
   edit "port3"
      set native-vlan 10
   next
   edit "port4"
      set native-vlan 40
   next
end
```

Switch 2

```
config system interface
   edit vlan20-p8
      set ip 20.50.1.1 255.255.255.0
      set allowaccess ping https http ssh telnet
      set vlanid 20
   next
   edit vlan40-p4
      set ip 10.11.101.2 255.255.255.0
      set allowaccess ping https http ssh telnet
      set vlanid 40
end
config switch interface
   edit "port8"
      set native-vlan 20
   next
   edit "port4"
      set native-vlan 40
   next
end
```

<!-- page 503 -->
Configuring the OSPF router

Configure OSPF with the following:

1. Set the router ID. 2. Create the area. 3. Create the network (set network prefix and associate with an area). 4. Configure the OSPF interface.

Switch 1

```
config router ospf
   set router-id 10.11.101.1
   config area
      edit 0.0.0.0
      next
   end
   config network
      edit 1
         set area 0.0.0.0
         set prefix 10.11.101.0 255.255.255.0
      next
   end
   config interface
      edit vlan40
         set cost 100
         set priority 100
      next
   end
   config redistribute connected
      set status enable
   end
end
```

<!-- page 504 -->
Switch 2

```
config router ospf
   set router-id 10.11.101.2
   config area
      edit 0.0.0.0
      next
   end
   config network
      edit 1
         set area 0.0.0.0
         set prefix 10.11.101.0 255.255.255.0
      next
   end
   config interface
      edit vlan40
         set cost 100
         set priority 100
      next
   end
   config redistribute connected
      set status enable
   end
end
```

Verifying OSPF neighbors

```
get router info ospf neighbor all
```

Verifying OSPF routes

```
get router info ospf route
```

## RIP

You must have an advanced features license to use RIP routing.

The Routing Information Protocol (RIP) is a distance-vector routing protocol that works best in small networks that have no more than 15 hops. Each router maintains a routing table by sending out its routing updates and by asking neighbors for their routes. RIP is relatively simple to configure on FortiSwitch units but slow to respond to network outages. RIP routing is better than static routing but less scalable than open shortest path first (OSPF) routing.

<!-- page 505 -->

The FortiSwitch unit supports RIP version 1 and RIP version 2:

- RIP version 1 uses classful addressing and broadcasting to send out updates to router neighbors. It does not support different sized subnets or classless inter-domain routing (CIDR) addressing.

- RIP version 2 supports classless routing and subnets of various sizes. Router authentication supports MD5 and authentication keys. Version 2 uses multicasting to reduce network traffic.

RIP uses three timers:

- The update timer determines the interval between routing updates. The default setting is 30 seconds.

- The timeout timer is the maximum time that a route is considered reachable while no updates are received for the route. The default setting is 180 seconds. The timeout timer setting should be at least three times longer than the update timer setting.

- The garbage timer is the is the how long that the FortiSwitch unit advertises a route as being unreachable before deleting the route from the routing table. The default setting is 120 seconds.

You can enable bidirectional forwarding detection (BFD) with RIP. BFD is used to quickly locate hardware failures in the network. Routers running BFD communicate with each other, and, if a timer runs out on a connection, that router is declared to be down. BFD then communicates this information to RIP, and the routing information is updated.

When you configure RIP routing, you can choose the strategy the access list uses to permit or deny IP addresses:

- Prefix—Specify the IP address and bit mask to allow or block.

- Wildcard—Specify the Cisco-style filter to allow or block.

For additional information about RIP routing, see the RIP section of the FortiOS Administration Guide.

### Terminology

Active RIP interface: Each RIP router sends and receives updates by actively communicating with its neighbors.

Metric: RIP uses hop count as the metric for choosing the best route. A hop count of 1 represents a network that is connected directly to the FortiSwitch unit. A hop count of 16 represents a network that cannot be reached.

Passive RIP interface: The RIP router listens to updates from other routers but does not send out updates. A passive RIP interface reduces network traffic.

Prefix list: A more powerful prefix-based filtering mechanism. A prefix is an IP address and netmask.

Split horizon: A way to avoid routing loops.

<!-- page 506 -->

### Configuring RIP routing

Using the GUI and the prefix strategy:

1. Create a switch virtual interface (SVI). See Switch virtual interfaces on page 25. 2. Go to Router > Config > RIP > Settings.

a. Select whether you want to use RIP version 1 or RIP version 2. RIP version 2 is the default. b. If you want to use BFD, select Bidirectional Forwarding Detection. c. If you want to use a default route, select Default Information Originate. d. If you want to change the default timer values, enter the number of seconds in the Update, Timeout, and Garbage fields. e. If you want to redistribute non-RIP routes, select Enable under Connected, Static, OSPF, BGP, or ISIS.

- If you select Enable under Connected, enter the routing metric to use.

- If you select Enable under Static, OSPF, BGP, or ISIS, select Override Metric if you do not want to use the default routing metric and then enter the routing metric to use. f. Enter the default routing metric to use for static routing, OSPF, BGP, and ISIS.

<!-- page 507 -->

3. Go to Router > Config > Access Lists and select Add Access List.

a. Enter an identifier with one or more alphabetic characters. b. Enter an optional description of the access list. c. Select Add. d. Select Config Rules in the row for the access list that you just created.

e. Select Add Rule. f. Enter an identifier (1-65535), select Deny or Permit to specify if the rule will block or allow the specified IP addresses, and enter the prefix. g. If you entered the complete IP address, select the Exact Match checkbox. h. Select Add Rule if you want to add more rules. i. After you have added all of the rules that you want in the access list, select Update to save the rules you added. 4. Go to Router > Config > RIP > Distances and select Add RIP Distance.

a. Enter the distance identifier in the Distance ID field. b. Enter the distance. c. Select the access list that you added in the previous step.

<!-- page 508 -->

d. Enter the IP address and netmask, separated with a space or with a slash. For example, enter `1.2.3.4/5` or `1.2.3.4 248.0.0.0`. e. Select Add. 5. Go to Router > Config > RIP > Networks and select Add Network.

a. Enter a unique value to identify this network configuration. b. Enter an IP address and netmask for your RIP network, separated with a slash, and select Add. For example, enter 172.168.200.0/255.255.255.0. NOTE: Select an IP address for a network that includes all SVIs that you want to use. You can configure multiple network ranges to cover all SVIs that will be using RIP routing. 6. Go to Router > Config > RIP > Interfaces and select Configure RIP for the appropriate interface.

a. If you want to change the RIP version used to send and receive routing updates, select from the Send Version and Receive Version drop-down menus. b. If you do not want to send RIP updates from this interface, select Passive Interface. c. If you want to use authentication, select Text or MD5. NOTE: To use MD5 authentication, you must first configure a key chain. For more details, see Creating a key chain on page 537.

- If you select Text, enter the password to use for authentication in the Password field.

- If you select MD5, you can select which key chain to use if you have more than one configured. d. Select Add.

<!-- page 509 -->

Using the GUI and the wildcard strategy:

1. Create a switch virtual interface (SVI). See Switch virtual interfaces on page 25. 2. Go to Router > Config > RIP > Settings.

a. Select whether you want to use RIP version 1 or RIP version 2. RIP version 2 is the default. b. If you want to use BFD, select Bidirectional Forwarding Detection. c. If you want to use a default route, select Default Information Originate. d. If you want to change the default timer values, enter the number of seconds in the Update, Timeout, and Garbage fields. e. If you want to redistribute non-RIP routes, select Enable under Connected, Static, OSPF, BGP, or ISIS.

- If you select Enable under Connected, enter the routing metric to use.

- If you select Enable under Static, OSPF, BGP, or ISIS, select Override Metric if you do not want to use the default routing metric and then enter the routing metric to use. f. Enter the default routing metric to use for static routing, OSPF, BGP, and ISIS.

<!-- page 510 -->

3. Go to Router > Config > Access Lists and select Add Access List.

a. Enter an identifier with all digits (in the range of 1-99). b. Enter an optional description of the access list. c. Select Add. d. Select Config Rules in the row for the access list that you just created.

e. Select Add Rule. f. Enter an identifier (1-65535), select Deny or Permit to specify if the rule will block or allow the specified IP addresses, and enter the Cisco-style wildcard filter. g. Select Add Rule if you want to add more rules. h. After you have added all of the rules that you want in the access list, select Update to save the rules you added. 4. Go to Router > Config > RIP > Distances and select Add RIP Distance.

a. Enter the distance identifier in the Distance ID field. b. Enter the distance. c. Select the access list that you added in the previous step. d. Enter the IP address and netmask, separated with a space or with a slash. For example, enter `1.2.3.4/5` or `1.2.3.4 248.0.0.0`. e. Select Add.

<!-- page 511 -->

5. Go to Router > Config > RIP > Networks and select Add Network.

a. Enter a unique value to identify this network configuration. b. Enter an IP address and netmask for your RIP network, separated with a slash, and select Add. For example, enter 172.168.200.0/255.255.255.0. NOTE: Select an IP address for a network that includes all SVIs that you want to use. You can configure multiple network ranges to cover all SVIs that will be using RIP routing. 6. Go to Router > Config > RIP > Interfaces and select Configure RIP for the appropriate interface.

a. If you want to change the RIP version used to send and receive routing updates, select from the Send Version and Receive Version drop-down menus. b. If you do not want to send RIP updates from this interface, select Passive Interface. c. If you want to use authentication, select Text or MD5. NOTE: To use MD5 authentication, you must first configure a key chain. For more details, see Creating a key chain on page 537.

- If you select Text, enter the password to use for authentication in the Password field.

- If you select MD5, you can select which key chain to use if you have more than one configured. d. Select Add.

Using the CLI for IPv4 traffic:

```
config router access-list
   edit <access_list_name>
      set comments <comments>
      config rule
         edit <rule_int>
            set action {deny | permit}
            set prefix {<xxx.xxx.xxx.xxx> <xxx.xxx.xxx.xxx> | any}
            set wildcard <IP_address>
            set exact-match {enable | disable}
         end
      end
config router rip
   set bfd {disable | enable}
   set default-information-originate {disable | enable}
   set garbage-timer <5-2147483647 seconds>
   set timeout-timer <5-2147483647 seconds>
   set update-timer <1-32767 seconds>
   set default-metric <1-16>
   config redistribute {bgp | connected | isis | ospf | static}
      set status {disable | enable}
      set metric <0-16>
   end
   config distance
      edit <distance_ID>
         set access-list <access_list_name>
         set distance <1-255>
         set prefix <IPv4_address> <netmask>
      end
    config network
      edit <network identifier>
         set prefix <IPv4_address> <netmask>
      end
   config interface
      edit <interface_name>
         set auth-keychain <key_chain_str>
         set auth-mode {md5 | none |text}
         set auth-string <password_str>
         set receive-version {1 | 2 | both | global}
         set send-version {1 | 2 | both | global}
      end
   end
end
```

<!-- page 512 -->
Using the CLI for IPv6 traffic:

```
config router access-list6
   edit <access_list_name>
      set comments <comments>
      config rule
         edit <rule_int>
            set action {deny | permit}
            set prefix6 {<xxxx:xxxx:xxxx:xxxx:xxxx:xxxx:xxxx:xxxx> | any}
            set exact-match {enable | disable}
         end
      end
config router ripng
   set bfd {disable | enable}
   set default-information-originate {disable | enable}
   set garbage-timer <5-2147483647 seconds>
   set timeout-timer <5-2147483647 seconds>
   set update-timer <1-65535 seconds>
   set default-metric <1-16>
   config redistribute {bgp | connected | isis | ospf6 | static}
      set status {disable | enable}
      set metric <0-16>
   end
   config offset-list
      edit <offset-list_name>
         set access-list6 <access-list_name>
         set direction {in | out}
         set interface {in | out}
         set offset <1-16>
         set status {disable | enable}
      end
   config aggregate-address
      edit <aggregate-address_entry_ID>
         set prefix6 <xxxx:xxxx:xxxx:xxxx:xxxx:xxxx:xxxx:xxxx/xxx>
      end
   config interface
      edit <interface_name>
         set passive {disable | enable}
         set split-horizon-statsus {disable | enable}
         set split-horizon {poisoned |regular}
      end
   end
end
```

<!-- page 513 -->
### Checking the RIP configuration

The `get router info rip` and `get router info6 rip` commands have options to display different aspects of the RIP configuration and status. For example, there are options to display the RIP general information and the RIP database:

```
get router info rip status
get router info6 rip status
get router info rip database
get router info6 rip database
```

<!-- page 514 -->
### Example configuration

The following example shows a very simple RIP network:

### Switch 1: Configure the switch interface

```
config switch interface
   edit "port9"
      set allowed-vlans 35
   next
   edit "port7"
      set allowed-vlans 85
   next
end
```

### Switch 1: Configure the system interface

```
config system interface
   edit "vlan35"
      set ip 170.38.65.1/24
      set allowaccess ping https http ssh snmp telnet
      set vlanid 35
   next
   edit "vlan85"
      set ip 180.1.1.1/24
      set allowaccess ping https http ssh snmp telnet
      set vlanid 85
   next
end
```

<!-- page 515 -->
### Switch 1: Configure the RIP router; add authentication between FortiSwitch 1 and FortiSwitch 2

```
config router rip
    config network
      edit 1
         set prefix 170.38.65.0/24
      next
      edit 2
         set prefix 180.1.1.0/24
      next
   end
   config interface
      edit "vlan35"
         set auth-mode text
         set auth-string simplepw1
      next
   end
end
```

### Switch 1: Add a static route and redistribute it

```
config router static
   edit 1
      set dst 39.3.2.0 255.255.255.0
      set gateway 180.1.1.2
      set status enable
   next
end
config router rip
   config redistribute "static"
      set status enable
   next
end
```

### Switch 2: Configure the switch interface

```
config switch interface
   edit "port10"
      set allowed-vlans 35
   next
   edit "port25"
      set allowed-vlans 70
   next
end
```

### Switch 2: Configure the system interface

```
config system interface
   edit "vlan35"
      set ip 170.38.65.2/24
      set allowaccess ping https http ssh snmp telnet
      set vlanid 35
   next
   edit "vlan70"
      set ip 128.8.2.1/16
      set allowaccess ping https http ssh snmp telnet
      set vlanid 70
   next
end
```

<!-- page 516 -->
### Switch 2: Configure the RIP router; add authentication between FortiSwitch 1 and FortiSwitch 2

```
config router rip
   config network
      edit 1
         set prefix 170.38.65.0/24
      next
      edit 2
         set prefix 128.8.0.0/16
      next
   end
   config interface
      edit "vlan35"
         set auth-mode text
         set auth-string simplepw1
      next
   end
end
```

### Switch 2: Add a connected route and redistribute it

```
config switch interface
   edit "port6"
      set allowed-vlans 25
   next
end
config system interface
   edit "vlan25"
      set ip 100.20.40.1/24
      set allowaccess ping https http ssh snmp telnet
      set vlanid 25
   next
end
config router rip
   config redistribute "connected"
      set status enable
   next
end
```

<!-- page 517 -->
## Multicast

A FortiSwitch unit can operate as a Protocol Independent Multicast (PIM) version-2 router. FortiSwitchOS supports PIM source-specific multicast (SSM) and version 3 of Internet Group Management Protocol (IGMP).

You can configure a FortiSwitch unit to support PIM using the `config router multicast` CLI command. When PIM is enabled, the FortiSwitch unit allocates memory to manage mapping information. The FortiSwitch unit communicates with neighboring PIM routers to acquire mapping information and, if required, processes the multicast traffic associated with specific multicast groups.

NOTE:

- You must have an advanced features license to use PIM routing.

- This feature is supported only on the SVI.

- Access lists, prefix lists, and route maps are not supported.

- Bidirectional forwarding detection (BFD) is not supported.

- You cannot use PIM and the IGMP querier at the same time on the same switch virtual interface.

- PIM and IGMP snooping work independently.

- IPv6 is not supported.

- IGMP version-3 explicit membership tracking is not supported.

- SSM mapping is not supported.

- The multicast routing information base (MRIB) is not supported.

- The PIM management information base (MIB) is not supported.

- Starting in FortiSwitchOS 7.2.0, PIM is supported on RVIs.

### Configuring PIM

A PIM domain is a logical area comprising a number of contiguous networks. The domain contains at least one Boot Strap Router (BSR) and a number of Rendezvous Points (RPs) and Designated Routers (DRs). An RP represents the root of a non-source-specific distribution tree to a multicast group.

To configure a PIM domain:

1. Determine the appropriate paths for multicast packets. 2. Make a note of the interfaces that will be PIM enabled. These interfaces can run a unicast routing protocol. 3. Enable PIM version 2 on all participating routers between the source and receivers. Use the `config router` `multicast` command to set global operating parameters. See Enabling PIM on page 517. 4. If required, adjust the default settings of PIM-enabled interface(s). See Configuring a PIM-enabled interface on page 518.

### Enabling PIM

Using the GUI:

1. Go to Router > Config > Multicast > Settings. 2. Select the Enable Multicast checkbox. 3. Click Update.

<!-- page 518 -->

Using the CLI:

```
config router multicast
   set multicast-routing enable
end
```

### Creating a multicast flow

Starting in FortiSwitchOS 7.0.2, you can specify a range of multicast group addresses (IPv4) when configuring a PIM multicast flow in the CLI. Setting `group-addr-end` is optional, and the range must not overlap other defined ranges.

Using the GUI:

1. Go to Router > Config > Multicast > Flows. 2. Select Add Multicast Flow. 3. In the Name field, enter the name of the multicast flow. 4. In the Comments field, enter an optional description of the multicast flow. 5. Click +. 6. In the ID field, enter a number between 1 and 4294967295 to identify the multicast-flow entry. 7. In the Group Address field, enter the multicast group IPv4 address. 8. In the Source Address field, enter an IPv4 address for the multicast source. 9. Click Add.

Using the CLI:

```
config router multicast-flow
   edit <name>
      set comments <string>
      config flows
         edit <muliticast-flow_entry_identifier>
            set group-addr <224-239.xxx.xxx.xxx>
            set group-addr-end <224-239.xxx.xxx.xxx>
            set source-addr <IP_address>
         end
      end
```

### Configuring a PIM-enabled interface

Using the GUI:

1. Go to Router > Config > Multicast > Interfaces. 2. Select Configure for one of the PIM-enabled interfaces. 3. In the Multicast Flow dropdown list, select a multicast flow. To create a multicast flow, see Creating a multicast flow on page 518. 4. In the Hello Interval (Seconds) field, enter the number of seconds that the FortiSwitch unit waits between sending hello messages to neighboring PIM routers. 5. In the Designated Router Priority field, enter a priority to the FortiSwitch unit Designated Router (DR) candidacy. The value is compared to that of other DR interfaces connected to the same network segment, and the router having the highest DR priority is selected to be the DR. If two DR priority values are the same, the interface having the highest IP address is selected. 6. In the Response Time (Seconds) field, enter the number of seconds between queries to IGMP hosts.

<!-- page 519 -->

7. In the Interval (Seconds) field, enter the maximum number of seconds to wait for an IGMP query response. 8. Click Add.

Using the CLI:

```
config router multicast
   config interface
      edit {interface_name | internal | mgmt}
         set pim-mode ssm-mode
         set multicast-flow <string>
         set hello-interval <1-180 seconds>
         set dr-priority <1-4294967295>
         config igmp
            set query-max-response-time <1-25 seconds>
            set query-interval <1-1800 seconds>
      next
   end
```

### Checking the PIM configuration

Use the following commands to check your PIM configuration:

```
get router info multicast config
get router info multicast igmp {groups | sources | interface <interface_name> | join}
get router info multicast pim {neighbour | interface <interface_name>}
```

## Access lists

An access list is a list of IP addresses and the action to take for each one. Access lists provide basic route and network filtering. You can use the GUI or CLI to create an access list.

Using the GUI:

1. Go to Router > Config > Access Lists and select Add Access List.

2. Enter an identifier with one or more alphabetic characters. 3. Enter an optional description of the access list. 4. Select Add. 5. Select Config Rules in the row for the access list that you just created.

<!-- page 520 -->

6. Select Add Rule. 7. Enter an identifier (1-65535), select Deny or Permit to specify if the rule will block or allow the specified IP addresses, and enter the prefix. 8. If you entered the complete IP address, select the Exact Match checkbox. 9. Select Add Rule if you want to add more rules. 10. After you have added all of the rules that you want in the access list, select Update to save the rules you added.

Using the CLI for IPv4 traffic:

```
config router access-list
   edit <access_list_name>
      set comments <comments>
      config rule
         edit <rule_int>
            set action {deny | permit}
            set prefix {<xxx.xxx.xxx.xxx> <xxx.xxx.xxx.xxx> | any}
            set wildcard <IP_address>
            set exact-match {enable | disable}
         end
      end
```

Using the CLI for IPv6 traffic:

```
config router access-list6
   edit <access_list_name>
      set comments <comments>
      config rule
         edit <rule_int>
            set action {deny | permit}
            set prefix6 {<xxxx:xxxx:xxxx:xxxx:xxxx:xxxx:xxxx:xxxx> | any}
            set exact-match {enable | disable}
         end
      end
```

<!-- page 521 -->
## Static and IPv6 static routing

For static routes in standalone, MCLAG, or layer-3 MCLAG network topologies, Fortinet recommends using a link monitor or BFD to detect whether the gateway is available.

This section covers the following topics:

- Remote access to the management port on page 521

- Equal cost multi-path (ECMP) routing on page 523

### Remote access to the management port

To provide remote access to the management port, configure an IPv4 or IPv6 static route. Set the gateway address to the IPv4 or IPv6 address of the router.

Using the GUI for an IPv4 static route:

1. Go to Router > Config > Static and click Add Route.

2. In the ID field, enter an identifier. This is a unique number to identify the static route. 3. Select the Status checkbox if it is not selected. 4. In the Device dropdown list, select mgmt. 5. In the Gateway field, enter the gateway router IPv4 address. 6. Click Add.

Using the CLI for an IPv4 static route:

```
config router static
   edit 1
      set device mgmt
      set gateway <router IPv4 address>
      set status enable
   next
end
```

<!-- page 522 -->
Using the GUI for an IPv6 static route:

1. Go to Router > Config > IPv6 Static and click Add Route.

2. In the Seq Num field, enter an identifier. This is a unique number to identify the static route. 3. Select the Enabled checkbox if it is not selected. 4. In the Device dropdown list, select mgmt. 5. In the Gateway field, enter the gateway router IPv6 address. 6. Click Add.

Using the CLI for an IPv6 static route:

```
config router static6
   edit 1
      set device mgmt
      set gateway <router IPv6 address>
      set status enable
   next
end
```

<!-- page 523 -->
### Equal cost multi-path (ECMP) routing

ECMP is a forwarding mechanism that enables load-sharing of traffic to multiple paths of equal cost. An ECMP set is formed when the routing table contains multiple next-hop address for the same destination with equal cost. Routes of equal cost have the same preference and metric value. If there is an ECMP set for an active route, the switch uses a hash algorithm to choose one of the next-hop addresses. As input to the hash, the switch uses one or more of the following fields in the packet to be routed:

- Source IP

- Destination IP

- Input port

### Configuring ECMP

The switch automatically uses ECMP to choose between equal-cost routes.

This configuration value is system-wide. The source IP address is the default value.

NOTE:

- There is a maximum of eight alternative paths (that is, ECMP paths).

- When you configure a static route with a gateway, the gateway must be in the same IP subnet as the device. Also, the destination subnet cannot match any of device IP subnets in the switch.

- When you configure a static route without a gateway, the destination subnet must be in the same IP subnet as the device.

Using the CLI:

```
config system settings
   set ip-ecmp-mode [ source-ip-based ] [ dst-ip-based ] [ port-based ]
end
```

### Example ECMP configuration

The following is an example CLI configuration for ECMP forwarding.

In this configuration, ports 2 and 6 are routed ports. Interfaces I-RED and I-GREEN are routed VLAN interfaces. The remaining ports in the switch are normal layer-2 ports.

<!-- page 524 -->

1. Configure native VLANs for ports 2, 6, and 9. Also configure the “internal” interface to allow native VLANs for ports 2, 6, and 9:

```
config switch interface
   edit port2
      set native-vlan 10
   edit port6
      set native-vlan 20
   edit port9
      set native-vlan 30
   edit internal
      set allowed-vlans 10,20,30
   end
```

2. Configure the system interfaces:

```
config system interface
   edit "internal"
      set type physical
   next
      edit "i-blue"
         set ip 1.1.1.1 255.255.255.0
         set allowaccess ping https http ssh snmp telnet
         set vlanid 10
         set interface internal
   next
      edit "i-red"
         set ip 172.16.11.1 255.255.255.0
         set allowaccess ping ssh telnet
         set vlanid 20
         set interface internal
   next
      edit "i-green"
         set ip 172.168.13.1 255.255.255.0
         set allowaccess ping https http ssh snmp telnet
         set vlanid 30
         set interface internal
   next
end
```

3. Configure static routes. This code configures multiple next-hop gateways for the same network:

```
config router static
   edit 1
      set device "mgmt"
      set gateway 10.105.0.1
      set status enable
   next
   edit 2
      set device “i-red"
      set dst 8.8.8.0/24
      set gateway 172.16.11.2
      set status enable
   next
   edit 3
      set device "i-green"
      set dst 8.8.8.0/24
      set gateway 172.168.13.2
      set status enable
   next
```

<!-- page 525 -->
### Viewing ECMP configuration

Display the status of the ECMP configuration using following command:

```
show system interface [ <system interface name> ]
```

## Link probes

This section covers the following topics:

- Link monitor on page 525

- Bidirectional forwarding detection on page 528

### Link monitor

You can create a probe to monitor the link to a server. The FortiSwitch unit sends periodic ping messages to test that the server is available. You can use both IPv4 and IPv6 addresses.

Starting in FortiSwitchOS 7.4.3, you can specify multiple servers for the link probe.

The link monitor configuration in the GUI and CLI was changed in FortiSwitchOS 7.4.2:

- You must now set the server IP address when you create a link monitor. This option supports remote peer monitoring.

- Ping is now the default protocol when using IPv4 addresses, instead of Address Resolution Protocol (ARP).

When you upgrade to FortiSwitchOS 7.4.2, a link monitor’s gateway IP address is moved to the server IP address. The link monitor protocol does not change.

- The gateway IP address (IPv4 and IPv6) is no longer mandatory. The gateway and interface are still required for the link monitor to modify the static routing table when a failure is detected. If the server and interface are configured but not the gateway IP address, the link monitor tries to automatically derive the gateway IP address from the static routing table.

The link monitor will only update static routes if the `set device` command under `config router static` is set.

### Configuring the link probe

The link monitor is supported only in the default virtual routing and forwarding (VRF) instance.

<!-- page 526 -->

Using the GUI:

1. Go to Router > Config > Link Probes.

2. Click Add Probe to create a new probe.

3. In the Name field, enter a name for the new probe. 4. By default, the Enabled checkbox is selected. If you do not want the probe to be active, clear the Enabled checkbox. 5. In the Address Mode dropdown list, select whether the address mode is IPv4 or IPv6. 6. In the Source Interface dropdown list, select the source interface. 7. For the Server, click + and then enter the IP address or host name of the server. To add another server, click + again.

8. For the Protocol, select the PING checkbox, ARP checkbox, or both. By default, the PING checkbox is selected.

9. In the Gateway IP field, enter an IP address for the Gateway IP. The gateway IP address is not mandatory, but it must be different from the source interface.

<!-- page 527 -->

10. In the Source IP field, enter the source IP address. 11. By default, the Update Static Route checkbox is selected, but you can clear the checkbox if you do not want the static route updated. 12. In the Detection Interval (Seconds) field, enter the detection interval. 13. In the Detection Timeout (Seconds) field, enter the detection timeout. 14. In the Retries Before Down field, enter the number of retry attempts before the server is brought down. 15. In the Retries Before Up field, enter the number of retry attempts before bringing the server up. 16. Click Add to create the probe.

Using the CLI:

```
config system link-monitor
   edit <link monitor name>
      set addr-mode {ipv4 | ipv6}
      set srcintf <string>
      set server <IP_address1>, <IP_address2>, ...
      set protocol {arp | ping}
      set gateway-ip <IPv4 address>
      set gateway-ip6 <IPv6 address>
      set source-ip <IPv4 address>
      set source-ip6 <IPv6 address>
      set interval <integer>
      set timeout <integer>
      set failtime <integer>
      set recoverytime <integer>
      set update-static-route {enable | disable}
      set status {enable | disable}
   next
end
```

| Variable | Description | Default |
|---|---|---|
| <link monitor name> | Enter the link monitor name. | No default |
| addr-mode {ipv4 \| ipv6} | Select whether to use IPv4 or IPv6 addresses. The default is IPv4 addresses. | ipv4 |
| srcintf <string> | Interface where the monitor traffic is sent. | No default |
| server <IP_ address1>, <IP_ address2>, ... | The IP address(es) of the server(s). Use a comma to separate multiple IP addresses. | No default |
| protocol {arp \| ping} | Protocols used to detect the server. Select ARP or ping. | ping |
| gateway-ip <IPv4 address> | Gateway IPv4 address used to PING the server. This option is available only when `addr-mode` is set to `ipv4`. | 0.0.0.0 |
| Variable | Description | Default |
| gateway-ip6 <IPv6 address> | Gateway IPv6 address used to PING the server. This option is available only when `addr-mode` is set to `ipv6`. | :: |
| source-ip <IPv4 address> | Source IPv4 address used in packet to the server. This option is available only when `addr-mode` is set to `ipv4`. | 0.0.0.0 |
| source-ip6 <IPv6 address> | Source IPv6 address used in packet to the server. This option is available only when `addr-mode` is set to `ipv6`. | :: |
| interval <integer> | Detection interval in seconds. The range is 1-3600. | 5 |
| timeout <integer> | Detect request timeout in seconds. The range is 1-255. | 1 |
| failtime <integer> | Number of retry attempts before bringing the server down. The range is 1-10. | 5 |
| recoverytime <integer> | Number of retry attempts before bringing the server up. The range is 1- 10. | 5 |
| update-static- route {enable \| disable} | Enable or disable whether the static route is updated. The default is enabled. | enable |
| status {enable \| disable} | Enable or disable link monitor administrative status. The default is enabled. | enable |

<!-- page 528 -->

### Viewing the link monitor

To display the list of link probes:

Go to Router > Config > Link Probes or enter `get system link-monitor`.

To view the link monitor:

Go to System > Link Monitor or enter `diagnose sys link-monitor status all`.

### Bidirectional forwarding detection

FortiSwitchOS v3.4.2 and later supports static bidirectional forwarding detection (BFD), a point-to-point protocol to detect faults in the datapath between the endpoints of an IETF-defined tunnel (such as IP, IP-in-IP, GRE, and MPLS LSP/PW).

BFD defines demand mode and asynchronous mode operation. The FortiSwitch unit supports asynchronous mode. In this mode, the systems periodically send BFD control packets to one another, and if a number of those packets in a row are not received by the other system, the session is declared to be down.

<!-- page 529 -->

BFD packets are transported using UDP/IP encapsulation and BFD control packets are identified using well-known UDP destination port 3784 (NOTE: BFD echo packets are identified using 3785).

BFD packets are not visible to the intermediate nodes and are generated and processed by the tunnel end systems only.

### Configuring BFD

Use the following steps to configure BFD:

1. Configure the following values in the system interface:

- Enable BFD: Set to enable or set to global to inherit the global configuration value.

- Desired min TX interval: This is the minimum interval that the local system would like to use between transmission of BFD control packets. Value range is 200 ms – 30,000 ms. Default value is 250.

- Required min RX interval: This is the minimum interval that the local system can support between receipt of BFD control packets. If you set this value to zero, the remote system will not transmit BFD control packets. The value range is 200 ms – 30000 ms. The default value is 250.

- Detect multi: This is the detection time multiplier. The negotiated transmit interval multiplied by this value is the Detection Time for the receiving system. The value range is 1 – 20. The default is 3. 2. Enable BFD in the static router configuration.

Using the CLI:

```
config system interface
   edit <system interface name>
      set bfd {enable| disable | global}
      set bfd–desired-min-tx <number of ms>
       set bfd-required-min-rx <number of ms>
      set bfd-detect-multi [1…20]
next
config router static
   edit 1
      set bfd enable
      set status enable
```

### Viewing the BFD configuration

Using the GUI:

Go to Router > Monitor > BFD Neighbor.

Using the CLI:

To display the status of BFD sessions:

```
get router info bfd neighbor [ <IP address of neighbor>]
  OurAddr
                 NeighAddr
                                 LD/RD
                                         State
                                                 Int
  192.168.15.2
                 192.168.15.1
                                 1/4
                                         UP
                                                 vlan2000
  192.168.16.2
                 192.168.16.1
                                 2/2
                                         UP
                                                 vlan2001
```

To filter the command output:

```
get router info bfd neighbor [<BFD_local_IPv4_address>] [<BFD_peer_interface>]
```

<!-- page 530 -->
## Virtual routing and forwarding

You must have an advanced features license to use virtual routing and forwarding (VRF).

You can use the VRF feature to create multiple routing tables within the same router.

Use the following steps to configure VRF:

1. Creating a VRF instance on page 530 2. Assigning the VRF instance to an SVI on page 531 3. Assigning the VRF instance to a static route on page 531 4. Checking the VRF configuration on page 532

Starting in FortiSwitchOS 7.0.0, OSPF supports VRF. To use VRF with OSPF, create a VRF instance and then use the same VRF identifier in the `config vrf` commands under `config router ospf`.

Starting in FortiSwitchOS 7.2.1, you can configure port-based VRF for an RVI.

This feature is supported only on the switch virtual interface (SVI).

### Creating a VRF instance

You create a VRF instance by assigning a name and an identifier.

- The VRF name cannot match any SVI name.

- The VRF identifier is a number in the range of 1-1023, except for 252, 253, 254, and 255. You cannot assign the same VRF identifier to more than one VRF instance. After the VRF instance is created, the VRF identifier cannot be changed.

Using the GUI:

1. Go to Router > Config > VRF.

2. Click Add VRF.

3. In the Name field, enter a name for your VRF instance.

4. In the VRFID field, enter a VRF identifier.

5. Click Add.

Using the CLI:

```
config router vrf
      edit <string>
         set vrfid <VRF_ID>
      end
```

<!-- page 531 -->
For example:

```
config router vrf
   edit vrfv4
      set vrfid 1
   next
   edit vrfv6
      set vrfid 2
   next
end
```

### Assigning the VRF instance to an SVI

You assign the VRF instance to an SVI when you create the SVI. After the SVI is created, the VRF instance cannot be changed or unset.

You can assign the same VRF instance to more than one SVI. The VRF instance cannot be assigned to an internal SVI.

Using the GUI:

1. Go to System > Network > Interface > VLAN.

2. Click Add VLAN.

3. From the VRF dropdown list, select the VRF instance.

4. Configure the other fields as required.

5. Click Add.

Using the CLI:

```
config system interface
   edit <interface_name>
      set vrf <string>
   end
```

For example:

```
config system interface
   edit v40
      set vlanid 40
      set vrf vrfv4
   next
   edit v50
      set vlanid 50
      set vrf vrfv4
   next
end
```

### Assigning the VRF instance to a static route

You assign the VRF instance to an IPv4 or IPv6 static route when you create the static route. After the static route is created, the VRF instance cannot be changed or unset.

You can assign the same VRF instance to more than one static route.

<!-- page 532 -->

Using the GUI:

1. Go to Router > Config > Static or Router > Config > IPv6 Static.

2. Click Add Route.

3. From the VRF dropdown list, select the VRF instance.

4. Configure the other fields as required.

5. Click Add.

Using the CLI:

```
config router static
   edit <seq-num>
      set vrf <string>
   end
config router static6
   edit <seq-num>
      set vrf <string>
   end
```

For example:

```
config router static
   edit 1
      set device mgmt
      set gateway 192.168.0.10
      set status enable
      set vrf vrfv4
   end
config router static6
   edit 2
      set dst 5555::/64
      set gateway 4000::2
      set status enable
      set vrf vrfv6
   end
```

### Checking the VRF configuration

Using the GUI:

Go to Router > Config > Static, Router > Config > IPv6 Static, or System > Network > Interface > VLAN.

Using the CLI:

- `get router info routing-table vrf <VRF_name>`

- `get router info6 routing-table vrf <VRF_name>`

<!-- page 533 -->

## Policy-based routing

You must have an advanced features license to use policy-based routing.

Policy-based routing (PBR) allows users to define the next hop for packets based on the packetʼs source or destination IP addresses. You can specify the virtual routing and forwarding (VRF) instance that the next hop belongs to or the default VRF instance is used. You can assign the next hop to a next-hop group to use equal-cost multi-path (ECMP) routing.

Starting in FortiSwitchOS 7.2.3, you can use the GUI to configure policy-based routing.

To see which models support this feature, refer to the FortiSwitch feature matrix.

### Configuring policy-based routing

Using the GUI:

1. Go to Router > Config > Policy > Next Hop Groups to configure the next-hop group using ECMP routing.

a. Click Add Next Hop Group.

b. In the Name field, enter the name of the VRF instance.

c. To configure the next hop, click +.

d. In the IP field, enter the IPv4 address of the next hop.

e. From the VRF dropdown list, select the VRF instance.

f. Click Add to save the next-hop group.

2. Go to Router > Config > Policy > PBR Maps to configure the PBR map.

a. Click Add PBR Map.

b. In the Name field, enter the name of the PBR map.

c. In the Comments field, enter a description of the PBR map.

d. To configure the PBR rule, click +.

e. In the Source field, enter the source IPv4 address and mask.

f. In the Destination field, enter the destination IPv4 address and mask.

g. In the IP field, enter the IPv4 address of the next hop.

h. From the VRF dropdown list, select the VRF instance that the next-hop address belongs to. If you do not select a VRF instance, the default VRF is used.

i. From the Group dropdown list, select a next-hop group. This setting is used for ECMP.

j. Click Add to save the PBR map.

3. Go to Router > Config > Policy > Interfaces.

a. To configure the interface, click +.

b. From the Name dropdown list, select the interface to configure.

<!-- page 534 -->

c. From the PBR Map Name dropdown list, select the PBR map.

d. Click Update to save your changes.

Using the CLI:

```
config router policy
   config nexthop-group
      edit <name_of_next-hop_group>
         config nexthop
            edit <configuration_identifier>
              set nexthop-ip <IPv4_address>
              set nexthop-vrf-name <VRF_name>
            next
         end
      next
   end
   config pbr-map
      edit <PBR_map_name>
         set comments <string>
         config rule
            edit <rule_sequence_number>
              set src <IPv4_address_mask>
              set dst <IPv4_address_mask>
              set nexthop-ip <IPv4_address>
              set nexthop-vrf-name <VRF_name>
              set nexthop-group name <next-hop_group_name>
            next
         end
      next
   end
   config interface
      edit <interface_name>
         set pbr-map-name <PBR_policy_map_name>
      next
   end
end
```

| Variable | Description |
|---|---|

| config nexthop- group | Configure the next-hop group using ECMP routing. |
|---|---|

| <name_of_next- hop_group> | Enter the name of the next-hop group. | No default |
|---|---|---|

| config nexthop | Configure the next hop. |
|---|---|

| <configuration_ identifier> | Enter the configuration identifier. | No default |
|---|---|---|
| nexthop-ip <IPv4_ address> | Enter the IPv4 address of the next hop. | 0.0.0.0 |
| nexthop-vrf-name <VRF_name> | Enter the VRF instance name. | No default |

<!-- page 535 -->

| Variable | Description |
|---|---|

| config pbr-map | Configure the PBR map. |
|---|---|

| <PBR_map_ name> | Enter the name of the PBR map. | No default |
|---|---|---|
| comments <string> | Enter a descriptive comment. | No default |

| config rule | Configure the PBR rule. |
|---|---|

| <rule_sequence_ number> | Enter a rule identifier. The range of values is 1-10000. | No default |
|---|---|---|
| src <IPv4_ address_mask> | Enter the source IPv4 address and mask. | 0.0.0.0 0.0.0.0 |
| dst <IPv4_ address_mask> | Enter the destination IPv4 address and mask. | 0.0.0.0 0.0.0.0 |
| nexthop-ip <IPv4_ address> | Enter the IPv4 address of the next hop. | 0.0.0.0 |
| nexthop-vrf-name <VRF_name> | Enter the name of the VRF instance that the next-hop address belongs to. If the name is not specified, the default VRF is used. | No default |
| nexthop-group name <next-hop_ group_name> | Enter the next-hop group name. This setting is used for ECMP. | No default |

| config interface | Configure the interface. |
|---|---|

| <interface_name> | Enter the name of the interface to configure. | No default |
|---|---|---|
| pbr-map-name <PBR_map_ name> | Enter the name of the PBR map. The PBR map is created with the `config pbr-` `map` command. | No default |

### Example

This example creates the “pbrmap1” policy for vlan10, which is an ingress switch virtual interface (SVI). The policy has three rules:

- Rule 1 finds packets with a source address of 22.1.1.0/24 and forwards them to the next hop, 12.1.1.2, which belongs to the default VRF instance.

- Rule 2 finds packets with a destination address of 33.1.1.0/24 and forwards them to the ECMP route with the two next-hop IP addresses in the next-hop group . Both next hops belong to the default VRF instance.

- Rule 3 finds packets with a destination address of 11.1.1.0/24 and forwards them to the next hop, 13.1.1.2, which belongs to the “vrfv4” VRF instance.

```
config router policy
   config nexthop-group
      edit "nhgroup1"
         config nexthop
            edit 1
              set nexthop-ip 12.1.1.4
            next
            edit 2
              set nexthop-ip 12.1.1.5
            next
         end
      next
   end
   config pbr-map
      edit "pbrmap1"
         config rule
            edit 1
              set src 22.1.1.0 255.255.255.0
              set nexthop-ip 12.1.1.2
            next
            edit 2
              set dst 33.1.1.0 255.255.255.0
              set nexthop-group-name "nhgroup1"
            next
            edit 3
              set src 11.1.1.0 255.255.255.0
              set nexthop-ip 13.1.1.2
              set nexthop-vrf-name "vrfv4"
            next
         end
      next
   end
   config interface
      edit "vlan10"
         set pbr-map-name "pbrmap1"
      next
   end
end
```

<!-- page 536 -->
### Checking the PBR configuration

Use the following command to get information about the specified PBR rule. If the PBR rule is not specified , all rules are returned.

```
get router info pbr map ["<map-name> <sequence-number> <interface-name>"]
```

For example:

```
get router info pbr map "pbrmap1 1 vlan10"
```

To get information about the PBR next-hop group:

```
get router info pbr nexthop-group
```

## Key chains

You can create, edit, or delete key chains in the GUI and CLI.

<!-- page 537 -->

A key chain is a list of one or more authentication keys including its lifetime, which is how long each key is valid. Key chains are used for MD5 authentication for Routing Information Protocol (RIP) or Intermediate System to Intermediate System Protocol (IS-IS) routing.

### Creating a key chain

You must create a key chain first before you can use MD5 authentication with RIP version 2 or IS-IS routing.

Using the GUI:

1. Go to Router > Config > Key Chains.

2. Click Add Key Chain.

3. In the Name field, enter a name for the new key chain.

4. Under Keys, click +.

5. In the ID column, enter an identifier for the new key chain.

6. In the Accept Lifetime column, click to select the range of dates that the received authentication key is valid.

7. In the Send Lifetime column, click to select the range of dates that the sent authentication key is valid.

8. In the Key String column, enter a password string for the key.

9. Click Add.

The new key chain is listed on the Key Chains page.

Using the CLI:

```
config router key-chain
   edit <key_chain_name>
      config key
         edit <key_chain_int>
            set key-string <key_str>
            set accept-lifetime <START> <END>
            set send-lifetime <START> <END>
         next
      end
   next
end
```

<!-- page 538 -->
For example:

```
config router key-chain
   edit "newkeychain"
      config key
         edit 1
            set accept-lifetime 12:00:00 09 01 2023 12:00:00 09 01 2024
            set key-string "keychain1"
            set send-lifetime 12:00:00 09 01 2025 12:00:00 09 01 2026
         next
      end
   next
end
```

### Editing a key chain

1. Go to Router > Config > Key Chains.

2. In the row of the key chain that you want to change, click Edit.

3. When you are finished making your changes, click Update.

### Deleting a key chain

1. Go to Router > Config > Key Chains.

2. Select a key chain.

3. Click Delete.

4. In the Confirm Key Chain Deletion dialog, click Delete.

<!-- page 539 -->
