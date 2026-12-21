---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Features for high-density deployments"
title: "Tuning Clear Channel Assessment threshold values"
pages: [362, 364]
---

# Tuning Clear Channel Assessment threshold values

<!-- page 362 -->

Clear Channel Assessment (CCA) threshold values control how a radio responds to channel activity. A lower threshold causes the radio to detect weaker signals and defer more often, while a higher threshold causes it to ignore weaker signals and transmit more aggressively. In a high-density deployment (such as an office or campus environment with many nearby APs), radios may defer too frequently due to weak signals from neighboring cells. By adjusting the CCA threshold to a higher threshold value, you can reduce unnecessary deferrals, improve channel reuse, and increase overall throughput while maintaining acceptable collision levels.

**To configure CCA values on a FortiAP profile:**

**1.** From a FortiAP profile, configure the `cca-threshold` values and then assign the profile to a managed FortiAP.

```
config wireless-controller wtp-profile
  edit <profile_name>
    config <radio>
      set cca-threshold <integer>
    end
  next
end
```

<!-- page 363 -->
| `cca-threshold` | Configure Clear Channel Assessment (CCA) threshold in dBm (-94 to -11, default = `0` for unconfigured). |
|---|---|

A lower (more negative) CCA threshold makes the radio more sensitive to neighboring signals and reduces collisions, but also causes more deferrals and lower throughput. You can tune the CCA threshold to a lower value in a relatively lower-density environment. A higher (less negative) threshold reduces deferrals and increases throughput, but raises the risk of packet collisions and hidden-node interference. You can tune the CCA threshold to a higher value in a relatively high-density environment. Setting the CCA threshold to the default value of `0` means it is un-configured and the FortiAP will use the predefined value in the Wi-Fi driver.

**To override CCA values on a specific FortiAP:**

You can also override the CCA threshold on an individual AP.

```
config wireless-controller wtp
  edit <wtp_name>
    config <radio>
      set override-cca-threshold [enable | disable]
      set cca-threshold <integer>
    end
  next
end
```

| `override-cca-threshold` | Enable/disable overriding the WTP profile CCA threshold settings (default = `disable`). |
|---|---|
| `cca-threshold` | When `override-cca-threshold` is enabled, configure a Clear Channel Assessment (CCA) threshold in dBm (-94 to -11, default = `0` for unconfigured). |

**To verify CCA values have been applied:**

**1.** From the FortiGate, verify that the CCA values have been assigned to a profile using the following diagnostic command:

```
FGVM08TM25003066 (Interim)# diagnose wireless-controller wlac -c wtp
```

**2.** From the FortiAP, verify that the CCA values have been assigned to each radio using the following diagnostic command:

```
FortiAP-431F # cw_diag -c radio-cfg
```

<!-- page 364 -->
