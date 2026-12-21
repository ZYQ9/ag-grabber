---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Dashboard"
title: "Assets and Identities dashboard"
pages: [152, 162]
---

# Assets and Identities dashboard

<!-- page 152 -->

The *Assets and Identities* dashboard includes several tabs of monitors that show the current status of users and devices connected to your network. You can view asset details, create firewall addresses, deauthenticate users, add IP addresses, ban IP addresses, quarantine hosts, and other such tasks.

The *Assets and Identities* dashboard includes the following tabs of monitors:

| **Tab** | **Description** |
|---|---|
| **Assets** | Contains the following tabs: • Asset: Shows information from detected addresses, devices, and users on a single page. Information is grouped by device. For more information see Assets on page 152 and Asset details on page 154. • Identities: Shows information from detected addresses, devices, and users on a single page. Information is grouped by user. |
| **DHCP** | Shows the addresses leased out by FortiGate's DHCP servers. See DHCP monitor on page 159. |
| **Firewall Users** | Monitor users that are logged into the network. |
| **Quarantine** | Monitor quarantined devices. |

See also Asset Identity Center page on page 4989.

## Assets

You can enable device detection to allow FortiOS to monitor your networks and gather information about devices operating on those networks, including:

- MAC address

- Operating system

- IP address

- Username

- Vulnerabilities

- Status

<!-- page 153 -->

- Endpoint tags

- Hostname

- When FortiOS detected the device and on which interface

You can enable device detection separately on each interface in *Network > Interfaces*.

Device detection is intended for devices directly connected to your LAN and DMZ ports. The monitor is only available when your *Interface Role* is *LAN*, *DMZ* or *Undefined*. It is not available when the role is WAN.

**To view the assets monitor:**

**1.** Go to *Dashboard > Assets and Identities*. The *Assets* monitor opens. **2.** Hover over a device to display a tooltip with information and buttons. **3.** Click the *Asset Details* button to view the details. See Asset details on page 154.

To filter or configure a column in the table, hover over the column heading, and click *Filter/Configure* *Column*. See Assets and filtering on page 153.

### Assets and filtering

The *Assets* monitor contains a series of summary charts that provide an overview of the operating system, vulnerability level, status, and interfaces. You can use these clickable charts to simplify filtering among your devices.

**To view the device inventory and apply a filter:**

**1.** Go to *Dashboard > Assets and Identities > Assets*. The *Assets* monitor opens. You can also go directly to *Security Fabric > Asset Identity Center* to view the *Assets*. **2.** To filter a chart, click an item in the legend or chart area. The table displays the filter results. **3.** To combine filters, hover over a column heading and click *Filter/Configure Column*.

<!-- page 154 -->

**4.** Click the filter icon in the top-right corner of the chart to remove the filter.

**To filter all offline devices:**

**1.** In the *Status* chart, click *Offline* in the legend or on the chart itself.

**To filter all devices discovered on port2:**

**1.** Go to *Dashboard > Network Monitor*. **2.** In the *Interfaces* chart, click *port2*.

**To perform a free-style keyword search:**

**1.** In the search bar, type in your search string. For example, *Windows*. A search is performed on all fields, and returns devices where *Software OS* contains *Windows*. Note that if multiple strings are entered, they are searched as a single keyword.

### Asset details

The *Asset Details* pane provides comprehensive endpoint information to streamline the diagnostic process and reduce reliance on CLI commands.

**To view the Asset Details pane:**

**1.** Go to *Dashboard > Assets and Identities > Assets*. The *Assets* monitor open **2.** Select a row to display a toolbar that includes the *Asset Details* button: You can also hover over the device to display a tooltip with the *Asset Details* button.

<!-- page 155 -->

**3.** Click *Asset Details* to display the details.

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
| Vulnerabilities/Vulnerabilities <number> KEVs | FortiClient |
| **Tab** | **Subtabs** |
|  | IoT/OT |
| Logs | Forward Traffic ZTNA Traffic WiFi Events |
| WiFi Performance | N/A |
| NAC Policies | N/A |
| Dynamic Port Policies | N/A |

<!-- page 156 -->

Following are examples of the *Asset Details* pane for an endpoint named *PC75_WIN* using a VLAN interface: The *FortiView > Policies* tab:

- 

The *Vulnerabilities > FortiClient* tab:

- 

The *Dynamic Port Policies* tab:

- 

<!-- page 157 -->

You can also access the *Asset Details* pane by clicking the *Asset Details* button from the following GUI locations:

- On the *Dashboard > Assets and Identities* page:

- *Assets - Vulnerabilities*

- *Assets - FortiClient*

- On the *Security Fabric* page:

- Go to *Topology*, and hover over an endpoint to display a tooltip that includes the *Asset Details* button.

- Go to *Asset Identity Center* page. Hover over a device to display a tooltip that includes the *Asset* *Details* button, or select a row in the table to display a toolbar that includes the *Asset Details* button.

- In the *WiFi & Switch Controller* menu:

- Go to *WiFi Clients*. Hover over a device to display a tooltip that includes the *Asset Details* button, or select a row in the table to display a toolbar that includes the *Asset Details* button.

- Go to *FortiSwitch Clients*. Hover over a device to display a tooltip that includes the *Asset Details* button, or select a row in the table to display a toolbar that includes the *Asset Details* button.

<!-- page 158 -->

- On the *Log & Report > Forward Traffic* page, hover over a device to display a tooltip that includes the *Asset* *Details* button:

### Adding MAC-based addresses to devices

Assets detected by device detection appear in the *Assets* monitor. You can manage policies around devices by adding a new device object (MAC-based address) to a device. Once you add the MAC-based address, the device can be used in address groups or directly in policies.

**To add a MAC-based address to a device:**

**1.** Go to *Dashboard > Assets & Identities > Assets*. The *Assets* monitor opens. **2.** Click a device, then click *Create > Firewall Address > Create Firewall IP Address*. The *New Address* pane opens.

**3.** In the *Name* field, give the device a descriptive name so that it is easy to find it in the *Device* column. **4.** Configure the *MAC Address*.

<!-- page 159 -->

**5.** Click *OK*, then refresh the page. The MAC address icon appears in the *Address* column next to the device name.

## DHCP monitor

The DHCP monitor shows all the addresses leased out by FortiGate's DHCP servers. You can use the monitor to revoke an address for a device, or create, edit, and delete address reservations.

**To view the DHCP monitor:**

**1.** Go to *Dashboard > Asset and Identities > DHCP*.

To filter or configure a column in the table, hover over the column heading and click the *Filter/Configure Column* button.

<!-- page 160 -->

**To revoke a lease:**

**1.** Select a device in the table. **2.** In the toolbar, click *Revoke*, or right-click the device, and click *Revoke Lease(s)*. The *Confirm* page is displayed. **3.** Click *OK*.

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

## Firewall Users monitor

The *Firewall Users* monitor displays all currently logged in firewall and proxy users. You can use the monitor to diagnose user-related logons or to highlight and deauthenticate a user.

<!-- page 161 -->

**To view the firewall monitor:**

**1.** Go to *Dashboard > Assets and Identities > Firewall Users*. **2.** On the *Firewall* tab, click *Show all FSSO Logons* at the top-right of the page to show FSSO logons. **3.** To switch to the proxy user view, click *Proxy* (next to the search bar). Proxy user view shows used that authenticated over ZTNA and explicit proxy.

To filter or configure a column in the table, hover over the column heading and click the *Filter/Configure Column* button.

When the number of users exceeds 2000, the page no longer displays the search bar, filter columns, or graphs because lazily-loaded results do not support these GUI features.

**To deauthenticate a user in the GUI:**

**1.** Go to *Dashboard > Assets and Identities > Firewall Users*. **2.** (Optional) Use the *Search* field to search for and select a specific user. **3.** In the toolbar, click *Deauthenticate*, or right-click the user, and click *Deauthenticate*. The *Confirm* dialog is displayed. **4.** Click *OK*.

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

<!-- page 162 -->

```
# diagnose wad user clear
```
