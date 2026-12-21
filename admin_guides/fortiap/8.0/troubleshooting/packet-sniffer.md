---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Troubleshooting"
title: "Packet sniffer"
pages: [528, 535]
---

# Packet sniffer

<!-- page 528 -->

Capturing the traffic between the controller and the FortiAP can help you identify most FortiAP and client connection issues. There are two ways to sniff traffic:

- CAPWAP packet sniffer on page 528

- Wireless traffic packet sniffer on page 529

## CAPWAP packet sniffer

One method consists of sniffing the CAPWAP traffic.

Enable plain control on the wireless controller and on the FortiAP to capture clear control traffic on UDP port 5246.

- On the controller:

```
diagnose wireless-controller wlac plain-ctl <FortiAP_serial_number> 1
Result:
WTP 0-FortiAP2223X11000107 Plain Control: enabled
```

- On the FortiAP:

```
cw_diag plain-ctl 1
Result:
Current Plain Control: enabled
```

Note that some issues are related to the keep-alive for control and data channel.

Data traffic on UDP port 5247 is not encrypted. The data itself is encrypted by the wireless security mechanism.

Data traffic is helpful to troubleshoot most of the issues related to station association, EAP authentication, WPA key exchange, roaming, and FortiAP configuration.

You can also set up a host or server to which you can forward the CAPWAP traffic:

**1.** Configure the host or server to which CAPWAP traffic is forwarded: `diagnose wireless-controller wlac sniff-cfg <Host_IP_address> 88888` **Result:** Current Sniff Server: 192.168.25.41, 23352 **2.** Choose which traffic to capture, the interface to which the FortiAP is connected, and the FortiAP serial number: `diagnose wireless-controller wlac sniff <interface_name> <FortiAP_serial_number> 2` **Result:** WTP 0-FortiAP2223X11000107 Sniff: intf port2 enabled (control and data message) In the above syntax, the '`2`' captures the control and data message. The '`1`' would capture only the control message and '`0`' would disable it. **3.** Run Wireshark on the host or server to capture CAPWAP traffic from the controller. **4.** Decode the traffic as IP to check inner CAPWAP traffic.

**Example CAPWAP packet capture**

The following image shows an example of a CAPWAP packet capture, where you can see the following details:

<!-- page 529 -->

- Layer 2 header

- sniffed traffic encapsulated into Internet Protocol for transport

- CAPWAP encapsulated into UDP for sniffer purpose and encapsulated into IP

- CAPWAP control traffic on UDP port 5246

- CAPWAP payload

## Wireless traffic packet sniffer

Packet captures are useful for troubleshooting all wireless client related issues because you can verify data rate and 802.11 parameters, such as radio capabilities, and determine issues with wireless signal strength, interference, or congestion on the network.

You can sniff the wireless traffic directly on the air using your FortiAP by configuring a FortiAP radio to run in packet sniffer mode, configuring the sniffer settings, and then saving the captured information as a pcap file.

Only one radio per FortiAP profile can be set to Packet Sniffer mode.

**To configure capturing wireless packets - GUI:**

**1.** From the FortiOS GUI, go to *WiFi & Switch Controller > FortiAP Profiles* and edit the profile you want to configure packet sniffing on. **2.** In the FortiAP profile, select a radio and set the *Mode* to *Packet Sniffer*.

<!-- page 530 -->

Only one radio can be set to Packet Sniffer mode.

**3.** Configure the following packet sniffing settings:

| *Packet buffer size* | Packet file size limit. |
|---|---|
| *Channel* | Select a channel on which to operate the sniffer. |
| *Channel width* | Select a channel bandwidth for the sniffer. |
| *MAC address filter* | Enter a MAC address to monitor, or use MAC address *00:00:00:00:00:00* for no filtering. |
| *Packet types* | Select which packet types you want to capture: • *Management beacon*: Sniff Wi-Fi management Beacon frames. • *Management probe*: Sniff Wi-Fi management probe frames. • *Management other*: Sniff Wi-Fi management other frames. • *Control*: Sniff Wi-Fi control frames. • *Data*: Sniff Wi-Fi data frames. |

**4.** When you are finished, click *OK*. **5.** Once you configure the packet sniffing settings, you can access the Packet Capture window from the following locations:

- Go to *WiFi & Switch Controller > Managed FortiAP*, right-click or hover over the FortiAP you want to capture packets on, and then select *Packet Capture*.

<!-- page 531 -->

- Go to *WiFi & Switch Controller > Managed FortiAP*, right-click or hover over the FortiAP you want to capture packets on, and then select *Diagnostics and Tools*. In the Diagnostics and Tools panel, click *Packet Capture*.

**6.** In the Packet Capture window, expand *Filters* and review the packet sniffing settings applied from the FortiAP profile. You can edit the *MAC address filter* and *Packet types*. These changes will also be saved to the FortiAP profile.

<!-- page 532 -->

**7.** When you are ready, click *Start capture*.

Only one AP packet capture can be running at a time.

The Packet Capture dialog loads and starts outputting captured packets in real time.

**8.** When you are finished, click *Stop capture* and then click *Save as .pcap*.

<!-- page 533 -->

Packet capture data is not stored on the FortiGate. All packet data is streamed to the browser.

**9.** Save the pcap file to your PC and use a packet analyzer tool to open the file.

**To configure capturing wireless packets on a FortiAP unit:**

- Set a radio on the FortiAP to monitor mode.

```
iwconfig wlan10
Result:
wlan10
          IEEE 802.11na
                           ESSID:""
Mode:Monitor
              Frequency:5.18 GHz
                                  Access Point: Not-Associated
```

- The capture file is stored under the temp directory as `wl_sniff.pcap/tmp/wl_sniff.cap`

The capture file is only stored temporarily. If you want to save it, upload it to a TFTP server before rebooting or changing the radio settings.

- The command `cp wl_sniff.cap newname.pcap` allows you to rename the file.

- To send the pcap file to a remote TFTP server, use the following commands depending on your AP model: o For FAP-U:

`tftp -l /tmp/wl_sniff.cap -r wl_sniff_remote.cap -p 192.168.50.100` o For Standard FAP W1:

`upload tftp q6dump/config/sniff/wtplog <tftp server ip address> [-f <filename>]` Where 192.168.50.100 is the IP address of the tftp server.

<!-- page 534 -->

**To configure capturing wireless packets - CLI:**

**1.** Set the FortiAP radio to sniffer mode and configure packet sniffing options.

```
configure wireless-controller wtp-profile
  edit <profile_name>
    configure <radio>
      set mode sniffer
      set ap-sniffer-bufsize {integer}
      set ap-sniffer-chan {integer}
      set ap-sniffer-chan-width [320MHz|160MHz|80MHz|...]
      set ap-sniffer-addr {mac-address}
      set ap-sniffer-mgmt-beacon [enable|disable]
      set ap-sniffer-mgmt-probe [enable|disable]
      set ap-sniffer-mgmt-other [enable|disable]
      set ap-sniffer-ctl [enable|disable]
      set ap-sniffer-data [enable|disable]
    end
  next
end
```

**2.** Once you configure the radio and apply the profile to a FortiAP device, you can see the packet sniffer mode selected in the GUI dashboard under *WiFi and Switch Controller > FortiAP Profiles* and *WiFi and Switch* *Controller > Managed FortiAPs*. If you change the mode from the GUI, you need to return to the CLI to re-enable the sniffer mode. **3.** To disable the sniffer profile in the CLI, use the following commands:

```
config wireless-controller wtp-profile
  edit <profile_name>
    config <radio>
      set ap-sniffer-mgmt-beacon disable
      set ap-sniffer-mgmt-probe disable
      set ap-sniffer-mgmt-other disable
      set ap-sniffer-ctl disable
      set ap-sniffer-data disable
    end
end
```

If you change the radio mode before sending the file `wl_sniff.cap` to an external TFTP, the file is deleted and you lose your packet capture.

**Example AP packet capture**

The following image shows an example of the AP packet capture with the following details:

- capture header showing channel 36

- beacon frame

- source, destination, and BSSID of the beacon frame

- SSID of the beacon frame

<!-- page 535 -->
