---
product: "FortiAP"
version: "7.6.8"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/2eef3613-d7cf-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-7.6.8-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/7.6.8/fortiwifi-and-fortiap-configuration-guide"
chapter: "Wireless network configuration"
title: "Wireless network configuration tasks"
pages: [36, 37]
---

# Wireless network configuration tasks

<!-- page 36 -->

To configure a wireless network, perform the following tasks:

**1.** Setting your geographic location on page 37 **2.** Configuring the network interface for the AP unit on page 38 **3.** Creating a FortiAP profile on page 41 **4.** Defining a wireless network interface (SSID) on page 50 **5.** Configuring security on page 62 **6.** Defining SSID groups on page 121 **7.** Configuring dynamic user VLAN assignment on page 121 **8.** Configuring user authentication on page 135 **9.** Configuring firewall policies for the SSID on page 158 **10.** Configuring the built-in access point on a FortiWiFi unit on page 160 **11.** Enforcing UTM policies on a local bridge SSID on page 161

For AP configuration details, see Access point configuration on page 223.

On FortiGate model 30D, GUI configuration of the WiFi controller is disabled by default. To enable it, enter the following CLI commands:

`config system global`

`set gui-wireless-controller enable`

`end`

<!-- page 37 -->

The WiFi and Switch Controllers are enabled through the Feature Store (under *System* *> Feature Visibility*). However, they are separately enabled and configured to display in the GUI via the CLI. To enable both WiFi and Switch Controllers, enter the following CLI commands:

`config system global`

```
set wireless-controller enable
set switch-controller enable
```

`end` To enable the GUI display for both controllers, enter the following CLI commands::

`config system settings`

```
set gui-wireless-controller enable
set gui-switch-controller enable
```

`end`
