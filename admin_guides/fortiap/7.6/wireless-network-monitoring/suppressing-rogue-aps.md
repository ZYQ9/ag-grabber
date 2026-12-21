---
product: "FortiAP"
version: "7.6.8"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/2eef3613-d7cf-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-7.6.8-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/7.6.8/fortiwifi-and-fortiap-configuration-guide"
chapter: "Wireless network monitoring"
title: "Suppressing rogue APs"
pages: [361, 362]
---

# Suppressing rogue APs

<!-- page 361 -->

In addition to monitoring rogue APs, you can actively prevent your users from connecting to them. When suppression is activated against an AP, the FortiGate WiFi controller sends deauthentication messages to the

<!-- page 362 -->

rogue AP's clients, posing as the rogue AP, and also sends deauthentication messages to the rogue AP, posing as its clients. This is done using the monitoring radio.

Before enabling this feature, verify that operation of Rogue Suppression is compliant with the applicable laws and regulations of your region.

To enable rogue AP suppression, you must enable monitoring of rogue APs with the on-wire detection technique (see Configuring rogue scanning on page 360). The monitoring radio must be in the Dedicated Monitor mode.

**To activate AP suppression against a rogue AP:**

**1.** Go to *Dashboard > WiFi > Rogue APs*. **2.** In the table of rogue APs, select the AP you want to suppress and hover your mouse over the *State* column. **3.** Click the *Edit* icon and select *Suppressed Rogue AP*. **4.** Click *Apply*.

**To deactivate AP suppression:**

**1.** Go to *Dashboard > WiFi > Rogue APs*. **2.** In the table of rogue APs, select the AP you want to suppress and hover your mouse over the *State* column. **3.** Click the *Edit* icon and select another state. **4.** Click *Apply*.

You can change the state of multiple APs by selecting multiple rows.

**To activate AP suppression against a rogue AP - CLI:**

```
config wireless-controller ap-status
  edit 1
    set bssid 90:6c:ac:da:a7:f1
    set ssid "example-SSID"
    set status suppressed
  next
end
```
