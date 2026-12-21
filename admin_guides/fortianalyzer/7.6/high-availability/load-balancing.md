---
product: "FortiAnalyzer"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/9b4333c5-e847-11f1-831c-8acd96f18539/FortiAnalyzer-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/7.6.9/administration-guide"
chapter: "High Availability"
title: "Load balancing"
pages: [641, 641]
---

# Load balancing

<!-- page 641 -->

Because FortiAnalyzer HA synchronizes logs among HA units, the HA cluster can balance the load and improve overall responsiveness. Load balancing enhances the following modules:

- Reports

- FortiView

When generating multiple reports, the loads are distributed to all HA cluster units in a round-robin fashion. When a report is generated, the report is synchronized with other units so that the report is visible on all HA units.

Similarly, for FortiView, cluster units share some of the load when these modules generate output for their widgets.
