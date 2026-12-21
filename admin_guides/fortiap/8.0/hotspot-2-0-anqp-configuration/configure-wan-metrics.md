---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Hotspot 2.0 ANQP configuration"
title: "Configure WAN metrics"
pages: [325, 326]
---

# Configure WAN metrics

<!-- page 325 -->

```
config wireless-controller hotspot20 h2qp-wan-metric
```

| `edit <name>` | WAN metric name. |
|---|---|

<!-- page 326 -->

| `set link-status {option}` | Link status. |
|---|---|
| `set symmetric-wan-link {option}` | WAN link symmetry. |
| `set link-at-capacity {enable \| disable}` | Link at capacity. |
| `set uplink-speed {integer}` | Uplink speed (in kilobits/s). |
| `set downlink-speed {integer}` | Downlink speed (in kilobits/s). |
| `set uplink-load {integer}` | Uplink load. |
| `set downlink-load {integer}` | Downlink load. |
| `set load-measurement-duration {integer}` | Load measurement duration (in tenths of a second). |
