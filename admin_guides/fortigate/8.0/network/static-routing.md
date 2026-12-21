---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Network"
title: "Static routing"
pages: [644, 675]
---

# Static routing

<!-- page 644 -->

Static routing is one of the foundations of firewall configuration. It is a form of routing in which a device uses manually-configured routes. In the most basic setup, a firewall will have a default route to its gateway to provide network access. In a more complex setup with dynamic routing, ADVPN, or SD-WAN involved, you would still likely find static routes being deployed.

This section explores concepts in using static routing and provides examples in common use cases:

- Routing concepts on page 644

- Policy routes on page 659

- Equal cost multi-path on page 665

- Dual internet connections on page 669

The following topics include additional information about static routes:

- Deploying the Security Fabric on page 5012

- Security Fabric over IPsec VPN on page 5034

- Routing on page 1168

- IPsec VPN in an HA environment on page 3605

- IPsec VPN to Azure with virtual network gateway on page 3349

- FortiGate as dialup client on page 3369

- ADVPN with BGP as the routing protocol on page 3652

- ADVPN with OSPF as the routing protocol on page 3663

- ADVPN with RIP as the routing protocol on page 3672

- Basic site-to-site VPN with pre-shared key on page 3264

- Basic site-to-site VPN with digital certificate on page 3273

- Site-to-site VPN with overlapping subnets on page 3285

- Tunneled Internet browsing on page 3298

- Multiple concurrent SDN connectors on page 5275

- Packet distribution and redundancy for aggregate IPsec tunnels on page 3612

- Using BGP tags with SD-WAN rules on page 1657

## Routing concepts

This section contains the following topics:

<!-- page 645 -->

- Default route on page 645

- Adding or editing a static route on page 645

- Configuring FQDNs as a destination address in static routes on page 646

- Routing table on page 647

- Viewing the routing database on page 649

- Kernel routing table on page 650

- Route look-up on page 652

- Blackhole routes on page 652

- Reverse path look-up on page 653

- Asymmetric routing on page 654

- Routing changes on page 656

- Static route tags on page 657

- Defining a preferred source IP for local-out egress interfaces on page 658

### Default route

The default route has a destination of `0.0.0.0/0.0.0.0`, representing the least specific route in the routing table. It is a catch all route in the routing table when traffic cannot match a more specific route. Typically this is configured with a static route with an administrative distance of `10`. In most instances, you will configure the next hop interface and the gateway address pointing to your next hop. If your FortiGate is sitting at the edge of the network, your next hop will be your ISP gateway. This provides internet access for your network.

Sometimes the default route is configured through DHCP. On some entry-level models, the WAN interface is preconfigured in DHCP mode. Once the WAN interface is plugged into the network modem, it will receive an IP address, default gateway, and DNS server. FortiGate will add this default route to the routing table with a distance of `5`, by default. This will take precedence over any default static route with a distance of `10`. Therefore, take caution when you are configuring an interface in DHCP mode, where *Retrieve default gateway from server* is enabled. You may disable it and/or change the distance from the *Network > Interfaces* page when you edit an interface.

### Adding or editing a static route

**To add a static route using the GUI:**

**1.** Go to *Network > Static Routes* and click *Create New*. **2.** Enter the following information:

| **Destination** | • Subnet Enter the destination IP address and netmask. A value of 0.0.0.0/0.0.0.0 creates a default route. • Named Address Select an address or address group object. Only addresses with static route configuration enabled will appear on the list. This means a geography type address cannot be used. • Internet Service |
|---|---|

<!-- page 646 -->

|  | Select an Internet Service. These are known IP addresses of popular services across the Internet. |
|---|---|
| **Interface** | Select the name of the interface that the static route will connect through. |
| **Gateway Address** | Enter the gateway IP address. If a DHCP/PPPoE interface is selected, select *Dynamic* to automatically retrieve the interface's dynamic gateway, or select *Specify* to manually enter the gateway IP address. If an IPsec VPN interface or SD-WAN creating a blackhole route is selected, the gateway cannot be specified. |
| **Administrative Distance** | Enter the distance value, which will affect which routes are selected first by different protocols for route management or load balancing. The default is 10. |
| **Advanced Options** | Optionally, expand *Advanced Options* and enter a *Priority*. When two routes have an equal distance, the route with a lower priority number will take precedence. The default is 1. |

**3.** Click *OK*.

### Configuring FQDNs as a destination address in static routes

You can configure FQDN firewall addresses as destination addresses in a static route, using either the GUI or the CLI.

In the GUI, to add an FQDN firewall address to a static route in the firewall address configuration, enable the *Static Route Configuration* option. Then, when you configure the static route, set *Destination* to *Named* *Address*.

**To configure an FQDN as a destination address in a static route using the CLI:**

```
config firewall address
    edit 'Fortinet-Documentation-Website'
        set type fqdn
        set fqdn docs.fortinet.com
        set allow-routing enable
    next
end
config router static
    edit 0
        set dstaddr Fortinet-Documentation-Website
        ...
    next
end
```

<!-- page 647 -->
### Routing table

A routing table consists of only the best routes learned from the different routing protocols. The most specific route always takes precedence. If there is a tie, then the route with a lower administrative distance will be injected into the routing table. If administrative distances are also equal, then all the routes are injected into the routing table, and *Cost* and *Priority* become the deciding factors on which a route is preferred. If these are also equal, then FortiGate will use Equal cost multi-path on page 665 to distribute traffic between these routes.

### Viewing the routing table in the GUI

You can view routing tables in the FortiGate GUI under *Dashboard > Network > Static & Dynamic Routing* by default. Expand the widget to see the full page. Additionally, if you want to convert the widget into a dashboard, click on the *Save as Monitor* icon on the top right of the page.

You can also monitor policy routes by toggling from *Static & Dynamic* to *Policy* on the top right corner of the page. The active policy routes include policy routes that you created, SD-WAN rules, and Internet Service static routes. It also supports downstream devices in the Security Fabric.

The following figure show an example of the static and dynamic routes in the Routing Monitor:

To view more columns, right-click on the column header to select the columns to be displayed:

| **Field** | **Description** |
|---|---|
| **IP Version** | Shows whether the route is IPv4 or IPv6. |
| **Network** | The IP addresses and network masks of destination networks that the FortiGate can reach. |
| **Gateway IP** | The IP addresses of gateways to the destination networks. |
| **Interfaces** | The interface through which packets are forwarded to the gateway of the destination network. |
| **Distance** | The administrative distance associated with the route. A lower value means the route is preferable compared to other routes to the same destination. |
| **Type** | The type values assigned to FortiGate routes (Static, Connected, RIP, OSPF, or BGP): • *Connected*: All routes associated with direct connections to FortiGate interfaces |
| **Field** | **Description** |
|  | • *Static*: The static routes that have been added to the routing table manually • *RIP*: All routes learned through RIP • *RIPNG*: All routes learned through RIP version 6 (which enables the sharing of routes through IPv6 networks) • *BGP*: All routes learned through BGP • *OSPF*: All routes learned through OSPF • *OSPF6*: All routes learned through OSPF version 6 (which enables the sharing of routes through IPv6 networks) • *IS-IS*: All routes learned through IS-IS • *HA*: RIP, OSPF, and BGP routes synchronized between the primary unit and the subordinate units of a high availability (HA) cluster. HA routes are maintained on subordinate units and are visible only if you're viewing the router monitor from a virtual domain that is configured as a subordinate virtual domain in a virtual cluster. |
| **Metric** | The metric associated with the route type. The metric of a route influences how the FortiGate dynamically adds it to the routing table. The following are types of metrics and the protocols they are applied to: • *Hop count*: Routes learned through RIP • *Relative cost*: Routes learned through OSPF • *Multi-Exit Discriminator (MED)*: Routes learned through BGP. By default, the MED value associated with a BGP route is zero. However, the MED value can be modified dynamically. If the value was changed from the default, the Metric column displays a non-zero value. |
| **Priority** | In static routes, priorities are 1 by default. When two routes have an equal distance, the route with the lower priority number will take precedence. |
| **VRF** | Virtual routing and forwarding (VRF) allows multiple routing table instances to co-exist. VRF can be assigned to an Interface. Packets are only forwarded between interfaces with the same VRF. |
| **Up Since** | The total accumulated amount of time that a route learned through RIP, OSPF, or BGP has been reachable. |

<!-- page 648 -->

### Viewing the routing table in the CLI

Viewing the routing table using the CLI displays the same routes as you would see in the GUI.

If VDOMs are enabled on the FortiGate, all routing-related CLI commands must be run within a VDOM and not in the global context.

**To view the routing table using the CLI:**

```
# get router info routing-table all
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP
       O - OSPF, IA - OSPF inter area
N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
E1 - OSPF external type 1, E2 - OSPF external type 2
 i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area
 * - candidate default
Routing table for VRF=0
S*
        0.0.0.0/0 [1/0] via 172.31.0.1, MPLS [1/0]via 192.168.2.1, port1 [1/0] via 192.168.122.1,
port2
S
        1.2.3.4/32 [10/0] via 172.16.100.81, VLAN100
C
        10.10.2.0/24 is directly connected, hub
C
        10.10.2.1/32 is directly connected, hub
O
        10.10.10.0/24 [110/101] via 192.168.2.1, port1, 01:54:18
C
        10.253.240.0/20 is directly connected, wqt.root
S
        110.2.2.122/32 [22/0] via 2.2.2.2, port2, [3/3]
C
        172.16.50.0/24 is directly connected, WAN1-VLAN50
C
        172.16.60.0/24 is directly connected, WAN2-VLAN60
C
        172.16.100.0/24 is directly connected, VLAN100
C
        172.31.0.0/30 is directly connected, MPLS
C
        172.31.0.2/32 is directly connected, MPLS
B
        192.168.0.0/24 [20/0] via 172.31.0.1, MPLS, 00:31:43
C
        192.168.2.0/24 is directly connected, port1
C
        192.168.20.0/24 is directly connected, port3
C
        192.168.99.0/24 is directly connected, Port1-VLAN99
C
        192.168.122.0/24 is directly connected, port2
Routing table for VRF=10
C
        172.16.101.0/24 is directly connected, VLAN101
```

<!-- page 649 -->
**Examining an entry:**

```
B
        192.168.0.0/24 [20/0] via 172.31.0.1, MPLS, 00:31:43
```

| **Value** | **Description** |
|---|---|
| `B` | BGP. The routing protocol used. |
| `192.168.0.0/24` | The destination of this route, including netmask. |
| `[20/0]` | `20` indicates an administrative distance of `20` out of a range of `0` to `255`. `0` is an additional metric associated with this route, such as in OSPF. |
| `172.31.0.1` | The gateway or next hop. |
| `MPLS` | The interface that the route uses. |
| `00:31:43` | The age of the route in `HH:MM:SS`. |

### Viewing the routing database

The routing database consists of all learned routes from all routing protocols before they are injected into the routing table. This likely lists more routes than the routing table as it consists of routes to the same destinations

<!-- page 650 -->

with different distances. Only the best routes are injected into the routing table. However, it is useful to see all learned routes for troubleshooting purposes.

**To view the routing database using the CLI:**

```
# get router info routing-table database
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP
       O - OSPF, IA - OSPF inter area
N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
     E1 - OSPF external type 1, E2 - OSPF external type 2
       i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area
       > - selected route, * - FIB route, p - stale info
Routing table for VRF=0
S
     *> 0.0.0.0/0 [1/0] via 172.31.0.1, MPLS
     *>
                  [1/0] via 192.168.2.1, port1
     *>
                  [1/0] via 192.168.122.1, port2
S
     *> 1.2.3.4/32 [10/0] via 172.16.100.81, VLAN100
C
     *> 10.10.2.0/24 is directly connected, hub
C
     *> 10.10.2.1/32 is directly connected, hub
O
     *> 10.10.10.0/24 [110/101] via 192.168.2.1, port1, 02:10:17
C
     *> 10.253.240.0/20 is directly connected, wqt.root
S
     *> 110.2.2.122/32 [22/0] via 2.2.2.2, port2, [3/3]
C
     *> 172.16.50.0/24 is directly connected, WAN1-VLAN50
C
     *> 172.16.60.0/24 is directly connected, WAN2-VLAN60
C
     *> 172.16.100.0/24 is directly connected, VLAN100
O
        172.31.0.0/30 [110/201] via 192.168.2.1, port1, 00:47:36
C
     *> 172.31.0.0/30 is directly connected, MPLS
```

Selected routes are marked by the `>` symbol. In the above example, the OSPF route to destination `172.31.0.0/30` is not selected.

### Kernel routing table

The kernel routing table makes up the actual Forwarding Information Base (FIB) that used to make forwarding decisions for each packet. The routes here are often referred to as kernel routes. Parts of this table are derived from the routing table that is generated by the routing daemon.

**To view the kernel routing table using the CLI:**

```
# get router info kernel
tab=254 vf=0 scope=0 type=1 proto=11 prio=0 0.0.0.0/0.0.0.0/0->0.0.0.0/0 pref=0.0.0.0
        gwy=172.31.0.1 flag=04 hops=0 oif=31(MPLS)
        gwy=192.168.2.1 flag=04 hops=0 oif=3(port1)
        gwy=192.168.122.1 flag=04 hops=0 oif=4(port2)
tab=254 vf=0 scope=0 type=1 proto=17 prio=0 192.168.122.98/255.255.255.255/0->1.1.1.1/32
pref=0.0.0.0 gwy=192.168.122.1 dev=4(port2)
tab=254 vf=0 scope=0 type=1 proto=17 prio=0 172.31.0.2/255.255.255.255/0->1.1.1.1/32 pref=0.0.0.0
gwy=172.31.0.1 dev=31(MPLS)
tab=254 vf=0 scope=0 type=1 proto=17 prio=0 192.168.2.5/255.255.255.255/0->1.1.1.1/32 pref=0.0.0.0
gwy=192.168.2.1 dev=3(port1)
tab=254 vf=0 scope=0 type=1 proto=11 prio=0 0.0.0.0/0.0.0.0/0->1.2.3.4/32 pref=0.0.0.0
gwy=172.16.100.81 dev=20(VLAN100)
tab=254 vf=0 scope=0 type=1 proto=17 prio=0 192.168.122.98/255.255.255.255/0->8.8.8.8/32
pref=0.0.0.0 gwy=192.168.122.1 dev=4(port2)
```

<!-- page 651 -->
The kernel routing table entries are:

| **Value** | **Description** |
|---|---|
| `tab` | Table number: It will either be `254` (unicast) or `255` (multicast). |
| `vf` | Virtual domain of the firewall: It is the VDOM index number. If VDOMs are not enabled, this number is `0`. |
| `type` | Type of routing connection. Valid values include: • `0` - unspecific • `1` - unicast • `2` - local • `3` - broadcast • `4` - anycast • `5` - multicast • `6` - blackhole • `7` - unreachable • `8` - prohibited |
| `proto` | Type of installation that indicates where the route came from. Valid values include: • `0` - unspecific • `2` - kernel • `11` - ZebOS routing module • `14` - FortiOS • `15` - HA • `16` - authentication based • `17` - HA1 |
| `prio` | Priority of the route. Lower priorities are preferred. |
| `->0.0.0.0/0` `(->x.x.x.x/mask)` | The IP address and subnet mask of the destination. |
| `pref` | Preferred next hop along this route. |
| `gwy` | Gateway: The address of the gateway this route will use. |
| `dev` | Outgoing interface index: This number is associated with the interface for this route. If VDOMs are enabled, the VDOM is also included here. If an interface alias is set for this interface, it is also displayed here. |

<!-- page 652 -->

### Route look-up

Route look-up typically occurs twice in the life of a session. Once when the first packet is sent by the originator and once more when the first reply packet is sent from the responder. When a route look-up occurs, the routing information is written to the session table. If routing changes occur during the life of a session, additional routing look-ups may occur.

FortiGate performs a route look-up in the following order:

**1.** Policy-based routes: If a match occurs and the action is to forward, traffic is forwarded based on the policy route. **2.** Forwarding Information Base, otherwise known as the kernel routing table. **3.** If no match occurs, the packet is dropped.

### Searching the routing table

When there are many routes in your routing table, you can perform a quick search by using the search bar to specify your criteria, or apply filters on the column header to display only certain routes. For example, if you want to only display static routes, you may use "static" as the search term, or filter by the *Type* field with value *Static*.

Route look-up on the other hand provides a utility for you to enter criteria such as *Destination*, *Destination Port*, *Source*, *Protocol* and/or *Source Interface*, in order to determine the route that a packet will take. Once you click *Search*, the corresponding route will be highlighted.

You can also use the CLI for a route look-up. The CLI provides a basic route look-up tool.

**To look-up a route in the CLI:**

```
# get router info routing-table details 4.4.4.4
Routing table for VRF=0
Routing entry for 0.0.0.0/0
      Known via "static", distance 1, metric 0, best
      * 172.31.0.1, via MPLS distance 0
      * 192.168.2.1, via port1 distance 0
      * 192.168.122.1, via port2 distance 0
```

### Blackhole routes

Sometimes upon routing table changes, it is not desirable for traffic to be routed to a different gateway. For example, you may have traffic destined for a remote office routed through your IPsec VPN interface. When the VPN is down, traffic will try to re-route to another interface. However, this may not be viable and traffic will instead be routed to your default route through your WAN, which is not desirable. Traffic may also be routed to another VPN, which you do not want. For such scenarios, it is good to define a blackhole route so that traffic is dropped when your desired route is down. Upon reconnection, your desired route is once again added to the routing table and your traffic will resume routing to your desired interface. For this reason, blackhole routes are created when you configure an IPsec VPN using the IPsec wizard.

<!-- page 653 -->

**To create a blackhole route in the GUI:**

**1.** Go to *Network > Static Routes*. **2.** Click *Create New*. The *New Static Route* screen appears. **3.** Specify a *Destination* type. **4.** Select *Blackhole* from the *Interface* field. **5.** Type the desired *Administrative Distance*. **6.** Click *OK*.

Route priority for a *Blackhole* route can only be configured from the CLI.

### Reverse path look-up

Whenever a packet arrives at one of the interfaces on a FortiGate, the FortiGate determines whether the packet was received on a legitimate interface by doing a reverse look-up using the source IP address in the packet header. This protects against IP spoofing attacks. If the FortiGate does not have a route to the source IP address through the interface on which the packet was received, the FortiGate drops the packet as per Reverse Path Forwarding (RPF) check. There are two modes of RPF: feasible path and strict. The default feasible RPF mode checks only for the existence of at least one active route back to the source using the incoming interface. The strict RPF check ensures the best route back to the source is used as the incoming interface.

**To configure a strict Reverse Path Forwarding check:**

```
config system settings
    set strict-src-check enable
end
```

For reply packets, use the following command:

```
config system settings
    set src-check-reply enable
end
```

You can remove RPF state checks without needing to enable asymmetric routing by disabling state checks for traffic received on specific interfaces. Disabling state checks makes a FortiGate less secure and should only be done with caution for troubleshooting purposes.

**To remove Reverse Path Forwarding checks from the state evaluation process:**

```
config system interface
    edit <interface_name>
        set src-check disable
    next
end
```

<!-- page 654 -->
### Asymmetric routing

Asymmetric routing occurs when request and response packets follow different paths that do not cross the same firewall.

In the following topology, traffic between PC1 and PC2 takes two different paths.

Traffic from PC1 to PC2 goes through the FortiGate, while traffic from PC2 to PC1 does not.

In TCP, if the packets in the request and response directions follow different paths, the FortiGate will block the packets, since the TCP three-way handshake is not established through the FortiGate.

**Scenario 1: PC1 starts a TCP connection with PC2**

**1.** The TCP SYN is allowed by the FortiGate. **2.** The TCP SYN/ACK bypasses the FortiGate. **3.** The TCP ACK is blocked by the FortiGate. **4.** Subsequent TCP packets are blocked by the FortiGate.

**Scenario 2: PC2 starts a TCP connection with PC1**

**1.** The TCP SYN bypasses the FortiGate. **2.** The TCP SYN/ACK is blocked by the FortiGate. **3.** Subsequent TCP packets are blocked by the FortiGate.

In ICMP, consider the following scenarios.

**Scenario 1: PC1 pings PC2**

**1.** The ICMP request passes through the FortiGate. A session is created. **2.** The ICMP reply bypasses the FortiGate, but reaches PC1. The ping is successful. **3.** The ICMP request passes through the FortiGate, and it matches the previous session. **4.** The ICMP reply bypasses the FortiGate, but it reaches PC1. The ping is successful. **5.** Subsequent ICMP requests are allowed by the FortiGate.

**Scenario 2: PC2 pings PC1**

**1.** The ICMP request bypasses the FortiGate, but it reaches PC1. **2.** The ICMP reply passes through the FortiGate. No session is matched, and the packet is dropped. **3.** Subsequent ICMP replies are blocked by the FortiGate.

If an ICMP request does not pass through the FortiGate, but the response passes through the FortiGate, then by default it blocks the packet as invalid.

<!-- page 655 -->

### Permitting asymmetric routing

If required, the FortiGate can be configured to permit asymmetric routing.

**To permit asymmetric routing:**

```
config system settings
    set asymroute enable
end
```

This setting should be used only when the asymmetric routing issue cannot be resolved by ensuring both directions of traffic pass through the FortiGate.

When asymmetric routing is enabled and occurs, the FortiGate cannot inspect all traffic. Potentially malicious traffic may pass through and compromise the security of the network.

Asymmetric routing behaves as follows when it is permitted by the FortiGate:

**TCP packets**

**Scenario 1: PC1 starts a TCP connection with PC2**

**1.** The TCP SYN is allowed by the FortiGate. The FortiGate creates a session, checks the firewall policies, and applies the configuration from the matching policy (UTM inspection, NAT, traffic shaping, and so on). **2.** The TCP SYN/ACK bypasses the FortiGate. **3.** The TCP ACK is allowed by the FortiGate. The packet matches the previously created session. **4.** Subsequent TCP packets are allowed by the FortiGate. The packets in the session can also be offloaded where applicable.

**Scenario 2: PC2 starts a TCP connection with PC1**

**1.** The TCP SYN bypasses the FortiGate. **2.** The TCP SYN/ACK is allowed by the FortiGate. No session is matched. The packet passes to the CPU and is forwarded based on the routing table. **3.** The TCP ACK bypasses the FortiGate. **4.** Subsequent TCP packets are allowed by the FortiGate. The FortiGate acts as a router that only makes routing decisions. No security inspection is performed.

**ICMP packets**

**Scenario 1: PC1 pings PC2**

**1.** There is no difference from when asymmetric routing is disabled.

**Scenario 2: PC2 pings PC1**

**1.** The ICMP request bypasses the FortiGate, but it reaches PC1. **2.** The ICMP reply passes through the FortiGate. No session is matched. The packet passes to the CPU and is forwarded based on the routing table.

<!-- page 656 -->

**3.** Subsequent ICMP replies are allowed by the FortiGate. The FortiGate acts as a router that only makes routing decisions. No security inspection is performed.

**UDP packets**

Asymmetric routing does not affect UDP packets. UDP packets are checked by the session table regardless of asymmetric routing. A policy is required to allow UDP.

### Routing changes

When routing changes occur, routing look-up may occur on an existing session depending on certain configurations.

### Routing changes without SNAT

When a routing change occurs, FortiGate flushes all routing information from the session table and performs new routing look-up for all new packets on arrival by default. You can modify the default behavior using the following commands:

```
config system interface
    edit <interface>
        set preserve-session-route enable
    next
end
```

By enabling `preserve-session-route`, the FortiGate marks existing session routing information as persistent. Therefore, routing look-up only occurs on new sessions.

### Routing changes with SNAT

When SNAT is enabled, the default behavior is opposite to that of when SNAT is not enabled. After a routing change occurs, sessions with SNAT keep using the same outbound interface as long as the old route is still active. This may be the case if the priority of the static route was changed. You can modify this default behavior using the following commands. Separate controls are available for IPv4 and IPv6:

For IPv4:

```
config system global
    set snat-route-change enable
end
```

For IPv6:

```
config system global
    set ipv6-snat-route-change enable
end
```

By enabling `snat-route-change` or `ipv6-snat-route-change`, sessions with SNAT will require new route look-up when a routing change occurs. This will apply a new SNAT to the session.

<!-- page 657 -->

### Static route tags

When a static route is configured with a route tag, it is matched in the route map, and then used to set the route's metric and advertise to the BGP neighbor. In the following example, route tag 565 is used, and router R1 receives the advertised route from the FortiGate router R5.

**To configure the FortiGate:**

**1.** Configure the static route:

```
config router static
    edit 1
        set dst 77.7.7.7 255.255.255.255
        set distance 2
        set device "R560"
        set tag 565
    next
end
```

**2.** Configure the route map:

```
config router route-map
    edit "map1"
        config rule
            edit 2
                set match-tag 565
                set set-metric 2301
            next
        end
    next
end
```

**3.** Configure the BGP neighbor:

```
config router bgp
    config neighbor
        edit "10.100.1.2"
            set route-map-out "map1"
        next
    end
end
```

On its neighbor side, router R1 receives the advertised route from the FortiGate router R5. **4.** Verify the BGP routing table:

```
# get router info routing-table bgp
Routing table for VRF=0
B
        77.7.7.7/32 [20/2301] via 10.100.1.1 (recursive is directly connected, R150),
03:18:53, [1/0]
```

<!-- page 658 -->
**5.** Verify the network community:

```
# get router info bgp network 77.7.7.7/32
VRF 0 BGP routing table entry for 77.7.7.7/32
Paths: (1 available, best #1, table Default-IP-Routing-Table)
  Advertised to non peer-group peers:
   2.2.2.2 3.3.3.3 10.100.1.5 2000::2:2:2:2
  Original VRF 0
  20
    10.100.1.1 from 10.100.1.1 (5.5.5.5)
      Origin incomplete metric 2301, localpref 200, valid, external, best
      Last update: Wed Oct
                            5 16:48:28 2022
```

### Defining a preferred source IP for local-out egress interfaces

The preferred source IP can be configured on a static route so that local-out traffic is sourced from that IP. In the following example, a source IP is defined per static route. Local traffic that uses the static route will use the source IP instead of the interface IP associated with the route.

**To configure preferred source IPs for static routes:**

**1.** Configure the static routes:

```
config router static
    edit 22
        set dst 172.17.254.0 255.255.255.0
        set gateway 172.16.200.254
        set preferred-source 1.1.1.1
        set distance 2
        set device "port1"
    next
    edit 23
        set dst 172.17.254.0 255.255.255.0
        set gateway 172.16.203.2
        set preferred-source 1.1.1.2
        set distance 2
        set device "agg1"
    next
end
```

**2.** Configure the primary DNS server IP address:

<!-- page 659 -->

```
config system dns
    set primary 172.17.254.148
end
```

**To verify the configuration:**

**1.** Verify the kernel routing table:

```
# get router info
kernel
...
tab=254 vf=0 scope=0 type=1 proto=11 prio=1 0.0.0.0/0.0.0.0/0->172.17.254.0/24 pref=0.0.0.0
        gwy=172.16.200.254 flag=14 hops=0 oif=9(port1) pref=1.1.1.1
        gwy=172.16.203.2 flag=14 hops=0 oif=33(agg1) pref=1.1.1.2
```

**2.** Verify the routing table for 172.17.254.148:

```
# get router info routing-table details 172.17.254.148
Routing table for VRF=0
Routing entry for 172.17.254.0/24
  Known via "static", distance 2, metric 0, best
  * vrf 0 172.16.200.254, via port1, prefsrc 1.1.1.1
  * vrf 0 172.16.203.2, via agg1, prefsrc 1.1.1.2
```

**3.** Run a sniffer trace after some traffic passes:

```
# diagnose sniffer packet any "host 172.17.254.148" 4
interfaces=[any]
filters=[host 172.17.254.148]
1.319811 port1 out 1.1.1.1.1371 -> 172.17.254.148.53: udp 43
1.320095 port1 in 172.17.254.148.53 -> 1.1.1.1.1371: udp 310
1.921718 port1 out 1.1.1.1.1371 -> 172.17.254.148.53: udp 27
2.031520 port1 in 172.17.254.148.53 -> 1.1.1.1.1371: udp 213
```

When DNS traffic leaves the FortiGate and is routed through port1, the source address 1.1.1.1 is used.

Individual source IP commands, such as FortiManager source IP and FortiAnalyzer source IP, take precedence over these preferred-source configurations.

## Policy routes

Policy routing allows you to specify an interface to route traffic. This is useful when you need to route certain types of network traffic differently than you would if you were using the routing table. You can use the incoming traffic's protocol, source or destination address, source interface, or port number to determine where to send the traffic.

When a packet arrives, the FortiGate starts at the top of the policy route list and attempts to match the packet with a policy. For a match to be found, the policy must contain enough information to route the packet. At a

<!-- page 660 -->

minimum, this requires either the outgoing interface to forward the traffic, or the gateway to route the traffic to, or both.

If one or both of these are not specified in the policy route, then the FortiGate searches the routing table to find the best active route that corresponds to the policy route:

- If only the outgoing interface is specified, FortiGate will look up the routing table to find the gateway, filtered by the outgoing interface.

- If only the gateway is specified, FortiGate will look up the routing table to find the outgoing interface, filtered by the gateway

If either of these cannot be found, then the policy route does not match the packet.

When both the outgoing interface and gateway are specified, the FortiGate must still find a route in the routing table ensuring that the gateway is routable over the outgoing interface. If a route cannot be found, then the policy route again does not match the packet.

In any of these scenarios, the FortiGate continues down the policy route list until it reaches the end. If no matches are found, then the FortiGate does a route lookup using the routing table.

Policy routes are sometimes referred to as Policy-based routes (PBR).

### Configuring a policy route

In this example, a policy route is configured to send all FTP traffic received at port1 out through port4 and to a next hop router at 172.20.120.23. To route FTP traffic, the protocol is set to TCP (6) and the destination ports are set to 21 (the FTP port).

**To configure a policy route in the GUI:**

**1.** Go to *Network > Policy Routes*. **2.** Click *Create New > Policy Route*. **3.** Configure the following fields:

| **Incoming interface** | port1 |
|---|---|
| **Source Address** | 0.0.0.0/0.0.0.0 |
| **Destination Address** | 0.0.0.0/0.0.0.0 |
| **Protocol** | TCP |
| **Destination ports** | 21 - 21 |
| **Type of service** | 0x00 |
| **Bit Mask** | 0x00 |
| **Outgoing interface** | Enable and select port4 |
| **Gateway address** | 172.20.120.23 |

<!-- page 661 -->

**4.** Click *OK*.

**To configure a policy route in the CLI:**

```
config router policy
    edit 1
        set input-device "port1"
        set src "0.0.0.0/0.0.0.0"
        set dst "0.0.0.0/0.0.0.0"
        set protocol 6
        set start-port 21
        set end-port 21
        set gateway 172.20.120.23
        set output-device "port4"
        set tos 0x00
        set tos-mask 0x00
    next
end
```

### Configuring users and groups in policy routes

Users and groups can be added in policy routes, allowing administrators to use users and user groups as source filters. This provides granular control over network traffic, enabling organizations to prioritize resources for specific users or groups.

<!-- page 662 -->

**To configure user and groups in policy routes:**

**1.** Configure the users:

```
config user local
    edit "test1"
        set type password
        set passwd ********
    next
    edit "test2"
        set type password
        set passwd ********
    next
    edit "test3"
        set type password
        set passwd ********
    next
end
```

**2.** Configure the user group:

```
config user group
    edit "group1"
        set member "test1" "test2"
    next
end
```

**3.** Configure the IPv4 routing policy with both a user and a user group as source filters:

```
config router policy
    edit 22
        set dst "10.1.100.1/255.255.255.255"
        set gateway 172.16.200.55
        set output-device "port1"
        set users "test3"
        set groups "group1"
    next
end
```

**4.** Configure the IPv6 routing policy with two users as source filters:

```
config router policy6
    edit 23
        set dst "2000::55/128"
        set gateway 2000:172:16:200::2
        set output-device "port1"
        set users "test1" "test2"
    next
end
```

**5.** Verify that the IPv4 routing policy is using both the user and user group as source filters:

<!-- page 663 -->

```
# diagnose firewall proute list
list route policy info(vf=root):
id=22(0x16) dscp_tag=0xfc 0xfc flags=0x0 tos=0x00 tos_mask=0x00 protocol=0 port=src(0->0):dst
(0->0) iif=0(any)
path(1): oif=7(port1) gwy=172.16.200.55
users and groups(2): test3(16777219) group1(1)
source wildcard(1): 0.0.0.0/0.0.0.0
destination wildcard(1): 10.1.100.1/255.255.255.255
hit_count=0 rule_last_used=2025-02-12 11:40:34
```

**6.** Verify that the IPv6 routing policy is using both of the assigned users as source filters:

```
# diagnose firewall proute6 list
list route policy6 info(vf=root):
id=23(0x17) flags=0x0 tos=0x00 tos_mask=0x00 protocol=0 port=src(0->0):dst(0->0) iif=0(any)
path(1): oif=7(port1) gwy=2000:172:16:200::2
users and groups(2): test1(16777217) test2(16777218)
destination(1): 2000::55/128
source wildcard(1):
                     ADDR(::)/ADDR(::)
hit_count=0 last_used=2025-02-12 11:47:07
```

### Moving a policy route

A routing policy is added to the bottom of the table when it is created. Routing policies can be moved to a different location in the table to change the order of preference. In this example, routing policy 3 will be moved before routing policy 2.

**To move a policy route in the GUI:**

**1.** Go to *Network > Policy Routes*. **2.** In the table, select the policy route.

**3.** Drag the selected policy route to the desired position.

<!-- page 664 -->

**To move a policy route in the CLI:**

```
config router policy
    move 3 after 1
end
```

### ISDB route

An Internet service database (ISDB) route is a special kind of policy route that can be configured on the *Static* *Routes* page, where the destination is specifically defined as an Internet service from the ISDB.

**To configure an ISDB route in the GUI:**

**1.** Go to *Network > Static Routes* and click *Create new*. **2.** Set *Destination* to *Internet Service* and select a custom or predefined service from the drop-down list. **3.** Specify the *Gateway Address* and *Interface*. **4.** Click *OK*.

**To configure an ISDB route in the CLI:**

```
config router static
    edit <id>
        set gateway <address of next hop>
        set device <outgoing interface>
        set internet-service <Internet service id>
    next
end
```

**To check the order of the route with respect to other policy routes:**

```
# diagnose firewall proute list
list route policy info(vf=root):
id=2113929222(0x7e000006) static_route=6 dscp_tag=0xfc 0xfc flags=0x0 tos=0x00 tos_mask=0x00
protocol=0 port=src(0->0):dst(1->65535) iif=0(any)
path(1): oif=3(port1) gwy=10.152.95.88
source wildcard(1): 0.0.0.0/0.0.0.0
destination wildcard(1): 0.0.0.0/0.0.0.0
internet service(1): BuiltIn-Alibaba-DingTalk(4278190117,0,0,0)
hit_count=0 rule_last_used=2025-02-12 09:38:36
```

### Policy routes order of precedence

Policy routes can take different forms, including the policy-based, ISDB, and SD-WAN routes. When these routes are evaluated, the following order of precedence is applied:

Policy-based routes > ISDB routes > SD-WAN routes

<!-- page 665 -->

## Equal cost multi-path

Equal cost multi-path (ECMP) is a mechanism that allows a FortiGate to load-balance routed traffic over multiple gateways. Just like routes in a routing table, ECMP is considered after policy routing, so any matching policy routes will take precedence over ECMP.

ECMP pre-requisites are as follows:

- Routes must have the same destination and costs. In the case of static routes, costs include distance and priority

- Routes are sourced from the same routing protocol. Supported protocols include static routing, OSPF, and BGP

### ECMP and SD-WAN implicit rule

ECMP and SD-WAN implicit rule are essentially similar in the sense that an SD-WAN implicit rule is processed after SD-WAN service rules are processed. See Implicit rule on page 1277 to learn more.

The following table summarizes the different load-balancing algorithms supported by each:

| **ECMP** | **SD-WAN** | **Description** |
|---|---|---|

| **GUI** | **CLI** |
|---|---|

| `source-ip-based` | Source IP | `source-ip-based` | Traffic is divided equally between the interfaces. Sessions that start at the same source IP address use the same path. This is the default selection. |
|---|---|---|---|
| `weight-based` | Sessions | `weight-based` | The workload is distributed based on the number of sessions that are connected through the interface. The weight that you assign to each interface is used to calculate the percentage of the total sessions allowed to connect through an interface, and the sessions are distributed to the interfaces accordingly. |
| `usage-based` | Spillover | `usage-based` | The interface is used until the traffic bandwidth exceeds the ingress and egress thresholds that you set for that interface. Additional traffic is then sent through the next interface member. |
| `source-dest-ip-` `based` | Source-Destination IP | `source-dest-ip-` `based` | Traffic is divided equally between the interfaces. Sessions that start at the same source IP address and go to the same destination IP address use the same path. |

<!-- page 666 -->

| **ECMP** | **SD-WAN** | **Description** |
|---|---|---|

| **GUI** | **CLI** |
|---|---|

| Not supported | Volume | `measured-volume-` `based` | This mode is supported in SD-WAN only. The workload is distributed based on the number of packets that are going through the interface. |
|---|---|---|---|

**To configure the ECMP algorithm from the CLI:**

- At the VDOM level:

```
config system settings
    set v4-ecmp-mode {source-ip-based* | weight-based | usage-based | source-dest-ip-based}
end
```

- If SD-WAN is enabled, the above option is not available and ECMP is configured under the SD-WAN settings:

```
config system sdwan
    set status enable
    set load-balance-mode {source-ip-based* | weight-based | usage-based | source-dest-ip-
based | measured-volume-based}
end
```

For ECMP in IPv6, the mode must also be configured under SD-WAN:

```
# diagnose sys vd list
system fib version=63
list virtual firewall info:
name=root/root index=0 enabled fib_ver=40 use=168 rt_num=46 asym_rt=0 sip_helper=0, sip_nat_
trace=1, mc_fwd=0, mc_ttl_nc=0, tpmc_sk_pl=0
ecmp=source-ip-based, ecmp6=source-ip-based asym_rt6=0 rt6_num=55 strict_src_check=0 dns_log=1
ses_num=20 ses6_num=0 pkt_num=19154477
```

**To change the number of paths allowed by ECMP:**

```
config system settings
    set ecmp-max-paths <number of paths>
end
```

Setting `ecmp-max-paths` to the lowest value of `1` is equivalent to disabling ECMP.

<!-- page 667 -->

### ECMP configuration examples

The following examples demonstrate the behavior of ECMP in different scenarios:

- Example 1: Default ECMP on page 667

- Example 2: Same distance, different priority on page 667

- Example 3: Weight-based ECMP on page 668

- Example 4: Load-balancing BGP routes on page 669

### Example 1: Default ECMP

```
config router static
    edit 1
        set gateway 172.16.151.1
        set device "port1"
    next
    edit 2
        set gateway 192.168.2.1
        set device "port2"
    next
end
# get router info routing-table all
Routing table for VRF=0
S*
      0.0.0.0/0 [10/0] via 172.16.151.1, port1
                [10/0] via 192.168.2.1, port2
C
     172.16.151.0/24 is directly connected, port1
C
     192.168.2.0/24 is directly connected, port2
```

**Result:**

Both routes are added to the routing table and load-balanced based on the source IP.

### Example 2: Same distance, different priority

```
config router static
    edit 1
        set gateway 172.16.151.1
        set priority 5
        set device "port1"
    next
    edit 2
        set gateway 192.168.2.1
        set device "port2"
    next
end
# get router info routing-table all
Routing table for VRF=0
S*
      0.0.0.0/0 [10/0] via 192.168.2.1, port2
                [10/0] via 172.16.151.1, port1, [5/0]
C
     172.16.151.0/24 is directly connected, port1
C
     192.168.2.0/24 is directly connected, port2
```

<!-- page 668 -->
**Result:**

Both routes are added to the routing table, but traffic is routed to `port2` which has a lower priority value with a default of `0`.

### Example 3: Weight-based ECMP

```
config router static
    edit 3
        set dst 10.10.30.0 255.255.255.0
        set weight 80
        set device "vpn2HQ1"
    next
    edit 5
        set dst 10.10.30.0 255.255.255.0
        set weight 20
        set device "vpn2HQ2"
    next
end
# get router info routing-table all
Routing table for VRF=0
...
S
     10.10.30.0/24 [10/0] is directly connected, vpn2HQ1, [0/80]
                   [10/0] is directly connected, vpn2HQ2, [0/20]
C
     172.16.151.0/24 is directly connected, port1
C
     192.168.0.0/24 is directly connected, port3
C
     192.168.2.0/24 is directly connected, port2
```

**Result:**

Both routes are added to the routing table, but 80% of the sessions to `10.10.30.0/24` are routed to `vpn2HQ1`, and 20% are routed to `vpn2HQ2`.

<!-- page 669 -->

### Example 4: Load-balancing BGP routes

eBGP routes that are advertised to iBGP neighbors by multiple paths may be aggregated if the tie breakers specified in RFC 4271 > 9.1.2.2 have the same attribute. This includes having equal cost IGP metric. RFC conditions f) and g) are not evaluated when forming ECMP this way.

```
config router bgp
    set as 64511
    set router-id 192.168.2.86
    set ebgp-multipath enable
    config neighbor
        edit "192.168.2.84"
            set remote-as 64512
        next
        edit "192.168.2.87"
            set remote-as 64512
        next
   end
end
# get router info routing-table all
Routing table for VRF=0
...
C
     172.16.151.0/24 is directly connected, port1
C
     192.168.0.0/24 is directly connected, port3
C
     192.168.2.0/24 is directly connected, port2
B
     192.168.80.0/24 [20/0] via 192.168.2.84, port2, 00:00:33
                     [20/0] via 192.168.2.87, port2, 00:00:33
```

**Result:**

The network `192.168.80.0/24` is advertised by two BGP neighbors. Both routes are added to the routing table, and traffic is load-balanced based on Source IP.

For multiple BGP paths to be added to the routing table, you must enable `ebgp-multipath` for eBGP or `ibgp-multipath` for iBGP. These settings are disabled by default.

## Dual internet connections

Dual internet connections, also referred to as dual WAN or redundant internet connections, refers to using two FortiGate interfaces to connect to the Internet. This is generally accomplished with SD-WAN, but this legacy solution provides the means to configure dual WAN without using SD-WAN. You can use dual internet connections in several ways:

- Link redundancy: If one interface goes down, the second interface automatically becomes the main connection.

- Load sharing: This ensures better throughput.

- Use a combination of link redundancy and load sharing.

<!-- page 670 -->

This section describes the following dual internet connection scenarios:

- Scenario 1: Link redundancy and no load-sharing on page 670

- Scenario 2: Load-sharing and no link redundancy on page 672

- Scenario 3: Link redundancy and load-sharing on page 674

### Scenario 1: Link redundancy and no load-sharing

Link redundancy ensures that if your Internet access is no longer available through a certain port, the FortiGate uses an alternate port to connect to the Internet.

In this scenario, two interfaces, WAN1 and WAN2, are connected to the Internet using two different ISPs. WAN1 is the primary connection. In the event of a failure of WAN1, WAN2 automatically becomes the connection to the Internet. For this configuration to function correctly, you must configure the following settings:

- Link health monitor on page 670: To determine when the primary interface (WAN1) is down and when the connection returns.

- Routing on page 671: Configure a default route for each interface.

- Security policies on page 672: Configure security policies to allow traffic through each interface to the internal network.

### Link health monitor

Adding a link health monitor is required for routing failover traffic. A link health monitor confirms the device interface connectivity by probing a gateway or server at regular intervals to ensure it is online and working. When the server is not accessible, that interface is marked as down.

Set the `interval` (how often to send a ping) and `failtime` (how many lost pings are considered a failure). A smaller interval value and smaller number of lost pings results in faster detection, but creates more traffic on your network.

The link health monitor supports both IPv4 and IPv6, and various other protocols including ping, tcp-echo, udp-echo, http, and twamp.

**To add a link health monitor (IPv4) using the CLI:**

```
config system link-monitor
    edit <link-monitor-name>
        set addr-mode ipv4
        set srcintf <interface-name>
        set server <server-IP-address>
        set protocol {ping tcp-echo udp-echo http twamp}
        set gateway-ip <gateway-IP-address>
        set interval <seconds>
        set failtime <retry-attempts>
        set recoverytime <number-of-successful-responses>
        set status enable
    next
end
```

<!-- page 671 -->
| **Command** | **Description** |
|---|---|
| `update-cascade-interface {enable \| disable}` | This option is used in conjunction with fail-detect and fail-alert options in interface settings to cascade the link failure down to another interface. See the Bring other interfaces down when link monitor fails KB article for details. |
| `update-static-route {enable \| disable}` | When the link fails, all static routes associated with the interface will be removed. |

### Routing

You must configure a default route for each interface and indicate your preferred route as follows:

- Specify different distances for the two routes. The lower of the two distance values is declared active and placed in the routing table.

Or

- Specify the same distance for the two routes, but give a higher priority to the route you prefer by defining a lower value. Both routes will be added to the routing table, but the route with a higher priority will be chosen as the best route

In the following example, we will use the first method to configure different distances for the two routes. You might not be able to connect to the backup WAN interface because the FortiGate does not route traffic out of the backup interface. The FortiGate performs a reverse path look-up to prevent spoofed traffic. If an entry cannot be found in the routing table that sends the return traffic out through the same interface, the incoming traffic is dropped.

**To configure the routing of the two interfaces using the GUI:**

**1.** Go to *Network > Static Routes*, and click *Create New*. **2.** Enter the following information:

| **Destination** | For an IPv4 route, enter a subnet of `0.0.0.0/0.0.0.0`. For an IPv6 route, enter a subnet of `::/0`. |
|---|---|
| **Interface** | Select the primary connection. For example, `wan1`. |
| **Gateway Address** | Enter the gateway address. |
| **Administrative** **Distance** | Leave as the default of `10`. |

<!-- page 672 -->

**3.** Click *OK*. **4.** Repeat the above steps to set *Interface* to `wan2` and *Administrative Distance* to `20`.

**To configure the routing of the two interfaces using the CLI:**

```
config router {static | static6}
    edit 1
        set dst 0.0.0.0 0.0.0.0
        set device wan1
        set gateway <gateway_address>
        set distance 10
    next
    edit 2
        set dst 0.0.0.0 0.0.0.0
        set device wan2
        set gateway <gateway_address>
        set distance 20
    next
end
```

### Security policies

When you create security policies, you need to configure duplicate policies to ensure that after traffic fails over WAN1, regular traffic is allowed to pass through WAN2, as it did with WAN1. This ensures that failover occurs with minimal effect to users.

### Scenario 2: Load-sharing and no link redundancy

Load sharing may be accomplished in a few of the following ways of the many possible ways:

- By defining a preferred route with a lower distance, and specifying policy routes to route certain traffic to the secondary interface.

- By defining routes with same distance values but different priorities, and specifying policy routes to route certain traffic to the secondary interface.

- By defining routes with same distance values and priorities, and use equal-cost multi-path (ECMP) routing to equally distribute traffic between the WAN interfaces.

In our example, we will use the first option for our configuration. In this scenario, because link redundancy is not required, you do not have to configure a link monitor.

<!-- page 673 -->

Traffic behaviour without a link monitor is as follows:

- If the remote gateway is down but the primary WAN interface of a FortiGate is still up, the FortiGate will continue to route traffic to the primary WAN. This results in traffic interruptions.

- If the primary WAN interface of a FortiGate is down due to physical link issues, the FortiGate will remove routes to it and the secondary WAN routes will become active. Traffic will failover to the secondary WAN.

### Routing

Configure routing as you did in Scenario 1: Link redundancy and no load-sharing on page 670 above.

### Policy routes

By configuring policy routes, you can redirect specific traffic to the secondary WAN interface. This works in this case because policy routes are checked before static routes. Therefore, even though the static route for the secondary WAN is not in the routing table, traffic can still be routed using the policy route.

In this example, we will create a policy route to route traffic from one address group to the secondary WAN interface.

**To configure a policy route from the GUI:**

**1.** Go to *Network > Policy Routes*, and click *Create New*. **2.** Enter the following information:

| **Incoming interface** | Define the source of the traffic. For example, `internal`. |
|---|---|
| **Source Address** | If we prefer to route traffic only from a group of addresses, define an address or address group, and add here. |
| **Destination Address** | Because we want to route all traffic from the address group here, we do not specify a destination address. |
| **Protocol** | Specify any protocol. |
| **Action** | Forward traffic. |
| **Outgoing interface** | Select the secondary WAN as the outbound interface. For example, `wan2`. |
| **Gateway address** | Input the gateway address for your secondary WAN. Because its default route has a higher distance value and is not added to the routing table, the gateway address must be added here. |

**3.** Click OK.

**To configure a policy route from the CLI:**

```
config router policy
    edit 1
        set input-device "internal"
        set srcaddr "Laptops"
        set gateway <gateway_address>
        set output-device "wan2"
    next
end
```

<!-- page 674 -->
### Security policies

Your security policies should allow all traffic from `internal` to WAN1. Because link redundancy is not needed, you do not need to duplicate all WAN1 policies to WAN2. You will only need to define policies used in your policy route.

### Scenario 3: Link redundancy and load-sharing

In this scenario, both the links are available to distribute Internet traffic with the primary WAN being preferred more. Should one of the interfaces fail, the FortiGate will continue to send traffic over the other active interface. The configuration is a combination of both the link redundancy and the load-sharing scenarios. The main difference is that the configured routes have equal distance values, with the route with a higher priority being preferred more. This ensures both routes are active in the routing table, but the route with a higher priority will be the best route.

### Link health monitor

Link monitor must be configured for both the primary and the secondary WAN interfaces. This ensures that if the primary or the secondary WAN fails, the corresponding route is removed from the routing table and traffic re-routed to the other WAN interface.

For configuration details, see sample configurations in Scenario 1: Link redundancy and no load-sharing on page 670.

### Routing

Both WAN interfaces must have default routes with the same distance. However, preference is given to the primary WAN by giving it a higher priority.

**To configure the routing of the two interfaces using the CLI:**

```
config router {static | static6}
    edit 1
        set dst 0.0.0.0 0.0.0.0
        set device wan1
        set gateway <gateway_address>
        set distance 10
        set priority 1
    next
    edit 2
        set dst 0.0.0.0 0.0.0.0
        set device wan2
        set gateway <gateway_address>
        set distance 10
        set priority 10
    next
end
```

<!-- page 675 -->
### Policy routes

The policy routes configuration is very similar to that of the policy routes in Scenario 2: Load-sharing and no link redundancy on page 672, except that the gateway address should not be specified. When a policy route is matched and the gateway address is not specified, the FortiGate looks at the routing table to obtain the gateway. In case the secondary WAN fails, traffic may hit the policy route. Because there is no gateway specified and the route to the secondary WAN is removed by the link monitor, the policy route will by bypassed and traffic will continue through the primary WAN. This ensures that the policy route is not active when the link is down.

### Security policies

When you create security policies, you need to configure duplicate policies to ensure that after traffic fails over WAN1, regular traffic is allowed to pass through WAN2, as it was with WAN1. This ensures that failover occurs with minimal effect to users.
