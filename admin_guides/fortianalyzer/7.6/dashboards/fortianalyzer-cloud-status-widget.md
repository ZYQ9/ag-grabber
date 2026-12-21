---
product: "FortiAnalyzer"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/9b4333c5-e847-11f1-831c-8acd96f18539/FortiAnalyzer-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/7.6.9/administration-guide"
chapter: "Dashboards"
title: "FortiAnalyzer Cloud Status widget"
pages: [80, 81]
---

# FortiAnalyzer Cloud Status widget

<!-- page 80 -->

The *FortiAnalyzer Cloud Status* widget displays the status of the FortiAnalyzer Cloud instance according to the connector. This includes the following information about the connected FortiAnalyzer Cloud instance:

<!-- page 81 -->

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

For more information about the FortiAnalyzer Cloud connector, see Connector actions on page 376.
