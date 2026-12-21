---
product: "FortiAnalyzer"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/9b4333c5-e847-11f1-831c-8acd96f18539/FortiAnalyzer-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/7.6.9/administration-guide"
chapter: "Log View and Log Quota Management"
title: "Log messages"
pages: [160, 175]
---

# Log messages

<!-- page 160 -->

You can view log information by device or by log group.

## Viewing the log message list of a specific log type

You can find FortiMail and FortiWeb logs in their default ADOMs.

**To view the log message list:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *Log View > Logs > Fortinet Logs*, and select the appropriate device type. **3.** From the toolbar, select the appropriate log type. The corresponding log messages list is displayed.

## Viewing message details

**To view message details:**

**1.** Double-click a message in the message list. The details pane is displayed to the right of the message list, with the fields categorized in tree view.

<!-- page 161 -->

You can display the log details pane below the message list by clicking the *Bottom* icon in the log details pane. When the log details pane is displayed below the message list, you can move it to the right of the log message list by clicking the *Right* icon. This is sometimes referred to as docking the pane to the bottom or right of the screen.

The log details pane provides shortcuts for adding or replacing filters and for showing or hiding a column. Right-click a log field to select an option.

If the log message contains UTM logs, you can click the UTM log icon in the log details pane to open the UTM log view window.

If the log message contains IPS signature information, you can click the IPS signature link under *Attack Name* to view the IPS Signature details in a dialog window.

<!-- page 162 -->

**To view FortiWEB packet logs:**

**1.** Go to *Log View > Logs > Fortinet Logs*, and select the FortiWeb device type. **2.** From the log type dropdown, select *Attack* log. **3.** Double-click a message in the list to open the log details pane. **4.** In the *Data* field, click the *Device* icon. The *View Attack Content* dialog displays a subset of FortiWEB's packet log (headers, arguments, and a truncated HTTP body). The maximum size of the packet log is 8 KB.

The *Device* icon is also available in the *Data* column. To display the column, click *More* *Columns*, and select *Data* from the dropdown.

**To download an encrypted archive file in ZIP format:**

You can set packet capture (PCAP) files to download from FortiAnalyzer encrypted and/or in ZIP format.

By default, PCAP files are downloaded in ZIP format. To adjust this setting, use the following command in the FortiAnalyzer CLI:

```
config system log pcap-file
   set download-mode {plain | zip | zip-with-password}
end
```

You can download archive files from logs via the FortiAnalyzer GUI in the log detail panel. The below example demonstrates how to download a PCAP file that is encrypted in ZIP format.

**1.** In the FortiAnalyzer CLI, set the pcap-file download mode to zip-with-password:

```
config system log pcap-file
   set download-mode zip-with-password
end
```

**2.** In the FortiAnalyzer GUI, go to *Log View* and double-click a log containing an archive file. **3.** In the *Data* section, click the download icon for the *Archive* field. The file is downloaded and the password displays in the FortiAnalyzer GUI. You can copy the password, as needed. To unlock the downloaded file, if appropriate, you must use the password.

<!-- page 163 -->

## Customizing displayed columns

The columns displayed in the log message list can be customized and reordered as needed.

**To customize the columns and their order in the table:**

**1.** In the table header, click the settings icon. The available columns vary depending on the device and log type. **2.** Select the columns that should display for the table. Use the search bar above the list to find columns, if needed. When a column is added, it is automatically added in the sequence displayed in the list. The added column is highlighted in the table when added for reference. **3.** To rearrange the order of the columns in the table, drag and drop the columns to the appropriate order in the list. **4.** If needed, you can reset the columns by clicking *Reset to Default*. **5.** To change the default view to the current columns and order,click *Save as Default*. Only a Super_User administrator profile can set the default view. To reset default columns to the system default, see Customizing default columns on page 163. **6.** To save the changes, click away from the list of columns.

You can add or remove a log field column in the log details pane. Double-click a log to open the log details pane, and then right-click the log field and select *Add to* *Columns* or *Remove from Columns*.

## Customizing default columns

In *Log View*, you can select the columns that are displayed as the default. In *Log View > Logs* for the appropriate device type and log type, click the settings icon in the table header. After selecting the appropriate columns, click *Save as Default*. For more information, see Customizing displayed columns on page 163.

Customizing the default column view can only be done on a Super_User administrator profile.

Default column customization is applied per devtype/logtype across all ADOMs.

The GUI displays columns based on the following order of priority:

**1.** Displays the user’s column customizations (if defined). **2.** Displays the default columns set by the Super_User administrator (if defined). **3.** Displays the system default columns.

Customized default column configuration is preserved during upgrades.

To reset default columns to the system default, deselect *all* columns from the *Column* *Settings* selection menu and then select *Set as Default*.

<!-- page 164 -->

## Filtering messages

You can apply filters to the message list. Filters are not case-sensitive by default. If available, select *Tools >* *Case Sensitive Search* to create case-sensitive filters.

### Filtering messages using filters in the toolbar

**1.** Go to the appropriate *Log View*. **2.** In the toolbar, make other selections, such as devices and time period. **3.** From the *More* dropdown, you can toggle between a *Case Sensitve Search* and a *Case Insensitive Search*. **4.** In the table header, click the settings icon to select the available columns in the table. When a column is added, it is automatically added in the sequence displayed in the list. The added column is highlighted in the table when added for reference. You can drag and drop the columns to rearrage their display order. **5.** In the search bar, add filters for the table:

| **Toggling between Filter** **Mode and Text Mode** | From the dropdown next to the search bar, select *Filter Mode* or *Text* *Mode*. The filter criteria is maintained when toggling between the modes. See below for more information about these modes. |
|---|---|
| **Filter Mode** | Click *Add Filter* to select a filter from the dropdown list. Then select an operator (=, !=, <, >, >=, <=, ~, or !~) and a value for the filter; you can begin typing a value to select it from the list. Click *Apply* to add the filter. Click the *Add Filter* again to add another filter. It will be added with an `AND` relationship to the previous filter; click the AND to toggle between `AND` (all filters are met) and `OR` (one of the filters are met). When adding a filter, only displayed columns are available in the dropdown list. To add more columns, click the settings icon in the table header. |
| **Text Mode** | In text mode search, enter the search criteria (log field names, operators, and values). |
| **Remove filters** | After entering filters, you can click the "x" at the left side of the search bar to remove the filters. |
| **Search operators and** **syntax** | Click the help icon at the right end of the *Add Filter* box to view search operators and syntax. See also Filter search operators and syntax on page 166. |
| **CLI string “freestyle” search** | Searches the string within the indexed fields configured using the CLI command: `config ts-index-field`. For example, if the indexed fields have been configured using these CLI commands: `config system sql` `config ts-index-field` `edit "FGT-traffic"` `set value "app,dstip,proto,service,srcip,user,utmaction"` `next` |

<!-- page 165 -->

> `end` `end` Then if you type “`Skype`” in the *Add Filter* box, FortiAnalyzer searches for “Skype” within these indexed fields: `app,dstip,proto,service,srcip,user` and `utmaction`. You can combine freestyle search with other search methods, for example: `Skype user=David`.

UUID logging must be enabled in FortiGate/FortiOS to filter FortiGate traffic logs by object name, including `Source Object` and `Destination Object`. See the FortiGate/FortiOS Administration Guide for more information about UUID logging.

### Filtering messages using the right-click menu

In the log message table view, right-click an entry to select a filter criteria from the menu. Depending on the column you right-clicked, *Log View* uses the column value as the filter criteria. This context-sensitive filter is only available for certain columns.

You can perform the following filter actions from the right-click menu:

- Add a filter entry with an *AND* condition, such as `AND event_type=traffic`

- Add a filter entry with an *AND* negate condition, such as `AND event_type!=traffic`

- Add a filter entry with an *OR* condition, such as `OR event_type=traffic`

- Add a filter entry with an *OR* negate condition, such as `OR event_type!=traffic`

- Replace all filters with the selected entry, such as `event_type=utm`

- Replace all filters with the selected negate, such as `event_type!=utm`

If no filter is used before right-click filtering, the new filter will be added no matter which option is selected in the right-click menu.

To see log field name of a filter/column, right-click the column of a log entry and select a context-sensitive filter. The *Add Filter* box shows log field name. Context-sensitive filters are available for each log field in the log details pane. See Viewing message details on page 160.

### Filtering messages using smart action filters

For *Log View* windows that have an *Action* column, the *Action* column displays smart information according to policy (log field action) and utmaction (UTM profile action).

The *Action* column displays a green checkmark *Accept* icon when both policy and UTM profile allow the traffic to pass through, that is, both the log field action and UTM profile action specify *allow* to this traffic.

The *Action* column displays a red X *Deny* icon and the reason when either the log field action or UTM profile action deny the traffic.

If the traffic is denied due to policy, the deny reason is based on the policy log field action.

<!-- page 166 -->

If the traffic is denied due to UTM profile, the deny reason is based on the FortiView `threattype` from `craction`. `craction` shows which type of threat triggered the UTM action. The `threattype`, `craction`, and `crscore` fields are configured in FortiGate in Log & Report. For more information, see the *FortiOS - Log Message Reference* in the *Fortinet Document Library*.

A filter applied to the *Action* column is always a smart action filter.

The smart action filter uses the FortiGate UTM profile to determine what the *Action* column displays. If the FortiGate UTM profile has set an action to *allow*, then the *Action* column will display that line with a green *Accept* icon, even if the `craction` field defines that traffic as a threat. The green *Accept* icon does not display any explanation. In the scenario where the `craction` field defines the traffic as a threat but the FortiGate UTM profile has set an action to *allow*, that line in the Log View *Action* column displays a green *Accept* icon. The green *Accept* icon does not display any explanation.

### Filter search operators and syntax

| **Operators or symbols** | **Syntax** |
|---|---|
| **And** | Find log entries containing all the search terms. Connect the terms with a space character, or “and”. Examples: **1.** `user=henry group=sales` **2.** `user=henry and group=sales` |
| **Or** | Find log entries containing any of the search terms. Separate the terms with “or” or a comma “,”. Examples: **1.** `user=henry or srcip=10.1.0.15` **2.** `user=henry,linda` |
| **Not** | Find log entries that do NOT contain the search terms. Add “-” before the field name. Example: `-user=henry` |
| **>, <** | Find log entries greater than or less than a value, or within a range. This operator only applies to integer fields. Example: `policyid>1 and policyid<10` |
| **IP subnet, range, subnet list** **search** | Find log entries within a certain IP subnet, IP range, subnet list, or subnet group. Examples: **1.** `srcip=192.168.1.0/24` **2.** `srcip=10.1.0.1-10.1.0.254` **3.** `srcip=SubnetGrp_Name_A` **4.** `srcip=Subnet_Name_A` To create a subnet list or subnet group, see Subnets on page 202. |
| **Reg Exp search** | You can use regular expression searches for all field types. Examples: **1.** `srcip~"192\.168\.1\.*"` **2.** `policyid~"1.*"` **3.** `user~"^A.*"` (to find user starting with "A") |

<!-- page 167 -->

Log View also supports the regex (regular expresion) syntax.

### Filtering FortiClient log messages in FortiGate traffic logs

For FortiClient endpoints registered to FortiGate devices, you can filter log messages in FortiGate traffic log files that are triggered by FortiClient.

**To filter FortiClient log messages:**

**1.** Go to *Log View > Logs > Fortient Logs > FortiGate > Traffic*. **2.** In the *Add Filter* box, type `fct_devid=*`. A list of FortiGate traffic logs triggered by FortiClient is displayed. **3.** In the message log list, select a FortiGate traffic log to view the details. **4.** Click the *FortiClient* tab, and double-click a FortiClient traffic log to see details. The *FortiClient* tab is available only when the FortiGate traffic logs reference FortiClient traffic logs.

### Filtering for event logs generated when FortiManager installs configuration to FortiSASE

When FortiManager is configured to manage FortiSASE, event logs will be generated by FortiOS when configuration is installed to FortiSASE. The log output from FortiOS will include the FortiManager device name as well as the admin username.

**To filter for logs generated when FortiManager installs configuration to FortiSASE:**

**1.** *Log View > Logs > Fortinet Logs > FortiGate* **2.** From the *Event* dropdown, select *FortiSASE*. The *Remote Device Name* column displays the FortiManager device name. The *Remote Admin* column displays the FortiManager admin username.

## Threat Hunting

The *Threat Hunting* pane offers a SOC analytics dashboard using the SIEM database. *Threat Hunting* uses cached data to allow SOC analysts to quickly drilldown on logs in fields of interest. To view the *Threat Hunting* dashboard, go to *Log View > Logs > Threat Hunting*. The *Threat Hunting* dashboard includes a log count chart and SIEM log analytics table.

The *Threat Hunting* dashboard is only available in Fabric ADOMs when ADOMs are enabled.

To change the displayed time range, select a time from the dropdown in the top-left corner of the dashboard. You can configure custom time ranges by selecting either *Last N Minutes*, *Last N Hours*, or *Last N Days*. Apply filters to the dashboard using *Add Filter* or by selecting an item in the table and clicking Add to Hunting. Only logs matching the selected time range and filter are displayed in the SIEM log analytics table.

<!-- page 168 -->

### Using the log count chart

A chart displaying the total log count during the specified time range is presented at the top of the *Threat* *Hunting* dashboard.

You can zoom in and out on the displayed time range by using your mouse's scroll wheel or by adjusting the timebar below the graph. You can adjust the time bar by dragging the start and stop bars on either side of the selected time range, or by clicking and dragging the entire time range to the left or right. Only logs displayed within the time period visible in the chart are shown in the SIEM log analytics table.

### Using the SIEM log analytics table

The SIEM log analytics table contains a list of fields of interest in the left menu as well as the analytics table. You can select a field from the left menu to view corresponding data in the table. The table includes a row for the null value of that field, if applicable. For example, see the image below where *Application Service* is blank (null) in row 5.

Double-click an item in the table to open the log drilldown page which displays detailed log information. Alternatively, you can select an item in the table and click *View Logs*. A separate pane displays the logs in a table view. This feature includes the same functions as are available in other panes throughout *Log View*, including the search bar filter, time filter, columns settings, right-click filter, and more. See Viewing message details on page 160

<!-- page 169 -->

## Monitoring all types of security and event logs from FortiGate devices

You can monitor all types of security and event logs from FortiGate devices in:

- *Log View > Logs > FortiGate > Security > Summary*

- *Log View > Logs > FortiGate > Event > Summary*

All widgets in these dashboards can be filtered by FortiGate device and timeframe in the toolbar. The widgets can be toggled on/off from the *Toggle Widgets* dropdown. By clicking an event name in the widget, you can open a list view of those logs filtered by the devices and timeframe you selected on the dashboard.

**Security > Summary dashboard:**

<!-- page 170 -->

**Event > Summary dashboard:**

The summary dashboard for event logs includes a *Total Events* widget, which displays a line chart of the event logs by level. You can hover your cursor over the line chart to display a summary of the count and time at that point. This widget cannot be toggled off.

## Viewing historical and real-time logs

By default, *Log View* displays historical logs. *Custom View* and *Chart Builder* are only available in historical log view.

To view real-time logs, in the log message list view toolbar, click *More > Real-time Log*.

To switch back to historical log view, click *More > Historical Log*.

## Viewing raw and formatted logs

By default, *Log View* displays formatted logs. The log view you select affects available view options. You cannot customize columns when viewing raw logs.

To view raw logs, in the log message list view toolbar, click *More > Raw Log* .

To switch back to formatted log view, click *More > Formatted Log*.

For more information about FortiGate raw logs, see the *FortiGate Log Message Reference* in the Fortinet Document Library. For more information about raw logs of other devices, see the *Log Message Reference* for the platform type.

## Custom views

Use *Custom View* to save the filter setting, device selection, and the time period you have specified.

<!-- page 171 -->

Custom views can be set as public or private. Public custom views can be viewed by all administrators, whereas private custom views can only be viewed by the creator. Users cannot make changes to custom views created by other administrators but can right-click the view and select *Save As* to copy it.

**To create a new custom view:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *Log View*, and select a device type and log type. **3.** In the content pane, customize the log view as needed by adding filters, specifying devices, and/or specifying a time period. **4.** In the toolbar, click the *Create Custom View*. **5.** Configure the following options, and click *OK* to save.

| **Option** | **Description** |
|---|---|
| **Name** | Enter a name for the custom view. |
| **Log Type** | Displays the log type currently used to filter *Log View*. This will be used for the custom view. |
| **Devices** | Displays the devices currently used to filter *Log View*. These will be used for the custom view. |
| **Time Period** | Displays the time period used to filter the current content pane. This will be used for the custom view. |
| **Privacy** | Toggle to *Public* or *Private*. • **Public**: Others can view this custom view displayed in *Log View* *> Favorites*. • **Private**: Only you can see this custom view displayed in *Log View* *> Favorites*. |

**To edit a custom view:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to the *Log View > Favorites*, and select the custom view to be updated. **3.** In the toolbar, edit the filter settings. **4.** In the tree menu, select the menu icon next to your custom view, and select *Save*.

**To rename a custom view:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to the *Log View > Favorites*. **3.** Click the menu icon next to your custom view, and select *Rename*. **4.** Change the name of the custom view, and click *OK*.

**To change the visibility of a custom view:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to the *Log View > Favorites*.

<!-- page 172 -->

**3.** Click the menu icon next to your custom view, and select *Share with Others*. **4.** Toggle *Privacy* to *Public* or *Private*, and click *OK*.

## Downloading log messages

You can download historical log messages to the management computer as a text or CSV file. You cannot download real-time log messages.

**To download log messages:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *Log View*, and select a device type and log type. **3.** In the toolbar, click *More > Download*. **4.** In the *Download Logs* dialog box, configure download options:

- In the *Log file format* dropdown list, select *Text* or *CSV*.

- To compress the downloaded file, select *Compress*.

- To download only the current log message page, select *Current Page*. To download all the pages in the log message list, select *All Pages*. **5.** Click *Download*.

By default, the maximum number of logs downloaded from each log download is `100000`. You can update this setting from the FortiAnalyzer CLI using the following command:

```
config system log settings
   set download-max-logs <integer>
end
```

Enter an integer integer between `100` and `5000000`.

## Creating charts with Chart Builder

You can also create charts in *Reports > Report Definitions > Chart Library*. See Chart library on page 480

*Log View* includes a *Chart Builder* for you to build custom charts for each type of log messages.

**To create charts with Chart Builder:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *Log View*, and select a device type and log type. **3.** In the toolbar, click *More > Chart Builder*. **4.** In the *Chart Builder* pane, configure the chart and click *Save*.

<!-- page 173 -->

| **Option** | **Description** |
|---|---|
| **Name** | Enter a name for the chart. |
| **Columns** | Select which columns of data to include in the chart based on the log messages that are displayed on the *Log View* page. |
| **Group By** | Select how to group data in the chart. |
| **Order By** | Select how to order data in the chart. |
| **Sort** | Select a sort order for data in the chart. |
| **Show Limit** | Enter the number of rows to be shown per page. |
| **Device** | Displays the device(s) currently selected in *Log View*. |
| **Time Frame** | Displays the time frame currently selected in *Log View*. |
| **Search** | Displays the filters currently used in *Log View*. |
| **Query** | Displays the query being built. |
| **Preview** | Displays a preview of the chart. |

**5.** Once a chart has been created, it can be inserted into a new report. See Reports Editor tab on page 459.

## User and endpoint ID log fields

Log information about user and endpoint IDs is available in *Log View* and can be viewed by configuring these fields as displayed columns. See Customizing displayed columns on page 163.

*UEBA User ID* and *UEBA Endpoint ID* fields with values below 1024 are special cases which are tracked by FortiAnalyzer's UEBA. See the table below for information on what each value represents.

| **Value** | **Name** | **Description** |
|---|---|---|
| **1** | EPEU_NOT_IMPL_DEVTYPE | EP and EU not implemented for this devtype. |
| **2** | EPEU_NOT_IMPL_LOGTYPE | EP and EU not implemented for this logtype. |
| **3** | EPEU_NO_ENOUGH_INFO | Not enough information to identify an EP or EU. |
| **4** | EPEU_CANNOT_GET_UID | Cannot get a UID range (max limit reached). |
| **5** | EPEU_INTERNAL_ERROR | Internal error (e.g. cannot allocate memory). |
| **6** | EPEU_HA_BACKUP_ASK_FAIL | Ask primary failed and could not recover. |
| **7** | EPEU_HA_REBUILD_THROTTLE | Prevent too many EP and EU requests during database rebuilding. |
| **8** | EPEU_CLIENT_ASK_FAIL | Ask server failed and could not recover. |
| **10** | EPEU_NOT_SUPPORT_LOGVER | Log version is not supported. |
| **Value** | **Name** | **Description** |
| **100** | EPEU_ID_LOCAL_HOST | Local host event, such as a local host event in FortiGate. |
| **101** | EPEU_ID_UNTRACK_IP | IP is public and related interface role is not LAN. |
| **102** | EPEU_ID_UNTRACK_LOGID | Log ID is not identified. |
| **103** | EPEU_ID_UNTRACK_TOOMANYIP | Too many IPs on one MAC. |
| **104** | EPEU_ID_UNTRACK_VPN_IP | Do not track VPN IP. |

<!-- page 174 -->

When a device has FortiClient installed and FortiAnalyzer is able to retrieve endpoint information, all interfaces of this device will belong to a single endpoint with the FCT-UID as the key. For devices without FortiClient that have multiple NICs, each interface appears as a separate endpoint.

The *User ID* and *UEBA User ID* fields are interchangeable and contain the same information. The *Endpoint ID* and *UEBA Endpoint ID* fields are interchangeable and contain the same information.

## FortiMail correlated logs

FortiMail logs support cross-log functionality. When viewing History, Event, Antivirus, or Email Filter logs from FortiMail, you can click the *Session ID* to see correlated logs. For example, when viewing the History logs from FortiMail, you can click the *Session ID* to view the correlated Event, Antivirus, and Email Filter logs in that session.

When VDOMs are used to divide FortiMail into two or more virtual units, cross-log searches display correlated log data from FortiMail’s VDOMs, including those assigned to different ADOMs. VDOM results are included only when performing the cross-log search through FortiMail's History log view, but results include correlated data for all available log types (History, Events, Antivirus, and Email Filter).

**To view correlated FortiMail logs:**

**1.** Go to *Log View > Logs > Fortinet Logs > FortiMail > History*. History logs are used for this example, but the same functionality is available for the other FortiMail log types. **2.** Click the *Session ID* for a History log. The *Correlated Logs for Session ID* pane displays. **3.** Click the log type to view correlated logs for only that log type. Alternatively, click *All* to view correlated logs for all log types. The *All* tab includes the following options:

<!-- page 175 -->

| **Wrap text** | Enabled by default. When enabled, the information will be wrapped in columns according to their width for readability. This applies to columns such as *To*, *From*, *Message*, and *Subject*. |
|---|---|
| **Export to PDF** | Download a PDF of the correlated logs. |
