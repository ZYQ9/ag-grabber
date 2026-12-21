---
product: "FortiAnalyzer"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/96349350-e847-11f1-831c-8acd96f18539/FortiAnalyzer-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/8.0.3/administration-guide"
chapter: "SIEM Collector"
title: "SIEM Collector in HA mode"
pages: [542, 544]
---

# SIEM Collector in HA mode

<!-- page 542 -->

When the SIEM Collector is configured in HA mode, the following configuration is automatically synchronized from the primary FortiAnalyzer to the secondary:

- Supervisor IP/FQDN

- Supervisor port

- Organization Name

- Client ID

- Client Secret

<!-- page 543 -->

On the secondary FortiAnalyzer, only the *Collector Name* needs to be configured before registering the Collector. This is because the primary and secondary FortiAnalyzer nodes operate as independent SIEM Collectors, and each node must be registered with the FortiSIEM Supervisor.

Primary example:

Secondary example:

<!-- page 544 -->
