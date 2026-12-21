---
product: "FortiAnalyzer"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/96349350-e847-11f1-831c-8acd96f18539/FortiAnalyzer-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/8.0.3/administration-guide"
chapter: "Reports"
title: "Managing reports"
pages: [485, 488]
---

# Managing reports

<!-- page 485 -->

You can manage reports by going to *Reports > Report Definitions > All Reports*. Some options are available as buttons on the toolbar. Some options are available in the right-click menu. Right-click a report to display the menu.

| **Option** | **Description** |
|---|---|
| **Run report** | Generates a report. |
| **Report** | See below for report options. |

| **Create New** | Creates a new report. You can choose whether to base the new report on a report template. |
|---|---|
| **Edit** | Edit the selected report. |
| **Clone** | Clones the selected report. |
| **Disable Schedule** | Disable the schedule for the selected report. You can enable schedules, if needed, by editing the report. |
| **Delete** | Deletes the selected report. |
| **Option** | **Description** |

| **Remove from** **Folder** | Remove the selected report from its current folder. |
|---|---|
| **Move** | Move the report to a new folder location. |
| **Assign to Folder** | Assign the selected report(s) to a folder. From the dropdown menu, select an existing report folder. Click the add icon to add an additional folder. When multiple folders are selected, reports are included in both folders. |

| **Folder** | See below for folder options. |
|---|---|

| **Create New Folder** | Create a new folder. Folders can be nested. |
|---|---|
| **Rename Folder** | Rename the currently selected folder. |
| **Delete Folder** | Delete the currently selected folder. Folders which include reports cannot be deleted. |

| **More** | See below for more options. |
|---|---|

| **Import** | Imports a report from a management computer. |
|---|---|
| **Export** | Exports a report to a management computer. |

| **Show Scheduled Only** | Filters the list to include only reports that have been run or are scheduled to be run. This setting is only available in the toolbar. |
|---|---|

<!-- page 486 -->

## Organizing reports into folders

FortiAnalyzer reports are organized into default folders. You can create additional folders to organize reports. Reports can be assigned to multiple folders, and folders can be nested.

**To organize reports into folders:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *Reports > Report Definitions > All Reports*. **3.** Click *Folder* in the toolbar, and select *Create New Folder*. The *Create Folder* dialog displays. **4.** Specify the folder name and location and click *OK*. The folder is now displayed in the report list. **5.** You can now drag-and-drop, move, assign, create, clone, or import reports into this folder. See Managing reports on page 485.

**To move folder locations:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *Reports > Report Definitions > All Reports*. **3.** Select a report and click *Report > Move*. The *Move* dialog displays.

<!-- page 487 -->

**4.** Select the target folder location, and click *OK*.

## Importing and exporting reports

You can transport a report between FortiAnalyzer units and ADOMs. You can export a report from the FortiAnalyzer unit to the management computer. The report is saved as a .dat file on the management computer. You can then import the report file to another FortiAnalyzer unit or ADOM.

**To export reports:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *Reports > Report Definitions > All Reports*. **3.** Select a report, and click *More > Export*. The *Export Report* pane displays. **4.** Use the toggles to *Backup Other Dependent Settings* in the exported file, as needed:

- *Subnets*

- *LDAP Server* (the export will remove the ADOM setting from the LDAP configuration)

- *Output Profile*

- *Email* By default, all of these options are disabled. **5.** Click *OK* to export the report. The report configuration is saved as a .dat file on the management computer. This includes the charts, datasets, images, and report settings.

**To import reports:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. If the device type used in the charts and datasets for the report does not match the ADOM type, the import will be rejected with an error. For more information, see How ADOMs affect reports on page 468. **2.** Go to *Reports > Report Definitions > All Reports*. **3.** Click *More > Import*. The *Import Report* pane displays. **4.** In the *File* field, drag and drop the .dat report file, or click *Browse* and select the file. **5.** From the *Save to Folder* dropdown, select the folder to save the report in. **6.** Select the *Action in Case of Conflict*:

- *Keep Current Settings* (default)

- *Reject with Error*

- *Overwrite* **7.** Click *OK* to import the report.

<!-- page 488 -->
