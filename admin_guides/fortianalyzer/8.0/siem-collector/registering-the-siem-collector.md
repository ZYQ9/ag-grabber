---
product: "FortiAnalyzer"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/96349350-e847-11f1-831c-8acd96f18539/FortiAnalyzer-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/8.0.3/administration-guide"
chapter: "SIEM Collector"
title: "Registering the SIEM Collector"
pages: [537, 538]
---

# Registering the SIEM Collector

<!-- page 537 -->

**To register the SIEM Collector in FortiAnalyzer:**

**1.** In the FortiAnalyzer GUI, go to *System Settings > SIEM Collector*. If a SIEM Collector has not yet been registered, the pane displays a button to *Register*.

**2.** Configure the SIEM Collector:

| **Option** | **Description** |
|---|---|
| **Supervisor IP/FQDN** | Enter the IP or FQDN of the supervisor. |
| **Port** | The port for the Supervisor. The default port is 443. |
| **Organization Name** | Enter the organization name. |
| **Collector Name** | Enter a name for the Collector. |
| **Client ID** | Enter the client ID for the Collector. |
| **Client Secret** | Enter the client secret. |

The configuration fields perform value validation, and unsupported or invalid input values are not accepted. **3.** Click *Register*. The SIEM Collector is registered with the FortiSIEM Supervisor.

- The GUI displays a message: "SIEM Collector registered successfully".

- The *Health Status* dashboard displays in *System Settings > SIEM Collector*.

- A default log forwarding entry is created to forward logs from FortiAnalyzer to the SIEM Collector.

This logfwd entry is not visible on GUI and can only be viewed from the FortiAnalyzer CLI.

<!-- page 538 -->
