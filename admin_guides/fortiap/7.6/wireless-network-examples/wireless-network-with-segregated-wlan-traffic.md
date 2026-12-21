---
product: "FortiAP"
version: "7.6.8"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/2eef3613-d7cf-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-7.6.8-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/7.6.8/fortiwifi-and-fortiap-configuration-guide"
chapter: "Wireless network examples"
title: "Wireless network with segregated WLAN traffic"
pages: [422, 427]
---

# Wireless network with segregated WLAN traffic

<!-- page 422 -->

This example uses FortiAPs operating in WAN-LAN mode to segregate local LAN. When implemented, wired clients on the LAN port and wireless clients on the SSID remain within the same layer-2 bridge. Clients can continue to send and receive data traffic through the same VLAN segment of the FortiAP WAN port, however, their local traffic is segregated from the FortiAP's WAN side.

For more information on configuring a FortiAP to operate in WAN-LAN mode, see Configuring a port to WAN-LAN operation mode on page 253

<!-- page 423 -->

## Example configuration

In this example, the customer has two separate networks: CORP and INT. They want to deploy dual LAN FortiAP units and connect the LAN1 port to the CORP network and the LAN2 port to the INT network.

- Both networks have their own switches, routers, firewalls, policies, and ingress/egress to the internet.

- The FortiGate on the CORP network manages all FortiAPs, with the FortiAPs broadcasting all necessary SSIDs.

- The FortiAP LAN2 port bridges to INTwifi (Standalone mode), it connects to the INT switch and INT wired network to provide DHCP, gateway, and traffic routing.

The CORP network is a typical WLAN and LAN network. This example focuses on configuring the INT network.

**To configure a network for LAN segregation:**

**1.** Configure the bridge-mode VAP for LAN segregation:

```
config wireless-controller vap
  edit "INT"
    set ssid "INTwifi"
    set passphrase ENC *
    set local-standalone enable
    set local-lan-partition enable
    set local-bridging enable
    set local-authentication enable
    set schedule "always"
    set vlanid 100
  next
end
```

<!-- page 424 -->
- `local-lan-partition` is only applicable when `local-bridging` and `local-standalone` mode are enabled in the VAP.

- `vlanid` is used to distinguish the VLAN segregated from the FortiAP WAN port. The SSID and LAN local bridge traffic has no VLAN tag.

**2.** Configure the FortiAP unit to operate in WAN-LAN mode, and then bridge the LAN port to the bridge mode VAP. For more information, see Configuring a port to WAN-LAN operation mode on page 253

- From the FortiGate, make the following configurations to bridge the LAN port to the bridge mode VAP:

```
config wireless-controller wtp-profile
  edit "431F"
    config platform
      set type 431F
      set ddscan enable
    end
    set wan-port-mode wan-lan
    config lan
      set port-mode bridge-to-ssid
      set port-ssid "INT"
    end
    set handoff-sta-thresh 55
    config radio-1
      set mode disabled
    end
    config radio-2
      set band 802.11a 802.11n-5G 802.11ac-5G 802.11ax-5G
      set channel-bonding 40MHz
      set vap-all manual
      set vaps "INT" "wifi.fap.01"
      set channel "40"
    end
    config radio-3
      set mode monitor
    end
  next
end
```

- From the FortiAP, configure the FortiAP to operate in WAN-LAN mode:

```
FortiAP-431F # cfg –a WANLAN_MODE=WAN-LAN
FortiAP-431F # cfg –c
```

**3.** Log into the FortiAP CLI to verify the changes have been successfully made.

```
FortiAP-431F # wcfg
WTP Configuration
    name
                                  : FortiAP-431F
    ......
    LAN mode
                             : WAN LAN, ESL
    ESL ses-imagotag
                          : scd disabled, conn_state tcp-conn-down compliance level 2, chan
127, power A, coex 0, apc :0, tls cert enabled fqdn disabled
    LAN port cnt
                             : 2
            port1-cfg
                             : BR-TO-SSID(3) 0 84:39:8f:88:5d:61 ssid=INTwifi
                                                                                      vlan_
tag=0064 flags=0000402b lsw lbr loc_auth st lan_loc
            port2-cfg
                             : offline
                                         (0)
    encrypt_key[0-15]
                             : 16-fa-3b-ec-f7-b5-10-2e-d7-7b-a3-f5-e9-e8-a5-10
    encrypt_key[16-31]
                             : ca-28-cc-4f-c1-85-d9-18-0b-a8-9a-1a-cc-6e-9a-f2
    syslog conf
                             : disabled server=0.0.0.0():0 log-level=0
```

<!-- page 425 -->
**4.** Verify the settings from the client side: **a.** Connect a Wi-Fi client (MAC 1c:87:2c:b7:bc:cc) to the INTwifi SSID. Since there is a DHCP server in the INT network, it can assign an IP address to the Wi-Fi client. **b.** Connect another client (MAC 54:27:1e:e6:43:a7) to the wifi-ssid.fap.01 SSID, the traffic of which is routed through the FortiAP WAN port. **c.** Verify the client status in FortiAP:

```
FortiAP-431F # usta
WTP daemon STA info:
  1/2
        1c:87:2c:b7:bc:cc 00:00:00:00:00:00 vId=100
                                                    type=wl----sta,loc-auth
vap=wlan11,INTwifi(100) mpsk=
                               ip=10.100.101.22/1
                                                  mimo=3 host=wifi1-fap-robot vci=
os=Linux
                          ip6=fe80::1e87:2cff:feb7:bccc/3 rx=20
                          replycount=0000000000000002
  2/2
        54:27:1e:e6:43:a7 00:00:00:00:00:00 vId=0
                                                    type=wl----sta,
                                                                     vap=wlan10,wifi-
ssid.fap.01(0) mpsk=
                      ip=10.10.100.22/1
                                         mimo=1 host=wifi2-fap-robot vci= os=Linux
                          replycount=0000000000000002
```

**5.** Verify that the connected clients can ping the correct networks. **a.** Log into a client on the INTwifi network, and run the following command:

```
wifi1-fap-robot:~# ifconfig
wlan0: flags=4163<UP,BROADCAST,RUNNING,MULTICAST>
                                                  mtu 1500
        inet 10.100.101.22
                            netmask 255.255.255.0
                                                  broadcast 10.100.101.255
        inet6 fe80::1e87:2cff:feb7:bccc
                                         prefixlen 64
                                                      scopeid 0x20<link>
        ether 1c:87:2c:b7:bc:cc
                                 txqueuelen 1000
                                                 (Ethernet)
        RX packets 1421
                         bytes 146158 (146.1 KB)
        RX errors 0
                     dropped 0
                                overruns 0
                                            frame 346
        TX packets 1931
                         bytes 164133 (164.1 KB)
        TX errors 0
                     dropped 0 overruns 0
                                           carrier 0
                                                     collisions 0
        device interrupt 17
```

**b.** Verify that the INTwifi client can ping LAN PC in the INT network (subnet 10.100.101.0/24).

```
root@wifi1-fap-robot:~# ping 10.100.101.20
PING 10.100.101.20 (10.100.101.20) 56(84) bytes of data.
64 bytes from 10.100.101.20: icmp_seq=1 ttl=64 time=5.88 ms
```

**c.** Verify that the INTwifi client cannot reach CORP network (subnet 10.10.100.0/24) or the other way around.

<!-- page 426 -->

```
root@wifi1-fap-robot:~# ping 10.10.100.22
PING 10.10.100.22 (10.10.100.22) 56(84) bytes of data.
From 10.100.101.1 icmp_seq=1 Destination Net Unreachable
```

<!-- page 427 -->
