---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Network"
title: "Virtual routing and forwarding"
pages: [889, 939]
---

# Virtual routing and forwarding

<!-- page 889 -->

Virtual Routing and Forwarding (VRF) is used to divide the FortiGate's routing functionality (layer 3), including interfaces, routes, and forwarding tables, into separate units. Packets are only forwarded between interfaces that have the same VRF.

An exception applies to VRF 0. When traffic that is destined for a local IP (IP assigned to an interface) in another VRF comes into an interface in VRF 0, the packet is considered a local-in packet in VRF 0 and is allowed to pass.

VDOMs divide the FortiGate into two or more complete and independent virtual units that include all FortiGate functions. VDOMs can be used for routing segmentation, but that should not be the only reason to implement them when a less complex solution (VRFs) can be used. VDOMs also support administration boundaries, but VRFs do not.

Up to 512 VRFs can be configured per VDOM for any device, but only ten VDOMs can be configured by default on a FortiGate (more VDOMs can be configured on larger devices with additional licenses).

- Implementing VRF on page 889

- VRF name support on page 891

- VRF routing support on page 894

- Route leaking between VRFs with BGP on page 904

- Route leaking between multiple VRFs on page 912

- VRF with IPv6 on page 923

- IBGP and EBGP support in VRF on page 927

- Support cross-VRF local-in and local-out traffic for local services on page 929

- Support specific VRF ID for local-out traffic on page 932

## Implementing VRF

VRFs are always enabled and, by default, all routing is done in VRF 0. To use additional VRFs, assign a VRF ID to an interface. All routes relating to that interface are isolated to that VRF specific routing table. Interfaces in one VRF cannot reach interfaces in a different VRF.

If some traffic does have to pass between VRFs, route leaking can be used. See Route leaking between VRFs with BGP on page 904.

<!-- page 890 -->

Starting in FortiOS 8.0.0, VRF 0 has VRF isolation by nature. Routes from non-zero VRFs are no longer copied into VRF 0, so VRF 0 only contains its own routes. Local-out traffic initiated by a daemon uses routes in VRF 0 by default, and the session is created in VRF 0. To use a non-zero VRF's route for a local-out connection, the daemon must explicitly specify the VRF to be used. If the outgoing interface is set to a non-zero VRF interface, the VRF must be set explicitly to match that interface's VRF; it is no longer inferred automatically. For local-in/out traffic, all routes relating to one VRF are isolated from other VRFs, including VRF 0, so interfaces in one VRF cannot reach interfaces in a different VRF. Starting in FortiOS 8.0.0, the previous cross-VRF local-in behavior where traffic destined for a local IP in one VRF was forwarded from another VRF through a vdom-link is no longer supported. Use a source IP in the same VRF as the receiving interface instead. For more information, see Route leaking between multiple VRFs on page 912.

Go to *System > Feature Visibility*. Search for and enable *Advanced Routing* to configure VRFs.

**To configure a VRF ID on an interface in the GUI:**

**1.** Go to *Network > Interfaces* and click *Create New > Interface*. **2.** Enter a value in the VRF ID field. **3.** Configure the other settings as needed.

**4.** Click *OK*. **5.** To add the VRF column in the interface table, click the gear icon, select *VRF*, and click *Apply*.

<!-- page 891 -->

**To configure a VRF ID on an interface in the CLI:**

```
config system interface
    edit interface42
        ...
        set vrf 14
    next
end
```

## VRF name support

VRF configurations support user-defined names alongside VRF IDs, allowing routing commands to display names and numeric identifiers for improved clarity and manageability in multi-VRF environments.

**To configure a VRF name:**

```
config router vrf
    edit <VRF ID>
        set *name <string>
    next
end
```

| **Parameter** | **Description** |
|---|---|
| `*name <string>` | Name of the VRF. |

### Example

In this example, user-defined names are given to VRF ID 1 and VRF ID 2. Later in the example, VRF ID 0 is also given a name. The user-defined names are visible in routing commands.

**To add a name to a VRF ID:**

**1.** Create a name for the VRF ID 1:

```
config router vrf
    edit 1
        set name VVV1
    next
end
```

**2.** Create a name for the VRF ID 2:

```
  config router vrf
     edit 2
         set name VVV2
    next
end
```

<!-- page 892 -->
**3.** View the names in the BGP routing table:

```
# get router info routing-table bgp
Routing table for VRF=0
B
        10.200.1.0/24 [200/0] via 10.200.1.1 tag 100 (recursive via vd2-1 tunnel 11.1.1.11),
00:05:08
                                                    (recursive via vd2-2 tunnel 111.1.1.11),
00:05:08, [1/0]
B
        10.200.1.101/32 [200/0] via 10.200.1.1 tag 100 (recursive via vd2-1 tunnel 11.1.1.11),
00:05:04
                                                      (recursive via vd2-2 tunnel
111.1.1.11), 00:05:04, [1/0]
Routing table for VRF=VVV1(1)
B V
        10.200.1.0/24 [200/0] via 10.200.1.1 tag 100 (recursive via vd2-1 tunnel 11.1.1.11),
00:05:08
                                                    (recursive via vd2-2 tunnel 111.1.1.11),
00:05:08, [1/0]
B V
        33.1.1.0/24 [200/0] via 10.200.1.101 tag 100 (recursive via vd2-1 tunnel 11.1.1.11),
00:05:04
                                                    (recursive via vd2-2 tunnel 111.1.1.11),
00:05:04, [1/0]
Routing table for VRF=VVV2(2)
B V
        10.200.1.0/24 [200/0] via 10.200.1.1 tag 100 (recursive via vd2-1 tunnel 11.1.1.11),
00:05:07
                                                    (recursive via vd2-2 tunnel 111.1.1.11),
00:05:07, [1/0]
B V
        33.1.1.0/24 [200/0] via 10.200.1.101 tag 100 (recursive via vd2-1 tunnel 11.1.1.11),
00:05:03
                                                    (recursive via vd2-2 tunnel 111.1.1.11),
00:05:03, [1/0]
```

**4.** View the names in the BGP scan results:

```
# get router info bgp scan
BGP VRF: (Default) VRF_ID 0
BGP scan interval is 60
Current BGP nexthop cache:
 10.200.1.1 valid [IGP metric 0]
 10.200.1.101 valid recursive [IGP metric 0]
 2001::10:200:1:1 valid [IGP metric 0]
 2001::10:200:1:101 valid recursive [IGP metric 0]
BGP VRF: VVV1 VRF_ID 1
BGP scan interval is 60
Current BGP nexthop cache:
BGP VRF: VVV2 VRF_ID 2
BGP scan interval is 60
Current BGP nexthop cache:
```

<!-- page 893 -->
**5.** View the BGP summary:

```
# get router info bgp summary
VRF 0 BGP router identifier 10.200.1.100, local AS number 65100
BGP table version is 2
Neighbor
           V
                     AS MsgRcvd MsgSent
                                          TblVer
                                                 InQ OutQ Up/Down
                                                                   State/PfxRcd
10.200.1.1 4
                  65100
                            106
                                    103
                                               1
                                                   0
                                                        0 00:07:11
                                                                          2
Total number of neighbors 1
```

**6.** Create a name for VRF 0:

```
config router vrf
    edit 0
        set name VVV0
    next
end
```

**7.** View the name in the BGP summary:

```
# get router info bgp summary
VRF VVV0(0) BGP router identifier 10.200.1.100, local AS number
65100
BGP table version is 2
Neighbor
           V
                     AS MsgRcvd MsgSent
                                          TblVer
                                                 InQ OutQ Up/Down
                                                                   State/PfxRcd
10.200.1.1 4
                  65100
                            113
                                    110
                                               1
                                                   0
                                                        0 00:07:40
                                                                          2
Total number of neighbors 1
```

**8.** View the names in the BGP network information:

```
# get router info bgp network
Status codes: s suppressed, d damped, h history, * valid, > best, i - internal,
              S Stale
Origin codes: i - IGP, e - EGP, ? - incomplete
VRF VVV0(0) BGP table version is 2, local router ID is 10.200.1.100
   Network
                    Next Hop
                                        Metric
                                                  LocPrf Weight RouteTag Path
*>i10.200.1.0/24
                    10.200.1.1
                                    0
                                                 100
                                                          0
                                                                   0 i <0/1>
*> 10.200.1.100/32
                    0.0.0.0
                                                 100
                                                      32768
                                                                   0 i <0/1>
*>i10.200.1.101/32
                    10.200.1.1
                                    0
                                                 100
                                                          0
                                                                   0 i <0/1>
Total number of prefixes 3
VRF VVV1(1) BGP table version is 1, local router ID is 10.200.1.100, 2 VRF
routes
   Network
                    Next Hop
                                        Metric
                                                  LocPrf Weight RouteTag Path
*>i10.200.1.0/24
                    0.0.0.0
                                    0
                                                 100
                                                          0
                                                                   0 i <0/1>
*> 22.1.1.0/24
                    0.0.0.0
                                                 100
                                                      32768
                                                                   0 i <0/1>
*>i33.1.1.0/24
                    0.0.0.0
                                    0
                                                 100
                                                          0
                                                                   0 i <0/1>
Total number of prefixes 3
VRF VVV2(2) BGP table version is 1, local router ID is 10.200.1.100, 2 VRF routes
   Network
                    Next Hop
                                        Metric
                                                  LocPrf Weight RouteTag Path
*>i10.200.1.0/24
                    0.0.0.0
                                    0
                                                 100
                                                          0
                                                                   0 i <0/1>
*> 22.1.1.0/24
                    0.0.0.0
                                                 100
                                                      32768
                                                                   0 i <0/1>
*>i33.1.1.0/24
                    0.0.0.0
                                    0
                                                 100
                                                          0
                                                                   0 i <0/1>
Total number of prefixes 3
```

<!-- page 894 -->
**9.** View the names in the BGP network information:

```
# get router info bgp network 33.1.1.0/24
VRF VVV1(1) BGP routing table entry for 33.1.1.0/24
Paths: (1 available, best #1, table Default-IP-Routing-Table)
  Not advertised to any peer
  Original VRF VVV0(0) external duplicated
  Local
    0.0.0.0 from 10.200.1.1 (10.200.1.101)
      Origin IGP distance 200 metric 0, tag 100, localpref 100, valid, internal, best
      Extended Community: RT:1:1
      Originator: 10.200.1.101, Cluster list: 10.200.1.1
      Advertised Path ID: 1
      Last update: Tue May
                            5 08:59:02 2026
VRF VVV2(2) BGP routing table entry for 33.1.1.0/24
Paths: (1 available, best #1, table Default-IP-Routing-Table)
  Not advertised to any peer
  Original VRF VVV0(0) external
duplicated
  Local
    0.0.0.0 from 10.200.1.1 (10.200.1.101)
      Origin IGP distance 200 metric 0, tag 100, localpref 100, valid, internal, best
      Extended Community: RT:2:1
      Originator: 10.200.1.101, Cluster list: 10.200.1.1
      Advertised Path ID: 1
      Last update: Tue May
                            5 08:59:02 2026
```

## VRF routing support

VRF supports static routing, OSPF, and BGP. Other routing protocols require using VDOMs.

<!-- page 895 -->

### BGP

The following BGP examples are provided:

- BGP example 1: update VRF neighbors on page 895

- BGP example 2: use overlapping subnets on page 898

VRF-based BGP does not support configuring multiple BGP neighbors that share the same (overlapping) IP address. Under `config router bgp > config neighbor`, the neighbor IP address is unique for each entry, so a distinct second neighbor cannot be created with the same IP even when it uses a different `update-source` interface or belongs to a different VRF. To establish BGP peerings to the same neighbor IP from multiple isolated routing instances, use VDOMs. Each VDOM runs an independent BGP process with its own routing table, allowing the same neighbor IP to be configured in different VDOMs without conflict. For selective per-VRF advertisement of overlapping network statements, route maps with `match-vrf` can be used (see BGP example 2: use overlapping subnets on page 898).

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

<!-- page 896 -->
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

<!-- page 897 -->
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

<!-- page 898 -->
### BGP example 2: use overlapping subnets

Building on BGP example 1: update VRF neighbors on page 895, example 2 includes two additional interfaces assigned to different VRFs: port4 belongs to VRF 10, and port5 belongs to VRF 20. The IP address and subnet configuration on port4 and port5 are identical, resulting in subnet overlap.

The hub needs to selectively advertise the overlapping prefix through BGP only to the peer within VRF 10. By default, the `config network` command of BGP does not advertise prefix on a per-VRF basis.

Thus to achieve selective route advertisement to a BGP peer belonging to specific VRF, route maps can be used.

<!-- page 899 -->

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

<!-- page 900 -->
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

<!-- page 901 -->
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

<!-- page 902 -->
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

<!-- page 903 -->
**To check the routing table and OSPF summary:**

```
# get router info routing-table ospf
# get router info ospf interface
```

### Static route

Static routes in VRFs work the same as BGP and OSPF because the interface that the static route is using is added to the VRF.

**To add a VRF ID in a static route in the GUI:**

**1.** Configure the interface: **a.** Go to *Network > Interfaces*. **b.** Click *Create New > Interface* or *Edit* an existing interface. **c.** Enter a value in the *VRF ID* field. **d.** Configure the other settings as needed. **e.** Click *OK*. **2.** Add a static route to VRF. For example, using blackhole: **a.** Go to *Network > Static Routes*. **b.** Click *Create New* and select the type of static route. **c.** Enter a *Subnet*. **d.** In the *Interface* field, select *Blackhole*. **e.** In the *VRF ID* field, enter the ID created in step one. **f.** Click *OK*.

**To add a VRF ID in a static route in the CLI:**

**1.** Configure the interface:

```
config system interface
    edit port2
        set vrf 10
    next
end
```

<!-- page 904 -->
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

A static route can also be added to the VRF when using an IPsec interface by enabling VPN ID with IPIP encapsulation. See SD-WAN segmentation over a single overlay on page 1725 for more information.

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

## Route leaking between VRFs with BGP

FortiOS supports VRF route leaking via BGP, allowing routes learned dynamically from external BGP neighbors to be selectively shared between VRFs using prefix lists and route maps. FortiOS 8.0 simplifies this by making VDOM link interfaces optional — routes can now be leaked directly between VRFs without any intermediary link interface.

**Background:** Prior to FortiOS 8.0, BGP VRF leaking required a VDOM link interface to be created and assigned to each participating VRF. The `set interface` option under `leak-target` pointed to this link, and leaking had to be configured in both directions. This approach was functional but added configuration overhead and created two sessions per cross-VRF flow.

**How it works:** BGP learns routes from external neighbors and installs them into the appropriate VRF routing tables. The `config vrf` section under `config router bgp` defines which routes are leaked between VRFs and in

<!-- page 905 -->

which direction, controlled by route maps. In FortiOS 8.0, `set interface` under `leak-target` is optional. When omitted, the leaked route uses the egress interface of the source VRF directly, and leaking can be configured in one direction only. A `skip-vrf-match` option on the firewall policy is required so that reply traffic entering on the destination VRF's interface can be matched back to the original cross-VRF session.

For static route leaking between VRFs without BGP, see Route leaking between multiple VRFs on page 912.

### CLI syntax

### BGP VRF leak-target

```
config router bgp
    config vrf
        edit <source-vrf-id>
            config leak-target
                edit <target-vrf-id>
                    set route-map <map-name>
                    set interface <interface>
                next
            end
        next
    end
end
```

| **Parameter** | **Description** | **Values / Default** |
|---|---|---|
| `source-vrf-id` | VRF that routes are leaked from. | VRF ID (string) |
| `target-vrf-id` | VRF that the matched routes are installed into. | VRF ID (string) |
| `route-map` | Route map used to filter and/or modify which routes are leaked. | Route map name |
| `interface` | Egress interface for leaked routes. **Optional in FortiOS 8.0.** When omitted, routes are leaked directly using the source VRF's egress interface. Leaking can then be one-directional. When specified (legacy), a VDOM link interface is used and bidirectional `leak-target` entries are required. | Interface name; optional |

### Prefix list

```
config router prefix-list
    edit <name>
        config rule
            edit <id>
                set prefix <subnet> <mask>
                set ge <prefix-length>
                set le <prefix-length>
            next
        end
    next
end
```

<!-- page 906 -->
| **Parameter** | **Description** | **Values / Default** |
|---|---|---|
| `prefix` | Subnet and mask to match | IP address and mask |
| `ge` | Minimum prefix length (greater than or equal) | 0–32; optional |
| `le` | Maximum prefix length (less than or equal) | 0–32; optional |

### Route map

```
config router route-map
    edit <name>
        config rule
            edit <id>
                set action [permit | deny]
                set match-ip-address <prefix-list-name>
            next
        end
    next
end
```

| **Parameter** | **Description** | **Values / Default** |
|---|---|---|
| `action` | Whether to permit or deny matched routes | `permit` / `deny`; default `permit` |
| `match-ip-address` | Prefix list used to match routes by destination | Prefix list name |

### Firewall policy — skip-vrf-match

```
config firewall policy
    edit <id>
        set skip-vrf-match [enable | disable]
    next
end
```

| **Parameter** | **Description** | **Values / Default** |
|---|---|---|
| `skip-vrf-match` | When enabled, reply traffic is matched to its session without checking that the ingress VRF matches the session's VRF. Required for cross-VRF sessions using direct BGP route leaking. | `enable` / `disable`; default `disable` |

<!-- page 907 -->

### Scope and limitations

- `skip-vrf-match enable` is required on firewall policies that handle cross-VRF traffic when using direct BGP route leaking. Without it, reply traffic will not match the existing session and will be dropped.

- When `set interface` is omitted from `leak-target`, leaking is one-directional. To allow traffic in both directions, configure a `leak-target` entry in each VRF.

- Directly leaked BGP routes should not be used for local-out traffic from FortiGate management daemons. Daemons must use `vrf-select` to explicitly target the appropriate VRF.

- The VDOM-link method remains functional in FortiOS 8.0. It may be preferred when NPU hardware offload for inter-VRF traffic is required. See Appendix: Legacy VDOM-link method on page 911.

### Example: BGP route leaking between two VRFs

In this example, a hub FortiGate forms BGP neighbor sessions with two branch FortiGates. The hub learns `192.168.101.0/24` from Branch 1 (installed into VRF 10) and `192.168.102.0/24` from Branch 2 (installed into VRF 20). Route leaking is configured so that each VRF also receives the other's learned route, allowing hosts across both branches to communicate through the hub.

Using the FortiOS 8.0 direct leaking method, no VDOM link interfaces are required. Prefix lists and route maps control which routes are leaked.

Routes learned by BGP in each VRF are leaked to the other VRF directly, without any VDOM link interface.

### Pre-requisites

- FortiOS 8.0 or later

- BGP configured with external neighbors on VRF 10 (Branch 1) and VRF 20 (Branch 2)

- VRF 10 and VRF 20 assigned to their respective interfaces

### Configuration steps

**1.** (Optional) Allow overlapping subnets between VRFs If VRF subnets overlap, enable subnet overlap on the VDOM:

```
config system settings
    set allow-subnet-overlap enable
end
```

**2.** Create prefix lists Prefix lists define which routes are eligible for leaking. Each prefix list targets one branch's subnet.

<!-- page 908 -->

```
config router prefix-list
    edit "VRF10_Route"
        config rule
            edit 1
                set prefix 192.168.101.0 255.255.255.0
            next
        end
    next
    edit "VRF20_Route"
        config rule
            edit 1
                set prefix 192.168.102.0 255.255.255.0
            next
        end
    next
end
```

**3.** Create route maps Route maps reference the prefix lists and control which routes are leaked between VRFs. A route map is required for each leaking direction.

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

**4.** Configure BGP VRF leak-target Configure leaking in both directions under `config router bgp`. The `set interface` line is omitted — routes are leaked directly without a VDOM link.

```
config router bgp
    config vrf
        edit "10"
            config leak-target
                edit "20"
                    set route-map "Leak_from_VRF10_to_VRF20"
                next
            end
        next
        edit "20"
            config leak-target
                edit "10"
                    set route-map "Leak_from_VRF20_to_VRF10"
                next
            end
        next
    end
end
```

<!-- page 909 -->
In FortiOS versions prior to 8.0, `set interface` was mandatory here and pointed to a VDOM link interface. In FortiOS 8.0, omitting it enables direct leaking. Bidirectional `leak-target` entries are still required to allow traffic in both directions.

**5.** Configure firewall policies Create policies between the VRF interfaces. The `skip-vrf-match enable` setting is required on each cross-VRF policy so that reply traffic entering on the destination VRF's interface is correctly matched to the existing session.

```
config firewall policy
    edit 1
        set name "VRF10_to_VRF20"
        set srcintf "port1"
        set dstintf "port2"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set skip-vrf-match enable
        set logtraffic all
    next
    edit 2
        set name "VRF20_to_VRF10"
        set srcintf "port2"
        set dstintf "port1"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set skip-vrf-match enable
        set logtraffic all
    next
end
```

<!-- page 910 -->
### Results / Output

**Routing table**

After BGP establishes neighbor sessions and the leak-target configuration takes effect, each VRF's routing table contains both the directly learned route and the leaked route from the other VRF:

```
# get router info routing-table all
Routing table for VRF=10
B
        192.168.101.0/24 [20/0] via <branch1-peer-ip>, port1
B D
        192.168.102.0/24 [20/0] via <branch2-peer-ip>, port2
Routing table for VRF=20
B D
        192.168.101.0/24 [20/0] via <branch1-peer-ip>, port1
B
        192.168.102.0/24 [20/0] via <branch2-peer-ip>, port2
```

**Note:** The `D` flag on a BGP route indicates it is a directly leaked route — installed in this VRF's table but egressing via an interface in another VRF.

**BGP leak-target state**

```
# get router info bgp network
```

Leaked routes appear in each VRF's BGP table alongside locally learned routes.

**Session table (single session per cross-VRF flow)**

```
# diagnose sys session list
session info: proto=6 duration=10 expire=3590 timeout=3600 skip_vrf flags=00000000
state=log may_dirty
statistic(bytes/packets/allow_err): org=520/5/1 reply=480/4/1 tuples=2
orgin->sink: org pre->post, reply pre->post
  dev=port1->port2 gwy=<branch2-host-ip>/<branch1-host-ip>
misc=0 policy_id=1 vd=0:10
```

A single session is created per cross-VRF flow. The `skip_vrf` flag confirms VRF matching is bypassed for reply traffic.

### Troubleshooting and debugging

### Leaked routes not appearing in the target VRF

**Symptom:** After configuring `leak-target`, the expected routes do not appear in the target VRF's routing table.

**Check:**

```
get router info bgp network
get router info routing-table all
```

<!-- page 911 -->
Verify the following:

- The BGP neighbor is established and the source route is learned (`get router info bgp summary`)

- The prefix list matches the exact subnet and mask of the learned route

- The route map references the correct prefix list and is applied in the correct `leak-target` entry

### Cross-VRF traffic is dropped on reply

**Symptom:** Traffic from VRF 10 reaches VRF 20, but replies are dropped.

**Cause:**`skip-vrf-match enable` is missing from the firewall policy. Reply traffic enters on VRF 20's interface but the session was created in VRF 10 context, causing a VRF mismatch drop.

**Fix:**

```
config firewall policy
    edit <policy-id>
        set skip-vrf-match enable
    next
end
```

### BGP neighbor is up but no routes are leaked

**Symptom:** BGP sessions are established and routes are in the routing table, but the leaked routes do not appear in the target VRF.

**Check route map and prefix list matching:**

```
diagnose ip router prefix-list detail <prefix-list-name>
diagnose ip router route-map detail <route-map-name>
```

Confirm the prefix list rule matches the subnet length exactly. A route learned as `192.168.101.0/24` will not match a prefix list entry of `192.168.101.0/24` with a `ge 25` constraint.

### Appendix: Legacy VDOM-link method

Prior to FortiOS 8.0, the `set interface` option under `leak-target` was mandatory and required a VDOM link interface in each participating VRF. The legacy configuration steps were:

**1.** Create the VDOM link pair:

```
config system vdom-link
    edit link-10-20-
    next
end
```

**2.** Assign each end of the link to its VRF:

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

<!-- page 912 -->
**3.** Reference the link interface in each `leak-target`:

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

This method remains functional in FortiOS 8.0 and may be used when NPU hardware offload of inter-VRF traffic is required (using `npu0_vlink` interfaces instead of software VDOM links). It is **not recommended** for new deployments due to the additional configuration complexity and the two-session-per-flow overhead.

## Route leaking between multiple VRFs

FortiOS 8.0 introduces a redesigned VRF route leaking mechanism that allows routes to be shared directly between VRFs without requiring VDOM links as intermediaries. This simplifies configuration, reduces session overhead, and makes large-scale multi-VRF deployments easier to manage.

**Background:** Prior to FortiOS 8.0, inter-VRF route leaking required VDOM link interfaces (typically NPU-accelerated vlinks) with VLAN subinterfaces to physically bridge VRFs together. Each cross-VRF traffic flow created two sessions, one in each VRF, and required bidirectional firewall policies on the vlink interfaces.

**How it works:** In FortiOS 8.0, the `set vrf` option is available on all static routes, allowing a route to be installed into a target VRF's routing table while using an egress interface that belongs to a different VRF. Traffic crosses VRF boundaries directly, creating a single session. A new `skip-vrf-match` option on firewall policies instructs the FortiGate to bypass VRF checking when matching the reply direction of a cross-VRF session, which is required for the return traffic to be associated with the correct session.

<!-- page 913 -->

### CLI syntax

### Static route with VRF leak target

```
config router static
    edit <id>
        set dst <subnet> <mask>
        set gateway <gateway-ip>
        set device <egress-interface>
        set vrf <target-vrf-id>
        set comment <string>
    next
end
```

| **Parameter** | **Description** | **Values / Default** |
|---|---|---|
| `dst` | Destination subnet to install in the target VRF's routing table | IP address and mask |
| `gateway` | Next-hop IP (optional for directly connected egress interfaces) | IP address |
| `device` | Egress interface — may belong to a different VRF than the one set in `vrf` | Interface name |
| `vrf` | VRF ID into which this route is installed | 0–511; default 0 |
| `comment` | Free-text label | String |

**Note:** In earlier FortiOS versions, `set vrf` was only available on blackhole routes and routes over VPN IPIP tunnels. In FortiOS 8.0 it is available for all static route types.

### BGP VRF leak-target (optional interface)

```
config router bgp
    config vrf
        edit <source-vrf-id>
            config leak-target
                edit <target-vrf-id>
                    set route-map <map-name>
                    set interface <interface>
                next
            end
        next
    end
end
```

| **Parameter** | **Description** | **Values / Default** |
|---|---|---|
| `route-map` | Route map to filter or modify leaked routes | Route map name |
| **Parameter** | **Description** | **Values / Default** |
| `interface` | Egress interface for leaked routes. **Optional in** **FortiOS 8.0** — if omitted, routes are leaked directly using the source VRF's egress interface | Interface name; optional |

<!-- page 914 -->

**Note:** When `set interface` is omitted under `leak-target`, leaking is one-directional only. VDOM-link-based leaking requires bidirectional configuration.

### Firewall policy — skip-vrf-match

```
config firewall policy
    edit <id>
        set skip-vrf-match [enable | disable]
    next
end
```

| **Parameter** | **Description** | **Values / Default** |
|---|---|---|
| `skip-vrf-match` | When enabled, reply traffic is matched to its session without checking that the ingress VRF matches the session's VRF. Required for cross-VRF sessions using direct route leaking. | `enable` / `disable`; default `disable` |

### VRF local IP isolation (optional)

```
config system settings
    set vrf-local-ip-isolation [enable | disable]
end
```

| **Parameter** | **Description** | **Values / Default** |
|---|---|---|
| `vrf-local-ip-` `isolation` | Controls whether local interface IP addresses are isolated per VRF. When disabled (default), all local IPs are reachable from all VRFs. When enabled, each local IP is only reachable from its own VRF. | `enable` / `disable`; default `disable` |

**Note:** Enable `vrf-local-ip-isolation` when interface IPs in one VRF could overlap with or conflict with transit traffic destinations in another VRF. See Scope and limitations on page 914 for details.

### Scope and limitations

- `skip-vrf-match enable` is required on any firewall policy that handles cross-VRF traffic using direct route leaking. Without it, reply traffic will not match the existing session and will be dropped.

- Directly leaked routes should not be used for local-out traffic from FortiGate management daemons, as reply traffic matching will fail. Daemons must use `vrf-select` to explicitly target a VRF.

- When `vrf-local-ip-isolation` is disabled (default in FortiOS 8.0), transit traffic in VRF=x may be incorrectly treated as local-in traffic if the destination IP matches a local interface address in any other VRF.

<!-- page 915 -->

Enable `vrf-local-ip-isolation` to prevent this.

- Cross-VRF traffic via policy-based routes (`input-vrf` / `output-vrf`) is no longer supported in FortiOS 8.0. Route leaking is the only supported mechanism.

- The VDOM-link method from earlier FortiOS versions remains functional in FortiOS 8.0 and can be used when NPU acceleration of inter-VRF traffic is required. However, it is no longer the recommended approach. See Appendix: Legacy VDOM-link method on page 923.

### Example: Route leaking between three VRFs (star topology)

This example configures route leaking between three VRFs — VRF10, VRF11, and VRF12 — using the FortiOS 8.0 direct leaking method. Each VRF has its own LAN and WAN interface. Static routes are leaked between VRFs so that hosts in each VRF can reach hosts in the other two. Each VRF also retains independent internet access through its own WAN interface.

This replaces the previous star topology design that used VDOM links and a central hub VRF (VRF31). The same reachability is achieved with fewer interfaces, fewer policies, and a single session per traffic flow.

Physical topology:

Logical topology - direct route leaking:

Each VRF's routing table contains leaked static routes pointing directly to the other VRFs' LAN interfaces, with no intermediary vlink interfaces required.

### Prerequisites

- FortiOS 8.0 or later

- Three VRFs configured (VRF10, VRF11, VRF12)

<!-- page 916 -->

- VLAN subinterfaces for LAN and WAN segments per VRF

### Configuration steps

**1.** (Optional) Allow overlapping subnets between VRFs If VRF LAN subnets overlap, enable subnet overlap on the VDOM:

```
config vdom
    edit root
        config system settings
            set allow-subnet-overlap enable
        end
    end
end
```

**2.** Configure LAN and WAN interfaces per VRF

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

<!-- page 917 -->
**3.** Configure static routes with direct VRF leaking. Default routes for internet access per VRF, plus leaked routes between VRFs:

```
config router static
    edit 1
        set gateway 202.100.10.254
        set device "wan1_VRF10"
        set comment "VRF10_Default_Route"
    next
    edit 2
        set gateway 202.100.11.254
        set device "wan1_VRF11"
        set comment "VRF11_Default_Route"
    next
    edit 3
        set gateway 202.100.12.254
        set device "wan1_VRF12"
        set comment "VRF12_Default_Route"
    next
    edit 4
        set dst 172.16.11.0 255.255.255.0
        set device "Internal_VRF11"
        set vrf 10
        set comment "Leak VRF11 LAN into VRF10"
    next
    edit 5
        set dst 172.16.12.0 255.255.255.0
        set device "Internal_VRF12"
        set vrf 10
        set comment "Leak VRF12 LAN into VRF10"
    next
    edit 6
        set dst 172.16.10.0 255.255.255.0
        set device "Internal_VRF10"
        set vrf 11
        set comment "Leak VRF10 LAN into VRF11"
    next
    edit 7
        set dst 172.16.12.0 255.255.255.0
        set device "Internal_VRF12"
        set vrf 11
        set comment "Leak VRF12 LAN into VRF11"
    next
    edit 8
        set dst 172.16.10.0 255.255.255.0
        set device "Internal_VRF10"
        set vrf 12
        set comment "Leak VRF10 LAN into VRF12"
    next
    edit 9
        set dst 172.16.11.0 255.255.255.0
        set device "Internal_VRF11"
        set vrf 12
        set comment "Leak VRF11 LAN into VRF12"
    next
end
```

<!-- page 918 -->
Routes with `set vrf` install the route into the specified VRF's routing table using the named egress interface, which may belong to a different VRF. In the routing table, directly leaked routes are marked with the `D` flag (for example, `S D`).

**4.** Configure firewall policies with skip-vrf-match. Cross-VRF policies require `skip-vrf-match enable` so that reply traffic — which re-enters on the destination VRF's interface — can be matched back to the original session.

```
config firewall policy
    edit 1
        set name "VRF10_to_Internet"
        set srcintf "Internal_VRF10"
        set dstintf "wan1_VRF10"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set nat enable
        set logtraffic all
    next
    edit 2
        set name "VRF11_to_Internet"
        set srcintf "Internal_VRF11"
        set dstintf "wan1_VRF11"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set nat enable
        set logtraffic all
    next
    edit 3
        set name "VRF12_to_Internet"
        set srcintf "Internal_VRF12"
        set dstintf "wan1_VRF12"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set nat enable
        set logtraffic all
    next
    edit 4
        set name "VRF10_to_VRF11"
        set srcintf "Internal_VRF10"
        set dstintf "Internal_VRF11"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set skip-vrf-match enable
        set logtraffic all
    next
    edit 5
        set name "VRF11_to_VRF10"
        set srcintf "Internal_VRF11"
        set dstintf "Internal_VRF10"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set skip-vrf-match enable
        set logtraffic all
    next
    edit 6
        set name "VRF10_to_VRF12"
        set srcintf "Internal_VRF10"
        set dstintf "Internal_VRF12"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set skip-vrf-match enable
        set logtraffic all
    next
    edit 7
        set name "VRF12_to_VRF10"
        set srcintf "Internal_VRF12"
        set dstintf "Internal_VRF10"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set skip-vrf-match enable
        set logtraffic all
    next
    edit 8
        set name "VRF11_to_VRF12"
        set srcintf "Internal_VRF11"
        set dstintf "Internal_VRF12"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set skip-vrf-match enable
        set logtraffic all
    next
    edit 9
        set name "VRF12_to_VRF11"
        set srcintf "Internal_VRF12"
        set dstintf "Internal_VRF11"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set skip-vrf-match enable
        set logtraffic all
    next
end
```

<!-- page 921 -->
### Results / Output

**Routing table**

```
# get router info routing-table all
Routing table for VRF=10
S*
        0.0.0.0/0 [10/0] via 202.100.10.254, wan1_VRF10
C
        172.16.10.0/24 is directly connected, Internal_VRF10
S D
        172.16.11.0/24 [10/0] via 0.0.0.0, Internal_VRF11
S D
        172.16.12.0/24 [10/0] via 0.0.0.0, Internal_VRF12
C
        202.100.10.0/24 is directly connected, wan1_VRF10
Routing table for VRF=11
S*
        0.0.0.0/0 [10/0] via 202.100.11.254, wan1_VRF11
S D
        172.16.10.0/24 [10/0] via 0.0.0.0, Internal_VRF10
C
        172.16.11.0/24 is directly connected, Internal_VRF11
S D
        172.16.12.0/24 [10/0] via 0.0.0.0, Internal_VRF12
C
        202.100.11.0/24 is directly connected, wan1_VRF11
Routing table for VRF=12
S*
        0.0.0.0/0 [10/0] via 202.100.12.254, wan1_VRF12
S D
        172.16.10.0/24 [10/0] via 0.0.0.0, Internal_VRF10
S D
        172.16.11.0/24 [10/0] via 0.0.0.0, Internal_VRF11
C
        172.16.12.0/24 is directly connected, Internal_VRF12
C
        202.100.12.0/24 is directly connected, wan1_VRF12
```

The `D` flag indicates a directly leaked route — the route is installed in this VRF's table but egresses via an interface belonging to a different VRF.

**Cross-VRF ping (VRF10 to VRF11)**

```
# ping 172.16.11.100
PING 172.16.11.100 (172.16.11.100) 56(84) bytes of data.
64 bytes from 172.16.11.100: icmp_seq=1 ttl=62 time=0.384 ms
64 bytes from 172.16.11.100: icmp_seq=2 ttl=62 time=0.301 ms
64 bytes from 172.16.11.100: icmp_seq=3 ttl=62 time=0.267 ms
```

**Session table (single session per cross-VRF flow)**

Unlike the VDOM-link method, which created two sessions per flow, the direct leaking method creates a single session:

```
# diagnose sys session list
session info: proto=1 duration=5 expire=55 timeout=0 skip_vrf flags=00000000
state=log may_dirty
statistic(bytes/packets/allow_err): org=252/3/1 reply=252/3/1 tuples=2
orgin->sink: org pre->post, reply pre->post
  dev=Internal_VRF10->Internal_VRF11 gwy=172.16.11.100/172.16.10.100
hook=post dir=org act=noop 172.16.10.100:1->172.16.11.100:8(0.0.0.0)
hook=pre
          dir=reply act=noop 172.16.11.100:8->172.16.10.100:1(0.0.0.0)
misc=0 policy_id=4 vd=0:10
```

<!-- page 922 -->
**Traffic sniffer (VRF10 to VRF11)**

```
# diagnose sniffer packet any "icmp and host 172.16.11.100" 4 l 0
interfaces=[any]
filters=[icmp and host 172.16.11.100]
0.123456 Internal_VRF10 in
                            172.16.10.100 -> 172.16.11.100: icmp: echo request
0.123501 Internal_VRF11 out 172.16.10.100 -> 172.16.11.100: icmp: echo request
0.123789 Internal_VRF11 in
                            172.16.11.100 -> 172.16.10.100: icmp: echo reply
0.123834 Internal_VRF10 out 172.16.11.100 -> 172.16.10.100: icmp: echo reply
```

Traffic traverses directly between the two LAN interfaces with no intermediate vlink hops.

### Troubleshooting and debugging

### Cross-VRF traffic is dropped on reply

**Symptom:** The outbound ping or session works (traffic reaches the destination VRF), but reply traffic is dropped.

**Cause:**`skip-vrf-match` is not enabled on the firewall policy. The reply packet enters on the destination VRF's interface, but the session was created in the source VRF. Without `skip-vrf-match enable`, the VRF check fails and the session is not matched.

**Fix:**

```
config firewall policy
    edit <policy-id>
        set skip-vrf-match enable
    next
end
```

### Transit traffic misidentified as local-in

**Symptom:** Traffic in VRF=x destined for an IP address that happens to match a local interface in VRF=y is not forwarded — it is treated as local-in traffic and does not reach its intended destination.

**Cause:** By default in FortiOS 8.0, local interface IPs are accessible from all VRFs (VRF local IP isolation is disabled). If a transit destination IP matches a local IP on any interface, the packet is considered local-in regardless of VRF.

**Fix:** Enable VRF local IP isolation:

```
config system settings
    set vrf-local-ip-isolation enable
end
```

<!-- page 923 -->
### Route not appearing in target VRF routing table

**Symptom:** A static route configured with `set vrf <id>` does not appear in the expected VRF's routing table.

**Check:**

```
get router info routing-table all
diagnose ip route list
```

Confirm that the `device` interface specified in the static route exists and is up. Also confirm the `vrf` value matches the intended target VRF ID.

### Appendix: Legacy VDOM-link method

The VDOM-link method used in FortiOS versions prior to 8.0 remains functional in FortiOS 8.0 but is **not** **recommended** for new deployments. It requires significantly more configuration (NPU vlinks, VLAN subinterfaces, a central hub VRF, zone definitions, and bidirectional vlink policies) and creates two sessions per cross-VRF flow instead of one.

The legacy method may be preferred in deployments that require NPU hardware offload for inter-VRF traffic, as NPU inter-VDOM links provide acceleration that may not be available with software-forwarded direct leaking on all platforms.

For reference, the legacy configuration used the following structure:

- Enable NPU inter-VDOM links via `set single-vdom-npuvlink enable` in `config system global`

- Create VLAN subinterfaces on `npu0_vlink0` and `npu0_vlink1` for each VRF pair

- Group the hub-side vlink subinterfaces in a zone with intrazone traffic allowed

- Configure static routes using the vlink subinterfaces as gateways (bidirectional)

- Create allow policies for each vlink interface pair

For full configuration details of the legacy method, see the FortiOS 7.x Administration Guide: *Route leaking* *between multiple VRFs*.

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

<!-- page 924 -->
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

<!-- page 925 -->
**3.** Configure the IPv6 prefixes:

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

<!-- page 926 -->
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

<!-- page 927 -->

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

## IBGP and EBGP support in VRF

Support is included for internal and external border gateway protocols (IBGP and EBGP) in virtual routing and forwarding (VRF).

FortiGate can establish neighbor connections with other FortiGates or routers, and the learned routes are put into different VRF tables according to the neighbor's settings.

This example uses the following topology:

- BGP routes learned from the Router1 neighbor are put into vrf10.

- BGP routes learned from the Router2 neighbor are put into vrf20.

<!-- page 928 -->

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

<!-- page 929 -->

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

<!-- page 930 -->

Starting in FortiOS 8.0.0, VRF 0 has VRF isolation by nature. Routes from non-zero VRFs are no longer copied into VRF 0, so VRF 0 only contains its own routes. Local-out traffic initiated by a daemon uses routes in VRF 0 by default, and the session is created in VRF 0. To use a non-zero VRF's route for a local-out connection, the daemon must explicitly specify the VRF to be used. If the outgoing interface is set to a non-zero VRF interface, the VRF must be set explicitly to match that interface's VRF; it is no longer inferred automatically. For local-in/out traffic, all routes relating to one VRF are isolated from other VRFs, including VRF 0, so interfaces in one VRF cannot reach interfaces in a different VRF. Starting in FortiOS 8.0.0, the previous cross-VRF local-in behavior where traffic destined for a local IP in one VRF was forwarded from another VRF through a vdom-link is no longer supported. Use a source IP in the same VRF as the receiving interface instead. For more information, see Route leaking between multiple VRFs on page 912.

### Example

In this example, there is an NPU inter-VDOM link that is configured on the root VDOM. Two VLANs, vrf10 and vrf20, are created on either ends of the NPU inter-VDOM link, each belonging to a different VRF.

When pinging from the vrf10 interface in VRF 10 to the destination server 172.16.202.2, since there is a single static route for VRF 10 with a gateway of vrf20/10.32.70.2, traffic is sent to the next hop and subsequently routed through port12 to the server.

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

<!-- page 931 -->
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

<!-- page 932 -->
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

## Support specific VRF ID for local-out traffic

A Virtual Routing and Forwarding (VRF) instance can be specified for local-out traffic to provide traffic segregation, optimized routing, and enhanced policy enforcement.

The following configuration commands include the option to set a VRF instance number:

```
config system interface
    edit "port2"
        set dhcp-relay-vrf-select <integer>
    next
end
```

<!-- page 933 -->
| **Parameter** | **Description** |
|---|---|
| `dhcp-relay-vrf-select` `<integer>` | VRF ID used for connection to sever. Set VRF instance number (0 to 511, default = 0). |

```
config system settings
  set dhcp-proxy-vrf-select <integer>
end
```

| **Parameter** | **Description** |
|---|---|
| `dhcp-proxy-vrf-select` `<integer>` | VRF ID used for connection to sever. Set VRF instance number (0 to 511, default = 0). |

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
    end
    config hosts6
        edit <id>
            set vrf-select <integer>
        next
    end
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
    edit <name>
        set vrf-select <integer>
    next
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
    end
end
config system ntp
    config ntpserver
        edit <id>
            set vrf-select <integer>
        next
    end
end
config system fortisandbox
    edit <device>
        set vrf-select <integer>
    next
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

<!-- page 936 -->
| **Parameter** | **Description** |
|---|---|
| `vrf-select <integer>` | VRF ID used for connection to sever. Set VRF instance number (0 to 511, default = 0). |

The following execute commands now include the option to specify a VRF instance number:

```
# execute ping-options vrf <integer>
# execute ping6-options vrf <integer>
# execute traceroute-options vrf <integer>
```

| **Parameter** | **Description** |
|---|---|
| `vrf <integer>` | VRF ID (0 to 511). |

The following execute command now includes the option to specify a VRF instance number:

```
# execute tracert6 -v <integer>
```

| **Parameter** | **Description** |
|---|---|
| `-v <integer>` | VRF ID (0 to 511). |

The following diagnose commands now include the option to specify a VRF instance number:

```
# diagnose ip proute match <dst> <src> <iif> <proto> <dport> <sport> <vrf>
# diagnose ipv6 proute match <dst> <src> <iif> <proto> <dport> <sport> <vrf>
# diagnose test authserver radius-direct <server_name or IP> <port number (0 default port)> <udp |
tcp | tls> <secret> <pap | chap | mschap | mschap2> <vrf> <user> <password
```

| **Parameter** | **Description** |
|---|---|
| `vrf <integer>` | VRF ID (0 to 511). |

### Example 1: RADIUS server and VRF ID

In this example, the local-out traffic flows through the VRF interface to its destination. The VRF server can be reached by port1 (VRF 22), but not port2 (VRF 0).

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

<!-- page 937 -->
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

**3.** Execute the ping command:

```
# execute ping-options vrf 22
# execute ping-options source 1.1.1.2
# execute ping 3.3.3.3
PING 3.3.3.3 (3.3.3.3): 56 data bytes
64 bytes from 3.3.3.3: icmp_seq=0 ttl=255 time=0.1 ms
```

<!-- page 938 -->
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

<!-- page 939 -->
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
