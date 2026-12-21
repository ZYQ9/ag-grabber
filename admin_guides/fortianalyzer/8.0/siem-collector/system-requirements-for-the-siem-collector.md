---
product: "FortiAnalyzer"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/96349350-e847-11f1-831c-8acd96f18539/FortiAnalyzer-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/8.0.3/administration-guide"
chapter: "SIEM Collector"
title: "System requirements for the SIEM Collector"
pages: [536, 537]
---

# System requirements for the SIEM Collector

<!-- page 536 -->

The SIEM Collector is only supported on the following platforms:

- FortiAnalyzer G-series high-end models, including:

- 3000G

- 3100G

- 3500G

- 3510G

- 3700G

- 3750G

- VM64 FortiAnalyzer on KVM platforms currently does not support the SIEM Collector. The host CPU must support the CPU instruction sets that meet the minimum ISA requirement: x86-64-v2.

For FortiAnalyzer-VM deployments, CPU instruction-set information can be checked from the CLI using the following command:

```
diagnose system print cpuinfo
```

For a FortiAnalyzer-VM that does not support the required instruction set, the SIEM Collector cannot be configured and the GUI displays the following message: `CPU does not meet the minimum ISA requirement` `(x86-64-v2)`.

The SIEM Collector in FortiAnalyzer 8.0.3 is only supported in ClickHouse architectures. Other FortiSIEM EventDB storage types, including NFS, local storage, and Elasticsearch (ES), are not supported. If NFS or non-ClickHouse storage is configured on the FortiSIEM Supervisor, queries executed via the SIEM Collector will fail.

<!-- page 537 -->
