---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Wireless network configuration"
title: "Defining a wireless network interface (SSID)"
pages: [51, 64]
---

# Defining a wireless network interface (SSID)

<!-- page 51 -->

You begin configuring your wireless network by defining one or more SSIDs, also referred to as Virtual APs (VAPs), to which your users can connect. When you create an SSID, a virtual network interface is also created with the *Name* you specified in the SSID configuration.

If a software switch interface contains an SSID (but only one), the WiFi SSID settings are available in the switch interface settings.

**To create a new SSID:**

**1.** Go to *WiFi and Switch Controller > SSIDs* and select *Create New > SSID*. **2.** Fill in the following SSID fields as needed:

| **Name** | Enter a name for the SSID interface. |
|---|---|
| **Alias** | Enter an alias for the SSID. |
| **Traffic Mode** | *Tunnel* — (Tunnel to Wireless Controller) Data for WLAN passes through WiFi Controller. This is the default. *Bridge* — (Local bridge with FortiAP Interface) FortiAP unit Ethernet and WiFi interfaces are bridged. For more information, see Wireless network with wired LAN configuration on page 330. *Mesh* — (Mesh Downlink) Radio receives data for WLAN from mesh backhaul SSID. For more information, see Wireless mesh configuration on page 301. |

> **Address**

| **Addressing mode** | Select the how the interface receives the IP address. |
|---|---|
| **IP/Network Mask** | Enter the IP address and netmask for the SSID. |
| **IPv6 Address/Prefix** | Enter the IPv6 address. This is available only when IPv6 has been enabled on the unit. |
| **Create address object** **matching subnet** | When enabled, this automatically generates a firewall object. |
| **Secondary IP Address** | Optionally, enable and define secondary IP addresses. Administrative access can be enabled on secondary interfaces. |

> **Administrative Access**

| **IPv4** | If you have IPv4 addresses, select the permitted IPv4 administrative access types for this SSID. |
|---|---|
| **IPv6** | If you have IPv6 addresses, select the permitted IPv6 administrative access types for this SSID. |

| **DHCP Server** | To assign IP addresses to clients, enable DHCP server. You can define IP address ranges for a DHCP server on the FortiGate unit or relay DHCP requests to an external server. **Note:** If the unit is in transparent mode, the DHCP server settings will be unavailable. For more information, see Configuring DHCP for WiFi clients on page 54. |
|---|---|

> **Network**

| **Device Detection** | Detect connected device type. Enabled by default. |
|---|---|

> **WiFi Settings**

| **SSID** | Enter a name for SSID. This is the name that is shown when the SSID is broadcast. By default, this field contains `fortinet`. |
|---|---|
| **Client limit** | Limit the number of clients allowed in the SSID. |
| **Broadcast SSID** | Enable or disable broadcast of SSID. By default, the SSID is broadcast. |
| **Beacon advertising** | Enable to advertise specified vendor specific elements over beacon frames containing information about the FortiAP name, model and serial number. This can be used to determine the coverage area of a FortiAP. • *Name* – The FortiAP name. • *Model* – The FortiAP model. • *Serial Number* – The FortiAP serial number. For more information, see Determining the coverage area of a FortiAP on page 510. |
| **Security Mode** | Select the security mode for the wireless interface. Wireless users must use the same security mode to be able to connect to this wireless interface. Additional security mode options are available in the CLI. For more information, see Configuring security on page 66. |
| **Captive Portal** | Select if you want to configure a Captive Portal to authenticate users through a customizable web page. For more information, see Captive Portal security on page 88 Captive Portal is not supported for WPA/WPA2-Enterprise or WPA3- Enterprise Security modes. |
| **Authentication** | Available only when *Security Mode* is *WPA2-Enterprise* or *WPA3* *Enterprise Only*. Select one of the following: *RADIUS Server* — Select the RADIUS server that will authenticate the clients. *Local* – Select the user group(s) that can authenticate. |
| **Pre-shared Key** | Available only when *Security Mode* is *WPA2-Personal*. Select between *Single* or *Multiple* encryption key modes that clients must use. Setting multiple pre-shared keys will enable dynamic VLAN assignment. |

> **Additional Settings**

| **Local standalone** | This option is available for local bridge mode SSIDs with WPA-Personal security. See Continued FortiAP operation when WiFi controller connection is down on page 335. |
|---|---|
| **Schedule** | Select when the SSID is enabled. You can choose any schedule defined in *Policy & Objects > Objects > Schedules*. |
| **Multi-Link Operation** **(MLO)** | Enable supported FortiAP models to simultaneously transmit and receive data across multiple frequency bands (2.4 GHz, 5 GHz, and 6 GHz) and channels. See Configuring Wi-Fi 7 Multi-Link Operation on page 232. |
| **Block intra-SSID** **traffic** | Select to enable the unit to block intra-SSID traffic. |
| **Optional VLAN ID** | Enter the ID of the VLAN this SSID belongs to. Enter 0 for non-VLAN operation. See Reserved VLAN IDs on page 36. |
| **Broadcast** **suppression** | Enable and add broadcasts you want to suppress. |
| **Quarantine host** | Enable so you can quarantine clients connected to the SSID. |
| **Split Tunneling** | Select to enable some subnets to remain local to the remote FortiAP. Traffic for these networks is not routed through the WiFi Controller. Specify split-tunnel networks in the FortiAP Profile. See Remote WLAN FortiAPs on page 343. |
| **Enable Explicit Web** **Proxy** | Select to enable explicit web proxy for the SSID. |
| **Listen for RADIUS** **Accounting Messages** | Enable if you are using RADIUS-based single sign-on (SSO). |
| **Comments** | Enter a description or comment for the SSID. |

<!-- page 52 -->

<!-- page 53 -->

**3.** Click *OK* to save.

<!-- page 54 -->

**To edit the settings of an existing SSID:**

**1.** Either

- Go to *WiFi and Switch Controller > SSIDs*. **or**

- Go to *Network > Interfaces*. WiFi interfaces list the SSID beside the interface *Name*. **2.** Edit the SSID fields, as needed.

**To configure a virtual access point (VAP)/SSID - CLI:**

The example below creates an access point with SSID "example" and WPA2-Personal security. The wireless interface is named example_wlan.

WiFi SSIDs include a schedule that determines when the WiFi network is available. The default schedule is Always. You can choose any schedule (but not schedule group) that is defined in *Policy & Objects > Objects >* *Schedules*.

```
config wireless-controller vap
   edit example_wlan
      set ssid "example"
      set broadcast-ssid enable
      set security wpa2-only-personal
      set passphrase "hardtoguess"
      set schedule always
      set vdom root
   end
config system interface
   edit example_wlan
      set ip 10.10.120.1 255.255.255.0
   end
```

## Configuring DHCP for WiFi clients

Wireless clients need to have IP addresses. If you use RADIUS authentication, each user's IP address can be stored in the Framed-IP-Address attribute. Otherwise, you need to configure a DHCP server on the WLAN interface to assign IP addresses to wireless clients.

**To configure a DHCP server for WiFi clients - GUI:**

**1.** Go to *WiFi and Switch Controller > SSIDs* and edit your SSID entry. **2.** In *DHCP Server* select *Enable*. **3.** In *Address Range*, select *Create New*. **4.** In the *Starting IP* and *End IP* fields, enter the IP address range to assign. By default an address range is created in the same subnet as the wireless interface IP address, but not including that address. **5.** Set the *Netmask* to an appropriate value, such as 255.255.255.0. **6.** Set the *Default Gateway* to *Same as Interface IP*. **7.** Set the *DNS Server* to *Same as System DNS*.

<!-- page 55 -->

**8.** If you want to restrict access to the wireless network by MAC address, see Adding a MAC filter on page 111. **9.** Select *OK*.

**To configure a DHCP server for WiFi clients - CLI:**

In this example, WiFi clients on the example_wlan interface are assigned addresses in the 10.10.120.2-9 range to connect with the WiFi access point on 10.10.120.1.

```
config system dhcp server
   edit 0
      set default-gateway 10.10.120.1
      set dns-service default
      set interface example_wlan
      set netmask 255.255.255.0
      config ip-range
         edit 1
            set end-ip 10.10.120.9
            set start-ip 10.10.120.2
         end
      end
```

You cannot delete an SSID (wireless interface) that has DHCP enabled on it.

## Configuring DNS for local standalone NAT VAPs

For SSIDs in local standalone NAT mode, up to three DNS servers can be defined and assigned to wireless endpoints through DHCP. Wireless endpoints can then receive these DNS server IPs through DHCP when connecting to the SSID.

**To configure the DNS servers:**

In this example, an SSID (wifi.fap.01) is configured in local standalone mode with local standalone NAT enabled. Two DNS servers, 8.8.8.8 and 8.8.4.4, are specified.

```
config wireless-controller vap
   edit "wifi.fap.01"
      set ssid "wifi-ssid.fap.01"
      set passphrase **********
      set local-standalone enable
      set local-standalone-nat enable
      set local-standalone-dns enable
      set local-standalone-dns-ip 8.8.8.8 8.8.4.4
      set local-bridging enable
      set local-authentication enable
   next
end
```

<!-- page 56 -->
You can check the configured DNS server with the following commands:

- On FortiGate:

```
# diagnose wireless-controller wlac -c wlan wifi.fap.01
```

- On the managed FortiAP:

```
FortiAP-431F # vcfg
FortiAP-431F # dhcpconf
```

## Changing SSID to VDOM only

You can change the wireless-controller VAP (for SSID configuration) from a global object to a VDOM object, simplifying tracking the object reference count. It also removes the `vdom` setting from VAP configuration. When multi-vdom is enabled on a FortiGate, the wireless-controller VAP can be added, edited, or deleted only inside of a VDOM.

**To create a VAP entry:**

- When `vdom-mode` is `no-vdom`:

```
# config wireless-controller vap
(vap) # edit new
    new entry 'new' added
(new) # set ssid new
(new) # set passphrase 12345678
(new) # set vdom
    command parse error before 'vdom'
(new) # end
# show wireless-controller vap new
    config wireless-controller vap
        edit "new"
            set ssid "new"
            set passphrase ENC ******
        next
    end
```

- When `vdom-mode` is `multi-vdom`:

- A VAP cannot be created in global:

```
# config global
(global) # config wireless-controller vap
command parse error before 'vap'
Command fail. Return code 1
```

- A VAP can be created in a VDOM:

```
# config vdom
(vdom) # edit vdom2
    current vf=vdom2:1
(vdom2) # config wireless-controller vap
(vap) # edit new
    new entry 'new' added
(new) # set ssid new
(new) # set passphrase 12345678
(new) # set vdom
    command parse error before 'vdom'
(new) # end
(vdom2) # sh wireless-controller vap new
    config wireless-controller vap
        edit "new"
            set ssid "new"
            set passphrase ENC ******
        next
    end
```

<!-- page 57 -->
**To check multi-vdom VAP entry authentication:**

- When `vdom-mode` is `multi-vdom`, references to `user-group` and `radius` can be checked correctly when they are used by a VAP interface:

- A VAP interface with security-mode set to WPA2-Enterprise and RADIUS authentication:

```
(vdom2) # show wireless-controller vap new
    config wireless-controller vap
        edit "new"
            set ssid "new"
            set security wpa2-only-enterprise
            set auth radius
            set radius-server "peap"
        next
    end
(vdom2) # diagnose sys cmdb refcnt show user.radius.name peap
    entry used by table wireless-controller.vap:name 'new'
```

- A VAP interface with security-mode set to WPA2-Enterprise and User-group authentication:

```
(vdom2) # show wireless-controller vap new
    config wireless-controller vap
        edit "new"
            set ssid "new"
            set security wpa2-only-enterprise
            set auth usergroup
            set usergroup "group-radius"
        next
    end
(vdom2) # diagnose sys cmdb refcnt show user.group.name group-radius
    entry used by child table usergroup:name 'group-radius' of table wireless-
controller.vap:name 'new'
```

<!-- page 58 -->
## Airtime fairness

WiFi has a natural tendency for clients farther away or clients at lower data rates to monopolize the airtime and slow down overall performance. Airtime fairness helps to improve the overall network performance in these conditions.

Airtime fairness has the following characteristics:

- Only applies to downlink traffic.

- Can be set on the 2.4 GHz, 5 GHz, and 6 GHz radio bands.

- Can be set per-SSID. Each VAP is granted airtime according to the percentage assigned to the VAP.

- Can apply to all kinds of VAP (Bridge, Tunnel, or Mesh) and all kinds of authentication (Open, PSK, or Enterprise).

- Only applies to data and is not for control or management.

Airtime fairness is balanced from the TX side of the AP to the client since that's the only direction under the control of AP.

For example, there are two Bridge mode SSIDs with a wireless client and an airtime fairness weight of 80% and 20%. When traffic travels from the Ethernet to the wireless client, the traffic for each SSID matches the airtime fairness weight assigned to them.

Airtime fairness is not related to SSID type or authentication type. The following example uses Bridge mode SSID and Open Authentication security.

**To set the airtime fairness weight in SSID - GUI:**

To set airtime fairness weight from the GUI, you must enable Advanced Wireless Features viability (see Advanced Wireless Features on page 206).

**1.** Ensure Advanced Wireless Features is enabled. **2.** Go to *WiFi and Switch Controller > SSIDs* and select the SSID you want to apply airtime fairness weight to. **3.** Scroll down to *Advanced Settings*.

<!-- page 59 -->

**4.** In *Airtime weight*, enter the weight you want. **5.** When you are finished, click *OK*.

**To set the airtime fairness weight in SSID - CLI:**

The default `atf-weight` is 20 so there is no need to set this option for `atf_br2`.

```
config wireless-controller vap
    edit "atf_br1"
        set atf-weight 80
        set ssid "atf_br1"
        set security open
        set local-bridging enable
        set schedule "always"
    next
end
config wireless-controller vap
    edit "atf_br2"
        set ssid "atf_br2"
        set security open
        set local-bridging enable
        set schedule "always"
    next
end
```

**To enable airtime fairness in radio:**

This example uses one FAP-S423E unit with airtime fairness enabled on the 5 GHz radio band.

```
config wireless-controller wtp-profile
    edit "S423E_atf"
        config platform
            set type S423E
        end
        config radio-1
            set mode disabled
        end
        config radio-2
            set band 802.11ac
            set airtime-fairness enable
            set vap-all disable
            set vaps "atf_br1" "atf_br2"
            set channel "149"
        end
        set ext-info-enable enable
    next
end
config wireless-controller wtp
    edit "PS423E3X16000029"
        set admin enable
        set wtp-profile "S423E_atf"
        config radio-2
        end
    next
end
```

<!-- page 60 -->
**To verify the airtime fairness weight from FortiAP:**

```
PS423E3X16000029 # cw_diag -c atf
Airtime Fairness Info:
 interface
                                        ssid
                                              configured-atf
                                                                applied-atf
    Radio 0 ATF disabled
    Radio 1 ATF enabled
    wlan10
                                   atf_ssid1
                                                         80
                                                                         80
    wlan11
                                   atf_ssid2
                                                         20
                                                                         20
PS423E3X16000029 # wlanconfig wlan10 showatfinfo
                    SHOW
                          RADIO
                                 ATF
                                      TABLE
WLAN:SSID/Client(MAC Address)
                                   Air time(%)
                                                 Config ATF(%%)
                                                                  Assoc
 wlan10:atf_ssid1
                                        80.0
                                                       80.0
 wlan11:atf_ssid2
                                        20.0
                                                       20.0
 ------:Unallocated Airtime
                                         0.0
```

**Verify the airtime fairness weight from real traffic**

When two similar clients connect with two SSIDs, downlink traffic is passed from Ethernet to the wireless client with the same bit rate.

This example shows that `tx_bytes` from `atf_br1` is almost four times higher than `atf_br2`.

**To view traffic statistics from SSID1:**

```
PS423E3X16000029 # cw_diag -d vap 90:6C:AC:8A:66:10
  VAP extension info
Radio 1 VAP 0:
    tx_packets
                                 : 60543
    tx_bytes
                                 : 70608777
    tx_data_packets
                                 : 60543
    tx_data_bytes
                                 : 70608777
    tx_datapyld_bytes
                                 : 68308143
    tx_ucast_data_packets
                                 : 57462
    tx_mbcast_data_packets
                                 : 3081
    tx_discard
                                 : 94193
```

<!-- page 61 -->
**To view traffic statistics from SSID2:**

```
PS423E3X16000029 # cw_diag -d vap 90:6C:AC:8A:66:11
  VAP extension info
Radio 1 VAP 1:
    tx_packets
                                 : 18839
    tx_bytes
                                 : 19731946
    tx_data_packets
                                 : 18839
    tx_data_bytes
                                 : 19731946
    tx_datapyld_bytes
                                 : 19016064
    tx_ucast_data_packets
                                 : 15760
    tx_mbcast_data_packets
                                 : 3079
    tx_discard
                                 : 84924
```

## Configuring data rates

Each of the 802.11 protocols support specifying the rates at which data is transmitted between the AP and client. These data rates can be configured at the VAP level.

- 802.11a/b/g/n data rates on page 61

- 802.11ac/ax MCS rates on page 62

- 802.11be MCS rates on page 63

### 802.11a/b/g/n data rates

You can select which data rates can be used for 802.11a/b/g/n.

The 802.11 a, b, and g protocols are specified by data rate and include the Basic rates that are mandatory for clients to support. In the CLI, Basic rates are specified with the suffix "`basic`"—for example, "`12-basic`".

| 802.11a | Supports 6, 9, 12, 18, 24, 36, 48, and 54 Mb/s. |
|---|---|
| 802.11b/g | Supports 1, 2, 5.5, 6, 9,12, 18, 24, 36, 48, and 54 Mb/s. |

The 802.11n protocols are specified by the Modulation and Coding Scheme (MCS) Index and the number of spatial streams.

| 802.11n with 1 or 2 spatial streams | Supports mcs0/1, mcs1/1, mcs2/1, mcs3/1, mcs4/1, mcs5/1, mcs6/1, mcs7/1, mcs8/2, mcs9/2, mcs10/2, mcs11/2, mcs12/2, mcs13/2, mcs14/2, and mcs15/2. |
|---|---|
| 802.11n with 3 or 4 spatial streams | Supports mcs16/3, mcs17/3, mcs18/3, mcs19/3, mcs20/3, mcs21/3, mcs22/3, mcs23/3, mcs24/4, mcs25/4, mcs26/4, mcs27/4, mcs28/4, mcs29/4, mcs30/4, and mcs31/4. |

**To configure data rates for 802.11a/b/g/n - GUI:**

**1.** Enable Advanced Wireless Features on page 206. **2.** Navigate to *WiFi & Switch Controller > SSIDs* and create or edit an SSID.

<!-- page 62 -->

**3.** Under *Advanced Settings*, expand *Advanced rate controls* (see Advanced SSID options on page 222) and select which data rates you want to enable. For 802.11a and 802.11bg data rates, you can select the following options:

- *Mandatory*: Clients must support this data rate in order to associate with an access point on the controller.

- *Supported*: Any associated clients that support this data rate may communicate with the access point using that rate. However, the clients are not required to be able to use this rate in order to associate. For 802.11n, you can select the MCS on each spatial stream. **4.** When you are finished, click *OK*.

**To configure data rates for 802.11a/b/g/n - CLI:**

```
config wireless-controller vap
  edit <vap_name>
    set rates-11a 12-basic 18 24 36 48 54
    set rates-11bg 12-basic 18 24 36 48 54
    set rates-11n-ss34 mcs16/3 mcs18/3 mcs20/3 mcs21/3 mcs22/3 mcs23/3 mcs24/4 mcs25/4
end
```

### 802.11ac/ax MCS rates

You can refer to Modulation and Coding Scheme (MCS) index tables such as https://mcsindex.com.

The 802.11ac/ax protocols are specified by the MCS Index and the number of spatial streams. You can configure the maximum allowed data rates on the VHT (802.11ac) and HE (802.11ax) standards based on the number of spatial streams (up to 8 spatial streams).

In general, the VHT MCS should be set to the highest value the client and network can reliably support. The AP and client then negotiates the highest possible data rate to use.

Not all MCS rates are configurable.

- In 802.11ac, only 7, 8, 9, and 11 are configurable.

- In 802.11ax, only 7, 9, and 11 are configurable.

Enabling MCS data rate with MCS index 9 will automatically enable a data rate with MCS index 8.

| **Data rate commands** | **Example** |
|---|---|
| `set rates-11ac-mcs-map` `Comma` `separated list of max supported VHT MCS` `for spatial streams 1 through 8, max supported` `mcs option:` `-` `spatial streams not supported.` `7` `support for VHT-MCS 0-7 for n spatial` `streams.` `8` `support for VHT-MCS 0-8 for n spatial` | For example, mcs5/1 is converted to 7 to represent VHT-MCS 0-7 for n spatial streams: `set rates-11ac-mcs-map "7"` You can also disable both the 1 and 2 spatial streams: `set rates-11ac-mcs-map "-,-,8,8"` In the captured beams, the 1 and 2 spatial streams will be shown as "Not Supported". |
| **Data rate commands** | **Example** |
| `streams.` `9` `support for VHT-MCS 0-9 for n spatial` `streams.` `11` `support for VHT-MCS 0-11 for n spatial` `streams.` |  |
| `set rates-11ax-mcs-map` `Comma` `separated list of max supported HE MCS` `for spatial streams 1 through 8, max supported` `mcs option:` `-` `spatial streams not supported.` `7` `support for HE-MCS 0-7 for n spatial` `streams.` `9` `support for HE-MCS 0-9 for n spatial` `streams.` `11` `support for HE-MCS 0-11 for n spatial` `streams.` | For example, mcs8/2 is converted to 9 to represent HE-MCS 0-9 for n spatial streams: `set rates-11ax-mcs-map "-,9"` |

<!-- page 63 -->

If the values `rates-11ax-mcs-map` and `rates-11ac-mcs-map` are not set in the VAP, then the maximum data rate setting, `11`, is used by default.

**To configure MCS rates for 802.11ac/ax - CLI:**

The following example configuration on a 4x4 AP shows how to set data rates for four streams where stream 5-8 are not supported. The numbers used in this example are separated by commas that correspond to MCS values in the 802.11ax and 802.11ac Wi-Fi standards.

```
config wireless-controller vap
  edit "new_rate_test"
    set rates-11ac-mcs-map "7,8,9,8"
    set rates-11ax-mcs-map "7,9,11,7"
  next
end
```

### 802.11be MCS rates

The 802.11be (Wi-Fi 7) protocol is specified by the MCS Index and the number of spatial streams. You can configure the maximum allowed MCS data rate on each bandwidth.

| **Data rate commands** | **Description** |
|---|---|
| rates-11be-mcs-map | Comma separated list of max NSS that supports EHT-MCS 0-9, 10-11, 12-13 for 20MHz/40MHz/80MHz bandwidth. |
| **Data rate commands** | **Description** |
| rates-11be-mcs-map-160 | Comma separated list of max NSS that supports EHT-MCS 0-9, 10-11, 12-13 for 160MHz bandwidth. |
| rates-11be-mcs-map-320 | Comma separated list of max NSS that supports EHT-MCS 0-9, 10-11, 12-13 for 320MHz bandwidth. |

<!-- page 64 -->

**To configure MCS rates for 802.11be - CLI:**

```
config wireless-controller vap
  edit <vap_name>
    set rates-11be-mcs-map-320 9
  next
end
```
