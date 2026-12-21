---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "Network"
title: "Virtual routing and forwarding"
pages: [736, 778]
---

# Virtual routing and forwarding

<!-- page 736 -->

Virtual Routing and Forwarding (VRF) is used to divide the FortiGate's routing functionality (layer 3), including interfaces, routes, and forwarding tables, into separate units. Packets are only forwarded between interfaces that have the same VRF.

An exception applies to VRF 0. When traffic that is destined for a local IP (IP assigned to an interface) in another VRF comes into an interface in VRF 0, the packet is considered a local-in packet in VRF 0 and is allowed to pass.

VDOMs divide the FortiGate into two or more complete and independent virtual units that include all FortiGate functions. VDOMs can be used for routing segmentation, but that should not be the only reason to implement them when a less complex solution (VRFs) can be used. VDOMs also support administration boundaries, but VRFs do not.

Up to 512 VRFs can be configured per VDOM for any device, but only ten VDOMs can be configured by default on a FortiGate (more VDOMs can be configured on larger devices with additional licenses).

- Implementing VRF on page 736

- VRF routing support on page 738

- Route leaking between VRFs with BGP on page 748

- Route leaking between multiple VRFs on page 750

- VRF with IPv6 on page 762

- IBGP and EBGP support in VRF on page 766

- Support cross-VRF local-in and local-out traffic for local services on page 768

- Support specific VRF ID for local-out traffic on page 771

## Implementing VRF

VRFs are always enabled and, by default, all routing is done in VRF 0. To use additional VRFs, assign a VRF ID to an interface. All routes relating to that interface are isolated to that VRF specific routing table. Interfaces in one VRF cannot reach interfaces in a different VRF.

If some traffic does have to pass between VRFs, route leaking can be used. See Route leaking between VRFs with BGP on page 748.

VRF 0 is a special VRF, by default, all routing is done in VRF 0, so all routes in different VRFs will all be included in VRF 0. VRF 0 cannot be used in the cross-VRF case. For local-in/out traffic, all routes relating to one VRF are isolated from other VRFs so interfaces in one VRF cannot reach interfaces in a different VRF except VRF 0.

<!-- page 737 -->

Enable *Advanced Routing* in *System > Feature Visibility* to configure VRFs.

**To configure a VRF ID on an interface in the GUI:**

**1.** Go to *Network > Interfaces* and click *Create New > Interface*. **2.** Enter a value in the VRF ID field. **3.** Configure the other settings as needed.

**4.** Click *OK*. **5.** To add the VRF column in the interface table, click the gear icon, select *VRF*, and click *Apply*.

**To configure a VRF ID on an interface in the CLI:**

```
config system interface
    edit interface42
        ...
        set vrf 14
    next
end
```

<!-- page 738 -->
## VRF routing support

VRF supports static routing, OSPF, and BGP. Other routing protocols require using VDOMs.

### BGP

The following BGP examples are provided:

- BGP example 1: update VRF neighbors on page 738

- BGP example 2: use overlapping subnets on page 741

VRF-based BGP does not support configuring multiple BGP neighbors that share the same (overlapping) IP address. Under `config router bgp > config neighbor`, the neighbor IP address is unique for each entry, so a distinct second neighbor cannot be created with the same IP even when it uses a different `update-source` interface or belongs to a different VRF. To establish BGP peerings to the same neighbor IP from multiple isolated routing instances, use VDOMs. Each VDOM runs an independent BGP process with its own routing table, allowing the same neighbor IP to be configured in different VDOMs without conflict. For selective per-VRF advertisement of overlapping network statements, route maps with `match-vrf` can be used (see BGP example 2: use overlapping subnets on page 741).

### BGP example 1: update VRF neighbors

In this example, BGP is used to update the VRF that it is neighbors with.

The hub is configured with two neighbors connected to two interfaces. The branches are configured to match the hub, with branch networks configured to redistribute into BGP.

Policies must be created on the hub and branches to allow traffic between them.

**To configure the hub:**

```
config router bgp
    set as 65000
    config neighbor
        edit "10.101.101.2"
            set soft-reconfiguration enable
            set interface "port2"
            set remote-as 65101
            set update-source "port2"
        next
        edit "10.102.102.2"
            set soft-reconfiguration enable
            set interface "port3"
            set remote-as 65102
            set update-source "port3"
        next
    end
end
```

<!-- page 739 -->
**To configure branch 101:**

```
config router bgp
    set as 65101
    config neighbor
        edit "10.101.101.1"
            set soft-reconfiguration enable
            set interface "port2"
            set remote-as 65000
            set update-source "port2"
        next
    end
    config redistribute connected
        set status enable
    end
end
```

**To configure branch 102:**

```
config router bgp
    set as 65102
    config neighbor
        edit "10.102.102.1"
            set soft-reconfiguration enable
            set interface "port2"
            set remote-as 65000
            set update-source "port2"
        next
    end
    config redistribute connected
        set status enable
    end
end
```

**To verify the BGP neighbors and check the routing table on the hub:**

```
# get router info bgp summary
BGP router identifier 192.168.0.1, local AS number 65000
BGP table version is 2
2 BGP AS-PATH entries
0 BGP community entries
Neighbor
                       V
                               AS
                                               MsgRcvd MsgSent TblVer
                                                                      InQ
                                                                              OutQ Up/Down
                                                                                              State/PfxRcd
10.101.101.2
               4
                       65101
                                       4
                                                      4
                                                                      2
                                                                                      0
                                                                                              0
                                                                                                      00:01:05
10.102.102.2
               4
                       65102
                                       3
                                                      3
                                                                      1
                                                                                      0
                                                                                              0
                                                                                                      00:00:30
Total number of neighbors 2
# get router info routing-table all
Routing table for VRF=0
Codes (…)
S*
       0.0.0.0/0 [10/0] via 192.168.0.254, port1
C
       10.101.101.0/24 is directly connected, port2
C
       10.102.102.0/24 is directly connected, port3
C
       192.168.0.0/24 is directly connected, port1
B
       192.168.101.0/24 [20/0] via 10.101.101.2, port2, 00:01:25
B
       192.168.102.0/24 [20/0] via 10.102.102.2, port3, 00:00:50
```

<!-- page 740 -->
**To configure VRF on the hub:**

**1.** Put the interfaces into VRF:

```
config system interface
    edit port2
        set vrf 10
    next
    edit port3
        set vrf 20
    next
end
```

**2.** Restart the router to reconstruct the routing tables:

```
# execute router restart
```

**3.** Check the routing tables:

```
# get router info routing-table all
Routing table for VRF=0
Codes (…)
S*
       0.0.0.0/0 [10/0] via 192.168.0.254, port1
C
       192.168.0.0/24 is directly connected, port1
Routing table for VRF=10
C
       10.101.101.0/24 is directly connected, port2
B
       192.168.101.0/24 [20/0] via 10.101.101.2, port2, 00:02:25
Routing table for VRF=20
C
       10.102.102.0/24 is directly connected, port3
B
       192.168.102.0/24 [20/0] via 10.102.102.2, port2, 00:01:50
```

<!-- page 741 -->
**4.** Check the BGP summary:

```
# get router info bgp summary
VRF 10 BGP router identifier 10.101.101.1, local AS number 65000
BGP table version is 1
2 BGP AS-PATH entries
0 BGP community entries
Neighbor
                       V
                               AS
                                               MsgRcvd MsgSent TblVer
                                                                      InQ
                                                                              OutQ Up/Down
                                                                                              State/PfxRcd
10.101.101.2
               4
                       65101
                                       4
                                                      4
                                                                      2
                                                                                      0
                                                                                              0
                                                                                                      00:02
Total number of neighbors 1
VRF 10 BGP router identifier 10.101.101.1, local AS number 65000
BGP table version is 1
2 BGP AS-PATH entries
0 BGP community entries
Neighbor
                       V
                               AS
                                               MsgRcvd MsgSent TblVer
                                                                      InQ
                                                                              OutQ Up/Down
                                                                                              State/PfxRcd
10.102.102.2
               4
                       65102
                                       3
                                                      3
                                                                      1
                                                                                      0
                                                                                              0
                                                                                                      00:01
Total number of neighbors 1
```

### BGP example 2: use overlapping subnets

Building on BGP example 1: update VRF neighbors on page 738, example 2 includes two additional interfaces assigned to different VRFs: port4 belongs to VRF 10, and port5 belongs to VRF 20. The IP address and subnet configuration on port4 and port5 are identical, resulting in subnet overlap.

<!-- page 742 -->

The hub needs to selectively advertise the overlapping prefix through BGP only to the peer within VRF 10. By default, the `config network` command of BGP does not advertise prefix on a per-VRF basis.

Thus to achieve selective route advertisement to a BGP peer belonging to specific VRF, route maps can be used.

**To configure the hub:**

**1.** Allow configuration of subnet overlap:

```
config system settings
    set allow-subnet-overlap enable
end
```

**2.** Configure IP addresses on port4 and port5:

```
config system interface
    edit "port4"
        set ip 192.168.103.1 255.255.255.0
    next
end
config system interface
    edit "port5"
        set ip 192.168.103.1 255.255.255.0
    next
end
```

**3.** Put port4 into VRF 10 and port5 into VRF 20:

```
config system interface
    edit "port4"
        set vrf 10
    next
end
config system interface
    edit "port5"
        set vrf 20
    next
end
```

**4.** Advertise the overlapped subnet inside BGP using the `config network` command. By default, prefix 192.168.103.0/24 is advertised to BGP peers of all VRFs.

```
config router bgp
    set as 65000
    config neighbor
        edit "10.101.101.2"
            set soft-reconfiguration enable
            set interface "port4"
            set remote-as 65101
            set update-source "port4"
        next
        edit "10.102.102.2"
            set soft-reconfiguration enable
            set interface "port3"
            set remote-as 65102
            set update-source "port3"
        next
    end
    config network
        edit 1
            set prefix 192.168.103.0 255.255.255.0
        next
    end
end
```

<!-- page 743 -->
**To verify the routing table before using route-map:**

**1.** Verify that the routing table on Branch 101 displays only BGP routes:

```
# get router info routing-table bgp
Routing table for VRF=0
B
        192.168.103.0/24 [20/0] via 10.102.102.1, port2, 00:17:04, [1/0]
```

**2.** Verify that the routing table on Branch 102 displays only BGP routes:

```
# get router info routing-table bgp
Routing table for VRF=0
B
        192.168.103.0/24 [20/0] via 10.101.101.1, port2, 00:18:48
```

**To use a route map to advertise a prefix for each VRF:**

**1.** Configure `route-map` on hub to match VRF 10:

```
config router route-map
    edit "VRF_10"
        config rule
            edit 1
                set match-vrf 10
            next
        end
    next
end
```

**2.** Use `route-map` inside hub's BGP configuration (that is, inside the `config network` command) to selectively advertise a prefix 192.168.103.0/24 to BGP peers that belong to VRF 10 (that is, Branch 101):

```
config router bgp
    set as 65000
    config neighbor
        edit "10.101.101.2"
            set soft-reconfiguration enable
            set interface "port4"
            set remote-as 65101
            set update-source "port4"
        next
        edit "10.102.102.2"
            set soft-reconfiguration enable
            set interface "port3"
            set remote-as 65102
            set update-source "port3"
        next
    end
    config network
        edit 1
            set prefix 192.168.103.0 255.255.255.0
            set route-map "VRF_10"
        next
    end
end
```

<!-- page 744 -->
**To verify the routing table after using route-map:**

**1.** Verify the routing table on Branch 101:

```
# get router info routing-table bgp
Routing table for VRF=0
B
        192.168.103.0/24 [20/0] via 10.102.102.1, port2, 00:17:04, [1/0]
```

**2.** Check the routing table on Branch 102. The routes are not advertised to BGP peer belonging to VRF 20.

```
# get router info routing-table bgp
No route available
```

**3.** Verify advertised BGP routes on hub on per-neighbor basis:

```
# get router info bgp neighbors 10.101.101.2 advertised-routes
VRF 10 BGP table version is 1, local router ID is 192.168.103.1
Status codes: s suppressed, d damped, h history, * valid, > best, i - internal
Origin codes: i - IGP, e - EGP, ? - incomplete
   Network
                    Next Hop
                                        Metric
                                                  LocPrf Weight RouteTag Path
*> 192.168.103.0
                    10.101.101.1
                                                 100
                                                      32768
                                                                   0 i <-/->
Total number of prefixes 1
# get router info bgp neighbors 10.102.102.2 advertised-routes
% No prefix for neighbor 10.102.102.2
```

### OSPF

OSPF routes in VRFs work the same as BGP: the interface that OSPF is using is added to the VRF.

<!-- page 745 -->

**To configure the hub:**

**1.** Configure OSPF:

```
config router ospf
    set router-id 1.1.1.1
    config area
        edit 0.0.0.0
        next
    end
    config ospf-interface
        edit Branch101
            set interface “port2”
            set dead-interval 40
            set hello-interval 10
        next
        edit Branch102
            set dead-interval 40
            set hello-interval 10
        next
    end
    config network
        edit 0
            set prefix 10.101.101.0 255.255.255.0
        next
        edit 0
            set prefix 10.102.102.0 255.255.255.0
        next
        edit 0
            set prefix 192.168.1.0 255.255.255.0
        next
    end
end
```

**2.** Put the interfaces into VRF:

```
config system interface
    edit port2
        set vrf 10
    next
    edit port3
        set vrf 20
    next
end
```

**To configure branch 101:**

```
config router ospf
    set router-id 101.101.101.101
    config area
        edit 0.0.0.0
        next
    end
    config ospf-interface
        edit HUB
            set interface port2
            set dead-interval 40
            set hello-interval 10
        next
    end
    config network
        edit 0
            set prefix 10.101.101.0 255.255.255.0
        next
        edit 0
            set prefix 192.168.101.0 255.255.255.0
        next
    end
end
```

<!-- page 746 -->
**To check the routing table and OSPF summary:**

```
# get router info routing-table ospf
# get router info ospf interface
```

### Static route

Static routes in VRFs work the same as BGP and OSPF because the interface that the static route is using is added to the VRF.

**To add a VRF ID in a static route in the GUI:**

**1.** Configure the interface: **a.** Go to *Network > Interfaces*. **b.** Click *Create New > Interface* or *Edit* an existing interface. **c.** Enter a value in the *VRF ID* field. **d.** Configure the other settings as needed. **e.** Click *OK*. **2.** Add a static route to VRF. For example, using blackhole: **a.** Go to *Network > Static Routes*. **b.** Click *Create New* and select the type of static route. **c.** Enter a *Subnet*. **d.** In the *Interface* field, select *Blackhole*. **e.** In the *VRF ID* field, enter the ID created in step one. **f.** Click *OK*.

<!-- page 747 -->

**To add a VRF ID in a static route in the CLI:**

**1.** Configure the interface:

```
config system interface
    edit port2
        set vrf 10
    next
end
```

**2.** Add a static route to the VRF. For example, using blackhole:

```
config router static
    edit 3
        set dst 0.0.0.0/0
        set blackhole enable
        set vrf 10
    next
end
```

A static route can also be added to the VRF when using an IPsec interface by enabling VPN ID with IPIP encapsulation. See SD-WAN segmentation over a single overlay on page 1462 for more information.

**To add a static route to the VRF when using IPsec:**

```
config vpn ipsec phase1-interface
    edit "vpn1"
        set interface "port2"
        set auto-discovery-receiver enable
        set encapsulation vpn-id-ipip
        set remote-gw 1.1.101.1
        set psksecret ******
    next
end
config router static
    edit 1
        set dst 10.32.0.0 255.224.0.0
        set device "vpn1"
        set vrf 10
    next
end
```

**To check the routing table:**

```
# get router info routing-table static
```

<!-- page 748 -->
## Route leaking between VRFs with BGP

Route leaking allows you to configure communication between VRFs. If route leaking is not configured, then the VRFs are isolated. This example shows route leaking with BGP using virtual inter-VDOM links.

In this example, a hub FortiGate forms BGP neighbors with two branches. It learns the networks 192.168.101.0/24 and 192.168.102.0/24 from the neighbors and separates them into VRF 10 and VRF 20.

To leak the learned routes to each other, an inter-VDOM link (IVL) is formed. An IVL normally bridges two VDOMs, but in this case the links reside on the same VDOM and are used to bridge the two VRFs. NPU inter-VDOM links could also be used on models that support it to deliver better performance.

You can use the following command to enable NPU inter-VDOM links:

```
config system global
    set single-vdom-npuvlink enable
end
```

After entering this command, the NPU inter-VDOM links (npu0_vlink0, npu0_vlink1, and so on) are visible from the GUI and CLI and you can configure them to send traffic between VRFs.

VRF 10 has a leaked route to 192.168.102.0/24 on IVL *link-10-20-0*, and VRF 20 has a leaked route to 192.168.101.0/24 on IVL *link-10-20-1*,

**To configure route leaking:**

**1.** Allow interface subnets to use overlapping IP addresses:

```
config system settings
    set allow-subnet-overlap enable
end
```

**2.** Configure the inter-VDOM links:

```
config system vdom-link
    edit link-10-20-
    next
end
```

**3.** Configure the interface settings:

```
config system interface
    edit link-10-20-0
        set vdom "root"
        set vrf 10
        set ip 10.1.1.1/30
    next
    edit link-10-20-1
        set vdom "root"
        set vrf 20
        set ip 10.1.1.2/30
    next
end
```

<!-- page 749 -->
**4.** Create the prefix lists: These objects define the subnet and mask that are leaked.

```
config router prefix-list
    edit VRF10_Route
        config rule
            edit 1
                set prefix 192.168.101.0 255.255.255.0
            next
        end
    next
    edit VRF20_Route
        config rule
            edit 1
                set prefix 192.168.102.0 255.255.255.0
            next
        end
    next
end
```

**5.** Create the route map: The route map can be used to group one or more prefix lists.

```
config router route-map
    edit "Leak_from_VRF10_to_VRF20"
        config rule
            edit 1
                set match-ip-address "VRF10_Route"
            next
        end
    next
    edit "Leak_from_VRF20_to_VRF10"
        config rule
            edit 1
                set match-ip-address "VRF20_Route"
            next
        end
    next
end
```

**6.** Configure the VRF leak in BGP, specifying a source VRF, destination VRF, and the route map to use:

<!-- page 750 -->

Leaking using a VDOM-link requires bi-directional configuration. A leak-target entry must be configured under each VRF, one leaking from VRF 10 to VRF 20, and a separate one leaking from VRF 20 to VRF 10.

```
config router bgp
    config vrf
        edit "10"
            config leak-target
                edit "20"
                    set route-map "Leak_from_VRF10_to_VRF20"
                    set interface "link-10-20-0"
                next
            end
        next
        edit "20"
            config leak-target
                edit "10"
                    set route-map "Leak_from_VRF20_to_VRF10"
                    set interface "link-10-20-1"
                next
            end
        next
    end
end
```

**7.** Create policies to allow traffic between the VRFs. Without a policy permitting traffic on the route between the VRFs, the VRFs are still isolated.

## Route leaking between multiple VRFs

In this example, routing leaking between three VRFs in a star topology is configured. This allows the solution to be scaled to more VRFs without building full mesh, one-to-one connections between each pair of VRFs. VLAN subinterfaces are created on VDOM links to connect each VRF to the central VRF, allowing routes to be leaked from a VRF to the central VRF, and then to the other VRFs. Static routes are used for route leaking in this example.

For instructions on creating route leaking between two VRFs, see Route leaking between VRFs with BGP on page 748.

<!-- page 751 -->

**Physical topology:**

**Logical topology:**

In this example, a specific route is leaked from each of the VRFs to each of the other VRFs. VLAN subinterfaces are created based on VDOM links to connect each VRF to the core VRF router.

NPU inter-VDOM links are used to accelerate traffic between VRFs. The setup could be configured by creating non-NPU VDOM links, but this is not recommended as these links are not offloaded to the NPU.

This example includes using the `single-vdom-npuvlink` option of the `config system` `global` command to enable NPU inter-VDOM links. You can also enable NPU inter-VDOM links by enabling multi-VDOM mode. Enabling multi-VDOM mode just to support VRF route leaking is not recommended.

<!-- page 752 -->

**To configure the FortiGate:**

**1.** Enable NPU inter-VDOM links:

```
config system global
    set single-vdom-npuvlink enable
end
```

You can enter the following command to view the NPU inter-VDOM links that are now available:

```
# show system interface
config system interface
    ...
    edit "npu0_vlink0"
        set vdom "root"
        set type physical
    next
    edit "npu0_vlink1"
        set vdom "root"
        set type physical
    next
    ...
end
```

**2.** Allow interface subnets to use overlapping IP addresses:

```
config vdom
    edit root
        config system settings
            set allow-subnet-overlap enable
        end
```

**3.** Configure the inter-connecting VLAN subinterfaces between VRF based on VDOM-LINK:

```
config system interface
    edit "vlink0_Vlan_10"
        set vdom "root"
        set vrf 10
        set ip 10.1.1.1 255.255.255.252
        set allowaccess ping https ssh http
        set alias "vlink0_Vlan_10"
        set role lan
        set interface "npu0_vlink0"
        set vlanid 10
    next
    edit "vlink1_Vlan_10"
        set vdom "root"
        set vrf 31
        set ip 10.1.1.2 255.255.255.252
        set allowaccess ping https ssh http
        set alias "vlink1_Vlan_10"
        set role lan
        set interface "npu0_vlink1"
        set vlanid 10
    next
    edit "vlink0_Vlan_11"
        set vdom "root"
        set vrf 11
        set ip 11.1.1.1 255.255.255.252
        set allowaccess ping https ssh http
        set alias "vlink0_Vlan_11"
        set role lan
        set interface "npu0_vlink0"
        set vlanid 11
    next
    edit "vlink1_Vlan_11"
        set vdom "root"
        set vrf 31
        set ip 11.1.1.2 255.255.255.252
        set allowaccess ping https ssh http
        set alias "vlink1_Vlan_11"
        set role lan
        set interface "npu0_vlink1"
        set vlanid 11
    next
    edit "vlink0_Vlan_12"
        set vdom "root"
        set vrf 12
        set ip 12.1.1.1 255.255.255.252
        set allowaccess ping https ssh http
        set alias "vlink0_Vlan_12"
        set role lan
        set interface "npu0_vlink0"
        set vlanid 12
    next
    edit "vlink1_Vlan_12"
        set vdom "root"
        set vrf 31
        set ip 12.1.1.2 255.255.255.252
        set allowaccess ping https ssh http
        set alias "vlink1_Vlan_12"
        set role lan
        set interface "npu0_vlink1"
        set vlanid 12
    next
end
```

<!-- page 753 -->
**4.** Configure a zone to allow intrazone traffic between VLANs in the central VRF:

```
config system zone
    edit "Core-VRF-Router"
        set intrazone allow
        set interface "vlink1_Vlan_10" "vlink1_Vlan_11" "vlink1_Vlan_12"
    next
end
```

<!-- page 754 -->
**5.** Add allow policies for the VRF31 core router:

```
config firewall policy
    edit 0
        set name "any_to_core_vrf31"
        set srcintf "any"
        set dstintf "Core-VRF-Router"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set logtraffic all
    next
    edit 0
        set name "core_vrf31_to_any"
        set srcintf "Core-VRF-Router"
        set dstintf "any"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set logtraffic all
    next
end
```

**6.** Configure VRF10, VRF11, and VRF12 on the Internal and WAN VLAN sub-interfaces:

```
config system interface
    edit "Internal_VRF10"
        set vdom "root"
        set vrf 10
        set ip 172.16.10.1 255.255.255.0
        set allowaccess ping https ssh http
        set alias "Internal_VRF10"
        set role lan
        set interface "internal"
        set vlanid 10
    next
    edit "Internal_VRF11"
        set vdom "root"
        set vrf 11
        set ip 172.16.11.1 255.255.255.0
        set allowaccess ping https ssh http
        set alias "Internal_VRF11"
        set role lan
        set interface "internal"
        set vlanid 11
    next
    edit "Internal_VRF12"
        set vdom "root"
        set vrf 12
        set ip 172.16.12.1 255.255.255.0
        set allowaccess ping https ssh http
        set alias "Internal_VRF12"
        set role lan
        set interface "internal"
        set vlanid 12
    next
    edit "wan1_VRF10"
        set vdom "root"
        set vrf 10
        set ip 202.100.10.1 255.255.255.0
        set allowaccess ping
        set alias "wan1_VRF10"
        set role wan
        set interface "wan1"
        set vlanid 10
    next
    edit "wan1_VRF11"
        set vdom "root"
        set vrf 11
        set ip 202.100.11.1 255.255.255.0
        set allowaccess ping
        set alias "wan1_VRF11"
        set role wan
        set interface "wan1"
        set vlanid 11
    next
    edit "wan1_VRF12"
        set vdom "root"
        set vrf 12
        set ip 202.100.12.1 255.255.255.0
        set allowaccess ping
        set alias "wan1_VRF12"
        set role wan
        set interface "wan1"
        set vlanid 12
    next
end
```

<!-- page 755 -->
**7.** Configure static routing and route leaking between each VRF and Core-VRF-Router:

```
config router static
    edit 1
        set dst 172.16.10.0 255.255.255.0
        set gateway 10.1.1.1
        set device "vlink1_Vlan_10"
        set comment "VRF31_Core_Router"
    next
    edit 2
        set dst 172.16.11.0 255.255.255.0
        set gateway 11.1.1.1
        set device "vlink1_Vlan_11"
        set comment "VRF31_Core_Router"
    next
    edit 3
        set dst 172.16.12.0 255.255.255.0
        set gateway 12.1.1.1
        set device "vlink1_Vlan_12"
        set comment "VRF31_Core_Router"
    next
    edit 4
        set dst 172.16.11.0 255.255.255.0
        set gateway 10.1.1.2
        set device "vlink0_Vlan_10"
        set comment "VRF10_Route_Leaking"
    next
    edit 5
        set dst 172.16.12.0 255.255.255.0
        set gateway 10.1.1.2
        set device "vlink0_Vlan_10"
        set comment "VRF10_Route_Leaking"
    next
    edit 6
        set dst 172.16.10.0 255.255.255.0
        set gateway 11.1.1.2
        set device "vlink0_Vlan_11"
        set comment "VRF11_Route_Leaking"
    next
    edit 7
        set dst 172.16.12.0 255.255.255.0
        set gateway 11.1.1.2
        set device "vlink0_Vlan_11"
        set comment "VRF11_Route_Leaking"
    next
    edit 8
        set dst 172.16.10.0 255.255.255.0
        set gateway 12.1.1.2
        set device "vlink0_Vlan_12"
        set comment "VRF12_Route_Leaking"
    next
    edit 9
        set dst 172.16.11.0 255.255.255.0
        set gateway 12.1.1.2
        set device "vlink0_Vlan_12"
        set comment "VRF12_Route_Leaking"
    next
    edit 10
        set gateway 202.100.10.254
        set device "wan1_VRF10"
        set comment "VRF10_Default_Route"
    next
    edit 11
        set gateway 202.100.11.254
        set device "wan1_VRF11"
        set comment "VRF11_Default_Route"
    next
    edit 12
        set gateway 202.100.12.254
        set device "wan1_VRF12"
        set comment "VRF12_Default_Route"
    next
end
```

<!-- page 757 -->
In the GUI, go to *Network > Static Routes* to view the static routes:

**8.** Configure firewall policies for VRF10, VRF11, and VRF12

```
config firewall policy
    edit 6
        set name "VRF10_to_Internet_Policy"
        set srcintf "Internal_VRF10"
        set dstintf "wan1_VRF10"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set nat enable
    next
    edit 7
        set name "VRF10_to_VRF_Leaking_Route"
        set srcintf "Internal_VRF10"
        set dstintf "vlink0_Vlan_10"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set logtraffic all
    next
    edit 8
        set name "VRF_Leaking_Route_to_VRF10"
        set srcintf "vlink0_Vlan_10"
        set dstintf "Internal_VRF10"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set logtraffic all
    next
    edit 9
        set name "VRF11_to_Internet_Policy"
        set srcintf "Internal_VRF11"
        set dstintf "wan1_VRF11"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set nat enable
    next
    edit 10
        set name "VRF11_to_VRF_Leaking_Route"
        set srcintf "Internal_VRF11"
        set dstintf "vlink0_Vlan_11"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set logtraffic all
    next
    edit 11
        set name "VRF_Leaking_Route_to_VRF11"
        set srcintf "vlink0_Vlan_11"
        set dstintf "Internal_VRF11"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set logtraffic all
    next
    edit 12
        set name "VRF12_to_Internet_Policy"
        set srcintf "Internal_VRF12"
        set dstintf "wan1_VRF12"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set nat enable
    next
    edit 13
        set name "VRF12_to_VRF_Leaking_Route"
        set uuid 92bccf8e-b27b-51eb-3c56-6d5259af6299
        set srcintf "Internal_VRF12"
        set dstintf "vlink0_Vlan_12"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set logtraffic all
    next
    edit 14
        set name "VRF_Leaking_Route_to_VRF12"
        set srcintf "vlink0_Vlan_12"
        set dstintf "Internal_VRF12"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set logtraffic all
    next
end
```

<!-- page 759 -->
In the GUI, go to *Policy & Objects > Firewall Policy* to view the policies.

**To check the results:**

**1.** On the FortiGate, check the routing table to see each VRF:

```
# get router info routing-table all
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP
       O - OSPF, IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2
       i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area
       * - candidate default
Routing table for VRF=0
C
        10.6.30.0/24 is directly connected, mgmt
Routing table for VRF=10
S*
        0.0.0.0/0 [10/0] via 202.100.10.254, wan1_VRF10
C
        10.1.1.0/30 is directly connected, vlink0_Vlan_10
C
        172.16.10.0/24 is directly connected, Internal_VRF10
S
        172.16.11.0/24 [10/0] via 10.1.1.2, vlink0_Vlan_10
S
        172.16.12.0/24 [10/0] via 10.1.1.2, vlink0_Vlan_10
C
        202.100.10.0/24 is directly connected, wan1_VRF10
Routing table for VRF=11
S*
        0.0.0.0/0 [10/0] via 202.100.11.254, wan1_VRF11
C
        11.1.1.0/30 is directly connected, vlink0_Vlan_11
S
        172.16.10.0/24 [10/0] via 11.1.1.2, vlink0_Vlan_11
C
        172.16.11.0/24 is directly connected, Internal_VRF11
S
        172.16.12.0/24 [10/0] via 11.1.1.2, vlink0_Vlan_11
C
        202.100.11.0/24 is directly connected, wan1_VRF11
Routing table for VRF=12
S*
        0.0.0.0/0 [10/0] via 202.100.12.254, wan1_VRF12
C
        12.1.1.0/30 is directly connected, vlink0_Vlan_12
S
        172.16.10.0/24 [10/0] via 12.1.1.2, vlink0_Vlan_12
S
        172.16.11.0/24 [10/0] via 12.1.1.2, vlink0_Vlan_12
C
        172.16.12.0/24 is directly connected, Internal_VRF12
C
        202.100.12.0/24 is directly connected, wan1_VRF12
Routing table for VRF=31
C
        10.1.1.0/30 is directly connected, vlink1_Vlan_10
C
        11.1.1.0/30 is directly connected, vlink1_Vlan_11
C
        12.1.1.0/30 is directly connected, vlink1_Vlan_12
S
        172.16.10.0/24 [10/0] via 10.1.1.1, vlink1_Vlan_10
S
        172.16.11.0/24 [10/0] via 11.1.1.1, vlink1_Vlan_11
S
        172.16.12.0/24 [10/0] via 12.1.1.1, vlink1_Vlan_12
```

<!-- page 760 -->
**2.** From the FW10-PC:

```
# ifconfig ens32
ens32: flags=4163<UP,BROADCAST,RUNNING,MULTICAST>
                                                  mtu 1500
        inet 172.16.10.100
                            netmask 255.255.255.0
                                                  broadcast 172.16.10.255
        inet6 fe80::dbed:c7fe:170e:e61c
                                         prefixlen 64
                                                      scopeid 0x20<link>
        ether 00:0c:29:2a:3a:17
                                 txqueuelen 1000
                                                 (Ethernet)
        RX packets 1632
                         bytes 160001 (156.2 KiB)
        RX errors 0
                     dropped 52
                                 overruns 0
                                             frame 0
        TX packets 2141
                         bytes 208103 (203.2 KiB)
        TX errors 0
                     dropped 0 overruns 0
                                           carrier 0
                                                     collisions 0
# route -n
Kernel IP routing table
Destination
                Gateway
                                Genmask
                                                Flags Metric Ref
                                                                   Use Iface
0.0.0.0
                172.16.10.1
                                0.0.0.0
                                                UG
                                                     100
                                                            0
                                                                     0 ens32
172.16.10.0
                0.0.0.0
                                255.255.255.0
                                                U
                                                     100
                                                            0
                                                                     0 ens32
192.168.122.0
                0.0.0.0
                                255.255.255.0
                                                U
                                                     0
                                                            0
                                                                     0 virbr0
```

**a.** Ping a public IP address through VRF10:

```
# ping 8.8.8.8
PING 8.8.8.8 (8.8.8.8) 56(84) bytes of data.
64 bytes from 8.8.8.8: icmp_seq=1 ttl=113 time=4.33 ms
64 bytes from 8.8.8.8: icmp_seq=2 ttl=113 time=4.17 ms
64 bytes from 8.8.8.8: icmp_seq=3 ttl=113 time=4.04 ms
^C
--- 8.8.8.8 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2002ms
rtt min/avg/max/mdev = 4.049/4.188/4.336/0.117 ms
```

<!-- page 761 -->
**b.** Ping the internet gateway through VRF10:

```
# ping 202.100.10.254
PING 202.100.10.254 (202.100.10.254) 56(84) bytes of data.
64 bytes from 202.100.10.254: icmp_seq=1 ttl=254 time=0.294 ms
64 bytes from 202.100.10.254: icmp_seq=2 ttl=254 time=0.225 ms
64 bytes from 202.100.10.254: icmp_seq=3 ttl=254 time=0.197 ms
^C
--- 202.100.10.254 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2000ms
rtt min/avg/max/mdev = 0.197/0.238/0.294/0.044 ms
```

**c.** Ping the FW11-PC on VRF11 from VRF10:

```
# ping 172.16.11.100
PING 172.16.11.100 (172.16.11.100) 56(84) bytes of data.
64 bytes from 172.16.11.100: icmp_seq=1 ttl=61 time=0.401 ms
64 bytes from 172.16.11.100: icmp_seq=2 ttl=61 time=0.307 ms
64 bytes from 172.16.11.100: icmp_seq=3 ttl=61 time=0.254 ms
64 bytes from 172.16.11.100: icmp_seq=4 ttl=61 time=0.277 ms
64 bytes from 172.16.11.100: icmp_seq=5 ttl=61 time=0.262 ms
^C
--- 172.16.11.100 ping statistics ---
5 packets transmitted, 5 received, 0% packet loss, time 3999ms
rtt min/avg/max/mdev = 0.254/0.300/0.401/0.054 ms
```

**3.** On the FortiGate, sniff traffic between VRF10 and VRF11:

```
# diagnose sniffer packet any "icmp and host 172.16.11.100" 4 l 0
interfaces=[any]
filters=[icmp and host 172.16.11.100]
10.086656 Internal_VRF10 in 172.16.10.100 -> 172.16.11.100: icmp: echo request
10.086705 vlink0_Vlan_10 out 172.16.10.100 -> 172.16.11.100: icmp: echo request
10.086706 npu0_vlink0 out 172.16.10.100 -> 172.16.11.100: icmp: echo request
10.086711 vlink1_Vlan_10 in 172.16.10.100 -> 172.16.11.100: icmp: echo request
10.086739 vlink1_Vlan_11 out 172.16.10.100 -> 172.16.11.100: icmp: echo request
10.086740 npu0_vlink1 out 172.16.10.100 -> 172.16.11.100: icmp: echo request
10.086744 vlink0_Vlan_11 in 172.16.10.100 -> 172.16.11.100: icmp: echo request
10.086929 Internal_VRF11 out 172.16.10.100 -> 172.16.11.100: icmp: echo request
10.086930 internal out 172.16.10.100 -> 172.16.11.100: icmp: echo request
10.087053 Internal_VRF11 in 172.16.11.100 -> 172.16.10.100: icmp: echo reply
10.087061 vlink0_Vlan_11 out 172.16.11.100 -> 172.16.10.100: icmp: echo reply
10.087062 npu0_vlink0 out 172.16.11.100 -> 172.16.10.100: icmp: echo reply
10.087066 vlink1_Vlan_11 in 172.16.11.100 -> 172.16.10.100: icmp: echo reply
10.087071 vlink1_Vlan_10 out 172.16.11.100 -> 172.16.10.100: icmp: echo reply
10.087072 npu0_vlink1 out 172.16.11.100 -> 172.16.10.100: icmp: echo reply
10.087076 vlink0_Vlan_10 in 172.16.11.100 -> 172.16.10.100: icmp: echo reply
10.087176 Internal_VRF10 out 172.16.11.100 -> 172.16.10.100: icmp: echo reply
10.087177 internal out 172.16.11.100 -> 172.16.10.100: icmp: echo reply
^C
20 packets received by filter
0 packets dropped by kernel
```

<!-- page 762 -->
## VRF with IPv6

IPv6 routes support VRF. Static, connected, OSPF, and BGP routes can be isolated in different VRFs. BGP IPv6 routes can be leaked from one VRF to another.

```
config router bgp
    config vrf6
        edit <origin vrf-id>
            config leak-target
                edit <target vrf-id>
                    set route-map <route-map>
                    set interface <interface>
                next
            end
        next
    end
end
```

The origin or target VRF ID is an integer value from 0 - 31.

```
config router static6
    edit <id>
        set vrf <vrf-id>
    next
end
```

### Using a VRF leak on BGP

In this example, the route 2000:5:5:5::/64 learned from Router 1 is leaked to VRF 20 through the interface vlan552. Conversely, the route 2009:3:3:3::/64 learned from Router 2 is leaked to VRF 10 through interface vlan55.

<!-- page 763 -->

**To configure VRF leaking in BGP:**

**1.** Configure the BGP neighbors:

```
config router bgp
    set as 65412
    config neighbor
        edit "2000:10:100:1::1"
            set activate disable
            set remote-as 20
            set update-source "R150"
        next
        edit "2000:10:100:1::5"
            set activate disable
            set soft-reconfiguration enable
            set interface "R160"
            set remote-as 20
        next
    end
end
```

**2.** Configure the VLAN interfaces:

```
config system interface
    edit "vlan55"
        set vdom "root"
        set vrf 10
        set ip 55.1.1.1 255.255.255.0
        set device-identification enable
        set role lan
        set snmp-index 51
        config ipv6
            set ip6-address 2000:55::1/64
        end
        set interface "npu0_vlink0"
        set vlanid 55
    next
    edit "vlan552"
        set vdom "root"
        set vrf 20
        set ip 55.1.1.2 255.255.255.0
        set device-identification enable
        set role lan
        set snmp-index 53
        config ipv6
            set ip6-address 2000:55::2/64
        end
        set interface "npu0_vlink1"
        set vlanid 55
    next
end
```

**3.** Configure the IPv6 prefixes:

<!-- page 764 -->

```
config router prefix-list6
    edit "1"
        config rule
            edit 1
                set prefix6 2000:5:5:5::/64
                unset ge
                unset le
            next
        end
    next
    edit "2"
        config rule
            edit 1
                set prefix6 2009:3:3:3::/64
                unset ge
                unset le
            next
        end
    next
end
```

**4.** Configure the route maps:

```
config router route-map
    edit "from106"
        config rule
            edit 1
                set match-ip6-address "1"
            next
        end
    next
    edit "from206"
        config rule
            edit 1
                set match-ip6-address "2"
            next
        end
    next
end
```

**5.** Configure the IPv6 route leaking (leak route 2000:5:5:5::/64 learned from Router 1 to VRF 20, then leak route 2009:3:3:3::/64 learned from Router 2 to VRF 10):

```
config router bgp
    config vrf6
        edit "10"
            config leak-target
                edit "20"
                    set route-map "from106"
                    set interface "vlan55"
                next
            end
        next
        edit "20"
            config leak-target
                edit "10"
                    set route-map "from206"
                    set interface "vlan552"
                next
            end
        next
    end
end
```

<!-- page 765 -->
**To verify the VRF leaking:**

**1.** Check the routing table before the leak:

```
# get router info6 routing-table bgp
Routing table for VRF=10
B
        2000:5:5:5::/64 [20/0] via fe00::2000:0000:0000:00, R150, 00:19:45
Routing table for VRF=20
B
        2008:3:3:3::/64 [20/0] via fe00::3000:0000:0000:00, R160, 00:18:49
B
        2009:3:3:3::/64 [20/0] via fe00::3000:0000:0000:00, R160, 00:18:49
```

**2.** Check the routing table after the leak:

```
# get router info6 routing-table bgp
Routing table for VRF=10
B
        2000:5:5:5::/64 [20/0] via fe00::2000:0000:0000:0, R150, 00:25:45
B
        2009:3:3:3::/64 [20/0] via fe80::10:0000:0000:4245, vlan55, 00:00:17
Routing table for VRF=20
B
        2000:5:5:5::/64 [20/0] via fe80::10:0000:0000:4244, vlan552, 00:00:16
B
        2008:3:3:3::/64 [20/0] via fe00::3000:0000:0000:00, R160, 00:24:49
B
        2009:3:3:3::/64 [20/0] via fe00::3000:0000:0000:00, R160, 00:24:49
```

### Using VRF on a static route

In this example, a VRF is defined on static route 22 so that it will only appear in the VRF 20 routing table.

**To configure the VRF on the static route:**

```
config router static6
    edit 22
        set dst 2010:2:2:2::/64
        set blackhole enable
        set vrf 20
    next
end
```

<!-- page 766 -->
## IBGP and EBGP support in VRF

Support is included for internal and external border gateway protocols (IBGP and EBGP) in virtual routing and forwarding (VRF).

FortiGate can establish neighbor connections with other FortiGates or routers, and the learned routes are put into different VRF tables according to the neighbor's settings.

This example uses the following topology:

- BGP routes learned from the Router1 neighbor are put into vrf10.

- BGP routes learned from the Router2 neighbor are put into vrf20.

**To configure this example:**

```
config system interface
    edit port1
        set vrf 10
    next
    edit port2
        set vrf 20
    next
end
config router bgp
    config neighbor
        edit "192.168.1.1"
            set update-source port1
        next
        edit "192.168.2.1"
            set interface port2
        next
    end
end
```

### Results

Using the above topology:

<!-- page 767 -->

- Both Router1 and Router2 establish OSPF and BGP neighbor with the FortiGate.

- Router1 advertises 10.10.1.0/24 into OSPF and 10.10.2.0/24 into BGP.

- Router2 advertises 20.20.1.0/24 into OSPF and 20.20.2.0/24 into BGP.

When port1 and port2 have not set VRF, all of the routing is in VRF=0:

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
        0.0.0.0/0 [5/0] via 10.0.1.254, port9
C
        10.0.1.0/24 is directly connected, port9
O
        10.10.1.0/24 [110/10] via 192.168.1.1, port1, 00:18:31
B
        10.10.2.0/24 [20/200] via 192.168.1.1, port1, 00:01:31
O
        20.20.1.0/22 [110/10] via 192.168.2.1, port2, 00:19:05
B
        20.20.2.0/24 [20/200] via 192.168.2.1, port2, 00:01:31
C
        192.168.1.0/24 is directly connected, port1
C
        192.168.2.0/24 is directly connected, port2
```

After VRF is set for BGP, BGP routes are added to the VRF tables along with OSPF and connected routes:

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
        0.0.0.0/0 [5/0] via 10.0.1.254, port9
C
        10.0.1.0/24 is directly connected, port9
Routing table for VRF=10
O
        10.10.1.0/24 [110/10] via 192.168.1.1, port1, 00:18:31
B
        10.10.2.0/24 [20/200] via 192.168.1.1, port1, 00:01:31
C
        192.168.1.0/24 is directly connected, port1
Routing table for VRF=20
O
        20.20.1.0/22 [110/10] via 192.168.2.1, port2, 00:19:05
B
        20.20.2.0/24 [20/200] via 192.168.2.1, port2, 00:01:31
C
        192.168.2.0/24 is directly connected, port2
```

### BGP neighbor groups

This feature is also supported in the BGP neighbor groups. For example:

<!-- page 768 -->

```
config router bgp
    config neighbor-group
        edit "FGT"
            set update-source "port1"
        next
    end
    config neighbor-range
        edit 1
            set prefix 172.16.201.0 255.255.255.0
            set neighbor-group "FGT"
        next
    end
end
```

Note that the `set interface` command is not supported.

## Support cross-VRF local-in and local-out traffic for local services

When local-out traffic such as SD-WAN health checks, SNMP, syslog, and so on are initiated from an interface on one VRF and then pass through interfaces on another VRF, the reply traffic will be successfully forwarded back to the original VRF.

VRF 0 is a special VRF. By default, all routing is done in VRF 0. So all routes in different VRFs, such as VRF 10 or VRF 20, will all be included in VRF 0. VRF 0 cannot be used in the cross-VRF case. For local-in and local-out traffic, all routes relating to one VRF are isolated from other VRFs so interfaces in one VRF cannot reach interfaces in a different VRF, except for VRF 0.

### Example

In this example, there is an NPU inter-VDOM link that is configured on the root VDOM. Two VLANs, vrf10 and vrf20, are created on either ends of the NPU inter-VDOM link, each belonging to a different VRF.

When pinging from the vrf10 interface in VRF 10 to the destination server 172.16.202.2, since there is a single static route for VRF 10 with a gateway of vrf20/10.32.70.2, traffic is sent to the next hop and subsequently routed through port12 to the server.

<!-- page 769 -->

As seen in the sniffer trace, the ICMP replies are received on port12 in VRF 20, then pass through vrf20, and are ultimately forwarded back to vrf10 in VRF 10. The traffic flow demonstrates that local-out traffic sourced from one VRF passing through another VRF can return back to the original VRF.

**To configure cross-VRF local-out traffic for local services:**

**1.** Configure the interfaces:

```
config system interface
    edit "vrf10"
        set vdom "root"
        set vrf 10
        set ip 10.32.70.1 255.255.255.0
        set allowaccess ping
        set device-identification enable
        set role lan
        set snmp-index 35
        set interface "npu0_vlink0"
        set vlanid 22
    next
    edit "vrf20"
        set vdom "root"
        set vrf 20
        set ip 10.32.70.2 255.255.255.0
        set allowaccess ping
        set device-identification enable
        set role lan
        set snmp-index 36
        set interface "npu0_vlink1"
        set vlanid 22
    next
    edit "port12"
        set vdom "root"
        set vrf 20
        set ip 172.16.202.1 255.255.255.0
        set allowaccess ping https ssh snmp http telnet fgfm radius-acct probe-response fabric
ftm speed-test
        set type physical
        set alias "TO_FGT_D_port22"
        set snmp-index 14
        config ipv6
            set ip6-address 2003:172:16:202::1/64
            set ip6-allowaccess ping
        end
    next
end
```

**2.** Configure the firewall policy:

```
config firewall policy
    edit 1
        set srcintf "vrf20"
        set dstintf "port12"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set srcaddr6 "all"
        set dstaddr6 "all"
        set schedule "always"
        set service "ALL"
    next
end
```

<!-- page 770 -->
**3.** Configure the static route:

```
config router static
    edit 2
        set gateway 10.32.70.2
        set distance 3
        set device "vrf10"
    next
end
```

**To test the configuration:**

**1.** Execute a ping from the vrf10 interface in VRF 10 to the destination server (172.16.202.2):

```
# execute ping-options interface vrf10
# execute ping 172.16.202.2
PING 172.16.202.2 (172.16.202.2): 56 data bytes
64 bytes from 172.16.202.2: icmp_seq=0 ttl=254 time=0.1 ms
64 bytes from 172.16.202.2: icmp_seq=1 ttl=254 time=0.0 ms
--- 172.16.202.2 ping statistics ---
2 packets transmitted, 2 packets received, 0% packet loss
round-trip min/avg/max = 0.0/0.0/0.1 ms
```

**2.** Run a sniffer trace on 172.16.202.2 for ICMP:

```
# diagnose sniffer packet any "host 172.16.202.2 and icmp" 4
interfaces=[any]
filters=[host 172.16.202.2 and icmp]
3.393920 vrf10 out 10.32.70.1 -> 172.16.202.2: icmp: echo request
3.393922 npu0_vlink0 out 10.32.70.1 -> 172.16.202.2: icmp: echo request
3.393927 vrf20 in 10.32.70.1 -> 172.16.202.2: icmp: echo request
3.393943 port12 out 10.32.70.1 -> 172.16.202.2: icmp: echo request
3.393977 port12 in 172.16.202.2 -> 10.32.70.1: icmp: echo reply
3.393987 vrf20 out 172.16.202.2 -> 10.32.70.1: icmp: echo reply
3.393988 npu0_vlink1 out 172.16.202.2 -> 10.32.70.1: icmp: echo reply
3.393993 vrf10 in 172.16.202.2 -> 10.32.70.1: icmp: echo reply
4.393941 vrf10 out 10.32.70.1 -> 172.16.202.2: icmp: echo request
4.393942 npu0_vlink0 out 10.32.70.1 -> 172.16.202.2: icmp: echo request
4.393948 vrf20 in 10.32.70.1 -> 172.16.202.2: icmp: echo request
4.393957 port12 out 10.32.70.1 -> 172.16.202.2: icmp: echo request
4.393980 port12 in 172.16.202.2 -> 10.32.70.1: icmp: echo reply
4.393987 vrf20 out 172.16.202.2 -> 10.32.70.1: icmp: echo reply
4.393987 npu0_vlink1 out 172.16.202.2 -> 10.32.70.1: icmp: echo reply
4.393994 vrf10 in 172.16.202.2 -> 10.32.70.1: icmp: echo reply
```

<!-- page 771 -->
## Support specific VRF ID for local-out traffic

A Virtual Routing and Forwarding (VRF) instance can be specified for local-out traffic to provide traffic segregation, optimized routing, and enhanced policy enforcement.

The following configuration commands include the option to set a VRF instance number:

```
config system interface
    edit "port2"
        set dhcp-relay-vrf-select
    next
end
```

| `dhcp-relay-vrf-select` `<integer>` | VRF ID used for connection to sever. Set VRF instance number (0 to 511, default = 0). |
|---|---|

```
config system settings
  set dhcp-proxy-vrf-select <integer>
end
```

| `dhcp-proxy-vrf-select` `<integer>` | VRF ID used for connection to sever. Set VRF instance number (0 to 511, default = 0). |
|---|---|

```
config system dns
    set vrf-select <integer>
end
config system fortiguard
    set vrf-select <integer>
end
config system snmp community
  edit <id>
    config hosts
        edit <id>
          set vrf-select <integer>
        next
    config hosts6
        edit <id>
            set vrf-select <integer>
        next
    next
end
config system snmp user
    edit <name>
        set vrf-select <integer>
    next
end
config system email-server
    set vrf-select <integer>
end
config system vdom-dns
    set vrf-select <integer>
end
config system external-resource
    set vrf-select <integer>
end
config system fortindr
    set vrf-select <integer>
end
config system central-management
    set vrf-select <integer>
end
config system netflow|vdom-netflow
    config collectors
        edit <id>
            set vrf-select
        next
    next
end
config system ntp
    config ntpserver
        edit <id>
            set vrf-select <integer>
        next
    next
end
config system fortisandbox
    set vrf-select <integer>
end
config log syslogd setting
    set vrf-select <integer>
end
config log fortiguard setting
    set vrf-select <integer>
end
config log disk setting
    set vrf-select <integer>
end
config log tacacs+accounting setting
    set vrf-select <integer>
end
config log fortianalyzer|fortianalyzer2|fortianalyzer3|fortianalyzer-cloud setting
    set vrf-select <integer>
end
config system dns-database
    edit <name>
        set vrf-select <integer>
    end
end
config user external-identity-provider
    edit <name>
        set vrf-select <integer>
    end
end
config user fsso
    edit <name>
        set vrf-select <integer>
    end
end
config user ldap
    edit <name>
        set vrf-select <integer>
    end
end
config user radius
    edit <name>
        set vrf-select <integer>
        config accounting-server
            edit <id>
                set vrf-select <integer>
            end
        end
    end
end
config user tacacs+
    edit <name>
        set vrf-select <integer>
    end
end
config vpn certificate setting
    set vrf-select <integer>
end
config vpn kmip-server
    edit <name>
        set vrf-select <integer>
    end
end
```

<!-- page 774 -->
| `vrf-select <integer>` | VRF ID used for connection to sever. Set VRF instance number (0 to 511, default = 0). |
|---|---|

The following execute commands now include the option to specify a VRF instance number:

```
# execute ping-options vrf <integer>
# execute ping6-options vrf <integer>
# execute traceroute-options vrf <integer>
```

| `vrf <integer>` | VRF ID (0 to 511). |
|---|---|

The following execute command now includes the option to specify a VRF instance number:

```
# execute tracert6 -v <integer>
```

| `-v <integer>` | VRF ID (0 to 511). |
|---|---|

The following diagnose commands now include the option to specify a VRF instance number:

```
# diagnose ip proute match <dst> <src> <iif> <proto> <dport> <sport> <vrf>
# diagnose ipv6 proute match <dst> <src> <iif> <proto> <dport> <sport> <vrf>
# diagnose test authserver radius-direct <server_name or IP> <port number (0 default port)> <udp |
tcp | tls> <secret> <pap | chap | mschap | mschap2> <vrf> <user> <password
```

| `vrf <integer>` | VRF ID (0 to 511). |
|---|---|

### Example 1: RADIUS server and VRF ID

In this example, the local-out traffic flows through the VRF interface to its destination. The VRF server can be reached by port1 (VRF 22), but not port2 (VRF 0).

<!-- page 775 -->

**To configure a VRF ID for a RADIUS server:**

**1.** Specify a VRF ID for the RADIUS server:

```
config user radius
    edit "FAC"
        set server "192.168.100.129"
        set secret ftntxxxxxx
        set password-renewal disable
        set vrf-select 22
    next
end
```

**2.** Get the static routing table:

```
# get router info routing-table static
Routing table for VRF=0
S*
        0.0.0.0/0 [5/0] via 10.100.1.249, npu0_vlink0, [1/0]
S
        192.168.100.0/24 [10/0] via 172.16.205.11, port2, [1/0]
Routing table for VRF=22
S*
        0.0.0.0/0 [2/0] via 172.16.200.254, port1, [1/0]
```

### Example 2: ping command and VRF ID

In this example, the local-out traffic flows through the VRF interface to its destination. IP address 3.3.3.3 can be reached by port1 (VRF 22).

**To use a VRF ID with ping:**

**1.** Get the static routing table:

```
# get router info routing-table static
Routing table for VRF=0
S*
        0.0.0.0/0 [5/0] via 10.100.1.249, npu0_vlink0, [1/0]
S
        3.3.3.0/24 [10/0] via 172.16.205.11, port2, [1/0]
S
        192.168.100.0/24 [10/0] via 172.16.205.11, port2, [1/0]
Routing table for VRF=22
S*
        0.0.0.0/0 [2/0] via 172.16.200.254, port1, [1/0]
```

**2.** Specify a VRF ID for the interface with ping access allowed:

```
config system interface
    edit "loop2"
        set vdom "root"
        set vrf 22
        set ip 1.1.1.2 255.255.255.255
        set allowaccess ping https http
        set type loopback
        set snmp-index 84
    next
end
```

<!-- page 776 -->
**3.** Execute the ping command:

```
# execute ping-options vrf 22
# execute ping-options source 1.1.1.2
# execute ping 3.3.3.3
PING 3.3.3.3 (3.3.3.3): 56 data bytes
64 bytes from 3.3.3.3: icmp_seq=0 ttl=255 time=0.1 ms
```

### Example 3: traceroute command and VRF ID

The VRF ID can be used with the `traceroute` command.

**To use a VRF ID with traceroute:**

**1.** Get the routing table details for IP address 3.3.3.3:

```
# get router info routing-table details 3.3.3.3
Routing table for VRF=0
Routing entry for 3.3.3.3/32
  Known via "ospf", distance 110, metric 10200, best
  Last update 05:53:57 ago
  * vrf 0 172.16.203.2, via agg1
Routing table for VRF=22
Routing entry for 3.3.3.3/32
  Known via "ospf", distance 110, metric 11000, best
  Last update 05:31:31 ago
  * vrf 22 172.16.200.4, via port1
  * vrf 22 172.16.200.40, via port1
```

**2.** Execute a traceroute for VRF 22:

```
# execute traceroute 3.3.3.3
VRF 22, traceroute to 3.3.3.3 (3.3.3.3), 32 hops max, 3 probe packets per hop, 84 byte packets
 1
    3.3.3.3
             0.135 ms
                       0.090 ms
                                 0.073 ms
```

### Example 4: diagnose command and VRF ID

Like the other examples in this topic, port1 is in VRF 22, and port2 is in VRF 0. This example demonstrates how the `diagnose ip proute match` command works with and without a specified VRF ID.

<!-- page 777 -->

**To use a VRF ID with a diagnose command:**

**1.** Configure the router policy for port1 and port2:

```
config router policy
    edit 1
        set dst "23.23.23.23/255.255.255.255"
        set gateway 172.16.200.55
        set output-device "port1"
    next
    edit 2
        set dst "23.23.23.23/255.255.255.255"
        set gateway 172.16.205.11
        set output-device "port2"
    next
end
```

**2.** Run the `diagnose firewall proute list` command:

```
# diagnose firewall proute list
list route policy info(vf=root):
id=1(0x01) dscp_tag=0xfc 0xfc flags=0x0 tos=0x00 tos_mask=0x00 protocol=0 port=src(0->0):dst
(0->0) iif=0(any)
path(1): oif=7(port1) gwy=172.16.200.55
source wildcard(1): 0.0.0.0/0.0.0.0
destination wildcard(1): 23.23.23.23/255.255.255.255
hit_count=1 rule_last_used=2024-10-11 15:40:23
id=2(0x02) dscp_tag=0xfc 0xfc flags=0x0 tos=0x00 tos_mask=0x00 protocol=0 port=src(0->0):dst
(0->0) iif=0(any)
path(1): oif=8(port2) gwy=172.16.205.11
source wildcard(1): 0.0.0.0/0.0.0.0
destination wildcard(1): 23.23.23.23/255.255.255.255
hit_count=2 rule_last_used=2024-10-11 15:40:39
```

**3.** Run the `diagnose ip route match` command without a VRF ID: When the VRF is not specified, VRF 0 is used, and it will match port2.

```
# diagnose ip proute match 23.23.23.23 2.2.2.22 port4 6 23 23
dst=23.23.23.23 src=2.2.2.22 smac=00:00:00:00:00:00 iif=10 protocol=6 sport=23 dport=23 vrf=-1
id=00000002 type=Policy Route
seq-num=2 oif=8(port2)flags=0x0
```

**4.** Run the `diagnose ip route match` command with a VRF ID: When VRF 22 is specified, it will match policy route with port1, which is in VRF 22:

```
# diagnose ip proute match 23.23.23.23 2.2.2.22 port4 6 23 23 22
dst=23.23.23.23 src=2.2.2.22 smac=00:00:00:00:00:00 iif=10 protocol=6 sport=23 dport=23 vrf=22
id=00000001 type=Policy Route
seq-num=1 oif=7(port1)flags=0x0
```

<!-- page 778 -->
