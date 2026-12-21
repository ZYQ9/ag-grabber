---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Troubleshooting"
title: "Disabling radios on FortiAP and FortiWiFi"
pages: [539, 541]
---

# Disabling radios on FortiAP and FortiWiFi

<!-- page 539 -->

When troubleshooting deployments, you can turn off the FortiAP radio and FortiWiFi local radio without losing existing SSID configurations. When turning the radio back on, the configurations of the selected SSIDs are kept per radio.

**To disable broadcasting on FortiAP or FortiWiFi radios from the profile level - GUI:**

**1.** Go to *WiFi & Switch Controller > Managed FortiAPs* and select the FortiAP or FortiWiFi you want to disable a radio on. **2.** Right-click to access the context menu and go to *Radio Status* and select which radio you want to disable.

<!-- page 540 -->

**To disable broadcasting on FortiAP or FortiWiFi radios from the profile level - CLI:**

```
config wireless-controller wtp-profile
  edit FAP441K-default
    config radio-2
      set vap-status disable
    end
  next
end
```

**To disable broadcasting on FortiAP or FortiWiFi radios from the device level - GUI:**

**1.** Go to *WiFi & Switch Controller > Managed FortiAPs* and locate the FortiAP or FortiWiFi you want to disable a radio on. **2.** Click *Edit* to edit that device. **3.** Locate the radio you want to disable broadcasting SSIDs on and enable *Status*, and then select *Disable*.

**4.** When you are finished, click *OK*.

<!-- page 541 -->

**To disable broadcasting on FortiAP or FortiWiFi radios from the device level - CLI:**

```
config wireless-controller wtp
  edit FWF60F-WIFI0
    config radio-1
      set override-vap-status enable
      set vap-status disable
    end
  next
end
```
