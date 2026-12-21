---
product: "FortiAnalyzer"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/9b4333c5-e847-11f1-831c-8acd96f18539/FortiAnalyzer-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/7.6.9/administration-guide"
chapter: "Reports"
title: "How reports are populated"
pages: [444, 449]
---

# How reports are populated

<!-- page 444 -->

Reports are generated using logs and data stored in FortiAnalyzer. The type of logs used in the report are determined by datasets configured in FortiAnalyzer. These datasets are included in charts and macros, which are then added to reports alongside cover pages, images, and text to explain content for the user. When the report is run, the report is generated according to the available analytics logs and other relevant data in FortiAnalyzer. For more information about the logs used in reports, see Logs used for reports on page 447.

<!-- page 445 -->

As demonstrated in the image above, reports rely on the following objects configured in FortiAnalyzer:

- **Datasets**: Determine the log type or data source tables to query from the database. For example, a dataset that queries FortiGate logs for botnet events.

- **Charts**: Reference a dataset to visualize queried data in a selected chart type, such as table, bar chart, pie chart, line chart, and more. For example, a line chart that displays number of botnet events over time.

- **Macros**: Reference a dataset to include queried data as text, bandwidth, counter, duration, or a percentage. For example, a macro that displays the total number of botnet events.

When a report is run, the generated report is populated using the charts and macros configured in the report. The data is included according to the datasets referenced in the charts and macros. You can use the *Report* *Guidance* feature to make sure the appropriate analytics logs are available for the report. This feature can help you to troubleshoot the report when it shows `No Data`, or to confirm you have the required logs after creating a custom report. For more information, see Report guidance on page 448.

There are many predefined datasets, charts, and macros used in predefined reports and report templates. If the data (logs) are available, you can generate these predefined reports. You can also clone and customize these predefined reports to alter them according to your unique needs. Alternatively, you can create reports from scratch using custom or predefined datasets, charts, and macros.

If you are using ADOMs, it is important to remember that each ADOM has its own reports, datasets, charts, and macros. For example, ADOMs can only support importing datasets that use the device types supported by that ADOM. Fabric ADOMs, however, can support all reports, regardless of the device type used in the datasets. Fabric ADOMs also support datasets that use the SIEM database (siemdb) to generate the report. Make sure you are in the correct ADOM before creating, editing, or generating a report. For more information, see How ADOMs affect reports on page 446.

When you generate a report, it can take days to assemble the required dataset and produce the report, depending on the required datasets. Instead of assembling datasets at the time of report generation, you can

<!-- page 446 -->

enable the auto-cache feature to assemble the report with the help of an "hcache". This can reduce report generation time significantly. For more information, see How auto-cache works on page 448.

## How ADOMs affect reports

When ADOMs are enabled, each ADOM has its own reports, libraries, and advanced settings. Make sure you are in the correct ADOM before selecting a report. See Switching between ADOMs on page 37.

Some reports are available only when ADOMs are enabled. For example, ADOMs must be enabled to access FortiCarrier, FortiCache, FortiClient, FortiDDoS, FortiMail, FortiSandbox, and FortiWeb reports. In a Security Fabric ADOM, all reports are displayed.

You cannot import reports to ADOMs that do not match the device type used in the charts and datasets for the report. Fabric ADOMs support all reports, regardless of the device type used in the charts and datasets. For example, a FortiGate report cannot be imported to an ADOM for a different device type; it can only be imported to a FortiGate or Fabric ADOM.

You can configure and generate reports for these devices within their respective default ADOM or a Security Fabric ADOM. These devices also have device-specific charts and datasets.

### ADOM limits for reports

The following table identifies FortiAnalyzer ADOM limits for reports.

| **Report object** | **Per ADOM limit** |
|---|---|
| Chart | 5000 |
| Dataset | 5000 |
| Macro | 5000 |
| Layout | 2000 |
| Schedule | 2000 |
| Layout-folder | 100 |
| Output | 2000 |

## Predefined reports, templates, charts, and macros

FortiAnalyzer includes a number of predefined elements you can use to create and/or build reports.

<!-- page 447 -->

| **Predefined...** | **GUI Location** | **Purpose** |
|---|---|---|
| Reports | *Reports > Report Definitions > All* *Reports* | You can generate reports directly or with minimum setting configurations. Predefined reports are actually report templates with basic default setting configurations. |
| Templates | *Reports > Report Definitions >* *Templates* | You can use directly or build upon. Report templates include charts and/or macros and specify the layout of the report. A template populates the *Layout* tab of a report that is to be created. See List of report templates on page 468. |
| Charts | *Reports > Report Definitions >* *Chart Library* | You can use directly or build upon a report template you are creating, or in the *Layout* tab of a report that you are creating. Charts specify what data to extract from logs. |
| Macros | *Reports > Report Definitions >* *Macro Library* | You can use directly or build upon a report template that you are creating, or in the *Layout* tab of a report that you are creating. Macros specify what data to extract from logs. |

## Logs used for reports

*Reports* uses Analytics logs to generate reports. Archive logs are not used to generate reports. For more information, see Data policy and automatic deletion on page 50.

For reports about users, the FortiGate needs to populate the `user` field in the logs sent to FortiAnalyzer.

*Reports* can use the SIEM database (siemdb) to generate reports. Logs in the siemdb are parsed and normalized by predefined log parsers in Fabric ADOMs. This allows the reports to include more information from third-party products and Fortinet products. For example, the data query for the *Endpoint Security Vulnerability Report* is based on the siemdb, and it uses SIEM normalized logs and the fct_mdata. For more information about log parsers, see SIEM log parsers on page 412.

You can use the *Report Guidance* feature to make sure the appropriate Analytics logs are available for a custom or predefined report. For more information, see Report guidance on page 448.

The logs used to generate reports is determined by the chart, datasets, and macros. These can be found in the following panes:

- *Reports > Report Definitions > Chart Library*

- *Reports > Report Definitions > Macro Library*

- *Reports > Report Definitions > Datasets*

## How charts and macros extract data from logs

Reports include charts and/or macros. Each chart and macro is associated with a dataset. When you generate a report, the dataset associated with each chart and macro extracts data from the logs and populates the charts

<!-- page 448 -->

and macros. Each chart requires a specific log type.

FortiAnalyzer includes a number of predefined charts and macros. You can also create custom charts and macros.

## Report guidance

You can use the *Report Guidance* feature to determine if FortiAnalyzer has the appropriate Analytics logs available for a report.

If Analytics logs are not available for a chart or macro used in the report, it will display `No Data` in the report output. For example, the Analytics logs may not be available if;

- logging is not enabled correctly on the device,

- the log requires a FortiGuard license and you do not have one,

- or there are no matching logs at that time.

**To use Report Guidance:**

**1.** Go to *Reports > Report Definitions > All Reports*. **2.** Click the icon in the *Config Recommendation* column for the report. The *Report Guidance* pane dispays for that report. The information in the *Report Guidance* pane is organized by `Item Title` (chart or macro name), `Device Type`, and `Log Type`. The pane indicates the relevant `Log Fields` and if the Analytics logs are available. See below for a partial example from *Report Guidance* for the 360-Degree Security Review report:

```
Item Title: 360 Degree Application Visibility and Control
Device Type: FortiGate
Log Type: app-ctrl
Log Fields: app, appcat
Analytics logs available: Yes
--------------------------------------------------------
Item Title: 360 Degree Threats Detection and Prevention
Device Type: FortiGate
Log Type: app-ctrl
Log Fields: app, appcat
Analytics logs available: Yes
-----------------------------
Device Type: FortiGate
Log Type: attack
Log Fields: attack, severity
Analytics logs available: Yes
```

## How auto-cache works

When you generate a report, it can take days to assemble the required dataset and produce the report, depending on the required datasets. Instead of assembling datasets at the time of report generation, you can enable the *auto-cache* feature for the report. *Auto-cache* is a setting that tells the system to automatically generate *hcache*.

<!-- page 449 -->

*hcache* is a proprietary FortiAnalyzer caching system that stays on the disk in the form of a database table. Unlike other caches, *hcache* tables are persistent and are not removed based on a set period of time.

When a database table is rolled, it becomes "mature", meaning the table will not grow any more. Because the tables will not grow, it is unnecessary to query the database table each time for the same SQL query. *hcache* runs queries on these matured database tables in advance and caches the interim results of each query. When it is time to generate the report, much of the datasets are already assembled, and the system only needs to merge the results from *hcaches*. This reduces report generation time significantly.

The *auto-cache* process uses system resources to assemble and cache the datasets and it takes extra space to save the query results. You should only enable *auto-cache* for reports that require a long time to assemble datasets.
