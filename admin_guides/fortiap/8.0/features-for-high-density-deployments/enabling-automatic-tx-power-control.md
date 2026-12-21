---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Features for high-density deployments"
title: "Enabling automatic TX power control"
pages: [353, 354]
---

# Enabling automatic TX power control

<!-- page 353 -->

In high-density deployments, multiple APs are used, with each one servicing an area known as a "cell". It's important to ensure that adjacent cells do not use the same channel, as that can create undesirable co-channel interference, which can be addressed by DARRP (see Understanding Distributed Automatic Radio Resource Provisioning on page 176). However, even when adjacent cells use different channels, it's still important to optimize the amount of cell overlap to improve roaming outcomes for clients. If there is too much cell overlap, clients will often roam too frequently and may take too long to make a roaming decision, resulting in disassociations. Conversely, if there's too little cell overlap, clients can also experience disassociations when roaming due to dead-zones between cells. Adjusting Tx power is the primary means for optimizing cell size, but manual adjustments are tedious, error-prone, and too slow to adjust to dynamic environmental changes. Therefore, Fortinet recommends enabling automatic Tx power control, which can be set from the FortiAP profile, to dynamically optimize cell size.

Automatic TX power adjusts signal strength based on background scan reports from neighboring APs managed by the access controller within RF range. Every 30 seconds, the AC checks for other neighboring APs with Auto Tx power control enabled. If none are found, the radio TX power is set to the value configured for `auto-power-high`.

If the AC detects another AP, it finds the strongest signal reported for this radio by other APs and checks the following:

- If the strongest signal is higher than -70dBm, it *reduces* that radio's TX power by the difference between the strongest signal and the `auto-power-target` value (default of -70dBm) or until it hits the configured value in `auto-power-low`.

- If the strongest signal is lower than -70dBm, it *increases* that radio's TX power by the difference between the strongest signal and the `auto-power-target` value (default of -70dBm) or until it hits the configured value in `auto-txpower-high`.

The signal strength selection and adjustment is based on the background scan reports from other FortiAPs, not the working channel.

<!-- page 354 -->

**To configure automatic TX power control - GUI**

**1.** Go to *WiFi and Switch Controller > FortiAP Profiles* and edit the profile for your AP model. **2.** For each radio, set *Transmit power mode* to *Auto* and set the minimum and maximum range for *Transmit* *power* levels. The default range of 10 to 17 dBm is recommended.

**To configure automatic TX power control - CLI**

**1.** From the FortiAP profile, enable `auto-power-level` and set the minimum, maximum, and target level.

```
config wireless-controller wtp-profile
  edit FAP231F-AutoTX
    config radio-1
      set auto-power-level enable
      set auto-power-high 17
      set auto-power-low 10
      set auto-power-target "-70"
    end
  next
end
```

| **CLI options** | **Description** |
|---|---|
| `auto-power-level` | Enable/disable automatic power-level adjustment to prevent co-channel interference (default = disable). |
| `auto-power-high` | The upper bound of automatic transmit power adjustment in dBm. The actual range of transmit power depends on the AP platform type (default = 17). |
| `auto-power-low` | The lower bound of automatic transmit power adjustment in dBm. The actual range of transmit power depends on the AP platform type (default = 10). |
| `auto-power-target` | The target threshold for received signal strength in dBm (-95 to -20, default = -70). |
