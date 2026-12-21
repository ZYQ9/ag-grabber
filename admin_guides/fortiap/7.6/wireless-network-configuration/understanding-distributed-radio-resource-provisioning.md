---
product: "FortiAP"
version: "7.6.8"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/2eef3613-d7cf-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-7.6.8-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/7.6.8/fortiwifi-and-fortiap-configuration-guide"
chapter: "Wireless network configuration"
title: "Understanding Distributed Radio Resource Provisioning"
pages: [164, 173]
---

# Understanding Distributed Radio Resource Provisioning

<!-- page 164 -->

To prevent interference between APs, the FortiOS WiFi Controller features Distributed Automatic Radio Resource Provisioning (DARRP). Through DARRP, each FortiAP unit autonomously and periodically determines the channel that is best suited for wireless communications. FortiAP units select their channel so that they do not interfere with each other in large-scale deployments where multiple access points have overlapping radio ranges. Channel selection is optimized by monitoring neighboring AP channels and by performing periodic background scans to collect signal strength.

DARRP has two phases:

<!-- page 165 -->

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

The AP first identifies channels with AP scanning and spectral scanning. The AP then excludes channels that exceed the following configured threshold values:

- `threshold-ap 250`

- `threshold-noise-floor "-85"`

- `threshold-channel-load 60`

- `threshold-spectral-rssi "-65"`

DARRP will also exclude the DFS channel and weather channel if they are disabled.

After excluding channels, channels are selected based on the following criteria:

- If only one channel remains, that channel is selected.

- If multiple channels remain, the channel with the lowest score is selected.

- If multiple channels share the same lowest score, one of them is selected at random.

- If no channels remain after exclusion, Sub-Phase 2 is executed.

### Sub-phase 2

If all channels are excluded after sub-phase 1, the AP Controller calculates a channel score and selects the channel with the lowest score. If two or more channels have same lowest score, one of them is selected

<!-- page 166 -->

randomly. The channel score is based on a combination of the following factors:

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

## Configuring Distributed Radio Resource Provisioning

Channels are selected based on parameters including total RSSI, Noise Floor, Channel Load, Spectral RSSI, and more. Each of those parameters are multiplied by a weight value assigned by default under the `arrp-profile`. You can adjust the weights of each individual parameter based on the priority and importance of the parameter.

Once you enable DARRP under a radio, the default `arrp-profile` takes effect. You can create multiple ARRP profiles and apply them to radios under FortiAP profiles.

**To configure ARRP profiles - CLI:**

```
config wireless-controller arrp-profile
  edit "arrp-default"
    set comment ''
    set selection-period 3600
    set monitor-period 300
    set weight-managed-ap 50
    set weight-rogue-ap 10
    set weight-noise-floor 40
    set weight-channel-load 20
    set weight-spectral-rssi 40
    set weight-weather-channel 0
    set weight-dfs-channel 0
    set threshold-ap 250
    set threshold-noise-floor "-85"
    set threshold-channel-load 60
    set threshold-spectral-rssi "-65"
    set threshold-tx-retries 300
    set threshold-rx-errors 50
    set include-weather-channel enable
    set include-dfs-channel enable
    set override-darrp-optimize disable
  next
end
```

<!-- page 167 -->
The AP Controller uses historical data in `selection-period` to calculate scores based on channel load, noise floor, and spectral RSSI values.

**Parameter definitions**

| selection-period | Period in seconds to measure average channel load, noise floor, spectral RSSI (default = 3600). |
|---|---|
| monitor-period | Period in seconds to measure average transmit retries and receive errors (default = 300) |
| weight-managed- ap | Weight in DARRP channel score calculation for managed APs (0 - 2000, default = 50). |
| weight-rogue-ap | Weight in DARRP channel score calculation for rogue APs (0 - 2000, default = 10). |
| weight-noise-floor | Weight in DARRP channel score calculation for noise floor (0 - 2000, default = 40). |
| weight-channel- load | Weight in DARRP channel score calculation for channel load (0 - 2000, default = 20). |
| weight-spectral- rssi | Weight in DARRP channel score calculation for spectral RSSI (0 - 2000, default = 40). |
| weight-weather- channel | Weight in DARRP channel score calculation for weather channel (0 - 2000, default = 0). |
| weight-dfs-channel | Weight in DARRP channel score calculation for DFS channel (0 - 2000, default = 0). |
| threshold-ap | Threshold to reject channel in DARRP channel selection phase 1 due to surrounding APs (0 - 500, default = 250). |
| threshold-noise- floor | Threshold in dBm to reject channel in DARRP channel selection phase 1 due to noise floor (-95 to -20, default = -85). |
| threshold-channel- load | Threshold in percentage to reject channel in DARRP channel selection phase 1 due to channel load (0 - 100, default = 60). |
| threshold-spectral- rssi | Threshold in dBm to reject channel in DARRP channel selection phase 1 due to spectral RSSI (-95 to -20, default = -65). |
| threshold-tx-retries | Threshold in percentage for transmit retries to trigger channel reselection in DARRP monitor stage (0 - 1000, default = 300). |
| threshold-rx-errors | Threshold in percentage for receive errors to trigger channel reselection in DARRP monitor stage (0 - 100, default = 50) |
| include-weather- channel | Enable/disable use of weather channel in DARRP channel selection phase 1 (default = enable). |
| include-dfs- channel | Enable/disable use of DFS channel in DARRP channel selection phase 1 (default = enable). |
| override-darrp- optimize | Enable to override setting darrp-optimize and darrp-optimize-schedules (default = disable). |

<!-- page 168 -->

**To enable DARRP and apply ARRP profiles to FortiAP profiles:**

The DARRP feature is disabled by default. To enable DARRP, edit the FortiAP profile and set `darrp enable` under each radio. The default ARRP profile, `arrp-default`, will then be automatically applied. Alternatively, you can customize ARRP profiles and apply them to FortiAP radios respectively. For example:

```
config wireless-controller arrp-profile
    edit "arrp-default"
    next
    edit "arrp-example"
        set selection-period 1800
    next
end
config wireless-controller wtp-profile
    edit "FAP433F-DARRP"
        config platform
            set type 433F
            set ddscan enable
        end
        set handoff-sta-thresh 55
        config radio-1
            set band 802.11ax,n,g-only
            set darrp enable
            set arrp-profile "arrp-default"
        end
        config radio-2
            set band 802.11ax-5G
            set channel-bonding 40MHz
            set darrp enable
            set arrp-profile "arrp-example"
        end
        config radio-3
            set mode monitor
        end
    next
end
```

When `channel-bonding` is set to 20MHz (default value), 40MHz, or larger, the DARRP algorithm will consider the channel bandwidth during channel selection.

<!-- page 169 -->

**To set DARRP timing:**

DARRP optimization is repeatedly run at an interval defined by the `darrp-optimize` setting. The date and time at which DARRP optimization is run is scheduled according to the `darrp-optimize-schedules` setting.

| `darrp-optimize` | Set the time interval in seconds for running Distributed Automatic Radio Resource Provisioning within your configured DARRP schedule (`darrp-optimize-` `schedules`). If the time interval exceeds the time window in the firewall schedule, DARRP optimization will only run once within the scheduled time slot. The default value is 86400 seconds (24 hours). |
|---|---|
| `darrp-optimize-` `schedules <name>` | Select the firewall schedules for when to run DARRP. DARRP will run at intervals defined in `darrp-optimize` within the schedules. Separate multiple schedule names with a space. The default schedule is `default-darrp-optimize`. |

By default, ARRP profiles use the same settings per VDOM, as shown in the following:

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

The following example shows how to configure an ARRP profile to use a custom `darrp-optimize` and `darrp-optimize-schedules`:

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

<!-- page 170 -->
In this example, DARRP optimization runs twice a day at between 07:00-07:30 and 19:00-19:30. Since the configured time interval in `darrp-optimize` is 43200 (12 hours), DARRP optimization will only run once at 07:00 and 19:00.

## DARRP with FortiAIOps managed FortiGates

On FortiGates managed with FortiAIOps, you can use FortiAIOps powered DARRP channel selection instead of the locally run FortiGate DARRP. FortiAIOps collects radio and channel data from FortiGate using REST APIs, and recommend optimal channels to reduce interference.

For more information about FortiAIOps, refer to the FortiAIOps documentation.

DARRP with FortiAIOps can be configured under `radio configurations` in the WTP profile:

```
config wireless-controller wtp-profile
  edit <name>
    config radio-1
      set ai-darrp-support [enable | disable]
    next
  next
end
```

| `ai-darrp-support` | Enable/disable support for FortiAIOps REST API calls for DARRP data (default = disabled). |
|---|---|

The `ai-darrp-support` command can be combined with the old `darrp` command to trigger the following behaviors:

<!-- page 171 -->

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

<!-- page 172 -->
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

<!-- page 173 -->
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
