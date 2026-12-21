---
product: "FortiAP"
version: "7.6.8"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/2eef3613-d7cf-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-7.6.8-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/7.6.8/fortiwifi-and-fortiap-configuration-guide"
chapter: "Hotspot 2.0 ANQP configuration"
title: "Configure network access identifier (NAI) realm"
pages: [297, 298]
---

# Configure network access identifier (NAI) realm

<!-- page 297 -->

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

<!-- page 298 -->
