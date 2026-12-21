---
product: "FortiAnalyzer"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/9b4333c5-e847-11f1-831c-8acd96f18539/FortiAnalyzer-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/7.6.9/administration-guide"
chapter: "Incidents & Events"
title: "FortiGuard Services"
pages: [348, 374]
---

# FortiGuard Services

<!-- page 348 -->

The *Incidents & Events > FortiGuard Services* pane displays content from FortiGuard, including SOC automation content packs, safeguarding keywords, and Outbreak Alerts. To receive this information from FortiGuard, FortiAnalyzer must be connected to the FortiGuard Distribution Servers (FDS) and have a valid license for the following FortiGuard services depending on the use case:

- Security Automation Service

- Security Rating Update

- Industrial Security Service

- Outbreak Detection Service

The Security Automation Service provides content packs from FortiGuard; however, the Security Rating Update and Industrial Security Service may be required for certain reports. The Outbreak Detection Service is required to receive information about outbreak alerts, including predefined event handlers and reports from FortiGuard.

<!-- page 349 -->

The *Incidents & Events > FortiGuard Services* pane displays information about the objects provided by these services, which can be used to support threat hunting, incident investigation, and incident response. The related event handlers, reports, playbooks, and connectors received from FortiGuard can be found in their respective panes in FortiAnalyzer.

## SOC Automation

The FortiAnalyzer Security Automation Service is a license that provides content packs released from FortiGuard on a monthly basis. The content packs include premium reports, event handlers, advanced correlation rules, third-party log parsers, and more. These tools are designed to help you detect, investigate, and respond to security incidents. For more information about this service, see *FortiAnalyzer Security* *Automation Service* on the FortiGuard website.

To confirm you have a valid Security Automation Service license in FortiAnalyzer, see the License Information widget on page 66.

With a valid Security Automation Service license, FortiAnalyzer will automatically download the latest content pack release objects when they are available from the FortiGuard Distribution Server (FDS). To automatically download these objects, FortiAnalyzer must have an Internet connection to reach the FDS. Alternatively, FortiAnalyzer can receive content pack updates from FortiManager acting as the FDS. See To receive content pack updates from FortiManager acting as the FDS: on page 351.

To view the content packs that have been applied in your FortiAnalyzer, go to *Incidents & Events > FortiGuard* *Services > SOC Automation*.

The objects applied by the Security Automation Service are listed in a table view. In this pane you can only review what objects are available. To find review the object configuration and make changes within your licensed FortiAnalyzer, see Finding Security Automation Service objects on page 351.

By default, three charts display above the table to summarize the number of objects by:

- *Config Type*

- *Min Version*

- *Vendors*

<!-- page 350 -->

Toggle *Show Charts* to enable or disable these charts. Alternatively, you can enable or disable select charts from the *Show Charts* dropdown.

The table provides a complete list of objects organized by content pack. You can expand or collapse the content packs according to your needs. You can use the *Search* field to find an object in the table.

The following columns are available for the table. You can use the settings icon above the table to add or remove columns according to your needs.

| **Column** | **Description** |
|---|---|
| **Content Pack Version** | The version the content pack was released or modified on. For more information, see the FortiGuard website. |
| **Name** | The name of the object. |
| **Config Type** | The type of object: *Report*, *SIEM Parser*, *Event Handler*, or *Connector*. You will be able to find the object in the FortiAnalyzer GUI according to the config type. For more information, see Finding Security Automation Service objects on page 351. |
| **Description** | A brief description for the object and its use case. |
| **Status** | The status update for that object in the content pack: *New* or *Modified*. |
| **Release Date** | The date the object was released or modified as part of the content pack. |
| **Vendor** | The vendor the object type was created to integrate with. |
| **Min Version** | The minimum required version of FortiAnalyzer to use the object. |

You can set filters for the table using the column headers.

**To set filters for the table:**

**1.** Mouse over the column header and click the filter icon. **2.** Select the type of filter:

- *Contains*

- *Exact Match* **3.** Toggle *NOT* to enable, if needed. When enabled, the filter will be does *NOT* contain or is *NOT* an exact match according to your selection for the filter type. **4.** Use the *Search* field to find the appropriate terms for your filter. To add a new term for the filter, type the string and click the plus icon. **5.** From the available list, select the appropriate filter(s). You can also use the *Select all* or *Deselect all* buttons to help make your selection. **6.** Click *Apply*. The table is now filtered according to the results for this column. You can add filters to other columns as well, if needed. A filter icon displays in the column header.

<!-- page 351 -->

**To remove a filter for the table:**

To quickly remove all filters for the table, click *Reset Filters* above the table. To remove only select filters, follow the steps below.

**1.** Click the filter icon in the column header. **2.** Remove the filters individually, or click *Remove* to remove all the filters applied using that column. **3.** If you removed the filters individually, click *Apply* to save your changes.

**To receive content pack updates from FortiManager acting as the FDS:**

**1.** Configure FortiAnalyzer to override and use FortiManager as the FDS. For example:

```
FAZVM64 # show fmupdate server-override-status
config fmupdate server-override-status
    set mode strict
end
FAZVM64 # show fmupdate fds-setting
config fmupdate fds-setting
        config server-override
            set status enable
                config servlist
                    edit 1
                        set ip <IP address>
                        set port 8890
                    next
                end
        end
end
```

FortiAnalyzer is able to get the latest package updates from FortiManager which is connected to the public FDS server.

For more information about using FortiManager as a local FDS, see the FortiManager Administration Guide.

### Finding Security Automation Service objects

The FortiAnalyzer Security Automation Service includes support for the *RHSP* FortiGuard package which is used to share updated reports, event handlers, SIEM parsers, and connectors as content packages. RHSP FortiGuard package objects are only applied with a valid Security Automation Service license.

To review the list of objects, go to *Incidents & Events > FortiGuard Services > SOC Automation*. Based on the *Config Type* for the object, you can find the objects in the following panes in the FortiAnalyzer GUI:

- **Reports**: Go to *Reports > Report Definitions > All Reports*. Reports included in the RHSP package are stored on the global level. They are displayed in the global *Security Automation Reports* folder. The global folder and global reports are identified with the system theme's color applied to the icon. Reports delivered by the RHSP package are displayed with *Origin* = *FortiGuard*.

- **Event handlers**: Go to *Incidents & Events > Event Handlers > Event Handlers*.

<!-- page 352 -->

Event handlers delivered by the RHSP package are displayed with *Origin* = *FortiGuard*.

- **SIEM parsers**: Go to *Incidents & Events > Log Parsers > Log Parsers*. Log parsers delivered by the RHSP package are displayed with *Origin* = *FortiGuard*.

- **Connectors**: Go to *Incidents & Events > Automation > Active Connectors*. You will need to create and configure the connector for your environment. For example, see Microsoft management activity API connector on page 352.

### Microsoft management activity API connector

The Microsoft Management Activity API connector is available as part of version 25.01009 content pack.

When configured to connect to your Microsoft Management Activity API, this connector can be used to perform the following actions:

| **Action** | **Description** |
|---|---|
| **Ingest Microsoft** **Management Activity API** **Logs** | Ingest Office 365 and Azure AD activity logs from the Microsoft Management Activity API. When this action is run for the first time, it will automatically create an authorized device and assign it to the Office 365 Management Activity Log Parser. For this first run of the action, all logs from the last 24 hours will be ingested. In subsequent runs of this action, only new logs since the last fetch will be ingested and added to FortiAnalyzer. To use this action successfully, you must enable the *Office 365* *Management Activity Log Parser*, which is also introduced in the version 25.01009 content pack. See To enable the Office 365 Management Activity Log Parser:. To use this action as part of a playbook, see To use the Microsoft Management Activity API connector in a playbook:. |
| **MS Management Activity** **Start Subscription** | Starts a subscription in Microsoft. |
| **MS Management Activity** **Stop Subscription** | Stops a subscription in Microsoft. |
| **MS Management Activity List** **Subscription** | Retrieves a current list of subscriptions in Microsoft. |
| **MS Management Activity List** **Content** | Retrieves content from Microsoft. |

**To configure the Microsoft Management Activity API connector:**

**1.** Go to *Incidents & Events > Automation > Active Connectors*, and click *Create New*. **2.** For the connector type, select *Microsoft Management Activity API v1.0.1* and click *Next*. **3.** In the *Configuration* tab, configure the following options:

<!-- page 353 -->

| **Option** | **Description** |
|---|---|
| **Name** | Enter a name for the connector or use the default. |
| **Description** | Enter a description for the connector or use the default. |
| **IP/FQDN** | Enter the IP or fully qualified domain name for the Microsoft Management Activity API. |
| **auth_type** | Select one of the following: • *Application - Without a User* • *Delegated - On behalf of User* |
| **client_id** | Enter the client ID for the Microsoft Management Activity API. |
| **client_secret** | Enter the client secret for the Microsoft Management Activity API. |
| **code** | Enter the code. This field is only required when the *auth_type* = *Delegated - On behalf of* *User*. |
| **redirect_url** | Enter the redirect URL. This field is only required when the *auth_type* = *Delegated - On behalf of* *User*. |
| **tenant_id** | Enter the tenant ID for the Microsoft Management Activity API. |

**4.** In the *Action* tab, view the actions available with the connector. **5.** In the *Data Ingestion* tab, enable or disable the *Status* according to your needs. This feature allows you to define schedules for when to pull the logs from the external resource. When enabled, configure the following:

| **Option** | **Description** |
|---|---|
| **Schedule Selection** | Select *Single Schedule* or *Custom Schedule*. • *Single Schedule*: configure the data ingestion schedule for all |
| **Option** | **Description** |
|  | available enabled actions. • *Custom Schedule*: select each enabled action and click *Edit* to configure its data ingestion schedule. |
| **The start time of the** **schedule** | Select the date and time to begin the data ingestion schedule. |
| **The end time of the** **schedule** | Select the date and time to end the data ingestion schedule. |
| **The interval unit of the** **schedule** | Select the unit to set the interval for the schedule: • *N-MINUTES* • *N-HOURS* • *N-DAYS* • *CRON* |
| **The interval value of the** **schedule** | Set the integer. This is the interval for data ingestion according to *The* *interval unit of the schedule*. For example: • *The interval unit of the schedule* = N-HOURS • *The interval value of the schedule* = 5 Data ingestion is scheduled for every 5 hours. |
| **Actions** | Enable the *Actions* that should perform data ingestion at the set schedule. Data ingestion schedules can only be configured for some actions; these actions are indicated in the *Actions* tab for the connector. |

<!-- page 354 -->

**6.** To save the configuration, click *OK*. This connector and its status is now visible in the *Active Connectors* pane. It can be used as part of playbooks to perform the actions that were visible in the *Actions* tab.

**To enable the Office 365 Management Activity Log Parser:**

This log parser is disabled by default. It must be enabled to properly ingest and parse logs using the Microsoft Management Activity API connector.

**1.** Go to *Log Parsers > Log Parsers* and select the *Office 365 Management Activity Log Parser*. **2.** From the *More* dropdown, select *Enable*. Alternatively, you can right-click the log parser and select *Enable* from the shortcut menu.

<!-- page 355 -->

**To use the Microsoft Management Activity API connector in a playbook:**

**1.** Go to *Incidents & Events > Automation > Playbook*, and click *Create New*. **2.** Select *New Playbook created from scratch*. **3.** Select a trigger for the playbook. In this example, the playbook will be triggered *ON_DEMAND*. **4.** Drag-and-drop any connector point from the trigger to add a new task. The *Tasks* pane displays available connectors. **5.** Select the Microsoft Management Activity API connector. **6.** Configure the automated action for the connector, and then click *OK*:

| **Option** | **Description** |
|---|---|
| **Name** | Enter a name for the action |
| **Description** | Enter a description for the action. |
| **Connector** | The connector is automatically selected. |
| **Action** | Select the action for the connector to perform as part of this playbook. In this example, the *Ingest Office 365 and Azure activity logs from MS* *Management Activity API* action is used. |

**7.** Enter a *Name* and *Description* for the playbook. **8.** Save the playbook.

<!-- page 356 -->

The *Office 365 Management Activity Log Parser* must be enabled to parse the logs ingested by this playbook. See To enable the Office 365 Management Activity Log Parser:.

This playbook can now be run to ingest activity logs through the Microsoft Management Activity API connector. When this playbook is run for the first time, a new device is automatically created and authorized in *Device* *Manager*.

This device is also automatically assigned to the related *Office 365 Management Activity Log Parser* in *Incidents & Events > Log Parsers > Assigned Parsers*.

The ingested logs can be viewed in *Log View > Logs > Log Browse* or *Log View > Logs > All*. The logs can also quickly be found using the following filter: `data_parsername="Office 365 Management Activity Log` `Parser"`. For example, see the *Custom View* below filtered for the ingested logs.

<!-- page 357 -->

### Microsoft 365 Defender connector

The Microsoft 365 Defender connector is available as part of version 25.05005 content pack.

This connector facilitates the automation of operations related to files, machines, IP, domain, actor, etc., and supports the ingestion of Microsoft 365 Defender incidents into FortiAnalyzer. For more information, see Supported Microsoft Defender XDR APIs in the Microsoft documentation.

When configured to connect to your Microsoft 365 Defender, this connector can be used to perform the following actions:

| **Action** | **Description** |
|---|---|
| **Advanced Hunting** | Retrieves data from the past 30 days based on the query that you have specified. |
| **Get Incident Details** | Retrieves the details of a specific incident based on the incident ID that you have specified. |
| **Get Incidents List** | Retrieves a list of flagged network incidents with their status, allowing users to filter by time range, owner, and other details to support informed cybersecurity response. This action is configurable with *Data Ingestion*. You must enable the Microsoft 365 Defender Log Parser to ingest incidents using the connector. Once the log parser is enabled and the connector is configured with a data ingestion schedule, you can check the *Playbook* *Monitor* to confirm incidents are ingested. The *Get Incidents List (Microsoft* *365 Defender Connector)* playbook will run according to the data ingestion schedule. When the playbook runs for the first time, the *Microsoft 365 Defender Log* *Parser* is automatically assigned to a device for data ingestion in *Assigned* *Parsers*. If this device already exists from a previously configured connector with data ingestion support, the same device will be used. If not, a new device will be automatically created for the *Microsoft 365 Defender Log* *Parser* assignment. On this first run of the playbook, the connector will ingest incidents from the last seven days. In subsequent runs, it will ingest only new or updated incidents since the last run. The ingested logs can be viewed in *Log View >* *Logs > All*. The logs can be found using the following filter: `data_` `parsername="Microsoft 365 Defender Log Parser"`. |
| **Update Incident** | Updates the owner, status, comments, and other details of existing incidents based on the incident ID that you have specified. |

**To enable the Microsoft 365 Defender Log Parser:**

This log parser is disabled by default. It must be enabled to properly ingest and parse logs using the Microsoft 365 Defender connector.

**1.** Go to *Incidents & Events > Log Parsers > Log Parsers* and select the *Microsoft 365 Defender Log Parser*. **2.** From the *More* dropdown, select *Enable*. Alternatively, you can right-click the log parser and select *Enable* from the shortcut menu.

<!-- page 358 -->

**To configure the Microsoft 365 Defender connector:**

**1.** Go to *Incidents & Events > Automation > Active Connectors*, and click *Create New*. **2.** For the connector type, select *Microsoft 365 Defender v1.0.0* and click *Next*. **3.** In the *Configuration* tab, configure the following options:

| **Option** | **Description** |
|---|---|
| **Name** | Enter a name for the connector or use the default. |
| **Description** | Enter a description for the connector or use the default. |
| **IP/FQDN** | Enter the IP or fully qualified domain name for the Microsoft 365 Defender. |
| **auth_type** | Select one of the following: • *Application - Without a User* • *Delegated - On behalf of User* |
| **client_id** | Enter the client ID for the Microsoft 365 Defender. |
| **client_secret** | Enter the client secret for the Microsoft 365 Defender. |
| **code** | Enter the code. This field is only required when the *auth_type* = *Delegated - On behalf of* *User*. |
| **redirect_url** | Enter the redirect URL. This field is only required when the *auth_type* = *Delegated - On behalf of* *User*. |
| **tenant_id** | Enter the tenant ID for the Microsoft 365 Defender. |

**4.** In the *Action* tab, view the actions available with the connector. **5.** In the *Data Ingestion* tab, enable or disable the *Status* according to your needs. This feature allows you to define schedules for when to ingest logs from the external resource. When enabled, configure the following:

| **Option** | **Description** |
|---|---|
| **Schedule Selection** | Select *Single Schedule* or *Custom Schedule*. • *Single Schedule*: configure the data ingestion schedule for all available enabled actions. • *Custom Schedule*: select each enabled action and click *Edit* to configure its data ingestion schedule. |
| **The start time of the** **schedule** | Select the date and time to begin the data ingestion schedule. |
| **The end time of the** **schedule** | Select the date and time to end the data ingestion schedule. |
| **The interval unit of the** **schedule** | Select the unit to set the interval for the schedule: • *N-MINUTES* |
| **Option** | **Description** |
|  | • *N-HOURS* • *N-DAYS* • *CRON* |
| **The interval value of the** **schedule** | Set the integer. This is the interval for data ingestion according to *The* *interval unit of the schedule*. For example: • *The interval unit of the schedule* = N-HOURS • *The interval value of the schedule* = 5 Data ingestion is scheduled for every 5 hours. |
| **Actions** | Enable the *Actions* that should perform data ingestion at the set schedule. Data ingestion schedules can only be configured for some actions; these actions are indicated in the *Actions* tab for the connector. |

<!-- page 359 -->

**6.** To save the configuration, click *OK*. This connector and its status is now visible in the *Active Connectors* pane. It can be used as part of playbooks to perform the actions that were visible in the *Actions* tab.

**To use the Microsoft 365 Defender connector in a playbook:**

**1.** Go to *Incidents & Events > Automation > Playbook*, and click *Create New*. **2.** Select *New Playbook created from scratch*. **3.** Select a trigger for the playbook. **4.** Drag-and-drop any connector point from the trigger to add a new task. The *Tasks* pane displays available connectors. **5.** Select the Microsoft 365 Defender connector. **6.** Configure the automated action for the connector, and then click *OK*: **7.** Enter a *Name* and *Description* for the playbook. **8.** Save the playbook.

## Safeguarding

The *Safeguarding* feature in FortiAnalyzer can help you to identify keywords for harmful content on your network. These keywords are used in reports and event handlers so you can respond accordingly.

To view the complete list of safeguarding keywords, go to *Incidents & Events > FortiGuard Services >* *Safeguarding*. While there are some built-in keywords, FortiAnalyzer must have a connection to the FortiGuard Distribution Servers (FDS) to display all the safeguarding keywords in this pane.

<!-- page 360 -->

The keywords are automatically updated from FortiGuard. To check when the object was last updated from FortiGuard, enter the following command in the FortiAnalyzer CLI:

```
diagnose fmupdate fds-getobject objid 07000000ESDB00103
```

By default, three charts display above the table to summarize the number of keywords by:

- *Category*

- *Origin*

- *Language*

Toggle *Show Charts* to enable or disable these charts. Alternatively, you can enable or disable select charts from the *Show Charts* dropdown.

The table provides a complete list of safeguarding keywords organized by category. You can expand or collapse the categories according to your needs. You can use the *Search* field to find a keyword in the table.

The following columns are available for the table. You can use the settings icon above the table to add or remove columns according to your needs.

| **Column** | **Description** |
|---|---|
| **Keyword** | The safeguarding keyword. |
| **Risk Score** | The risk score for the keyword. |
| **Origin** | The origin of the keyword, such as built-in or FortiGuard. |
| **Category** | The category for the keyword, such as cyber bullying or self harm. |
| **Language** | The language the keyword is in. |
| **Created Time** | The date and time the keyword was added to FortiAnalyzer. |
| **Last Modified** | The date and time the keyword was last updated in FortiAnalyzer. |

You can set filters for the table using the column headers.

<!-- page 361 -->

**To set filters for the table:**

**1.** Mouse over the column header and click the filter icon. **2.** Select the type of filter:

- *Contains*

- *Exact Match* **3.** Toggle *NOT* to enable, if needed. When enabled, the filter will be does *NOT* contain or is *NOT* an exact match according to your selection for the filter type. **4.** Use the *Search* field to find the appropriate terms for your filter. To add a new term for the filter, type the string and click the plus icon. **5.** From the available list, select the appropriate filter(s). You can also use the *Select all* or *Deselect all* buttons to help make your selection. **6.** Click *Apply*. The table is now filtered according to the results for this column. You can add filters to other columns as well, if needed. A filter icon displays in the column header.

**To remove a filter for the table:**

To quickly remove all filters for the table, click *Reset Filters* above the table. To remove only select filters, follow the steps below.

**1.** Click the filter icon in the column header. **2.** Remove the filters individually, or click *Remove* to remove all the filters applied using that column. **3.** If you removed the filters individually, click *Apply* to save your changes.

### Safeguarding event handler

A predefined event handler is available to detect safeguarding keywords in logs for web traffic, application control (social media), and email. This event handler supports consistent monitoring for harmful content, allowing timely intervention.

This predefined event handler is named *Sensitive Keyword Detection for Safeguarding* and can be found in *Incidents & Events > Event Handlers > Event Handlers*. This event handler and all of its rules are enabled by default. For all events created by this event handler, the event status is *Unhandled*, indicating that they require follow up from the admin.

By default, events are triggered when the risk score for the safeguarding keyword is greater than 0.8. This can be changed in the event handler rules according to your needs. To review the safeguarding keywords, see *Incidents & Events > Safeguarding*. For more information, see Safeguarding on page 359.

The following predefined rules are configured for the *Sensitive Keyword Detection for Safeguarding* event handler:

<!-- page 362 -->

| **Rule** | **Description** |
|---|---|
| **Web traffic sensitive** **keyword detection** | Generates an event when the safeguard risk score is more than 0.8 in webfilter logs. Event Severity: High Log Device Type: FortiGate Log Type: Web Filter Log Fields: • Source End User • Safeguard Category Trigger event when the Safeguard Risk Score is more than 0.8. All logs were generated within 1 day. Event Message: Sensitive keywords detected in web traffic from user ${groupby1} under category "${groupby2}" Tags: By_Enduser, Violation, SafeGuard, SensitiveContent, RiskQuery, Webfilter. |
| **App traffic sensitive keyword** **detection** | Generates an event when safeguard risk score is more than 0.8 in the app- ctrl logs. Event Severity: High Log Device Type: FortiGate Log Type: Application Control Log Fields: • Source End User • Safeguard Category Trigger event when the Safeguard Risk Score is more than 0.8. All logs were generated within 1 day. Event Message: Sensitive keywords detected in app traffic from user ${groupby1} under category "${groupby2}" Tags: By_Enduser, Violation, SafeGuard, SensitiveContent, RiskQuery, AppCtrl. |
| **Email sensitive keyword** **detection** | Generates an event when safeguard risk score is more than 0.8 in the emailfilter logs. Event Severity: High Log Device Type: FortiGate Log Type: Email Filter Log Fields: • Source End User • Safeguard Category Trigger event when the Safeguard Risk Score is more than 0.8. All logs were generated within 1 day. Event Message: Sensitive keywords detected in emails from user ${groupby1} under category "${groupby2}" Tags: By_Enduser, Violation, SafeGuard, SensitiveContent, RiskQuery, EmailFilter. |

<!-- page 363 -->

**To find events created by this event handler:**

**1.** Go to *Incidents & Events > Event Handlers > Event Handlers*, and find the event handler. **2.** In the *Event* column for *Sensitive Keyword Detection for Safeguarding*, click the number. The *Event Monitor* displays, filtered by `triggername="Sensitive Keyword Detection for` `Safeguarding"`. The events are organized by user. You can expand the users to view all related events from that user.

### Safeguarding report

The predefined *Safeguarding Report* is available to help identify high-risk users that show rising trends in searches, posts, or messages related to inappropriate topics like self-harm or cyberbullying. The report also highlights noticeable users who are not as high risk, but still show an increase in inappropriate content.

This report uses web filter, email filter, and application control logs to populate the charts. The safeguarding keywords are used to identify risky terms, which are visible in *Incidents & Events*. Many of these keywords require a connection to the FortiGuard Distribution Servers (FDS) to remain up-to-date. For more information, see Safeguarding on page 359.

**To create the report from the template:**

**1.** Go to *Reports > Report Definitions > Templates*. **2.** Select the checkbox for *Template - Safeguarding Report*. **3.** From the *More* dropdown, click *Create Report*. **4.** In the *Name* field, enter a name for the report. If you did not make any changes, consider naming the report `Safeguarding Report`. The GUI notifies you if a duplicate name already exists. **5.** Make other changes to the report, if needed. You can review the charts used in the report to confirm the information will be valuable to your processes. **6.** From the *Save to Folder* dropdown, select a folder for the report. If needed, you can save the report to multiple folders. To create a report folder, see Organizing reports into folders on page 465. **7.** Click *OK*. The report is now available to be run, as needed, from *Reports > Report Definitions > All Reports*.

**To run the report:**

**1.** Go to *Reports > Report Definitions > All Reports*, and double-click the row for the *Safeguarding Report*. The *Edit: Safeguarding Report* pane displays. **2.** In the *Generated Reports* tab, click *Run Report*. **3.** When the report is available, click the *Format* to open the report in.

<!-- page 364 -->

## Outbreak Alerts

The FortiAnalyzer Outbreak Detection Service is a licensed feature that allows FortiAnalyzer administrators to view Outbreak Alerts and automatically download related event handlers and reports from FortiGuard.

When FortiAnalyzer has a valid license for the Outbreak Detection Service, Outbreak Alert from Fortinet are displayed in the *Incidents & Events > FortiGuard Services > Outbreak Alerts* pane. Outbreak Alerts can be viewed from any ADOM.

An Outbreak Alert is a comprehensive report that provides in-depth insights into cybersecurity threats serving as a vital tool for organizations to stay informed about critical and or emerging cybersecurity risks that may compromise sensitive data, disrupt business operations, and pose significant risks to the organization’s overall security.

Each report provides the background of the attack, the timeline of events, affected technologies, and related threat intelligence such as Indicators of Compromise (IoCs), Tactics, Techniques, and Procedures (TTPs), and Attack sequence used by the adversaries.

Without a valid license for the Outbreak Detection Service, *Outbreak Alerts* displays a default alert page, and Outbreak Alert event handlers and reports are not available from FortiGuard. To obtain a valid license for FortiAnalyzer Outbreak Detection Service, contact Fortinet FortiCare.

The following columns are available for the table in *Outbreak Alerts*:

| **Column** | **Description** |
|---|---|
| **Outbreak** | The outbreak name and the related CVE numbers. |
| **Severity** | The severity of the outbreak. |
| **Description** | A description of the outbreak. |
| **Vendor** | The vendor affected by the outbreak. |
| **Types** | The type of outbreak, such as vulnerability, ransomware, or attack. |
| **Column** | **Description** |
| **Publish Time** | The publish date from FortiGuard for the Outbreak Alert. |
| **Update Time** | The latest update from FortiGuard for the Outbreak Alert. |

<!-- page 365 -->

You can sort and filter the table by each column. To filter the table by a column, mouse-over the column header and click the filter icon. You can filter by *Contains*, *Exact Match*, and *NOT*. Enter the filter and click *Apply*. You can apply multiple filters at once. To remove a filter, mouse-over the column header and click the filter icon; delete the filter or click *Remove* to remove all filters for that column and click *Apply*.

You can use the *Search* field to find Outbreak Alerts in the table.

You can review the complete details of the Outbreak Alert by double-clicking a record in the table. Alternatively, you can select the Outbreak Alert in the table and click *View*. The Outbreak Alert details from FortiGuard display within the FortiAnalyzer GUI.

The header for the Outbreak Alert includes the alert name, release date, most recent update, severity, and type. You can click *Download PDF* to save the Outbreak Alert information as a PDF.

Click the tabs to review the related information. Outbreak Alerts typically include the following information:

| **Tab** | **Description** |
|---|---|
| **Overview** | Includes a brief description of the outbreak, its background, and the related CVE numbers. The overview also includes a Threat Radar, which displays threat ratings from different sources. |
| **Analysis** | Displays the latest developments for the outbreak organized in a timeline. If applicable, this section may also include an attack sequence, which is a simple diagram of the cyber-attack and its components when deployed to compromise a target system or network. |
| **Solutions** | Includes relevant links for FortiGuard services to help mitigate the outbreak. This information is typically organized by services that will help to: • Protect |
| **Tab** | **Description** |
|  | • Detect • Respond • Recover • Identify |
| **Threat Intelligence** | Includes information gathered from analyzing ongoing cybersecurity events including threat actors, their tactics, techniques, and procedures (TTPs), indicators of compromise (IOCs), malware, and related vulnerabilities. The information is organized into widgets that display tables and charts. If there is MITRE ATT&CK® information for the outbreak, you can click the widget to review the related matrix. |
| **References** | Links to sources for supporting information in relation to the Outbreak Alert. |

<!-- page 366 -->

In some cases, the Outbreak Alert may not have charts available. In this case, it will display the information in a print layout with the overview information in the sidebar. For example, see below:

Event handlers and reports are created in real-time by Fortinet to detect and respond to emerging outbreaks. With a valid license for the Outbreak Detection Service, these event handlers and reports are automatically downloaded so that they are available in your environment. To find these reports in your FortiAnalyzer GUI, see Viewing imported event handlers and reports on page 366.

## Viewing imported event handlers and reports

With a valid license, the FortiAnalyzer Outbreak Detection Service automatically downloads event handlers and reports created by Fortinet in response to known outbreaks. Handlers and reports are downloaded from FortiGuard as part of the FOAS package. This section includes information on how to view downloaded Outbreak Alert event handlers and reports.

<!-- page 367 -->

**To view Outbreak Alert event handlers:**

**1.** Go to a Fabric ADOM. Outbreak Alert event handlers are only available in Fabric ADOMs. **2.** To view the event handlers, go to *Incidents & Events > Event Handlers > Event Handlers*. Event handlers created by the FortiAnalyzer Outbreak Detection Service are displayed with the `Outbreak` `Alert` prefix and their *Origin* is *FortiGuard*. See Event handlers on page 241. In FortiAnalyzer 7.6.0 and later, these event handlers will also have the *Automatically Create Incident* option enabled. The incidents generated by these event handlers can be found in *Incidents & Events > Incidents >* *Incidents*.

**To view Outbreak Alert reports:**

**1.** To view the reports, go to *Reports > Report Definitions > All Reports*. The *Outbreak Alert Reports* folder includes available reports from the FortiAnalyzer Outbreak Detection Service. Reports can be run in HTML, PDF, XML, CSV, and JSON output formats. See Generating reports on page 449. In FortiAnalyzer 7.4.2 and later, new reports included in the FOAS package are displayed in the global *Outbreak Alert Reports* folder. Outbreak Alert reports released prior to this release remain at the ADOM level. The global folder and global reports are identified with the system theme's color applied to the icon.

<!-- page 368 -->

Outbreak Alert reports received as FortiGuard packages display *FortiGuard* in the *Origin* column.

## Security rating update

The Security Rating Update license allows FortiAnalyzer to generate reports using security rating information from FortiGate devices. This includes compliance information for Fortinet Security Best Practices (FSBP) and Center for Internet Security (CIS) standards. When FortiAnalyzer has a valid license for Security Rating Update, predefined reports and report templates will be available to review security posture according to these standards. The reports help security teams to design, implement, and maintain their security posture; they provide actionable configuration recommendations as well as key performance and risk indicators.

For example, the Security Rating Update provides the following FortiAnalyzer reports:

- *CIS Controls Security Rating Report*

- *FSBP Security Rating Report*

- *HIPAA Compliance Security Rating Report*

- *ISO 27001:2022 Compliance Security Rating Report*

- *NERC CIP Compliance Security Rating Report*

- *PCI DSS Security Rating Update Report*

- *SOC 2 Compliance Report*

Additional compliance reports can also be received from FortiGuard through the Security Automation Service license. See SOC Automation on page 349.

The *FortiGate Security Rating Log Parser* is used to parse security rating data from FortiGate devices and store it in the FortiAnalyzer SIEM database (siemdb). The FortiGate devices must be licensed for Security Rating & CIS Compliance as well.

<!-- page 369 -->

## FortiTIP service integration

The FortiTIP service is a licensed feature on FortiAnalyzer. This feature is only supported on FortiAnalyzer hardware models.

Powered by FortiGuard, FortiTIP provides real-time insights into threat adversaries, indicators of compromise (IOCs), malware hashes, and phishing domains and URLs. FortiTIP streamlines threat investigation and response by leveraging vast FortiGuard intelligence, escalated outbreak alerts, and automated workflows. This comprehensive cloud-based platform accelerates detection, response, and mitigation of advanced threats, while enhancing visibility and strengthening the security of digital ecosystems. You can provision the FortiTIP instance on FortiCloud.

When the FortiTIP service is licensed on FortiAnalyzer, hyperlinks for threat intel and outbreak information are available in the FortiAnalyzer GUI. These hyperlinks redirect to the provisioned FortiTIP instance to display the related threat information.

| **FortiAnalyzer pane** | **FortiTIP hyperlink** |
|---|---|
| **Indicators of Compromise** | Drill-down to view the threat details for a particular endpoint (*Blocklist* or *Suspicious* table). In the *Detect Pattern* column, click a hyperlink to view more information about the threat in the FortiTIP instance. See Working with IOC information on page 121. |
| **Event Monitor** | In the *Outbreak Name* column, click a hyperlink to view the outbreak information in the FortiTIP instance. See All Events on page 231. |
| **Incident Analysis** | Similar to the *Event Monitor*, the *Outbreak Name* column is included in the *Events* widget in the *Incident Analysis* pane. Click a hyperlink to view the outbreak information in the FortiTIP instance. See Analyzing an incident on page 218. |

<!-- page 370 -->

**To provision the FortiTIP instance:**

**1.** In FortiCloud, register the FortiTIP contract.

**2.** In the FortiTIP cloud portal, provision the instance.

During provisioning, you must select the region and agree to the terms and policies.

<!-- page 371 -->

**3.** Once provisioning is complete, you can log into the FortiTIP instance from the cloud portal.

In FortiAnalyzer, the FortiTIP license status displays in *Dashboards > Status > License Information widget*.

You can also find the `TIPE FortiTIP Service` license status using the following command in the FortiAnalyzer CLI:

```
diagnose license list
```

**To view threat intel about a detect pattern:**

**1.** In FortiAnalyzer, go to *FortiView > Threats > Indicators of Compromise*. **2.** To drill down and view threat details for a particular endpoint, right-click a row and select *Blocklist* or *Suspicious*. Alternatively, double-click a row to open the *Blocklist*. The *Blocklist* and *Suspicious* table views list all unique threats detected for the end user. A summary of the end user is provided above the table. You can toggle between *Blocklist* and *Suspicious* from this view.

<!-- page 372 -->

**3.** Click a hyperlink for a *Detect Pattern* in the table view. This column is available in both the *Blocklist* and *Suspicious* table views. FortiTIP displays the *Threat Intel Search*, filtered by the indicator. This view provides an overview of the related indicator, including the risk score, FortiGuard live rating, related kill chain, and ASN.

**4.** You can drilldown further in FortiTIP for more information about this indicator, including a descriptive summary of the indicator.

<!-- page 373 -->

**To view outbreak details:**

**1.** In FortiAnalyzer, go to *Incidents & Events > Event Monitor > All Events*.

You can also find the *Outbreak Name* column and hyperlinks the other event monitors and in *Incidents &* *Events > Incidents > Incident Analysis > Events widget*. **2.** Click a hyperlink in the *Outbreak Name* column.

CTRL+click the hyperlinks to open the FortiTIP instance in a new tab.

FortiTIP displays the outbreak information, including a summary, the outbreak details, hunt rules, mitigation, playbooks, and audit logs.

<!-- page 374 -->

If the outbreak alert is not yet available in FortiTIP, it will display Resource Not Found.

The hyperlinks are not accessible without a provisioned FortiTIP instance or FortiTIP license registered to FortiAnalyzer. The hyperlinks will instead return errors that the FortiTIP service is not reachable. For example, you may encounter the following errors:

- If the license is registered, but the FortiTIP instance is not provisioned: "FortiTIP service not reachable at https://auth.fortitip.forticloud.com/jsonrpc. Please check your network connection or availability of service".

- If the asset is not synced from FortiCloud: "Your entitlement is not qualified to use this service".
