---
product: "FortiAnalyzer"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/96349350-e847-11f1-831c-8acd96f18539/FortiAnalyzer-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/8.0.3/administration-guide"
chapter: "Dashboards"
title: "AI Access Visibility"
pages: [94, 95]
---

# AI Access Visibility

<!-- page 94 -->

The *AI Access Visibility* dashboard displays AI access security information collected by authorized FortiGate devices.

The relevant information used for this dashboard includes:

- DLP logs

- DNS logs (category = Artificial Intelligence Technology)

- Web filter logs (category = Artificial Intelligence Technology)

- Application control logs (category = Generative AI)

You can filter the *AI Access Visibility* dashboard by device and timeframe. Click *Refresh* to manually refresh the data or use the dropdown to set a refresh interval.

The *AI Access Visibility* dashboard includes the following widgets:

| **Widget** | **Description** |
|---|---|
| **GEN AI Access Threats** | This widget displays: • Number of DLP violations detected. • Number of threats detected, alerted, and blocked. Indicates if these |
| **Widget** | **Description** |
|  | numbers are trending up or down. • Number of sensitive data detections, alerted, and blocked. Indicates if these numbers are trending up or down. |
| **Gen AI Access Overview** | Displays the total number of Generative AI applications accessed and total number of users that used these applications. This widget also displays the number of blocked and allowed applications available to the user. |
| **Gen AI Access Categories** | Displays the generative AI that has been accessed by category. Applications are grouped in the following categories, which are set in FortiGuard: • Conversational Assistant • Audio Generator • Code Assistant • Enterprise Search • Image Generator • Meeting Assistant • Productivity Assistant • Video Generator • Writing Assistant Each category displays the total number of users and applications, including the most accessed application. The applications are divided into groups: *Sanctioned*, *Unsanctioned*, and *Unclassified*. These attributes are set in the authorized FortiGate devices. For more information, see the FortiGate / FortiOS Administration Guide. |

<!-- page 95 -->
