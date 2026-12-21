---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "FortiAP CLI configuration and diagnostics commands"
title: "Diagnostics commands"
pages: [550, 552]
---

# Diagnostics commands

<!-- page 550 -->

| **Command** | **Description** |
|---|---|
| `fap-tech` | Shows a consolidated log command output for debugging purposes. |
| `cw_diag admin-timeout [30]` | Set the shell idle timeout in minutes. |
| `cw_diag baudrate [9600 \| 19200 \|` `38400 \| 57600 \| 115200]` | Set the console baud rate. |
| `cw_diag debug ping_ac` | Enable AC IP ping check and set the ping interval (disabled by default). |
| `cw_diag help` | Display help for all diagnostics commands. |
| `cw_diag plain-ctl [0\|1]` | Show or change the current plain control setting. |
| `cw_diag sniff [0\|1\|2]` | Enable or disable the sniff packet. |
| `cw_diag sniff-cfg ip port` | Set the sniff server IP and port. |
| `cw_diag stats wl_intf` | Show the wl_intf status. |
| `cw_diag uptime` | Show daemon uptime. |
| `cw_diag wlanfw-dump <TFTP server IP>` | Upload Target Assert logs to a specified TFTP server. |
| `cw_diag -c acs-chan-stats` | Check the real-time status of CAPWAP connections to the AP controllers (AC). |
| `cw_diag -c ap-scan` | Show scanned APs. |
| `cw_diag -c ap-suppress` | Show suppressed APs. |
| `cw_diag -c arp-req` | Show scanned arp requests. |
| `cw_diag -c atf` | Show Air Time Fairness information at the FortiAP level. |
| `cw_diag -c ble-scan` | Show scanned Bluetooth Low Energy (BLE) devices that are reported to FortiPresence. |
| `cw_diag -c bonjour` | Show the current Bonjour gateway configuration in the control plane. |
| `cw_diag -c darrp` | Show the DARRP radio channel. |
| `cw_diag -c fortipresence` | Show FortiPresence statistics including reported BLE devices. |
| `cw_diag -c k-lan-host` | Display wired client information for clients connected to LAN2 of the FortiAP |
| `cw_diag -c k-qos wlan00` | Verify that the vmn-dscp-marking values are pushed to FortiAP. |
| `cw_diag -c ledd` | Show LED daemon info. |
| `cw_diag -c mesh` | Show the mesh status. |
| **Command** | **Description** |
| `cw_diag -c mesh-ap` | Show the mesh ap candidates. |
| `cw_diag -c mesh-veth-acinfo` | Show the mesh veth ac info, and mesh ether type. |
| `cw_diag -c mesh-veth-host` | Show the mesh veth host. |
| `cw_diag -c mesh-veth-vap` | Show the mesh veth vap. |
| `cw_diag -c radio-cfg` | Show the current radio config parameters in the control plane. |
| `cw_diag -c scan-clr-all` | Flush all scanned AP/STA/ARPs. |
| `cw_diag -c snmp` | Show configuration details for SNMP support. |
| `cw_diag -c sta-cap` | Show scanned STA capabilities. |
| `cw_diag -c sta-deauth` | De-authenticate an STA. |
| `cw_diag -c sta-scan` | Show scanned STAs. |
| `cw_diag -c temperature` | Show operating temperature of the FortiAP CPU. |
| `cw_diag -c vap-cfg` | Show the current VAPs in the control plane. |
| `cw_diag -c vlan-probe-cmd` `<action> <interface ID> <start Vlan` `ID> <end Vlan ID> <retry> <timeout>` | Start the VLAN probe. "Action" value list: • `0` - start • `1` - stop Example command: `cw_diag -c vlan-probe-cmd 0 eth0 2 300` `3 10` Example output: VLAN probing: start intf [eth0] vlan range [2,300] retries[3] timeout[10] ... |
| `cw_diag -c vlan-probe-rpt` | Show the VLAN probe report. |
| `cw_diag -c wan1x` | Show WAN 802.1x supplicant configuration. • get-ca-cert • get-client-cert • get-private-key `cw_diag -c wan1x [show-ca-cert\|show-client-cert\|del-` `all\|del-ca-cert\|del-client-cert\|del-private-key\|[<get-` `ca-cert\|get-client-cert\|get-private-key> <TFTP server` `IP> <file name>]]` |
| `cw_diag -c wids` | Show scanned WIDS detections. |
| `cw_diag -c wtp-cfg` | Show the current wtp config parameters in the control plane. |
| `cw_diag --clog <on\|off>` | Turn on or off console log message. |

<!-- page 551 -->

<!-- page 552 -->
