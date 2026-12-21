---
product: "FortiAnalyzer"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/9b4333c5-e847-11f1-831c-8acd96f18539/FortiAnalyzer-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/7.6.9/administration-guide"
chapter: "Collectors and Analyzers"
title: "Configuring the Analyzer"
pages: [643, 644]
---

# Configuring the Analyzer

<!-- page 643 -->

**To configure the Analyzer:**

**1.** Ensure the FortiAnalyzer Operation Mode is *Analyzer*. See Configuring the operation mode on page 66 **2.** Check and configure the storage policy for the Analyzer. See Log storage information on page 181.

For the Analyzer you should allocate most of the disk space for Analytics logs. You may want to keep the Analytics logs for 30–90 days. After this initial configuration, you can monitor the storage usage and adjust it as you go.

<!-- page 644 -->

Following is a storage configuration example of the Analyzer.

**3.** Make sure that the aggregation service is enabled on the Analyzer. If not, use this CLI command to enable it:

```
config system log-forward-service
   set accept-aggregation enable
end
```

**4.** Add the FortiGate device of the remote office that the Collector will forward logs for. See Authorizing devices on page 97.

Once the FortiGate of the remote office is added, the Analyzer starts receiving its logs from the Collector.
