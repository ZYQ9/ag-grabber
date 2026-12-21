---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Hotspot 2.0 ANQP configuration"
title: "Configure network access identifier (NAI) realm"
pages: [320, 321]
---

# Configure network access identifier (NAI) realm

<!-- page 320 -->

`config wireless-controller hotspot20 anqp-nai-realm`

| `edit <name>` | NAI realm list name. |
|---|---|
| `config nai-list` | NAI list. |
| `edit <name>` | NAI realm name. |
| `set encoding {enable \| disable}` | Enable/disable format in accordance with IETF RFC 4282. |
| `set nai-realm {string}` | Configure NAI realms (delimited by a semi-colon character). |
| `config eap-method` | EAP Methods. |
| `edit <index>` | EAP method index. |
| `set method {option}` | EAP method type. |
| `config auth-param` | EAP auth param. |
| `edit <index>` | Param index. |
| `set id {option}` | ID of authentication parameter. |
| `set val {option}` | Value of authentication parameter. |

<!-- page 321 -->
