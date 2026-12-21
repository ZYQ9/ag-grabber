---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "IoT services"
title: "Location-based services"
pages: [478, 486]
---

# Location-based services

<!-- page 478 -->

FortiOS supports location-based services by collecting information about WiFi devices near FortiAPs, even if the devices do not associate with the network.

WiFi devices broadcast packets as they search for available networks. The FortiGate WiFi controller can collect information about the interval, duration, and signal strength of these packets. Through FortiPresence, you can use this information to track and analyze the movements of the device owner. FortiPresence processes the data and displays it in an analytics dashboard. The device owners are not personally identified, each is known only by the MAC address of their WiFi device.

After enabling location tracking on the FortiGate unit, you can confirm that the feature is working by using a specialized diagnostic command to view the raw tracking data.

FortiOS also supports automatic FortiAP positioning using Location Wireless Interface (see Configuring automated FortiAP location positioning on page 479).

## Pole Star location-based services

Managed FortiAP units can be configured to scan Pole Star BLE asset tags and send the scanned data to the Pole Star's NAO Cloud. This enables wearable devices with BLE asset tags to communicate with FortiAPs via their built-in Bluetooth radios. The data forwarded to the cloud service is processed by Pole Star and analytics are generated to map the location of each asset.

For more information, see BLE Real-Time-Location Services on page 472

## Configuring location tracking

You can enable location tracking in any FortiAP profile by setting the `station-locate` field to `enable`. You can also enable enhanced location accuracy through the 802.11mc Wi-Fi protocol.

**To enable location tracking - CLI:**

```
config wireless-controller wtp-profile
   edit "FAP220B-locate"
      set ap-country US
      config platform
         set type 220B
      end
      config lbs
         set station-locate enable
      end
   end
```

<!-- page 479 -->
### Automatic deletion of outdated presence data

The FortiGate generates a log entry only the first time that station-locate detects a mobile client. No log is generated for clients that have been detected before. To log repeat client visits, previous station presence data must be deleted (flushed). The sta-locate-timer can flush this data periodically. The default period is 1800 seconds (30 minutes). The timer can be set to any value between 1 and 86400 seconds (24 hours). A setting of 0 disables the flush, meaning a client is logged only on the very first visit.

The timer is one of the wireless controller timers and it can be set in the CLI. For example:

```
config wireless-controller timers
   set sta-locate-timer 1800
end
```

To avoid the duplication of logs, set the sta-locate-timer value to be more that the sta-capability-timer value (default 30 seconds).

## Configuring automated FortiAP location positioning

You can configure automated FortiAP location positioning to enable a FortiAP to determine its geographic location. This automated location positioning system uses the following three methods listed in order of priority:

**1. User input (Static LoWi):** The manual user-configured location on the controller. **2. GPS input:** Coordinates obtained from the AP's built-in GNSS system. **3. Location Wireless Interface (LoWi) calculation:** Automatic position calculation using Wi-Fi RTT measurements defined in IEEE 802.11mc. This setup needs at least 4 responder APs and 1 initiator AP (5 APs in total) to thoroughly run the whole LoWi calculation. The LoWi calculation process enables an initiator AP to estimate its location through 3D trilateration, measuring the distance to nearby responder APs that already have known positions. This allows for automated AP location discovery when GPS or manual configuration is unavailable, and can determine AP coordinates using existing Wi-Fi infrastructure without requiring additional positioning hardware. Certain regulatory environments, such as AFC requirements for wireless devices, increasingly require accurate device positioning.

If the user inputted information (Static LoWi) is not used, then the FortiAP uses the GPS coordinates, if available. If the GPS coordinates are not available, then the FortiAP uses the LoWi-based position calculation.

<!-- page 480 -->

**To manually configure the static LoWi position of a FortiAP:**

**1.** Manually configure the static LoWi position of an individual FortiAP:

```
config wireless-controller wtp
  edit "FP431GTY23049984"
    set static-lowi enable
    set static-lowi-lat "49"
    set static-lowi-lon "-123"
    set static-lowi-alt 33
    set static-lowi-lat-err 9
    set static-lowi-lon-err 10
    set static-lowi-alt-err 21
  next
end
```

| `static-lowi` | Enable or disable the static LoWi position of the FortiAP. • `enable`: Enable static LoWi position of the FortiAP. • `disable`: Disable static LoWi position of the FortiAP. |
|---|---|
| `static-lowi-la` | Set the static LoWi latitude position of the AP (between -90 and 90 degrees). |
| `static-lowi-lon` | Set the static LoWi longitude position of the AP (between -180 and 180 degrees). |
| `static-lowi-alt` | Set the static LoWi altitude position of the AP in meters (between 0 and 500 meters). |
| `static-lowi-lat-` `err` | Set the expected position error tolerance of the static LoWi latitude for the AP (between 0 and 50 meters). |
| `static-lowi-lon-` `err` | Set the expected position error tolerance of the static LoWi longitude for the AP (between 0 and 50 meters). |
| `static-lowi-alt-` `err` | Set the expected position error tolerance of the static LoWi altitude for the AP (between 0 and 50 meters). |

**2.** To verify the position has been configured, enter the following diagnose command:

`diagnose wireless-controller wlac -c wtp <FAP SN>`

```
diagnose wireless-controller wlac -c wtp FP431GTY23049984
    ...
    lowi-pos-type : static
    lowi-lat : 49.00000000(d) +/- 9(m)
    lowi-lon : -123.00000000(d) +/- 10(m)
    lowi-alt : 33(m) +/- 21(m)
    ...
```

**To show the GPS coordinates of a FortiAP model with a built-in GNSS:**

**1.** Enter the following diagnose command:

`diagnose wireless-controller wlac -c wtp <FAP SN>`

<!-- page 481 -->

```
diagnose wireless-controller wlac -c wtp FP441KTF23001330
... ...
    lowi-pos-type : gps
    lowi-lat : 49.25930000(d) +/- 4(m)
    lowi-lon : -123.01158500(d) +/- 4(m)
    lowi-alt : 23(m) +/- 17(m)
... ...
```

**To view the GPS coordinates of a FortiAP model with a built-in GNSS:**

**1.** Enter the following diagnose command:

`diagnose wireless-controller wlac -c wtp <FAP SN>`

```
diagnose wireless-controller wlac -c wtp FP441KTF23001330
... ...
    lowi-pos-type : gps
    lowi-lat : 49.25930000(d) +/- 4(m)
    lowi-lon : -123.01158500(d) +/- 4(m)
    lowi-alt : 23(m) +/- 17(m)
... ...
```

**To configure LoWi position calculation using 802.11mc:**

In this scenario, the AP location is calculated using LoWi trilateration based on 802.11mc RTT measurements between neighboring FortiAPs. This example uses 4 responder APs that already have a known location and 1 initiator AP.

**1.** Configure a FortiAP profile for the responder role and enable `80211mc` in the 5GHz radio. Then apply that profile to four FortiAPs with known locations to designate them as responder APs.

```
config wireless-controller wtp-profile
    edit "FAP431G-default"
        set 80211mc-mode responder
        config radio-2
            set band 802.11a 802.11n-5G 802.11ac-5G 802.11ax-5G
            set channel-bonding 40MHz
            set 80211mc enable
            set vap-all bridge
        end
    next
end
```

| `80211mc-mode` | Configure the 802.11mc mode (default = `auto`). • `auto`: The FortiAP automatically selects initiator or responder mode. • `initiator`: The FortiAP sends RTT measurement requests to nearby responder APs. • `responder`: The FortiAP responds to RTT measurement requests from initiators. |
|---|---|
| `80211mc` | Enable or disable 802.11mc RTT measurement. (default = `disable`). • `enable`: Enable radio 802.11mc capability. • `disable`: Disable radio 802.11mc capability. |

<!-- page 482 -->

> The 802.11mc Wi-Fi protocol enables supported devices and clients to measure their distance to nearby Wi-Fi access points. 802.11mc can only be configured on the 5GHz radio to ensure a more accurate and reliable IEEE 802.11mc RTT measurement.

**2.** Verify the FortiAPs have been successfully configured as a responder. You can verify with the following methods: **a.** From the FortiGate, run the following diagnose command:

```
FortiGate-301E (vdom1) # diagnose wireless-controller wlac -c wtp FP431GTY23049984
…
    lowi-pos-type : static
    lowi-lat : 49.00000000(d) +/- 9(m)
    lowi-lon : -123.00000000(d) +/- 10(m)
    lowi-alt : 33(m) +/- 21(m)
…
Radio 2
                   : AP
    80211mc enable
                     : enabled
…
```

**b.** From the FortiAP CLI, run the following command:

```
FortiAP-431G #
rcfg
...
   802.11mc enable : enabled
   802.11mc role : cfg=responder oper=responder
...
```

**3.** Configure a FortiAP profile for the initiator role and enable `80211mc` in the 5GHz radio. Then apply that profile to the FortiAP designated as the initiator AP.

```
config wireless-controller wtp-profile
  edit "FAP441K-default-initiator"
    set 80211mc-mode initiator
    config radio-2
      set band 802.11a 802.11n-5G 802.11ac-5G 802.11ax-5G 802.11be-5G
      set channel-bonding 40MHz
      set 80211mc enable
      set vap-all bridge
    end
  next
end
config wireless-controller wtp
  edit "FP441KTF24014688"
    set wtp-profile "FAP441K-default-initiator"
  next
end
```

After applying the profile the LoWi calculation begins. **4.** To view the results of the LoWi auto positioning calculation, enter the following diagnose command:

<!-- page 483 -->

```
FortiGate-80F-POE (Interim)# diagnose wireless-controller wlac -c wtp FP441KTF24014688
…
    lowi-pos-type
                     : lowi
    lowi-lat
                     : 49.25901913(d) +/- 30(m)
    lowi-lon
                     : -123.01071321(d) +/- 30(m)
    lowi-alt
                     : 3(m) +/- 27
(m)
…
Radio 2
                   : AP
    80211mc enable
                     : enabled
…
```

## Viewing device location data on a FortiGate unit

You can use the FortiGate CLI to list located devices. This is can be used to confirm that the location data feature is working. You can also reset the device location data.

**To list located devices:**

```
diag wireless-controller wlac -c sta-locate
```

**To reset device location data:**

```
diag wireless-controller wlac -c sta-locate-reset
```

### Example output

The following output shows data for three WiFi devices.

```
FWF60C3G11004319 # diagnose wireless-controller wlac -c sta-locate
   sta_mac vfid rid base_mac freq_lst frm_cnt frm_fst frm_last intv_sum intv2_sum intv3_sum intv_min
         intv_max signal_sum signal2_sum signal3_sum sig_min sig_max sig_fst sig_last ap
   00:0b:6b:22:82:61 0
    FAP22B3U11005354 0 0 00:09:0f:f1:bb:e4 5745 257 708 56 651 1836 6441 0 12 -21832 1855438 -
         157758796 -88 -81 -84 -88 0
   00:db:df:24:1a:67 0
    FAP22B3U11005354 0 0 00:09:0f:f1:bb:e4 5745 42 1666 41 1625 97210 5831613 0 60 -3608 310072 -
         26658680 -90 -83 -85 -89 0
   10:68:3f:50:22:29 0
    FAP22B3U11005354 0 0 00:09:0f:f1:bb:e4 5745 102 1623 58 1565 94136 5664566 0 60 -8025 631703 -
         49751433 -84 -75 -78 -79 0
```

The output for each device appears on two lines. The first line contains only the device MAC address and the VLAN ID. The second line begins with the ID (serial number) of the FortiWiFi or FortiAP unit that detected the device, the AP MAC address, and then the fields that FortiPresence uses. Because of its length, this line wraps around and displays as multiple lines.

<!-- page 484 -->

## Configuring FortiPresence

You can configure FortiPresence to process and analyze the results of your location tracking. For comprehensive instructions on configuring FortiPresence, see the FortiPresence Administration Guide.

Once you've set up FortiPresence, you can enable it on a FortiAP profile to apply your settings to your APs.

**To apply FortiPresence settings to a FortiAP:**

**1.** From the FortiGate GUI navigate to *WiFi and Switch Controller > FortiAP Profiles*. **2.** Select the FortiAP profile you want to configure FortiPresence for. **3.** Locate the FortiPresence section and select which mode you want to use to enable the service.

- *Foreign Channels Only:* AP will only listen to clients on foreign channels when doing background scan. It will not listen to clients associated to other APs running on its home (or operating) channel to preserve associated clients traffic.

- *Foreign and Home Channels:* AP will also listen to connected clients associated to other APs on its home channel. This is useful for FortiPresence, but can negatively impact AP performance when AP is serving clients. **4.** Enter the Project name and Password from FortiPresence (Use the Project Name and Project Secret Key from the FortiPresence GUI *Admin > Settings > Discovered APs*). **5.** Enter the FortiPresence server IP and FortiPresence server port from FortiPresence (Location Server IP and Port are displayed in the FortiPresence GUI *Admin > Settings > Discovered APs*). **6.** When you are finished, click *OK*.

### FortiPresence push REST API

To configure FortiGate to push information to the FortiPresence server, enter the following commands:

```
config wireless-controller wtp-profile
   edit "FP223B-GuestWiFi"
      config lbs
         set fortipresence {disable | foreign | both}
         set fortipresence-server-addr-type {ipv4 | fqdn}
         set fortipresence-port <port>
         set fortipresence-secret <password> Password to be obtained from FortiPresence UI
         set fortipresence-project <name> Name to be obtained from FortiPresence UI
         set fortipresence-frequency <5-65535> Default is 30.
         set fortipresence-rogue {enable | disable} Enable/disable reporting of Rogue APs.
         set fortipresence-unassoc {enable | disable} Enable/disable reporting of unassociated
              devices.
         set station-locate enable
      end
end
```

### Configuring FortiPresence server IP

When defining the FortiPresence server for location based services, the server address can be configured as an IPV4 address or as a FQDN. Using FQDN means that the wireless controller configuration does not need to be

<!-- page 485 -->

changed when the FortiPresence server IP address changes, it can keep the same domain name.

**To configure FortiPresence server as IPV4:**

```
config wireless-controller wtp-profile
   edit "FAP431F-default"
      config lbs
         set fortipresence foreign
         set fortipresence-server-addr-type ipv4
         set fortipresence-server "34.245.252.61" (FortiPresence location server IP)
         set fortipresence-port 4013
      end
   next
end
```

**Debug configurations:**

From the FortiGate CLI:

```
diag sniffer packet <port> "host 34.245.252.61 and port 4013" 6 0 a
```

From the FortiAP CLI:

```
cw_diag -c fortipresence - show scanned fortipresence data from kernel
diag_sniffer br0 'host 34.245.252.61'
```

**To configure FortiPresence server as FQDN:**

```
config wireless-controller wtp-profile
   edit "FAP431F-default"
      config lbs
         set fortipresence foreign
         set fortipresence-server-addr-type fqdn
         set fortipresence-server-fqdn "test.fortipresence.com"
         set fortipresence-port 10443
      end
   next
end
```

**To verify that FortiAP receives the FortiPresence server domain name and resolves the IP address:**

```
FortiAP-431F # wcfg
WTP Configuration
       name
                           : FortiAP-431F
       ...
       fsm-state
                           : RUN 75
       wtp-ip-addr
                           : 10.19.20.20:5246 - 10.19.20.20:53582
       ac-ip-addr
                           : 172.18.56.42:5246 - 172.18.56.42:5247
                                                                         STATIC
       ...
       fortipresence
                           : foreign, ble enabled, rogue disabled, unassoc_sta enabled, freq 30
                             server 0172.16.200.133(test.fortipresence.com):10443 secret csum [0xc6a7] project
[fortipresence]
       LAN mode
                           : WAN LAN, ESL
       ...
```

<!-- page 486 -->
