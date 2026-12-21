---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "SD-WAN"
title: "SD-WAN rules"
pages: [1262, 1400]
---

# SD-WAN rules

<!-- page 1262 -->

SD-WAN rules, which are sometimes called *service rules*, identify traffic of interest, and then route the traffic based on a strategy and the condition of the route or *link* between two devices. You can use many strategies to select the outgoing interface and many performance service level agreements (SLAs) to evaluate the link conditions.

Use the following topics to learn about and create SD-WAN rules for your needs:

- SD-WAN rules overview on page 1263

- Implicit rule on page 1277

- Strategy on page 1281

- SDN dynamic connector addresses in SD-WAN rules on page 1318

- Application steering using SD-WAN rules on page 1320

- DSCP tag-based traffic steering in SD-WAN on page 1333

- ECMP support for the longest match in SD-WAN rule matching on page 1340

- Override quality comparisons in SD-WAN longest match rule matching on page 1343

- Internet service and application control steering on page 1346

- Use maximize bandwidth to load balance traffic between ADVPN shortcuts on page 1356

- Use SD-WAN rules to steer multicast traffic on page 1364

- Use SD-WAN rules for WAN link selection with load balancing on page 1384

- Ensuring SD-WAN prioritizes healthy SD-WAN members on page 1392

<!-- page 1263 -->

## SD-WAN rules overview

SD-WAN rules control how sessions are distributed to SD-WAN members. You can configure SD-WAN rules from the GUI and CLI.

From the GUI, go to *Network > SD-WAN > SD-WAN Rules*. When creating a new SD-WAN rule, or editing an existing SD-WAN rule, use the *Source* and *Destination* sections to identify traffic, and use the *Outgoing* *interfaces* section to configure WAN intelligence for routing traffic.

From the CLI, use the following command to configure SD-WAN rules:

```
config system sdwan
    config service
        edit <ID>
        set comment <string>
    next
end
```

The following topics describe the fields used to configure SD-WAN rules:

- Fields for identifying traffic on page 1264

- Fields for configuring WAN intelligence on page 1267

- Additional fields for configuring WAN intelligence on page 1269

<!-- page 1264 -->

### Fields for identifying traffic

This topic describes the fields in an SD-WAN rule used for defining the traffic to which the rule applies. Some fields are available only in the CLI.

SD-WAN rules can identify traffic by a variety of means:

| **Address type** | **Source** | **Destination** |
|---|---|---|
| IPv4/6 | ✓ | ✓ |
| MAC | ✓ | ✓ |
| Group | ✓ | ✓ |
| FABRIC_DEVICE dynamic address | ✓ | ✓ |
| Users | ✓ | ✓ |
| User groups | ✓ | ✓ |
| Application control (application aware routing) |  | ✓ |
| Internet service database (ISDB) |  | ✓ |
| BGP route tags |  | ✓ |
| Differentiated Services Code Point (DSCP) tags |  | ✓ |

In the GUI, go to *Network > SD-WAN > SD-WAN Rules*. Click *Create New*, or double-click an existing rule to open it for editing. The *Source* and *Destination* sections are used to identify traffic for the rule:

In the CLI, edit the service definition ID number to identify traffic for the rule:

<!-- page 1265 -->

```
config system sdwan
    config service
        edit <ID>
        set comment <string>
        <CLI commands from the following tables>
        ...
    next
end
```

The following table describes the fields used for the name, ID, and IP version of the SD-WAN rule:

> **ID, Name, and IP version**

| **Field** | **CLI** | **Description** |
|---|---|---|
| ID | `config system sdwan` `config service` `edit <ID>` `set comment <string>` `next` `end` | ID is generated when the rule is created. You can only specify the ID from the CLI. |
| Name | `set name <string>` | The name does not need to relate to the traffic being matched, but it is good practice to have intuitive rule names. |
| IP version | `set addr-mode <ipv4 \| ipv6>` | The addressing mode can be IPv4 or IPv6. To configure in the GUI, IPv6 must be enabled from *System > Feature* *Visibility* page. |

The following table describes the fields used for source section of the SD-WAN rule:

> **Source**

| **Field** | **CLI** | **Description** |
|---|---|---|
| Source address | `set src <object>` `set start-src-port <integer>` `set end-src-port <integer>` Use `set src-negate enable` to negate the address object. | One or more address objects. Start source port number. CLI only. End source port number. CLI only. |
| User group | `set users <user object>` `set groups <group object>` | Individual users or user groups |
| Source interface | `set input-device <interface name>` Can be negated with `set input-` `device-negate enable`. | Select one or more source interfaces. CLI only. |

The following table describes the fields used for the destination section of the SD-WAN rule:

<!-- page 1266 -->

> **Destination**

| **Field** | **CLI** | **Description** |
|---|---|---|
| Address | `set dst <object>` `set protocol <integer>` `set start-port <integer>` `set end-port <integer>` Use `set dst-negate enable` to negate the address object. | One or more address objects. One protocol and one port range can be combined with the address object. If it is necessary for an SD-WAN rule to match multiple protocols or multiple port ranges, you can create a custom Internet Service. |
| Internet Service | `set internet-service enable` `set internet-service-custom` `<name_1> <name_2> ...` `<name_n>` `set internet-service-custom-group` `<name_1> <name_2> ...` `<name_n>` `set internet-service-name <name_` `1> <name_2> ... <name_n>` `set internet-service-group <name_` `1> <name_2> ... <name_n>` | One or more internet services or service groups. |
| Application | `set internet-service-app-ctrl` `<id_1> <id_2> ... <id_n>` `set internet-service-app-ctrl-` `group <name_1> <name_2> ...` `<name_n>` `set internet-service-app-ctrl-` `category <id_1> <id_2> ...` `<id_n>` | One or more applications or application groups. Can be used with internet services or service group. |
| Route tag (`route-tag`) | `set route-tag <integer>` | CLI only. This replaces the `dst` field (if previously configured) and matches a BGP route tag configured in a route map. See Using BGP tags with SD- WAN rules on page 1657. |
| TOS mask (`tos-mask`) | `set tos-mask <8-bit hex value>` | CLI only. In order to leverage type of service (TOS) matching or DSCP matching on the IP header, the SD-WAN rule must specify the bit mask of the byte holding the TOS value. For example, a TOS mask of 0xe0 (11100000) matches the upper 3 bits. |
| TOS (`tos`) | `set tos <8 bit hex value>` | CLI only. The value specified here is matched after the `tos-mask` is applied. |

<!-- page 1267 -->

> **Destination**

| **Field** | **CLI** | **Description** |
|---|---|---|
|  |  | For example, the FortiGate receives DSCP values 110000 and 111011. (DSCP is the upper 6 bits of the TOS field – 11000000 and 11101100 respectively). Using the TOS value 0xe0 (11100000), only the second DSCP value is matched. |

By default, individual applications and application groups cannot be selected in SD-WAN rules. To enable this functionality in the GUI, go to *System > Feature Visibility* and enable *Application Detection Based SD-WAN*. In the CLI, enter:

```
config system global
    set gui-app-detection-sdwan enable
end
```

### Fields for configuring WAN intelligence

This topic describes the fields in an SD-WAN rule used for configuring WAN intelligence, which processes and routes traffic that matches the SD-WAN rule.

In the GUI, go to *Network > SD-WAN > SD-WAN Rules*. Click *Create New*, or double-click an existing rule to open it for editing. The *Outgoing Interfaces* section is used to configure WAN intelligence for the rule:

WAN intelligence is comprised of the following parts:

- Interface or zone preference on page 1268

- Strategy on page 1268

<!-- page 1268 -->

- Performance SLA on page 1269

### Interface or zone preference

By default, the configured order of interfaces and/or zones in a rule are used. Interfaces and zones that are selected first have precedence over interfaces selected second and so on.

You can specify both interfaces and zones. When a zone is specified in the *Zone preference* field, it is equivalent to selecting each of the contained interface members in the *Interface preference* section. Interface members in a zone have lower priority than interfaces configured in the *Interface preference* section.

For example:

- There are 3 interfaces: port1, port2 and port3.

- Port2 is in Zone1

- Port1 and port3 belong to the default *virtual-wan-link* zone.

- An SD-WAN rule is created with *Interface preference* set to *port3* and *port1*, and *Zone preference* set to *Zone1*.

The SD-WAN rule prefers the interfaces in the following order:

**1.** port3 **2.** port1 **3.** port2

You can configure the interface and zone preference in the CLI:

```
config system sdwan
    config service
        edit <ID>
            set priority-members <integer>
            set priority-zone <interface>
        next
    end
end
```

### Strategy

Strategy dictates how the interface and/or zone order changes as link conditions change. You can use the following strategies:

- Automatic (`auto`): interfaces are assigned a priority based on quality. See Automatic strategy on page 1281.

- Manual (`manual`): interfaces are manually assigned a priority. See Manual strategy on page 1282.

- Best Quality (`priority`): interfaces are assigned a priority based on the `link-cost-factor` of the interface. See Best quality strategy on page 1285.

- Lowest cost (SLA) (`sla`): interfaces are assigned a priority based on selected SLA settings. See Lowest cost (SLA) strategy on page 1289.

<!-- page 1269 -->

### Performance SLA

The best quality, lowest cost, and maximize bandwidth strategies are the most intelligent modes, and they leverage SLA health checks to provide meaningful metrics for a given link. FortiGate uses the metrics to make intelligent decisions to route traffic.

Automatic and manual strategies have pre-configured logic that do not leverage SLA health checks.

The goal of the performance SLA is to measure the quality of each SD-WAN member link. The following methods can be used to measure the quality of a link:

- Active measurement

- Health-check traffic is sent to a server with a variety of protocols options.

- The following SLA metrics are measured on this probe traffic:

- Latency

- Jitter

- Packet loss

- Passive measurement

- SLA metrics are measured on real or live traffic, reducing the amount of probe traffic that is sent and received.

- There is the option (prefer passive) to initiate probe traffic when no live traffic is present.

Performance SLA is utilized by `auto`, *Lowest Cost (SLA)*, *Maximize Bandwidth (SLA)*, and *Best Quality* strategies. *Lowest Cost (SLA)* and *Maximize Bandwidth SLA* use SLA targets in a pass or fail style to evaluate whether a link is considered for traffic. *Best Quality* compares a specific metric of the SLA to pick the best result.

Therefore it is integral to select or create an SLA target(s) that relates to the traffic targeted by the rule. It does not make sense to evaluate a public resource, such as YouTube, when the rule matches Azure traffic.

See SD-WAN performance SLA on page 1200 for more details.

### Additional fields for configuring WAN intelligence

This topic describes the fields in an SD-WAN rule used for configuring WAN intelligence for egress traffic:

- SD-WAN default and gateway service-rule options on page 1269

- Forward and/or reverse differentiated services code point (DSCP) on page 1276

For information about accessing fields for configuring WAN intelligence, see Fields for configuring WAN intelligence on page 1267.

### SD-WAN default and gateway service-rule options

The SD-WAN service-rule `default` and `gateway` options are CLI-only settings that control how FortiGate decides whether a session is eligible for SD-WAN steering and, once eligible, which SD-WAN member is used to forward the traffic. By default both options are disabled, which means an SD-WAN rule is only consulted when the Forward Information Base (FIB) best match for the destination returns an SD-WAN member, and a selected member is only used when it holds a valid route to the destination. This default behavior keeps SD-WAN tightly coupled to the routing table, which is the safest posture but can prevent traffic from reaching an SD-WAN member when a more specific (or lower-cost) non-SD-WAN route exists.

<!-- page 1270 -->

The `default` and `gateway` commands let administrators relax those two FIB checks independently. Enabling `default` tells FortiGate to skip the first check — the FIB best match no longer has to return an SD-WAN member for an SD-WAN rule to be evaluated. Enabling `gateway` tells FortiGate to skip the second check — a selected member no longer needs a valid route to the destination; instead the member’s configured SD-WAN gateway is used as the next hop. Used together they allow an SD-WAN rule to capture traffic for a destination that is reachable only over a non-SD-WAN interface in the routing table, and to force it out of a chosen SD-WAN member using that member’s gateway as the next hop.

These two commands adjust FortiGate route selection by affecting how the FortiGate consults the FIB. In order to decide whether an SD-WAN policy-route can be matched, FortiGate performs the following FIB lookups:

- FIB best match for the destination must return an SD-WAN member.

- FIB route to the destination must exist over the desired SD-WAN member.

When `set default enable` is used with `set gateway enable`, FortiGate bypasses the FIB checks, and instead routes any matching traffic of the SD-WAN rule to the chosen SD-WAN member using the member’s configured gateway. SD-WAN members must have a gateway configured. When `set default disable` is used with `set` `gateway enable`, FortiGate keeps the first rule in effect but causes the second rule to change to: FIB route to the gateway IP address must exist over any interface.

**CLI syntax**

```
config system sdwan
    config service
        edit <ID>
            set default {enable | disable}
            set gateway {enable | disable}
        next
    end
end
```

| **Parameter** | **Description** | **Values / Default** |
|---|---|---|
| `default` | Enable or disable use of SD-WAN as default service. When enabled, FortiGate no longer requires the FIB best match for the destination to return an SD-WAN member before an SD-WAN rule is evaluated. | `enable` \| `disable`; default `disable` |
| `gateway` | Enable or disable the SD-WAN service gateway. When enabled, a selected member does not need a valid route to the destination; the member’s configured SD-WAN gateway is used as the next hop instead of the next hop from the routing table. | `enable` \| `disable`; default `disable` |

**Default behavior**

By default, an SD-WAN rule has the following settings.

```
config system sdwan
    config service
        edit 1
            set gateway disable
            set default disable
        next
    end
end
```

<!-- page 1271 -->
With this configuration, SD-WAN steers traffic by applying the following criteria:

**SD-WAN rules match only when some SD-WAN member is the best route (**`set default disable`**):**

**1.** FortiGate checks if the session is eligible for SD-WAN by performing a standard routing table (FIB) lookup to find the best-match interface. If multiple best routes exist, FortiOS selects a random interface having the best route as the best match. **2.** The traffic is eligible for SD-WAN rule lookup if and only if the best-match interface is an SD-WAN member. If it is an SD-WAN member, FortiGate checks the configured SD-WAN rules. **3.** Once an SD-WAN rule is matched and evaluated, the system selects an SD-WAN member to forward the traffic based on the interface selection strategy configured in the rule. This may or may not be the same as the best-match interface.

**An SD-WAN member is selected only if it has a valid route to the destination (**`set gateway disable`**):**

**1.** Once an SD-WAN member is selected to forward the traffic, FortiGate sends the traffic if the member has a feasible (valid) route to the destination. The route need not be the longest match. **2.** If no valid route exists for the member, the system skips to the next available SD-WAN member/rule. **3.** If no matching member exists on any matching SD-WAN rule, FortiGate routes the traffic according to the FIB lookup.

**Behavior matrix**

The table below summarizes the four combinations of the `default` and `gateway` options.

| `default` | `gateway` | **First FIB check: best route must** **be an SD-WAN member** | **Second check on selected** **member** |
|---|---|---|---|
| `disable` | `disable` | Performed. If the best route is not via an SD-WAN member, the SD- WAN rule is not matched. | The selected member must have a valid route to the destination; otherwise the member/rule is skipped. |
| `enable` | `disable` | Skipped. The SD-WAN rule is evaluated regardless of whether the FIB best match is an SD-WAN member. | The selected member must have a valid route to the destination; otherwise the member/rule is skipped. |
| `disable` | `enable` | Performed. If the best route is not via an SD-WAN member, the SD- WAN rule is not matched. | Skipped. The member does not need a valid route to the destination; the member’s configured SD-WAN gateway is used as the next hop. |
| `enable` | `enable` | Skipped. The SD-WAN rule is evaluated regardless of whether the FIB best match is an SD-WAN member. | Skipped. The member does not need a valid route to the destination; the member’s configured SD-WAN gateway is used as the next hop. |

<!-- page 1272 -->

**Example 1: Single SD-WAN member, destination reachable only via a non-SD-WAN route**

This example demonstrates how the `default` and `gateway` settings change traffic steering when the best route to a destination is through a non-SD-WAN interface, while an SD-WAN member also holds a route (a default route) to the same destination. A client pings 8.8.8.8 and the four combinations of the two options are evaluated against the same topology and routing table.

### Topology

- Client pings 8.8.8.8.

- SD-WAN member: port4.

- Non-SD-WAN interfaces: port1 and port3.

### Pre-requisites

- FortiGate configured for SD-WAN with port4 as the only SD-WAN member.

- A static host route for 8.8.8.8/32 pointing to port1 (non-SD-WAN), and a default route 0.0.0.0/0 pointing to port4 (SD-WAN member).

- Firewall policies permitting the test traffic on the relevant interfaces.

### Configuration

```
config system sdwan
    config members
        edit 1
            set interface "port4"
            set gateway 192.168.1.3
        next
    end
end
config router static
    edit <index>
        set gateway 192.168.1.2
        set device "port4"
    next
end
```

<!-- page 1273 -->
### Results / Output

SD-WAN member state and service-rule view:

```
FGT-1 # diagnose sys sdwan member
Member(1): transport-group: 0, interface: port4, flags=0x0 , gateway: 192.168.1.3, source
192.168.1.1, priority: 1 1024, weight: 0
FGT-1 # diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x200 use-shortcut-sla
Tie break: cfg
Gen(1), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(sla), sla-compare-order
Members(1):
1: Seq_num(3 port1), alive, sla(0x1), gid(0), cfg_order(0), local cost(0), selected
Dst address(1):
0.0.0.0-255.255.255.255
```

Routing table:

```
FGT-1 # get router info routing-table all
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP
O - OSPF, IA - OSPF inter area
N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
E1 - OSPF external type 1, E2 - OSPF external type 2
i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area
V - BGP VPNv4
* - candidate default
Routing table for VRF=0
S*
         0.0.0.0/0 [1/0] via 192.168.1.2, port4, [1/0]
S
         8.8.8.8/32 [10/0] via 10.191.31.254, port1, [1/0]
C
         10.10.10.0/24 is directly connected, port3
C
         10.191.16.0/20 is directly connected, port1
S
         100.100.1.0/24 [1/0] via 192.168.1.2, port4, [1/0]
C
         192.168.1.0/24 is directly connected, port4
```

The best route to 8.8.8.8 is the host route `8.8.8.8/32 [10/0] via 10.191.31.254, port1`, which points out of port1 — a non-SD-WAN interface. The default route `0.0.0.0/0 [1/0] via 192.168.1.2, port4` points out of port4, the only SD-WAN member. With the four combinations of `default` and `gateway`, FortiGate behaves as follows:

- **Both** `default` **and** `gateway` **disabled** — FortiGate first performs a route lookup to verify the best route to the destination is through an SD-WAN member. The static route `8.8.8.8/32 [10/0] via 10.191.31.254,` `port1` is the best. Since port1 is not an SD-WAN member, this traffic is not eligible for SD-WAN. As a result, FortiGate does not match any SD-WAN rules and instead routes the traffic over port1. The traffic is forwarded through port1 if allowed by firewall policy, or dropped if not allowed.

- `default` **enabled,** `gateway` **disabled** — FortiGate no longer evaluates whether the best route to the destination is via an SD-WAN member. Instead, FortiGate checks the session information against SD-WAN rules that have `set default enable`. If a match is found, FortiGate checks if any SD-WAN member on the rule can route the traffic. Since port4 is an SD-WAN member and has the valid static route `0.0.0.0/0 [1/0]` `via 192.168.1.2, port4`, it can forward traffic to 8.8.8.8. Since both SD-WAN criteria are fulfilled, FortiGate forwards the traffic through port4 towards ISP2, subject to the firewall policy.

<!-- page 1274 -->

- **Both** `default` **and** `gateway` **enabled** — The behavior mirrors the scenario where only `default` is enabled, but the next hop from the routing table is overridden by the SD-WAN gateway if one exists. As a result, in most deployments a valid route using the SD-WAN member is not required. In this example, since port4 is an SD-WAN member, FortiGate matches the SD-WAN rule. Since `gateway enable` is active, FortiGate skips the check for a valid route, focusing only on whether the member has a gateway to send traffic to. In this case, port4 forwards the traffic to ISP2 using 192.168.1.3 as the gateway rather than 192.168.1.2.

- `default` **disabled,** `gateway` **enabled** — FortiGate applies its primary rule: checking if the best route to the destination is through an SD-WAN member. Since the best route to the destination is through port1 (which is not part of the SD-WAN), FortiGate does not match the SD-WAN rule and directs the traffic through port1 based on the FIB.

**Example 2: Multiple SD-WAN members, rule member has no route to the destination**

This example demonstrates the impact of the `default` and `gateway` options when two interfaces are SD-WAN members but the member configured in the SD-WAN rule does not hold a valid route to the destination. It shows how the implicit SD-WAN rule and member load-balancing take over when an explicit rule cannot forward traffic.

### Topology

- Client pings 8.8.8.8.

- SD-WAN members: port2 and port4.

- Non-SD-WAN interfaces: port1 and port3.

### Pre-requisites

- FortiGate configured for SD-WAN with port2 and port4 as SD-WAN members.

- A static host route for 8.8.8.8/32 pointing to port1 (non-SD-WAN) and a default route 0.0.0.0/0 pointing to port2 (SD-WAN member).

- Firewall policies permitting the test traffic on the relevant interfaces.

### Results / Output

SD-WAN service-rule view and routing table for this scenario:

```
FGT-1 # diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x200 use-shortcut-sla
Tie break: cfg
Gen(1), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(sla), sla-compare-order
Members(1):
1: Seq_num(3 port1), alive, sla(0x1), gid(0), cfg_order(0), local cost(0), selected
Dst address(1):
0.0.0.0-255.255.255.255
FGT-1 # get router info routing-table all
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP
O - OSPF, IA - OSPF inter area
N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
E1 - OSPF external type 1, E2 - OSPF external type 2
i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area
V - BGP VPNv4
* - candidate default
Routing table for VRF=0
S*
         0.0.0.0/0 [1/0] via 10.191.47.254, port2, [1/0]
S
         8.8.8.8/32 [10/0] via 10.191.31.254, port1, [1/0]
C
         10.10.10.0/24 is directly connected, port3
C
         10.191.16.0/20 is directly connected, port1
C
         10.191.32.0/20 is directly connected, port2
S
         100.100.1.0/24 [1/0] via 192.168.1.2, port4, [1/0]
C
         192.168.1.0/24 is directly connected, port4
```

<!-- page 1275 -->
The best route to 8.8.8.8 is the host route `8.8.8.8/32 [10/0] via 10.191.31.254, port1`, a non-SD-WAN interface. The default route points to port2 (an SD-WAN member), while port4 — also an SD-WAN member — only has a route to 100.100.1.0/24 and no route to 8.8.8.8. With the four combinations of `default` and `gateway`, FortiGate behaves as follows:

- **Both** `default` **and** `gateway` **disabled** — As with the default behavior, FortiGate first checks if the best route to the destination is through an SD-WAN member. Since port1 is not part of the SD-WAN, the same logic applies: the SD-WAN rule is not matched, and the traffic is routed via port1 based on the FIB, ultimately exiting through ISP1.

- `default` **enabled,** `gateway` **disabled** — FortiGate checks if any SD-WAN member has a route to the destination, even if it is not the best route. If this condition is met, FortiGate matches the created SD-WAN rule and then analyzes whether the members of that rule have a valid route to the destination. In this instance, FortiGate finds a possible route to the destination through the SD-WAN member port2, matching the rule in place. However, since the only member in that rule is port4, and it does not have a valid route to the destination, the traffic is handled according to the implicit SD-WAN rule. This means FortiGate applies the load-balancing method between the members.

- **Both** `default` **and** `gateway` **enabled** — FortiGate sends the traffic without evaluating whether the best route to the destination is SD-WAN, as long as an SD-WAN member has a route to the destination to match the rule. Once this happens, the traffic is directed to the member with the highest priority or best SLA. In this case, since port2 is an SD-WAN member, the traffic matches the rule, and because the only member in the rule is port4, the traffic is directed to it regardless of whether it has a valid route to the destination. The traffic is then routed to port4 towards FGT-2, relying on it to forward the traffic appropriately.

- `default` **disabled,** `gateway` **enabled** — FortiGate checks the best route to the destination and finds that this route belongs to port1, which is not an SD-WAN member. As a result, FortiGate does not evaluate the SD-WAN rule, and the traffic is handled by the FIB. Consequently, the traffic is directed to ISP1 through port1.

<!-- page 1276 -->

**Troubleshooting and debugging**

Use the following commands to verify SD-WAN eligibility and member selection when investigating `default` and `gateway` behavior:

```
diagnose sys sdwan member
diagnose sys sdwan service4
get router info routing-table all
```

- `diagnose sys sdwan member` shows each SD-WAN member, its interface, configured gateway, source IP, priority, weight, and flags.

- `diagnose sys sdwan service4` shows each SD-WAN rule, its member list, SLA state, and selected member, and is useful to confirm which rule a session matches and which member is selected.

- `get router info routing-table all` shows the full routing table used for the FIB lookup that determines whether the best route to a destination is through an SD-WAN member.

Understanding the behavior of the `default` and `gateway` settings in SD-WAN is essential for optimizing traffic flow and maintaining smooth network performance. With the correct configuration, SD-WAN’s features can be fully leveraged, adding both flexibility and reliability to the network. It is crucial to test and verify the setup to ensure everything functions as expected.

### Forward and/or reverse differentiated services code point (DSCP)

The FortiGate differentiated services feature can be used to change the DSCP value for all packets accepted by a policy.

The packet's `DSCP` field for traffic initiating a session (forward) or for reply traffic (reverse) can be changed and enabled in each direction separately by configuring it in the firewall policy using the *Forward DSCP* and *Reverse* *DSCP* fields.

From the CLI:

```
config system sdwan
    config service
        edit <ID>
            ...
            set dscp-forward enable
            ...
        next
    end
end
```

| **Command** | **Description** |
|---|---|
| `dscp-forward enable` | Enable use of forward DSCP tag. |
| `dscp-forward-tag 000000` | Forward traffic DSCP tag. |
| `dscp-reverse enable` | Enable use of reverse DSCP tag. |
| `dscp-reverse-tag 000000` | Reverse traffic DSCP tag. |

<!-- page 1277 -->

## Implicit rule

SD-WAN rules define specific policy routing options to route traffic to an SD-WAN member. When no explicit SD-WAN rules are defined, or if none of the rules are matched, then the default implicit rule is used.

In an SD-WAN configuration, the default route usually points to the SD-WAN interface, so each active member's gateway is added to the routing table's default route. FortiOS uses equal-cost multipath (ECMP) to balance traffic between the interfaces. One of five load balancing algorithms can be selected:

| Source IP (`source-ip-based`) | Traffic is divided equally between the interfaces, including the SD-WAN interface. Sessions that start at the same source IP address use the same path. This is the default selection. |
|---|---|
| Sessions (`weight-based`) | The workload is distributing based on the number of sessions that are connected through the interface. The weight that you assign to each interface is used to calculate the percentage of the total sessions that are allowed to connect through an interface, and the sessions are distributed to the interfaces accordingly. The sessions with the same source and destination IP are forwarded to the same path if the device model and kernel version supports route cache. However, it is not guaranteed and the route cache could be refreshed in case network events take place. In most cases where route cache is not supported, the sessions with the same source and destination IP will be load balanced between SD-WAN member interfaces. An interface's weight value cannot be zero. |
| Spillover (`usage-based`) | The interface is used until the traffic bandwidth exceeds the ingress and egress thresholds that you set for that interface. Additional traffic is then sent through the next SD-WAN interface member. |
| Source-Destination IP (`source-dest-ip-based`) | Traffic is divided equally between the interfaces. Sessions that start at the same source IP address and go to the same destination IP address use the same path. |
| Volume (`measured-volume-` `based`) | The workload is distributing based on the number of packets that are going through the interface. The volume weight that you assign to each interface is used to calculate the percentage of the total bandwidth that is allowed to go through an interface, and the bandwidth is distributed to the interfaces accordingly. An interface's volume value cannot be zero. |

You cannot exclude an interface from participating in load balancing using the implicit rule. If the weight or volume were set to zero in a previous FortiOS version, the value is treated as a one. When using dynamic routes for routing, sessions are distributed equally regardless of weight. Interfaces with static routes can be excluded from ECMP if they are configured with a lower priority than other static routes.

<!-- page 1278 -->

### Examples

The following four examples demonstrate how to use the implicit rules (load-balance mode).

If no SD-WAN zone is specified, members are added to the default *virtual-wan-link* zone.

### Example 1

Outgoing traffic is equally balanced between wan1 and wan2, using *source-ip-based* or *source-dest-ip-based* mode.

**Using the GUI:**

**1.** On the FortiGate, enable SD-WAN and add wan1 and wan2 as SD-WAN members, then add a policy and static route. See SD-WAN quick start on page 1166 for details. **2.** Go to *Network > SD-WAN* and select the *SD-WAN Rules* tab. **3.** Edit the *sd-wan* rule (the last default rule). **4.** For the *Load Balancing Algorithm*, select either *Source IP* or *Source-Destination IP*. **5.** Click *OK*.

**Using the CLI:**

**1.** Enable SD-WAN and add wan1 and wan2 as SD-WAN members, then add a policy and static route. See SD-WAN quick start on page 1166 for details. **2.** Set the load balancing algorithm: Source IP based:

```
config system sdwan
    set load-balance-mode source-ip-based
end
```

Source-Destination IP based:

```
config system sdwan
    set load-balance-mode source-dest-ip-based
end
```

### Example 2

Outgoing traffic is balanced between wan1 and wan2 with a customized ratio, using *weight-based* mode: wan1 runs 80% of the sessions, and wan2 runs 20% of the sessions.

<!-- page 1279 -->

Sessions with the same source and destination IP addresses (`src-ip` and `dst-ip`) will be forwarded to the same path, but will still be considered in later session ratio calculations.

**Using the GUI:**

**1.** Go to *Network > SD-WAN* and select the *SD-WAN Rules* tab. **2.** Edit the *sd-wan* rule (the last default rule). **3.** For the *Load Balancing Algorithm*, select *Sessions*. **4.** Enter 80 in the *wan1* field, and 20 in the *wan2* field.

**5.** Click *OK*.

**Using the CLI:**

```
config system sdwan
    set load-balance-mode weight-based
    config members
        edit 1
            set interface "wan1"
            set weight 80
        next
        edit 2
            set interface "wan2"
            set weight 20
        next
    end
end
```

### Example 3

Outgoing traffic is balanced between wan1 and wan2 with a customized ratio, using *measured-volume-based* mode: wan1 runs 80% of the volume, and wan2 runs 20% of the volume.

**Using the GUI:**

**1.** Go to *Network > SD-WAN* and select the *SD-WAN Rules* tab. **2.** Edit the *sd-wan* rule (the last default rule). **3.** For the *Load Balancing Algorithm*, select *Volume*.

<!-- page 1280 -->

**4.** Enter 80 in the *wan1* field, and 20 in the *wan2* field. **5.** Click *OK*.

**Using the CLI:**

```
config system sdwan
    set load-balance-mode measured-volume-based
    config members
        edit 1
            set interface "wan1"
            set volume-ratio 80
        next
        edit 2
            set interface "wan2"
            set volume-ratio 20
        next
    end
end
```

### Example 4

Load balancing can be used to reduce costs when internet connections are charged at different rates. For example, if wan2 charges based on volume usage and wan1 charges a fixed monthly fee, we can use wan1 at its maximum bandwidth, and use wan2 for overflow.

In this example, wan1's bandwidth is 10Mbps down and 2Mbps up. Traffic will use wan1 until it reaches its spillover limit, then it will start to use wan2. Note that `auto-asic-offload` must be disabled in the firewall policy.

**Using the GUI:**

**1.** On the FortiGate, enable SD-WAN and add wan1 and wan2 as SD-WAN members, then add a policy and static route. See SD-WAN quick start on page 1166 for details. **2.** Go to *Network > SD-WAN* and select the *SD-WAN Rules* tab. **3.** Edit the *sd-wan* rule (the last default rule). **4.** For the *Load Balancing Algorithm*, select *Spillover*. **5.** Enter 10000 in the *wan1 Ingress Spillover Threshold* field, and 2000 in the *wan1 Egress Spillover Threshold* field.

**6.** Click *OK*.

<!-- page 1281 -->

**Using the CLI:**

```
config system sdwan
    set load-balance-mode usage-based
    config members
        edit 1
            set interface "wan1"
            set spillover-threshold 2000
            set ingress-spillover-threshold 10000
        next
    end
end
```

## Strategy

The following strategies can be used:

- Automatic strategy on page 1281

- Manual strategy on page 1282

- Best quality strategy on page 1285

- Lowest cost (SLA) strategy on page 1289

- Spillover load-balancing algorithm on page 1298

- Weight-based-spillover load-balancing algorithm on page 1302

- Hybrid strategy of priority and SLA modes on page 1308

### Automatic strategy

The automatic strategy is a legacy rule that lets you select an outgoing interface based on its performance ranking compared to the other SD-WAN interfaces. This is achieved by applying a performance SLA to rank the interfaces, and then selecting the desired rank.

In this example, you have three SD-WAN interfaces to three different ISPs that all go to the public internet. WAN1 is your highest quality link and should be reserved for business critical traffic. WAN2 and WAN3 are redundant backup links. You noticed one non-critical application is taking up a lot of bandwidth and want to prioritize it to the lowest quality link at any given time.

**To configure automatic SD-WAN rules from the CLI:**

```
config system sdwan
    config members
        edit 1
            set interface "wan1"
        next
        edit 2
            set interface "wan2"
        next
        edit 3
            set interface "wan3"
        next
    end
    config health-check
        edit "non-critical application"
            set server "noncritical.application.com"
            set members 1 2 3
            config sla
                edit 1
                    set latency-threshold 250
                    set jitter-threshold 50
                    set packletloss-threshold 3
                next
            end
        next
    end
    config service
        edit 1
            set name "non-critical application"
            set mode auto
            set quality-link 3
            set dst "non-critical-app-address-object"
            set health-check "non-critical application"
        next
    end
end
```

<!-- page 1282 -->
The `auto` option is only available in the CLI. If you use the GUI to edit the rule, the `auto` option will be overwritten because you cannot select *auto* in the GUI.

### Manual strategy

In manual mode, no health checks are used. As a result, the decision making closer resembles logic than intelligence. SD-WAN manual rules are similar to regular policy-based routes, but have the added features of application-aware routing and BGP-tag routing. A manual strategy rule is comprised of the following parts:

- Defining the interfaces to be used

- Ordering the interfaces based on preference, or load balancing traffic out of the specified interfaces using a load balancing algorithm

The maximize bandwidth (`load-balance`) strategy used prior to FortiOS 7.4.1 is now known as the load balancing strategy. This strategy can be configured under the manual mode and the lowest cost (SLA) strategies.

- When the load balancing strategy is configured under the manual mode strategy, SLA targets are not used.

- When the load balancing strategy is configured under the lowest cost (SLA) strategy, SLA targets are used.

<!-- page 1283 -->

**To configure manual SD-WAN rules from the GUI:**

**1.** Go to *Network > SD-WAN*. **2.** Select the *SD-WAN Rules* tab, and click *Create New*. **3.** Set the following options to create a manual rule:

| **Name** | Type a name for the rule. |
|---|---|
| **Source** | (Optional) Specify a *Source address* and/or *User group*. |
| **Destination** | Specify the destination using an *Address* object or an *Internet Service* or an *Application*. |
| **Zone preference** | Specify one or more SD-WAN interfaces or zones. The order in which the interfaces or zones are specified determines their priority when the rule is matched. |

**4.** Set the remaining options as desired, and click *OK* to create the rule.

**To configure manual SD-WAN rules from the CLI:**

```
config system sdwan
    config members
        edit 1
            set interface "wan1"
        next
        edit 2
            set interface "wan2"
        next
    end
    config service
        edit 1
            set name "manual"
            set mode manual
            set priority-members 2 1
            set dst "DC_net"
            set hold-down-time 60
        next
    end
end
```

- The command `set mode manual` will not appear in the configuration because it is the default mode.

- The command `set hold-down-time <integer>` is an optional command that controls how long to wait before switching back to the primary interface in the event of a failover.

### Load balancing strategy without SLA targets

The load balancing strategy known as maximize bandwidth (`load-balance`) prior FortiOS 7.4.1 is now configured within manual mode SD-WAN rules to achieve load balancing but without the need to configure SLA targets.

<!-- page 1284 -->

By enabling load balancing mode (`set load-balance enable`) inside the manual SD-WAN rule, SD-WAN will start to load balance traffic out of all the specified interfaces based on the configured load balancing algorithm. There is no explicit need to configure SLA targets to achieve load balancing. The load balancing algorithm, or hash method, can be one of the following:

| `round-robin` | All traffic is distributed to selected interfaces in equal portions and circular order. This is the default method, and the only option available when using the GUI. |
|---|---|
| `source-ip-based` | All traffic from a source IP is sent to the same interface. |
| `source-dest-ip-` `based` | All traffic from a source IP to a destination IP is sent to the same interface. |
| `inbandwidth` | All traffic is distributed to a selected interface with most available bandwidth for incoming traffic. |
| `outbandwidth` | All traffic is distributed to a selected interface with most available bandwidth for outgoing traffic. |
| `bibandwidth` | All traffic is distributed to a selected interface with most available bandwidth for both incoming and outgoing traffic. |

When the `inbandwidth`, `outbandwidth`, or `bibandwidth` load balancing algorithm is used, the FortiGate will compare the bandwidth based on the configured upstream and downstream bandwidth values.

The interface speedtest can be used to populate the bandwidth values based on the speedtest results. See GUI speed test on page 1421 for details.

**To manually configure the upstream and downstream bandwidth values:**

```
config system interface
    edit <interface>
        set estimated-upstream-bandwidth <speed in kbps>
        set estimated-downstream-bandwidth <speed in kbps>
    next
end
```

**To enable the load balancing strategy for manual mode in the GUI:**

**1.** Go to *Network > SD-WAN*. **2.** Select the *SD-WAN Rules* tab, and click *Create New*. **3.** Set the *Interface selection strategy* to *Manual*. **4.** Enable *Load balancing*.

<!-- page 1285 -->

**5.** Set the remaining options as desired, and click *OK* to create the rule.

**To enable the load balancing strategy for manual mode in the CLI:**

```
config system sdwan
    ...
    config service
        edit 1
            set name "manual"
            set mode manual
            set load-balance enable
            set hash-mode round-robin
            set priority-members 2 1
            set dst "DC_net"
            set hold-down-time 60
        next
    end
end
```

### Best quality strategy

When using *Best Quality* mode, SD-WAN will choose the best link to forward traffic by comparing the *link-cost-* *factor*. A link-cost factor is a specific metric of participating link(s) (such as, latency, packet loss, and so on)

<!-- page 1286 -->

evaluated against a target that you define (such as a health-check server), for example, the latency of WAN1 and WAN2 to your datacenter. Below is a list of link-cost factors available to you:

| **GUI** | **CLI** | **Description** |
|---|---|---|
| Latency | `latency` | Select a link based on latency. |
| Jitter | `jitter` | Select a link based on jitter. |
| Packet Loss | `packet-loss` | Select a link based on packet loss. |
| Downstream | `inbandwidth` | Select a link based on available bandwidth of incoming traffic. |
| Upstream | `outbandwidth` | Select a link based on available bandwidth of outgoing traffic. |
| Bandwidth | `bibandwidth` | Select a link based on available bandwidth of bidirectional traffic. |
| Customized profile | `custom-profile-1` | Select link based on customized profile. If selected, set the following weights: • packet-loss-weight: Coefficient of packet-loss. • latency-weight: Coefficient of latency. • jitter-weight: Coefficient of jitter. • bandwidth-weight: Coefficient of reciprocal of available bidirectional bandwidth. |

Although SD-WAN intelligence selects the best quality link according to the selected metric, by default a preference or advantage is given to the first configured SD-WAN member. This default is 10% and may be configured with the CLI command `set link-cost-threshold 10`.

Example of how `link-cost-threshold` works:

```
config system sdwan
    config members
        edit 1
            set interface "wan1"
        next
        edit 2
            set interface "wan2"
        next
    end
    config service
        edit 1
            set name "Best_Quality"
            set mode priority
            set priority-members 2 1
            set dst "DC_net"
            set health-check “DC_HealthCheck”
            set link-cost-factor latency
            set link-cost-threshold 10
        next
    end
end
```

<!-- page 1287 -->
In this example both WAN1 and WAN2 are assumed to have 200ms latency to the health-check server named `DC_HealthCheck`. Because WAN2 is specified before WAN1 in priority-members, SD-WAN parses the two interfaces metric as follows:

- WAN1: 200ms

- WAN2: 200ms / (1+10%) = ~182ms

As a result, WAN2 is selected because the latency is lower.

If the *Downstream* (`inbandwidth`), *Upstream* (`outbandwidth`), or *Bandwidth* (`bibandwidth`) quality criteria is used, the FortiGate uses the upstream and downstream bandwidth values configured on the member interfaces to calculate bandwidth.

The interface bandwidth configuration can be done manually, or the interface speedtest can be used to populate the bandwidth values based on the speedtest results. See GUI speed test on page 1421 for details.

**To manually configure the upstream and downstream interface bandwidth values:**

```
config system interface
    edit <interface>
        set estimated-upstream-bandwidth <speed in kbps>
        set estimated-downstream-bandwidth <speed in kbps>
    next
end
```

### Example

In this example, your wan1 and wan2 SD-WAN interfaces connect to two ISPs that both go to the public internet, and you want Gmail services to use the link with the least latency.

**To configure an SD-WAN rule to use Best Quality:**

**1.** On the FortiGate, add wan1 and wan2 as SD-WAN members, then add a policy and static route. See SD-WAN quick start on page 1166 for more details. **2.** Go to *Network > SD-WAN*, select the *Performance SLAs* tab, and click *Create New*. **3.** Enter a name for the performance SLA, such as *google*, and set the *Server* to *google.com*. See Health checks for more details. **4.** Click *OK*. **5.** Go to *Network > SD-WAN*, select the *SD-WAN Rules* tab, and click *Create New*. **6.** Enter a name for the rule, such as *gmail*. **7.** Configure the following settings:

<!-- page 1288 -->

| **Internet Service** | Google-Gmail |
|---|---|
| **Strategy** | Best Quality |
| **Interface** **preference** | wan1 and wan2 |
| **Measured SLA** | google |
| **Quality criteria** | Latency |

**8.** Click *OK*.

**To configure an SD-WAN rule to use priority:**

```
config system sdwan
    config health-check
        edit "google"
            set server "google.com"
            set members 1 2
        next
    end
    config service
        edit 1
            set name "gmail"
            set mode priority
            set internet-service enable
            set internet-service-id 65646
            set health-check "google"
            set link-cost-factor latency
            set priority-members 1 2
        next
    end
end
```

<!-- page 1289 -->
**To diagnose the Performance SLA status:**

```
FGT # diagnose sys sdwan health-check google
Health Check(google):
Seq(1): state(alive), packet-loss(0.000%) latency(14.563), jitter(4.334) sla_map=0x0
Seq(2): state(alive), packet-loss(0.000%) latency(12.633), jitter(6.265) sla_map=0x0
FGT # diagnose sys sdwan service4 1
Service(1):
    TOS(0x0/0x0), protocol(0: 1->65535), Mode(priority), link-cost-facotr(latency), link-cost-
threshold(10), health-check(google) Members:
        1: Seq_num(2), alive, latency: 12.633, selected
        2: Seq_num(1), alive, latency: 14.563, selected
    Internet Service: Google-Gmail(65646)
```

As wan2 has a smaller latency, SD-WAN will put Seq_num(2) on top of Seq_num(1) and wan2 will be used to forward Gmail traffic.

### Lowest cost (SLA) strategy

When using *Lowest Cost (SLA)* mode (`sla` in the CLI), SD-WAN will choose the lowest cost link that satisfies SLA to forward traffic. The lowest possible cost is `0`. If multiple eligible links have the same cost, the *Interface* *preference* order will be used to select a link.

In this example, your wan1 and wan2 SD-WAN interfaces connect to two ISPs that both go to the public internet. The cost of wan2 is less than that of wan1. You want to configure Gmail services to use the lowest cost interface, but the link quality must meet a standard of latency: 10ms, and jitter: 5ms.

<!-- page 1290 -->

**To configure an SD-WAN rule to use Lowest Cost (SLA):**

**1.** On the FortiGate, add wan1 and wan2 as SD-WAN members, then add a policy and static route. See SD-WAN quick start on page 1166 for details. **2.** Go to *Network > SD-WAN*, select the *Performance SLAs* tab, and click *Create New*. **3.** Enter a name for the performance SLA, such as *google*, and set the *Server* to *google.com*. **4.** Enable *SLA Target*. Set the *Latency threshold* to *10 ms*, and the *Jitter threshold* to *5 ms*. See Health checks for more details. **5.** Click *OK*. **6.** Go to *Network > SD-WAN*, select the *SD-WAN Rules* tab, and click *Create New*. **7.** Enter a name for the rule, such as *gmail*. **8.** Configure the following settings:

| **Field** | **Value** |
|---|---|
| **Internet Service** | Google-Gmail |
| **Strategy** | Lowest Cost (SLA) |
| **Interface** **preference** | wan1 and wan2 |
| **Field** | **Value** |
| **Required SLA** **target** | google |

<!-- page 1291 -->

**9.** Click *OK*.

**To configure an SD-WAN rule to use SLA:**

```
config system sdwan
    config members
        edit 1
            set interface "wan1"
            set cost 10
        next
        edit 2
            set interface "wan2"
            set cost 5
        next
    end
    config health-check
        edit "google"
            set server "google.com"
            set members 1 2
            config sla
                edit 1
                    set latency-threshold 10
                    set jitter-threshold 5
                next
            end
        next
    end
    config service
        edit 1
            set name "gmail"
            set mode sla
            set internet-service enable
            set internet-service-id 65646
            config sla
                edit "google"
                    set id 1
                next
            end
            set priority-members 1 2
        next
    end
end
```

If no SD-WAN zone is specified, members are added to the default *virtual-wan-link* zone.

<!-- page 1292 -->

The CLI command `set minimum-sla-meet-members` allows you to specify the number of links that must meet SLA for the rule to take effect. If the number of members is less than the minimum set with this command, the rule will not take effect.

**To diagnose the performance SLA status:**

```
FGT # diagnose sys sdwan health-check status
Health Check(google):
Seq(1): state(alive), packet-loss(0.000%) latency(14.563), jitter(4.334) sla_map=0x0
Seq(2): state(alive), packet-loss(0.000%) latency(12.633), jitter(6.265) sla_map=0x0
FGT # diagnose sys sdwan service4 1
Service(1): Address Mode(IPV4) flags=0x0
    TOS(0x0/0x0), Protocol(0: 1->65535), Mode(sla)
    Members:<<BR>>
        1: Seq_num(2), alive, sla(0x1), cfg_order(1), selected
        2: Seq_num(1), alive, sla(0x1), cfg_order(0), selected
    Internet Service: Google.Gmail(65646)
```

When both wan1 and wan2 meet the SLA requirements, Gmail traffic will only use wan2. If only wan1 meets the SLA requirements, Gmail traffic will only use wan1, even though it has a higher cost. If neither interface meets the requirements, wan2 will be used.

If both interface had the same cost and both met the SLA requirements, the first link configured in `set` `priority-members` would be used.

### Load balancing strategy with SLA targets

SD-WAN rules can be configured to load balance traffic out of all the interfaces that satisfy the SLA target.

The load balancing strategy known as maximize bandwidth (`load-balance`) prior FortiOS 7.4.1 is now configured within *Lowest Cost (SLA)* mode (`sla`) SD-WAN rules.

By enabling load balancing mode (`set load-balance enable`) inside the lowest cost SD-WAN rule, SD-WAN will choose all of the links that satisfy the SLA target to forward traffic based on a load balancing algorithm. The load balancing algorithm, or hash method, can be one of the following:

| **Algorithm** | **Description** |
|---|---|
| `round-robin` | All traffic is distributed to selected interfaces in equal portions and circular order. This is the default method, and the only option available when using the GUI. |
| `source-ip-based` | All traffic from a source IP is sent to the same interface. |
| `source-dest-ip-based` | All traffic from a source IP to a destination IP is sent to the same interface. |
| **Algorithm** | **Description** |
| `inbandwidth` | All traffic is distributed to a selected interface with most available bandwidth for incoming traffic. |
| `outbandwidth` | All traffic is distributed to a selected interface with most available bandwidth for outgoing traffic. |
| `bibandwidth` | All traffic is distributed to a selected interface with most available bandwidth for both incoming and outgoing traffic. |

<!-- page 1293 -->

When the `inbandwidth`, `outbandwidth`, or `bibandwidth` load balancing algorithm is used, the FortiGate will compare the bandwidth based on the configured upstream and downstream bandwidth values.

The interface speedtest can be used to populate the bandwidth values based on the speedtest results. See GUI speed test on page 1421 for details.

**To manually configure the upstream and downstream bandwidth values:**

```
config system interface
    edit <interface>
        set estimated-upstream-bandwidth <speed in kbps>
        set estimated-downstream-bandwidth <speed in kbps>
    next
end
```

**Example**

Based on the same topology as the preceding example, your wan1 and wan2 SD-WAN interfaces connect to two ISPs that both go to the public internet. You want to configure Gmail services to use both of the interface, but the link quality must meet a standard of latency: 10ms, and jitter: 5ms. This can maximize the bandwidth usage by using load balancing.

**To configure an SD-WAN rule to use load balancing with SLA targets in the GUI:**

**1.** On the FortiGate, add wan1 and wan2 as SD-WAN members, then add a policy and static route. See SD-WAN quick start on page 1166 for details. **2.** Go to *Network > SD-WAN*, select the *Performance SLAs* tab, and click *Create New*. **3.** Enter a name for the performance SLA, such as *google*, and set the *Server* to *google.com*. **4.** Enable *SLA Target*. Set the *Latency threshold* to *10 ms*, and the *Jitter threshold* to *5 ms*. See Health checks for more details. **5.** Click *OK*. **6.** Go to *Network > SD-WAN*, select the *SD-WAN Rules* tab, and click *Create New*. **7.** Enter a name for the rule, such as *gmail*. **8.** Configure the following settings:

<!-- page 1294 -->

| **Field** | **Value** |
|---|---|
| **Internet Service** | Google-Gmail |
| **Strategy** | Lowest Cost (SLA) |
| **Interface** **preference** | wan1 and wan2 |
| **Required SLA** **target** | google |
| **Load balancing** | Enable this setting |

**9.** Click *OK*.

**To configure an SD-WAN rule to use load balancing with SLA targets in the CLI:**

```
config system sdwan
   config members
        edit 1
            set interface "wan1"
            set cost 10
        next
        edit 2
            set interface "wan2"
            set cost 5
        next
    end
    config health-check
        edit "google"
            set server "google.com"
            set members 1 2
            config sla
                edit 1
                    set latency-threshold 10
                    set jitter-threshold 5
                next
            end
        next
    end
   config service
        edit 1
            set name "gmail"
            set load-balance enable
            set mode sla
            set internet-service enable
            set internet-service-name "Google-Gmail"
            config sla
                edit "google"
                    set id 1
                next
            end
            set priority-members 1 2
        next
    end
end
```

<!-- page 1295 -->
**To diagnose the performance SLA status:**

```
FGT # diagnose sys sdwan health-check status
Health Check(google):
Seq(1): state(alive), packet-loss(0.000%) latency(14.563), jitter(4.334) sla_map=0x0
Seq(2): state(alive), packet-loss(0.000%) latency(12.633), jitter(6.265) sla_map=0x0
FGT # diagnose sys sdwan service4 1
Service(1): Address Mode(IPV4) flags=0x0
    TOS(0x0/0x0), Protocol(0: 1->65535), Mode(load-balance)
    Members:<<BR>>
        1: Seq_num(1), alive, sla(0x1), num of pass(1), selected
        2: Seq_num(2), alive, sla(0x1), num of pass(1), selected
    Internet Service: Google.Gmail(65646)
```

<!-- page 1296 -->
When both wan1 and wan2 meet the SLA requirements, Gmail traffic will use both wan1 and wan2. If only one of the interfaces meets the SLA requirements, Gmail traffic will only use that interface.

If neither interface meets the requirements but the `health-check` is still alive, then wan1 and wan2 tie. The traffic will try to balance between wan1 and wan2, using both interfaces to forward traffic.

### Preserving session stability with SLA-Stickiness

In scenarios where traffic traverses a FortiGate and is not NATed by the FortiGate itself but instead involves NAT on an upstream device (for example, traffic flows through an SSE/SASE provider via an IPSec or GRE tunnel with NAT on the remote end), member changes mid-session can break existing TCP connections. When a session is re-evaluated and a different egress member is selected, the upstream NAT device sees the traffic from a new source IP, causing the server-side session to reset.

This issue is exacerbated when load balancing is used in the SD-WAN rules (lowest cost + load balance), because the preferred member order can change frequently. This is especially true when the load-balancing hash-mode is set to `inbandwidth`, `outbandwidth`, or `bibandwidth` (as opposed to the default round-robin). Starting in FortiOS 7.4.5, a behavior change to the internal route-cache flushing mechanism (triggered on every FIB version change) results in much more frequent and accurate session re-evaluation, which can make these disruptions more noticeable.

By default, the global `snat-route-change` setting is disabled, so this is not an issue when SD-WAN sessions are NAT locally on the FortiGate.

To resolve potential member flaps, where existing sessions can move between members on every session re-evaluation event (sessions flagged as dirty), enable the SLA-Stickiness feature. When enabled, even if an SD-WAN session is flagged dirty during re-evaluation, it will not be subject to a new outgoing interface (oif) change and will remain on the original member, provided that the current member is alive and in-SLA. If the current member is not in-SLA, the rule does not apply and the session will move to another member.

SLA-Stickiness was introduced in FortiOS 7.4.1 as a replacement and enhancement of the previous Shortcut-stickiness feature, which was only relevant for ADVPN shortcut IPSec tunnels. The expanded SLA-Stickiness feature applies to all SD-WAN members.

To enable SLA-Stickiness:

**1.** Configure or ensure a specific SD-WAN rule exists that steers the relevant traffic appropriately. **2.** Validate that the SD-WAN performance SLA used in the lowest-cost SLA + load-balance rule is stable, with correct thresholds that are not too aggressive (too low). **3.** Under the SD-WAN rule(s), configure `set sla-stickiness enable`.

This ensures stable flows while avoiding constant TCP reset flags when the source IP changes mid-session.

**To verify SLA-Stickiness:**

Use the following diagnostic commands to verify that SLA-Stickiness is active and that members are correctly selected:

To verify the SD-WAN rule configuration and confirm that the `sla-stickiness` flag is present:

```
diagnose sys sdwan service 1
```

Sample output:

<!-- page 1297 -->

```
Service(1): Address Mode(IPV4) flags=0x2c200 use-shortcut-sla use-shortcut sla-stickiness
Tie break: cfg
Shortcut priority: 2
Gen(1), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(sla hash-mode=inbandwidth)
Members(2):
1: Seq_num(3 HUB1-VPN1 overlay), alive, sla(0x1), gid(2), num of pass(1), inbandwidth:
9999999Kbps, selected
2: Seq_num(4 HUB1-VPN2 overlay), alive, sla(0x1), gid(2), num of pass(1), inbandwidth:
9999999Kbps, selected
Src address(1):
10.0.0.0-10.255.255.255
Dst address(1):
10.0.0.0-10.255.255.255
```

The `sla-stickiness` flag in the `flags` line confirms the feature is enabled on the rule. The `selected` members are the current best path according to the SLA and FIB criteria.

To display the full SD-WAN rule table:

```
diagnose sys sdwan service
```

The maximize bandwidth (`load-balance`) strategy used prior to FortiOS 7.4.1 is now known as the load balancing strategy. This strategy can be configured under the manual mode and the lowest cost (SLA) strategies.

- When the load balancing strategy is configured under the manual mode strategy, SLA targets are not used.

- When the load balancing strategy is configured under the lowest cost (SLA) strategy, SLA targets are used. The load balancing strategy functionality remains the same as the maximum bandwidth (SLA) strategy when it is configured inside the lowest cost (SLA) strategy: load balance traffic out of all the interfaces that satisfy the SLA targets. Interface cost is not considered when selecting the best path when the load balancing strategy is used.

### Load balancing strategy

The maximize bandwidth (`load-balance`) strategy used prior to FortiOS 7.4.1 is now known as the load balancing strategy. This strategy can be configured under the manual mode and the lowest cost (SLA) strategies.

- When the load balancing strategy is configured under the manual mode strategy, SLA targets are not used (see Load balancing strategy without SLA targets for an example configuration).

- When the load balancing strategy is configured under the lowest cost (SLA) strategy, SLA targets are used (see Load balancing strategy with SLA targets for an example configuration).

<!-- page 1298 -->

The load balancing strategy functionality remains the same as the maximum bandwidth (SLA) strategy when it is configured inside the lowest cost (SLA) strategy: load balance traffic out of all the interfaces that satisfy the SLA targets. Interface cost is not considered when selecting the best path when the load balancing strategy is used.

Starting from FortiOS 7.2.11, 7.4.8, and 7.6.3, traffic can be load-balanced across up to 16 SD-WAN members per rule in load-balancing mode. Members configured beyond that number are retained in the configuration but do not receive traffic. In releases before 7.2.11, 7.4.8, and 7.6.3, the ceiling was 8 members.

### Spillover load-balancing algorithm

The hash-mode spillover option is available in explicit SD-WAN service objects. Each member can be configured with an egress and ingress spillover-threshold. When a member exceeds its egress threshold, new sessions are spilled over to the next eligible member that is still within SLA, while existing sessions stay on the saturated link until usage drops below the configured spillover threshold by about 30%.

The spillover option is added to the hash-mode parameter in the CLI:

```
config system sdwan
    config service
        edit <service_id>
            set hash-mode spillover
        next
    end
end
```

Spillover thresholds are evaluated against the bandwidth that the CPU forwards on each SD-WAN member. Traffic offloaded to NP processors is not counted. On FortiGate models with NP processors, a member might therefore never be considered over its `spillover-threshold` or `ingress-spillover-threshold`, and new sessions are not spilled over to other members. To use this algorithm on these models, disable NP offloading on the firewall policies that carry traffic over the SD-WAN members:

```
config firewall policy
    edit <id>
        set auto-asic-offload disable
    next
end
```

Traffic that matches these policies is then processed by the CPU. Consider the performance impact before you disable offloading. To confirm that a session is not offloaded, run `diagnose sys session` `list` and check that the session shows `no_ofld_reason: disabled-by-policy`.

<!-- page 1299 -->

### Example

In this example, an SLA-based SD-WAN load-balance rule is configured, where new sessions spill over from a saturated or out-of-SLA member to the next eligible member that is within SLA.

- The FortiGate has 4 SD-WAN members: dmz, ipsec_tunnel, agg1, and vlan100.

- Each member has configurable spillover thresholds of:

- Egress `spillover-threshold`: 20M

- `ingress-spillover-threshold`: 10M.

- SD-WAN service rules are configured in SLA mode with load-balance enabled and hash-mode set to spillover.

**To configure SD-WAN on the FortiGate:**

```
config system sdwan
    set status enable
    set load-balance-mode usage-based
    config zone
        edit "virtual-wan-link"
        next
        edit "ZONE1"
        next
    end
    config members
        edit 1
            set interface "dmz"
            set gateway 172.16.208.2
            set spillover-threshold 20000
            set ingress-spillover-threshold 10000
        next
        edit 2
            set interface "ipsec_tunnel"
            set spillover-threshold 20000
            set ingress-spillover-threshold 10000
        next
        edit 3
            set interface "agg1"
            set zone "ZONE1"
            set gateway 172.16.203.2
            set spillover-threshold 20000
            set ingress-spillover-threshold 10000
        next
        edit 4
            set interface "vlan100"
            set zone "ZONE1"
            set gateway 172.16.206.2
            set spillover-threshold 20000
            set ingress-spillover-threshold 10000
        next
    end
    config health-check
        edit "1"
            set server "2.2.2.2"
            set members 1 2 3 4
            config sla
                edit 1
                    set link-cost-factor latency
                    set latency-threshold 50
                next
            end
        next
    end
    config service
        edit 1
            set name "1"
            set load-balance enable
            set mode sla
            set hash-mode spillover
            set dst "all"
            set src "172.16.205.100"
            config sla
                edit "1"
                    set id 1
                next
            end
            set priority-members 1 2 3 4
        next
    end
end
```

<!-- page 1300 -->
**To verify spillover and routing status:**

```
#
   diagnose sys sdwan service4
Service(1): Address Mode(IPv4) flags=0x24200 use-shortcut-sla use-shortcut load-balance
 Tie break: cfg
 Shortcut priority: 2
  Gen(1), TOS(0x0/0x0), Protocol(0): src(0->0):dst(0->0), Mode(sla hash-mode=spillover)
  Members(4):
    1: Seq_num(1 dmz/to DMZ virtual-wan-link), alive, sla(0x1), gid(2), num of pass(1), selected
    2: Seq_num(2 ipsec_tunnel virtual-wan-link), alive, sla(0x1), gid(2), num of pass(1), selected
    3: Seq_num(3 agg1 ZONE1), alive, sla(0x1), gid(2), num of pass(1), selected
    4: Seq_num(4 vlan100 ZONE1), alive, sla(0x1), gid(2), num of pass(1), selected
  Src address(1):
        172.16.205.100-172.16.205.100
  Dst address(1):
        0.0.0.0-255.255.255.255
#
   diagnose sys sdwan member
Member(1): type: 0, transport-group: 0, interface: dmz/to DMZ, flags=0x0, gateway: 172.16.208.2,
source: 172.16.208.1, priority: 1 1024, weight: 255
  Egress-spillover-threshold: 20000kbit/s, ingress-spillover-threshold: 10000kbit/s
  Egress-overbps=0, ingress-overbps=0
Member(2): type: 0, transport-group: 0, interface: ipsec_tunnel, flags=0xc, gateway: 10.0.0.3
::10.0.0.3, peer: 172.16.211.2 2000:172:16:211::2, exch: 172.16.211.1 2000:172:16:211::1, local:
172.16.209.1, source: 172.16.211.1, priority: 1 1024, weight: 254
  Egress-spillover-threshold: 20000kbit/s, ingress-spillover-threshold: 10000kbit/s
  Egress-overbps=0, ingress-overbps=0
Member(3): type: 0, transport-group: 0, interface: agg1, flags=0x0, gateway: 172.16.203.2, source:
172.16.203.1, priority: 1 1024, weight: 253
  Egress-spillover-threshold: 20000kbit/s, ingress-spillover-threshold: 10000kbit/s
  Egress-overbps=0, ingress-overbps=0
Member(4): type: 0, transport-group: 0, interface: vlan100, flags=0x0, gateway: 172.16.206.2,
source: 172.16.206.1, priority: 1 1024, weight: 252
  Egress-spillover-threshold: 20000kbit/s, ingress-spillover-threshold: 10000kbit/s
  Egress-overbps=0, ingress-overbps=0
```

<!-- page 1301 -->
**To test the load balancing:**

**1.** Start a large number of session from the PC. The sessions are distributed across all 4 members in a 1:1:1:1 ratio.

```
# diagnose sys session filter dintf dmz
# diagnose sys session list | grep "total session"
total session: 4212
# diagnose sys session filter dintf ipsec_tunnel
# diagnose sys session list | grep "total session"
total session: 4251
# diagnose sys session filter dintf agg1
# diagnose sys session list | grep "total session"
total session: 4285
# diagnose sys session filter dintf vlan100
# diagnose sys session list | grep "total session"
total session: 4225
```

**2.** To ensure that its spillover-threshold is reached, add 22Mbps traffic load on dmz:

```
# diagnose sys sdwan member
Member(1): type: 0, transport-group: 0, interface: dmz/to DMZ, flags=0x0, gateway:
172.16.208.2, source: 172.16.208.1, priority: 1 1024, weight: 255
  Egress-spillover-threshold: 20000kbit/s, ingress-spillover-threshold: 10000kbit/s
  Egress-overbps=1, ingress-overbps=0
...
```

**3.** Verify that the sessions are distributed across 3 members (ipsec_tunnel, agg1 and vlan100) in a 1:1:1 ratio:

```
# diagnose sys session filter dintf dmz
# diagnose sys session list | grep "total session"
total session: 1
# diagnose sys session filter dintf ipsec_tunnel
# diagnose sys session list | grep "total session"
total session: 5109
# diagnose sys session filter dintf agg1
# diagnose sys session list | grep "total session"
total session: 5098
# diagnose sys session filter dintf vlan100
# diagnose sys session list | grep "total session"
total session: 5088
```

<!-- page 1302 -->
**4.** Make ipsec_tunnel out of SLA for testing:

```
# diagnose sys sdwan service4
Service(1): Address Mode(IPv4) flags=0x24200 use-shortcut-sla use-shortcut load-balance
 Tie break: cfg
 Shortcut priority: 2
  Gen(2), TOS(0x0/0x0), Protocol(0): src(0->0):dst(0->0), Mode(sla hash-mode=spillover)
  Members(4):
    1: Seq_num(1 dmz/to DMZ virtual-wan-link), alive, sla(0x1), gid(2), num of pass(1),
selected
    2: Seq_num(3 agg1 ZONE1), alive, sla(0x1), gid(2), num of pass(1), selected
    3: Seq_num(4 vlan100 ZONE1), alive, sla(0x1), gid(2), num of pass(1), selected
    4: Seq_num(2 ipsec_tunnel virtual-wan-link), alive, sla(0x0), gid(1), num of pass(0),
selected
  Src address(1):
        172.16.205.100-172.16.205.100
  Dst address(1):
        0.0.0.0-255.255.255.255
```

**5.** Verify that the ineligible members are not used for balancing:

- dmz = over spillover-threshold

- ipsec_tunnel = out of SLA

```
# diagnose sys session filter dintf dmz
# diagnose sys session list | grep "total session"
total session: 1
# diagnose sys session filter dintf ipsec_tunnel
# diagnose sys session list | grep "total session"
total session: 0
# diagnose sys session filter dintf agg1
# diagnose sys session list | grep "total session"
total session: 7815
# diagnose sys session filter dintf vlan100
# diagnose sys session list | grep "total session"
total session: 7747
```

### Weight-based-spillover load-balancing algorithm

FortiOS supports the weight-based spillover load-balancing algorithm in SD-WAN load-balance rules. Previously, SD-WAN policies could not combine weighted traffic distribution with spillover threshold enforcement, limiting administrators to either balancing traffic according to link weights or preventing traffic from using links that had exceeded a defined bandwidth threshold. The new hash mode distributes traffic according to configured interface weights while excluding links whose utilized bandwidth has reached the configured spillover threshold. This helps prevent WAN link congestion and saturation while still maintaining predictable traffic distribution across available links.

<!-- page 1303 -->

A common use case is environments with multiple WAN connections of different capacities, where administrators must keep bandwidth utilization within defined limits while directing traffic to preferred links based on business or performance requirements.

The weight-based-spillover option is in the hash-mode parameter in the CLI:

```
config system sdwan
    config service
        edit <service_id>
            set hash-mode weight-based-spillover
        next
    end
end
```

Spillover thresholds are evaluated against the bandwidth that the CPU forwards on each SD-WAN member. Traffic offloaded to NP processors is not counted. On FortiGate models with NP processors, a member might therefore never be considered over its `spillover-threshold` or `ingress-spillover-threshold`, and new sessions are not spilled over to other members. To use this algorithm on these models, disable NP offloading on the firewall policies that carry traffic over the SD-WAN members:

```
config firewall policy
    edit <id>
        set auto-asic-offload disable
    next
end
```

Traffic that matches these policies is then processed by the CPU. Consider the performance impact before you disable offloading. To confirm that a session is not offloaded, run `diagnose sys session` `list` and check that the session shows `no_ofld_reason: disabled-by-policy`.

### Example

In this example, an SLA-based SD-WAN load-balance rule is configured, where traffic should be distributed by weight among links below the spillover threshold, with links exceeding the threshold being excluded from load balancing.

- The FortiGate has 4 SD-WAN members: dmz, ipsec_tunnel, agg1, and vlan100.

- Each member has configurable spillover thresholds of:

- Egress `spillover-threshold`: 20M

- `ingress-spillover-threshold`: 10M.

- Each member has a configurable weight of 1.

- SD-WAN service rules are configured in SLA mode with load-balance enabled and hash-mode set to weight-based-spillover.

**To configure SD-WAN on the FortiGate:**

```
config system sdwan
    set status enable
    set load-balance-mode weight-based
    config zone
        edit "virtual-wan-link"
        next
        edit "ZONE1"
        next
    end
    config members
        edit 1
            set interface "dmz"
            set gateway 172.16.208.2
            set spillover-threshold 20000
            set ingress-spillover-threshold 10000
            set weight 1
        next
        edit 2
            set interface "ipsec_tunnel"
            set spillover-threshold 20000
            set ingress-spillover-threshold 10000
            set weight 1
        next
        edit 3
            set interface "agg1"
            set zone "ZONE1"
            set gateway 172.16.203.2
            set spillover-threshold 20000
            set ingress-spillover-threshold 10000
            set weight 1
        next
        edit 4
            set interface "vlan100"
            set zone "ZONE1"
            set gateway 172.16.206.2
            set spillover-threshold 20000
            set ingress-spillover-threshold 10000
            set weight 1
        next
    end
    config health-check
        edit "1"
            set server "2.2.2.2"
            set members 1 2 3 4
            config sla
                edit 1
                    set link-cost-factor latency
                    set latency-threshold 50
                next
            end
        next
    end
    config service
        edit 1
            set name "1"
            set load-balance enable
            set mode sla
            set hash-mode weight-based-spillover
            set dst "all"
            set src "172.16.205.100"
            config sla
                edit "1"
                    set id 1
                next
            end
            set priority-members 1 2 3 4
        next
    end
end
```

<!-- page 1305 -->
**To verify SD-WAN and routing status:**

```
# diagnose sys sdwan service4
Service(1): Address Mode(IPv4) flags=0x24200 use-shortcut-sla use-shortcut load-balance
 Tie break: cfg
 Shortcut priority: 2
  Gen(1), TOS(0x0/0x0), Protocol(0): src(0->0):dst(0->0), Mode(sla hash-mode=weight-based-
spillover)
  Members(4):
    1: Seq_num(1 dmz/to DMZ virtual-wan-link), alive, sla(0x1), gid(2), num of pass(1), selected
    2: Seq_num(2 ipsec_tunnel virtual-wan-link), alive, sla(0x1), gid(2), num of pass(1), selected
    3: Seq_num(3 agg1 ZONE1), alive, sla(0x1), gid(2), num of pass(1), selected
    4: Seq_num(4 vlan100 ZONE1), alive, sla(0x1), gid(2), num of pass(1), selected
  Src address(1):
        172.16.205.100-172.16.205.100
  Dst address(1):
        0.0.0.0-255.255.255.255
# diagnose firewall proute list
list route policy info(vf=root):
id=2130903041(0x7f030001) vwl_service=1(1) vwl_mbr_seq=1 2 3 4 dscp_tag=0xfc 0xfc flags=0x10 load-
balance hash-mode=weight-based-spillover tos=0x00 tos_mask=0x00 protocol=0 port=src(0->0):dst(0-
>0) iif=0(any)
path(4): oif=5(dmz) num_pass=1 weight=1, oif=110(ipsec_tunnel) num_pass=1 weight=1, oif=98(agg1)
num_pass=1 weight=1, oif=99(vlan100) num_pass=1 weight=1
source(1): 172.16.205.100-172.16.205.100
destination(1): 0.0.0.0-255.255.255.255
hit_count=21 rule_last_used=2026-07-11 08:50:27
# diagnose sys sdwan member
Member(1): type: 0, transport-group: 0, interface: dmz/to DMZ, flags=0x0, gateway: 172.16.208.2,
source: 172.16.208.1, priority: 1 1024, weight: 255
  Egress-spillover-threshold: 20000kbit/s, ingress-spillover-threshold: 10000kbit/s
  Egress-overbps=0, ingress-overbps=0
Member(2): type: 0, transport-group: 0, interface: ipsec_tunnel, flags=0xc, gateway: 10.0.0.3
::10.0.0.3, peer: 172.16.211.2 2000:172:16:211::2, exch: 172.16.211.1 2000:172:16:211::1, local:
172.16.209.1, source: 172.16.211.1, priority: 1 1024, weight: 254
  Egress-spillover-threshold: 20000kbit/s, ingress-spillover-threshold: 10000kbit/s
  Egress-overbps=0, ingress-overbps=0
Member(3): type: 0, transport-group: 0, interface: agg1, flags=0x0, gateway: 172.16.203.2, source:
172.16.203.1, priority: 1 1024, weight: 253
  Egress-spillover-threshold: 20000kbit/s, ingress-spillover-threshold: 10000kbit/s
  Egress-overbps=0, ingress-overbps=0
Member(4): type: 0, transport-group: 0, interface: vlan100, flags=0x0, gateway: 172.16.206.2,
source: 172.16.206.1, priority: 1 1024, weight: 252
  Egress-spillover-threshold: 20000kbit/s, ingress-spillover-threshold: 10000kbit/s
  Egress-overbps=0, ingress-overbps=0
#
   get router info routing-table static
Routing table for VRF=default(0)
S* 0.0.0.0/0 [1/0] via 172.16.208.2, dmz, 00:09:21, [1/255]
                  [1/0] via ipsec_tunnel tunnel 10.0.0.3, 00:09:21, [1/254]
                  [1/0] via 172.16.203.2, agg1, 00:09:21, [1/253]
                  [1/0] via 172.16.206.2, vlan100, 00:09:21, [1/252]
```

<!-- page 1306 -->
**To test the load balancing:**

**1.** Start a large number of session from the PC. The sessions are distributed across all 4 members in a 1:1:1:1 ratio.

```
# diagnose sys session filter dintf dmz
# diagnose sys session list | grep "total session"
total session: 4212
# diagnose sys session filter dintf ipsec_tunnel
# diagnose sys session list | grep "total session"
total session: 4251
# diagnose sys session filter dintf agg1
# diagnose sys session list | grep "total session"
total session: 4285
# diagnose sys session filter dintf vlan100
# diagnose sys session list | grep "total session"
total session: 4225
```

**2.** To ensure that its spillover-threshold is reached, add 22Mbps traffic load on dmz:

```
# diagnose sys sdwan member
Member(1): type: 0, transport-group: 0, interface: dmz/to DMZ, flags=0x0, gateway:
172.16.208.2, source: 172.16.208.1, priority: 1 1024, weight: 255
  Egress-spillover-threshold: 20000kbit/s, ingress-spillover-threshold: 10000kbit/s
  Egress-overbps=1, ingress-overbps=0
...
```

**3.** Verify that the sessions are distributed across 3 members (ipsec_tunnel, agg1 and vlan100) in a 1:1:1 ratio:

```
# diagnose sys session filter dintf dmz
# diagnose sys session list | grep "total session"
total session: 1
# diagnose sys session filter dintf ipsec_tunnel
# diagnose sys session list | grep "total session"
total session: 5109
# diagnose sys session filter dintf agg1
# diagnose sys session list | grep "total session"
total session: 5098
# diagnose sys session filter dintf vlan100
# diagnose sys session list | grep "total session"
total session: 5088
```

<!-- page 1307 -->
**4.** Make ipsec_tunnel out of SLA for testing:

```
# diagnose sys sdwan service4
Service(1): Address Mode(IPv4) flags=0x24200 use-shortcut-sla use-shortcut load-balance
 Tie break: cfg
 Shortcut priority: 2
  Gen(2), TOS(0x0/0x0), Protocol(0): src(0->0):dst(0->0), Mode(sla hash-mode=weight-based-
spillover)
  Members(4):
    1: Seq_num(1 dmz/to DMZ virtual-wan-link), alive, sla(0x1), gid(2), num of pass(1),
selected
    2: Seq_num(3 agg1 ZONE1), alive, sla(0x1), gid(2), num of pass(1), selected
    3: Seq_num(4 vlan100 ZONE1), alive, sla(0x1), gid(2), num of pass(1), selected
    4: Seq_num(2 ipsec_tunnel virtual-wan-link), alive, sla(0x0), gid(1), num of pass(0),
selected
  Src address(1):
        172.16.205.100-172.16.205.100
  Dst address(1):
        0.0.0.0-255.255.255.255
```

**5.** Verify that the ineligible members are not used for balancing:

- dmz = over spillover-threshold

- ipsec_tunnel = out of SLA

```
# diagnose sys session filter dintf dmz
# diagnose sys session list | grep "total session"
total session: 1
# diagnose sys session filter dintf ipsec_tunnel
# diagnose sys session list | grep "total session"
total session: 0
# diagnose sys session filter dintf agg1
# diagnose sys session list | grep "total session"
total session: 7815
# diagnose sys session filter dintf vlan100
# diagnose sys session list | grep "total session"
total session: 7747
```

**6.** Remove the traffic load on dmz and make ipsec_tunnel in-sla:

```
# diagnose sys sdwan member
Member(1): type: 0, transport-group: 0, interface: dmz/to DMZ, flags=0x0, gateway:
172.16.208.2, source: 172.16.208.1, priority: 1 1024, weight: 255
  Egress-spillover-threshold: 20000kbit/s, ingress-spillover-threshold: 10000kbit/s
  Egress-overbps=0, ingress-overbps=0
...
# diagnose sys sdwan service4
Service(1): Address Mode(IPv4) flags=0x24200 use-shortcut-sla use-shortcut load-balance
 Tie break: cfg
 Shortcut priority: 2
  Gen(3), TOS(0x0/0x0), Protocol(0): src(0->0):dst(0->0), Mode(sla hash-mode=weight-based-
spillover)
  Members(4):
    1: Seq_num(1 dmz/to DMZ virtual-wan-link), alive, sla(0x1), gid(2), num of pass(1),
selected
    2: Seq_num(3 agg1 ZONE1), alive, sla(0x1), gid(2), num of pass(1), selected
    3: Seq_num(4 vlan100 ZONE1), alive, sla(0x1), gid(2), num of pass(1), selected
    4: Seq_num(2 ipsec_tunnel virtual-wan-link), alive, sla(0x1), gid(2), num of pass(1),
selected
  Src address(1):
        172.16.205.100-172.16.205.100
  Dst address(1):
        0.0.0.0-255.255.255.255
```

<!-- page 1308 -->
**7.** The sessions are distributed across all 4 members in 1:1:1:1 ratio again:

```
# diagnose sys session list | grep "total session"
total session: 6551
# diagnose sys session filter dintf ipsec_tunnel
# diagnose sys session list | grep "total session"
total session: 6541
# diagnose sys session filter dintf agg1
# diagnose sys session list | grep "total session"
total session: 6553
# diagnose sys session filter dintf vlan100
# diagnose sys session list | grep "total session"
total session: 6578
```

### Hybrid strategy of priority and SLA modes

A hybrid strategy for service rules is where priority mode and SLA mode work together for sla-mode service rules. See Best quality strategy on page 1285 and Lowest cost (SLA) strategy on page 1289 for more information about priority mode and SLA mode.

With the hybrid strategy, SD-WAN selects the best member based on both SLA value and link quality (latency, jitter, packet-loss). Additionally, health-check supports `custom-profile` as a `link-cost-factor`, allowing for a more customized SLA evaluation based on various link quality metrics.

In the hybrid mode, the sla-mode service rule selects the outgoing interface based on the following criteria:

**1.** Highest SLA Value: The SD-WAN member with the highest SLA value is chosen. **2.** Tie-breaker 1: If multiple members have the same SLA value, the system compares members' cost to determine the better option.

<!-- page 1309 -->

**3.** Tie-breaker 2: If there is still a tie, members' quality based on specified link-cost-factor is considered and is used for ranking. **4.** Tie-breaker 3: If there is still a tie, cfg_order is considered.

The following CLI commands are available:

```
config system sdwan
    config health-check
        edit <health-check name>
            set packet-loss-weight <weight>
            set latency-weight <weight>
            set jitter-weight <weight>
            set bandwidth-weight <weight>
            config sla
                edit 1
                    set link-cost-factor custom-profile-1
                    set custom-profile-threshold <threshold>
                next
            end
        next
    end
    config service
        edit 1
            set mode sla
            set tie-break priority
            set link-cost-factor custom-profile-1
            set link-cost-threshold <threshold>
            config sla
                edit <health-check name>
                    set id 1
                next
            end
        next
    end
end
```

| **Option** | **Description** |
|---|---|
| `packet-loss-weight <weight>` | Coefficient of packet-loss in the formula of custom-profile-1 (0 - 10000000, default = 0). |
| `latency-weight <weight>` | Coefficient of latency in the formula of custom-profile-1 (0 - 10000000, default = 0). |
| `jitter-weight <weight>` | Coefficient of jitter in the formula of custom-profile-1 (0 - 10000000, default = 0). |
| `bandwidth-weight <weight>` | Coefficient of reciprocal of available bidirectional bandwidth in the formula of custom-profile-1 (0 - 10000000, default = 0). |
| `link-cost-factor custom-` `profile-1` | Custom profile allowing for a more customized SLA evaluation based on various link quality metrics. |
| **Option** | **Description** |
| `custom-profile-threshold` `<threshold>` | Custom profile threshold for SLA to be marked as pass (0 - 10000000, default = 0). |
| `tie-break priority` | Select the best members that meet the SLA based on link-cost-factor. This command is only configurable for sla-mode service rule. |
| `link-cost-factor custom-` `profile-1` | Link cost factor. This command is only configurable when `tie-break` is set to `priority`. |
| `link-cost-threshold` `<threshold>` | Percentage threshold change of link cost values that will result in policy route regeneration (0 - 10000000, default = 10). This command is only configurable when `tie-break` is set to `priority`. |

<!-- page 1310 -->

### Example

This example shows how the sla-mode service rule selects the outgoing interface based on different criteria as members experience various degradation.

The configuration contains the following components:

- Two PoPs:

- The primary PoP has two hubs (Hub-1 and Hub-2).

- The secondary PoP has one hub (Hub-3).

- Spoke-1 has six overlays, with two overlay connections to each hub.

- Spoke-1 has three BGP neighbors, with one BGP neighbor for each hub.

- All BGP neighbors are established on loopback IPs.

- Each hub has two paths to external peers.

<!-- page 1311 -->

**1.** Configure Spoke-1:

```
config system sdwan
    set status enable
    config zone
        edit "virtual-wan-link"
        next
        edit "PoP1"
            set minimum-sla-meet-members 2
        next
        edit "PoP2"
        next
    end
    config members
        edit 1
            set interface "H1_T11"
            set zone "PoP1"
        next
        edit 2
            set interface "H1_T22"
            set zone "PoP1"
        next
        edit 3
            set interface "H2_T11"
            set zone "PoP1"
        next
        edit 4
            set interface "H2_T22"
            set zone "PoP1"
        next
        edit 5
            set interface "H3_T11"
            set zone "PoP2"
        next
        edit 6
            set interface "H3_T22"
            set zone "PoP2"
        next
    end
    config health-check
        edit "Hubs"
            set server "172.31.100.100"
            set source 172.31.0.65
            set members 0
            set packet-loss-weight 1
            set latency-weight 1
            set jitter-weight 1
            config sla
                edit 1
                    set link-cost-factor latency packet-loss jitter custom-profile-1
                    set latency-threshold 100
                    set jitter-threshold 20
                    set packetloss-threshold 10
                    set custom-profile-threshold 60
                next
            end
        next
    end
    config service
        edit 1
            set mode sla
            set zone-mode enable
            set dst "all"
            set src "CORP_LAN"
            set tie-break priority
            set link-cost-factor packet-loss
            set link-cost-threshold 1
            config sla
                edit "Hubs"
                    set id 1
                next
            end
            set priority-zone "PoP1" "PoP2"
        next
    end
end
```

<!-- page 1312 -->
**2.** Check the initial SD-WAN status on Spoke-1:

<!-- page 1313 -->

```
# diagnose sys sdwan health-check
Health Check(Hubs):
Seq(1 H1_T11): state(alive), packet-loss(0.000%), latency(0.256), jitter(0.030), mos(4.404),
custom_profile(0.286), bandwidth-up(999999), bandwidth-dw(999997), bandwidth-bi(1999996), sla_
map=0x1
Seq(2 H1_T22): state(alive), packet-loss(0.000%), latency(0.215), jitter(0.010), mos(4.404),
custom_profile(0.225), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997), sla_
map=0x1
Seq(3 H2_T11): state(alive), packet-loss(0.000%), latency(0.219), jitter(0.022), mos(4.404),
custom_profile(0.241), bandwidth-up(999999), bandwidth-dw(999997), bandwidth-bi(1999996), sla_
map=0x1
Seq(4 H2_T22): state(alive), packet-loss(0.000%), latency(0.208), jitter(0.013), mos(4.404),
custom_profile(0.221), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997), sla_
map=0x1
Seq(5 H3_T11): state(alive), packet-loss(0.000%), latency(0.199), jitter(0.014), mos(4.404),
custom_profile(0.213), bandwidth-up(999999), bandwidth-dw(999997), bandwidth-bi(1999996), sla_
map=0x1
Seq(6 H3_T22): state(alive), packet-loss(0.000%), latency(0.191), jitter(0.010), mos(4.404),
custom_profile(0.200), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997), sla_
map=0x1
```

Zone PoP1 is preferred over zone PoP2 because the number of in-sla members in PoP1 is four, which is more than the configured `minimum-sla-meet-members`. In the preferred zone PoP1, all members have the same SLA value (0x01), cost (0), and link quality (packet-loss 0.000%). As a result, the first member in the cfg-order, H1_T11, is selected as the best outgoing interface.

```
# diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x14200 use-shortcut-sla use-shortcut
 Tie break: priority
 Shortcut priority: 2
  Gen(4765), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(sla), link-cost-
factor(packet-loss), link-cost-threshold(1), sla-compare-order
  Service role: standalone
  Members(6):
    1: Seq_num(1 H1_T11 PoP1
                              active), alive, sla(0x1), gid(0), cfg_order(0), local cost(0),
packet loss: 0.000%, selected
    2: Seq_num(2 H1_T22 PoP1
                              active), alive, sla(0x1), gid(0), cfg_order(0), local cost(0),
packet loss: 0.000%, selected
    3: Seq_num(3 H2_T11 PoP1
                              active), alive, sla(0x1), gid(0), cfg_order(0), local cost(0),
packet loss: 0.000%, selected
    4: Seq_num(4 H2_T22 PoP1
                              active), alive, sla(0x1), gid(0), cfg_order(0), local cost(0),
packet loss: 0.000%, selected
    5: Seq_num(5 H3_T11 PoP2 standby), alive, sla(0x1), gid(0), cfg_order(1), local cost(0),
packet loss: 0.000%, selected
    6: Seq_num(6 H3_T22 PoP2 standby), alive, sla(0x1), gid(0), cfg_order(1), local cost(0),
packet loss: 0.000%, selected
  Src address(1):
        10.0.0.0-10.255.255.255
  Dst address(1):
        0.0.0.0-255.255.255.255
```

<!-- page 1314 -->
Traffic matching service 1 selects H1_T11 as outgoing interface:

```
# diagnose sniffer packet any 'host 172.31.200.200' 4
interfaces=[any]
filters=[host 172.31.200.200]
2.863817 port4 in 10.0.3.2 -> 172.31.200.200: icmp: echo request
2.863926 H1_T11 out 10.0.3.2 -> 172.31.200.200: icmp: echo request
2.864236 H1_T11 in 172.31.200.200 -> 10.0.3.2: icmp: echo reply
2.864389 port4 out 172.31.200.200 -> 10.0.3.2: icmp: echo reply
3.862809 port4 in 10.0.3.2 -> 172.31.200.200: icmp: echo request
3.862836 H1_T11 out 10.0.3.2 -> 172.31.200.200: icmp: echo request
3.863040 H1_T11 in 172.31.200.200 -> 10.0.3.2: icmp: echo reply
3.863072 port4 out 172.31.200.200 -> 10.0.3.2: icmp: echo reply
```

**3.** Introduce packet-loss on some members, then check the SD-WAN status on Spoke-1:

```
# diagnose sys sdwan
                      health-check
Health Check(Hubs):
Seq(1 H1_T11): state(alive), packet-loss(8.000%), latency(0.259), jitter(0.026), mos(4.400),
custom_profile(8.285), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997), sla_
map=0x1
Seq(2 H1_T22): state(alive), packet-loss(6.000%), latency(0.253), jitter(0.083), mos(4.401),
custom_profile(6.337), bandwidth-up(999999), bandwidth-dw(999999), bandwidth-bi(1999998), sla_
map=0x1
Seq(3 H2_T11): state(alive), packet-loss(5.000%), latency(0.228), jitter(0.028), mos(4.402),
custom_profile(5.256), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997), sla_
map=0x1
Seq(4 H2_T22): state(alive), packet-loss(1.000%), latency(0.219), jitter(0.014), mos(4.404),
custom_profile(1.232), bandwidth-up(999999), bandwidth-dw(999999), bandwidth-bi(1999998), sla_
map=0x1
Seq(5 H3_T11): state(alive), packet-loss(0.000%), latency(0.229), jitter(0.068), mos(4.404),
custom_profile(0.297), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997), sla_
map=0x1
Seq(6 H3_T22): state(alive), packet-loss(0.000%), latency(0.191), jitter(0.016), mos(4.404),
custom_profile(0.207), bandwidth-up(999999), bandwidth-dw(999999), bandwidth-bi(1999998), sla_
map=0x1
```

Zone PoP1 is preferred over zone PoP2 because the number of in-sla members in PoP1 is four, which is more than the configured `minimum-sla-meet-members`. In the preferred zone PoP1, all members have the same SLA value (0x01) and cost (0). As a result, the members' quality based on packet-loss is considered, and the member H2_T22 with lowest packet-loss is selected as the best outgoing interface.

```
# diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x14200 use-shortcut-sla use-shortcut
 Tie break: priority
 Shortcut priority: 2
  Gen(7067), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(sla), link-cost-
factor(packet-loss), link-cost-threshold(1), sla-compare-order
  Service role: standalone
  Members(6):
    1: Seq_num(4 H2_T22 PoP1
                              active), alive, sla(0x1), gid(0), cfg_order(0), local cost(0),
packet loss: 1.000%, selected
    2: Seq_num(3 H2_T11 PoP1
                              active), alive, sla(0x1), gid(0), cfg_order(0), local cost(0),
packet loss: 5.000%, selected
    3: Seq_num(2 H1_T22 PoP1
                              active), alive, sla(0x1), gid(0), cfg_order(0), local cost(0),
packet loss: 6.000%, selected
    4: Seq_num(1 H1_T11 PoP1
                              active), alive, sla(0x1), gid(0), cfg_order(0), local cost(0),
packet loss: 8.000%, selected
    5: Seq_num(5 H3_T11 PoP2 standby), alive, sla(0x1), gid(0), cfg_order(1), local cost(0),
packet loss: 0.000%, selected
    6: Seq_num(6 H3_T22 PoP2 standby), alive, sla(0x1), gid(0), cfg_order(1), local cost(0),
packet loss: 0.000%, selected
  Src address(1):
        10.0.0.0-10.255.255.255
  Dst address(1):
        0.0.0.0-255.255.255.255
```

<!-- page 1315 -->
Traffic matching service 1 selects H2_T22 as outgoing interface:

```
# diagnose sniffer packet any 'host 172.31.200.200' 4
interfaces=[any]
filters=[host 172.31.200.200]
3.755271 port4 in 10.0.3.2 -> 172.31.200.200: icmp: echo request
3.755377 H2_T22 out 10.0.3.2 -> 172.31.200.200: icmp: echo request
3.755708 H2_T22 in 172.31.200.200 -> 10.0.3.2: icmp: echo reply
3.755759 port4 out 172.31.200.200 -> 10.0.3.2: icmp: echo reply
4.754278 port4 in 10.0.3.2 -> 172.31.200.200: icmp: echo request
4.754352 H2_T22 out 10.0.3.2 -> 172.31.200.200: icmp: echo request
4.754572 H2_T22 in 172.31.200.200 -> 10.0.3.2: icmp: echo reply
4.754617 port4 out 172.31.200.200 -> 10.0.3.2: icmp: echo reply
```

**4.** Introduce some latency on H2_T22, then check the SD-WAN status on Spoke-1: On H2_T22, custom_profile = (weight 1 * packet-loss 1.190) + (weight 1 * latency 60.202) + (weight 1 * jitter 0.010) = 61.402, which is above the threshold of 60, so H2_T22 is out of SLA.

```
# diagnose sys sdwan
                      health-check
Health Check(Hubs):
Seq(1 H1_T11): state(alive), packet-loss(8.333%), latency(0.257), jitter(0.034), mos(4.400),
custom_profile(8.623), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997), sla_
map=0x1
Seq(2 H1_T22): state(alive), packet-loss(6.052%), latency(0.219), jitter(0.012), mos(4.401),
custom_profile(6.183), bandwidth-up(999999), bandwidth-dw(999999), bandwidth-bi(1999998), sla_
map=0x1
Seq(3 H2_T11): state(alive), packet-loss(5.271%), latency(0.214), jitter(0.012), mos(4.403),
custom_profile(3.797), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997), sla_
map=0x1
Seq(4 H2_T22): state(alive), packet-loss(1.190%), latency(60.202), jitter(0.010), mos(4.372),
custom_profile(61.402), bandwidth-up(999999), bandwidth-dw(999999), bandwidth-bi(1999998),
sla_map=0x0
Seq(5 H3_T11): state(alive), packet-loss(0.000%), latency(0.224), jitter(0.074), mos(4.404),
custom_profile(0.298), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997), sla_
map=0x1
Seq(6 H3_T22): state(alive), packet-loss(0.000%), latency(0.194), jitter(0.017), mos(4.404),
custom_profile(0.211), bandwidth-up(999999), bandwidth-dw(999999), bandwidth-bi(1999998), sla_
map=0x1
```

<!-- page 1316 -->
Zone PoP1 is preferred over zone PoP2 because the number of in-sla members in PoP1 is three, which is more than the configured `minimum-sla-meet-members`. In the preferred zone PoP1, H2_T11, H1_T22 and H1_T11 have the same highest SLA value (0x01) and cost (0). As a result, the members' quality based on packet-loss is considered and the member H2_T11 with lowest packet-loss is selected as the best outgoing interface.

```
# diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x14200 use-shortcut-sla use-shortcut
 Tie break: priority
 Shortcut priority: 2
  Gen(347), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(sla), link-cost-
factor(packet-loss), link-cost-threshold(1), sla-compare-order
  Service role: standalone
  Members(6):
    1: Seq_num(3 H2_T11 PoP1
                              active), alive, sla(0x1), gid(0), cfg_order(0), local cost(0),
packet loss: 5.000%, selected
    2: Seq_num(2 H1_T22 PoP1
                              active), alive, sla(0x1), gid(0), cfg_order(0), local cost(0),
packet loss: 6.000%, selected
    3: Seq_num(1 H1_T11 PoP1
                              active), alive, sla(0x1), gid(0), cfg_order(0), local cost(0),
packet loss: 8.000%, selected
    4: Seq_num(5 H3_T11 PoP2 standby), alive, sla(0x1), gid(0), cfg_order(1), local cost(0),
packet loss: 0.000%, selected
    5: Seq_num(6 H3_T22 PoP2 standby), alive, sla(0x1), gid(0), cfg_order(1), local cost(0),
packet loss: 0.000%, selected
    6: Seq_num(4 H2_T22 PoP1 standby), alive, sla(0x0), gid(0), cfg_order(0), local cost(0),
packet loss: 1.000%, selected
  Src address(1):
        10.0.0.0-10.255.255.255
  Dst address(1):
        0.0.0.0-255.255.255.255
```

Traffic matching service 1 selects H2_T11 as outgoing interface:

```
# diagnose sniffer packet any 'host 172.31.200.200' 4
interfaces=[any]
filters=[host 172.31.200.200]
2.235538 port4 in 10.0.3.2 -> 172.31.200.200: icmp: echo request
2.235629 H2_T11 out 10.0.3.2 -> 172.31.200.200: icmp: echo request
2.235955 H2_T11 in 172.31.200.200 -> 10.0.3.2: icmp: echo reply
2.235990 port4 out 172.31.200.200 -> 10.0.3.2: icmp: echo reply
3.234544 port4 in 10.0.3.2 -> 172.31.200.200: icmp: echo request
3.234570 H2_T11 out 10.0.3.2 -> 172.31.200.200: icmp: echo request
3.234776 H2_T11 in 172.31.200.200 -> 10.0.3.2: icmp: echo reply
3.234811 port4 out 172.31.200.200 -> 10.0.3.2: icmp: echo reply
```

**5.** Introduce some latency on H2_T11 and H1_T22, then check the SD-WAN status on Spoke-1: H2_T11, H1_T22, and H2_T22 are out of SLA becasue custom_profile on them are above the threshold of 60.

<!-- page 1317 -->

```
# diagnose sys sdwan
                      health-check
Health Check(Hubs):
Seq(1 H1_T11): state(alive), packet-loss(9.000%), latency(0.281), jitter(0.023), mos(4.400),
custom_profile(9.305), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997), sla_
map=0x1
Seq(2 H1_T22): state(alive), packet-loss(6.000%), latency(60.233), jitter(0.021), mos(4.369),
custom_profile(66.254), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997),
sla_map=0x0
Seq(3 H2_T11): state(alive), packet-loss(4.000%), latency(60.214), jitter(0.016), mos(4.371),
custom_profile(64.231), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997),
sla_map=0x0
Seq(4 H2_T22): state(alive), packet-loss(1.000%), latency(60.236), jitter(0.020), mos(4.372),
custom_profile(61.255), bandwidth-up(999999), bandwidth-dw(999999), bandwidth-bi(1999998),
sla_map=0x0
Seq(5 H3_T11): state(alive), packet-loss(0.000%), latency(0.217), jitter(0.015), mos(4.404),
custom_profile(0.232), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997), sla_
map=0x1
Seq(6 H3_T22): state(alive), packet-loss(0.000%), latency(0.223), jitter(0.028), mos(4.404),
custom_profile(0.251), bandwidth-up(999999), bandwidth-dw(999999), bandwidth-bi(1999998), sla_
map=0x1
```

Zone PoP2 is preferred over zone PoP1 because the number of in-sla members in zone PoP1 is one, which is less than the configured minimum-sla-meet-members. In the preferred zone PoP2, all members have the same SLA value (0x01), cost (0), and link quality (packet-loss 0.000%). As a result, the first member in cfg-order, H3_T11, is selected as the best outgoing interface.

```
# diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x14200 use-shortcut-sla use-shortcut
 Tie break: priority
 Shortcut priority: 2
  Gen(956), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(sla), link-cost-
factor(packet-loss), link-cost-threshold(1), sla-compare-order
  Service role: standalone
  Members(6):
    1: Seq_num(5 H3_T11 PoP2
                              active), alive, sla(0x1), gid(0), cfg_order(1), local cost(0),
packet loss: 0.000%, selected
    2: Seq_num(6 H3_T22 PoP2
                              active), alive, sla(0x1), gid(0), cfg_order(1), local cost(0),
packet loss: 0.000%, selected
    3: Seq_num(4 H2_T22 PoP1 standby), alive, sla(0x0), gid(0), cfg_order(0), local cost(0),
packet loss: 1.000%, selected
    4: Seq_num(3 H2_T11 PoP1 standby), alive, sla(0x0), gid(0), cfg_order(0), local cost(0),
packet loss: 4.000%, selected
    5: Seq_num(2 H1_T22 PoP1 standby), alive, sla(0x0), gid(0), cfg_order(0), local cost(0),
packet loss: 6.000%, selected
    6: Seq_num(1 H1_T11 PoP1 standby), alive, sla(0x0), gid(0), cfg_order(0), local cost(0),
packet loss: 9.000%, selected
  Src address(1):
        10.0.0.0-10.255.255.255
  Dst address(1):
        0.0.0.0-255.255.255.255
```

Traffic matching service 1 selects H3_T11 as outgoing interface:

<!-- page 1318 -->

```
# diagnose sniffer packet any 'host 172.31.200.200' 4
interfaces=[any]
filters=[host 172.31.200.200]
3.611593 port4 in 10.0.3.2 -> 172.31.200.200: icmp: echo request
3.611685 H3_T11 out 10.0.3.2 -> 172.31.200.200: icmp: echo request
3.611972 H3_T11 in 172.31.200.200 -> 10.0.3.2: icmp: echo reply
3.612009 port4 out 172.31.200.200 -> 10.0.3.2: icmp: echo reply
4.611686 port4 in 10.0.3.2 -> 172.31.200.200: icmp: echo request
4.611746 H3_T11 out 10.0.3.2 -> 172.31.200.200: icmp: echo request
4.611916 H3_T11 in 172.31.200.200 -> 10.0.3.2: icmp: echo reply
4.611948 port4 out 172.31.200.200 -> 10.0.3.2: icmp: echo reply
```

## SDN dynamic connector addresses in SD-WAN rules

SDN dynamic connector addresses can be used in SD-WAN rules. FortiGate supports both public (AWS, Azure, GCP, OCI, AliCloud) and private (Kubernetes, VMware ESXi and NSX, OpenStack, ACI, Nuage) SDN connectors.

The configuration procedure for all of the supported SDN connector types is the same. This example uses an Azure public SDN connector.

There are four steps to create and use an SDN connector address in an SD-WAN rule:

**1.** Configure the FortiGate IP address and network gateway so that it can reach the Internet. **2.** Create an Azure SDN connector. **3.** Create a firewall address to associate with the configured SDN connector. **4.** Use the firewall address in an SD-WAN service rule.

**To create an Azure SDN connector:**

**1.** Go to *Security Fabric > External Connectors*. **2.** Click *Create New*. **3.** In the *Public SDN* section, click *Microsoft Azure*. **4.** Enter the following:

| **Name** | azure1 |
|---|---|
| **Status** | Enabled |
| **Update Interval** | Use Default |
| **Server region** | Global |
| **Directory ID** | 942b80cd-1b14-42a1-8dcf-4b21dece61ba |
| **Application ID** | 14dbd5c5-307e-4ea4-8133-68738141feb1 |
| **Client secret** | xxxxxx |
| **Resource path** | disabled |

<!-- page 1319 -->

**5.** Click *OK*.

**To create a firewall address to associate with the configured SDN connector:**

**1.** Go to *Policy & Objects > Addresses* and select *Address*. **2.** Click *Create new*. **3.** Enter the following:

| **Name** | azure-address |
|---|---|
| **Type** | Dynamic |
| **Sub Type** | Fabric Connector Address |
| **SDN Connector** | azure1 |
| **Addresses to collect** | Private |
| **Filter** | SecurityGroup=edsouza-centos |
| **Interface** | Any |

**4.** Click *OK*.

**To use the firewall address in an SD-WAN service rule:**

**1.** Go to *Network > SD-WAN*, select the *SD-WAN Rules* tab, and click *Create New*. **2.** Set the *Name* to *Azure1*. **3.** For the *Destination Address* select *azure-address*. **4.** Configure the remaining settings as needed. See SD-WAN rules on page 1262 for details. **5.** Click *OK*.

### Diagnostics

Use the following CLI commands to check the status of and troubleshoot the connector.

<!-- page 1320 -->

**To see the status of the SDN connector:**

```
# diagnose sys sdn status
SDN Connector
                       Type
                                   Status
                                                  Updating
                                                                  Last update
-----------------------------------------------------------------------------------------
azure1
                       azure
                                   connected
                                                  no
                                                                  n/a
```

**To debug the SDN connector to resolve the firewall address:**

```
# diagnose debug application azd -1
    Debug messages will be on for 30 minutes.
    ...
    azd sdn connector azure1 start updating IP addresses
    azd checking firewall address object azure-address-1, vd 0
     IP address change, new list:
      10.18.0.4
      10.18.0.12
      ...
      ...
# diagnose sys sdwan service4
    Service(2): Address Mode(IPV4) flags=0x0
      TOS(0x0/0x0), Protocol(0: 1->65535), Mode(manual)
      Service role: standalone
      Member sub interface:
      Members:
        1: Seq_num(1), alive, selected
      Dst address:
            10.18.0.4 - 10.18.0.4
            10.18.0.12 - 10.18.0.12
             ... ...
             ... ...
             ... ...
```

## Application steering using SD-WAN rules

This topic covers how to use application steering in a topology with multiple WAN links. The following examples illustrate how to use different strategies to perform application steering to accommodate different business needs:

- Application matching on page 1321

- Static application steering with a manual strategy on page 1322

- Dynamic application steering with lowest cost and best quality strategies on page 1324

By default, individual applications and application groups cannot be selected in SD-WAN rules. To enable this functionality in the GUI, go to *System > Feature Visibility* and enable *Application Detection Based SD-WAN*. In the CLI, enter:

<!-- page 1321 -->

```
config system global
    set gui-app-detection-sdwan enable
end
```

For application based steering to work, application control must be enabled in a policy. See Application control on page 2755.

### Application matching

To apply application steering, SD-WAN service rules match traffic based on the applications that are in the application signature database. To view the signatures, go to *Security Profiles > Application Signatures* and select *Signature*.

On the first session that passes through, the IPS engine processes the traffic in the application layer to match it to a signature in the application signature database. The first session does not match any SD-WAN rules because the signature has not been recognized yet. When the IPS engine recognizes the application, it records the 3-tuple IP address, protocol, and port in the application control Internet Service ID list. To view the application and corresponding 3-tuple:

```
# diagnose sys sdwan internet-service-app-ctrl-list [app ID]
52.114.142.254
Microsoft.Teams(43541 4294837333): 52.114.142.254 6 443 Fri Jun 18 13:52:18 2021
```

The recognized application and 3-tuple stay in the application control list for future matches to occur. If there are no hits on the entry for eight hours, the entry is deleted.

For services with multiple IP addresses, traffic might not match the expected SD-WAN rule because the traffic is destined for an IP address that hat no previously been recognized by the FortiGate. The `diagnose sys sdwan internet-service-app-ctrl-list` command can be used to help troubleshoot such situations.

<!-- page 1322 -->

### Static application steering with a manual strategy

This example covers a typical usage scenario where the SD-WAN has two members: MPLS and DIA. DIA is primarily used for direct internet access to internet applications, such as Office365, Google applications, Amazon, and Dropbox. MPLS is primarily used for SIP, and works as a backup when DIA is not working.

This example configures all SIP traffic to use MPLS while all other traffic uses DIA. If DIA is not working, the traffic will use MPLS.

By default, individual applications and application groups cannot be selected in SD-WAN rules. To enable this functionality in the GUI, go to *System > Feature Visibility* and enable *Application Detection Based SD-WAN*. In the CLI, enter:

```
config system global
    set gui-app-detection-sdwan enable
end
```

**To configure an SD-WAN rule to use SIP and DIA in the GUI:**

**1.** Add port1 (DIA) and port2 (MPLS) as SD-WAN members, and configure a static route. See Underlay on page 1167 for details. **2.** Create a firewall policy with an *Application Control* profile configured. See Security on page 1169 for details. **3.** Go to *Network > SD-WAN*, select the *SD-WAN Rules* tab, and click *Create New*. **4.** Enter a name for the rule, such as *SIP*. **5.** Click the *Application* field and select the applicable SIP applications from the *Select Entries* panel. **6.** Under *Outgoing Interfaces*, select *Manual*. **7.** For *Interface preference*, select *MPLS*. **8.** Click *OK*. **9.** Click *Create New* to create another rule. **10.** Enter a name for the rule, such as *Internet*. **11.** Click the *Address* field and select *all* from the panel. **12.** Under *Outgoing Interfaces*, select *Manual*. **13.** For *Interface preference*, select *DIA*. **14.** Click *OK*.

<!-- page 1323 -->

**To configure the firewall policy using the CLI:**

```
config firewall policy
    edit 1
        set name "1"
        set srcintf "dmz"
        set dstintf "virtual-wan-link"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set fsso disable
        set application-list "default"
        set ssl-ssh-profile "certificate-inspection"
        set nat enable
    next
end
```

**To configure an SD-WAN rule to use SIP and DIA using the CLI:**

```
config system sdwan
    set status enable
    config members
        edit 1
            set interface "MPLS"
        next
        edit 2
            set interface "DIA"
        next
    end
    config service
        edit 1
            set name "SIP"
            set internet-service enable
            set internet-service-app-ctrl 34640 152305677 38938 26180 26179 30251
            set priority-members 2
        next
        edit 2
            set name "Internet"
            set dst "all"
            set priority-members 1
        next
    end
end
```

All SIP traffic uses MPLS. All other traffic goes to DIA. If DIA is broken, the traffic uses MPLS. If you use VPN instead of MPLS to run SIP traffic, you must configure a VPN interface, for example vpn1, and then replace member 1 from MPLS to vpn1 for SD-WAN member.

<!-- page 1324 -->

If no SD-WAN zone is specified, members are added to the default *virtual-wan-link* zone.

**To use the diagnose command to check performance SLA status using the CLI:**

```
# diagnose sys sdwan service4 1
Service(1): Address Mode(IPV4) flags=0x0
TOS(0x0/0x0), Protocol(0: 1->65535), Mode(manual)
Members:<<BR>>
1: Seq_num(1), alive, selected
Internet Service: SIP(4294836224 34640) SIP.Method(4294836225 152305677) SIP.Via.NAT(4294836226
38938) SIP_Media.Type.Application(4294836227 26180) SIP_Message(4294836228 26179) SIP_Voice
(4294836229 30251)
# diagnose sys sdwan service4 2
Service(2): Address Mode(IPV4) flags=0x0
TOS(0x0/0x0), Protocol(0: 1->65535), Mode(manual)
Members:<<BR>>
1: Seq_num(2), alive, selected
Dst address: 0.0.0.0-255.255.255.255
# diagnose sys sdwan internet-service-app-ctrl-list
Ctrl application(SIP 34640):Internet Service ID(4294836224)
Ctrl application(SIP.Method 152305677):Internet Service ID(4294836225)
Ctrl application(SIP.Via.NAT 38938):Internet Service ID(4294836226)
Ctrl application(SIP_Media.Type.Application 26180):Internet Service ID(4294836227)
Ctrl application(SIP_Message 26179):Internet Service ID(4294836228)
Ctrl application(SIP_Voice 30251):Internet Service ID(4294836229)
```

### Dynamic application steering with lowest cost and best quality strategies

In this example, the SD-WAN has three members: two ISPs (DIA_1 and DIA_2) that are used for access to internet applications, and an MPLS link that is used exclusively as a backup for business critical applications.

<!-- page 1325 -->

Business applications, such as Office365, Google, Dropbox, and SIP, use the *Lowest Cost (SLA)* strategy to provide application steering, and traffic falls back to MPLS only if both ISP1 and ISP2 are down. Non-business applications, such as Facebook and Youtube, use the *Best Quality* strategy to choose between the ISPs.

By default, individual applications and application groups cannot be selected in SD-WAN rules. To enable this functionality in the GUI, go to *System > Feature Visibility* and enable *Application Detection Based SD-WAN*. In the CLI, enter:

```
config system global
    set gui-app-detection-sdwan enable
end
```

**To configure the SD-WAN members, static route, and firewall policy in the GUI:**

**1.** Add port1 (DIA_1), port2 (DIA_2), and port3 (MPLS) as SD-WAN members. Set the cost of DIA_1 and DIA_2 to *0*, and MPLS to *20*. See Underlay on page 1167 for details. **2.** Configure a static route. See Routing on page 1168 for details. **3.** Create a firewall policy to allow traffic out on SD-WAN, with an *Application Control* profile configured. See Security on page 1169 for details.

**To configure the SD-WAN rule and performance SLA checks for business critical application in the GUI:**

**1.** Go to *Network > SD-WAN*, select the *SD-WAN Rules* tab, and click *Create New*. **2.** Set the name to *BusinessCriticalApps*. This rule will steer your business critical traffic to the appropriate link based on the *Lowest Cost (SLA)*. **3.** Set *Source address* to *all*. **4.** Under *Destination*, set *Application* to your required applications. In this example: *Microsoft.Office.365*, *Microsoft.Office.Online*, *Google.Docs*, *Dropbox*, and *SIP*. **5.** Under *Outgoing Interfaces*, select *Lowest Cost (SLA)*. The lowest cost is defined in the SD-WAN member interface settings (see Underlay on page 1167). The lowest possible cost is *0*, which represents the most preferred link. In this example, DIA_1 and DIA_2 both have a cost of *0*, while MPLS has a cost of *20* because it is used for backup. **6.** In *Interface preference*, add the interfaces in order of preference when the cost of the links is tied. In this example, DIA_1, DIA_2, then MPLS. MPLS will always be chosen last, because it has the highest cost. DIA_1 and DIA_2 have the same cost, so an interface is selected based on their order in the *Interface preference* list. **7.** Set *Required SLA target* to ensure that only links that pass your SLA target are chosen in this SD-WAN rule:

<!-- page 1326 -->

**a.** Click in the *Required SLA target* field. **b.** In the *Select Entries* pane, click *Create*. The *New Performace SLA* pane opens. **c.** Set *Name* to *BusinessCriticalApps_HC*. This health check is used for business critical applications in your SD-WAN rule. **d.** Leave *Protocol* set to *Ping*, and add up to two servers, such as *office.com* and *google.com*. **e.** Set *Participants* to *Specify*, and add all three interfaces: DIA_1, DIA_2, and MPLS. **f.** Enable *SLA Target*. The attributes in your target determine the quality of your link. The SLA target of each link is compared when determining which link to use based on the lowest cost. Links that meet the SLA target are preferred over links that fail, and move to the next step of selection based on cost. If no links meet the SLA target, then they all move to the next step. In this example, disable *Latency threshold* and *Jitter threshold*, and set *Packet loss threshold* to *1*. **g.** Click *OK*. **h.** Select the new performance SLA to set it as the *Required SLA target*. When multiple SLA targets are added, you can choose which target to use in the SD-WAN rule.

**8.** Click *OK* to create the SD-WAN rule.

<!-- page 1327 -->

**To configure the SD-WAN rule and performance SLA checks for non-business critical application in the GUI:**

**1.** Go to *Network > SD-WAN*, select the *SD-WAN Rules* tab, and click *Create New*. **2.** Set the name to *NonBusinessCriticalApps*. This rule will steer your non-business critical traffic to the appropriate link based on the *Best Quality*. No SLA target must be met, as the best link is selected based on the configured quality criteria and interface preference order. **3.** Set *Source address* to *all*. **4.** Under *Destination*, set *Application* to your required applications. In this example: *Facebook*, and *Youtube*. **5.** Under *Outgoing Interfaces*, select *Best Quality*. **6.** In *Interface preference*, add the interfaces in order of preference. By default, a more preferred link has an advantage of 10% over a less preferred link. For example, when latency is used, the preferred link’s calculated latency = real latency / (1+10%).

The preferred link advantage can be customized in the CLI when the mode is `priority` (*Best* *Quality*) or `auto`:

```
config system sdwan
    config service
        edit <id>
            set link-cost-threshold <integer>
        next
    end
end
```

**7.** Create and apply a new performance SLA profile: **a.** Click in the *Measured SLA* field. **b.** In the drop-down list, click *Create*. The *New Performace SLA* pane opens. **c.** Set *Name* to *NonBusinessCritical_HC*. This health check is used for non-business critical applications in your SD-WAN rule. **d.** Leave *Protocol* set to *Ping*, and add up to two servers, such as *youtube.com* and *facebook.com*. **e.** Set *Participants* to *Specify*, and add the DIA_1 and DIA_2 interfaces. In this example, MPLS is not used for non-business critical applications. **f.** Leave *SLA Target* disabled. **g.** Click *OK*. **h.** Select the new performance SLA from the list to set it as the *Measured SLA*. **8.** Set *Quality criteria* as required. In this example, *Latency* is selected. For bandwidth related criteria, such as *Downstream*, *Upstream*, and *Bandwidth* (bi-directional), the selection is based on available bandwidth. An estimated bandwidth should be configured on the interface to provide a baseline, maximum available bandwidth.

<!-- page 1328 -->

**9.** Click *OK* to create the SD-WAN rule.

**To configure the SD-WAN members, static route, and firewall policy in the CLI:**

**1.** Configure the interfaces:

```
config system interface
    edit "port1"
        set ip <class_ip&net_netmask>
        set alias "DIA_1"
        set role wan
    next
    edit "port2"
        set ip <class_ip&net_netmask>
        set alias "DIA_2"
        set role wan
    next
    edit "port3"
        set ip <class_ip&net_netmask>
        set alias "MPLS"
        set role wan
    next
end
```

**2.** Configure the SD-WAN members:

<!-- page 1329 -->

```
config system sdwan
    set status enable
    config members
        edit 1
            set interface "port1"
            set gateway 172.16.20.2
        next
        edit 2
            set interface "port2"
            set gateway 172.17.80.2
        next
        edit 3
            set interface "port3"
            set gateway 10.100.20.2
            set cost 20
        next
    end
end
```

If no SD-WAN zone is specified, members are added to the default *virtual-wan-link* zone.

**3.** Configure a static route. See Routing on page 1168 for details. **4.** Create a firewall policy to allow traffic out on SD-WAN, with an *Application Control* profile configured. See Security on page 1169 for details.

**To configure the SD-WAN rule and performance SLA checks for business critical application in the CLI:**

**1.** Configure the *BusinessCriticalApps_HC* health-check:

```
config system sdwan
    config health-check
        edit "BusinessCriticalApps_HC"
            set server "office.com" "google.com"
            set members 1 2 3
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

**2.** Configure the *BusinessCriticalApps* service to use *Lowest Cost (SLA)*:

```
config system sdwan
    config service
        edit 1
            set name "BusinessCriticalApps"
            set mode sla
            set src "all"
            set internet-service enable
            set internet-service-app-ctrl 17459 16541 33182 16177 34640
            config sla
                edit "BusinessCriticalApps_HC"
                    set id 1
                next
            end
            set priority-members 1 2 3
        next
    end
end
```

<!-- page 1330 -->
**To configure the SD-WAN rule and performance SLA checks for non-business critical application in the CLI:**

**1.** Configure the *nonBusinessCriticalApps_HC* health-check:

```
config system sdwan
    config health-check
        edit "NonBusinessCriticalApps_HC"
            set server "youtube.com" "facebook.com"
            set members 1 2
        next
    end
end
```

**2.** Configure the *NonBusinessCriticalApps* service to use *Lowest Cost (SLA)*:

```
config system sdwan
    config service
        edit 4
            set name "NonBusinessCriticalApps"
            set mode priority
            set src "all"
            set internet-service enable
            set internet-service-app-ctrl 15832 31077
            set health-check "NonBusinessCriticalApps_HC"
            set priority-members 1 2
        next
    end
end
```

### Verification

Check the following GUI pages, and run the following CLI commands to confirm that your traffic is being steered by the SD-WAN rules.

<!-- page 1331 -->

**Health checks**

**To verify the status of each of the health checks in the GUI:**

**1.** Go to *Network > SD-WAN*, select the *Performance SLAs* tab, and select each of the health checks from the list.

**To verify the status of each of the health checks in the CLI:**

```
# diagnose sys sdwan health-check
Health Check(BusinessCritical_HC):
Seq(1 port1): state(alive), packet-loss(0.000%) latency(12.884), jitter(0.919) sla_map=0x1
Seq(2 port2): state(alive), packet-loss(0.000%) latency(13.018), jitter(0.723) sla_map=0x1
Seq(3 port3): state(alive), packet-loss(0.000%) latency(13.018), jitter(0.923) sla_map=0x1
Health Check(NonBusinessCritical_HC):
Seq(1 port1): state(alive), packet-loss(0.000%) latency(6.888), jitter(0.953) sla_map=0x0
Seq(2 port2): state(alive), packet-loss(0.000%) latency(6.805), jitter(0.830) sla_map=0x0
```

<!-- page 1332 -->
**Rule members and hit count**

**To verify the active members and hit count of the SD-WAN rule in the GUI:**

**1.** Go to *Network > SD-WAN* and select the *SD-WAN Rules* tab.

The interface that is currently selected by the rule has a checkmark next to its name in the *Members* column. Hover the cursor over the checkmark to open a tooltip that gives the reason why that member is selected. If multiple members are selected, only the highest ranked member is highlighted (unless the mode is *Maximize Bandwidth (SLA)*).

**To verify the active members and hit count of the SD-WAN rule in the CLI:**

```
# diagnose sys sdwan service4
Service(3): Address Mode(IPV4) flags=0x0
  Gen(13), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(sla), sla-compare-order
  Members:
    1: Seq_num(1 port1), alive, sla(0x1), cfg_order(0), cost(0), selected
    2: Seq_num(2 port2), alive, sla(0x1), cfg_order(1), cost(0), selected
    3: Seq_num(3 port3), alive, sla(0x1), cfg_order(2), cost(20), selected
  Internet Service: Dropbox(4294836727,0,0,0 17459) Google.Docs(4294836992,0,0,0 16541)
Microsoft.Office.365(4294837472,0,0,0 33182) Microsoft.Office.Online(4294837475,0,0,0 16177) SIP
(4294837918,0,0,0 34640)
  Src address:
       0.0.0.0-255.255.255.255
Service(4): Address Mode(IPV4) flags=0x0
  Gen(211), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(priority), link-cost-factor(latency), link-
cost-threshold(10), health-check(NonBusinessCritical_HC)
  Members:
    1: Seq_num(1 port1), alive, latency: 5.712, selected
    2: Seq_num(2 port2), alive, latency: 5.511, selected
  Internet Service: Facebook(4294836806,0,0,0 15832) YouTube(4294838537,0,0,0 31077)
  Src address:
       0.0.0.0-255.255.255.255
```

<!-- page 1333 -->
**Applications and sessions**

**To verify sessions in FortiView:**

**1.** Go to a dashboard and add the *FortiView Cloud Applications* widget sorted by bytes. See Cloud application view on page 220 for details. **2.** Drill down on an application, such as *YouTube*, then select the *Sessions* tab.

**To verify applications identified by Application Control in SD-WAN:**

```
# diagnose sys sdwan internet-service-app-ctrl-list
Steam(16518 4294838108): 23.6.148.10 6 443 Thu Apr 15 08:51:54 2021
Netflix(18155 4294837589): 54.160.93.182 6 443 Thu Apr 15 09:13:25 2021
Netflix(18155 4294837589): 54.237.226.164 6 443 Thu Apr 15 10:04:37 2021
Minecraft(27922 4294837491): 65.8.232.41 6 443 Thu Apr 15 09:12:19 2021
Minecraft(27922 4294837491): 65.8.232.46 6 443 Thu Apr 15 09:02:07 2021
Minecraft(27922 4294837491): 99.84.244.51 6 443 Thu Apr 15 10:23:57 2021
Minecraft(27922 4294837491): 99.84.244.63 6 443 Thu Apr 15 10:03:30 2021
YouTube(31077 4294838537): 74.125.69.93 6 443 Thu Apr 15 08:52:59 2021
YouTube(31077 4294838537): 108.177.112.136 6 443 Thu Apr 15 09:33:53 2021
YouTube(31077 4294838537): 142.250.1.93 6 443 Thu Apr 15 10:35:13 2021
...
```

## DSCP tag-based traffic steering in SD-WAN

Differentiated Services Code Point (DSCP) tags can be used to categorize traffic for quality of service (QoS). SD-WAN traffic steering on an edge device can be provided based on the DSCP tags.

This section provides an example of using DSCP tag-based traffic steering using secure SD-WAN. Traffic from the customer service and marketing departments at a headquarters are marked with separate DSCP tags by the core switch and passed to the edge FortiGate. The edge FortiGate reads the tags, then steers traffic to the preferred interfaces based on the defined SD-WAN rules.

<!-- page 1334 -->

VoIP and social media traffic are steered. VoIP traffic from the customer service department is more important than social media traffic. The edge FortiGate identifies the tagged traffic based on SD-WAN rules then steers the traffic:

- VoIP traffic is marked with DSCP tag 011100 and steered to the VPN overlay with the lowest jitter, to provide the best quality voice communication with the remote PBX server.

- Social media traffic is marked with the DSCP tag 001100 and steered to the internet connection with the lowest cost.

The following is assumed to be already configured:

- Two IPsec tunnels (IPsec VPN on page 3144):

- Branch-HQ-A on Internet_A (port 1)

- Branch-HQ-B on Internet_B (port 5)

- Four SD-WAN members in two zones (Underlay on page 1167):

- Overlay zone includes members Branch-HQ-A and Branch-HQ-B

- virtual-wan-link zone includes members Internet_A and Internet_B Internet_A has a cost of 0 and Internet_B has a cost of 10. When using the lowest cost strategy, Internet_A will be preferred. Both members are participants in the Default_DNS performance SLA.

- A static route that points to the SD-WAN interface (Routing on page 1168).

- Two firewall policies:

| Name | SD-WAN-OUT | Overlay-OUT |
|---|---|---|

<!-- page 1335 -->

| From | port3 | port3 |
|---|---|---|
| To | virtual-wan-link | Overlay |
| Source | all | all |
| Destination | all | all |
| Schedule | always | always |
| Service | all | all |
| Action | Accept | Accept |
| NAT | enabled | enabled |

After the topology is configured, you can proceed with the configuration of the edge FortiGate:

- Configuring SD-WAN rules on page 1335

- Results on page 1337

### Configuring SD-WAN rules

Configure SD-WAN rules to govern the steering of DSCP tag-based traffic to the appropriate interfaces. Traffic is steered based on the criteria that are configured in the SD-WAN rules.

In this example, three SD-WAN rules are configured to govern DSCP tagged traffic:

- *VoIP-Steer* for VoIP traffic.

- *Facebook-DSCP-steer* for Social media traffic.

- *All-traffic* for all of the Other web traffic.

After configuring the rules, go to *Network > SD-WAN* and select the *SD-WAN Rules* tab to check the rules.

### VoIP traffic

VoIP traffic is steered to the *Overlay* zone.

DSCP values are usually 6-bit binary numbers that are padded with zeros at the end. VoIP traffic with DSCP tag 011100 will become 01110000. This 8-bit binary number is represented in its hexadecimal form, 0x70, as the type of service bit pattern (`tos`) value. The type of service evaluated bits (`tos-mask`) hexadecimal value of 0xf0 (11110000 in binary) is used to check the four most significant bits in the `tos` value. The four most significant bits of the `tos` (0111) are used to match the first four bits of the DSCP tag. Only the non-zero bit positions in the `tos-mask` are used for comparison; the zero bit positions are ignored.

The *Best quality* (`priority` mode) strategy is used to select the preferred interface, with the *Quality criteria* (`link-cost-members`) set to *Jitter*. The interface with the lowest amount of jitter is selected. For more information about configuring SD-WAN rules with the *Best Quality* strategy, see Best quality strategy on page 1285.

**To configure the rule for DSCP tagged VoIP traffic using the CLI:**

```
config sys sdwan
    config service
        edit 5
            set name "VoIP-Steer"
            set mode priority
            set tos 0x70
            set tos-mask 0xf0
            set dst "all"
            set health-check "Default_DNS"
            set link-cost-factor jitter
            set priority-members 4 3
        next
    end
end
```

<!-- page 1336 -->
### Social media traffic

Social media traffic is steered to the *virtual-wan-link* zone.

DSCP values are usually 6-bit binary numbers that are padded with zeros at the end. Social media traffic traffic with DSCP tag 001100 will become 00110000. This 8-bit binary number is represented in its hexadecimal form, 0x30, as the `tos` value. The `tos-mask` hexadecimal value of 0xf0 (11110000 in binary) is used to check the four most significant bits in the tos value. The four most significant bits of the `tos` (0011) are used to match the first four bits of the DSCP tag. Only the non-zero bit positions in the `tos-mask` are used for comparison; the zero bit positions are ignored.

The *Manual* (`manual` mode) strategy is used to select the preferred interface. Internet_B (port5, priority member 2) is set as the preferred interface to steer all social media traffic to. For more information about configuring SD-WAN rules with the manual strategy, see Manual strategy on page 1282.

**To configure SD-WAN rule for DSCP tagged social media traffic using the CLI:**

```
config system sdwan
    config service
        edit 3
            set name "Facebook-DSCP-steer"
            set mode manual
            set tos 0x30
            set tos-mask 0xf0
            set dst "all"
            set priority-members 2 1
        next
    end
end
```

### Other web traffic

Other web traffic is steered to the *virtual-wan-link* zone.

The *Lowest Cost (SLA)* strategy (`sla` mode) is used to select the preferred interface. The interface that meets the defined SLA targets (*Default_DNS* in this case) is selected. If there is a tie, the interface with the lowest cost is selected, Internet_A (port1) in this case.

<!-- page 1337 -->

For more information about configuring SD-WAN rules with the *Lowest Cost (SLA)* strategy, see Lowest cost (SLA) strategy on page 1289.

**To configure SD-WAN rule for all other web traffic using the CLI:**

```
config system sdwan
    config service
        edit 2
            set name "All-traffic"
            set mode sla
            set dst "all"
            config sla
                edit "Default_DNS"
                    set id 1
                next
            end
            set priority-members 1 2
        next
    end
end
```

### Results

These sections show the function of SD-WAN with respect to DSCP tagged traffic steering, and can help confirm that it is running as expected:

- Verifying the DSCP tagged traffic on FortiGate on page 1337

- Verifying the service rules on page 1338

- Verifying traffic steering on the SD-WAN rules on page 1339

- Verifying that steered traffic is leaving from the expected interface on page 1339

### Verifying the DSCP tagged traffic on FortiGate

Packet sniffing is used to verify the incoming DSCP tagged traffic. See Using the FortiOS built-in packet sniffer for more information.

Wireshark is used to verify that VoIP traffic is tagged with the expected DSCP tag, 0x70 or 0x30.

**VoIP traffic marked with DSCP tag 0x70:**

```
# diagnose sniffer packet any '(ip and ip[1] & 0xfc == 0x70)' 6 0 l
```

<!-- page 1338 -->
**Web traffic marked with DSCP tag 0x30:**

```
# diagnose sniffer packet any '(ip and ip[1] & 0xfc == 0x30)' 6 0 l
```

### Verifying the service rules

**To check that the expected DSCP tags and corresponding interfaces are used by the SD-WAN rules to steer traffic:**

```
# diagnose sys sdwan service4
Service(5): Address Mode(IPV4) flags=0x0
    Gen(1), TOS(<b>0x70</b>/0xf0), Protocol(0: 1-&gt;65535), Mode(manual)
    Members:
        1: Seq_num(4 <b>Branch-HQ-B</b>), alive, selected
    Dst address:
            0.0.0.0-255.255.255.255
Service(3): Address Mode(IPV4) flags=0x0
    Gen(1), TOS(<b>0x30</b>/0xf0), Protocol(0: 1-&gt;65535), Mode(manual)
    Members:
        1: Seq_num(2 <b>port5</b>), alive, selected
    Dst address:
            0.0.0.0-255.255.255.255
Service(2): Address Mode(IPV4) flags=0x0
    Gen(1), TOS(<b>0x0</b>/0x0), Protocol(0: 1-&gt;65535), Mode(sla), sla-compare-order
    Members:
        1: Seq_num(1 <b>port1</b>), alive, sla(0x1), cfg_order(0), cost(0), selected
        2: Seq_num(2 <b>port5</b>), alive, sla(0x1), cfg_order(1), cost(10), selected
    Dst address:
            0.0.0.0-255.255.255.255
```

<!-- page 1339 -->
### Verifying traffic steering on the SD-WAN rules

Go to *Network > SD-WAN* and select the *SD-WAN Rules* tab to check the *Hit Count* on the SD-WAN interfaces.

### Verifying that steered traffic is leaving from the expected interface

To confirm that web traffic (port 443) flows through the correct underlay interface members, and VoIP traffic flows through the correct overlay interface members, go to *Dashboard > FortiView Policies* and double click on the policy name.

Web traffic is expected to leave on *Interface_A (port1)* or *Interface_B (port5)*:

<!-- page 1340 -->

VoIP traffic is expected to leave on the preferred *VPN_B_Tunnel (Branch-HQ-B)* interface:

## ECMP support for the longest match in SD-WAN rule matching

The longest match SD-WAN rule can match ECMP best routes. The rule will select the egress ports on ECMP specific routes, and not the less specific routes, to transport traffic.

The service mode determines which egress port on the ECMP specific routes is selected to forward traffic:

- Manual (`manual`): The first configured alive port is selected.

- Best Quality (`priority`): The best quality port is selected.

- Lowest Cost (`sla`): The first configured or lower cost port in SLA is selected.

### Example

By default, SD-WAN selects the outgoing interface from all of the links that have valid routes to the destination. In some cases, it is required that only the links that have the best (or longest match) routes (single or ECMP) to

<!-- page 1341 -->

the destination are considered.

In this example, four SD-WAN members in two zones are configured. The remote PC (PC_2 - 10.1.100.22) is accessible on port15 and port16, even though there are valid routes for all of the SD-WAN members. A single SD-WAN service rule is configured that allows traffic to balanced between all four of the members, but only chooses between port15 and port16 for the specific 10.1.100.22 address.

A performance SLA health check is configured to monitor 10.1.100.2. An SD-WAN service rule in Lowest Cost (SLA) mode is configured to select the best interface to steer the traffic. In the rule, the method of selecting a member if more than one meets the SLA (`tie-break`) is configured to select members that meet the SLA and match the longest prefix in the routing table (`fib-best-match`). If there are multiple ECMP routes with the same destination, the FortiGate will take the longest (or best) match in the routing table, and choose from those interface members.

**To configure the SD-WAN:**

```
config system sdwan
    config zone
        edit "virtual-wan-link"
        next
        edit "z1"
        next
    end
    config members
        edit 1
            set interface "port1"
            set gateway 172.16.200.2
        next
        edit 2
            set interface "dmz"
            set gateway 172.16.208.2
        next
        edit 3
            set interface "port15"
            set zone "z1"
            set gateway 172.16.209.2
        next
        edit 4
            set interface "port16"
            set zone "z1"
            set gateway 172.16.210.2
        next
    end
    config health-check
        edit "1"
            set server "10.1.100.2"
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
            set priority-members 1 2 3 4
            set tie-break fib-best-match
        next
    end
end
```

<!-- page 1342 -->
**To check the results:**

**1.** The debug shows the SD-WAN service rule. All of the members meet SLA, and because no specific costs are attached to the members, the egress interface is selected based on the interface priority order that is configured in the rule:

```
FGT_A (root) # diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x200 use-shortcut-sla
  Gen(4), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(sla), sla-compare-order
  Members(4):
    1: Seq_num(1 port1), alive, sla(0x1), gid(0), cfg_order(0), cost(0), selected
    2: Seq_num(2 dmz), alive, sla(0x1), gid(0), cfg_order(1), cost(0), selected
    3: Seq_num(3 port15), alive, sla(0x1), gid(0), cfg_order(2), cost(0), selected
    4: Seq_num(4 port16), alive, sla(0x1), gid(0), cfg_order(3), cost(0), selected
  Src address(1):
        172.16.205.0-172.16.205.255
  Dst address(1):
        0.0.0.0-255.255.255.255
```

**2.** The routing table shows that there are ECMP default routes on all of the members, and ECMP specific (or best) routes only on port15 and port16:

```
FGT_A (root) # get router info routing-table static
Routing table for VRF=0
S*
        0.0.0.0/0 [1/0] via 172.16.200.2, port1
                         [1/0] via 172.16.208.2, dmz
                         [1/0] via 172.16.209.2, port15
                         [1/0] via 172.16.210.2, port16
S
        10.1.100.22/32 [10/0] via 172.16.209.2, port15
                                  [10/0] via 172.16.210.2, port16
```

<!-- page 1343 -->
Because `tie-break` is set to `fib-best-match`, the first configured member from port15 and port16 is selected to forward traffic to PC_2. For all other traffic, the first configured member from all four of the interfaces is selected to forward traffic. **3.** On PC-1, generate traffic to PC-2:

```
ping 10.1.100.22
```

**4.** On FGT_A, sniff for traffic sent to PC_2:

```
# diagnose sniffer packet any 'host 10.1.100.22' 4
interfaces=[any]
filters=[host 10.1.100.22]
2.831299 port5 in 172.16.205.11 -> 10.1.100.22: icmp: echo request
2.831400 port15 out 172.16.205.11 -> 10.1.100.22: icmp: echo request
```

Traffic is leaving on port15, the first configured member from port15 and port16.

## Override quality comparisons in SD-WAN longest match rule matching

In SD-WAN rules, the longest match routes will override the quality comparisons when all of the specific routes are out of SLA.

With this feature in an SD-WAN rule:

- Lowest Cost (`sla`): Even though all of the egress ports on specific routes (longest matched routes) are out of SLA, the SD-WAN rule still selects the first configured or lower-cost port from the egress ports to forward traffic.

- Best Quality (`priority`): Even though the egress ports on specific routes (longest matched routes) have worse quality that all other ports on less specific routes, the SD-WAN rule still selects the best quality port from the ports on specific routes to forward traffic.

This features avoids a situation where, if the members on specific routes (longest matched routes) are out of SLA or have worse quality, the traffic might be forwarded to the wrong members in SLA (higher quality) on the default or aggregate routes.

### Example

<!-- page 1344 -->

In this example, four SD-WAN members in two zones are configured. The remote PC (PC_2 - 10.1.100.22) is accessible on port15 and port16, even though there are valid routes for all of the SD-WAN members. A single SD-WAN service rule is configured that allows traffic to balanced between all four of the members, but only chooses between port15 and port16 for the specific 10.1.100.22 address. If neither port15 nor port16 meet the SLAs, traffic will be forwarded on one of these interfaces, instead of on port1 or dmz.

A performance SLA health check is configured to monitor 10.1.100.2. An SD-WAN service rule in Lowest Cost (SLA) mode is configured to select the best interface to steer the traffic. In the rule, the method of selecting a member if more than one meets the SLA (`tie-break`) is configured to select members that meet the SLA and match the longest prefix in the routing table (`fib-best-match`). If there are multiple ECMP routes with the same destination, the FortiGate will take the longest (or best) match in the routing table, and choose from those interface members.

**To configure the SD-WAN:**

```
config system sdwan
    config zone
        edit "virtual-wan-link"
        next
        edit "z1"
        next
    end
    config members
        edit 1
            set interface "port1"
            set gateway 172.16.200.2
        next
        edit 2
            set interface "dmz"
            set gateway 172.16.208.2
        next
        edit 3
            set interface "port15"
            set zone "z1"
            set gateway 172.16.209.2
        next
        edit 4
            set interface "port16"
            set zone "z1"
            set gateway 172.16.210.2
        next
    end
    config health-check
        edit "1"
            set server "10.1.100.2"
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
            set priority-members 1 2 3 4
            set tie-break fib-best-match
        next
    end
end
```

<!-- page 1345 -->
**To check the results:**

**1.** The debug shows the SD-WAN service rule. Both port15 and port16 are up, but out of SLA:

```
FGT_A (root) # diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x200 use-shortcut-sla
  Gen(3), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(sla), sla-compare-order
  Members(4):
    1: Seq_num(1 port1), alive, sla(0x1), gid(0), cfg_order(0), cost(0), selected
    2: Seq_num(2 dmz), alive, sla(0x1), gid(0), cfg_order(1), cost(0), selected
    3: Seq_num(3 port15), alive, sla(0x0), gid(0), cfg_order(2), cost(0), selected
    4: Seq_num(4 port16), alive, sla(0x0), gid(0), cfg_order(3), cost(0), selected
  Src address(1):
        172.16.205.0-172.16.205.255
  Dst address(1):
        0.0.0.0-255.255.255.255
```

**2.** The routing table shows that there are ECMP default routes on all of the members, and ECMP specific (or best) routes only on port15 and port16:

```
FGT_A (root) # get router info routing-table static
Routing table for VRF=0
S*
        0.0.0.0/0 [1/0] via 172.16.200.2, port1
                         [1/0] via 172.16.208.2, dmz
                         [1/0] via 172.16.209.2, port15
                         [1/0] via 172.16.210.2, port16
S
        10.1.100.22/32 [10/0] via 172.16.209.2, port15
                                  [10/0] via 172.16.210.2, port16
```

Because `tie-break` is set to `fib-best-match`, even though both port15 and port16 are out of SLA, the first configured member of the two (port15) is selected to forward traffic to PC_2. For all other traffic, the first configured member from all of the interfaces that are in SLA is selected to forward traffic (port1). **3.** On PC-1, generate traffic to PC-2:

<!-- page 1346 -->

```
ping 10.1.100.22
```

**4.** On FGT_A, sniff for traffic sent to PC_2:

```
# diagnose sniffer packet any 'host 10.1.100.22' 4
interfaces=[any]
filters=[host 10.1.100.22]
2.831299 port5 in 172.16.205.11 -> 10.1.100.22: icmp: echo request
2.831400 port15 out 172.16.205.11 -> 10.1.100.22: icmp: echo request
```

Traffic is leaving on port15, the first configured member from port15 and port16, even though both are out of SLA.

## Internet service and application control steering

An application, application group, or application category can be selected as an SD-WAN service rule destination criterion for IPv4 and IPv6 address modes.

To configure from the CLI:

```
config system sdwan
    config service
        edit <id>
            set internet-service enable
            set internet-service-app-ctrl <app id> [app id]
            set internet-service-app-ctrl-group <app group> [app group]
            set internet-service-app-ctrl-category <category id> [category id]
        next
    end
end
```

To configure for IPv6 addressing mode from the CLI, enable `addr-mode ipv6`:

```
config system sdwan
    config service
        edit <id>
            set addr-mode ipv6
        next
    end
end
```

To view the detected application category details based on category ID, use `diagnose sys sdwan internet-service-app-ctrl-list cat-id <cat-id>`.

This topic includes a GUI and CLI Example for application category on page 1347 and a CLI Example for IPv6 on page 1351.

<!-- page 1347 -->

### Example for application category

In this example, traffic steering is applied to traffic detected as video/audio (category ID 5) or email (category ID 21) and applies the lowest cost (SLA) strategy to this traffic. When costs are tied, the priority goes to member 1, dmz.

**To configure application categories as an SD-WAN rule destination in the GUI:**

**1.** Enable the feature visibility: **a.** Go to *System > Feature Visibility*. **b.** Go to *Network > SD-WAN Interface*, and enable *Application Detection-Based SD-WAN*. **c.** Click *Apply*.

To enable GUI visibility of application detection-based SD-WAN in the CLI:

```
config system global
    set gui-app-detection-sdwan enable
end
```

**2.** Configure the SD-WAN members: **a.** Go to *Network > SD-WAN*, select the *SD-WAN Zones* tab, and click *Create New > SD-WAN Member*. **b.** Set the *Interface* to *dmz*, and set the *Gateway* to *172.16.208.2*. **c.** Click *OK*. **d.** Repeat these steps to create another member for the *vlan100* interface with gateway *172.16.206.2*. **3.** Configure the performance SLA (health check): **a.** Go to *Network > SD-WAN*, and select the *Performance SLAs* tab, and click *Create New*. **b.** Configure the following settings:

| **Name** | *1* |
|---|---|
| **Protocol** | *DNS* |
| **Server** | *8.8.8.8* |
| **SLA Target** | Enable |

**c.** Click *OK*. **4.** Configure the SD-WAN rule to use the video/audio and email application categories: **a.** Go to *Network > SD-WAN*, select the *SD-WAN Rules* tab, and click *Create New*. **b.** In the *Destination* section, click the *+* in the *Application* field. **c.** Click *Category*, and select *Video/Audio* and *Email*.

<!-- page 1348 -->

**d.** Configure the other settings as needed. **e.** Click *OK*. **5.** Configure the firewall policy: **a.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **b.** Configure the following settings:

| **Incoming Interface** | *port5* |
|---|---|
| **Outgoing Interface** | *virtual-wan-link* |
| **Source** | *172.16.205.0* |
| **Destination** | *all* |
| **Schedule** | *always* |
| **Service** | *ALL* |
| **Action** | *ACCEPT* |
| **Application Control** | *g-default* |
| **SSL Inspection** | *certificate-inspection* |

**c.** Click *OK*.

**To configure application categories as an SD-WAN rule destination in the CLI:**

**1.** Configure the SD-WAN settings:

```
config system sdwan
    set status enable
    config zone
        edit "virtual-wan-link"
        next
    end
    config members
        edit 1
            set interface "dmz"
            set gateway 172.16.208.2
        next
        edit 2
            set interface "vlan100"
            set gateway 172.16.206.2
        next
    end
    config health-check
        edit "1"
            set server "8.8.8.8"
            set protocol dns
            set members 0
            config sla
                edit 1
                next
            end
        next
    end
end
```

<!-- page 1349 -->
**2.** Configure the SD-WAN rule to use application categories 5 and 21:

```
config system sdwan
    config service
        edit 1
            set name "1"
            set mode sla
            set src "172.16.205.0"
            set internet-service enable
            set internet-service-app-ctrl-category 5 21
            config sla
                edit "1"
                    set id 1
                next
            end
            set priority-members 1 2
        next
    end
end
```

**3.** Configure the firewall policy:

```
config firewall policy
    edit 1
        set srcintf "port5"
        set dstintf "virtual-wan-link"
        set action accept
        set srcaddr 172.16.205.0
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set ssl-ssh-profile "certificate-inspection"
        set application-list "g-default"
    next
end
```

<!-- page 1350 -->
**To test the configuration:**

**1.** Verify that the traffic is sent over dmz:

```
# diagnose firewall proute list
list route policy info(vf=root):
id=2133590017(0x7f2c0001) vwl_service=1(1) vwl_mbr_seq=1 2 dscp_tag=0xff 0xff flags=0x0
tos=0x00 tos_mask=0x00 protocol=0 sport=0-65535 iif=0 dport=1-65535 path(2) oif=5(dmz) oif=95
(vlan100)
source(1): 172.16.205.0-172.16.205.255
destination wildcard(1): 0.0.0.0/0.0.0.0
internet service(2): (null)(0,5,0,0,0) (null)(0,21,0,0,0)
hit_count=469 last_used=2021-12-15 15:06:05
```

**2.** View some videos and emails on the PC, then verify the detected application details for each category:

```
# diagnose sys sdwan internet-service-app-ctrl-list cat-id 5
List App Ctrl Database Entry(IPv4) in Kernel:
Max_App_Ctrl_Size=32768 Num_App_Ctrl_Entry=4
YouTube(31077 4294838537): IP=142.250.217.110 6 443
YouTube(31077 4294838537): IP= 173.194.152.89 6 443
YouTube(31077 4294838537): IP= 173.194.152.170 6 443
YouTube(31077 4294838537): IP= 209.52.146.205 6 443
# diagnose sys sdwan internet-service-app-ctrl-list cat-id 21
List App Ctrl Database Entry(IPv4) in Kernel:
Max_App_Ctrl_Size=32768 Num_App_Ctrl_Entry=1
Gmail(15817 4294836957): IP=172.217.14.197 6 443
```

**3.** Verify that the captured email traffic is sent over dmz:

```
# diagnose sniffer packet any 'host 172.217.14.197' 4
interfaces=[any]
filters=[host 172.217.14.197]
5.079814 dmz out 172.16.205.100.60592 -> 172.217.14.197.443: psh 2961561240 ack 2277134591
```

**4.** Edit the SD-WAN rule so that dmz has a higher cost and vlan100 is preferred.

<!-- page 1351 -->

**5.** Verify that the traffic is now sent over vlan100:

```
# diagnose firewall proute list
list route policy info(vf=root):
id=2134048769(0x7f330001) vwl_service=1(1) vwl_mbr_seq=2 1 dscp_tag=0xff 0xff flags=0x0
tos=0x00 tos_mask=0x00 protocol=0 sport=0-65535 iif=0 dport=1-65535 path(2) oif=95(vlan100)
oif=5(dmz)
source(1): 172.16.205.0-172.16.205.255
destination wildcard(1): 0.0.0.0/0.0.0.0
internet service(2): (null)(0,5,0,0,0) (null)(0,21,0,0,0)
hit_count=635 last_used=2021-12-15 15:55:43
# diagnose sniffer packet any 'host 172.217.14.197' 4
interfaces=[any]
filters=[host 172.217.14.197]
304.625168 vlan100 in 172.16.205.100.60592 -> 172.217.14.197.443: psh 2961572711 ack
2277139565
```

### Example for IPv6

In this example, SD-WAN is configured to use an IPv6 service rule to steer traffic from FGT_A to FGT_B based on the following application control options:

- Application Telnet

- An application group for ping

- An application category that includes SSH

When the rule is matched, traffic is steered based on the lowest cost SLA strategy. In this example, vlan100 is the preferred interface, and traffic is routed to vlan100 on FGT_B.

**To view the configuration:**

**1.** View the SD-WAN configuration on FGT_A: SD-WAN has four members in the default virtual-wan-link zone, each with an IPv4 and IPv6 gateway. The SD-WAN service rule includes `internet-service-app-ctrl 16091` for the Telnet, `internet-service-app-ctrl-group "network-Ping"` for ping , and `internet-service-app-ctrl-category 15` for SSH applications.

```
(sdwan) # show
config system sdwan
    set status enable
    config zone
        edit "virtual-wan-link"
        next
    end
    config members
        edit 1
            set interface "dmz"
            set gateway 172.16.208.2
            set gateway6 2000:172:16:208::2
        next
        edit 2
            set interface "IPSec-1"
        next
        edit 3
            set interface "agg1"
            set gateway 172.16.203.2
            set gateway6 2000:172:16:203::2
        next
        edit 4
            set interface "vlan100"
            set gateway 172.16.206.2
            set gateway6 2000:172:16:206::2
        next
    end
    config health-check
        edit "1"
            set addr-mode ipv6
            set server "2000::2:2:2:2"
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
            set addr-mode ipv6
            set mode sla
            set internet-service enable
            set internet-service-app-ctrl 16091
            set internet-service-app-ctrl-group "network-Ping"
            set internet-service-app-ctrl-category 15
            config sla
                edit "1"
                    set id 1
                next
            end
            set priority-members 4 1 2 3
        next
    end
end
```

<!-- page 1352 -->
**2.** View the default route for FGT_A:

```
  config router static
     edit 5
         set distance 1
         set sdwan-zone "virtual-wan-link"
    next
end
```

<!-- page 1353 -->
**3.** View the firewall policy for FGT_A: The `utm-status` option is enabled to learn application 3T (3 tuple) information, and the default application profile of `g-default` is selected.

```
config firewall policy
    edit 1
        set uuid f09bddc4-def3-51ed-8517-0d8b6bc18f35
        set srcintf "any"
        set dstintf "any"
        set action accept
        set srcaddr6 "all"
        set dstaddr6 "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set ssl-ssh-profile "certificate-inspection"
        set application-list "g-default"
    next
end
```

**To verify the configuration:**

**1.** On FGT_A, check the routing table: The routing table has ECMP applied to default gateways for each SD-WAN member.

```
# get router info routing-table
                                 static
Routing table for VRF=0
S*
        0.0.0.0/0 [1/0] via 172.16.203.2, agg1, [1/0]
                         [1/0] via 172.16.206.2, vlan100, [1/0]
                         [1/0] via 172.16.208.2, dmz, [1/0]
                         [1/0] via IPSec-1 tunnel 172.16.209.2, [1/0]
```

**2.** Check the SD-WAN service: Based on the service rule, member 4 named vlan100 is preferred. Traffic must also match the highlighted internet services.

```
# diagnose system sdwan service
Service(1): Address Mode(IPV6) flags=0x4200 use-shortcut-sla use-shortcut
 Tie break: cfg
  Gen(2), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(sla), sla-compare-order
  Members(4):
    1: Seq_num(4 vlan100), alive, sla(0x1), gid(0), cfg_order(0), local cost(0), selected
2: Seq_num(1 dmz), alive, sla(0x1), gid(0), cfg_order(1), local cost(0), selected
    3: Seq_num(2 IPSec-1), alive, sla(0x1), gid(0), cfg_order(2), local cost(0), selected
    4: Seq_num(3 agg1), alive, sla(0x1), gid(0), cfg_order(3), local cost(0), selected
  Internet Service(3): Telnet(4294837974,0,0,0,0 16091) IPv6.ICMP(4294837087,0,0,0,0 16321)
Network.Service(0,15,0,0,0)
```

<!-- page 1354 -->
**3.** Initiate traffic for ping, Telnet, and SSH to FGT_B, then FGT_A will learn 3T information for these applications, and use the SD-WAN rule to route traffic for the applications to the preferred interface of vlan100.

- Following is the sniffer traffic for ping application. The ping traffic flows out of DMZ before 3T information is recognized, then out from vlan100 after T3 traffic is recognized:

```
# diagnose sniffer packet any 'host 2000::2:0:0:4' 4
interfaces=[any]
filters=[host 2000::2:0:0:4]
16.952138 port5 in 2000:172:16:205::100 -> 2000::2:0:0:4: icmp6: echo request seq 1
[flowlabel 0x5080d]
16.954571 dmz out 2000:172:16:205::100 -> 2000::2:0:0:4: icmp6: echo request seq 1
[flowlabel 0x5080d]
16.954920 dmz in 2000::2:0:0:4 -> 2000:172:16:205::100: icmp6: echo reply seq 1
16.955086 port5 out 2000::2:0:0:4 -> 2000:172:16:205::100: icmp6: echo reply seq 1
17.953277 port5 in 2000:172:16:205::100 -> 2000::2:0:0:4: icmp6: echo request seq 2
[flowlabel 0x5080d]
17.953455 dmz out 2000:172:16:205::100 -> 2000::2:0:0:4: icmp6: echo request seq 2
[flowlabel 0x5080d]
17.953622 dmz in 2000::2:0:0:4 -> 2000:172:16:205::100: icmp6: echo reply seq 2
17.953722 port5 out 2000::2:0:0:4 -> 2000:172:16:205::100: icmp6: echo reply seq 2
18.959823 port5 in 2000:172:16:205::100 -> 2000::2:0:0:4: icmp6: echo request seq 3
[flowlabel 0x5080d]
18.960005 vlan100 out 2000:172:16:205::100 -> 2000::2:0:0:4: icmp6: echo request seq 3
[flowlabel 0x5080d]
18.960015 agg1 out 2000:172:16:205::100 -> 2000::2:0:0:4: icmp6: echo request seq 3
[flowlabel 0x5080d]
18.960024 port4 out 2000:172:16:205::100 -> 2000::2:0:0:4: icmp6: echo request seq 3
[flowlabel 0x5080d]
18.960295 vlan100 in 2000::2:0:0:4 -> 2000:172:16:205::100: icmp6: echo reply seq 3
18.960449 port5 out 2000::2:0:0:4 -> 2000:172:16:205::100: icmp6: echo reply seq 3
19.983802 port5 in 2000:172:16:205::100 -> 2000::2:0:0:4: icmp6: echo request seq 4
[flowlabel 0x5080d]
```

- Following is the sniffer traffic for Telnet application group. The Telnet traffic flows out of agg1 before 3T information is recognized, then out from vlan100 after T3 traffic is recognized:

```
# diagnose sniffer packet any 'host 2000::2:0:0:4 and dst port 23' 4
                                                                     interfaces=[any]
filters=[host 2000::2:0:0:4 and dst port 23]
4.096393 port5 in 2000:172:16:205::100.43128 -> 2000::2:0:0:4.23: syn 2723132265
 [flowlabel 0xd4e65]
                                4.096739 agg1 out 2000:172:16:205::100.43128 ->
2000::2:0:0:4.23: syn 2723132265
                                  [flowlabel 0xd4e65]
4.096752 port4 out 2000:172:16:205::100.43128 -> 2000::2:0:0:4.23: syn 2723132265
 [flowlabel 0xd4e65]
.........
5.503679 port5 in 2000:172:16:205::100.43128 -> 2000::2:0:0:4.23: psh 2723132345 ack
544895389
           [flowlabel 0xd4e65]
5.503894 vlan100 out 2000:172:16:205::100.43128 -> 2000::2:0:0:4.23: psh 2723132345 ack
544895389
           [flowlabel 0xd4e65]
5.503907 agg1 out 2000:172:16:205::100.43128 -> 2000::2:0:0:4.23: psh 2723132345 ack
544895389
           [flowlabel 0xd4e65]
5.503918 port4 out 2000:172:16:205::100.43128 -> 2000::2:0:0:4.23: psh 2723132345 ack
544895389
           [flowlabel 0xd4e65]
5.504641 port5 in 2000:172:16:205::100.43128 -> 2000::2:0:0:4.23: ack 544895390
 [flowlabel 0xd4e65]
5.504713 vlan100 out 2000:172:16:205::100.43128 -> 2000::2:0:0:4.23: ack 544895390
 [flowlabel 0xd4e65]
5.504721 agg1 out 2000:172:16:205::100.43128 -> 2000::2:0:0:4.23: ack 544895390
 [flowlabel 0xd4e65]
5.504728 port4 out 2000:172:16:205::100.43128 -> 2000::2:0:0:4.23: ack 544895390
 [flowlabel 0xd4e65]
```

<!-- page 1355 -->
- Following is the sniffer traffic for SSH application category. The SSH traffic flows out of dmz before 3T information is recognized, then out from vlan100 after T3 traffic is recognized:

```
# diagnose sniffer packet any 'host 2000::2:0:0:4 and dst port 22' 4
interfaces=[any]
filters=[host 2000::2:0:0:4 and dst port 22]
5.910752 port5 in 2000:172:16:205::100.35146 -> 2000::2:0:0:4.22: syn 980547187
 [flowlabel 0xf1403]
5.911002 dmz out 2000:172:16:205::100.35146 -> 2000::2:0:0:4.22: syn 980547187
                                                                               [flowlabel
0xf1403]
5.914550 port5 in 2000:172:16:205::100.35146 -> 2000::2:0:0:4.22: ack 583860244
 [flowlabel 0xf1403]
5.914651 dmz out 2000:172:16:205::100.35146 -> 2000::2:0:0:4.22: ack 583860244
                                                                               [flowlabel
0xf1403]
.....
8.116507 port5 in 2000:172:16:205::100.35146 -> 2000::2:0:0:4.22: psh 980549261 ack
583862554
           [class 0x10] [flowlabel 0xf1403]
8.116663 vlan100 out 2000:172:16:205::100.35146 -> 2000::2:0:0:4.22: psh 980549261 ack
583862554
           [class 0x10] [flowlabel 0xf1403]
8.116674 agg1 out 2000:172:16:205::100.35146 -> 2000::2:0:0:4.22: psh 980549261 ack
583862554
           [class 0x10] [flowlabel 0xf1403]
8.116685 port4 out 2000:172:16:205::100.35146 -> 2000::2:0:0:4.22: psh 980549261 ack
583862554
           [class 0x10] [flowlabel 0xf1403]
8.118135 port5 in 2000:172:16:205::100.35146 -> 2000::2:0:0:4.22: ack 583862598
                                                                                [class
0x10] [flowlabel 0xf1403]
8.118171 vlan100 out 2000:172:16:205::100.35146 -> 2000::2:0:0:4.22: ack 583862598
                                                                                   [class
0x10] [flowlabel 0xf1403]
8.118179 agg1 out 2000:172:16:205::100.35146 -> 2000::2:0:0:4.22: ack 583862598
                                                                                [class
0x10] [flowlabel 0xf1403]
8.118189 port4 out 2000:172:16:205::100.35146 -> 2000::2:0:0:4.22: ack 583862598
                                                                                 [class
0x10] [flowlabel 0xf1403]
```

**4.** View the IPv6 application control internet service ID list:

```
# diagnose system sdwan internet-service-app-ctrl6-list
Telnet(16091 4294837974): 2000::2:0:0:4 6 23 Thu Apr 20 17:43:00 2023
IPv6.ICMP(16321 4294837087): 2000::2:0:0:4 58 0 Thu Apr 20 17:43:00 2023
```

**5.** View the IPv6 application control internet service ID list by category:

<!-- page 1356 -->

```
# diagnose system sdwan internet-service-app-ctrl6-category-list
SSH(16060 4294837772): 2000::2:0:0:4 6 22 Thu Apr 20 17:43:00 2023
```

## Use maximize bandwidth to load balance traffic between ADVPN shortcuts

When ADVPN is configured on a FortiGate spoke along with an SD-WAN rule set to *Maximize Bandwidth SLA* (GUI) or load balance mode (CLI) as well as `tie-break` set to `fib-best-match`, then spoke-to-spoke traffic is load balanced between multiple ADVPN shortcuts when the shortcuts are within the configured SLA conditions.

Following is an example configuration with `load-balance` enabled and `tie-break` set to `fib-best-match`:

```
config system sdwan
    config service
        edit 3
            set mode sla
            set load-balance enable
            set dst "all"
            config sla
                edit "ping"
                    set id 1
                next
            end
            set priority-members 1 2
            set tie-break fib-best-match
        next
    end
end
```

### Example

In this example SD-WAN is configured between one hub and multiple spokes, and the SD-WAN configuration shows SD-WAN rule 3 with the following required settings to enable spoke-to-spoke traffic between multiple ADVPN shortcuts:

<!-- page 1357 -->

- set load-balance enable

- set tie-break fib-best-match

```
show system sdwan
config system sdwan
    set status enable
    config zone
        edit "virtual-wan-link"
        next
        edit "zon2"
        next
    end
    config members
        edit 1
            set interface "vd2-1"
            set cost 10
        next
        edit 2
            set interface "vd2-2"
            set cost 20
        next
    end
    config health-check
        edit "ping"
            set server "11.11.11.11"
            set members 1 2
            config sla
                edit 1
                    set latency-threshold 200
                    set jitter-threshold 50
                next
                edit 2
                next
            end
        next
        edit "1"
        next
    end
    config service
        edit 1
            set dst "033"
            set priority-members 1
        next
        edit 2
            set dst "133"
            set priority-members 2
        next
        edit 3
            set mode sla
            set load-balance enable
            set dst "all"
            config sla
                edit "ping"
                    set id 1
                next
            end
            set priority-members 1 2
            set tie-break fib-best-match
        next
    end
end
```

<!-- page 1358 -->
To trigger spoke-to-spoke communication, run an ICMP ping on PC A with IP address 22.1.1.22 behind spoke 1 that is destined for PC B with IP address 33.1.1.33 behind spoke 2. The spoke-to-spoke traffic will be used to demonstrate load balancing between shortcuts in the CLI output of this topic.

**To verify the configuration:**

**1.** Confirm the ADVPN shortcuts are within the SLA conditions:

```
# diagnose system sdwan health-check
Health Check(ping):
Seq(1 vd2-1): state(alive), packet-loss(0.000%) latency(0.029), jitter(0.002), mos(4.404),
bandwidth-up(1999), bandwidth-dw(0), bandwidth-bi(1999) sla_map=0x3
Seq(1 vd2-1_0): state(alive), packet-loss(0.000%) latency(0.026), jitter(0.001), mos(4.404),
bandwidth-up(2000), bandwidth-dw(0), bandwidth-bi(2000) sla_map=0x3
Seq(2 vd2-2): state(alive), packet-loss(0.000%) latency(0.055), jitter(0.064), mos(4.404),
bandwidth-up(0), bandwidth-dw(0), bandwidth-bi(0) sla_map=0x3
Seq(2 vd2-2_0): state(alive), packet-loss(0.000%) latency(0.060), jitter(0.058), mos(4.404),
bandwidth-up(0), bandwidth-dw(0), bandwidth-bi(0) sla_map=0x3
```

**2.** Confirm the settings for SD-WAN rule 3:

```
# diagnose system sdwan service 3
Service(3): Address Mode(IPV4) flags=0x4200 use-shortcut-sla use-shortcut
 Tie break: fib
  Gen(1), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(load-balance
                                                                 hash-mode=round-robin)
  Member sub interface(4):
    1: seq_num(1), interface(vd2-1):
       1: vd2-1_0(125)
    3: seq_num(2), interface(vd2-2):
       1: vd2-2_0(127)
  Members(4):
    1: Seq_num(1 vd2-1), alive, sla(0x1), gid(2), num of pass(1), selected
    2: Seq_num(1 vd2-1_0), alive, sla(0x1), gid(2), num of pass(1), selected
    3: Seq_num(2 vd2-2), alive, sla(0x1), gid(2), num of pass(1), selected
    4: Seq_num(2 vd2-2_0), alive, sla(0x1), gid(2), num of pass(1), selected
  Dst address(1):
        0.0.0.0-255.255.255.255
```

**3.** Confirm firewall policing routing list:

<!-- page 1359 -->

```
# diagnose firewall proute list 2131230723
list route policy info(vf=vd2):
id=2131230723(0x7f080003) vwl_service=3 vwl_mbr_seq=1 1 2 2 dscp_tag=0xfc 0xfc flags=0x90
load-balance hash-mode=round-robin
                                    fib-best-match tos=0x00 tos_mask=0x00 protocol=0 sport=0-
65535 iif=0(any) dport=1-65535 path(4) oif=116(vd2-1) num_pass=1 oif=125(vd2-1_0) num_pass=1
oif=117(vd2-2) num_pass=1 oif=127(vd2-2_0) num_pass=1
destination(1): 0.0.0.0-255.255.255.255
source wildcard(1): 0.0.0.0/0.0.0.0
hit_count=117 last_used=2023-04-21 15:49:59
```

**4.** Confirm the routing table:

```
# get router info routing-table bgp
Routing table for VRF=0
B*
        0.0.0.0/0 [200/0] via 10.10.100.254 (recursive via vd2-1 tunnel 11.1.1.11), 01:26:14,
[1/0]
                  [200/0] via 10.10.200.254 (recursive via vd2-2 tunnel 11.1.2.11), 01:26:14,
[1/0]
B
        1.1.1.1/32 [200/0] via 11.1.1.1 [2] (recursive via 12.1.1.1, vd2-vlan12), 01:26:14,
[1/0]
B
        11.11.11.11/32 [200/0] via 10.10.100.254 (recursive via vd2-1 tunnel 11.1.1.11),
01:26:14, [1/0]
                       [200/0] via 10.10.200.254 (recursive via vd2-2 tunnel 11.1.2.11),
01:26:14, [1/0]
B
        33.1.1.0/24 [200/0] via 10.10.100.3 [2] (recursive is directly connected, vd2-1_0),
01:19:41, [1/0]
                    [200/0] via 10.10.200.3 [2] (recursive is directly connected, vd2-2_0),
01:19:41, [1/0]
B
        100.1.1.0/24 [200/0] via 10.10.100.254 (recursive via vd2-1 tunnel 11.1.1.11),
01:26:14, [1/0]
                     [200/0] via 10.10.200.254 (recursive via vd2-2 tunnel 11.1.2.11),
01:26:14, [1/0]
```

**5.** Check the packet sniffer output for the default setting. This step demonstrates routing for the default setting of `set tie-break zone`. The following packet sniffer output of ICMP pings demonstrates how spoke-to-spoke traffic (ping from 22.1.1.22 to 33.1.1.13) is load balanced between all parent tunnels and shortcuts, and is not limited to shortcuts within SLA.

```
# diagnose sniffer packet any "host 33.1.1.13" 4
interfaces=[any]
filters=[host 33.1.1.13]
14.665232 vd22-vlan22 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
14.665234 npu0_vlink1 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
14.665240 vd2-vlan22 in 22.1.1.22 -> 33.1.1.13: icmp: echo request
14.665262 vd2-1_0 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
14.665274 vd3-1_0 in 22.1.1.22 -> 33.1.1.13: icmp: echo request
14.665284 vd3-vlan33 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
14.665285 npu0_vlink0 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
14.665289 vd33-vlan33 in 22.1.1.22 -> 33.1.1.13: icmp: echo request
14.665299 vd33-vlan33 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
14.665300 npu0_vlink1 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
14.665306 vd3-vlan33 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply
14.665314 vd3-1_0 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
14.665326 vd2-1_0 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply
14.665331 vd2-vlan22 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
14.665332 npu0_vlink0 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
14.665337 vd22-vlan22 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply
24.190955 vd22-vlan22 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
24.190957 npu0_vlink1 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
24.190963 vd2-vlan22 in 22.1.1.22 -> 33.1.1.13: icmp: echo request
24.190982 vd2-2 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
24.190993 p2 in 22.1.1.22 -> 33.1.1.13: icmp: echo request
24.191002 p2 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
24.191020 vd3-2 in 22.1.1.22 -> 33.1.1.13: icmp: echo request
24.191031 vd3-vlan33 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
24.191032 npu0_vlink0 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
24.191036 vd33-vlan33 in 22.1.1.22 -> 33.1.1.13: icmp: echo request
24.191046 vd33-vlan33 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
24.191047 npu0_vlink1 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
24.191053 vd3-vlan33 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply
24.191063 vd3-2 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
24.191074 p2 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply
24.191079 p2 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
24.191090 vd2-2 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply
24.191094 vd2-vlan22 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
24.191095 npu0_vlink0 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
24.191100 vd22-vlan22 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply
51.064984 vd22-vlan22 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
51.064985 npu0_vlink1 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
51.064991 vd2-vlan22 in 22.1.1.22 -> 33.1.1.13: icmp: echo request
51.065011 vd2-2_0 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
51.065022 vd3-2_0 in 22.1.1.22 -> 33.1.1.13: icmp: echo request
51.065031 vd3-vlan33 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
51.065032 npu0_vlink0 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
51.065036 vd33-vlan33 in 22.1.1.22 -> 33.1.1.13: icmp: echo request
51.065046 vd33-vlan33 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
51.065047 npu0_vlink1 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
51.065054 vd3-vlan33 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply
51.065063 vd3-2_0 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
51.065075 vd2-2_0 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply
51.065082 vd2-vlan22 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
51.065082 npu0_vlink0 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
51.065087 vd22-vlan22 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply
67.257123 vd22-vlan22 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
67.257125 npu0_vlink1 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
67.257131 vd2-vlan22 in 22.1.1.22 -> 33.1.1.13: icmp: echo request
67.257150 vd2-1 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
67.257162 p1 in 22.1.1.22 -> 33.1.1.13: icmp: echo request
67.257170 p1 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
67.257189 vd3-1 in 22.1.1.22 -> 33.1.1.13: icmp: echo request
67.257199 vd3-vlan33 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
67.257200 npu0_vlink0 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
67.257205 vd33-vlan33 in 22.1.1.22 -> 33.1.1.13: icmp: echo request
67.257216 vd33-vlan33 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
67.257217 npu0_vlink1 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
67.257223 vd3-vlan33 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply
67.257234 vd3-1 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
67.257245 p1 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply
67.257250 p1 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
67.257261 vd2-1 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply
67.257266 vd2-vlan22 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
67.257267 npu0_vlink0 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
67.257272 vd22-vlan22 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply
^C
84 packets received by filter
0 packets dropped by kernel
```

<!-- page 1361 -->
**6.** Check the sniffer packet output after changing the setting to `set tie-break fib-best-match`. The following packet sniffer output of ICMP pings demonstrates how load balancing of spoke-to-spoke is limited and only occurs between shortcuts vd2-1_0 and vd2-2_0, which are within SLA.

```
# diagnose sniffer packet any "host 33.1.1.13" 4
interfaces=[any]
filters=[host 33.1.1.13]
2.592392 vd22-vlan22 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
2.592394 npu0_vlink1 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
2.592400 vd2-vlan22 in 22.1.1.22 -> 33.1.1.13: icmp: echo request
2.592420 vd2-1_0 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
2.592432 vd3-1_0 in 22.1.1.22 -> 33.1.1.13: icmp: echo request
2.592441 vd3-vlan33 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
2.592442 npu0_vlink0 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
2.592447 vd33-vlan33 in 22.1.1.22 -> 33.1.1.13: icmp: echo request
2.592484 vd33-vlan33 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
2.592485 npu0_vlink1 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
2.592491 vd3-vlan33 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply
2.592498 vd3-1_0 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
2.592510 vd2-1_0 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply
2.592515 vd2-vlan22 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
2.592516 npu0_vlink0 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
2.592520 vd22-vlan22 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply
8.808792 vd22-vlan22 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
8.808793 npu0_vlink1 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
8.808799 vd2-vlan22 in 22.1.1.22 -> 33.1.1.13: icmp: echo request
8.808816 vd2-2_0 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
8.808827 vd3-2_0 in 22.1.1.22 -> 33.1.1.13: icmp: echo request
8.808838 vd3-vlan33 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
8.808838 npu0_vlink0 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
8.808842 vd33-vlan33 in 22.1.1.22 -> 33.1.1.13: icmp: echo request
8.808852 vd33-vlan33 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
8.808853 npu0_vlink1 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
8.808858 vd3-vlan33 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply
8.808866 vd3-2_0 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
8.808877 vd2-2_0 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply
8.808882 vd2-vlan22 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
8.808883 npu0_vlink0 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
8.808887 vd22-vlan22 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply
18.024377 vd22-vlan22 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
18.024379 npu0_vlink1 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
18.024385 vd2-vlan22 in 22.1.1.22 -> 33.1.1.13: icmp: echo request
18.024400 vd2-1_0 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
18.024411 vd3-1_0 in 22.1.1.22 -> 33.1.1.13: icmp: echo request
18.024421 vd3-vlan33 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
18.024422 npu0_vlink0 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
18.024427 vd33-vlan33 in 22.1.1.22 -> 33.1.1.13: icmp: echo request
18.024436 vd33-vlan33 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
18.024437 npu0_vlink1 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
18.024443 vd3-vlan33 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply
18.024449 vd3-1_0 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
18.024459 vd2-1_0 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply
18.024463 vd2-vlan22 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
18.024464 npu0_vlink0 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
18.024468 vd22-vlan22 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply
24.216469 vd22-vlan22 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
24.216470 npu0_vlink1 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
24.216477 vd2-vlan22 in 22.1.1.22 -> 33.1.1.13: icmp: echo request
24.216493 vd2-2_0 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
24.216506 vd3-2_0 in 22.1.1.22 -> 33.1.1.13: icmp: echo request
24.216518 vd3-vlan33 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
24.216519 npu0_vlink0 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
24.216525 vd33-vlan33 in 22.1.1.22 -> 33.1.1.13: icmp: echo request
24.216535 vd33-vlan33 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
24.216536 npu0_vlink1 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
24.216542 vd3-vlan33 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply
24.216548 vd3-2_0 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
24.216559 vd2-2_0 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply
24.216563 vd2-vlan22 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
24.216564 npu0_vlink0 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
24.216568 vd22-vlan22 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply
^C
70 packets received by filter
0 packets dropped by kernel
```

<!-- page 1362 -->
**7.** Check SD-WAN health. When an ADVPN shortcut is out of SLA, traffic does not run on it. Shortcut vd2-1_0 is out of SLA.

```
# diagnose system sdwan health-check
Health Check(ping):
Seq(1 vd2-1): state(alive), packet-loss(6.000%) latency(0.026), jitter(0.001), mos(4.401),
bandwidth-up(1999), bandwidth-dw(0), bandwidth-bi(1999) sla_map=0x0
Seq(1 vd2-1_0): state(alive), packet-loss(18.182%) latency(0.033), jitter(0.003), mos(4.395),
bandwidth-up(2000), bandwidth-dw(0), bandwidth-bi(2000) sla_map=0x0
Seq(2 vd2-2): state(alive), packet-loss(0.000%) latency(0.024), jitter(0.001), mos(4.404),
bandwidth-up(0), bandwidth-dw(0), bandwidth-bi(0) sla_map=0x3
Seq(2 vd2-2_0): state(alive), packet-loss(0.000%) latency(0.033), jitter(0.005), mos(4.404),
bandwidth-up(0), bandwidth-dw(0), bandwidth-bi(0) sla_map=0x3
```

<!-- page 1363 -->
**8.** Check the sniffer packet: No traffic runs on Shortcut vd2-1_0 because it is out of SLA.

```
# diagnose sniffer packet any "host 33.1.1.13" 4
interfaces=[any]
filters=[host 33.1.1.13]
8.723075 vd22-vlan22 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
8.723077 npu0_vlink1 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
8.723084 vd2-vlan22 in 22.1.1.22 -> 33.1.1.13: icmp: echo request
8.723103 vd2-2_0 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
8.723115 vd3-2_0 in 22.1.1.22 -> 33.1.1.13: icmp: echo request
8.723148 vd3-vlan33 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
8.723149 npu0_vlink0 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
8.723154 vd33-vlan33 in 22.1.1.22 -> 33.1.1.13: icmp: echo request
8.723166 vd33-vlan33 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
8.723166 npu0_vlink1 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
8.723171 vd3-vlan33 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply
8.723179 vd3-2_0 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
8.723190 vd2-2_0 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply
8.723195 vd2-vlan22 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
8.723195 npu0_vlink0 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
8.723199 vd22-vlan22 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply
17.202681 vd22-vlan22 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
17.202683 npu0_vlink1 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
17.202688 vd2-vlan22 in 22.1.1.22 -> 33.1.1.13: icmp: echo request
17.202704 vd2-2_0 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
17.202716 vd3-2_0 in 22.1.1.22 -> 33.1.1.13: icmp: echo request
17.202727 vd3-vlan33 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
17.202728 npu0_vlink0 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
17.202733 vd33-vlan33 in 22.1.1.22 -> 33.1.1.13: icmp: echo request
17.202742 vd33-vlan33 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
17.202743 npu0_vlink1 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
17.202749 vd3-vlan33 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply
17.202755 vd3-2_0 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
17.202767 vd2-2_0 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply
17.202771 vd2-vlan22 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
17.202772 npu0_vlink0 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
17.202777 vd22-vlan22 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply
```

Administrators can use the `set use-shortcut-sla disable` command in an SD-WAN rule to ignore the shortcut's SLA and use the parent tunnel SLA instead. When combined with `set tie-break fib-best-match`, spoke-to-spoke traffic will be sent across the shortcut while the parent tunnel SLA is healthy, regardless of the shortcut tunnel's SLA.

<!-- page 1364 -->

## Use SD-WAN rules to steer multicast traffic

SD-WAN rules can steer IPv4 and IPv6 multicast traffic. When an SD-WAN member is out of SLA, multicast traffic can fail over to another SD-WAN member, and switch back when SLA recovers.

The `pim-use-sdwan` option enables or disables the use of SD-WAN for PIM (Protocol Independent Multicast) when checking RP (Rendezvous Point) neighbors and sending packets.

```
config router multicast
    config pim-sm-global
        set pim-use-sdwan {enable | disable}
    end
end
```

or

```
config router multicast6
    config pim-sm-global
        set pim-use-sdwan {enable | disable}
    end
end
```

When SD-WAN steers multicast traffic, ADVPN is not supported. Use the `set shortcut` option to disable shortcuts for the service:

```
config system sdwan
    config service
        edit <id>
            set shortcut {enable | disable}
        next
    end
end
```

### Example 1

In this hub and spoke example for IPv4 multicast traffic, the PIM source is behind the hub FortiGate, and the RP is set to internal port (port2) of the hub firewall. Each spoke connects to the two WAN interfaces on the hub by using an overlay tunnel. The overlay tunnels are members of SD-WAN.

Receivers behind the spoke FortiGates request a stream from the source to receive traffic on tunnel1 by default. When the overlay tunnel goes out of SLA, the multicast traffic fails over to tunnel2 and continues to flow.

<!-- page 1365 -->

Following is an overview of how to configure the topology:

**1.** Configure the hub FortiGate in front of the PIM source. The RP is configured on internal port (port2) of the hub FortiGate. **2.** Configure the spoke FortiGates. **3.** Verify traffic failover.

**To configure the hub:**

**1.** On the hub, enable multicast routing, configure the multicast RP, and enable PIM sparse mode on each interface:

```
config router multicast
    set multicast-routing enable
    config pim-sm-global
        config rp-address
            edit 1
                set ip-address 172.16.205.1
            next
        end
    end
    config interface
        edit "tport1"
            set pim-mode sparse-mode
        next
        edit "tagg1"
            set pim-mode sparse-mode
        next
        edit "port2"
            set pim-mode sparse-mode
        next
    end
end
```

<!-- page 1366 -->
**To configure each spoke:**

**1.** Enable SD-WAN with the following settings:

- Configure the overlay tunnels as member of the SD-WAN zone.

- Configure a performance SLA health-check using ping.

- Configure a service rule for the PIM protocol with the following settings:

- Use the lowest cost (SLA) strategy.

- Monitor with the ping health-check.

- Disable ADVPN shortcut.

```
config system sdwan
    set status enable
    config zone
        edit "virtual-wan-link"
        next
    end
    config members
        edit 1
            set interface "tunnel1"
        next
        edit 2
            set interface "tunnel2"
        next
    end
    config health-check
        edit "ping"
            set server "172.16.205.1"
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
            set mode sla
            set protocol 103
            set dst "all"
            config sla
                edit "ping"
                    set id 1
                next
            end
            set priority-members 1 2
            set use-shortcut-sla disable
            set shortcut disable
        next
        edit 2
            set mode sla
            set dst "all"
            config sla
                edit "ping"
                    set id 1
                next
            end
            set priority-members 1 2
        next
    end
end
```

<!-- page 1367 -->
**2.** Enable multicast routing and configure the multicast RP. Enable PIM sparse-mode on each interface:

```
config router multicast
    set multicast-routing enable
    config pim-sm-global
        set spt-threshold disable
        set pim-use-sdwan enable
        config rp-address
            edit 1
                set ip-address 172.16.205.1
            next
        end
    end
    config interface
        edit "tunnel1"
            set pim-mode sparse-mode
        next
        edit "tunnel2"
            set pim-mode sparse-mode
        next
        edit "port4"
            set pim-mode sparse-mode
        next
    end
end
```

**To verify traffic failover:**

With this configuration, multicast traffic starts on tunnel1. When tunnel1 becomes out of SLA, traffic switches to tunnel2. When tunnel1 is in SLA again, the traffic switches back to tunnel1.

The following health-check capture on the spokes shows tunnel1 in SLA with packet-loss (1.000%):

```
# diagnose sys sdwan health-check
Health Check(ping):
Seq(1 tunnel1): state(alive), packet-loss(0.000%) latency(0.056), jitter(0.002), mos(4.404),
bandwidth-up(999999), bandwidth-dw(1000000), bandwidth-bi(1999999) sla_map=0x1
Seq(2 tunnel2): state(alive), packet-loss(0.000%) latency(0.100), jitter(0.002), mos(4.404),
bandwidth-up(0), bandwidth-dw(0), bandwidth-bi(0) sla_map=0x1
# diagnose sys sdwan health-check
Health Check(ping):
Seq(1 tunnel1): state(alive), packet-loss(1.000%) latency(0.056), jitter(0.002), mos(4.404),
bandwidth-up(999999), bandwidth-dw(1000000), bandwidth-bi(1999999) sla_map=0x1
Seq(2 tunnel2): state(alive), packet-loss(0.000%) latency(0.100), jitter(0.002), mos(4.404),
bandwidth-up(0), bandwidth-dw(0), bandwidth-bi(0) sla_map=0x1
```

<!-- page 1368 -->
The following example shows tunnel1 out of SLA with packet-loss (3.000%):

```
# diagnose sys sdwan health-check
Health Check(ping):
Seq(1 tunnel1): state(alive), packet-loss(3.000%) latency(0.057), jitter(0.003), mos(4.403),
bandwidth-up(999999), bandwidth-dw(1000000), bandwidth-bi(1999999) sla_map=0x0
Seq(2 tunnel2): state(alive), packet-loss(0.000%) latency(0.101), jitter(0.002), mos(4.404),
bandwidth-up(0), bandwidth-dw(0), bandwidth-bi(0) sla_map=0x1
```

The following example shows tunnel1 back in SLA again:

```
# diagnose sys sdwan health-check
Health Check(ping):
Seq(1 tunnel1): state(alive), packet-loss(1.000%) latency(0.061), jitter(0.004), mos(4.404),
bandwidth-up(999999), bandwidth-dw(1000000), bandwidth-bi(1999999) sla_map=0x0
Seq(2 tunnel2): state(alive), packet-loss(0.000%) latency(0.102), jitter(0.002), mos(4.404),
bandwidth-up(0), bandwidth-dw(0), bandwidth-bi(0) sla_map=0x1
# diagnose sys sdwan health-check
Health Check(ping):
Seq(1 tunnel1): state(alive), packet-loss(0.000%) latency(0.061), jitter(0.004), mos(4.404),
bandwidth-up(999999), bandwidth-dw(1000000), bandwidth-bi(1999999) sla_map=0x0
Seq(2 tunnel2): state(alive), packet-loss(0.000%) latency(0.102), jitter(0.002), mos(4.404),
bandwidth-up(0), bandwidth-dw(0), bandwidth-bi(0) sla_map=0x1
```

The following example how traffic switches to tunnel2 while tunnel1 health-check is out of SLA. Source (172.16.205.11) sends traffic to the multicast group. Later the traffic switches back to tunnel1 once SLA returns to normal:

```
195.060797 tunnel1 in 172.16.205.11 -> 225.1.1.1: icmp: echo request
195.060805 port4 out 172.16.205.11 -> 225.1.1.1: icmp: echo request
196.060744 tunnel1 in 172.16.205.11 -> 225.1.1.1: icmp: echo request
196.060752 port4 out 172.16.205.11 -> 225.1.1.1: icmp: echo request
197.060728 tunnel1 in 172.16.205.11 -> 225.1.1.1: icmp: echo request
197.060740 port4 out 172.16.205.11 -> 225.1.1.1: icmp: echo request
198.060720 tunnel2 in 172.16.205.11 -> 225.1.1.1: icmp: echo request
198.060736 port4 out 172.16.205.11 -> 225.1.1.1: icmp: echo request
199.060647 tunnel2 in 172.16.205.11 -> 225.1.1.1: icmp: echo request
199.060655 port4 out 172.16.205.11 -> 225.1.1.1: icmp: echo request
200.060598 tunnel2 in 172.16.205.11 -> 225.1.1.1: icmp: echo request
200.060604 port4 out 172.16.205.11 -> 225.1.1.1: icmp: echo request
... ...
... ...
264.060974 port4 out 172.16.205.11 -> 225.1.1.1: icmp: echo request
265.060950 tunnel2 in 172.16.205.11 -> 225.1.1.1: icmp: echo request
265.060958 port4 out 172.16.205.11 -> 225.1.1.1: icmp: echo request
266.060867 tunnel2 in 172.16.205.11 -> 225.1.1.1: icmp: echo request
266.060877 port4 out 172.16.205.11 -> 225.1.1.1: icmp: echo request
267.060828 tunnel2 in 172.16.205.11 -> 225.1.1.1: icmp: echo request
267.060835 port4 out 172.16.205.11 -> 225.1.1.1: icmp: echo request
268.060836 tunnel1 in 172.16.205.11 -> 225.1.1.1: icmp: echo request
268.060854 port4 out 172.16.205.11 -> 225.1.1.1: icmp: echo request
269.060757 tunnel1 in 172.16.205.11 -> 225.1.1.1: icmp: echo request
269.060767 port4 out 172.16.205.11 -> 225.1.1.1: icmp: echo request
270.060645 tunnel1 in 172.16.205.11 -> 225.1.1.1: icmp: echo request
270.060653 port4 out 172.16.205.11 -> 225.1.1.1: icmp: echo request
```

<!-- page 1369 -->
### Example 2

In this hub and spoke example for IPv4 multicast traffic, the PIM source is behind spoke 1, and the RP is configured on the hub FortiGate. BGP is used for routing. The hub uses embedded SLA in ICMP probes to determine the health of each tunnel, allowing it to prioritize healthy IKE routes.

The receiver is on another spoke. Upon requesting a stream, source passes the traffic to the RP on the hub FortiGate, and routes the traffic to the receiver over tunnel1. If a tunnel falls out of SLA, the multicast traffic fails over to the other tunnel.

In this configuration, SD-WAN steers multicast traffic by using embedded SLA information in ICMP probes. See also Embedded SD-WAN SLA information in ICMP probes. With this feature, the hub FortiGate can use the SLA information of the spoke's health-check to control BGP and IKE routes over tunnels.

Following is an overview of how to configure the topology:

<!-- page 1370 -->

**1.** Configure the hub FortiGate. The RP is configured on the hub FortiGate. **2.** Configure the spoke FortiGate in front of the traffic receiver. **3.** Configure the spoke FortiGate in front of the PIM source.

**To configure the hub:**

**1.** Configure loopbacks hub-lo1 172.31.0.1 for BGP and hub-lo100 172.31.100.100 for health-check:

```
config system interface
    edit "hub-lo1"
        set vdom "hub"
        set ip 172.31.0.1 255.255.255.255
        set allowaccess ping
        set type loopback
        set snmp-index 82
    next
    edit "hub-lo100"
        set vdom "hub"
        set ip 172.31.100.100 255.255.255.255
        set allowaccess ping
        set type loopback
        set snmp-index 81
    next
end
```

**2.** Enable multicast routing with the following settings:

- Configure internal interface p25-v90 as RP.

- Enable interfaces for PIM sparse-mode.

```
config router multicast
    set multicast-routing enable
    config pim-sm-global
        config rp-address
            edit 1
                set ip-address 192.90.1.11
            next
        end
    end
    config interface
        edit "p11"
            set pim-mode sparse-mode
        next
        edit "p101"
            set pim-mode sparse-mode
        next
        edit "p25-v90"
            set pim-mode sparse-mode
        next
    end
end
```

**3.** Enable SD-WAN with the following settings:

<!-- page 1371 -->

- Add interfaces p11 and p101 as members.

- Configure embedded SLA health-checks to detect ICMP probes from each overlay tunnel. Prioritize based on the health of each tunnel.

```
config system sdwan
    set status enable
    config zone
        edit "virtual-wan-link"
        next
    end
    config members
        edit 1
            set interface "p11"
        next
        edit 2
            set interface "p101"
        next
    end
    config health-check
        edit "1"
            set detect-mode remote
            set remote-probe-timeout 60000
            set recoverytime 1
            set sla-id-redistribute 1
            set members 1
            config sla
                edit 1
                    set link-cost-factor latency
                    set latency-threshold 100
                    set priority-in-sla 10
                    set priority-out-sla 20
                next
            end
        next
        edit "2"
            set detect-mode remote
            set remote-probe-timeout 60000
            set recoverytime 1
            set sla-id-redistribute 1
            set members 2
            config sla
                edit 1
                    set link-cost-factor latency
                    set latency-threshold 100
                    set priority-in-sla 15
                    set priority-out-sla 25
                next
            end
        next
    end
end
```

**4.** Configure BGP to peer with neighbors. Neighbor group is configured for tunnel interface IP addresses:

<!-- page 1372 -->

```
config router bgp
    set as 65505
    set router-id 172.31.0.1
    set ibgp-multipath enable
    set additional-path enable
    set recursive-inherit-priority enable
    config neighbor-group
        edit "gr1"
            set remote-as 65505
            set update-source "hub-lo1"
            set additional-path both
            set route-reflector-client enable
        next
    end
    config neighbor-range
        edit 1
            set prefix 10.10.0.0 255.255.0.0
            set neighbor-group "gr1"
        next
        edit 66
            set prefix 172.31.0.66 255.255.255.255
            set neighbor-group "gr1"
        next
    end
    config network
        ....
        edit 90
            set prefix 192.90.0.0 255.255.0.0
        next
    end
end
```

**To configure the spoke (in front of the receiver):**

**1.** Enable multicast routing to use SD-WAN. Configure the RP address. Enable interfaces for PIM sparse-mode.

```
config router multicast
    set multicast-routing enable
    config pim-sm-global
        set spt-threshold disable
        set pim-use-sdwan enable
        config rp-address
            edit 1
                set ip-address 192.90.1.11
            next
        end
    end
    config interface
        edit "p195"
            set pim-mode sparse-mode
        next
        edit "p196"
            set pim-mode sparse-mode
        next
        edit "internal4"
            set pim-mode sparse-mode
            set static-group "225-1-1-122"
        next
    end
end
```

<!-- page 1373 -->
**2.** Configure SD-WAN with the following settings:

- Add overlay tunnel interfaces as members.

- Configure a performance SLA health-check to send ping probes to the hub.

- Configure a service rule for the PIM protocol. Use the lowest cost (SLA) strategy, and monitor with the ping health-check.

- Disable ADVPN shortcuts.

```
config system sdwan
    set status enable
    config zone
        edit "virtual-wan-link"
        next
    end
    config members
        edit 6
            set interface "p196"
        next
        edit 5
            set interface "p195"
        next
    end
    config health-check
        edit "ping"
            set server "172.31.100.100"
            set update-static-route disable
            set members 0
            config sla
                edit 1
                    set link-cost-factor latency
                    set latency-threshold 100
                next
            end
        next
    end
    config service
        edit 1
            set mode sla
            set protocol 103
            set dst "all"
            config sla
                edit "ping"
                    set id 1
                next
            end
            set priority-members 5 6
            set use-shortcut-sla disable
            set shortcut disable
        next
        edit 2
            set mode sla
            set dst "all"
            config sla
                edit "ping"
                    set id 1
                next
            end
            set priority-members 5 6
        next
    end
end
```

<!-- page 1374 -->
**3.** Configure BGP and set neighbors to the overlay gateway IP address on the hub:

```
config router bgp
    set as 65505
    set router-id 122.1.1.122
    set ibgp-multipath enable
    set additional-path enable
    config neighbor
        edit "10.10.100.254"
            set soft-reconfiguration enable
            set remote-as 65505
            set connect-timer 10
            set additional-path both
        next
        edit "10.10.101.254"
            set soft-reconfiguration enable
            set remote-as 65505
            set connect-timer 10
            set additional-path both
        next
    end
    config network
        edit 3
            set prefix 192.84.0.0 255.255.0.0
        next
    end
end
```

**4.** Configure the default gateway to use the SD-WAN zone. Other routes are for the underlay to route traffic to the hub's WAN interfaces:

<!-- page 1375 -->

```
config router static
    edit 10
        set distance 1
        set sdwan-zone "virtual-wan-link"
    next
    ....
    next
end
```

**To configure the spoke (in front of the source):**

**1.** Enable multicast routing to use SD-WAN. Configure the RP address. Enable interfaces for PIM sparse-mode:

```
config router multicast
    set multicast-routing enable
    config pim-sm-global
        set pim-use-sdwan enable
        config rp-address
            edit 1
                set ip-address 192.90.1.11
            next
        end
    end
    config interface
        edit "p198"
            set pim-mode sparse-mode
        next
        edit "p200"
            set pim-mode sparse-mode
        next
        edit "npu0_vlink0"
            set pim-mode sparse-mode
        next
    end
end
```

**2.** Configure loopback interface lo66 for BGP and sourcing SD-WAN traffic:

```
config system interface
    edit "lo66"
        set vdom "root"
        set ip 172.31.0.66 255.255.255.255
        set allowaccess ping
        set type loopback
        set snmp-index 21
    next
end
```

**3.** Configure SD-WAN:

- Add overlay tunnel interfaces as members.

- Configure a performance SLA health-check to send ping probes to the hub.

<!-- page 1376 -->

- Configure a service rule for the PIM protocol. Use the lowest cost (SLA) strategy, and monitor with the ping health-check.

- Disable the use of an ADVPN shortcut. In the following example, 11.11.11.11 is the underlay address for one of the WAN links on the hub, and 172.31.100.100 is the loopback address on the server.

```
config system sdwan
    set status enable
    config zone
        edit "virtual-wan-link"
        next
        edit "overlay"
        next
    end
    config members
        edit 1
            set interface "p198"
            set zone "overlay"
            set source 172.31.0.66
        next
        edit 2
            set interface "p200"
            set zone "overlay"
            set source 172.31.0.66
        next
    end
    config health-check
        edit "ping"
            set server "11.11.11.11"
            set members 0
            config sla
                edit 1
                    set link-cost-factor latency
                    set latency-threshold 100
                next
            end
        next
        edit "HUB"
            set server "172.31.100.100"
            set embed-measured-health enable
            set members 0
            config sla
                edit 1
                    set link-cost-factor latency
                    set latency-threshold 100
                next
            end
        next
    end
     config service
        edit 1
            set mode sla
            set protocol 103
            set dst "all"
            config sla
                edit "ping"
                    set id 1
                next
            end
            set priority-members 1 2
            set use-shortcut-sla disable
            set shortcut disable
        next
        edit 2
            set mode sla
            set dst "all"
            config sla
                edit "ping"
                    set id 1
                next
            end
            set priority-members 1 2
        next
    end
end
```

<!-- page 1377 -->
**4.** Configure BGP:

```
config router bgp
    set as 65505
    set router-id 123.1.1.123
    set ibgp-multipath enable
    set additional-path enable
    config neighbor
        edit "172.31.0.1"
            set next-hop-self enable
            set soft-reconfiguration enable
            set remote-as 65505
            set update-source "lo66"
        next
    end
    config network
        edit 3
            set prefix 192.87.0.0 255.255.0.0
        next
    end
end
```

**5.** Configure the default gateway to use the SD-WAN zone. Other routes are for the underlay to route to the hub's WAN interfaces:

```
config router static
    edit 10
        set distance 1
        set sdwan-zone "virtual-wan-link" "overlay"
    next
    ...
    next
end
```

<!-- page 1378 -->
### Example 3

In the following example for using SD-WAN rules to steer IPv6 multicast traffic, three PIM-SM enabled tunnels are configured between Spoke-1 and the Hub. The multicast source is located at Hub, and the multicast receiver is attached to Spoke-1.

This example focuses on configuration related allowing SD-WAN rules to steer IPv6 multicast traffic. Following is an overview of the configuration steps:

**1.** On the hub FortiGate, configure multicast routing for the source and the multicast RP. **2.** On the spoke FortiGate, configuring multicast routing and enable SD-WAN for steering. **3.** Verify traffic failover for the following scenarios:

- When the cost of an SD-WAN member changes

- When a link is in SLA

- When a link is out of SLA

**To configure the Hub:**

**1.** On Hub, configure multicast routing for the source and the multicast RP: In this example, `port5` is used for the multicast source, and `20000:172:16:205::1` is the IPv6 address for the RP.

```
config router multicast6
    set multicast-routing enable
    config interface
        edit "hub-phase1"
        next
        edit "hub2-phase1"
        next
        edit "port5"
        next
        edit "hub3-phase1"
        next
    end
    config pim-sm-global
        config rp-address
            edit 1
                set ip6-address 2000:172:16:205::1
            next
        end
    end
end
```

<!-- page 1379 -->
**2.** Configure the firewall policy:

```
config firewall multicast-policy6
    edit 1
        set srcintf "port5"
        set dstintf "any"
        set srcaddr "all"
        set dstaddr "all"
    next
end
```

**3.** Verify that all PIM-SM neighbors are established:

```
# get router info6 multicast pim sparse-mode neighbor
Neighbor
                            Interface
                                               Uptime/Expires
                                                                Ver
                                                                      DR
Address
                                                                      Prio/Mode
fe80::1
                            hub-phase1
                                               06:49:35/00:01:39 v2
                                                                      1 /
fe80::2
                            hub2-phase1
                                               06:49:34/00:01:42 v2
                                                                      1 /
fe80::1
                            hub3-phase1
                                               02:41:17/00:01:31 v2
                                                                      1 /
```

**To configure Spoke-1:**

**1.** On Spoke-1, configure multicast routing and enable SD-WAN for steering: In this example, `port5` is used for the multicast receiver, the use of SD-WAN for steering is enabled, and `20000:172:16:205::1` is the IPv6 address for the RP.

```
  config router multicast6
     set multicast-routing enable
     config interface
         edit "spoke11-p1"
         next
         edit "spoke12-p1"
         next
         edit "port2"
         next
         edit "spoke13-p1"
         next
     end
     config pim-sm-global
         set pim-use-sdwan enable
         config rp-address
             edit 1
                 set ip6-address 2000:172:16:205::1
             next
         end
    end
end
```

<!-- page 1380 -->
**2.** Configure the firewall policy:

```
config firewall multicast-policy6
    edit 1
        set srcintf "any"
        set dstintf "any"
        set srcaddr "all"
        set dstaddr "all"
    next
end
```

**3.** Configure SD-WAN: In this example, the `protocol` is set to `103` to match PIM-SM join/register messages.

```
config system sdwan
    set status enable
    config zone
        edit "virtual-wan-link"
        next
    end
    config members
        edit 1
            set interface "spoke11-p1"
        next
        edit 2
            set interface "spoke12-p1"
        next
        edit 3
            set interface "spoke13-p1"
        next
    end
    config health-check
        edit "1"
            set addr-mode ipv6
            set server "2000::9:0:0:1"
            set update-static-route disable
            set members 1
            config sla
                edit 1
                next
            end
        next
        edit "2"
            set addr-mode ipv6
            set server "2000::9:0:0:2"
            set update-static-route disable
            set members 2
            config sla
                edit 1
                next
            end
        next
        edit "3"
            set addr-mode ipv6
            set server "2000::9:0:0:3"
            set update-static-route disable
            set members 3
            config sla
                edit 1
                next
            end
        next
    end
    config service
        edit 1
            set name "1"
            set addr-mode ipv6
            set mode sla
            set protocol 103
            config sla
                edit "1"
                    set id 1
                next
                edit "2"
                    set id 1
                next
                edit "3"
                    set id 1
                next
            end
            set priority-members 1 2 3
            set sla-compare-method number
            set dst6 "all"
        next
    end
end
```

<!-- page 1381 -->
**4.** Verify that all PIM-SM neighbors are established:

```
# get router info6 multicast pim sparse-mode neighbor
Neighbor
                            Interface
                                               Uptime/Expires
                                                                Ver
                                                                      DR
Address
                                                                      Prio/Mode
fe80:10:10:15::253
                            spoke11-p1
                                               06:49:50/00:01:16 v2
                                                                      1 / DR
fe80:10:10:16::253
                            spoke12-p1
                                               06:49:50/00:01:26 v2
                                                                      1 / DR
fe80:10:10:17::253
                            spoke13-p1
                                               02:41:32/00:01:43 v2
                                                                      1 / DR
```

<!-- page 1382 -->
**To verify traffic failover:**

**1.** On Spoke-1, diagnose the SD-WAN service. The preferred route is spoke11-p1 to hub-phase1:

```
# diagnose sys sdwan service6
Service(1): Address Mode(IPV6) flags=0x4200 use-shortcut-sla use-shortcut
 Tie break: cfg
 Shortcut priority: 2
  Gen(1), TOS(0x0/0x0), Protocol(103): src(1->65535):dst(1->65535), Mode(sla), sla-compare-
number
  Members(3):
    1: Seq_num(1 spoke11-p1 virtual-wan-link), alive, sla(0x1), gid(0), cfg_order(0), local
cost(0), selected
                            >>>>>>> spoke11-p1 which is connected to hub-phase1 is preferred
    2: Seq_num(2 spoke12-p1 virtual-wan-link), alive, sla(0x2), gid(0), cfg_order(1), local
cost(0), selected
    3: Seq_num(3 spoke13-p1 virtual-wan-link), alive, sla(0x4), gid(0), cfg_order(2), local
cost(0), selected
  Dst6 address(1): ::/0
```

**2.** When the receiver initiates IGMP to join group `ff15::10`, view `mroute` on Spoke-1 and Hub:

- On Spoke-1: The `RPF idx` is connected to hub-phase1, indicating that PIM-SM join message follows SD-WAN service and is sent to `spoke11-p1`, and `port2` is connected to the receiver.

```
FGT_B (root)# get router info6 multicast pim sparse-mode mroute ff15::10
IP Multicast Routing Table
......
(*, ff15::10)
RP: 2000:172:16:205::1
RPF nbr: fe80:10:10:15::253
RPF idx: spoke11-p1
Upstream State: JOINED
 Local:
     port2
 Joined:
 Asserted:
FCR:
Source: 2000:172:16:205::100
 Outgoing:
     port2
 KAT timer running, 196 seconds remaining
 Packet count 168
...
```

- On the Hub: We see that `hub-phase1` is connected to spoke11-p1 on Spoke-1.

<!-- page 1383 -->

```
FGT_A (root) (Interim)# get router info6 multicast pim sparse-mode mroute ff15::10
IP Multicast Routing Table
......
(*, ff15::10)
RP: 2000:172:16:205::1
RPF nbr: ::
RPF idx: None
Upstream State: JOINED
 Local:
 Joined:
     hub-phase1
 Asserted:
FCR:
...
```

**3.** The server starts to send multicast traffic to group `ff15::10`, and Hub forwards the traffic to Spoke-1 through hub-phase1.

```
FGT_A (root) (Interim)# diagnose sniffer packet any 'host
                                                          ff15::10' 4
interfaces=[any]
filters=[host
               ff15::10]
0.637174 port5 in 2000:172:16:205::100.38823 -> ff15::10.12345: udp 46 [flowlabel 0x8ea58]
0.637228 hub-phase1 out 2000:172:16:205::100.38823 -> ff15::10.12345: udp 46 [flowlabel
0x8ea58]
```

**4.** When the cost of member spoke11-p1 and spoke12-p1 is increased, SD-WAN prefers spoke13-p1. The PIM-SM join message from Spoke-1 to RP is sent to member spoke13-p1, and multicast traffic fails over to hub3-phase1 on the Hub accordingly.

- On Spoke-1: In this example, `spoke13-p1`, which is connected to hub-phase3, is preferred.

```
FGT_B (root) (Interim)# diagnose sys sdwan service6
Service(1): Address Mode(IPV6) flags=0x4200 use-shortcut-sla use-shortcut
 Tie break: cfg
 Shortcut priority: 2
  Gen(1), TOS(0x0/0x0), Protocol(103): src(1->65535):dst(1->65535), Mode(sla), sla-
compare-number
  Members(3):
    1: Seq_num(3 spoke13-p1 virtual-wan-link), alive, sla(0x4), gid(0), cfg_order(2),
local cost(0), selected
    2: Seq_num(1 spoke11-p1 virtual-wan-link), alive, sla(0x1), gid(0), cfg_order(0),
local cost(20), selected
    3: Seq_num(2 spoke12-p1 virtual-wan-link), alive, sla(0x2), gid(0), cfg_order(1),
local cost(20), selected
  Dst6 address(1): ::/0
```

- On the Hub:

<!-- page 1384 -->

Once the cost of spoke11-p1 is increased, multicast traffic fails over to `hub2-phase1`. Once the cost of spoke12-p1 is increased, multicast traffic fails over to `hub3-phase1`.

```
FGT_A (root) (Interim)# diagnose sniffer packet any 'host
                                                          ff15::10' 4
interfaces=[any]
filters=[host
               ff15::10]
....
385.497887 port5 in 2000:172:16:205::100.41944 -> ff15::10.12345: udp 46 [flowlabel
0xa5e3d]
385.497927 hub-phase1 out 2000:172:16:205::100.41944 -> ff15::10.12345: udp 46 [flowlabel
0xa5e3d]
386.497967 port5 in 2000:172:16:205::100.41944 -> ff15::10.12345: udp 46 [flowlabel
0xa5e3d]
386.498258 hub2-phase1 out 2000:172:16:205::100.41944 -> ff15::10.12345: udp 46 [flowlabel
0xa5e3d]
387.498044 port5 in 2000:172:16:205::100.41944 -> ff15::10.12345: udp 46 [flowlabel
0xa5e3d]
...
400.499075 port5 in 2000:172:16:205::100.41944 -> ff15::10.12345: udp 46 [flowlabel
0xa5e3d]
400.499120 hub2-phase1 out 2000:172:16:205::100.41944 -> ff15::10.12345: udp 46 [flowlabel
0xa5e3d]
401.499180 port5 in 2000:172:16:205::100.41944 -> ff15::10.12345: udp 46 [flowlabel
0xa5e3d]
401.499515 hub3-phase1 out 2000:172:16:205::100.41944 -> ff15::10.12345: udp 46 [flowlabel
0xa5e3d]
402.499254 port5 in 2000:172:16:205::100.41944 -> ff15::10.12345: udp 46 [flowlabel
0xa5e3d]
402.499319 hub3-phase1 out 2000:172:16:205::100.41944 -> ff15::10.12345: udp 46 [flowlabel
0xa5e3d]
403.499330 port5 in 2000:172:16:205::100.41944 -> ff15::10.12345: udp 46 [flowlabel
0xa5e3d]
...
```

**5.** When spoke13-p1 becomes out of SLA, SD-WAN selects spoke11-p1 as the preferred member. This change redirects the PIM-SM join message from Spoke-1 to RP towards spoke11-p1, causing the multicast traffic to failover to hub-phase1 on the Hub. **6.** Conversely, when spoke13-p1 is in SLA again, it is prioritized by SD-WAN. This adjustment redirects the PIM-SM join message from Spoke-1 to RP towards spoke13-p1, triggering a failover of the multicast traffic to hub3-phase1 on the Hub.

## Use SD-WAN rules for WAN link selection with load balancing

This example covers a use case where a user has multiple WAN links and wants to optimize the WAN link selection and performance while limiting the use of more expensive and bandwidth intensive interfaces, such as 5G or LTE.

<!-- page 1385 -->

In this scenario, the user has three WAN links. The goal is to balance the load between wan1 and wan2; however, wan3, which is quite costly to operate, should only be used if both wan1 and wan2 are unavailable.

**This configuration involves the following steps:**

**1.** Configuring the SD-WAN members **2.** Configuring the manual SD-WAN rule **3.** Configuring a static route **4.** Configuring a firewall policy for SD-WAN **5.** Verifying the configuration

### Configuring the SD-WAN members

SD-WAN must be enabled first, and member interfaces must be selected and added to a zone. See Underlay on page 1167 for more information.

**To configure the SD-WAN members in the GUI:**

**1.** Configure the wan1, wan2, and wan3 interfaces (see Interface settings on page 239 for more details). **a.** Set the wan1 interface *IP/Netmask* to *172.16.200.1 255.255.255.0*. **b.** Set the wan2 interface *IP/Netmask* to *10.1.100.1 255.255.255.0*. **c.** Set the wan3 interface *IP/Netmask* to *13.13.13.1 255.255.255.0*. **2.** Go to *Network > SD-WAN*, select the *SD-WAN Zones* tab, and click *Create New > SD-WAN Member*. **3.** Configure the wan1 SD-WAN member: **a.** Set the *Interface* to *wan1*. **b.** Leave the *SD-WAN Zone* as *virtual-wan-link*. **c.** Set the *Gateway* to *172.16.200.254*. **d.** Set the *Status* to *Enable* **e.** Click *OK*. **4.** Repeat step 3 for wan2 and wan3. **a.** For wan2, set the *Gateway* to the ISP’s gateway, *10.1.100.254*. **b.** For wan3, set the *Gateway* to the ISP’s gateway, *13.13.13.254*.

<!-- page 1386 -->

**To configure the SD-WAN members in the CLI:**

```
config system sdwan
    set status enable
    config zone
        edit "virtual-wan-link"
        next
    end
    config members
        edit 1
            set interface "wan1"
            set gateway 172.16.200.254
        next
        edit 2
            set interface "wan2"
            set gateway 10.1.100.254
        next
        edit 3
            set interface "wan3"
            set gateway 13.13.13.254
        next
    end
end
```

### Configuring the manual SD-WAN rule

SD-WAN rules define specific routing options to route traffic to an SD-WAN member. See SD-WAN rules on page 1262 and Manual strategy on page 1282 for more information.

**To configure a manual SD-WAN rule in the GUI:**

**1.** Go to *Network > SD-WAN*, select the *SD-WAN Rules* tab, and click *Create New*. **2.** Configure the following settings:

| **Name** | *test* |
|---|---|
| **Source > Address** | *all* |
| **Destination > Address** | *all* |
| **Interface selection strategy** | *Manual* |
| **Interface preference** | *wan1*, *wan2* |
| **Load balancing** | Enable this setting. |

**3.** Configure the other settings as needed. **4.** Click *OK*.

<!-- page 1387 -->

**To configure a manual SD-WAN rule in the CLI:**

```
config system sdwan
    config service
        edit 1
            set name "test"
            set load-balance enable
            set dst "all"
            set src "all"
            set priority-members 1 2
        next
    end
end
```

### Configuring a static route

A default route for SD-WAN must be configured. See Routing on page 1168 for more information.

**To configure a static route for SD-WAN in the GUI:**

**1.** Go to *Network > Static Routes* and click *Create New*. The *New Static Route* page opens. **2.** Set the *Destination* to *Subnet*, and leave the IP address and subnet mask as *0.0.0.0/0.0.0.0*. **3.** Set the *Interface* to the SD-WAN zone, *virtual-wan-link*. **4.** *Set the Status to Enabled.* **5.** Click *OK*.

**To configure a static route for SD-WAN in the CLI:**

```
config router static
    edit 1
        set distance 1
        set sdwan-zone "virtual-wan-link"
    next
end
```

### Configuring a firewall policy for SD-WAN

A firewall policy must be configured that allows traffic from the organization's internal network to the SD-WAN zone. See Security on page 1169 for more information.

**To configure the firewall policy for SD-WAN in the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **2.** Configure the following settings:

| **Name** | *sd-wan* |
|---|---|

<!-- page 1388 -->

| **Incoming interface** | *port1* |
|---|---|
| **Outgoing interface** | *virtual-wan-link* |
| **Source** | *all* |
| **Destination** | *all* |
| **Schedule** | *always* |
| **Service** | *ALL* |
| **Action** | *ACCEPT* |
| **NAT** | Enable and select *NAT*. |
| **IP Pool Configuration** | *Use Outgoing Interface Address* |
| **Enable this policy** | Enable this setting. |

**3.** Configure the other settings as needed. **4.** Click *OK*.

**To configure the firewall policy for SD-WAN in the CLI:**

```
config firewall policy
    edit 1
        set name "sd-wan"
        set srcintf "port1"
        set dstintf "virtual-wan-link"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set nat enable
    next
end
```

### Verifying the configuration

**To verify the SD-WAN member status:**

```
# diagnose sys sdwan member
Member(1): interface: wan1, flags=0x0 , gateway: 172.16.200.254, priority: 1 1024, weight: 0
Member(2): interface: wan2, flags=0x0 , gateway: 10.1.100.254, priority: 1 1024, weight: 0
Member(3): interface: wan3, flags=0x0 , gateway: 13.13.13.254, priority: 1 1024, weight: 0
```

<!-- page 1389 -->
**To verify the configuration when both wan1 and wan2 are up:**

**1.** Verify the SD-WAN service rules status:

```
# diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x24200 use-shortcut-sla use-shortcut
 Tie break: cfg
  Gen(1), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(manual
                                                                              hash-
mode=round-robin)
  Members(2):
    1: Seq_num(2 wan2 virtual-wan-link), alive, gid(1), selected
    2: Seq_num(1 wan1 virtual-wan-link), alive, gid(1), selected
  Src address(1):
        0.0.0.0-255.255.255.255
  Dst address(1):
        0.0.0.0-255.255.255.255
```

This output indicates that both wan1 and wan2 are operational. **2.** Verify the policy route list:

```
# diagnose firewall proute list
list route policy info(vf=root):
id=2130706433(0x7f000001) vwl_service=1(test) vwl_mbr_seq=1 2 dscp_tag=0xfc 0xfc flags=0x10
load-balance hash-mode=round-robin
                                    tos=0x00 tos_mask=0x00 protocol=0 port=src(0->0):dst(0->0)
iif=0(any)
path(2): oif=3(wan1) num_pass=0, oif=6(wan2) num_pass=0
source(1): 0.0.0.0-255.255.255.255
destination(1): 0.0.0.0-255.255.255.255
hit_count=154 last_used=2023-11-09 06:16:
```

This output indicates that both wan1 and wan2 are used to steer traffic.

**To verify the configuration when wan2 is down and wan1 is up:**

**1.** Verify the SD-WAN service rules status:

```
# diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x24200 use-shortcut-sla use-shortcut
 Tie break: cfg
  Gen(1), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(manual
                                                                              hash-
mode=round-robin)
  Members(2):
    1: Seq_num(1 wan1 virtual-wan-link), alive, gid(1), selected
    2: Seq_num(2 wan2 virtual-wan-link), dead, gid(1)
  Src address(1):
        0.0.0.0-255.255.255.255
  Dst address(1):
        0.0.0.0-255.255.255.255
```

<!-- page 1390 -->
This output indicates that wan1 is operational, and wan2 is not. **2.** Verify the policy route list:

```
# diagnose firewall proute list
list route policy info(vf=root):
id=2130706433(0x7f000001) vwl_service=1(test) vwl_mbr_seq=1 dscp_tag=0xfc 0xfc flags=0x10
load-balance hash-mode=round-robin
                                    tos=0x00 tos_mask=0x00 protocol=0 port=src(0->0):dst(0->0)
iif=0(any)
path(1): oif=3(wan1) num_pass=0
source(1): 0.0.0.0-255.255.255.255
destination(1): 0.0.0.0-255.255.255.255
hit_count=482 last_used=2023-11-09 06:27:08
```

This output indicates that wan1 is used to steer traffic.

**To verify the configuration when wan1 is down and wan2 is up:**

**1.** Verify the SD-WAN service rules status:

```
# diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x24200 use-shortcut-sla use-shortcut
 Tie break: cfg
  Gen(1), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(manual
                                                                              hash-
mode=round-robin)
  Members(2):
    1: Seq_num(2 wan2 virtual-wan-link), alive, gid(1), selected
    2: Seq_num(1 wan1 virtual-wan-link), dead, gid(1)
  Src address(1):
        0.0.0.0-255.255.255.255
  Dst address(1):
        0.0.0.0-255.255.255.255
```

This output indicates that wan2 is operational, and wan1 is not. **2.** Verify the policy route list:

```
# diagnose firewall
                     proute list
list route policy info(vf=root):
id=2130706433(0x7f000001) vwl_service=1(test) vwl_mbr_seq=2 dscp_tag=0xfc 0xfc flags=0x10
load-balance has
h-mode=round-robin
                    tos=0x00 tos_mask=0x00 protocol=0 port=src(0->0):dst(0->0) iif=0(any)
path(1): oif=6(wan2) num_pass=0
source(1): 0.0.0.0-255.255.255.255
destination(1): 0.0.0.0-255.255.255.255
hit_count=903 last_used=2023-11-09 06:41:55
```

This output indicates that wan2 is used to steer traffic.

<!-- page 1391 -->

**To verify the configuration when both wan1 and wan2 down, and traffic is steered using wan3:**

```
# diagnose sniffer packet wan3
Using Original Sniffing Mode
interfaces=[wan3]
filters=[none]
3.144417 13.13.13.1.52665 -> 204.79.197.239.443: 1610731732 ack 236747780
3.155250 204.79.197.239.443 -> 13.13.13.1.52665: ack 1610731733
5.047264 13.13.13.1.52613 -> 20.185.212.106.443: 1421254032 ack 3784884456
5.126008 20.185.212.106.443 -> 13.13.13.1.52613: ack 1421254033
```

This output indicates that wan3 is used to steer traffic.

**To verify the configuration when either wan1 or wan2 is restored, and traffic ceases to be steered through wan3:**

**1.** Verify the SD-WAN service rules status:

```
# diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x24200 use-shortcut-sla use-shortcut
 Tie break: cfg
  Gen(1), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(manual
                                                                              hash-
mode=round-robin)
  Members(2):
    1: Seq_num(1 wan1 virtual-wan-link), alive, gid(1), selected
    2: Seq_num(2 wan2 virtual-wan-link), dead, gid(1)
  Src address(1):
        0.0.0.0-255.255.255.255
  Dst address(1):
        0.0.0.0-255.255.255.255
```

This output indicates that wan1 is operational. **2.** Verify the policy route list:

```
# diagnose firewall
                     proute list
list route policy info(vf=root):
id=2130706433(0x7f000001) vwl_service=1(test) vwl_mbr_seq=1 dscp_tag=0xfc 0xfc flags=0x10
load-balance has
h-mode=round-robin
                    tos=0x00 tos_mask=0x00 protocol=0 port=src(0->0):dst(0->0) iif=0(any)
path(1): oif=3(wan1) num_pass=0
source(1): 0.0.0.0-255.255.255.255
destination(1): 0.0.0.0-255.255.255.255
hit_count=986 last_used=2023-11-09 06:45:13
```

This output indicates that wan1 is used to steer traffic.

<!-- page 1392 -->

## Ensuring SD-WAN prioritizes healthy SD-WAN members

When using the SD-WAN rule option `set tie-break fib-best-match`, traffic that matches this rule will be sent through member(s) with the best FIB match for the destination. This can result in traffic taking unhealthy links.

When combined with the setting `set minimum-sla-meet-members 1`, SD-WAN rules will prioritize members that are in-SLA, and use the FIB to select the best path if there are multiple members within SLA.

Example use cases:

**1.** In multi-hub environments where each hub provides access to a resource, one hub may be preferred over the other. When both hubs are in-SLA, the FIB can be used to prefer one hub over the other. If the preferred hub is not in SLA, the secondary hub (though less preferred) will be used as it is in SLA. **2.** When using ADVPN, if the shortcut tunnels and the spoke-to-hub tunnels are both in SLA, spoke-to-spoke traffic will prefer ADVPN shortcut tunnels as they will be the best according to the FIB. If the shortcut tunnels are out of SLA, the spoke-to-hub tunnel (though less preferred) will be used as it is in SLA.

```
config system sdwan
    ...
    config members
        edit 1
            set interface "port3"
            set zone "WAN1"
        next
        edit 2
            set interface "port4"
            set zone "WAN2"
        next
        edit 3
            set interface "HUB1-VPN1"
            set zone "HUB1"
            set cost 10
            ...
        next
        edit 4
            set interface "HUB1-VPN1-2"
            set zone "HUB1"
            set cost 11
            ...
        next
        edit 5
            set interface "HUB2-VPN1"
            set zone "HUB2"
            set cost 20
            ...
        next
        edit 6
            set interface "HUB2-VPN1-2"
            set zone "HUB2"
            set cost 21
            ...
        next
    end
    ...
    config service
        edit 1
            set name "HUB"
            set mode sla
            set minimum-sla-meet-members 1
            set dst "Datacenter"
            set src "all"
            config sla
                edit "HUB"
                    set id 1
                next
            end
            set priority-members 3 4 5 6
            set tie-break fib-best-match
        next
    end
end
```

<!-- page 1393 -->
## Use underlay bandwidth to make traffic steering decisions

The option is available to allow load-balance service with hash-mode inbandwidth, outbandwidth, or bibandwidth to steer traffic based on shared underlay available bandwidth or individual overlay available bandwidth.

The `config service command` includes the following relevant options:

```
config system sdwan
    config service
        edit < num>
            set load-balance enable
            set hash-mode {round-robin | source-ip-based | source-dest-ip-based | inbandwidth |
outbandwidth | bibandwidth}
            set bandwidth-type {overlay* | underlay}
        next
    end
end
```

| **Option** | **Description** |
|---|---|
| `hash-mode {round-robin \|` `source-ip-based \| source-` `dest-ip-based \|` `inbandwidth \| outbandwidth` `\| bibandwidth}` | Hash algorithm for selected priority members for load-balance mode. Available when `load-balance` is enabled. Choose from: • `inbandwidth`: All traffic are distributed to a selected interface with most available bandwidth for incoming traffic. • `outbandwidth`: All traffic are distributed to a selected interface with most available bandwidth for outgoing traffic. • `bibandwidth`: All traffic are distributed to a selected interface with most |
| **Option** | **Description** |
|  | available bandwidth for both incoming and outgoing traffic. |
| `bandwidth-type {overlay* \|` `underlay}` | Overlay/underlay type of bandwidth (default = overlay). |

<!-- page 1394 -->

### Example

This example demonstrates how to use the underlay bandwidth to make traffic steering decisions for SD-WAN. In summary:

- Spoke-1 has four overlays: H1_T11, H1_T12, H1_T21, and H1_T22.

- H1_T11 and H1_T12 are associated with the same underlay port1, and H1_T21 and H1_T22 are associated with the same underlay port2.

- The load-balance service with `hash-mode bibandwidth` is configured on Spoke-1 to steer traffic on all four overlays.

- The overlay that is associated with the underlay with most available bandwidth is intended to carry traffic.

**To configure Spoke-1:**

**1.** Set the estimated bandwidth for upstream and downstream direction on each underlay and overlay:

```
config system interface
    edit "port1"
        ...
        set estimated-upstream-bandwidth 100000
        set estimated-downstream-bandwidth 100000
        ...
    next
    edit "port2"
        ...
        set estimated-upstream-bandwidth 50000
        set estimated-downstream-bandwidth 50000
        ...
    next
    edit "H1_T11"
        ...
        set estimated-upstream-bandwidth 90000
        set estimated-downstream-bandwidth 90000
         ...
    next
    edit "H1_T12"
        set estimated-upstream-bandwidth 90000
        set estimated-downstream-bandwidth 90000
    next
    edit "H1_T21"
        ...
        set estimated-upstream-bandwidth 40000
        set estimated-downstream-bandwidth 40000
    next
    edit "H1_T22"
        ...
        set estimated-upstream-bandwidth 40000
        set estimated-downstream-bandwidth 40000
        ...
    next
end
```

<!-- page 1395 -->
**2.** Configure SD-WAN with load-balancing enabled and `hash-mode` set to `bibandwidth`:

```
config system sdwan
    set status enable
    config zone
        edit "virtual-wan-link"
        next
        edit "overlay"
        next
        edit "underlay"
        next
    end
    config members
        edit 1
            set interface "port1"
            set zone "underlay"
        next
        edit 2
            set interface "port2"
            set zone "underlay"
            set gateway 172.31.3.6
        next
        edit 3
            set interface "H1_T11"
            set zone "overlay"
            set source 172.31.0.65
        next
        edit 4
            set interface "H1_T12"
            set zone "overlay"
            set source 172.31.0.65
        next
        edit 5
            set interface "H1_T21"
            set zone "overlay"
            set source 172.31.0.65
        next
        edit 6
            set interface "H1_T22"
            set zone "overlay"
            set source 172.31.0.65
        next
    end
    config health-check
        edit "HUB"
            set server "8.8.4.4"
            set update-static-route disable
            set members 3 4 5 6
            config sla
                edit 1
                    set link-cost-factor latency
                    set latency-threshold 100
                next
            end
        next
    end
    config service
        edit 1
            set name "1"
            set load-balance enable
            set mode sla
            set hash-mode bibandwidth
            set dst "all"
            set src "CORP_LAN"
            config sla
                edit "HUB"
                    set id 1
                next
            end
            set priority-members 3 4 5 6
        next
    end
end
```

<!-- page 1396 -->
**3.** By default, the service references the overlay available bandwidth:

<!-- page 1397 -->

```
Branch1_A_FGT (root) (Interim)# diagnose sys sdwan
                                                   service4
Service(1): Address Mode(IPV4) flags=0x24200 use-shortcut-sla use-shortcut load-balance
 Tie break: cfg
 Shortcut priority: 2
  Gen(1), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(sla hash-
mode=bibandwidth)
  Members(4):
    1: Seq_num(3 H1_T11 overlay), alive, sla(0x1), gid(2), num of pass(1), bibandwidth:
179995Kbps, selected
                                             // 90000 + 90000 = 180000
    2: Seq_num(4 H1_T12 overlay), alive, sla(0x1), gid(2), num of pass(1), bibandwidth:
179992Kbps, selected
                                             // 90000 + 90000 = 180000
    3: Seq_num(5 H1_T21 overlay), alive, sla(0x1), gid(2), num of pass(1), bibandwidth:
79997Kbps, selected
                                              // 40000 + 40000 = 80000
    4: Seq_num(6 H1_T22 overlay), alive, sla(0x1), gid(2), num of pass(1), bibandwidth:
79997Kbps, selected
                                              // 40000 + 40000 = 80000
  Src address(1):
        10.0.0.0-10.255.255.255
  Dst address(1):
        0.0.0.0-255.255.255.255
```

**4.** Configure underlay as `bandwidth-type` to have the service refer to underlay available bandwidth:

```
config sys sdwan
    config service
        edit 1
            set bandwidth-type underlay
        next
    end
end
```

**5.** Check the service. H1_T11/H1_12 has more available bibandwidth. H1_T11 is configured before H1_12, so H1_T11 is preferred.

```
Branch1_A_FGT (root) (Interim)# diagnose sys sdwan
                                                   service4
Service(1): Address Mode(IPV4) flags=0xa4200 use-shortcut-sla use-shortcut load-balance
 Tie break: cfg
 Shortcut priority: 2
  Gen(1), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(sla hash-
mode=bibandwidth)
  Members(4):
    1: Seq_num(3 H1_T11 overlay), alive, sla(0x1), gid(2), num of pass(1), bibandwidth:
199979Kbps, selected
                             // 100000 + 100000 = 200000
    2: Seq_num(4 H1_T12 overlay), alive, sla(0x1), gid(2), num of pass(1), bibandwidth:
199979Kbps, selected
                             // 100000 + 100000 = 200000
    3: Seq_num(5 H1_T21 overlay), alive, sla(0x1), gid(2), num of pass(1), bibandwidth:
99990Kbps, selected
                              // 50000 + 50000 = 100000
    4: Seq_num(6 H1_T22 overlay), alive, sla(0x1), gid(2), num of pass(1), bibandwidth:
99990Kbps, selected
                              // 50000 + 50000 = 100000
  Src address(1):
        10.0.0.0-10.255.255.255
  Dst address(1):
        0.0.0.0-255.255.255.255
```

<!-- page 1398 -->
**6.** Send around 83M traffic from the client to server, and check the SD-WAN status. 83M traffic goes through H1_T11:

```
Branch1_A_FGT (root) (Interim)# diagnose sys sdwan intf-sla-log H1_T11
Timestamp: Wed Sep 24 11:34:44 2025, ifn: H1_T11, used inbandwidth: 10548bps, used
outbandwidth: 82640376bps, used bibandwidth: 82650924bps, tx bytes: 28265816236bytes, rx
bytes: 10078621bytes.
Timestamp: Wed Sep 24 11:34:54 2025, ifn: H1_T11, used inbandwidth: 7029bps, used
outbandwidth: 82321898bps, used bibandwidth: 82328927bps, tx bytes: 28367910559bytes, rx
bytes: 10078621bytes.
Branch1_A_FGT (root) (Interim)# diagnose sys sdwan intf-sla-log H1_T12
Timestamp: Wed Sep 24 11:36:35 2025, ifn: H1_T12, used inbandwidth: 2333bps, used
outbandwidth: 5032bps, used bibandwidth: 7365bps, tx bytes: 2862896972bytes, rx bytes:
6317363bytes.
Timestamp: Wed Sep 24 11:36:45 2025, ifn: H1_T12, used inbandwidth: 3464bps, used
outbandwidth: 5331bps, used bibandwidth: 8795bps, tx bytes: 2862903397bytes, rx bytes:
6324431bytes.
Branch1_A_FGT (root) (Interim)# diagnose sys sdwan intf-sla-log H1_T21
Timestamp: Wed Sep 24 11:39:05 2025, ifn: H1_T21, used inbandwidth: 2392bps, used
outbandwidth: 1468bps, used bibandwidth: 3860bps, tx bytes: 35828418453bytes, rx bytes:
4425608bytes.
Timestamp: Wed Sep 24 11:39:15 2025, ifn: H1_T21, used inbandwidth: 1580bps, used
outbandwidth: 1340bps, used bibandwidth: 2920bps, tx bytes: 35828419813bytes, rx bytes:
4425608bytes.
Branch1_A_FGT (root) (Interim)# diagnose sys sdwan intf-sla-log H1_T22
Timestamp: Wed Sep 24 11:39:35 2025, ifn: H1_T22, used inbandwidth: 1580bps, used
outbandwidth: 778bps, used bibandwidth: 2358bps, tx bytes: 54580737167bytes, rx bytes:
7183126bytes.
Timestamp: Wed Sep 24 11:39:45 2025, ifn: H1_T22, used inbandwidth: 2371bps, used
outbandwidth: 869bps, used bibandwidth: 3240bps, tx bytes: 54580738499bytes, rx bytes:
7188066bytes.
```

83M traffic goes through H1_T11's underlay:

```
Branch1_A_FGT (root) (Interim)# diagnose sys sdwan intf-sla-log port1
Timestamp: Wed Sep 24 11:40:35 2025, ifn: port1, used inbandwidth: 12103bps, used
outbandwidth: 86314630bps, used bibandwidth: 86326733bps, tx bytes: 36450897420bytes, rx
bytes: 18861999bytes.
Timestamp: Wed Sep 24 11:40:45 2025, ifn: port1, used inbandwidth: 12126bps, used
outbandwidth: 86321860bps, used bibandwidth: 86333986bps, tx bytes: 36558788532bytes, rx
bytes: 18877396bytes.
Branch1_A_FGT (root) (Interim)# diagnose sys sdwan intf-sla-log port2
Timestamp: Wed Sep 24 11:41:46 2025, ifn: port2, used inbandwidth: 4652bps, used outbandwidth:
5278bps, used bibandwidth: 9930bps, tx bytes: 94847045244bytes, rx bytes: 18330597bytes.
Timestamp: Wed Sep 24 11:41:56 2025, ifn: port2, used inbandwidth: 4728bps, used outbandwidth:
5375bps, used bibandwidth: 10103bps, tx bytes: 94847052353bytes, rx bytes: 18336819bytes.
```

<!-- page 1399 -->
For H1_T11, the underlay available bandwidth (roughly 200000 - 86333.986) is referenced. Although traffic is not on H1_T12, its underlay available bandwidth (roughly 200000 - 86333.986)  is referenced as well.

```
Branch1_A_FGT (root) (Interim)# diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0xa4200 use-shortcut-sla use-shortcut load-balance
 Tie break: cfg
 Shortcut priority: 2
  Gen(1), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(sla hash-
mode=bibandwidth)
  Members(4):
    1: Seq_num(3 H1_T11 overlay), alive, sla(0x1), gid(2), num of pass(1), bibandwidth:
113673Kbps,
selected
    2: Seq_num(4 H1_T12 overlay), alive, sla(0x1), gid(2), num of pass(1), bibandwidth:
113673Kbps, selected
    3: Seq_num(5 H1_T21 overlay), alive, sla(0x1), gid(2), num of pass(1), bibandwidth:
99990Kbps, selected
    4: Seq_num(6 H1_T22 overlay), alive, sla(0x1), gid(2), num of pass(1), bibandwidth:
99990Kbps, selected
  Src address(1):
        10.0.0.0-10.255.255.255
  Dst address(1):
        0.0.0.0-255.255.255.255.
```

**7.** Make H1_T11 out-of-sla. H1_T12 will be preferred as expected because it has more available bibandwidth within all in-sla members:

```
Branch1_A_FGT (root) (Interim)# diagnose sys sdwan
                                                   service4
Service(1): Address Mode(IPV4) flags=0xa4200 use-shortcut-sla use-shortcut load-balance
 Tie break: cfg
 Shortcut priority: 2
  Gen(2), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(sla hash-
mode=bibandwidth)
  Members(4):
    1: Seq_num(4 H1_T12 overlay), alive, sla(0x1), gid(2), num of pass(1), bibandwidth:
113673Kbps, selected
    2: Seq_num(5 H1_T21 overlay), alive, sla(0x1), gid(2), num of pass(1), bibandwidth:
99990Kbps, selected
    3: Seq_num(6 H1_T22 overlay), alive, sla(0x1), gid(2), num of pass(1), bibandwidth:
99990Kbps, selected
    4: Seq_num(3 H1_T11 overlay), alive, sla(0x0), gid(1), num of pass(0), bibandwidth:
113673Kbps, selected
  Src address(1):
        10.0.0.0-10.255.255.255
  Dst address(1):
        0.0.0.0-255.255.255.255
```

<!-- page 1400 -->
