---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Wireless network configuration"
title: "Configuring Layer 2 and Layer 3 roaming"
pages: [189, 206]
---

# Configuring Layer 2 and Layer 3 roaming

<!-- page 189 -->

Roaming is a client's ability to maintain its association while it roams from one AP to another with as little latency as possible. When a wireless client connects to an access point, the managed wireless controller maintains the client's database or information like MAC and IP addresses, security context, associated APs, and VLAN.

<!-- page 190 -->

## Layer 2 intra-controller roaming

In Layer 2 roaming, a client connected to an SSID on one FortiAP can roam to the same SSID on another FortiAP managed by the same FortiGate Wireless Controller.

In this example, there are two FortiAPs (FAP1 and FAP2) being managed by a controller and have the same SSID. The client roams from FAP1 to FAP2, maintaining the same IP address.

- If the SSID is in tunnel mode, the client maintains the same IP address when roaming between the FortiAPs.

- If the SSID is in bridge mode, the client can maintain the same IP address when the FortiAPs are in the same subnet; otherwise, the client will request a new DHCP IP if necessary.

**To configure intra-controller L2 roaming - CLI:**

**1.** Configure the L2 roaming support SSID:

```
config wireless-controller vap
  edit "l2_rm1"
    set ssid "l2.roaming"
    set passphrase
ENC
    set schedule "always"
  next
end
config system interface
  edit "l2_rm1"
    set vdom "root"
    set ip 10.40.1.1 255.255.255.0
    set allowaccess ping
    set type vap-switch
    set role lan
    set snmp-index 18
  next
end
```

**2.** Assign the L2 roaming VAP to a FortiAP:

<!-- page 191 -->

```
config wireless-controller wtp-profile
  edit "433F"
    config radio-1
      set mode disabled
    end
    config radio-2
      set band 802.11ax-5G
      set power-mode dBm
      set power-value 1
      set channel "36"
      set vap-all manual
      set vaps "l2_rm1"
    end
    config radio-3
      set mode monitor
    end
  next
end
config wireless-controller wtp
  edit "FP433FXX00000000"
    set uuid b04f1cca-8528-51ec-2dc0-c744cbef4179
    set admin enable
    set wtp-profile "433F"
    config radio-2
    end
  next
end
```

**3.** Assign the L2 roaming VAP to a second FortiAP:

```
config wireless-controller wtp-profile
  edit "831F"
    config radio-1
      set mode disabled
    end
    config radio-2
      set band 802.11ax-5G
      set channel "36" "40"
      set vap-all manual
      set vaps "l2_rm1"
    end
    config radio-3
      set mode disabled
    end
  next
end
config wireless-controller wtp
  edit "FP831FXX00000000"
    set uuid 23ed4966-af92-51ec-44e8-3c1318698661
    set admin enable
    set wtp-profile "831F"
    config radio-2
    end
  next
end
```

<!-- page 192 -->
## Layer 3 inter-controller roaming

As a wireless client roams from one department or floor to another, the design could mean that they cross a Layer 3 boundary and experience latency. This is especially noticeable when running VoIP, Video or streaming services. To support this, you can configure a wireless network to enable Layer 3 roaming between different VLANs and subnets on different Wireless Controller. A client connected to the SSID on one FortiAP can roam to the same SSID on another FortiAP managed by a different FortiGate Wireless Controller, and continue to use the same IP. When the client idles longer than a configurable amount of time (`client-idle-rehome-timeout`), the client will rehome, receive an address on the new subnet from the new FortiAP, and move to its new L3 segment.

In this Layer 3 roaming example, there are two controllers (Controller1 and Controller2) each managing a FortiAP (FAP1 and FAP2) respectively. The L3 client roams from Controller1's FAP1 to Controller2's FAP2. Both FortiAPs have the same SSID, and each FAP has the SSID tied to a different subnet. The client roams between the two FAPs and the L3 handoff is handled by Controller1 and Controller2's mobility tunnel. The client maintains the same IP address.

- Configuring L3 inter-controller roaming for tunnel mode SSIDs on page 193

- Configuring L3 inter-controller roaming for bridge mode SSIDs on page 197

## Layer 3 intra-controller roaming

A common enterprise scenario is when FortiAPs are deployed across multiple floors, with each floor using a different VLAN and IP subnet. Employees connect to a Bridge mode SSID and frequently move between floors while using applications such as VoIP or remote desktop. When a client roams to a FortiAP on another floor, it can retain its original Layer 3 connectivity and use the IP address obtained from the first AP even after they have connected to another AP, ensuring uninterrupted connectivity during the roaming process.

- Configuring L3 intra-controller roaming for bridge mode SSIDs on page 203

<!-- page 193 -->

## Configuring L3 inter-controller roaming for tunnel mode SSIDs

**To configure inter-controller L3 roaming - CLI:**

This configuration requires two FortiGate units. In order to enable L3 roaming on a VAP, both FortiGate units must have the same SSID, security, and passphrase.

The following example uses:

- AC1 as FGT40F o FAP1 as FAP433E

- AC2 as FGT81EP o FAP2 as FAP831F **1.** Configure the L3 roaming peer IP for AC1 (FGT-40F):

```
config system interface
  edit "wan"
    set vdom "root"
    set ip 10.43.1.40 255.255.255.0
    set allowaccess ping https ssh http fabric
    set type physical
    set role wan
    set snmp-index 1
  next
end
config wireless-controller inter-controller
  set l3-roaming enable
  config inter-controller-peer
    edit 1
      set peer-ip 10.43.1.81
    next
  end
end
```

**a.** Configure the `client-idle-rehome-timeout` (default is 20 seconds):

```
config wireless-controller timers
  set client-idle-rehome-timeout 20
end
```

**b.** Configure the L3 roaming support SSID:

```
config wireless-controller vap
  edit "l3_rm1"
    set ssid "l3.roaming"
    set passphrase
ENC
    set schedule "always"
    set l3-roaming enable
  next
end
config system interface
  edit "l3_rm1"
    set vdom "root"
    set ip 10.40.1.1 255.255.255.0
    set allowaccess ping
    set type vap-switch
    set role lan
    set snmp-index 18
  next
end
```

<!-- page 194 -->
**c.** Assign L3 roaming VAP to FAP433F:

```
config wireless-controller wtp-profile
  edit "433F"
    config radio-1
      set mode disabled
    end
    config radio-2
      set band 802.11ax-5G
      set power-mode dBm
      set power-value 1
      set channel "36"
      set vap-all manual
      set vaps "13_rm1"
    end
    config radio-3
      set mode monitor
    end
  next
end
config wireless-controller wtp
  edit "FP433FXX00000000"
    set uuid b04f1cca-8528-51ec-2dc0-c744cbef4179
    set admin enable
    set wtp-profile "433F"
    config radio-2
    end
  next
end
```

**2.** Configure the L3 roaming peer IP for AC2 (FGT-81EP):

```
config system interface
  edit "wan"
    set vdom "root"
    set ip 10.43.1.81 255.255.255.0
    set allowaccess ping https ssh http fabric
    set type physical
    set role wan
    set snmp-index 1
  next
end
config wireless-controller inter-controller
  set l3-roaming enable
  config inter-controller-peer
    edit 1
      set peer-ip 10.43.1.40
    next
  end
end
```

<!-- page 195 -->
**a.** Configure the `client-idle-rehome-timeout` (default is 20 seconds):

```
config wireless-controller timers
  set client-idle-rehome-timeout 20
end
```

**b.** configure the L3 roaming support SSID:

```
config wireless-controller vap
  edit "l3_rm1"
    set ssid "l3.roaming"
    set passphrase
ENC
    set schedule "always"
    set l3-roaming enable
  next
end
config system interface
  edit "l3_rm1"
    set vdom "root"
    set 10.81.2.1 255.255.255.0
    set allowaccess ping speed-test
    set type vap-switch
    set role lan
    set snmp-index 23
  next
end
```

**c.** Assign L3 roaming VAP to FAP831F:

```
config wireless-controller wtp-profile
  edit "831F"
    config radio-1
      set mode disabled
    end
    config radio-2
      set band 802.11ax-5G
      set channel "36" "40"
      set vap-all manual
      set vaps "l3_rm1"
    end
    config radio-3
      set mode disabled
    end
  next
end
config wireless-controller wtp
  edit "FP831FXX00000000"
    set uuid 23ed4966-af92-51ec-44e8-3c1318698661
    set admin enable
    set wtp-profile "831F"
    config radio-2
    end
  next
end
```

<!-- page 196 -->
**3.** Check the peer status from AC1 (FGT-40F):

```
FortiGate-40F
               # diagnose wireless-controller wlac -c ha
WC fast failover info
    mode
            :
disabled
    l3r
            :
enabled
    peer cnt:
1
              FG81EPXX00000000 10.43.1.81:5246
                                                    UP 2
```

**4.** Check the peer status from AC2 (FGT-81EP):

```
FortiGate-81E-POE # diagnose wireless-controller wlac -c ha
WC fast failover info
    mode
            :
disabled
    l3r
            :
enabled
    peer cnt:
1
              FGT40FXX00000000 10.43.1.40:5246
                                                    UP 3
```

### Understanding L3 roaming events for inter-controller L3 roaming for a tunnel mode SSID

When the wireless client is connected with "l3.roaming" on AP1 in AC1, the client receives IP 10.40.1.10 from AP1 in AC1:

```
FortiGate-40F # diagnose wireless-controller wlac -d sta online
   vf=0 wtp=2 rId=2 wlan=l3_rm1 vlan_id=0 ip=10.40.1.10 ip6=fe80::7766:7ffe:ee4d:c396
mac=a4:c3:f0:6d:69:33 vci= host=test-wifi user= group= signal=-65 noise=-95 idle=1 bw=3 use=7
chan=36 radio_type=11AC(wave2) security=wpa2_only_personal mpsk= encrypt=aes cp_authed=no l3r=1,1
10.43.1.81:5247 -- 10.43.1.40:5247 33,0 online=yes mimo=2
```

<!-- page 197 -->
When the client leaves AP1 and roams towards AP2, it connects with the same SSID "l3.roaming" on AP2. Wireless traffic passed from AP2 and is sent to AC2. Eventually the wireless traffic is transferred from AC2 to AC1 and traffic is maintained from AC1. The wireless client maintains the original IP of 10.40.1.10:

```
FortiGate-81E-POE # diagnose wireless-controller wlac -d sta online
   vf=0 wtp=3 rId=2 wlan=l3_rm1 vlan_id=0 ip=10.40.1.10 ip6=:: mac=a4:c3:f0:6d:69:33 vci= host=
user= group= signal=-66 noise=-95 idle=0 bw=2 use=7 chan=36 radio_type=11AC(wave2) security=wpa2_
only_personal mpsk= encrypt=aes cp_authed=no l3r=0,1 0.0.0.0:0 -- 0.0.0.0:0 0,0 online=yes mimo=2
```

If the wireless client idle time exceeds `client-idle-rehome-timeout`, it triggers the rehome event. The wireless client will send a DHCP request and obtain a new IP address from AC2 (10.81.2.20). Now the wireless client traffic is maintained from AC2:

```
FortiGate-81E-POE # diagnose wireless-controller wlac -d sta online
   vf=0 wtp=3 rId=2 wlan=l3_rm1 vlan_id=0 ip=10.81.2.20 ip6=:: mac=a4:c3:f0:6d:69:33 vci=
host=test-wifi user= group= signal=-65 noise=-95 idle=0 bw=0 use=6 chan=36 radio_type=11AC(wave2)
security=wpa2_only_personal mpsk= encrypt=aes cp_authed=no l3r=1,0 0.0.0.0:0 -- 0.0.0.0:0 0,0
online=yes mimo=2
```

## Configuring L3 inter-controller roaming for bridge mode SSIDs

Layer 3 roaming inter-controller topology using bridge mode SSIDs supports two roaming modes:

- **Indirect Mode** In indirect mode, the L3 handoff is handled by the mobility tunnel between the FortiGate Wireless Controllers.

- **Direct Mode** In direct mode, the two FortiAPs must be able to reach each other with no NAT in the path and the L3 handoff occurs between the FortiAPs directly.

<!-- page 198 -->

Direct mode is preferred if it is feasible in the topology.

The following configurations require dynamic user VLAN assignment by RADIUS to be configured for RADIUS users per the steps in VLAN assignment by RADIUS on page 129, specifically, configuring RADIUS user attributes that are used for the VLAN ID assignment.

**To configure Inter-Controller L3 roaming for a bridge mode SSID - CLI:**

This configuration requires two FortiGate units. In order to enable L3 roaming supported VAP, both FortiGate units must have the same SSID, security, and passphrase.

The following example uses:

- AC1 as FGT40F o FAP1 as FAP433E

- AC2 as FGT81EP o FAP2 as FAP831F **1.** Configure the L3 roaming peer IP for AC1 (FGT-40F):

```
config system interface
  edit "wan"
    set vdom "root"
    set ip 10.43.1.40 255.255.255.0
    set allowaccess ping https ssh http fabric
    set type physical
    set role wan
    set snmp-index 1
  next
end
config wireless-controller inter-controller
  set l3-roaming enable
  config inter-controller-peer
    edit 1
      set peer-ip 10.43.1.81
    next
  end
end
```

<!-- page 199 -->
**a.** Configure the `client-idle-rehome-timeout` (default is 20 seconds):

```
config wireless-controller timers
  set client-idle-rehome-timeout 20
end
```

**b.** Configure the L3 roaming support bridge mode SSID and related VLAN interface:

```
config wireless-controller vap
    edit "l3_br1"
        set ssid "L3Roaming_br1"
        set security wpa2-only-enterprise
        set auth radius
        set radius-server "wifi-radius"
        set local-bridging enable
        set schedule "always"
        set dynamic-vlan enable
        set l3-roaming enable
        set l3-roaming-mode indirect
    next
end
config system interface
    edit "lan"
        set vdom "root"
        set ip 10.40.0.1 255.255.255.0
        set allowaccess ping https ssh http fabric
        set type hard-switch
        set stp enable
        set role lan
        set snmp-index 4
    next
end
config system interface
    edit "lan_100"
        set vdom "root"
        set ip 10.43.100.1 255.255.255.0
        set allowaccess ping
        set device-identification enable
        set role lan
        set snmp-index 10
        set interface "lan"
        set vlanid 100
    next
end
```

**c.** Assign L3 roaming VAP to FAP433F:

```
config wireless-controller wtp-profile
    edit "433F"
        config radio-1
            set mode disabled
        end
        config radio-2
            set band 802.11ax-5G
            set vap-all manual
            set vaps "l3_br1"
            set channel "36"
        end
        config radio-3
            set mode disabled
        end
    next
end
config wireless-controller wtp
    edit "FP433FXX00000000"
        set uuid b04f1cca-8528-51ec-2dc0-c744cbef4179
        set admin enable
        set wtp-profile "433F"
        config radio-2
        end
    next
end
```

<!-- page 200 -->
**2.** Configure the L3 roaming peer IP for AC2 (FGT-81EP):

```
config system interface
  edit "wan1"
    set vdom "root"
    set ip 10.43.1.81 255.255.255.0
    set allowaccess ping https ssh http fabric
    set type physical
    set role wan
    set snmp-index 1
  next
end
config wireless-controller inter-controller
  set l3-roaming enable
  config inter-controller-peer
    edit 1
      set peer-ip 10.43.1.40
    next
  end
end
```

**a.** Configure the `client-idle-rehome-timeout` (default is 20 seconds):

```
config wireless-controller timers
  set client-idle-rehome-timeout 20
end
```

**b.** Configure the L3 roaming support bridge mode SSID and related VLAN interface:

<!-- page 201 -->

```
config wireless-controller vap
    edit "l3_br1"
        set ssid "L3Roaming_br1"
        set security wpa2-only-enterprise
        set auth radius
        set radius-server "wifi-radius"
        set local-bridging enable
        set schedule "always"
        set dynamic-vlan enable
        set l3-roaming enable
        set l3-roaming-mode indirect
    next
end
config system interface
    edit "lan_hw"
        set vdom "root"
        set ip 10.81.0.129 255.255.255.0
        set allowaccess ping https ssh http fabric
        set type hard-switch
        set stp enable
        set role lan
        set snmp-index 52
    next
end
config system interface
    edit "lan_100"
        set vdom "root"
        set ip 10.81.100.1 255.255.255.0
        set allowaccess ping
        set device-identification enable
        set role lan
        set snmp-index 34
        set interface "lan_hw"
        set vlanid 100
    next
end
```

**c.** Assign L3 roaming VAP to FAP831F:

```
config wireless-controller wtp-profile
    edit "831F.1"
        config radio-1
            set mode disabled
        end
        config radio-2
            set band 802.11ax-5G
            set power-level 99
            set vap-all manual
            set vaps "l3_br1"
            set channel "36" "40"
        end
        config radio-3
            set mode disabled
        end
    next
end
config wireless-controller wtp
    edit "FP831FXX00000000"
        set uuid b867ca7c-cbc5-51ec-d5ac-4a395282be68
        set admin enable
        set wtp-profile "831F.1"
        config radio-2
        end
    next
end
```

<!-- page 202 -->
**3.** Check the peer status from AC1 (FGT-40F):

```
FortiGate-40F
               # diagnose wireless-controller wlac -c ha
WC fast failover info
    mode
            : disabled
    l3r
            : enabled
    peer cnt: 1
              FG81EPXX00000000 10.43.1.81:5246
                                                    UP 0
```

**4.** Check the peer status from AC2 (FGT-81EP):

```
FortiGate-81E-POE # diagnose wireless-controller wlac -c ha
WC fast failover info
    mode
            : disabled
    l3r
            : enabled
    peer cnt: 1
              FGT40FXX00000000 10.43.1.40:5246
                                                    UP 0
```

### Understanding L3 roaming events for inter-controller L3 roaming for a bridge mode SSID

When the wireless client is connected with "L3Roaming_br1" on AP1 in AC1, the client receives IP 10.43.100.2 from AP1 in AC1, bridged to "lan_100" VLAN interface:

```
FortiGate-40F # diagnose wireless-controller wlac -d sta online
   vf=0 wtp=2 rId=2 wlan=l3_br1 vlan_id=100 ip=10.43.100.2 ip6=fe80::c84:737e:2ba0:7ae2
mac=22:cf:0e:1a:7f:d2 vci= host= user=vlan0100 group=wifi-radius signal=-67 noise=-95 idle=6 bw=0
use=6 chan=36 radio_type=11AC security=wpa2_only_enterprise mpsk= encrypt=aes cp_authed=no l3r=1,0
G=0.0.0.0:0,0.0.0.0:0-0-0 -- 0.0.0.0:0 0,0 online=yes mimo=2
```

When the client leaves AP1 and roams towards AP2, it connects with the same SSID "L3Roaming_br1" on AP2. Wireless traffic passes from AP2 and is sent to AC2. Eventually the wireless traffic is transferred from AC2 to AC1 and traffic is maintained from AC1. The wireless client maintains the original IP of 10.43.100.2:

```
FortiGate-81E-POE # diagnose wireless-controller wlac -d sta online
   vf=0 wtp=10 rId=2 wlan=l3_br1 vlan_id=0 ip=10.43.100.2 ip6=:: mac=22:cf:0e:1a:7f:d2 vci= host=
user=vlan0100 group=wifi-radius signal=-58 noise=-95 idle=1 bw=5 use=7 chan=36 radio_type=11AC
security=wpa2_only_enterprise mpsk= encrypt=aes cp_authed=no l3r=0,1 G=0.0.0.0:0,0.0.0.0:0-0-0 --
0.0.0.0:0 0,0 online=yes mimo=2
```

<!-- page 203 -->
If the wireless client idle time exceeds `client-idle-rehome-timeout`, it triggers the rehome event. The wireless client will send a DHCP request and obtain a new IP address from AC2 (10.81.100.2). Now the wireless client traffic is maintained from AC2:

```
FortiGate-81E-POE # diagnose wireless-controller wlac -d sta online
   L vf=0 wtp=10 rId=2 wlan=l3_br1 vlan_id=100 ip=10.81.100.2 ip6=fe80::c84:737e:2ba0:7ae2
mac=22:cf:0e:1a:7f:d2 vci= host= user=vlan0100 group=wifi-radius signal=-55 noise=-95 idle=3 bw=0
use=6 chan=36 radio_type=11AC security=wpa2_only_enterprise mpsk= encrypt=aes cp_authed=no l3r=1,0
G=0.0.0.0:0,0.0.0.0:0-0-0 -- 0.0.0.0:0 0,0 online=yes mimo=2
```

## Configuring L3 intra-controller roaming for bridge mode SSIDs

The FortiAP must be running firmware version 8.0.1 or later to support this feature.

You can configure wireless clients connected to a bridge mode SSID to retain their original Layer 3 network path and IP address when roaming from one AP to another AP managed by the same FortiGate. The client continues to use the IP address obtained from the first AP even after they have connected to another AP, ensuring uninterrupted connectivity during the roaming process.

Two types of roaming modes are supported: direct and indirect.

- **Direct mode** In direct mode, L3 intra-roaming traffic is forwarded directly between the APs. The APs must have L3 connectivity to communicate with one another. The traffic path goes from Client →AP2 →AP1 →local network. Direct mode is only supported with the clear text data channel.

**Indirect mode**

<!-- page 204 -->

In indirect mode, L3 intra-roaming traffic is relayed between the APs through the wireless controller, and there is no direct connectivity between the APs. The traffic path goes from Client →AP2 →Controller → AP1 →local network. Indirect mode is supported with clear text, DTLS, and IPsec VPN.

**To configure intra-controller L3 roaming for bridge mode SSIDs - CLI:**

In this example intra-controller roaming configuration, the network has been set up in direct mode. FAP1 and FAP2 are managed on the LAN1 interface.

**1.** Assign FAP1 and FAP2 to different FortiAP groups for VAP VLAN pool configuration.

```
config wireless-controller wtp-group
    edit "g.FAP1"
        set wtps "FP241KTF24009954"
    next
    edit "g.FAP2"
        set wtps "FP441KTF24000114"
    next
end
```

**2.** Configure a Bridge mode SSID with the VLAN pools you configured and then enable `l3-intra-roaming`.

```
config wireless-controller vap
    edit "l3.intra.1"
        set ssid "l3.intra.1"
        set passphrase <ssid_
password>
        set local-bridging enable
        set vlan-pooling wtp-group
        config vlan-pool
            edit 100
                set wtp-group "g.FAP1"
            next
            edit 200
                set wtp-group "g.FAP2"
            next
        end
        set l3-intra-roaming enable
    next
end
```

<!-- page 205 -->
**3.** Configure the VLAN interface based on the VAP VLAN pool configuration.

```
config system interface
    edit "lan1.100"
        set vdom "root"
        set ip 10.13.100.99 255.255.255.0
        set interface "lan1"
        set vlanid 100
    next
    edit "lan1.200"
        set vdom "root"
        set ip 10.13.200.99 255.255.255.0
        set interface "lan1"
        set vlanid 200
    next
end
```

**4.** To verify your configurations, connect a wireless client to FAP1 and then check the connection with the following commands:

- `diag wireless-controller wlac -c sta`

- `diag wireless-controller wlac -d sta online` The client should be assigned to VLAN 100 and receive an IP address (10.13.100.101).

```
  # diag wireless-controller wlac -c sta
  -------------------------------STA
                                       1----------------------------
  STA mac
                      :
  ea:6a:85:b8:09:a5
     live
                      : 85 (ts=60724)
     authed
                      :
  yes
     wtp
                      : 0-10.11.1.3:5246,1,0
     bssid
                      : 48:3a:02:6a:52:90
     cap
                      : 1011
     VLAN tag
                      : 0064 (100)
     ACL deny cnt
                      : 0
     802.11kvr
                      : 11k_capable 11v_capable
     SAE-PK
                      :
     Os Info
                      :
  -------------------------------Total
                                         1 STAs----------------------------
  # diag wireless-controller wlac -d sta online
    vf=0 mpId=0 wtp=26 rId=2 wlan=l3.intra.1 vlan_id=100 ip=10.13.100.101
  ip6=fe80::188a:aaac:a361:1d19 mac=ea:6a:85:b8:09:a5 vci= host=iPhone user= group= signal=-51
  noise=-95 idle=21 bw=0 use=5 chan=149 radio_type=11AX_5G security=wpa2_only_personal mpsk=
encrypt=aes cp_authed=no h_sta=no l3r=1,0,0,0 G-0.0.0.0:0, 0.0.0.0:0-0-0 -- H-0.0.0.0:0,
0.0.0.0:0-0-0 0,0 online=yes mimo=2
```

<!-- page 206 -->
**5.** Roam from FAP1 to FAP 2. After connecting to FAP2, check the connection again. The client should be assigned to VLAN 200 while retaining the original IP address (10.13.100.101). In the `diag wireless-controller wlac -d sta online` output, there two client entries:

- The first entry shows the client's current association to FAP2 with a VLAN ID of 200.

- The second entry shows the client's original association to FAP1 with a VLAN ID of 100.

```
# diag wireless-controller wlac -c sta
-------------------------------STA
                                      1----------------------------
STA mac
                     :
ea:6a:85:b8:09:a5
    live
                     : 39 (ts=61254)
    authed
                     :
yes
    wtp
                     : 0-10.11.1.2:5246,1,0
        hap
                     : 0-10.11.1.3:5246,1,0
    bssid
                     : 78:18:ec:62:6d:e0
    cap
                     : 1011
    VLAN tag
                     : 00c8 (200)
    ACL deny cnt
                     : 0
    802.11kvr
                     : 11k_capable 11v_capable
    SAE-PK
                     :
    Os Info
                     :
-------------------------------Total
                                        1 STAs----------------------------
# diag wireless-controller wlac -d sta online
   vf=0 mpId=0 wtp=25 rId=2 wlan=l3.intra.1 vlan_id=200 ip=10.13.100.101 ip6=::
mac=ea:6a:85:b8:09:a5 vci= host= user= group= signal=-56 noise=-95 idle=5 bw=67 use=5 chan=153
radio_type=11AX_5G security=wpa2_only_personal mpsk= encrypt=aes cp_authed=no h_sta=no(HG)
l3r=1,0,0,1 G-0.0.0.0:0, 0.0.0.0:0-0-0 -- H-0.0.0.0:0, 10.11.1.3:49418-1-0 0,0 online=yes
mimo=2
   vf=0 mpId=0 wtp=26 rId=2 wlan=l3.intra.1 vlan_id=100 ip=10.13.100.101
ip6=fe80::188a:aaac:a361:1d19 mac=ea:6a:85:b8:09:a5 vci= host=iPhone user= group= signal=-59
noise=-95 idle=14 bw=411 use=4 chan=149 radio_type=11AX_5G security=wpa2_only_personal mpsk=
encrypt=aes cp_authed=no h_sta=yes(HH) l3r=1,0,0,0 G-0.0.0.0:0, 0.0.0.0:0-0-0 -- H-0.0.0.0:0,
0.0.0.0:0-0-0 0,0 online=yes mimo=2
```
