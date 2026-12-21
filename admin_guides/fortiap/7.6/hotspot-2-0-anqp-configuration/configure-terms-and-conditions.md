---
product: "FortiAP"
version: "7.6.8"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/2eef3613-d7cf-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-7.6.8-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/7.6.8/fortiwifi-and-fortiap-configuration-guide"
chapter: "Hotspot 2.0 ANQP configuration"
title: "Configure terms and conditions"
pages: [302, 302]
---

# Configure terms and conditions

<!-- page 302 -->

```
config wireless-controller hotspot20 h2qp-terms-and-conditions
```

| `edit <name>` | Terms and Conditions ID. |
|---|---|
| `set filename {string}` | File name. |
| `set timestamp {integer}` | Timestamp. |
| `set url {string}` | URL. |
