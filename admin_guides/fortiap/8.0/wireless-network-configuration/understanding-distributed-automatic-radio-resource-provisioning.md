---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Wireless network configuration"
title: "Understanding Distributed Automatic Radio Resource Provisioning"
pages: [176, 187]
---

# Understanding Distributed Automatic Radio Resource Provisioning

<!-- page 176 -->

To prevent interference between APs, the FortiOS WiFi Controller features Distributed Automatic Radio Resource Provisioning (DARRP). Through DARRP, each FortiAP unit autonomously and periodically determines the channel that is best suited for wireless communications. FortiAP units select their channel so that they do not interfere with each other in large-scale deployments where multiple access points have overlapping radio ranges. Channel selection is optimized by monitoring neighboring AP channels and by performing periodic background scans to collect signal strength.

DARRP has two phases:

- **Channel Planing Phase** o Sub-phase 1 (Channel Selection): Find channels to be excluded from consideration. o Sub-phase 2 (Channel Scoring): If all channels are excluded during sub-phase 1, select a channel to use based on an assigned channel score.

- **Channel Quality Monitoring Phase**: The AP monitors the channel quality using `monitor-period` to check for TX and RX retries and errors. If the threshold is crossed, the AP changes channels as needed.

The following table summarizes each step DARRP takes to select the right channel for the FortiAP:

| **Phase** | **Runs on** | **Purpose** | **Trigger** |
|---|---|---|---|
| Channel Selection (Part of Channel Planning) | FortiAP | Define channels to be excluded from AP selection based on pre-defined thresholds. | Radio Activation or DARRP Optimize Schedules |
| Channel Scoring (Part of Channel Planning) | Wireless Controller | Calculates the channel score and selects the channel with the lowest score to be configured on the AP. | When all channels are excluded from Channel Selection. |
| Channel Quality Monitoring | FortiAP | Ensures the selected channel continues to perform well during AP's operation and react to performance issues. | When Tx Retries or Rx Errors surpass defined thresholds. |

## Channel Planning

### Sub-phase 1

The AP first identifies channels with AP scanning and spectral scanning. The AP then excludes channels that exceed the following configured threshold values in the DARRP profile:

- `threshold-ap 250`

- `threshold-noise-floor "-85"`

- `threshold-channel-load 60`

- `threshold-spectral-rssi "-65"`

<!-- page 177 -->

DARRP will also exclude the DFS channel and weather channel if they are disabled.

After excluding channels, channels are selected based on the following criteria:

- If only one channel remains, that channel is selected.

- If multiple channels remain, the channel with the lowest score is selected.

- If multiple channels share the same lowest score, one of them is selected at random.

- If no channels remain after exclusion, Sub-Phase 2 is executed.

### Sub-phase 2

If all channels are excluded after sub-phase 1, the AP Controller calculates a channel score and selects the channel with the lowest score. If two or more channels have same lowest score, one of them is selected randomly. The channel score is based on a combination of the following factors:

```
channel_score = weight-managed-ap * rssi_score_managed_ap +
                weight-rogue-ap * rssi_score_rogue_ap +
                weight-noise-floor * noise_floor +
                weight-channel-load * channel load +
                weight-spectral-rssi * spectral RSSI +
```

## Channel Quality Monitoring

Once a channel is picked, the AP performance on that channel is periodically monitored by the AP and switched if required. If a channel switch occurs, the AP reports the new channel to the controller.

Channel quality is calculated with the following:

If (`current tx-retries` > `threshold-tx-retries`) or (`current rx-errors` > `threshold-rx-errors`), then the AP will select a new channel to use. This is similar to how channels are selected in Channel Planning sub-phase 2.

The `current tx-retries` and `current rx-errors` is averaged over the configured time under `monitor-period`.

## Configuring Distributed Automatic Radio Resource Provisioning

The DARRP feature is disabled by default and must be enabled from the FortiAP profile. Once it is enabled, you can either select one of two pre-configured default DARRP profile for high or medium density environments, or customize your own DARRP profile.

Channels are selected based on parameters including total RSSI, Noise Floor, Channel Load, Spectral RSSI, and more. Each of those parameters are multiplied by a weight value assigned by the DARRP profiles. You can use DARRP profiles to adjust the weights of each individual parameter based on the priority and importance of the parameter.

<!-- page 178 -->

**To enable DARRP in a FortiAP Profile - GUI**

**1.** Go to *WiFi and Switch Controller > FortiAP Profiles* and select the profile you want to enable DARRP on. **2.** Under the radio you want to run DARRP on, enable *Radio resource provision*. The `arrp-default-high-density` DARRP profile will be automatically applied. If you want to use a different profile, you must set it from the CLI. **3.** When you are finished, click *OK*.

**To enable DARRP in a FortiAP Profile - CLI**

**1.** To enable DARRP, edit the FortiAP profile and set `darrp` to `enable` under each radio.

```
config wireless-controller wtp-profile
  edit "FAP433F-DARRP"
    config radio-1
      set band 802.11ax,n,g-only
      set darrp enable
      set arrp-profile "arrp-default-high-density"
    config radio-2
      set band 802.11ax-5G
      set channel-bonding 40MHz
      set darrp enable
      set arrp-profile "arrp-default-high-density"
    end
  next
end
```

The `arrp-default-high-density` profile will then be automatically applied. You can change the profile to `arrp-default-medium-density` or configure a custom DARRP profile (see Customize a DARRP profile on page 181).

When `channel-bonding` is set to 20MHz (default value), 40MHz, or larger, the DARRP algorithm will consider the channel bandwidth during channel selection.

### DARRP profiles

There are two DARRP profiles available by default that are configured to meet the estimated needs of a high or medium density environment:

- `arrp-default-high-density`

- `arrp-default-medium-density`

When you first enable DARRP under a radio, the DARRP profile is automatically set to `arrp-default-high-density`. You can change the profile to `arrp-default-medium-density` or configure a custom ARRP profile (see Customize a DARRP profile on page 181).

**To configure your DARRP profiles:**

**1.** The weight value for the parameters of the default DARRP profiles are pre-configured for high or medium density environments, but they can be also adjusted to fit your unique environment:

<!-- page 179 -->

```
config wireless-controller arrp-profile
  edit "arrp-default-high-density"
  next
  edit "arrp-default-medium-density"
    set threshold-noise-floor "-95"
    set threshold-channel-load 50
    set threshold-spectral-rssi "-75"
    set threshold-tx-retries 200
  next
end
```

| **Parameters** | **Description** |
|---|---|
| selection-period | Period in seconds to measure average channel load, noise floor, spectral RSSI (default = 3600). The AP Controller uses historical data in `selection-period` to calculate scores based on channel load, noise floor, and spectral RSSI values. |
| monitor-period | Period in seconds to measure average transmit retries and receive errors (default = 300) |
| weight-managed- ap | Weight in DARRP channel score calculation for managed APs (0 - 200, default = 50). This is a configurable multiplier to determine how much influence the signal strength from other FortiAPs managed by the same controller has on the overall channel score. It helps to avoid channels with strong competing signals from other FortiAPs, which could lead to interference and degraded performance. |
| weight-rogue-ap | Weight in DARRP channel score calculation for rogue APs (0 - 200, default = 0). This is a configurable multiplier to determine how much influence the signal from rogue APs (unauthorized or external) have in the channel scoring. It helps to avoid channels with strong competing signals from other unknown/rogue APs, which could lead to interference and degraded performance. |
| weight-noise-floor | Weight in DARRP channel score calculation for noise floor (0 - 200, default = 40). This is a configurable multiplier to determine how much influence the RF noise detected in the ambient have in the channel scoring. It helps to avoid channels with excessive interference from other sources. |
| weight-channel- load | Weight in DARRP channel score calculation for channel load (0 - 200, default = 20). This is a configurable multiplier to determine how much influence the channel usage (load) impacts the score. It helps to avoid congested channels that could degrade performance. |
| weight-spectral- rssi | Weight in DARRP channel score calculation for spectral RSSI (0 - 200, default = 40). This is a configurable multiplier to determine how much influence non-Wi-Fi interference has on the channel scoring. Spectral RSSI measures broadband RF energy across the channel, including interference from non-Wi-Fi sources (for example, Bluetooth and microwaves). It helps to avoid channels with high ambient RF interference that may not be detected through standard AP scanning. |
| **Parameters** | **Description** |
| weight-weather- channel | Weight in DARRP channel score calculation for weather channel (0 - 200, default = 100). |
| weight-dfs-channel | Weight in DARRP channel score calculation for DFS channel (0 - 200, default = 50). |
| threshold-ap | Threshold to reject channel in DARRP channel selection phase 1 due to surrounding APs (0 - 500, default = 250). This parameter sets a limit for the Total RSSI value, a value higher than the limit makes the FortiAP exclude the channel. It helps determine whether a channel has excessive signal activity based on the combined signal strength of nearby managed and rogue APs. This ensures FortiAPs avoid channels with strong competing signals, which could lead to interference and degraded performance. |
| threshold-noise- floor | Threshold in dBm to reject channel in DARRP channel selection phase 1 due to noise floor (-95 to -20, default = -85). This parameter sets the maximum acceptable level of background RF noise (measured in dBm) for a channel to be considered usable during the Channel Planning Phase. This helps avoid channels with excessive interference from other sources. |
| threshold-channel- load | Threshold in percentage to reject channel in DARRP channel selection phase 1 due to channel load (0 - 100, default = 60). This parameter sets the maximum acceptable percentage of channel usage (for example, how busy the channel is) for it to be considered during the channel selection. This helps avoid congested channels that could degrade performance. |
| threshold-spectral- rssi | Threshold in dBm to reject channel in DARRP channel selection phase 1 due to spectral RSSI (-95 to -20, default = -65). This parameter sets the maximum acceptable level of spectral interference (measured in dBm) for a channel to be considered usable during the channel selection. Spectral RSSI measures broadband RF energy across the channel, including interference from non-Wi-Fi sources (for example, Bluetooth and microwaves). This helps avoid channels with high ambient RF interference that may not be detected through standard AP scanning. |
| threshold-tx-retries | Threshold in percentage for transmit retries to trigger channel reselection in DARRP monitor stage (0 - 1000, default = 300). Tx-Retries count how often the FortiAP has to retransmit a packet because the initial transmission failed. This is a sign of poor channel quality or interference. |
| threshold-rx-errors | Threshold in percentage for receive errors to trigger channel reselection in DARRP monitor stage (0 - 100, default = 50). This parameter represents a threshold value for Receive Errors. Rx-Errors measure how many packets were received incorrectly or corrupted by FortiAP. This can be due to interference, collisions, or poor signal quality. |
| include-weather- channel | Enable/disable use of weather channel in DARRP channel selection phase 1 (default = enable). |
| **Parameters** | **Description** |
|  | Weather channels are radar-sensitive 5 GHz frequencies used by systems like weather radar, which take priority over Wi-Fi. While enabling them expands available spectrum, it may cause unexpected channel changes due to radar detection. |
| include-dfs- channel | Enable/disable use of DFS channel in DARRP channel selection phase 1 (default = enable). DFS channels are radar-sensitive 5 GHz frequencies used by systems like airport and military radar, which take priority over Wi-Fi. While enabling them expands available spectrum, it may cause unexpected channel changes due to radar detection. |
| override-darrp- optimize | Enable to override setting darrp-optimize and darrp-optimize-schedules (default = disable). |

<!-- page 180 -->

<!-- page 181 -->

### Customize a DARRP profile

Instead of using the default DARRP profiles, you can create a customized DARRP profile and apply it to FortiAP. For example:

```
config wireless-controller arrp-profile
  edit "arrp-custom-example"
    set selection-period 1800
  next
end
config wireless-controller wtp-profile
  edit "FAP433F-DARRP"
    config radio-1
      set band 802.11ax,n,g-only
      set darrp enable
      set arrp-profile "arrp-default-high-density"
    end
    config radio-2
      set band 802.11ax-5G
      set channel-bonding 40MHz
      set darrp enable
      set arrp-profile "arrp-custom-example"
    end
  next
end
```

### Automatic DARRP Optimization for new FortiAP deployments

Once you enable DARRP on a FortiAP profile, the FortiOS wireless controller can automatically initiate a one-time DARRP optimization cycle for new FortiAP deployments that meet the following criteria.

- When a FortiGate-FortiAP network is first deployed and has DARRP enabled, the FortiOS wireless controller monitors the number of online FortiAPs. When at least 90% of the FortiAPs have been online for 30 minutes, the controller automatically initiates DARRP to optimize the operating channels.

- When a new FortiAP with DARRP enabled is later added to the network, the FortiOS wireless controller automatically runs DARRP after that FortiAP has been online for 30 minutes.

<!-- page 182 -->

Once the automatic DARRP is completed, the FortiGate will continue to run DARRP according to the configured DARRP schedule.

### DARRP timing and scheduling

DARRP optimization is repeatedly run at an interval defined by the `darrp-optimize` setting. The date and time at which DARRP optimization is run is scheduled according to the `darrp-optimize-schedules` setting.

| `darrp-optimize` | Set the time interval in seconds for running Distributed Automatic Radio Resource Provisioning within your configured DARRP schedule (`darrp-optimize-` `schedules`). If the time interval exceeds the time window in the firewall schedule, DARRP optimization will only run once within the scheduled time slot. The default value is 86400 seconds (24 hours). |
|---|---|
| `darrp-optimize-` `schedules <name>` | Select the firewall schedules for when to run DARRP. DARRP will run at intervals defined in `darrp-optimize` within the schedules. Separate multiple schedule names with a space. The default schedule is `default-darrp-optimize`. |

By default, DARRP profiles use the same settings per VDOM, as shown in the following:

```
config firewall schedule recurring
    edit "default-darrp-optimize"
        set start 01:00
        set end 01:30
        set day sunday monday tuesday wednesday thursday friday saturday
    next
end
config wireless-controller setting
    set darrp-optimize 86400
    set darrp-optimize-schedules "default-darrp-optimize"
end
```

During DARRP optimization, the FortiGate may change the operating channels of managed FortiAP units and cause connected Wi-Fi clients to experience intermittent service disruption. Therefore, we do not recommend running DARRP optimization too frequently to avoid disrupting clients with unnecessary channel changes. The default value of `darrp-optimize` is 86400 seconds (24 hours), which means DARRP optimization is run only once per day.

Additionally, we recommend scheduling DARRP optimization to avoid peak periods of heavy wireless traffic. The default schedule, `default-darrp-optimize`, runs DARRP optimization during a low-traffic period of 1:00am to 1:30am every day.

**DARRP scheduling example:**

The following example shows how to configure a DARRP profile to use a custom `darrp-optimize` and `darrp-optimize-schedules`:

```
config firewall schedule recurring
    edit "darrp-optimize1"
        set start 07:00
        set end 07:30
        set day monday tuesday wednesday thursday friday
    next
    edit "darrp-optimize2"
        set start 19:00
        set end 19:30
        set day monday tuesday wednesday thursday friday
    next
end
config wireless-controller arrp-profile
    edit "arrp-profile1"
        set override-darrp-optimize enable
        set darrp-optimize 43200
        set darrp-optimize-schedules "darrp-optimize1" "darrp-optimize2"
    next
end
```

<!-- page 183 -->
In this example, DARRP optimization runs twice a day at between 07:00-07:30 and 19:00-19:30. Since the configured time interval in `darrp-optimize` is 43200 (12 hours), DARRP optimization will only run once at 07:00 and 19:00.

## DARRP with FortiAIOps managed FortiGates

On FortiGates managed with FortiAIOps, you can use FortiAIOps powered DARRP channel selection instead of the locally run FortiGate DARRP. FortiAIOps collects radio and channel data from FortiGate using REST APIs, and recommend optimal channels to reduce interference.

For more information about FortiAIOps, refer to the FortiAIOps documentation.

DARRP with FortiAIOps can be configured under `radio configurations` in the WTP profile:

```
config wireless-controller wtp-
profile
  edit <name>
    config radio-1
      set ai-darrp-support [enable | disable]
    next
  next
end
```

<!-- page 184 -->
| `ai-darrp-support` | Enable/disable support for FortiAIOps REST API calls for DARRP data (default = disabled). |
|---|---|

The `ai-darrp-support` command can be combined with the old `darrp` command to trigger the following behaviors:

| `darrp` | `ai-darrp-` `support` | **Description** |
|---|---|---|
| disable | disable | The FortiGate local DARRP is disabled and FortiAIOps DARRP is disabled. |
| enable | disable | The FortiGate local DARRP is enabled and FortiAIOps DARRP is disabled. |
| disable | enable | The FortiGate local DARRP is disabled and FortiAIOps can only collect data through GET REST-APIs. |
| enable | enable | The FortiGate lets the remote FortiAIOps run the DARRP algorithm instead of running it locally. FortiAIOps can collect data through GET REST-APIs and trigger FortiAP channel changes using POST REST-APIs. |

**To configure FortiAIOps DARRP on a FortiAP profile:**

**1.** Enable `ai-darrp-support` in the radio configuration of a FortiAP profile:

```
config wireless-controller wtp-profile
  edit "FAP231G-default"
    config radio-1
      set band 802.11g 802.11n-2G 802.11ax-2G
      set ai-darrp-support enable
      set darrp enable
      set arrp-profile "arrp-default"
      end
    config radio-2
      set band 802.11a 802.11n-5G 802.11ac-5G 802.11ax-5G
      set channel-bonding 40MHz
      set ai-darrp-support enable
      set darrp enable
      set arrp-profile "arrp-default"
      end
    config radio-3
      set band 802.11ax-6G
      set channel-bonding 160MHz
      set ai-darrp-support enable
      set darrp enable
      set arrp-profile "arrp-default"
      end
  next
end
```

**2.** Once enabled, FortiAPOps collects radio and channel information from the FortiGate through a GET REST-API. Example API response from all APs on all radios:

`https://172.18.56.47/api/v2/monitor/wifi/darrp?val=3`

<!-- page 185 -->

```
{"http_method":"GET","results":
[{"wtp_id":"FP231GTF24061397","radio_id":1,"bw":"20","base_
mac":"04:01:a1:18:b3:80","index":0,"chan_cnt":3,"vfid":0,"band":"2.4G","new_chan":6,"opr_
chan":6,"age":19608,"darrp":true,"ai_support":true,"channel":
[{"chan":1,"chan_allow":1,"rssi_score_w":0,"rssi_score_o":0,"rssi_score_bcn_w":0,"rssi_score_
bcn_o":0,"rssi_norm":0,"nf":0,"chan_load":100,"spectral_rssi":0,"is_weather":0,"is_
dfs":0,"chan_score":2000,"flag0":0,"flag1":16},
{"wtp_id":"FP241KTF25005382","radio_id":1,"bw":"20","base_
mac":"b4:b2:e9:53:d8:50","index":1,"chan_cnt":3,"vfid":0,"band":"2.4G","new_chan":1,"opr_
chan":1,"age":402,"darrp":true,"ai_support":true,"channel":
[{"chan":1,"chan_allow":1,"rssi_score_w":0,"rssi_score_o":289,"rssi_score_bcn_w":0,"rssi_
score_bcn_o":4,"rssi_norm":72,"nf":9,"chan_load":58,"spectral_rssi":32,"is_weather":0,"is_
dfs":0,"chan_score":3520,"flag0":0,"flag1":40},
……
}],"vdom":"root","path":"wifi","name":"darrp","status":"success","serial":"FGVM08TM25003066","
version":"v7.6.5","build":3619}
```

**3.** FortiAIOps then adjusts the DARRP algorithm according to the collected data. In then sends the recommended channels to the FortiGate through a POST REST-API. Example POST API to a FortiGate:

`https://172.18.56.47/api/v2/monitor/wifi/darrp/apply-value`

```
{
    "radio_entry": [
        {
            "wtp_id": "FP231GTF24061397",
            "radio_id": 1,
            "chan": 6
        },
        {
            "wtp_id": "FP231GTF24061397",
            "radio_id": 2,
            "chan": 44
        },
        {
            "wtp_id": "FP231GTF24061397",
            "radio_id": 3,
            "chan": 121
        }
    ]
}
```

**4.** The FortiGate receives the recommended channels from FortiAIOps and applies the configurations to the FortiAP.

```
# diagnose wireless-controller wlac -c wtp FP231GTF24061397
WTP vd
                     : root, 0-FP231GTF24061397
                                                  MP00
    admin
                     : enable
    wtp-profile
                     : cfg(FAP231G-default) override(disabled) oper(FAP231G-default)
    active sw ver
                     : FP231G-v7.6.2-build0972
    local IP addr
                     : 10.20.20.2
    connection state : Connected (0-10.20.20.2:5246)
   …
  Radio 1
                     : AP
    …
    oper chan
                     : 6 (AI 6)
    …
  Radio 2
                     : AP
    …
    oper chan
                     : 44 (AI 44)
 Radio 3
                    : AP
    …
    oper chan
                     : 121 (AI 121)
```

<!-- page 186 -->
**5.** The channel changes triggered by FortiAIOps are logged in the FortiGate wireless event logs.

```
1: date=2025-10-03 time=14:04:06 eventtime=1759525446461433323 tz="-0700" logid="0104043727"
type="event" subtype="wireless" level="notice" vd="root" logdesc="Physical AP radio DARRP
channel change from AI" sn="FP231GTF24061397" ap="FP231GTF24061397" ip=10.20.20.2 radioid=3
ssid="N/A" trafficmode="N/A" channel=121 radioband="802.11ax (6G)" bandwidth="160MHz"
configcountry="US " opercountry="US" cfgtxpower=30 opertxpower=20 slctdrmamode="ap"
operdrmamode="ap" action="ai-darrp-channel" msg="AP FP231GTF24061397 radio 3 channel 189 ==>
121 from AI DARRP."
2: date=2025-10-03 time=14:04:06 eventtime=1759525446461321551 tz="-0700" logid="0104043727"
type="event" subtype="wireless" level="notice" vd="root" logdesc="Physical AP radio DARRP
channel change from AI" sn="FP231GTF24061397" ap="FP231GTF24061397" ip=10.20.20.2 radioid=2
ssid="N/A" trafficmode="N/A" channel=44 radioband="802.11ax (5G)" bandwidth="40MHz"
configcountry="US " opercountry="US " cfgtxpower=17 opertxpower=28 slctdrmamode="ap"
operdrmamode="ap" action="ai-darrp-channel" msg="AP FP231GTF24061397 radio 2 channel 157 ==>
44 from AI DARRP."
3: date=2025-10-03 time=14:04:06 eventtime=1759525446461187958 tz="-0700" logid="0104043727"
type="event" subtype="wireless" level="notice" vd="root" logdesc="Physical AP radio DARRP
channel change from AI" sn="FP231GTF24061397" ap="FP231GTF24061397" ip=10.20.20.2 radioid=1
ssid="N/A" trafficmode="N/A" channel=6 radioband="802.11ax,n,g-only (2G)" bandwidth="20MHz"
configcountry="US " opercountry="US " cfgtxpower=27 opertxpower=26 slctdrmamode="ap"
operdrmamode="ap" action="ai-darrp-channel" msg="AP FP231GTF24061397 radio 1 channel 1 ==> 6
from AI DARRP."
```

<!-- page 187 -->
