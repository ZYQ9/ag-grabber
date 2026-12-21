---
product: "FortiAnalyzer"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/96349350-e847-11f1-831c-8acd96f18539/FortiAnalyzer-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/8.0.3/administration-guide"
chapter: "SIEM Collector"
title: "SIEM Collector in Log View"
pages: [540, 542]
---

# SIEM Collector in Log View

<!-- page 540 -->

Once the Collector is registered, a *SIEM Collector* tab is added to *Log View*. This tab displays logs retrieved from the FortiSIEM Supervisor that are associated with the SIEM Collector.

These are not FortiAnalyzer logs. The logs displayed here are logs that have been uploaded by the SIEM Collector to the FortiSIEM Supervisor. Displaying these logs in FortiAnalyzer provides visibility into the SIEM Collector's Supervisor-side logs from a single interface.

<!-- page 541 -->

The *Log View > Logs > SIEM Collector* pane is divided into two sections:

- **Log statistics**: Displays charts that can be viewed by either *Log Rate* or *Log Volume* (see images below). The charts display information for the top five reporting devices.

Click *View Details* to display a list of reporting devices and their associated details.

<!-- page 542 -->

- **Log table**: Displays the actual logs retrieved from the FortiSIEM Supervisor. The raw contents of individual logs can also be viewed using the *More* options.

FortiAnalyzer can retrieve and display up to 20,000 logs from the FortiSIEM Supervisor. To locate specific logs, refine the time range and search filters.
