---
product: "FortiAnalyzer"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/9b4333c5-e847-11f1-831c-8acd96f18539/FortiAnalyzer-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/7.6.9/administration-guide"
chapter: "FortiAI"
title: "Enabling administrator access to FortiAI"
pages: [419, 420]
---

# Enabling administrator access to FortiAI

<!-- page 419 -->

You can enable administrator access to FortiAI using the GUI or the CLI. FortiAI capabilities can only be enabled for local administrators.

**To enable administrator access to FortiAI:**

**1.** Ensure that you have a valid license for FortiAI. **2.** Go to *System Settings > Administrators* and create or edit a local administrator. **3.** Set the *FortiAI User* field to the *ON* position, and click *OK* to save the changes.

<!-- page 420 -->

When attempting to enable FortiAI access on more than three administrators or on a non-local user, an error message is displayed.

**To configure administrator access to FortiAI in the CLI:**

**1.** In the FortiAnalyzer CLI, use the following commands to enable or disable this feature for an admin:

```
config system admin user
   edit <administrator>
      set fortiai {disable | enable}
```
