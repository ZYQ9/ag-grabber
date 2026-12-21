---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Hotspot 2.0 ANQP configuration"
title: "Configure online sign up (OSU) provider Network Access Identifier (NAI) list"
pages: [324, 324]
---

# Configure online sign up (OSU) provider Network Access Identifier (NAI) list

<!-- page 324 -->

```
config wireless-controller hotspot20 h2qp-osu-provider-nai
```

| `edit <name>` | OSU provider NAI ID. |
|---|---|
| `config nai-list` | Name list. |
| `edit <name>` | OSU NAI ID. |
| `set osu-nai {string}` | OSU NAI. |
