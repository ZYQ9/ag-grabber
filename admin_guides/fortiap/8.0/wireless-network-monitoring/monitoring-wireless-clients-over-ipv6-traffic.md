---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Wireless network monitoring"
title: "Monitoring wireless clients over IPv6 traffic"
pages: [389, 396]
---

# Monitoring wireless clients over IPv6 traffic

<!-- page 389 -->

Wireless client IPv6 traffic is supported from both tunnel and local bridge mode SSID in FortiOS. To configure and monitor wireless clients on IPv6:

- Tunnel mode SSID IPv6 traffic on page 389

- Local bridge mode SSID IPv6 traffic on page 392

- CLI commands for IPv6 rules on page 394

## Tunnel mode SSID IPv6 traffic

In the following example, FortiAP S221E is managed by FortiGate 100D and broadcasts tunnel mode SSID:FOS_ QA_100D-IPv6.

<!-- page 390 -->

**To configure a WiFi client accessing IPv6 tunnel mode traffic:**

**1.** In FortiOS, create a tunnel mode VAP:

```
config wireless-controller vap
    edit "wifi4"
        set ssid "FOS_QA_100D-IPv6"
        set passphrase ********
        set schedule "always"
    next
end
```

**2.** Create an IPv6 address for the VAP with DHCP enabled:

```
config system interface
    edit "wifi4"
        set vdom "vdom1"
        set ip 10.40.80.1 255.255.255.0
        set allowaccess ping https http
        set type vap-switch
        set alias "vdom1:"
        set device-identification enable
        set role lan
        set snmp-index 36
        config ipv6
            set ip6-address 2001:10:40:80::1/64
            set ip6-allowaccess ping https http
            set ip6-send-adv enable
            set ip6-manage-flag enable
            set ip6-other-flag enable
        end
    next
end
config system dhcp6 server
    edit 1
        set subnet 2001:10:40:80::/64
        set interface "wifi4"
        config ip-range
            edit 1
                set start-ip 2001:10:40:80::1000
                set end-ip 2001:10:40:80::1100
            next
        end
    next
end
```

**3.** Create an IPv6 policy from the VAP to WAN1:

```
config firewall policy6
    edit 1
        set name "ipv6"
        set srcintf "wifi4"
        set dstintf "wan1"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set nat enable
    next
end
```

<!-- page 391 -->
**4.** Verify the IPv6 address in the station list: **a.** In the FortiGate CLI:

```
# diagnose wireless-controller wlac -d sta online
   vf=4 wtp=3 rId=1 wlan=wifi4 vlan_id=0 ip=10.40.80.2 ip6=2001:10:40:80::1000
mac=b4:ae:2b:cb:d1:72 vci=MSFT 5.0 host=DESKTOP-DO33HQP user= group= signal=-29 noise=-93
idle=1 bw=48 use=5 chan=6 radio_type=11N security=wpa2_only_personal mpsk=default
encrypt=aes cp_authed=no online=yes mimo=2
                ip6=fe80::c5c5:6c09:8021:d2d0,88, *2001:10:40:80::1000,8,
```

**b.** In the FortiAP CLI:

```
  FortiAP-S221E # sta
  wlan00 (FOS_QA_100D-IPv6) client count 1
     MAC:b4:ae:2b:cb:d1:72 ip:10.40.80.2 ip_proto:dhcp ip_age:84 host:DESKTOP-DO33HQP
  vci:MSFT 5.0
                           ip6:fe80::c5c5:6c09:8021:d2d0 ip6_proto:arp ip6_age:2 ip6_rx:101
                           ip6:2001:10:40:80::1000 ip6_proto:dhcp ip6_age:82 ip6_rx:20
         vlanid:0 Auth:Yes channel:6 rate:130Mbps rssi:65dB idle:0s
         Rx bytes:256951 Tx bytes:53947 Rx rate:130Mbps Tx rate:130Mbps Rx last:0s Tx
  last:0s
         AssocID:1 Mode:
                          Normal Flags:f PauseCnt:0
         KEY type=aes_ccm pad=0 keyix=65535 keylen=16 flags=3(xmit recv) RSC=0 TSC=0
             e7 6f 05 ce
                           06 e1 4a 9b
                                         3a d4 4f 43
                                                       1f 57 bb 49
             00 00 00 00
                           00 00 00 00
                                         00 00 00 00
                                                       00 00 00 00
             00 00 00 00
                           00 00 00 00
                                         00 00 00 00
                                                       00 00 00 00
         KEY type=aes_ccm pad=0 keyix=1 keylen=16 flags=83(xmit recv dflt) RSC=0 TSC=0
             01 47 6f 21
                           9b ac 73 4b
                                         7c ae 07 66
                                                       7e 5a c6 7e
             00 00 00 00
                           00 00 00 00
                                         00 00 00 00
                                                       00 00 00 00
             00 00 00 00
                           00 00 00 00
                                         00 00 00 00
                                                       00 00 00 00
  FortiAP-S221E # usta
  WTP daemon STA info:
   1/1
         b4:ae:2b:cb:d1:72 00:00:00:00:00:00 vId=0
                                                      type=wl----sta,
                                                                       vap=wlan00,FOS_QA_
  100D-IPv6(0) mpsk=default
                            ip=10.40.80.2/1
                                             host=DESKTOP-DO33HQP vci=MSFT 5.0 os=Windows
                           ip6=fe80::c5c5:6c09:8021:d2d0/2 rx=101
                           ip6=2001:10:40:80::1000/1 rx=21
                           replycount=0000000000000002
Total STAs: 1
```

<!-- page 392 -->
**c.** In the FortiOS GUI, go to *WiFi and Switch Controller > WiFi Clients*. The address is displayed in the *IPv6* *Global Unicast Address* and *IPv6 Unique Local Address* columns.

## Local bridge mode SSID IPv6 traffic

In the following example, FortiAP S221E is managed by FortiGate 100D through a local NATed switch and broadcasts local bridge mode SSID:FOS_QA_100D-LB-IPv6.

**To configure a WiFi client accessing IPv6 local bridge mode traffic:**

**1.** In FortiOS, create a local bridge mode VAP:

```
config wireless-controller vap
    edit "test1"
        set ssid "FOS_QA-100D-LB-IPv6"
        set passphrase ********
        set local-bridging enable
        set schedule "always"
    next
end
```

**2.** Create an IPv6 DHCP server for the local NATed switch:

```
config system interface
    edit "internal6"
        set vdom "vdom1"
        set ip 2.2.3.1 255.255.255.0
        set allowaccess ping https http fabric
        set type physical
        set snmp-index 18
        config ipv6
            set ip6-address 2001:100:122:130::1/64
            set ip6-allowaccess ping https http fabric
            set ip6-send-adv enable
            set ip6-manage-flag enable
            set ip6-other-flag enable
        end
    next
end
config system dhcp6 server
    edit 1
        set subnet 2001:100:122:130::/64
        set interface "internal6"
        config ip-range
            edit 1
                set start-ip 2001:100:122:130::200
                set end-ip 2001:100:122:130::300
            next
        end
    next
end
```

<!-- page 393 -->
**3.** Create an IPv6 policy for the local NATed switch:

```
config firewall policy6
    edit 2
        set name "ipv6"
        set uuid 56368fc6-3268-51ea-a791-91a6ab82a109
        set srcintf "internal6"
        set dstintf "internal7"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set nat enable
    next
end
```

**4.** Verify the IPv6 address in the station list: **a.** In the FortiGate CLI:

```
# diagnose wireless-controller wlac -d sta online
    vf=4 wtp=3 rId=2 wlan=test1 vlan_id=0 ip=2.2.3.3 ip6=2001:100:122:130::200
mac=f0:98:9d:76:64:c4 vci= host=iPhoneX user= group= signal=-41 noise=-105 idle=18 bw=0
use=5 chan=36 radio_type=11AC security=wpa2_only_personal mpsk=default encrypt=aes cp_
authed=no online=yes mimo=2
                ip6=fe80::82a:9eba:69c5:5454,13, *2001:100:122:130::200,2,
```

<!-- page 394 -->
**b.** In the FortiAP CLI:

```
FortiAP-S221E # sta
wlan10 (FOS_QA-100D-LB-IPv6) client count 1
    MAC:f0:98:9d:76:64:c4 ip:2.2.3.3 ip_proto:dhcp ip_age:8 host:iPhoneX vci:
                          ip6:fe80::82a:9eba:69c5:5454 ip6_proto:arp ip6_age:1 ip6_rx:12
                          ip6:2001:100:122:130::200 ip6_proto:dhcp ip6_age:8 ip6_rx:2
        vlanid:0 Auth:Yes channel:36 rate:173Mbps rssi:64dB idle:0s
        Rx bytes:26654 Tx bytes:27949 Rx rate:78Mbps Tx rate:173Mbps Rx last:0s Tx last:0s
        AssocID:1 Mode:
                         Normal Flags:1000000b PauseCnt:0
        KEY type=aes_ccm pad=0 keyix=65535 keylen=16 flags=3(xmit recv) RSC=0 TSC=0
            83 25 7e 72
                          d2 b1 d2 ef
                                        30 9f 6e 9f
                                                     50 e5 6f 5a
            00 00 00 00
                          00 00 00 00
                                        00 00 00 00
                                                     00 00 00 00
            00 00 00 00
                          00 00 00 00
                                        00 00 00 00
                                                     00 00 00 00
        KEY type=aes_ccm pad=0 keyix=1 keylen=16 flags=83(xmit recv dflt) RSC=0 TSC=0
            1f 25 64 3e
                          02 4d e2 f1
                                        2c b0 5e 03
                                                     ed 99 a4 47
            00 00 00 00
                          00 00 00 00
                                        00 00 00 00
                                                     00 00 00 00
            00 00 00 00
                          00 00 00 00
                                        00 00 00 00
                                                     00 00 00 00
FortiAP-S221E # usta
WTP daemon STA info:
 1/1
       f0:98:9d:76:64:c4 00:00:00:00:00:00 vId=0
                                                   type=wl----sta,
                                                                    vap=wlan10,FOS_QA-
100D-LB-IPv6(0) mpsk=default
                              ip=2.2.3.3/1
                                            host=iPhoneX vci= os=iOS
                          ip6=fe80::82a:9eba:69c5:5454/2 rx=12
                          ip6=2001:100:122:130::200/1 rx=2
                          replycount=0000000000000002
Total STAs: 1
```

**c.** In the FortiOS GUI, go to *WiFi and Switch Controller > WiFi Clients*. The address is displayed in the *IPv6* *Global Unicast Address* and *IPv6 Unique Local Address* columns.

## CLI commands for IPv6 rules

The following IPv6 rules can be used in VAP configurations:

<!-- page 395 -->

| **Command** | **Description** |
|---|---|
| drop-icmp6ra | Drop ICMPv6 router advertisement (RA) packets that originate from wireless clients. |
| drop-icmp6rs | Drop ICMPv6 router solicitation (RS) packets to be sent to wireless clients. |
| drop-llmnr6 | Drop Link-Local Multicast Name Resolution (LLMNR) packets. |
| drop-icmp6mld2 | Drop ICMPv6 Multicast Listener report V2 (MLD2) packets. |
| drop-dhcp6s | Drop DHCPv6 server generated packets that originate from wireless clients. |
| drop-dhcp6c | Drop DHCPv6 client generated packets to be sent to wireless clients. |
| ndp-proxy | Enable IPv6 NDP proxy; send back NA on behalf of the client and drop the NS. |
| drop-ns-dad | Drop ICMPv6 NS DAD when target address is not found in the NDP proxy cache. |
| drop-ns-nondad | Drop ICMPv6 NS non-DAD when target address is not found in the NDP proxy cache. |

**To configure IPv6 rules on a VAP in FortiOS:**

```
config wireless-controller vap
    edit "wifi4"
        set ssid "FOS_QA_100D-IPv6"
        set passphrase ********
        set schedule "always"
        set ipv6-rules drop-icmp6ra drop-icmp6rs drop-llmnr6 drop-icmp6mld2 drop-dhcp6s drop-
dhcp6c ndp-proxy drop-ns-dad drop-ns-nondad
    next
end
```

The IPv6 rules settings can be pushed to a FortiAP when the VAP is broadcast.

**To view the pushed settings on the FortiAP:**

```
FortiAP-S221E # iwpriv wlan00 get_bmcs6
wlan00
          get_bmcs6:991
                         (0x3df)
00000001 icmp6-ra
                             : yes
00000002 icmp6-rs
                             : yes
00000004 dhcp6-server
                             : yes
00000008 dhcp6-client
                             : yes
00000010 llmnr
                             : yes
00000040 icmp6-mld2
                             : yes
00000080 ndp-proxy
                             : yes
00000100 ns-dad
                             : yes
00000200 ns-nondad
                             : yes
```

<!-- page 396 -->
