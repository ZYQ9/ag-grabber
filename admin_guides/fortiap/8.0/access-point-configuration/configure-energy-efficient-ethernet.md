---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Access point configuration"
title: "Configure Energy Efficient Ethernet"
pages: [292, 292]
---

# Configure Energy Efficient Ethernet

<!-- page 292 -->

FortiAPs support Energy Efficient Ethernet (EEE), an IEEE 802.3az standard that is designed to reduce power consumption in Ethernet networks during idle periods. When enabled, FortiAPs save power by entering Low Power Idle (LPI) mode during periods of low utilization. During LPI mode, systems on both ends of the link can save power by shutting down certain services.

**To configure 802.3az:**

```
config wireless-controller wtp-profile
  edit FAPS423E
    set energy-efficient-ethernet enable
  next
end
```
