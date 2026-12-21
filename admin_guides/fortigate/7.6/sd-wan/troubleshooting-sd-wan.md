---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "SD-WAN"
title: "Troubleshooting SD-WAN"
pages: [1528, 1562]
---

# Troubleshooting SD-WAN

<!-- page 1528 -->

The following topics provide instructions on SD-WAN troubleshooting:

- Troubleshooting workflow on page 1528

- Command map on page 1529

- Common failure patterns on page 1529

- SD-WAN related diagnose commands on page 1530

- Tracking SD-WAN sessions on page 1550

- Understanding SD-WAN related logs on page 1551

- Using SNMP to monitor health check on page 1554

- SD-WAN related diagnose command examples on page 1557

## Troubleshooting workflow

Use the following progression to reduce time to root cause and to correlate outputs across control-plane and data-plane tools:

- SLA or member state issue: Start with `diagnose sys sdwan health-check`, `diagnose sys link-monitor status`, and `diagnose sys` `link-monitor interface <interface>`.

- Wrong path or unexpected member selection Validate the control plane using `diagnose sys sdwan service4` or `diagnose sys sdwan service6`, then validate the installed policy-route view with `diagnose firewall proute list` and `diagnose ip proute` `match <dst> <src> <incoming-intf> <proto> <dport> <sport>`.

- Traffic not following the expected path:

<!-- page 1529 -->

Filter and inspect the session table with `diagnose sys session filter` and `diagnose sys session list` to confirm `sdwan_service_id` and `sdwan_mbr_seq`.

- Traffic dropped or misrouted: Use `diagnose debug flow` with appropriate filters and correlate the result with `diagnose sniffer packet`.

- Overlay member issue or ADVPN shortcut issue: Validate tunnel health with `diagnose vpn ike gateway list` and `diagnose vpn tunnel list` before assuming an SD-WAN rule problem.

- Route installation or recursion issue: Validate the routing table and forwarding table with `get router info routing-table all`, `get router` `info routing-table database`, `get router info kernel`, and `diagnose ip route list`.

## Command map

| **Goal** | **Primary command** | **Correlate with** |
|---|---|---|
| Check SLA health | `diagnose sys sdwan health-check` | • `diagnose sys link-monitor status` • `diagnose sys link-monitor` `interface` |
| Check SD-WAN member state | `diagnose sys sdwan member` | • `diagnose sys sdwan zone` |
| Check IPv4 rule selection | `diagnose sys sdwan service4` | • `diagnose firewall proute list` • `diagnose ip proute match` |
| Check IPv6 rule selection | `diagnose sys sdwan service6` | • `diagnose firewall proute list` |
| Confirm actual path used by a flow | `diagnose sys session list` | • `diagnose debug flow` • `diagnose sniffer packet` |
| Validate routing outcome | `get router info routing-table all` | • `get router info kernel` • `diagnose ip route list` |
| Validate overlay health | `diagnose vpn ike gateway list` | • `diagnose vpn tunnel list` • `diagnose vpn tunnel fec` |
| Deep SLA or daemon troubleshooting | `diagnose test application lnkmtd 2` | • `diagnose debug application link-` `monitor -1` • `diagnose debug application sdwan` `-1` |

## Common failure patterns

- SLA healthy but traffic uses the wrong member: Check `diagnose sys sdwan service4` or `service6`, then confirm the installed decision with `diagnose` `firewall proute list` and `diagnose ip proute match`.

<!-- page 1530 -->

- SLA flapping: Check `diagnose sys link-monitor interface <interface>` and `diagnose test application lnkmtd 2` for probe state, fail counters, and target reachability.

- Session exists but return traffic is missing: Correlate `diagnose sys session list` with `diagnose sniffer packet` and verify the tunnel and route on the return path.

- Tunnel is up but the SD-WAN member is not selected: Validate health-check association, member mapping, and whether the tunnel is in SLA using `diagnose sys` `sdwan health-check` and `diagnose vpn tunnel list`.

- Route looks correct in the routing table but forwarding is still wrong: Compare the RIB and FIB views with `get router info routing-table all`, `get router info kernel`, and `diagnose ip route list`.

## SD-WAN related diagnose commands

- SD-WAN health and member status on page 1530

- Additional SLA, link monitor, and probe diagnostics on page 1535

- Additional SD-WAN rule validation on page 1537

- Session filter refinements on page 1538

- Routing validation on page 1540

- Advanced SD-WAN debug on page 1542

- SD-WAN rule (service) evaluation on page 1543

- IPsec and ADVPN diagnostics on page 1546

- Debug flow (routing and policy decisions) on page 1548

- Packet capture on page 1549

- Overlay packet loss and FEC on page 1549

For more examples, see SD-WAN related diagnose command examples on page 1557.

### SD-WAN health and member status

### diagnose sys sdwan health-check

**Description**

Displays Performance SLA status per SD-WAN member, including packet loss, latency, jitter, and alive/dead state. You may specify a health-check name at the end of the command to filter the output to a specific SLA.

**Use case**

- SLA appears down or flapping.

- Traffic not selecting expected member.

- Verifying SLA thresholds and probe behavior.

<!-- page 1531 -->

**Example**

```
# diagnose sys sdwan health-check
Health Check(HUB1_HC):
Seq(1 HUB1-VPN1): state(alive), packet-loss(0.000%), latency(23.917), jitter(0.156), mos(4.392),
custom_profile(0.000), bandwidth-up(9999999), bandwidth-dw(9999999), bandwidth-bi(19999998), sla_
map=0x1
Seq(2 HUB1-VPN2): state(alive), packet-loss(0.000%), latency(13.894), jitter(0.174), mos(4.397),
custom_profile(0.000), bandwidth-up(9999999), bandwidth-dw(9999999), bandwidth-bi(19999998), sla_
map=0x1
```

**Interpretation**

• state (dead): Member excluded from SD-WAN rule selection.

• High latency/loss: SLA threshold exceeded.

• sla_map reflects SLA linkage to SD-WAN rules.

### diagnose sys sdwan health-check remote

**Description**

Used on hub FortiGates to display passive remote statistics received from spokes and whether the remote entry is in or out of SLA. You may specify a health-check name at the end of the command to filter the output to a specific SLA.

**Use case**

- SLA appears down or flapping

- Traffic not selecting expected member

- Verifying SLA thresholds and probe behavior

- Remote SLA troubleshooting in hub/spoke designs.

**Example**

```
  # diagnose sys sdwan health-check remote
  Remote Health Check: Remote_HC(1)
   Passive remote statistics of EDGE_T1(46):
   EDGE_T1_0(10.0.0.20): timestamp=06-12 14:19:26, src=172.31.0.65, latency=60.249, jitter=0.031,
  pktloss=0.000%, mos=4.373, SLA id=1(remote), rmt_ver=2, rmt_sla=out, rmt_prio=20
   EDGE_T1_1(172.31.0.66): timestamp=06-12 14:19:26, src=172.31.0.66, latency=80.222, jitter=0.021,
  pktloss=0.000%, mos=4.361, SLA id=1(remote), rmt_ver=2, rmt_sla=out, rmt_prio=40
  Remote Health Check: Remote_HC(2)
   Passive remote statistics of EDGE_T2(47):
   EDGE_T2_0(10.0.0.15): timestamp=06-12 14:19:26, src=172.31.0.66, latency=0.205, jitter=0.011,
  pktloss=0.000%, mos=4.404, SLA id=1(pass), rmt_ver=2, rmt_sla=in, rmt_prio=35
  EDGE_T2_1(172.31.0.65): timestamp=06-12 14:19:26, src=172.31.0.65, latency=0.215, jitter=0.009,
pktloss=0.000%, mos=4.404, SLA id=1(pass), rmt_ver=2, rmt_sla=in, rmt_prio=15
```

<!-- page 1532 -->
**Interpretation**

- rmt_ver=2 indicates that SLA information, SLA status, and overlay priority have been received.

- rmt_sla=out indicates that received SLA status is out of SLA.

- rmt_sla=in indicates that received SLA status is in SLA.

- rmt_prio indicates the received overlay priority value.

- EDGE_T1_0 is to H1_T11 on Spoke_1, and EDGE_T1_1 is to H1_T11 on Spoke_2.

- EDGE_T2_1 is to H1_T22 on Spoke_1, and EDGE_T1_0 is to H1_T22 on Spoke_2.

### diagnose sys sdwan member

**Description**

Displays SD-WAN member interfaces and operational state.

**Use case**

- Confirm members are active and part of SD-WAN.

- Validate zone/member mapping.

**Example**

```
# diagnose sys sdwan member
Member(1): type: 0, transport-group: 0, interface: port1, flags=0x0, source 10.198.1.2, priority:
1 1024, weight: 0
Member(2): type: 0, transport-group: 0, interface: port2, flags=0x0, source 10.198.2.2, priority:
1 1024, weight: 0
Member(3): type: 0, transport-group: 0, interface: HUB1-VPN1, flags=0xd may_child, gateway:
10.198.5.2, peer: 10.10.31.253, exch: 10.10.0.2, local: 10.198.1.2, source 10.10.0.2, priority: 1
1024, weight: 0
Member(4): type: 0, transport-group: 0, interface: HUB1-VPN2, flags=0xd may_child, gateway:
10.198.6.2, peer: 10.10.63.253, exch: 10.10.32.1, local: 10.198.2.2, source 10.10.32.1, priority:
1 1024, weight: 0
```

**Interpretation**

- status=up required for participation in selection

- Missing member: misconfiguration or interface issue

<!-- page 1533 -->

**More examples**

### diagnose sys sdwan zone

**Description**

Displays SD-WAN zone information.

**Use case**

- Identify SD-WAN members and assigned zones.

**Example**

```
# diagnose sys sdwan zone
Zone HUB1 index=4
         members(2): 19(HUB1-VPN1) 20(HUB1-VPN2)
Zone WAN1 index=2
         members(1): 3(port1)
Zone WAN2 index=3
         members(1): 4(port2)
Zone virtual-wan-link index=1
         members(0):
```

**Interpretation**

Confirms zone members and their index.

### diagnose test application lnkmtd 2

**Description**

Displays detailed information on configured performance SLAs, such as protocol used, state, and addresses used (src & dst).

**Use case**

- Verify the IP addresses used for the health-checks (src and dst).

- Provides deeper visibility compared to `diagnose sys sdwan health-check`.

- Review how many times the health-check has failed. Can provide insight to SLA instability.

**Example**

```
# diagnose test application lnkmtd 2
num of vf=1
--------dump lnkmt vf=0(root)----------
num of registered monitor =8
number of peers(HUB-6-VIRTUAL_WAN_LINK-6)=1
    proto=ping addr_mode=IPv4
        peer name=169.254.253.253 port=0 state=down addr= (169.254.252.1->169.254.253.253 )
             stats: fail_cnt=0
number of peers(HUB-5-VIRTUAL_WAN_LINK-5)=1
    proto=ping addr_mode=IPv4
        peer name=169.254.253.253 port=0 state=up addr= (169.254.252.1->169.254.253.253 )
             stats: fail_cnt=0
number of peers(HUB-4-VIRTUAL_WAN_LINK-4)=1
    proto=ping addr_mode=IPv4
        peer name=169.254.253.253 port=0 state=down addr= (169.254.252.1->169.254.253.253 )
             stats: fail_cnt=0
number of peers(HUB-3-VIRTUAL_WAN_LINK-3)=1
    proto=ping addr_mode=IPv4
        peer name=169.254.253.253 port=0 state=up addr= (169.254.252.1->169.254.253.253 )
             stats: fail_cnt=0
number of peers(Ringcentral-2-VIRTUAL_WAN_LINK-2)=1
    proto=https addr_mode=IPv4
        peer name=www.ringcentral.com port=0 state=down addr= (198.18.11.1->0.0.0.0 )
             stats: fail_cnt=4
number of peers(Ringcentral-1-VIRTUAL_WAN_LINK-1)=1
    proto=https addr_mode=IPv4
        peer name=www.ringcentral.com port=0 state=down addr= (198.18.1.1->0.0.0.0 )
             stats: fail_cnt=4
number of peers(DIA-1-VIRTUAL_WAN_LINK-1)=2
    proto=ping addr_mode=IPv4
        peer name=1.1.1.1 port=0 state=up addr= (198.18.1.1->1.1.1.1 )
             stats: fail_cnt=0
        peer name=8.8.4.4 port=0 state=up addr= (198.18.1.1->8.8.4.4 )
             stats: fail_cnt=0
number of peers(DIA-2-VIRTUAL_WAN_LINK-2)=2
    proto=ping addr_mode=IPv4
        peer name=1.1.1.1 port=0 state=up addr= (198.18.11.1->1.1.1.1 )
             stats: fail_cnt=0
        peer name=8.8.4.4 port=0 state=up addr= (198.18.11.1->8.8.4.4 )
             stats: fail_cnt=0
```

<!-- page 1534 -->
**Interpretation**

This output shows data for the following configured health-checks:

- HUB

- Contains four members (two VPN tunnels from a branch to two hub).

- Uses members 6,5,4,3.

- Two members are down.

- One server is evaluated for health status (169.254.253.253).

- Ringcentral

- Contains 2 members (both WAN links on the spoke).

- Uses members (2,1).

- Both members are down.

- One server is evaluated for health status (www.ringcentral.com).

<!-- page 1535 -->

- DIA

- Contains 2 members (both WAN links on the spoke).

- Users members (2,1).

- Both members are up.

- Two servers are evaluated for health status (1.1.1.1, 8.8.4.4).

### Additional SLA, link monitor, and probe diagnostics

### diagnose sys link-monitor status

**Description**

Displays overall link-monitor status and statistics for monitored paths. Use this when a Performance SLA appears unhealthy but the SD-WAN abstraction alone does not explain why.

Related commands:

- `diagnose sys sdwan health-check`

- `diagnose sys link-monitor interface <interface>`

- `diagnose test application lnkmtd 2`

**Use case**

- Verify whether a probe target is being monitored as expected.

- Identify whether a failover event is caused by the link monitor rather than SD-WAN rule logic.

- Correlate global link-monitor state with `diagnose sys sdwan health-check`.

**Example**

```
# diagnose sys link-monitor status
```

**Interpretation**

- Use this output to confirm that the expected monitor exists and is updating.

- If the path is not listed or does not update, verify the health-check configuration and probe target reachability.

- Escalate to diagnose sys link-monitor interface <interface> for per-member details.

### diagnose sys link-monitor interface <interface>

**Description**

Displays per-interface link-monitor state, including bandwidth, session count, latency, jitter, and packet loss for the monitored interface.

Related commands:

<!-- page 1536 -->

- `diagnose sys sdwan health-check`

- `diagnose sys sdwan member`

- `diagnose sys sdwan service4 <rule_id>`

**Use case**

- Determine whether a specific member is within or outside SLA thresholds.

- Validate observed loss or latency against the control-plane SLA decision.

- Check whether an interface is healthy even when traffic steers elsewhere.

**Example**

```
# diagnose sys link-monitor interface HUB2-VPN1-1
Interface (HUB2-VPN1-1): state (up, since Sat May 17 11:36:45 2025), bandwidth (up:1507bps,
down:1533bps), session count (IPv4:3, IPv6:0), tx (11302622 bytes), rx (246600 bytes), latency
(0.50), jitter (0.06), packet-loss (0.00).
```

**Interpretation**

- Low latency, low jitter, and near-zero packet loss indicate that the monitored path is healthy.

- Packet loss or latency above the configured threshold explains why the member may not be selected.

- If the interface looks healthy here but the member is not selected, inspect `diagnose sys sdwan service4` or `service6` next.

### diagnose debug application link-monitor -1

**Description**

Enables verbose, real-time debugging for the link-monitor daemon. Use this when probe results appear inconsistent, stale, or unexpectedly down.

Related commands:

- `diagnose sys link-monitor status`

- `diagnose sys link-monitor interface <interface>`

- `diagnose test application lnkmtd 2`

**Use case**

- Investigate probe timeout, target reachability, and fail-count transitions.

- Confirm whether probes are being sent and whether replies are received in real time.

- Capture the exact moment an SLA transitions between pass and fail.

**Example**

```
  # diagnose debug reset
  # diagnose debug console timestamp enable
# diagnose debug application link-monitor -1
# diagnose debug enable
```

<!-- page 1537 -->
**Interpretation**

- Use timestamps to correlate debug lines with logs and probe interval settings.

- When probe send activity is present but replies are missing, confirm return-path routing and upstream reachability.

- Disable and reset debugging after capture to avoid unnecessary console output.

### Additional SD-WAN rule validation

### diagnose ip proute match <dst> <src> <incoming-intf> <proto> <dport> <sport>

**Description**

Verifies which policy route or SD-WAN rule a specific flow matches. This is the fastest way to test the data-plane decision for a hypothetical or observed flow.

Related commands:

- `diagnose firewall proute list`

- `diagnose sys sdwan service4 <rule_id>`

- `diagnose sys session list`

**Use case**

- Prove which SD-WAN rule or policy route a particular flow will hit.

- Validate that source, destination, interface, protocol, and port criteria behave as intended.

- Troubleshoot rule ordering or overlap across SD-WAN rules and policy routes.

**Example**

```
# diagnose ip proute match 208.91.114.181 172.31.134.1 port3 6 443
dst=208.91.114.181 src=172.31.134.1 smac=00:00:00:00:00:00 iif=5 protocol=6 dport=443 id=00000002
type=Policy Route seq-num=2
```

**Interpretation**

- The returned ID identifies the matching rule. SD-WAN rules and ISDB policy-routes use IDs above 65535, while regular policy-routes use lower IDs.

- If the result does not match expectation, review rule ordering and matching objects, then compare against `diagnose firewall proute list`.

- Use the same input values that represent the actual traffic under test.

<!-- page 1538 -->

### diagnose netlink dstmac list <interface>

**Description**

Displays interface overspill and threshold data relevant to usage-based or spillover SD-WAN load-balancing modes.

Related commands:

- `diagnose sys sdwan member`

- `diagnose sys sdwan service4 <rule_id>`

**Use case**

- Validate whether a member has exceeded an overspill threshold.

- Correlate usage-based load-balancing behavior with observed member selection.

- Confirm bandwidth- or threshold-driven steering rather than SLA-driven steering.

**Example**

```
# diagnose netlink dstmac list R150
dev=R150 mac=00:00:00:00:00:00 vwl rx_tcp_mss=0 tx_tcp_mss=0 egress_overspill_threshold=50000
egress_bytes=100982 egress_over_bps=1 ingress_overspill_threshold=37500 ingress_bytes=40 ingress_
over_bps=0 sampler_rate=0 vwl_zone_id=1 intf_qua=0
```

**Interpretation**

- egress_over_bps=1 or ingress_over_bps=1 indicates that the configured threshold has been exceeded.

- Use this only for modes where spillover or usage thresholds influence selection.

- Correlate with `diagnose sys sdwan member` when traffic distribution does not match configured expectations.

### Session filter refinements

### diagnose sys session filter clear

**Description**

Clears any previously configured session filter. Use it before a new session-list capture to avoid stale criteria.

Related commands:

- `diagnose sys session filter src <ip>`

- `diagnose sys session filter dst <ip>`

- `diagnose sys session list`

<!-- page 1539 -->

**Use case**

- Reset previous filtering before troubleshooting a new flow.

- Avoid misreading the session table because an older filter is still active.

**Example**

```
# diagnose sys session filter clear
```

**Interpretation**

- Run this before setting new src, dst, proto, or port filters.

- If the session table appears unexpectedly empty, verify that no old filter remains in place.

### diagnose sys session filter src <ip> / dst <ip> / proto <number>

**Description**

Applies source, destination, or protocol filters to the session table so the output focuses on the traffic under investigation.

Related commands:

- `diagnose sys session list`

- `diagnose sniffer packet`

- `diagnose debug flow trace start`

**Use case**

- Reduce noise in a busy device before inspecting the session table.

- Target a single flow or application path when validating SD-WAN selection.

- Confirm the protocol under test before running debug flow or a packet sniffer.

**Example**

```
# diagnose sys session filter clear
# diagnose sys session filter src 10.61.2.39
# diagnose sys session filter dst 8.8.8.8
# diagnose sys session filter proto 1
# diagnose sys session list
```

**Interpretation**

- Use protocol 1 for ICMP, 6 for TCP, and 17 for UDP.

- After filtering, inspect sdwan_service_id and sdwan_mbr_seq in the session entry to confirm actual SD-WAN behavior.

- If no session is present, corroborate with a packet capture and debug flow.

<!-- page 1540 -->

### Routing validation

### get router info routing-table all

**Description**

Displays all active routes in the routing table. Use this as the first routing check when SD-WAN behavior suggests a missing or unexpected path.

Related commands:

- `get router info routing-table database`

- `get router info kernel`

- `diagnose ip route list`

**Use case**

- Confirm that default, static, and dynamic routes are present and active.

- Check whether a route exists before assuming an SD-WAN rule issue.

- Validate recursive next-hop reachability in overlay deployments.

**Example**

```
# get router info routing-table all
Codes: K - kernel, C - connected, S - static, B - BGP, O - OSPF
S* 0.0.0.0/0 [10/0] via 192.168.183.254, port1
C 10.0.0.0/24 is directly connected, VLAN_on_port1
```

**Interpretation**

- If the expected route is missing, troubleshoot the routing source before focusing on SD-WAN rule logic.

- If the route exists but forwarding is still wrong, compare the kernel/FIB view using `get router info kernel` or `diagnose ip route list`.

### get router info routing-table database

**Description**

Displays the routing database, including routes that are not currently active. Use it to identify inactive, suppressed, or less-preferred routes.

Related commands:

- `get router info routing-table all`

- `diagnose sys sdwan health-check`

- `diagnose vpn ike gateway list`

<!-- page 1541 -->

**Use case**

- Identify inactive routes after SLA or link-monitor failure.

- Confirm whether an alternate route exists but is not currently selected.

- Troubleshoot routing behavior for ADVPN and overlay topologies.

**Example**

```
# get router info routing-table database
```

**Interpretation**

- Inactive routes help explain why a member or next hop is not used even though it appears configured.

- If the expected route is present but inactive, inspect administrative distance, gateway reachability, and link-monitor status.

### get router info kernel

**Description**

Displays the forwarding information base (FIB) used for packet forwarding. This is the authoritative forwarding view after route computation.

Related commands:

- `get router info routing-table all`

- `diagnose ip route list`

**Use case**

- Compare the forwarding table with the main routing table when behavior diverges.

- Confirm that an active route has been installed in the kernel.

**Example**

```
# get router info kernel
```

**Interpretation**

- If the route exists in the RIB but not in the FIB, investigate route installation or recursive resolution.

- Use `diagnose ip route list` for another kernel route view when more detail is needed.

### diagnose ip route list

**Description**

Displays kernel route entries and is useful when validating the exact forwarding path chosen by the device.

Related commands:

<!-- page 1542 -->

- `get router info kernel`

- `diagnose sys session list`

**Use case**

- Cross-check the FIB and recursive next-hop outcome.

- Troubleshoot route installation after link-monitor or SLA transitions.

**Example**

```
# diagnose ip route list
```

**Interpretation**

- Use this output when the route table looks correct but packets still follow an unexpected path.

- Compare the route and interface selection with session details and proute output.

### Advanced SD-WAN debug

### diagnose debug application sdwan -1

**Description**

Enables verbose SD-WAN daemon debugging for rule evaluation and path-selection logic.

Related commands:

- `diagnose sys sdwan service4 <rule_id>`

- `diagnose firewall proute list`

- `diagnose debug flow trace start`

**Use case**

- Capture real-time SD-WAN decision logic when service output alone is insufficient.

- Troubleshoot complex behavior that involves shortcut use, rule transitions, or unexpected path recalculation.

**Example**

```
# diagnose debug reset
# diagnose debug application sdwan -1
# diagnose debug enable
```

<!-- page 1543 -->
**Interpretation**

- Use with care on busy systems and apply during focused troubleshooting windows.

- When rule evaluation still looks ambiguous, correlate with `diagnose sys sdwan service4` or `service6` and `diagnose firewall proute list`.

### SD-WAN rule (service) evaluation

### diagnose sys sdwan service4 <rule_id>

**Description**

Displays SD-WAN rule evaluation for IPv4, including member eligibility and selection. The rule ID may be specified to return only that specific rule info.

**Use case**

- Traffic not following expected SD-WAN rule.

- Validating SLA-based or priority selection.

**Example**

```
# diagnose sys sdwan service4 1
Service(1): Address Mode(IPV4) flags=0x4200 use-shortcut-sla use-shortcut
 Tie break: cfg
 Shortcut priority: 2
  Gen(6), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(priority), link-cost-factor
(latency), link-cost-threshold(10), heath-check(Internet)
  Service role: standalone
  Members(2):
    1: Seq_num(1 port1 WAN1), alive, latency: 19.439, selected
    2: Seq_num(2 port2 WAN2), alive, latency: 24.456, selected
  Application Control(3): Salesforce(16920,0) Microsoft.Teams(43541,0) Dropbox(17459,0)
  Src address(1):
        10.1.0.0-10.1.255.255
```

**Interpretation**

- Only alive members are considered.

- Selected member = actual forwarding path.

- With multiple selected members, order listed indicates priority.

### diagnose firewall proute list

**Description**

Displays policy routes, including those generated by SD-WAN rules.

<!-- page 1544 -->

**Use case**

- Map debug flow output to SD-WAN rule.

- Validate policy-route creation.

**Example**

```
# diagnose firewall proute list
list route policy info(vf=root):
id=2130706433(0x7f000001) vwl_service=1(Critical_DIA) vwl_mbr_seq=1 2 dscp_tag=0xfc 0xfc flags=0x0
tos=0x00 tos_mask=0x00 protocol=0 port=src(0->0):dst(0->0) iif=0(any)
path(2): oif=3(port1), oif=4(port2)
source(1): 10.1.0.0-10.1.255.255
destination wildcard(1): 0.0.0.0/0.0.0.0
application control(3): Salesforce(16920,0) Microsoft.Teams(43541,0) Dropbox(17459,0)
hit_count=0 rule_last_used=2026-05-22 11:32:33
```

**Interpretation**

- vwl_service = SD-WAN rule ID.

- oif = selected egress interface.

### diagnose sys sdwan internet-service-app-ctrl-list

**Description**

Displays learned application entries for SD-WAN application steering.

**Use case**

- Application-based SD-WAN rules not matching

**Example**

```
# diagnose sys sdwan internet-service-app-ctrl-list
List App Ctrl Database Entry(IPv4) in Kernel:
Max_App_Ctrl_Size=32768 Num_App_Ctrl_Entry=68
Microsoft.Portal(41469 28): IP=173.223.146.43 6 80 expires=2805047ms
Microsoft.Portal(41469 28): IP=204.79.197.212 6 80 expires=2803413ms
Microsoft.365.Portal(41468 28): IP=13.107.6.156 6 80 expires=2800214ms
```

**Interpretation**

- Empty list: no application learning, rule will not match.

<!-- page 1545 -->

### Session Inspection

### diagnose sys session filter / diagnose sys session list

**Description**

Displays session table entries (filtered or full).

**Use case**

- Identify SD-WAN rule actually used by traffic

- Analyze high-session applications

**Example**

```
# diagnose sys session filter dst 10.10.10.10
# diagnose sys session list
proto=6 src=192.168.1.10 dst=10.10.10.10 sport=52344 dport=445
```

**Interpretation**

- Confirms real traffic flow path

- Correlates sessions to SD-WAN behavior

### SD-WAN operational reset

### diagnose sys sdwan reset

**Description**

Resets SD-WAN runtime state, clearing SLA statistics and forcing recalculation.

**Use case**

- Health-check results appear stale after configuration changes

**Example**

```
# diagnose sys sdwan reset
```

**Interpretation**

- Reinitializes SLA monitoring and path selection.

<!-- page 1546 -->

### IPsec and ADVPN diagnostics

### diagnose vpn tunnel list

**Description**

Displays IPsec tunnel status, selectors, counters, and SPI information.

**Use case**

- Validate tunnel is active.

- Troubleshoot selector mismatch issues.

**Example**

```
# diagnose vpn tunnel list
list all ipsec tunnel in vd 0
------------------------------------------------------
name=HUB1-VPN1 ver=2 serial=1 10.198.1.2:0->10.198.5.2:0 nexthop=10.198.1.1 tun_id=10.198.5.2 tun_
id6=::10.198.5.2 status=up dst_mtu=1500 weight=1
bound_if=3 real_if=3 lgwy=static/1 tun=intf mode=auto/1 encap=none/568 options[0238]=npu create_
dev frag-rfc
              role=primary accept_traffic=1 overlay_id=1
proxyid_num=1 child_num=0 refcnt=4 ilast=0 olast=0 ad=r/2
stat: rxp=2742 txp=2742 rxb=150000 txb=149386
dpd: mode=on-demand on=1 status=ok idle=20000ms retry=3 count=0 seqno=0
natt: mode=none draft=0 interval=0 remote_port=0
fec: egress=0 ingress=0
proxyid=HUB1-VPN1 proto=0 sa=1 ref=6 serial=1 auto-negotiate adr
  src: 0:0.0.0.0-255.255.255.255:0
  dst: 0:0.0.0.0-255.255.255.255:0
  SA:
       ref=3 options=3a203 type=00 soft=0 mtu=1438 expire=41988/0B replaywin=2048
       seqno=ab7 esn=0 replaywin_lastseq=00000ab7 qat=0 rekey=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=42898/43200
  dec: spi=9160a8bb esp=aes key=32
1de2539a4d0dd68ed82867962acc7ed84f29f9372c39847a0331620c74f7b750
       ah=sha256 key=32 a16c2105088ffe9a594a551bcc664c46167ddfd332ea48537d74353db9254134
  enc: spi=fd9166ba esp=aes key=32
c3682326e094f88ed7da46d58c67eac1287512ae6f5f375b35170d1110af82eb
       ah=sha256 key=32 7507f96d5190ad7a11ff335f1c277c9b1f9dc8a2c24760796cb713e935facf7b
  dec:pkts/bytes=2742/150000, enc:pkts/bytes=2742/339448
  npu_flag=00 npu_rgwy=0.0.0.0:0 npu_lgwy=0.0.0.0:0 npu_selid=0
  dec_npuid=0 enc_npuid=0 dec_engid=-1 enc_engid=-1 dec_saidx=-1 enc_saidx=-1
```

**Interpretation**

- Verify selectors match traffic.

- Mismatch leads to dropped traffic.

<!-- page 1547 -->

### get router info routing-table details

**Description**

Displays detailed routing information for a specific destination.

**Use case**

- Confirm routing decision when SD-WAN rule is bypassed.

**Example**

```
# get router info routing-table details
```

**Interpretation**

- Shows the final route selection and next-hop.

### diagnose vpn ike gateway list

**Description**

Displays IKE gateway status and negotiation state.

**Use case**

- Validate ADVPN/IPsec connectivity.

- Check IKE health.

**Example**

```
# diagnose vpn ike gateway list
vd: root/0
name: HUB1-VPN1
version: 2
interface: port1 3
addr: 10.198.1.2:500 -> 10.198.5.2:500
ext addr: 10.198.1.2 500
tun_id: 10.198.5.2/::10.198.5.2
remote_location: 0.0.0.0
network-id: 1
transport: UDP
virtual-interface-addr: remote: 10.10.31.253
created: 1092s ago
peer-id: 10.198.5.2
peer-id-auth: no
assigned IPv4 address: 10.10.0.2/255.255.224.0
auto-discovery: 2 receiver
pending-queue: 0
PPK: no
IKE SA: created 1/1
                     established 1/1
                                      time 9300/9300/9300 ms
IPsec SA: created 1/1
                       established 1/1
                                        time 9300/9300/9300 ms
  id/spi: 0 9584ed282607ca7e/619026d101005686
  direction: initiator
  status: established 1092-1083s ago = 9300ms
  proposal: aes256-sha256
  child: no
  SK_ei: 2231a2f2179752c9-4294a9d7731a6058-d07e6ad2d511828f-c809394c2b44a6e5
  SK_er: 0be7ce5c775d8d42-6ed2d71c5aa3e317-ee00e415ac61996e-22aed77b20368670
  SK_ai: 1fd718bf79edec69-fe48ff6ec4d0aa23-b40dc034a1297ce3-b6cdc00bd84736b4
  SK_ar: cffc37607d4bf0c4-f3e15970a2837755-cd4cfa0c75d2a763-a75006ad3dbf8a72
  PPK: no
  message-id sent/recv: 2/0
  QKD: no
  PQC-KEM (IKE): no
  PQC-KEM (all IPsec): no
  lifetime/rekey: 86400/85016
  DPD sent/recv: 00000000/00000000
  peer-id: 10.198.5.2
```

<!-- page 1548 -->
**Interpretation**

- state: up required for data plane operation.

### Debug flow (routing and policy decisions)

### diagnose debug setup

**Description**

Prepares debug flow filtering and verbosity.

**Use case**

- Required prior to running debug flow.

**Example**

```
# diagnose debug reset
# diagnose debug enable
# diagnose debug flow filter addr <IP>
# diagnose debug flow show iprope enable
```

**Interpretation**

- Enables filtered, readable debug output.

<!-- page 1549 -->

### diagnose debug flow trace start

**Description**

Captures packet processing decisions including routing, policy, and IPsec selection.

**Use case**

- Traffic dropped or misrouted.

- Identify SD-WAN rule or routing decision.

**Example**

```
# diagnose debug flow trace start 100
```

**Interpretation**

- Indicates Phase2 selector mismatch.

- Traffic never enters IPsec tunnel.

### Packet capture

### diagnose sniffer packet

**Description**

Performs packet capture with filtering.

**Use case**

- Confirm packet transmission/reception.

- Detect one-way traffic or loss.

**Example**

```
# diagnose sniffer packet any "<filter>" 4
```

**Interpretation**

- Outbound without inbound reply = upstream issue.

### Overlay packet loss and FEC

Use `diagnose vpn tunnel list` from the IPsec and ADVPN diagnostics section as the baseline tunnel-health check before reviewing Forward Error Correction (FEC) status. The duplicate command reference has been consolidated to avoid redundant maintenance and to keep a single authoritative tunnel-status entry.

<!-- page 1550 -->

### diagnose vpn tunnel fec

**Description**

Displays Forward Error Correction (FEC) status on IPsec tunnel.

**Use case**

- Investigate overlay packet loss mitigation.

**Example**

```
# diagnose vpn tunnel fec HUB1-VPN1
egress:
        enabled=1 base=5 redundant=2 codec=0 timeout=0(ms)
        encode=0 encode_timeout=0 encode_fail=0
        tx_data=8706 tx_parity=6638
ingress:
        enabled=0 timeout=0(ms)
        fasm_cnt=0 fasm_full=0
        ipsec_fec_chk_fail=0 complete=0
        rx_data=0 rx_parity=0
        recover=0 recover_timeout=0 recover_fail=0
        rx=0 rx_fail=0
```

**Interpretation**

- Confirms FEC is active and compensating for loss.

## Tracking SD-WAN sessions

You can check the destination interface in *Dashboard > FortiView Sessions* in order to see which port the traffic is being forwarded to.

The example below demonstrates a source-based load-balance between two SD-WAN members:

- If the source IP address is an *even* number, it will go to *port13*.

- If the source IP address is an *odd* number, it will go to *port12*.

<!-- page 1551 -->

## Understanding SD-WAN related logs

This topic lists the SD-WAN related logs and explains when the logs will be triggered.

**Health-check detects a failure:**

- When health-check detects a failure, it will record a log:

```
1: date=2021-04-20 time=17:06:31 eventtime=1618963591590008160 tz="-0700" logid="0100022921"
type="event" subtype="system" level="critical" vd="root" logdesc="Routing information changed"
name="test" interface="R150" status="down" msg="Static route on interface R150 may be removed
by health-check test. Route:
                              (10.100.1.2->10.100.2.22 ping-down)"
```

- When health-check detects a recovery, it will record a log:

```
2: date=2021-04-20 time=17:11:46 eventtime=1618963906950174240 tz="-0700" logid="0100022921"
type="event" subtype="system" level="critical" vd="root" logdesc="Routing information changed"
name="test" interface="R150" status="up" msg="Static route on interface R150 may be added by
health-check test. Route:
                           (10.100.1.2->10.100.2.22 ping-up)"
```

**Health-check has an SLA target and detects SLA qualification changes:**

- When health-check has an SLA target and detects SLA changes, and changes to fail:

```
1: date=2021-04-20 time=21:32:33 eventtime=1618979553388763760 tz="-0700" logid="0113022923"
type="event" subtype="sdwan" level="notice" vd="root" logdesc="SDWAN status" eventtype="Health
Check" healthcheck="test" slatargetid=1 oldvalue="2" newvalue="1" msg="Number of pass member
changed."
2: date=2021-04-20 time=21:32:33 eventtime=1618979553388751880 tz="-0700" logid="0113022923"
type="event" subtype="sdwan" level="notice" vd="root" logdesc="SDWAN status" eventtype="Health
Check" healthcheck="test" slatargetid=1 member="1" msg="Member status changed. Member out-of-
sla."
```

- When health-check has an SLA target and detects SLA changes, and changes to pass:

<!-- page 1552 -->

```
1: date=2021-04-20 time=21:38:49 eventtime=1618979929908765200 tz="-0700" logid="0113022923"
type="event" subtype="sdwan" level="notice" vd="root" logdesc="SDWAN status" eventtype="Health
Check" healthcheck="test" slatargetid=1 oldvalue="1" newvalue="2" msg="Number of pass member
changed."
2: date=2021-04-20 time=21:38:49 eventtime=1618979929908754060 tz="-0700" logid="0113022923"
type="event" subtype="sdwan" level="information" vd="root" logdesc="SDWAN status"
eventtype="Health Check" healthcheck="test" slatargetid=1 member="1" msg="Member status
changed. Member in sla."
```

**SD-WAN calculates a link's session/bandwidth over/under its ratio and stops/resumes traffic:**

- When SD-WAN calculates a link's session/bandwidth over its configured ratio and stops forwarding traffic:

```
1: date=2021-04-20 time=21:55:14 eventtime=1618980914728863220 tz="-0700" logid="0113022924"
type="event" subtype="sdwan" level="notice" vd="root" logdesc="SDWAN volume status"
eventtype="Volume" interface="R160" member="2" msg="Member enters into conservative status
with limited ablity to receive new sessions for too much traffic."
```

- When SD-WAN calculates a link's session/bandwidth according to its ratio and resumes forwarding traffic:

```
2: date=2021-04-20 time=22:12:52 eventtime=1618981972698753360 tz="-0700" logid="0113022924"
type="event" subtype="sdwan" level="notice" vd="root" logdesc="SDWAN volume status"
eventtype="Volume" interface="R160" member="2" msg="Member resume normal status to receive new
sessions for internal adjustment"
```

**The SLA mode service rule's SLA qualified member changes:**

- When the SLA mode service rule's SLA qualified member changes. In this example R150 fails the SLA check, but is still alive:

```
1: date=2021-04-20 time=22:40:46 eventtime=1618983646428803040 tz="-0700" logid="0113022923"
type="event" subtype="sdwan" level="notice" vd="root" logdesc="SDWAN status"
eventtype="Service" serviceid=1 service="test" seq="2,1" msg="Service prioritized by SLA will
be redirected in sequence order."
```

- When the SLA mode service rule's SLA qualified member changes. In this example R150 changes from fail to pass:

```
2: date=2021-04-20 time=22:41:51 eventtime=1618983711678827920 tz="-0700" logid="0113022923"
type="event" subtype="sdwan" level="notice" vd="root" logdesc="SDWAN status"
eventtype="Service" serviceid=1 service="test" seq="1,2" msg="Service prioritized by SLA will
be redirected in sequence order."
```

**The priority mode service rule member's link status changes:**

- When priority mode service rule member's link status changes. In this example R150 changes to better than R160, and both are still alive:

```
1: date=2021-04-20 time=22:56:55 eventtime=1618984615708804760 tz="-0700" logid="0113022923"
type="event" subtype="sdwan" level="notice" vd="root" logdesc="SDWAN status"
eventtype="Service" serviceid=1 service="test" metric="packet-loss" seq="2,1" msg="Service
prioritized by performance metric will be redirected in sequence order."
```

<!-- page 1553 -->
- When priority mode service rule member's link status changes. In this example R160 changes to better than R150, and both are still alive:

```
2: date=2021-04-20 time=22:56:58 eventtime=1618984618278852140 tz="-0700" logid="0113022923"
type="event" subtype="sdwan" level="notice" vd="root" logdesc="SDWAN status"
eventtype="Service" serviceid=1 service="test" metric="packet-loss" seq="1,2" msg="Service
prioritized by performance metric will be redirected in sequence order."
```

**SD-WAN member is used in service and it fails the health-check:**

- When SD-WAN member fails the health-check, it will stop forwarding traffic:

```
1: date=2021-04-20 time=23:04:32 eventtime=1618985072898756700 tz="-0700" logid="0113022923"
type="event" subtype="sdwan" level="notice" vd="root" logdesc="SDWAN status"
eventtype="Service" interface="R150" member="1" serviceid=1 service="test" gateway=10.100.1.1
msg="Member link is unreachable or miss threshold. Stop forwarding traffic. "
```

- When SD-WAN member passes the health-check again, it will resume forwarding logs:

```
2: date=2021-04-20 time=23:06:08 eventtime=1618985168018789600 tz="-0700" logid="0113022923"
type="event" subtype="sdwan" level="notice" vd="root" logdesc="SDWAN status"
eventtype="Service" interface="R150" member="1" serviceid=1 service="test" gateway=10.100.1.1
msg="Member link is available. Start forwarding traffic. "
```

**Load-balance mode service rule's SLA qualified member changes:**

- When load-balance mode service rule's SLA qualified member changes. In this example R150 changes to not meet SLA:

```
1: date=2021-04-20 time=23:10:24 eventtime=1618985425048820800 tz="-0700" logid="0113022923"
type="event" subtype="sdwan" level="notice" vd="root" logdesc="SDWAN status"
eventtype="Service" serviceid=1 service="test" member="2(R160)" msg="Service will be load
balanced among members with available routing."
```

- When load-balance mode service rule's SLA qualified member changes. In this example R150 changes to meet SLA:

```
2: date=2021-04-20 time=23:11:34 eventtime=1618985494478807100 tz="-0700" logid="0113022923"
type="event" subtype="sdwan" level="notice" vd="root" logdesc="SDWAN status"
eventtype="Service" serviceid=1 service="test" member="2(R160),1(R150)" msg="Service will be
load balanced among members with available routing."
```

**SLA link status logs, generated with interval sla-fail-log-period or sla-pass-log-period:**

- When SLA fails, SLA link status logs will be generated with interval sla-fail-log-period:

```
1: date=2021-04-20 time=23:18:10 eventtime=1618985890469018260 tz="-0700" logid="0113022925"
type="event" subtype="sdwan" level="notice" vd="root" logdesc="SDWAN SLA information"
eventtype="SLA" healthcheck="test" slatargetid=1 interface="R150" status="up" latency="0.061"
jitter="0.004" packetloss="2.000%" inbandwidthavailable="0kbps"
outbandwidthavailable="200.00Mbps" bibandwidthavailable="200.00Mbps" inbandwidthused="1kbps"
outbandwidthused="1kbps" bibandwidthused="2kbps" slamap="0x0" metric="packetloss" msg="Health
Check SLA status. SLA failed due to being over the performance metric threshold."
```

<!-- page 1554 -->
- When SLA passes, SLA link status logs will be generated with interval sla-pass-log-period:

```
2: date=2021-04-20 time=23:18:12 eventtime=1618985892509027220 tz="-0700" logid="0113022925"
type="event" subtype="sdwan" level="information" vd="root" logdesc="SDWAN SLA information"
eventtype="SLA" healthcheck="test" slatargetid=1 interface="R150" status="up" latency="0.060"
jitter="0.003" packetloss="0.000%" inbandwidthavailable="0kbps"
outbandwidthavailable="200.00Mbps" bibandwidthavailable="200.00Mbps" inbandwidthused="1kbps"
outbandwidthused="1kbps" bibandwidthused="2kbps" slamap="0x1" msg="Health Check SLA status."
```

## Using SNMP to monitor health check

You can monitor SD-WAN health check related statistics using SNMP. The MIB file can be downloaded by going to *System > SNMP* and clicking *Download FortiGate MIB File*.

The following OIDs can be monitored:

| **Name** | **OID** | **Description** |
|---|---|---|
| fgVWLHealthCheckLinkNumber | .1.3.6.1.4.1.12356.101.4.9.1 | The number of health check links in fgVWLHealthCheckLinkTable |
| fgVWLHealthCheckLinkTable | .1.3.6.1.4.1.12356.101.4.9.2 | SD-WAN health check statistics table. This table has a dependent expansion relationship with fgVdTable.Only health checks with a configured member link are present in this table. |
| fgVWLHealthCheckLinkTableEntry | .1.3.6.1.4.1.12356.101.4.9.2.1 | SD-WAN health check statistics on a virtual domain. |
| fgVWLHealthCheckLinkID | .1.3.6.1.4.1.12356.101.4.9.2.1.1 | SD-WAN health check link ID. Only health checks with configured member link are present in this table. Virtual-wan-link health check link IDs are only unique within a virtual domain. |
| fgVWLHealthCheckLinkName | .1.3.6.1.4.1.12356.101.4.9.2.1.2 | Health check name. |
| **Name** | **OID** | **Description** |
| fgVWLHealthCheckLinkSeq | .1.3.6.1.4.1.12356.101.4.9.2.1.3 | SD-WAN member link sequence. |
| fgVWLHealthCheckLinkState | .1.3.6.1.4.1.12356.101.4.9.2.1.4 | Health check state on a specific member link. |
| fgVWLHealthCheckLinkLatency | .1.3.6.1.4.1.12356.101.4.9.2.1.5 | The average latency of a health check on a specific member link within last 30 probes, in float number. |
| fgVWLHealthCheckLinkJitter | .1.3.6.1.4.1.12356.101.4.9.2.1.6 | The average jitter of a health check on a specific member link within last 30 probes, in float number. |
| fgVWLHealthCheckLinkPacketSend | .1.3.6.1.4.1.12356.101.4.9.2.1.7 | The total number of packets sent by a health check on a specific member link. |
| fgVWLHealthCheckLinkPacketRecv | .1.3.6.1.4.1.12356.101.4.9.2.1.8 | The total number of packets received by a health check on a specific member link. |
| fgVWLHealthCheckLinkPacketLoss | .1.3.6.1.4.1.12356.101.4.9.2.1.9 | The packet loss percentage of a health check on a specific member link within last 30 probes, in float number. |
| fgVWLHealthCheckLinkVdom | .1.3.6.1.4.1.12356.101.4.9.2.1.10 | The VDOM that the link monitor entry exists in. This name corresponds to the fgVdEntName used in fgVdTable. |
| fgVWLHealthCheckLinkBandwidthIn | .1.3.6.1.4.1.12356.101.4.9.2.1.11 | The available bandwidth of incoming traffic detected by a health check on a specific member link, in Mbps, |
| fgVWLHealthCheckLinkBandwidthOut | .1.3.6.1.4.1.12356.101.4.9.2.1.12 | The available bandwidth of outgoing traffic detected by a health check on a specific member link, in Mbps. |
| fgVWLHealthCheckLinkBandwidthBi | .1.3.6.1.4.1.12356.101.4.9.2.1.13 | The available bandwidth of bi- direction traffic detected by a health check on a specific member link, in Mbps. |
| fgVWLHealthCheckLinkIfName | .1.3.6.1.4.1.12356.101.4.9.2.1.14 | SD-WAN member interface name. |

<!-- page 1555 -->

<!-- page 1556 -->

### Example

This example shows an SD-WAN health check configuration and its collected statistics.

**To configure the SD-WAN health check:**

```
config system sdwan
    set status enable
    config zone
        edit "virtual-wan-link"
        next
    end
    config members
        edit 1
            set interface "port1"
            set gateway 192.168.2.1
        next
        edit 2
            set interface "MPLS"
            set zone "SD-Zone2"
            set cost 20
        next
        edit 3
            set interface "port2"
        next
    end
    config health-check
        edit "pingserver"
            set server "8.8.8.8"
            set sla-fail-log-period 10
            set sla-pass-log-period 20
            set members 2 1 3
            config sla
                edit 1
                    set link-cost-factor jitter packet-loss
                    set packetloss-threshold 2
                next
            end
        next
    end
end
```

**The collected statistics:**

| fgVWLHealthCheckLinkID | .1.3.6.1.4.1.12356.101.4.9.2.1. 1 | 1 | 2 | 3 |
|---|---|---|---|---|
| fgVWLHealthCheckLinkName | .1.3.6.1.4.1.12356.101.4.9.2.1. 2 | pingserver | pingserver | pingserver |
| fgVWLHealthCheckLinkSeq | .1.3.6.1.4.1.12356.101.4.9.2.1. 3 | 2 | 1 | 3 |
| fgVWLHealthCheckLinkState | .1.3.6.1.4.1.12356.101.4.9.2.1. 4 | 0 | 0 | 0 |
| fgVWLHealthCheckLinkLatency | .1.3.6.1.4.1.12356.101.4.9.2.1. 5 | 39.302 | 43.124 | 44.348 |
| fgVWLHealthCheckLinkJitter | .1.3.6.1.4.1.12356.101.4.9.2.1. 6 | 4.346 | 3.951 | 5.05 |
| fgVWLHealthCheckLinkPacketSend | .1.3.6.1.4.1.12356.101.4.9.2.1. 7 | 3657689 | 3657689 | 3657689 |
| fgVWLHealthCheckLinkPacketRecv | .1.3.6.1.4.1.12356.101.4.9.2.1. 8 | 3196258 | 3220258 | 3219466 |
| fgVWLHealthCheckLinkPacketLoss | .1.3.6.1.4.1.12356.101.4.9.2.1. 9 | 0 | 0 | 0 |
| fgVWLHealthCheckLinkVdom | .1.3.6.1.4.1.12356.101.4.9.2.1. 10 | root | root | root |
| fgVWLHealthCheckLinkBandwidthI n | .1.3.6.1.4.1.12356.101.4.9.2.1. 11 | 9999963 | 9999937 | 9999999 |
| fgVWLHealthCheckLinkBandwidth Out | .1.3.6.1.4.1.12356.101.4.9.2.1. 12 | 9999981 | 9999953 | 9999998 |
| fgVWLHealthCheckLinkBandwidth Bi | .1.3.6.1.4.1.12356.101.4.9.2.1. 13 | 19999944 | 19999890 | 19999997 |
| fgVWLHealthCheckLinkIfName | .1.3.6.1.4.1.12356.101.4.9.2.1. 14 | MPLS | port1 | port2 |

<!-- page 1557 -->

## SD-WAN related diagnose command examples

This topic lists SD-WAN related diagnose command examples.

**To check SD-WAN health-check status:**

```
FGT # diagnose sys sdwan health-check
Health Check(server):
Seq(1 R150): state(alive), packet-loss(0.000%) latency(0.110), jitter(0.024) sla_map=0x0
Seq(2 R160): state(alive), packet-loss(0.000%) latency(0.068), jitter(0.009) sla_map=0x0
FGT # diagnose sys sdwan health-check
Health Check(ping):
Seq(1 R150): state(alive), packet-loss(0.000%) latency(0.100), jitter(0.017) sla_map=0x0
Seq(2 R160): state(dead), packet-loss(100.000%) sla_map=0x0
FGT # diagnose sys sdwan health-check google
Health Check(google):
Seq(1 R150): state(alive), packet-loss(0.000%) latency(0.081), jitter(0.019) sla_map=0x0
Seq(2 R160): state(alive), packet-loss(0.000%) latency(0.060), jitter(0.004) sla_map=0x0
```

<!-- page 1558 -->
**To check SD-WAN member status:**

- When SD-WAN load-balance mode is *source-ip-based*/*source-dest-ip-based*.

```
FGT # diagnose sys sdwan member
Member(1): interface: R150, gateway: 10.100.1.1 2000:10:100:1::1, priority: 0 1024, weight: 0
Member(2): interface: R160, gateway: 10.100.1.5 2000:10:100:1::5, priority: 0 1024, weight: 0
```

- When SD-WAN load-balance mode is *weight-based*.

```
FGT # diagnose sys sdwan member
Member(1): interface: R150, gateway: 10.100.1.1 2000:10:100:1::1, priority: 0 1024, weight: 33
  Session count: 15
Member(2): interface: R160, gateway: 10.100.1.5 2000:10:100:1::5, priority: 0 1024, weight: 66
  Session count: 1
```

- When SD-WAN load-balance mode is *measured-volume-based*.

- Both members are under volume and still have room:

```
FGT # diagnose sys sdwan member
Member(1): interface: R150, gateway: 10.100.1.1 2000:10:100:1::1, priority: 0 1024,
weight: 33
  Config volume ratio: 33, last reading: 218067B, volume room 33MB
Member(2): interface: R160, gateway: 10.100.1.5 2000:10:100:1::5, priority: 0 1024,
weight: 66
  Config volume ratio: 66, last reading: 202317B, volume room 66MB
```

- Some members are overloaded and some still have room:

```
FGT # diagnose sys sdwan member
Member(1): interface: R150, gateway: 10.100.1.1 2000:10:100:1::1, priority: 0 1024,
weight: 0
  Config volume ratio: 33, last reading: 1287767633B, overload volume 517MB
Member(2): interface: R160, gateway: 10.100.1.5 2000:10:100:1::5, priority: 0 1024,
weight: 63
  Config volume ratio: 66, last reading: 1686997898B, volume room 63MB
```

- When SD-WAN load balance mode is *usage-based*/*spillover*.

- When no spillover occurs:

```
FGT # diagnose sys sdwan member
Member(1): interface: R150, gateway: 10.100.1.1 2000:10:100:1::1, priority: 0 1024,
weight: 255
  Egress-spillover-threshold: 400kbit/s, ingress-spillover-threshold: 300kbit/s
  Egress-overbps=0, ingress-overbps=0
Member(2): interface: R160, gateway: 10.100.1.5 2000:10:100:1::5, priority: 0 1024,
weight: 254
  Egress-spillover-threshold: 0kbit/s, ingress-spillover-threshold: 0kbit/s
  Egress-overbps=0, ingress-overbps=0
```

<!-- page 1559 -->
- When member has reached limit and spillover occurs:

```
FGT # diagnose sys sdwan member
Member(1): interface: R150, gateway: 10.100.1.1 2000:10:100:1::1, priority: 0 1024,
weight: 255
  Egress-spillover-threshold: 400kbit/s, ingress-spillover-threshold: 300kbit/s
  Egress-overbps=1, ingress-overbps=0
Member(2): interface: R160, gateway: 10.100.1.5 2000:10:100:1::5, priority: 0 1024,
weight: 254
  Egress-spillover-threshold: 0kbit/s, ingress-spillover-threshold: 0kbit/s
  Egress-overbps=0, ingress-overbps=0
```

- You can also use the `diagnose netlink dstmac list` command to check if you are over the limit.

```
FGT # diagnose netlink dstmac list R150
dev=R150 mac=00:00:00:00:00:00 vwl rx_tcp_mss=0 tx_tcp_mss=0 egress_overspill_
threshold=50000 egress_bytes=100982 egress_over_bps=1 ingress_overspill_threshold=37500
ingress_bytes=40 ingress_over_bps=0 sampler_rate=0 vwl_zone_id=1 intf_qua=0
```

**To check SD-WAN service rules status:**

- *Manual mode* service rules.

```
FGT # diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x200
  Gen(1), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(manual)
  Members(2):
    1: Seq_num(1 R150), alive, selected
    2: Seq_num(2 R160), alive, selected
  Dst address(1):
        10.100.21.0-10.100.21.255
```

- *Auto mode* service rules.

```
FGT # diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x200
  Gen(1), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(auto), link-cost-factor(latency), link-
cost-threshold(10), health-check(ping)
  Members(2):
    1: Seq_num(2 R160), alive, latency: 0.066, selected
    2: Seq_num(1 R150), alive, latency: 0.093
  Dst address(1):
        10.100.21.0-10.100.21.255
```

- *Priority mode* service rules.

```
FGT # diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x200
  Gen(1), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(priority), link-cost-factor(latency),
link-cost-threshold(10), health-check(ping)
  Members(2):
    1: Seq_num(2 R160), alive, latency: 0.059, selected
    2: Seq_num(1 R150), alive, latency: 0.077, selected
  Dst address(1):
        10.100.21.0-10.100.21.255
```

<!-- page 1560 -->
- *Load-balance* mode service rules.

```
FGT # diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x200
  Gen(1), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(load-balance hash-mode=round-robin)
  Members(2):
    1: Seq_num(1 R150), alive, sla(0x1), gid(2), num of pass(1), selected
    2: Seq_num(2 R160), alive, sla(0x1), gid(2), num of pass(1), selected
  Dst address(1):
        10.100.21.0-10.100.21.255
```

- *SLA mode* service rules.

```
FGT # diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x200
  Gen(1), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(sla), sla-compare-order
  Members(2):
    1: Seq_num(1 R150), alive, sla(0x1), gid(0), cfg_order(0), cost(0), selected
    2: Seq_num(2 R160), alive, sla(0x1), gid(0), cfg_order(1), cost(0), selected
  Dst address(1):
        10.100.21.0-10.100.21.255
```

**To check interface logs from the past 15 minutes:**

```
FGT (root) # diagnose sys sdwan intf-sla-log R150
Timestamp: Wed Apr 21 16:58:27 2021, used inbandwidth: 655bps, used outbandwidth: 81655306bps,
used bibandwidth: 81655961bps, tx bys: 3413479982bytes, rx bytes: 207769bytes.
Timestamp: Wed Apr 21 16:58:37 2021, used inbandwidth: 649bps, used outbandwidth: 81655540bps,
used bibandwidth: 81656189bps, tx bys: 3515590414bytes, rx bytes: 208529bytes.
Timestamp: Wed Apr 21 16:58:47 2021, used inbandwidth: 655bps, used outbandwidth: 81655546bps,
used bibandwidth: 81656201bps, tx bys: 3617700886bytes, rx bytes: 209329bytes.
Timestamp: Wed Apr 21 16:58:57 2021, used inbandwidth: 620bps, used outbandwidth: 81671580bps,
used bibandwidth: 81672200bps, tx bys: 3719811318bytes, rx bytes: 210089bytes.
Timestamp: Wed Apr 21 16:59:07 2021, used inbandwidth: 620bps, used outbandwidth: 81671580bps,
used bibandwidth: 81672200bps, tx bys: 3821921790bytes, rx bytes: 210889bytes.
Timestamp: Wed Apr 21 16:59:17 2021, used inbandwidth: 665bps, used outbandwidth: 81688152bps,
used bibandwidth: 81688817bps, tx bys: 3924030936bytes, rx bytes: 211926bytes.
Timestamp: Wed Apr 21 16:59:27 2021, used inbandwidth: 671bps, used outbandwidth: 81688159bps,
used bibandwidth: 81688830bps, tx bys: 4026141408bytes, rx bytes: 212726bytes.
```

**To check SLA logs in the past 10 minutes:**

```
FGT (root) # diagnose sys sdwan sla-log ping 1
Timestamp: Wed Apr 21 17:10:11 2021, vdom root, health-check ping, interface: R150, status: up,
latency: 0.079, jitter: 0.023, packet loss: 0.000%.
Timestamp: Wed Apr 21 17:10:12 2021, vdom root, health-check ping, interface: R150, status: up,
latency: 0.079, jitter: 0.023, packet loss: 0.000%.
Timestamp: Wed Apr 21 17:10:12 2021, vdom root, health-check ping, interface: R150, status: up,
latency: 0.081, jitter: 0.024, packet loss: 0.000%.
Timestamp: Wed Apr 21 17:10:13 2021, vdom root, health-check ping, interface: R150, status: up,
latency: 0.081, jitter: 0.025, packet loss: 0.000%.
Timestamp: Wed Apr 21 17:10:13 2021, vdom root, health-check ping, interface: R150, status: up,
latency: 0.082, jitter: 0.026, packet loss: 0.000%.
Timestamp: Wed Apr 21 17:10:14 2021, vdom root, health-check ping, interface: R150, status: up,
latency: 0.083, jitter: 0.026, packet loss: 0.000%.
Timestamp: Wed Apr 21 17:10:14 2021, vdom root, health-check ping, interface: R150, status: up,
latency: 0.084, jitter: 0.026, packet loss: 0.000%.
```

<!-- page 1561 -->
**To check Application Control used in SD-WAN and the matching IP addresses:**

```
FGT # diagnose sys sdwan internet-service-app-ctrl-list
Gmail(15817 4294836957): 64.233.191.19 6 443 Thu Apr 22 10:10:34 2021
Gmail(15817 4294836957): 142.250.128.83 6 443 Thu Apr 22 10:06:47 2021
Facebook(15832 4294836806): 69.171.250.35 6 443 Thu Apr 22 10:12:00 2021
Amazon(16492 4294836342): 3.226.60.231 6 443 Thu Apr 22 10:10:57 2021
Amazon(16492 4294836342): 52.46.135.211 6 443 Thu Apr 22 10:10:58 2021
Amazon(16492 4294836342): 52.46.141.85 6 443 Thu Apr 22 10:10:58 2021
Amazon(16492 4294836342): 52.46.155.13 6 443 Thu Apr 22 10:10:58 2021
Amazon(16492 4294836342): 54.82.242.32 6 443 Thu Apr 22 10:10:59 2021
YouTube(31077 4294838537): 74.125.202.138 6 443 Thu Apr 22 10:06:51 2021
YouTube(31077 4294838537): 108.177.121.119 6 443 Thu Apr 22 10:08:24 2021
YouTube(31077 4294838537): 142.250.136.119 6 443 Thu Apr 22 10:02:02 2021
YouTube(31077 4294838537): 142.250.136.132 6 443 Thu Apr 22 10:08:16 2021
YouTube(31077 4294838537): 142.250.148.100 6 443 Thu Apr 22 10:07:28 2021
YouTube(31077 4294838537): 142.250.148.132 6 443 Thu Apr 22 10:10:32 2021
YouTube(31077 4294838537): 172.253.119.91 6 443 Thu Apr 22 10:02:01 2021
YouTube(31077 4294838537): 184.150.64.211 6 443 Thu Apr 22 10:04:36 2021
YouTube(31077 4294838537): 184.150.168.175 6 443 Thu Apr 22 10:02:26 2021
YouTube(31077 4294838537): 184.150.168.211 6 443 Thu Apr 22 10:02:26 2021
YouTube(31077 4294838537): 184.150.186.141 6 443 Thu Apr 22 10:02:26 2021
YouTube(31077 4294838537): 209.85.145.190 6 443 Thu Apr 22 10:10:36 2021
YouTube(31077 4294838537): 209.85.200.132 6 443 Thu Apr 22 10:02:03 2021
```

**To check the dynamic tunnel status:**

```
# diagnose sys link-monitor interface <name> <name>_0
```

For example:

```
# diagnose sys link-monitor interface vd2-2
Interface(vd2-2): state(up, since Tue Jun 15 12:31:28 2021), bandwidth(up:1299bps, down:0bps),
session count(IPv4:2, IPv6:0), tx(2409919 bytes), rx(5292290 bytes), latency(0.03), jitter(0.00),
packet-loss(0.00).
# diagnose sys link-monitor interface vd2-2 vd2-2_0
Interface(vd2-2_0): state(up, since Tue Jun 15 15:21:52 2021), bandwidth(up:640bps, down:0bps),
session count(IPv4:0, IPv6:0), tx(102242 bytes), rx(16388 bytes), latency(0.03), jitter(0.00),
packet-loss(0.00).
```

<!-- page 1562 -->
**To check BGP learned routes and determine if they are used in SD-WAN service:**

```
FGT # get router info bgp network 10.100.11.0/24
VRF 0 BGP routing table entry for 10.100.11.0/24
Paths: (2 available, best #2, table Default-IP-Routing-Table)
  Advertised to non peer-group peers:
   10.100.1.1
  Original VRF 0
  20 10
    10.100.1.1 from 10.100.1.1 (5.5.5.5)
      Origin incomplete metric 0, route tag 15, localpref 100, valid, external, best
      Community: 30:5
      Advertised Path ID: 2
       Last update: Thu Apr 22 10:27:27 2021
  Original VRF 0
  20 10
    10.100.1.5 from 10.100.1.5 (6.6.6.6)
      Origin incomplete metric 0, route tag 15, localpref 100, valid, external, best
      Community: 30:5
      Advertised Path ID: 1
       Last update: Thu Apr 22 10:25:50 2021
FGT # diagnose sys sdwan route-tag-list
Route-tag: 15, address: v4(1), v6(0)Last write/now: 6543391 6566007
        service(1), last read route-tag 15 at 6543420
Prefix(24): Address list(1):
        10.100.11.0-10.100.11.255 oif: 50 48
FGT # diagnose firewall proute list
list route policy info(vf=root):
id=2133196801(0x7f260001) vwl_service=1(DataCenter) vwl_mbr_seq=1 2 dscp_tag=0xff 0xff flags=0x40
order-addr tos=0x00 tos_mask=0x00 protocol=0 sport=0-65535 iif=0 dport=1-65535 oif=48(R150) oif=50
(R160)
destination(1): 10.100.11.0-10.100.11.255
source wildcard(1): 0.0.0.0/0.0.0.0
hit_count=0 last_used=2021-04-22 10:25:10
```
