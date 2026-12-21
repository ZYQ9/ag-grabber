---
product: "FortiAnalyzer"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/96349350-e847-11f1-831c-8acd96f18539/FortiAnalyzer-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/8.0.3/administration-guide"
chapter: "Fabric View"
title: "Asset Identity Center"
pages: [193, 213]
---

# Asset Identity Center

<!-- page 193 -->

The *Fabric View > Asset Identity Center* is the central location for security analysts to view endpoint and user information to make sure they are compliant. Endpoints are important assets in a network as they are the main entry points in a cybersecurity breach.

The asset information is useful for the following:

- **Incident response**: check assets that are infected or vulnerable as part of your SOC analysis and incident response process.

- **Compliance**: identify unknown and non-compliant users and endpoints.

The *Asset Identity Center* is also useful for user and endpoint mapping. Some users might use multiple endpoints in the network, endpoints might use multiple different interfaces to connect, network interfaces might have multiple IP addresses, and so on. A map of users and their endpoints gives you better visibility when you analyze logs, events, and incidents. This also helps with your reporting.

This topic includes the following information:

- Asset Summary on page 193

- Identity Summary on page 195

- Asset List on page 196

- Identity List on page 201

- OT View on page 204

- Configuring endpoint and end user data sources on page 210

## Asset Summary

The *Asset* dashboard in *Fabric View > Asset Identity Center > Summary* includes widgets for analysis of endpoints.

You can click *Toggle Widgets* to select which widgets are visible on the dashboard, and refine the list of endpoints included in the widgets by using the dashboard filter. You can also apply filters from some widgets.

By default, the following widgets are displayed in the dashboard:

<!-- page 194 -->

| **Widget** | **Description** |
|---|---|
| **OT/IoT Vulnerability** | Displays OT/IoT vulnerabilities detected on assets by severity. |
| **Top 10 OT/IoT Vulnerability** | Displays the top 10 OT/IoT vulnerabilities detected on assets. |
| **Top 10 Asset with OT/IoT** **Vulnerability** | Displays the top 10 assets with OT/IoT vulnerabilities detected. |
| **OT/IoT Mitigated** **Vulnerability (60 Days)** | Displays the top assets with mitigated OT/IoT vulnerabilties in the past 60 days. Click the settings icon to sort in ascending or descending order, and to filter by top 5, top 10, or top 20. |
| **Detection Method** | Displays endpoint detections by method. |
| **Detection Source** | Displays a breakdown of the asset center data sources. Click the settings icon to sort in ascending or descending order, and to filter by top 5, top 10, or top 20. |
| **Identification/Unidentified** **Asset** | Displays the number of detected endpoint assets that are identified and unidentified. |
| **Hardware/OS Distribution** | Displays endpoint hardware operating system distribution. Click the settings icon to adjust the view, and to filter by top 5, top 10, or top 20. |
| **Discovery Timeline** | Displays an asset discovery timeline. Click the settings icon to adjust the time filter or disable/enable the refresh interval. |
| **Identified Active Asset** | Displays identified asset visibility over the past 24 hours to 52 weeks. |
| **Assets By Location** | Displays identified assets by location. Click the settings icon to adjust the view, and to filter by top 5, top 10, or top 20. |
| **Identified Activity Timeline** | Displays a first seen, last update, and last seen identified asset activity timeline. Click the settings icon to adjust the time filter or disable/enable the refresh interval. |
| **Changes Timeline** | Displays an asset changes timeline. Click the settings icon to adjust the time filter or disable/enable the refresh interval. |
| **Unidentifed Active Asset** | Displays unidentified asset visibility over the past 24 hours to 52 weeks. |
| **Unidentifed Activity Timeline** | Displays a first seen, last update, and last seen unidentified asset activity timeline. Click the settings icon to adjust the time filter or disable/enable the refresh interval. |

<!-- page 195 -->

**To use the dashboard filter:**

**1.** Go to *Fabric View > Asset Identity Center > Summary*, and select *Asset*. **2.** Click the settings icon in the top-right corner of the pane. The following options are displayed.

| **Tags Filter** | Select *Include* or *Exclude*, and select a tag from the *Tags Field* dropdown. You can click the add icon next to the tags field to add additional items to be included or excluded. Click the trash icon to remove a field. |
|---|---|
| **Hardware\OS** | Select a hardware/OS type from the dropdown to only display endpoints with the matching hardware or operating system type. |
| **Detect Method** | Select a detection method in the dropdown to only display endpoints that were detected by the specified method. |
| **Device Filter** | Select devices to filter by or select *All*. |

**3.** Click *OK*.

## Identity Summary

The *Identity* dashboard in *Fabric View > Asset Identity Center > Summary* includes widgets for analysis of end users.

You can click *Toggle Widgets* to select which widgets are visible on the dashboard, and refine the list of endpoints included in the widgets by using the dashboard filter. You can also apply filters from some widgets.

By default, the following widgets are displayed in the dashboard:

| **Top Users** | Displays asset user data. Click the settings icon to sort in ascending or descending order, and to filter by top 5, top 10, or top 20. |
|---|---|
| **Number of Active Users** | Displays user visibility data over the past 24 hours to 52 weeks. |
| **User Groups** | Displays user groups. Click the settings icon to sort in ascending or descending order, and to filter by top 5, top 10, or top 20. |
| **User's Location** | Displays user numbers by location. Click the settings icon to sort in ascending or descending order, and to filter by top 5, top 10, or top 20. |
| **User's Manager** | Displays user numbers by manager. Click the settings icon to sort in ascending or descending order, and to filter by top 5, top 10, or top 20. |
| **Discovery Timeline** | Displays the user discovery timeline. Click the settings icon to adjust the time filter or disable/enable the refresh interval. |
| **Activity Timeline** | Displays the user activity timeline. Click the settings icon to adjust the time filter or disable/enable the refresh interval. |
| **Endpoint Tag Distribution** | Displays the distribution of endpoint tags. Click the settings icon to sort in ascending or descending order, and to filter by top 5, top 10, or top 20. |

<!-- page 196 -->

**To use the dashboard filter:**

**1.** Go to *Fabric View > Asset Identity Center > Summary* and select *Identity*. **2.** Click the settings icon in the top-right corner of the pane. The following options are displayed.

| **Device Filter** | Select devices to filter by or select *All*. |
|---|---|
| **User Group** | Select user groups to filter by or select *All*. |

**3.** Click *OK*.

## Asset List

To open the Asset List, go to *Fabric View > Asset Identity Center > Asset Identity List* and select *Asset* in the top-right corner of the pane.

There are two widgets at the top of the pane:

- *Top 10 Risky Assets*: displays the top 10 risky assets based on risk score.

- *Top 10 Vulnerable Assets*: displays the top 10 most vulnerable assets based on number of vulnerabilities. Note that this widget does not include low severity vulnerabilities.

<!-- page 197 -->

The table below the widgets lists all endpoints and users from relevant logs. While the widgets provide this information at a glance, you can also sort the table by *Risk Score* or *Vulnerabilities* to see which endpoints and users have the highest risk or number of vulnerabilities.

If there is no FortiClient in your installation, then endpoint and end user information is limited.

- Endpoints are detected based on MAC address and displayed by IP address instead of host name.

- User related information might not be available.

- Detailed information such as OS version, avatar, and social ID information are not available.

When applicable to your environment, endpoint information from VMware logs will also be included in the Asset and Identity tables. This requires a third-party vSphere connector. For more information, see Connector actions on page 403.

The following default columns are available in the table. You can click the settings icon above the table to add or remove columns according to your needs.

| **Column** | **Description** |
|---|---|
| **Endpoint Name** | Endpoint host name. |
| **User** | The name of the user. Click the name to view the corresponding user information in the *Identity Center* pane. |
| **Importance** | The importance for the asset. You can update the importance for an asset by double- clicking the asset and, in the endpoint details pane, selecting the importance: • *Regular Asset* • *Important Asset* • *Critical Asset* • *Mission Critical Asset* |
| **Risk Score** | The risk score for the asset based on its related alerts and vulnerabilities. |
| **Vulnerabilities** | The number of vulnerabilities for critical, high, medium, and low vulnerabilities. Endpoint vulnerability information is retrieved when a playbook runs the *Get* *Vulnerabilities* action using the FortiClient EMS connector. See Automation on page 401. Click a record in the *Vulnerabilities* column to display the *View Vulnerabilities* pane. This pane includes a table view with the following columns: • *Vulnerability ID* • *Type* • *Severity* • *Reference* • *Description* Click a hyperlink in the *Reference* column to view the vulnerability details in the National Institute of Standards and Technology (NIST) National Vulnerability Database (NVD). |
| **Column** | **Description** |
| **OT/IoT** **Vulnerabilities** | The number of OT/IoT vulnerabilities. Click the number to view the details. To view the details of the vulnerability, you must have a valid license for the OT/IoT service (Industrial Security Service). |
| **Tags** | Tags are used to group and identify assets to assist SOC analysts with incident management and prioritization. Tags can be defined by FortiClient EMS or when creating subnets and subnet groups in FortiAnalyzer. FortiClient EMS tags are determined based on the *Classification Tag* assigned in FortiClient EMS. Tags are displayed in the Asset Center when a playbook retrieves information about that endpoint using the *Get Endpoints* task available with a FortiClient EMS connector. See Connector actions on page 403. Subnet tags are configurable when creating new subnets and subnet groups in FortiAnalyzer. See Subnets on page 213. |
| **IP Address** | IP address the endpoint is connected to. A user might be connected to multiple endpoints. |
| **MAC Address** | Endpoint MAC address. |
| **Hardware / OS** | OS name and version. |
| **Last Update** | The date and time the log was updated. Click the time to view the latest logs in a separate tab for *Log View*. |

<!-- page 198 -->

**To filter the asset list:**

**1.** In the toolbar, select a time period from the dropdown. This will filter the widgets and the table view. **2.** In the search bar above the table, click *Add Filter*. These filters are only applied to the table view. **3.** Select the field, and then select the value. **4.** Click *Apply*.

**To create a custom view:**

**1.** Filter the asset list using the time period dropdown and the search bar. **2.** Click *Create Custom View*. The *Create Custom View* dialog displays. The *Time Period* and *Search* are populated according to the currently set filters. **3.** In the *Name* field, enter a name for the custom view. **4.** Toggle *Privacy* to *Private* or *Public*. **5.** Click *OK* to save the custom view. The view is saved under *Fabric View > Asset Identity Center > Custom View*. After the custom view is created, you can rename, change the privacy setting, duplicate, or delete the custom view by clicking the settings icon next to the custom view name.

<!-- page 199 -->

**To download the table view as a CSV file:**

**1.** Filter the table view using the time period dropdown and the search bar. **2.** Click *Download*. The *Export to CSV* dialog displays. **3.** In the *File Name* field, enter a file name. **4.** For *Options*, select one of the following:

- *Export all columns*: export all columns, regardless of the columns that are enabled for the table in the GUI.

- *Export customized columns only*: export only the columns that have been enabled in the GUI. Click the settings icon above the table view to enable/disable columns. **5.** Click *OK*. **6.** Select a location for the file, and click *Save*.

### Endpoint details

Click an asset in one of the widgets or double-click a record in the table to display the endpoint details.

The endpoint details is named according to the endpoint name. It includes the following information:

- Endpoint name

- Risk score

- Importance

- First seen / last active

- Number of critical vulnerabilities, high vulnerabilities, alerts, and associated users

- System properties, including endpoint ID, IP address, MAC address, host name, and more

- Vulnerabilities, if applicable

- Related alerts, if applicable

<!-- page 200 -->

- User information, if applicable; this includes risk score, source FortiGate, location, associated endpoints, and more

You can update the asset importance and investigate alerts from the endpoint details pane.

Note that the header information, including the *Critical Vulns*, *High Vulns*, *Alerts*, and *Associated Users* counts, is fixed to the top of the screen. You can click the counts at the top to jump to that information in the detail view; for example, click the *Associated Users* count to jump to the *Users* section for the endpoint. With a valid subscription and permissions for FortiAI, the admin will also see a *Threat Posture Timeline* option fixed at the top of the screen. For more information about this feature, see FortiAI threat posture timeline on page 205.

You can mouse over information in tables to display tooltips, when available. Tooltips display in the color opposite of the color mode used by the interface, ensuring they are easily visible. Note that tooltip appearance delay is 300ms.

**To update the asset importance:**

**1.** In the endpoint details pane, click the current asset importance. **2.** Select one of the following from the list of asset importance:

- *Regular Asset*

- *Important Asset*

- *Critical Asset*

- *Mission Critical Asset*

**To investigate vulnerabilities from the endpoint details pane:**

**1.** In the endpoint details pane, go to the *Vulnerabilities* table. By default, the table includes the following columns:

- *Vulnerability ID*

- *Type*

- *Severity*

- *Reference*

- *Description*

<!-- page 201 -->

**2.** Click a hyperlink in the *Reference* column to view the vulnerability details in the National Institute of Standards and Technology (NIST) National Vulnerability Database (NVD).

**To investigate related alerts from the endpoint details pane:**

**1.** In the endpoint details pane, go to the *Related Alerts* table. By default, the table includes the following columns:

- *Severity*

- *Last Occurred*

- *Event* You can sort the columns and use the search bar to find a specific alert. Click an alert in the table to display a pane with more information about the alert. The alert details pane is named after the alert. For more information, see *Alert details pane* in Explorer on page 238.

## Identity List

To open the Identity List, go to *Fabric View > Asset Identity Center > Asset Identity List* and select *Identity* in the top-right corner of the pane.

There are two widgets at the top of the pane:

- *Top 10 Risky Users*: displays the top 10 risky users based on risk score.

- *Top 10 Users with Risky Assets*: displays the top 10 user and associated endpoint risk scores.

The table below the widgets lists all users from relevant logs.

<!-- page 202 -->

End user information is limited if there is no FortiClient in your installation.

- Endpoints are detected based on MAC address and displayed by IP address instead of host name.

- User related information might not be available.

- Detailed information such as OS version, avatar, and social ID information are not available.

When applicable to your environment, endpoint information from VMware logs will also be included in the Asset and Identity tables. This requires a third-party vSphere connector. For more information, see Connector actions on page 403.

The following default columns are available in the table. You can click the settings icon above the table to add or remove columns according to your needs.

| **Column** | **Description** |
|---|---|
| **User Name** | The name of the user. |
| **First Name** | The user's first name. |
| **Last Name** | The user's last name. |
| **Title** | The user's title. |
| **Department** | The user's department. |
| **Manager** | The user's manager. |
| **Location** | The user's location. |
| **Endpoints** | Endpoint host name, IP address, or MAC address. A user may be connected to multiple endpoints. Click the endpoint to display the corresponding endpoint details pane. For more information, see the endpoint details pane in Asset List on page 196. |
| **Max Endpoint Risk** | The highest risk score for an associated endpoint. |
| **Risk Score** | The risk score for the user based on their related alerts and vulnerabilities. |
| **First Seen** | The first seen time according to the logs. |
| **Last Seen** | The last seen time according to the logs. |

**To filter the identity list:**

**1.** In the toolbar, select a time period from the dropdown. This will filter the widgets and the table view. **2.** In the search bar above the table, click *Add Filter*. These filters are only applied to the table view. **3.** Select the field, and then select the value. **4.** Click *Apply*.

<!-- page 203 -->

**To create a custom view:**

**1.** Filter the identity list using the time period dropdown and the search bar. **2.** Click *Create Custom View*. The *Create Custom View* dialog displays. The *Time Period* and *Search* are populated according to the currently set filters. **3.** In the *Name* field, enter a name for the custom view. **4.** Toggle *Privacy* to *Private* or *Public*. **5.** Click *OK* to save the custom view. The view is saved under *Fabric View > Asset Identity Center > Custom View*. After the custom view is created, you can rename, change the privacy setting, duplicate, or delete the custom view by clicking the settings icon next to the custom view name.

**To download the table view as a CSV file:**

**1.** Filter the table view using the time period dropdown and the search bar. **2.** Click *Download*. The *Export to CSV* dialog displays. **3.** In the *File Name* field, enter a file name. **4.** For *Options*, select one of the following:

- *Export all columns*: export all columns, regardless of the columns that are enabled for the table in the GUI.

- *Export customized columns only*: export only the columns that have been enabled in the GUI. Click the settings icon above the table view to enable/disable columns. **5.** Click *OK*. **6.** Select a location for the file, and click *Save*.

**To configure the display settings in the Social column:**

**1.** Go to *Log View* >*Tools icon* > *User Display Preferences*. **2.** Select the order preference tab you want to configure. Tabs include *Name*, *Picture*, *Email*, *Phone Number*, and *Social*. **3.** Rearrange the order preference as per your needs by drag-and-dropping an entry. For names, pictures, emails, and phone numbers, only the top entry will appear in the identity pop-up window. **4.** User information can be disabled by moving the *Show* toggle to the *Off* position in the respective tabs.

<!-- page 204 -->

### User profile pane

Click a user in one of the widgets or double-click a record in the table to display the user profile details.

The user profile pane is named according to the user name. It includes the following information:

- First name / last name

- Risk score

- First seen / last active

- Number of alerts and associated endpoints

- User information, if applicable; this includes risk score, source FortiGate, location, associated endpoints, and more Click the associated endpoint to open the endpoint details pane. For more information about this pane, see *Endpoint details pane* in Asset List on page 196.

- Related alerts, if applicable Click an alert to review the alert details. The alert details pane is named after the alert. For more information, see *Alert details pane* in Explorer on page 238.

## OT View

The *Fabric View > Asset Identity Center > Asset Identity List > OT View* displays the relationships between endpoints, allowing you to analyze the structure. While in *OT View*, you can click and drag to pan the view of the OT information. View controls are also available in the top right of the pane to zoom in, zoom out, and fit view.

FortiOS devices must use version 7.4 or higher to send OT information to FortiAnalyzer.

The following actions are available in the toolbar:

<!-- page 205 -->

| **Option** | **Description** |
|---|---|
| **Select Devices** | Select the devices include in the OT view. |
| **Group By** | Select how the devices should be grouped in the OT view. |
| **Lock/Unlock View** | Lock or unlock the endpoints. After unlocking, the device can move only in parallel at the level. |
| **Hide/Show** **Connection** | Hide or show the connection cables between devices. |
| **Search** | Search for an endpoint in the OT view. |
| **Custom View** | Save the current view as a custom view. |

**To create a custom view:**

**1.** In the toolbar, click the column settings icon, and select the columns you want to display. **2.** Click *Custom View*. The *Save as New Custom View* dialog is displayed. **3.** In the *Name* field, enter a name for the custom view, and click *OK*. The view is saved under *Fabric View >* *Asset Identity Center > Custom View*.

**To change the visibility of a custom view:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** In *Fabric View > Asset Identity Center > Custom View*, select the menu icon next to your custom view, and select *Share with Others*. You can also *Rename*, *Save As* (clone), or *Delete* the custom view. **3.** Set the *Privacy* field to *On: Public* or *Off: Private*, and click *OK*.

## FortiAI threat posture timeline

The *FortiAI Threat Posture Timeline* leverages FortiAI to summarize an endpoint's threat posture, including its traffic, sessions, and threat score over the selected timeline.

<!-- page 206 -->

The *FortiAI Threat Posture Timeline* requires a valid license for FortiAI, and can only be used by administrators with appropriate access. For more information, see FortiAI on page 444.

The *FortiAI Threat Posture Timeline* is accessed from the *Fabric View > Asset Identity Center > Asset Identity* *List*. Right-click an asset record and select *Open FortiAI Threat Posture Timeline* from the shortcut menu. Alternatively, you can double-click the record to open the *Endpoint details* view, and then click *Threat Posture*

<!-- page 207 -->

*Timeline*. For example, see below.

Once you access the *FortiAI Threat Posture Timeline*, the *FortiAI Endpoint Analysis Agent* will begin fetching related log and alert data to perform analysis and provide a summary. Select the desired timeframe from the dropdown at the top of the pane to ensure the agent is using the desired logs in its analysis. If you change the timeframe after the analysis is complete, the agent will fetch logs again to perform a new analysis.

The *FortiAI Threat Posture Timeline* displays information in three widgets.

| **Widget** | **Description** |
|---|---|
| **Timeline** | The timeline displays the selected data in a line chart. Use the buttons at the top of the pane to toggle between *Traffic*, *Sessions*, and *Threat Score* over time in the line chart. Toggling between *Traffic*, *Sessions*, and *Threat Score* will not trigger a new analysis from the agent. The endpoint's *Alerts* and source logs are displayed just below the line chart. The source logs are captured in the timeline by device type (for example, *FortiGate*). |
| **Widget** | **Description** |
|  | Mouse over the line chart, alerts, or source device types to display the related information in a tooltip. |
| **FortiAI Endpoint Analysis** **Agent** | The FortiAI Endpoint Analysis Agent displays summary and rationale from the agent. You can collapse the *Summary* or the *Analysis Details* according to your needs for readability. For example, the *Summary* is collapsed in the image below so the admin can review the *Analysis Details*. Alternatively, click *More > Export PDF* to export a PDF of the information from the agent. |

> Alternatively, click *More > Export PDF* to export a PDF of the information from the agent.

| **Highlights** | When applicable, highlights from the agent will display in the widget at the bottom of the pane. Mouse over the highlight to emphasize the relate information in the timeline above. |
|---|---|

<!-- page 208 -->

<!-- page 209 -->

| **Widget** | **Description** |
|---|---|
|  | For example, the admin is mousing over the first highlight in the image below; the related *Alerts* and source logs from the *FortiGate* are emphasized in the timeline. |

From the More dropdown, you can perform the following actions:

- *Export PDF*: The PDF displays all information from the agent, including the list of highlights. The PDF will also include the currently selected view of timeline (*Traffic*, *Sessions*, or *Threat Score*). In the example below, *Sessions* was selected when the PDF was exported.

- *Create New Incident*: Create a new incident.

- *Add to Existing Incident*: Select an existing incident to add the information to.

<!-- page 210 -->

For more information about incidents, see Raising an incident on page 224.

## Configuring endpoint and end user data sources

You can configure the data sources used in the *Fabric View > Asset Identity Center > Asset Identity List* to specify which sources are used to identify endpoints and end users. Data source modification is configured per ADOM.

The following data sources are configurable in FortiAnalyzer:

| **FortiGate Log** | By default, the log identification of endpoints and end users is enabled for all devices and subnets. You can create rules to specify which FortiGate devices and which subnets are excluded in the data source. Set the status to *OFF* to disable UEBA identification on the specified devices or all devices. |
|---|---|
| **FortiClient Log** | By default, the log identification of endpoints and end users is enabled for all devices. You can create rules to specify which FortiClient devices are excluded in the data source. Set the status to *OFF* to disable identification of endpoints and end users from the specified devices or all devices. |
| **FortiMail Log** | By default, the log identification of endpoints and end users is disabled for all devices. You can create rules to specify which FortiMail devices and domains are included in the data source. |
| **FortiWeb Log** | By default, the log identification of endpoints and end users is enabled for all devices. You can create rules to specify which FortiWeb devices and which subnets are excluded in the data source. Set the status to *OFF* to disable UEBA identification on the specified devices or all devices. |
| **FortiNAC Log** | By default, the log identification of endpoints and end users is enabled for all devices. You can create rules to specify which FortiNAC devices and which subnets can be excluded in the data source. Set the status to *OFF* to disable UEBA identification on the specified devices or all devices. |
| **EMS Connector** | By default, the log identification of endpoints and end users is disabled for all EMS connectors. You can create rules to specify which EMS connectors can be included in the data source. |

Rules created for individual devices have priority over those created for "all devices". You can configure the same data source multiple times when the device or connector is unique. When a conflict arises, you will see a message indicating the data source for that device already exists, and you will have the option to override the existing data source.

<!-- page 211 -->

**To configure data sources:**

**1.** Go to *Fabric View > Asset Identity Center > Asset Identity List*, and click *Data Sources*. The *Data Source Selection* dialog opens. You can create, edit, and delete data sources in this dialog. **2.** To create a new data source, click *Create New*. The *Data Source Selection* dialog displays. **3.** Configure your data source. Different fields appear for different data source types:

| **Data Source** | Select the data source that you want to configure. Data sources include *FortiGate Log*, *FortiClient Log*, *FortiMail Log*, *FortiWeb Log*, *FortiNAC Log*, and *EMS Connector*. Depending on your selection, different configurable fields will appear below. |
|---|---|
| **Status** | Enable or disable the data source by setting the *Status* to *ON* or *OFF*. When the data source is disabled, FortiAnalyzer will not identify endpoints and end users in this ADOM from the devices, domains, or connectors configured in the data source. |
| **Devices** | *Devices* is only available when the data source is *FortiGate Log*, *FortiClient Log*, *FortiMail Log*, *FortiWeb Log*, or *FortiNAC Log*. Select *All Devices* or *Specify* to select individual devices. |
| **Exclude Subnets** | *Exclude Subnets* is only available when the data source is *FortiGate Log*, *FortiWeb Log*, or *FortiNAC Log*. Select subnets to be excluded from the data source selection. You can create subnets in *Fabric View > Fabric > Subnets*. See Subnets on page 213. |
| **Include Domains** | *Include Domains* is only available when the data source is *FortiMail Log*. Enter domains to be included in the data source selection. |
| **Connectors** | *Connectors* is only available when the data source is *EMS Connector*. Select an EMS connector to be included in the data source selection. See Configuring security fabric connectors on page 414. |

**4.** Click *OK* to save changes to the data source. Once created, you can edit and delete the data sources from the *Data Source Selection* dialog.

## Enrich assets and identities with Active Directory

The *Active Directory Connector* can be configured to retrieve personal information and device information to enhance the asset and identity information in FortiAnalyzer. This information can be used to more accurately correlate alerts and more effectively investigate incidents and risky endpoints.

In *Fabric View > Asset Identity Center > Asset Identity List*, enriched assets and identities will be indicated by "`AD/<Active Directory connector name> [...]`" in the *Source* column.

In the *Identity* table, the following fields are enriched by information from Active Directory (AD):

<!-- page 212 -->

- First Name

- Last Name

- Title

- Department

- Manager

- Location

- Phone

- User Group

- Source Details

Double-click an AD-enriched record in the *Asset* or *Identity* tables to view the enriched information for the related user.

**To enrich assets and identities with Active Directory:**

**1.** In the FortiAnalyzer CLI, enable the following:

```
config system log ueba
       set hostname-ep-unifier enable
end
```

**2.** Go to *Incidents & Alerts > Automation > Active Connectors*. **3.** Select the *Active Directory Connector* and click *Edit*. **4.** Configure the following options:

| **Option** | **Description** |
|---|---|
| **IP/FQDN** | Enter the IP or fully qualified domain name for your Windows AD. |
| **User Name** | Enter the username to access Windows AD. |
| **Password** | Enter the password to access Windows AD. |
| **Base DN** | Enter the base distinguished name (DN) to find the user in Windows AD. |
| **Bind DN** | (Optional) Enter the bind DN for the user. |
| **Port** | (Optional) Enter the port to access Windows AD. |
| **Use TLS** | (Optional) Select *True* to use TLS, if desired. |

**5.** Click *OK*. **6.** Toggle the *Active Directory Connector* to enabled. A playbook named *Enrich Users and Endpoints with Active Directory* is automatically added for the default connector. This playbook is disabled by default. A corresponding playbook will also be created for each new *Active Directory Connector* that is added. **7.** Go to *Incidents & Alerts > Automation > Playbook*. **8.** Select *Enrich Users and Endpoints with Active Directory*, and click *Enable*. This playbook uses the *Active Directory Connector* to retrieve object details of the User and Computer from AD. The playbook uses the Local connector to enrich the *Asset and Identity Center* with the retrieved information.

<!-- page 213 -->
