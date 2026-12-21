---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Hotspot 2.0 ANQP configuration"
title: "Configure online sign up (OSU) provider list"
pages: [324, 325]
---

# Configure online sign up (OSU) provider list

<!-- page 324 -->

```
config wireless-controller hotspot20 h2qp-osu-provider
```

| `edit <name>` | OSU provider ID. |
|---|---|
| `config friendly-name` | OSU provider friendly name. |
| `edit <index>` | OSU provider friendly name index. |
| `set lang {string}` | Language code. |
| `set friendly-name {string}` | OSU provider friendly name. |
| `set server-uri {string}` | Server URI. |
| `set osu-method {option}` | OSU method list. |
| `set osu-nai {string}` | OSU NAI. |
| `config service-description` | OSU service name. |
| `edit <service-id>` | OSU service ID. |
| `set lang {string}` | Language code. |
| `set service-description {string}` | Service description. |
| `set icon {string}` | OSU provider icon. |

<!-- page 325 -->
