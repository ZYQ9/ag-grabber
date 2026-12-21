---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "SD-WAN"
title: "Routing"
pages: [1648, 1705]
---

# Routing

<!-- page 1648 -->

The following topics provide instructions on SD-WAN advanced routing:

- Routing overview on page 1649

- Dynamic BGP on loopback dual hub example on page 1650

- Add ADVPN to dynamic BGP on loopback example on page 1656

- Advanced BGP settings on page 1656

- Using BGP tags with SD-WAN rules on page 1657

- BGP multiple path support on page 1660

- Controlling traffic with BGP route mapping and service rules on page 1663

- Applying BGP route-map to multiple BGP neighbors on page 1671

<!-- page 1649 -->

- Using multiple members per SD-WAN neighbor configuration on page 1677

- Allow SD-WAN hubs to suppress BGP routes when all links to a spoke are down on page 1683

- Using PIM neighbor discovery on page 1691

## Routing overview

In a conventional (non-SD-WAN) design, routing oversees the steering of traffic. It is, therefore, the responsibility of routing to select the best path out of all available options. While different routing techniques to steer traffic are compatible with Fortinet’s SD-WAN implementation, it is recommended to use the SD-WAN intelligence to select the best path to steer traffic. This is the purpose of SD-WAN, as it accounts for various types of link and application qualities, like the health of each path and the type of applications, before steering traffic towards an SD-WAN member.

In the case of direct internet access on a single site, it is recommended to implement ECMP (Equal cost multi-path) routes over all available paths, and allow SD-WAN rules to then specify the traffic steering. For more information about ECMP, see Equal cost multi-path on page 665.

In multi-site Hub and Spoke SD-WAN deployments, routes over your SD-WAN overlay network can be learned several ways. Static routing is supported; however, most routing implementations will leverage dynamic routing to ensure their network scales and can respond to changes in the environment. BGP is recommended to exchange routes between all sites over the overlays. When utilizing BGP for dynamic routing, several options for BGP peering are available.

### BGP per overlay

This is the traditional way of sharing routes between all SD-WAN nodes. BGP per overlay builds an iBGP session using each end of the tunnel as a peer. This reduces the complexity of the deployment but results in a large number of iBGP sessions and routing table updates on the hub device(s). This method of routing is still supported, however it is not recommended.

### BGP on loopback

In the BGP on loopback design, every Spoke establishes a single iBGP session towards the hub(s). This single iBGP session is terminated on the loopback interface, which uniquely identifies each SD-WAN node (Hub and Spokes). The Spoke advertises its LAN prefix(es) over this single iBGP session per Hub. This method of routing reduces the load on the Hub(s) and is required for ADVPN 2.0.

### Dynamic BGP versus route reflection

Starting from FOS 7.4, a new method to exchange routes directly between a pair of Spokes by dynamically building a BGP session between them over an ADVPN shortcut was added. This new mechanism is called “Dynamic BGP”. While the Hubs learn all the Spoke routes, they no longer have to re-advertise them to other Spokes, meaning BGP Route Reflection (RR) on the Hubs is no longer required.

<!-- page 1650 -->

| **Routing method** | **BGP per overlay** | **BGP on loopback** |
|---|---|---|
| BGP add-path | Required | No |
| Route exchange method | Route Reflector or Dynamic BGP | Route Reflector or Dynamic BGP |
| Main advantage | Simplicity | Reduced routing table ADVPN 2.0 support |
| Main limitations | Limited scalability Does not work with ADVPN 2.0 | None |

### Dynamic BGP on loopback dual hub example

This example shows how to configure SD-WAN for a dual hub topology using dynamic BGP on loopback. The steps assume the spoke and hub FortiGates have configured LAN & WAN interfaces and default routing in place.

The FortiGates will require further SD-WAN configuration relevant to your business, such as SD-WAN rules for various applications, and firewall policies to permit and deny traffic as required. Similarly, security profiles are not discussed but should be implemented in accordance to the business’s security requirements.

Note that both hubs share the same IP address for HUB-Lo. This is one of the benefits of BGP on loopback.

### Spoke

**To configure the spoke:**

**1.** Configure the Loopback interface to be used for BGP peering.

```
config system interface
    edit "Branch-Lo"
        set vdom "root"
        set ip 172.16.0.1 255.255.255.255
        set allowaccess ping
        set type loopback
    next
end
```

**2.** Configure a unique location ID.

```
config system settings
    set location-id 172.16.0.1
end
```

**3.** Configure IKE to inject a static route to reach the loopback on all phase1-interfaces toward the hubs. Note, additional VPN configuration required. See Site-to-site VPN.

```
config vpn ipsec phase1-interface
    edit HUB1_VPN1
        set exchange-ip-addr4 172.16.0.1
    next
    edit HUB1_VPN2
        set exchange-ip-addr4 172.16.0.1
    next
    edit HUB2_VPN1
        set exchange-ip-addr4 172.16.0.1
    next
    edit HUB2_VPN2
        set exchange-ip-addr4 172.16.0.1
    next
end
```

<!-- page 1651 -->
**4.** Configure BGP:

```
config router bgp
    set as 65000
    set router-id 172.16.0.1
    set ibgp-multipath enable
    set recursive-next-hop enable
    set graceful-restart enable
    config neighbor
        edit 172.16.255.250
            set soft-reconfiguration enable
            set capability-graceful-restart enable
            set advertisement-interval 1
            set interface " Branch-Lo"
            set update-source " Branch-Lo"
            set connect-timer 1
            set remote-as 65000
        next
        edit 172.16.255.252
            set soft-reconfiguration enable
            set capability-graceful-restart enable
            set advertisement-interval 1
            set interface " Branch-Lo"
            set update-source " Branch-Lo"
            set connect-timer 1
            set remote-as 65000
        next
    end
    config network
        edit 1
            set prefix 10.1.1.0/24
        next
    end
end
```

**5.** Configure SD-WAN members to utilize the loopback as the source for health checks. Extra configuration provided to define SD-WAN interfaces referenced in later steps. This is required as the VPN tunnel interfaces do not have IP addresses assigned.

```
config system sdwan
    config zone
        edit "virtual-wan-link"
        next
        edit "WAN1"
        next
        edit "WAN2"
        next
        edit "HUB1"
        next
        edit "HUB2"
        next
    end
    config members
        edit 1
            set interface "port1"
            set zone "WAN1"
        next
        edit 2
            set interface "port2"
            set zone "WAN2"
        next
        edit 3
            set interface "HUB1-VPN1"
            set zone "HUB1"
            set source 172.16.0.1
        next
        edit 4
            set interface "HUB1-VPN2"
            set zone "HUB1"
            set source 172.16.0.1
        next
        edit 5
            set interface "HUB2-VPN1"
            set zone "HUB2"
            set source 172.16.0.1
        next
        edit 6
            set interface "HUB2-VPN2"
            set zone "HUB2"
            set source 172.16.0.1
        next
    end
end
```

<!-- page 1652 -->
**6.** Configure a firewall policy to permit health check probes.

```
config firewall policy
    edit 4
        set name "Health Check Access"
        set srcintf "Branch-Lo"
        set dstintf "HUB1” “HUB2"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "PING BGP"
    next
end
```

<!-- page 1653 -->
### Hub

**To configure the hub:**

**1.** Configure the Loopback interfaces to be used for BGP peering and health checks.

```
config system interface
    edit "HUB-Lo"
        set vdom "root"
        set ip 172.16.255.251 255.255.255.255
        set allowaccess ping
        set type loopback
    next
    edit "BGP-Lo"
        set vdom "root"
        set ip 172.16.255.252 255.255.255.255
        set allowaccess ping
        set type loopback
    next
end
```

You should never share one loopback interface for both BGP peering and HUB health checks (done by spokes). See HUB and BGP loopback interfaces on page 1655.

**2.** Configure a unique location ID.

```
config system settings
    set location-id 172.16.255.252
end
```

**3.** Configure IKE to inject a static route to reach the loopback on all phase1-interfaces toward the spokes.

```
config vpn ipsec phase1-interface
    edit VPN1
        set exchange-ip-addr4 172.16.255.252
    next
    edit VPN2
        set exchange-ip-addr4 172.16.255.252
    next
end
```

**4.** Configure BGP:

```
config router bgp
    set as 65000
    set router-id 172.16.0.1
    set ibgp-multipath enable
    set recursive-next-hop enable
    set graceful-restart enable
    config neighbor group
        edit “EDGE”
            set soft-reconfiguration enable
            set capability-graceful-restart enable
            set advertisement-interval 1
            set next-hop-self enable
            set interface " BGP-Lo"
            set update-source " BGP-Lo"
            set remote-as 65000
        next
    end
       config neighbor-range
        edit 1
            set prefix 172.16.0.0 255.255.224.0
            set neighbor-group "DYN_BRANCH"
    next
    end
    config network
        edit 1
            set prefix 172.16.0.0 255.255.0.0
            set route-map "LOCAL_REGION"
        next
        edit 10
            set prefix 10.1.0.0 255.255.0.0
        next
    end
end
```

<!-- page 1654 -->
**5.** Configure VPN tunnels to be SD-WAN members:

```
config system sdwan
    set status enable
    config zone
        edit "OVERLAYS"
        next
    end
    config members
        edit 1
            set interface "VPN1"
            set zone "OVERLAYS"
        next
        edit 2
            set interface "VPN2"
            set zone "OVERLAYS"
        next
    end
end
```

**6.** Configure a firewall policy to permit health check probes and BGP peering.

<!-- page 1655 -->

```
config firewall policy
    edit 4
        set name "Health Check Access"
        set srcintf "VPN1" "VPN2"
        set dstintf "HUB-Lo"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
    next
    edit 5
        set name "Peering"
        set srcintf "VPN1" "VPN2"
        set dstintf "BGP-Lo"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "PING" "BGP"
    next
end
```

### HUB and BGP loopback interfaces

The reason to configure separate interfaces on the hub for BGP peering and hub health checks (done by spokes, and/or other hubs) is that, when a health check is configured, a kernel route is installed for that IP address. These kernel routes exist to support the health check and will not be removed even when the health check fails.

If the BGP neighbor configuration incorrectly references the same IP address as the health check, the spoke will continue to send BGP traffic over the tunnel that the peering was initially established over, even if the health check for this tunnel is failing.

Example spoke health-check configuration:

```
config health-check
    edit "Hub_HC"
        set server "172.16.255.251"
        set members 1 2
    next
end
```

Spoke kernel route lookup:

```
get router info kernel | grep 172.16.255.251
tab=254 vf=0 scope=0 type=1 proto=18 prio=0 172.16.0.1/255.255.255.255/0->172.16.255.251/32
pref=0.0.0.0 gwy=20.0.0.1 dev=20(advpn)
tab=254 vf=0 scope=0 type=1 proto=18 prio=0 172.16.0.1/255.255.255.255/0->172.16.255.251/32
pref=0.0.0.0 gwy=30.0.0.1 dev=21(advpn_b)
```

<!-- page 1656 -->
### Add ADVPN to dynamic BGP on loopback example

### Spoke

**To configure the spoke:**

**1.** 1. Define a health check for spoke to hub. Example settings provided for SLA metrics.

```
config system sdwan
    config health-check
        edit "HUB_HC"
            set server “172.16.255.251”
            set update-cascade-interface disable
            set update-static-route disable
            set sla-fail-log-period 10
            set sla-pass-log-period 10
            set members 3 4 5 6
            config sla
                edit 1
                    set latency-threshold 255
                    set jitter-threshold 55
                    set packetloss-threshold 1
                next
            end
        next
    next
end
```

**2.** Enable ADVPN 2.0 on the HUB SD-WAN Zones and assign the HUB_HC health-check.

```
config system sdwan
    config zone
        edit "HUB1"
            set advpn-select enable
            set advpn-health-check "HUB_HC"
        next
        edit "HUB2"
            set advpn-select enable
            set advpn-health-check "HUB_HC"
        next
    end
end
```

## Advanced BGP settings

This section includes the following topics about advanced BGP settings:

- Using BGP tags with SD-WAN rules on page 1657

- BGP multiple path support on page 1660

- Controlling traffic with BGP route mapping and service rules on page 1663

<!-- page 1657 -->

- Applying BGP route-map to multiple BGP neighbors on page 1671

- Using multiple members per SD-WAN neighbor configuration on page 1677

- Allow SD-WAN hubs to suppress BGP routes when all links to a spoke are down on page 1683

- Using PIM neighbor discovery on page 1691

### Using BGP tags with SD-WAN rules

SD-WAN rules can use Border Gateway Protocol (BGP) learned routes as dynamic destinations.

In this example, a customer has two ISP connections, wan1 and wan2. wan1 is used primarily for direct access to internet applications, and wan2 is used primarily for traffic to the customer's data center.

The customer could create an SD-WAN rule using the data center's IP address range as the destination to force that traffic to use wan2, but the data center's IP range is not static. Instead, a BGP tag can be used.

For this example, wan2's BGP neighbor advertises the data center's network range with a community number of 30:5.

This example assumes that SD-WAN is enabled on the FortiGate, wan1 and wan2 are added as SD-WAN members in the *virtual-wan-link* SD-WAN zone, and a policy and static route have been created. See SD-WAN quick start on page 1166 for details.

FortiOS supports IPv4 and IPv6 route tags. Each BGP route-tag object can be associated with a maximum of 30,720 IPv4 routes and 10,240 IPv6 routes per VDOM. Tagged routes beyond these limits aren't added to the route-tag cache, so features that match on the route tag, such as SD-WAN rules, don't apply to them.

**To configure BGP tags with SD-WAN rules:**

**1.** Configure the community list:

```
config router community-list
    edit "30:5"
        config rule
            edit 1
                set action permit
                set match "30:5"
            next
        end
    next
end
```

<!-- page 1658 -->
**2.** Configure the route map:

```
config router route-map
    edit "comm1"
        config rule
            edit 1
                set match-community "30:5"
                set set-route-tag 15
            next
        end
    next
end
```

**3.** Configure BGP:

```
config router bgp
    set as xxxxx
    set router-id xxxx
    config neighbor
        edit "10.100.20.2"
            set soft-reconfiguration enable
            set remote-as xxxxx
            set route-map-in "comm1"
        next
    end
end
```

**4.** Configure the route tag address object:

```
config firewall address
    edit "DataCenter_route_tag_15"
        set type route-tag
        set route-tag 15
    next
end
```

**5.** Configure a firewall policy:

```
config firewall policy
    edit 1
        set name "1"
        set srcintf "dmz"
        set dstintf "virtual-wan-link"
        set srcaddr "all"
        set dstaddr "DataCenter_route_tag_15"
        set action accept
        set schedule "always"
        set service "ALL"
        set nat enable
    next
end
```

<!-- page 1659 -->
**6.** Edit the SD-WAN configuration:

```
config system sdwan
    set status enable
    config members
        edit 1
            set interface "wan1"
            set gateway 172.16.20.2
        next
        edit 2
            set interface "wan2"
        next
    end
    config service
        edit 1
            set name "DataCenter"
            set mode manual
            set priority-members 2
            set dst "DataCenter_route_tag_15"
        next
    end
end
```

**Troubleshooting BGP tags with SD-WAN rules**

### Check the network community

Use the `get router info bgp network` command to check the network community:

```
# get router info bgp network
BGP table version is 5, local router ID is 1.1.1.1
Status codes: s suppressed, d damped, h history, * valid, > best, i - internal,
              S Stale
Origin codes: i - IGP, e - EGP, ? - incomplete
   Network Next Hop Metric LocPrf Weight RouteTag Path
*> 0.0.0.0/0 10.100.1.5 32768 0 ?
*> 1.1.1.1/32 0.0.0.0 32768 0 ?
*> 10.1.100.0/24 172.16.203.2 32768 0 ?
*> 10.100.1.0/30 0.0.0.0 32768 0 ?
*> 10.100.1.4/30 0.0.0.0 32768 0 ?
*> 10.100.1.248/29 0.0.0.0 32768 0 ?
*> 10.100.10.0/24 10.100.1.5 202 10000 15 20 e
*> 172.16.200.0/24 0.0.0.0 32768 0 ?
*> 172.16.200.200/32
                    0.0.0.0 32768 0 ?
*> 172.16.201.0/24 172.16.200.4 32768 0 ?
*> 172.16.203.0/24 0.0.0.0 32768 0 ?
*> 172.16.204.0/24 172.16.200.4 32768 0 ?
*> 172.16.205.0/24 0.0.0.0 32768 0 ?
*> 172.16.206.0/24 0.0.0.0 32768 0 ?
*> 172.16.207.1/32 0.0.0.0 32768 0 ?
*> 172.16.207.2/32 0.0.0.0 32768 0 ?
*> 172.16.212.1/32 0.0.0.0 32768 0 ?
*> 172.16.212.2/32 0.0.0.0 32768 0 ?
*> 172.17.200.200/32
                    0.0.0.0 32768 0 ?
*> 172.27.1.0/24 0.0.0.0 32768 0 ?
*> 172.27.2.0/24 0.0.0.0 32768 0 ?
*> 172.27.5.0/24 0.0.0.0 32768 0 ?
*> 172.27.6.0/24 0.0.0.0 32768 0 ?
*> 172.27.7.0/24 0.0.0.0 32768 0 ?
*> 172.27.8.0/24 0.0.0.0 32768 0 ?
*> 172.29.1.0/24 0.0.0.0 32768 0 ?
*> 172.29.2.0/24 0.0.0.0 32768 0 ?
*> 192.168.1.0 0.0.0.0 32768 0 ?
Total number of prefixes 28
# get router info bgp network 10.100.11.0
BGP routing table entry for 10.100.10.0/24
Paths: (2 available, best 1, table Default-IP-Routing-Table)
  Advertised to non peer-group peers:
   172.10.22.2
  20
    10.100.20.2 from 10.100.20.2 (6.6.6.6)
      Origin EGP metric 200, localpref 100, weight 10000, valid, external, best
      Community: 30:5 <<<<===========================
      Last update: Wen Mar 20 18:45:17 2019
```

<!-- page 1660 -->
### Check dynamic BGP addresses used in policy routes

Use the `diagnose firewall proute list` command to check dynamic BGP addresses used in policy routes:

```
# diagnose firewall proute list
list route policy info(vf=root):
id=4278779905 vwl_service=1(DataCenter) flags=0x0 tos=0x00 tos_mask=0x00 protocol=0 sport=0:65535
iif=0 dport=1-65535 oif=16
source wildcard(1): 0.0.0.0/0.0.0.0
destination wildcard(1): 10.100.11.0/255.255.255.0
```

### BGP multiple path support

BGP supports multiple paths, allowing an ADVPN to advertise multiple paths. This allows BGP to extend and keep additional network paths according to RFC 7911.

In this example, Spoke1 and Spoke2 each have four VPN tunnels that are connected to the Hub with ADVPN. The Spoke-Hub has established four BGP neighbors on all four tunnels.

<!-- page 1661 -->

Spoke 1 and Spoke 2 can learn four different routes from each other.

**To configure the hub:**

```
config router bgp
    set as 65505
    set router-id 11.11.11.11
    set ibgp-multipath enable
    set additional-path enable
    set additional-path-select 4
    config neighbor-group
        edit "gr1"
            set capability-default-originate enable
            set remote-as 65505
            set additional-path both
            set adv-additional-path 4
            set route-reflector-client enable
        next
    end
    config neighbor-range
        edit 1
            set prefix 10.10.0.0 255.255.0.0
            set neighbor-group "gr1"
        next
    end
    config network
        edit 12
            set prefix 11.11.11.11 255.255.255.255
        next
    end
end
```

<!-- page 1662 -->
**To configure a spoke:**

```
config router bgp
    set as 65505
    set router-id 2.2.2.2
    set ibgp-multipath enable
    set additional-path enable
    set additional-path-select 4
    config neighbor
        edit "10.10.100.254"
            set soft-reconfiguration enable
            set remote-as 65505
            set additional-path both
            set adv-additional-path 4
        next
        edit "10.10.200.254"
            set soft-reconfiguration enable
            set remote-as 65505
            set additional-path both
            set adv-additional-path 4
        next
        edit "10.10.203.254"
            set soft-reconfiguration enable
            set remote-as 65505
            set additional-path both
            set adv-additional-path 4
        next
        edit "10.10.204.254"
            set soft-reconfiguration enable
            set remote-as 65505
            set additional-path both
            set adv-additional-path 4
        next
    end
    config network
        edit 3
            set prefix 22.1.1.0 255.255.255.0
        next
    end
end
```

**To view the BGP routing table on a spoke:**

```
Spoke1 # get router info routing-table bgp
    Routing table for VRF=0
    B*
            0.0.0.0/0 [200/0] via 10.10.200.254, vd2-2, 03:57:26
        [200/0] via 10.10.203.254, vd2-3, 03:57:26
        [200/0] via 10.10.204.254, vd2-4, 03:57:26
        [200/0] via 10.10.100.254, vd2-1, 03:57:26
    B
            1.1.1.1/32 [200/0] via 11.1.1.1 (recursive via 12.1.1.1), 03:57:51
        [200/0] via 11.1.1.1 (recursive via 12.1.1.1), 03:57:51
        [200/0] via 11.1.1.1 (recursive via 12.1.1.1), 03:57:51
        [200/0] via 11.1.1.1 (recursive via 12.1.1.1), 03:57:51
    B
            11.11.11.11/32 [200/0] via 10.10.200.254, vd2-2, 03:57:51
        [200/0] via 10.10.203.254, vd2-3, 03:57:51
        [200/0] via 10.10.204.254, vd2-4, 03:57:51
        [200/0] via 10.10.100.254, vd2-1, 03:57:51
    B
            33.1.1.0/24 [200/0] via 10.10.204.3, vd2-4, 03:57:26
        [200/0] via 10.10.203.3, vd2-3, 03:57:26
        [200/0] via 10.10.200.3, vd2-2, 03:57:26
        [200/0] via 10.10.100.3, vd2-1, 03:57:26
        [200/0] via 10.10.204.3, vd2-4, 03:57:26
        [200/0] via 10.10.203.3, vd2-3, 03:57:26
        [200/0] via 10.10.200.3, vd2-2, 03:57:26
        [200/0] via 10.10.100.3, vd2-1, 03:57:26
        [200/0] via 10.10.204.3, vd2-4, 03:57:26
        [200/0] via 10.10.203.3, vd2-3, 03:57:26
        [200/0] via 10.10.200.3, vd2-2, 03:57:26
        [200/0] via 10.10.100.3, vd2-1, 03:57:26
        [200/0] via 10.10.204.3, vd2-4, 03:57:26
        [200/0] via 10.10.203.3, vd2-3, 03:57:26
        [200/0] via 10.10.200.3, vd2-2, 03:57:26
        [200/0] via 10.10.100.3, vd2-1, 03:57:26
```

<!-- page 1663 -->
### Controlling traffic with BGP route mapping and service rules

SD-WAN allows you to select different outbound WAN links based on performance SLAs. It is important that BGP neighbors are aware of these settings, and changes to them.

BGP can adapt to changes in SD-WAN link SLAs in the following ways:

- Applying different route-maps based on the SD-WAN's health checks. For example, different BGP community strings can be advertised to BGP neighbors when SLAs are not met.

- Traffic can be selectively forwarded based on the active BGP neighbor. If the SD-WAN service's role matches the active SD-WAN neighbor, the service is enabled. If there is no match, then the service is disabled.

### Example

In this topology, a branch FortiGate has two SD-WAN gateways serving as the primary and secondary gateways. The gateways reside in different datacenters, but have a full mesh network between them.

<!-- page 1664 -->

This example shows how route-maps and service rules are selected based on performance SLAs and the member that is currently active. Traffic flows through the primary gateway unless the neighbor's health check is outside of its SLA. If that happens, traffic routes to the secondary gateway.

BGP NBR1 is the primary neighbor and BGP NBR2 is the secondary neighbor.

The branch FortiGate's wan1 and wan2 interfaces are members of the SD-WAN. When the SD-WAN neighbor status is primary, it will advertise community *20:1* to BGP NBR1 and *20:5* to BGP NBR2. When the SD-WAN neighbor status is secondary, it will advertise *20:5* to BGP NBR1 and *20:2* to BGP NBR2.

Only one of the primary or secondary neighbors can be active at one time. The SD-WAN neighbor status is used to decide which neighbor is selected:

- **Primary**: The primary neighbor takes precedence if its SLAs are met.

- **Secondary**: If the primary neighbor's SLAs are not met, the secondary neighbor becomes active if its SLAs are met.

- **Standalone**: If neither the primary or secondary neighbor's SLAs are met, the SD-WAN neighbor status becomes standalone.

**Route map**

SD-WAN is configured to let BGP advertise different communities when the SLA status changes. When the SLA is missed, it triggers BGP to advertise a different community to its BGP neighbor based on its route-map. The BGP neighbors can use the received community string to select the best path to reach the branch.

**To configure BGP route-maps and neighbors:**

**1.** Configure an access for the routes to be matched:

```
config router access-list
    edit "net192"
        config rule
            edit 1
                set prefix 192.168.20.0 255.255.255.0
            next
        end
    next
end
```

<!-- page 1665 -->
**2.** Configure the primary neighbor's preferred route-map:

```
config router route-map
    edit "comm1"
        config rule
            edit 1
                set match-ip-address "net192"
                set set-community "20:1"
            next
        end
    next
end
```

**3.** Configure the secondary neighbor's preferred route-map:

```
config router route-map
    edit "comm2"
        config rule
            edit 1
                set match-ip-address "net192"
                set set-community "20:2"
            next
        end
    next
end
```

**4.** Configure the failed route-map:

```
config router route-map
    edit "comm5"
        config rule
            edit 1
                set match-ip-address "net192"
                set set-community "20:5"
            next
        end
    next
end
```

**5.** Configure BGP neighbors:

```
config router bgp
    set as 65412
    set router-id 1.1.1.1
    set ibgp-multipath enable
    config neighbor
        edit "10.100.1.1"
            set soft-reconfiguration enable
            set remote-as 20
            set route-map-out "comm5"
            set route-map-out-preferable "comm1"
        next
        edit "10.100.1.5"
            set soft-reconfiguration enable
            set remote-as 20
            set route-map-out "comm5"
            set route-map-out-preferable "comm2"
        next
    end
end
```

<!-- page 1666 -->
When SLAs are met, `route-map-out-preferable` is used. When SLAs are missed, `route-map-out` is used.

**To configure SD-WAN:**

**1.** Configure the SD-WAN members:

```
config system sdwan
    set status enable
    config members
        edit 1
            set interface "port1"
        next
        edit 2
            set interface "port2"
        next
    end
end
```

**2.** Configure health checks for each member:

```
config system sdwan
    config health-check
        edit "ping"
            set server "10.100.2.22"
            set members 1
            config sla
                edit 1
                    set link-cost-factor packet-loss
                    set packetloss-threshold 1
                next
            end
        next
        edit "ping2"
            set server "10.100.2.23"
            set members 2
            config sla
                edit 1
                    set link-cost-factor packet-loss
                    set packetloss-threshold 1
                next
            end
        next
    end
end
```

<!-- page 1667 -->
**3.** Configure the SD-WAN neighbors and assign them a role and the health checks used to determine if the neighbor meets the SLA: SD-WAN neighbors can only be configured in the CLI.

```
config system sdwan
    config neighbor
        edit "10.100.1.1"
            set member 1
            set role primary
            set health-check "ping"
            set sla-id 1
        next
        edit "10.100.1.5"
            set member 2
            set role secondary
            set health-check "ping2"
            set sla-id 1
        next
    end
end
```

**Service rules**

Create SD-WAN service rules to direct traffic to the primary neighbor when its SLAs are met, and to the secondary neighbor when the primary neighbor's SLAs are missed.

**To configure the SD-WAN service rules:**

```
config system sdwan
    config service
        edit 1
            set name "Primary-Out"
            set role primary
            set dst "all"
            set src "all"
            set priority-members 1
        next
        edit 2
            set name "Secondary-Out"
            set role secondary
            set dst "all"
            set src "all"
            set priority-members 2
        next
    end
end
```

<!-- page 1668 -->
If neither the primary nor secondary neighbors are active, the SD-WAN neighbor status becomes standalone. Only service rules with `standalone-action` enabled will continue to pass traffic. This option is disabled by default.

**Verification**

**To verify when the primary neighbor is passing traffic:**

**1.** Verify the health check status:

```
FortiGate-Branch # diagnose sys sdwan health-check
Health Check(ping):
Seq(1 port1): state(alive), packet-loss(0.000%) latency(0.569), jitter(0.061) sla_map=0x1
Health Check(ping2):
Seq(2 port2): state(alive), packet-loss(0.000%) latency(3.916), jitter(2.373) sla_map=0x1
```

**2.** Verify SD-WAN neighbor status:

```
FortiGate-Branch # diagnose sys sdwan neighbor
SD-WAN neighbor status: hold-down(disable), hold-down-time(0), hold_boot_time(0)
        Selected role(primary) last_secondary_select_time/current_time in seconds 0/572
Neighbor(10.100.1.1): member(1) role(primary)
        Health-check(ping:1)
                              sla-pass selected alive
Neighbor(10.100.1.5): member(2) role(secondary)
        Health-check(ping2:1)
                               sla-pass alive
```

**3.** Verify service rules status:

```
FortiGate-Branch # diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x0
  Gen(3), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(manual)
  Service role: primary
  Members:
    1: Seq_num(1 port1), alive, selected
  Src address:
        0.0.0.0-255.255.255.255
  Dst address:
        0.0.0.0-255.255.255.255
Service(2): Address Mode(IPV4) flags=0x0
  Gen(6), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(manual)
  Service role: secondary, disabled by unselected.
  Members:
    1: Seq_num(2 port2), alive, selected
  Src address:
        0.0.0.0-255.255.255.255
  Dst address:
        0.0.0.0-255.255.255.255
```

<!-- page 1669 -->
**4.** Verify neighbor routers: **a.** Primary neighbor router:

```
FGT-NBR1 # get router info bgp network 192.168.20.0
BGP routing table entry for 192.168.20.0/24
Paths: (1 available, best #1, table Default-IP-Routing-Table)
  Not advertised to any peer
  64512
    10.100.1.2 from 10.100.1.2 (192.168.122.98)
      Origin IGP metric 0, localpref 100, valid, external, best
      Community: 20:1
      Last update: Thu Apr 30 13:41:40 2020
```

**b.** Secondary neighbor router:

```
FGT-NBR2 # get router info bgp network 192.168.20.0
VRF 0 BGP routing table entry for 192.168.20.0/24
Paths: (1 available, best #1, table Default-IP-Routing-Table)
  Not advertised to any peer
  Original VRF 0
  64512
    10.100.1.6 from 10.100.1.6 (192.168.122.98)
      Origin IGP metric 0, localpref 100, valid, external, best
      Community: 20:5
      Last update: Thu Apr 30 13:41:39 2020
```

**To verify when the secondary neighbor is passing traffic:**

**1.** Verify the health check status:

```
FortiGate-Branch # diagnose sys sdwan health-check
Health Check(ping):
Seq(1 port1): state(dead), packet-loss(54.000%) sla_map=0x0
Health Check(ping2):
Seq(2 port2): state(alive), packet-loss(0.000%) latency(4.339), jitter(3.701) sla_map=0x1
```

**2.** Verify SD-WAN neighbor status:

```
FortiGate-Branch # diagnose sys sdwan neighbor
SD-WAN neighbor status: hold-down(disable), hold-down-time(0), hold_boot_time(0)
        Selected role(secondary) last_secondary_select_time/current_time in seconds 936/936
Neighbor(10.100.1.1): member(1) role(primary)
        Health-check(ping:1)
                              sla-fail dead
Neighbor(10.100.1.5): member(2) role(secondary)
        Health-check(ping2:1)
                               sla-pass selected alive
```

**3.** Verify service rules status:

<!-- page 1670 -->

```
FortiGate-Branch # diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x0
  Gen(4), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(manual)
  Service role: primary, disabled by unselected.
  Members:
    1: Seq_num(1 port1), alive, selected
  Src address:
        0.0.0.0-255.255.255.255
  Dst address:
        0.0.0.0-255.255.255.255
Service(2): Address Mode(IPV4) flags=0x0
  Gen(7), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(manual)
  Service role: secondary
  Members:
    1: Seq_num(2 port2), alive, selected
  Src address:
        0.0.0.0-255.255.255.255
  Dst address:
        0.0.0.0-255.255.255.255
```

**4.** Verify neighbor routers: **a.** Primary neighbor router:

```
FGT-NBR1 # get router info bgp network 192.168.20.0
BGP routing table entry for 192.168.20.0/24
Paths: (1 available, best #1, table Default-IP-Routing-Table)
  Not advertised to any peer
  64512
    10.100.1.2 from 10.100.1.2 (192.168.122.98)
      Origin IGP metric 0, localpref 100, valid, external, best
      Community: 20:5
      Last update: Thu Apr 30 15:41:58 2020
```

**b.** Secondary neighbor router:

```
FGT-NBR2 # get router info bgp network 192.168.20.0
VRF 0 BGP routing table entry for 192.168.20.0/24
Paths: (1 available, best #1, table Default-IP-Routing-Table)
  Not advertised to any peer
  Original VRF 0
  64512
    10.100.1.6 from 10.100.1.6 (192.168.122.98)
      Origin IGP metric 0, localpref 100, valid, external, best
      Community: 20:2
      Last update: Thu Apr 30 15:42:07 2020
```

<!-- page 1671 -->
### Applying BGP route-map to multiple BGP neighbors

Controlling traffic with BGP route mapping and service rules explained how BGP can apply different route-maps to the primary and secondary SD-WAN neighbors based on SLA health checks.

In this example, SD-WAN neighbors that are not bound to primary and secondary roles are configured.

The FortiGate has multiple SD-WAN links and has formed BGP neighbors with both ISPs.

ISP1 is used primarily for outbound traffic, and has an SD-WAN service rule using the lowest cost algorithm applied to it. When SLAs for ISP1 are not met, it will fail over to the MPLS line.

Inbound traffic is allowed by both WAN links, with each WAN advertising a community string when SLAs are met. When SLAs are not met, the WAN links advertise a different community string.

This example uses two SD-WAN links. The topology can be expanded to include more links as needed.

**To configure BGP route-maps and neighbors:**

**1.** Configure an access list for routes to be matched:

```
config router access-list
    edit "net192"
        config rule
            edit 1
                set prefix 192.168.20.0 255.255.255.0
            next
        end
    next
end
```

**2.** Configure route-maps for neighbor ISP1:

```
config router route-map
    edit "comm1"
        config rule
            edit 1
                set match-ip-address "net192"
                set set-community "64511:1"
            next
        end
    next
    edit "comm-fail1"
        config rule
            edit 1
                set match-ip-address "net192"
                set set-community "64511:5"
            next
        end
    next
end
```

<!-- page 1672 -->
**3.** Configure route-maps for neighbor ISP2:

```
config router route-map
    edit "comm2"
        config rule
            edit 1
                set match-ip-address "net192"
                set set-community "64522:1"
            next
        end
    next
    edit "comm-fail2"
        config rule
            edit 1
                set match-ip-address "net192"
                set set-community "64522:5"
            next
        end
    next
end
```

**4.** Configure the BGP neighbors:

```
  config router bgp
     set as 64512
     set keepalive-timer 1
     set holdtime-timer 3
     config neighbor
         edit "192.168.2.1"
             set soft-reconfiguration enable
             set remote-as 64511
             set route-map-out "comm-fail1"
             set route-map-out-preferable "comm1"
         next
         edit "172.31.0.1"
             set soft-reconfiguration enable
             set remote-as 64522
             set route-map-out "comm-fail2"
             set route-map-out-preferable "comm2"
         next
     end
     config network
         edit 1
             set prefix 192.168.20.0 255.255.255.0
         next
    end
end
```

<!-- page 1673 -->
When SLAs are met, `route-map-out-preferable` is used. When SLAs are missed, `route-map-out` is used.

**To configure SD-WAN:**

**1.** Configure the SD-WAN members:

```
config system sdwan
    set status enable
    config members
        edit 1
            set interface "port1"
            set gateway 192.168.2.1
        next
        edit 2
            set interface "MPLS"
            set cost 20
        next
    end
end
```

**2.** Configure the health checks that must be met:

```
config system sdwan
    config health-check
        edit "pingserver"
            set server "8.8.8.8"
            set members 2 1
            config sla
                edit 1
                    set link-cost-factor packet-loss
                    set packetloss-threshold 2
                next
            end
        next
    end
end
```

**3.** Configure the SD-WAN neighbors and assign them a role and the health checks used to determine if the neighbor meets the SLA: When no role is defined, the default role, `standalone`, is used.

```
config system sdwan
    config neighbor
        edit "192.168.2.1"
            set member 1
            set health-check "pingserver"
            set sla-id 1
        next
        edit "172.31.0.1"
            set member 2
            set health-check "pingserver"
            set sla-id 1
        next
    end
end
```

<!-- page 1674 -->
**Service rules**

Create SD-WAN service rules to direct traffic to the SD-WAN links based on the lowest cost algorithm The same SLA health check and criteria that are used for the SD-WAN neighbor are used for this SD-WAN service rule.

When no roles are defined in the service rule, the default role, `standalone`, is used.

**To configure the SD-WAN service rule:**

```
config system sdwan
    config service
        edit 1
            set name "OutboundAll"
            set mode sla
            set dst "all"
            set src "all"
            config sla
                edit "pingserver"
                    set id 1
                next
            end
            set priority-members 1 2
        next
    end
end
```

**Verification**

**To verify that when both SLAs are met, port1 is selected due to its lower cost:**

**1.** Verify the health check status:

```
FortiGate-Branch # diagnose sys sdwan health-check
Health Check(pingserver):
Seq(2 MPLS): state(alive), packet-loss(0.000%) latency(24.709), jitter(14.996) sla_map=0x1
Seq(1 port1): state(alive), packet-loss(0.000%) latency(28.771), jitter(14.840) sla_map=0x1
```

**2.** Verify SD-WAN neighbor status:

```
FortiGate-Branch # diagnose sys sdwan neighbor
Neighbor(192.168.2.1): member(1) role(standalone)
        Health-check(pingserver:1)
                                    sla-pass selected alive
Neighbor(172.31.0.1): member(2) role(standalone)
        Health-check(pingserver:1)
                                    sla-pass selected alive
```

<!-- page 1675 -->
**3.** Verify service rules status: Because the service role is `standalone`, it matches both neighbors. The mode (SLA) determines that port1 is lower cost.

```
FortiGate-Branch # diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x0
  Gen(1), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(sla), sla-compare-order
  Service role: standalone
  Members:
    1: Seq_num(1 port1), alive, sla(0x1), cfg_order(0), cost(0), selected
    2: Seq_num(2 MPLS), alive, sla(0x1), cfg_order(1), cost(20), selected
  Src address:
        0.0.0.0-255.255.255.255
  Dst address:
        0.0.0.0-255.255.255.255
```

**4.** Verify neighbor routers: **a.** Primary neighbor router:

```
FGT-NBR1 # get router info bgp network 192.168.20.0
BGP routing table entry for 192.168.20.0/24
Paths: (1 available, best #1, table Default-IP-Routing-Table)
  Not advertised to any peer
  64512
    192.168.2.5 from 192.168.2.5 (192.168.122.98)
      Origin IGP metric 0, localpref 100, valid, external, best
      Community: 64511:1
      Last update: Thu Apr 30 23:59:05 2020
```

**b.** Secondary neighbor router:

```
FGT-NBR2 # get router info bgp network 192.168.20.0
VRF 0 BGP routing table entry for 192.168.20.0/24
Paths: (1 available, best #1, table Default-IP-Routing-Table)
  Not advertised to any peer
  Original VRF 0
  64512
    172.31.0.2 from 172.31.0.2 (192.168.122.98)
      Origin IGP metric 0, localpref 100, valid, external, best
      Community: 64522:1
      Last update: Fri May
                            1 00:11:28 2020
```

**To verify that when neighbor ISP1 misses SLAs, MPLS is selected and BGP advertises a different community string for ISP1:**

**1.** Verify the health check status:

```
FortiGate-Branch # diagnose sys sdwan health-check
Health Check(pingserver):
Seq(2 MPLS): state(alive), packet-loss(0.000%) latency(25.637), jitter(17.820) sla_map=0x1
Seq(1 port1): state(dead), packet-loss(16.000%) sla_map=0x0
```

<!-- page 1676 -->
**2.** Verify SD-WAN neighbor status:

```
FortiGate-Branch # diagnose sys sdwan neighbor
Neighbor(192.168.2.1): member(1) role(standalone)
        Health-check(pingserver:1)
                                    sla-fail dead
Neighbor(172.31.0.1): member(2) role(standalone)
        Health-check(pingserver:1)
                                    sla-pass selected alive
```

**3.** Verify service rules status: As SLA failed for neighbor ISP1, MPLS is preferred.

```
FortiGate-Branch # diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x0
  Gen(3), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(sla), sla-compare-order
  Service role: standalone
  Members:
    1: Seq_num(2 MPLS), alive, sla(0x1), cfg_order(1), cost(20), selected
    2: Seq_num(1 port1), dead, sla(0x0), cfg_order(0), cost(0)
  Src address:
        0.0.0.0-255.255.255.255
  Dst address:
        0.0.0.0-255.255.255.255
```

**4.** Verify neighbor routers: The community received on ISP1 is updated. **a.** Primary neighbor router:

```
FGT-NBR1 # get router info bgp network 192.168.20.0
BGP routing table entry for 192.168.20.0/24
Paths: (1 available, best #1, table Default-IP-Routing-Table)
  Not advertised to any peer
  64512
    192.168.2.5 from 192.168.2.5 (192.168.122.98)
      Origin IGP metric 0, localpref 100, valid, external, best
      Community: 64511:5
      Last update: Fri May
                            1 00:33:26 2020
```

**b.** Secondary neighbor router:

```
FGT-NBR2 # get router info bgp network 192.168.20.0
VRF 0 BGP routing table entry for 192.168.20.0/24
Paths: (1 available, best #1, table Default-IP-Routing-Table)
  Not advertised to any peer
  Original VRF 0
  64512
    172.31.0.2 from 172.31.0.2 (192.168.122.98)
      Origin IGP metric 0, localpref 100, valid, external, best
      Community: 64522:1
      Last update: Fri May
                            1 00:22:42 2020
```

<!-- page 1677 -->
### Using multiple members per SD-WAN neighbor configuration

SD-WAN BGP neighbor configurations are used to define the SLA health check in which an SD-WAN member must meet to qualify as being up. When the SD-WAN member meets the SLA threshold, the FortiGate will apply the route map defined in the BGP neighbor's `route-map-out-preferable` option. If the SD-WAN member fails to meet the SLA, the FortiGate will apply the route map defined in the BGP neighbor's `route-map-out` option instead. This allows the FortiGate to advertise the health of the SD-WAN member to its BGP neighbor by advertising different community strings based on its SLA status.

For more information, refer to the following BGP examples: Controlling traffic with BGP route mapping and service rules on page 1663 and Applying BGP route-map to multiple BGP neighbors on page 1671.

Selecting multiple SD-WAN members allows the SD-WAN neighbor feature to support topologies where there are multiple SD-WAN overlays and/or underlays to a neighbor. The `minimum-sla-meet-members` option is used to configure the minimum number of members that must be in an SLA per neighbor for the preferable route map to be used.

```
config system sdwan
    config neighbor
        edit <ip>
            set member {<seq-num_1>} [<seq-num_2>] ... [<seq-num_n>]
            set minimum-sla-meet-members <integer>
        next
    end
end
```

| **Option** | **Description** |
|---|---|
| `member {<seq-num_1>} [<seq-` `num_2>] ... [<seq-num_` `n>]` | Enter the member sequence number list. Multiple members can be defined. |
| `minimum-sla-meet-members` `<integer>` | Set the minimum number of members that meet SLA when the neighbor is preferred (1 - 255, default = 1). • If the number of in SLA members is less than the `minimum-sla-meet-` `members` value, the default route map will be used. • If the number of in SLA members is equal or larger than the `minimum-` `sla-meet-members` value, the preferable route map will be used. |

### Example

In the following example, the spoke FortiGate has four tunnels: two tunnels to Hub_1 and two tunnels to Hub_2. The spoke has two BGP neighbors: one to Hub_1 and one to Hub-2. BGP neighbors are established on loopback IPs.

<!-- page 1678 -->

The SD-WAN neighbor plus `route-map-out-preferable`configuration is deployed on the spoke to achieve the following:

- If any tunnel to Hub_1 or Hub_2 is in SLA, the preferable route map will be applied on the BGP neighbor to Hub_1 or Hub_2.

- If both tunnels to Hub_1 or Hub_2 are out of SLA, the default route map will be applied on the BGP neighbor to Hub_1 or Hub_2.

The preferable route map and default route map are used to set different custom BGP communities as the spoke advertises its LAN routes to the hub. Each hub can translate communities into different BGP MED or AS prepends and signal them to the external peers to manipulate inbound traffic, thereby routing traffic to the spoke only when the SLAs are met on at least one of two VPN overlays. In this example, community string 10:1 signals to the neighbor that SLAs are met, and 10:2 signals that SLAs are not met.

**To configure the BGP route maps and neighbors:**

**1.** Configure an access list of prefixes to be matched:

```
config router access-list
    edit "net10"
        config rule
            edit 1
                set prefix 10.0.3.0 255.255.255.0
            next
        end
    next
end
```

**2.** Configure route maps for neighbors in SLA (preferable) and out of SLA (default):

```
config router route-map
    edit "in_sla"
        config rule
            edit 1
                set match-ip-address "net10"
                set set-community "10:1"
            next
        end
    next
    edit "out_sla"
        config rule
            edit 1
                set match-ip-address "net10"
                set set-community "10:2"
            next
        end
    next
end
```

<!-- page 1679 -->
**3.** Configure the BGP neighbors:

```
config router bgp
    set router-id 172.31.0.65
    config neighbor
        edit "172.31.0.1"
            set route-map-out "out_sla"
            set route-map-out-preferable "in_sla"
            set update-source "Loopback0"
        next
        edit "172.31.0.2"
            set route-map-out "out_sla"
            set route-map-out-preferable "in_sla"
            set update-source "Loopback0"
        next
    end
    config network
        edit 1
            set prefix 10.0.3.0 255.255.255.0
        next
    end
end
```

**To configure SD-WAN:**

**1.** Configure the SD-WAN members:

```
config system sdwan
    set status enable
    config members
        edit 1
            set interface "H1_T11"
            set source 172.31.0.65
        next
        edit 4
            set interface "H1_T22"
            set source 172.31.0.65
        next
        edit 6
            set interface "H2_T11"
            set source 172.31.0.65
        next
        edit 9
            set interface "H2_T22"
            set source 172.31.0.65
        next
    end
end
```

<!-- page 1680 -->
**2.** Configure the health check that must be met:

```
config system sdwan
    config health-check
        edit "HUB"
            set server "172.31.100.100"
            set members 0
            config sla
                edit 1
                    set link-cost-factor latency
                    set latency-threshold 100
                next
            end
        next
    end
end
```

**3.** Configure the SD-WAN neighbors:

```
config system sdwan
    config neighbor
        edit "172.31.0.1"
            set member 1 4
            set health-check "HUB"
            set sla-id 1
            set minimum-sla-meet-members 1
        next
        edit "172.31.0.2"
            set member 6 9
            set health-check "HUB"
            set sla-id 1
            set minimum-sla-meet-members 1
        next
    end
end
```

<!-- page 1681 -->
**To verify that when two members to Hub_1/Hub_2 are in SLA, the preferable route map is be applied on BGP neighbors to Hub_1/Hub_2:**

```
Branch1_A_FGT (root) # diagnose sys sdwan health-check
Health Check(HUB):
Seq(1 H1_T11): state(alive), packet-loss(0.000%) latency(0.209), jitter(0.017), mos(4.404),
bandwidth-up(999999), bandwidth-dw(999999), bandwidth-bi(1999998) sla_map=0x1
Seq(4 H1_T22): state(alive), packet-loss(0.000%) latency(0.171), jitter(0.004), mos(4.404),
bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997) sla_map=0x1
Seq(6 H2_T11): state(alive), packet-loss(0.000%) latency(0.175), jitter(0.014), mos(4.404),
bandwidth-up(999999), bandwidth-dw(999999), bandwidth-bi(1999998) sla_map=0x1
Seq(9 H2_T22): state(alive), packet-loss(0.000%) latency(0.176), jitter(0.019), mos(4.404),
bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997) sla_map=0x1
# diagnose sys sdwan neighbor
Neighbor(172.31.0.1): member(1 4 )role(standalone)
        Health-check(HUB:1)
                             sla-pass selected alive
Neighbor(172.31.0.2): member(6 9 )role(standalone)
        Health-check(HUB:1)
                             sla-pass selected alive
```

On Hub_1 and Hub_2, the expected communities have been attached into the spoke's LAN route:

```
Hub_1_FGT (root) # get router info bgp network 10.0.3.0/24
VRF 0 BGP routing table entry for 10.0.3.0/24
Paths: (1 available, best #1, table Default-IP-Routing-Table)
  Not advertised to any peer
  Original VRF 0
  Local, (Received from a RR-client)
    172.31.0.65 from 172.31.0.65 (172.31.0.65)
      Origin IGP metric 0, localpref 100, valid, internal, best
      Community: 10:1
      Last update: Wed Dec 29 22:38:29 2021
Hub_2_FGT (root) # get router info bgp network 10.0.3.0/24
VRF 0 BGP routing table entry for 10.0.3.0/24
Paths: (1 available, best #1, table Default-IP-Routing-Table)
  Not advertised to any peer
  Original VRF 0
  Local, (Received from a RR-client)
    172.31.0.65 from 172.31.0.65 (172.31.0.65)
      Origin IGP metric 0, localpref 100, valid, internal, best
      Community: 10:1
      Last update: Wed Dec 29 22:43:10 2021
```

If one member for each neighbor becomes out of SLA, the preferable route map is still applied:

```
Branch1_A_FGT (root) # diagnose sys sdwan health-check
Health Check(HUB):
Seq(1 H1_T11): state(alive), packet-loss(0.000%) latency(120.207), jitter(0.018), mos(4.338),
bandwidth-up(999999), bandwidth-dw(999997), bandwidth-bi(1999996) sla_map=0x0
Seq(4 H1_T22): state(alive), packet-loss(0.000%) latency(0.182), jitter(0.008), mos(4.404),
bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997) sla_map=0x1
Seq(6 H2_T11): state(alive), packet-loss(0.000%) latency(120.102), jitter(0.009), mos(4.404),
bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997) sla_map=0x0
Seq(9 H2_T22): state(alive), packet-loss(0.000%) latency(0.176), jitter(0.009), mos(4.404),
bandwidth-up(999999), bandwidth-dw(999997), bandwidth-bi(1999996) sla_map=0x1
# diagnose sys sdwan neighbor
Neighbor(172.31.0.1): member(1 4 )role(standalone)
        Health-check(HUB:1)
                             sla-pass selected alive
Neighbor(172.31.0.2): member(6 9 )role(standalone)
        Health-check(HUB:1)
                             sla-pass selected alive
Hub_1_FGT (root) # get router info bgp network 10.0.3.0/24
VRF 0 BGP routing table entry for 10.0.3.0/24
Paths: (1 available, best #1, table Default-IP-Routing-Table)
  Not advertised to any peer
  Original VRF 0
  Local, (Received from a RR-client)
    172.31.0.65 from 172.31.0.65 (172.31.0.65)
      Origin IGP metric 0, localpref 100, valid, internal, best
      Community: 10:1
      Last update: Thu Dec 30 10:44:47 2021
Hub_2_FGT (root) # get router info bgp network 10.0.3.0/24
VRF 0 BGP routing table entry for 10.0.3.0/24
Paths: (1 available, best #1, table Default-IP-Routing-Table)
  Not advertised to any peer
  Original VRF 0
  Local, (Received from a RR-client)
    172.31.0.65 from 172.31.0.65 (172.31.0.65)
      Origin IGP metric 0, localpref 100, valid, internal, best
      Community: 10:1
      Last update: Wed Dec 29 22:43:10 2021
```

<!-- page 1682 -->
If both members for Hub_1 become out of SLA, the default route map is applied:

```
Branch1_A_FGT (root) # diagnose sys sdwan health-check
Health Check(HUB):
Seq(1 H1_T11): state(alive), packet-loss(0.000%) latency(120.194), jitter(0.018), mos(4.338),
bandwidth-up(999999), bandwidth-dw(999997), bandwidth-bi(1999996) sla_map=0x0
Seq(4 H1_T22): state(alive), packet-loss(0.000%) latency(120.167), jitter(0.006), mos(4.338),
bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997) sla_map=0x0
Seq(6 H2_T11): state(alive), packet-loss(0.000%) latency(120.180), jitter(0.012), mos(4.338),
bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997) sla_map=0x0
Seq(9 H2_T22): state(alive), packet-loss(0.000%) latency(0.170), jitter(0.005), mos(4.404),
bandwidth-up(999999), bandwidth-dw(999997), bandwidth-bi(1999996) sla_map=0x1
# diagnose sys sdwan
                      neighbor
Neighbor(172.31.0.1): member(1 4 )role(standalone)
        Health-check(HUB:1)
                             sla-fail alive
Neighbor(172.31.0.2): member(6 9 )role(standalone)
        Health-check(HUB:1)
                             sla-pass selected alive
Hub_1_FGT (root) # get router info bgp network 10.0.3.0/24
VRF 0 BGP routing table entry for 10.0.3.0/24
Paths: (1 available, best #1, table Default-IP-Routing-Table)
  Not advertised to any peer
  Original VRF 0
  Local, (Received from a RR-client)
    172.31.0.65 from 172.31.0.65 (172.31.0.65)
      Origin IGP metric 0, localpref 100, valid, internal, best
      Community: 10:2
      Last update: Thu Dec 30 10:57:33 2021
Hub_2_FGT (root) # get router info bgp network 10.0.3.0/24
VRF 0 BGP routing table entry for 10.0.3.0/24
Paths: (1 available, best #1, table Default-IP-Routing-Table)
  Not advertised to any peer
  Original VRF 0
  Local, (Received from a RR-client)
    172.31.0.65 from 172.31.0.65 (172.31.0.65)
      Origin IGP metric 0, localpref 100, valid, internal, best
      Community: 10:1
      Last update: Wed Dec 29 22:43:10 2021
```

<!-- page 1683 -->
### Allow SD-WAN hubs to suppress BGP routes when all links to a spoke are down

The feature enables hubs to detect when a spoke is dead (no SLA probes over a configurable duration) and suppress routes to that spoke. A BGP route-map-out is used to match this suppression status, and adjusts the multiple exit discriminator (MED) to inform BGP peers of the hub to direct traffic to the spoke through another hub.

```
config system sdwan
    config health-check
        edit <name>
            set update-bgp-route {enable | disable}
        next
    end
end
config router route-map
    edit <name>
        config rule
            edit 1
                set match-suppress {enable | disable}
            next
        end
    next
end
config router bgp
    config neighbor
        edit <BGP peer IP>
            set attribute-unchanged med
            set route-map-out "suppress_dead_spoke"
        next
    end
end
```

<!-- page 1684 -->
### Example

In this example:

- Spoke-1 has two tunnels, H1_T11 and H1_T22, to Hub-1 and traffic from the external network to spoke-1 normally goes through Hub-1.

- Spoke-1 has two other tunnels, H2_T11 and H2_T22, to Hub-2 and, if all links and tunnels between Spoke-1 and Hub-1 fail, it is expected that traffic from the external network to Spoke-1 will switchover to Hub-2 by advertising Spoke-1's routes with a higher MED from Hub-1 to the external network.

**To configure Spoke-1:**

```
config system sdwan
    set status enable
    config zone
        edit "virtual-wan-link"
        next
        edit "overlay"
        next
        ...
    end
    config members
        ...
        edit 4
            set interface "H1_T11"
            set zone "overlay"
            set source 172.31.0.65
            ...
        next
        edit 5
            set interface "H1_T22"
            set zone "overlay"
            set source 172.31.0.65
            ...
        next
        ...
        edit 7
            set interface "H2_T11"
            set zone "overlay"
            set source 172.31.0.65
            ...
        next
        edit 8
            set interface "H2_T22"
            set zone "overlay"
            set source 172.31.0.65
            ...
        next
        ...
    end
    config health-check
        edit "HUB"
            set server "172.31.100.100"
            set embed-measured-health enable
            set sla-id-redistribute 1
            ...
            set members 4 5 7 8
            config sla
                edit 1
                    set link-cost-factor latency
                    set latency-threshold 100
                next
            end
        next
    end
end
```

<!-- page 1685 -->
**To configure Hub-1:**

**1.** Configure SD-WAN: As long as one probe packet on a member is not received, the member will be considered as *dead*. If all members to Spoke-1 are *dead*, then Spoke-1's routes will be flagged as *suppressed*. `failtime` can be used to control convergence time.

<!-- page 1686 -->

```
config system sdwan
    set status enable
    config zone
        edit "virtual-wan-link"
        next
        ...
        edit "overlay"
        next
    end
    config members
        edit 1
            set interface "EDGE_T1"
            set zone "overlay"
        next
        edit 2
            set interface "EDGE_T2"
            set zone "overlay"
        next
        ...
    end
    config health-check
        edit "rmt"
            set detect-mode remote
            set remote-probe-timeout 1000
            set failtime 1
            set recoverytime 1
            set update-bgp-route enable
            set sla-id-redistribute 1
            set members 1 2
            config sla
                edit 1
                    set link-cost-factor remote
                    ...
                next
            end
        next
    end
end
```

**2.** Configure route maps: Suppressed routes are set with an MED of 999, and normal routes with an MED of 10.

```
config router route-map
    edit "ACTION_SUPPRESS"
        config rule
            edit 1
                set match-suppress enable
                set set-metric 999
            next
            edit 2
                set set-metric 10
            next
        end
    next
end
```

<!-- page 1687 -->
**3.** Configure BGP settings:

```
config router bgp
   ...
    config neighbor
        edit "172.31.0.129"
            ...
            set attribute-unchanged med
            ...
            set route-map-out "ACTION_SUPPRESS"
        next
    end
end
```

**To configure Hub-2:**

**1.** Configure SD-WAN:

```
config system sdwan
    set status enable
    config zone
        edit "virtual-wan-link"
        next
        ...
        edit "overlay"
        next
    end
    config members
        edit 1
            set interface "EDGE_T1"
            set zone "overlay"
        next
        edit 2
            set interface "EDGE_T2"
            set zone "overlay"
        next
        ...
    end
    config health-check
        edit "rmt"
            set detect-mode remote
            set remote-probe-timeout 1000
            set failtime 1
            set recoverytime 1
            set update-bgp-route enable
            set sla-id-redistribute 1
            set members 1 2
            config sla
                edit 1
                    set link-cost-factor remote
                    ...
                next
            end
        next
    end
end
```

<!-- page 1688 -->
**2.** Configure route maps: Suppressed routes are set with an MED of 999, and normal routes with an MED of 20.

```
config router route-map
    edit "ACTION_SUPPRESS"
        config rule
            edit 1
                set match-suppress enable
                set set-metric 999
            next
            edit 2
                set set-metric 20
            next
        end
    next
end
```

**3.** Configure BGP settings:

```
config router bgp
   ...
    config neighbor
        edit "172.31.0.129"
            ...
            set attribute-unchanged med
            ...
            set route-map-out "ACTION_SUPPRESS"
        next
    end
end
```

**To test the configuration:**

**1.** The SLA status detected by the remote health-check on Hub-1 indicates that the two connections between Hub-1 and Spoke-1 are alive:

```
# diagnose sys sdwan
                      health-check remote
Remote Health Check: rmt(2)
  Passive remote statistics of EDGE_T2(46):
EDGE_T2_0(10.0.0.14): timestamp=10-15 15:59:46.694, src=172.31.0.65, latency=0.233,
jitter=0.010, pktloss=0.000%, mos=4.404, SLA id=1(pass), rmt_ver=2, rmt_sla=in, rmt_prio=150,
last_sla_change=10-15 15:06:36.610
Remote Health Check: rmt(1)
  Passive remote statistics of EDGE_T1(45):
EDGE_T1_0(172.31.0.65): timestamp=10-15 15:59:46.694, src=172.31.0.65, latency=0.276,
jitter=0.029, pktloss=0.000%, mos=4.404, SLA id=1(pass), rmt_ver=2, rmt_sla=in, rmt_prio=100,
last_sla_change=10-15 15:06:36.609
DC1_A_FGT (root) (Interim)# diagnose sys link-monitor dynamic-bgp-peers
172.31.0.65(0): alive-count=2, total=2, route-suppressed=0, last_route_change=10-15
15:06:33.999
```

<!-- page 1689 -->
**2.** The external peer receives Spoke-1's routes from Hub-1 and Hub-2. The route received from Hub-1 is set as MED 10 and preferred. The route received from Hub-2 is set as MED 20.

```
# get router info bgp network 10.0.3.0/24
VRF 0 BGP routing table entry for 10.0.3.0/24
Paths: (2 available, best #1, table Default-IP-Routing-Table)
  Advertised to non peer-group peers:
   172.31.0.2
  Advertised to peer-groups:
  "EDGE"
  Original VRF 0
  65001
    172.31.0.1 from 172.31.0.1 (172.31.0.1)
      Origin IGP distance 20 metric 10, localpref 100, valid, external, best
      Community: 10:2
      Last update: Wed Oct 15 15:06:52 2025
  Original VRF 0
  65001
    172.31.0.2 from 172.31.0.2 (172.31.0.2)
      Origin IGP distance 20 metric 20, localpref 100, valid, external
      Community: 10:2
      Last update: Wed Oct 15 15:00:54 2025
```

**3.** Send traffic from external network to Spoke-1's network. The traffic will go through Hub-1 and reach Spoke-1 on H1_T11:

```
# diagnose sniffer packet any 'host 10.0.6.1' 4
interfaces=[any]
filters=[host 10.0.6.1]
9.053176 H1_T11 in 10.0.6.1 -> 10.0.3.2: icmp: echo request
9.053584 port4 out 10.0.6.1 -> 10.0.3.2: icmp: echo request
9.053689 port4 in 10.0.3.2 -> 10.0.6.1: icmp: echo reply
9.053760 H1_T11 out 10.0.3.2 -> 10.0.6.1: icmp: echo reply
10.077224 H1_T11 in 10.0.6.1 -> 10.0.3.2: icmp: echo request
10.077354 port4 out 10.0.6.1 -> 10.0.3.2: icmp: echo request
10.077463 port4 in 10.0.3.2 -> 10.0.6.1: icmp: echo reply
10.077526 H1_T11 out 10.0.3.2 -> 10.0.6.1: icmp: echo reply
...
```

<!-- page 1690 -->
**4.** Disable H1_T11 on Spoke-1. Hub-1 will detect it and consider it as dead, as a result, traffic will switch to H1_ T22. Once probe packet cannot be received on the member from Spoke-1, no statistics will be shown, and the `alive-count` is changed from `2` to `1`.

```
# diagnose sys sdwan
                      health-check remote
Remote Health Check: rmt(2)
  Passive remote statistics of EDGE_T2(46):
EDGE_T2_0(10.0.0.14): timestamp=10-15 16:14:56.136, src=172.31.0.65, latency=0.298,
jitter=0.037, pktloss=0.000%, mos=4.404, SLA id=1(pass), rmt_ver=2, rmt_sla=in, rmt_prio=150,
last_sla_change=10-15 15:06:36.610
Remote Health Check: rmt(1)
  Passive remote statistics of EDGE_T1(45):
DC1_A_FGT (root) (Interim)# diagnose sys link-monitor dynamic-bgp-peers
172.31.0.65(0): alive-count=1,total=1, route-suppressed=0, last_route_change=10-15
15:06:33.999
# diagnose sniffer packet any 'host 10.0.6.1' 4
interfaces=[any]
filters=[host 10.0.6.1]
......
541.094223 port4 in 10.0.3.2 -> 10.0.6.1: icmp: echo reply
541.094279 H1_T22 out 10.0.3.2 -> 10.0.6.1: icmp: echo reply
542.103485 H1_T22 in 10.0.6.1 -> 10.0.3.2: icmp: echo request
542.103614 port4 out 10.0.6.1 -> 10.0.3.2: icmp: echo request
542.103737 port4 in 10.0.3.2 -> 10.0.6.1: icmp: echo reply
542.103794 H1_T22 out 10.0.3.2 -> 10.0.6.1: icmp: echo reply
543.113468 H1_T22 in 10.0.6.1 -> 10.0.3.2: icmp: echo request
543.113602 port4 out 10.0.6.1 -> 10.0.3.2: icmp: echo request
```

**5.** Disable H1_T22 on Spoke-1 as well. All connections between Hub-1 and Spoke-1 are dead. At this point, Spoke-1's routes will be flagged as `suppressed` and set as `med 999`, then advertised to the external peer. As a result, traffic will switch over to Hub-2 and reach Spoke-1 on H2_T11. The `alive-count` is also changed from `1` to `0` and the route received from Hub-2 is set as med 20 and preferred.

```
# diagnose sys sdwan
                      health-check remote
Remote Health Check: rmt(2)
  Passive remote statistics of EDGE_T2(46):
Remote Health Check: rmt(1)
  Passive remote statistics of EDGE_T1(45):
DC1_A_FGT (root) (Interim)# diagnose sys link-monitor dynamic-bgp-peers
172.31.0.65(0): alive-count=0,total=1, route-suppressed=1, last_route_change=10-15
16:29:20.629
DC3_FGT (root) (Interim)# get router info bgp network 10.0.3.0/24
VRF 0 BGP routing table entry for 10.0.3.0/24
Paths: (2 available, best #2, table Default-IP-Routing-Table)
  Advertised to non peer-group peers:
   172.31.0.1
  Advertised to peer-groups:
  "EDGE"
  Original VRF 0
  65001
    172.31.0.1 from 172.31.0.1 (172.31.0.1)
      Origin IGP distance 20 metric 999, localpref 100, valid, external
      Community: 10:2
      Last update: Wed Oct 15 16:29:21 2025
  Original VRF 0
  65001
    172.31.0.2 from 172.31.0.2 (172.31.0.2)
      Origin IGP distance 20 metric 20, localpref 100, valid, external, best
      Community: 10:2
      Last update: Wed Oct 15 15:00:54 2025
# diagnose sniffer packet any 'host 10.0.6.1' 4
interfaces=[any]
filters=[host 10.0.6.1]
......
141.569312 H2_T11 in 10.0.6.1 -> 10.0.3.2: icmp: echo request
141.569454 port4 out 10.0.6.1 -> 10.0.3.2: icmp: echo request
141.569571 port4 in 10.0.3.2 -> 10.0.6.1: icmp: echo reply
141.569630 H2_T11 out 10.0.3.2 -> 10.0.6.1: icmp: echo reply
142.579272 H2_T11 in 10.0.6.1 -> 10.0.3.2: icmp: echo request
142.579410 port4 out 10.0.6.1 -> 10.0.3.2: icmp: echo request
142.579535 port4 in 10.0.3.2 -> 10.0.6.1: icmp: echo reply
142.579599 H2_T11 out 10.0.3.2 -> 10.0.6.1: icmp: echo reply
```

<!-- page 1691 -->
### Using PIM neighbor discovery

PIM neighbor discovery requires neighbors to have an IP address. This feature enables IPsec tunnels without IP addresses to borrow the IP address from a loopback interface to meet the PIM requirement.

```
config router multicast
    config interface
        edit "p1"
            set update-source <string>
        next
    end
end
```

| **Option** | **Description** |
|---|---|
| `update-source <string>` | Enter the name of the interface to use as source IP. |

<!-- page 1692 -->

### Example

In this SD-WAN example with BGP on loopback, the tunnel interfaces on the Hub and the Spoke do not have IP addresses, and they are configured to use the IP address from the loopback interface.

**To configure the Hub:**

**1.** On the Hub, configure the IPsec phase1 interfaces:

```
config vpn ipsec phase1-interface
    edit "p1"
        set type dynamic
        set interface "vlan1"
        set ike-version 2
        set peertype any
        set net-device disable
        set exchange-ip-addr4 10.200.1.1
        set exchange-ip-addr6 2001::10:200:1:1
        set proposal ...
        set add-route disable
        set dpd on-idle
        set npu-offload disable
        set dhgrp 20 21 14
        set auto-discovery-sender enable
        set transport udp
        set psksecret *
        set dpd-retryinterval 60
    next
    edit "p111"
        set type dynamic
        set interface "vlan111"
        set ike-version 2
        set peertype any
        set net-device disable
        set exchange-ip-addr4 10.200.1.1
        set exchange-ip-addr6 2001::10:200:1:1
        set proposal ...
        set add-route disable
        set dpd on-idle
        set npu-offload disable
        set dhgrp 20 21 14
        set auto-discovery-sender enable
        set transport udp
        set psksecret *
        set dpd-retryinterval 60
    next
end
```

<!-- page 1693 -->
**2.** Configure the system interfaces:

```
config system interface
    edit "p1"
        set type tunnel
        set interface "vlan1"
    next
    edit "p111"
        set type tunnel
        set interface "vlan111"
    next
    edit "lp-mc0"
        set vdom "vd11"
        set ip 8.8.8.1 255.255.255.255
        set type loopback
        set description "MC RP"
    next
    edit "lo1"
        set ip 10.200.1.1 255.255.255.255
        set allowaccess ping
        set type loopback
        config ipv6
            set ip6-address 2001::10:200:1:1/128
            set ip6-allowaccess ping
        end
    next
end
```

**3.** Configure multicast routing and identify the name of the interface to use as the source IP address:

```
config router multicast
    set multicast-routing enable
    config pim-sm-global
        set bsr-candidate enable
        set bsr-allow-quick-refresh enable
        set bsr-interface "lp-mc0"
        set bsr-priority 11
    end
    config interface
        edit "p1"
            set pim-mode sparse-mode
            set update-source "lo1"
        next
        edit "p111"
            set pim-mode sparse-mode
            set update-source "lo1"
        next
        edit "lp-mc0"
            set pim-mode sparse-mode
            set rp-candidate enable
            set rp-candidate-priority 1
            set rp-candidate-interval 30
        next
        edit "port2"
            set pim-mode sparse-mode
            set static-group "225.1.1.1"
        next
    end
end
```

<!-- page 1694 -->
**To configure the Spoke:**

**1.** On the Spoke, configure the IPsec phase1 interfaces:

```
config vpn ipsec phase1-interface
    edit "p2"
        set interface "vlan2"
        set ike-version 2
        set peertype any
        set net-device enable
        set exchange-ip-addr4 10.200.1.100
        set exchange-ip-addr6 2001::10:200:1:100
        set proposal ...
        set add-route disable
        set npu-offload disable
        set dhgrp 20 21 14
        set auto-discovery-receiver enable
        set transport udp
        set remote-gw 11.1.1.11
        set psksecret *
    next
    edit "p222"
        set interface "vlan222"
        set ike-version 2
        set peertype any
        set net-device enable
        set exchange-ip-addr4 10.200.1.100
        set exchange-ip-addr6 2001::10:200:1:100
        set proposal ...
        set add-route disable
        set npu-offload disable
        set dhgrp 20 21 14
        set auto-discovery-receiver enable
        set transport udp
        set remote-gw 111.1.1.11
        set psksecret *
    next
end
```

<!-- page 1695 -->
**2.** Configure the system interfaces:

```
config system interface
    edit "p2"
        set type tunnel
        set interface "vlan2"
    next
    edit "p222"
        set type tunnel
        set interface "vlan222"
    next
       edit "vlan22"
        set ip 22.1.1.2 255.255.255.0
        config ipv6
            set ip6-address 2001:22::2/64
        end
    next
    edit "lo1"
        set ip 10.200.1.100 255.255.255.255
        set allowaccess ping
        set type loopback
        config ipv6
            set ip6-address 2001::10:200:1:100/128
            set ip6-allowaccess ping
        end
    next
end
```

**3.** Configure multicast routing and identify the name of the interface to use as the source IP address:

```
config router multicast
    set multicast-routing enable
    config interface
        edit "p2"
            set pim-mode sparse-mode
            set update-source "lo2"
        next
        edit "p222"
            set pim-mode sparse-mode
            set update-source "lo2"
        next
        edit "vlan22"
            set pim-mode sparse-mode
        next
    end
end
```

<!-- page 1696 -->
**To verify:**

```
Spoke# get router info multicast pim sparse-mode bsr-info
PIMv2 Bootstrap information for VRF 0
  BSR address: 8.8.8.1
  Uptime:
               00:24:58, BSR Priority: 11, Hash mask length: 10
  Expires:
               00:01:12
  Role: Non-candidate BSR
  State: Accept Preferred
Spoke# get router info multicast pim sparse-mode rp-mapping
PIM Group-to-RP Mappings for VRF 0
Group(s): 224.0.0.0/4
  RP: 8.8.8.1
    Info source: 8.8.8.1, via bootstrap, priority 1
         Uptime: 00:24:03, expires: 00:01:12
Spoke# get router info multicast pim sparse-mode neighbor
Neighbor
                  Interface
                                    Uptime/Expires
                                                      Ver
                                                            DR
Address
                                                            Priority/Mode
10.200.1.1
                  p2
                                    00:28:07/00:01:38
                                                      v2
                                                            1 /
10.200.1.1
                  p222
                                    00:27:34/00:01:41
                                                      v2
                                                            1 /
Spoke# get router info multicast pim sparse-mode interface
Address
                Interface
                                VIFindex
                                               Ver/
                                                     Nbr
                                                            DR
                                                                  DR
                                               Mode
                                                     Count
                                                            Prior
10.200.1.100
                p2
                               1
                                               v2/S
                                                     1
                                                            1
                                                                  10.200.1.100
10.200.1.100
                p222
                               2
                                               v2/S
                                                     1
                                                            1
                                                                  10.200.1.100
22.1.1.2
                vlan22
                               3
                                               v2/S
                                                     0
                                                            1
                                                                  22.1.1.2
Spoke# get router info multicast pim sparse-mode interface-detail
p2 (vif 1):
             (VRF 0)
  Address 10.200.1.100, DR 10.200.1.100
  Hello period 30 seconds, Next Hello in 25 seconds
  Triggered Hello period 5 seconds
  Update source from vd2-lo1.
  Neighbors:
   10.200.1.1
p222 (vif 2):
               (VRF 0)
  Address 10.200.1.100, DR 10.200.1.100
  Hello period 30 seconds, Next Hello in 28 seconds
  Triggered Hello period 5 seconds
  Update source from vd2-lo1.
  Neighbors:
   10.200.1.1
vlan22 (vif 3):
                 (VRF 0)
  Address 22.1.1.2, DR 22.1.1.2
  Hello period 30 seconds, Next Hello in 27 seconds
  Triggered Hello period 5 seconds
  Neighbors:
Spoke# get router info multicast pim sparse-mode next-hop
Flags: N = New, R = RP, S = Source, U = Unreachable
VRF Destination
                    Type
                          Nexthop
                                    Nexthop
                                                   Nexthop
                                                            Nexthop Metric Pref
                                                                                 Refcnt
                            Num
                                    Addr
                                                   Ifindex
                                                            Name
________________________________________________________________________________________
0
    8.8.8.1
                    .RS.
                          1
                                    11.1.1.11
                                                   86
                                                                    0
                                                                           200
                                                                                 3
0
    22.1.1.22
                    ..S.
                          1
                                    22.1.1.22
                                                   69
                                                                    0
                                                                           0
                                                                                 3
State_seq: 1025202364
Spoke# get router info multicast pim sparse-mode table
IP Multicast Routing Table
(*,*,RP) Entries: 0
(*,G) Entries: 0
(S,G) Entries: 1
(S,G,rpt) Entries: 1
FCR Entries: 0
VRF 0 (22.1.1.22, 225.1.1.1) - 4
RPF nbr: 0.0.0.0
RPF idx: None
RPF RP(VRF=0): 8.8.8.1, 1, 2, 3, 1025202364
RPF Source(VRF=0): 3, 2, 1025202364
SPT bit: 1
Upstream State: JOINED
Downstream Expired: 0
 Local:
     Total: 0
 Joined:
     p222
     Total: 1
 Lost assert:
     Total: 0
 Outgoing:
     p222
     Total: 1
VRF 0 (22.1.1.22, 225.1.1.1, rpt)
RP: 0.0.0.0
RPF nbr: 10.200.1.1
RPF idx: p2
RPF RP(VRF=0): 8.8.8.1, 1, 2, 3, 1025202364
RPF Source(VRF=0): 3, 2, 1025202364
Upstream State: RPT NOT JOINED
Downstream Expired: 0
 Local:
     Total: 0
 Pruned:
     Total: 0
 Lost assert:
     Total: 0
 Outgoing:
     Total: 0
```

<!-- page 1698 -->
## Local out traffic

Local out, or self-originating, traffic is traffic that originates from the FortiGate going to external servers and services. The traffic can be from Syslog, FortiAnalyzer logging, FortiGuard services, remote authentication, and others.

By default, local out traffic relies on routing table lookups to determine the egress interface that is used to initiate the connection. However, many types of local out traffic support selecting the egress interface based on SD-WAN or manually specified interfaces. When manually specifying the egress interface, ensure it is the actual physical interface through which traffic exits the FortiGate. In such cases, the source IP address may also be manually configured, even if it is not assigned to that interface.

Go to *Network > Local Out Routing* to configure the available types of local out traffic. Some types of traffic can only be configured in the CLI.

By default *Local Out Routing* is not visible in the GUI. Go to *System > Feature Visibility* to enable it. See Feature visibility on page 4435 for more information.

When VDOMs are enabled, the following entries are available on the local out routing page:

| **Global view** | **VDOM view** |
|---|---|
| **External Resources** | **LDAP Servers** |

| AWS_IP_Blacklist | ldap |
|---|---|

| AWS_Malware_Hash | **Log** |
|---|---|

| **Log** | Log FortiAnalyzer Override Settings |
|---|---|

| Log FortiAnalyzer Setting | Log Syslogd Override Settings |
|---|---|

| Log FortiAnalyzer Cloud Setting | **RADIUS Servers** |
|---|---|

| FortiGate Cloud Log Settings | fac_radius_server |
|---|---|

| Log Syslogd Setting | **TACACS+** |
|---|---|

| **System** | TACACS |
|---|---|

> System DNS
>
> System FortiGuard
>
> System FortiSandbox

<!-- page 1699 -->

If a service is disabled, it is grayed out. To enable it, select the service and click *Enable Service*. If a service is enabled, there is a *Local Out Setting* button in the gutter of that service's edit page to directly configure the local-out settings.

### Examples

**To configure DNS local-out routing:**

**1.** Go to *Network > Local Out Routing* and double-click *System DNS*. **2.** For *Outgoing interface*, select one of the following:

| **Option** | **Description** |
|---|---|
| **Auto** | Select the outgoing interface automatically based on the routing table. |
| **SD-WAN** | Select the outgoing interface using the configured SD-WAN interfaces and rules. |
| **Specify** | Select the outgoing interface from the dropdown. |

**3.** If *Specify* is selected, select a setting for *Source IP*:

| **Option** | **Description** |
|---|---|
| **Use Interface IP** | Use the primary IP, which cannot be configured by the user. |
| **Manually** | Selected an IP from the list, if the selected interface has multiple IPs configured. |

**4.** Click *OK*.

**To edit local-out settings from a RADIUS server entry:**

**1.** Go to *User & Authentication > RADIUS Servers* and double-click an entry to edit it. **2.** Click *Local Out Setting*.

<!-- page 1700 -->

The *Edit Local Out Setting* pane opens. **3.** Configure the settings for *Outgoing interface* and *Source IP*.

**4.** Click *OK*.

**To edit multiple entries concurrently:**

**1.** Go to *Network > Local Out Routing*. **2.** If applicable, select *IPv4* or *IPv6*. *IPv4+IPv6* does not support multi-select. **3.** Click *Multi-Select Mode*. All of the local out settings that can be edited concurrently are shown. **4.** Select the specific entries, or click *Select All* to select all of the entries.

**5.** Click *Edit* and configure the local out settings as required.

<!-- page 1701 -->

**6.** Click *OK*. **7.** Click *Exit Multi-Select Mode* to return to the normal view.

### Configuring local out routing in the CLI

Some local out routing settings can only be configured using the CLI.

**PING**

IPv4 and IPv6 pings can be configured to use SD-WAN rules:

```
execute ping-options use-sdwan {yes | no}
execute ping6-options use-sd-wan {yes | no}
```

**Traceroute**

IPv4 traceroute can be configured to use SD-WAN rules:

```
execute traceroute-options use-sdwan {yes | no}
```

**Central management**

Central management traffic can use SD-WAN rules or a specific interface:

```
config system central-management
    set interface-select-method {auto | sdwan | specify}
    set interface <interface>
end
```

**NTP server**

NTP server traffic can use SD-WAN rules or a specific interface:

```
config system ntp
    config ntpserver
        edit <id>
            set interface-select-method {auto | sdwan | specify}
            set interface <interface>
        next
    end
end
```

<!-- page 1702 -->
**DHCP proxy**

DHCP proxy traffic can use SD-WAN rules or a specific interface:

```
config system settings
    set dhcp-proxy-interface-select-method {auto | sdwan | specify}
    set dhcp-proxy-interface <interface>
end
```

| **Option** | **Description** |
|---|---|
| **dhcp-proxy-interface-select-** **method {auto \| sdwan \|** **specify}** | Select the interface selection method: • `auto`: Set the outgoing interface automatically (default). • `sdwan`: Set the interface by SD-WAN or policy routing rules. • `specify`: Set the interface manually. |
| **dhcp-proxy-interface** **<interface>** | Specify the outgoing interface. This option is only available and must be configured when `interface-select-method` is `specify`. |

**DHCP relay**

DHCP relay traffic can use SD-WAN rules or a specific interface:

```
config system interface
    edit <interface>
        set dhcp-relay-interface-select-method {auto | sdwan | specify}
        set dhcp-relay-interface <interface>
    next
end
```

| **Option** | **Description** |
|---|---|
| **dhcp-relay-interface-select-** **method {auto \| sdwan \|** **specify}** | Select the interface selection method: • `auto`: Set the outgoing interface automatically (default). • `sdwan`: Set the interface by SD-WAN or policy routing rules. • `specify`: Set the interface manually. |
| **dhcp-relay-interface** **<interface>** | Specify the outgoing interface. This option is only available and must be configured when `interface-select-method` is `specify`. |

**CA and local certificate renewal with SCEP**

Certificate renewal with SCEP traffic can use SD-WAN rules or a specific interface:

```
config vpn certificate setting
    set interface-select-method {auto | sdwan | specify}
    set interface <interface>
end
```

**IPS TLS protocol active probing**

TLS active probing can use SD-WAN rules or a specific interface:

<!-- page 1703 -->

```
config ips global
    config tls-active-probe
        set interface-selection-method {auto | sdwan | specify}
        set interface <interface>
        set vdom <VDOM>
        set source-ip <IPv4 address>
        set source-ip6 <IPv6 address>
    end
end
```

| **Option** | **Description** |
|---|---|
| **interface-select-method** **{auto \| sdwan \| specify}** | Select the interface selection method: • `auto`: Set the outgoing interface automatically (default). • `sdwan`: Set the interface by SD-WAN or policy routing rules. • `specify`: Set the interface manually. |
| **interface <interface>** | Specify the outgoing interface. This option is only available and must be configured when `interface-select-method` is `specify`. |
| **vdom <VDOM>** | Specify the VDOM. This option is only available and must be configured when `interface-select-method` is `sdwan` or `specify`. |
| **source-ip <IPv4 address>** | Specify the source IPv4 address. This option is only available and must be configured when `interface-select-method` is `sdwan` or `specify`. |
| **source-ip6 <IPv6 address>** | Specify the source IPv6 address. This option is only available and must be configured when `interface-select-method` is `sdwan` or `specify`. |

**NetFlow and sFlow**

NetFlow and sFlow can use SD-WAN rules or a specific interface.

The `netflow` command is global, and utilized by the management VDOM. The `vdom-netflow` command is only available for non-management VDOMs.

```
config system {netflow | vdom-netflow}
    set interface-select-method {auto | sdwan | specify}
    set interface <interface>
end
config system {sflow | vdom-sflow}
    config collectors
        edit <id>
            set interface-select-method {auto | sdwan | specify}
            set interface <interface>
        next
    end
end
```

<!-- page 1704 -->
| **Option** | **Description** |
|---|---|
| **interface-select-method** **{auto \| sdwan \| specify}** | Select the interface selection method: • `auto`: Set the outgoing interface automatically (default). • `sdwan`: Set the interface by SD-WAN or policy routing rules. • `specify`: Set the interface manually. |
| **interface <interface>** | Specify the outgoing interface. This option is only available and must be configured when `interface-select-method` is `specify`. |

**FortiClient EMS**

FortiClient EMS endpoint control traffic can use SD-WAN rules or a specific interface:

```
config endpoint-control fctems
    edit 1
        set status enable
        set name fctems1
        set interface-select-method {auto | sdwan | specify}
        set interface <interface>
    next
end
```

**TACACS+**

System log entries can be sent to external TACACS+ accounting servers. TACACS+ traffic can use SD-WAN rules or a specific IP address:

```
config log tacacs+accounting setting
    set interface-select-method {auto | sdwan | specify}
    set source-ip <IP address>
end
```

**SNMP**

SNMP Trap traffic can use SD-WAN rules or a specific interface:

```
config system snmp community
    edit <id>
        config hosts
            edit <id>
                set interface-select-method {auto | sdwan | specify}
            next
        end
config system snmp user
    edit <user>
        set interface-select-method {auto | sdwan | specify}
    next
end
```

<!-- page 1705 -->
