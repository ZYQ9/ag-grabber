---
product: "FortiAnalyzer"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/96349350-e847-11f1-831c-8acd96f18539/FortiAnalyzer-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/8.0.3/administration-guide"
chapter: "Dashboards"
title: "FortiAnalyzer Cloud Status widget"
pages: [86, 86]
---

# FortiAnalyzer Cloud Status widget

<!-- page 86 -->

The *FortiAnalyzer Cloud Status* widget displays the status of the FortiAnalyzer Cloud instance according to the connector. This includes the following information about the connected FortiAnalyzer Cloud instance:

- *Entitled Usage GB/day*

- *Used GB/day*

You can use the following commands in the on-premise FortiAnalyzer CLI to troubleshoot the FortiAnalyzer Cloud connector:

- To check if the token has been configured correctly on the FortiAnalyzer Cloud connector:

```
diagnose test application logfwd 3
```

- To check if the connection is successful and to view the log forwarding rate:

```
diagnose test application logfwd 4
```

For more information about the FortiAnalyzer Cloud connector, see Connector actions on page 403.
