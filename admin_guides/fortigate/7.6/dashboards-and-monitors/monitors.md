---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "Dashboards and Monitors"
title: "Monitors"
pages: [170, 202]
---

# Monitors

<!-- page 170 -->

FortiGate supports both FortiView and Non-FortiView monitors. FortiView monitors are driven by traffic information captured from logs and real-time data. Non-FortiView monitors capture information from various real-time state tables on the FortiGate.

## Non-FortiView monitors

Non-FortiView monitors capture information on various state tables, such as the routes in the routing table, devices in the device inventory, DHCP leases in the DHCP lease table, connected VPNs, clients logged into the wireless network, and much more. These monitors are useful when troubleshooting the current state of the FortiGate, and to identify whether certain objects are in the state table or not. For more information, see Dashboards on page 139.

## FortiView monitors

FortiView is the FortiOS log view tool and comprehensive monitoring system for your network. FortiView integrates real-time and historical data into a single view on your FortiGate. It can log and monitor network threats, keep track of administration activities, and more.

Use FortiView monitors to investigate traffic activity such as user uploads and downloads, or videos watched on YouTube. You can view the traffic on the whole network by user group or by individual. FortiView displays the information in both text and visual format, giving you an overall picture of your network traffic activity so that you can quickly decide on actionable items.

FortiView is integrated with many UTM functions. For example, you can quarantine an IP address directly in FortiView or create custom devices and addresses from a FortiView entry.

<!-- page 171 -->

The logging range and depth will depend on the FortiGate model.

The *Optimal* template contains a set of popular default dashboards and FortiView monitors. The *Comprehensive* template contains a set of default dashboards as well as all of the FortiView monitors. See Dashboards on page 139.

| **Template** | **Monitors** |
|---|---|
| **Optimal** | • FortiView Sources • FortiView Destinations • FortiView Applications • FortiView Web Sites • FortiView Policies • FortiView Sessions |
| **Comprehensive** | • FortiView Sources • FortiView Destinations • FortiView Applications • FortiView Web Sites • FortiView Threats • FortiView Compromised Hosts • FortiView Policies • FortiView Sessions • Device Inventory Monitor • Routing Monitor • DHCP Monitor • SD-WAN Monitor • FortiGuard Quota Monitor • IPsec Monitor • Agentless VPN Monitor • Firewall User Monitor • Quarantine Monitor • FortiClient Monitor • FortiAP Clients Monitor • Rogue APs Monitor |

## FortiView monitors

FortiView monitors are available in the tree menu under *Dashboards*. The menu contains several default monitors for the top categories. Additional FortiView monitors are available as widgets that can be added to the dashboards. You can also add FortiView monitors directly to the tree menu with the Add (**+**) button.

<!-- page 172 -->

### Core FortiView monitors

The following default monitors are available in the tree menu:

| **Dashboard** | **Usage** |
|---|---|
| **FortiView Sources** | Displays Top Sources by traffic volume and drilldown by Source. |
| **FortiView Destinations** | Displays Top Destinations by traffic volume and drilldown by Destination. |
| **FortiView Applications** | Displays Top Applications by traffic volume and drilldown by Application. |
| **FortiView Web Sites** | Displays Top Websites by session count and drilldown by Domain. |
| **FortiView Policies** | Displays Top Policies by traffic volume and drilldown by Policy number |
| **FortiView Sessions** | Displays Top Sessions by traffic source and can be used to end sessions. |

Usage is based on default settings. The pages may be customized further and sorted by other fields.

You can quarantine a host and ban an IP from all of the core FortiView monitors.

### FortiView AI widgets

Aggregated FortiView AI application information can be monitored in the *FortiView AI Applications* and *FortiView* *AI Use Cases* widgets:

- The *FortiView AI Applications* widget displays top traffic sessions aggregated by AI application and includes information on *Risk*, *AI model*, *Sessions*, and so on. Selecting *Drill Down* on an *Application* will display specific information, such as *Users*, *Use Cases*, and *Data Center Locations*.

- The FortiView AI Use Cases widget displays top traffic sessions aggregated by AI use case and includes information on *Use Case*, *Application*, *Sessions*, and so on. Selecting *Drill Down* on an *Application* will

<!-- page 173 -->

display specific information, such as *Users*, *Applications*, and *Data Center Locations*.

The FortiView AI widgets require a FortiGate with local disk storage space, with disk logging and Historical FortiView enabled. Only the local FortiGate can be used as the data source; FortiAnalyzer and FortiGate Cloud are not supported. See Log settings and targets on page 4616 for more information.

## Adding FortiView monitors

Non-core FortiView monitors are available in the *Add monitor* pane. You can add a FortiView widget to a dashboard or the tree menu as a monitor.

**To add a monitor to the tree menu:**

**1.** In the tree menu, under the monitors section, click *Add Monitor* (+).

**2.** Click *Add* next to a monitor. You can use the *Search* field to search for a specific monitor. **3.** In the *FortiGate* area, select *All FortiGates* or *Specify* to select a FortiGate device in the security fabric. **4.** (Optional) In the *Data Source* area, select *Specify* and select a source device. **5.** From the *Time Period* dropdown, select the time period. This option is not available in all monitors. **6.** From the *Sort By* dropdown, select the sorting method. **7.** Click *Add Monitor*. The monitor is added to the tree menu.

<!-- page 174 -->

### Monitors by category

Usage is based on the default settings. The monitors may be customized further and sorted by other fields.

### LAN/DMZ

| **Widget** | **Sort by** | **Usage** |
|---|---|---|
| **Applications** | Bytes/Sessions/Bandwidth/Packets | Displays top applications and drilldown by application. |
| **Application** **Bandwidth** | Bytes/Bandwidth | Displays bandwidth for top applications and drilldown by application. |
| **Cloud Applications** | Bytes/Sessions/Files(Up/Down) | Displays top cloud applications and drilldown by application. |
| **Cloud Users** | Bytes/Sessions/Files(Up/Down) | Displays top cloud users and drilldown by cloud user. |
| **Compromised Hosts** | Verdict | Displays compromised hosts and drilldown by source. |
| **Countries/Regions** | Bytes/Sessions/Bandwidth/Packets | Displays top countries/regions and drilldown by countries/regions. |
| **Destination Firewall** **Objects** | Bytes/Sessions/Bandwidth/Packets | Displays top destination firewall objects and drilldown by destination objects. |
| **Destination Owners** | Bytes/Sessions/Bandwidth/Packets | Displays top destination owners and drilldown by destination. |
| **Destinations** | Bytes/Sessions/Bandwidth/Packets | Displays top destinations and drilldown by destination. |
| **Search Phrases** | Count | Displays top search phrases and drilldown by search phrase. |
| **Source Firewall** **Objects** | Bytes/Sessions/Bandwidth/Packets | Displays top search phrases and drilldown by source object. |
| **Sources** | Bytes/Sessions/Bandwidth/Packets | Displays top sources and drilldown by source. |
| **Threats** | Threat level/Threat Score/Sessions | Displays top threats and drilldown by threat. |
| **Traffic Shaping** | Dropped Bytes/Bytes/Sessions/Bandwidth/Packets | Displays top traffic shaping and drilldown by shaper. |
| **Web Categories** | Bytes/Sessions/Bandwidth/Packets | Displays top web categories and drilldown by category. |
| **Widget** | **Sort by** | **Usage** |
| **Web Sites** | Bytes/Sessions/Bandwidth/Packets | Displays top web sites and drilldown by domain. |
| **WiFi Clients** | Bytes/Sessions | Displays top WiFi clients and drilldown by source. |

<!-- page 175 -->

### WAN

| **Widget** | **Sort by** | **Usage** |
|---|---|---|
| **Servers** | Bytes/Sessions/Bandwidth/Packets | Displays top servers and drilldown by server address. |
| **Sources** | Bytes/Sessions/Bandwidth/Packets | Displays top sources and drilldown by device. |
| **Threats** | Threat Level/Threat Score/Sessions | Displays top threats and drilldown by threat. |

### All Segments

| **Widget** | **Sort by** | **Usage** |
|---|---|---|
| **Admin Logins** | Configuration Changes/Logins/Failed Logins | Displays top admin logins by username. |
| **Destination** **Interfaces** | Bytes/Sessions/Bandwidth/Packets | Displays top destination interfaces by destination interface. |
| **Endpoint** **Vulnerabilities** | Severity | Displays top endpoint vulnerabilities by vulnerability name. |
| **Failed** **Authentication** | Failed Attempts | Displays top failed authentications by failed authentication source. |
| **FortiSandbox Files** | Submitted | Displays top FortiSandbox files by file name. |
| **Interface Pairs** | Bytes/Sessions/Bandwidth/Packets | Displays top interface pairs by source interface. |
| **Policies** | Bytes/Sessions/Bandwidth/Packets | Displays top policies by policy. |
| **Source Interfaces** | Bytes/Sessions/Bandwidth/Packets | Displays top source interfaces by source interface. |
| **System Events** | Level/Events | Displays top system events by event name. |
| **VPN** | Connections/Bytes | Displays top VPN connections by user. |
| **Vulnerable** **Endpoint Devices** | Detected Vulnerabilities | Displays top vulnerable endpoint devices by device. |

A maximum of 25 interfaces can be monitored at one time on a device.

<!-- page 176 -->

## Using the FortiView interface

Use the FortiView interface to customize the view and visualizations within a monitor to find the information you are looking for. The tools in the top menu bar allow you to change the time display, refresh or customize the data source, and filter the results. You can also right-click a table in the monitor to view drilldown information for an item.

### Real-time and historical charts

Use the *Time Display* dropdown to select the time period to display on the current monitor. Time display options vary depending on the monitor and can include real-time information (*now*) and historical information (*1 hour*, *24* *hours*, and *7 days*).

Disk logging or remote logging must be enabled to view historical information.

You can create a custom time range by selecting an area in table with your cursor.

The icon next to the time period identifies the data source (FortiGate, FortiAnalyzer, or FortiGate Cloud). Hover over its icon to see a description of the chart, as well as links to the requirements.

<!-- page 177 -->

### Data source

FortiView gathers information from a variety of data sources. If neither log disk nor remote logging is configured, the data will be drawn from the FortiGate's session table, and the *Time Period* is set to *Now*.

Other data sources that can be configured are:

- FortiGate

- FortiAnalyzer

- FortiGate Cloud

When *Data Source* is set to *Best Available Device*, FortiAnalyzer is selected when available, then FortiGate Cloud, and then FortiGate.

### Drilldown information

Double-click or right-click an entry in a FortiView monitor and select *Drill Down to Details* to view additional details about the selected traffic activity. Click the *Back* icon in the toolbar to return to the previous view.

You can group drilldown information into different drilldown views. For example, you can group the drilldown information in the *FortiView Destinations* monitor by *Sources*, *Applications*, *Threats*, and *Policies*.

Select an entry, then click *View session logs* to view the session logs.

<!-- page 178 -->

| **Graph** | • The graph shows the bytes sent/received in the time frame. real time does not include a chart. • Users can customize the time frame by selecting a time period within the graph. |
|---|---|
| **Summary of** | • Shows information such as the user/avatar, avatar/source IP, bytes, and sessions total for the time period. • Can quarantine host (access layer quarantine) if they are behind a FortiSwitch or FortiAP. • Can ban IP addresses, adds the source IP address into the quarantine list. |
| **Tabs** | • Drilling down entries in any of these tabs (except sessions tab) will take you to the underlying traffic log in the sessions tab. • *Applications* shows a list of the applications attributed to the source IP. This can include scanned applications using Application Control in a firewall policy or unscanned applications. `config log gui-display` `set fortiview-unscanned-apps enable` `end` • *Destinations* shows destinations grouped by IP address/FQDN. • *Threats* lists the threats caught by UTM profiles. This can be from antivirus, IPS, Web Filter, Application Control, etc. • *Web Sites* contains the websites which were detected either with webfilter, or through FQDN in traffic logs. • *Web Categories* groups entries into their categories as dictated by the Web Filter Database. • *Policies* groups the entries into which polices they passed through or were blocked by. • *View session logs* shows the underlying logs (historical) or sessions (real time). Drilldowns from other tabs end up showing the underlying log located in this tab. • *Search Phrases* shows entries of search phrases on search engines captured by a Web Filter UTM profile, with deep inspection enabled in firewall policy. • More information can be shown in a tooltip while hovering over these entries. |

To view matching logs or download a log, click the *Security* tab in the *Log Details* .

<!-- page 179 -->

## Enabling FortiView from devices

You can enable FortiView from SSD disk, FortiAnalyzer, and FortiGate Cloud.

### FortiView from disk

FortiView from disk is available on all FortiGates with an SSD disk.

### Restrictions

| **Model** | **Supported view** |
|---|---|
| **Entry-level models with SSD** | Five minutes and one hour |
| **Mid-range models with SSD** | Up to 24 hours |
| **High-end models with SSD** | Up to seven days To enable seven days view: `config log setting` `set fortiview-weekly-data enable` `end` |

### Configuration

A firewall policy needs to be in place with traffic logging enabled. For optimal operation with FortiView, internal interface roles should be clearly defined as LAN. DMZ and internet facing or external interface roles should be defined as WAN.

**To configure logging to disk:**

```
config log disk setting
    set status enable
end
```

<!-- page 180 -->
**To include sniffer traffic and local-deny traffic when FortiView from Disk:**

```
config report setting
    set report-source forward-traffic sniffer-traffic local-deny-traffic
end
```

This feature is only supported through the CLI.

### Troubleshooting

Use `execute report flush-cache` and `execute report recreate-db` to clear up any irregularities that may be caused by upgrading or cache issues.

### Traffic logs

**To view traffic logs from disk:**

**1.** Go to *Log & Report*, and select either the *Forward Traffic*, *Local Traffic*, *Sniffer Traffic*, or *ZTNA Traffic* views. **2.** In the toolbar, select *Disk* for the log location dropdown.

### FortiView from FortiAnalyzer

Connect FortiGate to a FortiAnalyzer to increase the functionality of FortiView. Adding a FortiAnalyzer is useful when adding monitors such as the *Compromised Hosts*. FortiAnalyzer also allows you to view historical information for up to seven days.

### Requirements

- A FortiGate or FortiOS

- A compatible FortiAnalyzer (see Compatibility with FortiOS)

To configure logging to the FortiAnalyzer, see Configuring FortiAnalyzer on page 4164

**To enable FortiView from FortiAnalyzer:**

**1.** Go to *Dashboard > FortiView Sources*. **2.** Select a time range other than *Now* from the dropdown list to view historical data. **3.** In top menu, click the dropdown, and select *Settings*. The *Edit Dashboard Widget* dialog is displayed. **a.** In the *Data Source* area, click *Specify*. **b.** From the dropdown, select *FortiAnalyzer*, and click *OK*.

<!-- page 181 -->

All the historical information now comes from the FortiAnalyzer.

When *Data Source* is set to *Best Available Device*, FortiAnalyzer is selected when available, then FortiGate Cloud, and then FortiGate.

### FortiView from FortiGate Cloud

This function requires a FortiGate that is registered and logged into a compatible FortiGate Cloud. When using FortiGate Cloud, the *Time Period* can be set to up to 24 hours.

To configure logging to FortiGate Cloud, see Configuring cloud logging on page 4167.

**To enable FortiView with log source as FortiGate Cloud:**

**1.** Go to *Dashboard > FortiView Sources*. **2.** In the top menu, click the dropdown, and select *Settings*. The *Edit Dashboard Widget* window opens. **a.** In the *Data Source* area, click *Specify*. **b.** From the dropdown, select *FortiGate Cloud*, then click *OK*.

You can select FortiGate Cloud as the data source for all available FortiView pages and widgets.

## FortiView sources

The *FortiView Sources* monitor displays top sources sorted by Bytes, Sessions or Threat Score. The information can be displayed in real time or historical views. You can use the monitor to create or edit a firewall device address or IP address definitions, quarantine hosts, and temporarily or permanently ban IPs.

<!-- page 182 -->

**To add a firewall device or IP address:**

**1.** In the table, hover over the source or device MAC address. An information window opens.

**2.** Click *Firewall Address > Create Firewall Device Address* or *Firewall Address > Create Firewall IP Address*. The *New Address* pane opens. **3.** Configure the address settings as needed, then click *OK*.

Use the *Name* field to assign a descriptive name to a device so it is easier to find it in the *Device* column. After you finish configuring the device, refresh the page to see the new name in the monitor.

**To quarantine a host:**

**1.** In the table, hover over the source or device MAC address. An information window opens. **2.** Click *Quarantine > Quarantine Host*. The *Quarantine Host* dialog is displayed. **3.** Configure the quarantine settings, then click *OK*.

**To ban an IP address:**

**1.** In the table, hover over the source or device MAC address. An information window opens. **2.** Click *Quarantine > Ban IP* . The *Ban IP* dialog is displayed. **3.** Configure the ban IP settings, then click *OK*.

<!-- page 183 -->

## FortiView Sessions

The *FortiView Sessions* monitor displays *Top Sessions* by traffic source and can be used to end sessions.

To view the *FortiView Sessions* dashboard, go to *Dashboard > FortiView Sessions*.

The session table displayed on the *FortiView Sessions* monitor is useful when verifying open connections. For example, if you have a web browser open to browse the Fortinet website, you would expect a session entry from your computer on port 80 to the IP address for the Fortinet website. You can also use a session table to investigate why there are too many sessions for FortiOS to process.

You can filter the sessions displayed in the session table by setting up the available filtering options.

**To filter sessions in the session table:**

**1.** Click on the *Add Filter* button at the top of the session table. **2.** Select the required filtering option. The session table updates to the filter selection.

<!-- page 184 -->

**3.** You may add one or more filters depending upon your requirements. To add more filters, repeat the above steps for a different set of filters.

You can be very specific with how you use filters and target sessions based on different filter combinations. For example, you may want to view all sessions from a device with a particular IP by adding the *Source IP* filter. Similarly, you may need to target all the sessions having a particular *Destination IP* and *Destination Port*, and so on.

You may also view the session data in the CLI.

**To view session data using the CLI:**

```
# diagnose sys session list
```

The session table output in the CLI is very large. You can use the supported filters in the CLI to show only the data you need.

**To view session data with filters using the CLI:**

```
# diagnose sys session filter <option>
```

See to learn more about using the supported filters in the CLI.

You may also decide to end a particular session or all sessions for administrative purposes.

**To end sessions from the GUI:**

**1.** Select the session you want to end. To select multiple sessions, hold the *Ctrl* or *Shift* key on your keyboard while clicking the sessions.

<!-- page 185 -->

**2.** Click on *End Sessions > Selected only* to end the selected sessions. You can also click *End Sessions > All Sessions* to end all active sessions, or *End Sessions > Filtered only* to end only the filtered sessions. **3.** Click *OK* in the confirmation dialog.

## FortiView Top Source and Top Destination Firewall Objects monitors

The *FortiView Source Firewall Objects* and *FortiView Destination Firewall Objects* monitors leverage UUID to resolve firewall object address names for improved usability.

### Requirements

To have a historical *Firewall Objects*-based view, address objects' UUIDs need to be logged.

**To enable address object UUID logging in the CLI:**

```
config system global
    set log-uuid-address enable
end
```

<!-- page 186 -->
**To add a firewall object monitor in the GUI:**

**1.** Click *Add Monitor*. The *Add Monitor* window opens.

**2.** In the *Search* field, type *Destination Firewall Objects* and click the *Add* button next to the dashboard name. **3.** In the *FortiGate* area, select the FortiGate(s) from the dropdown. **4.** In the *Data Source* area, select *Best Available Device* or *Specify*. For information, see Using the FortiView interface on page 176. **5.** From the *Time Period* dropdown, select the time period. Select *now* for real-time information, or (*1 hour*, *24* *hours*, and *7 days*) for historical information. **6.** From the *Sort By* dropdown, select *Bytes*, *Sessions*, *Bandwidth*, or *Packets*. **7.** Click *OK*. The monitor is added to the tree menu.

**To drill down Firewall Objects:**

**1.** Open the *FortiView Source Firewall Objects* or *FortiView Destination Firewall Objects* monitor. **2.** Select any source or destination object and click *Drill down*. **3.** Click the tabs to sort the sessions.

**4.** Select an entry, then click *View session logs* to view the session logs.

<!-- page 187 -->

## Viewing top websites and sources by category

You can use FortiGuard web categories to populate the category fields in various FortiView monitors such as *FortiView Web Categories*, *FortiView Websites* or *FortiView Sources*. To view the categories in a monitor, the web filter profile must be configured to at least monitor for a FortiGuard category based on a web filter and applied to a firewall policy for outbound traffic.

**To verify the web filter profile is monitor-only:**

**1.** Go to *Security Profiles > Web Filter*. **2.** Double-click a web filter that is applied to an outbound traffic firewall policy. The *Edit Web Filter Profile* window opens. **3.** Ensure *FortiGuard Category Based Filter* is enabled. In this example, the *General Interest - Business* categories are monitor-only.

**To create a Web categories monitor:**

**1.** Click *Add Monitor*. The *Add Monitor* window opens. **2.** In the *Search* field, type *FortiView Web Categories* and click the *Add* button next to the monitor name.

**3.** In the *FortiGate* area, select the FortiGate(s) from the dropdown. **4.** In the *Data Source* area, click *Best Available Device* or *Specify* to select a device in the security fabric. **5.** From the *Time Period* dropdown, select a time period greater than *Now*. **6.** From the *Sort By* dropdown, select *Browsing Time*, *Threat Score*, *Bytes*, or *Sessions*.

<!-- page 188 -->

**7.** Click *OK*. The widget is added to the tree menu.

### Viewing the web filter category

The web filter category name appears in the *Category* column of the dashboard.

Drill down an entry in the table.

Click the *Web Sites* tab. The category name appears in the *Category* column.

Click *View session logs* to a view a list of the session logs. The category name appears in the *Category* column.

<!-- page 189 -->

The category name also appears in the *Category* column in the *FortiView Websites* monitor and when drilling down in the *FortiView Sources* monitor.

## Cloud application view

To see different cloud application views, set up the following:

- A FortiGate with a firewall policy that uses the *Application Control* security profile.

- A FortiGate with log data from the local disk or FortiAnalyzer.

- Optional but highly recommended: *SSL Inspection* set to *deep-inspection* in the related firewall policies.

### Viewing cloud applications

All cloud applications require *SSL Inspection* set to *deep-inspection* on the firewall policy. For example, `Facebook_File.Download` can monitor Facebook download behavior which requires *SSL deep-inspection* to parse the deep information in the network packets.

**To view cloud applications:**

**1.** Go to *Security Profiles > Application Control*. **2.** Select an Application Control profile that is used by the firewall policy and click *Edit*. **3.** On the *Edit Application Sensor* page, click *View Application Signatures*.

<!-- page 190 -->

**4.** Hover over a column heading or the *Application Signature* bar. On the right, click the filter icon to filter the applications. Cloud applications have a cloud icon next to them. The lock icon indicates that the application requires SSL deep inspection.

**5.** Hover over an item to see its details. This example shows *Gmail_Attachment.Download*, a cloud application signature based sensor which requires SSL deep inspection. If any local network user behind the firewall logs into Gmail and downloads a Gmail attachment, that activity is logged.

### Applications with cloud behavior

Applications with cloud behavior is a superset of cloud applications.

Some applications do not require SSL deep inspection, such as Facebook, Gmail, and YouTube. This means that if any traffic trigger application sensors for these applications, there is a FortiView cloud application view for that traffic.

Other applications require SSL deep inspection, such as Gmail attachment, Facebook_Workplace, and so on.

<!-- page 191 -->

**To view applications with cloud behavior:**

**1.** In the *Application Signature* page, ensure the *Behavior* column is displayed. If necessary, add the *Behavior* column. **a.** Hover over the left side of the table column headings to display the *Configure Table* icon. **b.** Click *Configure Table* and select *Behavior*. **c.** Click *Apply*.

**2.** Click the filter icon in the *Behavior* column and select *Cloud* to filter by Cloud. Then click *Apply*.

**3.** The *Application Signature* page displays all applications with cloud behavior.

**4.** Use the *Search* box to search for applications. For example, you can search for *youtube*.

<!-- page 192 -->

**5.** Hover over an item to see its details. This example shows an application sensor with no lock icon which means that this application sensor does not require SSL deep inspection. If any local network user behind the firewall tries to navigate to the YouTube website, that activity is logged.

### Configuring the Cloud Applications monitor

Go to *Security Profiles > Application Control* and edit a profile. On the *Edit Application Sensor* page in the *Categories* section, the eye icon next to a category means that category is monitored and logged.

<!-- page 193 -->

**To add the Cloud Applications monitor in the GUI:**

**1.** Click *Add Monitor*. The *Add monitor* window opens. **2.** In the *Search* field, enter *FortiView Cloud Applications* and click the *Add* button next to the monitor.

**3.** In the *FortiGate* area, select the FortiGate(s) from the dropdown. **4.** In the *Data Source* area, click *Best Available Device* or *Specify* to select a device in the security fabric. **5.** From the *Time Period* dropdown, select a time period greater than *Now*. **6.** From the *Sort By* dropdown, select *Bytes*, *Sessions*, *Files (Up/Down)*, or *Videos Played*. **7.** Click *OK*. The monitor is added to the tree menu. **8.** Open the monitor. If SSL deep inspection is enabled in the related firewall policy, then the monitor shows the additional details that are logged, such as *Files (Up/Down)* and *Videos Played*.

- For YouTube, the *Videos Played* column is triggered by the *YouTube_Video.Play* cloud application sensor. This shows the number of local network users who logged into YouTube and played YouTube videos.

- For Dropbox, the *Files (Up/Down)* column is triggered by *Dropbox_File.Download* and *Dropbox_* *File.Upload* cloud application sensors. This shows the number of local network users who logged into Dropbox and uploaded or downloaded files.

<!-- page 194 -->

### Using the Cloud Applications monitor

**To see additional information in the Cloud Applications monitor:**

**1.** In the tree menu, click the *FortiView Cloud Applications* monitor to open it.

**2.** For details about a specific entry, double-click the entry or right-click the entry and select *Drill Down to* *Details*. **3.** To see all the sessions for an application, click *Sessions*. In this example, the *Application Name* column shows all applications related to YouTube.

**4.** To view log details, double-click a session to display the *Log Details* pane.

<!-- page 195 -->

Sessions monitored by SSL deep inspection (in this example, Youtube_Video.Play) captured deep information such as *Application User*, *Application Details*, and so on. The *Log Details* pane also shows additional deep information such as application *ID*, *Message*, and so on. Sessions not monitored by SSL deep inspection (YouTube) did not capture the deep information.

**5.** To display a specific time period, select and drag in the timeline graph to display only the data for that time period.

### Top application: YouTube example

### Monitoring network traffic with SSL deep inspection

This example describes how to monitor network traffic for YouTube using *FortiView Applications* view with SSL deep inspection.

**To monitor network traffic with SSL deep inspection:**

**1.** Create a firewall policy with the following settings:

- *Application Control* is enabled.

- *SSL Inspection* is set to *deep-inspection*.

- *Log Allowed Traffic* is set to *All Sessions*.

<!-- page 196 -->

**2.** Go to *Security Profiles > Application Control*. **3.** Select a related Application Control profile used by the firewall policy and click *Edit*. **4.** Because YouTube cloud applications are categorized into *Video/Audio*, ensure the *Video/Audio* category is monitored. Monitored categories are indicate by an eye icon. **5.** Click *View Application Signatures* and hover over YouTube cloud applications to view detailed information about YouTube application sensors. **6.** Expand *YouTube* to view the Application Signatures associated with the application.

| **Application Signature** | **Description** | **Application** **ID** |
|---|---|---|
| *YouTube_Video.Access* | An attempt to access a video on YouTube. | 16420 |
| *YouTube_Channel.ID* | An attempt to access a video on a specific channel on YouTube. | 44956 |
| *YouTube_Comment.Posting* | An attempt to post comments on YouTube. | 31076 |
| *YouTube_HD.Streaming* | An attempt to watch HD videos on YouTube. | 33104 |
| *YouTube_Messenger* | An attempt to access messenger on YouTube. | 47858 |
| *YouTube_Video.Play* | An attempt to download and play a video from YouTube. | 38569 |
| *YouTube_Video.Upload* | An attempt to upload a video to YouTube. | 22564 |
| *YouTube* | An attempt to access YouTube. This application sensor does not depend on SSL deep inspection so it does not have a cloud or lock icon. | 31077 |
| *YouTube_Channel.Access* | An attempt to access a video on a specific channel on YouTube. | 41598 |

To view the application signature description, click the ID link in the information window.

**7.** On the test PC, log into YouTube and play some videos. **8.** On the FortiGate, go to *Log & Report > Security Events*, select *Application Control*, and look for log entries for browsing and playing YouTube videos.

<!-- page 197 -->

In this example, note the *Application User* and *Application Details*. Also note that the *Application Control ID* is *38569* showing that this entry was triggered by the application sensor *YouTube_Video.Play*.

**9.** Go to *Dashboard > FortiView Applications*. **10.** In the *FortiView Applications* monitor, double-click *YouTube* to view the drilldown information. **11.** Click *View session logs* to see all the entries for the videos played. Check the sessions for *YouTube_* *Video.Play* with the ID *38569*.

### Monitoring network traffic without SSL deep inspection

This example describes how to monitor network traffic for YouTube using FortiView cloud application view without SSL deep inspection.

**To monitor network traffic without SSL deep inspection:**

**1.** Create a firewall policy with the following settings.

- *Application Control* is enabled.

- *SSL Inspection* is set to *certificate-inspection*.

- *Log Allowed Traffic* is set to *All Sessions*.

**2.** On the test PC, log into YouTube and play some videos. **3.** On the FortiGate, go to *Log & Report > Security Events* and look for log entries for browsing and playing YouTube videos in the *Application Control* card.

<!-- page 198 -->

In this example, the log shows only applications with the name YouTube. The log cannot show YouTube application sensors which rely on SSL deep inspection.

**4.** Go to *Dashboard > FortiView Applications*. The *FortiView Application by Bytes* monitor shows the YouTube cloud application without the video played information that requires SSL deep inspection. **5.** Double-click *YouTube* and click *View session logs*. These sessions were triggered by the application sensor *YouTube* with the ID *31077*. This is the application sensor with cloud behavior which does not rely on SSL deep inspection.

## Application risk levels

Application pose different levels of risk to the network, represented by a color code. The application risk levels are shown on various FortiView monitors, such as FortiView Applications, and related GUI pages. See Cloud application view on page 189 for example.

Applications within the same category can have different levels defined by FortiGuard analysts. Considerations may include whether an application is known to be malicious, has known vulnerabilities, or is a trusted enterprise application.

<!-- page 199 -->

**Application risk levels**

| **Indicator** | **Risk** | **Description** |
|---|---|---|
|  | Risk Level 1 *Low* | These applications have little to no risk level. This is the default value when no risk is specified. Example categories: Update, Business |
|  | Risk Level 2 *Elevated* | These applications have an elevated risk level. Example categories: Game, Collaboration, Social Media, Video/Audio, VoIP, Industrial, General Interest, Network Service, Web Client, Mobile |
|  | Risk Level 3 *Medium* | These applications have a medium risk level. Example categories: Email, Storage Backup, Cloud-IT |
|  | Risk Level 4 *High* | These applications have a high risk level. Example categories: P2P, Remote Access |
|  | Risk Level 5 *Critical* | These applications have the highest risk level and are most prone to malware or vulnerabilities. Example categories: Botnet, Proxy |

## Adding FortiTelemetry monitors

This topic applies only to a FortiGate acting as a FortiTelemetry Controller with *FortiTelemetry* enabled on the *System > Feature Visibility* page. For a summary of FortiTelemetry-related tasks that you can do in FortiOS, see FortiTelemetry on page 127. See also *FortiTelemetry Administration Guide*.

Add FortiTelemetry monitors to view and monitor data collected by the agents and analyzed by FortiTelemetry Cloud. After FortiTelemetry Cloud analyzes the data, it returns to the FortiTelemetry Controller an application experience score and an application failure rate, which you can view in the FortiTelemetry monitor.

**To add a FortiTelemetry monitor:**

**1.** In the tree menu, under the monitors section, click *+ (Add Monitor)*. The *Add Monitor* window opens. **2.** Under *Security Fabric*, click *+ (Add)* next to *FortiTelemetry*. The *Add FortiTelemetry as Standalone* *Dashboard* pane opens. **3.** Set the following options, and click *OK* to add the monitor:

| **Name** | Type a name for the monitor. |
|---|---|
| **FortiGate** | Select the FortiGate acting as the FortiTelemetry Controller. |
| **Source** | Select one of the following sources: • Application • Agent • Source interface • Destination interface • Profile |
|  | • Policy |
| **Time period** | Select a time range for the data: • 1 hour • 24 hours • 7 days |
| **Sort by** | Select how to sort the monitored data. |

<!-- page 200 -->

**To view FortiTelemetry data:**

**1.** Under *Dashboard*, click the FortiTelemetry monitor that you added. **2.** Click the gear icon to customize what columns display:

**3.** Hover over the *Experience Score* rating to view the experience score for each application:

<!-- page 201 -->

**4.** Select the application row in the table to display a *Drill Down* button, and click *Drill Down* to view details about the agent on the *Agent* tab:

**5.** You can continue drilling down to additional details. For example, select the agent to display a *Drill Down* button, and click *Drill Down* to view details about the destination interface on the *Destination Interface* tab, and so on.

<!-- page 202 -->
