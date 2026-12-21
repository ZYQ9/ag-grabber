---
product: "FortiAP"
version: "7.6.8"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/2eef3613-d7cf-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-7.6.8-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/7.6.8/fortiwifi-and-fortiap-configuration-guide"
chapter: "Hotspot 2.0 ANQP configuration"
title: "Configure operator friendly name"
pages: [300, 301]
---

# Configure operator friendly name

<!-- page 300 -->

```
config wireless-controller hotspot20 h2qp-operator-name
```

<!-- page 301 -->
| `edit <name>` | Friendly name ID. |
|---|---|
| `config value-list` | Name list. |
| `edit <index>` | Value index. |
| `set lang {string}` | Language code. |
| `set value {string}` | Friendly name value. |
