---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Features for high-density deployments"
title: "Locating a FortiAP with LED blinking"
pages: [359, 359]
---

# Locating a FortiAP with LED blinking

<!-- page 359 -->

If you have an environment that contains numerous APs it can be difficult to locate a specific AP that you need to monitor. To help you locate specific APs, you can configure the AP lights to blink red, making it easier to find.

**To start or stop LED blinking of a managed FortiAP - GUI:**

**1.** Go to *WiFi and Switch Controller > Managed FortiAPs*. **2.** Right-click in the row of the device you want to control. **3.** In the dialog box, go to *LED Blink > Start* and select how long you want to FortiAP to blink for. To stop the blinking, go to *LED Blink > Stop*.

**To start or stop LED blinking of a managed FortiAP - CLI:**

```
execute wireless-controller led-blink <wtp-id> {on | on 10 | off}
```
