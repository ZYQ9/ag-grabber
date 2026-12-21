---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "SD-WAN"
title: "SD-WAN members and zones"
pages: [1177, 1200]
---

# SD-WAN members and zones

<!-- page 1177 -->

SD-WAN bundles interfaces together into zones. Interfaces are first configured as SD-WAN members. This does not change the interface, it just allows SD-WAN to reference the interface as a member. SD-WAN member interfaces can be any interface supported by FortiGates, such as physical ports, VLAN interfaces, LAGs, IPsec tunnels, GRE tunnels, IPIP tunnels, and FortiExtender interfaces. Once SD-WAN members are configured, they can be assigned to a zone. Zones are used in policies as source and destination interfaces, in static routes, and in SD-WAN rules.

Multiple zones can be used to group SD-WAN interfaces for logical scenarios, such as overlay and underlay interfaces. Using multiple zones in policies allows for more granular control over functions like resource access and UTM access. Individual SD-WAN member interfaces cannot be used directly in policies, but they can be moved between SD-WAN zones at any time. If a member interface requires a special SD-WAN consideration, it can be put into an SD-WAN zone by itself.

SD-WAN zones and members can be used in IPv4 and IPv6 static routes to make route configurations more flexible. SD-WAN zones and members can be used in SD-WAN rules to simplify the rule configuration. See Specify an SD-WAN zone in static routes and SD-WAN rules on page 1183 for more information.

SD-WAN zones can also be specified as interfaces in Local In policies, DoS policies, Multicast policies, TTL policies, and central SNAT maps. See Specify SD-WAN zones in some policies on page 1190 for more information.

When the Security Fabric is configured, SD-WAN zones are included in the Security Fabric topology views.

Starting in FortiOS 7.6.5, some FortiGate models with two WAN interfaces have a default SD-WAN configuration. See Default SD-WAN configuration on FortiGate models with two WAN ports on page 138 for more information.

## Topology

This topology is used in the following procedures:

- Configuring SD-WAN member interfaces

- Configuring SD-WAN zones

- Using SD-WAN zones

<!-- page 1178 -->

## Configuring SD-WAN member interfaces

When configuring SD-WAN zones and members, it does not matter what order they are defined. In this example, the members are defined first, and they will be placed temporarily in the default zone called virtual-wan-link. A zone must be defined when creating a member, and the overlay and underlay zones will created in the next procedure. It is standard practice to create SD-WAN members for each underlay and overlay interface, as most SD-WAN implementations apply SD-WAN intelligence to both underlay and overlay networks.

The following options can be configured for SD-WAN members:

| **GUI option** | **CLI option** | **Description** |
|---|---|---|
| *Interface* | `interface` | Select the interface to use as an SD-WAN member. Optionally, select *None* in the GUI to not use an interface yet. |
| *SD-WAN Zone* | `zone` | Select the destination zone if it exists at the time of member creation. Otherwise, the default virtual-wan-link zone is applied. A new zone can be created within the GUI dropdown field. |
| *Gateway/IPv6 Gateway* | `gateway/gateway6` | Enter the default gateway for the interface. For interfaces that already have a default gateway, such as those configured using DHCP, this field is pre- populated in the GUI. |
| **GUI option** | **CLI option** | **Description** |
| *Cost* | `cost` | Enter the cost of the interface for services in SLA mode (0 - 4294967295, default = 0). A lower cost has a higher preference. |
| *Fallback priority* | `priority` | Enter the priority of the interface for IPv4 (1 - 65535, default = 1). The priority is used in the static route created for the SD-WAN member interface and in SD- WAN rules (including the implicit rule). When priority is used to determine the best route, the lower value takes precedence. |
| *Status* | `status` | Enable or disable the interface in SD- WAN. |
| n/a | `source/source6` | Set the source IP address used in the health check packet to the server. |

<!-- page 1179 -->

**To configure the SD-WAN members and add them to the default zone in the GUI:**

**1.** Go to *Network > SD-WAN*, select the *SD-WAN Zones* tab, and click *Create New > SD-WAN Member*. **2.** Set the *Interface* to *WAN1*. **3.** Leave the *SD-WAN Zone* as *virtual-wan-link*.

**4.** Click *OK*. **5.** Repeat these steps to create SD-WAN members for the WAN2, VPN1, and VPN2 interfaces.

**To configure the SD-WAN members and add them to the default zone in the CLI:**

```
config system sdwan
    config members
        edit 1
            set interface "WAN1"
            set zone "virtual-wan-link"
        next
        edit 2
            set interface "WAN2"
            set zone "virtual-wan-link"
        next
        edit 3
            set interface "VPN1"
            set zone "virtual-wan-link"
        next
        edit 4
            set interface "VPN2"
            set zone "virtual-wan-link"
        next
    end
end
```

<!-- page 1180 -->
## Configuring SD-WAN zones

While SD-WAN zones are primarily used to logically group interfaces that are often used for the same purpose (such as WAN1 and WAN2), sometimes an SD-WAN zone can have a single member. This is due to the constraint that SD-WAN members may not be referenced directly in policies; however, SD-WAN members can be referenced directly in SD-WAN rules.

In this example, two zones named Overlay and Underlay are configured, and the member interfaces are added to their respective zones.

**To configure the SD-WAN zones in the GUI:**

**1.** Go to *Network > SD-WAN* and select the *SD-WAN Zones* tab. **2.** Click *Create New > SD-WAN Zone*. **3.** Enter the *Name*, *Underlay*. **4.** Set the *Interface members* to *WAN1* and *WAN2*.

**5.** Click *OK*. **6.** Repeat these steps to configure the *Overlay* zone with members VPN1 and VPN2.

**To configure the SD-WAN zones in the CLI:**

**1.** Configure the SD-WAN zones:

```
config system sdwan
    config zone
        edit "Overlay"
        next
        edit "Underlay"
        next
    end
end
```

<!-- page 1181 -->
**2.** Add the member interfaces to their respective zones:

```
config system sdwan
    config members
        edit 1
            set interface WAN1
            set zone "Underlay"
        next
        edit 2
            set interface WAN2
            set zone "Underlay"
        next
        edit 3
            set interface VPN1
            set zone "Overlay"
        next
        edit 4
            set interface VPN2
            set zone "Overlay"
        next
    end
end
```

In the `config zone` settings, there is a `service-sla-tie-break` parameter that includes three options for the tie-break method used when multiple interfaces in a zone are eligible for traffic:

- `cfg-order`: members that meet the SLA are selected in the order they are configured (default).

- `fib-best-match`: members that meet the SLA are selected that match the longest prefix in the routing table.

- `input-device`: members that meet the SLA are selected by matching the input device. See Overlay stickiness on page 1726 for more information.

## Using SD-WAN zones

Once SD-WAN zones are defined, they can be used in firewall policies. This section covers three policy scenarios:

- Datacenter resource access

- Direct internet access

- Remote internet access

<!-- page 1182 -->

SD-WAN zones are a critical component of SD-WAN rules. See Fields for configuring WAN intelligence on page 1267 for more information.

### Datacenter resource access

Datacenter resources are made available through the VPN branches or overlay. In this example, there are two SD-WAN members in the overlay zone that the branch FortiGate can use to route traffic to and from the datacenter resource. The overlay zone is used as the destination in the firewall policy.

**To configure the firewall policy:**

**1.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **2.** Configure the following settings:

| **Name** | *DC_Access* |
|---|---|
| **Incoming Interface** | *LAN* |
| **Outgoing Interface** | *Overlay* |
| **Source** | *Branch_LAN* |
| **Destination** | *DC_LAN* |
| **Action** | *ACCEPT* |

**3.** Configure the other settings as needed. **4.** Click *OK*.

This firewall policy allows traffic to any interfaces included in the zone. The SD-WAN rules contain the intelligence used to select which members in the zone to use.

### Direct internet access

Direct internet access (DIA) is how a branch may access resources contained on the public internet. This can be non-business resources (such as video streaming sites), or publically available business resources (such as vendor portals).

**To configure the firewall policy:**

**1.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **2.** Configure the following settings:

| **Name** | *DIA* |
|---|---|
| **Incoming Interface** | *LAN* |
| **Outgoing Interface** | *Underlay* |
| **Source** | *Branch_LAN* |
| **Destination** | *all* |
| **Action** | *ACCEPT* |

<!-- page 1183 -->

**3.** Configure the other settings as needed. **4.** Click *OK*.

### Remote internet access

Remote internet access (RIA) is the ability for a branch location to route public internet access requests across the overlay and out one of the hub's (or datacenter's) WAN interfaces. This option is effective when a branch has a WAN circuit with a local ISP and a second circuit that is private, such as MPLS. When the WAN circuit goes down, it is possible to send traffic through the hub using the MPLS overlay.

**To configure the firewall policy:**

**1.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **2.** Configure the following settings:

| **Name** | *RIA* |
|---|---|
| **Incoming Interface** | *LAN* |
| **Outgoing Interface** | *Overlay* |
| **Source** | *Branch_LAN* |
| **Destination** | *all* |
| **Action** | *ACCEPT* |

**3.** Configure the other settings as needed. **4.** Click *OK*.

## Specify an SD-WAN zone in static routes and SD-WAN rules

SD-WAN zones can be used in IPv4 and IPv6 static routes, and in SD-WAN service rules. This makes route configuration more flexible, and simplifies SD-WAN rule configuration.

**To configure an SD-WAN zone in a static route in the GUI:**

**1.** Go to *Network > Static Routes* **2.** Edit an existing static route, or click *Create New* to create a new route. **3.** Set *Interface* to one or more SD-WAN zones.

<!-- page 1184 -->

**4.** Configure the remaining settings are required. **5.** Click *OK*.

**To configure an SD-WAN zone in a static route in the CLI:**

```
config router {static | static6}
    edit 1
        set sdwan-zone <zone> <zone> ...
    next
end
```

**To configure an SD-WAN zone in an SD-WAN rule in the GUI:**

**1.** Go to *Network > SD-WAN* and select the *SD-WAN Rules* tab **2.** Edit an existing rule, or click *Create New* to create a new rule. **3.** In the *Zone preference* field add one or more SD-WAN zones.

**4.** Configure the remaining settings are needed. **5.** Click *OK*.

**To configure an SD-WAN zone in an SD-WAN rule in the CLI:**

```
  config system sdwan
     config service
         edit 1
             set priority-zone <zone>
         next
    end
end
```

<!-- page 1185 -->
### Examples

In these two examples, three SD-WAN members are created. Two members, port13 and port15, are in the default zone (*virtual-wan-link*), and the third member, to_FG_B_root, is in the *SASE* zone.

### Example 1

In this example:

- Two service rules are created. Rule 1 uses the *virtual-wan-link* zone, and rule 2 uses the *SASE* zone.

- Two IPv4 static routes are created. The first route uses the *virtual-wan-link* zone, and the second route uses the *SASE* zone.

**To configure the SD-WAN:**

**1.** Assign port13 and port15 to the *virtual-wan-link* zone and to_FG_B_root to the *SASE* zone:

```
config system sdwan
    set status enable
    config members
        edit 1
            set interface "port13"
            set zone "virtual-wan-link"
            set gateway 10.100.1.1
        next
        edit 2
            set interface "port15"
            set zone "virtual-wan-link"
            set gateway 10.100.1.5
        next
        edit 3
            set interface "to_FG_B_root"
            set zone "SASE"
        next
    end
end
```

**2.** Create two service rules, one for each SD-WAN zone:

<!-- page 1186 -->

```
config system sdwan
    config service
        edit 1
            set dst "10.100.20.0"
            set priority-zone "virtual-wan-link"
        next
        edit 2
            set internet-service enable
            set internet-service-name "Fortinet-FortiGuard"
            set priority-zone "SASE"
        next
    end
end
```

**3.** Configure static routes for each of the SD-WAN zones:

```
config router static
    edit 1
        set distance 1
        set sdwan-zone "virtual-wan-link"
    next
    edit 2
        set dst 172.16.109.0 255.255.255.0
        set distance 1
        set sdwan-zone "SASE"
    next
end
```

**To verify the results:**

**1.** Check the service rule 1 diagnostics:

```
# diagnose sys sdwan service4 1
Service(1): Address Mode(IPV4) flags=0x200 use-shortcut-sla
  Gen(1), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(manual)
  Members(2):
    1: Seq_num(1 port13), alive, selected
    2: Seq_num(2 port15), alive, selected
  Dst address(1):
        10.100.20.0-10.100.20.255
```

Both members of the *virtual-wan-link* zone are selected. In manual mode, the interface members are selected based on the member configuration order. In SLA and priority mode, the order depends on the link status. If all of the link statuses pass, then the members are selected based on the member configuration order. **2.** Check the service rule 2 diagnostics:

```
# diagnose sys sdwan service4 2
Service(2): Address Mode(IPV4) flags=0x200 use-shortcut-sla
  Gen(1), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(manual)
  Members(1):
    1: Seq_num(3 to_FG_B_root), alive, selected
  Internet Service(1): Fortinet-FortiGuard(1245324,0,0,0)
```

<!-- page 1187 -->
The member of the *SASE* zone is selected. **3.** Review the routing table:

```
# get router info routing-table static
Routing table for VRF=0
S*
        0.0.0.0/0 [1/0] via 10.100.1.1, port13
                  [1/0] via 10.100.1.5, port15
S
        172.16.109.0/24 [1/0] via 172.16.206.2, to_FG_B_root
```

The default gateway has the members from the *virtual-wan-link* zone, and the route to 172.16.10.9.0/24 has the single member from the *SASE* zone.

### Example 2

In this example, two IPv6 static routes are created. The first route uses the *virtual-wan-link* zone, and the second route uses the *SASE* zone.

**To configure the SD-WAN:**

**1.** Configure port13 and port15 with IPv6 addresses and assign them to the *virtual-wan-link* zone, and assign to_FG_B_root to the *SASE* zone:

```
config system sdwan
    set status enable
    config members
        edit 1
            set interface "port13"
            set zone "virtual-wan-link"
            set gateway6 2004:10:100:1::1
            set source6 2004:10:100:1::2
        next
        edit 2
            set interface "port15"
            set zone "virtual-wan-link"
            set gateway6 2004:10:100:1::5
            set source6 2004:10:100:1::6
        next
        edit 3
            set interface "to_FG_B_root"
            set zone "SASE"
        next
    end
end
```

**2.** Configure IPv6 static routes for each of the SD-WAN zones:

```
config router static6
    edit 1
        set distance 1
        set sdwan-zone "virtual-wan-link"
    next
    edit 2
        set dst 2003:172:16:109::/64
        set distance 1
        set sdwan-zone "SASE"
    next
end
```

<!-- page 1188 -->
**To verify the results:**

**1.** Review the routing table:

```
# get router info6 routing-table static
Routing table for VRF=0
S*
        ::/0 [1/0] via 2004:10:100:1::1, port13, 00:20:51, [1024/0]
             [1/0] via 2004:10:100:1::5, port15, 00:20:51, [1024/0]
S
        2003:172:16:109::/64 [1/0] via ::ac10:ce02, to_FG_B_root, 00:20:51, [1024/0]
S
        2003:172:16:209::/64 [5/0] via ::ac10:ce02, to_FG_B_root, 14:40:14, [1024/0]
```

The IPv6 default route includes the members from the *virtual-wan-link* zone, and the route to 2003:172:16:109::/64 has the single member from the *SASE* zone.

## Defining a preferred source IP for local-out egress interfaces on SD-WAN members

The preferred source IP can be configured on SD-WAN members so that local-out traffic is sourced from that IP. In the following example, two SD-WAN members (port5 and port7) will use loopback1 and loopback2 as sources instead of their physical interface address. A static route is created for destination 200.0.0.0/24 to use the virtual-wan-link. In turn, the FortiGate will create two ECMP routes to the member gateways and source the traffic from the loopback IPs.

**To configure preferred source IPs for SD-WAN members:**

**1.** Configure the SD-WAN members and other settings:

```
config system sdwan
    set status enable
    config zone
        edit "virtual-wan-link"
        next
    end
    config members
        edit 1
            set interface "port5"
            set gateway 10.100.1.1
            set preferred-source 1.1.1.1
            set source 1.1.1.1
        next
        edit 2
            set interface "port7"
            set gateway 10.100.1.5
            set preferred-source 1.1.1.2
            set source 1.1.1.2
        next
    end
end
```

<!-- page 1189 -->
In the SD-WAN `config members` settings, configuring the `source` for the health check probes is still required. SD-WAN adds dedicated kernel routes (proto=17) for the health checks using the interface IP or source IP when specified. To view the kernel routes, use `diagnose ip route` `list`.

**2.** Configure the static route:

```
config router static
    edit 2000
        set dst 200.0.0.0 255.255.255.0
        set distance 1
        set sdwan-zone "virtual-wan-link"
    next
end
```

**To verify the configuration:**

**1.** Verify the kernel routing table for 200.0.0.0/24:

```
# get router info kernel | grep -A 2 200.0.0.0/24
tab=254 vf=0 scope=0 type=1 proto=11 prio=1 0.0.0.0/0.0.0.0/0->200.0.0.0/24 pref=0.0.0.0
        gwy=10.100.1.1 flag=14 hops=255 oif=13(port5) pref=1.1.1.1
        gwy=10.100.1.5 flag=14 hops=254 oif=15(port7) pref=1.1.1.2
```

**2.** Verify the routing table for 200.0.0.0/24:

```
# get router info routing-table details 200.0.0.0/24
Routing table for VRF=0
Routing entry for 200.0.0.0/24
  Known via "static", distance 1, metric 0, best
  * vrf 0 10.100.1.1, via port5, prefsrc 1.1.1.1
  * vrf 0 10.100.1.5, via port7, prefsrc 1.1.1.2
```

<!-- page 1190 -->
**3.** Run a sniffer trace after some traffic passes. **a.** When traffic leaves port5:

```
# diagnose sniffer packet any "host 200.0.0.1" 4
interfaces=[any]
filters=[host 200.0.0.1]
6.592488 port5 out 1.1.1.1 -> 200.0.0.1: icmp: echo request
7.592516 port5 out 1.1.1.1 -> 200.0.0.1: icmp: echo request
8.592532 port5 out 1.1.1.1 -> 200.0.0.1: icmp: echo request
```

**b.** When traffic leaves port7:

```
# diagnose sniffer packet any "host 200.0.0.1" 4
interfaces=[any]
filters=[host 200.0.0.1]
75.664173 port7 out 1.1.1.2 -> 200.0.0.1: icmp: echo request
76.664194 port7 out 1.1.1.2 -> 200.0.0.1: icmp: echo request
```

Traffic exiting each interface is sourced from the corresponding loopback IP.

Individual source IP commands, such as FortiManager source IP and FortiAnalyzer source IP, take precedence over these preferred-source configurations.

## Specify SD-WAN zones in some policies

SD-WAN zones can be specified as interfaces in Local In policies, DoS policies, Multicast policies, TTL policies, and central SNAT maps. This simplifies policy management and improves operational efficiency.

```
config firewall local-in-policy
    edit <id>
        set intf <SD-WAN zone>
    next
end
config firewall DoS-policy
    edit <id>
        set interface <SD-WAN zone>
    next
end
config firewall interface-policy
    edit <id>
        set interface <SD-WAN zone>
    next
end
config firewall multicast-policy
    edit <id>
        set srcintf <SD-WAN zone>
        set dstintf <SD-WAN zone>
    next
end
config firewall ttl-policy
    edit <id>
        set srcintf <SD-WAN zone>
    next
end
config firewall central-snat-map
    edit <id>
        set srcintf <SD-WAN zone>
        set dstintf <SD-WAN zone>
    next
end
```

<!-- page 1191 -->
### Example

**To configure a use an SD-WAN zone as an interface in some policies:**

**1.** Configure an SD-WAN zone:

```
config system sdwan
    set status enable
    config zone
        edit "virtual-wan-link"
        next
        edit "test"
        next
    end
    config members
        edit 1
            set interface "agg1"
            set zone "test"
            set gateway 172.16.203.2
        next
        edit 2
            set interface "vlan100"
            set zone "test"
            set gateway 172.16.206.2
        next
    end
end
```

**2.** Use that SD-WAN zone as an interface in policies:

```
config firewall local-in-policy
    edit 1
        set intf "test"
        set srcaddr "172.16.205.0"
        set dstaddr "all"
        set service "ALL"
        set schedule "always"
    next
end
config firewall DoS-policy
    edit 1
        set interface "test"
        set srcaddr "172.16.205.0"
        set dstaddr "all"
        set service "ALL"
        config anomaly
            edit "tcp_syn_flood"
                set threshold 2000
            next
            edit "tcp_port_scan"
                set threshold 1000
            next
            edit "tcp_src_session"
                set threshold 5000
            next
            ...
        end
    next
end
config firewall interface-policy
    edit 1
        set interface "test"
        set srcaddr "172.16.205.0"
        set dstaddr "all"
        set service "ALL"
    next
end
config firewall multicast-policy
    edit 1
        set srcintf "test"
        set dstintf "any"
        set srcaddr "172.16.205.0"
        set dstaddr "all"
    next
end
config firewall ttl-policy
    edit 1
        set srcintf "test"
        set srcaddr "172.16.205.0"
        set service "ALL"
        set schedule "always"
        set ttl 5
    next
end
config firewall central-snat-map
    edit 1
        set srcintf any
        set dstintf "test"
        set orig-addr "all"
        set dst-addr "172.16.205.0"
    next
end
```

<!-- page 1193 -->
## Control SD-WAN interface usage based on monthly traffic volume

Sometimes, SD-WAN underlay members may have monthly total bandwidth usage limits, which incurs overage costs with their ISPs once the limit is exceeded. To accomplish traffic steering based on monthly traffic volume, volume quota limit, billing start day, and related settings are added to SD-WAN members.

If accumulated traffic volume on one member exceeds the specified quota limit within one-month billing period, the member's cost, weight, or volume-ratio value can be automatically adjusted to force or redirect traffic to other members.

Traffic billing and steering based on monthly traffic volume supports high availability (HA).

The `config system sdwan` command has new options:

```
config system sdwan
    config members
        edit 1
            set quota-limit <integer>
            set billing-start-day <integer>
            set overage {enable | disable}
            set overage-cost <integer>
            set overage-weight <integer>
            set overage-volume-ratio <integer>
        next
    end
end
```

| **Option** | **Description** |
|---|---|
| `quota-limit <integer>` | Volume quota limit assigned to this member in gigabytes (0 - 10485760, default = 0). |
| `billing-start-day` `<integer>` | Volume billing start day when this member's volume usage will begin to calculate (1 - 31, default = 1). Available when `quota-limit` is set. |
| `overage {enable \| disable}` | Enable/disable the volume overage when member's volume usage reaches quota-limit. Available when `quota-limit` is set. |
| **Option** | **Description** |
| `overage-cost <integer>` | Cost value for this member when its volume is over quota and overage is enabled (0 - 4294967295, default = 0). Available when `quota-limit` is set. |
| `overage-weight <integer>` | Weight value for this member when its volume is over quota and overage is enabled (0 - 255, default = 1). Available when `quota-limit` is set. |
| `overage-volume-ratio` `<integer>` | Volume ratio value for this member when its volume is over quota and overage is enabled (1 - 255, default = 1). Available when `quota-limit` is set. |

<!-- page 1194 -->

A new diagnose command is available:

```
# diagnose sys sdwan bill
                           member 1
```

### Example

In this example:

- FGT_A has two SD-WAN members: agg1 and dmz.

- The service provider grants 2 GB bandwidth to agg1 per month. If 2 GB bandwidth on agg1 is reached within the one month billing period, traffic will switch to dmz for the rest of the billing period by increasing agg1's cost to deprioritize agg1.

- On the next billing day, 2 GB quota and cost will be reset and traffic switches back to agg1.

**To configure interface usage based on monthly traffic volume:**

**1.** Configure SD-WAN members. In this example:

- Traffic volume limit is 2 GB within one-month billing period (`quota-limit 2`).

- The start day is the first day in the month (`billing-start-day 1`).

- The overage function is enabled (`overage enable`).

- Cost 10 will be set when accumulated traffic volume on it exceeds 2 GB (`overage-cost 10`).

<!-- page 1195 -->

- The overage weight will be set when accumulated traffic volume on it exceeds 2 GB (`overage-weight` `1`).

- The volume ratio will be set when accumulated traffic volume on it exceeds 2 GB (`overage-volume-ratio 1`). In addition, `mode sla` is set for IPv4 and IPv6 services.

```
config system sdwan
    set status enable
    config zone
        edit "virtual-wan-link"
        next
    end
    config members
        edit 1
            set interface "agg1"
            set gateway 172.16.203.2
            set gateway6 2000:172:16:203::2
            set quota-limit 2
            set billing-start-day 1
            set overage enable
            set overage-cost 10
            set overage-weight 1
            set overage-volume-ratio 1
        next
        edit 2
            set interface "dmz"
            set gateway 172.16.208.2
            set gateway6 2000:172:16:208::2
        next
    end
    config health-check
        edit "1"
            set server "2.2.2.2"
            set update-static-route disable
            set members 0
            config sla
                edit 1
                next
            end
        next
        edit "2"
            set addr-mode ipv6
            set server "2000::2:2:2:2"
            set update-static-route disable
            set members 0
            config sla
                edit 1
                next
            end
        next
    end
    config service
        edit 1
            set name "1"
            set mode sla
            set dst "all"
            set src "172.16.205.0"
            config sla
                edit "1"
                    set id 1
                next
            end
            set priority-members 1 2
        next
        edit 2
            set name "2"
            set addr-mode ipv6
            set mode sla
            config sla
                edit "2"
                    set id 1
                next
            end
            set priority-members 1 2
            set dst6 "all"
            set src6 "2000:172:16:205::0"
        next
    end
end
```

<!-- page 1196 -->
**2.** Check SD-WAN status: The agg1 interface is preferred to forward IPv4 and IPv6 traffic. The 2 GB quota limit has not been reached.

```
# diagnose sys sdwan
                      service4
Service(1): Address Mode(IPV4) flags=0x4200 use-shortcut-sla use-shortcut
 Tie break: cfg
 Shortcut priority: 2
  Gen(1), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(sla), sla-compare-order
  Members(2):
    1: Seq_num(1 agg1 virtual-wan-link), alive, sla(0x1), gid(0), cfg_order(0), local cost(0),
selected
    2: Seq_num(2 dmz virtual-wan-link), alive, sla(0x1), gid(0), cfg_order(1), local cost(0),
selected
  Src address(1):
        172.16.205.0-172.16.205.255
  Dst address(1):
        0.0.0.0-255.255.255.255
# diagnose sys sdwan
                      service6
Service(2): Address Mode(IPV6) flags=0x4200 use-shortcut-sla use-shortcut
 Tie break: cfg
 Shortcut priority: 2
  Gen(2), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(sla), sla-compare-order
  Members(2):
    1: Seq_num(1 agg1 virtual-wan-link), alive, sla(0x1), gid(0), cfg_order(0), local cost(0),
selected
    2: Seq_num(2 dmz virtual-wan-link), alive, sla(0x1), gid(0), cfg_order(1), local cost(0),
selected
  Src6 address(1): 2000:172:16:205::/64
  Dst6 address(1): ::/0
# diagnose sys sdwan bill member 1
Member interface(agg1): Volume overage:enable, Quota_limit:2(GB), Volume is not overaged,
Reset_in_billing_day(0), Intf_set:up, Overage_cost(10), Overage_weight(1), Overage_volume(1),
Billing_start_day:1, Reset_accumulated_bytes:0, Current_bytes:234756493, Billing_start_
bytes:221780698, Billing_latest_bytes:234756049 Used_bytes since billing day:12975351
```

<!-- page 1197 -->
**3.** From the PC, initiate traffic. The traffic matches SD-WAN SLA-mode service and goes through agg1 on FGT_A for IPv4 and IPv6 traffic:

```
# diagnose sniffer packet any 'host 2.0.0.1' 4
interfaces=[any]
filters=[host 2.0.0.1]
4137.955796 port5 in 172.16.205.100 -> 2.0.0.1: icmp: echo request
4137.955895 agg1 out 172.16.205.100 -> 2.0.0.1: icmp: echo request
4137.955901 port4 out 172.16.205.100 -> 2.0.0.1: icmp: echo request
4137.956171 port4 in 2.0.0.1 -> 172.16.205.100: icmp: echo reply
4137.956176 agg1 in 2.0.0.1 -> 172.16.205.100: icmp: echo reply
4137.956203 port5 out 2.0.0.1 -> 172.16.205.100: icmp: echo reply
# diagnose sniffer packet any 'host 2000::2:0:0:1' 4
interfaces=[any]
filters=[host 2000::2:0:0:1]
4126.153276 port5 in 2000:172:16:205::100 -> 2000::2:0:0:1: icmp6: echo request seq 1
[flowlabel 0xb1863]
4126.153392 agg1 out 2000:172:16:205::100 -> 2000::2:0:0:1: icmp6: echo request seq 1
[flowlabel 0xb1863]
4126.153399 port4 out 2000:172:16:205::100 -> 2000::2:0:0:1: icmp6: echo request seq 1
[flowlabel 0xb1863]
4126.153577 port4 in 2000::2:0:0:1 -> 2000:172:16:205::100: icmp6: echo reply seq 1
4126.153585 agg1 in 2000::2:0:0:1 -> 2000:172:16:205::100: icmp6: echo reply seq 1
4126.153629 port5 out 2000::2:0:0:1 -> 2000:172:16:205::100: icmp6: echo reply seq 1
```

**4.** When accumulated traffic volume on agg1 exceeds 2 GB, traffic switches to dmz because the cost is increased to 10 in memory.

```
# diagnose sys sdwan bill
                           member 1
Member interface(agg1): Volume overage:enable, Quota_limit:2(GB), Volume is overaged, Reset_
in_billing_day(0) Intf_set:up, Overage_cost(10), Overage_weight(1), Overage_volume(1),
Billing_start_day:1,Reset_accumulated_bytes:0, Current_bytess:2231650140, Billing_start_
bytes:221780698, Billing_latest_bytes:2231647804 Used_bytes since billing day:2009867106
# diagnose sys sdwan
                      service4
Service(1): Address Mode(IPV4) flags=0x4200 use-shortcut-sla use-shortcut
 Tie break: cfg
 Shortcut priority: 2
  Gen(2), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(sla), sla-compare-order
  Members(2):
    1: Seq_num(2 dmz virtual-wan-link), alive, sla(0x1), gid(0), cfg_order(1), local cost(0),
selected
    2: Seq_num(1 agg1 virtual-wan-link), alive, sla(0x1), gid(0), cfg_order(0), local cost(0),
selected
  Src address(1):
        172.16.205.0-172.16.205.255
  Dst address(1):
        0.0.0.0-255.255.255.255
# diagnose sys sdwan
                      service6
Service(2): Address Mode(IPV6) flags=0x4200 use-shortcut-sla use-shortcut
 Tie break: cfg
 Shortcut priority: 2
  Gen(2), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(sla), sla-compare-order
  Members(2):
    1: Seq_num(2 dmz virtual-wan-link), alive, sla(0x1), gid(0), cfg_order(1), local cost(0),
selected
    2: Seq_num(1 agg1 virtual-wan-link), alive, sla(0x1), gid(0), cfg_order(0), local cost(0),
selected
  Src6 address(1): 2000:172:16:205::/64
  Dst6 address(1): ::/0
# diagnose sniffer packet any 'host 2.0.0.1' 4
interfaces=[any]
filters=[host 2.0.0.1]
....
6012.130521 port5 in 172.16.205.100 -> 2.0.0.1: icmp: echo request
6012.130612 dmz out 172.16.205.100 -> 2.0.0.1: icmp: echo request
6012.130784 dmz in 2.0.0.1 -> 172.16.205.100: icmp: echo reply
6012.130860 port5 out 2.0.0.1 -> 172.16.205.100: icmp: echo reply
6013.154504 port5 in 172.16.205.100 -> 2.0.0.1: icmp: echo request
6013.154557 dmz out 172.16.205.100 -> 2.0.0.1: icmp: echo request
# diagnose sniffer packet any 'host 2000::2:0:0:1' 4
interfaces=[any]
filters=[host 2000::2:0:0:1]
......
6002.927740 port5 in 2000:172:16:205::100 -> 2000::2:0:0:1: icmp6: echo request seq 1835
[flowlabel 0xb1863]
6002.927818 dmz out 2000:172:16:205::100 -> 2000::2:0:0:1: icmp6: echo request seq 1835
[flowlabel 0xb1863]
6002.927962 dmz in 2000::2:0:0:1 -> 2000:172:16:205::100: icmp6: echo reply seq 1835
6002.928009 port5 out 2000::2:0:0:1 -> 2000:172:16:205::100: icmp6: echo reply seq 1835
6003.947726 port5 in 2000:172:16:205::100 -> 2000::2:0:0:1: icmp6: echo request seq 1836
[flowlabel 0xb1863]
6003.947779 dmz out 2000:172:16:205::100 -> 2000::2:0:0:1: icmp6: echo request seq 1836
[flowlabel 0xb1863]
```

<!-- page 1199 -->
**5.** On the next billing day, 2 GB quota and cost are reset, and traffic switches back to agg1.

```
# diagnose sys sdwan bill
                           member 1
Member interface(agg1): Volume overage:enable, Quota_limit:2(GB), Volume is not overaged,
Reset_in_billing_day(1) Intf_set:up, Overage_cost(10), Overage_weight(1), Overage_volume(1),
Billing_start_day:1,Reset_accumulated_bytes:0, Current_bytess:2243437973, Billing_start_
bytes:2233333177, Billing_latest_bytes:2237462051 Used_bytes since billing day:4128874
# diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x4200 use-shortcut-sla use-shortcut
 Tie break: cfg
 Shortcut priority: 2
  Gen(3), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(sla), sla-compare-order
  Members(2):
    1: Seq_num(1 agg1 virtual-wan-link), alive, sla(0x1), gid(0), cfg_order(0), local cost(0),
selected
    2: Seq_num(2 dmz virtual-wan-link), alive, sla(0x1), gid(0), cfg_order(1), local cost(0),
selected
  Src address(1):
        172.16.205.0-172.16.205.255
  Dst address(1):
        0.0.0.0-255.255.255.255
# diagnose sys sdwan service6
Service(2): Address Mode(IPV6) flags=0x4200 use-shortcut-sla use-shortcut
 Tie break: cfg
 Shortcut priority: 2
  Gen(3), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(sla), sla-compare-order
  Members(2):
    1: Seq_num(1 agg1 virtual-wan-link), alive, sla(0x1), gid(0), cfg_order(0), local cost(0),
selected
    2: Seq_num(2 dmz virtual-wan-link), alive, sla(0x1), gid(0), cfg_order(1), local cost(0),
selected
  Src6 address(1): 2000:172:16:205::/64
  Dst6 address(1): ::/0
# diagnose sniffer packet any 'host 2.0.0.1' 4
interfaces=[any]
filters=[host 2.0.0.1]
......
352023.096120 port5 in 172.16.205.100 -> 2.0.0.1: icmp: echo request
352023.096170 agg1 out 172.16.205.100 -> 2.0.0.1: icmp: echo request
352023.096175 port4 out 172.16.205.100 -> 2.0.0.1: icmp: echo request
352023.096325 port4 in 2.0.0.1 -> 172.16.205.100: icmp: echo reply
352023.096331 agg1 in 2.0.0.1 -> 172.16.205.100: icmp: echo reply
352023.096373 port5 out 2.0.0.1 -> 172.16.205.100: icmp: echo reply
352024.120110 port5 in 172.16.205.100 -> 2.0.0.1: icmp: echo request
352024.120149 agg1 out 172.16.205.100 -> 2.0.0.1: icmp: echo request
352024.120153 port4 out 172.16.205.100 -> 2.0.0.1: icmp: echo request
# diagnose sniffer packet any 'host 2000::2:0:0:1' 4
interfaces=[any]
filters=[host 2000::2:0:0:1]
.......
352013.825337 port5 in 2000:172:16:205::100 -> 2000::2:0:0:1: icmp6: echo request seq 2237
[flowlabel 0xb1863]
352013.825413 agg1 out 2000:172:16:205::100 -> 2000::2:0:0:1: icmp6: echo request seq 2237
[flowlabel 0xb1863]
352013.825418 port4 out 2000:172:16:205::100 -> 2000::2:0:0:1: icmp6: echo request seq 2237
[flowlabel 0xb1863]
352013.825594 port4 in 2000::2:0:0:1 -> 2000:172:16:205::100: icmp6: echo reply seq 2237
352013.825601 agg1 in 2000::2:0:0:1 -> 2000:172:16:205::100: icmp6: echo reply seq 2237
352013.825643 port5 out 2000::2:0:0:1 -> 2000:172:16:205::100: icmp6: echo reply seq 2237
352014.849326 port5 in 2000:172:16:205::100 -> 2000::2:0:0:1: icmp6: echo request seq 2238
[flowlabel 0xb1863]
352014.849377 agg1 out 2000:172:16:205::100 -> 2000::2:0:0:1: icmp6: echo request seq 2238
[flowlabel 0xb1863]
352014.849382 port4 out 2000:172:16:205::100 -> 2000::2:0:0:1: icmp6: echo request seq 2238
[flowlabel 0xb1863]
```

<!-- page 1200 -->
