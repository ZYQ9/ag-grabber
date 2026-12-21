---
product: "FortiAnalyzer"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/9b4333c5-e847-11f1-831c-8acd96f18539/FortiAnalyzer-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/7.6.9/administration-guide"
chapter: "Reports"
title: "Generating reports"
pages: [449, 453]
---

# Generating reports

<!-- page 449 -->

You can generate reports by using one of the predefined reports or by using a custom report that you created. You can find all the predefined reports and custom reports listed in *Reports > Report Definitions > All Reports*.

The source of predefined reports is indicated in the *Origin* column:

- *Built-In*: The report is included with FortiAnalyzer. Some built-in reports may require additional licensing to be generated. For example, see the reports listed in Security rating update on page 368. New built-in reports can be introduced in later FortiAnalyzer versions. If you are deploying a new FortiAnalyzer instance at the supported version or creating a new ADOM that supports the report, you can find the report in *Reports > Report Definitions > All Reports*. If you have upgraded FortiAnalyzer from an earlier version that did not support the report, you will not find the report in the root ADOM or existing ADOMs that support the report. However, you can find the corresponding report template (`Template -[Report Name]`) in *Reports > Report Definitions > Templates* in supported versions/ADOMs. You can create the report from the template and then generate it according to the process described below. For more information about report templates, see Report template library on page 466.

- *FortiGuard*: The report has been received from FortiGuard. FortiAnalyzer will automatically download these reports when they are available from the FortiGuard Distribution Server (FDS) and when FortiAnalyzer has the appropriate licenses. For example, some reports are downloaded as part of the Security Automation Service and other reports are downloaded as part of Outbreak Detection Service. For more information about these licenses and services, see SOC Automation on page 349 and Outbreak Alerts on page 364.

Click the icon in the *Config Recommendation* column to determine if the appropriate Analytics logs are available for the report. For more information, see Report guidance on page 448.

**To generate a report:**

**1.** Go to *Reports > Report Definitions > All Reports*. **2.** In the content pane, select a report from the list.

<!-- page 450 -->

**3.** (Optional) Click *Edit* in the toolbar and edit settings on the *Settings* and *Layout* tabs. For a description of the fields in the *Settings* and *Layout* tabs, see Reports Settings tab on page 455 and Creating charts on page 480 and Macro library on page 485. **4.** In the toolbar, click *Run Report*.

Generated reports can be attached to incidents. See Adding reports to an incident on page 222.

## Viewing completed reports

After you generate reports, you can view completed reports in *Reports > Generated Reports* or *Reports >* *Report Definitions > All Reports*. You can view reports in the following formats: HTML, PDF, XML, CSV, and JSON.

**To view completed reports in Generated Reports:**

**1.** Go to *Reports > Generated Reports*. This view shows all generated reports for the specified time period. **2.** To sort the report list by date, click *Order by Time*.To sort the report list by report name, click *Order by* *Name*. **3.** To stop showing status updates for reports as they are generating, click *Pause*. This prevents the table from changing while in the pane, if needed, so you can more easily select or view the reports. To resume the auto-update, click *Play*. **4.** Locate the report and click the format in which you want to view the report to open the report in that format.

For example, if you want to review the report in HTML format, click the *HTML* link.

**To view completed reports in All Reports:**

**1.** Go to *Reports > Report Definitions > All Reports*. **2.** On the report list, double-click a report to open it. **3.** In the *View Report* tab, locate the report and click the format in which you want to view the report to open the report in that format. For example, if you want to review the report in HTML format, click the *HTML* link.

## Enabling auto-cache

You can enable auto-cache to reduce report generation time for reports that require a long time to assemble datasets. For information about auto-cache and hcache, see How auto-cache works on page 448.

You can see the status of building the cache in *Reports > Report Definitions > All Reports* in the *Cache Status* column.

<!-- page 451 -->

**To enable auto-cache:**

**1.** Go to *Reports > Report Definitions > All Reports*. **2.** Select the report from the list, and click *Edit* in the toolbar. **3.** In the *Settings* tab, select the *Enable Auto-cache* checkbox. **4.** Click *Apply*.

## Grouping reports

If you are running a large number of reports which are very similar, you can significantly improve report generation time by grouping the reports. Grouping reports has these advantages:

- Reduce the number of *hcache* tables.

- Improve *auto-hcache* completion time.

- Improve report completion time.

### Step 1: Configure report grouping

For example, to group reports with titles containing string `Security_Report` by device ID and VDOM, enter the following CLI commands:

```
config system report group
   edit 0
      set adom root
      config group-by
         edit devid
         next
         edit vd
         next
   end
   set report-like Security_Report
   next
end
```

Notes:

- The `report-like` field specifies the string in report titles that is used for report grouping. This string is case-sensitive.

- The `group-by` value controls how cache tables are grouped.

- To view report grouping information, enter the following CLI command, then check the Report Group column of the table that is displayed.

```
execute sql-report list-schedule <ADOM>
```

### Step 2: Initiate a rebuild of hcache tables

To initiate a rebuild of hcache tables, enter the following CLI command:

```
diagnose sql hcache rebuild-report <start-time> <end-time>
```

Where `<start-time>` and `<end-time>` are in the format: `<yyyy-mm-dd hh:mm:ss>`.

<!-- page 452 -->

## Retrieving report diagnostic logs

Once you start to run a report, FortiAnalyzer creates a log about the report generation status and system performance. Use this diagnostic log to troubleshoot report performance issues. For example, if your report is very slow to generate, you can use this log to check system performance and see which charts take the longest time to generate.

For information on how to interpret the report diagnostic log and troubleshoot report performance issues, see the *FortiAnalyzer Report Performance Troubleshooting Guide*.

**To retrieve report generation logs:**

**1.** In *Reports > Generated Report*, right-click the report and select *Retrieve Diagnostic* to download the log to your computer. **2.** Use a text editor to open the log.

## Auto-Generated Reports

The *Daily Summary Report* is automatically generated. By default, this report will run daily at 3:00AM. You can update this schedule in the report settings for the *Daily Summary Report*. For more information, see Scheduling reports on page 452.

The complete schedule for report generation can be viewed in the *Report Calendar*. See Report calendar on page 498.

This will only affect newly installed FortiAnalyzers or newly created ADOMs. In upgraded FortiAnalyzers, the calendar will be kept as is.

## Scheduling reports

You can configure a report to generate on a regular schedule. Schedules can be viewed in the *Report Calendar*. See Report calendar on page 498.

**To schedule a report:**

**1.** Go to *Reports > Report Definitions > All Reports*. **2.** Select a report and click *Edit* in the toolbar. **3.** Click *Settings* in the toolbar. **4.** Select the *Enable Schedule* checkbox and configure the schedule. **5.** Click *Apply*.

<!-- page 453 -->
