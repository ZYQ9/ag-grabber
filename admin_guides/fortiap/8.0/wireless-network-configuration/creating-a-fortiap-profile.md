---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Wireless network configuration"
title: "Creating a FortiAP profile"
pages: [41, 51]
---

# Creating a FortiAP profile

<!-- page 41 -->

A FortiAP profile defines radio settings for a particular platform (FortiAP model). The profile also selects which SSIDs (virtual APs) the APs will carry. Depending on the model, FortiAP units contain two or more radio transceivers, making it possible to provide 2.4 GHz 802.11b/g/n/ax, 5 GHz 802.11a/n/ac/ax/be, or 6 GHz 802.11ax/be service from the same access point. The radios can also be used for monitoring accepted or rogue APs through the Rogue AP detection feature.

You can modify existing FortiAP profiles or create new ones of your own.

**To configure a FortiAP profile - GUI:**

**1.** Go to *WiFi and Switch Controller > FortiAP Profiles* and select *Create New*. **2.** Enter a *Name* for the FortiAP Profile. **3.** Configure the following options:

| **Platform** | Select the FortiWiFi or FortiAP model to which this profile applies. If you selected a WiFi 6E capable model, select a *Platform mode*: • *Single 5G* - Only one radio operates on the 5GHz 802.11ax/ac/n/a band. • *Dual 5G* - Two radios operate on the 5GHz 802.11ax/ac/n/a band and dedicated scanning is always disabled. |
|---|---|

<!-- page 42 -->

| **Dedicated scan** | For select FortiAP models, the AP supports two radios while a third radio performs dedicated scans at all times. However, due to wireless chipset limitations on the third radio, some of the data packets cannot be scanned, which may impact the detection capabilities for FortiPresence and other related solutions. You can disable dedicated scanning which then allows background scanning using the WIDS profile to be enabled on Radios 1 and 2. |
|---|---|
| **Indoor/Outdoor** | Select where the FortiAP is being installed. You can override the default designation of the FortiAP to change the available channels based on your region. |
| **Country/Region** | Select the country or region to apply the Country Code for where the FortiAP will be used. The maximum allowed transmitter power and permitted radio channels for WiFi networks depend on the region in which the network is located. |
| **Split Tunneling** **Subnets** | If split tunneling is used, enter a comma-separated list all of the destination IP address ranges that should *not* be routed through the FortiGate WiFi controller. |
| **AP login password** | Select if you want set a new AP login password or leave the password unchanged. |
| **Administrative access** | Select which types of administrative access you want to allow for the FortiAP: • HTTPS • SSH • SNMP |
| **Client load balancing** | Select a handoff type as needed (see Wireless client load balancing for high- density deployments on page 270). |
| **Auto-mesh setup root** | When enabled, the FortiAP automatically broadcasts the default mesh SSID that leaf FortiAPs can connect to for provisioning (see Configuring a meshed WiFi network with ZTP on page 308). |
| **802.1X authentication** | Enable if you want to configure the FortiAP to act as a 802.1x supplicant to authenticate against the server using EAP-FAST (PAC-less), EAP-TLS or EAP- PEAP (see Configuring 802.1X supplicant on LAN on page 161). |
| **UNII-4 5GHz band** **channels** | Only available on G-series models. Enable if you want to use UNII-4 5GHz band channels (see Configuring UNII-4 5GHz radio bands on page 47). |

**4.** For each radio, enter:

| **Mode** | Select the type of mode: • *Disabled* – The radio is disabled. • *Access Point* – The platform is an access point. • *Packet Sniffer* - The radio is set to capture wireless packets. See Wireless traffic packet sniffer on page 529. • *Dedicated Monitor* – The platform is a dedicated monitor. See Wireless |
|---|---|

<!-- page 43 -->

|  | network monitoring on page 381. |
|---|---|
| **WIDS profile** | Optionally, select a Wireless Intrusion Detection (WIDS) profile. See Wireless Intrusion Detection System on page 364. |
| **Radio resource** **provision** | Select to enable the distributed radio resource provisioning (DARRP) feature. This feature measures utilization and interference on the available channels and selects the clearest channel at each access point. The measurement can be repeated periodically to respond to changing conditions. SeeUnderstanding Distributed Automatic Radio Resource Provisioning on page 176. |
| **Band** | Select the wireless protocols that you want to support. The available choices depend on the radio's capabilities. Where multiple protocols are supported, the letter suffixes are combined: "802.11g/b" means 802.11g **and** 802.11b. Note that on two-radio units such as the FortiAP-221C it is not possible to put both radios on the same band. |
| **Channel width** | Select channel width for 802.11n/ac/ax/be on 5 and 6 GHz radios. |
| **Channel plan** | Select if you want to automatically configure a Channel plan or if want to select custom channels. • *Three Channels* – Automatically selects channel 1, 6, and 11. • *Four Channels* – Automatically selects channels 1, 4, 8, and 11. • *Custom* – Select custom channels. |
| **Channels** | Select the channel or channels to include. The available channels depend on which IEEE wireless protocol you selected in *Band*. By default, all available channels are enabled. For 5 and 6 GHz radios, clicking *Set Channels* loads a channel selector panel where you can select individual channels. • *Toggle DFS Channels* – Select DFS channels. • *Toggle Weather Radar Channels* – Select Weather Radar channels. The channel chart also shows channel availability for 40MHz or 80MHz channel-bonding. On 6 GHz radio with 802.11be on a 320MHz channel width, you can select a channel extension. |
| **Short guard** **interval** | Select to enable the short guard interval for 802.11ac or 802.11n on 5 GHz. |
| **Transmit power mode** | Select how you want to determine transmit power: • *Percent* – Transmit power is determined by multiplying set percentage with maximum available power determined by region and FortiAP device. • *dBm* – Transmit power is set using a dBm value. • *Auto* – Specify a range of dBm values and the power is set automatically. |
| **Transmit power** | Specify either the minimum and maximum Transmit power levels in dBm or as a percentage. |
| **SSIDs** | Select a traffic mode for SSIDs. • *Tunnel* – Available tunnel-mode SSIDs are automatically assigned to this |
|  | radio. • *Bridge* – Available bridge-mode SSIDs are automatically assigned to this radio. This option is not available for FortiWiFi local radio platforms. • *Manual* – Manually select which available SSIDs and SSID groups to assign to this radio. |
| **Monitor channel** **utilization** | Select to enable monitoring channel utilization. |

<!-- page 44 -->

Radio 2 and 3 settings are available for FortiAP models with multiple radios. **5.** In *Syslog profile*, enable if you want your FortiAPs to send logs to a syslog server (see Configuring a Syslog profile on page 172). **6.** Click *OK*.

**To configure a FortiAP profile - CLI:**

Some FortiAP profile configuration options are only available in the CLI. For a full list of available CLI options, refer to the FortiOS CLI Reference Guide.

This example configures a FortiAP-231G to carry all SSIDs on the 2.4 GHz Radio 1, and SSID "wpa3-transition" on the 5 GHz Radio 2 and 6 GHz Radio 3.

```
config wireless-controller wtp-profile
    edit "FAP231G-example"
        config radio-1
            set band 802.11g 802.11n-2G 802.11ax-2G
            set vap-all tunnel
        end
        config radio-2
            set band 802.11a 802.11n-5G 802.11ac-5G 802.11ax-5G
            set channel-bonding 40MHz
            set vap-all manual
            set vaps "wpa3-transition"
            set channel "52" "60"
        end
        config radio-3
            set band 802.11ax-6G
            set channel-bonding 160MHz
            set vap-all manual
            set vaps "wpa3-transition"
        end
    next
end
```

## Configuring Wi-Fi 7 FortiAP profile security

When creating a FortiAP profile to broadcast Wi-Fi 7, there are additional security options available for WPA3-SAE and OWE security modes.

<!-- page 45 -->

### WPA3-SAE secure FortiAP profile for Wi-Fi 7

WPA3-SAE security VAPs support enabling `akm24-only` and configuring `additional-akms`.

WAP3-SAE-Transition security VAPs only supports `additional-akms` as it allows backward compatibility and supports clients with mixed mode.

```
config wireless-controller vap
  edit <name>
    set security wpa3-sae
    set akm24-only {enable | disable}
    set additional-akms {akm6 | akm24}
  next
end
```

| `akm24-only` | WPA3 SAE using group-dependent hash only (default = disable). • *disable*: Disable WPA3 SAE using group-dependent hash only. • *enable*: Enable WPA3 SAE using group-dependent hash only. `akm24-only` is only supported for Wi-Fi7 clients and there is **no** backward compatibility. If you know all the clients are Wi-Fi7 capable, then the VAPs can be configured with `akm24-only` enabled. |
|---|---|
| `additional-akms` | Select between additional AKMs depending on client compatibility. • *akm6*: Use AKM suite employing PSK_SHA256. • *akm24*: Use AKM suite employing SAE_EXT. When `additional-akms` is enabled in the VAP, clients are given a choice to pick the highest akm they support. |

**To configure a WPA3-SAE secure FortiAP profile for Wi-Fi 7:**

This example configures a WiFi-7 capable FortiAP to broadcast "sae-trans-akm" and "sae-akm24" VAPs on Radios 2 and 3 respectively. Radio 3 also has a channel-bonding extension of 320MHz selected.

**1.** Create a WPA3-SAE security VAP with `akm24-only` enabled.

```
config wireless-controller vap
  edit "sae-akm24"
    set ssid "sae-akm24"
    set security wpa3-sae
    set pmf enable
    set beacon-protection enable
    set sae-h2e-only enable
    set akm24-only enable
    set local-bridging enable
    set schedule "always"
    set sae-password ENC
  next
end
```

**2.** Create a WPA3-SAE-Transition security VAP with `additional-akms` set to `akm24`.

<!-- page 46 -->

```
config wireless-controller vap
  edit "sae-trans-akm"
    set ssid "sae-trans-akm"
    set security wpa3-sae-transition
    set pmf optional
    set beacon-protection enable
    set additional-akms akm24
    set passphrase ENC
    set sae-h2e-only enable
    set local-bridging enable
    set schedule "always"
    set sae-password ENC
  next
end
```

**3.** Create a FortiAP profile for a FortiAP with Wi-Fi 7 enabled on the radio.

```
config wireless-controller wtp-profile
  edit "FAP441K-profile"
    config radio-2
      set band 802.11be-5G
      set channel-bonding 40MHz
      set vap-all manual
      set vaps "sae-trans-akm"
      set channel "44" "48"
    end
    config radio-3
      set band 802.11be-6G
      set channel-bonding 320MHz
      set channel-bonding-ext 320MHz-1
      set vap-all manual
      set vaps "sae-akm24"
      set channel "45" "49" "65" "69" "73" "77" "81" "85" "89" "93" "97" "101" "105" "109"
"113" "117" "121" "125"
    end
    config radio-4
      set mode monitor
    end
  next
end
```

| `channel-bonding-` `ext` | Channel bandwidth extension: 320 MHz-1 and 320 MHz-2 (default = 320 MHz-2). • *320MHz-1*: 320 MHz channel with channel center frequency numbered 31, 95, and 159. • *320MHz-2*: 320 MHz channel with channel center frequency numbered 63, 127, and 191. |
|---|---|

<!-- page 47 -->

### OWE secure FortiAP profile for Wi-Fi 7

OWE security profiles support pairwise GCMP-256 encryption. When configuring an OWE security VAP, you can select between AES-GCMP256 or GCMP256 encryption based on client compatibility.

```
config wireless-controller vap
    edit <ssid_name>
        set owe-gcmp-support {AES-GCMP256 | GCMP256}
    next
end
```

| `owe-gcmp-support` | Select a pairwise GCMP-256 encryption. • `AES-GCMP256`: Use AES and GCMP-256 encryption. • `GCMP-256`: Use GCMP-256 encryption. |
|---|---|

**To configure an OWE secure FortiAP profile for Wi-Fi 7:**

**1.** Create an OWE security VAP and set `owe-gcmp-support` to `GCMP-256`.

```
config wireless-controller vap
    edit "owe"
        set ssid "owe-GCMP-256"
        set security owe
        set pmf enable
        set owe-gcmp-support GCMP-256
        set schedule "always"
    next
end
```

**2.** Create a FortiAP profile with Wi-Fi 7 enabled on the radio and select the VAP you just configured.

```
config wireless-controller wtp-profile
  edit "FAP231K-profile"
    config radio-2
      set vap-all manual
      set vaps "owe"
    end
  next
end
```

Wi-Fi 7 capable clients that support GCMP-256 can connect to the SSID while older, non-compatible clients cannot.

## Configuring UNII-4 5GHz radio bands

FortiAP G-series models operating in Single 5G mode can make use of the UNII-4 frequency band. The 5.85 GHz-5.925 GHz channels of "169", "173", and "177" become available when configuring the 5GHz radio.

There are a few important points to note about UNII-4 band usage:

<!-- page 48 -->

**1.** UNII-4 5GHz channels are not available when operating in Dual 5G platform mode. **2.** Not all countries allow UNII-4 band usage. **3.** For APs operating in Single 5G platform mode, note the following behavior changes based on Dedicated scan:

- When Dedicated scan is enabled, UNII-4 5 GHz channels are available by default. Radio 3 does not work in AP mode and Radio 2 can utilize all UNII-4 5GHz channels.

- When Dedicated scan is disabled, you are given an option to enable or disable UNII-4 5GHz.

By default, FortiAP G-series models support UNII-4 5GHz channels when operating in Single 5G mode with Dedicated scan enabled; there is no need to configure anything. You can immediately select channels "169", "173", and "177" when configuring the 5GHz radio.

**To configure UNII-4 5GHz band channels when the FortiAP is running in Single 5G mode with Dedicated scan disabled - GUI:**

**1.** From the FortiGate GUI, navigate to *WiFi & Switch Controller > FortiAP Profiles*. **2.** Select if you want to create a new profile or edit an existing FAP-43xG profile. **3.** Set the *Platform mode* to *Single 5G.* **4.** Disable *Dedicated scan*. **5.** Enable *UNII-4 5GHz band channels*.

**6.** Go to Radio 2 and click *Set Channels* and select which channels you want to use. In the *Set Channels* window, you can see new channels "169", "173", and "177" under the UNII-4 category.

**Note:** Enabling UNII-4 5GHz band channels will cause the UNII-5 and UNII-6 Channels to be disabled on Radio 3.

<!-- page 49 -->

**To configure UNII-4 5GHz band channels when the FortiAP is running in Single 5G mode with Dedicated scan disabled - CLI:**

**1.** When `DDSCAN` is disabled, you can configure the new `set unii-4-5ghz-band` command in FAP-431G or FAP-433G wtp-profiles.

```
config wireless-controller wtp-profile
  edit FAP_G
    config platform
      set
           431G
    end
    set unii-4-5ghz-band ?
      enable
                 Enable UNII-4 5Ghz band channels.
      disable
                 Disable UNII-4 5Ghz band channels.
```

**2.** When you select enable, the following notification shows:

```
set unii-4-5ghz-band enable
  Enabling UNII-4 will reset radio-3 channel lists, UNII-5 and UNII-6 channels will be
unavailable
  Do you want to continue? (y/n)
```

**3.** Enter `y` to continue. The UNII-4 5Ghz channels become available under `radio-2`.

```
config  radio-2
  set channel
  *wireless_channel
                       <36,40,44,48,149,153,157,161,165,169,173,177>
```

**Note:** Enabling UNII-4 5GHz band channels will cause the UNII-5 and UNII-6 Channels to be disabled on radio-3.

<!-- page 50 -->

## Configuring Zero-Wait DFS

Zero-Wait DFS is available on the following:

- FAP-U platforms.

- QCA-based FAP-F, G, and K models equipped with 4x4 or 8x8 MIMO radios running FortiAP 7.6.3 or later.

Under standard Dynamic Frequency Selection (DFS) behavior, when a radar is detected on a DFS channel, the AP has to stop transmission and perform a 60-second Channel Availability Check (CAC) on the new channel before resuming service. This can lead to client disconnections and service downtime.

Zero-Wait DFS minimizes downtime during DFS events by enabling the AP to switch channels immediately after radar detection without waiting for the 60-second CAC. When Zero-Wait DFS is enabled, the AP scans DFS channels in one of two modes:

- **RCAC mode – FCC/MKK:** The AP selects and pre-scans a backup channel. Once a radar is detected on the operating channel, the AP radio moves to backup channel and starts service right away, skipping CAC.

- **Pre-CAC mode – ETSI:** The AP scans all the DFS-configured channels one by one in the background, looking for CACs and clearing them in advance. Once a radar is detected on the operating channel, the AP radio moves to a new channel. The AP checks the CAC status of the new channel, and if it is already cleared, it starts service right away, skipping CAC.

**To configure Zero-Wait DFS on a FortiAP:**

**1.** Create a FortiAP profile with `zero-wait-dfs` enabled under a 5GHz radio.

```
config wireless-controller wtp-profile
  edit FAP431F-default-ZwDFS
    config platform
      set type 431F
    end
    config radio-2
      set zero-wait-dfs enable
    end
  next
end
```

**2.** Apply the FortiAP profile to a FortiAP.

```
config wireless-controller wtp
  edit FP431FTF23021146
    set wtp-profile FAP431F-default-ZwDFS
  next
end
```

<!-- page 51 -->
**To verify that Zero-Wait DFS is applied:**

**1.** From the FortiGate, enter the following diagnose command:

```
# diagnose wireless-controller wlac -c wtp FP431FTF23021146 | grep zero
    zero wait dfs
                     : enabled
```

**2.** From the FortiAP, enter the following diagnose command:

```
# cw_diag -c zwdfs
    Radio-1 : zwdfs(rCAC)=Enable , DFS-Domain=1, rcac_freq=5620(124)
```
