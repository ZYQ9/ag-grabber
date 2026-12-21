---
product: "FortiAnalyzer"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/96349350-e847-11f1-831c-8acd96f18539/FortiAnalyzer-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/8.0.3/administration-guide"
chapter: "FortiView"
title: "FortiView"
pages: [115, 138]
---

# FortiView

<!-- page 115 -->

*FortiView* is a comprehensive monitoring system for your network that integrates real-time and historical data into a single view. It can log and monitor threats to networks, filter data on multiple levels, keep track of administrative activity, and more.

*FortiView* allows you to use multiple filters in the consoles, enabling you to narrow your view to a specific time, by user ID or local IP address, by application, and others. You can use it to investigate traffic activity such as user uploads/downloads or videos watched on YouTube on a network-wide user group or on an individual-user level.

In *FortiView* dashboards, you can view summaries of log data such as top threats to your network, top sources of network traffic, and top destinations of network traffic.

Depending on which dashboard you are viewing, information can be viewed in different formats: table, bubble, map, or tile. Alternative chart types are available in each widget's *Settings* menu.

For each summary, you can drill down to see more details.

FortiGate, FortiCarrier, and FortiClient EMS devices support *FortiView*.

Some dashboards require that specific log types are enabled before they can be used. When an ADOM does not include any logs of the required type, the dashboard appears in gray and includes an information icon that indicates what logs must be enabled before the dashboard can be used.

The FortiView module, which includes the *FortiView* pane, can be disabled to improve performance in high capacity environments. For more information, see Enabling and disabling FortiView on page 159

## How ADOMs affect FortiView

When ADOMs are enabled, each ADOM has its own data analysis in *FortiView*.

Fabric ADOMs will show data analysis from all eligible devices in the Security Fabric.

## Logs used for FortiView

*FortiView* displays data from *Analytics* logs. Data from *Archive* logs is not displayed in *FortiView*. For more information, see Analytics and Archive logs on page 52.

## FortiView dashboards

Many dashboards display a historical chart in a table format to show changes over the selected time period.

<!-- page 116 -->

If you sort by a different column, the chart shows the history of the sorted column. For example, if you sort by *Sessions Blocked/Allowed*, the chart shows the history of blocked and allowed sessions. If you sort by *Bytes* *Sent/Received*, the chart shows the history of bytes sent and received.

When you drill down to view a line item, the historical chart show changes for that line item.

### FortiView dashboards for FortiGate and FortiCarrier devices

| **Category** | **View** | **Description** |
|---|---|---|
| **Threats** | Top Threats | Lists the top threats to your network. The following incidents are considered threats: • Risk applications detected by application control. • Intrusion incidents detected by IPS. • Malicious web sites detected by web filtering. • Malware/botnets detected by antivirus. |

| Threat Map | Displays a map of the world that shows the top traffic destinations starting at the country of origin. Threats are displayed when the threat score is greater than zero and either the source or destination IP is a public IP address. The *Threat Window* below the map, shows the threat, source, destination, severity, and time. The color gradient of the lines indicate the traffic risk. A yellow line indicates a high risk and a red line indicates a critical risk. This view can be filtered by device, time, source, and destination. See also Viewing the threat map on page 120. |
|---|---|
| Indicator of Compromise | Displays end users with suspicious web use compromises, including end users’ IP addresses, overall threat rating, and number of threats. To use this feature: **1.** UTM logs of the connected FortiGate devices must be enabled. **2.** The FortiAnalyzer must subscribe to FortiGuard to keep its threat database up-to-date. |
| FortiSandbox Detection | Displays a summary of FortiSandbox related detections. The following information is displayed: Filename, End User and/or IP, Destination IP, Analysis (Clean, Suspicious or Malicious rating), Action (Passthrough, Blocked, etc.), and Service (HTTP, FTP, SMTP, etc.). Select an entry to view additional information in the drilldown menu. Clicking a FortiSandbox action listed in the *Process Flow* displays details about that action, including the *Overview*, *Indicators*, *Behavior Chronology Chart*, *Tree View*, and more. Information included in the *Details* and *Tree View* tab is only available with FortiSandbox 3.1.0 and above. |

<!-- page 117 -->

| **Category** | **View** | **Description** |
|---|---|---|
| **Traffic** | Top Sources | Displays the highest network traffic by source IP address and interface, device, threat score (blocked and allowed), sessions (blocked and allowed), and bytes (sent and received). |

| Top Source Addresses | Displays the top source addresses by source object, interface, device, threat score (blocked and allowed), sessions (blocked and allowed), and bytes (sent and received). |
|---|---|
| Top Destinations | Displays the highest network traffic by destination IP addresses, the applications used to access the destination, sessions, and bytes. If available, click the icon beside the IP address to see its WHOIS information. |
| Top Destination Addresses | Displays the top destination addresses by destination objects, applications, sessions, and bytes. If available, click the icon beside the IP address to see its WHOIS information. |
| Top Country/Region | Displays the highest network traffic by country in terms of traffic sessions, including the destination, threat score, sessions, and bytes. |
| Policy Hits | Lists the policy sessions by policy, device name, VDOM, number of hits, bytes, and last used time and date. |
| DNS Logs | Summarizes the DNS activity on the network. Double click an entry to drill down to the specific details about that domain. |
| ZTNA Servers | ZTNA servers by bytes. |

| **Shadow IT** | Top Cloud Applications | Displays the top cloud applications used on the network. When viewing information about an application, FortiAnalyzer will first check the Shadow IT database, and if no results are found, it will use the metadata. |
|---|---|---|

| Top Cloud Users | Displays the top cloud users on the network. |
|---|---|

| **Applications &** **Websites** | Top Applications | Displays the top applications used on the network including the application name, category, risk level, and sessions blocked and allowed. Bytes sent and received can also be enabled through the widget settings. Top Applications can be viewed as a stackbar, bar, table, or bubble chart. For a usage example, see Finding application and user information on page 137. |
|---|---|---|

| Top Website Domains | Displays the top allowed and blocked website domains on the network. |
|---|---|
| Top Website Categories | Displays the top website categories. |

<!-- page 118 -->

| **Category** | **View** | **Description** |
|---|---|---|
|  | Top Browsing Users | Displays the top web-browsing users, including source, group, number of sites visited, browsing time, and number of bytes sent and received. |
| **VPN** | SSL & Dialup IPsec | Displays the users who are accessing the network by using the following types of security over a virtual private network (VPN) tunnel: secure socket layers (SSL) and Internet protocol security (IPsec). You can view VPN traffic for a specific user from the top view and drilldown views. In the top view, double-click a user to view the VPN traffic for the specific user. In the drilldown view, click an entry from the table to display the traffic logs that match the VPN user and the destination. |

| Site-to-Site IPsec | Displays the names of VPN tunnels with Internet protocol security (IPsec) that are accessing the network. |
|---|---|

| **System** | Admin Logins | Displays the users who logged into the managed device. |
|---|---|---|

| System Events | Displays events on the managed device. |
|---|---|
| Resource Usage | Displays device CPU, memory, logging, and other performance information for the managed device. Resource Usage includes two widgets: *Resource Usage Average* and *Resource Usage Peak*. |
| Failed Authentication Attempts | Displays the IP addresses of the users who failed to log into the managed device. |

## Using FortiView

When ADOMs are enabled, *FortiView* displays information for each ADOM. Please ensure you are in the correct ADOM. See Switching between ADOMs on page 40.

- Viewing FortiView dashboards on page 119

- Filtering FortiView on page 121

- Creating custom views for FortiView on page 122

- Viewing related logs on page 124

- Exporting filtered summaries on page 124

- Monitoring resource usage of devices on page 125

- Long-lived session handling on page 125

<!-- page 119 -->

### Viewing FortiView dashboards

When viewing FortiView dashboards, use the controls in the toolbar to select a device, specify a time period, refresh the view, and switch to full-screen mode.

Many widgets on FortiView dashboards let you drill down to view more details. To drill down to view more details, click, double-click, or right-click an element to view details about different dimensions in different tabs. You can continue to drill down by double-clicking an entry. Click the close icon in the widget's toolbar to return to the previous view.

Many FortiView widgets support multiple chart types such as table view, bubble view, map view, tile view, etc.

- In widgets that support multiple views, select the settings icon in the top-right corner of the widget to choose another view.

- If sorting is available, there is a *Sort By* dropdown list in the top-left.

- Some widgets have a *Show* dropdown list in the bottom-right for you to select how many items to display.

- To sort by a column in table view, click the column title.

- To view more information in graphical views such as bubble, map, or user view, hover the mouse over a graphical element.

Some dashboards require that specific log types are enabled before they can be used. When an ADOM does not include the log type(s) required, the dashboard appears in gray and includes an information icon that indicates what logs must be enabled.

<!-- page 120 -->

### Viewing the threat map

You can view an animated world map that displays threats from unified threat management logs. By default, threats are displayed from all devices in real-time.

The threat map can also be filtered according to your needs. From the toolbar, you can filter threats in the threat map by devices and timeframe. At the top right of the widget, click *menu icon > Settings* to filter by the threats' source and destination.

When filtering a specific timeframe, the threat map will display in replay mode. In this mode, you can use the play/pause button to watch a replay of the threat map in the selected timeframe. You can adjust the speed of the replay by increasing or decreasing the *Replay rate*. All threats will appear in the overlay threat window as they occur on the map.

You must specify the longitude and latitude of the device to enable threats for the device to display in the threat map. You can edit the device settings to identify the geographical location of the device in *Device Manager*. For more information, see Editing device information on page 108

**To view the threat map in realtime:**

**1.** Go to *FortiView > Threats > Threat Map*. **2.** In the timeframe filter, select *Realtime*. You can also filter devices from the toolbar. To filter the *Source* and *Destination* of the threats, click *menu* *icon > Settings*. **3.** In the map, view the geographic location of the threats. Threats are displayed when the threat level is greater than zero.

- A white line indicates a low threat.

- A yellow line indicates a high threat.

- A red line indicates a critical threat. **4.** In the *Threat Window*, view the *Time*, *Threat*, *Severity(Score)*, *Source*, and *Destination* for each threat.

<!-- page 121 -->

**To view the threat map in replay mode:**

**1.** Go to *FortiView > Threats > Threat Map*. **2.** In the timeframe filter, select the timeframe to replay in the threat map. You can also filter devices from the toolbar. To filter the *Source* and *Destination* of the threats, click *menu* *icon > Settings*. Once the replay is loaded, it will begin playing automatically. **3.** In the map, view the geographic location of the threats. Threats are displayed when the threat level is greater than zero.

- A white line indicates a low threat.

- A yellow line indicates a high threat.

- A red line indicates a critical threat. **4.** To adjust the *Replay rate*, click the minus (-) or plus (+). All threats will appear in the overlay threat window as they appear on the map. **5.** In the *Threat Window*, view the *Time*, *Threat*, *Severity(Score)*, *Source*, and *Destination* for each threat. **6.** To pause the replay, click the pause button. **7.** To resume the replay, click the play button. The ring around the play/pause button indicates the progress of the replay.

### Filtering FortiView

Filter *FortiView* widgets using the *Add Filter* box in the toolbar or by right-clicking an entry and selecting a context-sensitive filter. You can also filter by specific devices or log groups and by time.

The following settings are saved per user after navigating to different panes, refreshing, or logging out:

<!-- page 122 -->

- devices

- time period

- widget settings, such as chart type, table mode, and top X settings

- widget configuration, such as added/hidden widgets, size, and layout

Once you return to *FortiView*, the above filters will still be applied. Other filters, such as those set using *Add* *Filter* or using the context menu, will reset after visiting another pane, refreshing the browser, or logging out.

**To filter FortiView widgets using filters in the toolbar:**

**1.** Specify filters in the *Add Filter* box.

- Filter Mode: In the selected summary view, click *Add Filter* and select a filter from the dropdown list, then type a value. Click NOT to negate the filter value. You can add multiple filters and connect them with “and” or “or”.

- Text Search: Click the *Switch to Text Search* icon at the right end of the *Add Filter* box. In Text Search mode, enter the search criteria (log field names and values). Click the *Switch to Filter Mode* icon to go back to Filter Mode. **2.** In the *Device* list, select a device. **3.** In the *Time* list, select a time period.

UUID logging must be enabled in FortiGate/FortiOS to filter traffic by object name, including `Source Object` and `Destination Object`. See the FortiGate/FortiOS Administration Guide for more information about UUID logging.

**To filter FortiView widgets using the right-click menu:**

In the selected view, right-click an entry and select a filter criterion (*Search <filter value>*).

Depending on the column in which your mouse is placed when you right-click, *FortiView* uses the column value as the filter criteria. This context-sensitive filter is only available for certain columns.

### Creating custom views for FortiView

Use *FortiView > Custom Views* to save the widgets, filter settings, device selection, and the time period for a FortiView dashboard.

You can also create custom views directly from a FortiView dashboard after setting the device and time period filters.

**To create a custom view from FortiView > Custom Views:**

**1.** Go to *FortiView*. **2.** In the sidebar, click the menu icon for *Custom View*, and select *Create New*. The *New Custom View* dialog displays.

<!-- page 123 -->

**3.** Configure the following options:

| **Option** | **Description** |
|---|---|
| **Name** | Enter a name for the custom view. |
| **Create from** | Select one of the following: • *Blank*: Create the custom view from a blank template with no pre- selected widgets. • *Subtype*: Select the subtype for the blank custom view. The device dropdown in the view will display devices according to the subtype. • *From Template*: Create the custom view from an existing dashboard. Select the existing view from the dropdown. |

**4.** Click *OK*. The custom view is now available under *FortiView > Custom Views > <name>*. The *Subtype* or *From* *Template* selection is appended to the end of the custom view *Name*.

**5.** To add widgets for the dashboard, click *Add Widget*. **6.** To resize or remove widgets, select *Resize* or *Remove* from the menu icon for that widget. You can also change the *Settings* for each widget, as needed. **7.** To move widgets, drag and drop them on the dashboard. **8.** To save the custom view, click *Save Changes*.

**To create a custom view from a FortiView dashboard:**

**1.** Go to *FortiView > <dashboard>*. In this example, the admin goes to *FortiView > Threats > Indicator of Compromise*. **2.** In the toolbar, configure the device, time period, and filters.

<!-- page 124 -->

**3.** In the toolbar, click *Create Custom View*. The *New Custom View* pane displays.

**4.** In the *Name* field, enter a name for the custom view. The *Device* and *Time Period* display. **5.** For the *Privacy* field, toggle to *Public* or *Private* according to your need. **6.** Click *OK*. The custom view is now available under *FortiView > Custom Views > <name>*. You cannot add or remove widgets from custom views created with this method.

**To edit, rename, or delete a custom view:**

**1.** Go to *FortiView > Custom Views*. **2.** Click the menu icon next to the custom view to edit, rename, or delete. **3.** Select *Edit*, *Rename*, or *Delete*. You can only Edit custom views that have been created via FortiView > Custom Views. See To create a custom view from FortiView > Custom Views: on page 122.

### Viewing related logs

You can view the related logs for a FortiView summary in *Log View*. When you view related logs, the same filters that you applied to the *FortiView* summary are applied to the log messages.

To view related logs for a *FortiView* summary, right-click the entry and select *View Related Logs*.

### Exporting filtered summaries

You can export filtered *FortiView* summaries or from any level of drilldown to PDF and report charts. Filtered summaries are always exported in table format.

**To export a filtered summary:**

**1.** In the filtered summary view or its drilldown, select the *tools* icon in the top-right corner of the widget and choose *Export to PDF* or *Export to Report Chart*. **2.** In the dialog box, review and configure settings:

- Specify a file name for the exported file.

- In the *Top* field, specify the number of entries to export.

<!-- page 125 -->

- If you are in a drilldown view, the tab you are in is selected by default. You can select more tabs. If you are exporting to report charts, the export creates one chart for each tab. **3.** Click *OK*.

Charts are saved in the *Chart Library*. You can use them in the same way you use other charts.

Only log field filters are exported. Device and time period filters are not exported.

### Monitoring resource usage of devices

You can monitor how much FortiAnalyzer system resources (e.g., CPU, memory, and disk space) each device uses. When ADOMs are enabled, this information is displayed per ADOM. In a specific ADOM, you can view the resource usage information of all the devices under the ADOM.

Go to *FortiView > System > Resource Usage* to monitor resource usage for devices.

### Long-lived session handling

Because traffic logs are only sent at the end of a session, long-lived sessions can be unintentionally excluded when narrowing searches in FortiView. To account for this, interim traffic logs can be enabled through FortiOS, allowing FortiView to show the trend of session history rather than one large volume once the session is closed.

For a long-lived session with a duration greater than two minutes, interim traffic logs are generated with the *Log* *ID* of *20*.

- For interim traffic logs, the *sentdelta* and *rcvddelta* fields are filled in with an increment of bytes which are sent/received after the start of the session or previous interim traffic log.

- Interim traffic logs are not counted in *Sessions*, but the *sentdelta* and *recvddelta* in related traffic logs will be added when calculating the sent and received bytes.

When a long-lived session ends, a traffic log with a *Log ID* of *13* is sent which indicates the session is closed.

<!-- page 126 -->

When enabled, interim logs must be handled specially for *Reports* and *Alerts* to avoid multiple counting.

## Viewing Indicators of Compromise

Indicators of Compromise service (IOC) is a licensed feature.

When using *Indicator of Compromise*, it is recommended to turn on the UTM web filter of FortiGate devices and subscribe your FortiAnalyzer unit to FortiGuard to keep its local threat database synchronized with the FortiGuard threat database. See Subscribing FortiAnalyzer to FortiGuard on page 606.

The IOC service downloads the threat database from FortiGuard and detects suspicious events and potentially compromised network traffic using sophisticated algorithms. For more information about how FortiGuard collects indicators of compromise, see the FortiGuard website.

Depending on the log type, FortiAnalyzer identifies possible compromised hosts by checking the threat database against the log's IP address, domain, and URL. The following table displays which data in the logs are checked against the threat database:

| **Log type** | **Data** |
|---|---|
| Attack logs | URLs, Domains, and IP addresses |
| DNS | IP addresses |
| Email filter logs | URLs, Domains, and IP addresses |
| **Log type** | **Data** |
| Event logs | Threat type |
| Traffic logs | IP addresses |
| Web Filter | URLs, Domains, and IP addresses |

<!-- page 127 -->

The results for each affected end user is displayed in *Indicator of Compromise*. You can drill down from table to review the details of the affected host, including the detect pattern and detect method for each indicator of compromise. You can also drill down further from these detections to review the logs where the matches were initially found in FortiAnalyzer. See Working with IOC information on page 127.

*Indicator of Compromise* can be configured to rescan logs at regular intervals using new definitions from FortiGuard. Email filter logs from FortiMail devices are also supported by IOC, and can be rescanned when enabled in the *Indicator of Compromise* rescan settings. See Managing an IOC rescan policy on page 131.

### Understanding IOC entries

When a log entry is received and inserted into the SQL database, the log entry is scanned and compared to the blocklist and suspicious list in the IOC threat database that is downloaded from FortiGuard.

If a match is found in the blocklist, FortiAnalyzer displays the endpoint in *Indicator of Compromise* with a *Verdict* of *Infected*.

If a match is found in the suspicious list, FortiAnalyzer flags the endpoint for further analysis.

When an endpoint is displayed in *Indicator of Compromise*, all the suspicious logs which contributed are listed.

When the database is rebuilt, all log entries are reinserted and rescanned.

### Working with IOC information

Go to *FortiView > Threats > Indicator of Compromise*.

Click the *Settings* icon to change the following:

| **Chart Type** | Select one of the following: *table* (default), *users IOC*, or *bubble*. |
|---|---|
| **Show Top** | Select the number of results to display. Different options are available according to the *Chart Type*. |
| **Show Acknowledged** | Include acknowledged sources in the results. Disabled by default. |
| **Only Show Rescan** | Only display results from rescan tasks. Disabled by default. |

For information about rescan settings, see Managing an IOC rescan policy on page 131

You can set the devices, time period, and filters for the dashboard. If there are regularly used filters, you can create a custom view. See Creating custom views for FortiView on page 122

<!-- page 128 -->

**Using Indicator of Compromise when Chart Type = table:**

This chart type displays IOC line items in a table view. The total number of sources with indicators for compromise is displayed above the table. Click the export icon to export the table information into a PDF or report chart.

There is a record for each source, and the *# of Threats* column displays the number of unique threat names associated with that end user. To filter the table, click *+* to add a filter such as device ID, log type, or security action.

The following columns are available:

| **Source (User/IP)** | The endpoint/end user that with indicator(s) of compromise. |
|---|---|
| **Last Detected** | The last time a threat was detected on the end user. A rescan icon indicates that threats found also include results from an IOC rescan task. |
| **Host Name** | The host name of the end user. |
| **OS** | The OS used by the end user. |
| **Log Types** | The log types that identified the threats. This could be traffic, web filter, DNS, or email filter log types. |
| **Security Actions** | The actions taken against the threats, such as block, timeout, or close. |
| **Verdict** | When threats are identified using the blocklist, the verdict is `Infected`. |
| **# of Threats** | The number of unique threats associated with the end user. You can drill down by double-clicking the record to view the different threats in the *Blocklist* and *Suspicious* table views. In those views, you will also be able to drill down further to the different logs where matches were found to the threat database. |
| **Acknowledge** | Indicates if the potential compromise has been acknowledged by the user. To add an acknowledgment comment, click *ACK* and submit desired remark. |
| **Device Name** | The related logging device. |

<!-- page 129 -->

To drill down and view threat details for a particular endpoint, right-click a row and select *Blocklist* or *Suspicious*. Alternatively, double-click a row to open the *Blocklist*. You can toggle between *Blocklist* and *Suspicious* from this view.

The *Blocklist* and *Suspicious* table views list all unique threats detected for the end user. A summary of the end user is provided above the table.

The following columns are available:

| **Detect Patterns** | The IP, URL, or domain that was matched to the blocklist or suspicious list in the threat database. When FortiAnalyzer has a valid license for the FortiTIP service, click this hyperlink to open the FortiTIP instance with the related threat intel. This includes the indicator, risk score, FortiGuard live rating, related kill chain, and more. For more information, see FortiTIP service integration on page 396. |
|---|---|
| **Threat Type** | The threat type as defined in FortiGuard. Click for a brief description. |
| **Threat Name** | The threat name as defined in FortiGuard. Click for a brief description. |
| **Category** | The category for the threat. |
| **Detect Method** | The method for detecting the compromise. In the example above, it is "`infected-ip`", which means an IP in the logs matches a blocklist IP in the threat database. Threats can also be detected through infected URLs and domains identified on the threat database. |
| **# of Events** | The number of events matching this detect pattern that have been flagged for the end user. There is a separate log for each event. You can double- click the row to find more information about the logs. |
| **Log Type** | The log type(s) where the potential compromise was detected. |
| **Security Actions** | The action that has been taken against the detection, such as blocked or timeout. Click for more details, including the Device ID and VDOM. |
| **Scan Time** | When the user was last scanned for IOC. |

<!-- page 130 -->

Double-click a record in the table to open *Log View* filtered to display the related events. For example, double-clicking a record in the *Blocklist* table will display *Log View* filtered by the `bl_pattern_id` and the `srcip`.

In the *Log View*, you can double-click a record in the table to open the log details. Note that you have not left *FortiView*, so you can click the breadcrumbs at the top of the pane to navigate back to the *Blocklist* or *Indicator* *of Compromise* views. See below.

**Using Indicator of Compromise when Chart Type = users IOC:**

This chart type includes two panes: a rotating list of users and a map of incidents.

<!-- page 131 -->

The rotating list of users automatically rotates through indicators of compromise. This includes the endpoint information and the number of unique threat names associated with that end user. You can pause autoplay or click > or < to manually move to another user.

**Using Indicator of Compromise when Chart Type = bubble:**

In the *Sort By* dropdown, select which top IOC to display in the bubble chart: by verdict or by number of threats. Mouse-over a bubble to display the following information:

- *Source*

- *Last Detected*

- *Host Name*

- *OS*

- *Log Types*

- *Security Actions*

- *Verdict*

- *# of Threats*

- *Achnowledge*

- *Device Name*

- *Device ID*

Double-click a bubble to drill down to the *Blocklist* view for the related end user.

### Managing an IOC rescan policy

*Indicator of Compromise* can be configured to scan previous entries on regular intervals or when a new package is received from FortiGuard so that FortiAnalyzer performs a rescan using the latest available definitions.

<!-- page 132 -->

Requirements for managing an IOC rescan policy:

- This feature requires a valid Indicators of Compromise (IOC) service license. The rescan options are not available in the GUI or CLI without a license.

- The administrator must have *Read-Write* privileges for *System Settings* in order to configure global IOC rescan settings.

When IOC rescan is performed, the *Ioc_Rescan* tag is added to rescanned logs. Alert handlers that include the *Ioc_Rescan* tag in their rules will process rescanned logs and generate new alerts tagged with *Ioc_Rescan*. Real-time logs matching these alert handler rules continue to generate alerts without the *Ioc_Rescan* tag.

By default, the following alert handlers include the *Ioc_Rescan* tag:

- Default-Compromised Host-Detection-IOC-By-Endpoint

- Default-Compromised Host-Detection-IOC-By-Threat

- Default-FFW-Compromised Host-Detection-IOC-By-Endpoint

- Default-FFW-Compromised Host-Detection-IOC-By-Threat

- Default-FML-Compromised Host-Detection-IOC-By-Threat

**To configure rescan settings and check rescan results:**

**1.** Go to *FortiView > Threats > Indicator of Compromise*. **2.** Click the *Rescan Task* icon above the table view. The *Indicator of Compromise Rescan* pane displays.

**3.** Configure the *Indicator of Compromise Rescan Global Settings*. **a.** Toggle *Enable Global Indicator of Compromise Rescan* to *On*. **b.** Set the running time to a specific hour of the day, or select *package update* to perform a rescan when a package update is received. **4.** Configure the *Indicator of Compromise Rescan Current ADOM Settings*. **a.** Toggle *Enable Current ADOM Indicator of Compromise Rescan* to *On*. **b.** Select the log types to be scanned (*DNS*, *Web Filter logs*, *Traffic logs*, or *Email filter logs*). **c.** Set the number of previous days' logs to be scanned.

<!-- page 133 -->

By default, DNS, web filter, and traffic logs are enabled, and the scan will cover the last 14 days. The maximum recommended number of scan days is calculated based on historical scan speeds, or 30 days if no previous scans have been done. **5.** Rescan jobs are shown in the *Rescan tasks* table, which includes the following columns:

| **Start Time** | The task's start time. |
|---|---|
| **Status** | The status of the task (complete, running, etc.). Running tasks can be canceled by clicking the cancel icon in the *Status* column. |
| **Percentage** | Task progress as a percentage. |
| **End Time** | The task's end time. |
| **Threat Count** | Configure the parameters for the selected action. |
| **Log Count** | The total number of logs with threats. |
| **Package Update Time** | The IOC package update time. |
| **Blocklist Count** | A count of the newly detected threats added to the blocklist. |

**6.** Select a non-zero threat count number in the table to drilldown to view specific task details, including the *Detect Pattern*, *Threat Type*, *Threat Name*, *# of Events*, and *Endpoint*.

In *FortiView > Threats > Indicator of Compromise*, a rescan icon is displayed in the *Last Detected* column if threats are found during a rescan. To view only those hosts that had threats found during a rescan, go to the *Settings* and enable *Only Show Rescan*. For FortiMail email filter rescans, the endpoint which visited an allowed URL will be marked as compromised if the URL is blocklisted in the latest URL blocklist. The compromised hosts are the users' email addresses which can be found in the *To* field of the log.

<!-- page 134 -->

### Indicators of Compromise

Indicators of Compromise (IOC) detects compromised client hosts (endpoints) by comparing the IP, domain, and URL visited against the TIDB package, downloaded daily from FortiGuard. Compromised hosts are listed in *FortiView* in a table or map style, and drilling down on a compromised endpoint displays the details of detected threats.

- The TIDB package contains a blocklist which is made up of IPs, domains and URLs, and a suspicious URL list (*also called Crowdsource URLs*). Only suspicious URLs have a score rating in the TIDB package. Once a URL is included in the blocklist, the suspicious score rating is no longer performed.

- Once a new TIDB package has been downloaded by FortiAnalyzer, the previous package becomes obsolete.

- The *blocklist statistics by endpoint* are updated in near realtime (ASAP), and *suspicious rating statistics by* *endpoint* are updated on a half-hour schedule.

- The IOC inspection is performed on a daily cycle because the updated FortiGuard TIDB package is received daily. At the end of the day, the IOC endpoint summary is fixed and will not receive additional changes, and a new summary will be created for the next day.

- Web Filter, DNS, and traffic logs from FortiGate, and email filter logs from FortiMail are inspected.

- The IOC module requires a license. Without a license, only demo TIDB packages are loaded into the FortiAnalyzer image, and no updated package from FortiGuard is used in the IOC function.

- When a threat is detected, FortiAnalyzer sends a notification to the FortiGate via REST API. The FortiGate can be configured to take automatic action against detected threats.

- IOC threat detection can be performed in both *realtime* and *rescan* mode. Realtime detection monitors new incoming logs, whereas rescan mode checks historical logs against the new blocklist once an updated TIDB package is available. Rescan mode does not check historical logs against the suspicious list. Realtime detection is always enabled, and IOC rescan can be enabled or disabled.

### Understanding suspicious list detection

The suspicious list is crowdsourced each day by FortiGuard AI from millions of global endpoint devices. The list is comprised of IPs, URLs, and domains that have a low reputation, usually because they are questionable websites.

The TIDB package includes threat ranking scores which FortiAnalyzer normalizes using its internal logic. When an endpoint visits a site that matches one included in the suspicious list, the score is deposited into the “reputation account” for that endpoint. The total normalized score is then used to determine a verdict for the endpoint. The higher the score, the higher the confidence. When a new TIDB package becomes available, the process to determine a verdict begins again. FortiAnalyzer processes logs for all monitored endpoints against the new TIDB and will determine a verdict for each endpoint based on their new normalized score.

Endpoints that visit suspicious sites on an infrequent basis are at a low risk for compromise and are not included in the *Indicator of Compromise* watch list. The FortiAnalyzer IOC engine continues to monitor these endpoints until it has enough confidence to produce a verdict, at which point they are given the verdict *Low Suspicious* and are added to the watch list. Endpoints that regularly visit suspicious sites are at a higher risk for infection or may already be infected with zero-day malware. These endpoints are assigned a verdict and are added to the *Indicator of Compromise* watch list.

**Suspicious verdicts include:**

<!-- page 135 -->

- High suspicious (high confidence)

- Medium suspicious (medium confidence)

- Low suspicious (low confidence)

In the example below, an endpoint visits multiple sites included in the suspicious list, and as a result, has its verdict changed from *Low suspicious* to *Medium suspicious*. The data included in this example is purely hypothetical for the purpose of illustration.

| **Activity time** **stamp** | **Suspicious site** **visited by** **endpoint** | **Ranking of** **suspicious site** | **Suspicious score** **of endpoint** | **FortiAnalyzer** **IOC verdict** |
|---|---|---|---|---|
| Time stamp 1 | suspicious-url-1 | 60 | 60 | Low suspicious |
| Time stamp 2 | suspicious-ip-2 | 100 | 160 | Low suspicious |
| Time stamp 3 | suspicious-domain- 3 | 40 | 200 | Medium suspicious |

The specific algorithm used for the decision to change the verdict of an endpoint is internal to FortiAnalyzer.

### Viewing IOC licenses and TIDB package downloads

**To check the license downloaded from FortiGuard in the CLI:**

```
diagnose fmupdate dbcontract
FL-1KE3R16000271 [SERIAL_NO]
  AccountID:
  Industry:
  Company:
  Contract:
             1
        PBDS-1-99-20250104
  Contract Raw Data:
        Contract=PBDS-1-99-20250104:0:1:1:0
```

In the output, *PBDS* is the IOC license.

**To check the IOC package in the CLI:**

```
diagnose fmupdate fds-getobject
FAZ object version information
ObjectId
                        Description
                                                Version
                                                               Size
                                                                       Created Date Time
--------------------------------------------------------------------------------------------------
-
...
00001000TIDB00100
                        ThreatIntel DB
                                                00000.01052
                                                               34 MB
                                                                       19/04/14 20:10
ext_desc:ThreatIntel DB
00001000TIDB00100
                        ThreatIntel DB
                                                00000.01053
                                                               37 MB
                                                                       19/04/16 04:13 <latest>
ext_desc:ThreatIntel DB
...
```

<!-- page 136 -->
FortiAnalyzer periodically syncs its own IOC TIDB files to the version of IOC package downloaded by *fmupdate*. This is performed on a one hour schedule.

**To check the license and TIDB version used by FortiAnalyzer in the CLI:**

```
diagnose test application sqllogd 204 stats
License of post breach detection installed.
License expiration : 2025-Jan-04
TIDB version : 00000.01017-1902242107
TIDB load time : 2019-02-24 14:11:2
```

### Configuring FortiGate to FortiAnalyzer REST API authentication

FortiGate to FortiAnalyzer REST API authentication allows the FortiAnalyzer to send IOC alerts and trigger configured automation rules, if configured.

**To configure REST API authentication:**

**1.** Go to the *Device Manager* in the FortiAnalyzer. **2.** Edit the FortiGate device to set the FortiGate super admin username and password. This is the only way to configure REST API authentication prior to 6.2.

Alternatively, when configuring logging to FortiAnalyzer on FortiGate, you can go to *Security Fabric* > *Settings* and enable *Allow access to FortiGate REST API* and *Trust FortiAnalyzer by serial number*.

### Throttling IOC alerts

To avoid flooding FortiGate with event alerts, you can configure a throttle which allows only one alert to be sent within a set period of time for the same endpoint. The default time period is one day (1440 minutes).

**To set an IOC alert throttle in the CLI:**

```
config system log ioc
(ioc)# set
 notification
                          Disable/Enable Ioc notification.
 notification-throttle
                          Minute value for throttling the rate of IoC notifications.
(ioc)# get
notification
                    : enable
notification-throttle: 1440
```

<!-- page 137 -->
## Examples of using FortiView

You can use FortiView to find information about your network. The following are some examples.

- Finding application and user information on page 137

- Analyzing and reporting on network traffic on page 137

- Finding FortiGate C&C detection logs on page 138

### Finding application and user information

Company ABC has over 1000 employees using different applications across different divisional areas, including supply chain, accounting, facilities and construction, administration, and IT.

The administration team received a $6000 invoice from a software provider to license an application called Widget-Pro. According to the software provider, an employee at Company ABC is using Widget-Pro software.

The system administrator wants to find who is using applications that are not in the company’s list of approved applications. The administrator also wants to determine whether the user is unknown to FortiGuard signatures, identify the list of users, and perform an analysis of their systems.

**To find application and user information:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *FortiView > Applications & Websites > Top Applications*. **3.** Click *Add Filter*, select *Application*, type `Widget-Pro`. **4.** If you do not find the application in the filtered results, go to *Log View > FortiGate > Traffic*. **5.** Click the *Add Filter* box, select *Source IP*, type the source IP address, and apply the filter.

### Analyzing and reporting on network traffic

A new administrator starts at #1 Technical College. The school has a free WiFi for students on the condition that they accept the terms and policies for school use.

The new administrator is asked to analyze and report on the top source and destinations students visit, the source and destinations that consume the most bandwidth, and the number of attempts to visit blocked sites.

**To review the source and destination traffic and bandwidth:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *FortiView > Traffic > Top Sources*. **3.** Go to *FortiView > Traffic > Top Destinations*. If available, select the icon beside the IP address to see its WHOIS information.

<!-- page 138 -->

### Finding FortiGate C&C detection logs

FortiGate detected botnet events while performing an IOC scan. The administrator wants to view the C&C and logs with SOC view in Compromised Hosts.

**To view C&C detection logs:**

**1.** Go to *FortiView > Threats > Compromised Hosts*. **2.** In the main view, right-click an entry and select *Blocklist*, or double-click an entry. The *Blocklist* is displayed. C&C detection logs have the following values:

| **Column** | **Value** |
|---|---|
| **Threat Name** | `*.Botnet` (for example, `Asprox.Botnet`) |
| **Detect Method** | `detected-by-fgt` |
| **Log Type** | `attack` |

**3.** In the *Blocklist* drill-down view, double-click an entry to view related logs. *Log View* is displayed. C&C detection entries appear in either the *Attack Name* or *Message* columns with one of the following values:

| **Column** | **Value** |
|---|---|
| **Attack Name** | `*.Botnet` (for example, `Asprox.Botnet`) |
| **Message** | `Botnet C&C *` (for example, `Botnet C&C Communication`) |
