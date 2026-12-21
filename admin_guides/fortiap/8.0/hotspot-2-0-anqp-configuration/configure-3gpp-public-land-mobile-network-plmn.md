---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Hotspot 2.0 ANQP configuration"
title: "Configure 3GPP public land mobile network (PLMN)"
pages: [319, 320]
---

# Configure 3GPP public land mobile network (PLMN)

<!-- page 319 -->

```
config wireless-controller hotspot20 anqp-3gpp-cellular
```

| `edit <name>` | 3GPP PLMN name. |
|---|---|
| `config mcc-mnc-list` | Mobile Country Code and Mobile Network Code configuration. |
| `edit <id>` | ID. |
| `set set id {integer}` | ID. |
| `set mcc {string}` | Mobile country code. |
| `set mnc {string}` | Mobile network code. |

<!-- page 320 -->
