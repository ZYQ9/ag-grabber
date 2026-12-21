---
product: "FortiAP"
version: "7.6.8"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/2eef3613-d7cf-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-7.6.8-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/7.6.8/fortiwifi-and-fortiap-configuration-guide"
chapter: "IoT services"
title: "Override BLE profiles from WTP profiles and group"
pages: [443, 450]
---

# Override BLE profiles from WTP profiles and group

<!-- page 443 -->

For FortiOS 7.2.5 and later and 7.4.1 and later, you can override the BLE major and minor IDs set in the BLE profile by making configurations directly to the WTP profile and group settings. This simplifies Bluetooth Low Energy (BLE) iBeacon provisioning for RTLS deployments.

<!-- page 444 -->

The BLE major ID can be set in WTP settings and WTP group settings as well as in the BLE profile settings.

- 

The BLE minor ID can be set in WTP settings and in the BLE profile settings.

- 

**To set BLE major and minor IDs from the WTP settings:**

The BLE major ID set in the WTP settings overrides the ID set in the WTP group and the BLE profile.

The BLE minor ID set in the WTP settings overrides the ID set in the BLE profile.

```
config wireless-controller wtp
  edit < FortiAP-serial-number >
    set ble-major-id < ID >
    set ble-minor-id < ID >
  next
end
```

**To set BLE major IDs from the WTP group settings:**

The BLE major ID set in the WTP group settings overrides the ID set in the BLE profile.

```
config wireless-controller wtp-group
  edit < FortiAP-group-name >
    set ble-major-id < ID >
    set wtps < FortiAP-serial-number-1 > < FortiAP-serial-number-2 > ...
  next
end
```

## BLE Real-Time-Location Services

The FortiOS WiFi Controller supports BLE-based Real-Time Location Service (RTLS) for Pole Star and Evresys platforms.

- **Pole Star NAO Cloud service integration** Managed FortiAP units can be configured to scan Pole Star BLE asset tags and send the scanned data to the Pole Star's NAO Cloud. This enables wearable devices with BLE asset tags to communicate with FortiAPs via their built-in Bluetooth radios. The data forwarded to the cloud service is processed by Pole Star and analytics are generated to map the location of each asset.

- **Evresys RTLS solution**

<!-- page 445 -->

Managed FortiAP units can be configured to support the Evresys RTLS platform.

Once you configure a BLE profile, you can apply it to a FortiAP profile. From the FortiAP profile, you can select the BLE-RTLS platform you want and configure RTLS settings.

**To configure a BLE profile - CLI:**

```
config wireless-controller ble-profile
  edit "ExampleBLEProfile"
    set ble-scanning enable
    set scan-type passive
    set scan-period 1000
    set scan-interval 30
    set scan-window 30
  next
end
```

| `scan-type` | There are two types of scanning; active and passive. • Active BLE scanning: Send a scan request for additional information from the advertiser. • Passive BLE scanning: Only receive data from the advertising device. Scan Type (default = active). |
|---|---|
| `scan-threshold` | Enter a minimum signal level/threshold in dBm required for the AP to report detected BLE device (-95 to -20, default = -90). |
| `scan-period` | The scan period is the total time for each round. Enter an integer value from <1000> to <10000> (default = <4000>). |
| `scan-time` | The scan time is the duration in which the device stays in the scanning state. Enter an integer value from <1000> to <10000> (default = <1000>). |
| `scan-interval` | The scan interval is the interval between the start of two consecutive scan windows. Enter an integer value from <10> to <1000> (default = <50>). |
| `scan-window` | The scan window is the duration the Link layer scans on one channel. Enter an integer value from <10> to <1000> (default = <50>) |

**To configure BLE location-based services - CLI:**

Once you configure a BLE profile, you must apply the BLE profile to a FortiAP profile and then configure BLE-RTLS settings under location-based services (LBS) in the wtp-profile.

```
config wireless-controller wtp-profile
  edit "FAP431G-default"
    config platform
      set type 431G
    end
    set ble-profile "ExampleBLEProfile"
    set handoff-sta-thresh 55
    config radio-1
      set band 802.11ax,n,g-only
    end
    config radio-2
      set band 802.11ax-5G
      set channel-bonding 40MHz
    end
    config radio-3
      set band 802.11ax-6G
      set channel-bonding 160MHz
    end
    config lbs
      set ble-rtls evresys
      set ble-rtls-server-fqdn "stg-example.com"
      set ble-rtls-server-path "/"
      set ble-rtls-server-token "qmgithsktugh8plemchaqw"
      set ble-rtls-accumulation-interval 1
      set ble-rtls-reporting-interval 1
      set ble-rtls-asset-uuid-list1 "b0000a00-0ad1-000b-b00a-0000e00c0000"
      set ble-rtls-asset-addrgrp-list "ble-test"
    end
  next
end
```

<!-- page 446 -->
| `ble-rtls` | Set BLE Real Time Location Service (RTLS) support (default = none). • `none` • `polestar` • `evresys` |
|---|---|
| `ble-rtls-protocol` | Select the protocol to report Measurements, Advertising Data, or Location Data to Cloud Server (default = WSS). |
| `ble-rtls-server-` `fqdn` | FQDN of BLE Real Time Location Service (RTLS) Server. |
| `ble-rtls-server-` `path` | Path of BLE Real Time Location Service (RTLS) Server. |
| `ble-rtls-server-` `token` | Access Token of BLE Real Time Location Service (RTLS) Server. |
| `ble-rtls-server-` `port` | Port of BLE Real Time Location Service (RTLS) Server (default = 443). |
| `ble-rtls-` `accumulation-` `interval` | Time that measurements should be accumulated in seconds (default = 2). |
| `ble-rtls-` `reporting-` `interval` | Time between reporting accumulated measurements in seconds (default = 2). |
| `ble-rtls-asset-` `uuid-list1` | Tags and asset UUID list 1 to be reported (string in the format of 'XXXXXXXX-XXXX- XXXX-XXXX-XXXXXXXXXXXX'). |
| `ble-rtls-asset-` `uuid-list2` | Tags and asset UUID list 2 to be reported (string in the format of 'XXXXXXXX-XXXX- XXXX-XXXX-XXXXXXXXXXXX'). |
| `ble-rtls-asset-` `uuid-list3` | Tags and asset UUID list 3 to be reported (string in the format of 'XXXXXXXX-XXXX- XXXX-XXXX-XXXXXXXXXXXX'). |
| `ble-rtls-asset-` `uuid-list4` | Tags and asset UUID list 4 to be reported (string in the format of 'XXXXXXXX-XXXX- XXXX-XXXX-XXXXXXXXXXXX'). |
| `ble-rtls-asset-` `addrgrp-list` | Tags and asset `addrgrp` list to be reported. The `ble-asset-addrgrp-list` setting uses a FortiOS firewall address group to include MAC addresses of BLE tags. Either individual MAC address or MAC address range can be supported. For example: `config firewall addrgrp` `edit "pole-grp"` `set member "addr-01" "addr-05"` `next` `end` `config firewall address` `edit "addr-01"` `set type mac` `set macaddr "ee:0f:4d:00:11:22"` `next` `edit "addr-05"` `set type mac` `set macaddr "ee:0f:4d:00:00:00-ff:ff:ff:00:00:00"` `next` |

<!-- page 447 -->

**To verify BLE-RTLS configurations in the FortiGate:**

```
FortiGate-301E (vdom1) (Interim)# diagnose
                                            wireless-controller wlac -c wtpprof
WTPPROF (002/002) vdom,name: vdom1, Evresys
platform
                 : FAP433F.
…
    lbs ble-rtls
                     : Evresys, stg-example.com:443 WSS /,qmgithsktugh8plemchaqw 1 1 ble-test
        ble-rtls uuid 1
                           : b0000a00-0ad1-000b-b00a-0000e00c0000
                     : b0000a00-0ad1-000b-b00a-0000e00c0000 - ffffffff-ffff-ffff-ffff-ffffffffffff
        ble-rtls uuid 2
                           :
                     : 00000000-0000-0000-0000-000000000000 - 00000000-0000-0000-0000-000000000000
        ble-rtls uuid 3
                           :
                     : 00000000-0000-0000-0000-000000000000 - 00000000-0000-0000-0000-000000000000
        ble-rtls uuid 4
                           :
                     : 00000000-0000-0000-0000-000000000000 - 00000000-0000-0000-0000-000000000000
```

**To verify FortiAP can receive BLE-RETLS related configurations from FortiGate:**

```
# cw_diag -c ble-config
WTP Bluetooth Low Energy Configuration:
        ble scan report interval
                                  : 30
        advertising
                                  :
        ibeacon_uuid
                                  : 00000000-0000-0000-0000-000000000000
        major ID
                                  : 0
        minor ID
                                  : 0
        eddystone namespace ID
                                  :
        eddystone instance ID
                                  :
        eddystone URL
                                  :
        txpower
                                  : 0
        beacon interval
                                  : 100
        ble scanning
                                  : enabled (mode=passive,thresh=-
90,period=1000,time=1000,intv=30,wind=30)
BLE address: c4:39:8f:ef:5b:67
BLE oper pid: 17473
BLE conf pid: 17473
# cw_diag -c ble-rtls
BLE RTLS Config:
   ble_rtls_type = Evresys
   ble_rtls_proto = WSS
   ble_rtls_server_fqdn = stg-example.com
   ble_rtls_server_path = /
   ble_rtls_server_token = qmgithsktugh8plemchaqw
   ble_rtls_server_port = 443
   ble_rtls_acc_intv = 1
   ble_rtls_rpt_intv = 1
   ble_rtls_addrgrp_uuid_policy = allow
       B001 b0000a00-0ad1-000b-b00a-0000e00c0000 - ffffffff-ffff-ffff-ffff-ffffffffffff
   ble_rtls_addrgrp_policy = allow
       S002 00:a0:50:ef:57:06
   ble_rtls_ble_dev_max_rpt = 128
   ble_rtls_ble_dev_max_batch = 64
```

<!-- page 448 -->
## Eddystone BLE beacon profile integration

Eddystone is Google's BLE beacon profile that can be used to identify groups of devices and individual devices.

Use the following syntax to configure a BLE profile that integrates Eddystone. Once you configure the BLE profile, you must then assign it to a FortiAP profile.

**To configure BLE profiles for Eddystone - CLI:**

```
config wireless-controller ble-profile
   edit <name>
      set comment <comment>
      set advertising {ibeacon | eddystone-uid | eddystone-url}
      set ibeacon-uuid <uuid>
      set major-id <0 - 65535> - (default = 1000)
      set minor-id <0 - 65535> - (default = 1000)
      set eddystone-namespace <10-byte namespace>
      set eddystone-instance <device id>
      set eddystone-url <url>
      set txpower <0 - 12> - (default = 0)
      set beacon-interval <40 - 3500> - (default = 100)
      set ble-scanning {enable | disable} - (default = disable)
   next
end
```

<!-- page 449 -->
Note that `txpower` determines the transmit power level on a scale of 0-12:

| **0:** -21 dBm | **1:** -18 dBm | **2:** -15 dBm | **3:** -12 dBm | **4:** -9 dBm |
|---|---|---|---|---|
| **5:** -6 dBm | **6:** -3 dBm | **7:** 0 dBm | **8:** 1 dBm | **9:** 2 dBm |
| **10:** 3 dBm | **11:** 4 dBm | **12:** 5 dBm |  |  |

<!-- page 450 -->
