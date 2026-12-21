---
product: "FortiAP"
version: "7.6.8"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/2eef3613-d7cf-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-7.6.8-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/7.6.8/fortiwifi-and-fortiap-configuration-guide"
chapter: "Hotspot 2.0 ANQP configuration"
title: "Configure Quality of Service (QoS) map set"
pages: [303, 304]
---

# Configure Quality of Service (QoS) map set

<!-- page 303 -->

```
config wireless-controller hotspot20 qos-map
```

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

<!-- page 304 -->
