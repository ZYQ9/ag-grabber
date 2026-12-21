---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Dashboard"
title: "Network Monitor dashboard"
pages: [162, 172]
---

# Network Monitor dashboard

<!-- page 162 -->

The *Network Monitor* dashboard contains several tabs of monitors that show information related to networking for this FortiGate and other devices connected to your Security Fabric. Use this dashboard to monitor the status of Routing, SD-WAN, and VPN tunnels. All of the widgets in the *Network* dashboard can be expanded to full screen and saved as a monitor.

The *Network Monitor* dashboard contains the following tabs of monitors:

| **Tab** | **Description** |
|---|---|
| **Routing** | Shows the static and dynamic routes currently active in your routing table. The widget also includes policy routes, BGP neighbors and paths, and OSPF neighbors. See Routing monitor on page 162. |
| **Security** | Shows compromised hosts, top threats, and asset vulnerabilities. See Security on page 166. |
| **SD-WAN** | Shows a summary of the SD-WAN status, including ADVPN shortcut information. |
| **VPN** | Shows the connection statuses of your IPsec VPN site to site and dial-up tunnels. See VPN monitor on page 167. |

## Routing monitor

The *Routing* monitor displays the routing table on the FortiGate, including all static and dynamic routing protocols in IPv4 and IPv6. You can also use this monitor to view policy routes, BGP neighbors and paths, and OSPF neighbors.

<!-- page 163 -->

**To view the routing monitor in the GUI:**

**1.** Go to *Dashboard > Network Monitor > Routing*. The *Routing* monitor is displayed. **2.** Click the dropdown at the top of the page and select *Policy* to view policy routes.

**3.** Click the dropdown and select the required neighbor or path type to view neighbors and paths. For example:

- *BGP Neighbors*

- *BGP Paths*

<!-- page 164 -->

**4.** To filter a column: **a.** Hover over the column heading, and click the *Filter/Configure Column* icon.

**b.** Configure the filter, then click *Apply*.

**5.** (Optional) Click the *Save as Monitor* button to save the widget as monitor.

**To look up a route in the GUI:**

**1.** Click *Route Lookup*.

**2.** Enter an IP address in the *Destination* field. **3.** Configure the remaining options as needed, then click *OK*. The matching route is highlighted on the *Routing* monitor.

**To view the routing table in the CLI:**

```
# get route info routing-table all
```

Sample output:

<!-- page 165 -->

```
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP
O - OSPF, IA - OSPF inter area
N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
E1 - OSPF external type 1, E2 - OSPF external type 2
i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area
* - candidate default
Routing table for VRF=0
S*
        0.0.0.0/0 [1/0] via 10.0.10.1, To-HQ-A
[1/0] via 10.0.12.1, To-HQ-MPLS
[1/0] via 10.10.11.1, To-HQ-B
[1/0] via 10.100.67.1, port1
[1/0] via 10.100.67.9, port2
C
        10.0.10.0/24 is directly connected, To-HQ-A
C
        10.0.10.2/32 is directly connected, To-HQ-A
C
        10.0.11.0/24 is directly connected, To-HQ-B
C
        10.0.11.2/32 is directly connected, To-HQ-B
C
        10.0.12.0/24 is directly connected, To-HQ-MPLS
C
        10.0.12.2/32 is directly connected, To-HQ-MPLS
C
        10.1.0.0/24 is directly connected, port3
C
        10.1.0.2/32 is directly connected, port3
C
        10.1.0.3/32 is directly connected, port3
C
        10.1.100.0/24 is directly connected, vsw.port6
```

**To look up a firewall route in the CLI:**

```
# diagnose firewall proute list
```

Sample output:

```
list route policy info(vf=root):
id=1(0x01) dscp_tag=0xfc 0xfc flags=0x0 tos=0x00 tos_mask=0x00 protocol=0 sport=0-0 iif=15(Branch-
HQ-A) dport=0-65535 path(1) oif=15(Branch-HQ-A)
source wildcard(1): 0.0.0.0/0.0.0.0
destination wildcard(1): 0.0.0.0/0.0.0.0
hit_count=0 last_used=2023-05-10 13:04:05
id=2(0x02) dscp_tag=0xfc 0xfc flags=0x0 tos=0x00 tos_mask=0x00 protocol=0 sport=0-0 iif=16(Branch-
HQ-B) dport=0-65535 path(1) oif=16(Branch-HQ-B)
source wildcard(1): 0.0.0.0/0.0.0.0
destination wildcard(1): 0.0.0.0/0.0.0.0
hit_count=0 last_used=2023-05-10 13:04:05
id=3(0x03) dscp_tag=0xfc 0xfc flags=0x0 tos=0x00 tos_mask=0x00 protocol=0 sport=0-0 iif=17(HQ-
MPLS) dport=0-65535 path(1) oif=17(HQ-MPLS)
source wildcard(1): 0.0.0.0/0.0.0.0
destination wildcard(1): 0.0.0.0/0.0.0.0
hit_count=0 last_used=2023-05-10 13:04:05
```

<!-- page 166 -->
## Security

The *Security* monitor provides a snapshot of the current threats and vulnerabilities targeting your Security Fabric.

The *Security* monitor contains the following widgets:

| **Widget** | **Description** |
|---|---|
| **Compromised Hosts by** **Verdict** | Shows the session information for a compromised host. Click to expand the widget and view details. See Viewing session information for a compromised host on page 166. |
| **Top Threats by Threat Level** | Shows the top traffic sessions aggregated by threat. Click to expand the widget and view details about the *Threat*, *Threat* *Category*, *Threat Level*, *Threat Score* and *Sessions*. |
| **Assets - Vulnerabilities** | Shows the number of devices and the associated vulnerability level. Click to expand the widget and view details. |

### Viewing session information for a compromised host

You can use the *Compromised Hosts by Verdict* widget to view the session information for a compromised host.

**To view session information for a compromised host in the GUI:**

**1.** Go to *Dashboard > Network Monitor > Security*, and click the *Compromised Hosts by Verdict* widget to expand it.

**2.** Double-click a compromised host to view the session information.

<!-- page 167 -->

**3.** Select a session then click *View session logs* to view the session logs.

## VPN monitor

The *VPN* monitor displays information about all connected Site to Site VPN, Dial-up VPNs, ADVPN shortcut tunnel, and FGSP tunnel roles. It also includes pie charts for uptime, tunnel status, and HA summary as well as filters and quick access to several tools. You can use the monitor to bring a phase 2 tunnel up or down or disconnect dial-up users. A notification appears in the monitor when users have not enabled two-factor authentication.

<!-- page 168 -->

**To access the VPN monitor in the GUI:**

**1.** Use one of the following methods: **a.** Go to *Dashboard > Network Monitor > VPN*. A warning appears when an unauthenticated user is detected.

To filter or configure a column in the table, hover over the column heading and click the *Filter/Configure Column* button.

**b.** Go to *VPN > VPN Tunnels* and click *View tunnel connections*.

**2.** Hover over a record in the table. A tooltip displays the *Phase 1* and *Phase 2 Tunnel* interfaces. A warning appears next to a user who has not enabled two-factor authentication. **3.** Click each pie chart to filter its information. For example, in the *VPN tunnel* pie chart, click the green pie or *Hub-1*. A filter icon displays beside *VPN tunnel*, the filter text displays in the *Search* bar, and the table displays the filtered results too.

Clear the filter by clicking the filter icon beside *VPN tunnel* or clicking an *X* in the *Search* bar. **4.** Configure and filter the table as required, see Tables on page 58 for more information.

**To view FGSP tunnel roles in the GUI:**

**1.** Go to *Dashboard > Network Monitor*, and click the *VPN* tab. **2.** Hover the mouse over the first row in the table to display and click the *Configure table* gear icon. The configuration options for the table appear. **3.** Move *Role* from the inactive to the active columns and click *Apply*. The *Role* column appears in the table. **4.** In the *Role* column, view the FGSP HA role: *Sync primary*, *Standby*, or *Standalone*. **5.** In the *HA Summary* pie chart, view how many FortiGates are in *Sync primary*, *Standby*, or *Standalone* FGSP HA roles.

<!-- page 169 -->

**To reset statistics:**

**1.** Select a tunnel in the table. **2.** In the toolbar, click *Reset Statistics* or right-click the tunnel, and click *Reset Statistics*. The *Confirm* dialog is displayed. **3.** Click *OK*.

**To bring a tunnel up:**

**1.** Select a tunnel in the table. **2.** Click *Bring Up*, or right-click the tunnel, and click *Bring Up*. The *Confirm* dialog is displayed. **3.** Click *OK*.

**To bring a tunnel down:**

**1.** Select a tunnel in the table. **2.** Click *Bring Down*, or right-click the tunnel, and click *Bring Down*. The entire tunnel, a phase 2 selector, or all phase 2 selectors can be brought down. The *Confirm* dialog is displayed. **3.** Click *OK*.

**To locate a tunnel on the VPN Map:**

**1.** Select a tunnel in the table. **2.** Click *More > Locate on VPN Map*, or right-click the tunnel, and click *Locate on VPN Map*.

The *VPN Location Map* is displayed.

<!-- page 170 -->

**3.** Click *OK* to close the map.

**To view tunnel connection in FortiView:**

**1.** In the table, select a tunnel. **2.** Click *More > Show in FortiView*, or right-click the tunnel and click *Show in FortiView*. The *FortiView VPN* pane is displayed. **3.** Click *X* to close the pane.

**To view the IPsec tunnel:**

**1.** In the table, select a tunnel. **2.** Click *More > View IPsec tunnel*, or right-click the tunnel and click *View IPsec tunnel*. The *VPN Tunnels* pane, filtered to the selected tunnel, is displayed. **3.** Click *OK* or *Cancel* to close the pane.

**To view matching logs for the tunnel:**

**1.** In the table, select a tunnel. **2.** Click *More > Show matching Logs*, or right-click the tunnel and click *Show matching logs*. The *Logs* pane is displayed. **3.** Click *OK* to close the pane.

**To view the IPsec monitor in the CLI:**

```
# diagnose vpn tunnel list
```

Sample output:

```
list all ipsec tunnel in vd 0
------------------------------------------------------
name=Branch-HQ-B_1 ver=2 serial=8 10.100.65.101:0->10.100.67.13:0 tun_id=10.0.11.2 tun_
id6=::10.0.0.8 dst_mtu=1500 dpd-link=on weight=1
bound_if=7 lgwy=static/1 tun=intf mode=dial_inst/3 encap=none/74408 options[122a8]=npu rgwy-chg
frag-rfc
          run_state=0 role=primary accept_traffic=1 overlay_id=0
parent=Branch-HQ-B index=1
proxyid_num=1 child_num=0 refcnt=5 ilast=0 olast=0 ad=s/1
stat: rxp=1000472 txp=869913 rxb=184682116 txb=40548952
dpd: mode=on-idle on=1 idle=60000ms retry=3 count=0 seqno=1
natt: mode=none draft=0 interval=0 remote_port=0
fec: egress=0 ingress=0
proxyid=Branch-HQ-B proto=0 sa=1 ref=6 serial=1 ads
  src: 0:0.0.0.0-255.255.255.255:0
  dst: 0:0.0.0.0-255.255.255.255:0
  SA:
       ref=3 options=20a03 type=00 soft=0 mtu=1438 expire=414/0B replaywin=2048
       seqno=1bcc esn=0 replaywin_lastseq=0000201a qat=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=1790/1800
  dec: spi=b4d54183 esp=aes key=16 6735d235de02f37d26809c0e8be44bbf
       ah=sha1 key=20 17261a0387d9c9a33a00a47bcf260fc59150535e
  enc: spi=28572715 esp=aes key=16 48b8a72ae69eee58699b43692ce1ccf1
       ah=sha1 key=20 3e7a219f4da33c785302ae7b935a6c15c4cc2a2a
  dec:pkts/bytes=16434/3317744, enc:pkts/bytes=14230/1299224
  npu_flag=00 npu_rgwy=10.100.67.13 npu_lgwy=10.100.65.101 npu_selid=3 dec_npuid=0 enc_npuid=0
------------------------------------------------------
name=Branch-HQ-A ver=2 serial=1 10.100.64.101:0->0.0.0.0:0 tun_id=10.0.0.1 tun_id6=::10.0.0.1 dst_
mtu=0 dpd-link=on weight=1
bound_if=3 lgwy=static/1 tun=intf mode=dialup/2 encap=none/552 options[0228]=npu frag-rfc
role=primary accept_traffic=1 overlay_id=0
proxyid_num=0 child_num=2 refcnt=4 ilast=43124593 olast=43124593 ad=/0
stat: rxp=1860386 txp=1598633 rxb=215561858 txb=71724716
dpd: mode=on-idle on=0 idle=60000ms retry=3 count=0 seqno=0
natt: mode=none draft=0 interval=0 remote_port=0
fec: egress=0 ingress=0
run_tally=0
------------------------------------------------------
name=Branch-HQ-B ver=2 serial=2 10.100.65.101:0->0.0.0.0:0 tun_id=10.0.0.2 tun_id6=::10.0.0.2 dst_
mtu=0 dpd-link=on weight=1
...
```

<!-- page 171 -->
**To view the HA summary in the CLI:**

```
# diag vpn tunnel ha-summary
vpn1: sync-primary=1 standby=0 standalone=0
site1: sync-primary=1 standby=0 standalone=0
```

**To view the summary of the HA role for phase1 gateways in the CLI:**

```
diagnose vpn tunnel ha-summary <gateway name>
```

The `<gateway name>` argument is optional. Leave `<gateway name>` empty to display the HA role summary for all phase1 gateways.

<!-- page 172 -->
