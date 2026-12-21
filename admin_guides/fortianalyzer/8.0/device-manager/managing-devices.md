---
product: "FortiAnalyzer"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/96349350-e847-11f1-831c-8acd96f18539/FortiAnalyzer-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/8.0.3/administration-guide"
chapter: "Device Manager"
title: "Managing devices"
pages: [108, 112]
---

# Managing devices

<!-- page 108 -->

Use the tools and commands in the *Device Manager* pane to manage devices and VDOMs.

## Using the toolbar

The following buttons and menus are available for selection on the toolbar:

| **Button** | **Description** |
|---|---|
| **Add Device** | Opens the *Add Device Wizard* to add a device to the FortiAnalyzer unit. The device is added, but not authorized. Unauthorized devices are displayed in the *Unauthorized Devices* tree menu. |
| **Device Group** | Displays menu items including *Create New Group*, *Edit Group*, and *Delete* *Group*. New device groups are added to the *Device & Groups* tree menu. Select a custom device group to edit or delete it. |
| **Edit** | Edits the selected device. |
| **Delete** | Deletes the selected devices or VDOMs from the FortiAnalyzer unit. When you delete a device, its raw log files are also deleted. SQL database logs are not deleted. |
| **Table View/Map View** | Select the view from the dropdown. |
| **More** | Displays more menu items, including *Import Device List* and *Export Device* *List*. |
| **Full Screen** | Toggle the table view to full screen. |
| **Show Charts** | Enable or disable the charts that display above the *Table View*. From the dropdown, you can select the charts that display above the *Table View*. |
| **Column Settings** | Click to select which columns to display or select *Reset to Default* to display the default columns. |
| **Search** | Type the name of a device. The content pane displays the results. Clear the search box to display all devices in the content pane. |

## Editing device information

Use the *Edit Device* page to view and modify device settings. The information and options available on this page vary based on the device type, firmware version, and enabled features.

<!-- page 109 -->

**To edit information for a device or model device:**

**1.** Go to *Device Manager > Device & Groups*. **2.** In the tree menu, select the device group. **3.** In the content pane, select the device or model device and click *Edit*, or right-click on the device and select *Edit*. The *Edit Device* pane displays.

**4.** View or modify the device settings, and click *OK*.

> **Device Settings**

| **Name** | Change the name of the device. |
|---|---|
| **Description** | Enter a description of the device. |
| **IP Address** | Displays the IP address. |
| **Serial Number** | Displays the serial number of the device. |
| **Firmware Version** | Displays the firmware version of the device. |
| **Admin User** | Change the administrator user name for the device. If the FortiAnalyzer serial number is not specified on the FortiGate or if *Certificate Verification* is disabled, the admin user/password specified here is used by FortiAnalyzer to login to the FortiGate. For more information on Certificate Verification, see the FortiGate/FortiOS CLI Reference. |
| **Password** | Change the administrator user password for the device. |

<!-- page 110 -->

> **HA**

| **Allow Access to** **FortiAnalyzer REST API** | Enable to allow the authorized FortiGate device to consume the FortiAnalyzer's REST API. |
|---|---|
| **Allow Access to FortiGate** **REST API** | This toggle is read-only. This setting indicates if the device allows FortiAnalyzer to access its JSON APIs configured on the device side. This setting must be configured on the FortiGate. |
| **HA Cluster** | Select to identify the device as part of an HA cluster, and to identify the other device in the cluster by selecting them from the drop-down list, or by inputting their serial numbers. |
| **Geographic Coordinate** | Displays the latitude and longitude of the device. Click *Show Map* to view and edit the device location. The default location is `0`,`0`. This field is used to display the location of the device on maps throughout the GUI. See also Google Map integration on page 44. |

> **Meta Fields**

| **Meta Fields** | Displays default and custom meta fields for the device. Optional meta fields can be left blank, but required meta fields must be defined. See also Setting values for required meta fields on page 111. |
|---|---|
| **Company/Organization** | Optionally, enter the company or organization information. |
| **Contact Email** | Optionally, enter the contact email. |
| **Contact Phone Number** | Optionally, enter the contact phone number. |
| **Address** | Optionally, enter the address where the device is located. |

## Displaying historical average log rates

You can display a graph of the historical, average log rates for each device.

**To display historical average logs rates:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *Device Manager* and view your authorized devices. **3.** In the *Average Log Rate (Logs/Sec)* column, click the number to display the graph.

<!-- page 111 -->

**4.** Hover the cursor over the graph to display more details.

## Connecting to an authorized device GUI

You can connect to the GUI of an authorized device from *Device Manager*.

**To connect to an authorized device GUI:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *Device Manager*. **3.** Right-click the device that you want to access, and select *Connect to Device*. **4.** If necessary, change the port number and click *OK*. You are directed to the login page of the device GUI.

## Setting values for required meta fields

When a required meta field is defined for a device object, a column automatically displays on the *Device* *Manager* pane. The column displays the value for each device. When the required meta field lacks a value, an exclamation mark displays, indicating that you must set the value.

See also Meta Fields on page 599.

**To set values for required meta fields:**

**1.** Go to *Device Manager*. **2.** View the columns. A column displays for required meta fields. In the following example, a column named *location* is displayed for the required meta field named *location*. A value of *San Jose* is defined for one device, but no value is defined for the other devices.

<!-- page 112 -->

**3.** Right-click the device that lacks a value, and select *Edit*. The *Edit Device* pane displays. **4.** Under *Meta Fields*, complete the options labeled as *Required*, and click *OK*.

The value displays on the *Device Manager* pane.
