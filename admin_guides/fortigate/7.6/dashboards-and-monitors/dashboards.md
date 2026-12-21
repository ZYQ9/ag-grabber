---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "Dashboards and Monitors"
title: "Dashboards"
pages: [139, 170]
---

# Dashboards

<!-- page 139 -->

A dashboard is a collection of widgets that show the status of your devices, network, and Security Fabric at a glance. Widgets are condensed monitors that display a summary of the key details about your FortiGate pertaining to routing, VPN, DHCP, devices, users, quarantine, and wireless connections.

The following dashboards are included in the dashboard templates:

| **Dashboard** | **Default Template** | **Use these widgets to:** |
|---|---|---|
| **Status** | • Comprehensive • Optimal | • View the device serial number, licenses, and administrators • View the status of devices in the security fabric • Monitor CPU and Memory usage • Monitor IPv4 and IPv6 sessions • View VMs and Cloud devices |
| **Dashboard** | **Default Template** | **Use these widgets to:** |
| **Security** | • Optimal | • View compromised hosts and host scan summary • View top threats and vulnerabilities |
| **Network** | • Optimal | • Monitor DHCP clients • Monitor IPsec VPN connections • Monitor current routing table • Monitor SD-WAN status |
| **Assets &** **Identities** | • Optimal | • View users and devices connected to the network • Identify threats from individual users and devices • View FortiGuard and FortiClient data • Monitor traffic bandwidth over time |
| **WiFi** | • Comprehensive • Optimal | • View FortiAP status, channel utilization, and clients • View login failures and signal strength • View the number of WiFi clients |

<!-- page 140 -->

## Resetting the default dashboard template

You can use the GUI to change the default dashboard template. The *Optimal* template contains a set of popular default dashboards and FortiView monitors. The *Comprehensive* template contains a set of default dashboards as well as all of the FortiView monitors.

Resetting the default template will delete any custom dashboards and monitors, and reset the widget settings.

**To reset all dashboards:**

**1.** Click the *Actions* menu next to *Add Dashboard* or *Add Monitor* and click *Reset All Dashboards*. The *Dashboard Setup* window opens.

**2.** Select *Optimal* or *Comprehensive* and click *OK*.

## Status dashboard

The *Status* dashboard provides an overview of your FortiGate device and the devices in your Security Fabric. If your FortiGate is a virtual machine, information about the virtual machine is also displayed in the dashboard.

<!-- page 141 -->

### Updating system information

The *System Information* widget contains links to the *Settings* module where you can update the *System Time*, *Uptime*, and *WAN IP*.

A notification will appear in the *Firmware* field when a new version of FortiOS is released. Click *Update firmware* *in System > Firmware & Registration* to view the available versions and update FortiOS.

### Viewing Fabric devices

The *Security Fabric* widget provides a visual overview of the devices connected to the Fabric and their connection status. Hover of a device icon to view more information about the device.

Click a device in the Fabric to:

- View the device in the physical or logical topology

- Register, configure, deauthorize, or log in to the device

<!-- page 142 -->

- Open *Diagnostics and Tools*

- View the *FortiClient Monitor*

These options will vary depending on the device.

Click *Expand & Pin hidden content* to view all the devices in the Fabric at once.

### Viewing administrators

The *Administrators* widget displays the active administrators and their access interface. Click the username to view the *Active Administrator Sessions* monitor. You can use the monitor to end an administrator's session.

If the GUI is using the default HTTPS certificate, a warning is shown where you can download the HTTPS CA certificate or change the HTTPS server certificate.

### Viewing logs sent for remote logging source

The *Logs Sent* widget displays chart for remote logging sources (FortiAnalyzer, FortiGate Cloud, and FortiAnalyzer Cloud) sent daily.

<!-- page 143 -->

### Resource widgets

The resource widgets show the current usage statistics for *CPU*, *Memory*, and *Sessions*.

Click the *CPU* monitor to show the per core CPU usage.

You can switch between *IPv4*, *IPv6*, or *IPv4+IPv6* in the *Sessions* monitor.

<!-- page 144 -->

## Security dashboard

The widgets in the *Security* dashboard provide a snapshot of the current threats and vulnerabilities targeting your Security Fabric.

The *Security* dashboard contains the following widgets:

| **Widget** | **Description** |
|---|---|
| **Compromised Hosts by** **Verdict** | Shows the session information for a compromised host. See Viewing session information for a compromised host on page 144. |
| **Top Threats by Threat Level** | Shows the top traffic sessions aggregated by threat. You can expand the widget to view drilldown information about the *Threat*, *Threat Category*, *Threat Level*, *Threat Score* and *Sessions*. |
| **Assets - Vulnerabilities** | Shows a summary of asset vulnerabilities. |

### Viewing session information for a compromised host

You can use the *Compromised Hosts by Verdict* widget to view the session information for a compromised host.

**To view session information for a compromised host in the GUI:**

**1.** Go to *Dashboard > Security* and expand the *Compromised Hosts by Verdict* widget.

**2.** Double-click a compromised host to view the session information.

<!-- page 145 -->

**3.** Select a session then click *View session logs* to view the session logs.

## Network dashboard

The widgets in the Network dashboard show information related to networking for this FortiGate and other devices connected to your Security Fabric. Use this dashboard to monitor the status of Routing, DHCP, SD-WAN, IPsec and Agentless VPN tunnels. All of the widgets in the *Network* dashboard can be expanded to full screen and saved as a monitor.

The *Network* dashboard contains the following widgets:

| **Widget** | **Description** |
|---|---|
| **Static & Dynamic Routing** | Shows the static and dynamic routes currently active in your routing table. The widget also includes policy routes, BGP neighbors and paths, and OSPF neighbors. See Static & Dynamic Routing monitor on page 146. |
| **DHCP** | Shows the addresses leased out by FortiGate's DHCP servers. See DHCP monitor on page 149. |
| **SD-WAN** | Shows a summary of the SD-WAN status, including ADVPN shortcut |
| **Widget** | **Description** |
|  | information. |
| **IPsec** | Shows the connection statuses of your IPsec VPN site to site and dial-up tunnels. See IPsec monitor on page 150. |
| **IP Pool Utilization** | Shows IP pool utilization. |

<!-- page 146 -->

### Static & Dynamic Routing monitor

The *Static & Dynamic Routing* monitor displays the routing table on the FortiGate, including all static and dynamic routing protocols in IPv4 and IPv6. You can also use this monitor to view policy routes, BGP neighbors and paths, and OSPF neighbors.

**To view the routing monitor in the GUI:**

**1.** Go to *Dashboard > Network*. **2.** Hover over the *Routing* widget, and click *Expand to Full Screen*. The *Routing* monitor is displayed. **3.** To view policy routes, click the monitors dropdown at the top of the page and select *Policy*.

**4.** To view neighbors and paths, click the monitors dropdown and select the required neighbor or path type. For example:

<!-- page 147 -->

- *BGP Neighbors*

- *BGP Paths*

**5.** To filter a column: **a.** Hover over the column heading, and click the *Filter/Configure Column* icon.

**b.** Configure the filter, then click *Apply*.

**6.** (Optional) Click the *Save as Monitor* button to save the widget as monitor.

<!-- page 148 -->

**To look up a route in the GUI:**

**1.** Click *Route Lookup*.

**2.** Enter an IP address in the *Destination* field. **3.** Configure the remaining options as needed, then click *OK*. The matching route is highlighted on the *Routing* monitor.

**To view the routing table in the CLI:**

```
# get route info routing-table all
```

Sample output:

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

<!-- page 149 -->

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

### DHCP monitor

The DHCP monitor shows all the addresses leased out by FortiGate's DHCP servers. You can use the monitor to revoke an address for a device, or create, edit, and delete address reservations.

**To view the DHCP monitor:**

**1.** Go to *Dashboard > Network*. **2.** Hover over the *DHCP* widget, and click *Expand to Full Screen*.

To filter or configure a column in the table, hover over the column heading and click the *Filter/Configure Column* button.

**To revoke a lease:**

**1.** Select a device in the table. **2.** In the toolbar, click *Revoke*, or right-click the device, and click *Revoke Lease(s)*. The *Confirm* page is displayed.

<!-- page 150 -->

**3.** Click *OK*.

A confirmation window opens only if there is an associated address reservation. If there is no address, the lease will be removed immediately upon clicking *Revoke*.

**To create a DHCP reservation:**

**1.** Select a server in the table. **2.** In the toolbar, click *Reservation > Create DHCP Reservation*, or right-click the device and click *Create* *DHCP Reservation*. The *Create New DHCP Reservation* page is displayed. **3.** Configure the DHCP reservation settings.

**4.** Click *OK*.

**To view top sources by bytes:**

**1.** Right-click a device in the table and click *Show in FortiView*. The *FortiView Sources by Bytes* widget is displayed.

**To view the DHCP lease list in the CLI:**

```
# execute dhcp lease-list
```

### IPsec monitor

The IPsec monitor displays all connected Site to Site VPN, Dial-up VPNs, and ADVPN shortcut tunnel information. It also includes pie charts for tunnel status and uptime, filters, and quick access to several tools. You can use the monitor to bring a phase 2 tunnel up or down or disconnect dial-up users. A notification appears in the monitor when users have not enabled two-factor authentication.

<!-- page 151 -->

**To access the IPsec monitor in the GUI:**

**1.** Use one of the following methods: **a.** Go to *Dashboard > Network* and hover over the *IPsec* widget, and click *Expand to Full Screen*. A warning appears when an unauthenticated user is detected.

To filter or configure a column in the table, hover over the column heading and click the *Filter/Configure Column* button.

**b.** Go to *VPN > VPN Tunnels* and click *View tunnel connections*.

**2.** Hover over a record in the table. A tooltip displays the *Phase 1* and *Phase 2* interfaces. A warning appears next to a user who has not enabled two-factor authentication. **3.** Click each pie chart to filter its information. For example, in the *VPN tunnel* pie chart, click the green pie or *Hub-1*. A filter icon displays beside *VPN tunnel*, the filter text displays in the *Search* bar, and the table displays the filtered results too.

<!-- page 152 -->

Clear the filter by clicking the filter icon beside *VPN tunnel* or clicking an *X* in the *Search* bar. **4.** Configure and filter the table as required, see Tables on page 55 for more information.

**To reset statistics:**

**1.** Select a tunnel in the table. **2.** In the toolbar, click *Reset Statistics* or right-click the tunnel, and click *Reset Statistics*. The *Confirm* dialog is displayed. **3.** Click *OK*.

**To bring a tunnel up:**

**1.** Select a tunnel in the table. **2.** Click *Bring Up*, or right-click the tunnel, and click *Bring Up*. The *Confirm* dialog is displayed. **3.** Click *OK*.

**To bring a tunnel down:**

**1.** Select a tunnel in the table. **2.** Click *Bring Down*, or right-click the tunnel, and click *Bring Down*. The entire tunnel, a phase 2 selector, or all phase 2 selectors can be brought down. The *Confirm* dialog is displayed. **3.** Click *OK*.

**To locate a tunnel on the VPN Map:**

**1.** Select a tunnel in the table. **2.** Click *More > Locate on VPN Map*, or right-click the tunnel, and click *Locate on VPN Map*.

<!-- page 153 -->

The *VPN Location Map* is displayed.

**3.** Click *OK* to close the map.

**To view tunnel connection in FortiView:**

**1.** In the table, select a tunnel. **2.** Click *More > Show in FortiView*, or right-click the tunnel and click *Show in FortiView*. The *FortiView VPN* pane is displayed. **3.** Click *X* to close the pane.

**To view the IPsec tunnel:**

**1.** In the table, select a tunnel. **2.** Click *More > View IPsec tunnel*, or right-click the tunnel and click *View IPsec tunnel*. The *VPN Tunnels* pane, filtered to the selected tunnel, is displayed. **3.** Click *OK* or *Cancel* to close the pane.

**To view matching logs for the tunnel:**

**1.** In the table, select a tunnel. **2.** Click *More > Show matching Logs*, or right-click the tunnel and click *Show matching logs*. The *Logs* pane is displayed. **3.** Click *OK* to close the pane.

<!-- page 154 -->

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
       seqno=1bcc esn=0 replaywin_lastseq=0000201a qat=0 rekey=0 hash_search_len=1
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

<!-- page 155 -->
## Assets & Identities

The *Assets & Identities* dashboard shows the current status of users and devices connected to your network. All of the widgets can be expanded to view as monitor. In monitor view, you can view asset details, create firewall addresses, deauthenticate users, add IP addresses, ban IP addresses, quarantine hosts, and other such tasks.

The *Assets & Identities* dashboard includes the following widgets:

| **Widget** | **Description** |
|---|---|
| **Assets** | Shows information from detected addresses, devices, and users on a single page. Information is grouped by device. For more information see Assets on page 155 and Asset details on page 157. |
| **Identities** | Shows information from detected addresses, devices, and users on a single page. Information is grouped by user. |
| **Firewall Users** | Monitor users that are logged into the network. |
| **Quarantine** | Monitor quarantined devices. |
| **Matched NAC Devices** | Monitor VLANs assigned to devices by FortiSwitch NAC policies. |

See also Asset Identity Center page on page 4253.

### Assets

You can enable device detection to allow FortiOS to monitor your networks and gather information about devices operating on those networks, including:

- MAC address

- IP address

- Operating system

- Hostname

- Username

- Endpoint tags

- When FortiOS detected the device and on which interface

You can enable device detection separately on each interface in *Network > Interfaces*.

Device detection is intended for devices directly connected to your LAN and DMZ ports. The widget is only available when your *Interface Role* is *LAN*, *DMZ* or *Undefined*. It is not available when the role is WAN.

**To view the assets monitor:**

**1.** Go to *Dashboard > Assets & Identities*. **2.** Hover over the *Assets* widget, and click *Click to expand*. The *Assets* monitor opens. If you are using the Comprehensive dashboard template, go to *Device Inventory Monitor*. **3.** Hover over a device to display a tooltip with information and buttons. **4.** Click the *Asset Details* button to view the details. See Asset details on page 157.

<!-- page 156 -->

To filter or configure a column in the table, hover over the column heading, and click *Filter/Configure Column*. See Assets and filtering on page 156.

### Assets and filtering

The *Assets* widget contains a series of summary charts that provide an overview of the operating system, vulnerability level, status, and interfaces. You can use these clickable charts to simplify filtering among your devices.

**To view the device inventory and apply a filter:**

**1.** Go to *Dashboard > Assets & Identities*. Hover over the *Assets* widget, and click *Click to expand*. The *Assets* monitor opens.

- Alternatively, if you are using the Comprehensive dashboard template, go directly to *Device Inventory* *Monitor*.

- You can also go directly to *Security Fabric > Asset Identity Center* to view the *Assets*. **2.** To filter a chart, click an item in the legend or chart area. The table displays the filter results. **3.** To combine filters, hover over a column heading and click *Filter/Configure Column*.

**4.** Click the filter icon in the top-right corner of the chart to remove the filter.

<!-- page 157 -->

**Filter examples**

**To filter all offline devices:**

**1.** In the *Status* chart, click *Offline* in the legend or on the chart itself.

**To filter all devices discovered on port2:**

**1.** In the *Interfaces* chart, click *port2*.

**To perform a free-style keyword search:**

**1.** In the search bar, type in your search string. For example, *Windows*. A search is performed on all fields, and returns devices where *Software OS* contains *Windows*. Note that if multiple strings are entered, they are searched as a single keyword.

### Asset details

The *Asset Details* pane provides comprehensive endpoint information to streamline the diagnostic process and reduce reliance on CLI commands.

**To view the Asset Details pane:**

**1.** Go to *Dashboard > Assets & Identities*. **2.** Hover over the *Assets* widget, and click *Click to Expand*. The *Assets* monitor opens. If you are using the Comprehensive dashboard template, go to *Device Inventory Monitor*. **3.** Select a row to display a toolbar that includes the *Asset Details* button:

<!-- page 158 -->

You can also hover over the device to display a tooltip with the *Asset Details* button.

**4.** Click *Asset Details* to display the details.

On the top-left of the *Asset Details* pane is information about the endpoint, such as MAC address, IP address, interface, and so on. The following buttons are also available for the endpoint:

- *Create > Firewall Address*

- *Create > Firewall Policy*

- *Quarantine > Quarantine Host*

- *Quarantine > Ban IP*

- *Disassociate* is available for endpoints using a WiFi interface

- *Packet capture* On the top-right are details about the WiFi or FortiLink interface when used by the endpoint. Along the bottom are tabs of information, depending on the endpoint and interface used:

| **Tab** | **Subtabs** |
|---|---|
| FortiView | Applications Destinations Sources Policies |
| **Tab** | **Subtabs** |
| Vulnerabilities/Vulnerabilities <number> KEVs | FortiClient IoT/OT |
| Logs | Forward Traffic ZTNA Traffic WiFi Events |
| WiFi Performance | N/A |
| NAC Policies | N/A |
| Dynamic Port Policies | N/A |

<!-- page 159 -->

Following are examples of the *Asset Details* pane for an endpoint named *PC75_WIN* using a VLAN interface: The *FortiView > Policies* tab:

- 

The *Vulnerabilities > FortiClient* tab:

- 

The *Dynamic Port Policies* tab:

- 

<!-- page 160 -->

You can also access the *Asset Details* pane by clicking the *Asset Details* button from the following GUI locations:

- On the *Dashboard > Assets & Identities* page:

- *Assets - Vulnerabilities*

- *Assets - FortiClient*

- On the *Security Fabric* page:

- Go to *Physical Topology*, and hover over an endpoint to display a tooltip that includes the *Asset Details* button.

- Go to *Asset Identity Center* page. Hover over a device to display a tooltip that includes the *Asset* *Details* button, or select a row in the table to display a toolbar that includes the *Asset Details* button.

- In the *WiFi & Switch Controller* menu:

- Go to *WiFi Clients*. Hover over a device to display a tooltip that includes the *Asset Details* button, or select a row in the table to display a toolbar that includes the *Asset Details* button.

<!-- page 161 -->

- Go to *FortiSwitch Clients*. Hover over a device to display a tooltip that includes the *Asset Details* button, or select a row in the table to display a toolbar that includes the *Asset Details* button.

- On the *Log & Report > Forward Traffic* page, hover over a device to display a tooltip that includes the *Asset* *Details* button:

### Adding MAC-based addresses to devices

Assets detected by device detection appear in the *Assets* widget. You can manage policies around devices by adding a new device object (MAC-based address) to a device. Once you add the MAC-based address, the device can be used in address groups or directly in policies.

**To add a MAC-based address to a device:**

**1.** Go to *Dashboard > Assets & Identities*. **2.** Hover over the *Assets* widget, and click *Click to expand*. The *Assets* monitor opens. If you are using the Comprehensive dashboard template, go to *Device Inventory Monitor*. **3.** Click a device, then click *Firewall Address > Create Firewall IP Address*. The *New Address* pane opens.

**4.** In the *Name* field, give the device a descriptive name so that it is easy to find it in the *Device* column.

<!-- page 162 -->

**5.** Configure the *MAC Address*.

**6.** Click *OK*, then refresh the page. The MAC address icon appears in the *Address* column next to the device name.

### Firewall Users monitor

The Firewall Users monitor displays all currently logged in firewall and proxy users. You can use the monitor to diagnose user-related logons or to highlight and deauthenticate a user.

**To view the firewall monitor:**

**1.** Go to *Dashboard > Assets & Identities*. **2.** Hover over the *Firewall Users* widget, and click *Click to expand*. If you are using the Comprehensive dashboard template, go to *Firewall User Monitor*.

<!-- page 163 -->

**3.** To show FSSO logons, click *Show all FSSO Logons* at the top right of the page. **4.** To switch to the proxy user view, click *Proxy* (next to the search bar). Proxy user view shows used that authenticated over ZTNA and explicit proxy.

To filter or configure a column in the table, hover over the column heading and click the *Filter/Configure Column* button.

When the number of users exceeds 2000, the page no longer displays the search bar, filter columns, or graphs because lazily-loaded results do not support these GUI features.

**To deauthenticate a user in the GUI:**

**1.** Go to *Dashboard > Assets & Identities*. **2.** Hover over the *Firewall Users* widget, and click *Click to expand*. **3.** (Optional) Use the *Search* field to search for a specific user. **4.** In the toolbar, click *Deauthenticate*, or right-click the user, and click *Deauthenticate*. The *Confirm* dialog is displayed. **5.** Click *OK*.

**To view and deauthenticate firewall users in the CLI:**

```
# diagnose firewall auth list
# diagnose firewall auth filter <parameters>
# diagnose firewall auth clear
```

**To view and deauthenticate proxy users in the CLI:**

```
# diagnose wad user list
# diagnose wad user clear <ID> <IP|IPv6> <VDOM>
```

or

```
# diagnose wad user clear
```

## WiFi dashboard

The *WiFi* dashboard provides an overview of your WiFi network's performance, including FortiAP status, channel utilization, WiFi clients and associated information, login failures, and signal strength.

To access the WiFi dashboard, go to *Dashboard > WiFi*.

<!-- page 164 -->

The WiFi dashboard can be customized per your requirements. To learn more about using and modifying dashboards and widgets, see Dashboards and Monitors on page 131.

This section describes the following monitors available for the WiFi Dashboard:

- FortiAP Status monitor on page 164

- Clients by FortiAP monitor on page 166

### FortiAP Status monitor

The *FortiAP Status* monitor displays the status and the channel utilization of the radios of FortiAP devices connected to a FortiGate. It also provides access to tools to diagnose and analyze connected APs.

**To view the FortiAP Status monitor:**

**1.** Go to *Dashboard > WiFi*. **2.** Hover over the *FortiAP Status* widget, and click *Expand to Full Screen*. The *FortiAP Status* monitor opens. **3.** (Optional) Click *Save as Monitor* to save the widget as monitor.

<!-- page 165 -->

**To view the Diagnostics and Tools menu:**

**1.** Right-click an *Access Point* in the table, and click *Diagnostics and Tools*. The *Diagnostics and Tools* dialog opens.

**2.** To monitor and analyze the FortiAP device, click on the tabs in the *Diagnostics and Tools* dialog, such as *Clients*, *Spectrum Analysis*, *VLAN Probe*, and so on.

The *Diagnostics and Tools* dialog is similar to the device dialog from *WiFi & Switch Controller > Managed* *FortiAPs*. To learn more about the various tabs and their functions, see Spectrum analysis of FortiAP E models, VLAN probe report, and Standardize wireless health metrics.

<!-- page 166 -->

### Clients by FortiAP monitor

The *Clients by FortiAP* monitor allows you to view detailed information about the health of individual WiFi connections in the network. It also provides access to tools to diagnose and analyze connected wireless devices.

**To view the Clients by FortiAP monitor:**

**1.** Go to *Dashboard > WiFi*. **2.** Hover over the *Clients by FortiAP* widget, and click *Expand to Full Screen*. The *Clients by FortiAP* monitor opens. **3.** (Optional) Click *Save as Monitor* to save the widget as monitor.

**To view the summary page for a wireless client:**

**1.** Right-click a client in the table and select *Diagnostics and Tools*. The *Diagnostics and Tools - <device>* page is displayed.

<!-- page 167 -->

**2.** (Optional) Click *Quarantine* to quarantine the client, **3.** (Optional) Click *Disassociate* to disassociate the client.

### Health status

The *Status* section displays the overall health for the wireless connection. The overall health of the connection is:

- Good if the value range for all three conditions are *Good*

- Fair or poor if one of the three conditions is *Fair* or *Poor* respectively.

| **Condition** | **Value Range** |
|---|---|
| **Signal Strength** | • *Good > -56dBm* • *-56dBm > Fair > -75dBm* • *Poor < -75dBm* |
| **Signal Strength/Noise** | • *Good > 39dBm* • *20dBm < Fair < 39dBm* • *Poor < 20dBm* |
| **Band** | • *Good = 5G band* • *Fair = 2.4G band* |

The summary page also has the following FortiView tabs:

<!-- page 168 -->

- *Performance*

- *Applications*

- *Destinations*

<!-- page 169 -->

- *Policies*

- *Logs*

## Agentless VPN monitor

The Agentless VPN monitor displays remote user logins and active connections. You can use the monitor to disconnect a specific connection. The monitor will notify you when VPN users have not enabled two-factor authentication.

**To view the Agentless VPN monitor in the GUI:**

**1.** Go to *Dashboard > Agentless VPN Monitor*. If the Agentless VPN Monitor is hidden, click *+* under the *Dashboard*, search for *Agentless VPN Monitor*, and add it to the display.

To filter or configure a column in the table, hover over the column heading and click the *Filter/Configure Column* button.

**To disconnect a user:**

**1.** Select a user in the table. **2.** In the table, right-click the user, and click *End Session*. The Confirm window opens. **3.** Click *OK*.

<!-- page 170 -->

**To monitor Agentless VPN users in the CLI:**

```
# get vpn ssl monitor
```

Sample output

```
Agentless VPN Login Users:
Index
        User
                Group
                        Auth Type
                                       Timeout
                                                      From
                                                               HTTP in/out
                                                                              HTTPS in/out
0
        amitchell
                        TAC
                                1(1)
                                                296
                                                       10.100.64.101
                                                                      3838502/11077721
                                                                                              0/0
1
        mmiles
                        Dev
                                1(1)
                                                292
                                                       10.100.64.101
                                                                      4302506/11167442
                                                                                              0/0
Agentless VPN sessions:
Index
        User
                Group
                        Source IP
                                       Duration
                                                      I/O Bytes
                                                                      Tunnel/Dest IP
```
