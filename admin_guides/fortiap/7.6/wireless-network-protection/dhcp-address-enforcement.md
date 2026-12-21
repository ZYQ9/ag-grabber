---
product: "FortiAP"
version: "7.6.8"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/2eef3613-d7cf-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-7.6.8-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/7.6.8/fortiwifi-and-fortiap-configuration-guide"
chapter: "Wireless network protection"
title: "DHCP address enforcement"
pages: [352, 352]
---

# DHCP address enforcement

<!-- page 352 -->

DHCP address enforcement ensures that clients who connect must complete the DHCP process to obtain an IP address. Otherwise they are disconnected from the SSID. This prevents access from users using static addresses which may conflict with the DHCP address scheme, or users that fail to obtain DHCP IP assignment.

**To configure DHCP address enforcement:**

```
config wireless-controller vap
   edit "test-tunnel"
      set ssid "test-tunnel"
      set passphrase ********
      set schedule "always"
      set dhcp-address-enforcement enable
   next
end
```

By default, `dhcp-address-enforcement` is set to `disabled`.
