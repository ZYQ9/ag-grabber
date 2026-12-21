---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Dashboard"
title: "FortiView dashboard"
pages: [172, 193]
---

# FortiView dashboard

<!-- page 172 -->

The *Dashboard > FortiView* dashboard includes several tabs of monitors that display information about top traffic volume by sources, destinations, applications, web sites, policies, and sessions.

Additional FortiView monitors and widgets can be added to the dashboard. You can also add FortiView monitors directly to the tree menu with the *+ Add dashboard/monitor*button.

The following tabs of monitors are available by default:

| **Dashboard** | **Usage** |
|---|---|
| **Sources** | Displays Top Sources by traffic volume and drilldown by Source. |
| **Destinations** | Displays Top Destinations by traffic volume and drilldown by Destination. |
| **Applications** | Displays Top Applications by traffic volume and drilldown by Application. |
| **Websites** | Displays Top Websites by session count and drilldown by Domain. |
| **Policies** | Displays Top Policies by traffic volume and drilldown by Policy number |
| **Sessions** | Displays Top Sessions by traffic source and can be used to end sessions. |

Usage is based on default settings. The pages may be customized further and sorted by other fields.

You can quarantine a host and ban an IP from all of the core FortiView monitors.

See Editing dashboards of widgets and monitors on page 208 for information about adding monitors and widgets.

## Using FortiView

Use the *Dashboard > FortiView* dashboard to customize the view and visualizations within a monitor to find the information you are looking for. The tools in the top menu bar allow you to change the time display, refresh or customize the data source, and filter the results. You can also right-click a table in the monitor to view drilldown information for an item.

<!-- page 173 -->

### Real-time and historical charts

Use the *Time Display* dropdown to select the time period to display on the current monitor. Time display options vary depending on the monitor and can include real-time information (*now*) and historical information (*1 hour*, *24* *hours*, and *7 days*).

Disk logging or remote logging must be enabled to view historical information.

You can create a custom time range by selecting an area in table with your cursor.

The icon next to the time period identifies the data source (FortiGate, FortiAnalyzer, or FortiGate Cloud). Hover over its icon to see a description of the chart, as well as links to the requirements.

### Data source

FortiView gathers information from a variety of data sources. If neither log disk nor remote logging is configured, the data will be drawn from the FortiGate's session table, and the *Time Period* is set to *Now*.

<!-- page 174 -->

Other data sources that can be configured are:

- FortiGate

- FortiAnalyzer

- FortiGate Cloud

When *Data Source* is set to *Best Available Device*, FortiAnalyzer is selected when available, then FortiGate Cloud, and then FortiGate.

### Drilldown information

Double-click or right-click an entry in a FortiView monitor and select *Drill Down to Details* to view additional details about the selected traffic activity. Click the *Back* icon in the toolbar to return to the previous view.

You can group drilldown information into different drilldown views. For example, you can group the drilldown information in the *FortiView Destinations* monitor by *Sources*, *Applications*, *Threats*, and *Policies*.

Select an entry, then click *View session logs* to view the session logs.

| **Graph** | • The graph shows the bytes sent/received in the time frame. real time does not include a chart. |
|---|---|

<!-- page 175 -->

|  | • Users can customize the time frame by selecting a time period within the graph. |
|---|---|
| **Summary of** | • Shows information such as the user/avatar, avatar/source IP, bytes, and sessions total for the time period. • Can quarantine host (access layer quarantine) if they are behind a FortiSwitch or FortiAP. • Can ban IP addresses, adds the source IP address into the quarantine list. |
| **Tabs** | • Drilling down entries in any of these tabs (except sessions tab) will take you to the underlying traffic log in the sessions tab. • *Applications* shows a list of the applications attributed to the source IP. This can include scanned applications using Application Control in a firewall policy or unscanned applications. `config log gui-display` `set fortiview-unscanned-apps enable` `end` • *Destinations* shows destinations grouped by IP address/FQDN. • *Threats* lists the threats caught by UTM profiles. This can be from antivirus, IPS, Web Filter, Application Control, etc. • *Web Sites* contains the websites which were detected either with webfilter, or through FQDN in traffic logs. • *Web Categories* groups entries into their categories as dictated by the Web Filter Database. • *Policies* groups the entries into which polices they passed through or were blocked by. • *View session logs* shows the underlying logs (historical) or sessions (real time). Drilldowns from other tabs end up showing the underlying log located in this tab. • *Search Phrases* shows entries of search phrases on search engines captured by a Web Filter UTM profile, with deep inspection enabled in firewall policy. • More information can be shown in a tooltip while hovering over these entries. |

To view matching logs or download a log, click the *Security* tab in the *Log Details* .

## Enabling FortiView from devices

You can enable FortiView from SSD disk, FortiAnalyzer, and FortiGate Cloud.

<!-- page 176 -->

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

**To include sniffer traffic and local-deny traffic when FortiView from Disk:**

```
config report setting
    set report-source forward-traffic sniffer-traffic local-deny-traffic
end
```

This feature is only supported through the CLI.

### Troubleshooting

Use `execute report flush-cache` and `execute report recreate-db` to clear up any irregularities that may be caused by upgrading or cache issues.

<!-- page 177 -->

### Traffic logs

**To view traffic logs from disk:**

**1.** Go to *Log & Report*, and select either the *Forward Traffic*, *Local Traffic*, *Sniffer Traffic*, or *ZTNA Traffic* views. **2.** In the toolbar, select *Disk* for the log location dropdown.

### FortiView from FortiAnalyzer

Connect FortiGate to a FortiAnalyzer to increase the functionality of FortiView. Adding a FortiAnalyzer is useful when adding monitors such as the *Compromised Hosts*. FortiAnalyzer also allows you to view historical information for up to seven days.

### Requirements

- A FortiGate or FortiOS

- A compatible FortiAnalyzer (see Compatibility with FortiOS)

To configure logging to the FortiAnalyzer, see Configuring FortiAnalyzer on page 4859

**To enable FortiView from FortiAnalyzer:**

**1.** Go to *Dashboard > FortiView > Sources*. **2.** Select a time range other than *Now* from the dropdown list to view historical data. **3.** In top menu, click the dropdown, and select *Settings*. The *Edit Dashboard Widget* dialog is displayed. **a.** In the *Data Source* area, click *Specify*. **b.** From the dropdown, select *FortiAnalyzer*, and click *OK*.

All the historical information now comes from the FortiAnalyzer.

When *Data Source* is set to *Best Available Device*, FortiAnalyzer is selected when available, then FortiGate Cloud, and then FortiGate.

<!-- page 178 -->

### FortiView from FortiGate Cloud

This function requires a FortiGate that is registered and logged into a compatible FortiGate Cloud. When using FortiGate Cloud, the *Time Period* can be set to up to 24 hours.

To configure logging to FortiGate Cloud, see Configuring cloud logging on page 4861.

**To enable FortiView with log source as FortiGate Cloud:**

**1.** Go to *Dashboard > FortiView > Sources*. **2.** In the top menu, click the dropdown, and select *Settings*. The *Edit Dashboard Widget* window opens. **a.** In the *Data Source* area, click *Specify*. **b.** From the dropdown, select *FortiGate Cloud*, then click *OK*.

You can select FortiGate Cloud as the data source for all available FortiView pages and widgets.

## FortiView Applications and AI Applications

The FortiView *Applications* and *AI Applications* dashboards open in an interactive, chart-driven view. The view is built around application classification (sanctioned, unsanctioned, and unclassified) so that administrators can see shadow IT adoption, GenAI usage, risk distribution, and upload/download asymmetry at a glance, then filter and drill down into the applications that warrant investigation.

### How it works

The new top level is composed of three sections.

### Time-series chart (top)

Hidden by default and available only for a historical time range. It offers five switchable chart types, and up to two metrics can be compared at once. This chart does not participate in filtering — it always shows the full dataset for the selected time range.

| **Chart type** | **What it shows** |
|---|---|
| Sessions | Allowed vs blocked sessions by classification. Upward bars are allowed traffic, downward bars are blocked traffic. |
| Data exfiltration | Sent vs received bytes by classification. Upload asymmetry in unsanctioned traffic signals potential exfiltration. |
| Threat posture | Severity (risk) distribution over time. Critical spikes appear immediately at the top. |
| Shadow IT sessions | Classification proportions by session count over time. A growing unsanctioned share reveals policy slippage. |
| **Chart type** | **What it shows** |
| Shadow IT bytes | Classification proportions by byte volume over time. Large unsanctioned transfers are a stronger exfiltration signal. |

<!-- page 179 -->

### Distribution chart (left)

The exploratory workspace. It renders application traffic as proportions of a chosen metric — sessions or bytes — and is the only section affected by filters and hidden applications. Two chart types are available:

- **Tree map**: proportion of each application by traffic metric; a larger node means a larger share. Supports zoom and pan to focus on nodes.

- **Rose chart**: two concentric circles. Each application is a slice of the outer circle, with its traffic proportion shown by the radius; the inner circle indicates the group the application belongs to. Best for viewing all applications at once.

The node background color reflects classification: red for unsanctioned, green for sanctioned, blue for unclassified. Clicking a node opens a detail panel with the application's full details, plus *Drill down* and *Hide* *application* actions.

### Application summary panel (right)

Always shows complete data, so its charts are not affected by active filters. This gives a stable reference point — the full picture stays visible while the distribution chart shows a filtered view. It contains two charts:

- **Pie chart**: the number of applications in each group, grouped by Classification, Risk, or Category.

- **Risk chart**: with two views:

- *Classification by risk breakdown*: a stacked bar chart showing the distribution of application classifications by risk level. Clicking a segment applies a filter to the distribution chart.

- *Risk flow*: a Sankey diagram showing the flow from category or use case, through risk level, to classification. Clicking a path also applies a filter to the distribution chart.

### Usage

This is a GUI dashboard enhancement; there is no new CLI syntax. The dashboards are at *Dashboard >* *FortiView > Applications* and *Dashboard > FortiView > AI Applications*.

### Distribution chart

The distribution chart opens as a tree map, grouped by classification, using *Total Bytes (sent + received)* as the default traffic metric.

<!-- page 180 -->

- **Change the traffic metric**: click the *Application bytes percentage grouped by classification* selector and choose *Sessions* or *Bytes*.

- **Change the grouping**: in the same selector, set *Group Applications* to *Classification*, *Risk*, or *Category*.

- **Switch chart type**: open the settings control at the bottom of the chart and select *Tree Map* or *Rose*.

<!-- page 181 -->

### Filtering

Filters apply to the distribution chart only. The application summary charts continue to show complete data.

- Click a sector in the *Application Summary* pie chart, such as *Generative AI*, to filter the distribution chart to that group.

- Click a segment of the *Classification by risk breakdown* chart, or a path in the *Risk flow* Sankey diagram, to filter on that combination.

- Click the filter button at the bottom of the chart to combine *Classification*, *Risk*, and *Category* filters, then select *Apply*.

- Click *Reset* at the bottom to clear all filters.

<!-- page 182 -->

### Hiding applications

High-volume applications can crowd out the traffic you are investigating. Click a node, then select *Hide* *application* in the detail panel to remove it from the distribution chart. Open the *Hidden Applications* side panel to review what is hidden, remove individual entries, or select *Clear all*.

### Time-series chart

Select a historical time range, then click the graph button in the upper-right corner to display the time-series chart. Use the chart selector to choose the chart type, and the *Compare with* selector to overlay a second metric. Clicking legend entries hides or shows individual series.

<!-- page 183 -->

### Example: Detecting potential data exfiltration through upload asymmetry

An administrator wants to find unsanctioned applications that are sending far more data out of the network than they are receiving, a common indicator of data exfiltration or unmanaged cloud backup.

The workflow uses the *Data exfiltration* time-series chart to spot the asymmetry, the classification filter to isolate unsanctioned traffic, and the distribution chart drill-down to identify the responsible application and its sessions.

### Topology

Client traffic is inspected by an Application Control profile on the firewall policy. Application logs feed the FortiView Applications dashboard.

<!-- page 184 -->

### Prerequisites

- An *Application Control* profile applied to the firewall policy governing client traffic.

- A logging device configured and enabled.

- *Traffic logging enabled* on that firewall policy.

- Application classification rules configured, so applications are reported as sanctioned or unsanctioned rather than unclassified.

### Configuration

**1.** Apply application control to the policy: **a.** Go to *Security Profiles > Application Control* and create a profile that monitors all applications, including GenAI applications. **b.** Go to *Policy & Objects > Firewall Policy* and edit the policy governing client traffic. **c.** Under *Security Profiles*, enable *Application Control* and select the profile. **d.** Under *Logging Options*, enable traffic logging. **e.** Click *OK*. **2.** Classify applications as sanctioned or unsanctioned: **a.** Go to *Security Profiles > Application Control > Application Signatures > Classification Rules*. **b.** Add rules marking the applications your organization approves as *sanctioned*, for example, Microsoft Copilot as a sanctioned GenAI tool. **c.** Add rules marking the applications your organization does not approve as *unsanctioned*, for example, file-sharing or GenAI services outside policy, such as Dropbox or an unapproved chat assistant. Applications with no rule remain *unclassified* and appear as blue nodes. Correct classification is what makes the rest of this workflow meaningful: the sanctioned / unsanctioned split drives the colours, the summary charts, and every classification filter. **3.** Look for upload asymmetry: **a.** Go to *Dashboard > FortiView > Applications*. **b.** Select a historical time range, then click the graph button in the upper-right corner to show the time-series chart. **c.** In the chart selector, choose *Data exfiltration*. **d.** Click every legend entry except *Unsanctioned sent* and *Unsanctioned received*, so only unsanctioned traffic remains plotted. **e.** Hover over a spike to read the sent and received values. In the following example image, unsanctioned applications sent 1.28 GB while receiving only 9.41 MB in the same interval. That asymmetry, large outbound volume with almost nothing returning, is the signal worth investigating.

<!-- page 185 -->

**4.** Confirm the pattern is sustained: **a.** Switch the chart type to *Shadow IT bytes* to see the unsanctioned share of total byte volume over time. **b.** A persistently high unsanctioned share, rather than a single spike, indicates ongoing activity rather than a one-off transfer.

**c.** Optionally, set *Compare with* to *Sessions* to display session count and byte volume together. A small number of sessions moving a large volume of data is a stronger exfiltration indicator than the same volume spread across many sessions.

**5.** Identify the application: **a.** In the distribution chart, open the filter panel and set *Classification* to *Unsanctioned*, then click *Apply*. **b.** Set the traffic metric to *Bytes* so node size reflects data volume. **c.** Click the largest red node to open the application detail panel, which shows the application's risk level, byte volume, and session count with the sent/received and allowed/blocked split.

**6.** Drill down to the sessions: **a.** Select *Drill down* in the detail panel. **b.** Review the application's category, risk, byte volume, and session activity over time, and use the *Source*, *Destination*, and *Policies* tabs to identify which hosts generated the traffic. **c.** Select *View session logs* for the individual session records.

<!-- page 186 -->

### Results / output

The workflow narrows a full-network view down to a specific host and application in six steps:

| **Stage** | **Observation** |
|---|---|
| Data exfiltration chart | Unsanctioned traffic sent 1.28 GB and received 9.41 MB in the same interval. |
| Shadow IT bytes chart | Unsanctioned applications accounted for 86.6% of byte volume, confirming the pattern is sustained rather than a single spike. |
| Distribution chart, filtered to unsanctioned | The largest red node identifies the application responsible for the outbound volume. |
| Application detail panel | Risk level, total bytes, and the sent vs received session split for that application. |
| Drill down | The source host and the individual session logs behind the transfer. |

From here the administrator can act on the finding — for example by blocking the application in the Application Control profile, or by reclassifying it if the traffic turns out to be legitimate.

### Scope and limitations

- The time-series chart is **hidden by default** and applies only to a **historical** time range.

- The time-series chart does **not** participate in filtering. It always shows the full dataset for the selected time range.

- A maximum of **two metrics** can be compared at once in the time-series chart.

- The **Application Summary** charts are not affected by filters or hidden applications, by design.

- The flat **table view** is no longer available at the top level of these dashboards. Table data remains available at the drill-down levels.

## FortiView AI widgets

Aggregated FortiView AI application information can be monitored in the *FortiView AI Applications* and *FortiView* *AI Use Cases* widgets:

- The *FortiView AI Applications* widget displays top traffic sessions aggregated by AI application and includes information on *Risk*, *AI model*, *Sessions*, and so on. Selecting *Drill Down* on an *Application* will display

<!-- page 187 -->

specific information, such as *Users*, *Use Cases*, and *Data Center Locations*.

- The FortiView AI Use Cases widget displays top traffic sessions aggregated by AI use case and includes information on *Use Case*, *Application*, *Sessions*, and so on. Selecting *Drill Down* on an *Application* will display specific information, such as *Users*, *Applications*, and *Data Center Locations*.

See Editing dashboards of widgets and monitors on page 208 for information about adding monitors and widgets.

## FortiView sources

The *Dashboard > FortiView > Sources* monitor displays top sources sorted by Bytes, Sessions or Threat Score. The information can be displayed in real time or historical views. You can use the monitor to create or edit a firewall device address or IP address definitions, quarantine hosts, and temporarily or permanently ban IPs.

**To add a firewall device or IP address:**

**1.** In the table, hover over the source or device MAC address. An information window opens.

**2.** Click *Firewall Address > Create Firewall Device Address* or *Firewall Address > Create Firewall IP Address*. The *New Address* pane opens. **3.** Configure the address settings as needed, then click *OK*.

<!-- page 188 -->

Use the *Name* field to assign a descriptive name to a device so it is easier to find it in the *Device* column. After you finish configuring the device, refresh the page to see the new name in the monitor.

**To quarantine a host:**

**1.** In the table, hover over the source or device MAC address. An information window opens. **2.** Click *Quarantine > Quarantine Host*. The *Quarantine Host* dialog is displayed. **3.** Configure the quarantine settings, then click *OK*.

**To ban an IP address:**

**1.** In the table, hover over the source or device MAC address. An information window opens. **2.** Click *Quarantine > Ban IP* . The *Ban IP* dialog is displayed. **3.** Configure the ban IP settings, then click *OK*.

## FortiView Sessions

The *Dashboard > FortiView > Sessions* monitor displays *Top Sessions* by traffic source and can be used to end sessions.

<!-- page 189 -->

The session table displayed on the *Dashboard > FortiView > Sessions* monitor is useful when verifying open connections. For example, if you have a web browser open to browse the Fortinet website, you would expect a session entry from your computer on port 80 to the IP address for the Fortinet website. You can also use a session table to investigate why there are too many sessions for FortiOS to process.

You can filter the sessions displayed in the session table by setting up the available filtering options.

**To filter sessions in the session table:**

**1.** Click on the *Add Filter* button at the top of the session table. **2.** Select the required filtering option. The session table updates to the filter selection.

**3.** You may add one or more filters depending upon your requirements. To add more filters, repeat the above steps for a different set of filters.

<!-- page 190 -->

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

<!-- page 191 -->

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

**To add a firewall object monitor in the GUI:**

**1.** Go to *Dashboard > FortiView*. **2.** Click *Add tab*. The *Add dashboard tab* window opens.

<!-- page 192 -->

**3.** Enter a name for the tab. **4.** Select *Monitor* and click *Choose monitor*. The *Add monitor* pane is displayed. **5.** In the *Search* field, type *FortiView Destination Firewall Objects* and click the *Add* button next to the dashboard name. **6.** Beside *FortiGate*, click *Specify* and select the FortiGate(s) from the dropdown. **7.** In the *Data Source* area, select *Best Available Device* or *Specify*. For information, see Using FortiView on page 172. **8.** From the *Time Period* dropdown, select the time period. Select *now* for real-time information, or (*1 hour*, *24* *hours*, and *7 days*) for historical information. **9.** From the *Sort By* dropdown, select *Bytes*, *Sessions*, *Bandwidth*, or *Packets*. **10.** Click *OK*. **11.** Click *OK*. The monitor tab is added to the dashboard.

**To drill down Firewall Objects:**

**1.** Go to *Dashboard > FortiView > FortiView Source Firewall Objects* or *FortiView Destination Firewall Objects* to open the monitor. **2.** Select any source or destination object and click *Drill down*. **3.** Click the tabs to sort the sessions.

<!-- page 193 -->

**4.** Select an entry, then click *View session logs* to view the session logs.
