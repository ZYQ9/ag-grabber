---
product: "FortiAP"
version: "7.6.8"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/2eef3613-d7cf-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-7.6.8-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/7.6.8/fortiwifi-and-fortiap-configuration-guide"
chapter: "Wireless network configuration"
title: "SSIDs on FortiWiFi units"
pages: [35, 36]
---

# SSIDs on FortiWiFi units

<!-- page 35 -->

FortiWiFi units have a default SSID (wireless interface) named *wifi.* You can modify or delete this SSID as needed. As with external APs, the built-in wireless AP can be configured to carry any SSID.

**On FortiWiFi-4xF/6xF and G-series models:**

- The default *wifi* interface is in tunnel mode and is preconfigured with an IP address, DHCP server, and firewall policies for easier WiFi setup.

**On FortiWiFi-8xF-2R models:**

- The default *wifi* interface operates in bridge mode. FortiWiFi-8xF-2R will automatically assign all bridge-mode VAPs to the local radio.

- When the *wifi* interface or any other bridge-mode VAP is working on the local radio of a FortiWiFi-8xF-2R unit, WiFi clients will receive DHCP IP addresses from the DHCP server on the internal interface and send/receive data traffic through internal hard-switch ports. This enables firewall policies on internal to apply to WiFi clients.

<!-- page 36 -->

The AP settings for the built-in wireless access point are located at *WiFi Controller > WiFi Settings*. When configured to run in Access Point mode, you can configure the available operational settings at *WiFi Controller >* *Managed FortiAPs* under *Local WiFi Radio*.
