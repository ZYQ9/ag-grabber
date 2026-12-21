---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Dashboard"
title: "Using dashboards of widgets and monitors"
pages: [206, 217]
---

# Using dashboards of widgets and monitors

<!-- page 206 -->

Dashboards of widgets and monitors can be added, edited, and removed:

- Adding dashboards of widgets and monitors on page 206

- Editing dashboards of widgets and monitors on page 208

- Using widgets on page 209

- Resetting all dashboards on page 211

- Viewing device dashboards in the Security Fabric on page 211

- Creating a fabric system and license dashboard on page 212

- Adding an Agentless VPN dashboard on page 214

- Adding a FortiTelemetry dashboard on page 215

## Adding dashboards of widgets and monitors

You can create dashboards of widgets and monitor tabs.

**To add a new dashboard:**

**1.** Under *Dashboard*, click the *+ Add Dashboard/monitor* button.

The *Add Dashboard/monitor* window opens.

<!-- page 207 -->

**2.** Add widgets to the dashboard: **a.** Enter a name for the dashboard of widgets. **b.** Set *Layout type* to *Widgets*. **c.** In the *Name* field, enter a name for the tab of widgets and click *OK*. The new dashboard opens.

**d.** Click *+ Add widget*. The *Add dashboard widget* pane is displayed. **e.** Select a widget. The *Edit dashboard* widget pane is displayed. **f.** Set the options, and click *OK*. The widget is added to the dashboard. **g.** Add additional widgets as needed. **h.** Click *Close*. The dashboard displays the tab of widgets. **3.** Add tabs of monitors to the dashboard: **a.** Leave the Name field blank. It will be automatically populated with the name of the selected monitor. **b.** Beside *+ Add widget*, click the dropdown arrow, and select *+ Add tab*. The *Add dashboard tab* pane is displayed. **c.** In the *Name* field, enter a name for the monitor tab. **d.** Set *Layout type* to *Monitor*, and click *Choose monitor*. The *Add monitor* pane is displayed.

<!-- page 208 -->

**e.** Set the options, and click *OK*. The monitor name is displayed with a *Settings* button. Click *Settings* to edit the settings. **f.** Click *OK*. The monitor tab is added to the dashboard. **4.** Select a tab of widgets and click *+ Add widget* to add more widgets. **5.** Click *+ Add tab* to add more monitor tabs.

## Editing dashboards of widgets and monitors

You can add widgets and monitor tabs to dashboards.

**To add more widgets to a dashboard tab:**

**1.** Go to *Dashboard* and select a dashboard in the tree menu. **2.** Select a tab of widgets. **3.** Click *+Add widget*. The *Add dashboard tab* pane opens. **4.** Select a widget. The *Edit dashboard widget* pane is displayed. **5.** Set the options, and click *OK*. The widget is added to the dashboard. **6.** Add additional widgets as needed. **7.** When done, click *Close*. The new widgets are displayed on the tab. **8.** (Optional) Click and drag the widget to the desired location in the dashboard.

**To add a new tab of widgets to a dashboard:**

**1.** Go to *Dashboard* and select a dashboard in the tree menu. **2.** In the banner, click *+Add tab*. The *Add dashboard tab* pane opens. **3.** In the *Name* field, enter a name for the tab of widgets. **4.** Set *Layout type* to *Widgets* and click *OK*. The new tab is displayed. **5.** Add widgets: **a.** Click *+ Add widget*. The *Add dashboard widget* pane is displayed. **b.** Select a widget. The *Edit dashboard widget* pane is displayed. **c.** Set the options, and click *OK*. The widget is added to the dashboard. **d.** Add additional widgets as needed. **e.** Click *Close*. The widgets are displayed on the new tab. **6.** (Optional) Click and drag the widget to the desired location in the dashboard.

**To add monitor tabs to a dashboard:**

**1.** Go to *Dashboard* and select a dashboard in the tree menu. **2.** Click *+ Add* tab. The *Add dashboard tab* pane is displayed. **3.** Add tabs of monitors to the dashboard: **4.** Set *Layout type* to *Monitor*, and click *Choose monitor*. The *Add monitor* pane is displayed. **5.** Select a monitor. The *Add <monitor name> as new tab* pane is displayed. **6.** Set the options, and click *OK*. The monitor name is displayed with a *Settings* button. **7.** Click *OK* to add the monitor tab to the dashboard.

<!-- page 209 -->

**To manage tabs on a dashboard:**

**1.** Go to *Dashboard* and select a dashboard in the tree menu. **2.** Beside *+ Add tab*, click the arrow and select *Manage tabs*. The *Manage tabs* pane displays the tab names for the dashboard. **3.** Beside a tab name, click *X* to delete the tab. **4.** Under the tab names, click *+* to add a new tab. **5.** Beside a tab name, click the *Settings* button to edit the tab settings: **a.** Change the layout between Widgets and Monitor. **b.** Edit the settings for the monitor. **c.** Click *OK* to save the settings. **6.** Click *OK* to save changes to the dashboard.

**To delete a dashboard:**

**1.** Click the *Actions* menu next to the dashboard and select *Delete Dashboard*.

**2.** Click *Delete Dashboard* . The *Confirm* dialog opens. **3.** *Click OK.*

You cannot delete the *Status* dashboard.

## Using widgets

You can temporarily expand a widget to a standalone monitor, change the view type, configure tables, and filter data.

**To expand a dashboard widget to a monitor:**

**1.** Hover over the widget and click *Expand to full screen*.

<!-- page 210 -->

Full screen mode is not supported in all widgets.

**2.** On the top-left, click the back arrow to return to the widget.

**To view the widget settings:**

**1.** Click the menu dropdown at the right side of the widget and select *Settings*.

**2.** Configure the widget settings and click *OK*.

The settings will vary depending on the widget.

**To configure a table in a monitor:**

**1.** Hover over the left side of the table header and click *Configure Table*.

**2.** Configure the table options:

| **Option** | **Description** |
|---|---|
| **Best Fit Columns** | Resizes all of the columns in a table to fit their content. |
| **Reset Table** | Resets the table to the default view. |
| **Export** | Export the table data to a CSV or JSON file. Only available for applicable tables. |
| **Select Columns** | Adds or removes columns from the view. |

**3.** Click *Apply*.

**To filter or configure a column in a table:**

**1.** Hover over a column heading, and click *Filter/Configure Column*.

**2.** Configure the column options.

| **Option** | **Description** |
|---|---|
| **Resize to Contents** | Resizes the column to fit the content. |
| **Group by this Column** | Groups the table rows by the contents in the selected column. |

<!-- page 211 -->

**3.** Click *Apply*. **4.** To filter a column, enter a value in the *Filter* field, and click *Apply*.

Filtering is not supported in all widgets.

See also Widgets in VDOM mode on page 203.

## Resetting all dashboards

You can use the GUI to reset all dashboards to the default settings.

Resetting all dashboards will delete any custom dashboards, monitors, and widgets.

**To reset all dashboards:**

**1.** Click the *Actions* menu next to *Add dashboard/monitor* and click *Reset all dashboards*.

**2.** In the *Confirmation* window, click *OK*.

## Viewing device dashboards in the Security Fabric

Use the device dropdown to view the dashboards in downstream Fabric devices. You can also create dedicated device dashboards or log in and configure Fabric devices.

To view the dashboards in Fabric devices, click the device dropdown at the left side of the page, and select a device from the list.

<!-- page 212 -->

The device dropdown is available in the *Status*, *Security*, *Network*, *Assets & Identities*, and *WiFi* dashboards. You can also enable the dropdown when you create a dashboard.

To log in to or configure a Fabric device, hover over the device name until the device dialog opens and then select *Login* or *Configure*.

## Creating a fabric system and license dashboard

Create a dashboard summary page to monitor all the Fabric devices in a single view. You can use this dashboard to monitor aspects of the devices such as system information, VPN and routing.

### Example

The following image is an example of a *Fabric System & License* dashboard to monitor the *System Information*, *Licenses*, and *Memory* usage for *Branch_Office_01* and *Branch_Office_02*.

<!-- page 213 -->

**To create a system dashboard:**

**1.** Click the *Add dashboard/monitor* button. The *Add dashboard/monitor* window opens. **2.** In the *Name* field, enter a name such as *Fabric System & Licenses*, select *Widgets*, and click *OK*.

The new dashboard appears under *Dashboard* in the tree menu. **3.** Add one or more widgets: **a.** In the banner, click *Add Widget*. The *Add dashboard widget* window opens. Use the *Search* field to search for a specific widget (for example, *License Status*, *System Information*, and *Memory Usage*). **b.** Click the *Add* button next to widget. The *Add Dashboard Widget* window opens. **c.** In the *Fabric member* area, select *Specify*, select a device in the Security Fabric, and click *OK*. The widget is added to the dashboard.

**d.** Repeat this step for all the devices you want to view in the dashboard.

<!-- page 214 -->

**4.** Click *Close*. **5.** (Optional) Arrange the widgets in the dashboard by Fabric device.

## Adding an Agentless VPN dashboard

The Agentless VPN monitor displays remote user logins and active connections. You can use the monitor to disconnect a specific connection. The monitor will notify you when VPN users have not enabled two-factor authentication.

**To view the Agentless VPN monitor in the GUI:**

**1.** Under *Dashboard*, click *+ (Add dashboard/monitor)*. **2.** Enter a name for the dashboard/monitor. **3.** Set *Layout type* to *Monitor*, and click *Choose monitor*. **4.** In the *Search* box, type *Agentless VPN* and press Enter. **5.** Click the *Agentless VPN* tile. The *Add Agentless VPN as new tab* pane is displayed. **6.** Complete the options and click *OK*. **7.** Click *OK*.

To filter or configure a column in the table, hover over the column heading and click the *Filter/Configure Column* button.

**To disconnect a user:**

**1.** Select a user in the table. **2.** In the table, right-click the user, and click *End Session*. The Confirm window opens. **3.** Click *OK*.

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

<!-- page 215 -->
## Adding a FortiTelemetry dashboard

This topic applies only to a FortiGate acting as a FortiTelemetry Controller with *FortiTelemetry* enabled on the *System > Feature Visibility* page. For a summary of FortiTelemetry-related tasks that you can do in FortiOS, see FortiTelemetry on page 143. See also *FortiTelemetry Administration Guide*.

Add FortiTelemetry monitors to view and monitor data collected by the agents and analyzed by FortiTelemetry Cloud. After FortiTelemetry Cloud analyzes the data, it returns to the FortiTelemetry Controller an application experience score and an application failure rate, which you can view in the FortiTelemetry monitor.

**To add a FortiTelemetry dashboard:**

**1.** Under *Dashboard*, click *+ (Add dashboard/monitor)*. The *Add dashboard/monitor* window opens. **2.** Enter a name for the dashboard/monitor. **3.** Beside *Layout type*, select *Monitor*, and click *Choose monitor*. The *Add monitor* pane opens. **4.** In the *Search* box, enter *FortiTelemetry* and press Enter. **5.** Click *+ (Add)* next to *FortiTelemetry*. The *Add FortiTelemetry as new tab* pane opens. **6.** Set the following options, and click *OK* to add the monitor:

| **FortiGate** | Select the FortiGate acting as the FortiTelemetry Controller. |
|---|---|
| **Source** | Select one of the following sources: • Application • Agent • Source interface • Destination interface • Profile • Policy |
| **Time period** | Select a time range for the data: • 1 hour • 24 hours • 7 days |
| **Sort by** | Select how to sort the monitored data. |

**7.** Click *OK* to close the *Add dashboard/monitor* window.

**To view FortiTelemetry data:**

**1.** Under *Dashboard*, click the *FortiTelemetry* monitor that you added. **2.** Click the gear icon to customize what columns display:

<!-- page 216 -->

**3.** Hover over the *Experience Score* rating to view the experience score for each application:

**4.** Select the application row in the table to display a *Drill Down* button, and click *Drill Down* to view details about the agent on the *Agent* tab:

<!-- page 217 -->

**5.** You can continue drilling down to additional details. For example, select the agent to display a *Drill Down* button, and click *Drill Down* to view details about the destination interface on the *Destination Interface* tab, and so on.
