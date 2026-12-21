---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Wireless network configuration"
title: "Configuring Wi-Fi 7 Multi-Link Operation"
pages: [232, 236]
---

# Configuring Wi-Fi 7 Multi-Link Operation

<!-- page 232 -->

FortiAP-K models running FAP 7.6.3 and later support Multi-Link Operation (MLO), a feature of 802.11be (Wi-Fi 7). MLO enables devices to simultaneously transmit and receive data across multiple frequency bands (2.4 GHz, 5 GHz, and 6 GHz) and channels, enabling higher data rates, reduced latency, and improved reliability.

On FortiAP-K models running FAP 7.6.5 or later, MLO can be configured on Bridge mode SSIDs operating in local standalone mode. In standalone mode, authentication is handled locally on the FortiAP. FortiAPs can continue to provide MLO connectivity even when operating independently from the FortiGate controller.

The following table shows which FortiAP model and radio support MLO.

| **FortiAP Model** | **2.4 GHz radio** | **5 GHz radio** | **6 GHz radio** |
|---|---|---|---|
| FAP-221K | √ | √ | N/A |
| FAP-222KL | √ | √ | N/A |
| **FortiAP Model** | **2.4 GHz radio** | **5 GHz radio** | **6 GHz radio** |
| FAP-231K | √ | √ | √ |
| FAP-23JK | √ | √ | √ |
| FAP-241K | √ | √ | √ |
| FAP-243K | √ | √ | √ |
| FAP-244K | √ | √ | √ |
| FAP-441K***** | N/A | √ | √ |
| FAP-443K***** | N/A | √ | √ |

<!-- page 233 -->

*****On FAP-441K and FAP-443K, the 2.4 GHz radio does not support Wi-Fi 7 and therefore does not support MLO.

**To enable MLO - GUI:**

**1.** From the FortiGate, go to *WiFi & Switch Controller > SSIDs* and create or edit an SSID. **2.** Under *Security Mode Settings*, set the *Security mode* to either*WPA3-SAE*, or *WPA3 Enterprise Only*. If you selected *WPA3-SAE*, enable *Hash-to-Element (H2E) only*. **3.** Under *Additional Settings*, enable *Multi-Link-Operation (MLO)*. Optionally, you can also enable *Local standalone*.

**4.** When you are finished, click *OK*.

<!-- page 234 -->

**5.** Apply the SSID to a FortiAP Profile under the radios you want to broadcast from. **6.** Verify that you can connect an MLO-capable device to the SSID.

**To enable MLO - CLI:**

**1.** Configure a VAP with `security` set to `wpa3-sae`, `wpa3-enterprise`, `wpa3-only-enterprise`, or `owe`, and then enable `mlo`.

```
config wireless-controller vap
  edit "VAP1"
    set ssid "VAP1"
    set security wpa3-sae
    set sae-h2e-only enable
    set mlo enable
  next
end
```

If `security` is set to `wpa3-sae`, `sae-h2e-only` is automatically enabled. If you want to enable MLO in local standalone mode, you must also enable `local-standalone`, `local-bridging`, and `local-authentication` **2.** Apply the VAP you created to a WTP profile under the radios you want to broadcast from.

```
config wireless-controller wtp-profile
  edit "FAP241K-default"
    config radio-1
      set band 802.11g 802.11n-2G 802.11ax-2G 802.11be-2G
      set vap-all manual
      set vaps "VAP1"
    end
    config radio-2
      set band 802.11be-5G
      set channel-bonding 80MHz
      set power-mode dBm
      set power-value 33
      set vap-all manual
      set vaps "VAP1"
      set channel "149" "153" "157" "161"
    end
    config radio-3
      set band 802.11ax-6G 802.11be-6G
      set vap-all manual
      set vaps "VAP1"
    end
    config radio-4
      set mode monitor
    end
  next
end
```

**3.** Verify that you can connect a MLO-capable device to the SSID.

<!-- page 235 -->

**To verify that MLO is working:**

**1.** From the FortiGate, check the MLO status.

```
FortiGate-80F-POE (root) (Interim)# diagnose wpa wpad mld
[0] 0-134.134.134.3:5246-VAP1 04:01:a1:5f:d8:00, num_links: 3, ref: 3, used_IDs: 0007
HOSTAPD: 0-134.134.134.3:5246<1-0>
                                    link_id: 0, 04:01:a1:5f:d8:00
HOSTAPD: 0-134.134.134.3:5246<0-0>
                                    link_id: 1, 04:01:a1:5f:d7:f8
HOSTAPD: 0-134.134.134.3:5246<2-0>
                                    link_id: 2, 04:01:a1:5f:d8:08
```

Check the MLA-capable SSID and the number of linked radios used. **2.** From the FortiAP, confirm that `mlo` is enabled on the VAP.

```
FortiAP-241K # vcfg | grep mlo
    okc=disabled, dynamic_vlan=disabled, extern_roaming=disabled, mlo=enabled
    okc=disabled, dynamic_vlan=disabled, extern_roaming=disabled, mlo=enabled
    okc=disabled, dynamic_vlan=disabled, extern_roaming=disabled, mlo=enabled
```

**3.** From the FortiAP, check that client entries can be detected across multiple radios.

```
FortiAP-241K # sta
wlan00 (VAP1) client count 1
    MAC:d2:e1:a0:c6:1e:63 ip:0.0.0.0 ip_proto:none ip_age:6666 host: vci:
        vlanid:0 Auth:Yes l3r:0 channel:1 rate:6Mbps rssi:0dB idle:6666s
        Rx bytes:0 Tx bytes:0 Rx rate:0Mbps Tx rate:0Mbps Rx mcs:0 Tx mcs:0 Rx last:6666s Tx
last:6666s
        AssocID:89 Mode:
                          Normal Flags:400000f PauseCnt:0
        KEY type=aes_ccm pad=0 keyix=0 keylen=16 flags=3(xmit recv) RSC=0 TSC=0
            4f 69 17 fb
                          fd 8e 1f 00
                                        40 93 87 b9
                                                     04 9c 3a 1a
            00 00 00 00
                          00 00 00 00
                                        00 00 00 00
                                                     00 00 00 00
            00 00 00 00
                          00 00 00 00
                                        00 00 00 00
                                                     00 00 00 00
        KEY type=aes_ccm pad=0 keyix=1 keylen=16 flags=7(xmit recv) RSC=0 TSC=0
            45 45 b8 bf
                          7f 9e 82 0f
                                        88 d1 5f 98
                                                     d5 f6 ea 63
            00 00 00 00
                          00 00 00 00
                                        00 00 00 00
                                                     00 00 00 00
            00 00 00 00
                          00 00 00 00
                                        00 00 00 00
                                                     00 00 00 00
wlan10 (VAP1) client count 1
    MAC:56:81:6e:bf:6d:5b ip:134.134.134.4 ip_proto:dhcp ip_age:5802 host: vci:
        vlanid:0 Auth:Yes l3r:0 channel:149 rate:6Mbps rssi:41dB idle:42s
        Rx bytes:315674 Tx bytes:2277910 Rx rate:408Mbps Tx rate:6Mbps Rx mcs:4 Tx mcs:3 Rx
last:42s Tx last:42s
        AssocID:89 Mode:
                          Normal Flags:1400000b PauseCnt:0
        KEY type=aes_ccm pad=0 keyix=0 keylen=16 flags=3(xmit recv) RSC=0 TSC=3
            4f 69 17 fb
                          fd 8e 1f 00
                                        40 93 87 b9
                                                     04 9c 3a 1a
            00 00 00 00
                          00 00 00 00
                                        00 00 00 00
                                                     00 00 00 00
            00 00 00 00
                          00 00 00 00
                                        00 00 00 00
                                                     00 00 00 00
        KEY type=aes_ccm pad=0 keyix=1 keylen=16 flags=7(xmit recv) RSC=0 TSC=0
            31 87 04 f3
                          d1 cc d7 b0
                                        d1 9b b4 7c
                                                     72 5d 2a d0
            00 00 00 00
                          00 00 00 00
                                        00 00 00 00
                                                     00 00 00 00
            00 00 00 00
                          00 00 00 00
                                        00 00 00 00
                                                     00 00 00 00
```

<!-- page 236 -->
