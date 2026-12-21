---
product: "FortiAP"
version: "7.6.8"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/2eef3613-d7cf-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-7.6.8-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/7.6.8/fortiwifi-and-fortiap-configuration-guide"
chapter: "Access point configuration"
title: "CAPWAP"
pages: [263, 269]
---

# CAPWAP

<!-- page 263 -->

This section contains topics related to CAPWAP management and configuration.

- IP fragmentation of packets in CAPWAP tunnels on page 263

- CAPWAP bandwidth formula on page 264

- CAPWAP Offloading on page 266

- Improve CAPWAP stability over NAT on page 267

## IP fragmentation of packets in CAPWAP tunnels

A common problem with controller-based WiFi networks is reduced performance due to IP fragmentation of packets in the CAPWAP tunnel.

Fragmentation can occur because of CAPWAP tunnel overhead increasing packet size. If the original wireless client packets are close to the maximum transmission unit (MTU) size for the network (usually 1500 bytes for Ethernet networks unless jumbo frames are used) the resulting CAPWAP packets may be larger than the MTU, causing the packets to be fragmented. Fragmenting packets can result in data loss, jitter, and decreased throughput.

The FortiOS/FortiAP solution to this problem is to cause wireless clients to send smaller packets to FortiAP devices, resulting in 1500-byte CAPWAP packets and no fragmentation. The following options configure CAPWAP IP fragmentation control:

```
config wireless-controller wtp-profile
   edit FAP321C-default
      set ip-fragment-preventing {tcp-mss-adjust | icmp-unreachable}
      set tun-mtu-uplink {0 | 576 | 1500}
      set tun-mtu-downlink {0 | 576 | 1500}
   end
end
```

By default, `tcp-mss-adjust` is enabled, `icmp-unreachable` is disabled, and `tun-mtu-uplink` and `tun-mtu-downlink` are set to 0.

<!-- page 264 -->

To set `tun-mtu-uplink` and `tun-mtu-downlink`, use the default TCP MTU value of 1500. This default configuration prevents packet fragmentation because the FortiAP unit limits the size of TCP packets received from wireless clients so the packets don't have to be fragmented before CAPWAP encapsulation.

The `tcp-mss-adjust` option causes the FortiAP unit to limit the maximum segment size (MSS) of TCP packets sent by wireless clients. The FortiAP does this by adding a reduced MSS value to the SYN packets sent by the FortiAP unit when negotiating with a wireless client to establish a session. This results in the wireless client sending packets that are smaller than the `tun-mtu-uplink` setting, so that when the CAPWAP headers are added, the CAPWAP packets have an MTU that matches the `tun-mtu-uplink` size.

The `icmp-unreachable` option affects all traffic (UDP and TCP) between wireless clients and the FortiAP unit. This option causes the FortiAP unit to drop packets that have the "Don't Fragment" bit set in their IP header and that are large enough to cause fragmentation and then send an ICMP packet -- type 3 "ICMP Destination unreachable" with code 4 "Fragmentation Needed and Don't Fragment was Set" back to the wireless controller. This should cause the wireless client to send smaller TCP and UDP packets.

### Overriding IP fragmentation settings on a FortiAP

If the FortiAP Profile settings for IP fragmentation are not appropriate for a particular FortiAP, you can override the settings on that specific unit.

```
config wireless-controller wtp
   edit FAP321C3X14019926
      set override-ip-fragment enable
      set ip-fragment-preventing {tcp-mss-adjust | icmp-unreachable}
      set tun-mtu-uplink {0 | 576 | 1500}
      set tun-mtu-downlink {0 | 576 | 1500}
   end
end
```

## CAPWAP bandwidth formula

The following section provides information on how to calculate the control plane CAPWAP traffic load in local bridging. The formula provided can help estimate the approximate package bandwidth cost. This is important for knowing precisely how much bandwidth is required on a WAN link for a centralized FortiGate managing hundreds of access points.

There are multiple factors that might affect the volume of CAPWAP control traffic, including the number of stations there are and large WiFi events.

The Ethernet/IP/UDP/CAPWAP uplink header cost should be approximately 66 bytes.

The tables below depict basic and commonly used optional CAPWAP bandwidth costs, on a per-AP basis.

Note the following:

- **STA:** The number of stations associated with the FortiAP.

- **ARP scan:** Finds hidden devices in your network.

- **VAP:** The number of VAPS held by the FortiAP.

- **Radio:** The number of radios (maximum of two) enabled by the FortiAP.

<!-- page 265 -->

**Basic per-AP CAPWAP bandwidth costs**

| **Content** | **Time** **(seconds)** | **Payload** **(byte)** | **Package bandwidth cost (bps)** |
|---|---|---|---|
| Echo Req | 30 | 16 | (66+16)*8/30=21.86 |
| STA scan | 30 | 25+20*sta | (66+25+20*sta)*8/30=24.26+5.3*sta |
| ARP scan | 30 | 25+18*sta | (66+25+18*sta)*8/30=24.26+4.8*sta |
| STA CAP | 30 | 25+19*sta | (66+25+19*sta)*8/30=24.26+5.1*sta |
| STA stats | 1 | 25+41*sta | (66+25+41*sta)*8/1=728.0+328.0*sta |
| VAP stats | 15 | 40+18*vap | (66+40+18*vap)*8/15=56.53+9.6*vap |
| Radio stats | 15 | 25+25*radio | (66+25+25*radio)*8/15=48.53+13.3*radio |

| **Total:** | 908.7+343.2*sta+9.6*vap+13.3*radio |
|---|---|

**Commonly used optional per-AP CAPWAP bandwidth costs**

| **Content** | **Time** **(seconds)** | **Payload (byte)** | **Package bandwidth cost (bps)** |
|---|---|---|---|
| AP scan | 30 | 25+63*scanned- ap | (66+25+63*scanned-ap)*8/30=24.26+16.8*scanned-ap |

| **Total:** | 932.96+343.2*sta+9.6*vap+13.3*radio+16.8*scanned- ap |
|---|---|

Enabling WIDS features, LLDP, MESH, FortiPresence, and Client Station Locating Service can lead to additional bandwidth consumption.

**Example:**

There are 100 FortiAPs, with 187 stations distributed among them. Each FortiAP holds five VAPs among their radios, and each enables two radios. The basic CAPWAP bandwidth cost would be: 908.7*100+343.2*187+9.6*5*100+13.3*2*100 = **162.51 kbps** Additionally, if two FortiAPs enabled "AP scan", and suppose one scans 99 APs in each scan and the other scans 20 APs in each scan, the additional CAPWAP bandwidth cost would be: (24.26+16.8*99)+(24.26+16.8*20) = **2 kbps**

### LLDP protocol

The LLDP protocol is enabled by default when you create a new FortiAP profile. Each FortiAP using that profile can then send back information about the switch and port that it is connected to. You can also manage the LLDP protocol in the FortiAP Profile via the CLI. To enable LLDP, enter the following:

```
config wireless-controller wtp-profile
   edit <profile-name>
      set lldp enable
end
```

<!-- page 266 -->
## CAPWAP Offloading

Offloading over CAPWAP traffic is supported on mid-range to high-end FortiGates with traffic from tunnel mode virtual APs. The WTP data channel DTLS policy (`dtls-policy`) must be set to `clear-text` or `ipsec-vpn` in the WTP profile (**wireless-controller wtp-profile**). Traffic is not offloaded if it is fragmented.

Session fast path requirements:

**1.** Enable offloading managed FortiAP and FortiLink CAPWAP sessions:

```
config system npu
    set capwap-offload enable
end
```

**2.** Enable offloading security profile processing to CP processors in the policy:

```
config firewall policy
    edit 1
        set auto-asic-offload enable
    next
end
```

**Verify the system session for offloading:**

- Check the system session, when dtls-policy=clear-text to verify npu info: **flag=0x81/0x89, offload=8/8**

```
  FG1K2D3I16800192 (vdom1) # diagnose sys session list
     session info: proto=6 proto_state=01 duration=21 expire=3591 timeout=3600 flags=00000000
  sockflag=00000000 sockport=0 av_idx=0 use=5
     origin-shaper=
     reply-shaper=
     per_ip_shaper=
     class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255
     state=log may_dirty npu f00
     statistic(bytes/packets/allow_err): org=16761744/11708/1 reply=52/1/1 tuples=2
     tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0
     orgin->sink: org pre->post, reply pre->post dev=57->37/37->57 gwy=172.16.200.44/10.65.1.2
     hook=post dir=org act=snat 10.65.1.2:50452->172.16.200.44:5001(172.16.200.65:50452)
     hook=pre dir=reply act=dnat 172.16.200.44:5001->172.16.200.65:50452(10.65.1.2:50452)
     pos/(before,after) 0/(0,0), 0/(0,0)
     misc=0 policy_id=1 auth_info=0 chk_client_info=0 vd=1
     serial=00009a97 tos=ff/ff app_list=0 app=0 url_cat=0
     rpdb_link_id = 00000000
     dd_type=0 dd_mode=0
     npu_state=0x000c00
     npu info: flag=0x81/0x89, offload=8/8, ips_offload=0/0, epid=158/216, ipid=216/158,
  vlan=0x0000/0x0000
    vlifid=216/158, vtag_in=0x0000/0x0000 in_npu=2/2, out_npu=2/2, fwd_en=0/0, qid=4/2
total session 1
```

<!-- page 267 -->
- Check the system session, when dtls-policy=ipsec-vpn to verify npu info: **flag=0x81/0x82, offload=8/8**

```
FG1K2D3I16800192 (vdom1) # diagnose sys session list
    session info: proto=6 proto_state=01 duration=7 expire=3592 timeout=3600 flags=00000000
sockflag=00000000 sockport=0 av_idx=0 use=5
    origin-shaper=
    reply-shaper=
    per_ip_shaper=
    class_id=0 ha_id=0 policy_dir=0 tunnel=/wlc-004100_0 vlan_cos=0/255
    state=log may_dirty npu f00
    statistic(bytes/packets/allow_err): org=92/2/1 reply=92/2/1 tuples=2
    tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0
    orgin->sink: org pre->post, reply pre->post dev=57->37/37->57 gwy=172.16.200.44/10.65.1.2
    hook=post dir=org act=snat 10.65.1.2:50575->172.16.200.44:5001(172.16.200.65:50575)
    hook=pre dir=reply act=dnat 172.16.200.44:5001->172.16.200.65:50575(10.65.1.2:50575)
    pos/(before,after) 0/(0,0), 0/(0,0)
    misc=0 policy_id=1 auth_info=0 chk_client_info=0 vd=1
    serial=0000a393 tos=ff/ff app_list=0 app=0 url_cat=0
    rpdb_link_id = 00000000
    dd_type=0 dd_mode=0
    npu_state=0x000c00
    npu info: flag=0x81/0x82, offload=8/8, ips_offload=0/0, epid=158/216, ipid=216/158,
vlan=0x0000/0x0000
    vlifid=216/158, vtag_in=0x0000/0x0000 in_npu=2/2, out_npu=2/2, fwd_en=0/0, qid=0/0
total session 1
```

## Improve CAPWAP stability over NAT

To minimize downtime caused by unstable Network Address Translation (NAT) device networks, you can customize an interval at which keep-alive messages are sent from FortiAPs to their managing FortiGate. Once the keep-alive message is sent, FortiAPs will not disconnect from the FortiGate even if there is a session timeout configured on the NAT device. This improves CAPWAP stability for FortiAPs that are managed by a FortiGate behind a NAT device.

**CLI syntax**

```
config wireless-controller timers
  set nat-session-keep-alive <integer>
end
```

| `set nat-session-keep-` `alive` | Maximal time in seconds between control requests sent by the managed WTP, AP, or FortiAP (0 - 255 seconds, default = 0). |
|---|---|

<!-- page 268 -->

**To configure NAT session keep-alive message - CLI**

**1.** Configure the interval at which NAT session keep-alive messages are sent in seconds.

```
config wireless-controller timers
  set nat-session-keep-alive 10
end
```

**2.** Verify the configurations on the FortiAP.

```
FortiAP-231F # cw_diag -c acs
WTP Configuration
    name
                         : FortiAP-231F
    loc
                         : N/A
    ap mode
                         : thin AP
    led state
                         : enable
    PWR LED state
                         : GREEN
                                     REASON: ACS 0 changed in DATA_CHECK state.
    poe mode cal
                         : full
    poe mode oper
                         : full
    allowaccess
                         :
    lldp enable
                         : enable
    extension info enable: enable
    radio cnt
                         : 3
    sta info
                         : 0/0
    echo-interval
                         : 30
    nat-sess-keep-alive
                         : 10
    keep-alive-interval
                         : 30
...
```

From the cwWtpd deamon output, you can see that a `FTNT_WTP_NOTIF` message is sent every 10 seconds to keep the connection alive if there is no `ECHO_REQ` sent. The timer of `FTNT_WTP_NOTIF` is 10 seconds while the timer of `ECHO_REQ` is 30 seconds.

```
[12/5/2023 7:17:46 PM] 15290.608 AC0
                                         msgType
                                                      : 3163149 FTNT_WTP_NOTIF
                                                                                    0
10.40.29.57:5246
[12/5/2023 7:17:56 PM] 15300.609 AC0
                                         msgType
                                                      : 3163149 FTNT_WTP_NOTIF
                                                                                    0
10.40.29.57:5246
[12/5/2023 7:18:02 PM] 15306.680 AC0
                                         msgType
                                                      : 13 ECHO_REQ
                                                                                    163
10.40.29.57:5246
[12/5/2023 7:18:12 PM] 15316.608 AC0
                                         msgType
                                                      : 3163149 FTNT_WTP_NOTIF
                                                                                    0
10.40.29.57:5246
[12/5/2023 7:18:22 PM] 15326.609 AC0
                                         msgType
                                                      : 3163149 FTNT_WTP_NOTIF
                                                                                    0
10.40.29.57:5246
[12/5/2023 7:18:32 PM] 15336.608 AC0
                                         msgType
                                                      : 3163149 FTNT_WTP_NOTIF
                                                                                    0
10.40.29.57:5246
[12/5/2023 7:18:32 PM] 15336.677 AC0
                                         msgType
                                                      : 13 ECHO_REQ
                                                                                    164
10.40.29.57:5246
[12/5/2023 7:18:46 PM] 15350.609 AC0
                                         msgType
                                                      : 3163149 FTNT_WTP_NOTIF
                                                                                    0
10.40.29.57:5246
```

<!-- page 269 -->
