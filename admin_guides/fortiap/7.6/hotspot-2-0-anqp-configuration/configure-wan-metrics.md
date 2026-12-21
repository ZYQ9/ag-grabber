---
product: "FortiAP"
version: "7.6.8"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/2eef3613-d7cf-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-7.6.8-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/7.6.8/fortiwifi-and-fortiap-configuration-guide"
chapter: "Hotspot 2.0 ANQP configuration"
title: "Configure WAN metrics"
pages: [302, 303]
---

# Configure WAN metrics

<!-- page 302 -->

```
config wireless-controller hotspot20 h2qp-wan-metric
```

| `edit <name>` | WAN metric name. |
|---|---|
| `set link-status {option}` | Link status. |
| `set symmetric-wan-link {option}` | WAN link symmetry. |
| `set link-at-capacity {enable \| disable}` | Link at capacity. |
| `set uplink-speed {integer}` | Uplink speed (in kilobits/s). |
| `set downlink-speed {integer}` | Downlink speed (in kilobits/s). |
| `set uplink-load {integer}` | Uplink load. |
| `set downlink-load {integer}` | Downlink load. |
| `set load-measurement-duration {integer}` | Load measurement duration (in tenths of a second). |

<!-- page 303 -->
