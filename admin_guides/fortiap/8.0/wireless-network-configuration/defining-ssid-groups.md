---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Wireless network configuration"
title: "Defining SSID groups"
pages: [128, 128]
---

# Defining SSID groups

<!-- page 128 -->

Optionally, you can define SSID groups. An SSID group has SSIDs as members and can be specified just like an SSID in a FortiAP Profile.

**To create an SSID group - GUI:**

Go to *WiFi and Switch Controller > SSIDs* and select *Create New > SSID Group*. Give the group a *Name* and choose *Members* (SSIDs, but not SSID groups).

**To create an SSID group - CLI:**

```
config wireless-controller vap-group
   edit vap-group-name
      set vaps "ssid1" "ssid2"
   end
```
