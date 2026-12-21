---
product: "FortiAP"
version: "7.6.8"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/2eef3613-d7cf-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-7.6.8-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/7.6.8/fortiwifi-and-fortiap-configuration-guide"
chapter: "Access point configuration"
title: "Configure FortiAP MIMO values"
pages: [270, 272]
---

# Configure FortiAP MIMO values

<!-- page 270 -->

You can configure Multiple-Input Multiple-Output (MIMO) values on select FortiAP and FortiAP-U models for cases when third-party distributed antenna systems (DAS) or high-gain long-range antennas are used, for example, in environments where spatial diversity cannot be achieved or is not required.

MIMO mode configuration is supported on the following:

| **Family** | **Series** |
|---|---|
| FortiAP | F, G, and K series models |
| **Family** | **Series** |
| FortiAP-U | EV and F series models |

<!-- page 271 -->

MIMO values can be set under radio configuration when creating or editing a FortiAP profile. The value range available is confined within each AP platform and radio's MIMO specifications (default, 1x1, 2x2, 3x3, 4x4, 8x8). The default is the maximal MIMO value supported per FortiAP model. You can select a value depending on the number of antennas that are connected to the corresponding ports on a FortiAP.

```
config wireless-controller wtp-profile
  edit < profile_name >
    config radio-< number >
      set mimo-mode [ actual modes supported depend on AP platform ]
    end
  next
end
```

For example, FAP-231G radios support a maximum of 2x2 MIMO, so you can select between 1x1 or 2x2. Meanwhile FAP-831F radios support a maximum of 8x8 MIMO, so you can select between 1x1, 2x2, 3x3, 4x4 or 8x8.

**To configure MIMO mode values:**

```
config wireless-controller wtp-profile
  edit FAP431G-default
    config radio-1
      set mimo-mode 3x3
    end
    config radio-2
      set mimo-mode 3x3
    end
    config radio-3
      set mimo-mode 2x2
    end
  end
```

**To verify that the MIMO mode settings have been applied:**

```
FortiAP-431G # rcfg | grep mimo
   mimo,chainmask : 3, 0x7 (mimo) 0xf (power) 0x7/0x7 (oper)
   mimo,chainmask : 3, 0x70 (mimo) 0xf0 (power) 0x70/0x70 (oper)
   mimo,chainmask : 2, 0x3 (mimo) 0xf (power) 0x3/0x3 (oper)
```

<!-- page 272 -->
