---
product: "FortiAP"
version: "7.6.8"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/2eef3613-d7cf-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-7.6.8-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/7.6.8/fortiwifi-and-fortiap-configuration-guide"
chapter: "IoT services"
title: "LTE eSIM provisioning"
pages: [459, 463]
---

# LTE eSIM provisioning

<!-- page 459 -->

The FortiAP must be running firmware version 8.0.1 or later to support this feature.

Select FortiAP models (such as FortiAP-222KL) have an embedded LTE/eSIM module which can be used as a cellular backhaul when a traditional wired WAN connection is unavailable or impractical. This allows the FortiAP to provide both Wi-Fi access and cellular WAN connectivity. It is useful for remote branches, temporary sites,

<!-- page 460 -->

retail locations, construction sites, and other locations where installing a wired Internet connection is inconvenient.

Use the following syntax to configure a LTE connections and parameters.

```
config wireless-controller wtp-profile
  edit <name>
    set apcfg-lte [enable | disable]
    set apcfg-lte-apn {string}
    set apcfg-lte-ip-type [ipv4 | ipv6]
    set apcfg-lte-auth-type [none | PAP | CHAP | auto]
    set apcfg-lte-auth-username {username}
    set apcfg-lte-auth-password {password}
  next
end
```

| `apcfg-lte` | Enable/disable AP local LTE configuration (default = disable). |
|---|---|
| `apcfg-lte-apn` | APN (Access Point Name) of LTE configuration. |
| `apcfg-lte-ip-type` | LTE IP Type (default = ipv4). • `ipv4` • `ipv6` |
| `apcfg-lte-auth-type` | LTE Authentication Type (default = none). • `none` • `PAP` • `CHAP` • `auto` |
| `apcfg-lte-auth-username` | Username of LTE Authentication. |
| `apcfg-lte-auth-password` | Password of LTE Authentication. |

**To configure LTE eSIM in a FortiAP profile:**

**1.** From the FortiOS CLI, enable `apcfg-lte` and configure the LTE parameters.

```
config wireless-controller wtp-profile
     edit "FAP222KL-default"
        config platform
            set type 222KL
        end
        set apcfg-lte enable
        set apcfg-lte-apn "wbdata"
        set apcfg-lte-auth-type PAP
        set apcfg-lte-auth-username "lteuser"
        set apcfg-lte-auth-password ENC
    next
end
```

**2.** Assign the profile to a FortiAP.

<!-- page 461 -->

```
config wireless-controller wtp
    edit "F222KLTF25000038"
        set admin enable
        set wtp-profile "FAP222KL-default"
    next
end
```

**To verify the LTE configurations:**

**1.** From the FortiGate, verify the configurations have been applied. **a.** Use the following command to verify LTE configurations are applied:

```
# diagnose wireless-controller wlac -c wtpprof FAP222KL-default
…
    apcfg-lte
                        : enabled
    apcfg-lte-apn
                        : wbdata
    apcfg-lte-ip-type
                        : IPv4
    apcfg-lte-auth-type : PAP
    apcfg-lte-auth-username : lteuser
apcfg-lte-auth-password csum : 0x58a6
…
```

**b.** Verify that the uplink status shows as LTE:

```
# diagnose wireless-controller wlac -c wtp F222KLTF25000038
…
  uplink status:
                 lte0 carrier=1, speed=0, duplex=
…
```

**2.** Verify the configurations have been applied to the FortiAP. **a.** FortiAP saves the received LTE configurations in local storage so that LTE parameters persist if the FortiAP reboots or power cycles.

```
FortiAP-222KL # cfg -s
…
WANLAN_MODE:=LTE
LTE_APN:=wbdata
LTE_IP_TYPE:=0
LTE_AUTH_TYPE:=1
LTE_AUTH_USERNAME:=lteuser
LTE_AUTH_PASSWD_ENC:=*
…
```

**b.** Verify the `cw_diag` command shows the LTE configuration:

```
FortiAP-222KL # cw_diag -c wtp-cfg
…
lte0: carrier=1, speed=0, duplex=
…
```

**c.** Verify that the LTE interface is created on the FortiAP:

<!-- page 462 -->

```
FortiAP-222KL # ifconfig lte0
lte0
            If index: 82 Link encap:UNSPEC  HWaddr 00-00-00-00-00-00-00-00-00-00-00-00-00-
00-00-00
            inet6 addr: fe80::cdea:6aaa:69b1:6d1/64 Scope:Link
            UP POINTOPOINT RUNNING NOARP MULTICAST  MTU:1500  Metric:1
            RX packets:0 errors:0 dropped:0 overruns:0 frame:0
          TX packets:10 errors:0 dropped:0 overruns:0 carrier:0
            collisions:0 txqueuelen:1000
            RX bytes:0 (0.0 B)  TX bytes:3280 (3.2 KiB)
```

<!-- page 463 -->
