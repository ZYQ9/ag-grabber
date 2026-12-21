---
product: "FortiAnalyzer"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/96349350-e847-11f1-831c-8acd96f18539/FortiAnalyzer-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/8.0.3/administration-guide"
chapter: "Reports"
title: "Output profiles"
pages: [512, 514]
---

# Output profiles

<!-- page 512 -->

Output profiles allow you to define email addresses to which generated reports are sent and provide an option to upload the reports to FTP, SFTP, or SCP servers. Once created, an output profile can be specified for a report.

<!-- page 513 -->

## Creating output profiles

You must configure a mail server before you can configure an output profile. See Mail Server on page 596.

**To create output profiles:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *Reports > Advanced Settings > Output Profile*. **3.** Click *Create New*. The *Create Output Profile* pane is displayed.

**4.** Provide the following information, and click *OK*:

| **Option** | **Description** |
|---|---|
| **Name** | Enter a name for the new output profile. |
| **Comments** | Enter a comment about the output profile (optional). |
| **Output Format** | Select the format or formats for the generated report. You can choose *HTML*, *PDF*, *XML*, *CSV*, or *JSON* format. |
| **Email Generated Reports** | Enable emailing of generated reports. |

| **Subject** | Enter a subject for the report email. |
|---|---|
| **Body** | Enter body text for the report email. |
| **Option** | **Description** |

| **Recipients** | Select the email server from the dropdown list and enter to and from email addresses. Click *Add* to add another entry so that you can specify multiple recipients. |
|---|---|

| **Upload Report to Server** | Enable uploading of generated reports to a server. |
|---|---|

| **Server Type** | Select *FTP*, *SFTP*, or *SCP* from the dropdown list. |
|---|---|
| **Server** | Enter the server IP address. |
| **Port** | Enter a custom port. Enter 0 or null for the default port. |
| **User** | Enter the username. |
| **Password** | Enter the password. |
| **Directory** | Specify the directory where the report will be saved. |
| **Delete uploaded** **file** | Select to delete the generated report after it has been uploaded to the selected server. |

<!-- page 514 -->

## Managing output profiles

You can manage output profiles by going to *Reports > Advanced Settings > Output Profile*. Some options are available as buttons on the toolbar. Some options are available in the right-click menu. Right-click an output profile to display the menu.

| **Option** | **Description** |
|---|---|
| **Create New** | Create a new output profile. |
| **Edit** | Edit the selected output profile. |
| **Clone** | Clone the selected output profile. |
| **Delete** | Delete the selected output profile. |
