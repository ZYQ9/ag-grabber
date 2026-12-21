---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "Fortinet Security Fabric"
title: "Using the Security Fabric"
pages: [4245, 4303]
---

# Using the Security Fabric

<!-- page 4245 -->

The following topics provide information about using and deploying the Security Fabric:

- Dashboard widgets on page 4246

- Topology on page 4247

- Asset Identity Center page on page 4253

- OT asset visibility and network topology on page 4258

- KEV information in IoT/OT vulnerabilities on page 4265

- WebSocket for Security Fabric events on page 4269

- Deploying the Security Fabric on page 4270

- Deploying the Security Fabric in a multi-VDOM environment on page 4278

<!-- page 4246 -->

- Other Security Fabric topics on page 4284

## Dashboard widgets

Security Fabric widgets can be added to FortiGate dashboards, including:

- Security Fabric status on page 4246

- FortiGate Cloud on page 4246

### Security Fabric status

The Security Fabric status widget shows a summary of the devices in the Security Fabric.

Hover the cursor over the top icons to view pop-ups showing the statuses of the devices in the fabric.

The device tree shows devices that are connected, or could be connected, to you Security Fabric, according to the following color scheme:

- Blue: connected to the network

- Gray: not configured or not detected

- Red: no longer connected or not authorized

Hover over a device in the tree to view details about the device, such as it's serial number, operation mode, IP address, CPU and memory usage, and others, depending on the device type.

Unauthorized FortiAP and FortiSwitch devices are highlighted in the list, and can be authorized by clicking on the device name.

### FortiGate Cloud

The FortiGate Cloud widget shows the FortiGate Cloud status and information. If your account is not activated, you can activate it from the widget.

<!-- page 4247 -->

**To activate your FortiGate Cloud account:**

**1.** Click on the *Not Activated* button and select *Activate*. The *Activate FortiGate Cloud* pane opens. **2.** If you already have an account: **a.** Fill in your email address, password, country or region, and reseller. **b.** Click *OK*. **3.** If you are creating an account: **a.** In the *FortiCloud* field select *Create Account*. **b.** Fill in all of the required information. **c.** Click *OK*.

## Topology

The full Security Fabric topology can be viewed on the root FortiGate. Downstream FortiGate devices' topology views do not include upstream devices.

The *Physical Topology* page shows the physical structure of your network, including all connected devices and the connections between them. The *Logical Topology* page shows information about the interfaces that connect devices to the Security Fabric.

In both topology pages, you can use filtering and sorting options to control the information that is shown. Hover the cursor over a device icon, port number, or endpoint to open a tooltip that shows information about that specific device, port, or endpoint. Right-click on a device to log into, configure, or deauthorize it. Right-click on an endpoint to perform various tasks, such as drilling down for more details in FortiView, quarantining the host, and banning the IP address.

The small number that might be shown in the top right corner of a device icon is the number of security ratings recommendations or warnings for that device. The circle color indicates the severity of the highest security rating check that failed. Clicking it opens the *Security Rating* page. See Security rating on page 4317 for more information.

### Views

From the dropdown list beside the search bar, select one of the following views:

<!-- page 4248 -->

- *Device Traffic*: organize devices by traffic.

- *Device Count*: organize devices by the number of devices connected to it.

- *Device Operating System*: organize devices by operating system.

- *Device Hardware Vendor*: organize devices by hardware vendor.

- *Risk*: only include devices that have endpoints with medium, high, or critical risk values of the specified type: *All*, *Compromised Host*, *Vulnerability*, or *Threat Score*.

- *No Devices*: do not show endpoints.

### Endpoint groups

The *Device Traffic* and *Device Count* views display endpoint groups as donut charts, with the total number of endpoints in the group in the center of the chart. Each sector of the donut chart represents a different endpoint operating system.

To zoom in on a donut chart, click any chart sector. Each sector represents a different endpoint OS. Hovering over each sector allows you to see the OS that the sector represents and the number of endpoints that have that OS installed.

<!-- page 4249 -->

In this example, the endpoint group contains a total of nine endpoints, with the following OSes installed:

| **Donut sector color** | **OS** | **Number of endpoints** |
|---|---|---|
| Orange | Linux | 2 |
| Green | FortiMail | 1 |
| Red | FortiManager | 1 |
| Blue | Other | 5 |

To view the endpoint group in a bubble pack display, click the *+* button in the center of the donut chart. You can view each individual endpoint in the bubble pack view.

### FortiAP and FortiSwitch devices

Newly discovered FortiAP and FortiSwitch devices are initially shown in the topologies with gray icons to indicate that they have not been authorized. To authorize a device, click on the device icon or name and select *Authorize*. Once authorized, the device icon will turn blue.

Right-click on an authorized FortiAP device to *Deauthorize* or *Restart* the device. Right-click on a FortiSwitch device to *Deauthorize*, *Restart*, or *Upgrade* the device, or to *Connect to the CLI*.

FortiAP and FortiSwitch links are enhanced to show link aggregation groups for the inter-switch link (ISL-LAG). To differentiate them from physical links, ISL-LAG links are shown with a thicker line. The endpoint circles can also be used as a reference to identify ISL-LAG groups that have more than two links.

### Managed clients connected over a VPN

When managed clients are connected over a VPN, EMS collects user information about these registered clients, such as the VPN connection information. The FortiGate can synchronize this user information from EMS and display it in the logical topology view to provide a detailed picture of clients and their associated VPN interfaces.

<!-- page 4250 -->

Client using an IPsec VPN interface:

Client using an Agentless VPN interface:

### Critical risks

Click the *Critical Risks* button to see a list of endpoints that are deemed critical risks, organized by threat severity. These are the red endpoints in the current topology view.

For each endpoint, the user's photo, name, IP address, email address, and phone number are shown. The number of vulnerabilities of each severity is shown, and if the IoC verdict is that the endpoint is compromised.

If applicable, the endpoint's host can be quarantined (click *Quarantine Host*) or their IP address can be banned (click *Ban IP*).

The dropdown menu also provides options to drill down to more information on compromised hosts or endpoint vulnerabilities.

<!-- page 4251 -->

### Consolidated risk view

The consolidated *Risk* view mode displays different risks within the Security Fabric topology. You can use the *Risk* view mode to filter threats by *Compromised Hosts*, *Vulnerability*, and *Threat Score*.

**To access the consolidated risk view mode:**

**1.** On one of the topology pages, in the view option dropdown list beside the search bar, select *Risk*.

**2.** Select one of the following options from the *Risk Type* dropdown menu: **a.** *All* **b.** *Compromised Hosts* **c.** *Vulnerability* **d.** *Threat Score* **3.** When devices fit into the risk metric, they will appear in the endpoint groups. Click the *+* in the endpoint group to display the devices in a bubble chart.

<!-- page 4252 -->

### Viewing and controlling network risks in topology view

On the physical and logical topology pages, you can view and control compromised hosts. Compromised hosts behind a FortiSwitch or FortiAP can be quarantined.

**To view a compromised endpoint host:**

**1.** Test that FortiGate detects a compromised endpoint host by opening a browser on the endpoint host and entering a malicious website URL. The browser displays a *Web Page Blocked!* warning and does not allow access to the website. **2.** On the root FortiGate, go to *Security Fabric > Physical Topology* or *Security Fabric > Logical Topology*. Expand the endpoint group connected to a FortiSwitch or FortiAP. The endpoint host connected to the switch is highlighted in red. Mouse over the endpoint host to view a tooltip that shows the IoC verdict. The endpoint host is compromised.

**To quarantine a compromised endpoint host:**

**1.** On the *Physical Topology* or *Logical Topology* page, right-click the endpoint host and select *Quarantine* *Host*. A dialog displays the FortiGate, host MAC address, and description of the host to be quarantined. Quarantine entries for each MAC address will be created on the FortiGate that the FortiSwitch or FortiAP is connected to. **2.** Click *OK*. **3.** Go to *Dashboard > Assets & Identities* and click the *Quarantine* widget to expand it. **4.** In the top-right corner, use the dropdown to select the FortiGate in which this host was quarantined. In this example, it is the Enterprise_Second_Floor FortiGate.

<!-- page 4253 -->

**5.** On the endpoint host, open a browser and visit a website such as https://www.fortinet.com/. If the website cannot be accessed, this confirms that the endpoint host is quarantined.

**To show the quarantined device from the CLI:**

**1.** Log in to the downstream device where the host was quarantined (Enterprise_Second_Floor). **2.** Enter the following show command:

```
Enterprise_Second_Floor # show user quarantine
config user quarantine
    set firewall-groups "QuarantinedDevices"
    config targets
        edit "Erin Malone PC"
            set description "Manually quarantined"
            config macs
                edit **:**:**:**:**:**
                    set description "manual-qtn Hostname: Erin Malone PC"
                next
            end
        next
    end
end
```

## Asset Identity Center page

The *Asset Identity Center* page unifies information from detected addresses, devices, and users into a single page, while building a data structure to store the user and device information in the backend. The *Asset* view groups information by *Device*, while the *Identity* view groups information by *User*. Hover over a device or a user in the GUI to perform different actions relevant to the object, such as adding a firewall device address, adding an IP address, banning the IP, quarantining the host, and more.

When the FortiGate does not have a disk:

- Device charts are hidden on the *Security Fabric > Asset Identity Center* page.

- In *Dashboard > Assets & Identities*, the widget preview page displays a total count instead of the preview chart for asset-related widgets. Asset-related widgets include *Assets*, *Assets - FortiClient* and *Assets - Vulnerability*.

<!-- page 4254 -->

**To view the Asset Identity Center page:**

**1.** Go to *Security Fabric > Asset Identity Center*. **2.** Click *Asset* to view information by device. There are four donut charts with device related information: *Software OS*, *Vulnerability Level*, *Status*, and *Interface*. The default table columns are *Device*, *Software OS*, *Address*, *User*, *FortiClient User*, *Vulnerabilities*, *Status*, and *Endpoint Tags*. The optional columns are *Device Family*, *Device Type*, *EMS Serial*, *EMS Tenant ID*, *Firewall Address*, *FortiSwitch*, *Hardware Vendor*, *Hardware Version*, *Hostname*, *Interface*, *IP Address*, *Last* *Seen*, *Port*, *Server*, *VLAN*, and *Vulnerability Level*. Devices with vulnerabilities are highlighted in red.

**3.** Click *Identity* to view information by user. The default table columns are *User*, *Device*, and *Properties*. The optional columns are *IP Address*, *Logoff Time*, and *Logon Time*.

Each view has a dropdown option to view the information within different time frames (*Latest*, *1 hour*, *24* *hours*, and *7 days*). The page displays user and device relationships, such as which users are logged in to multiple devices or if multiple users are logged in to single devices.

<!-- page 4255 -->

**4.** Hover over a device in the list to view the tooltip and possible actions. The options under the *Firewall* *Address* dropdown are *Create Firewall Device Address* and *Create Firewall IP Address*. The options under the *Quarantine* dropdown are *Quarantine Host* and *Ban IP*.

### Diagnostics

The following options are available for `diagnose user-device-store unified <option>`:

| **Option** | **Description** |
|---|---|
| `device-memory-query` | Get device records and associated user records from memory. |
| `device-query` | Get device records and associated user records from memory and disk. |
| `user-memory-query` | Get user records and associated device records from memory. |
| `user-query` | Get user records and associated device records from memory and disk. |
| `re-query` | Retrieve query by `<query-id> <iteration-start> <iteration-count>` (takes 0-3 arguments). |
| `list` | List unified queries. |
| `clear` | Delete all unified queries. |
| `dump` | Dump unified query stats by `<query-id>` (takes 0-1 arguments). |
| **Option** | **Description** |
| `delete` | Delete unified query by `<query-id>` (takes 0-1 arguments). |
| `stats` | Get statistics for unified queries. |
| `debug` | Enable/disable debug logs for unified queries. |

<!-- page 4256 -->

### IoT vulnerabilities

Hovering over the data in the *Vulnerabilities* column displays a list of *FortiGuard IoT/OT Detected Vulnerabilities* and *FortiClient Detected Vulnerabilities*. Clicking the *View IoT/OT Vulnerabilities* button in the tooltip opens the *View IoT/OT Vulnerabilities* table that includes the *Vulnerability ID*, *Type*, *Severity*, *Reference*, *Description*, and *Patch Signature ID*. Each entry in the *Reference* column includes the CVE number and a link to the CVE details.

The following settings are required to display IoT devices:

**1.** The FortiGate must have a valid Attack Surface Security Rating service license. **2.** Device detection must be configured on a LAN interface used by IoT devices.

**To configure device detection in the GUI:**

**a.** Go to *Network > Interfaces* and edit a LAN interface. **b.** Enable *Device detection*. **c.** Click *OK*.

**To configure device detection in the CLI:**

```
config system interface
    edit <name>
        set device-identification enable
    next
end
```

**3.** Configure a firewall policy with an application control sensor.

**To view IoT asset vulnerabilities in the GUI:**

**1.** Go to *Security Fabric > Asset Identity Center*. Ensure the *Asset* list view is selected. **2.** Select a device with IoT vulnerabilities. **3.** Hover over the *Vulnerabilities* count to view the tooltip and click *View IoT/OT Vulnerabilities*.

<!-- page 4257 -->

A table with the list of vulnerabilities and related information for the device is displayed, including the CVE references and descriptions.

**4.** Click a hyperlink in the *Reference* column to view more information about the CVE, or click *Close*.

**To view IoT asset vulnerabilities in the CLI:**

```
# diagnose user-device-store device memory list
...
        device_info
                'ipv4_address' = '1.1.1.2'
                'mac' = '**:**:**:**:**:**'
                'hardware_vendor' = 'Samsung'
                'hardware_type' = 'Home & Office'
                'hardware_family' = 'Computer'
                ...
                'purdue_level' = '3'
                'iot_vuln_count' = '57'
                'max_vuln_level' = 'Critical'
                'total_vuln_count' = '100'
        ...
        iot_info
                'vendor' = 'Mozilla'
                'product' = 'Firefox'
                'version-min' = '113.0'
                'validity' = 'true'
        iot_vulnerability
                'vulnerability_id' = '551873'
                'severity' = '2'
                'type' = 'Improper Authentication'
                'description' = 'The SSL protocol, as used in certain configurations in Microsoft
Windows and Microsoft Internet Explorer, Mozilla Firefox, Google Chrome, Opera, and other
products, encrypts data by using CBC mode with chained initialization vectors, which allows man-
in-the-middle attackers to obtain plaintext HTTP headers via a blockwise chosen-boundary attack
(BCBA) on an HTTPS session, in conjunction with JavaScript code that uses (1) the HTML5 WebSocket
API, (2) the Java URLConnection API, or (3) the Silverlight WebClient API, aka a "BEAST" attack.'
                'references' = 'CVE-2011-3389'
                'date_added' = '2023-04-19T12:12:32'
                'date_updated' = '2023-04-19T12:12:32'
        iot_vulnerability
                'vulnerability_id' = '534577'
                'severity' = '2'
                'type' = 'Other'
                'description' = 'The hb_buffer_ensure function in hb-buffer.c in HarfBuzz, as used
in Pango 1.28.3, Firefox, and other products, does not verify that memory reallocations succeed,
which allows remote attackers to cause a denial of service (NULL pointer dereference and
application crash) or possibly execute arbitrary code via crafted OpenType font data that triggers
use of an incorrect index.'
                'references' = 'CVE-2011-0064'
                'date_added' = '2023-04-19T11:59:20'
                'date_updated' = '2023-04-19T11:59:20'
        iot_vulnerability
                'vulnerability_id' = '525700'
                'severity' = '1'
                'type' = 'Other'
                'description' = 'The SPDY protocol 3 and earlier, as used in Mozilla Firefox,
Google Chrome, and other products, can perform TLS encryption of compressed data without properly
obfuscating the length of the unencrypted data, which allows man-in-the-middle attackers to obtain
plaintext HTTP headers by observing length differences during a series of guesses in which a
string in an HTTP request potentially matches an unknown string in an HTTP header, aka a "CRIME"
attack.'
                'references' = 'CVE-2012-4930'
                'date_added' = '2023-04-18T12:56:10'
                'date_updated' = '2023-04-18T12:56:10'
        ...
```

<!-- page 4258 -->
## OT asset visibility and network topology

When the *Operational Technology (OT)* feature is enabled, tabs are added in the *Asset Identity Center* page to view the OT asset list and OT network topology using Purdue Levels. This feature is available regardless of whether a Security Fabric is enabled.

<!-- page 4259 -->

When the FortiGate does not have a disk:

- Device charts are hidden on the *Security Fabric > Asset Identity Center* page.

- In *Dashboard > Assets & Identities*, the widget preview page displays a total count instead of the preview chart for asset-related widgets. Asset-related widgets include *Assets*, *Assets - FortiClient* and *Assets - Vulnerability*.

**To enable the OT features in the GUI:**

**1.** Go to *System > Feature Visibility*. **2.** In the *Additional Features* section, enable *Purdue Levels*. **3.** Click *Apply*.

**To enable the OT features in the CLI:**

```
config system settings
    set gui-ot enable
end
```

Once enabled, the *Security Fabric > Asset Identity Center* page displays an *Asset Identity List* tab and an *OT View* tab.

- The *Asset Identity List* tab includes a configurable *Purdue Level* column and a *Show in OT View* option for selected devices in the table.

- The *OT View* tab shows a topology of detected components and connections mapped to Purdue Levels. The default view is locked, but devices can be dragged and dropped to other Purdue Levels if the view is unlocked.

Devices are assigned Purdue Level 3 by default and can be changed (except to level S, 0, or external), including FortiGates, managed FortiSwitches, and FortiAPs.

The following diagram lists the Purdue Levels based on OT network topologies:

<!-- page 4260 -->

**To change the Purdue Level in the Asset Identity List tab:**

**1.** Go to *Security Fabric > Asset Identity Center* and select the *Asset Identity List* tab. **2.** Add the *Purdue Level* column to the table: **a.** Hover over the table header and click the gear icon (*Configure Table*). **b.** Select *Purdue Level*. **c.** Click *Apply*. **3.** Select a device and hover over the *Purdue Level* value. **4.** Click the pencil icon to edit the level. **5.** Select a value from the dropdown.

**6.** Click *Apply*.

<!-- page 4261 -->

**To change the Purdue Level in the OT View tab:**

**1.** Go to *Security Fabric > Asset Identity Center* and select the *OT View* tab. **2.** Click *Unlock View*.

**3.** Select a device. **4.** Drag the device icon to another level row.

<!-- page 4262 -->

**5.** Optionally, click *Lock View* to revert to the locked view.

**To change the Purdue Level in the CLI:**

```
# diagnose user-device-store device memory ot-purdue-set <mac> <ip> <level>
```

| `mac` | Enter the MAC address of the device. |
|---|---|
| `ip` | Enter the IPv4 address of the device. |
| `level` | Enter the Purdue Level: 1, 1.5, 2, 2.5, 3, 3.5, 4, 5, 5.5. |

**To configure the FortiGate Purdue Level in the CLI:**

```
config system global
    set purdue-level <level 1 - 5.5>
end
```

**To configure the managed FortiSwitch Purdue Level in the CLI:**

```
config switch-controller managed-switch
    edit "<managed FortiSwitch name>"
        set purdue-level <level 1 - 5.5>
    next
end
```

<!-- page 4263 -->
**To configure the FortiAP Purdue Level in the CLI:**

```
config wireless-controller wtp
    edit "<WTP ID>"
        set purdue-level <level 1 - 5.5>
    next
end
```

### Configuring the Purdue Level for discovered assets based on detected interface

The default Purdue Level can be set or unset in the CLI (`default-purdue-level`) within the system interface configuration. The default Purdue Level can be applied to discovered assets based on the interface with which they were detected. This feature requires a FortiGuard Industrial Security Service (ISS) license on the FortiGate so the Industrial Database (ISDB) can be used. Device identification must be enabled on interfaces connected to OT devices.

```
config system interface
    edit <name>
        set device-identification enable
        set default-purdue-level {1 | 1.5| 2 | 2.5| 3 | 3.5 | 4 | 5 | 5.5}
    next
end
```

By default, the `default-purdue-level` value is `3`. If the asset's Purdue Level is manually overridden, then it takes precedence over this default value set in the interface.

For example, if the default Purdue Level on port1 is changed to 3.5, subsequently, the Purdue Level of a detected device on port1 is manually changed to 4 on the *Asset Identity Center* page. After the manual change on the device, the Purdue Level remains at 4.

**To configure the default Purdue Level:**

**1.** Configure the interface settings:

```
config system interface
    edit "port1"
        set device-identification enable
        set default-purdue-level 3.5
    next
end
```

**2.** Verify that the Purdue Level as been updated in the user device store list:

<!-- page 4264 -->

```
# diagnose user-device-store device memory list
Record #1:
        device_info
                'ipv4_address' = '192.168.1.64'
                'mac' = '**:**:**:**:**:**'
                'hardware_vendor' = 'Dell'
                'hardware_type' = 'Home & Office'
                'hardware_family' = 'Computer'
                'vdom' = 'root'
                'os_name' = 'Windows'
                'os_version' = '10 / 2016'
                'last_seen' = '1680115135'
                'host_src' = 'mwbs'
                'unjoined_forticlient_endpoint' = 'false'
                'is_online' = 'true'
                'active_start_time' = '1680113976'
                'dhcp_lease_status' = 'leased'
                'dhcp_lease_expire' = '1680651757'
                'dhcp_lease_reserved' = 'false'
                'dhcp_server_id' = '2'
                'is_fortiguard_src' = 'true'
                'purdue_level' = '3.5'
                ...
```

**3.** Go to *Security Fabric > Asset Identity Center* and select the *Asset Identity List* tab. The device's *Purdue* *Level* is currently *3.5*.

**4.** Manually change the device's Purdue Level: **a.** Select the device and hover over the *Purdue Level* value. **b.** Click the pencil icon to edit the level. **c.** Select *4* and click *Apply*.

**5.** Verify that the Purdue Level as been updated in the user device store list:

```
# diagnose user-device-store device memory list
Record #1:
        device_info
                'ipv4_address' = '192.168.1.64'
                'mac' = '**:**:**:**:**:**'
                'hardware_vendor' = 'Dell'
                'hardware_type' = 'Home & Office'
                'hardware_family' = 'Computer'
                'vdom' = 'root'
                'os_name' = 'Windows'
                'os_version' = '10 / 2016'
                'last_seen' = '1680115467'
                'host_src' = 'mwbs'
                'unjoined_forticlient_endpoint' = 'false'
                'is_online' = 'true'
                'active_start_time' = '1680113976'
                'dhcp_lease_status' = 'leased'
                'dhcp_lease_expire' = '1680651757'
                'dhcp_lease_reserved' = 'false'
                'dhcp_server_id' = '2'
                'is_fortiguard_src' = 'true'
                'purdue_level' = '4'
                ...
```

<!-- page 4265 -->
## KEV information in IoT/OT vulnerabilities

Known Exploited Vulnerabilities (KEVs) information is included in IoT/OT vulnerabilities in the user/device store. KEV counts and warnings are displayed in the *Assets* widget on the *Asset & Identities* dashboard, enhancing security visibility.

To enable device detection for IoT/OT devices, device identification must be enabled on the interface and utm-status must be enabled in firewall policy:

```
config system interface
    edit <interface>
        set device-identification enable
    next
end
config firewall policy
    edit <policy ID>
        set utm-status enable
    next
end
```

### Example

When Ubuntu is updated and upgraded from an older version, like 18.04, using the `sudo apt-get update &&` `sudo apt-get -y upgrade` command, OT device information is logged in an appctrl log and sent to WAD:

<!-- page 4266 -->

```
1: date=2024-11-15 time=10:00:53 eventtime=1731621653528292983 tz="+1200" logid="1059028704"
type="utm" subtype="app-ctrl" eventtype="signature" level="information" vd="vd1" appid=10000501
srcip=10.1.100.11 srccountry="Reserved" dstip=91.189.91.81 dstcountry="United States"
srcport=37186 dstport=80 srcintf="port2" srcintfrole="undefined" dstintf="port1"
dstintfrole="undefined" proto=6 service="HTTP" direction="outgoing" policyid=1 poluuid="b8a98718-
dfc9-51ee-3aff-53c8c1b65d82" policytype="policy" sessionid=1469 applist="g-default" action="pass"
appcat="OT" app="Canonical.Ubuntu" hostname="ca.archive.ubuntu.com" incidentserialno=170919395
url="/ubuntu/dists/bionic/InRelease" agent="Debian APT-HTTP/1.3 (1.6.17)" httpmethod="GET"
msg="OT: Canonical.Ubuntu" clouddevice="Vendor=Canonical, Product=Ubuntu, Version=18.04"
apprisk="low"
```

WAD then sends a device query to FortiGuard to retrieve the vulnerability list for this OT device. The KEV information is included in the vulnerability list and can be viewed in the GUI and CLI.

**To view the KEV information in the GUI:**

**1.** Go to *Dashboard > Assets & Identities*. **2.** Expand the *Assets* widget. The KEV vulnerabilities are shown in the *Vulnerabilities* column:

**3.** Hover over the device name. In the tooltip, a *Known Exploited Vulnerabilities detected* label is added when KEVs are detected for IoT/OT:

<!-- page 4267 -->

**4.** Hover over the vulnerabilities. In the tooltip, the *CVEs in KEV category* field shows the number of potential KEVs detected by the FortiGuard IoT/OT service:

**5.** In the tooltip, click *View vulnerabilities* to open the *Asset Details* pane on the *Vulnerabilities* tab and select *IoT/OT*. A *KEV* label is shown as a critical severity label next to the CVE-ID in the *Reference* column, and a *KEV* column can be added to show if a vulnerability has a KEV.

<!-- page 4268 -->

**To view the KEV information in the CLI:**

```
# diagnose user-device-store device memory list
Record #1:
        device_info
                'ipv4_address' = '10.1.100.11'
                'mac' = 'f2:d7:39:5d:40:11'
                'hardware_type' = 'Unknown'
                'vdom' = 'vd1'
                'os_name' = 'Ubuntu'
                'hostname' = 'PC01'
                'last_seen' = '1731621105'
                'host_src' = 'mwbs'
                'unjoined_forticlient_endpoint' = 'false'
                'is_online' = 'false'
                'active_start_time' = '1731612432'
                'is_fortiguard_src' = 'false'
                'purdue_level' = '3'
                'iot_vuln_count' = '200'
                'iot_kev_count' = '1'
                'max_vuln_level' = 'High'
                'total_vuln_count' = '200'
                'device_type' = 'OT'
                'generation' = '16'
        interface_info
                'ipv4_address' = '10.1.100.11'
                'mac' = 'f2:d7:39:5d:40:11'
                'master_mac' = 'f2:d7:39:5d:40:11'
                'detected_interface' = 'port2'
                'last_seen' = '1731621105'
                'is_master_device' = 'true'
                'is_detected_interface_role_wan' = 'false'
                'detected_interface_fortitelemetry' = 'false'
                'is_online' = 'false'
                'is_fortiguard_src' = 'false'
        iot_info
                'vendor' = 'Canonical'
                'product' = 'Ubuntu'
                'version-min' = '18.04'
                'validity' = 'true'
                'outdated' = 'false'
                'db_date_updated' = '2024-11-14T20:40:07'
                'kev_db_date_released' = '2024-11-14T18:00:41'
        iot_vulnerability
                'vulnerability_id' = '944608'
                'severity' = '3'
                'type' = 'Resource Management Errors'
                'description' = 'It was discovered that a nft object or expression could reference
a nft set on a different nft table, leading to a use-after-free once that table was deleted.'
                'references' = 'CVE-2022-2586'
                'kevs' = 'CVE-2022-2586'
                'date_added' = '2024-01-15T09:00:30'
                'date_updated' = '2024-01-15T09:00:30'
```

<!-- page 4269 -->
## WebSocket for Security Fabric events

With the WebSocket for Security Fabric events, subscribers to the WebSocket (such as the *Firmware &* *Registration* page) are updated upon new Fabric events and alert users to reload the page.

### Example

**To deauthorize a downstream FortiGate:**

**1.** Go to *System > Firmware & Registration* and select a downstream FortiGate in the table. **2.** Right-click on the device and select *Authorization > Deauthorize*.

**3.** An alert appears in the bottom-right corner of the page. Click *Reload Now* to refresh the page.

<!-- page 4270 -->

The deauthorized FortiGate's status is now listed as *Unauthorized*.

## Deploying the Security Fabric

This topic provides an example of deploying Security Fabric with three downstream FortiGates connecting to one root FortiGate. To deploy a Security Fabric, you need a FortiAnalyzer running firmware version 6.2 or later.

<!-- page 4271 -->

The following shows a sample network topology with three downstream FortiGates (Accounting, Marketing, and Sales) connected to the root FortiGate (Edge).

**To configure the root FortiGate (Edge):**

**1.** Configure the interfaces: **a.** Go to *Network > Interfaces*. **b.** Edit *port16*:

- Set *Role* to *DMZ*.

- For the interface connected to FortiAnalyzer, set the *IP/Network Mask* to *192.168.65.2/255.255.255.0* **c.** Edit *port10*:

- Set *Role* to *LAN*.

- For the interface connected to the downstream FortiGate (Accounting), set the *IP/Network Mask* to *192.168.10.2/255.255.255.0* **d.** Edit *port11*:

- Set *Role* to *LAN*.

- For the interface connected to the downstream FortiGate (Marketing), set the *IP/Network Mask* to *192.168.200.2/255.255.255.0* **2.** Configure the Security Fabric settings: **a.** Go to *Security Fabric > Fabric Connectors* and double-click the *Security Fabric Setup* card. **b.** Select the *Settings* tab, and set the *Security Fabric role* to *Serve as Fabric Root*. **c.** Enter a *Fabric name*, such as *Office-Security-Fabric*. **d.** Ensure *Allow other Security Fabric devices to join* is enabled and add *port10* and *port11*. **e.** Click *OK*. **3.** Configure the FortiAnalyzer logging settings: **a.** Go to *Security Fabric > Fabric Connectors* and double-click the *Logging & Analytics* card. **b.** Select the *Settings* tab, select the *FortiAnalyzer* tab, and set the *Status* to *Enabled*. **c.** Enter the FortiAnalyzer IP in the *Server* field (*192.168.65.10*). The *Upload option* is automatically set to *Real Time*. **d.** Click *Refresh*.

<!-- page 4272 -->

A warning message indicates that the FortiGate is not authorized on the FortiAnalyzer. The authorization is configured in a later step on the FortiAnalyzer. **e.** Click *OK*. The FortiAnalyzer serial number is verified. **4.** Create the address objects to use in the firewall policies: **a.** Go to *Policy & Objects > Addresses*. **b.** Click *Create New*.

- Set *Name* to *FAZ-addr*.

- Set *Type* to *Subnet*.

- Set *Subnet/IP Range* to *192.168.65.10/32*.

- Set *Interface* to *any*. **c.** Click *OK*. **d.** Click *Create New*.

- Set *Name* to *Accounting*.

- Set *Type* to *Subnet*.

- Set *Subnet/IP Range* to *192.168.10.10/32*.

- Set *Interface* to *any*. **e.** Click *OK*. **5.** Create a policy to allow the downstream FortiGate (Accounting) to access the FortiAnalyzer: **a.** Go to *Policy & Objects > Firewall Policy* and click *Create New*.

- Set the *Name* to *Accounting-to-FAZ*.

- Set *srcintf* to *port10*.

- Set *dstintf* to *port16*.

- Set *srcaddr* to *Accounting-addr*.

- Set *dstaddr* to *FAZ-addr*.

- Set *Action* to *Accept*.

- Set *Schedule* to *Always*.

- Set *Service* to *All*.

- Enable *NAT*.

- Set *IP Pool Configuration* to *Use Outgoing Interface Address*. **b.** Click *OK*. **6.** Create a policy to allow the two downstream FortiGates (Marketing and Sales) to access the FortiAnalyzer: **a.** In the root FortiGate (Edge), go to *Policy & Objects > Addresses* and click *Create New*.

- Set *Name* to *Marketing-addr*.

- Set *Type* to *Subnet*.

- Set *Subnet/IP Range* to *192.168.200.10/32*.

- Set *Interface* to *any*. **b.** Click *OK*. **c.** In the root FortiGate (Edge), go to *Policy & Objects > Firewall Policy* and click *Create New*.

- Set *Name* to *Marketing-to-FAZ*.

- Set *srcintf* to *port11*.

- Set *dstintf* to *port16*.

- Set *srcaddr* to *Marketing-addr*.

<!-- page 4273 -->

- Set *dstaddr* to *FAZ-addr*.

- Set *Action* to *Accept*.

- Set *Schedule* to *Always*.

- Set *Service* to *All*.

- Enable *NAT*.

- Set *IP Pool Configuration* to *Use Outgoing Interface Address*. **d.** Click *OK*.

**To configure the downstream FortiGate (Accounting):**

**1.** Configure the interface: **a.** Go to *Network > Interfaces*. **b.** Edit interface *wan1*:

- Set *Role* to *WAN*.

- For the interface connected to root, set the *IP/Network Mask* to *192.168.10.10/255.255.255.0* **2.** Configure the default static route to connect to the root FortiGate (Edge): **a.** Go to *Network > Static Routes* and click *Create New* or *Create New > IPv4 Static Route*.

- Set *Destination* to *0.0.0.0/0.0.0.0*.

- Set *Interface* to *wan1*.

- Set *Gateway Address* to *192.168.10.2*. **b.** Click *OK*. **3.** Configure the Security Fabric: **a.** Go to *Security Fabric > Fabric Connectors* and double-click the *Security Fabric Setup* card. **b.** In the *Settings* tab, set the *Security Fabric role* to *Join Existing Fabric*. FortiAnalyzer automatically enables logging. Settings for the FortiAnalyzer are retrieved from the root FortiGate (Edge) when FortiGate (Accounting) connects to the root FortiGate (Edge). **c.** *Upstream FortiGate IP* is filled in automatically with the default static route *Gateway Address* of *192.168.10.2* set in the previous step. **d.** Disable *Allow other Security Fabric devices to join*, because there is no downstream FortiGate connecting to it. **e.** Click *OK*.

**To configure the downstream FortiGate (Marketing):**

**1.** Configure the interface: **a.** Go to *Network > Interfaces*. **b.** Edit *port12*:

- Set *Role* to *LAN*.

- For the interface connected to the downstream FortiGate (Sales), set the *IP/Network Mask* to *192.168.135.11/255.255.255.0*. **c.** Edit *wan1*:

- Set *Role* to *WAN*.

- For the interface connected to the root FortiGate (Edge), set the *IP/Network Mask* to *192.168.200.10/255.255.255.0*. **2.** Configure the default static route to connect to the root FortiGate (Edge):

<!-- page 4274 -->

**a.** Go to *Network > Static Routes* and click *Create New* or *Create New > IPv4 Static Route*.

- Set *Destination* to *0.0.0.0/0.0.0.0*.

- Set *Interface* to *wan1*.

- Set *Gateway Address* to *192.168.200.2*. **b.** Click *OK*. **3.** Configure the Security Fabric: **a.** Go to *Security Fabric > Fabric Connectors* and double-click the *Security Fabric Setup* card. **b.** In the *Settings* tab, set the *Security Fabric role* to *Join Existing Fabric*. FortiAnalyzer automatically enables logging. Settings for the FortiAnalyzer are retrieved from the root FortiGate (Edge) when FortiGate (Marketing) connects to the root FortiGate (Edge). **c.** *Upstream FortiGate IP* is filled in automatically with the default static route *Gateway Address* of *192.168.200.2* set in the previous step. **d.** Enable *Allow other Security Fabric devices to join* and add *port12*. **e.** Click *OK*. **4.** Create the address objects to use in the firewall policies: **a.** Go to *Policy & Objects > Addresses* and click *Create New*.

- Set *Name* to *FAZ-addr*.

- Set *Type* to *Subnet*.

- Set *Subnet/IP Range* to *192.168.65.10/32*.

- Set *Interface* to *any*. **b.** Click *OK*. **c.** Click *Create New*.

- Set *Name* to *Sales-addr*.

- Set *Type* to *Subnet*.

- Set *Subnet/IP Range* to *192.168.135.10/32*.

- Set *Interface* to *any*. **d.** Click *OK*. **5.** Create a policy to allow another downstream FortiGate (Sales) going through FortiGate (Marketing) to access the FortiAnalyzer: **a.** Go to *Policy & Objects > Firewall Policy* and click *Create New*.

- Set *Name* to *Sales-to-FAZ*.

- Set *srcintf* to *port12*.

- Set *dstintf* to *wan1*.

- Set *srcaddr* to *Sales-addr*.

- Set *dstaddr* to *FAZ-addr*.

- Set *Action* to *Accept*.

- Set *Schedule* to *Always*.

- Set *Service* to *All*.

- Enable *NAT*.

- Set *IP Pool Configuration* to *Use Outgoing Interface Address*. **b.** Click *OK*.

<!-- page 4275 -->

**To configure the downstream FortiGate (Accounting):**

**1.** Configure the interface: **a.** Go to *Network > Interfaces*. **b.** Edit interface *wan1*:

- Set *Role* to *WAN*.

- For the interface connected to root, set the *IP/Network Mask* to *192.168.10.10/255.255.255.0* **2.** Configure the default static route to connect to the root FortiGate (Edge): **a.** Go to *Network > Static Routes* and click *Create New* or *Create New > IPv4 Static Route*.

- Set *Destination* to *0.0.0.0/0.0.0.0*.

- Set *Interface* to *wan1*.

- Set *Gateway Address* to *192.168.10.2*. **b.** Click *OK*. **3.** Configure the Security Fabric: **a.** Go to *Security Fabric > Fabric Connectors* and double-click the *Security Fabric Setup* card. **b.** In the *Settings* tab, set the *Security Fabric role* to *Join Existing Fabric*. FortiAnalyzer automatically enables logging. Settings for the FortiAnalyzer are retrieved from the root FortiGate (Edge) when FortiGate (Accounting) connects to the root FortiGate (Edge). **c.** *Upstream FortiGate IP* is filled in automatically with the default static route *Gateway Address* of *192.168.10.2* set in the previous step. **d.** Disable *Allow other Security Fabric devices to join*, because there is no downstream FortiGate connecting to it. **e.** Click *OK*.

**To configure the downstream FortiGate (Sales):**

**1.** Configure the interface: **a.** Go to *Network > Interfaces*. **b.** Edit *wan2*:

- Set *Role* to *WAN*.

- For the interface connected to the upstream FortiGate (Marketing), set the *IP/Network Mask* to *192.168.135.10/255.255.255.0*. **2.** Configure the default static route to connect to the upstream FortiGate (Marketing): **a.** Go to *Network > Static Routes* and click *Create New* or *Create New > IPv4 Static Route*.

- Set *Destination* to *0.0.0.0/0.0.0.0*.

- Set *Interface* to *wan2*.

- Set *Gateway Address* to *192.168.135.11*. **b.** Click *OK*. **3.** Configure the Security Fabric: **a.** Go to *Security Fabric > Fabric Connectors* and double-click the *Security Fabric Setup* card. **b.** In the *Settings* tab, set the *Security Fabric role* to *Join Existing Fabric*. FortiAnalyzer automatically enables logging. Settings for the FortiAnalyzer are retrieved from the root FortiGate (Edge) when FortiGate (Sales) connects to the root FortiGate (Edge).

<!-- page 4276 -->

**c.** *Upstream FortiGate IP* is filled in automatically with the default static route *Gateway Address* of *192.168.135.11* set in the previous step. **d.** Disable *Allow other Security Fabric devices to join*, because there is no downstream FortiGate connecting to it. **e.** Click *OK*.

**To authorize downstream FortiGates (Accounting, Marketing, and Sales) on the root FortiGate (Edge):**

**1.** In the root FortiGate (Edge), go to *System > Firmware & Registration*. The table highlights two connected FortiGates with their serial numbers that are unauthorized. **2.** Select the unauthorized device and click *Authorization > Authorize*. After they are authorized, the two downstream FortiGates (Accounting and Marketing) appear in the *Security Fabric* widget. This means that the two downstream FortiGates (Accounting and Marketing) have successfully joined the Security Fabric. **3.** The table now highlights the Sales FortiGate with the serial number that is connected to the downstream Marketing FortiGate that is unauthorized. **4.** Select the highlighted FortiGate and click *Authorization > Authorize*. After it is authorized, the downstream FortiGate (Sales) appears in the *Topology* tree in the *Security Fabric* widget. This means that the downstream FortiGates (Sales) has successfully joined the Security Fabric.

**To use FortiAnalyzer to authorize all the Security Fabric FortiGates:**

**1.** Authorize all the Security Fabric FortiGates on the FortiAnalyzer side: **a.** On the FortiAnalyzer, go to *System Settings > Network > All Interfaces*. **b.** Edit *port1* and set *IP Address/Netmask* to *192.168.65.10/255.255.255.0*. **c.** Go to *Device Manager > Unauthorized*. All of the FortiGates are listed as unauthorized. **i.** Select all the FortiGates and select *Authorize*. The FortiGates are now listed as authorized. After a moment, a warning icon appears beside the root FortiGate (Edge) because the FortiAnalyzer needs administrative access to the root FortiGate (Edge) in the Security Fabric. **ii.** Click the warning icon and enter the admin username and password of the root FortiGate (Edge). **2.** Check FortiAnalyzer status on all the Security Fabric FortiGates: **a.** On each FortiGate, go to *Security Fabric > Fabric Connectors* and double-click the *FortiAnalyzer* *Logging* card. **b.** Check that *Storage usage* information is shown.

<!-- page 4277 -->

**To check Security Fabric deployment result:**

**1.** On FortiGate (Edge), go to *Dashboard > Status* and check the *Security Fabric* widget.

**2.** On FortiGate (Edge), go to *Security Fabric > Physical Topology*. This page shows a visualization of access layer devices in the Security Fabric.

**3.** On FortiGate (Edge), go to *Security Fabric > Physical Topology*. This dashboard shows information about the interfaces of each device in the Security Fabric.

**To run diagnostics:**

**1.** To view the downstream FortiGate pending authorization on the root FortiGate :

```
Edge # diagnose sys csf authorization pending-list
Serial
                        IP Address
                                        HA-Members
                                                     Path
------------------------------------------------------------------------------------
FG201ETK18902514
                        0.0.0.0
                                                     FG3H1E5818900718:FG201ETK18902514
```

**2.** To view the downstream FortiGates after they join Security Fabric on the root or first level downstream FortiGate:

```
Edge # diagnose sys csf downstream
1:
       FG201ETK18902514 (192.168.200.10) Management-IP: 0.0.0.0 Management-port:0 parent:
FG3H1E5818900718
        path:FG3H1E5818900718:FG201ETK18902514
        data received: Y downstream intf:wan1 upstream intf:port11 admin-port:443
        authorizer:FG3H1E5818900718
2:
       FGT81ETK18002246 (192.168.10.10) Management-IP: 0.0.0.0 Management-port:0 parent:
FG3H1E5818900718
        path:FG3H1E5818900718:FGT81ETK18002246
        data received: Y downstream intf:wan1 upstream intf:port10 admin-port:443
        authorizer:FG3H1E5818900718
3:
       FG101ETK18002187 (192.168.135.10) Management-IP: 0.0.0.0 Management-port:0 parent:
FG201ETK18902514
        path:FG3H1E5818900718:FG201ETK18902514:FG101ETK18002187
        data received: Y downstream intf:wan2 upstream intf:port12 admin-port:443
        authorizer:FG3H1E5818900718
```

<!-- page 4278 -->
**3.** To view the upstream FortiGate after the downstream FortiGate joins Security Fabric:

```
Marketing # diagnose sys csf upstream
Upstream Information:
Serial Number:FG3H1E5818900718
IP:192.168.200.2
Connecting interface:wan1
Connection status:Authorized
```

## Deploying the Security Fabric in a multi-VDOM environment

A Security Fabric can be enabled in multi-VDOM environments. This allows access to all of the Security Fabric features, including automation, security rating, and topologies, across the VDOM deployment.

- Users can navigate to downstream FortiGate devices and VDOMs directly from the root FortiGate using the Fabric selection menu.

- The logical topology shows all of the configured VDOMs.

<!-- page 4279 -->

- Security rating reports include results for all of the configured VDOMs as well the entire Fabric.

Downstream FortiGate devices must connect to the upstream FortiGate from its management VDOM.

### Topology

In this topology, there is a root FortiGate with three FortiGates connected through two different VDOMs. The root FortiGate is able to manage all devices running in multi-VDOM mode.

This example assumes multi-VDOM mode is already configured on each FortiGate, and that FortiAnalyzer logging is configured on the root FortiGate (see Configuring FortiAnalyzer on page 4164 and Configuring the root FortiGate and downstream FortiGates on page 4155 for more details).

**To enable multi-VDOM mode:**

```
config system global
    set vdom-mode multi-vdom
end
```

<!-- page 4280 -->
### Device configurations

### Root FortiGate (Root-E)

The Security Fabric is enabled, and configured so that downstream interfaces from all VDOMs can allow other Security Fabric devices to join.

**To configure Root-E in the GUI:**

**1.** Go to *Security Fabric > Fabric Connectors* and double-click the *Security Fabric Setup* card. **2.** Set the *Security Fabric role* to *Serve as Fabric Root*. **3.** Enable *Allow other Security Fabric devices to join* and click the *+* to add the interfaces (vlan50 and vlan90) from the vdom_nat1 and root VDOMs.

**4.** Configure the other settings as needed. **5.** Click *OK*.

**To configure Root-E in the CLI:**

**1.** Enable the Security Fabric:

```
config system csf
    set status enable
    set group-name "CSF_E"
end
```

**2.** Configure the interfaces:

```
config system interface
    edit "vlan50"
        set vdom "vdom_nat1"
        ...
        set allowaccess ping https ssh http fgfm fabric
        ...
    next
    edit "vlan90"
        set vdom "root"
        ...
        set allowaccess ping https ssh http fgfm fabric
        ...
    next
end
```

<!-- page 4281 -->
### Downstream FortiGate 1 (Downstream-G)

**To configure Downstream-G in the GUI:**

**1.** Go to *Security Fabric > Fabric Connectors* and double-click the *Security Fabric Setup* card. **2.** In the *Settings* tab, set the *Security Fabric role* to *Join Existing Fabric*. **3.** Enter the *Upstream FortiGate IP*, which is the IP of the root FortiGate vdom_nat1 interface (192.168.5.5). Downstream-G must use the interface from the management VDOM to connect to the upstream FortiGate IP. **4.** Enable *Allow other Security Fabric devices to join* and click the *+* to add the downstream interface (sw-vlan71) from the FG-traffic VDOM.

**5.** Configure the other settings as needed. **6.** Click *OK*.

**To configure Downstream-G in the CLI:**

**1.** Enable the Security Fabric:

```
  config system csf
     set status enable
    set upstream-ip 192.168.5.5
end
```

<!-- page 4282 -->
**2.** Configure the interfaces:

```
config system interface
    edit "sw-vlan71"
        set vdom "FG-traffic"
        ...
        set allowaccess ping https ssh http fgfm fabric
        ...
    next
end
```

### Downstream FortiGate 2 (Level2-downstream-H)

**To configure Level2-downstream-H in the GUI:**

**1.** Go to *Security Fabric > Fabric Connectors* and double-click the *Security Fabric Setup* card. **2.** In the *Settings* tab, set the *Security Fabric role* to *Join Existing Fabric*. **3.** Enter the *Upstream FortiGate IP*, which is the IP of the root VDOM on Downstream-G (192.168.71.7).

**4.** Configure the other settings as needed. **5.** Click *OK*.

**To configure Level2-downstream-H in the CLI:**

```
config system csf
    set status enable
    set upstream-ip 192.168.71.7
end
```

<!-- page 4283 -->
### Downstream FortiGate 3 (Level1-downstream-10)

**To configure Level1-downstream-10 in the GUI:**

**1.** Go to *Security Fabric > Fabric Connectors* and double-click the *Security Fabric Setup* card. **2.** In the *Settings* tab, set the *Security Fabric role* to *Join Existing Fabric*. **3.** Enter the *Upstream FortiGate IP*, which is the IP of the root VDOM on Root-E (192.168.9.5).

**4.** Configure the other settings as needed. **5.** Click *OK*.

**To configure Level1-downstream-10 in the CLI:**

```
config system csf
    set status enable
    set upstream-ip 192.168.9.5
end
```

### Device authorization and verification

**To authorize the downstream devices on the root FortiGate:**

**1.** On Root-E, go to *System > Firmware & Registration*. **2.** Select the unauthorized device and click *Authorization > Authorize* for each downstream FortiGate. Once all the devices are authorized, the physical topology page shows the root and downstream FortiGates. The logical topology page shows the root and downstream FortiGates connected to interfaces in their corresponding VDOMs.

<!-- page 4284 -->

## Other Security Fabric topics

The following topics provide instructions on configuring other Security Fabric use cases:

- Synchronizing objects across the Security Fabric on page 4284

- Group address objects synchronized from FortiManager on page 4291

- Security Fabric over IPsec VPN on page 4292

- Leveraging LLDP to simplify Security Fabric negotiation on page 4298

- Integrate user information from EMS and Exchange connectors in the user store on page 4301

### Synchronizing objects across the Security Fabric

When the Security Fabric is enabled, various objects such as addresses, services, and schedules are synced from the upstream FortiGate to all downstream devices by default. FortiOS has the following settings for object synchronization across the Security Fabric:

- Set object synchronization (`fabric-object-unification`) to `default` or `local` on the root FortiGate.

- Set a per object option to toggle whether the specific Fabric object will be synchronized or not. After upgrading from 6.4.3, this option is disabled for supported Fabric objects. The synchronized Fabric objects are kept as locally created objects on downstream FortiGates.

- Define the number of task workers to handle synchronizations.

The firewall object synchronization wizard helps identify objects that are not synchronized and resolves any conflicts. A warning message appears in the topology tree if there is a conflict.

The security fabric root can also synchronize automation stitches to downstream devices. The synchronized automation stitches are only stored in RAM only and do not persist through a reboot. See Automation stitches on page 4333 for more details.

### Summary of CLI commands

**To configure object synchronization:**

```
config system csf
    set fabric-object-unification {default | local}
    set configuration-sync {default | local}
    set fabric-workers <integer>
end
```

| **Parameter** | **Description** |
|---|---|
| `fabric-object-unification` | *default*: Global CMDB objects will be synchronized in the Security Fabric. *local*: Global CMDB objects will not be synchronized to and from this device. This command is available on the root FortiGate. If set to local, the device does not synchronize objects from the root, but will send the synchronized objects downstream. |
| **Parameter** | **Description** |
| `configuration-sync` | *default*: Synchronize configuration for FortiAnalyzer, FortiSandbox, and Central Management to root node. *local*: Do not synchronize configuration with root node. If downstream FortiGates are set to local, the synchronized objects from the root to downstream are not applied locally. However, the downstream FortiGate will send the configuration to lower FortiGates. |
| `fabric-workers` | Define how many task worker process are created to handle synchronizations (1- 4, default = 2). The worker processes dies if there is no task to perform after 60 seconds. |

<!-- page 4285 -->

The per object setting can be configured on the root FortiGate as follows:

```
config firewall <object>
    edit <name>
        set fabric-object {enable | disable}
    next
end
```

Where:

- `<object>` is one of the following: `address`, `address6`, `addrgrp`, `addrgrp6`, `service category`, `service` `custom`, `service group`, `schedule group`, `schedule onetime`, or `schedule recurring`.

- Enabling `fabric-object` sets the object as a Security Fabric-wide global object that is synchronized to downstream FortiGates.

- Disabling `fabric-object` sets the object as local to this Security Fabric member.

- If a device in the Fabric is in multi-VDOM mode, the GUI will not display the Fabric synchronization option. Even if this is enabled in the CLI, the object will not be synchronized to any downstream devices.

### Sample topology

In this Security Fabric, the root FortiGate (FGTA-1) has `fabric-object-unification` set to `default` so the Fabric objects can be synchronized to the downstream FortiGate. The level 1 downstream FortiGate (FGTB-1) has `configuration-sync` set to `local`, so it will not apply the synchronized objects locally. The level 2 downstream FortiGate (FGTC) has `configuration-sync` set to `default`, so it will apply the synchronized objects locally.

In this example, firewall addresses and address groups are used. Other supported Fabric objects have the same behaviors. The following use cases illustrate common synchronization scenarios:

- If no conflicts exist, firewall addresses and address groups can be synchronized to downstream FortiGates (see example below).

- If a conflict exists between the root and downstream FortiGates, it can be resolved with the conflict resolution wizard. After the conflict is resolved, the firewall addresses and address groups can be synchronized to downstream FortiGates (see example below).

<!-- page 4286 -->

- If `set fabric-object` (*Fabric synchronization* option in the GUI) is disabled for firewall addresses and address groups on the root FortiGate, they will not be synchronized to downstream FortiGates (see example below).

**To configure the FortiGates used in this example:**

```
FGTA-1 # config system csf
    set status enable
    set group-name "fabric"
    set fabric-object-unification default
    ...
end
FGTB-1 # config system csf
    set status enable
    set upstream-ip 10.2.200.1
    set configuration-sync local
    ...
end
FGTC # config system csf
    set status enable
    set upstream-ip 192.168.7.2
    set configuration-sync default
    ...
end
```

**To synchronize a firewall address and address group in the Security Fabric:**

**1.** Configure the firewall address on the root FortiGate:

```
FGTA-1 # config firewall address
    edit "add_subnet_1"
        set fabric-object enable
        set subnet 22.22.22.0 255.255.255.0
    next
end
```

**2.** Configure the address group on the root FortiGate:

```
FGTA-1 # config firewall addrgrp
    edit "group_subnet_1"
        set member "add_subnet_1"
        set fabric-object enable
    next
end
```

**3.** Check the firewall address and address group on the downstream FortiGates:

<!-- page 4287 -->

```
FGTB-1 # show firewall address add_subnet_1
entry is not found in table
FGTB-1 # show firewall addrgrp group_subnet_1
entry is not found in table
```

The synchronized objects are not applied locally on this FortiGate because `configuration-sync` is set to `local`.

```
FGTC # show firewall address add_subnet_1
config firewall address
    edit "add_subnet_1"
        set uuid 378a8094-34cb-51eb-ce40-097f298fcfdc
        set fabric-object enable
        set subnet 22.22.22.0 255.255.255.0
    next
end
FGTC # show firewall addrgrp group_subnet_1
config firewall addrgrp
    edit "group_subnet_1"
        set uuid 4d7a8a52-34cb-51eb-fce7-d93f76915319
        set member "add_subnet_1"
        set color 19
        set fabric-object enable
    next
end
```

The objects are synchronized on this FortiGate because `configuration-sync` is set to `default`.

**To resolve a firewall address and address group conflict in the Security Fabric:**

**1.** On FGTC, create a firewall address: **a.** Go to *Policy & Objects > Addresses* and select *Address*. **b.** Click *Create new*. **c.** Configure the following:

| Name | sync_add_1 |
|---|---|
| IP/Netmask | 33.33.33.0 255.255.255.0 |

**d.** Click *OK*. **2.** On FGTA-1 (Fabric root), create the firewall address with same name but a different subnet: **a.** Go to *Policy & Objects > Addresses* and select *Address*. **b.** Click *Create new*. **c.** Configure the following:

| Name | sync_add_1 |
|---|---|
| IP/Netmask | 11.11.11.0 255.255.255.0 |
| Fabric synchronization | Enable |

<!-- page 4288 -->

**d.** Click *OK*. **3.** Add the address to a different address group than what is configured on FGTC: **a.** Go to *Policy & Objects > Addresses* and select *Address Group*. **b.** Click *Create new*. **c.** Configure the following:

| Name | sync_group4 |
|---|---|
| Members | sync_add_1 |
| Fabric synchronization | Enable |

**d.** Click *OK*. **4.** Open the notification center drop dropdown. There is a message that *1 Firewall object is conflict with other* *FortiGates in the fabric*.

**5.** Resolve the conflict: **a.** Click the message in the notification center drop dropdown. The *Firewall Object Synchronization* pane opens. **b.** Click *Rename All Objects*. The conflicted object will be renamed on the downstream FortiGate.

**c.** The conflict is resolved. Click *Close* to exit the *Firewall Object Synchronization* pane.

<!-- page 4289 -->

**6.** Verify the results on the downstream FortiGates: **a.** On FGTB-1, go to *Policy & Objects > Addresses*. **b.** Search for *sync_add_1* and *sync_group4* in the *Address* and *Group Address* pages, respectively. No results are found. The synchronized objects are not applied locally on this FortiGate because `configuration-sync` is set to `local`.

**c.** On FGTC, go to *Policy & Objects > Addresses*. **d.** Search for *sync_add_1* in the *Address* page. The original firewall address *sync_add_1* was renamed to *sync_add_1_FGTC* by resolving the conflict on FGTA-1. The address *sync_add_1* and address group *sync_group4* are synchronized from FGTA-1.

**To disable Fabric synchronization on the root FortiGate in the GUI:**

**1.** On FGTA-1, create a firewall address: **a.** Go to *Policy & Objects > Addresses* and select *Address*. **b.** Click *Create new*. **c.** Configure the following:

| Name | add_subnet_3 |
|---|---|

<!-- page 4290 -->

| IP/Netmask | 33.33.33.0 255.255.255.0 |
|---|---|
| Fabric synchronization | Disable |

**d.** Click *OK*. **2.** Create the firewall address group and add the address: **a.** Go to *Policy & Objects > Addresses* and select *Address Group*. **b.** Click *Create new*. **c.** Configure the following:

| Name | group_subnet_3 |
|---|---|
| Members | add_subnet_3 |
| Fabric synchronization | Disable |

**d.** Click *OK*. **3.** On FGTB-1, go to *Policy & Objects > Addresses* and search for *subnet_3*. No results are found because Fabric synchronization is disabled on the root FortiGate (FGTA-1).

**4.** On FGTC, go to *Policy & Objects > Addresses* and search for *subnet_3*. No results are found because Fabric synchronization is disabled on the root FortiGate (FGTA-1).

**To disable Fabric synchronization on the root FortiGate in the CLI:**

**1.** Configure the firewall address on the root FortiGate:

```
FGTA-1 # config firewall address
    edit "add_subnet_3"
        set subnet 33.33.33.0 255.255.255.0
        set fabric-object disable
    next
end
```

**2.** Configure the address group on the root FortiGate:

```
FGTA-1 # config firewall addrgrp
    edit "group_subnet_3"
        set member "add_subnet_3"
        set fabric-object disable
    next
end
```

<!-- page 4291 -->
**3.** Check the firewall address and address group on the downstream FortiGates:

```
FGTB-1 # show firewall address add_subnet_3
entry is not found in table
FGTB-1 # show firewall addrgrp group_subnet_3
entry is not found in table
FGTC # show firewall address add_subnet_3
entry is not found in table
FGTC # show firewall addrgrp group_subnet_3
entry is not found in table
```

The objects are not synchronized from the root FortiGate (FGTA-1) because the `fabric-object` setting is disabled.

### Group address objects synchronized from FortiManager

Address objects from external connectors that are learned by FortiManager are synchronized to FortiGate. These objects can be grouped together with the FortiGate CLI to simplify selecting connector objects in the FortiGate GUI. Multiple groups can be created.

This option is only available for objects that are synchronized from FortiManager.

**To add an object to a connector group:**

```
config user adgrp
    edit <object_name>
        set server-name "FortiManager"
        set connector-source <group_name>
    next
end
```

### Example

In this example, objects learned by the FortiManager from an Aruba ClearPass device are synchronized to the FortiGate. Some of the objects are then added to a group called *ClearPass* to make them easier to find in the object list when creating a firewall policy.

Prior to being grouped, the synchronized objects are listed under the FortiManager heading in the object lists.

<!-- page 4292 -->

**To add some of the objects to a group:**

```
config user adgrp
    edit "cp_test_FSSOROLE"
        set server-name "FortiManager"
        set connector-source "ClearPass"
    next
    edit "cp_test_[AirGroup v2]"
        set server-name "FortiManager"
        set connector-source "ClearPass"
    next
end
```

The objects are now listed under the *ClearPass* heading.

### Security Fabric over IPsec VPN

This is an example of configuring Security Fabric over IPsec VPN.

<!-- page 4293 -->

### Sample topology

This sample topology shows a downstream FortiGate (HQ2) connected to the root FortiGate (HQ1) over IPsec VPN to join Security Fabric.

### Sample configuration

**To configure the root FortiGate (HQ1):**

**1.** Configure the interface: **a.** Go to *Network > Interfaces*. **b.** Edit *port2*:

- Set *Role* to *WAN*.

- For the interface connected to the internet, set the *IP/Network Mask* to *10.2.200.1/255.255.255.0* **c.** Edit *port6*:

- Set *Role* to *DMZ*.

- For the interface connected to FortiAnalyzer, set the *IP/Network Mask* to *192.168.8.250/255.255.255.0* **2.** Configure the static route to connect to the internet: **a.** Go to *Network > Static Routes* and click *Create New* or *Create New > IPv4 Static Route*.

- Set *Destination* to *0.0.0.0/0.0.0.0*.

- Set *Interface* to *port2*.

- Set *Gateway Address* to *10.2.200.2*. **b.** Click *OK*. **3.** Configure the IPsec VPN: **a.** Go to *VPN > IPsec Wizard*.

- Set *Name* to *To-HQ2*.

- Set *Template Type* to *Custom*.

- Click *Next*.

- Set *Authentication* to *Method*.

- Set *Pre-shared Key* to *123456*. **b.** Leave all other fields in their default values and click *OK*. **4.** Configure the IPsec VPN interface IP address which will be used to form Security Fabric: **a.** Go to *Network > Interfaces*. **b.** Edit *To-HQ2*:

- Set *Role* to *LAN*.

- Set the *IP/Network Mask* to *10.10.10.1/255.255.255.255*.

- Set *Remote IP/Network Mask* to *10.10.10.3/255.255.255.0*. **5.** Configure the IPsec VPN local and remote subnets:

<!-- page 4294 -->

**a.** Go to *Policy & Objects > Addresses*. **b.** Click *Create New*

- Set *Name* to *To-HQ2_remote_subnet_2*.

- Set *Type* to *Subnet*.

- Set *IP/Network Mask* to *10.10.10.3/32*. **c.** Click *OK*. **d.** Click *Create New*

- Set *Name* to *To-HQ2_local_subnet_1*.

- Set *Type* to *Subnet*.

- Set *IP/Network Mask* to *192.168.8.0/24*. **e.** Click *OK*. **f.** Click *Create New*

- Set *Name* to *To-HQ2_remote_subnet_1*.

- Set *Type* to *Subnet*.

- Set *IP/Network Mask* to *10.1.100.0/24*. **g.** Click *OK*. **6.** Configure the IPsec VPN static routes: **a.** Go to *Network > Static Routes*. **b.** Click *Create New* or *Create New > IPv4 Static Route*.

- For *Named Address*, select *Type* and select *To-HQ2_remote_subnet_1*.

- Set *Interface* to *To-HQ2*. Click *OK*. **c.** Click *Create New* or *Create New > IPv4 Static Route*.

- For *Named Address*, select *Type* and select *To-HQ2_remote_subnet_1*.

- Set *Interface* to *Blackhole*.

- Set *Administrative Distance* to *254*. **d.** Click *OK*. **7.** Configure the IPsec VPN policies: **a.** Go to *Policy & Objects > Firewall Policy* **b.** Click *Create New*.

- Set *Name* to *vpn_To-HQ2_local*.

- Set *Incoming Interface* to *port6*.

- Set *Outgoing Interface* to *To-HQ2*.

- Set *Source* to *To-HQ2_local_subnet_1*.

- Set *Destination* to *To-HQ2_remote_subnet_1*.

- Set *Schedule* to *Always*.

- Set *Service* to *All*.

- Disable *NAT*. **c.** Click *OK*. **d.** Click *Create New*.

- Set *Name* to *vpn_To-HQ2_remote*.

- Set *Incoming Interface* to *To-HQ2*.

<!-- page 4295 -->

- Set *Outgoing Interface* to *port6*.

- Set *Source* to *To-HQ2_remote_subnet_1, To-HQ2_remote_subnet_2*.

- Set *Destination* to *To-HQ2_local_subnet_1*.

- Set *Schedule* to *Always*.

- Set *Service* to *All*.

- Enable *NAT*.

- Set *IP Pool Configuration* to *Use Outgoing Interface Address*. **e.** Click *OK*. **8.** Configure the Security Fabric: **a.** Go to *Security Fabric > Fabric Connectors* and double-click the *Security Fabric Setup* card. **b.** Select the *Settings* tab, and set the *Security Fabric role* to *Serve as Fabric Root*. **c.** Enter a *Fabric name*, such as *Office-Security-Fabric*. **d.** Ensure *Allow other Security Fabric devices to join* is enabled and add VPN interface *To-HQ2*. **e.** Click *OK*. **9.** Configure the FortiAnalyzer logging settings: **a.** Go to *Security Fabric > Fabric Connectors* and double-click the *Logging & Analytics* card. **b.** Select the *Settings* tab, select the *FortiAnalyzer* tab, and set the *Status* to *Enabled*. **c.** Enter the FortiAnalyzer IP in the *Server* field (*192.168.8.250*). The *Upload option* is automatically set to *Real Time*. **d.** Click *Refresh*. The FortiAnalyzer serial number is verified. **e.** Click *OK*.

**To configure the downstream FortiGate (HQ2):**

**1.** Configure the interface: **a.** Go to *Network > Interfaces*. **b.** Edit interface *wan1*:

- Set *Role* to *WAN*.

- For the interface connected to the internet, set the *IP/Network Mask* to *192.168.7.3/255.255.255.0*. **c.** Edit interface *vlan20*:

- Set *Role* to *LAN*.

- For the interface connected to local endpoint clients, set the *IP/Network Mask* to *10.1.100.3/255.255.255.0*. **2.** Configure the static route to connect to the internet: **a.** Go to *Network > Static Routes* and click *Create New* or *Create New > IPv4 Static Route*.

- Set *Destination* to *0.0.0.0/0.0.0.0*.

- Set *Interface* to *wan1*.

- Set *Gateway Address* to *192.168.7.2*. **b.** Click *OK*. **3.** Configure the IPsec VPN:

<!-- page 4296 -->

**a.** Go to *VPN > IPsec Wizard*.

- Set *VPN Name* to *To-HQ1*.

- Set *Template Type* to *Custom*.

- Click *Next*.

- In the *Network IP Address*, enter *10.2.200.1*.

- Set *Interface* to *wan1*.

- Set *Authentication* to *Method*.

- Set *Pre-shared Key* to *123456*. **b.** Leave all other fields in their default values and click *OK*. **4.** Configure the IPsec VPN interface IP address which will be used to form Security Fabric: **a.** Go to *Network > Interfaces*. **b.** Edit *To-HQ1*:

- Set *Role* to *WAN*.

- Set the *IP/Network Mask* to *10.10.10.3/255.255.255.255*.

- Set *Remote IP/Network Mask* to *10.10.10.1/255.255.255.0.0*. **5.** Configure the IPsec VPN local and remote subnets: **a.** Go to *Policy & Objects > Addresses*. **b.** Click *Create New*

- Set *Name* to *To-HQ1_local_subnet_1*.

- Set *Type* to *Subnet*.

- Set *IP/Network Mask* to *10.1.100.0/24*. **c.** Click *OK*. **d.** Click *Create New*

- Set *Name* to *To-HQ1_remote_subnet_1*.

- Set *Type* to *Subnet*.

- Set *IP/Network Mask* to *192.168.8.0/24*. **e.** Click *OK*. **6.** Configure the IPsec VPN static routes: **a.** Go to *Network > Static Routes* and click *Create New* or *Create New > IPv4 Static Route*.

- For *Named Address*, select *Type* and select *To-HQ1_remote_subnet_1*.

- Set *Interface* to *To-HQ1*. **b.** Click *OK*. **c.** Click *Create New* or *Create New > IPv4 Static Route*.

- For *Named Address*, select *Type* and select *To-HQ1_remote_subnet_1*.

- Set *Interface* to *Blackhole*.

- Set *Administrative Distance* to *254*. **d.** Click *OK*. **7.** Configure the IPsec VPN policies: **a.** Go to *Policy & Objects > Firewall Policy* and click *Create New*.

- Set *Name* to *vpn_To-HQ1_local*.

- Set *Incoming Interface* to *vlan20*.

- Set *Outgoing Interface* to *To-HQ1*.

<!-- page 4297 -->

- Set *Source* to *To-HQ1_local_subnet_1*.

- Set *Destination* to *To-HQ1_remote_subnet_1*.

- Set *Schedule* to *Always*.

- Set *Service* to *All*.

- Disable *NAT*. **b.** Click *OK*. **c.** Click *Create New*.

- Set *Name* to *vpn_To-HQ1_remote*.

- Set *Incoming Interface* to *To-HQ1*.

- Set *Outgoing Interface* to *vlan20*.

- Set *Source* to *To-HQ1_remote_subnet_1*.

- Set *Destination* to *-HQ1_local_subnet_1*.

- Set *Schedule* to *Always*.

- Set *Service* to *All*.

- Disable *NAT*. **d.** Click *OK*. **8.** Configure the Security Fabric: **a.** Go to *Security Fabric > Fabric Connectors* and double-click the *Security Fabric Setup* card. **b.** In the *Settings* tab, set the *Security Fabric role* to *Join Existing Fabric*. FortiAnalyzer automatically enables logging. FortiAnalyzer settings will be retrieved when the downstream FortiGate connects to the root FortiGate. **c.** Set the *Upstream FortiGate IP* to *10.10.10.1*. **d.** Click *OK*.

**To authorize the downstream FortiGate (HQ2) on the root FortiGate (HQ1):**

**1.** In the root FortiGate (HQ1), go to *System > Firmware & Registration*. The table highlights the connected FortiGate with its serial numbers that is unauthorized. **2.** Select the unauthorized device and click *Authorization > Authorize*. After authorization, the downstream FortiGate (HQ2) appears in the *Security Fabric* widget. This means the downstream FortiGate (HQ2) has successfully joined the Security Fabric.

**To check the Security Fabric over IPsec VPN:**

**1.** On the root FortiGate (HQ1), go to *Security Fabric > Physical Topology*. The root FortiGate (HQ1) is connected by the downstream FortiGate (HQ2) with VPN icon in the middle.

**2.** On the root FortiGate (HQ1), go to *Security Fabric > Logical Topology*. The root FortiGate (HQ1) VPN interface *To-HQ2* is connected by downstream FortiGate (HQ2) VPN interface *To-HQ1* with VPN icon in the middle.

<!-- page 4298 -->

**To run diagnostics:**

**1.** To view the downstream FortiGate pending authorization on root FortiGate (HQ1):

```
HQ1 # diagnose sys csf authorization pending-list
Serial
                        IP Address
                                        HA-Members
                                                                                       Path
------------------------------------------------------------------------------------
FG101ETK18002187
                        0.0.0.0
FG3H1E5818900718:FG101ETK18002187
```

**2.** To view the downstream FortiGate (HQ2) after it joins the Security Fabric:

```
HQ1 # diagnose sys csf downstream
 1:
        FG101ETK18002187 (10.10.10.3) Management-IP: 0.0.0.0 Management-port:0 parent:
FG3H1E5818900718
        path:FG3H1E5818900718:FG101ETK18002187
        data received: Y downstream intf:To-HQ1 upstream intf:To-HQ2 admin-port:443
        authorizer:FG3H1E5818900718
```

**3.** To view the root FortiGate (HQ1) on the downstream FortiGate (HQ2) after joining the Security Fabric:

```
HQ2 # diagnose sys csf upstream
Upstream Information:
Serial Number:FG3H1E5818900718
IP:10.10.10.1
Connecting interface:To-HQ1
Connection status:Authorized
```

### Leveraging LLDP to simplify Security Fabric negotiation

LLDP reception is enabled on WAN interfaces, which prompts FortiGates that are joining the Security Fabric if the upstream FortiGate asks.

- If the interface role is undefined, LLDP reception and transmission inherit settings from the VDOM.

- If the interface role is WAN, LLDP reception is enabled.

- If the interface role is LAN, LLDP transmission is enabled.

When a FortiGate B's WAN interface detects that FortiGate A's LAN interface is immediately upstream (through the default gateway), and FortiGate A has Security Fabric enabled, FortiGate B will show a notification on the GUI asking to join the Security Fabric.

<!-- page 4299 -->

**To configure LLDP reception and join a Security Fabric in the GUI:**

**1.** On FortiGate A, go to *Network > Interfaces*. **2.** Configure an interface:

- If the interface's role is undefined, under *Administrative Access*, set *Receive LLDP* and *Transmit LLDP* to *Use VDOM Setting*.

- If the interface's role is WAN, under *Administrative Access*, set *Receive LLDP* to *Enable* and *Transmit* *LLDP* to *Use VDOM Setting*.

- If the interface's role is LAN, under *Administrative Access*, set *Receive LLDP* to *Use VDOM Setting* and *Transmit LLDP* to *Enable*.

<!-- page 4300 -->

**3.** Click *OK*. A notification is shown on FortiGate B, *You can connect to a Security Fabric via an upstream* *FortiGate at 10.10.10.1*. **4.** Click the notification. The *Security Fabric Settings* page opens. All the required settings automatically configured. **5.** Click *OK* to apply the settings.

**To configure LLDP reception and join a Security Fabric in the CLI:**

**1.** Configure the interface on FortiGate A:

- Undefined role

```
config system interface
    edit "port3"
        set lldp-reception vdom
        set lldp-transmission vdom
        set role undefined
        ...
    next
end
```

- WAN role

```
config system interface
    edit "wan1"
        set lldp-reception enable
        set lldp-transmission vdom
        set role wan
        ...
    next
end
```

- LAN role

```
config system interface
    edit "port2"
        set lldp-reception vdom
        set lldp-transmission enable
        set role lan
        ...
    next
end
```

<!-- page 4301 -->
**2.** Edit the Security Fabric settings on FortiGate B:

```
config system csf
    set status enable
    set upstream-ip 10.2.200.1
end
```

### Integrate user information from EMS and Exchange connectors in the user store

When a FortiClient endpoint is managed by EMS, logged in user and domain information is shared with FortiOS through the EMS connector. This information can be joined with the Exchange connector to produce more complete user information in the user store.

The `diagnose user-device-store device memory list` command displays detailed device information.

### Example

In this example, the FortiClient PC user (test1) logs on to the AD domain (FORTINET-FSSO.COM), which is also the same domain as the Exchange server. The user information is pushed to the EMS server that the user is registered to. The FortiGate synchronizes the information from EMS, and at the same time looks up the user on the Exchange server under the Exchange connector. If the user exists on the Exchange server, additional information is fetched. These details are combined in the user store, which is visible in the *FortiClient* widget in the *Status* dashboard.

**To configure the Exchange server:**

```
config user exchange
    edit "exchange-140"
        set server-name "W2K8-SERV1"
        set domain-name "FORTINET-FSSO.COM"
        set username "Administrator"
        set password ********
    next
end
```

<!-- page 4302 -->
**To configure the EMS server:**

```
config endpoint-control fctems
    edit 1
        set status enable
        set name "ems133"
        set server "172.18.62.12"
        set certificate-fingerprint "4F:A6:76:E2:00:4F:A6:76:E2:00:4F:A6:76:E2:00:E0"
    next
end
```

**To view the user information in the GUI:**

**1.** Go to *Dashboard > Status*. **2.** In the *FortiClient* widget, hover over a device or user name to view the information.

**To view the user information in the CLI:**

```
# diagnose user-device-store device memory list
...
Record #13:
        device_info
                'ipv4_address' = '10.1.100.185'
                'mac' = '00:0c:29:11:5b:6b'
                'hardware_vendor' = 'VMware'
                'vdom' = 'root'
                'os_name' = 'Microsoft'
                'os_version' = 'Windows 7 Professional Edition, 32-bit Service Pack 1
                                                                                      (build
7601)'
                'hostname' = 'win7-5'
                'unauth_user' = 'Administrator'
                'last_seen' = '1611356490'
                'host_src' = 'forticlient'
                'user_info_src' = 'forticlient'
                'is_forticlient_endpoint' = 'true'
                'unjoined_forticlient_endpoint' = 'false'
                'is_forticlient_unauth_user' = 'true'
                'avatar_source' = 'OS'
                'domain' = 'Fortinet-FSSO.COM'
                'forticlient_id' = '********************************'
                'forticlient_username' = 'Administrator'
                'forticlient_version' = '6.4.2'
                'on_net' = 'true'
                'quarantined_on_forticlient' = 'false'
                'vuln_count' = '0'
                'vuln_count_critical' = '0'
                'vuln_count_high' = '0'
                'vuln_count_info' = '0'
                'vuln_count_low' = '0'
                'vuln_count_medium' = '0'
                'is_online' = 'true'
        interface_info
                'ipv4_address' = '10.1.100.185'
                'mac' = '00:0c:29:11:5b:6b'
                'master_mac' = '00:0c:29:11:5b:6b'
                'detected_interface' = 'port10'
                'last_seen' = '1611356490'
                'is_master_device' = 'true'
                'is_detected_interface_role_wan' = 'false'
                'detected_interface_fortitelemetry' = 'true'
                'forticlient_gateway_interface' = 'port10'
                'on_net' = 'true'
                'is_online' = 'true'
```

<!-- page 4303 -->
