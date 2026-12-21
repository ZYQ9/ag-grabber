---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Features for high-density deployments"
title: "Controlling the power save feature"
pages: [348, 349]
---

# Controlling the power save feature

<!-- page 348 -->

Occasionally, voice calls can become disrupted. One way to alleviate this issue is by controlling the power save feature, or to disable it altogether.

<!-- page 349 -->

Manually configure packet transmit optimization settings by entering the following command:

```
config wireless-controller wtp-profile
   edit <name>
      config <radio-1> | <radio-2>
         set transmit-optimize {disable | power-save | aggr-limit | retry-limit | sendbar}
```

| **Transmit optimization** **options** | **Description** |
|---|---|
| `disable` | Disable transmit optimization. |
| `power-save` | Mark a client as power save mode if excessive transmit retries happen. |
| `aggr-limit` | Set aggregation limit to a lower value when data rate is low. |
| `retry-limit` | Set software retry limit to a lower value when data rate is low. |
| `send-bar` | Do not send BAR frame too often. |

## 11n radio powersave optimization

The following `powersave-optimize` parameters (under `config radio`) are used for 11n radios to optimize system performance for specific situations.

- **tim:** Set traffic indication map (TIM) bit for client in power save mode. TIM bit mask indicates to any sleeping listening stations if the AP has any buffered frames present. If enabled, the AP will always indicate to the connected client that there is a packet waiting in the AP, so it will help to prevent the client from entering a sleep state.

- **ac-vo:** Use Access Category (AC) Voice (VO) priority to send packets in the power save queue. AC VO is one of the highest classes/priority levels used to ensure quality of service (QoS). If enabled, when a client returns from a sleep state, the AP will send its buffered packet using a higher priority queue, instead of the normal priority queue.

- **no-obss-scan:** Do not put Overlapping Basic Service Set (OBSS), or high-noise (i.e. non-802.11), scan IE into a Beacon or Probe Response frame.

- **no-11b-rate:** Do not send frame using 11b data rate.

- **client-rate-follow:** Adapt transmitting PHY rate with receiving PHY rate from client. If enabled, the AP will integrate the current client's transmission PHY rate into its rate adaptation algorithm for transmitting.
