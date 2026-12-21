---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Wireless network configuration"
title: "Setting your geographic location"
pages: [37, 38]
---

# Setting your geographic location

<!-- page 37 -->

The maximum allowed transmitter power and permitted radio channels for WiFi networks depend on the region in which the network is located. By default, the WiFi controller is configured for the United States. If you are located in any other region, set your geographic location before you begin the wireless network configuration.

**To change the location setting - CLI:**

To change the country to France, for example, enter

```
config wireless-controller setting
   set country FR
end
```

To see the list of country codes, enter a question mark ('?') instead of a country code.

Before changing the country setting, you must remove all FortiAP Profiles. To do this, go to *WiFi and* *Switch Controller > FortiAP Profiles*.

**To view all country and region codes, and regulatory domains - CLI:**

The following CLI command can be entered to view a list of the country and region codes, and regulatory domains supported by Fortinet:

```
cw_diag -c all-countries
```

Below is a table showing a sample of the list displayed by entering this command:

| **Country-** **code** | **Region-** **code** | **Domain** | **ISO-** **name** | **Name** |
|---|---|---|---|---|
| **0** | A | FCC3 & FCCA | NA | NO_COUNTRY_SET |
| **Country-** **code** | **Region-** **code** | **Domain** | **ISO-** **name** | **Name** |
| **8** | W | NULL1 & WORLD | AL | ALBANIA |
| **12** | W | NULL1 & WORLD | DZ | ALGERIA |
| **16** | A | FCC3 & FCCA | AS | AMERICAN SAMOA |
| **...** | **...** | **...** | **...** | **...** |

<!-- page 38 -->
