---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Access point configuration"
title: "LAN port options"
pages: [272, 281]
---

# LAN port options

<!-- page 272 -->

FortiAPs have at least one Ethernet port that operates as a WAN port to provide management connection to a WiFi Controller such as FortiGate or FortiManagement Cloud. Some FortiAP models have multiple LAN ports that can provide wired network access.

There are some differences in LAN configuration among FortiAP models:

- Some FortiAP models have one WAN port and one or more LAN ports. By default, the LAN ports are offline. You can directly configure LAN port operation via the web UI of a WiFi Controller, or in the FortiGate CLI (`config wireless-controller wtp-profile` > `config lan`).

- Other FortiAP models have two ports, labeled LAN1 and LAN2. By default, LAN1 and LAN2 are direct pass-through ports, and can work as the WAN interface. When necessary, the LAN1 and LAN2 ports can be re-configured for WAN-LAN operation.

For information on which FortiAP models have configurable WAN/LAN ports, refer to the FortiAP product data sheet.

This section covers the following topics:

<!-- page 273 -->

- Configuring a port to WAN-LAN operation mode on page 273

- Bridging a LAN port with the WAN port on page 274

- Bridging a LAN port with an SSID on page 275

- Configuring FortiAP LAN ports on page 276

- Verifying wired clients connected to FortiAP LAN ports on page 278

## Configuring a port to WAN-LAN operation mode

Some FortiAP models have two LAN ports instead of having both a WAN port and a LAN port. You can configure one of the LAN ports to operate in WAN-LAN mode. To do so, you must first configure the CLI in the FortiGate, and then again in the CLI of the FortiAP.

**To configure a port to WAN-LAN operation:**

**1.** From the FortiGate, set the WAN port mode to operate in WAN-LAN option. You can configure this from both the FortiGate GUI and CLI.

- **To configure from the FortiGate GUI:** **i.** Ensure *Advanced Wireless Features* is enabled (see Advanced Wireless Features on page 206). **ii.** Go to *WiFi & Switch Controller > Operation Profiles* and edit or create a FortiAP profile for the FortiAP platform you want. **iii.** Locate the *LAN Ports* section and set the *Port mode* to *Uplink & Bridge*. **iv.** When you are finished, click *OK*.

- **To configure from the FortiGate CLI:**

```
config wireless-controller wtp-profile
  edit <profile_name>
    set wan-port-mode wan-lan
end
```

By default, the `wan-port-mode` is set to `wan-only`. Once the `wan-port-mode` is set to `wan-lan`, LAN Port options become available in the web UI and the CLI of WiFi controller, similar to FortiAP models that have labeled WAN and LAN ports. **2.** Configure the FortiAP CLI (see FortiAP CLI access on page 251) to enable WAN-LAN mode. You can configure this individually per AP, or mass apply it using the FortiAP Configuration Profiles.

If this is step is not done, then the FortiAP can still bridge wired connections, but only to the same subnet that the FortiAP is connected to (for example, always Bridge to LAN, even if the FortiAP Profile is set different).

- **To enable WAN-LAN mode on individual FortiAP and FortiAP-W2 models:**

```
cfg -a WANLAN_MODE=WAN-LAN
cfg -c
```

*Note*: By default, `WANLAN_MODE` is set to `WAN-ONLY`.

- **To enable WAN-LAN mode on individual FortiAP-U models:**

```
cfg -a FAP_ETHER_TRUNK=3
cfg -c
```

<!-- page 274 -->
*Note*: By default, `FAP_ETHER_TRUNK` is set to `0`.

- **To mass apply using a FortiAP Configuration Profile - GUI:** **i.** Go to *WiFi & Switch Controller > Operation Profiles > FortiAP Configuration Profile* and click *Create* *new*. **ii.** Enter a *Name* and set *Family* to *FortiAP.* **iii.** Under *Command list*, click *Create new* and configure the following:

| Name | *WANLAN_MODE* |
|---|---|
| Type | *Non-password* |
| Value | *WAN-LAN* |

**iv.** When you are finished, click OK to commit the entry, and the click OK again to save the Profile.

- **To mass apply using a FortiAP Configuration Profile - CLI:**

```
config wireless-controller apcfg-profile
  edit <profile_name>
    config command-list
      edit 1
        set name 'WANLAN_MODE'
        set value 'WAN-LAN'
      next
    end
  next
end
```

**3.** Once the WiFi Controller and the FortiAP are both configured, LAN port bridging will follow the logic defined in the FortiAP Operation Profile.

The FortiAP's uplink port to the switch only allows VLANs that are configured as part of the bridge-mode SSIDs assigned to the FortiAP. For example, if two bridge-mode SSIDs are configured for the FortiAP (One for VLAN100 and one for VLAN200), then the FortiAP can only send or receive traffic tagged for VLAN100 and VLAN200. This is useful to note in case the FortiAP is intended to be used as a bridge between two separate layer-2 switch networks.

## Bridging a LAN port with the WAN port

Bridging a LAN port with the WAN port enables the FortiAP unit to be used as a hub which is also an access point.

In this configuration:

- The LAN port and the WAN port work together as a layer-2 bridge.

- Wired clients are allowed to access the LAN port directly and send/receive data throughout the WAN port without authentication.

<!-- page 275 -->

- Wired client traffic has the same VLAN ID as that of the WAN port, that is, it has no VLAN tag when `AP_MGMT_` `VLAN_ID` is `0` (by default), or it is tagged with the same VLAN ID as the current `AP_MGMT_VLAN_ID` value (range 1 to 4094).

- Wired LAN clients are in the same subnet as the FortiAP itself. If wired clients use DHCP address mode, they can get IP addresses assigned by a DHCP server behind the WAN port.

**Example configuration:**

```
config wireless-controller wtp-profile
  edit "FAP231G-LAN"
    config platform
      set type 231G
    end
    set wan-port-mode wan-lan
      config lan
        set port-mode bridge-to-wan
    end
  next
end
```

For configuration instructions, see Configuring FortiAP LAN ports on page 276.

## Bridging a LAN port with an SSID

Bridging a LAN port with an SSID on the same FortiAP combines traffic from both sources to provide a single broadcast domain for wired and wireless users.

In this configuration:

- The LAN port and the SSID interface work together as a layer-2 bridge.

- The SSID security mode or wireless authentication does not apply to wired clients accessing the LAN port. Wired clients are allowed by default, or undergo MAC-address based authentication configured per LAN port. For information on configuring MAC address authentication, see MAC Authentication for LAN port hosts on page 279

- Wired client traffic follows the VLAN ID assignment of the SSID interface. For static VLANs, wired client traffic has no VLAN tag when the SSID VLAN ID is 0 (by default), or it is tagged with the SSID VLAN ID (range 1 to 4094).

- When the SSID traffic mode is Tunnel, wired LAN clients are in the same subnet of the SSID (or its subordinate VLAN) interface on the FortiGate. If wired clients use DHCP address mode, they can get IP addresses from the DHCP server as configured under the SSID (or sub VLAN) interface in the FortiGate.

- When the SSID traffic mode is Bridge, wired client traffic (with or without a VLAN tag) is bridged locally to the FortiAP WAN port, while the WAN port works as a trunk port. If wired clients use DHCP address mode, they can get IP addresses assigned by a DHCP server behind the WAN port (no VLAN tag) or the corresponding VLAN segment (VLAN tagged).

<!-- page 276 -->

**Example configuration:**

```
config wireless-controller vap
  edit "ssid-tunnel"
    set ssid "ssid-tunnel"
    set security wpa3-sae
    set sae-password ********
  next
  edit "ssid-bridge"
    set ssid "ssid-bridge"
    set security wpa3-sae
    set sae-password ********
    set local-bridging enable
    set vlanid 100
  next
end
config wireless-controller wtp-profile
  edit "FAP23JF-LAN"
    config platform
      set type 23JF
    end
    config lan
      set port1-mode bridge-to-ssid
      set port1-ssid "ssid-tunnel"
      set port2-mode bridge-to-ssid
      set port2-ssid "ssid-bridge"
    end
  next
end
```

The "port1" LAN traffic has no VLAN tag and is sent to the FortiGate through a CAPWAP-data tunnel the same way as the "ssid-tunnel" SSID traffic.

The "port2" LAN traffic is bridged to the local network out of the FortiAP WAN port and has VLAN ID 100 tagged. From the perspective of wired clients, the `vlanid` setting carried by a local-bridging SSID is the most useful information for their local traffic bridging and VLAN ID tagging purposes, especially when the required VLAN is different from the FortiAP's own `AP_MGMT_VLAN_ID`.

For configuration instructions, see Configuring FortiAP LAN ports on page 276.

## Configuring FortiAP LAN ports

You can configure FortiAP LAN ports for APs through a FortiAP Profile. A profile applies to APs that are the same model and share the same configuration. If you have multiple models or different configurations, you might need to create several FortiAP Profiles. You can also override FortiAP Profile configurations by editing the individual AP directly.

### Configuring FortiAP LAN ports using profiles

FortiAP profiles apply configurations to multiple APs of the same model.

<!-- page 277 -->

**To configure FortiAP LAN ports - GUI:**

**1.** If your FortiAP unit has LAN ports, but no WAN ports, enable LAN port options in the CLI. See Configuring a port to WAN-LAN operation mode on page 273. **2.** Go to *WiFi and Switch Controller > FortiAP Profiles*. **3.** Edit the default profile for your FortiAP model or select *Create New*. **4.** If you are creating a new profile, enter a *Name* and select the correct *Platform* (model). **5.** Select SSIDs. **6.** In the *LAN Port* section, set *Mode* to *Bridge to* and select an SSID or *WAN Port* as needed. On some models with multiple LAN ports, you can set *Mode* to *Custom* and configure the LAN ports individually. Enable each port that you want to use and select an SSID or *WAN Port* as needed. **7.** Select *OK*.

Be sure to select this profile when you authorize your FortiAP units.

**To configure FortiAP LAN ports - CLI:**

In this example, the default FortiAP-23JF profile is configured to bridge LAN port1 to the office SSID and to bridge the other LAN ports to the WAN port.

```
config wireless-controller wtp-profile
  edit "FAP23JF-default"
    config platform
      set type 23JF
    end
      config lan
        set port1-mode bridge-to-ssid
        set port1-ssid "office"
        set port2-mode bridge-to-wan
        set port3-mode bridge-to-wan
    end
  next
end
```

In this example, the default FortiAP-231G profile is configured to bridge the LAN port to the office SSID.

```
config wireless-controller wtp-profile
  edit "FAP231G-default"
    config platform
      set type 231G
    end
    set wan-port-mode wan-lan
    config lan
      set port-mode bridge-to-ssid
      set port-ssid "office"
    end
  next
end
```

<!-- page 278 -->
### Configuring individual FortiAP LAN ports

For an individual AP, you can override the FortiAP profile settings by editing device configurations directly.

**To override FortiAP Profile LAN port configurations - GUI:**

**1.** Go to *WiFi and Switch Controller > Managed FortiAPs*. **2.** Select the FortiAP unit from the list and select *Edit*. **3.** Select the *FortiAP Profile*, if this has not already been done. **4.** In the *LAN Port* section, select *Override*. The options for *Mode* are shown. **5.** Set *Mode* to *Bridge to* and select an SSID or *WAN Port* as needed. On some models with multiple LAN ports, you can set *Mode* to *Custom* and configure the LAN ports individually. Enable and configure each port that you want to use. **6.** Select *OK*.

**To override FortiAP Profile LAN port configurations - GUI:**

In this example, a FortiAP unit's configuration overrides the FortiAP Profile to bridge the LAN port to the office SSID.

```
config wireless-controller wtp
  edit "FP231GTF22000022"
    set admin enable
    set wtp-profile "FAP231G-default"
    set override-wan-port-mode enable
    set wan-port-mode wan-lan
    set override-lan enable
    config lan
      set port-mode bridge-to-ssid
      set port-ssid "office"
    end
  next
end
```

## Verifying wired clients connected to FortiAP LAN ports

Once the FortiGate and FortiAP have WAN-LAN operation and LAN Port Mode options configured, you can verify and collect data about connected wired clients such as their mode of connection, Tx/Rx rate, authentication status, and OS details. The information is displayed in the FortiGate CLI using `diagnose` `wireless-controller wlac -c lan-sta`.

The FortiAP LAN1 port must be connected to the FortiGate. The FortiAP LAN2 port must be connected to the wired clients, either directly to the LAN2 port or through a switch connected to LAN2.

<!-- page 279 -->

```
# diagnose wireless-controller wlac -c lan-sta
-------------------------------LAN STA
                                          1----------------------------
LAN STA mac
                : 00:24:9b:79:df:48 (0-1.1.1.2:5246)
    pId
                : 0  BR-TO-TUN-SSID Example_SSID
    vlan
                : 0
    macauth
                : No
    ip
                : 95.1.1.2  ARP  48 seconds
    ip6
                : fe80::ddaa:41b0:4633:30dd  ARP  4945 seconds  666 pkts
    host info
                : VAN-301127-PC1
    vci info
                : MSFT 5.0
    os info
                : Windows
    uplink
                : 226.00bps 33637 pkts 7221244 bytes 9 seconds
    downlink
                : 31.00bps 29085 pkts 15442358 bytes 9 seconds
-------------------------------Total
                                        1 LAN STAs----------------------------
```

## MAC Authentication for LAN port hosts

The following models and versions support the MAC authentication on LAN port:

- FAP-U 6.2.0 and later, managed by FGT running FOS 6.4.3+, without RADIUS accounting and dynamic VLAN assignment.

- FAP 7.0.0 and later, FAP-W2 7.0.0 and later, FAP-C 5.4.3, managed by FGT running FOS 7.0.0+, with RADIUS accounting and dynamic VLAN assignment.

There are two methods for authenticating hosts connected to a LAN port:

- RADIUS-based MAC authentication; and

- MAC address group based from FortiGate.

**To configure RADIUS-based MAC authentication:**

**1.** On a RADIUS server, add user entries that have the same username and password as the MAC addresses of the hosts connecting through the LAN port (see Configuring user authentication on page 143). The MAC-address user entries can have additional RADIUS attributes added for dynamic VLAN ID assignment (see Configuring dynamic user VLAN assignment on page 128). **2.** Prepare a VAP with the "`radius-mac-auth`" feature enabled, and then set the MAC authentication of the LAN port to the RADIUS method.

```
 config wireless-controller vap
   edit "port-mac"
      set ssid "lan-bridge-port-mac"
      set security open
      set radius-mac-auth enable
      set radius-mac-auth-server "peap"
      set schedule "always"
      set port-macauth radius
      set port-macauth-timeout 300
      set port-macauth-reauth-timeout 180
      set dynamic-vlan enable
   next
end
```

<!-- page 280 -->
**3.** Assign the VAP to a LAN port with the "`bridge-to-ssid`" mode in an AP profile. **Note:** In order for the LAN authentication to take effect, the same VAP must be set under an AP radio at the same time.

```
 config wireless-controller wtp-profile
   edit "AP profile"
      config platform
         set type 23JF
      end
      config lan
         set port1-mode bridge-to-ssid
         set port1-ssid "port-mac"
      end
      config radio-1
         set band 802.11ax,n,g-only
         set vap-all manual
         set vaps "port-mac"
      end
      ... ...
      ... ...
   next
end
```

**To configure address group based MAC authentication:**

**1.** On FortiGate WiFi controller, add an address group containing MAC addresses with either an allow or deny policy (see Adding a MAC filter on page 111).

```
config wireless-controller address
   edit "001"
      set mac 01:02:03:0a:0b:0c
      set policy allow
   next
   edit "002"
      set mac 01:02:03:0a:0b:0d
      set policy deny
   next
end
config wireless-controller addrgrp
   edit "mac-group"
      set default-policy deny
      set addresses "001" "002"
   next
end
```

**2.** In a VAP, first select the address group for the "MAC filter" feature, and then set the MAC authentication of the LAN port to `address-group`.

```
 config wireless-controller vap
   edit "port-mac"
      set ssid "lan-bridge-port-mac"
      set security open
      set address-group "mac-group"
      set port-macauth address-group
   next
end
```

**3.** Assign the VAP to a LAN port with the "`bridge-to-ssid`" mode in an AP profile.

<!-- page 281 -->

**Note:** In order for the LAN authentication to take effect, the same VAP must be set under an AP radio at the same time.

```
 config wireless-controller wtp-profile
   edit "AP profile"
      config platform
         set type 23JF
      end
      config lan
         set port1-mode bridge-to-ssid
         set port1-ssid "port-mac"
      end
      config radio-1
         set band 802.11ax,n,g-only
         set vap-all manual
         set vaps "port-mac"
      end
      ... ...
      ... ...
   next
end
```
