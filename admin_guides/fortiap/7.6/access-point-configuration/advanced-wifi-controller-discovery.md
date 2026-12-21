---
product: "FortiAP"
version: "7.6.8"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/2eef3613-d7cf-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-7.6.8-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/7.6.8/fortiwifi-and-fortiap-configuration-guide"
chapter: "Access point configuration"
title: "Advanced WiFi controller discovery"
pages: [243, 250]
---

# Advanced WiFi controller discovery

<!-- page 243 -->

A FortiAP unit can use any of six methods to locate a controller. By default, FortiAP units cycle through all six of the discovery methods. In most cases there is no need to make configuration changes on the FortiAP unit.

<!-- page 244 -->

There are exceptions and the following section describes the WiFi controller discovery methods in more detail and provides information about configuration changes you might need to make so that discovery will work.

## Controller discovery methods

There are six methods that a FortiAP unit can use to discover a WiFi controller. When the FortiAP discovery type is set to auto, the AP Controller (AC) uses the following discovery methods in sequence:

**1(static) →2(dhcp) →3(dns) →7(fortimanagementcloud) →5(multicast) →6(broadcast)**

For every discovery type, FortiAP sends out discovery requests and sets a timer, an interval defined as a random number of seconds (between 2 and 180, default is 5 seconds), which is set via the CLI:

**CLI syntax**

```
config wireless-controller timers
   set discovery-interval 5
end
```

After the timeout is reached, FortiAP sends out another discovery request, up to a maximum of 3 times.

After about 3 - 15 seconds, if FortiAP has no AC connection, it will switch to another discovery type and repeat the above process until the last one (**broadcast**) fails, which will lead to SULKING state.

After about 30 seconds, FortiAP will go into an AC_IP_DISCVER state. After the AC IP is found, it will go to IDLE state, and will eventually go to the DISCOVERY state, and repeat the above process again.

Note that, while the process above is showcasing the auto discovery method, it's recommended to set the AC_ DISCOVERY_TYPE to your used method in order to reduce downtime.

If FortiAP gets stuck in a discovery loop due to changes in the network, you might need to reboot the AP to detect the new changes. You can set up automatic AP reboot to reduce the need for manual intervention (see Configure automatic AP reboot on page 247).

### Static IP configuration

If FortiAP and the controller are not in the same subnet, broadcast and multicast packets cannot reach the controller. The admin can specify the controller's static IP on the AP unit. The AP unit sends a discovery request message in unicast to the controller. Routing must be properly configured in both directions.

**To specify the controller's IPv4 address on a FortiAP unit:**

```
cfg –a AC_IPADDR_1="192.168.0.100"
```

**To specify the controller's IPv6 address on a FortiAP unit:**

```
cfg –a AC_IPADDR6_1="fd00::1"
```

By default, the FortiAP unit receives its IP address, netmask, and gateway address by DHCP. If you prefer, you can assign these statically.

<!-- page 245 -->

**To assign a static IPv4 address to the FortiAP unit:**

```
cfg -a ADDR_MODE=STATIC
cfg –a AP_IPADDR="192.168.0.100"
cfg -a AP_NETMASK="255.255.255.0"
cfg –a IPGW=192.168.0.1
cfg -c
```

**To assign a static IPv6 address to the FortiAP unit:**

```
cfg -a ADDR6_MODE=STATIC
cfg –a AP_IPADDR6="fd00::2"
cfg -a AP_NETMASK="255.255.255.0"
cfg –a IPGW6=fd00::1
cfg -c
```

For information about connecting to the FortiAP CLI, see FortiAP CLI access on page 233.

### DHCP

If you use DHCP to assign an IP address to your FortiAP unit, you can also provide the WiFi controller IP address at the same time. This is useful if the AP is located remotely from the WiFi controller and other discovery techniques will not work. Since the AP sequentially goes through all the different discovery methods, DHCP has the best ratio between configuration and time for discovery.

When you configure the DHCP server, configure Option 138 to specify the WiFi controller IP address(es). The most direct method is to input an IP address in hexadecimal format. For example, 192.168.0.1 converts to C0A80001.

For DHCP servers that support inputting other option types, you can select the "IP" type and then input a regular IP address.

You can also input multiple addresses (concatenated in hexadecimal format). The first address has the highest priority.

If Option 138 is used for some other purpose on your network, you can use a different option number if you configure the AP units to match.

**To change the FortiAP DHCP option code:**

To use option code 139 for example, enter

`cfg –a AC_DISCOVERY_DHCP_OPTION_CODE=139`

For information about connecting to the FortiAP CLI, see FortiAP CLI access on page 233.

### DNS

FortiAP can discover controllers through your domain name server (DNS) from DHCP option 15 (e.g. "example.com"), which can be configured on a 3rd-party DHCP server.

By default, FortiAP has the default AC hostname of "`fortinet-capwap-controller`" and combines it with the AC domain suffix to form one FQDN (e.g. "`fortinet-capwap-controller.example.com`").

<!-- page 246 -->

If necessary, you can customize the default AC hostname without the "`.`" character on FortiAP.

**To customize the default AC hostname:**

**1.** From the FortiAP CLI, enter the following commands to customize the `AC_HOSTNAME_1/2/3`:

```
cfg -a AC_HOSTNAME_1=<yourcompany>
cfg -a AC_HOSTNAME_2=<yourcompany2>
cfg -a AC_HOSTNAME_3=<yourcompany3>
cfg -c
```

The new example DNS hostname would become `"yourcompany.example.com`".

### FortiManagement Cloud

FortiAP can discover FortiManagement Cloud by doing a DNS lookup of the hardcoded FortEdge Cloud AP controller hostname "apctrl1.forticloud.com". The FortiAP discovers the FortiManagement Cloud AP controller via HTTPS to get the AC address.

**FortiManagement Cloud - APController:** `apctrl1.forticloud.com`

### Broadcast request

The FortiAP unit broadcasts a discovery request message to the network and the controller replies. The AP and the controller must be in the same broadcast domain. No configuration adjustments are required.

### Multicast request

The FortiAP unit sends a multicast discovery request and the controller replies with a unicast discovery response message. The AP and the controller do not need to be in the same broadcast domain if multicast routing is properly configured.

The default IPv4 multicast destination address is 224.0.1.140. It can be changed through the CLI. The address must be same on the controller and AP.

**To change the IPv4 multicast address on the controller:**

```
config wireless-controller global
   set discovery-mc-addr 224.0.1.250
end
```

**To change the IPv6 multicast address on the controller:**

```
config wireless-controller global
  set discovery-mc-addr6 FF02::18C
end
```

**To change the IPv4 multicast address on a FortiAP unit:**

```
cfg –a AC_DISCOVERY_MC_ADDR="224.0.1.250"
```

<!-- page 247 -->
**To change the IPv6 multicast address on a FortiAP unit:**

```
cfg –a AC_DISCOVERY_MC_ADDR6="FF02::18C"
```

For information about connecting to the FortiAP CLI, see FortiAP CLI access on page 233.

## Configure automatic AP reboot

You can configure FortiAPs to automatically reboot when they are stuck in an AP Controller (AC) discovery dead loop, eliminating the need to manually reboot or power cycle those FortiAP units to recover. FortiAPs have a configurable timeout period during AC discovery and can automatically reboot if they do not detect an active AC within the set time interval. Once the FortiAPs reboot, they can detect any changes made to the LAN/WAN and discover the AC.

The following CLI commands have been added to configure automatic AP reboot:

```
config wireless-controller timers
  set ap-reboot-wait-interval < integer >
  set ap-reboot-wait-time < hh:mm >
  set ap-reboot-wait-interval2
                                < integer >
end
```

| `ap-reboot-wait-interval1` | Time in minutes to wait before the AP reboots when there is no controller detected (5 - 65535, default = 0, 0 for no reboot). Applies only to FortiAP units that have no local-standalone SSID assigned. |
|---|---|
| `ap-reboot-wait-time` | Time to reboot the AP when there is no controller detected and standalone SSIDs are pushed to the AP in the previous session, format hh:mm. This command apples to FortiAPs with at least one local-standalone SSID and ones with no local-standalone SSIDs. If both "`ap-reboot-wait-` `interval1`" and "`ap-reboot-wait-time`" are set, FortiAPs *with* standalone SSIDs will reboot at the configured "`ap-reboot-wait-time`" every day. However, FortiAPs *without* standalone SSIDs will reboot after waiting for "`ap-reboot-wait-interval1`" or "`ap-reboot-wait-time`", whichever come first. |
| `ap-reboot-wait-interval2` | Time in minutes to wait before the AP reboots when there is no controller detected and standalone SSIDs are pushed to the AP in the previous session (5 - 65535, default = 0, 0 for no reboot). Applies only to FortiAP units that have at least one local-standalone SSID assigned. |

For automatic reboot to be enabled, the FortiAPs need to be managed by a FortiGate once and have an interval and wait-time set from the FortiGate side. Only then will the APs auto-reboot if they cannot detect an active AC.

<!-- page 248 -->

**To configure FortiAP automatic reboot intervals - CLI:**

**1.** Configure the FortiAP reboot interval:

```
config wireless-controller timers
  set ap-reboot-wait-interval1 5
  set ap-reboot-wait-interval2 10
end
```

**2.** Assign a non-standalone SSID to FAP1:

```
config wireless-controller vap
  edit "test_bridge"
    set ssid "test_bridge"
    set passphrase ENC
    set local-bridging enable
    set schedule "always"
  next
end
```

**3.** Assign a standalone SSID to FAP2:

```
config wireless-controller vap
  edit "test_standalone"
    set ssid "test_standalone"
    set passphrase ENC
    set local-standalone enable
    set local-bridging enable
    set schedule "always"
  next
end
```

**4.** When the FortiAPs are disconnected from the FortiGate, they will reboot at the configured time.

- The FortiAP with no standalone SSID (FAP1) reboots at the time interval configured in interval1 (5 minutes or 300 seconds).

```
FortiAP-432FR # 03901.181 *****cwFwctlReboot:*****
03901.181
              SSID_CNT 1,0. No AC is found in 309 sec (> 300) Rebooting...
[ 4134.665936] reboot: Restarting system
```

- The FortiAP with standalone SSID (FAP2) reboots at the time interval configured in interval2 (10 minutes or 600 seconds).

```
FortiAP-831F login: 01548.738 *****cwFwctlReboot:*****
01548.738
              SSID_CNT 1,1. No AC is found in 625 sec (> 600) Rebooting...
[ 1603.673046] reboot: Restarting system
```

**To configure FortiAP automatic reboot intervals and wait time - CLI:**

When `ap-reboot-wait-interval1` and `ap-reboot-wait-time` is configured, FortiAPs *without* standalone SSIDs wait for `ap-reboot-wait-interval1` or `ap-reboot-wait-time` (whichever comes first). Meanwhile FortiAPs *with* standalone SSIDs wait for the set time in `ap-reboot-wait-time` before automatically rebooting.

<!-- page 249 -->

**1.** Configure the FortiAP reboot interval and wait time:

```
config wireless-controller timers
  set ap-reboot-wait-interval1 5
  set ap-reboot-wait-time "15:50"
end
```

**2.** Verify that FAP1 is managed by FortiGate and has an SSID assigned with local-standalone disabled:

```
FortiAP-432FR # wcfg | grep fsm
fsm-state
                     : RUN 463
FortiAP-432FR # vcfg
-------------------------------VAP Configuration
                                                   1----------------------------
Radio Id  1 WLAN Id  0 test_bridge ADMIN_UP(INTF_UP) init_done 0.0.0.0/0.0.0.0 unknown (-1)
           vlanid=0, intf=wlan10, vap=0x3915502c, bssid=74:78:a6:e3:63:48
           11ax high-efficiency=enabled target-wake-time=enabled
           bss-color-partial=enabled
           mesh backhaul=disabled
           local_auth=disabled standalone=disabled nat_mode=disabled
FortiAP-432FR # cw_diag -c acs | grep "last seen"
AC last seen time:  0 SSID cnt 0,0 ap reboot wait time 300,0 16:51
```

The `cw_diag -c acs` command output shows the AP reboot wait time as hh+1:mm+1. The 00:00 value is used to indicate that the reboot time is not configured, not that the reboot time is set to 00:00.

**3.** When the FortiAPs are disconnected from the FortiGate, they will reboot at the configured time.

- The FortiAP with no standalone SSID (FAP1) reboots at the time interval configured in interval1 (5 minutes or 300 seconds).

```
FortiAP-432FR # 03901.181 *****cwFwctlReboot:*****
03901.181
              SSID_CNT 1,0. No AC is found in 309 sec (> 300) Rebooting...
[ 4134.665936] reboot: Restarting system
```

- The FortiAP with standalone SSID (FAP2) reboots at the time configured in wait-time (15:50).

```
FortiAP-831F # date
Fri Nov 17 15:50:10 GMT 2023
FortiAP-831F # 01140.026 *****cwFwctlReboot:*****
01140.026
              SSID_CNT 1,1. No AC is found in 177 sec (15:50) Rebooting...
[ 1195.218481] reboot: Restarting system
```

<!-- page 250 -->
