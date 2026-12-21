---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "FortiWiFi unit as a wireless client"
title: "Configuring WPA3 security modes on FortiWiFi units operating in client mode"
pages: [465, 467]
---

# Configuring WPA3 security modes on FortiWiFi units operating in client mode

<!-- page 465 -->

When the local radio of a FortiWiFi 8xF/6xF/40F model is operating in client mode, it can connect with third-party SSIDs with a WPA3-SAE or OWE security mode. You can configure the security mode from the GUI (see FortiWiFi unit as a wireless client on page 455) or from the CLI under `config wifi-networks`.

<!-- page 466 -->

```
config wifi-networks
  edit < ID >
    set wifi-security [open | wpa-personal | wpa3-sae | owe]
  next
end
```

**To configure WPA3 security mode SSID on a FortiWiFi running in client mode - CLI:**

**1.** Change the wireless mode to client. See Configuring a FortiWiFi unit as a wireless client on page 456. **Note:** You must remove any AP WiFi configurations such as SSIDs, DHCP servers, policies, and software switch members before you can change the mode to Wireless Client. Once you select Wireless Client, the FortiWiFi unit will reboot. **2.** Create a wireless network by connect to a third-party SSID and setting the security mode. In this example, the SSID is FOS_101F_WAP3_SAE and the security mode is WPA3 SAE.

```
config system interface
  edit "wifi"
    config wifi-networks
      edit 1
        set wifi-ssid "FOS_101F_WAP3_SAE"
        set wifi-security wpa3-sae
        set wifi-passphrase *
      next
    end
  next
end
```

**To verify the connection status:**

**1.** Verify the connection between the local radio and the third-party SSID with `diagnose wireless-controller wlsta cfg`.

```
diagnose wireless-controller wlsta cfg
STA intf
                name: wlan17
              status: up
                  ip: 3.1.1.2
                 mac: d4:76:a0:18:e0:8f
        auto connect: yes
           auto save: no
             ap band: any
    wifi network cnt: 1
                   1: FOS_101F_WPA3_SAE, 19, 1
           connected: FOS_101F_WPA3_SAE
```

<!-- page 467 -->
