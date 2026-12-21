---
product: "FortiAP"
version: "7.6.8"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/2eef3613-d7cf-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-7.6.8-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/7.6.8/fortiwifi-and-fortiap-configuration-guide"
chapter: "Access point configuration"
title: "Configure third-party antennas in select FortiAP models"
pages: [273, 276]
---

# Configure third-party antennas in select FortiAP models

<!-- page 273 -->

You can install third-party antennas on select FortiAP models and customize their antenna gain. On FortiAP models that support third-party antennas, you can enable a FortiAP profile external antenna setting and customize the antenna gain in dB. Third-party antennas can help optimize coverage and overall wireless performance in various installation settings.

The following table shows which FortiAP models support third-party antennas:

<!-- page 274 -->

| FortiAP F models | FAP-432F |
|---|---|

> FAP-432FR
>
> FAP-433F

| FortiAP G models | FAP-233G |
|---|---|

> FAP-432G
>
> FAP-433G

| FortiAP-U F models | FAP-U432F |
|---|---|

> FAP-U433F

The following CLI commands are used to configure third-party antenna parameters:

```
config wireless-controller wtp-profile
  edit <name>
    config platform
      set type [432F|432FR|...]
    end
    config radio-2
      set optional-antenna [none|custom|FANT-04ABGN-0606-O-R|...]
      set optional-antenna-gain {integer}
    end
   next
end
```

| `set optional-` `antenna` | Set which optional antenna you want to use on the FAP (default = none). |
|---|---|
| `set optional-` `antenna-gain` | Set the optional antenna gain in dBi (0 to 20, default = 0). |

When configuring your antenna, the antenna gain values (in dBi) must remain within regulatory EIRP limits. Consult your external antenna documentation and regulatory authority standards for details.

**To configure FortiAP to use third-party antennas - GUI**

**1.** Go to *WiFi and Switch Controller > FortiAP Profiles* and select *Create New*. **2.** In *Platform*, select a FortiAP model that supports external antennas. **3.** Under the *Radio* section, enable *External antenna* and select *Custom*.

<!-- page 275 -->

**4.** In *External antenna gain (dB)*, configure a value between 0 to 20. **5.** When you are finished, click *OK*.

**To configure FortiAP to use third-party antennas - CLI**

**1.** Create a FortiAP profile and select a platform that supports third-party antennas. Set `optional-antenna` to `custom` and configure an `optional-antenna-gain` value between 0 to 20.

```
config wireless-controller wtp-profile
  edit "FP433G"
    config platform
      set type 433G
    end
    config radio-2
      set optional-antenna custom
      set optional-antenna-gain "10"
    end
   next
end
```

**2.** Verify the settings have been applied:

```
# diagnose wireless-controller wlac -c wtpprof FP433G | grep antenna
    opt antenna
                     : Custom
    opt antenna gain : 10
```

**3.** From the FortiAP CLI, check that antenna configurations have been applied:

```
FortiAP-433G # rcfg
… …
Radio 1: AP
   country
                  : cfg=US oper=US
   countryID
                  : cfg=841 oper=841
   802.11d enable  : enabled
   sta info
                  : 0/0
   radio type
                  : 11AX_5G
   mimo,chainmask : 4, 0xf0 (mimo) 0xf0 (power) 0xf0/0xf0 (oper)
   airtime fairness
                      : disabled
   ps optimize
                  : 0
   tx optimize
                  : f
   11g prot mode  : 0
   HT20/40 coext  : 1
   beacon intv
                  : 100
   opt antenna
                  : Custom
   opt ant gain
                  : 10
… …
```

<!-- page 276 -->
