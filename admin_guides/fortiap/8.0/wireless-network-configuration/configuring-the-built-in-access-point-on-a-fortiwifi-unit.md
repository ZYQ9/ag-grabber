---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Wireless network configuration"
title: "Configuring the built-in access point on a FortiWiFi unit"
pages: [171, 171]
---

# Configuring the built-in access point on a FortiWiFi unit

<!-- page 171 -->

Certain models such as FortiWiFi-8xF can support bridge mode SSIDS while operating in AP mode, however, most FortiWiFi models do not support bridge mode SSIDs.

Both FortiGate and FortiWiFi units have the WiFi controller feature. If you configure a WiFi network on a FortiWiFi unit, you can also use the built-in wireless capabilities in your WiFi network as one of the access points.

If Virtual Domains are enabled, you must select the VDOM to which the built-in access point belongs. You do this in the CLI. For example:

```
config wireless-controller global
   set local-radio-vdom vdom1
end
```

**To configure the FortiWiFi unit's built-in WiFi access point:**

**1.** Go to *WiFi & and Switch Controller > WiFi Settings* and ensure *FortiWiFi radio mode* is set to *Access Point*. **2.** Go to *WiFi & and Switch Controller > Managed FortiAPs* and edit *Local WiFi Radio*. **3.** Select a FortiAP profile to apply to the FortiWiFi access point (see Creating a FortiAP profile on page 41 and select *FortiWiFi local radio* as the platform). **4.** Optionally, you can override settings configured in the FortiAP profile. **5.** Click *Apply*.

If you want to connect external APs such as FortiAP units, see Access point configuration on page 241.
