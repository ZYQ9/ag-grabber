---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Wireless network protection"
title: "Wireless client authentication lockout"
pages: [379, 381]
---

# Wireless client authentication lockout

<!-- page 379 -->

The FortiAP must be running firmware version 8.0.1 or later to support this feature.

You can mitigate PSK brute-force and dictionary attacks by configuring a wireless client authentication lockout to temporarily lock out specific client MAC addresses after consecutive authentication failures. You can configure the maximum failed authentication attempts and set the duration of the client lockout period. When the configured threshold is reached, the client is temporarily locked out and further authentication attempts are rejected until the configured lockout duration expires.

```
  config wireless-controller vap
   edit <name>
     set user-lockout-threshold <integer>
     set user-lockout-duration <integer>
  next
end
```

<!-- page 380 -->
| `user-lockout-` `threshold` | Number of failed login attempts before a user account is locked out for the `user-` `lockout-duration` (default = `5`). |
|---|---|
| `user-lockout-` `duration` | Time in seconds that a user account is locked out after reaching the `user-lockout-` `threshold` for repeated failed login attempts. Enter an integer from 0 to 4294967295 (default = `0`). Because a `user-lockout-duration` of `0` disables the lockout mechanism, this feature is disabled by default. To enable user lockout, enter a non-zero value. |

When FIPS mode is enabled on the FortiGate, `user-lockout-threshold` defaults to `5` and `user-lockout-duration` defaults to `60` on all VAPs.

The location where the client lockout cache is maintained is different depending on the VAP operating mode and authentication method.

- For Tunnel Mode and standard Bridge Mode VAPs, the lockout cache is maintained on the FortiGate and can be verified with the following command:

`diag wpa wpad sta-lockout-cache`

- For Bridge Mode VAPs using an External Captive Portal, the lockout cache is maintained on the FortiAP by the captive portal service and can be verified using the following command:

`fapportal_diag -d sta-lockout-cache`

- For Local Standalone VAPs, the lockout cache is maintained locally on the FortiAP and can be verified using the following command:

`h_diag sta-lockout-cache`

**To configure wireless client authentication lockout:**

In this example, the client will be locked out after three failed authentication attempts and the lockout duration lasts 900 seconds (15 minutes).

```
config wireless-controller vap
    edit "bridgestandalon"
        set user-lockout-threshold 3
        set user-lockout-duration 900
    next
end
```

<!-- page 381 -->
