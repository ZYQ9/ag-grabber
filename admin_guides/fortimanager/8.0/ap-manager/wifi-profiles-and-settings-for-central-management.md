---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "AP Manager"
title: "WiFi profiles and settings for central management"
pages: [755, 801]
---

# WiFi profiles and settings for central management

<!-- page 755 -->

When using AP Manager with central management enabled, you can configure the following profiles and settings:

| **SSID** | See SSIDs on page 756. |
|---|---|
| **Operation profiles** |  |

| **FortiAP profiles** | See FortiAP profiles on page 766. |
|---|---|
| **QoS profiles** | See QoS profiles on page 775. |
| **FortiAP Configuration** **Profiles** |  |
| **ARRP profiles** | See ARRP profiles on page 790. |

> **Connectivity profiles**

| **MPSK profiles** | See the FortiAP/FortiWiFi documentation on the Fortinet Document Library. |
|---|---|
| **Bonjour profiles** | See Bonjour profiles on page 778. |
| **Bluetooth profiles** | See Bluetooth profiles on page 780. |

> **Protection profiles**

| **WIDS profiles** | See WIDS profiles on page 783. |
|---|---|
| **L3 firewall profiles** | See L3 firewall profiles on page 787. |

| **WiFi settings** | See WiFi settings on page 793. |
|---|---|

Settings may vary for different ADOM versions.

The following steps provide an overview of using central management for AP management:

**1.** Enable central management of access points. See Enabling FortiAP central management on page 755. **2.** Create and assign profiles to FortiAP devices. SeeFortiAP profiles on page 766 andAssigning profiles to FortiAP devices on page 797. **3.** Install your changes. See Installing changes to FortiAP devices on page 742.

## Enabling FortiAP central management

When central management is enabled, you can create templates for a variety of FortiAP configurations, and assign templates to multiple managed access points.

<!-- page 756 -->

**To enable central management:**

**1.** Go to *System Settings > ADOMs*. **2.** Double-click the ADOM to open it for editing. **3.** Beside *Central Management*, select the *FortiAP* checkbox, and click *OK*. Central management is enabled for FortiAP.

## SSIDs

You can use the AP Manager to create and manage SSIDs and SSID groups.

**To view SSIDs and SSID groups:**

**1.** Go to *AP Manager > SSIDs*.

The following options are available in the toolbar and right-click menu:

| **Create New** | Create a new SSID (see Creating SSIDs on page 757) or SSID group. |
|---|---|
| **Edit** | Edit the selected SSID or group. |
| **Clone** | Clone the selected SSID or group. |
| **Delete** | Delete the selected SSID or group. |
| **Import** | Import SSIDs from a connected FortiGate (toolbar only). |
| **Where Used** | View where the SSID is used. |
| **Column Settings** | Adjust the visible columns. |

**To create a new SSID group:**

**1.** In the toolbar, click *Create New > SSID Group*. The *Create New SSID Group* windows opens. **2.** In the *Name* field, enter a name for the group. **3.** (Optional) In the *Comment* field, enter a brief description of the group **4.** (Optional) In the *Members* field, add SSIDs to the group . **5.** Click *OK* to create the SSID group.

**To edit an SSID or groups:**

**1.** Select and SSID or group to edit. **2.** Open the SSID or Group.

- Double-click the SSID or group.

- In the toolbar, click *Edit*.

- Right-click then select *Edit*.

The *Edit SSID*or *Edit SSID Group* window opens.

**3.** Edit the settings as required. The SSID name and traffic mode cannot be edited.

<!-- page 757 -->

**4.** Click *OK* to apply your changes.

**To delete SSIDs or groups:**

**1.** Select the SSIDs and groups to delete. **2.** In the toolbar click *Delete*, or right-click and select *Delete*. **3.** Click *OK* in the confirmation dialog box to delete the selected SSIDs and groups. Deleting a group does not delete the SSIDs that are in the group.

**To clone an SSID or group:**

**1.** Select an SSID or group. **2.** In the toolbar click *Clone*, or right-click the SSID or group name, and select *Clone*. The *Clone SSID* or *Clone* *SSID Group* dialog box opens. **3.** Edit the settings as required. An SSID's traffic mode cannot be edited. **4.** Click *OK* to clone the SSID.

**To import an SSID:**

**1.** in the toolbar click *Import*. The *Import* dialog box opens. **2.** From the *FortiGate* dropdown, select a device from the list. The list will include all of the devices in the current ADOM. **3.** From the *Profile* dropdown, select the SSID or SSIDs to be imported from the list. **4.** Click *OK* to import the SSID or SSIDs.

### Creating SSIDs

In central management mode, the SSIDs are profiles that can be applied to multiple controllers. SSID profiles can be created for different traffic modes, including *Tunnel*, *Bridge*, or *Mesh*.

For more information on SSID settings, see the FortiWiFi and FortiAP Configuration Guide on the Fortinet Document Library.

The settings available in the GUI change depending on which traffic mode is selected.

FortiManager includes Fortinet recommended factory default SSID profiles that you can activate and use in your environment. See Using Fortinet recommended profiles on page 798.

**To create a new SSID:**

**1.** Go to *AP Manager > SSIDs*. **2.** In the toolbar, click *Create New > SSID*. The *Create New SSID* windows opens.

<!-- page 758 -->

**3.** Enter the following information:

| **Name** | Type a name for the SSID. |
|---|---|
| **Alias** | Set the alias for SSID. |
| **Traffic Mode** | Select the traffic mode: *Tunnel*, *Bridge*, or *Mesh*. |
| **Address** | These options are only available when *Traffic Mode* is *Tunnel*. |

| **Address Mode** | Select *Manual* or *IPAM*. |
|---|---|
| **When to use IPAM** | Choose *Always* or *Inherit IPAM auto-manage settings*. This setting is only available when the *IPAM Address Mode* is selected. |
| **Network Size** | Select the network size. IPAM will allocate an IP subnet with the selected size. This setting is only available when the *IPAM Address Mode* is selected. |
| **IP/Network Mask** | Enter the IP address and netmask for the SSID. |
|  | This setting is only available when the *Manual Address Mode* is selected. |
| **IPv6 Address** | Enter the IPv6 address. |

> **Administrative Access**

| **Administrative** **Access** | Select the allowed administrative service protocols. |
|---|---|
| **IPv6** **Administrative** **Access** | Select the allowed administrative service protocols. |

| **DHCP Server** | Enable or disable a DHCP server. To assign IP addresses to clients, enable DHCP server. |
|---|---|

| **DHCP Status** | Set the DHCP status as *Enabled* or *Disabled*. |
|---|---|
| **IP Range Managed** **by IPAM** | Choose if the IP range is managed by IPAM. |
| **Default Gateway** | Choose the default gateway as *Same as Interface IP* or *Specify* to configure the gateway. |
| **DNS Server** | Choose the DNS server as *Same as System DNS*, *Same as Interface IP*, or *Specify* to configure the DNS server. |
| **Lease Time** | Set the lease time. Disabling the lease time will result in clients having an unlimited lease time. |

> **Network**

| **Device Detection** | Enable or disable device detection. |
|---|---|

<!-- page 759 -->

**4.** Configure the WiFi Settings:

| **SSID** | Type the wireless service set identifier (SSID), or network name, for this wireless interface. Users who want to use the wireless network must configure their computers with this network name. |
|---|---|
| **Client Limit** | The maximum number of clients that can simultaneously connect to the AP (0 - 4294967295, default = 0, meaning no limitation). |
| **Broadcast SSID** | Enable/disable broadcasting the SSID (default = enable). Broadcasting enables clients to connect to the wireless network without first knowing the SSID. For better security, do not broadcast the SSID. |
| **Beacon Advertising** | Enable/disable beacon advertising. When beacon advertising is enabled, you can select which element(s) you want to advertise from the following: • **Name**: The FortiAP name • **Model**: The FortiAP model |
|  | • **Serial Number**: The FortiAP serial number. |
| **Encrypt** | Select the data encryption protocol: • *TKIP*: Temporal Key Integrity Protocol, used by the older WPA standard. • *AES*: Advanced Encryption Standard, commonly used with the newer WPA2 standard (default). • *TKIP-AES*: Use both protocols to provide backward compatibility for legacy devices. This option is not recommended, as attackers will only need to breach the weaker encryption of the two (TKIP). This option is only available when the security mode includes WPA or WPA2. |
| **Security Mode** | Select a security mode: *OSEN* *WPA3 Enterprise* *Open* *WPA 3 Enterprise (PMF Protection)* *Opportunistic Wireless* *Encryption (OWE)* *WPA3 Enterprise Transition* *WPA2 Enterprise* *WPA3 SAE* *WPA Personal* *WPA3 SAE Transition* Only Open, WPA2 Personal, and WPA3 SAE modes are available when the traffic mode is *Mesh*. |

| *OSEN* | *WPA3 Enterprise* |
|---|---|
| *Open* | *WPA 3 Enterprise (PMF Protection)* |
| *Opportunistic Wireless* *Encryption (OWE)* | *WPA3 Enterprise Transition* |
| *WPA2 Enterprise* | *WPA3 SAE* |
| *WPA Personal* | *WPA3 SAE Transition* |

| **Authentication** | Select the authentication method for the SSID, either *Local* or *RADIUS* *Server*, then select the requisite server or group from the dropdown list. This option is only available when the security mode is includes OSEN, WPA2 Enterprise, WPA3 Enterprise, WPA3 Enterprise (PMF Protection) or WPA3 Enterprise Transition. |
|---|---|
| **PMF** | Set PMF settings as Disabled, Enabled, or Optional. This option is only available when the security mode is includes WPA2 Enterprise or WPA2 Personal. |
| **SAE-** **PK Authentication** | Enable/disable SAE PK Authentication. When enabled, enter a *SAE-* *PK Private Key*. |
| **Hash-to-Element** **(H2E) only** | When enabled, use hash-to-element-only mechanism for PWE derivation. This option is only available when the security mode includes WPA3 SAE or WPA3 SAE Transition. |

| **Captive Portal** | Select if you want to configure a Captive Portal to authenticate users through a customizable web page. |
|---|---|

<!-- page 760 -->

<!-- page 761 -->

| **Portal Type** | Select the portal type: *Authentication* (default), *Authentication and* *MAC Authentication*, *Disclaimer Only*, *Disclaimer and Authentication*, *Email Collection*, and *External MAC Authentication*. |
|---|---|
| **Authentication** **Portal** | Select *Local* or *External*. If *External* is selected, enter the URL of the portal. |
| **User Groups** | Select the user group to add from the dropdown list. Select the plus symbol to add multiple groups. |
| **Customize Portal** **Messages** | Select to allow for customized portal messages. Portal messages cannot be customized until after the interface has been created. |
| **Exempt Sources** | Select exempt sources to add from the dropdown list. |
| **Exempt** **Destinations** | Select exempt destinations to add from the dropdown list. |
| **Exempt Services** | Select exempt services to add from the dropdown list. |
| **Redirect after** **Captive Portal** | Select *Original Request* or *Specific URL*. If *Specific URL* is selected, enter the redirect URL. |

> **Pre-shared Key**

| **Mode** | Select *Single* to specify a single passphrase. Select *Multiple* to specify a multiple pre-shared key group. |
|---|---|
| **MPSK Profile** | Select a MPSK Profile or click the *Create* button to create a new MPSK profile. |
| **Passphrase** | When *Pre-shared Key Mode* is set to *Single*, enter the pre-shared key for the SSID. This option is only available when the security mode includes *WPA2* *Personal*, *WPA3 SAE*, or *WPA3 SAE Transition*. |

| **Client MAC Address Filtering** | Enable/disable client MAC address filtering. For more information, see the FortiWiFi and FortiAP Configuration Guide. |
|---|---|
| **Additional Settings** |  |

| **Schedule** | Select a schedule to control the availability of the SSID. For information on creating a schedule object, see Creating objects on page 575. |
|---|---|
| **Block Intra-SSID** **Traffic** | Enable/disable blocking communication between clients of the same AP (default = disable). |
| **Split Tunneling** | Select to enable some subnets to remain local to the remote FortiAP. Traffic for these networks is not routed through the WiFi Controller. Specify split-tunnel networks in the FortiAP Profile. |
| **Optional VLAN ID** | Select to enable the unit to block intra-SSID traffic. |
| **Broadcast** **Suppression** | Optional suppression of broadcast message types: • *All other broadcast*: All other broadcast messages |
|  | • *All other multicast*: All other multicast messages • *ARPs for known clients*: ARP for known messages • *ARP poison*: ARP poison messages from wireless clients • *ARP proxy*: ARP requests for wireless clients as a proxy • *ARP replies*: ARP replies from wireless clients • *ARPs for unknown clients*: ARP for unknown messages • *DHCP downlink*: Downlink DHCP messages • *DHCP starvation*: DHCP starvation req messages • *DHCP uplink*: Uplink DHCP messages • *IPv6*: IPv6 packets • *NetBIOS datagram service*: NetBIOS datagram services packets • *NetBIOS name service*: NetBIOS name services packets |
| **Quarantine Host** | Enable/disable station quarantine (default = enable). This option is only available when the security mode includes WPA or WPA2. |
| **VLAN Pooling** | Enable/disable VLAN pooling, allowing you to group multiple wireless controller VLANs into VLAN pools. These pools are used to load- balance sessions evenly across multiple VLANs. • *Managed AP Group*: Select devices to include in the group. • *Round Robin* • *Hash* This option is not available when the traffic mode is *Mesh*. |

<!-- page 762 -->

**5.** Configure advanced options. For information, see the *FortiOS CLI Reference*. **6.** Enable per-device mapping to override the SSID profile settings for selected devices. See Adding SSID per-device mapping on page 762.

If you select WPA Enterprise, WPA Only Enterprise, or WPA2 Only Enterprise, you can add a different RADIUS server using per-device mapping. See Adding SSID per-device mapping on page 762.

**7.** Click *OK*.

### Adding SSID per-device mapping

**To add SSID per-device mapping:**

**1.** Go to *AP Manager > SSIDs*. **2.** Double-click an SSID to edit it, or right-click the SSID and select *Edit*. **3.** Enable *Per-Device Mapping*. **4.** Click *Create New* in the per-device mapping toolbar. The *Per-Device Mapping* dialog-box opens.

<!-- page 763 -->

**5.** Configure the following settings and click *OK*.

| **Mapped Device** | Select the device to be mapped from the drop-down. |
|---|---|
| **Mapped IP/NetMask** | Specify the Mapped IP/NetMask. |
| **Mapped DHCP Server** | Set the *DHCP Server* to *ON* if you want to map a DHCP Server to this device. |

| **Address Range** | Configure address ranges for DHCP. Click *Create* to create a new range. Ranges can also be edited and deleted as required. This option is only available when *DHCP Server* is *ON* and *Mode* is *Server*. |
|---|---|
| **Netmask** | Enter the netmask. This option is only available when *DHCP Server* is *ON* and *Mode* is *Server*. |
| **Default Gateway** | Configure the default gateway: *Same as Interface IP*, or *Specify*. If set to *Specify*, enter the gateway IP address in the field. This option is only available when *DHCP Server* is *ON* and *Mode* is *Server*. |
| **DNS Server** | Configure the DNS server: *Same as System DNS*, *Same as Interface IP*, or *Specify*. This option is only available when *DHCP Server* is *ON* and *Mode* is *Server*. |
| **Mode** | Select the DHCP mode: *Server* or *Relay*. This option is only available when *DHCP Server* is *ON*. |
| **NTP Server** | Configure the NTP server: *Local*, *Same as System NTP*, or *Specify*. If set to *Specify*, enter the NTP server IP address in the field. This option is only available when *DHCP Server* is *ON* and *Mode* is *Server*. |
| **Time Zone** | Configure the timezone: *Disable*, *Same as System*, or *Specify*. If set to *Specify*, select the timezone from the dropdown list. This option is only available when *DHCP Server* is *ON* and *Mode* is *Server*. |
| **Next Bootstrap** **Server** | Enter the IP address of the next bootstrap server. This option is only available when *DHCP Server* is *ON* and *Mode* is *Server*. |
| **Additional DHCP** **Options** | In the *Lease Time* field, enter the lease time, in seconds (default = 604800 (7 days)). Add DHCP options to the table. For details, see Adding additional DHCP options on page 764. Options can also be edited and deleted as required. This option is only available when *DHCP Server* is *ON* and *Mode* is *Server*. |
| **MAC Reservation** **+ Access Control** | Select the action to take with unknown MAC addresses: *assign* or *block*. Add MAC address actions to the table. For details, see Adding a MAC address reservation on page 765. Reservations can also be edited and deleted as required. This option is only available when *DHCP Server* is *ON* and *Mode* is *Server*. |
| **DHCP Server IP** | Enter the DHCP server IP address. This option is only available when *DHCP Server* is *ON* and *Mode* is *Relay*. |
| **Type** | Select the type: *Regular*, or *IPsec*. This option is only available when *DHCP Server* is *ON*. |

<!-- page 764 -->

### Adding additional DHCP options

You can configure the *Option Code*, *Type*, and *Hexadecimal Value* in SSID profiles when *DHCP Server* is enabled.

**To add additional DHCP options:**

**1.** Go to *AP Manager > SSIDs*. **2.** Create a new SSID profile, or double-click a profile in the list to edit it. **3.** Ensure *DHCP Server* is enabled.

<!-- page 765 -->

**4.** Expand *Advanced...(DNS, WINS, Custom Options, Exclude Ranges.)*.

**5.** In the *Options* toolbar, click *Create New*. The *Create New Options* dialog opens. **6.** Configure the additional DHCP options.

| **Option Code** | Enter the option code. |
|---|---|
| **Type** | Select *HEX*, *String*, *IP*, or *FQDN* |
| **Value** | Enter the corresponding hexadecimal value. |

**7.** Click *OK*.

### Adding a MAC address reservation

You can reserve a MAC address in SSID profiles when *DHCP Server* is enabled.

**To add a MAC address reservation:**

**1.** Go to *AP Manager > SSIDs*. **2.** Create a new SSID profile, or double-click a profile in the list to edit it.

<!-- page 766 -->

**3.** Ensure *DHCP Server* is enabled.

**4.** In the *IPAddress Assignment Rules* toolbar, click *Create New*. The *Create New IP Address Assignment Rule* dialog opens. **5.** Configure IP Address Assignment Rule.

| **Type** | Select *MAC Address*. |
|---|---|
| **MAC Address** | Enter the MAC address. |
| **Action** | Select *Reserve IP*. |
| **IP** | Enter the IP address. |
| **Description** | (Optional) Enter a description of the Assignment Rule. |

**6.** Click *OK*.

## FortiAP profiles

FortiAP profiles define radio settings for FortiAP models. The profile specifies details such as the operating mode of the device, SSIDs, and transmit power. Custom AP profiles can be created as needed for new devices.

<!-- page 767 -->

You can assign AP profiles to FortiAP devices in the *Managed FortiAPs* menu. See Assigning profiles to FortiAP devices on page 797.

Click *View All Profiles* to display all FortiAP profiles configured in the ADOM in the FortiAP Profiles table, including custom AP profiles.

FortiManager includes Fortinet recommended factory default FortiAP profiles that you can activate and use in your environment. See Using Fortinet recommended profiles on page 798.

**To view FortiAP profiles:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *AP Manager > Operation Profiles > FortiAP Profiles*.

The following options are available in the toolbar and right-click menu:

| **Create New** | Create a new AP profile. |
|---|---|
| **Edit** | Edit the selected AP profile. |
| **Delete** | Delete the selected AP profile. |
| **Clone** | Clone the selected AP profile. |
| **Where Used** | View where the selected AP profile is used. |
| **Import** | Import AP profiles from a connected FortiGate (toolbar only). |

**To create custom FortiAP profiles:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *AP Manager > Operation Profiles > FortiAP Profiles*. **3.** In the toolbar, click *Create New*. The *Create New AP Profile* pane opens.

<!-- page 768 -->

**4.** Enter the following information, and click *OK* to create the AP profile:

| **Name** | Type a name for the profile. |
|---|---|
| **Comment** | Optionally, enter comments. |
| **Platform** | Select the platform that the profile will apply to from the dropdown list. |
| **Indoor / Outdoor** | Select *Default (Indoor)*, *Indoor*, or *Outdoor*. The selection can affect the available channels due to regulatory rules. |
| **Country / Region** | Select the country or region from the drop-down list. |
| **FortiAP Configuration Profile** | Optionally, enable the toggle to select a FortiAP configuration profile. |
| **AP Login Password** | Set, leave unchanged (default), or empty the AP login password. |
| **Administrative Access** | Allow management access to the managed AP via *telnet*, *http*, *https*, and/or *ssh*. |
| **Client Load Balancing** | Select the client load balancing methods to use: Frequency Handoff and/or AP Handoff. |
| **Bluetooth Profile** | If available for the platform, select a profile from the list or click the plus (*+*) to create a new Bluetooth profile. See Bluetooth profiles on page 780. |
| **Radio 1 & 2** | Configure the radio settings. The Radio 2 settings will only appear if the selected platform has two radios. |
| **Mode** | Select the radio operation mode: • *Disabled*: The radio is disabled. No further radio settings are available. • *Access Point*: The device is an access point. See options below. • *Dedicated Monitor*: The device is a dedicated monitor. See options below. • *SAM*: The device is a station that can connect to a neighboring AP for connectivity and health check. See options below. |

<!-- page 769 -->

<!-- page 770 -->

| **Mode =** **Access** **Point** | **WIDS Profile** | Select a WIDS profile from the dropdown list. See WIDS profiles on page 783. |
|---|---|---|

<!-- page 771 -->

| **Radio Resource** **Provision** | Select to enable radio resource provisioning. This feature measures utilization and interference on the available channels and selects the clearest channel at each access point. |
|---|---|

| **ARRP Profile** | Select an Automatic Radio Resource Provisioning (ARRP) profile. See ARRP profiles on page 790. This option is only available if *Radio Resource Provision* is enabled. |
|---|---|
| **Band** | Select the wireless protocol from the dropdown list. The available bands depend on the selected platform. In two radio devices, both radios cannot use the same band. |
| **Channel Width** | Select 20MHz or 40MHz channel width. This option is only available for 802.11n bands. |
| **Channel Plan** | Select *Three Channels* or *Four Channels* to select predefined channels. Select *Custom* to specify custom channels. |
| **Channels** | Available when *Channel Plan* is set to *Custom*. Select the channel or channels to include. The available channels depend on the selected platform and band. |
| **Short Guard** **Interval** | Select to enable the short guard interval. This option is only available for 802.11n bands. |
| **Transmit Power** **Mode** | Select *Percent* or *dBm* to specify the minimum and maximum power levels by percent or dBm. Select *Auto* to specify a range of dBm and allow the level to be automatically set within the range. |
| **Transmit Power** | If *Transmit Power Mode* is *Percent* or *dBm*, specify the percentage or dBm of the total available power. If *Transmit Power Mode* is *Auto*, enter the power low and high values in dBm. |
| **SSIDs** | Choose the SSID profiles that APs using this profile will broadcast. You can select *Tunnel* or *Bridge* to choose them automatically, or *Manual* to select the SSIDs manually. • *Tunnel*: Available tunnel-mode SSIDs are automatically assigned to this radio. • *Bridge*: Available bridge-mode SSIDs are automatically assigned to this radio. • *Manual*: Manually select which available SSIDs and SSID groups to assign to this radio. Tunnel and Bridge mode automatically assign corresponding SSID profiles that are on the FortiGate to the AP. SSID profiles on FortiManager are not pushed to the FortiGate when using these modes. Manual mode is the only mode that will distribute an SSID profile to the FortiGate. |

> Tunnel and Bridge mode automatically assign corresponding SSID profiles that are on the FortiGate to the AP. SSID profiles on FortiManager are not pushed to the FortiGate when using these modes. Manual mode is the only mode that will distribute an SSID profile to the FortiGate.

<!-- page 772 -->

|  | **Monitor Channel** **Utilization** | Enable/disable monitoring channel utilization. |
|---|---|---|
| **Mode =** **Dedicated** **Monitor** | **WIDS Profile** | Select a WIDS profile from the dropdown list. See WIDS profiles on page 783. |
| **Mode =** **SAM** | **SSID** | Enter the SSID for the WiFi network. |

| **BSSID** | Enter the BSSID for the WiFi network. |
|---|---|
| **Security Type** | Select *Open*, *WPA/WPA2 Personal*, or *WPA/WPA2 Enterprise* for the WiFi network. |
| **WiFi Username** | Enter the WiFi username. This option is only available if *Security Type = WPA/WPA2* *Enterprise*. |
| **WiFi Password** | Enter the WiFi password. This option is not available if *Security Type = Open*. |
| **Captive Portal** **Authentication** | Enable/disable captive portal authentication. This option is not available if *Security Type = WPA/WPA2 Enterprise*. |
| **Test Type** | Select *ping* or *Iperf* for the SAM test type. |
| **Test Server Type** | Select *ip* or *fqdn* for the SAM server type. |
| **Test Server** | Enter the SAM IP address or the FQDN according to the Test Server Type. |
| **Iperf Server Port** | Enter the Iperf service port number. |
| **Iperf Protocol** | Select *UDP* or *TCP* for the Iperf test protocol. |
| **Report Interval** **(seconds)** | Enter the SAM report interval in seconds (60-864000, default = 0). Enter `0` for a one-time report. |

> **LAN Configuration**

| **Port ESL Mode** | Select *Offline*, *NAT to WAN*, *Bridge to WAN*, or *Bridge to SSID*. |
|---|---|
| **Port ESL SSID** | Available when *Port ESL Mode* is set to *Bridge to SSID*. Select the SSID. |
| **Handoff STA** **Thresh** | Threshold value for AP handoff (default = 55). |
| **WAN Port Mode** | Enable/disable using a WAN port as a LAN port. Select *wan-lan* or *wan-only* (default = *wan-only*). |

> **ESL SES Dongle Configuration**

| **APC FQDN** | Enter the FQDN of the ESL SES-imagotag Access Point Controller (APC). |
|---|---|

> **Location Based Services**

<!-- page 773 -->

| **FortiPresence** |  |
|---|---|
| **Mode** | Select the FortiPresence mode: • *Disable* • *Foreign channels only* • *Foreign and home channels* |

| **Project name** | The FortiPresence project name. |
|---|---|
| **Password** | FortiPresence secret password. |

| **FortiPresence Server Type** | Select *IP* or *FQDN*. |
|---|---|

| **FortiPresence** **server IP/FQDN** | FortiPresence server IP address or FQDN. |
|---|---|
| **FortiPresence** **server port** | FortiPresence server UDP listening port (default = 3000). |
| **Report rogue** **APs** | Enable/disable FortiPresence reporting of Rogue APs. |
| **Report** **unassociated** **clients** | Enable/disable FortiPresence reporting of unassociated devices. |
| **Report transmit** **frequency (in** **seconds)** | FortiPresence report transmit frequency, in seconds (5 - 65535, default = 30). |

| **Ekahau blink** | Enable/disable Ekahau blink location based services. |
|---|---|

| **RTLS controller** **server IP** | Enter the realtime location services (RTLS) controller server IP address. |
|---|---|
| **RTLS controller** **server port** | The RTLS controller server port (default = 8569). |
| **Ekahau tag MAC** **address** | Enter the Ekahau tag MAC address. |

| **AeroScout** | Enable/disable AeroScout location based services. |
|---|---|

| **AeroScout** **server IP** | Enter the AeroScout server IP address. |
|---|---|
| **AeroScout** **server port** | Enter the AeroScout server port. |
| **MU mode dilution** **factor** | Enter the MU mode dilution factor (default = 20). |
| **MU mode dilution** **timeout** | Enter the MU mode dilution timeout (default = 5). |

| **Locate WiFi clients when not** **connected** | Enable/disable locating WiFi client when they are not connected. |
|---|---|

<!-- page 774 -->

| **Advanced Options** | Expand to display and set the advanced options. Hover the mouse over the *i* icon to view a tooltip of each advanced option. For more information, refer to the *FortiOS CLI Reference*. |
|---|---|

You can edit, delete, clone and import existing profiles, as well as see where the profile is being used.

**To edit a profile:**

**1.** Select the profile to edit. **2.** In the toolbar, click *Edit*. Alternatively, you can right-click the profile and select *Edit*, or double-click a profile. **3.** Edit the settings as required. **4.** Click *OK* to apply your changes.

**To delete profiles:**

**1.** Select the profile(s) to be deleted. **2.** In the toolbar, click *Delete*. Alternatively, right-click the profile and select *Delete*. **3.** Click *OK*.

**To clone a profile:**

**1.** Select a profile in the list. **2.** In the toolbar, click *Clone*. Alternatively, right-click a profile and select *Clone*. **3.** Edit the name of the profile, then edit the remaining settings as required. **4.** Click *OK* to clone the profile.

**To import a profile:**

**1.** In the toolbar, click *Import*. The *Import* dialog opens. **2.** From the *FortiGate* dropdown, select a device. The list will include all of the devices in the current ADOM. **3.** From the *Profiles* dropdown, select a profile. **4.** Click *OK*.

**To view where a profile is used:**

**1.** Select the profile. **2.** In the toolbar, click *More > Where Used*. Alternatively, you can right-click the profile and select *Where Used*. The *Where <profile name> is used* pane opens. **3.** Click *Close*.

<!-- page 775 -->

AP profiles can also be imported through the Device Manager. See Importing AP profiles and FortiSwitch templates on page 198.

## QoS profiles

You can create, edit, and import QoS profiles, or view where a profile is used. When you create SSID profiles, you can select a QoS profile.

**To view Quality of Service (QoS) profiles:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *AP Manager > Operation Profiles > QoS Profiles*.

The following options are available in the toolbar and right-click menu:

| **Create New** | Create a new QoS profile. |
|---|---|
| **Edit** | Edit the selected QoS profile. |
| **Delete** | Delete the selected QoS profile. |
| **Clone** | Clone the selected QoS profile. |
| **Where Used** | View where the selected QoS profile is used. |
| **Import** | Import QoS profiles from a connected FortiGate (toolbar only). |

**To create a new QoS profile:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *AP Manager > Operation Profiles > QoS Profiles*. **3.** In the toolbar, click *Create New*. The *Create New QoS Profile* pane opens.

<!-- page 776 -->

**4.** Enter the following information, and click *OK* to create the QoS profile:

| **Name** | Enter a name for the profile. |
|---|---|
| **Comments** | Optionally, enter comments. |
| **Max Uplink Speed (VAPs)** | The maximum uplink speed (VAPs), in Kbps (0 - 2097152, default = 0). |
| **Max Downlink Speed (VAPs)** | The maximum downlink speed (VAPs), in Kbps (0 - 2097152, default = 0). |
| **Max Uplink Speed (Clients)** | The maximum uplink speed (Clients), in Kbps (0 - 2097152, default = 0). |
| **Max Downlink Speed** **(Clients)** | The maximum downlink speed (Clients), in Kbps (0 - 2097152, default = 0). |
| **Client Rate Burst** | Enable/disable client rate burst (default = disable). |
| **Wi-Fi MultiMedia** | Enable/disable WiFi Multimedia (WMM) control (default = enable). |
| **U-APSD Power Save Mode** | Enable/disable WMM Unscheduled Automatic Power Save Delivery (U- APSD) power save mode (default = enable). This option is only available if *Wi-Fi MultiMedia* is enabled. |
| **Call Admission Control** | Enable/disable WMM call admission control (default = disable). This option is only available if *Wi-Fi MultiMedia* is enabled. |

| **Call Capacity** | The maximum number of VoWLAN phones allowed (0 - 60, default = 10). This option is only available if *Call Admission Control* is enabled. |
|---|---|

| **Bandwidth Admission** **Control** | Enable/disable WMM bandwidth admission control (default = disable). This option is only available if *Call Admission Control* is enabled. |
|---|---|

| **Bandwidth** **Capacity** | The maximum bandwidth capacity allowed, in Kbps (1 - 600000, default = 2000). This option is only available if *Bandwidth Admission Control* is enabled. |
|---|---|

<!-- page 777 -->

| **DSCP Mapping** | Enable/disable differentiated Services Code Point (DSCP) mapping (default = disable). |
|---|---|

| **Voice Access** | DSCP mapping for voice access category (default = 48, 56). This option is only available if *DSCP Mapping* is enabled. |
|---|---|
| **Video Access** | DSCP mapping for video access category (default = 32, 40). This option is only available if *DSCP Mapping* is enabled. |
| **Best Effort** **Access** | DSCP mapping for best effort access category (default = 0, 24). This option is only available if *DSCP Mapping* is enabled. |
| **Background** **Access** | DSCP mapping for background access category (default = 8, 16). This option is only available if *DSCP Mapping* is enabled. |

You can edit, delete, clone and import existing profiles, as well as see where the profile is being used.

**To edit a profile:**

**1.** Select the profile to edit. **2.** In the toolbar, click *Edit*. Alternatively, you can right-click the profile and select *Edit*, or double-click a profile. **3.** Edit the settings as required. **4.** Click *OK* to apply your changes.

**To delete profiles:**

**1.** Select the profile(s) to be deleted. **2.** In the toolbar, click *Delete*. Alternatively, right-click the profile and select *Delete*. **3.** Click *OK*.

**To clone a profile:**

**1.** Select a profile in the list. **2.** In the toolbar, click *Clone*. Alternatively, right-click a profile and select *Clone*. **3.** Edit the name of the profile, then edit the remaining settings as required. **4.** Click *OK* to clone the profile.

**To import a profile:**

**1.** In the toolbar, click *Import*. The *Import* dialog opens. **2.** From the *FortiGate* dropdown, select a device. The list will include all of the devices in the current ADOM. **3.** From the *Profiles* dropdown, select a profile. **4.** Click *OK*.

<!-- page 778 -->

**To view where a profile is used:**

**1.** Select the profile. **2.** In the toolbar, click *More > Where Used*. Alternatively, you can right-click the profile and select *Where Used*. The *Where <profile name> is used* pane opens. **3.** Click *Close*.

## Bonjour profiles

You can create, edit, and import Bonjour profiles, or view where a profile is used.

**To view Bonjour profiles:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *AP Manager > Connectivity Profiles > Bonjour Profiles*. The following options are available in the toolbar and right-click menu:

| **Create New** | Create a new Bonjour profile. |
|---|---|
| **Edit** | Edit the selected Bonjour profile. |
| **Delete** | Delete the selected Bonjour profile. |
| **Clone** | Clone the selected Bonjour profile. |
| **Where Used** | View where the selected Bonjour profile is used. |
| **Import** | Import Bonjour profiles from a connected FortiGate (toolbar only). |

**To create a new Bonjour profile:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *AP Manager > Connectivity Profiles > Bonjour Profiles*. **3.** In the toolbar, click *Create New*. The *Create New Bonjour Profile* pane opens.

<!-- page 779 -->

**4.** Enter the following information, and then click *OK* to create the Bonjour profile:

| **Name** | Enter a name for the profile. |
|---|---|
| **Comments** | Optionally, enter comments. |
| **Policy List** | Configure the policy list. |

| **Create New** | Create a new policy list entry. Select the following, then click *OK*: • *Description*: Description of the Bonjour profile policy. • *From VLAN*: The VLAN ID that the Bonjour service will be advertised from (0 - 4094, default = 0). • *To VLAN*: The VLAN ID that the Bonjour service will be made available to (0 - 4094, default = all). • *Services*: Services for the VLAN. |
|---|---|
| **Edit** | Edit the selected entry. |
| **Delete** | Delete the selected entries. |

You can edit, delete, clone and import existing profiles, as well as see where the profile is being used.

**To edit a profile:**

**1.** Select the profile to edit. **2.** In the toolbar, click *Edit*. Alternatively, you can right-click the profile and select *Edit*, or double-click a profile. **3.** Edit the settings as required. **4.** Click *OK* to apply your changes.

<!-- page 780 -->

**To delete profiles:**

**1.** Select the profile(s) to be deleted. **2.** In the toolbar, click *Delete*. Alternatively, right-click the profile and select *Delete*. **3.** Click *OK*.

**To clone a profile:**

**1.** Select a profile in the list. **2.** In the toolbar, click *Clone*. Alternatively, right-click a profile and select *Clone*. **3.** Edit the name of the profile, then edit the remaining settings as required. **4.** Click *OK* to clone the profile.

**To import a profile:**

**1.** In the toolbar, click *Import*. The *Import* dialog opens. **2.** From the *FortiGate* dropdown, select a device. The list will include all of the devices in the current ADOM. **3.** From the *Profiles* dropdown, select a profile. **4.** Click *OK*.

**To view where a profile is used:**

**1.** Select the profile. **2.** In the toolbar, click *More > Where Used*. Alternatively, you can right-click the profile and select *Where Used*. The *Where <profile name> is used* pane opens. **3.** Click *Close*.

## Bluetooth profiles

You can create, edit, and import Bluetooth profiles, or view where a profile is used. When you create AP profiles, you can select a Bluetooh profile.

Bluetooth profiles are not available in version 5.4 ADOMs.

<!-- page 781 -->

**To view and Bluetooth profiles:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *AP Manager > Connectivity Profiles > Bluetooth Profiles*.

The following options are available in the toolbar and right-click menu:

| **Create New** | Create a new Bluetooth profile. |
|---|---|
| **Edit** | Edit the selected Bluetooth profile. |
| **Delete** | Delete the selected Bluetooth profile. |
| **Clone** | Clone the selected Bluetooth profile. |
| **Import** | Import Bluetooth profiles from a connected FortiGate (toolbar only). |

**To create a new Bluetooth profile:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *AP Manager > Connectivity Profiles > Bluetooth Profiles* (or from the tabs in version 5.6 ADOMs). **3.** In the toolbar, click *Create New*. The *Create New Bluetooth Profile* pane opens.

**4.** Enter the following information, and click *OK* to create the Bluetooth profile:

| **Name** | Enter a name for the profile. |
|---|---|
| **Comments** | Optionally, enter comments. |
| **Advertising** | Select the advertising types: *iBeacon*, *Eddystone-UID*, and *Eddystone-* *URL*. |
| **iBeacon UUID** | The iBeacon Universally Unique Identifier (UUID) is automatically assigned, but can be manually reset (63 characters). |
| **Major ID** | The major ID (1 - 65535, default = 1000). |
| **Minor ID** | The minor ID (1 - 65535, default = 2000). |
| **Eddystone Namespace** | The eddystone namespace ID (10 characters). |
| **Eddystone Instance** | The eddystone instance ID (6 characters). |
| **Eddystone URL** | The eddystone URL (127 characters). |
| **TX Power** | Transmit power level: *0* = -21 dBm *1* = -18 dBm *2* = -15 dBm *3* = -12 dBm *4* = -9 dBm *5* = -6 dBm *6* = -3 dBm *7* = 0 dBm *8* = 1 dBm *9* = 2 dBm *10* = 3 dBm *11* = 4 dBm *12* = 5 dBm |
| **Beacon Interval** | The beacon interval, in milliseconds (40 - 3500, default = 100). |
| **BLE Scanning** | Enable/disable Bluetooth Low Energy (BLE) scanning. |
| **Advanced Options** | Enter the eddystone encoded URL hexadecimal string size (54 characters) in the *eddystone-url-encode-hex* field. |

<!-- page 782 -->

You can edit, delete, clone and import existing profiles, as well as see where the profile is being used.

**To edit a profile:**

**1.** Select the profile to edit. **2.** In the toolbar, click *Edit*. Alternatively, you can right-click the profile and select *Edit*, or double-click a profile. **3.** Edit the settings as required. **4.** Click *OK* to apply your changes.

**To delete profiles:**

**1.** Select the profile(s) to be deleted. **2.** In the toolbar, click *Delete*. Alternatively, right-click the profile and select *Delete*. **3.** Click *OK*.

**To clone a profile:**

**1.** Select a profile in the list. **2.** In the toolbar, click *Clone*. Alternatively, right-click a profile and select *Clone*. **3.** Edit the name of the profile, then edit the remaining settings as required. **4.** Click *OK* to clone the profile.

<!-- page 783 -->

**To import a profile:**

**1.** In the toolbar, click *Import*. The *Import* dialog opens. **2.** From the *FortiGate* dropdown, select a device. The list will include all of the devices in the current ADOM. **3.** From the *Profiles* dropdown, select a profile. **4.** Click *OK*.

**To view where a profile is used:**

**1.** Select the profile. **2.** In the toolbar, click *More > Where Used*. Alternatively, you can right-click the profile and select *Where Used*. The *Where <profile name> is used* pane opens. **3.** Click *Close*.

## WIDS profiles

The WIDS monitors wireless traffic for a wide range of security threats by detecting and reporting on possible intrusion attempts. When an attack is detected, a log message is recorded. When you create AP profiles, you can select a WIDS profile.

**To view WIDS profiles:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *AP Manager > Protection Profiles > WIDS Profiles*. The following options are available in the toolbar and right-click menu:

| **Create New** | Create a new WIDS profile. |
|---|---|
| **Edit** | Edit the selected WIDS profile. |
| **Delete** | Delete the selected WIDS profile. |
| **Clone** | Clone the selected WIDS profile. |
| **Where Used** | Displays the ADOM where the profile is used as well as the Policy Package/Block. |
| **Import** | Import WIDS profiles from a connected FortiGate (toolbar only). |

**To create a new WIDS profile:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *AP Manager > Protection Profiles > WIDS Profiles*. **3.** In the toolbar, click *Create New*. The *Create New WIDS Profile* pane opens.

<!-- page 784 -->

**4.** Enter the following information, and click *OK* to create the WIDS profile:

| **Name** | Enter a name for the profile. |
|---|---|
| **Comments** | Optionally, enter comments. |
| **Sensor Mode** |  |
| **Enable Rogue AP Detection** | Select to enable rogue AP detection. |

| **Background Scan** **Every** | Enter the number of seconds between background scans. |
|---|---|
| **Enable Passive** **Scan Mode** | Enable/disable passive scan mode. |
| **Auto Suppress** **Rouge APs in** **Foreground Scan** | Enable/disable automatically suppressing rogue APs in foreground scans. This options is only available when the sensor mode is not disabled. |
| **Disable** **Background Scan** **During Specified** **Time** | Enable/disable background scanning during the specified time. Specify the days of week, and the start and end times. |

| **Intrusion Type** | The intrusion types that can be detected. See Intrusion types on page 786. |
|---|---|
| **Enable** | Select to enable the intrusion type. |
| **Threshold** | If applicable, enter a threshold for reporting the intrusion, in seconds except where specified. |
| **Interval (Seconds)** | If applicable, enter the interval for reporting the intrusion, in seconds. |
| **Advanced Options** |  |

| **ap-bgscan-** **duration** | Listening time on a scanning channel, in milliseconds (10 - 1000, default = 20). |
|---|---|
| **ap-bgscan-idle** | Waiting time for channel inactivity before scanning this channel, in milliseconds (0 - 1000, default = 0). |
| **ap-bgscan-intv** | Period of time between scanning two channels, in seconds (1 - 600, default = 1). |
| **ap-bgscan-** **report-intv** | Period of time between background scan reports, in seconds (15 - 600, default = 30). |
| **ap-fgscan-report-** **intv** | Period of time between foreground scan reports, in seconds (15 - 600, default = 15). |
| **deauth-broadcast** | Enable/disable broadcasting deauthentication detection (default = disable). |
| **deauth-unknown-** **src-thresh** | Threshold value per second to deauthenticate unknown sources for DoS attacks, in seconds (0 - 65535, 0 = no limit, default = 10). |
| **invalid-mac-oui** | Enable/disable invalid MAC OUI detection (default = disable). |

<!-- page 785 -->

You can edit, delete, clone and import existing profiles, as well as see where the profile is being used.

**To edit a profile:**

**1.** Select the profile to edit. **2.** In the toolbar, click *Edit*. Alternatively, you can right-click the profile and select *Edit*, or double-click a profile. **3.** Edit the settings as required. **4.** Click *OK* to apply your changes.

**To delete profiles:**

**1.** Select the profile(s) to be deleted. **2.** In the toolbar, click *Delete*. Alternatively, right-click the profile and select *Delete*. **3.** Click *OK*.

**To clone a profile:**

**1.** Select a profile in the list. **2.** In the toolbar, click *Clone*. Alternatively, right-click a profile and select *Clone*. **3.** Edit the name of the profile, then edit the remaining settings as required. **4.** Click *OK* to clone the profile.

<!-- page 786 -->

**To import a profile:**

**1.** In the toolbar, click *Import*. The *Import* dialog opens. **2.** From the *FortiGate* dropdown, select a device. The list will include all of the devices in the current ADOM. **3.** From the *Profiles* dropdown, select a profile. **4.** Click *OK*.

**To view where a profile is used:**

**1.** Select the profile. **2.** In the toolbar, click *More > Where Used*. Alternatively, you can right-click the profile and select *Where Used*. The *Where <profile name> is used* pane opens. **3.** Click *Close*.

### Intrusion types

| **Intrusion Type** | **Description** |
|---|---|
| **Asleap Attack** | ASLEAP is a tool used to perform attacks against LEAP authentication. |
| **Association Frame Flooding** | A Denial of Service attack using association requests. The default detection threshold is 30 requests in 10 seconds. |
| **Authentication Frame** **Flooding** | A Denial of Service attack using association requests. The default detection threshold is 30 requests in 10 seconds. |
| **Broadcasting** **Deauthentication** | This is a type of Denial of Service attack. A flood of spoofed de- authentication frames forces wireless clients to de-authenticate, then re- authenticate with their AP. |
| **EAPOL Packet Flooding** **(to AP)** | Extensible Authentication Protocol over LAN (EAPOL) packets are used in WPA and WPA2 authentication. Flooding the AP with these packets can be a denial of service attack. Several types of EAPOL packets can be detected: • EAPOL-FAIL • EAPOL-LOGOFF • EAPOL-START • EAPOL-SUCC |
| **Invalid MAC OUI** | Some attackers use randomly-generated MAC addresses. The first three bytes of the MAC address are the Organizationally Unique Identifier (OUI), administered by IEEE. Invalid OUIs are logged. |
| **Long Duration Attack** | To share radio bandwidth, WiFi devices reserve channels for brief periods of time. Excessively long reservation periods can be used as a denial of service attack. You can set a threshold between 1000 and 32 767 microseconds. The default is 8200µ. |
| **Intrusion Type** | **Description** |
| **Null SSID Probe Response** | When a wireless client sends out a probe request, the attacker sends a response with a null SSID. This causes many wireless cards and devices to stop responding. |
| **Premature EAPOL Packet** **Flooding (to client)** | Extensible Authentication Protocol over LAN (EAPOL) packets are used in WPA and WPA2 authentication. Flooding the client with these packets can be a denial of service attack. Two types of EAPOL packets can be detected: • EAPOL-FAIL • EAPOL-SUCC |
| **Spoofed Deauthentication** | Spoofed de-authentication frames form the basis for most denial of service attacks. |
| **Weak WEP IV Detection** | A primary means of cracking WEP keys is by capturing 802.11 frames over an extended period of time and searching for patterns of WEP initialization vectors (IVs) that are known to be weak. WIDS detects known weak WEP IVs in on-air traffic. |
| **Wireless Bridge** | WiFi frames with both the FromDS and ToDS fields set indicate a wireless bridge. This will also detect a wireless bridge that you intentionally configured in your network. |

<!-- page 787 -->

## L3 firewall profiles

Layer 3 firewall rules provide granular access control of client traffic in your wireless network. An L3 firewall profile allows or denies traffic between wireless clients based on the configured source and destination IP addresses/ports and specific protocols. The L3 firewall profile must be assigned to an SSID profile.

**To view access control lists:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *AP Manager > Protection Profiles > L3 Firewall Profiles*.

The following options are available in the toolbar and right-click menu:

| **Create New** | Create a new access control list. |
|---|---|
| **Edit** | Edit the selected access control list. |
| **Delete** | Delete the selected access control list. |
| **Clone** | Clone the selected access control list. |
| **Where Used** | View where the selected access control list is used. |
| **Import** | Import access control lists from a connected FortiGate (toolbar only). |

<!-- page 788 -->

**To create access control lists:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *AP Manager > Protection Profiles > L3 Firewall Profiles*. **3.** In the toolbar, *Create New*. The *Create New Access Control List* pane opens.

**4.** Enter the following information:

| **Name** | Type a name for the access control list. |
|---|---|
| **Comment** | Optionally, enter comments. |
| **Layer3 IPv4 Rules** | Click *Create New* to define access control rules for IPv4 addresses in layer 3. Select the following, then click *OK*: • *Rule ID*: Enter an ID for the rule. • *Comments*: Optionally, enter a description. • *Source Address*: Enter the source IP address. • *Source Port*: Enter the source port. • *Destination Address*: Enter the destination IP address. • *Destination Port*: Enter the destination port. • *Protocol*: Enter the protocol. • *Action*: Select the policy action. Select *Allow* or *Deny* to allow or deny traffic matching the policy. |
| **Layer 3 IPv6 Rules** | Click *Create New* to define access control rules for IPv6 addresses in layer 3. |

<!-- page 789 -->

> Select the following, then click *OK*: • *Rule ID*: Enter an ID for the rule. • *Comments*: Optionally, enter a description. • *Source Address*: Enter the source IP address. • *Source Port*: Enter the source port. • *Destination Address*: Enter the destination IP address. • *Destination Port*: Enter the destination port. • *Protocol*: Enter the protocol. • *Action*: Select the policy action. Select *Allow* or *Deny* to allow or deny traffic matching the policy.

**5.** Click *OK* to create the new access control list.

You can edit, delete, clone and import existing profiles, as well as see where the profile is being used.

**To edit a profile:**

**1.** Select the profile to edit. **2.** In the toolbar, click *Edit*. Alternatively, you can right-click the profile and select *Edit*, or double-click a profile. **3.** Edit the settings as required. **4.** Click *OK* to apply your changes.

**To delete profiles:**

**1.** Select the profile(s) to be deleted. **2.** In the toolbar, click *Delete*. Alternatively, right-click the profile and select *Delete*. **3.** Click *OK*.

**To clone a profile:**

**1.** Select a profile in the list. **2.** In the toolbar, click *Clone*. Alternatively, right-click a profile and select *Clone*. **3.** Edit the name of the profile, then edit the remaining settings as required. **4.** Click *OK* to clone the profile.

**To import a profile:**

**1.** In the toolbar, click *Import*. The *Import* dialog opens. **2.** From the *FortiGate* dropdown, select a device. The list will include all of the devices in the current ADOM. **3.** From the *Profiles* dropdown, select a profile. **4.** Click *OK*.

<!-- page 790 -->

**To view where a profile is used:**

**1.** Select the profile. **2.** In the toolbar, click *More > Where Used*. Alternatively, you can right-click the profile and select *Where Used*. The *Where <profile name> is used* pane opens. **3.** Click *Close*.

## ARRP profiles

A default Automatic Radio Resource Provisioning (ARRP) profile named *arrp-default* is available. You can also create custom ARRP profiles. These ARRP profiles can be assigned in AP profiles. See FortiAP profiles on page 766

**To view ARRP profiles:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *AP Manager > Operation Profiles > AARP Profiles*.

The following options are available in the toolbar and right-click menu:

| **Create New** | Create a new ARRP profile. |
|---|---|
| **Edit** | Edit the selected ARRP profile. |
| **Delete** | Delete the selected ARRP profile. |
| **Clone** | Clone the selected ARRP profile. |
| **Where Used** | View where the selected ARRP profile is used. |
| **Import** | Import ARRP profiles from a connected FortiGate (toolbar only). |

**To create custom ARRP profiles:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *AP Manager > Operation Profiles > AARP Profiles*. **3.** In the toolbar, click *Create New*. The *Create New ARRP Profile* pane opens.

<!-- page 791 -->

**4.** Enter the following information, and click *OK* to create the ARRP profile:

| **Name** | Type a name for the profile. |
|---|---|
| **Comment** | Optionally, enter comments. |
| **Selection Period** | Period in seconds to measure average channel load, noise floor, spectral RSSI (0 to 65535, default = 3600). |
| **Monitor Period** | Period in seconds to measure average transmit retries and receive errors (0 to 65535, default = 300). |
| **Weight Managed AP** | Weight in DARRP channel score calculation for managed APs (0 to 65535, default = 50). |
| **Weight Rogue AP** | Weight in DARRP channel score calculation for rogue APs (0 to 2000, default = 10). |
| **Weight Noise Floor** | Weight in DARRP channel score calculation for noise floor (0 to 2000, default = 40). |
| **Weight Channel Load** | Weight in DARRP channel score calculation for channel load (0 to 2000, default = 20). |
| **Weight Spectral RSSI** | Weight in DARRP channel score calculation for spectral RSSI (0 to 2000, default = 40). |
| **Weight Weather Channel** | Weight in DARRP channel score calculation for weather channel (0 to 2000, default = 1000). |
| **Weight DFS Channel** | Weight in DARRP channel score calculation for DFS channel (0 to 2000, default = 500). |
| **Threshold AP** | Threshold to reject channel in DARRP channel selection phase 1 due to surrounding APs (0 to 500, default = 250). |
| **Threshold Noise Floor** | Threshold in dBm to reject channel in DARRP channel selection phase 1 due to noise floor (default = -85). |
| **Threshold Channel Load** | Threshold in percentage to reject channel in DARRP channel selection phase 1 due to channel load (0 to 100, default = 60). |
| **Threshold Spectral RSSI** | Threshold in dBm to reject channel in DARRP channel selection phase 1 due to spectral RSSI (default = -65). |
| **Threshold TX Retries** | Threshold in percentage for transmit retries to trigger channel reselection in DARRP monitor stage (0 to 1000, default = 300). |
| **Threshold RX Errors** | Threshold in percentage for receive errors to trigger channel reselection in DARRP monitor stage (0 to 100, default = 50). |
| **Include Weather Channel** | Enable/disable use of weather channel in DARRP channel selection phase 1 (default = disable). |
| **Include DFS Channel** | Enable/disable use of DFS channel in DARRP channel selection phase 1 (default = disable). |
| **Advanced Options** | Expand to display and set the advanced options. Hover the mouse over the *i* icon to view a tooltip of each advanced option. For more information, refer to the *FortiOS CLI Reference*. |

<!-- page 792 -->

You can edit, delete, clone and import existing profiles, as well as see where the profile is being used.

**To edit a profile:**

**1.** Select the profile to edit. **2.** In the toolbar, click *Edit*. Alternatively, you can right-click the profile and select *Edit*, or double-click a profile. **3.** Edit the settings as required. **4.** Click *OK* to apply your changes.

**To delete profiles:**

**1.** Select the profile(s) to be deleted. **2.** In the toolbar, click *Delete*. Alternatively, right-click the profile and select *Delete*. **3.** Click *OK*.

<!-- page 793 -->

**To clone a profile:**

**1.** Select a profile in the list. **2.** In the toolbar, click *Clone*. Alternatively, right-click a profile and select *Clone*. **3.** Edit the name of the profile, then edit the remaining settings as required. **4.** Click *OK* to clone the profile.

**To import a profile:**

**1.** In the toolbar, click *Import*. The *Import* dialog opens. **2.** From the *FortiGate* dropdown, select a device. The list will include all of the devices in the current ADOM. **3.** From the *Profiles* dropdown, select a profile. **4.** Click *OK*.

**To view where a profile is used:**

**1.** Select the profile. **2.** In the toolbar, click *More > Where Used*. Alternatively, you can right-click the profile and select *Where Used*. The *Where <profile name> is used* pane opens. **3.** Click *Close*.

## WiFi settings

You can create a profile of WiFi settings. After you create the profile, assign the profile to devices, and install the changes to devices. You can assign WiFi settings profiles to FortiGate VDOMs.

**To view WiFi settings profile list:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *AP Manager > WiFi Settings*.

The following options are available in the toolbar and right-click menu:

| **Create New** | Create a new WiFi settings profile. |
|---|---|
| **Edit** | Edit the selected WiFi settings profile. |
| **Delete** | Delete the selected WiFi settings profile. |
| **Assign to Device/Group** | Assign the selected WiFi settings profile to one or more devices. |
| **Clone** | Clone the selected WiFi settings profile. |

<!-- page 794 -->

**To create WiFi settings profiles:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *AP Manager > WiFi Settings*. **3.** In the toolbar, click *Create New*. The *Create* dialog opens.

**4.** Type a name and description (optional), and click *Apply*. The *Edit WiFi Settings* pane opens.

<!-- page 795 -->

**5.** Enter the following information, and click *OK* to create the WiFi settings profile:

| **Description** | Optionally, enter a description of the settings. |
|---|---|
| **AP Setting** | Enable to access and set AP settings. |

| **Duplicate SSID** | Enable/disable allowing Virtual Access Points (VAPs) to use the same SSID name in the same VDOM (default = disable). |
|---|---|
| **Phishing** **SSID Detect** | Enable/disable phishing SSID detection (default = enable). |
| **DARRP Optimize** | Enter the time for running Dynamic Automatic Radio Resource Provisioning (DARRP) (0 to 86400, default = 86400). |
| **DARRP Optimize** **Schedule** | Select the schedule name. Firewall schedules for DARRP running time. DARRP will run periodically based on darrp-optimize within the schedules. |
| **Advanced Options** | Expand to display and set the advanced options. Hover the mouse over the *i* icon to view a tooltip of each advanced option. For more information, refer to the *FortiOS CLI Reference*. |

| **SNMP Profile** | Enable to access and set SNMP profile settings. |
|---|---|

| **Engine ID** | Enter the SNMP engine ID (maximum 24 characters). |
|---|---|
| **Contact Info** | Enter the contact information for the contact information for the SNMP (maximum 31 characters). |
| **Trap High** **CPU threshold** | Enter CPU usage when trap is sent (10 to 100, default = 80). |
| **Trap High MEM** **threshold** | Enter the memory usage when trap is sent (10 to 100, default = 80). |
| **Community** | Click *Create New* to create a community. Select the following, then click *OK*: • *ID*: Enter the ID for the community. • *Name*: Enter a name for the community. • *Status*: Enable/disable this SNMP community. • *Query V1 Status*: Enable/disable SNMP v1 queries. • *Query V2c Status*: Enable/disable SNMP v2c queries. • *Trap V1 Status*: Enable/disable SNMP v1 traps. • *Trap V2c Status*: Enable/disable SNMP v2c traps. • *Hosts*: Create new hosts. Enter the IP/netmask for the SNMP manager (host). |
| **User** | Click *Create New* to create a new user. Select the following, then click *OK*: • *Name*: Enter a name for the SNMP user. • *Status*: Enable/disable this user. • *Queries*: Enable/disable SNMP queries for this user. • *Trap Status*: Enable/disable traps for this SNMP user. • *Security Level*: Select the security level for message authentication and encryption. Configure the authentication and encryption, as needed. • *Notify Hosts*: Enter the IPv4-address to configure SNMP User Notify Hosts. |

<!-- page 796 -->

**To assign WiFi settings profiles to devices:**

**1.** Select the WiFi settings profile, and click *Assign to Device/Group*. The *Assign to Devices/Groups* dialog opens. **2.** In the *Available Entries* list, select the devices, and click the *right arrow* (*>*) to move the devices to the *Selected Entries* list. **3.** Click *OK* to save the changes. **4.** Click *Install Wizard* to install the changes to the selected devices.

<!-- page 797 -->

You can edit, delete, clone and import existing profiles, as well as see where the profile is being used.

**To edit a profile:**

**1.** Select the profile to edit. **2.** In the toolbar, click *Edit*. Alternatively, you can right-click the profile and select *Edit*, or double-click a profile. **3.** Edit the settings as required. **4.** Click *OK* to apply your changes.

**To delete profiles:**

**1.** Select the profile(s) to be deleted. **2.** In the toolbar, click *Delete*. Alternatively, right-click the profile and select *Delete*. **3.** Click *OK*.

**To clone a profile:**

**1.** Select a profile in the list. **2.** In the toolbar, click *Clone*. Alternatively, right-click a profile and select *Clone*. **3.** Edit the name of the profile, then edit the remaining settings as required. **4.** Click *OK* to clone the profile.

**To import a profile:**

**1.** In the toolbar, click *Import*. The *Import* dialog opens. **2.** From the *FortiGate* dropdown, select a device. The list will include all of the devices in the current ADOM. **3.** From the *Profiles* dropdown, select a profile. **4.** Click *OK*.

**To view where a profile is used:**

**1.** Select the profile. **2.** In the toolbar, click *More > Where Used*. Alternatively, you can right-click the profile and select *Where Used*. The *Where <profile name> is used* pane opens. **3.** Click *Close*.

## Assigning profiles to FortiAP devices

You use the *AP Manager* pane to assign AP profiles to FortiAP devices. Use the *Install Wizard* to install profiles to FortiAP devices when you install a configuration to the FortiGate that controls the FortiAP device.

<!-- page 798 -->

For more information about creating and managing AP profiles, see FortiAP profiles on page 766.

**To assign profiles to FortiAP devices:**

**1.** Go to *AP Manager > Managed FortiAPs*. **2.** Select a Managed FortiGate device. Alternatively, you can select a device in a group, see FortiAP groups on page 740. **3.** Locate the FortiAP device in the list in the content pane, or refine the list by selecting an option from the quick status bar. **4.** Select the device. **5.** In the toolbar, click *More > Assigned Profile*, or right-click the FortiAP and select *Assigned Profile*. **6.** Select a FortiAP profile from the list, and click *OK* to assign the profile.

## Using Fortinet recommended profiles

FortiManager includes factory default SSID and FortiAP profiles recommended by Fortinet.

The Fortinet recommended profiles are based on Fortinet security best practices, and they are created based on the most relevant network topologies Fortinet sees with customer implementation. The configuration is validated by Fortinet field engineers and security experts.

The following Fortinet recommended FortiAP profiles and SSIDs are available:

| **AP Profiles** | **SSIDs** |
|---|---|
| • Basic_Data_Fortinet_Default • High_Throughput_Data_Dual5GHz_Fortinet_ Default • High_Throughput_Data_Fortinet_Default • RTLS_Presence_Fortinet_Default • Voice_Enterprise_Fortinet_Default | • Enterprise_Fortinet_Default • Guest_Fortinet_Default • IoT_Fortinet_Default • Voice_Fortinet_Default |

You can use recommended templates by activating them from the *AP Manager > Operation Profiles >* *FortiAP Profiles* and *AP Manager > SSIDs*menu in FortiManager and then configuring them to meet your requirements.

This topic includes the following information:

- Fortinet recommended SSID profiles on page 798

- Fortinet recommended FortiAP profiles on page 800

### Fortinet recommended SSID profiles

**To use Fortinet recommended SSID profiles:**

**1.** Go to *AP Manager > SSIDs* to view the default SSID profiles. The recommended default SSID profiles are displayed.

<!-- page 799 -->

**2.** Right click on a recommended SSID and click *View* to view its details.

**3.** Right-click on a recommended SSID and click *Activate*.

<!-- page 800 -->

**4.** Enter a name for the SSID and configure the remaining settings as needed.

**5.** Assign the SSID to an AP profile, and then assign the AP profile to a FortiAP.

### Fortinet recommended FortiAP profiles

**To use Fortinet recommended FortiAP profiles:**

**1.** Go to *AP Manager > Operation Profiles > FortiAP Profiles* to view the default FortiAP profiles.

**2.** Right click on a recommended AP profile and click *View* to view its details. **3.** Right-click on a recommended profile and click *Activate*.

**4.** Select the platform type for the profile.

<!-- page 801 -->

**5.** Enter a name for the AP profile and configure the remaining settings if required.
