---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Troubleshooting"
title: "Degraded conditions LED"
pages: [541, 543]
---

# Degraded conditions LED

<!-- page 541 -->

If the FortiAP Power or Status LED alternates slowly between amber and green lights, it indicates the AP is experiencing degraded conditions.

To view the cause of the degraded state, you can use the following FortiAP CLI command:

`cw_diag -c ledd`

```
# cw_diag -c ledd
LED dark 0 blink 0 sched 1
Power LED Color: Amber/Green
  * link_speed max 5000 oper 1000
```

The following scenarios can trigger the degraded conditions LED:

| **Condition** | **Description** |
|---|---|
| The Ethernet link speed is lower than expected | The operational Ethernet link speed is considered too low compared with the maximum supported link speed of the FortiAP. For example, if a FortiAP has a 10 Gbps maximum PHY but the operational link is only at 2.5 Gbps, then it will be considered too low. |
| Not in full-power mode | The FortiAP is not operating in full-power mode. |
| The FortiAP is not in the expected operational state | For a non-HA FortiAP: • The FortiAPis not in `RUN` state. For an HA FortiAP: • A session exists that is not in `RUN` or `RUN_STANDBY` state. |
| SSID does not reach the expected state | 20 seconds after configuration: • The SSID is not in `RUN` or `DFS_WAIT` state. |
| SSID remains in `DFS_WAIT` | After 600 + 20 seconds, the SSID remains stuck in `DFS_WAIT`. |

<!-- page 542 -->

Once the degraded condition is resolved, the Power/Status LED returns to solid green.

<!-- page 543 -->
