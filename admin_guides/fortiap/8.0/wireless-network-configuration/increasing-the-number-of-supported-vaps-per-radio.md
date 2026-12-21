---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Wireless network configuration"
title: "Increasing the number of supported VAPs per radio"
pages: [64, 66]
---

# Increasing the number of supported VAPs per radio

<!-- page 64 -->

By default, FortiAPs support up to 8 VAPs per radio, and you should generally keep the number of VAPs to a minimum to reduce congestion. However, some deployment environments may require more VAPs. You can configure select FortiAP G and K-series models to support up to 16 Virtual Access Points (VAPs) per radio. Depending on the model type, you can choose between 8 and 16 as the maximum number.

**To configure the number of supported VAPs on a radio:**

**1.** Under the wireless controller global settings, set `max-vap-per-radio` to 16.

```
config wireless-controller global
  set max-vap-per-radio 16
end
```

| `max-vap-per-radio` | Maximum number of SSIDs supported on the radio (default = 8). • 8: Support at most 8 SSIDs on the radio. • 16: Support at most 16 SSIDs on the radio. |
|---|---|

**2.** Configure a FortiAP profile and add up to 16 VAPs.

```
config wireless-controller wtp-profile
  edit "FAP231G-default"
    config radio-2
      set vap-all manual
      set vaps "wifi.br.01" "wifi.br.02" "wifi.br.03" "wifi.br.04" "wifi.br.05" "wifi.br.06"
"wifi.br.07" "wifi.br.08" "wifi.fap.01" "wifi.fap.02" "wifi.fap.03" "wifi.fap.04"
"wifi.fap.05" "wifi.fap.06" "wifi.fap.07" "wifi.fap.08"
    next
  end
end
```

<!-- page 65 -->
**3.** Apply the FortiAP profile to a FortiAP.

```
config wireless-controller wtp
  edit "FP231GTF23090954"
    set wtp-profile "FAP231G-default"
  next
end
```

**4.** Verify that the FortiAP is successfully broadcasting the SSIDs.

```
# diag wireless-controller wlac -c ws
-------------------------------WTP SESSION
                                              1----------------------------
WTP session
                        : 0-10.6.30.254:25246
                                               MP00
                                                     CWAS_RUN,528 1,1
......
  Radio 2
                     : AP
    wlan on
                        : enabled
    wlan cfg
                        : wifi.br.01
                                      wifi.br.02
                                                 wifi.br.03
                                                             wifi.br.04
                                                                         wifi.br.05
 wifi.br.06
             wifi.br.07
                         wifi.br.08
                                     wifi.fap.01
                                                 wifi.fap.02
                                                              wifi.fap.03
                                                                           wifi.fap.04
 wifi.fap.05
              wifi.fap.06
                           wifi.fap.07
                                        wifi.fap.08
      vap-00(1)
                        : wifi.br.01
                                           38:c0:ea:1c:67:18
                                                              lsw lbr
                                                                               wifi.br.01
  Config success State DFS_WAIT(6) Age 36
      vap-01(2)
                        : wifi.br.02
                                           38:c0:ea:1c:67:19
                                                              lsw lbr
                                                                               wifi.br.02
  Config success State DFS_WAIT(6) Age 35
      vap-02(3)
                        : wifi.br.03
                                           38:c0:ea:1c:67:1a
                                                              lsw lbr
                                                                               wifi.br.03
  Config success State DFS_WAIT(6) Age 34
      vap-03(4)
                        : wifi.br.04
                                           38:c0:ea:1c:67:1b
                                                              lsw lbr
                                                                               wifi.br.04
  Config success State DFS_WAIT(6) Age 33
      vap-04(5)
                        : wifi.br.05
                                           38:c0:ea:1c:67:1c
                                                              lsw lbr
                                                                               wifi.br.05
  Config success State DFS_WAIT(6) Age 33
      vap-05(6)
                        : wifi.br.06
                                           38:c0:ea:1c:67:1d
                                                              lsw lbr
                                                                               wifi.br.06
  Config success State DFS_WAIT(6) Age 32
      vap-06(7)
                        : wifi.br.07
                                           38:c0:ea:1c:67:1e
                                                              lsw lbr
                                                                               wifi.br.07
  Config success State DFS_WAIT(6) Age 31
      vap-07(8)
                        : wifi.br.08
                                           38:c0:ea:1c:67:1f
                                                              lsw lbr
                                                                               wifi.br.08
  Config success State DFS_WAIT(6) Age 31
      vap-08(9)
                        : wifi.fap.01
                                           3a:c0:ea:1c:67:18
                                                              lsw
                                                                               wifi.fap.01
   Config success State DFS_WAIT(6) Age 30
      vap-09(10)
                         : wifi.fap.02
                                            3a:c0:ea:1c:67:19
                                                               lsw
                                                                                wifi.fap.02
   Config success State DFS_WAIT(6) Age 30
      vap-10(11)
                         : wifi.fap.03
                                            3a:c0:ea:1c:67:1a
                                                               lsw
                                                                                wifi.fap.03
   Config success State DFS_WAIT(6) Age 29
      vap-11(12)
                         : wifi.fap.04
                                            3a:c0:ea:1c:67:1b
                                                               lsw
                                                                                wifi.fap.04
   Config success State DFS_WAIT(6) Age 29
      vap-12(13)
                         : wifi.fap.05
                                            3a:c0:ea:1c:67:1c
                                                               lsw
                                                                                wifi.fap.05
   Config success State DFS_WAIT(6) Age 29
      vap-13(14)
                         : wifi.fap.06
                                            3a:c0:ea:1c:67:1d
                                                               lsw
                                                                                wifi.fap.06
   Config success State DFS_WAIT(6) Age 29
      vap-14(15)
                         : wifi.fap.07
                                            3a:c0:ea:1c:67:1e
                                                               lsw
                                                                                wifi.fap.07
   Config success State DFS_WAIT(6) Age 29
      vap-15(16)
                         : wifi.fap.08
                                            3a:c0:ea:1c:67:1f
                                                               lsw
                                                                                wifi.fap.08
   Config success State DFS_WAIT(6) Age 28
......
-------------------------------Total
                                        1 WTP SESSIONs----------------------------
```

<!-- page 66 -->
