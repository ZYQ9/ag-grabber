---
product: "FortiAnalyzer"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/96349350-e847-11f1-831c-8acd96f18539/FortiAnalyzer-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/8.0.3/administration-guide"
chapter: "Fortinet Security Fabric"
title: "Security Fabric ADOMs"
pages: [219, 221]
---

# Security Fabric ADOMs

<!-- page 219 -->

All Fortinet devices included in a Security Fabric can be placed into a Security Fabric ADOM, allowing for fast data processing and log correlation. Fabric ADOMs enable combined results to be presented in the *Device* *Manager*, *Log View*, *FortiView*, *Incidents & Alerts* and *Reports* panes.

In a Fabric ADOM:

<!-- page 220 -->

- *Device Manager*: View and add all Fortinet devices in the Security Fabric to the Fabric ADOM, including FortiGate, FortiSandbox, FortiMail, FortiDDoS, and FortiClient EMS.

- *Log View*: View logs from all Security Fabric devices.

- *FortiView*: FortiDDoS and FortiClient EMS widgets are available.

- *Incidents & Alerts*: Predefined alert handlers for FortiGate, FortiSandbox, FortiMail, and FortiWeb ADOMs are available, and triggered alerts are displayed for all device types.

- *Reports*: View predefined reports, templates, datasets, and charts for all device types. Charts from all device types can be inserted into a single report.

### Creating a Security Fabric ADOM

**To create a Fabric ADOM:**

**1.** In FortiAnalyzer, go to *System Settings* > *ADOMs*. **2.** Select *Create New*. **3.** Configure the settings for the new Fabric ADOM and select *Fabric* as the type. See Creating ADOMs on page 562 for more information on the individual settings.

**4.** Select *OK* to create the ADOM. The Fabric ADOM is listed under the *Security Fabric* section of *All ADOMs*.

<!-- page 221 -->

### Migrating to a Fabric ADOM

You can change an existing non-Fabric ADOM to a Fabric ADOM using the FortiAnalyzer CLI.

**1.** In the FortiAnalyzer CLI, enter the following commands:

```
execute migrate fabric <fabric name>
```

A note is displayed informing you of the number of ADOMs that will be affected, and once begun, a summary is displayed and the system will reboot.
