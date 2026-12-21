---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "FortiWiFi unit as a wireless client"
title: "Configuring a FortiWiFi unit to run in concurrent AP and wireless client mode"
pages: [460, 462]
---

# Configuring a FortiWiFi unit to run in concurrent AP and wireless client mode

<!-- page 460 -->

FortiWiFi 80F/81F-2R-XX models support concurrent AP and Client mode. When the FortiWiFi is configured to run in wireless client mode and the FortiWiFi local radio connects to a third-party SSID, the local radio can concurrently operate in AP mode to provide service to wireless clients.

**To configure concurrent AP and wireless client mode - CLI:**

**1.** Configure the FortiWiFi unit to operate in client mode.

```
config system global
  set wireless-mode client
end
```

**2.** Connect to a third-party SSID, in this example FOS_101F_psk.

```
config system interface
  edit "wifi"
      config wifi-networks
        edit 1
          set wifi-ssid "FOS_101F_psk"
          set wifi-passphrase *
        next
      end
  next
end
```

Optionally, you can configure the wireless client to use a static IP or DHCP by modifying the addressing mode of the WiFi interface:

```
config system interface
  edit "wifi"
    set vdom "root"
    set mode static # For static IP. Use “set mode dhcp” for DHCP
    set ip 10.20.80.3 255.255.255.0 # For static IP only
    set allowaccess ping fabric
    set type wireless
    config wifi-networks
      edit 1
        set wifi-ssid "FOS_101F_psk"
        set wifi-passphrase *
      next
    end
  next
end
```

<!-- page 461 -->
**3.** Verify the connection between the local radio and the third-party SSID with `diag wireless-controller` `wlsta cfg`.

```
FortiWiFi-81F-2R-POE # diagnose wireless-controller wlsta cfg
STA intf
                name: wlan17
              status: up
                  ip: 192.168.81.2
                 mac: d4:76:a0:18:e0:8f
        auto connect: yes
           auto save: no
             ap band: any
    wifi network cnt: 1
                   1: FOS_101F_psk, 8, 1
           connected: FOS_101F_ psk
```

**4.** Verify the local radio status when working in AP mode with `diag wireless-controller wlac -c wtp`.

```
FortiWiFi-81F-2R-POE # diagnose wireless-controller wlac -c wtp FW81FP-WIFI0 | grep connection
connection state : Connected
```

The FortiWiFi unit can now operate in both AP mode and client mode.

**To configure VAP and SSID interfaces on the FortiWiFi local radio profile - CLI:**

By default, the FortiWiFi local radio has a FWF-default profile; no other profiles can be applied to the local radio. You can modify the band, channel, and SSID selections in the FWF-default profile to apply to the local radio. Wireless clients that connect to the local radio are subject to the FortiWiFi firewall policies.

**1.** Create a new VAP interface and select it in the FWF-default profile.

```
config wireless-controller vap
  edit "wifi1"
    set ssid "FOS_lab_psk"
    set passphrase *
  next
end
config wireless-controller wtp-profile
  edit "FWF-default"
    config radio-1
      set vap-all manual
      set vaps "wifi1"
    end
    config radio-2
      set vap-all manual
      set vaps "wifi1"
    end
  next
end
```

The local radio applies the profile setting when broadcasting SSIDs. **2.** Verify that these settings are applied with `diag wireless-controller wlac -c wtp`. **3.** Create a firewall policy from "wifi1" to the "internal" interface to allow wireless clients to pass traffic from the unit.

<!-- page 462 -->

```
config firewall policy
  edit 1
    set name "wifi1"
    set uuid e0140546-1d0d-51ee-da6c-53fb724051ac
    set srcintf "wifi1"
    set dstintf "internal"
    set action accept
    set srcaddr "all"
    set dstaddr "all"
    set schedule "always"
    set service "ALL"
    set nat enable
  next
end
```

**4.** Connect a wireless client through the local radio of the FortiWiFi and verify that it has the correct IP and can pass traffic to the Internet with `diagnose wireless-controller wlac -d sta online`.

```
FortiWiFi-81F-2R-POE # diagnose wireless-controller wlac -d sta online
   vf=0 mpId=0 wtp=1 rId=2 wlan=wifi1 vlan_id=0 ip=10.10.80.2 ip6=:: mac=f8:e4:e3:d8:5e:af
vci= host=WiFi-Client-2 user= group= signal=-45 noise=-95 idle=0 bw=0 use=5 chan=108 radio_
type=11AX_5G security=wpa2_only_personal mpsk= encrypt=aes cp_authed=no l3r=1,0
G=0.0.0.0:0,0.0.0.0:0-0-0 -- 0.0.0.0:0 0,0 online=yes mimo=2
```
