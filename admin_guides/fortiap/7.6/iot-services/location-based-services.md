---
product: "FortiAP"
version: "7.6.8"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/2eef3613-d7cf-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-7.6.8-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/7.6.8/fortiwifi-and-fortiap-configuration-guide"
chapter: "IoT services"
title: "Location-based services"
pages: [450, 455]
---

# Location-based services

<!-- page 450 -->

FortiOS supports location-based services by collecting information about WiFi devices near FortiAPs, even if the devices do not associate with the network.

WiFi devices broadcast packets as they search for available networks. The FortiGate WiFi controller can collect information about the interval, duration, and signal strength of these packets. Through FortiPresence, you can use this information to track and analyze the movements of the device owner. FortiPresence processes the data and displays it in an analytics dashboard. The device owners are not personally identified, each is known only by the MAC address of their WiFi device.

After enabling location tracking on the FortiGate unit, you can confirm that the feature is working by using a specialized diagnostic command to view the raw tracking data.

## Pole Star location-based services

Managed FortiAP units can be configured to scan Pole Star BLE asset tags and send the scanned data to the Pole Star's NAO Cloud. This enables wearable devices with BLE asset tags to communicate with FortiAPs via their built-in Bluetooth radios. The data forwarded to the cloud service is processed by Pole Star and analytics are generated to map the location of each asset.

For more information, see BLE Real-Time-Location Services on page 444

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

**To enable 802.11mc on a FortiAP - CLI:**

The 802.11mc Wi-Fi protocol enables supported devices and clients to measure their distance to nearby Wi-Fi access points. APs act as a Fine Timing Measurement (FTM) responder to time measurement queries sent from

<!-- page 451 -->

a client. FortiAP radios can be configured to operate in 802.11mc responder mode, enabling connected devices and clients to use enhanced location accuracy.

The FortiAP must be running firmware version 7.6.0 or later to support this feature.

```
config wireless-controller wtp-profile
  edit "FAP23JF-default"
    config radio-1
      set 80211mc enable
    end
  next
end
```

**To verify that 802.11mc is configured on a FortiAP:**

**1.** From the FortiGate, verify that 802.11mc has been successfully enabled.

```
FortiGate-81E-POE (Interim)# diagnose wireless-controller wlac -c wtp FP23JFTF21000769 | grep
80211mc -B 2
  Radio 1
                     : AP
    80211d enable:
                     : enabled
    80211mc enable
                     : enabled
--
  Radio 2
                     : AP
    80211d enable:
                     : enabled
    80211mc enable
                     : enabled
```

**2.** From the FortiAP, verify that 802.11mc has been successfully enabled.

```
FortiAP-23JF # rcfg | grep 802.11mc -B4
Radio 0: AP
   country
                  : cfg=US  oper=US
   countryID
                  : cfg=841 oper=841
   802.11d enable  : enabled
   802.11mc enable : enabled
--
Radio 1: AP
   country
                  : cfg=US  oper=US
   countryID
                  : cfg=841 oper=841
   802.11d enable  : enabled
   802.11mc enable : enabled
```

**3.** Using a packet capture tool, check the packet capture result for the *customer_usage* SSID configured in the FortiAP profile. *Fine Timing Measurement Responder* should be set to *True*, indicating that the FortiAP supports the 802.11mc responder mode. **4.** Optionally, you can use a scanning app such as Google's WifiRttScan App to scan for nearby Wi-Fi RTT (802.11mc) capable access points.

<!-- page 452 -->

### Automatic deletion of outdated presence data

The FortiGate generates a log entry only the first time that station-locate detects a mobile client. No log is generated for clients that have been detected before. To log repeat client visits, previous station presence data must be deleted (flushed). The sta-locate-timer can flush this data periodically. The default period is 1800 seconds (30 minutes). The timer can be set to any value between 1 and 86400 seconds (24 hours). A setting of 0 disables the flush, meaning a client is logged only on the very first visit.

The timer is one of the wireless controller timers and it can be set in the CLI. For example:

```
config wireless-controller timers
   set sta-locate-timer 1800
end
```

To avoid the duplication of logs, set the sta-locate-timer value to be more that the sta-capability-timer value (default 30 seconds).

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

The output for each device appears on two lines. The first line contains only the device MAC address and the VLAN ID. The second line begins with the ID (serial number) of the FortiWiFi or FortiAP unit that detected the

<!-- page 453 -->

device, the AP MAC address, and then the fields that FortiPresence uses. Because of its length, this line wraps around and displays as multiple lines.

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

<!-- page 454 -->
### Configuring FortiPresence server IP

When defining the FortiPresence server for location based services, the server address can be configured as an IPV4 address or as a FQDN. Using FQDN means that the wireless controller configuration does not need to be changed when the FortiPresence server IP address changes, it can keep the same domain name.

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

<!-- page 455 -->
