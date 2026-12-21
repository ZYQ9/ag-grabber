---
product: "FortiAnalyzer"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/9b4333c5-e847-11f1-831c-8acd96f18539/FortiAnalyzer-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/7.6.9/administration-guide"
chapter: "Incidents & Events"
title: "Event Monitor"
pages: [228, 241]
---

# Event Monitor

<!-- page 228 -->

After event handlers start generating events, view events and event details in *Incidents & Events > Event* *Monitor*.

When rebuilding the SQL database, you might not see a complete list of historical events. However, you can always see events in real-time logs. You can view the status of the SQL rebuild by checking the *Rebuilding DB* status in the *Notification Center*.

## Explorer

The *Explorer* pane allows you to efficiently monitor events using a timeline and quick filters.

You can perform the following actions from the toolbar:

| **Devices** | Select devices from the dropdown to filter the pane. |
|---|---|
| **Time Period** | Select a time period to filter the pane. Select *Custom* to specify a time period not in the dropdown list. |
| **Refresh** | Click to manually refresh the pane. From the dropdown, you can select an automatic refresh interval. |
| **View Options** | Toggle visibility for the timeline and quick filters. The timeline and all quick filters are enabled by default. |

The *Explorer* pane includes the following sections:

<!-- page 229 -->

| **Timeline** | Displays the number of alerts by severity in a stacked bar chart on a timeline. A legend for the severity displays next to the timeline. You can click a severity level in the legend or on the bar chart to filter the pane by that severity level. Click the severity level again to remove the filter. |
|---|---|
| **Quick Filters** | Displays the available values to filter the pane by according to the following fields: • Event • Host • Source • Target • User The available values are impacted by the device, time period, and quick filters that are already set in the pane. Click a value in the quick filter widgets to filter the pane by that value. Click multiple values to apply the filters with an AND relationship. You can use the *Search filter* bar in the quick filter widgets to find specific values. To remove the filters, click *Clear Filters* in the quick filter widget. |
| **Related Events** | Displays the events in a table view. Use the search bar to find specific events in the table. You can perform the following actions on the events: **Action** **Description** **Search in Log View** Open *Log View* in a separate tab, filtered to display all logs associated with the event. **Create New** **Incident** Create a new incident from the event. See Raising an incident on page 214. **Add to Existing** **Incident** Attach the event to an existing incident. In the *Attach to Incident* dialog, enter an incident number or select an incident from the table and click *OK*. **Suppress** Suppress this event and identical or similar events according to suppression criteria. For more information, see Suppressing events on page 237. |

| **Action** | **Description** |
|---|---|
| **Search in Log View** | Open *Log View* in a separate tab, filtered to display all logs associated with the event. |
| **Create New** **Incident** | Create a new incident from the event. See Raising an incident on page 214. |
| **Add to Existing** **Incident** | Attach the event to an existing incident. In the *Attach to Incident* dialog, enter an incident number or select an incident from the table and click *OK*. |
| **Suppress** | Suppress this event and identical or similar events according to suppression criteria. For more information, see Suppressing events on page 237. |

When applicable, the risk score will appear next to the endpoint or user in the quick filters and related events table.

The following columns are available for the *Related Events* table view:

| **Column** | **Description** |
|---|---|
| **Severity** | The event severity level. |
| **Column** | **Description** |
| **Last Occured** | How long ago the most recent log occured related to the event. |
| **Event** | The event subject line. |
| **Endpoint** | The affected endpoint. |
| **Source** | The source of the event activity. This is the actor or system that initiated the action; it could be a user, IP, device, or process. See additional explanation below the table. |
| **Target** | The affected target. This could be a device, user, service, or file. See additional explanation below the table. |
| **User** | The affected user. |
| **Event Type** | The event type, such as *Traffic*. |
| **Event Status** | The event status, such as *Unhandled* or *Mitigated*. |
| **Details** | A breakdown of target IPs and endpoints. |
| **Device Name** | The device that sent logs to trigger the event. |
| **Rule** | The rule that triggered the event. |
| **Event Handler** | The event handler containing the rule that triggered the event. |

<!-- page 230 -->

The *Source* and *Target* fields can support incident triage and prioritization. They can help determine if a threat is external or internal, and they make it easier to understand the attack impact and intent.

Examples:

- If a hacker tries to break into a server: *Source* = hacker’s IP or device *Target* = the server

- If a user logs into a system: *Source* = the user *Target* = the system being accessed

FortiAnalyzer assigns the *Source* and *Target* based on the group-by fields in the triggered event handler.

- *Source*: source IP, source user, process name

- *Target*: destination IP, target host, affected user or object

For more information about event handler configuration, see Creating a custom event handler on page 309.

### Event details pane

You can double-click a record in the *Related Events* table to open an event details pane. This pane is named after the event, and it displays with the following tabs:

| **Tab** | **Description** |
|---|---|
| **Event Details** | Displays the event details in a formatted view. You can toggle to view the raw JSON. You can use the search bar to find specific information within the event details. |
| **Tab** | **Description** |
|  | In the *Formatted View*, you can click the value in the *Endpoint* field to display the endpoint details pane. For more information about this pane, see Asset List on page 190. |
| **Triggering Logs** | Displays a sample of logs that triggered the event. You can view the log details in this tab. |
| **Rule Summary** | Displays information about the event handler rule that triggered the event. This includes the rule name, description, log type, severity, pattern, threshold, and group by information. |
| **Comment** | Add or edit a comment for the event. |
| **Context** | Displays a timeline for related events. From the *Entity* dropdown, select the entity/entities to include in the timeline. Click events in the timeline to open the event details pane. |

<!-- page 231 -->

The *Actions* dropdown in this pane includes the same actions as available from the *Related Events* table. See Related Events above.

To support investigation, you can also access the event details pane from endpoints and users in the *Asset* *Identity List*. For more information, see Asset List on page 190 and Identity List on page 194.

## All Events

To view all the events, go to *Incidents & Events > Event Monitor > All Events*.

You can perform the following actions from the toolbar:

| **Create Custom View** | Save the current view including filter settings, device selection, and time period. See Creating custom views on page 240. |
|---|---|

<!-- page 232 -->

| **Devices** | Select devices from the dropdown to filter the table view. |
|---|---|
| **Time Period** | Select a time period to filter the table view. Select *Custom* to specify a time period not in the dropdown list. |
| **Show Acknowledged** | Enable to include acknowledged events in the table view. See Acknowledging events on page 237. |
| **Show External** | Enable to include external alerts in the table view. You must configure event collectors for external alerts. See Event collectors on page 334. |
| **Collapse All/Expand All** | Click to expand or collapse the event details displayed in the table view. |
| **Refresh** | Click to manually refresh the table view. Alternatively, from the dropdown, you can specify an automatic refresh interval for the table view. |
| **Save CSV** | Click to download the current table view of events in a CSV file. |
| **Filters** | Enter filters for the table view. See Filtering events on page 234. |
| **Column Settings** | Select which columns are displayed for the table view. |

By right-clicking an event in the table view, you can perform the following actions from the shortcut menu:

| **Acknowledge** | Acknowledge the event. See Acknowledging events on page 237. |
|---|---|
| **Comment** | Enter a comment for the event. The comment is displayed in the *Comment* column, which can be added to the table view from *Column Settings*. |
| **Assign To** | Select an admin to assign the event to. The assigned admin is displayed in the *Assigned To* column, which can be added to the table view from *Column* *Settings*. |
| **Suppress** | Suppress this event and identical or similar events according to suppression criteria. For more information, see Suppressing events on page 237. |
| **View Logs** | Open a table view of sampled logs associated with the event. For example, if there are 20 associated logs that triggered the event under the same conditions, only one sample log display in the *View Logs* pane. To view all logs associated with the event, use *Search in Log View*. |
| **Search in Log View** | Open *Log View* in a separate tab, filtered to display all logs associated with the event. |
| **Create New Incident** | Create a new incident from the event. See Raising an incident on page 214. |
| **Add to Existing Incident** | Attach the event to an existing incident. In the *Attach to Incident* dialog, enter an incident number or select an incident from the table and click *OK*. |
| **Filter by <criteria> =** | Filter for events that are equal to the criteria that you right-clicked in the table view. See Filtering events on page 234. |
| **Filter by <criteria> !=** | Filter for events that are not equal to the criteria that you right-clicked in the table view. See Filtering events on page 234. |

<!-- page 233 -->

In addition to the actions describe above, you can also click the hyperlinks in the event monitor to view more information. The table below lists applicable default columns with hyperlinks:

| **Event** | If applicable, click the hyperlink to view the *Endpoint Information* dialog. In this dialog, you can click the endpoint name to open the *Asset Identity List* filtered by that endpoint. The *Asset* table is displayed by default; you can switch to the Identity table, if needed. For more information, see Asset List on page 190 and Identity List on page 194. |
|---|---|
| **Outbreak Name** | When FortiAnalyzer has a valid license for the FortiTIP service, click the hyperlink to open the FortiTIP instance with the outbreak information. This includes a summary, outbreak details, hunt rules, mitigations, and more. For more information, see FortiTIP service integration on page 369. |
| **Handler** | Click the hyperlink to open the *Edit Event Handler* pane for that event handler. The rule that generated the event will be highlighted. For more information about editing event handlers, see Creating a custom event handler on page 309. |

## Default event views

FortiAnalyzer event handlers apply one or more tags to events, allowing the events to be grouped into views in the *Event Monitor*. These views are visible in the navigation.

Default views are organized into three view categories under *Incidents & Events > Event Monitor*:

- *By Endpoint*: Provides security event views from an endpoint perspective.

- *By Threat*: Provides security event views from a threat perspective.

- *System Events*: Provides event views which cover device system events.

In order for events to be displayed in default views, the corresponding event handler(s) must be enabled. Refer to the chart below for a list of the predefined event handlers that must be enabled to support each default view:

<!-- page 234 -->

| **View category** | **Default view** | **Required predefined event handler** |
|---|---|---|
| **By Endpoint** | All Security Events | Displays all events within category with enabled handlers |

| Compromised Hosts | Default-Botnet-Communication-Detection-By- Endpoint Default-Compromised Host-Detection-IOC-By- Endpoint |
|---|---|
| Sandbox Detections | Default-Sandbox-Detections-By-Endpoint |
| Malware Activity | Default-Sandbox-Detections-By-Endpoint Default-Malicious-File-Detection-By-Endpoint |
| Ongoing Intrusions | Default-Malicious-Code-Detection-By-Endpoint |
| Malicious Domain/URL Access | Default-Risky-Destination-Detection-By-Endpoint |
| High Risk App Usage | Default-Risky-App-Detection-By-Endpoint |

| **By Threat** | All Security Events | Displays all events within category with enabled handlers |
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

| All | Displays all events within category with enabled handlers |
|---|---|
| FortiGate | Default FOS System Events |

Default views can be hidden or disabled. For more information, see Managing default views.

Admins can copy existing views to create custom views. For more information, see Creating custom views.

## Filtering events

Filter the *Event Monitor* using *Add Filter* in the toolbar or by right-clicking an entry and selecting a context-sensitive filter. You can also filter by specific devices or timeframes.

<!-- page 235 -->

**To filter events using text mode:**

**1.** Type the filter and its condition. Use the log field names and values. **2.** To add more filters, type the connector (*AND* or *OR*) and then type the next filter.

**To filter events using the right-click menu:**

Right-click a filter criteria in the table view and select one of the following:

- *Filter by <criteria> =*: Filter for events that are equal to the criteria you selected.

- *Filter by <criteria> !=*: Filter for events that are not equal to the criteria you selected.

These options are only available for certain columns.

**To launch Search in Log View from an event:**

In the event list, right-click an entry and select *Search in Log View*.

*Log View* will launch with the filter automatically filled in with the following information:

- Log type of the event

- Time range (the first to the last occurrence of the event)

- Event trigger and group by value

## Viewing event details

In the *Event Monitor*, the tables will display rows in hierarchical structure: there will be parent rows with related child rows when applicable. You can click the expand option in a parent row to reveal the children. The children make up the parent row, but each child row will have its own related logs and event details. You can review these event and log details separately. Additionally, you can create incidents from parent rows or from individual child rows according to your needs.

**To view log details for an event:**

**1.** In the *Event Monitor*, select the child row. **2.** Right-click the row and select *View Logs*. The *View Logs* pane displays. **3.** If there are many logs, you can use the filters to find specific logs that helped to generate the event.

<!-- page 236 -->

You can find more detailed information about the logs by double-clicking the row. An example is pictured below.

**To view event details:**

**1.** In the *Event Monitor*, make sure the *Event Details* column is included in the table. To check and update the enabled columns, click the settings icon above the table. **2.** In the *Event Details* column for the related event, click *Show Details*. The *Event Details* pane displays.

The information in the *Event Details* pane varies based on the event. An example is pictured below.

### IPS Signature Lookup

You can view IPS signature information from the event details when they are available by clicking on the link included in the log's *Attack Name* column. You can add the *Attack Name* column to the table using *Column*

<!-- page 237 -->

*Settings*.

After clicking the attack name link, a dialog window appears which includes the IPS signature information. You can click *Show Raw Data* to display the raw information and access additional features including a search option.

## Acknowledging events

Acknowledging an event removes it from the event list. Click *Show Acknowledged* to view acknowledged events.

You can enable the *Acknowledged By* and *Acknowledged Time* columns from the column settings option in the toolbar.

*Acknowledged By* displays the username of the administrator who acknowledged the event, and *Acknowledged* *Time* displays the time and date that the event was acknowledged.

**To acknowledge events:**

**1.** Go to *Incidents & Events > Event Monitor* and select a dashboard. **2.** In the event list, select one or more events, then right-click and select *Acknowledge*.

## Assigning events

Events can be assigned to administrators.

To view the administrator assigned to an event, enable the *Assigned To* column in the table from the column settings option in the toolbar. The *Assigned To* column displays the username of the administrator assigned to the event.

**To assign an event:**

**1.** Go to *Incidents & Events > Event Monitor* and select a table view (All Events, By Endpoint, By Threat, System Events, or a Custom View). **2.** Expand a parent line to view the children in the table view. **3.** Right-click an event, and select *Assign To*. The *Assign to Admin* pane displays. **4.** Select a user from the dropdown or select *Assign to Myself*, and click *OK*. When enabled, the *Assigned To* column displays the username of the administrator assigned to the event.

## Suppressing events

In some scenarios, FortiAnalyzer event handlers may be generating many identical events, which adds work for SOC analysts to investigate. In scenarios where the cause of these identical events has already been identified, the SOC analysts may want to suppress the events to avoid excess alerts and unnecessary follow up.

For example:

<!-- page 238 -->

- **Impossible travel**: When an employee travels, they may access corporate resources from multiple devices, such as a cell phone and a remote PC acting as a jump station. These access attempts, originating from different locations, may trigger impossible travel events on FortiAnalyzer that could be suppressed from this user for the appropriate timeframe.

- **High resource usage**: A heavily loaded server may trigger high resource usage events, potentially indicating a denial-of-service attack. However, if the cause high resource usage has been identified or the SOC analysts want to reduce alerts while they complete investigation, they may suppress these events for an appropriate timeframe.

Event suppression does not have to completely prevent an event handler rule from generating events. As in the impossible travel example above, the events can be suppressed according to specific criteria applied to the rule, such as suppressing only related events involving the user that is traveling. When you are suppressing events, the suppression criteria is based on the event selected in the event monitor or incident. The criteria can also be further configured according to your needs.

**To suppress events:**

**1.** Go to *Incidents & Events > Event Monitor* or *Incidents & Events > Incidents > Incident Analysis*. In the *Event Monitor*, you can find the appropriate event by filtering the tables. In the *Incident Analysis* pane, you can find the appropriate event in the *Event* widget. **2.** Right-click the event and select *Suppress*. The *Suppress Event* pane displays with the following information populated by default based on the event:

| **Event** | The event name. This field cannot be edited. |
|---|---|
| **Handler** | The name of the event handler that contains the detection rule. This field cannot be edited. |
| **Detection Rule** | The event handler rule that will be suppressed according to the suppression criteria below. This field is populated with the event handler rule that triggered the event. This field cannot be edited. |
| **Suppression Criteria** | The conditions that will prevent events from being generated by the event handler rule; the log data must match all of the conditions to be suppressed. The conditions are prepopulated according to the log data of the event that you are using to suppress the rule. You can change, add, or remove conditions according to your needs. |

> **Expiry**

| **Date Time** | The expiry date and time for the event suppression. You can select the date and time for expiry. |
|---|---|

**3.** Configure the *Suppression Criteria*.

- To remove a condition, click the X icon in the *Action* column for the condition.

- To add a condition, click a plus (+) icon in the *Action* column for one of the conditions.

- To edit an existing or new condition, select a *Log Field* and *Match Criteria* and then enter a *Value*. Events will be suppressed from the event handler rule when the log data matches all of the configured conditions.

<!-- page 239 -->

**4.** In the *Date Time* field, select an expiry date and time for the event suppression. **5.** In the *Comment* field, enter a brief explanation for the event suppression. This field is optional. **6.** Click *OK*. The *Suppress* column in the table view indicates that similar events will be suppressed. You can view and edit the suppression criteria by repeating the steps above.

**To filter the event monitor by suppressed events:**

**1.** Go to *Incidents & Events > Event Monitor* and select the appropriate table view, such as *All Events*. When an event has been suppressed, the *Suppress* column will display `Suppressed` for that row. Mouse over `Suppressed` to display the expiry date and time in a tooltip. **2.** To filter the table view, right-click `Suppressed` and select one of the following:

- *Filter by Suppress = yes* to display only suppressed events.

- *Filter by Suppress != yes* to display only events that have not been suppressed. Alternatively, you can manually enter the filter in the search bar above the table.

**To view, edit, or delete event suppression:**

You can view, edit, and delete event suppression from the *Event Handlers*, *Event Monitor*, and *Incident Analysis* panes. The example below uses *Event Monitor*.

**1.** Go to *Incidents & Events > Event Monitor* and find the suppressed event. **2.** In the *Handler* column for the suppressed event, click the event handler name. The *Edit Event Handler* pane displays. In the *Rules* section, each rule has a *Suppression* icon. This icon is only clickable when there is event suppression configured using events generated by the rule. The rule that triggered the event is highlighted for reference in the GUI. **3.** Click the *Suppression* icon for the rule. The *Suppress* pane displays. The configured event suppression(s) display in a table view. The table will also display expired event suppression. From this pane, you can view, edit, and delete event suppression:

- To view and edit, select the event suppression and click *Edit*.

- To delete, select the event suppression and click *Delete*.

## Managing default views

Default views in the By Endpoint, By Threat, and System Events view categories can be disabled or copied as a custom view, allowing you to display only the views that are useful to the user.

**To toggle default views:**

**1.** Go to *Incidents & Events > Event Monitor > Toggle Views*. **2.** Select the *Default Views* that should be visible in the GUI navigation. **3.** Click *Save*.

<!-- page 240 -->

## Creating custom views

**To create a custom view:**

**1.** Go to *Incidents & Events > Event Monitor > All Events*. **2.** Add filters that you want to include in the custom view. **3.** Click *Create Custom View*. If you are creating the custom view from another table view, such as *By Endpoint* or *By Threat* rather than *All Events*, you can click the current default view in the tool bar and select *Save as New Custom View*. The *Save as New Custom View* dialog displays. **4.** In the *Name* field, enter a name for the custom view. **5.** From the *Category* dropdown, select the category the view should be included in:

- *By Endpoint*

- *By Threat*

- *System Events*

- *Custom View* **6.** Toggle *Public* according to your needs:

- *Enabled*: Others can see this custom view.

- *Disabled*: Only you can see this custom view. **7.** Select *OK* to save the view. The custom view is now available in the selected category.

**To edit a custom view:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to the existing event monitor custom view. **3.** If you are editing the filters: **a.** Edit the filters in the toolbar and filter bar. **b.** From the view dropdown, select *Save*. Alternatively, you can select *Save as New Custom View* to save a new view. **4.** If you are editing the custom view name, category, or visibility: **a.** From the view dropdown, select *Edit*. To delete the custom view, select *Delete*. **b.** In the *Edit Custom View* pane, configure the *Name*, *Category*, and *Public* visibility. **c.** Click *OK* to save the changes.

<!-- page 241 -->

## Understanding event statuses

In the *Event Monitor* dashboards, you can view the status of an event in the *Event Status* column. Event statuses include *Unhandled*, *Mitigated*, *Contained*, and *(blank)*.

Event statuses are applied by the associated event handler. When creating a custom event handler, you can manually select an event status or choose to allow FortiAnalyzer to decide.

In general, when *Allow FortiAnalyzer to choose* is selected, the event status for UTM events is applied based on the following:

| **Event status** | **Description** |
|---|---|
| **Unhandled** | The security event risk is not mitigated or contained, so it is considered open. **Example**: an IPS/AV log with *action=pass* will have the event status *Unhandled*. Botnet and IoC events are also considered *Unhandled*. |
| **Contained** | The risk source is isolated. **Example**: an AV log with *action=quarantine* will have the event status *Contained*. |
| **Mitigated** | The security risk is mitigated by being blocked or dropped. **Example**: an IPS/AV log with *action=block/drop* will have the event status *Mitigated*. |
| **(Blank)** | Other scenarios. |
