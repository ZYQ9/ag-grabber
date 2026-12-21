---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Wireless network configuration"
title: "Advanced Wireless Features"
pages: [206, 227]
---

# Advanced Wireless Features

<!-- page 206 -->

By default, the FortiGate GUI hides advanced features to simplify the site layout. You can go to *System >* *Feature Visibility* to enable different types advanced features, including Advanced Wireless Features.

After enabling Advanced Wireless Features, several entries in the Navigation bar will change names.

- Operations Profiles Entry on page 207: FortiAP, QoS, and FortiAP Configuration.

- Connectivity Profiles Entry on page 213: MPSK and Bonjour.

<!-- page 207 -->

- Protection Profiles Entry on page 220: WIDS and L3 Firewall (also known as L3 Access Control List configurations for FortiAPs).

- The following additional advanced wireless features under the Advanced SSID options on page 222 and Advanced WiFi Settings options on page 225 become available. o *SSIDs > Edit Interface.* o *WiFi Settings.*

Note that this guide is intended to be used when Advanced Wireless Features is disabled, and therefore uses the default entry names. If a topic covers a feature that requires Advanced Wireless Features to be enabled, it will specify users must first enable Advanced Wireless Features.

**To enable Advanced Wireless Features - GUI:**

**1.** From the FortiOS GUI, go to *System > Feature Visibility*. **2.** Under the *WiFi & switch controller*, expand WiFi Controller and enable *Advanced Wireless Features*.

**3.** Click *Apply*. The Navigation bar reloads with the new features visible.

**To enable Advanced Wireless Features - CLI:**

```
config system settings
    set gui-advanced-wireless-features enable
end
```

## Operations Profiles Entry

When you enable Advanced Wireless Features, FortiAP Profiles is renamed to Operation Profiles and contains additional tabs that enable you to manage QoS and FortiAP Configuration profiles.

<!-- page 208 -->

### FortiAP Profiles

When you create or edit a FortiAP profile, you can apply a FortiAP Configuration Profile (see FortiAP Configuration Profiles on page 211) and configure additional advanced settings:

These fields correspond to the following CLI settings under `config wireless-controller wtp-profile`:

| DTLS Policy | Select which DTLS policy you want to apply to the profile. See WiFi data channel encryption on page 370. | `set dtls-policy {option1},` `{option2}, …` |
|---|---|---|

<!-- page 209 -->

| Maximum client count | Limit the number of clients. See Limiting the number of clients on page 114. | `set max-clients {integer}` |
|---|---|---|
| Handoff RSSI | Set the minimum handoff RSSI threshold for when FortiAP applies load balancing to a client. See Setting the handoff RSSI threshold on page 355. | `set handoff-rssi {integer}` |
| Handoff threshold | Set the number of clients at which AP load balancing begins. See Setting the AP load balance threshold on page 355. | `set handoff-sta-thresh {integer}` |
| LED usage | Enable or disable LEDs. When you enable LED usage, you can also assign recurring firewall schedules for illuminating the LEDs. See LED options on page 291. | `set led-state [enable\|disable]` `set led-schedules <name1>,` `<name2>, ...` |

### QoS Profiles

In the *QoS Profiles* tab, you can create or edit Quality of Service (QoS) profiles. A QoS profile can be added to an SSID (Virtual AP) setting for a FortiAP. It cannot be used in an SSID based on the local radio of a FortiWiFi unit.

Click *Create new* to create a QoS profile.

These fields correspond to the following CLI settings under `config wireless-controller qos-profile`:

| Name | Enter a name for the profile. | `edit <name>` |
|---|---|---|

<!-- page 210 -->

| Comment | Optionally, enter comments. | `set comment {string}` |
|---|---|---|
| Maximum uplink bandwidth for SSIDs | The maximum uplink speed (VAPs), in Kbps. | `set uplink {integer}` |
| Maximum downlink bandwidth for SSIDs | The maximum downlink speed (VAPs), in Kbps. | `set downlink {integer}` |
| Maximum uplink bandwidth for clients | The maximum uplink speed (Clients), in Kbps. | `set uplink-sta {integer}` |
| Maximum downlink bandwidth for clients | The maximum downlink speed (Clients), in Kbps. | `set downlink-sta {integer}` |
| Client rate burst | Enable/disable client rate burst. | `set burst [enable\|disable]` |
| WMM Control | Enable/disable WiFi Multimedia (WMM) control. | `set wmm [enable\|disable]` |
| U-APSD power save mode | Enable/disable WMM Unscheduled Automatic Power Save Delivery (U-APSD) power save mode. This option is only available if *WMM Control* is enabled. | `set wmm-uapsd [enable\|disable]` |
| Call admission control | Enable/disable WMM call admission control. This option is only available if *WMM Control* is enabled. | `set call-admission-control` `[enable\|disable]` |
| Maximum VoWLAN phones count | Maximum number of Voice over WLAN. Shown when *Call admission control* is enabled. | `set call-capacity {integer}` |
| Bandwidth admission control | Enable/disable WMM bandwidth admission control. This option is only available if *Call admission* *control* is enabled. | `set bandwidth-admission-control` `[enable\|disable]` |
| Maximum bandwidth capacity (Kbps) | Maximum bandwidth capacity allowed. Shown when Bandwidth admission control is enabled | `set bandwidth-capacity` `{integer}` |
| DSCP mapping | Enable/disable differentiated Services Code Point (DSCP) mapping. | `set dscp-wmm-mapping` `[enable\|disable]` |
| Voice access | DSCP mapping for voice access. Shown when *DSCP mapping* is enabled. | `set dscp-wmm-vo <id1>, <id2>, …` |
| Video access | DSCP mapping for video access | `set dscp-wmm-vi <id1>, <id2>, …` |
|  | Shown when *DSCP mapping* is enabled. |  |
| Best effort access | DSCP mapping for best effort access. Shown when *DSCP mapping* is enabled. | `set dscp-wmm-be <id1>, <id2>, …` |
| Background access | DSCP mapping for background access Shown when *DSCP mapping* is enabled. | `set dscp-wmm-bk <id1>, <id2>, …` |
| DSCP marking | Enable/disable differentiated Services Code Point (DSCP) marking.. | `set wmm-dscp-marking` `[enable\|disable]` |
| Voice access | DSCP marking for voice access. Shown when *DSCP marking* is enabled. | `set wmm-vo-dscp {integer}` |
| Video access | DSCP marking for video access. Shown when *DSCP marking* is enabled. | `set wmm-vi-dscp {integer}` |
| Best effort access | DSCP marking for best effort access. Shown when *DSCP marking* is enabled. | `set wmm-be-dscp {integer}` |
| Background access | DSCP marking for background access. Shown when *DSCP marking* is enabled. | `set wmm-bk-dscp {integer}` |

<!-- page 211 -->

### FortiAP Configuration Profiles

In the *FortiAP Configuration Profiles* tab, you can create or edit FortiAP Configuration Profiles for managing local FortiAP configurations.

Click *Create new* to create a FortiAP Configuration profile. You can select which FortiAP family you want to apply local configurations to.

<!-- page 212 -->

In *Command list*, you can create a list of commands you want to apply to a local FortiAP. Enter the name of the command you want to apply and the value you want to take effect. These fields correspond to the following CLI settings under `config wireless-controller apcfg-profile`:

| Name | Enter a name for the profile. | `edit <name>` |
|---|---|---|
| Comment | Optionally, enter comments. | `set comment {var-string}` |
| FortiAP family | FortiAP family type. | `set ap-family [fap\|fap-u\|...]` |
| Command list > New / Edit Command | Configure FortiAP local configuration commands. For the command names and possible values, see FortiAP CLI configuration and diagnostics commands on page 543 | `config command-list` |
| ID | Enter a command ID. | `edit <id>` |
| Name | Enter the name of the FortiAP local configuration command name. For example, AC_DISCOVERY_TYPE. | `set name {string}` |
| Type | Select the command type. | `set type [non-` `password\|password]` |
| Value/Password | Set the AP local configuration command value or password depending on the command *Type* you selected. For example, if you entered AC_ DISCOVERY_TYPE, enter 6 for Multicast. | `set value {string} / set` `passwd-value {password}` |
| Waiting time | Maximum waiting time in minutes for the AP to join the wireless controller after applying AP | `set ac-timer {integer}` |
|  | local configuration. |  |
| Type | Validation controller type: • *Default*: This controller is the one and only controller that the AP could join after applying AP local configuration. • *Specify*: Specified controller is the one and only controller that the AP could join after applying AP local configuration. • *Defined by FortiAP Configuration*: Any controller defined by AP local configuration after applying AP local configuration. | `set ac-type` `[default\|specify\|...]` |
| IP | IP address of the validation controller that AP must be able to join after applying AP local configuration. Shown when *Type* is set to *Specify*. | `set ac-ip {ipv4-address}` |
| Port | Port of the validation controller that AP must be able to join after applying AP local configuration. Shown when *Type* is set to *Specify*. | `set ac-port {integer}` |

<!-- page 213 -->

## Connectivity Profiles Entry

You can access Connectivity Profiles to manage your MPSK and Bonjour profiles.

### MPSK Profiles

After you click *Connectivity Profile*, the *MPSK Profiles* tab loads by default. From there you can create or edit MPSK profiles to manage multiple pre-shared keys.

Click *Create new* to create an MPSK profile.

<!-- page 214 -->

From there you can make the following configurations:

- Select a security *Type*.

- Select if you want to enable *MPSK external server authentication*.

- Enter the *Maximum concurrent client count*.

- Click *Add* to create or import MPSK groups and determine how you want to *Create*, *Generate*, or *Import* MPSK keys.

These fields correspond to the following CLI settings under `config wireless-controller mpsk-profile`:

| Name | MPSK profile name. | `edit <name>` |
|---|---|---|
| Type | Select the security type of keys for this profile. | `set mpsk-type [wpa2-` `personal\|wpa3-sae\|...]` |
| MPSK external server authentication | Enable/Disable MPSK external server authentication. | `set mpsk-external-server-auth` `[enable\|disable` |
| MPSK external server | RADIUS server to be used to authenticate MPSK users. | `set mpsk-external-server` `{string}` |
| Maximum concurrent client count | Maximum number of concurrent clients that connect using the same passphrase in multiple PSK authentication. | `set mpsk-concurrent-clients` `{integer}` |
| MPSK Group List > New/Edit MPSK Group | List of multiple PSK groups. | `config mpsk-group` |
| Name | MPSK group name. | `edit <name>` |
| VLAN type | MPSK group VLAN options. | `set vlan-type [no-vlan\|fixed-` `vlan]` |
| VLAN ID | Optional VLAN ID. Shown when *VLAN type* is set to *Fixed VLAN*. | `set vlan-id {integer}` |
| MPSK key list > New / Edit MPSK Key | List of multiple PSK entries. | `config mpsk-key` |
| Name | Pre-shared key name. | `edit <name>` |
| Comment | Enter optional comment. | `set comment {var-string}` |
| Type | Select the security type of the key. | `set key-type [wpa2-` `personal\|wpa3-sae]` |
| SAE password | WPA3 SAE password. | `set sae-password` `{password}` |
| SAE-PK authentication | Enable/disable WPA3 SAE-PK. | `set sae-pk` `[enable\|disable]` |
| SAE-PK private key | Private key used for WPA3 SAE-PK authentication. | `set sae-private-key` `{string}` |
| Pre-shared key | WPA Pre-shared key. | `set passphrase {password}` |
| MAC address | MAC address. | `set mac {mac-address}` |
| Client limit type | MPSK client limit type options. • *Default*: Use the value in profile configuration. • *Unlimited*: Unlimited number of clients. • *Specified*: Specify the *Client limit*. | `set concurrent-client-` `limit-type` `[default\|unlimited\|...]` |
| Client limit | Number of clients that can connect using this pre-shared key. | `set concurrent-clients` `{integer}` |
|  | Shown when *Client limit type* is set to *Specified*. |  |
| MPSK schedule | Firewall schedule for MPSK passphrase. The passphrase will be effective only when at least one schedule is valid. | `set mpsk-schedules <name1>,` `<name2>, …` |

<!-- page 215 -->

<!-- page 216 -->

### Bonjour Profiles

Bonjour is Apple's zero configuration networking protocol. Bonjour profiles allow FortiAPs to connect to networks using Bonjour. You can create or edit Bonjour profiles by clicking the *Bonjour Profiles* tab.

Click *Create new* to create a Bonjour profile.

From there you can create and add policies that determine which services you want to advertise across the network.

<!-- page 217 -->

These fields correspond to the following CLI settings under `config wireless-controller bonjour-profile`:

| Name | Enter a name for the profile. | `edit <name>` |
|---|---|---|
| Comment | Optionally, enter comments. | `set comment {string}` |
| Policy list > New/Edit Bonjour Policy | Configure the policy list. | `config policy-list` |
| Policy ID | Enter the Policy ID. | `edit <policy-id>` |
| Description | Description of the Bonjour profile policy. | `set description {string}` |
| Source VLAN | The VLAN ID that the Bonjour service will be advertised from. | `set from-vlan {string}` |
| Destination VLAN | The VLAN ID that the Bonjour service will be made available to. | `set to-vlan {string}` |
| Services | Select services for the VLAN. | `set services {option1},` `{option2}, …` |

**To apply a Bonjour profile at the FortiAP profile level - CLI:**

Once you create a Bonjour profile, you can apply it at the FortiAP profile and device level.

<!-- page 218 -->

```
config wireless-controller wtp-profile
  edit FAP234F-default
    set bonjour-profile "Example-Bonjour-Profile"
  next
end
```

If a Bonjour profile is applied at both the device and profile level, the configuration made at the device level takes precedence. If a Bonjour profile is applied to multiple APs, the APs execute an algorithm to determine the Bonjour Default Gateway. The AP with the highest base MAC address is selected as the primary default gateway while the other APs are designated as backup default gateways in case the primary default gateway becomes unavailable.

**To verify that the Bonjour profile is successfully applied to a FortiAP:**

**1.** From the FortiAP CLI, enter `cw_diag -c bonjour`:

```
cw_diag -c bonjour
Bonjour Gateway: Controlled by AC
Configured Bonjour Vlans:
    10
          ==> 20
                    services 00000001  all
    101
          ==> 202
                    services 00000001  all
Total 2 Bonjour Vlans
Bonjour Gateway Election Info:
1/2 e8:ed:d6:a5:2e:e8 state=cap,8825 live=16605 age=1
2/2 e8:ed:d6:a5:31:08 state=oper,8807 live=8825 age=1
---- e0:23:ff:b2:18:68 state=cap,16609
```

The diagnoses output also provides details of the last election process under "Bonjour Gateway Election Info". The AP with the MAC address of `8:ed:d6:a5:31:08` is in the `oper` state, meaning it serves as the default gateway. The other APs are in the `cap` state, meaning they act as back-up gateways in case the primary gateway becomes unavailable. If there are any more APs in the same setup, they will go into a `hold` state.

### Isolate mDNS traffic on the Bonjour profile

Bonjour profiles can isolate multicast Domain Name System (mDNS) traffic using the Micro-Location feature. Micro-Location confines mDNS traffic originating from one location so that it remains isolated from other locations. In this scenario, "location" is defined by the FortiAP group configured on the FortiGate.

This enables you to confine mDNS traffic within designated areas of the network, specifically targeting the same SSID and VLAN, on a per-AP or AP group level. For example, you can segregate your FortiAPs by zones such as floor1 or floor2.

**To isolate mDNS traffic with Micro-Location:**

In this example, there are four FortiAP devices located in two separate locations.

<!-- page 219 -->

**1.** Configure a Bonjour profile with a policy list and enable `micro-location`.

```
config wireless-controller bonjour-profile
  edit "micro-loc"
    set micro-location enable
    config policy-list
      edit 1
        set from-vlan "100"
        set to-vlan "200"
        set services airplay printers chromecast
      next
    end
  next
end
```

**2.** Apply the Bonjour profile to a FortiAP profile.

```
config wireless-controller wtp-profile
  edit "FAP231G-default"
    config platform
      set type 231G
    end
    set bonjour-profile "micro-loc"
    set handoff-sta-thresh 55
    config radio-1
      set mode disabled
    end
    config radio-2
      set band 802.11a 802.11n-5G 802.11ac-5G 802.11ax-5G
      set channel-bonding 40MHz
      set vap-all manual
      set vaps "wifi.fap.01" "wifi.fap.02"
    end
    config radio-3
      set mode disabled
    end
  next
end
```

**3.** Once the Bonjour profile is added to the FortiAP profile, the Bonjour function determines each FortiAP's location based on the FortiAP group the device belongs to. Since this example has four FortiAP units located in two places, you will need to create two FortiAP group to define each location.

<!-- page 220 -->

```
config wireless-controller wtp-group
  edit "Loc-1"
    set wtps "FP231GTF23042734" "FP231GTF23045868"
  next
  edit "Loc-2"
    set wtps "FP231GTF23046245" "FP231GTF23041369"
  next
end
```

**4.** From the FortiGate, verify the configurations have been successful made with `diagnose wireless-controller wlac -c bjprof`. **5.** From the FortiAPs in each location, verify the configurations have been successful made with `cw_diag -c` `bonjour` and `bjallow`.

## Protection Profiles Entry

When you enable Advanced Wireless Features, WIDS Profiles is renamed to Protection Profiles and contains additional tabs that enable you to manage L3 Firewall Profiles.

### WIDS Profiles

After you click *Protection Profiles*, the *WIDS Profiles* tab loads by default. From there you can create or edit WIDS profiles to configure the type of security threats you want to monitor.

### L3 Firewall Profile

In the *L3 Firewall Profiles* tab, you can create or edit L3 Firewall Profiles to configure the WiFi bridge access control list.

<!-- page 221 -->

Click *Create new* to create a L3 Firewall profile.

From there, you can create rules for IPv4 or IPv6 access control lists to allow or deny traffic that matches the configured policy.

These fields correspond to the following CLI settings:

| L3 Firewall Profiles > New/Edit L3 Firewall Profile | `config wireless-controller access-control-list` |
|---|---|
| Name | `edit <name>` |
| Comment | `set comment {string}` |
| IPv4 rule list > New/Edit IPv4 Rule | `config layer3-ipv4-rules` |
| ID | `edit <rule-id>` |
| Comment | `set comment {string}` |
| Source address | `set srcaddr {any \| local-LAN \| IPv4 address[/<network mask \|` `mask length>] \| fqdn}` |
| Source port | `set srcport {integer}` |
| Destination address | `set dstaddr {any \| local-LAN \| IPv4 address[/<network mask \|` `mask length>] \| fqdn}` |
| Destination port | `set dstport {integer}` |
| IANA protocol number | `set protocol {integer}` |
| Action | `set action [allow\|deny]` |
| IPv6 rule list > New/Edit IPv6 Rule | `config layer3-ipv6-rules` |
| ID | `edit <rule-id>` |
| Comment | `set comment {string}` |
| Source address | `set srcaddr {any \| local-LAN \| IPv6 address[/prefix length]` `\| fqdn}` |
| Source port | `set srcport {integer}` |
| Destination address | `set dstaddr {any \| local-LAN \| IPv6 address[/prefix length]` `\| fqdn}` |
| Destination port | `set dstport {integer}` |
| IANA protocol number | `set protocol {integer}` |
| Action | `set action [allow\|deny]` |

<!-- page 222 -->

## Advanced SSID options

When you create or edit an SSID, you can configure additional advanced settings.

<!-- page 223 -->

These fields correspond to the following CLI settings:

| 802.11k assisted roaming | When 802.11k is enabled, APs provide clients with a list of other neighboring APs and a site report, passively assisting roaming clients in deciding which APs to connect to. | `set 80211k` |
|---|---|---|
| 802.11v assisted roaming | When 802.11v is enabled, APs help clients choose the least congested AP by actively sending deauthentication frames to clients that try to connect to congested APs when other APs have better RSSI. | `set 80211v` |
| Multiband operation | Enable/disable Multiband Operation (see Configuring Agile Multiband Operation on page 227 | `set mbo` |
| Fast BSS transition | Enable/disable 802.11r Fast BSS Transition. | `set fast-bss-transition` |
| Probe response suppression | Enable/disable probe response suppression. | `set probe-resp-` `suppression` |
| Multicast enhancement | Enable/disable converting multicast to unicast to improve performance (see Enabling multicast enhancement on page 115). | `set multicast-enhance` |
| IGMP snooping | Enable/disable IGMP snooping to allow the wireless controller to detect which FortiAP(s) have IGMP clients. The wireless controller will only forward a multicast stream to the FortiAP where there is a listener for the multicast group. For more information, see Enabling IGMP Snooping on page 115. | `set igmp-snooping` |
| Radio sensitivity | Enable/disable software radio sensitivity. | `set radio-sensitivity` |
| Airtime weight | Set Airtime weight in percentage (see Airtime fairness on page 58). | `set atf-weight` |
| QoS profile | Enable to select a Quality of service profile. The QoS profile can be added to an SSID setting for a FortiAP to help to set up different QoS parameters for voice, video, data wireless networks, or guest/employee wireless networks. A QoS profile cannot be used in an SSID based on the local radio of a FortiWiFi unit. | `set qos-profile` |
| L3 firewall profile | Enable to select a Layer 3 firewall profile. L3 firewall profile provides granular access control of client traffic in your wireless network. An L3 firewall profile allows or denies traffic between wireless clients based on the configured source and destination IP addresses/ports and specific protocols. | `set access-control-list` |
| Sticky client removal | Enable/disable sticky client removal and configure the minimum threshold in dBM required for clients to be serviced by the AP. | `set sticky-client-` `remove` `set sticky-client-` `threshold-2g` `sticky-client-` `threshold-5g` `sticky-client-` `threshold-6g` |
| Advanced rate controls | Enable allowed data rates for *802.11a* and *802.11bg*: • *Mandatory*: Clients must support this data rate in order to associate with an access point on the controller. • *Supported*: Any associated clients that support this data rate may communicate with the access point using that rate. However, the clients are not required to be able to use this rate in order to associate. | `set rates-11a` `set rates-11bg` |

| Set allowed data rates for each *802.11n MCS* spatial stream. | `set rates-11n-ss12` `set rates-11n-ss34` |
|---|---|

<!-- page 224 -->

<!-- page 225 -->

## Advanced WiFi Settings options

More options are exposed on WiFi Settings page, including Duplicate SSID, DARRP related settings, Phishing SSID detection setting, and SNMP settings.

These fields correspond to the following WiFi CLI settings under `config wireless-controller setting`:

| Duplicate SSID | Enable/disable allowing VAPs to use the same SSID name in the same VDOM. | `set duplicate-ssid [enable\|disable]` |
|---|---|---|
| DARRP optimization interval (seconds) | Time for running Distributed Automatic Radio Resource Provisioning. | `set darrp-optimize {integer}` |
| DARRP optimization schedule | Firewall schedules for DARRP running time. DARRP will run periodically based on darrp-optimize within the schedules. Separate multiple schedule names with a space. | `set darrp-optimize-schedules <name1>,` `<name2>, …` |
| Phishing SSID detection setting | Enable/disable phishing SSID detection. For more information, see Suppressing phishing SSID on page 377 | `set phishing-ssid-detect` `[enable\|disable]` |

These fields correspond to the following SNMP CLI settings under `config wireless-controller snmp`:

<!-- page 226 -->

| Engine ID | AC SNMP engineID string. | `set engine-id {string}` |
|---|---|---|

> The `engine-id` is an ID that uniquely identifies the FortiAP to an SNMPv3 collector. When no engine ID is specified, the FortiAP generates an engine ID based on the device serial number. When there are multiple FortiAPs in your environment, manually setting the `engine-id` can result in unwanted duplicates and cause "notInTimeWindow" authentication failures.

> The `engine-id` is an ID that uniquely identifies the FortiAP to an SNMPv3 collector. When no engine ID is specified, the FortiAP generates an engine ID based on the device serial number. When there are multiple FortiAPs in your environment, manually setting the `engine-id` can result in unwanted duplicates and cause "notInTimeWindow" authentication failures.

| Contact information | Contact Information. | `set contact-info {string}` |
|---|---|---|
| CPU usage threshold | CPU usage when trap is sent. | `set trap-high-cpu-threshold {integer}` |
| Memory usage threshold | Memory usage when trap is sent. | `set trap-high-mem-threshold {integer}` |
| **User list >** **New/Edit SNMP** **User** | **SNMP User Configuration.** | `config user` |
| Name | SNMP user name. | `edit <name>` |
| Current SNMP user | Enable/Disable SNMP user. | `set status [enable\|disable]` |
| Queries | Enable/disable SNMP queries for this user. | `set queries [enable\|disable]` |
| Traps | Enable/disable traps for this SNMP user. | `set trap-status [enable\|disable]` |
| Authentication | Security level for message authentication and encryption: • *No privacy*: Message with authentication but no privacy (encryption). • *Privacy*: Message with authentication and privacy (encryption). | `set security-level [no-auth-no-` `priv\|auth-no-priv\|...]` |
| Authentication protocol | Select an authentication procol. Shown when *Authentication* is enabled | `set auth-proto [md5\|sha]` |
| Authentication password | Password for authentication protocol. Shown when *Authentication* is enabled | `set auth-pwd {password}` |
| Privacy | Privacy (encryption) protocol. Shown when *Authentication* is enabled | `set priv-proto [aes\|des\|...]` |
| Privacy password | Password for privacy (encryption) protocol. Shown when *Authentication* is enabled | `set priv-pwd {password}` |
| Notify host IP | Configure SNMP User Notify Hosts. | `set notify-hosts {ipv4-address}` |
| **Community list >** **New/Edit SNMP** **Community** | **SNMP Community Configuration** | `config community` |
| ID | Community ID. | `edit <id>` |
| Name | Community name. | `set name {string}` |
| Current SNMP community | Enable/disable this SNMP community. | `set status [enable\|disable]` |
| V1 queries | Enable/disable SNMP v1 queries. | `set query-v1-status` `[enable\|disable]` |
| V2c queries | Enable/disable SNMP v2c queries. | `set query-v2c-status` `[enable\|disable]` |
| V1 traps | Enable/disable SNMP v1 traps. | `set trap-v1-status` `[enable\|disable]` |
| V2c traps | Enable/disable SNMP v2c traps. | `set trap-v2c-status` `[enable\|disable]` |
| Host list > New/Edit Host List | Configure IPv4 SNMP managers (hosts). | `config hosts` |
| ID | Host entry ID. | `edit <id>` |
| IP | IPv4 address of the SNMP manager (host). | `set ip {user}` |

<!-- page 227 -->
