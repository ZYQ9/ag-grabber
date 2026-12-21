---
product: "FortiAnalyzer"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/96349350-e847-11f1-831c-8acd96f18539/FortiAnalyzer-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/8.0.3/administration-guide"
chapter: "Incidents & Alerts"
title: "SIEM log parsers"
pages: [437, 444]
---

# SIEM log parsers

<!-- page 437 -->

FortiAnalyzer's SIEM capabilities parse, normalize, and correlate logs from Fortinet products as well as third-party applications. For example, there are built-in log parsers for Apache and Nginx web servers, and the security event logs of Windows and Linux hosts (with Fabric Agent integration). Additionally, more log parsers for other third-party applications can also be added from FortiGuard when FortiAnalyzer has a valid license for the Security Automation Service.

<!-- page 438 -->

The SIEM logs parsed by these log parsers are displayed in *Log View > Logs > All* and can be used when generating reports or creating alert handlers.

Parsing from the built-in log parsers and FortiGuard log parsers is predefined by FortiAnalyzer and does not require manual configuration by administrators. The predefined SIEM log parsers can be managed in *Incidents* *& Alerts > Log Parsers*. This pane includes predefined log parsers, log parsers from FortiGuard, and any custom log parsers that you have imported.

The *Incidents & Alerts > Log Parsers* pane is only available in Fabric ADOMs.

This topic includes information about:

- Log Parsers on page 438

- Assigned Parsers on page 442

For more information about normalized fabric logs, including the normalized log fields, see the Fabric Normalization Reference on the Fortinet Document Library.

## Log Parsers

Go to *Incidents & Alerts > Log Parsers > Log Parsers* to view available log parsers in the table view.

The log parsers are listed in order of priority; they can be moved up or down in the table to change priority. You cannot sort the table using the column headers.

The table view includes the following columns:

| **Column** | **Description** |
|---|---|
| **Name** | The name of the SIEM log parser. |
| **Application/Vendor** | The application of the log parser. |
| **Column** | **Description** |
| **Category** | The category of the log parser. |
| **Origin** | The origin of the log parser. Predefined log parsers indicate the origin is *Built-in*. Log parsers delivered in content packages will indicate the origin is *FortiGuard*. For more information, see Finding Security Automation Service objects on page 380. |
| **Status** | The status of the log parser: *Enabled* or *Disabled*. |
| **Priority** | The priority of the log parser. To change the priority of a log parser, select the parser and click *Move Up* or *Move Down*. Alternatively, you can click and hold the checkbox column for the row to drag and drop the log parser to the appropriate priority in the table. |

<!-- page 439 -->

You can also view the SIEM logs from *Log View > Logs > All*. Filter the log view by `Data Parser Name` `= name of the log parser` to display the related logs. For example, filter by `Data Parser Name =` `FortiGate Log Parser` to display logs related to the FortiGate Log Parser.

You can perform the following actions from *Incidents & Alerts > Log Parsers > Log Parsers*:

| **Action** | **Description** |
|---|---|
| **Create New** | Create a new log parser from within the GUI. Log parsers must include the following three sections: • header: Basic information, including name, category, and application. • data_source: Checks if patterns in logs match the device. • parser: Includes two sub parts: • rules: Includes the trigger and the subsequent actions. In other words, if "trigger", then do "actions". • field_map: Value to fields in the siemdb. For more information, see Custom Log Parsers on the Fortinet Document Library. |
| **View** | View the selected log parser configuration. Click *text* or *tree* to toggle the view of the configuration. In both views, you can use the search function to find text within the configuration. In the *text* view, you can enable or disable the following search features: • *match case* • *regexp* • *by word* In the *tree* view, you can collapse and expand sections for readability. You can also use the breadcrumb feature to expand and highlight an individual section or line. The tree view also provides a copy button to copy highlighted text. |
| **Action** | **Description** |
| **Clone** | Clone the selected log parser. |
| **Move Up / Move Down** | Increase (*Move Up*) or decrease (*Move Down*) the priority of a log parser. Alternatively, you can click and hold the checkbox column for the row to drag and drop the log parser to the appropriate priority in the table. |
| **View Logs** | Open the *Log View for Log Parser* pane to display all related SIEM logs in a table view. |
| **Disable** | Disable a log parser. You cannot disable a log parser if it is assigned and in use. Once disabled, the log parser will be included in the *Uninstalled Parsers* pane. |
| **Validate** | Validate a raw log with the selected log parser. You cannot perform the *Validate* action with more than one log parser at a time. |
| **Delete** | Delete a custom log parser. You cannot delete a predefined log parser. |
| **Import** | Import a custom log parser. The log parser must be in JSON format. If needed, you can select *Overwrite custom parser*; you cannot overwrite predefined parsers. For more information, see Custom Log Parsers on the Fortinet Document Library. |
| **Export** | Export a log parser in the JSON format. Select a location to save the JSON file locally. |
| **Uninstalled Log Parsers** | This button includes the number of uninstalled log parsers. Click to open the *Uninstalled Parsers* pane. The *Uninstalled Parsers* pane lists all the currently uninstalled (disabled) log parsers. Sort the columns or use the search bar to find a specific log parser in the list. To install (enable) log parsers, select the checkbox for the log parser(s) and, in the tool bar, click *Install*. Clicking *Install* in the *Install* column will only install that individual log parser. |

<!-- page 440 -->

Third-party logs can be parsed in JSON format.

**To use the log parser analyzer panel:**

The *Toggle Analyzer Panel* option is available when viewing, creating, editing, or cloning a log parser. This tool allows you to try the parser with a manually pasted log line, displaying the parsed fields, activated matchers, and activated rules based on the log.

**1.** Go to *Incidents & Alerts > Log Parsers > Log Parsers*. **2.** Select the log parser to analyze, and click *View*. **3.** In the *View* pane, click *Toggle Analyzer Panel*. **4.** In the *Enter One Sample Log to Analyze* field, paste a raw log line.

<!-- page 441 -->

**5.** Click *Analyze*. The following sections display in the analyzer panel:

| **Section** | **Description** |
|---|---|
| **Parsed Fields** | Displays the parsed fields and the content from the analyzed log. Click the locate icon to view which rule or pattern parsed the field from the log. |
| **Activated Matcher** | Displays the data captured by the activated matcher. Click the locate icon to view the pattern in the log parser. |
| **Activated Rules** | Displays the activated rules and the corresponding data from the analyzed log. Click the locate icon to view the rule in the log parser. |

There is a locate icon for each parsed field, activated matcher, and activated rule in the analyzer panel. Click the icon to locate the relevant content in the log parser editor. The *tree* view scrolls to the section of the log parser and highlights the content.

If the log cannot be matched/parsed by the log parser, the analyzer panel displays `No Data`.

See below for a sample log analyzed for the predefined Apache Log Parser.

<!-- page 442 -->

## Assigned Parsers

Devices are assigned automatically according to the log matching patterns (data_source) defined in the parser.

Go to *Incidents & Alerts > Log Parsers > Assigned Parsers* to view the devices/applications and their current log parser assignments in a table view.

In some cases, a `SIEM-Device` is automatically created for third-party application log parsers, such as those from FortiGuard. These devices are automatically assigned according to the matched patterns on the raw logs. For example, see Microsoft management activity API connector on page 380.

<!-- page 443 -->

If the raw logs are not matched to any log parser, the Generic SYSLOG parser will be automatically assigned to the device.

**To assign a log parser to a device/application:**

**1.** In *Incidents & Alerts > Log Parsers > Assigned Parsers*, click *Create New*. The *Assign Parser* pane displays. **2.** From the *Device ID* dropdown, select a device for the log parser assignment. **3.** From the *Application* dropdown, select an application for the log parser assignment. **4.** From the *Current Parser* dropdown, select the log parser. The log parser must use the selected *Application*. See *Incidents & Alerts > Log Parsers > Log Parsers* to determine which application is used by the log parser. **5.** Click *OK*.

**To edit a log parser assignment:**

**1.** In *Incidents & Alerts > Log Parsers > Assigned Parsers*, click *Create New*. The *Change Parser* pane displays. **2.** From the *Current Parser* dropdown, select the log parser. The log parser must use the selected *Application*. See *Incidents & Alerts > Log Parsers > Log Parsers* to determine which application is used by the log parser. **3.** Click *OK*.

<!-- page 444 -->
