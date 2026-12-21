---
product: "FortiAP"
version: "7.6.8"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/2eef3613-d7cf-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-7.6.8-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/7.6.8/fortiwifi-and-fortiap-configuration-guide"
chapter: "Features for high-density deployments"
title: "Locating a FortiAP with LED blinking"
pages: [336, 336]
---

# Locating a FortiAP with LED blinking

<!-- page 336 -->

If you have an environment that contains numerous APs it can be difficult to locate a specific AP that you need to monitor. To help you locate specific APs, you can configure the AP lights to blink, making it easier to find.

**To start or stop LED blinking of a managed FortiAP, using the GUI:**

**1.** Go to *WiFi and Switch Controller > Managed FortiAPs*. **2.** Right-click in the row of the device you want to control. **3.** In the dialog box, scroll down to *LED Blink* and select *Start* or *Stop*.

**To start or stop LED blinking of a managed FortiAP, using the CLI:**

```
execute wireless-controller led-blink <wtp-id> {on | on 10 | off}
```
