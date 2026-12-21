---
product: "FortiAP"
version: "7.6.8"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/2eef3613-d7cf-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-7.6.8-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/7.6.8/fortiwifi-and-fortiap-configuration-guide"
chapter: "Features for high-density deployments"
title: "Enabling Dynamic Radio Mode Assignment (DRMA)"
pages: [337, 339]
---

# Enabling Dynamic Radio Mode Assignment (DRMA)

<!-- page 337 -->

In deployments with a high AP density, there can be redundant coverage and strong radio interference. Dynamic Radio Mode Assignment (DRMA) enables FortiAP devices to periodically calculate the Network Coverage Factor (NCF) based on neighboring AP interference and dynamically switch the radio mode between AP and monitor as needed.

When DRMA is enabled, FortiAP scans for neighboring APs within the same SSID using either background or foreground scanning (if there is a dedicated scanning radio), and reports the results to the FortiGate. The FortiGate calculates the NCF value based on overlapping radio coverage from the top four neighboring FortiAPs whose RSSI is greater than -65dBm. If there are fewer than four APs, DRMA will not take effect. The stronger the RSSI value of neighboring APs, the higher the NCF value is assigned to that FortiAP. If the NCF value is greater than the configured sensitivity threshold, then the radio is determined to be redundant and the FortiGate switches the radio from AP mode to monitor mode.

In high density scenarios, Fortinet recommends setting the DRMA sensitivity to high.

<!-- page 338 -->

**To configure DRMA in a FortiAP profile:**

```
config wireless-controller wtp-profile
  edit <profile>
    config <radio>
      set drma enable
      set drma-sensitivity {low | medium | high}
    end
  next
end
```

| `drma` | Enable/Disable dynamic radio mode assignment (default = disable). |
|---|---|
| `drma-sensitivity` | Set the percentage Network coverage factor (NCF) required to consider a radio as redundant (default = low). • `low:` Consider a radio as redundant when its NCF is 100% (default). • `medium`: Consider a radio as redundant when its NCF is higher than 95%. • `high`: Consider a radio as redundant when its NCF is higher than 90%. |

**To manually configure DRMA in a specific AP:**

You can manually configure DRMA on individual APs in scenarios where you only want to manage the radio mode on a specific AP instead of all the APs in that FortiAP profile. For example, you can set a specific AP located in a critical area to always operate in AP mode and not be switched to monitor mode.

```
config wireless-controller wtp
  edit <id>
    config <radio>
      set drma-manual-mode {ap | monitor | ncf | ncf-peek}
    end
  next
end
```

| `drma-manual-mode` | Manually set the radio mode to be used during DRMA calculations (default = ncf). • `ap`: Set the radio to AP mode. DRMA no longer uses this AP when it calculates the NCF score. • `monitor`: Set the radio to monitor mode. DRMA no longer uses this AP when it calculates the NCF score. • `ncf`: Select and set the radio mode based on the NCF score (default). • `ncf-peek`: Select the radio mode based on the NCF score, but do not apply it. |
|---|---|

**To configure the DRMA interval:**

The DRMA calculation begins when it is enabled in the FortiAP profile. You can control the interval between calculations.

```
config wireless-controller timers
  set drma-interval <integer>
end
```

<!-- page 339 -->
| `drma-interval` | Dynamic radio mode assignment (DRMA) schedule interval, in minutes (1 - 1440, default = 60). |
|---|---|

**Diagnostic commands:**

| `diagnose wireless-` `controller wlac -c wtp-` `drma-eval` | Manually starts the DRMA evaluation. |
|---|---|
| `diagnose wireless-` `controller wlac -c wtp-` `drma-radio` | Displays the DRMA calculation results. It shows the NCF score and which mode the radio is set to. |
