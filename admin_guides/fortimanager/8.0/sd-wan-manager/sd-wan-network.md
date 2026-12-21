---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "SD-WAN Manager"
title: "SD-WAN Network"
pages: [659, 677]
---

# SD-WAN Network

<!-- page 659 -->

The *SD-WAN Manager > Network* section includes panes to view SD-WAN devices and access to SD-WAN monitors.

| **Devices** | View and manage SD-WAN devices. For more information, see SD-WAN Devices on page 659. |
|---|---|
| **Monitor** | View the SD-WAN dashboard monitor. For more information, see SD-WAN Monitor on page 660. |

## SD-WAN Devices

You can view and manage SD-WAN devices in *SD-WAN Manager > Devices*.

FortiGate devices must have SD-WAN management enabled before they can be used in SD-WAN overlay templates.

When SD-WAN management is enabled for a device, it can be managed in both the *SD-WAN Manager > Devices* and *Device Manager > Device  & Groups* menus. When SD-WAN management is disabled on a device, it will not appear in the *SD-WAN Manager > Devices* table.

The *SD-WAN Manager > Devices* dashboard functions similarly to the FortiManager Device Manager. For more information on using features included in the SD-WAN Manager Devices dashboard, see Device Manager on page 97.

<!-- page 660 -->

**To add existing devices to the SD-WAN Manager Devices dashboard:**

**1.** Add the FortiGate device(s) to FortiManager. See Add devices on page 100 **2.** Go to *Device Manager > Device & Groups*, and select one or more authorized FortiGate devices from the table. **3.** From the toolbar, select *More > Enable SD-WAN Management*. A message is displayed that SD-WAN management was successfully enabled for the selected device

-  (s).

- The devices are grayed out in the Device Manager indicating that they have SD-WAN management enabled. Links to the SD-WAN Manager Devices dashboard and the device database are displayed when selecting a device with SD-WAN management enabled from the Device Manager. **4.** Go to *SD-WAN Manager > Network > Devices*. The selected devices are now visible in the SD-WAN Manager Devices dashboard.

**To add model devices to the SD-WAN Manager Devices dashboard:**

**1.** Go to *SD-WAN Manager > Network >Devices or Device Manager > Devices & Groups*. **2.** Click *Add Device > Add Model Device*. **3.** Enable the *Managed by SD-WAN Manager* toggle. **4.** Configure the remaining settings as required. See Adding offline model devices on page 115. **5.** Click *Next*. The device is created in the FortiManager database. **6.** Click *Finish* to exit the wizard.

**To remove devices from the SD-WAN Manager Devices dashboard.**

**1.** Go to *SD-WAN Manager > Network > Devices* or *Device Manager > Device & Groups*. **2.** Select the FortiGate device(s) to be removed from SD-WAN management in the table. **3.** From the toolbar, click *More > Disable SD-WAN Management*.

- A message is displayed to confirm that the device has been removed from SD-WAN management.

- The selected devices are removed from the *SD-WAN Manager > Network > Devices* dashboard and can now be managed in the *Device Manager*.

## SD-WAN Monitor

You can use the *SD-WAN Manager > Network > Monitors* or *Device Manger > Monitors > SD-WAN Monitor* pane to monitor SD-WAN networks on FortiGate devices.

You can use the devices dropdown menu to select all devices, device groups, or SD-WAN overlay templates to filter the results displayed in the monitor.

The SD-WAN monitor has two main views: *Map View* and *Table View*.

The following features are available through the SD-WAN Monitor.

- SD-WAN monitor map view on page 661

- SD-WAN monitor table view on page 662

- SD-WAN monitor template view on page 666

- SD-WAN monitor history view on page 668

<!-- page 661 -->

- Enabling SD-WAN monitoring history on page 670

- FortiGuard cloud-assisted monitoring speed tests for SD-WAN on page 673

- QoS speed tests and traffic shaping for SD-WAN on page 674

### SD-WAN monitor map view

**To monitor SD-WAN with Map View:**

**1.** Go to *SD-WAN Manager > Network > Monitor* or *Device Manager > Monitors > SD-WAN Monitors*. In the *Map View* section, devices in the SD-WAN network are displayed on Google Maps.

**2.** (Optional) Click the *Filters* dropdown to view options to *Show Unhealthy Devices Only* and/or *Show* *Unhealthy Interfaces Only*. **3.** Click a device to display its details on the right pane.

<!-- page 662 -->

In order to see the port bandwidth usage, you must configure the estimated bandwidth on the interface used by SD-WAN.

### SD-WAN monitor table view

You can monitor SD-WAN devices and interfaces in the *Table View* section.

<!-- page 663 -->

**To monitor SD-WAN with Table View:**

**1.** Go to the *SD-WAN Manager > Network > Monitor* or *Device Manager > Monitors > SD-WAN Monitor* pane. **2.** Select *Table View*, you can view information about SD-WAN devices.

The following columns of information are shown for each device:

| **Interface** | Interface members. Hover your mouse over an interface that is shown in red to display a dialog that shows the parameters that have failed the SLA criteria. |
|---|---|
| **Upload** | Volume of data transmitted up stream. This field is color coded to indicate the bandwidth usage for an interface based on a configured threshold. See Bandwidth alert thresholds on page 666. |
| **Download** | Volume of data transmitted down stream. This field is color coded to indicate the bandwidth usage for an interface based on a configured threshold. See Bandwidth alert thresholds on page 666. |
| **Measured Bandwidth** | Displayed the measured bandwidth. |
| **Link Mode** | Displays the link status, speed, and duplex. Speed and duplex information is only available for physical interfaces. |
| **Errors (TX/RX)** | Displays the number of errors that have occurred during transmission (TX) and receiving (RX). |
| **Applications** | Add or remove the *Applications* from the *Services Settings* dropdown. The data is shown for the selected applications. The applications are specified in *SD-WAN Rules > Destination type > Internet Service* in FortiGate. |
| **Automatic Refresh** | FortiManager extracts the data from FortiGate devices based on the refresh settings. Select the automatic refresh interval from *Every 5* *Minutes* to *Every 30 Minutes*. When a single device is specified, additional realtime refresh options from *Every 30 Seconds* to *Every 3 Minutes* are available. You can select *Manual Refresh* to refresh the data manually. |

<!-- page 664 -->

**3.** (Optional) Apply filters. Multiple filters can be applied simultaneously.

- Click the *Filters* dropdown to view options to *Show Unhealthy Devices Only* and/or *Show Unhealthy* *Interfaces Only*.

- Selecting one or more segments displayed in donut charts will apply corresponding filters to the table. For example, selecting *All Interfaces Down* in the *Devices by Link Status* chart will filter the table to display only devices with all interfaces down.

### Drilling down on SD-WAN interfaces

You can drill down on an interface displayed in the SD-WAN monitor table view to view information about the interface's bandwidth, byte, and session usage by applications.

**To drill down on an SD-WAN interface:**

**1.** Go to *Device Manager > Monitors > SD-WAN Monitor* or *SD-WAN Manager > Network > Monitor*. **2.** Select *Table View*. **3.** Right-click on an interface displayed in the table, and click *Drill down*.

The *Bandwidth Usage* slide in menu is displayed which includes bandwidth usage, bytes, and session counts for each application.

- Donut charts display the top applications by bandwidth, bytes, and sessions. You can toggle the display of these charts by enabling/disabling the *Show Charts* option in the toolbar.

<!-- page 665 -->

- You can choose different log device data sources and time frames from the dropdown menus in the toolbar.

- You can further drilldown on an application displayed in the table to view the source, destination, and policy information related to the application.

<!-- page 666 -->

### Bandwidth alert thresholds

The *Upload* and *Download* bandwidth usage displayed in the table are color coded to identify the interface's bandwidth usage based on normal, alert, or critical thresholds. You can configure the threshold values. The default threshold values are:

| **Color** | **Interface alert** | **Default Threshold Value** |
|---|---|---|
| **Green** | **Normal** | <50% |
| **Orange** | **Alert** | 50% - 80% |
| **Red** | **Critical** | ≥80% |

**To configure threshold values:**

**1.** Go to the *SD-WAN Manager > Network > Monitor* or *Device Manager > Monitors > SD-WAN Monitor* pane. **2.** Select *Table View*. **3.** Click *Alert Threshold* in the toolbar. **4.** Set the threshold value for the *Alert* and *Critical* thresholds.

### SD-WAN monitor template view

The *Template View* map grants visibility for devices that have been provisioned using the selected SD-WAN template.

You can use the dropdown in the toolbar to select different SD-WAN templates. When an SD-WAN template is selected, the *Map View* and *Template View*display the following:

<!-- page 667 -->

- *Map View*: Displays an overlay map of all devices included in the SD-WAN template. See Using SD-WAN template overlay map view on page 667.

- *Table View*: Displays all devices included in the SD-WAN overlay template.

When an SD-WAN template is selected, the map displayed will be the SD-WAN template overlay map. If no SD-WAN overlay template is selected, the regular map view is displayed. See SD-WAN monitor map view on page 661.

### Using SD-WAN template overlay map view

**To monitor SD-WAN with the Template View:**

**1.** Go to the *SD-WAN Manager > Network > Monitor*or *Device Manager > Monitors > SD-WAN Monitor pane*. **2.** In the devices dropdown, select an SD-WAN Overlay template.

<!-- page 668 -->

- SD-WAN devices provisioned using the currently selected SD-WAN template are displayed on the map.

- Only devices provisioned using the selected SD-WAN template are displayed. You can change the selected SD-WAN template by clicking the dropdown in the toolbar and selecting a new template.

- Devices on the map are identified with icons as either a HUB (star icon) or spoke device (device icon). **3.** Hovering your mouse over a device on the map displays the following information:

- Device name and whether it is a HUB or spoke.

- Interfaces that have a failed health check.

- Down underlays. **4.** The map shows lines connecting the HUB and spoke devices. The line color depends on if the tunnel is up (green) or down (red). Device color is based off of the following logic: **a.** If the SD-WAN health checks are defined on the device (usually a spoke):

- Green: All health checks pass.

- Orange: Some health checks pass.

- Red: All health checks fail. **b.** When no SD-WAN health checks are defined on the device (usually a HUB):

- Green: All underlays are up.

- Orange: Some underlays are up.

- Red: All underlays are down. **5.** Hovering over a line displays a tooltip showing both device names. **6.** Clicking on a line opens a pane with the following information:

- Underlay Status table of HUB and spoke devices.

- Health check table for the spoke devices. **7.** Clicking on a spoke device opens a pane with the following information.

- SD-WAN health check table.

- Underlay status table.

- IPsec VPN table.

- Routing - Static Dynamic table. **8.** Clicking on a HUB device opens a pane with the following information:

- Underlay Status table.

- IPsec VPN table.

- Routing - Static Dynamic table.

### SD-WAN monitor history view

**To view a device's history view in the SD-WAN monitor:**

**1.** Go to *SD-WAN Manager > Network > Monitor* or *Device Manager > Monitors*. Select a device from the *Table View* or *Map View* list to display its details.

<!-- page 669 -->

**2.** Click the *History View* tab.

By default, SD-WAN Monitoring History is disabled. When this feature is disabled, data for only the last 10 minutes is displayed. You can refresh to view the data directly from FortiGate devices. No historical data is stored in FortiManager when this feature is disabled. **3.** When SD-WAN Monitoring History is enabled, you can select the time range dropdown to choose a time range between *Last 10 Minutes* and *Last N Weeks*, or set a custom time period.

**4.** Optionally, select a refresh interval from *Every 30 Seconds*, *Every 1 Minute*, *Every 3 Minutes*, *Every 5* *Minutes*, *Every 10 Minutes*, or *Manual Refresh*. **5.** Hover over the charts included in the *History View* to view additional details.

**6.** View the *SD-WAN Rules* widget to view and use the following features:

- Rule statuses are indicated by color. Red interfaces indicate that the interface is down and the rule is inactive.

<!-- page 670 -->

- Active (referred to as *selected*) interfaces are identified with check mark icon in the SD-WAN Rules table. You can see why an interface is selected by hovering your mouse over the interface.

- Hover over an interface name to view the *Interface Details* dialog, including SLAs tied to that interface, upstream and downstream bandwidth, IP addresses, link speed, and more.

### Enabling SD-WAN monitoring history

FortiManager provides an option to collect and store SD-WAN Monitor data. Go to *SD-WAN > Monitor > Table* *View* to view the following drilldown data:

- Click each FortiGate device to view graphs of its details.

- Click each application to view graphs of its details.

By default, SD-WAN Monitoring History is disabled. When this feature is disabled, data for only the last 10 minutes is displayed. You can refresh to view the data directly from FortiGate devices. No historical data is stored in FortiManager when this feature is disabled.

<!-- page 671 -->

You can enable the SD-WAN Monitoring history using the following command line:

```
config system admin setting
    set sdwan-monitor-history enable
```

When this feature is enabled, you can view the SD-WAN Monitoring history in the following ways:

- SD-WAN Monitoring data can be viewed for the past 5 minutes, 30 minutes, 1 hour, 4 hours, 12 hours, 1 day, 1 week, N hours, N days, N weeks, or custom.

- By default, SD-WAN Monitoring history is stored in FortiManager for 180 days. You can configure this setting in the CLI. See Monitoring history storage on page 671.

### Monitoring history storage

In FortiManager (versions 7.6.3+ and 7.4.7+), a new log-based storage design has been implemented to replace the existing SD-WAN history database. Log-based storage enables more efficient handling of SD-WAN history data, reducing the strain on system resources and overall disk usage, and allows for more precise management of the disk space allocated for SD-WAN history.

**To upgrade your SD-WAN history database to the log-based format:**

If you have upgraded from an earlier FortiManager version, you can run the following command to upgrade the database to the new log-based storage format:

- `diagnose cdb upgrade force-retry upgrade-rtm-history-db`: Converts the old format real-time monitor (RTM) history database to the new log-based format, and provides the option to remove the old database.

- `diagnose cdb upgrade force-retry remove-old-rtm-history-db`: Removes the old format RTM history database.

For example, to upgrade the SD-WAN history to the new storage design:

```
diagnose cdb upgrade force-retry upgrade-rtm-history-db
Changes will be made to the database, however it is recommended to perform a backup first.
Do you want to continue? (y/n)y
Upgrading: Upgrade RTM history database to new format
This command will convert old RTM history data to new database format, and optionally delete old
history database.
  * Old RTM history database size: 0.00 GB
  * Estimated RTM history size after upgrade: 0.00 GB
  * Current free space in /Storage: 12.76 GB
Please make sure there is enough disk space to perform upgrade.
If there is not enough space, old history file may be removed during the conversion process.
Note that THIS OPERATION CANNOT BE UNDONE and old history will be forever lost, even with a
configuration backup!
  * Estimated largest history file after upgrade: 0.00 MB
  * Maximum RTM history file size: 1000 MB
If the largest history file size after upgrade is larger than the configured maximum history file
size, old history data may be immediat
ely purged after upgrade. If necessary, maximum history file size can be increased through system
admin setting.
Do you want to continue? (y/n)y
Select YES to delete old databases during conversion. Once deleted, they CANNOT be recovered!
Select NO to keep old databases.
Do you want to continue? (y/n)y
Database upgrade complete.
```

<!-- page 672 -->
**To configure SD-WAN monitoring:**

You can configure SD-WAN monitoring history using the following commands in the CLI.

- `rtm-max-monitor-by-days`: Sets the maximum real-time monitor (SD-WAN, traffic shaping, etc.) history by days (1-180).

- `rtm-max-monitor-by-size`: Sets a hard limit for the maximum real-time monitor (SD-WAN, traffic shaping, etc.) history by size in MB per device per and data type (10 - 200000).

- `rtm-temp-file-limit`: Set the real-time monitor temporary file limit by hours. A lower value will reduce disk usage, but may cause data loss (1 -120).

These commands are only available when SD-WAN monitoring history is enabled.

For example:

```
config system admin setting
  set sdwan-monitor-history enable
  set rtm-max-monitor-by-days <1-180>
  set rtm-max-monitor-by-size <10-200000>
  set rtm-temp-file-limit <1-120>
```

### When to enable SD-WAN history

SD-WAN monitoring history should be enabled when you need to view historical SD-WAN data from FortiGate devices beyond the default 10 minutes that is kept when the feature is disabled.

Because SD-WAN monitoring history can consume a large amount of disk storage when FortiManager receives data from many FortiGate devices, it should only be enabled when there is adequate disk resources available to support the feature. In FortiManager 7.2.2 and later, you can configure the monitoring history storage settings in the FortiManager CLI to reduce disk usage. See Monitoring history storage on page 671. In earlier versions of FortiManager it is recommended that you monitor your disk usage while the SD-WAN history feature is enabled.

Furthermore, it's important to take into account the tunnel limitation of the central management unit. In order to ensure smooth performance of the system and stable connections for all the devices being managed, we highly recommend disabling data-intensive monitoring features like SD-WAN historical monitoring. By applying an add-on license to the central management unit, you can expand its support for devices beyond the default management tunnel limit. It's worth noting, though, that even with this enhancement, simultaneous management of all live tunnels may not be completely seamless. While the SD-WAN historical monitoring feature is designed to effectively handle live tunnels, it can put a strain on system resources.

<!-- page 673 -->

If FortiManager is unable to process the data as it arrives due to the number of FortiGate devices, data that is held and unprocessed for more than two days will be dropped, and you may see gaps in the SD-WAN history.

In 6.4.8, 7.0.1 and earlier releases, FortiManager's SD-WAN API calls to FortiGate can consume a lot of memory when there are many FortiGate devices, causing FortiManager to enter conserve mode. If you encounter this issue in these versions it is recommended to disable SD-WAN History or to upgrade to a later version of FortiManager.

### FortiGuard cloud-assisted monitoring speed tests for SD-WAN

FortiManager devices with the *FortiGuard SD-WAN Underlay Bandwidth and Quality Monitoring Service* subscription have the ability to execute a speed test on-demand from the SD-WAN Monitor page. The speed test can be executed on interfaces that have the WAN role.

**To execute an SD-WAN speed test:**

**1.** Speed tests can be performed from the *SD-WAN Manager > Network > Monitor* or *Device Manager* *> Monitors > SD-WAN Monitor* page through one of the following methods: **a.** In *Table View*, select a device from the table and click *FortiGuard Speed Test > Execute Speed Test* in the toolbar.

**b.** In *Map View*, hover your mouse over the interface of a device, and click *Execute Speed Test*.

<!-- page 674 -->

**2.** For devices with a valid license and an interface configured with the WAN role, the *Execute Speed Test* option is displayed for the interface.

- If there is a valid route to the cloud server, you will get measured bandwidth when executing the speed test.

- If there is not a valid route to the cloud server, you will see an error message when executing the speed test.

- You can perform the speed test up to 10 times per day. Attempts to perform additional speed tests will present an error message.

- For devices without a valid license, or for devices with a valid license but without an interface configured to the WAN role, the *Execute Speed Test* option is not displayed. **3.** The results of the latest speed test are displayed on the *SD-WAN Monitor > Table View* page in the *Measured Bandwidth* column.

### QoS speed tests and traffic shaping for SD-WAN

The SD-WAN overlay template allows users to deploy quality of service (QoS) speed test configurations for use with traffic shaping.

When QoS speed tests are configured, administrators can add traffic shaping rules to the interface to prioritize certain classes of traffic (for example, web browsing) or reserve/limit bandwidth based on specific traffic types as a percentage of the total available bandwidth.

Running the speed test measures the available bandwidth between hub and spoke and updates the bandwidth result which allows for dynamic bandwidth measurements so that FortiGate can allocate the amount of bandwidth that can be prioritized for certain classes of traffic.

Speed tests can be set to run on-demand or based on a schedule.

<!-- page 675 -->

**QoS speed test vs. FortiGuard cloud-assisted speed test**

The QoS speed test uses the spoke device as the server for the speed test. This differs from the FortiGuard cloud-assisted speed-test service, which runs its tests against FortiGuard servers. For more information on SD-WAN cloud-assisted monitoring and speed tests, see FortiGuard cloud-assisted monitoring speed tests for SD-WAN on page 673.

**To configure QoS speed tests:**

**1.** Create or edit a SD-WAN Overlay Template. See Configuring an SD-WAN overlay template on page 680. **2.** Configure the template settings required for your environment. **3.** On step *Configure QoS Speed Test (4/6)*, click the *Enable QoS Speed Test* toggle. **4.** Select the *Speed Test Schedule* and *Shaping Profile* to apply for each overlay. **5.** Complete the SD-WAN Overlay Template wizard. **6.** Install the updated policies to applicable FortiGate devices. The speed test will automatically run according to its selected schedule.

**To run a QoS speed test on-demand:**

**1.** Go to *Device Manager > Monitors > SD-WAN Monitor*. **2.** Select a Hub device from the *Map View* or *Table View* to view the device information. The *Traffic Shaping* monitor widget is available on the Hub device page.

**3.** Under *IPsec VPN*, select one or more tunnels, and trigger the speed test using one of the following methods:

<!-- page 676 -->

**a.** Right-click on the selected tunnels and select *QoS Speed Test > Run Speed Test*.

**b.** Select *QoS Speed Test* in the toolbar and click *Run Speed Test*.

The speed test is run. **4.** Click *Show Results* to view the results in a table view.

<!-- page 677 -->
