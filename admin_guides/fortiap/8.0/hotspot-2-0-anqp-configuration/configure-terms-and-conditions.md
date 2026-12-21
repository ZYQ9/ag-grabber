---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Hotspot 2.0 ANQP configuration"
title: "Configure terms and conditions"
pages: [325, 325]
---

# Configure terms and conditions

<!-- page 325 -->

```
config wireless-controller hotspot20 h2qp-terms-and-conditions
```

| `edit <name>` | Terms and Conditions ID. |
|---|---|
| `set filename {string}` | File name. |
| `set timestamp {integer}` | Timestamp. |
| `set url {string}` | URL. |
