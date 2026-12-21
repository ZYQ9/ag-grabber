---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Hotspot 2.0 ANQP configuration"
title: "Configure venue name duple"
pages: [321, 322]
---

# Configure venue name duple

<!-- page 321 -->

```
config wireless-controller hotspot20 anqp-venue-name
```

| `edit <name>` | Name of venue name duple. |
|---|---|

<!-- page 322 -->

| `config value-list` | Name list. |
|---|---|
| `edit <index>` | Value index. |
| `set lang {string}` | Language code. |
| `set value {string}` | Venue name value. |
