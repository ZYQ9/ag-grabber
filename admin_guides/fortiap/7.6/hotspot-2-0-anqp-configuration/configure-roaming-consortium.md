---
product: "FortiAP"
version: "7.6.8"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/2eef3613-d7cf-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-7.6.8-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/7.6.8/fortiwifi-and-fortiap-configuration-guide"
chapter: "Hotspot 2.0 ANQP configuration"
title: "Configure roaming consortium"
pages: [298, 298]
---

# Configure roaming consortium

<!-- page 298 -->

```
config wireless-controller hotspot20 anqp-roaming-consortium
```

| `edit <name>` | Roaming consortium name. |
|---|---|
| `config oi-list` | Organization identifier list. |
| `edit <index>` | OI index. |
| `set oi {string}` | Organization identifier. |
| `set comment {string}` | Comment. |
