---
product: "FortiAnalyzer"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/96349350-e847-11f1-831c-8acd96f18539/FortiAnalyzer-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/8.0.3/administration-guide"
chapter: "Device Manager"
title: "Device Manager"
pages: [97, 99]
---

# Device Manager

<!-- page 97 -->

Use the *Device Manager* pane to add, configure, and manage devices and VDOMs.

After you add and authorize a device or VDOM, the FortiAnalyzer unit starts collecting logs from that device or VDOM. You can configure the FortiAnalyzer unit to forward logs to another device. See Log Forwarding on page 575.

You can toggle between a *Table View* and *Map View* from the toolbar in *Device Manager*.

**Table View:**

Three donut charts display above the list of authorized devices:

- *Status*

- *Disk Quota Usage*

- *Last Log Received Within*

By default, the *Show Charts* toggle is enabled. You can select which charts appear by selecting them in the *Show Charts* dropdown, or you can hide all the charts by disabling the *Show Charts* toggle.

Mouse over the charts to see more information in a tooltip. Click a section of a chart to filter the charts and the table by that information. You can apply multiple filters across the charts. Once filtered, a filter icon appears next to the chart title; click the filter icon to remove the filter.

The colors in the *Disk Quota Usage* donut chart represent different devices, per the legend next to the chart. The colors do not represent an exceeded disk quota. For example, red in the *Disk Quota Usage* chart depicted above represents one of the devices; it does not represent an exceeded disk quota.

If you create a custom device group, it appears in the *Device & Groups* tree menu. Select the device group to display information about those devices.

The *Device Manager* table view includes the following default columns for authorized devices:

<!-- page 98 -->

| **Column** | **Description** |
|---|---|
| **Device Name** | Displays the name of the device. |
| **IP Address** | Displays the IP address for the device. |
| **Platform** | Displays the platform for the device. |
| **HA Status** | Displays information if the device is part of a High Availability cluster. You can manually identify devices as part of an HA cluster by editing the device information. See Editing device information on page 108. |
| **Description** | Displays a description of the device. |
| **Firmware Version** | Displays the firmware version of the device. |
| **Serial Number** | Displays the serial number of the device. The serial number is unique to the unit and does not change with firmware upgrades. |
| **Last Log Time** | Displays the date and time that the last log was received from the device. |
| **Status** | Displays the status of the device as *Up* or *Down*. The *Up/Down* state is based on the status of the OFTP connection (if OFTP is supported by the device) and/or the last log receiving time. For near realtime logging, the default log receiving threshold to determine if the device is *Up* or *Down* is 15 minutes. For scheduled uploading, the default is 6 hours. You can configure both of these settings in the `config system log` `settings` CLI: • `set log-interval-dev-no-logging <interger>`: Set the interval in minutes of no logs received from a device before the device is considered *Down*. • `set log-upload-interval-dev-no-logging <interger>`: Set the interval in minutes of no logs uploaded from a device before the device is considered *Down*. |
| **Logging Mode** | Displays the logging mode for the device. A lock icon displays when a secure tunnel is being used to transfer logs from the device to the FortiAnalyzer unit. |
| **Average Log Rate** **(Logs/Sec)** | Displays the average rate at which the device is sending logs to the FortiAnalyzer unit in log rate per second. Click the number to display a graph of historical average log rates. |
| **Disk Quota Usage** | Displays how much of the allotted disk storage space has been consumed by logs. |
| **SIEM Collector** | Displays if the device is configured to forward logs to the SIEM collector embedded in the FortiAnalyzer (*Enabled*) or not (*Disabled*). For more information, see SIEM Collector on page 536. |

You can mouse-over the colmns to reveal a filter icon. Click the icon to filter the table by information in that column. You can filter by *Contains*, *Exact Match*, and *NOT*. Enter in the *Search* field and click the + icon to add a filter or select a suggestion and click *Apply*. To remove the filter, click the filter icon for the column and select *Remove*.

<!-- page 99 -->

**Map View:**

The *Map View* provides an interactive map displaying the physical locations of authorized devices. You can navigate the map by using your mouse. Zoom in or out with the scroll wheel or with the plus (+) or minus (-) buttons on the map. When zoomed in, only the devices that are currently visible on the map are displayed in the sidebar. The sidebar provides information about the devices, including logging status, average log rate, and disk quota usage.

## Sections

- [ADOMs](adoms.md) (p. 99)
- [Adding devices](adding-devices.md) (p. 101)
- [Managing devices](managing-devices.md) (p. 108)
- [Device groups](device-groups.md) (p. 112)
