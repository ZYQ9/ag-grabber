---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "FortiWiFi unit as a wireless client"
title: "Configuring a FortiWiFi unit as a wireless client"
pages: [456, 460]
---

# Configuring a FortiWiFi unit as a wireless client

<!-- page 456 -->

Wireless client configuration is only available on select FortiWiFi models. See FortiWiFi unit as a wireless client on page 455 for the list of supported models. For most models, the FortiWiFi unit cannot operate as an AP while also operating in client mode. However, select models such as the FortiWiFi 80F series can support AP and client mode concurrently.

<!-- page 457 -->

Before setting up the FortiWiFi unit as a wireless client using the steps described below, make sure to remove any AP WiFi configurations such as SSIDs, DHCP servers, policies, and software switch members using the CLI or GUI.

**To configure wireless client mode - GUI:**

**1.** Go to *WiFi and Switch Controller > WiFi Settings* and change the *FortiWiFi radio mode* to *Wireless Client*.

**Note:** You must remove any AP WiFi configurations such as SSIDs, DHCP servers, policies, and software switch members before you can change the mode to Wireless Client. Once you select Wireless Client, the FortiWiFi unit will reboot. **2.** Click *Apply*. The FortiWiFi reboots. **3.** Log in and go to *WiFi & Switch Controller > Client Mode Settings*.

<!-- page 458 -->

**4.** Under *Wireless Networks*, select from the list of detected SSIDs or click *Add* and enter the name of the *SSID* you want to use. **5.** Click *Save* to set up the WiFi connection from *WiFi connection Settings*.

**6.** On 8xF/6xF/40F models, you can select a *Security mode*; other models will default to WPA/WPA2 Personal. **7.** Enter a *Passphrase* if needed. **8.** Click *OK* to save the WiFi Network Connection Setting. **9.** From the Client Mode Settings page, verify that the WiFi network is connected.

**10.** Go to *Policy & Object > Firewall Policy* and click *Create New* to create a firewall policy. **11.** Enter the following policy information:

| Source Interface (srcintf) | any |
|---|---|
| Destination Interface (dstintf) | wifi |

For FortiWiFi 80F series models, you must select "internal" as the destination interface in the firewall policy. Older FortiWiFi models must select "wifi" as the destination interface.

**12.** Configure remaining fields as needed, when you are finished, click *OK*.

**To configure wireless client mode - CLI:**

**1.** Change the wireless mode to client.

```
config system global
  set wireless-mode client
end
```

**Note:** You must remove any AP WiFi configurations such as SSIDs, DHCP servers, policies, and software switch members before you can change the mode to Wireless Client. Once you select Wireless Client, the FortiWiFi unit will reboot.

<!-- page 459 -->

**2.** Set up a wifi-network entry under interface "wifi".

```
config system interface
  edit "wifi"
    config wifi-networks
      edit 1
        set wifi-ssid "fortinet-61F.wpa3"
        set wifi-passphrase *
      next
    end
  next
end
```

**3.** Create a firewall policy from "any" to "wifi".

For FortiWiFi 80F series models, you *must* select "internal" as the destination interface in the firewall policy. Older FortiWiFi models must select "wifi" as the destination interface.

```
config firewall policy
  edit 1
    set name "lan"
    set srcintf "any"
    set dstintf "wifi"
    set action accept
    set srcaddr "all"
    set dstaddr "all"
    set schedule "always"
    set service "ALL"
    set nat enable
  next
end
```

**4.** Connect a wired client to the internal ports of the FortiWiFi to verify that it can pass traffic to the Internet.

## Controlled AP selection support in FortiWiFi client mode

Use the following CLI commands to provide a more controlled AP selection method (supported in FortiWiFi client mode).

**Syntax:**

```
config system interface
   edit {name}
      set wifi-ap-band {any | 5g-preferred | 5g-only}
   next
end
```

<!-- page 460 -->
