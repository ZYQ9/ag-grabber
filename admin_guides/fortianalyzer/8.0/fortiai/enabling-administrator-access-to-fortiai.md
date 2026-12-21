---
product: "FortiAnalyzer"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/96349350-e847-11f1-831c-8acd96f18539/FortiAnalyzer-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/8.0.3/administration-guide"
chapter: "FortiAI"
title: "Enabling administrator access to FortiAI"
pages: [445, 446]
---

# Enabling administrator access to FortiAI

<!-- page 445 -->

You can enable administrator access to FortiAI using the GUI or the CLI. FortiAI capabilities can only be enabled for local administrators.

**To enable administrator access to FortiAI:**

**1.** Ensure that you have a valid license for FortiAI. **2.** Go to *System Settings > Administrators* and create or edit a local administrator. **3.** Set *JSON API Access* to *Read-Write*. This is required for using FortiAI in the FortiAnalyzer GUI. **4.** Set the *FortiAI User* field to the *ON* position, and click *OK* to save the changes.

When attempting to enable FortiAI access on more than three administrators or on a non-local user, an error message is displayed.

**To configure administrator access to FortiAI in the CLI:**

**1.** In the FortiAnalyzer CLI, use the following commands to enable or disable this feature for an admin:

```
config system admin user
    edit <administrator>
        set fortiai {disable | enable}
        set rpc-permit {none | read | read-write}
```

The `rpc-permit` variable must be `read-write` to use FortiAI in the FortiAnalyzer GUI.

<!-- page 446 -->
