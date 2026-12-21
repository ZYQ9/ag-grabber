---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Hotspot 2.0 ANQP configuration"
title: "Configure Quality of Service (QoS) map set"
pages: [326, 327]
---

# Configure Quality of Service (QoS) map set

<!-- page 326 -->

```
config wireless-controller hotspot20 qos-map
```

<!-- page 327 -->
| `edit <name>` | QOS-MAP name. |
|---|---|
| `config dscp-except` | Differentiated Services Code Point (DSCP) exceptions. |
| `edit <index>` | DSCP exception index. |
| `set dscp {integer}` | DSCP value. |
| `set up {integer}` | User priority. |
| `config dscp-range` | Differentiated Services Code Point (DSCP) ranges. |
| `edit <index>` | DSCP range index. |
| `set up {integer}` | User priority. |
| `set low {integer}` | DSCP low value. |
| `set high {integer}` | DSCP high value. |
