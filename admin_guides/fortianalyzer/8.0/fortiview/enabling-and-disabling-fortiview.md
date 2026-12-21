---
product: "FortiAnalyzer"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/96349350-e847-11f1-831c-8acd96f18539/FortiAnalyzer-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/8.0.3/administration-guide"
chapter: "FortiView"
title: "Enabling and disabling FortiView"
pages: [159, 160]
---

# Enabling and disabling FortiView

<!-- page 159 -->

The FortiAnalyzer *FortiView* module can be disabled for performance tuning through the CLI. When disabled, the GUI will hide FortiView and stop background processing for this feature.

**To disable FortiView in the CLI:**

```
config system global
   set disable-module fortiview-noc
end
```

**To enable FortiView in the CLI:**

```
config system global
   unset disable-module
end
```

Disabling FortiView will cause the FortiAnalyzer to return the following error message when the FortiGate attempts to retrieve FortiAnalyzer data: `Server Error: FortiView\/NOC function is` `disabled on FortiAnalyzer`. The FortiGate GUI displays the message: `Failed to retrieve FortiView data`.

<!-- page 160 -->
