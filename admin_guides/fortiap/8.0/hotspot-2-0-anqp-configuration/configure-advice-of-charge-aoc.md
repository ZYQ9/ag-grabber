---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Hotspot 2.0 ANQP configuration"
title: "Configure advice of charge (AOC)"
pages: [322, 323]
---

# Configure advice of charge (AOC)

<!-- page 322 -->

```
config wireless-controller hotspot20 h2qp-advice-of-charge
```

| `edit <name>` | Plan name. |
|---|---|
| `config aoc-list` | AOC list. |
| `edit <name>` | Advice of charge ID. |
| `set type {option}` | Usage charge type. |
| `set nai-realm-encoding {string}` | NAI realm encoding. |
| `set nai-realm {string}` | NAI realm list name. |
| `config plan-info` | Plan info. |
| `edit <name>` | Plan name. |
| `set lang {string}` | Language code. |
| `set currency {string}` | Currency code. |
| `set info-file {string}` | Info file. |

<!-- page 323 -->
