---
product: "FortiAP"
version: "7.6.8"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/2eef3613-d7cf-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-7.6.8-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/7.6.8/fortiwifi-and-fortiap-configuration-guide"
chapter: "Wireless network monitoring"
title: "Monitoring FortiAP temperatures"
pages: [380, 381]
---

# Monitoring FortiAP temperatures

<!-- page 380 -->

You can obtain the operating temperature of FortiAP models with built-in temperature sensors.

Operating temperature measures the junction temperature of the CPU. It is not a measurement of the ambient temperature for the FortiAP.

**To obtain the temperature value of a FortiAP - FortiGate:**

```
# get wireless-controller wtp-status <serial number> | grep Temp
   Temperature in Celsius: 1 (52)
# diagnose wireless-controller wlac -c wtp <serial number> | grep Temp
   Temperature in Celsius: 3 (55,57,54)
```

**To obtain the temperature value of a FortiAP - FortiAP:**

```
# cw_diag -c temperature
   Temperature in Celsius: 3 (52,52,52)
```

<!-- page 381 -->
