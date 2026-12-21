---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "FortiAP CLI configuration and diagnostics commands"
title: "Configuration commands"
pages: [543, 550]
---

# Configuration commands

<!-- page 543 -->

| **Command** | **Description** |
|---|---|
| `cfg -s` | List variables for most popular settings and also the ones that are not using default values. |
| `cfg -a var=value` | Add or change a variable value. |
| `cfg -c` | Commit the change to flash. |
| `cfg -x` | Reset settings to factory defaults. |
| `cfg -r var` | Remove variable. |
| `cfg -e` | Export variables. |
| `cfg -h` | Display help for all configuration commands and a complete list of configuration variables. |

### Configuration variables

| **Variable** | **Description and value** |
|---|---|
| `AC_CTL_PORT` | WiFi Controller control (CAPWAP) port. Default: 5246. |
| `AC_DATA_CHAN_SEC` | Supported data channel security policies. clear - Clear text dtls - DTLS (encrypted) ipsec - IPsec VPN ipsec-sn - IPsec VPN that includes the FortiAP serial number. |
| `AC_DISCOVERY_TYPE` | 0 - Auto - Cycle through all of the discovery types until successful. 1 - Static. Specify WiFi Controllers |
| **Variable** | **Description and value** |
|  | 2 - DHCP 3 - DNS 5 - Broadcast 6 - Multicast 7- FortiCloud |
| `AC_HOSTNAME_1` `AC_HOSTNAME_2` `AC_HOSTNAME_3` | WiFi Controller host names for static discovery. |
| `AC_IPADDR_1` `AC_IPADDR_2` `AC_IPADDR_3` | WiFi Controller IPv4 addresses for static discovery. |
| `AC_IPADDR6_1` `AC_IPADDR6_2` `AC_IPADDR6_3` | WiFi Controller IPv6 addresses for static discovery. |
| `AC_IPADDR_PREFERENCE` | AC IP address preference: IPv4 IPv6 IPv4-only IPv6-only any(default)] |
| `AC_DISCOVERY_DHCP_OPTION_CODE` | Option code for DHCP server. Default: 138. |
| `AC_DISCOVERY_MC_ADDR` | Multicast address for controller discovery. Default: 224.0.1.140. |
| `AC_DISCOVERY_MC_ADDR6` | IPv6 multicast address used to discover AC. default=FF02::18C |
| `AC_PRI_PREFERENCE` | Set the Access Controller (AC) priority preference during HA failover and fallback. 0 - FortiAP prefers the AC with a relatively low load. 1 - FortiAP prefers the first available AC in priority order. Default: 0. |
| `ADDR_MODE` | How the FortiAP unit obtains its IPv4 address and netmask. DHCP - FortiGate interface assigns address. STATIC - Specify in AP_IPADDR and AP_NETMASK. Default: DHCP. |
| `ADDR6_MODE` | How the FortiAP unit obtains its IPv6 address and netmask. DHCP-DELE(default) DHCP DELEGATED |
| **Variable** | **Description and value** |
|  | STATIC |
| `ADMIN_LOCKOUT_DURATION` | Amount of time in seconds that an admin account is locked out after `ADMIN_LOCKOUT_THRESHOLD` is reached (default = 60 seconds). |
| `ADMIN_LOCKOUT_THRESHOLD` | Number of failed login attempts before an admin account is locked out (default = 3). |
| `ADMIN_TIMEOUT` | Administrative timeout in minutes. Applies to GUI sessions. Default: 5 minutes. |
| `ALLOW_HTTPS` | 0 - https disable 1 - https enable 2 - controlled by AC Default: 2. |
| `ALLOW_SSH` | 0 - SSH disable 1 - SSH enable 2 - controlled by AC Default: 2. |
| `AP_MGMT_VLAN_ID` | Non-zero value applies VLAN ID for unit management. See Reserved VLAN IDs on page 36. Default: 0. |
| `AP_MODE` | FortiAP operating mode. 0 - Thin AP 2 - Unmanaged Site Survey mode. See SURVEY variables. Default: 0. |
| `AP_IPADDR` | Set the FortiAP unit IPv4 address when ADDR_MODE is STATIC. Default for AP_IPADDR: 192.168.1.2 . |
| `AP_IPADDR6` | FortiAP IPv6 address. Default=fd00::2 |
| `AP_IPADDR6_PREFIX_LEN` | FortiAP IPv6 address prefix length. [0, 128]. Default=64 |
| `AP_NETMASK` | Set the FortiAP unit netmask when ADDR_MODE is STATIC. Default for AP_NETMASK: 255.255.255.0. |
| `BAUD_RATE` | Console data rate: 9600, 19200, 38400, 57600, or 115200 baud. Default: 9600. |
| `DNS_SERVER` | DNS Server for clients. If ADDR_MODE is DHCP the DNS server is automatically assigned. |
| `DNS_SERVER6` | DNS Server IPv6 Address. default=2001:4860:4860::8888 |
| `FAP_ETHER_TRUNK` | Configure port behavior on FortiAP-U models. 0 - Dummy Switch. Default mode. |
| **Variable** | **Description and value** |
|  | 1 - Ether Hardware Bonding. Support Static Ethernet Channel Bonding on LAN1 and LAN2 ports. Only available on select FortiAP-U models. 2 - Ether 802.3ad Bonding. Support IEEE 802.3ad Link Aggregation Control Protocol (LACP) on LAN1 and LAN2 ports. 3 - Enable WAN-LAN. Supports configuration of a second WAN port as a LAN (WAN-LAN mode configuration). |
| `FIPS_CC` | Enable Federal Information Processing Standards (FIPS) mode on FortiAP models. 1 - Enable FIPS mode. To disable FIPS mode, factory reset the FortiAP. **Note:** FAP-431F and FAP-433F do not support FIPS mode. |
| `FIRMWARE_UPGRADE` | Default: 0. |
| `IPGW` | FortiAP unit default gateway IPv4 address when ADDR_MODE is STATIC. Default: 192.168.1.1. |
| `IPGW6` | Gateway IPv6 address. default=fd00::1 |
| `LED_STATE` | Enable/disable status LEDs. 0 - LEDs enabled 1 - LEDs disabled 2 - follow AC setting |
| `LOGIN_PASSWD` | Administrator login password. By default this is empty. |
| `POE_MODE` | Configure the POE mode. 0 - Auto detect 1- 802.3af 2 - 802.3at 3 - Power adapter only 4 - Controlled by AC 5 - full 6 - high 7 - low 8 - high-pse (only available for FAP-23JK) |
| `STP_MODE` | Spanning Tree Protocol. 0 - off 1 - on |
| `TPM` | Wi-Fi 6E Models only: Enable Trusted Platform Module (TPM). 1 - Enable TPM 0 - Disable TPM |
| **Variable** | **Description and value** |
|  | Default : 0. |
| `WANLAN_MODE` | Configure port behavior on FortiAP and FortiAP-W2 models. WAN-ONLY - Default mode WAN-LAN - Bridges the LAN port to the incoming WAN interface AGGREGATE - Enables link aggregation |
| `WAN_1X_ENABLE` | Enable or Disable WAN port 802.1x supplicant: • 0: Disabled • 1: Enabled The default setting is 0. |
| `WAN_1X_USERID` | WAN port 802.1x supplicant user ID. |
| `WAN_1X_PASSWD` | WAN port 802.1x supplicant password. |
| `WAN_1X_MACSEC_POLICY` | Can only be configured when `WAN_1X_ENABLE = 1` Enable or Disable MACsec locally: • 0: Disabled • 1: Enabled The default setting is 0. |
| `WAN_1X_METHOD` | Select an EAP method for the WAN port 802.1x supplicant: • 0: EAP-ALL • 1: EAP-FAST (PAC-less) • 2: EAP-TLS • 3: EAP-PEAP The default setting is 0. |
| `WTP_LOCATION` | Optional string describing AP location. |

> **Mesh variables**

| `MESH_AP_BGSCAN` | Enable or disable background mesh root AP scan. 0 - Disabled 1 - Enabled |
|---|---|
| `MESH_AP_BGSCAN_RSSI` | If the signal of the root AP is weak, and lower than the received signal strength indicator (RSSI) threshold, the WiFi driver immediately starts a new round scan and ignores the configured `MESH_AP_BGSCAN_PERIOD` delays. Set the value between 0 and 127. After the new round scan is finished, a scan done event is passed to wtp daemon to trigger roaming. |
| `MESH_AP_BGSCAN_PERIOD` | Time in seconds that a delay period occurs between scans. Set the value between 1 and 3600. |
| `MESH_AP_BGSCAN_IDLE` | Time in milliseconds. Set the value between 0 and 1000. |
| **Variable** | **Description and value** |
| `MESH_AP_BGSCAN_INTV` | Time in milliseconds between channel scans. Set the value between 200 and 16000. |
| `MESH_AP_BGSCAN_DUR` | Time in milliseconds that the radio will continue scanning the channel. Set the value between 10 and 200. |
| `MESH_AP_BSSID` | WiFi MAC address. |
| `MESH_AP_PASSWD` | Pre-shared key for mesh backhaul. |
| `MESH_AP_SCANCHANLIST` | Specify those channels to be scanned. |
| `MESH_AP_SCANCHANLIST_6G` | Specify Mesh AP scanning channel list for 6GHz radio. List of values in range: [1, 255]. |
| `MESH_AP_SECURITY` | Configure the security mode of a mesh-backhaul SSID. 0 - Open 1 - WPA/WPA2-Personal 2 - WPA3-SAE Default: 1. |
| `MESH_AP_SSID` | SSID for mesh backhaul. Default: fortinet.mesh.root. |
| `MESH_AP_TYPE` | Type of communication for backhaul to controller: 0 - Ethernet 1 - WiFi mesh 2 - Ethernet with mesh backup support Default: 2. |
| `MESH_ETH_BRIDGE` | 1 - Bridge mesh WiFi SSID to FortiAP Ethernet port. This can be used for point-to-point bridge configuration. This is available only when MESH_AP_TYPE =1. 0 - No WiFi-Ethernet bridge Default: 0. |
| `MESH_MAX_HOPS` | Maximum number of times packets can be passed from node to node on the mesh. Default: 4. |

> The following factors are summed and the FortiAP associates with the lowest scoring mesh AP.

| `MESH_SCORE_HOP_WEIGHT` | Multiplier for number of mesh hops from root. Default: 50. |
|---|---|
| `MESH_SCORE_CHAN_WEIGHT` | AP total RSSI multiplier. Default: 1. |
| `MESH_SCORE_RATE_WEIGHT` | Beacon data rate multiplier. Default: 1. |
| `MESH_SCORE_BAND_WEIGHT` | Band weight (0 for 2.4 GHz, 1 for 5 GHz) multiplier. Default: 100. |
| `MESH_SCORE_RSSI_WEIGHT` | AP channel RSSI multiplier. Default: 100. |
| **Variable** | **Description and value** |

> **Survey variables**

| `SURVEY_SSID` | SSID to broadcast in site survey mode (AP_MODE=2). |
|---|---|
| `SURVEY_TX_POWER` | Transmitter power in site survey mode (AP_MODE=2). |
| `SURVEY_TX_POWER_24` | 2.4 GHz transmitter power used for site survey SSID in dBm. Default=30. |
| `SURVEY_TX_POWER_50` | 5 GHz transmitter power used for site survey SSID in dBm. Default=30. |
| `SURVEY_TX_POWER_60` | 6 GHz transmitter power used for site survey SSID in dBm. Default=30. |
| `SURVEY_BEACON_INTV` | Site survey beacon interval in seconds. Default: 100 ms. |
| `SURVEY_CH_24` | Site survey transmit channel for the 2.4 GHz band. Default: 6. |
| `SURVEY_CH_50` | Site survey transmit channel for the 5 GHz band. Default: 36. |
| `SURVEY_CH_60` | Site survey transmit channel for the 6 GHz band. Default: 36. |
| `SURVEY_CW_24` | 2.4 GHz channel-bonding bandwidth for site survey SSID. 0 - 20MHz 1 - 40MHz Default=0 |
| `SURVEY_CW_50` | 5 GHz channel-bonding bandwidth for site survey SSID. 0 - 20MHz 1 - 40MHz 2 - 80MHz 3 - 160MHz 4 - 240MHz Default=0 |
| `SURVEY_CW_60` | 6 GHz channel-bonding bandwidth for site survey SSID. 0 - 20MHz 1 - 40MHz 2 - 80MHz 3 - 160MHz 4 - 320MHz Default=0 |

<!-- page 544 -->

<!-- page 545 -->

<!-- page 546 -->

<!-- page 547 -->

<!-- page 548 -->

<!-- page 549 -->

<!-- page 550 -->
