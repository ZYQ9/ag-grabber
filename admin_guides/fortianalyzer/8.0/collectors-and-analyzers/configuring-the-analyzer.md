---
product: "FortiAnalyzer"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/96349350-e847-11f1-831c-8acd96f18539/FortiAnalyzer-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/8.0.3/administration-guide"
chapter: "Collectors and Analyzers"
title: "Configuring the Analyzer"
pages: [681, 682]
---

# Configuring the Analyzer

<!-- page 681 -->

**To configure the Analyzer:**

**1.** Ensure the FortiAnalyzer Operation Mode is *Analyzer*. See Configuring the operation mode on page 71 **2.** Check and configure the storage policy for the Analyzer. See Log storage information on page 187.

For the Analyzer you should allocate most of the disk space for Analytics logs. You may want to keep the Analytics logs for 30–90 days. After this initial configuration, you can monitor the storage usage and adjust it as you go.

**3.** Following is a storage configuration example of the Analyzer.

<!-- page 682 -->

**4.** Make sure that the aggregation service is enabled on the Analyzer. If not, use this CLI command to enable it:

```
config system log-forward-service
   set accept-aggregation enable
end
```

**5.** Add the FortiGate device of the remote office that the Collector will forward logs for. See Authorizing devices on page 103.

Once the FortiGate of the remote office is added, the Analyzer starts receiving its logs from the Collector.
