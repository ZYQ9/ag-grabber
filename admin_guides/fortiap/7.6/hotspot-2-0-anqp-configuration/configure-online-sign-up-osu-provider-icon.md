---
product: "FortiAP"
version: "7.6.8"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/2eef3613-d7cf-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-7.6.8-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/7.6.8/fortiwifi-and-fortiap-configuration-guide"
chapter: "Hotspot 2.0 ANQP configuration"
title: "Configure Online Sign Up (OSU) provider icon"
pages: [303, 303]
---

# Configure Online Sign Up (OSU) provider icon

<!-- page 303 -->

```
config wireless-controller hotspot20 icon
```

| `edit <name>` | Icon list ID. |
|---|---|
| `config icon-list` | Icon list. |
| `edit {name}` | Icon name. |
| `set lang {string}` | Language code. |
| `set file {string}` | Icon file. |
| `set type {option}` | Icon type. |
| `set width {integer}` | Icon width. |
| `set height {integer}` | Icon height. |
