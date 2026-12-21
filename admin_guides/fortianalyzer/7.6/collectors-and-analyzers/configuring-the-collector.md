---
product: "FortiAnalyzer"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/9b4333c5-e847-11f1-831c-8acd96f18539/FortiAnalyzer-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/7.6.9/administration-guide"
chapter: "Collectors and Analyzers"
title: "Configuring the Collector"
pages: [642, 643]
---

# Configuring the Collector

<!-- page 642 -->

**To configure the Collector:**

**1.** Ensure the FortiAnalyzer Operation Mode is *Collector*. See Configuring the operation mode on page 66. **2.** Check and configure the storage policy for the Collector. See Log storage information on page 181.

For the Collector, you should allocate most of the disk space for Archive logs. You should keep the Archive logs long enough to meet the regulatory requirements of your organization. After this initial configuration, you can monitor the storage usage and adjust it as you go.

<!-- page 643 -->

Following is a storage configuration example of the Collector.

If *Keep Logs for Analytics* is set to 0, the Analytics logs will be kept for unlimited days. For more information, see Configuring log storage policy on page 183.

**3.** Set up log forwarding to enable the Collector to forward the logs to the Analyzer. See Log Forwarding on page 543. In particular,

- Set *Remote Server Type* to *FortiAnalyzer*.

- Set *Server IP* to the IP address of the Analyzer that this Collector will forward logs to.

- Click *Select Device* and select the FortiGate device that the Collector will forward logs for. For additional security, you can use the following command in the Analyzer's CLI:

```
config system log-forward-service
   set collector-auth enable
end
```

| **Variable** | **Description** |
|---|---|
| collector-auth {enable \| disable} | Enable/disable FortiAnalyzer Collectors to be authenticated before forwarding data (default = disable). When enabled, the Collector must be authorized by an admin in the FortiAnalyzer that is operating in Analyzer mode before it can forward data. The device can be authorized in *Device Manager* in the Analyzer's GUI. |
