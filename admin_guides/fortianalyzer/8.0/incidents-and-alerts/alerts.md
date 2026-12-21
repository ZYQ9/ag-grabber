---
product: "FortiAnalyzer"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/96349350-e847-11f1-831c-8acd96f18539/FortiAnalyzer-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/8.0.3/administration-guide"
chapter: "Incidents & Alerts"
title: "Alerts"
pages: [237, 256]
---

# Alerts

<!-- page 237 -->

After alert handlers start generating alerts, view alertand alert details in *Incidents & Alerts > Alerts*.

When rebuilding the SQL database, you might not see a complete list of historical alerts. However, you can always see alerts in real-time logs. You can view the status of the SQL rebuild by checking the *Rebuilding DB* status in the *Notification Center*.

<!-- page 238 -->

## Explorer

The *Explorer* pane allows you to efficiently monitor alerts using a timeline and quick filters.

You can perform the following actions from the toolbar:

| **Option** | **Description** |
|---|---|
| **Devices** | Select devices from the dropdown to filter the pane. |
| **Time Period** | Select a time period to filter the pane. Select *Custom* to specify a time period not in the dropdown list. |
| **Refresh** | Click to manually refresh the pane. From the dropdown, you can select an automatic refresh interval. |
| **View Options** | Toggle visibility for the timeline and quick filters. |

The *Explorer* pane includes the following sections:

| **Section** | **Description** |
|---|---|
| **Timeline** | Displays the number of alerts by severity in a stacked bar chart on a timeline. A legend for the severity displays next to the timeline. You can click a severity level in the legend or on the bar chart to filter the pane by that severity level. Click the severity level again to remove the filter. The timeline is disabled by default. You can enable it from the *View Options* dropdown. |
| **Section** | **Description** |
| **Quick Filters** | Displays the available values to filter the pane by according to the following fields: • *Alert*: Displays the specific type or name of the triggered security alert. • *Host*: Identifies the specific device or asset where the event was originally detected or logged. • *Source*: Shows the originating IP address or hostname that initiated the activity or traffic. • *Target*: Specifies the destination IP address, hostname, or system that the event was directed toward. • *User*: Indicates the specific username or account identity associated with the activity captured in the event. The available values are impacted by the device, time period, and quick filters that are already set in the pane. The total number of records is displayed at the top of the quick filter. Click a value in the quick filter widgets to filter the pane by that value. Click multiple values to apply the filters with an AND relationship. You can use the *Search filter* bar in the quick filter widgets to find specific values. To remove filters, click the X in the search bar for the quick filter widget. The quick filters are enabled by default. You can disable the quick filters individually from the *View Options* dropdown. |
| **Related Alerts** | Displays the alerts in a table view. Use the search bar to find specific alerts in the table. You can perform the following actions on the alerts: **Action** **Description** **Details** Open the page that includes Alert Details, Triggering Logs, Timeline tabs and Action button. **Search in Log View** Open *Log View* in a separate tab, filtered to display all logs associated with the alert. **Create New** **Incident** Create a new incident from the alert. See Raising an incident on page 224. **Add to Existing** **Incident** Attach the alert to an existing incident. In the *Attach to Incident* dialog, enter an incident number or select an incident from the table and click *OK*. **Suppress** Suppress this alert and identical or similar alerts according to suppression criteria. For more information, see Suppressing alerts on page 253. |

| **Action** | **Description** |
|---|---|
| **Details** | Open the page that includes Alert Details, Triggering Logs, Timeline tabs and Action button. |
| **Search in Log View** | Open *Log View* in a separate tab, filtered to display all logs associated with the alert. |
| **Create New** **Incident** | Create a new incident from the alert. See Raising an incident on page 224. |
| **Add to Existing** **Incident** | Attach the alert to an existing incident. In the *Attach to Incident* dialog, enter an incident number or select an incident from the table and click *OK*. |
| **Suppress** | Suppress this alert and identical or similar alerts according to suppression criteria. For more information, see Suppressing alerts on page 253. |

<!-- page 239 -->

When applicable, the risk score will appear next to the endpoint or user in the quick filters and related alerts table.

The following columns are available for the *Related Alerts* table view:

<!-- page 240 -->

| **Column** | **Description** |
|---|---|
| **Severity** | The alert severity level. |
| **Last Occured** | How long ago the most recent log occured related to the alert. |
| **Alert** | The alert subject line. |
| **Endpoint** | The affected endpoint. |
| **Source** | The source of the alert activity. This is the actor or system that initiated the action; it could be a user, IP, device, or process. See additional explanation below the table. |
| **Target** | The affected target. This could be a device, user, service, or file. See additional explanation below the table. |
| **User** | The affected user. |
| **Alert Type** | The alert type, such as *Traffic*. |
| **Alert Status** | The alert status, such as *Unhandled* or *Mitigated*. |
| **Details** | A breakdown of target IPs and endpoints. |
| **Device Name** | The device that sent logs to trigger the alert. |
| **Rule** | The rule that triggered the alert. |
| **Alert Handler** | The alert handler containing the rule that triggered the alert. |

The *Source* and *Target* fields can support incident triage and prioritization. They can help determine if a threat is external or internal, and they make it easier to understand the attack impact and intent.

Examples:

- If a hacker tries to break into a server: *Source* = hacker’s IP or device *Target* = the server

- If a user logs into a system: *Source* = the user *Target* = the system being accessed

FortiAnalyzer assigns the *Source* and *Target* based on the group-by fields in the triggered alert handler.

- *Source*: source IP, source user, process name

- *Target*: destination IP, target host, affected user or object

For more information about alert handler configuration, see Creating a custom alert handler on page 325.

<!-- page 241 -->

### Alert details pane

You can double-click a record in the *Related Alerts* table to open an alert details pane.

This pane is named after the alert, and it displays with the following tabs:

| **Tab** | **Description** |
|---|---|
| **Alert Details** | Displays the alert details in a formatted view. You can toggle to view the raw JSON. You can use the search bar to find specific information within the alert details. At the bottom of the *Formatted View*, you can add or edit a *Note* for the alert. In the *Formatted View*, you can click the value in the *Endpoint* field to display the endpoint details pane. For more information about this pane, see Asset List on page 196. |

> In the *Formatted View*, you can click the value in the *Endpoint* field to display the endpoint details pane. For more information about this pane, see Asset List on page 196.

| **Triage agent** | The triage agent is available with a valid license for FortiAI. For more information, see Alert triage agent on page 244. |
|---|---|
| **Triggering Logs** | Displays a sample of logs that triggered the alert. You can view the log details in this tab. |
| **Timeline** | Displays a timeline for related alerts. From the *Entity* dropdown, select the entity/entities to include in the timeline. Click alerts in the timeline to open the alert details pane. |

<!-- page 242 -->

The *Actions* dropdown in this pane includes the same actions as available from the *Related Alerts* table. See Related Alerts above.

To support investigation, you can also access the alert details pane from endpoints and users in the *Asset* *Identity List*. For more information, see Asset List on page 196 and Identity List on page 201.

## All Alerts

To view all the alerts, go to *Incidents & Alerts > Alerts > All Alerts*.

You can perform the following actions from the toolbar:

| **Action** | **Description** |
|---|---|
| **Create Custom View** | Save the current view including filter settings, device selection, and time period. See Creating custom views on page 255. |
| **Devices** | Select devices from the dropdown to filter the table view. |
| **Time Period** | Select a time period to filter the table view. Select *Custom* to specify a time period not in the dropdown list. |
| **Show Acknowledged** | Enable to include acknowledged alerts in the table view. See Acknowledging alerts on page 252. |
| **Show External** | Enable to include external alerts in the table view. You must configure alert collectors for external alerts. See Alert collectors on page 361. |
| **Collapse All/Expand All** | Click to expand or collapse the alert details displayed in the table view. |
| **Refresh** | Click to manually refresh the table view. |
| **Action** | **Description** |
|  | Alternatively, from the dropdown, you can specify an automatic refresh interval for the table view. |
| **Save CSV** | Click to download the current table view of alerts in a CSV file. |
| **Filters** | Enter filters for the table view. See Filtering alerts on page 249. |
| **Column Settings** | Select which columns are displayed for the table view. |

<!-- page 243 -->

By right-clicking an alert in the table view, you can perform the following actions from the shortcut menu:

| **Action** | **Description** |
|---|---|
| **Acknowledge** | Acknowledge the alert. See Acknowledging alerts on page 252. |
| **Comment** | Enter a comment for the alert. The comment is displayed in the *Comment* column, which can be added to the table view from *Column Settings*. |
| **Assign To** | Select an admin to assign the alert to. The assigned admin is displayed in the *Assigned To* column, which can be added to the table view from *Column* *Settings*. |
| **Suppress** | Suppress this alert and identical or similar alerts according to suppression criteria. For more information, see Suppressing alerts on page 253. |
| **View Logs** | Open a table view of sampled logs associated with the alert. For example, if there are 20 associated logs that triggered the alert under the same conditions, only one sample log display in the *View Logs* pane. To view all logs associated with the alert, use *Search in Log View*. |
| **Search in Log View** | Open *Log View* in a separate tab, filtered to display all logs associated with the alert. |
| **Create New Incident** | Create a new incident from the alert. See Raising an incident on page 224. |
| **Add to Existing Incident** | Attach the alert to an existing incident. In the *Attach to Incident* dialog, enter an incident number or select an incident from the table and click *OK*. |
| **Filter by <criteria> =** | Filter for alerts that are equal to the criteria that you right-clicked in the table view. See Filtering alerts on page 249. |
| **Filter by <criteria> !=** | Filter for alerts that are not equal to the criteria that you right-clicked in the table view. See Filtering alerts on page 249. |

In addition to the actions describe above, you can also click the hyperlinks in the alert monitor to view more information. The table below lists applicable default columns with hyperlinks:

<!-- page 244 -->

| **Column** | **Hyperlink description** |
|---|---|
| **Alert** | If applicable, click the hyperlink to view the *Endpoint Information* dialog. In this dialog, you can click the endpoint name to open the *Asset Identity List* filtered by that endpoint. The *Asset* table is displayed by default; you can switch to the Identity table, if needed. For more information, see Asset List on page 196 and Identity List on page 201. |
| **Outbreak Name** | When FortiAnalyzer has a valid license for the FortiTIP service, click the hyperlink to open the FortiTIP instance with the outbreak information. This includes a summary, outbreak details, hunt rules, mitigations, and more. For more information, see FortiTIP service integration on page 396. |
| **Handler** | Click the hyperlink to open the *Edit Alert Handler* pane for that alert handler. The rule that generated the alert will be highlighted. For more information about editing alert handlers, see Creating a custom alert handler on page 325. |

## Alert triage agent

The *Triage Agent* leverages agentic AI to support SOC analysts in triaging alerts and performing next steps from within the FortiAnalyzer GUI. The *Triage Agent* is accessed from within the *Alert details* view, which can be displayed by double-clicking an alert record in *Incidents & Alerts > Alerts*. In the *Alert* details view, go to the *Triage Agent* tab to begin using the agent.

The *Triage Agent* requires a valid license for FortiAI, and can only be used by administrators with appropriate access. For more information, see FortiAI on page 444.

The *Triage Agent* performs predefined steps to triage the selected alert. The output can be viewed live after opening the tab, and all of the information is displayed in panes to represent the flow of steps. Once the *Triage* *Agent* is complete, you can navigate the panes to review the information or export a PDF to share with other SOC analysts.

**Steps performed by the Triage Agent:**

**1. Get Alert Details**: The *Triage Agent* first gets information about the alert type by reviewing the alert details. It then uses a false positive assessment to determine if the alert is a true threat or not and generates a summary and hypotheses for potential causes.

<!-- page 245 -->

In each of the following steps (except for *Get Alert Context*), the *Triage Agent* will re-evaluate these hypotheses and generate new hypotheses based on the further information that has been gathered. **2. Get Triggering Logs**: The *Triage Agent* reviews the logs that triggered the alert, getting the background information for the alert.

**3. Get Entity Details**: The *Triage Agent* gets risk information for the endpoint involved in the alert. This is done using the information in the *Asset Identity Center* pane.

<!-- page 246 -->

**4. Get Alert Context**: The *Triage Agent* gets information on other alerts that have the same endpoints involved.

**5. Triage Analysis**: The *Triage Agent* summarizes and evaluates the findings to provide a triage assessment. Some factors for this assessment include:

- if the associated endpoints/endusers/IPs have severe vulnerabilities, high risk score, and/or high importance.

- if the alert context shows multiple related suspicious activities.

<!-- page 247 -->

- if the information provided by alert details and triggering logs that confirms suspicions. The supporting evidence is provided for review, including the *Confidence Level* of the agent.

**6. Next Steps**: The *Triage Agent* suggests next steps for handling the alert. You can click the buttons to access shortcuts to the suggested actions. These actions can include creating incidents, suppressing further alerts, and more.

Connector actions, such as quarantine endpoint, enrich indicator, and block indicator, will also display for you to use connectors configured in FortiAnalyzer. The tooltip at the top of the *Next Steps* pane will indicate

<!-- page 248 -->

if there are missing connector configurations for the suggested actions. For example:

The *Next Steps* pane also includes a PDF for export (*Save Summary as PDF*), which outlines the information that has been output throughout all steps in the different panes.

## Default alert views

FortiAnalyzer alert handlers apply one or more tags to alerts, allowing the alerts to be grouped into views in *Alerts*. These views are visible in the navigation.

Default views are organized into three view categories under *Incidents & Alerts > Alerts*:

- *By Endpoint*: Provides security alert views from an endpoint perspective.

- *By Threat*: Provides security alert views from a threat perspective.

- *System Events*: Provides alert views which cover device system alerts.

In order for alerts to be displayed in default views, the corresponding alert handler(s) must be enabled. Refer to the chart below for a list of the predefined alert handlers that must be enabled to support each default view:

<!-- page 249 -->

| **View category** | **Default view** | **Required predefined alert handler** |
|---|---|---|
| **By Endpoint** | All Security Events | Displays all alerts within category with enabled handlers |

| Compromised Hosts | Default-Botnet-Communication-Detection-By- Endpoint Default-Compromised Host-Detection-IOC-By- Endpoint |
|---|---|
| Sandbox Detections | Default-Sandbox-Detections-By-Endpoint |
| Malware Activity | Default-Sandbox-Detections-By-Endpoint Default-Malicious-File-Detection-By-Endpoint |
| Ongoing Intrusions | Default-Malicious-Code-Detection-By-Endpoint |
| Malicious Domain/URL Access | Default-Risky-Destination-Detection-By-Endpoint |
| High Risk App Usage | Default-Risky-App-Detection-By-Endpoint |

| **By Threat** | All Security alerts | Displays all alerts within category with enabled handlers |
|---|---|---|

| C&C Call Backs | Default-Botnet-Communication-Detection-By-Threat Default-Compromised Host-Detection-IOC-By- Threat |
|---|---|
| Sandbox Detections | Default-Sandbox-Detections-By-Threat |
| Malware Activity | Default-Sandbox-Detections-By-Threat Default-Malicious-File-Detection-By-Threat |
| Ongoing Intrusions | Default-Malicious-Code-Detection-By-Threat |
| Malicious Domain/URL Access | Default-Risky-Destination-Detection-By-Threat |
| High Risk App Usage | Default-Risky-App-Detection-By-Threat |

| **System Events** | Local Device | Local Device Event |
|---|---|---|

| All | Displays all alerts within category with enabled handlers |
|---|---|
| FortiGate | Default FOS System Events |

Default views can be hidden or disabled. For more information, see Managing default views.

Admins can copy existing views to create custom views. For more information, see Creating custom views.

## Filtering alerts

Filter the *Alerts* using *Add Filter* in the toolbar or by right-clicking an entry and selecting a context-sensitive filter. You can also filter by specific devices or timeframes.

<!-- page 250 -->

**To filter alerts using text mode:**

**1.** Type the filter and its condition. Use the log field names and values. **2.** To add more filters, type the connector (*AND* or *OR*) and then type the next filter.

**To filter alerts using the right-click menu:**

Right-click a filter criteria in the table view and select one of the following:

- *Filter by <criteria> =*: Filter for alerts that are equal to the criteria you selected.

- *Filter by <criteria> !=*: Filter for alerts that are not equal to the criteria you selected.

These options are only available for certain columns.

**To launch Search in Log View from an alert:**

In the alert list, right-click an entry and select *Search in Log View*.

*Log View* will launch with the filter automatically filled in with the following information:

- Log type of the alert

- Time range (the first to the last occurrence of the alert)

- Alert trigger and group by value

## Viewing alert details

In *Alerts*, the tables will display rows in hierarchical structure: there will be parent rows with related child rows when applicable. You can click the expand option in a parent row to reveal the children. The children make up the parent row, but each child row will have its own related logs and alert details. You can review these alert and log details separately. Additionally, you can create incidents from parent rows or from individual child rows according to your needs.

**To view log details for an alert:**

**1.** In *Alerts*, select the child row. **2.** Right-click the row and select *View Logs*. The *View Logs* pane displays. **3.** If there are many logs, you can use the filters to find specific logs that helped to generate the alert.

<!-- page 251 -->

You can find more detailed information about the logs by double-clicking the row. An example is pictured below.

**To view alert details:**

**1.** In *Alerts*, double-click the child row for an alert.

The information in the *Alert Details* pane varies based on the alert. An example is pictured below.

<!-- page 252 -->

### IPS Signature Lookup

You can view IPS signature information from the alert details when they are available by clicking on the link included in the log's *Attack Name* column. You can add the *Attack Name* column to the table using *Column* *Settings*.

After clicking the attack name link, a dialog window appears which includes the IPS signature information. You can click *Show Raw Data* to display the raw information and access additional features including a search option.

## Acknowledging alerts

Acknowledging an alert removes it from the alert list. Select *Show Acknowledged* to view acknowledged alerts.

You can enable the *Acknowledged By* and *Acknowledged Time* columns from the column settings option in the toolbar.

*Acknowledged By* displays the username of the administrator who acknowledged the alert, and *Acknowledged* *Time* displays the time and date that the alert was acknowledged.

**To acknowledge alerts:**

**1.** Go to *Incidents & Alerts > Alerts* and select a dashboard. **2.** In the alert list, select one or more alerts, then right-click and select *Acknowledge*.

## Assigning alerts

Alerts can be assigned to administrators.

To view the administrator assigned to an alert, enable the *Assigned To* column in the table from the column settings option in the toolbar. The *Assigned To* column displays the username of the administrator assigned to the alert.

**To assign an alert:**

**1.** Go to *Incidents & Alerts > Alerts* and select a table view (All Alerts, By Endpoint, By Threat, System Events, or a Custom View). **2.** Expand a parent line to view the children in the table view. **3.** Right-click an alert, and select *Assign To*. The *Assign to Admin* pane displays. **4.** Select a user from the dropdown or select *Assign to Myself*, and click *OK*. When enabled, the *Assigned To* column displays the username of the administrator assigned to the alert.

<!-- page 253 -->

## Suppressing alerts

In some scenarios, FortiAnalyzer alert handlers may be generating many identical alerts, which adds work for SOC analysts to investigate. In scenarios where the cause of these identical alerts has already been identified, the SOC analysts may want to suppress the alerts to avoid excess alerts and unnecessary follow up.

For example:

- **Impossible travel**: When an employee travels, they may access corporate resources from multiple devices, such as a cell phone and a remote PC acting as a jump station. These access attempts, originating from different locations, may trigger impossible travel alerts on FortiAnalyzer that could be suppressed from this user for the appropriate timeframe.

- **High resource usage**: A heavily loaded server may trigger high resource usage alerts, potentially indicating a denial-of-service attack. However, if the cause high resource usage has been identified or the SOC analysts want to reduce alerts while they complete investigation, they may suppress these alerts for an appropriate timeframe.

Alert suppression does not have to completely prevent an alert handler rule from generating alerts. As in the impossible travel example above, the alerts can be suppressed according to specific criteria applied to the rule, such as suppressing only related alerts involving the user that is traveling. When you are suppressing alerts, the suppression criteria is based on the alert selected in the alert monitor or incident. The criteria can also be further configured according to your needs.

**To suppress alerts:**

**1.** Go to *Incidents & Alerts > Alerts* or *Incidents & Alerts > Incidents > Incident Analysis*. In *Alerts*, you can find the appropriate alert by filtering the tables. In the *Incident Analysis* pane, you can find the appropriate alert in the *Alerts* widget. **2.** Right-click the alert and select *Suppress*. The *Suppress Alert* pane displays with the following information populated by default based on the alert:

| **Option** | **Description** |
|---|---|
| **Event** | The alert name. This field cannot be edited. |
| **Handler** | The name of the alert handler that contains the detection rule. This field cannot be edited. |
| **Detection Rule** | The alert handler rule that will be suppressed according to the suppression criteria below. This field is populated with the alert handler rule that triggered the alert. This field cannot be edited. |
| **Suppression Criteria** | The conditions that will prevent alerts from being generated by the alert handler rule; the log data must match all of the conditions to be suppressed. The conditions are prepopulated according to the log data of the alert that you are using to suppress the rule. You can change, add, or remove conditions according to your needs. |
| **Option** | **Description** |

> **Expiry**

| **Date Time** | The expiry date and time for the alert suppression. You can select the date and time for expiry. |
|---|---|

<!-- page 254 -->

**3.** Configure the *Suppression Criteria*.

- To remove a condition, click the X icon in the *Action* column for the condition.

- To add a condition, click a plus (+) icon in the *Action* column for one of the conditions.

- To edit an existing or new condition, select a *Log Field* and *Match Criteria* and then enter a *Value*. Alerts will be suppressed from the alert handler rule when the log data matches all of the configured conditions. **4.** In the *Date Time* field, select an expiry date and time for the alert suppression. **5.** In the *Comment* field, enter a brief explanation for the alert suppression. This field is optional. **6.** Click *OK*. The *Suppress* column in the table view indicates that similar alerts will be suppressed. You can view and edit the suppression criteria by repeating the steps above.

**To filter the alert lists by suppressed alerts:**

**1.** Go to *Incidents & Alerts > Alerts* and select the appropriate table view, such as *All Alerts*. When an alert has been suppressed, the *Suppress* column will display `Suppressed` for that row. Mouse over `Suppressed` to display the expiry date and time in a tooltip. **2.** To filter the table view, right-click `Suppressed` and select one of the following:

- *Filter by Suppress = yes* to display only suppressed alerts.

- *Filter by Suppress != yes* to display only alerts that have not been suppressed. Alternatively, you can manually enter the filter in the search bar above the table.

**To view, edit, or delete alert suppression:**

You can view, edit, and delete alert suppression from the *Alert Handlers*, *Alerts*, and *Incident Analysis* panes. The example below uses *Alerts*.

**1.** Go to *Incidents & Alerts > Alerts* and find the suppressed alert. **2.** In the *Handler* column for the suppressed alert, click the alert handler name. The *Edit Alert Handler* pane displays. In the *Rules* section, each rule has a *Suppression* icon. This icon is only clickable when there is alert suppression configured using alerts generated by the rule. The rule that triggered the alert is highlighted for reference in the GUI. **3.** Click the *Suppression* icon for the rule. The *Suppress* pane displays. The configured alert suppression(s) display in a table view. The table will also display expired alert suppression. From this pane, you can view, edit, and delete alert suppression:

- To view and edit, select the alert suppression and click *Edit*.

- To delete, select the alert suppression and click *Delete*.

<!-- page 255 -->

## Managing default views

Default views in the By Endpoint, By Threat, and System Events view categories can be disabled or copied as a custom view, allowing you to display only the views that are useful to the user.

**To toggle default views:**

**1.** Go to *Incidents & Alerts > Alerts > Toggle Views*. **2.** Select the *Default Views* that should be visible in the GUI navigation. **3.** Click *Save*.

## Creating custom views

**To create a custom view:**

**1.** Go to *Incidents & Alerts > Alerts > All Alerts*. **2.** Add filters that you want to include in the custom view. **3.** Click *Create Custom View*. If you are creating the custom view from another table view, such as *By Endpoint* or *By Threat* rather than *All Alerts*, you can click the current default view in the tool bar and select *Save as New Custom View*. The *Save as New Custom View* dialog displays. **4.** In the *Name* field, enter a name for the custom view. **5.** From the *Category* dropdown, select the category the view should be included in:

- *By Endpoint*

- *By Threat*

- *System Events*

- *Custom View* **6.** Toggle *Public* according to your needs:

- *Enabled*: Others can see this custom view.

- *Disabled*: Only you can see this custom view. **7.** Select *OK* to save the view. The custom view is now available in the selected category.

**To edit a custom view:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to the existing alerts custom view. **3.** If you are editing the filters: **a.** Edit the filters in the toolbar and filter bar. **b.** From the view dropdown, select *Save*. Alternatively, you can select *Save as New Custom View* to save a new view. **4.** If you are editing the custom view name, category, or visibility:

<!-- page 256 -->

**a.** From the view dropdown, select *Edit*. To delete the custom view, select *Delete*. **b.** In the *Edit Custom View* pane, configure the *Name*, *Category*, and *Public* visibility. **c.** Click *OK* to save the changes.

## Understanding alert statuses

In *Alerts* dashboards, you can view the status of an alert in the *Alert Status* column. Alert statuses include *Unhandled*, *Mitigated*, *Contained*, and *(blank)*.

Alert statuses are applied by the associated alert handler. When creating a custom alert handler, you can manually select an alert status or choose to allow FortiAnalyzer to decide.

In general, when *Allow FortiAnalyzer to choose* is selected, the alert status for UTM alerts is applied based on the following:

| **Alert status** | **Description** |
|---|---|
| **Unhandled** | The security alert risk is not mitigated or contained, so it is considered open. **Example**: an IPS/AV log with *action=pass* will have the alert status *Unhandled*. Botnet and IoC alerts are also considered *Unhandled*. |
| **Contained** | The risk source is isolated. **Example**: an AV log with *action=quarantine* will have the alert status *Contained*. |
| **Mitigated** | The security risk is mitigated by being blocked or dropped. **Example**: an IPS/AV log with *action=block/drop* will have the alert status *Mitigated*. |
| **(Blank)** | Other scenarios. |
