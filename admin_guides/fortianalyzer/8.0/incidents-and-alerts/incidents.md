---
product: "FortiAnalyzer"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/96349350-e847-11f1-831c-8acd96f18539/FortiAnalyzer-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/8.0.3/administration-guide"
chapter: "Incidents & Alerts"
title: "Incidents"
pages: [224, 237]
---

# Incidents

<!-- page 224 -->

Incidents can be created to track and analyze alerts.

Incidents raised from *Alerts* contain alert details, as well as information and actions helpful for administrator analysis. From the incident's analysis page, administrators can assign, edit, export, or delete incidents, view audit history, and manage attached reports, alerts, and comments.

Incidents can be viewed at *Incidents & Alerts > Incidents > Incidents*.

For more information about incidents, see the following topics:

- Raising an incident on page 224

- Managing incidents on page 226

- Analyzing an incident on page 228

- Configuring incident settings on page 232

- Adding reports to an incident on page 232

From *Incidents & Alerts > Incidents*, you can also review incidents and alerts according to the MITRE ATT&CK® and MITRE ATT&CK® ICS matrices. For more information, see MITRE ATT&CK® on page 233.

## Raising an incident

You can raise an incident only from alerts generated for one endpoint.

Incidents can be raised in the following ways:

- In *Incidents & Alerts > Incidents > Incidents*, click *Create New* in the toolbar. This opens the *Create New* *Incident* pane.

- In *Incidents & Alerts > Alerts > All Alerts*, right-click an alert and select *Create New Incident*. This opens the *Create New Incident* pane with the applicable fields filled in, such as the *Affected Endpoint*.

<!-- page 225 -->

The following is a description of the options available in the *Create New Incident* pane.

| **Option** | **Description** |
|---|---|
| **Incident Name** | Enter a name for the incident. |
| **Incident Category** | Select a category from the dropdown list. |
| **MITRE Tech ID** | Select the MITRE ATT&CK technique ID(s) that the incident may correspond to. The techniques are organized in the list according to their MITRE domain and tactic. The incident will be included in count for the MITRE ATT&CK matrix. For more information, see MITRE ATT&CK® on page 233. |
| **Severity** | Select a severity level from the dropdown list. |
| **Status** | Select a status from the dropdown list. |
| **Affected Endpoint** | In the *Raise Incident* pane, the affected endpoint is filled in and cannot be changed. In the *Create New Incident* pane, select the affected endpoint from the dropdown list. |
| **Description** | Enter a description. |
| **Assigned To** | The admin account to which the incident is assigned. |

### Automatically created incidents

Incidents can also be automatically created when:

- an alert handler is configured to automatically create an incident when triggered.

- the alert grouping feature is enabled to generate incidents to group alerts of specified severity level with the same target.

- the *Automated Correlation Threat Hunting* playbook is run after the *Malicious IP Intrusion Detection* alert handler is triggered.

The *Automatically Create Incident* (`auto-raise-incident`) alert handler option has high priority. When it is enabled, triggering the handler will cause it to create an incident according to the `auto-raise-incident` option, not according to alert grouping or the automated correlation threat hunting playbook.

**To automatically create incidents when alerts are triggered from a specific alert handler:**

**1.** In an alert handler configuration, enable the option to *Automatically Create Incident*. Once the handler triggers an alert, a new incident is created with the name as `<Handler Name>: <alert` `subject>`. If there are new alerts with same subject, they will be directly attached to the same incident. A new incident is created if the alert has a new subject, or if the existing incident's status has changed to *Closed*. In the *Incidents* pane, these incidents display `<alertid>/Auto-Raised` in the *Incident Reporter* column.

For more information about configuring alert handlers, see Creating a custom alert handler on page 325.

<!-- page 226 -->

The *Automatically Create Incident* option is enabled in some predefined alert handlers. For example, many Outbreak Alert handlers from FortiGuard will automatically create incidents to ensure steps are completed for remediation.

**To automatically create incidents by grouping alerts:**

The alert grouping feature is enabled by default to automatically raise an incident to group alerts with severity greater than or equal to `critical` when they share the same target.

**1.** In the FortiAnalyzer CLI, configure the following setting:

```
config system log alert
   set min-severity-to-raise-incident-by-grouping {critical | high | none}
end
```

| **Variable** | **Description** |
|---|---|
| min-severity-to-raise- incident-by-grouping {critical \| high \| none} | Set the minimum severity to raise incident by grouping (default = critical). • `critical`: Raise incident by grouping alerts when alert-severity is critical. • `high`: Raise incident by grouping alerts when alert-severity is critical or high. • `none`: Do not raise incident by grouping alerts. |

When set to `critical` or `high`, alerts with the set severity will create an incident if have target(s). New alerts with the same target will then be attached to the created incident. If an incident is created with two targets in the initial alert (such as A,B), the next alerts with [A] or [B] as the target will be added to the existing incident.

After closing an incident that was automatically created for grouping alerts, a new incident will be created when a new alert has the same target as the closed incident.

**To automatically create incidents to correlate threats for malicious IP detection:**

The *Automated Correlation Threat Hunting* playbook automatically creates incidents when the *Malicious IP* *Intrusion Detection* alert handler is triggered. For more information, see Malicious IP intrusion alert handler on page 317.

## Managing incidents

You can review created incidents in *Incidents & Alerts > Incidents > Incidents*. The incidents are displayed in a table view.

There are three charts displayed above the table:

- *Severity*

- *Status*

- *Category*

By default, the *Show Charts* toggle is enabled. You can select which charts appear by selecting them in the *Show Charts* dropdown, or you can hide all the charts by disabling the *Show Charts* toggle.

<!-- page 227 -->

Mouse over the charts to see more information in a tooltip. Click a section of a chart to filter the charts and the table by that information. You can apply multiple filters across the charts. Once filtered, a filter icon appears next to the chart title; click the filter icon to remove the filter. You can also filter the table by the time frame dropdown in the toolbar.

In the table view, you can use the *Incident Reporter* column to identify if an incident was manually created or if it was created automatically. If it was created automatically, the incident reporter will be the name of the playbook or alert handler that generated the incident. For more information about automatically creating incidents from alert handlers, see Creating a custom alert handler on page 325.

You can perform the following actions from the toolbar:

- Create a new incident

- Edit an incident

- Delete incidents

- Enrich an indicator within the incident

- Block or unblock an indicator within the incident

- Export an incident's analysis

- Export the incident table view as a CSV

- Edit the incident settings

**To create an incident:**

See Raising an incident on page 224.

**To edit an incident:**

**1.** Go to *Incidents & Alerts > Incidents > Incidents*. **2.** Select or right-click an incident and click *Edit*. The *Edit Incident* pane displays. **3.** Edit the incident. For more information about the available options, see Raising an incident on page 224. The *Incident* *Number*, *Incident Date / Time*, and *Affected Endpoint* cannot be edited. Incidents can also be edited from their *Analysis* page. See Analyzing an incident on page 228.

**To delete an incident:**

**1.** Go to *Incidents & Alerts > Incidents > Incidents*. **2.** Select or right-click an incident and click *Delete*. You can also select multiple incidents to delete them at the same time. If you do not select any incidents, the option to *Delete All* is available in the toolbar. The *Delete Incident* dialog displays. **3.** To confirm the action, click *OK*.

**To enrich an indicator within the incident:**

**1.** Go to *Incidents & Alerts > Incidents > Incidents*. **2.** Select or right-click an incident with an indicator and click *Enrich*.

<!-- page 228 -->

If there is no indicator for the incident, the option will be grayed out.

For more information, see Indicator enrichment on page 371.

**To block an indicator within the incident:**

**1.** Go to *Incidents & Alerts > Incidents > Incidents*. **2.** Select or right-click an incident with a suspicious indicator and click *Block*. If there is no indicator for the incident or there is no authorized FortiManager connector, the option will be grayed out.

You can also unblock indicators from the *Incidents* pane. For more information about blocking or unblocking indicators, see Blocking indicators on page 372.

**To export an incident's analysis:**

**1.** Go to *Incidents & Alerts > Incidents > Incidents*. **2.** Select an incident, and click *More > Export*. You can also right-click an incident, and click *Export*. **3.** In the *Export Incident* pane, review the preview for the export. The export includes the incident summary, alerts, comments, and endpoints. **4.** Toggle *Include Alerts* according to your needs. **5.** Set the *Maximum Rows* for tables in the export. The default is `100`. **6.** Click *Export HTML* or *Export PDF*. The file is saved to the management computer.

**To export the incident table view:**

**1.** Go to *Incidents & Alerts > Incidents > Incidents*. **2.** Using the charts and the time period dropdown, filter the table according to your needs. **3.** Click *More > Export Table as CSV*. The CSV is saved to the management computer.

## Analyzing an incident

In *Incidents & Alerts > Incidents > Incidents*, select an incident or right-click an incident and select *Analysis*. Alternatively, you can double-click an incident to open the *Incident Analysis* pane. The *Incident Analysis* pane displays the incident's affected endpoint and user, audit history, attached alerts, reports, comments, and more.

Some features of incident analysis are only available with the applicable license.

You can perform the following actions from the toolbar in the *Incident Analysis* pane:

| **Action** | **Description** |
|---|---|
| **Edit Layout** | Edit the layout of the widgets. |
| **Action** | **Description** |
|  | You can toggle and resize widgets according to your needs. Select the number of *Columns* to use for the layout. Use *Undo* and *Redo* as you make your changes to the layout. Click *Save* to save the changes, or *Reset* to reset to the defaults. |
| **Export Incident** | Export the incident analysis as HTML or PDF. In the *Export Incident* pane, you can review a preview of the export. You can toggle to *Include Alerts* and set the *Maximum Rows* for tables in the export in this pane as well. |
| **Enrich** | Enrich an indicator within the incident. For more information, see Indicator enrichment on page 371. |
| **Block/Unblock** | Block or unblock an indicator within the incident. For more information, see Blocking indicators on page 372. |
| **Execute Playbook** | Select a playbook to execute. In the *Select Playbook to Run* pane, you can select a playbook from the table view and click *Run*. If there are configurable parameters for the playbook, you will be asked to configure them in the *Manually Run Playbook* dialog. Once run, the *Playbook Tasks* dialog displays the live progress of the playbook job, including the job details, a timeline, and the raw log information. |
| **Run Report** | Run a report against the affected endpoint. In the *Run Report* pane, select the *Endpoint*, *Report*, and *Time Period*. Only reports with *Auto Cache* and *Extended Log Filtering* enabled can be run from an incident. For more information, see Reports Settings tab on page 477. To attach the report to the incident, see Adding reports to an incident on page 232. |
| **Quarantine** | Quarantine the affected endpoint. In the *Quarantine Endpoint* dialog, select the *Endpoint* and the *Connector*. |
| **Refresh** | Refresh the widgets. |

<!-- page 229 -->

The *Incident Analysis* pane includes the following widgets:

| **Widget** | **Description** |
|---|---|
| **Incident Summary** | General information about the incident. You can review and modify the following information: • **Incident Number**: The unique incident ID. This is displayed, but cannot be modified. • **Incident Name**: The name of the incident. • **Incident Date/Time**: The date and time that the incident was created. This is displayed, but cannot be modified. • **Incident Update Date/Time**: The date and time that the incident was |
| **Widget** | **Description** |
|  | last updated. This is displayed, but cannot be modified. • **Incident Category**: The incident category, including *Unauthorized* *Access*, *Denial of Service (DoS)*, *Malicious Code*, *Improper Usage*, *Scans/Probes/Attempted Access*, and *Uncategorized*. • **MITRE Tech ID**: The techniques associated with the incident. These can be added via the dropdown list, which organizes the techniques by domain and tactic. • **Severity**: The severity of the incident, including *High*, *Medium*, and *Low*. • **Status**: The current status of the incident, including *New*, *Analysis*, *Response*, *Closed: Remediated*, and *Closed: False Positive*. • **Affected Endpoint**: The endpoint associated with this incident. This is displayed, but cannot be modified. • **Description**: A description of the incident provided by the administrator. • **Assigned To**: A dropdown menu of administrators to which the incident can be assigned. After making modifications, click *Update* to save your changes. |
| **Affected Endpoint/User** | Information about the affected endpoint/user. When multiple endpoints/users are associated with the incident, the total number is displayed and you can click the forward or backwards arrow on the tile to cycle between them. |
| **Comments** | Displays comments made by administrators for this incident with a timestamp. The most recent comments appear at the top of the list. Enter a comment and click *POST* to create a new comment. Existing comments can be edited and deleted by administrators. |
| **Affected Assets** | Displays affected asset(s) in a table view. Includes the endpoint, user, IP address, and MAC address of the asset. Click a user in the *User* column to display endpoint information in a separate dialog. |
| **Incident Timeline** | The timeline of the alerts raised for the incident. Scroll using your mouse wheel to change the displayed time frame. Mouse over the alert to display a tooltip of its details. |
| **Alerts** | Displays the alerts that have been raised for this incident in a table view. You can use the search bar to search for alerts; toggle *Match Case* and *Use* *Regular Expression* using the icons in the search bar. When FortiAnalyzer has a valid license for the FortiTIP service, click the hyperlink in the *Outbreak Name* column to open the FortiTIP instance with the outbreak information. This includes a summary, outbreak details, hunt rules, mitigations, and more. For more information, see FortiTIP service integration on page 396. You can perform the following actions after selecting an alert: |
| **Widget** | **Description** |
|  | • **View Logs**: Open the *View Logs* pane, display the related logs for the alert in a table view. • **Search in Log View**: Open *Log View* filtered by the alert in a new tab. • **Suppress**: Suppress this alert and identical or similar alerts according to suppression criteria. See Suppressing alerts on page 253. • **Delete**: Delete the alert. |
| **Audit History** | Displays the history of changes made to an incident, including the user who made the change and information about the type of change that was made. Click *Expand All* to see additional details. |
| **Executed Playbooks** | The history of executed playbooks related to the incident. Click *Execute Playbook* to run a playbook configured with the *On_Demand* trigger. See Automation on page 401. Click a record for an executed playbook to view the , the *Playbook Tasks* dialog, which displays the job details, a timeline of the playbook execution, and the raw log information. |
| **Indicators** | Displays indicators attached to an incident from FortiGuard, FortiMail, or alert handlers. Hover your mouse over an indicator to view detailed information from FortiGuard or click *Details* under *Results* to view information from FortiMail including sender reputation and email statistics. Indicator information can be attached to incidents using the FortiGuard and FortiMail connector in playbooks, or when an incident is created from an alert that includes indicators identified in the alert handler. You can enrich or block indicators from this widget. |
| **Reports** | Attach and manage reports related to this incident. The reports are displayed in a table view, listing the report name, format, time range, and devices. See Adding reports to an incident on page 232. |
| **Processes** | Displays endpoint processes associated with this incident including the process ID, process path, and network connection. Select a time period to view by choosing a snapshot from the snapshot dropdown. Processes can be displayed in a table format or as raw data. |
| **Software** | Displays endpoint software associated with this incident including the software, installation path, and installation time. Select a time period to view by choosing a snapshot from the snapshot dropdown. Software can be displayed in a table format or as raw data. |
| **Vulnerabilities** | Displays endpoint vulnerabilities associated with this incident including the vulnerability name, ID, severity, and category. |
| **Widget** | **Description** |
|  | Select a time period to view by choosing a snapshot from the snapshot dropdown. Vulnerabilities can be displayed in a table format or as raw data. |

<!-- page 230 -->

<!-- page 231 -->

<!-- page 232 -->

## Configuring incident settings

To configure incident settings, go to *Incidents & Alerts > Incidents > Settings*.

When an incident is created, updated, or deleted, you can send a notification to external platforms using selected fabric connectors. To create fabric connectors to external platforms, such as ServiceNow or MS Teams, see Configuring ITSM connectors on page 419.

**To configure incident notification settings:**

**1.** Go to *Incidents & Alerts > Incidents > Incidents*. **2.** Click *More > Settings*. **3.** Select a *Fabric Connector* from the dropdown list. **4.** Select which notifications you want to receive:

- *Send notification when new incident is created.* Incidents in New status will not trigger notification.

- *Send notification when new incident is updated.*

- *Send notification when new incident is deleted.* **5.** To add more fabric connectors, click *Create New* and repeat the above steps to configure notification settings.

## Adding reports to an incident

Reports can be attached to incidents to include historical data relevant to that incident.

Reports can be added to incidents through the following methods:

**1.** Reports can be manually added by an admin from the *Reports* module or from the incident's *Incident* *Analysis* pane. **2.** Reports can be automatically added to an incident by a playbook. See Automation on page 401.

Once a report has been attached to an incident, it can be viewed, managed, and downloaded from the *Reports* widget on the incident's *Incident Analysis* pane. Multiple reports can be attached to a single incident.

**To attach reports from an incident:**

**1.** Go to *Incidents & Alerts > Incidents > Incidents*. **2.** Select an incident or right-click and select *Analysis*. The *Incident Analysis* pane displays. **3.** In the *Reports* widget, and click *Add*.

<!-- page 233 -->

**4.** Select one or more previously generated reports, and click *OK*.

**To attach reports from Reports:**

**1.** Go to *Reports > Generated Reports*. **2.** Right-click on a report, and select *Add to Existing Incident*. If you select *Create New Incident*, the you can create a new incident with the report attached. For information about the fields in the *Create New Incident* dialog, see Raising an incident on page 224. **3.** Select an incident from the list, and click *OK*.

## MITRE ATT&CK®

MITRE (MIT Research Establishment) ATT&CK (Adversarial Tactics, Techniques, and Common Knowledge) is a framework for handling cyber threats. This framework consists of tactics and techniques organized into matrices. With the appropriate license, you can leverage these matrices in the FortiAnalyzer GUI:

- *Incidents & Alerts > Incidents > MITRE ATT&CK®*

- *Incidents & Alerts > Incidents > MITRE ATT&CK® ICS*

The column headers in the MITRE ATT&CK matrices are tactics, and the tiles within these columns are the relevant techniques.

FortiAnalyzer associates incident and alert information with the relevant tactics and techniques. FortiAnalyzer also displays coverage in the MITRE ATT&CK matrices, so you can determine which alert handlers help to cover specific tactics and techniques.

The *MITRE Tech ID* field in alert handlers is used to associate the handlers and their resulting alerts to the correct tactic and technique. For more information about configuring alert handlers, see Creating a custom alert handler on page 325 and Creating a custom correlation handler on page 331.

This topic explains the two options available in *MITRE ATT&CK®* and *MITRE ATT&CK® ICS*:

- Attack

- Coverage

The examples displayed below are for the *MITRE ATT&CK®* pane, but the same functionality exists for the *MITRE ATT&CK® ICS* pane.

The OT Security Service is required for FortiAnalyzer to use all functionality in the *MITRE ATT&CK® ICS* pane. For more information about this service, see the FortiAnalyzer Datasheet.

**Attack**

You can review incident and alert information organized within the MITRE ATT&CK matrices from the *Attack* tab. Each technique includes a hyperlink to the relevant information at https://attack.mitre.org/techniques. You can filter the matrices using the time frame dropdown, and you can refresh the matrices as needed.

<!-- page 234 -->

If there are alerts associated with the technique, an icon and count displays on the tile. A separate icon and count displays for the associated incidents as well. Mouse over the tile to display the information in a tooltip. If there are sub-techniques, the tooltip breaks down which sub-technique the alerts and incidents are associated with.

Double-click a tile with associated alerts or incidents to open a pane for that technique. In this pane, you can toggle between table views for *Alerts* and *Incidents*.

The table view for *Alerts* includes the following information:

| **Column** | **Description** |
|---|---|
| **Alert Handler** | The alert handler that generated the alert(s). |
| **Severity** | The severity of the alert(s). |
| **Technique** | The technique or sub-technique related to the alert(s). |
| **Affected Endpoints** | The number of affected devices. Click the count for affected endpoints to open another pane with the list of endpoints found in the alerts. |
| **Event Count** | The alert count related to that alert handler and technique or sub- technique. Click the alert count to open the *Incident & Alerts > Alerts > All Alerts* pane in a new tab. It is filtered by the selected handler and time range from the matrix. For more information, see Alerts on page 237. |

<!-- page 235 -->

The table view for *Incidents* includes following information:

| **Column** | **Description** |
|---|---|
| **Severity** | The severity of the incident(s). |
| **Description** | The description for the incident. |
| **Technique** | The technique or sub-technique related to the incident(s). |
| **Affected Endpoints** | The number of affected endpoints. Click the count for affected endpoints to open another pane with the list of endpoints found in the incidents. |
| **Incidents** | The incident count related to that technique or sub-technique. Click the incident count to open the *Incidents & Alerts > Incidents >* *Incidents* pane in a new tab. It is filtered by incidents of the selected technique. For more information, see Incidents on page 224. |

<!-- page 236 -->

If there are no alerts or incidents associated with a technique but it has at least one alert handler, a covered icon displays on the tile. Mouse over the tile to display the number of alert handlers and the list of sub-techniques in a tooltip. To review the coverage in more detail, go to the *Coverage* tab. See Coverage.

If there are no alerts, incidents, or alert handlers associated with a technique, the tile will not display any icons and the mouse-over tooltip will not be available.

**Coverage**

You can review alert handler coverage according to the MITRE ATT&CK matrices from the *Coverage* tab. Each technique includes a hyperlink to the relevant information at https://attack.mitre.org/techniques. You can refresh the matrices as needed.

When a basic or correlation alert handler is associated with a technique, it will be included as part of the coverage for that technique. The tile displays an icon and count for associated alert handlers. Mouse over the tile to display the information in a tooltip. This includes the total alert handler count and a breakdown of the count for each sub-technique, if they are available.

One alert handler can be associated to multiple techniques and sub-techniques.

Click a tile with coverage to open a table view of alert handlers for that technique. The table includes the following information:

| **Column** | **Description** |
|---|---|
| **State** | The state of the alert handler: *Enabled* or *Disabled*. |
| **Alert Handlers** | The name of the alert handler. Click the name to view the alert handler configuration. You can edit the *Status*, *MITRE Domain*, and *MITRE Tech ID* from this pane, if needed. After updating the coverage for an alert handler, refresh the *MITRE* *ATT&CK®* matrix to display the changes. |
| **Column** | **Description** |
| **Description** | The description of the alert handler. |
| **Technique** | The technique or sub-technique(s) associated with the alert handler. If there are multiple sub-techniques associated with the alert handler, the count will be provided in this column. Click the count to display which sub- techniques are associated with the alert handler. |

<!-- page 237 -->

If there are no alert handlers associated with a technique, *Enabled* or *Disabled*, the tile will not display any icons and the mouse-over tooltip will not be available.
