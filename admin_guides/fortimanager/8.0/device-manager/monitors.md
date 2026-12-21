---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "Device Manager"
title: "Monitors"
pages: [405, 413]
---

# Monitors

<!-- page 405 -->

Use the monitors tree menu to access the following monitors:

- VPN Monitor on page 405

- SD-WAN Monitor on page 660

- Asset Identity Center on page 407

- LTE modem monitors on page 409

- Firewall Users on page 409

## VPN Monitor

You can use the *VPN Monitor* to view IPsec VPN tunnel information when the IPsec VPN is configured with VPN manager, IPsec templates, or created directly on FortiOS. For additional VPN monitoring options, see VPN Manager on page 802.

<!-- page 406 -->

**To view the IPsec tunnels in the VPN Monitor:**

**1.** Go to *Device Manager > Monitors > VPN Monitor*.The map view of traffic for all IPsec tunnels is displayed.

**2.** The map includes the following information:

- Green lines indicate that a tunnel is up.

- When the green lines are animated, there is traffic flowing through the VPN tunnel.

- You can hover your mouse over a green line to view the VPN tunnel name and source port information.

- Red lines indicate that a tunnel is down.

- HUB device(s) are identified with a star icon. **3.** To view a single device's IPsec VPN tunnel information, select a device in the devices dropdown menu. By default *All Devices* are shown. **4.** To view a device group's IPsec VPN tunnel information, select a device group in the devices dropdown menu. **5.** To view IPsec VPN tunnel information in a table, select the *Show Table* option from the toolbar and the table will be displayed under the map. At the top of the table is a toolbar with the following options:

| **Bring Tunnel Up** | Select a device in the table with a status of *Down*, and click *Bring Tunnel* *Up*. |
|---|---|
| **Bring Tunnel Down** | Select a device in the table with a status of *Up*, and click *Bring Tunnel* *Down*. |
| **Column Settings** | Click to select which columns to hide and display. |

You can filter the VPN monitor table view. For example, you can use the greater than (>) or less than (<) signs on the incoming/outgoing bandwidth columns.

<!-- page 407 -->

## Asset Identity Center

You can use the *Asset Identity Center* for a central view of all devices detected by each FortiGate in the current ADOM.

**To view the Asset Identity Center:**

**1.** Go to *Device Manager > Monitors > Asset Identity Center*. The *Asset Identity Center* displays charts and the device inventory table. **2.** Click *Refresh* in the toolbar to refresh the chart and table data. **3.** Set the *Show Charts* toggle to the *ON* position. You can choose which charts are visible by selecting them in the *Show Charts* dropdown menu. The *Device Inventory* includes the following charts:

| **Hardware Vendor** | Displays the distribution of hardware vendors for detected devices. |
|---|---|
| **Vulnerability Level** | Displays vulnerability level information. |
| **Software OS** | Displays the distribution of software OS for detected devices. |
| **Status** | Displays the status (online or offline) of detected devices. |
| **Interface** | Displays the distribution of interfaces used in detected devices. |
| **FortiSwitch** | Displays the distribution of FortiSwitch devices. |
| **FortiAP** | Displays the distribution of FortiAP devices. |
| **WiFi SSID** | Displays the distribution of WiFi SSIDs. |

**4.** Click *Column Settings* in the toolbar to change which columns are displayed in the table. You can create filters for columns by clicking on the filter icon that appears while you mouse over the column name. **5.** Optionally, click *Export to CSV* in the toolbar to export the list.

<!-- page 408 -->

**6.** Optionally, access additional options by right-clicking on one of the table entries. The right-click menu includes the following options:

- Create MAC Address

- Create IP Address

- Create IPv6 Address

- Create Packet Capture

- Quarantine Device

### IoT Devices

The device table also includes IoT devices if they are collected by your FortiOS device. This requires an *IoT* *Detection Service* license. For more information, see IoT detection service in the FortiOS Administration Guide.

IoT devices are indicated by a cloud icon ( ) in the *Device* column. Mouse over the IoT device in the table to view detailed information.

Vulnerabilities affecting IoT devices are indicated in the *IoT Vulnerabilities* column. When vulnerabilities are present, you can click *View Vulnerabilities* to view detailed information about the detected vulnerabilities.

<!-- page 409 -->

## LTE modem monitors

The *LTE Modem* monitor can be viewed in *Device Manager > Monitors* when the FortiManager is managing a FortiGate 3G4G device in the ADOM.

**To view the LTE modem monitor:**

**1.** If using ADOMs, ensure you are in an ADOM with a managed 3G4G FortiGate. **2.** Go to *Device Manager > Monitors > LTE Modem*. The LTE Modem monitor displays a table with LTE signal information and data usage displayed.

## Firewall Users

The *Firewall Users* monitor displays all currently logged in firewall users. You can use the monitor to diagnose user-related logons or to highlight and deauthenticate a user. For more information on firewall user monitors, see the FortiGate/FortiOS Administration Guide.

<!-- page 410 -->

**To use the firewall user monitor:**

**1.** Go to *Device Manager > Monitor > Firewall Users*. The *Firewall Users* monitor is displayed.

**2.** In the *Firewall Users* monitor, information about each firewall user is organized by FortiGate. The following information and functionality is available:

- View the authentication method used by each firewall user in the *Method* column and chart.

<!-- page 411 -->

- See which user groups the user belongs to in the *User Group* column and *Usergroup* chart.

- Use the filters in the charts above the table to filter data based on the user's authentication *Method* and *User Group*.

<!-- page 412 -->

- Deauthenticate firewall users by selecting a user in the table and clicking *Deauthenticate* in the toolbar.

- Distinguish users that exist in two different VDOMs using the *VDOM* column.

<!-- page 413 -->
