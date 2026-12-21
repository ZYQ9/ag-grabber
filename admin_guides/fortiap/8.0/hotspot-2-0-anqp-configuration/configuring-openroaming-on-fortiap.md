---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Hotspot 2.0 ANQP configuration"
title: "Configuring OpenRoaming on FortiAP"
pages: [327, 330]
---

# Configuring OpenRoaming on FortiAP

<!-- page 327 -->

FortiGate supports the Wireless Broadband Alliance (WBA) OpenRoaming Standards on FortiAPs. OpenRoaming enhances Wi-Fi management and user experience by automating guest Wi-Fi onboarding, enabling seamless and secure roaming between Wi-Fi and LTE/5G networks, and providing you with insightful customer analytics. For example, when implemented in a city, tourists can roam between Wi-Fi networks throughout the city without manual authentication, enabling them to stay connected while traveling.

The following CLI configuration settings are used to configure OpenRoaming:

```
config wireless-controller hotspot20 hs-profile
    edit <name>
        set roaming-consortium <string>
        set wba-open-roaming [enable | disable]
        set wba-financial-clearing-provider <string>
        set wba-data-clearing-provider <string>
        set wba-charging-currency <string>
        set wba-charging-rate <integer>
    next
end
```

| `set wba-open-roaming` | Enable/disable Wireless Broadband Alliance (WBA) OpenRoaming support. |
|---|---|

<!-- page 328 -->

| `set wba-financial-` `clearing-provider` | WBA ID of financial clearing provider. |
|---|---|
| `set wba-data-clearing-` `provider` | WBA ID of data clearing provider. |
| `set wba-charging-currency` | Three letter currency code. |
| `set wba-charging-rate` | Number of currency units per kilobyte (0 to 4294967295). |

**To enable OpenRoaming on FortiAP - CLI:**

**1.** Create a Hotspot 2.0 Access Network Query Protocol (ANQP) Roaming Consortium profile, and specify the Organization Identifier (OI) for the device's service provider.

```
config wireless-controller hotspot20 anqp-roaming-consortium
  edit "openroaming"
    config oi-list
      edit 1
        set oi "BAA2D00000"
      next
    end
  next
end
```

**2.** Create a Hotspot 2.0 profile and apply the ANQP Roaming Consortium profile you created, and then configure OpenRoaming options.

```
config wireless-controller hotspot20 hs-profile
  edit "openroaming"
    set roaming-consortium "openroaming"
    set wba-open-roaming enable
    set wba-financial-clearing-provider "RBC"
    set wba-data-clearing-provider "444444"
    set wba-charging-currency "CAN"
    set wba-charging-rate 135
  next
end
```

**3.** Apply the Hotspot 2.0 profile to a FortiAP Virtual AP.

```
config wireless-controller vap
  edit "40f.ent.radius"
    set ssid "radius.openroaming"
    set security wpa2-only-enterprise
    set auth radius
    set radius-server "radius-wifi"
    set schedule "always"
    set hotspot20-profile "openroaming"
  next
end
```

**4.** Apply the Virtual AP to a FortiAP profile.

<!-- page 329 -->

```
config wireless-controller wtp-profile
  edit "831F"
    config platform
      set type 831F
    end
    config radio-2
      set vap-all manual
      set vaps "40f.ent.radius"
    end
  next
end
```

**5.** Apply the FortiAP profile to a FortiAP.

```
config wireless-controller wtp
  edit "FP831FTF21000074"
    set admin enable
    set wtp-profile "831F"
  next
end
```

**6.** Using a packet capture tool, verify that OpenRoaming configurations have been successfully applied. When the client connects to the SSID, the Access-Request from the FortiGate to the RADIUS server includes the following example OpenRoaming information:

```
WBA-Offered-Service (Type:26, Vendor ID:14122,
Subtype:12),
WBA_FINANCIAL_CLEARING_PROVIDER (Type: 26, Vendor ID:14122, Subtype:13),
WBA_DATA_CLEARING_PROVIDER (Type:26, Vendor ID:14122,
Subtype:14),
WBA-Linear-Volume-Rate (Type:26, Vendor ID:14122, Subtype:15),
```

<!-- page 330 -->
