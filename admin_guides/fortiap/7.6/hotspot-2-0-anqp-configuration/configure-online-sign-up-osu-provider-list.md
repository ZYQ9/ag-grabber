---
product: "FortiAP"
version: "7.6.8"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/2eef3613-d7cf-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-7.6.8-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/7.6.8/fortiwifi-and-fortiap-configuration-guide"
chapter: "Hotspot 2.0 ANQP configuration"
title: "Configure online sign up (OSU) provider list"
pages: [301, 302]
---

# Configure online sign up (OSU) provider list

<!-- page 301 -->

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

<!-- page 302 -->
