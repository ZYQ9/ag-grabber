---
product: "FortiAnalyzer"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/9b4333c5-e847-11f1-831c-8acd96f18539/FortiAnalyzer-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/7.6.9/administration-guide"
chapter: "Reports"
title: "Report template library"
pages: [466, 480]
---

# Report template library

<!-- page 466 -->

Because the cut, copy, and paste functions need access to the clipboard of your operating system, some Internet browsers either block it when called from the layout editor toolbar, or ask you to explicitly agree to it. If you’re blocked from accessing the clipboard by clicking the respective cut, copy and paste buttons from the toolbar or context menu, you can always use keyboard shortcuts.

A report template defines the charts and macros that are in the report, as well as the layout of the content.

You can use the following items to create a report template:

- Text

- Images

- Tables

- Charts that reference datasets

- Macros that reference datasets

Datasets for charts and macros specify what data are used from the Analytics logs when you generate the report. You can also create custom charts and macros for use in report templates.

<!-- page 467 -->

## Creating report templates

You can create a report template by saving a report as a template or by creating a totally new template.

**To create a report template:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to the *Reports > Report Definitions> Templates*. **3.** In the toolbar of the content pane, click *Create New*. **4.** Set the following options: **a.** Name. **b.** Description. **c.** Category. If you are in a Security Fabric ADOM, the *Category* must be *SecurityFabric*. **d.** Language. **5.** Use the toolbar to insert and format text and graphics for the template. In particular, use the *Insert Chart* and *Insert Macro* buttons to insert charts and macros into the template. For a description of the fields, see Reports Editor tab on page 459. For information about creating charts and macros, see Creating charts on page 480 and Creating macros on page 485. **6.** Click *OK*. The new template is now displayed on the template list.

**To create a report template by saving a report:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *Reports > Report Definitions > All Reports*. **3.** In the content pane, select the report from the list, and click *Edit* in the toolbar. **4.** In the *Layout* tab, click the *Save As Template* button in the toolbar. **5.** In the *Save as Template* dialog box, set the following options, and click *OK*: **a.** Name. **b.** Description. **c.** Category. If you are in a Security Fabric ADOM, the *Category* must be *SecurityFabric*. The new template is now displayed on the template list.

## Viewing sample reports for predefined report templates

You can view sample reports for predefined report templates to help you visualize how the reports would look.

**To view sample reports:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to the *Reports > Report Definitions > Templates*. **3.** In the content pane, click the *HTML* or *PDF* link in the *Preview* column of a template to view a sample report based on the template.

<!-- page 468 -->

## Managing report templates

You can manage report templates in *Reports > Report Definitions> Templates*. Some options are available as buttons on the toolbar. Some options are available in the right-click menu. Right-click a template to display the menu.

| **Option** | **Description** |
|---|---|
| **Create New** | Creates a new report template |
| **Edit** | Edits a report template. You can edit report templates that you created. You cannot edit predefined report templates. |
| **View** | Displays the settings for the predefined report template. You can copy elements from the report template to the clipboard, but you cannot edit a predefined report template. |
| **Delete** | Deletes the selected report template. You cannot delete predefined report templates. |
| **Clone** | Clones the selected report template. |
| **Create Report** | Creates the selected report template. |
| **Install Template Pack** | Upload and install a template pack. |

## List of report templates

FortiAnalyzer includes report templates you can use as is or build upon when you create a new report. FortiAnalyzer provide different templates for different devices.

You can find report templates in *Reports > Report Definitions > Templates*.

### Application report templates

| Template - Application Risk and Control | Template - Safeguarding Report |
|---|---|
| Template - Bandwidth and Applications Report | Template - Self-Harm and Risk Indicators Report |
| Template - Bandwidth and Applications Report (SIEM) | Template - Shadow IT Report |
| Template - Cyber-Bullying Indicators Report | Template - Social Media Usage Report |
| Template - Detailed Application Usage and Risk | Template - Top 20 Categories and Applications (Bandwidth) |
| Template - High Bandwidth Application Usage Report | Template - Top 20 Categories and Applications (Session) |
| Template - SaaS Application Usage Report | Template - Top Allowed and Blocked with Timestamps |

<!-- page 469 -->

### Assets report templates

> Template - Asset and Identity Report

### Fabric report templates

Template - Fortinet Email Risk Assessment

Template - FortiPortal User Summary Report

Template - Anomaly Login Report

### FortiADC report templates

Template - FortiADC Report

### FortiCache report templates

Template - FortiCache Default Report

Template - FortiCache Security Analysis

Template - FortiCache Web Usage Report

### FortiClient report templates

Template - FortiClient Default Report

Template - FortiClient Vulnerability Scan Report

### FortiDDoS report templates

Template - FortiDDoS Default Report

### FortiDeceptor report templates

Template - FortiDeceptor Default Report

Template - FortiDeceptor Incident Report

<!-- page 470 -->

### FortiEDR report templates

Template - FortiEDR Report

### FortiFirewall report templates

Template - FortiFirewall Bandwidth and Applications Report

### FortiMail report templates

Template - FortiMail Analysis Report

Template - FortiMail Default Report

Template - FortiMail Summary Report

### FortiNAC report templates

Template - FortiNAC Endpoints and Network Report

### FortiNDR report templates

Template - FortiNDR Breach Prevention Report

Template - FortiNDR Network Anomalies Report

### FortiProxy report templates

Template - FortiProxy Default Report

Template - FortiProxy Security Analysis

Template - FortiProxy Web Usage Report

### FortiSandbox report templates

Template - Endpoint Sandbox Detections Report

Template - FortiSandbox CTAP Report

Template - FortiSandbox Default Report

<!-- page 471 -->

### FortiWeb report templates

Template - FortiWeb Default Report

Template - FortiWeb Web Application Analysis Report

### Security report templates

| Template - 360-Degree Security Review | Template - ISO 27001:2022 Compliance Security Rating Report |
|---|---|
| Template - 360 Security Report | Template - NERC CIP Compliance Security Rating Report (OT) |
| Template - CIS Security Rating Report | Template - Operational Technology (OT) Security Risk Report |
| Template - Cyber Threat Assessment | Template - PCI-DSS Compliance Review |
| Template - Daily Summary Report | Template - Security Analysis |
| Template - Data Loss Prevention Detailed Report | Template - Security Events and Incidents Summary |
| Template - Default ZTNA Report | Template - Situation Awareness Report |
| Template - DLP Report | Template - SOC 2 Compliance Report |
| Template - DNS Security Report | Template - SOC Incident Report |
| Template - Email Report | Template - Threat Report |
| Template - Endpoint Security Vulnerability Report | Template - VPN Report |
| Template - FortiClient Default Report from FortiGate | Template - Web Usage Report |
| Template - FortiClient Vulnerability Scan Report from FortiGate | Template - Web Usage Summary Report |
| Template - FSBP Security Rating Report | Template - What is New Report |
| Template - HIPAA Compliance Security Rating Report | Template - WiFi Network Summary |
| Template - IPS Report |  |

### System report templates

| Template - 360 Protection Report | Template - NGFW Assessment Report |
|---|---|
| Template - Admin and System Events Report | Template - Secure SD-WAN Assessment Report |
| Template - C-Suite SD-WAN Insights Report | Template - Secure SD-WAN Report |
| Template - DNS Report | Template - Throughput Utilization Billing by Device and Interface Report |
| Template - FortiGate Performance Statistics Report | Template - Throughput Utilization Billing Report |
| Template - GTP Report |  |

<!-- page 472 -->

### User report templates

Template - Client Reputation

Template - User Detailed Browsing Log

Template - User Security Analysis

Template - User Top 500 Websites by Bandwidth

Template - User Top 500 Websites by Session

### Web report templates

Template - Hourly Website Hits

Template - Top 20 Category and Websites (Bandwidth)

Template - Top 20 Category and Websites (Session)

Template - Top 500 Sessions by Bandwidth

### Using the template - Shadow IT Report

This topic provides an example for creating a report from a template. This topic also provides a brief explanation of the report used in the example: the *Shadow IT Report*.

**To view a sample of the report:**

**1.** Go to *Reports > Report Definitions > Templates*. **2.** In the *Search* field, type `Shadow IT Report`. The table will filter and display the *Template - Shadow IT Report*.

**3.** In the *Preview* column for the report, click *HTML* or *PDF* to view the sample report in that format. For example, see page 1 of the report in PDF below.

<!-- page 473 -->

The *Shadow IT Report* provides enhanced visibility and control for cloud based applications. Detected applications are classified as:

- `Managed`: Allowed applications.

- `Unmanaged`: Blocked, quarantined, or reset applications. Information about the applications, including their Category and Compliance Standard, is provided by the Shadow IT database (SIDB). Application risk is determined by a numerical score provided by the SIDB for each application. The Risk Levels in the report are as follows:

- `Low`: Score is 1 to 15.

- `Guarded`: Score is 16 to 30.

- `Elevated`: Score is 31 to 50.

- `High`: Score is 51 to 70.

- `Severe`: Score is 71 to 100. The `Overall Risk Level` is the average application risk score for all detected managed applications. The `High Risk Sessions` are the number of sessions from managed applications with a risk score of `High` or `Severe`.

**To create the report from the template:**

**1.** Go to *Reports > Report Definitions > Templates*. **2.** Select the checkbox for *Template - Shadow IT Report*. **3.** From the *More* dropdown, click *Create Report*. **4.** In the *Name* field, enter a name for the report. If you did not make any changes, consider naming the report `Shadow IT Report`. The GUI notifies you if a duplicated name already exists. **5.** From the *Save to Folder* dropdown, select a folder for the report. If needed, you can save the report to multiple folders. To create a report folder, see Organizing reports into folders on page 465. **6.** Click *OK*.

<!-- page 474 -->

The report is now available to be run, as needed, from *Reports > Report Definitions > All Reports*.

**To run the report:**

**1.** Go to *Reports > Report Definitions > All Reports*, and double-click the row for the *Shadow IT Report*. The *Edit: Shadow IT Report* pane opens. **2.** In the *Generated Reports* tab, click *Run Report*. **3.** When the report is available, click the Format to open the report in.

### Using the template - Endpoint security vulnerability report

This topic describes a template report that uses logs from the SIEM database (siemdb).

The *Endpoint Security Vulnerability Report* provides a comprehensive security rating overview and historical trends specifically for all managed endpoints based on the vulnerabilities. This report utilizes retrieved data from FortiClient EMS and FortiGuard, including the outbreak alert and endpoint vulnerability information.

FortiClient EMS connector(s) must be created and enabled to generate this report with data. The EMS connector can insert the data into FortiAnalyzer Fabric SIEM logs. For more information about configuration, see below.

**1.** In FortiAnalyzer, go to a Fabric ADOM. **2.** In *Incidents & Events > Automation > Active Connectors*, create a new FortiClient EMS Connector. See Configuring security fabric connectors on page 387.

Once the FortiClient EMS Connector is configured, the *Update Asset, Identity and Vulnerability in Sequence* playbook is automatically created in *Incidents & Events > Automation > Playbook* . This default playbook

<!-- page 475 -->

gets the endpoints and their vulnerabilities from EMS. It is scheduled to run once per day, but it can be edited according your needs. **3.** In *Incidents & Events > Automation > Playbook*, enable the *Update Asset, Identity and Vulnerability in* *Sequence* playbook for the FortiClient EMS Connector. See Playbooks on page 397.

**4.** In *Fabric View > Asset Identity Center > Asset Identity List*, add the FortiClient EMS Connector as a data source. **a.** In *Fabric View > Asset Identity Center > Asset Identity List*, click *Data Sources*. The *Data Source Selection* dialog displays. **b.** Click *Create New*. **c.** From the *Data Source* dropdown, select *EMS Connector*. **d.** Enable the *Status*. **e.** For the *Connectors* field, select the EMS connector that you have created. **f.** Click *OK*.

**5.** In *Device Manager*, add the FortiClient EMS as an authorized device. **a.** In *Device Manager*, click *Add Device*. The *Add Device* dialog displays. **b.** In the *Name* field, enter a name for the FortiClient EMS. **c.** For *Link Device By*, select *Serial Number*.

<!-- page 476 -->

**d.** In the Serial Number field, enter the serial number for the FortiClient EMS. The *Device Model* field automatically populated with *FortiClient-EMS*. **e.** Click *Next*. The dialog displays the status for adding the device and confirms when the device is succesfully added.

The FortiClient EMS will receive the related endpoint vulnerabilities logs. When the *Update Asset, Identity and Vulnerability in Sequence* playbook is run, it will call the EMS API to get all endpoints and vulnerabilities data, and it will be inserted as Fabric (SIEM) logs. The predefined EMS-Connector Log Parser is automatically assigned to the device to parse the logs; you can find this parser and confirm its assignment in *Incidents & Events > Log Parser*. Multiple EMS connectors are supported. If needed, repeat the steps to create another EMS connector.

The report can be created from the template in *Reports > Report Definitions > Templates*.

See below for an example of page 1 from the *Endpoint Security Vulnerability Report*.

<!-- page 477 -->

The data query for the *Endpoint Security Vulnerability Report* is based on the SIEM database (siemdb), and it uses SIEM normalized logs and the fct_mdata.

The following fields have been added in FortiAnalyzer 7.6.2 for this report:

- `event_subtype=endpoint-vuln` is added in the siemdb

- `release_data` and `detection_product` are added to fct_mdata

### Using the template - FortiDeceptor incident report

The *FortiDeceptor Incident Report* lists *Critical* and *High* risk incidents triggered by an event handler. The report includes the attacker IP and the victim IP, user, port, incident ID, and more so for SOC analysts to use the report effectively for incident triage and response.

This report requires FortiDeceptor logs in FortiAnalyzer to trigger the predefined *Default-FDC-Honey-Pot-* *Detection* event handler. This event handler is disabled by default, and it must be enabled in *Incidents & Events*

<!-- page 478 -->

*> Event Handlers*.

Incidents triggered by the event handler can be found in *Incidents & Events > Incidents*. The *Name* of the related incidents begin with `FDC-Honey-Pot-Detection`.

<!-- page 479 -->

In new ADOMs or deployments, the report can be found in the FortiDeceptor Reports folder in *Reports > Report* *Definitions > All Reports*. It is an ADOM-level report.

In upgraded ADOMs, the report template can be found in *Reports > Report Definitions > Templates*. You can create the report from this template.

<!-- page 480 -->

Below is a sample of the first page for the report in PDF format.
