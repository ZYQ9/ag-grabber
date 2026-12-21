---
product: "FortiAnalyzer"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/96349350-e847-11f1-831c-8acd96f18539/FortiAnalyzer-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/8.0.3/administration-guide"
chapter: "Dashboards"
title: "IOT dashboard"
pages: [87, 89]
---

# IOT dashboard

<!-- page 87 -->

The *IOT Dashboard* displays information about Operation Technology (OT) and Internet of Things (IoT) devices.

License requirements:

<!-- page 88 -->

- To display OT devices in this dashboard, the FortiAnalyzer and FortiGate devices must have OT Security Service entitlements.

- To display IoT devices in this dashboard, the FortiGate devices must be licensed for the IoT Detection Service.

FortiOS devices must use version 7.4 or higher to send OT information to FortiAnalyzer.

Use the time range dropdown to filter all widgets in the *IOT Dashboard*. After clicking *Edit*, you can select which widgets should appear using the *Toggle Widget* dropdown. You can also resize and move widgets according to your preference. Once the changes are complete, click *Save* to save the changes, or click *Reset* to reset to the default settings.

By default, the *Total Devices* and *IoT Devices* widgets display at the top of the dashboard. The following counts are included in these widgets:

| **Count** | **Description** |
|---|---|
| **Total Devices** | The total number of devices, including network devices, endpoints devices, and IoT/OT devices. |
| **New Devices** | The number of newly added devices in the selected time range. |
| **Identified** | The number of devices that can be recognized using the existing device detection method. |
| **Unidentified** | The number of devices that cannot be recognized. |
| **Total IoT Devices** | The total number of detected IoT devices. |
| **New IoT Devices** | The number of newly added IoT devices in the selected time range. |

There are also seven other widgets providing further details about the OT/IoT devices:

| **Widget** | **Description** |
|---|---|
| **Device Category** | A donut chart of the device categories for all devices. The available device categories are listed on the FortiGuard website. |
| **IoT Vendors** | A donut chart of the vendors that manufacture the IoT devices. |
| **Vulnerabilities by Vendor** | A donut chart of vulnerabilities detected from the IoT devices grouped by the device vendor. |
| **New Devices Detected** | A line chart of all new devices detected over the selected time range by device category. |
| **Alerts Distribution** | A sankey chart that displays the number of alerts sorted by severity (Critical, High, Medium), and then further sorted by device category. |
| **Top IoT Devices with** **Vulnerabilities** | Lists the top 5 IoT devices by highest number of Critical and High vulnerabilities. |
| **IoT Devices with Internet** **Connection** | Lists all IoT devices that have traffic going to the internet. |

<!-- page 89 -->
