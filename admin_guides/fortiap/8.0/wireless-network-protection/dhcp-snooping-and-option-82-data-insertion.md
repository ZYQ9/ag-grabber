---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Wireless network protection"
title: "DHCP snooping and Option 82 data insertion"
pages: [373, 376]
---

# DHCP snooping and Option 82 data insertion

<!-- page 373 -->

DHCP snooping is used to prevent rogue DHCP servers from offering IP addresses to DHCP clients. You enable inserting Option 82 data into the DHCP request for wireless access points, which can identify which FortiAP makes the request and for which SSID it requests. You can also customize DHCP Option 82 configurations such as the Circuit ID and Remote ID to select any combination of sub-options, and specify a delimiter in the VAP.

- Circuit ID includes information specific to the circuit the request came from. This option is an identifier that identifies the FortiAP.

- Remote ID includes information on the remote host end of the circuit. This option usually contains information that identifies the station

<!-- page 374 -->

For example, in a network that needs to customize a DHCP for different devices, the administrator can enable Option 82 to only deliver IP addresses to known devices, with custom configurations based on the information sent by the device the client is connected to.

The FortiAP must be running firmware version 7.6.4 or later to support this feature.

**Syntax**

```
config wireless-controller vap
    edit <name>
        set ssid <name>
        set dhcp-option82-insertion enable
        set dhcp-option82-delimiter <string>
        set dhcp-option82-circuit-id-insertion [ap-mac | ap-model | ap-hostname | ssid | ssid-type
| network-type | vlan | wtp-profile]
        set dhcp-option82-remote-id-insertion [client-mac]
    next
end
```

| `dhcp-option82-delimiter` | If you want to use more than one Circuit ID, enter a delimiter to define the separate fields (Default = `;).` |
|---|---|
| `dhcp-option82-circuit-id-` `insertion` | Select DHCP option 82 Circuit IDs: • `ap-mac`: AP MAC • `ap-model`: AP Model • `ap-hostname`: AP Hostname • `ssid`: SSID • `ssid-type`: SSID Type • `network-type`: Network Type • `vlan`: VLAN ID • `wtp-profile`: WTP Profile Name. |
| `dhcp-option82-remote-id-` `insertion` | Select DHCP option 82 Remote ID: • `client-mac`: Client MAC. |

**To configure custom DHCP Option 82 configurations:**

**1.** From the VAP, enable custom DHCP option 82 and select the circuit-id and remote-id. If there is more than one Circuit ID, configure the delimiter.

```
config wireless-controller vap
    edit "dhcp82"
        set ssid "dhcp82"
        set passphrase
ENC
        set schedule "always"
        set dhcp-option82-insertion enable
        set dhcp-option82-delimiter "+"
        set dhcp-option82-circuit-id-insertion ap-mac ap-model ap-hostname wtp-profile
        set dhcp-option82-remote-id-insertion client-mac
    next
end
```

<!-- page 375 -->
**2.** Apply the SSID to a FortiAP profile.

```
config wireless-controller wtp-profile
    edit "23JK"
        config radio-1
            set vap-all manual
            set vaps "dhcp82"
        end
        config radio-2
            set vap-all manual
            set vaps "dhcp82"
        end
    next
end
```

**3.** From the FortiAP, verify that the configurations have been applied:

```
FortiAP-23JK # vcfg
-------------------------------VAP Configuration
                                                   1----------------------------
Radio Id
          0 WLAN Id
                     0 dhcp82 ADMIN_UP(INTF_UP) init_done 0.0.0.0/0.0.0.0 unknown (-1)
           vlanid=0, intf=wlan00, vap=0xdc2d02c, bssid=48:3a:02:99:cb:f0
           11ax high-efficiency=enabled target-wake-time=enabled
           bss-color-partial=enabled
           mesh backhaul=disabled
           local_auth=disabled standalone=disabled nat_mode=disabled
           local_bridging=disabled split_tunnel=disabled layer3_roaming=disabled
           intra_ssid_priv=disabled lan_loc=enabled
           mcast_enhance=disabled igmp_snooping=disabled
           mac_auth=disabled fail_through_mode=disabled sta_info=0/0
           mac=local, tunnel=8023, cap=8ce0, qos=disabled
           prob_resp_suppress=disabled
           rx sop=disabled
           sticky client remove=disabled
           mu mimo=enabled
                                     ldpc_config=rxtx
           dhcp_option43_insertion=enabled, dhcp_option82_insertion=enabled(version 1/1)
           dho82_circuit_id=ap-mac+ap-model+ap-hostname+wtp-profile
           dho82_remote_id=client-mac
           dhcp_enforcement=disabled
           access_control_list=disabled
           bc_suppression=dhcp dhcp-ucast
arp
           auth=WPA2, PSK, AES WPA keyIdx=1, keyLen=16, keyStatus=1, gTsc=000000000000
           key=b1fc0607 e918996c 22eb39af b7000000
           pmf=disable
           okc=disabled, dynamic_vlan=disabled, extern_roaming=disabled, mlo=disabled
           80211k=enabled, 80211v=enabled, fast_bss_trans(802.11r)=disabled, mbo=disabled,
sae_h2e_only=disabled, sae_hnp_only=disabled, sae_pk=disabled, akm24_only=disabled
           neighbor_report_dual_band(802.11kv)=disabled
           port_macauth=disable
           airfairness weight: 20%
           schedules=SMTWTFS 00:00-
>00:00,
           ratelimit(Kbps): ul=0 dl=0 ul_user=0 dl_user=0 burst=disabled
           rates control configuration:
               rates-11ac-mcs-map: 11,11,11,11,11,11,11,11.
               rates-11ax-mcs-map: 11,11,11,11,11,11,11,11.
               rates-11be-mcs-map-20 : 4,4,4,4
                                                4444
               rates-11be-mcs-map-160: 4,4,4,4
                                                4444
               rates-11be-mcs-map-320: 4,4,4,4
                                                4444
           UTM=disabled
           application detection engine: disabled
```

<!-- page 376 -->
