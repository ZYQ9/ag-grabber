---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "FortiSwitch Manager"
title: "FortiSwitch central management"
pages: [1117, 1141]
---

# FortiSwitch central management

<!-- page 1117 -->

When central management is enabled, you can create templates for a variety of switch configurations, and assign templates to multiple managed switches. The following steps provide an overview of using centralized FortiSwitch management to configure and install templates:

**1.** Enable central management of switches. See Enabling FortiSwitch central management on page 1117. **2.** Create FortiSwitch VLANs. See FortiSwitch VLANs on page 1128. **3.** Create or import FortiSwitch templates. See FortiSwitch Templates on page 1118. **4.** Assign templates to FortiSwitch devices. See Assigning templates to FortiSwitch devices on page 1138. **5.** Install the templates to the devices. See Installing changes to managed switches on page 1112.

## Enabling FortiSwitch central management

When central management is enabled, you can create templates for a variety of switch configurations, and assign templates to multiple managed switches.

<!-- page 1118 -->

**To enable central management:**

**1.** Go to *System Settings > ADOMs*. **2.** Double-click the ADOM to open it for editing. **3.** Beside *Central Management*, select the *FortiSwitch* checkbox, and click *OK*.

Central management is enabled for FortiSwitch.

## FortiSwitch Templates

The *FortiSwitch Manager > FortiSwitch Templates* pane is available when central management is enabled.

You can also import templates from FortiSwitch devices, and then apply the template to other FortiSwitch devices of the same model. See Importing AP profiles and FortiSwitch templates on page 198.

### Accessing FortiSwitch templates

FortiSwitch templates define VLAN and PoE assignments for a FortiSwitch platform.

<!-- page 1119 -->

**To view FortiSwitch templates:**

**1.** Ensure that you are in the correct ADOM. **2.** Go to *FortiSwitch Manager > FortiSwitch Templates*.

The following options are available in the toolbar and right-click menu:

| **Create New** | Create a new FortiSwitch template. See Creating FortiSwitch templates on page 1119. |
|---|---|
| **Edit** | Edit the selected template. |
| **Clone** | Create a copy of an existing template. |
| **Delete** | Delete the selected template or templates. |
| **Where Used** | View where the selected template is used. |
| **Import** | Import a FortiSwitch template. See Importing FortiSwitch templates on page 1126. |
| **Column Settings** | Adjust the visible columns. |
| **Search** | Enter a search string into the search field to search the template list. |

**To edit a template:**

**1.** Double-click a template name. Alternately you can right-click a template, and click *Edit* in the toolbar. The *Edit FortiSwitch Template* pane opens. **2.** Edit the settings as required. **3.** Click *OK* to apply your changes.

**To delete templates:**

**1.** Select the template or templates that will be deleted. **2.** Either click *Delete* from the toolbar, or right-click and select *Delete*. **3.** Click *OK* in the confirmation dialog box to delete the selected template or templates.

### Creating FortiSwitch templates

When creating a new FortiSwitch template, the platform must be selected before configuring VLAN assignments.

<!-- page 1120 -->

**To create a FortiSwitch template:**

**1.** Go to *FortiSwitch Manager > FortiSwitch Templates*. **2.** In the content pane, click *Create New* in the toolbar. The *Create New FortiSwitch Template* window opens.

**3.** Enter the following information, then click *OK* to create the new template.

| **Template Name** | Type a name for the template. |
|---|---|
| **Description** | Optionally, enter a description. |
| **Platforms** | Select the platform that the template will apply to from the dropdown list. |
| **Switch VLAN Assignments** | Configure VLAN assignments. A platform must be selected before VLAN assignments can be configured. Right-clicking on a row displays a context menu with options to edit, delete, and modify the selection(s). Using the context menu, you can also configure the following VLAN assignment settings: • Native VLAN • Allowed VLAN • Mode |

<!-- page 1121 -->

> • DHCP Snooping • STP • Loop Guard • Edge Port • STP BPDU Guard • STP Root Guard • Security Policy • QoS Policy • LLDP Profile • Configured Speed You can configure which fields are displayed in the table using the *Column Settings*. Fields which can be edited directly from the table will include an edit icon when you hover over the cell. When you edit a field directly from the table, the edit pane for that field will appear on the right-side of the screen. You can edit multiple entries' fields at once by highlighting multiple rows in the table and then clicking the edit icon.

| **Create New** | Create a physical port or trunk group. See Creating ports and trunk groups on page 1121. |
|---|---|
| **Edit** | Edit the selected port or trunk. |
| **Delete** | Delete the selected ports or trunks. |
| **Full Screen/Exit** **Full Screen** | Click to enter/exit fullscreen mode for the VLAN assignment table. |
| **Port/Trunk** | Choose to display physical or trunk VLAN assignments in the table. |
| **Column Settings** | Select which columns are visible or hidden in the Switch VLAN Assignments table. |

| **Custom Command Entry** | Create a new custom command entry. Enter a name, and select a previously configured custom command. See Custom commands on page 1136. If a custom command has not yet been created, click the add icon in the *Custom Command* selection box to create one. |
|---|---|

### Creating ports and trunk groups

**To create a physical port:**

**1.** On the *Create New FortiSwitch Template* pane, click *Create* in the *Switch VLAN Assignments* toolbar. The *Add VLAN Assignment* dialog box opens. **2.** Select *physical* as the type. **3.** Configure the following settings:

**4.**

| **Port Name** | Enter the name of the port. |
|---|---|

<!-- page 1122 -->

| **Description** | Optionally, enter a description. |
|---|---|
| **Access Mode** | Select the access mode from *dynamic*, *nac*, or *normal*. |
| **Port Policy** | Select the dynamic port policy from the available port policy objects. See FortiSwitch dynamic port policies on page 1133. This setting is only available when the access mode is dynamic. |
| **Native VLAN** | Select the native VLAN from the available VLAN objects. See FortiSwitch VLANs on page 1128. This setting is only available when the access mode is normal. |
| **Allowed VLAN** | Select the allowed VLAN from the available VLAN objects. See FortiSwitch VLANs on page 1128. |
| **Security Policy** | Select the security policies from the available switch controller security policies. See Viewing FortiSwitch security policies on page 1135. |
| **LLDP Profile** | Select an LLDP profile. |
| **QoS Policy** | Select a QoS policy. |
| **DHCP Blocking** | Enable or disable DHCP blocking for the port or trunk. If the port is in a trunk, then DHCP blocking can only be enabled for the trunk, and not the individual ports. |
| **Loop Guard** | Enable or disable Loop Guard for the port. Loop Guard cannot be applied to trunks, or ports that are in trunks. |
| **STP** | Enable or disable STP for the port or trunk. If the port is in a trunk, then STP can only be enabled for the trunk, and not the individual ports. |
| **Edge Port** | Enable or disable Edge Port for the port or trunk. If the port is in a trunk, then STP can only be enabled for the trunk, and not the individual ports. |
| **STP BPDU Guard** | Enable or disable STP BPDU Guard for the port or trunk. If the port is in a trunk, then STP BPDU Guard can only be enabled for the trunk, and not the individual ports. |
| **STP Root Guard** | Enable or disable STP Root Guard for the port or trunk. If the port is in a trunk, then STP Root Guard can only be enabled for the trunk, and not the individual ports. |

**5.** Click *OK* to create the port. Additional settings are available through the right-click context menu in the *Switch VLAN Assignments* table once the port has been created.

| **POE** | Right-click to enable or disable PoE for the port where applicable. |
|---|---|
| **IGMP Snooping** | Right-click to enable or disable IGMP snooping. If the port is in a trunk, then IGMP snooping can only be enabled for the trunk, and not the individual ports. |

<!-- page 1123 -->

**To create a trunk group:**

**1.** On the *Create New FortiSwitch Template* pane, click *Create* in the *Switch VLAN Assignments* toolbar. The *Add VLAN Assignment* dialog box opens. **2.** Select *trunk* as the type. **3.** Enter a name for the trunk group in the *Trunk Name* field. **4.** In the *Members* field, select all the ports that will be in the group from the dropdown list. **5.** Select the mode: *lacp-active* (active link aggregation), *lacp-passive* (passive link aggregation), or *static*. **6.** Click *OK* to create the trunk group.

### Configure port speed and duplex mode settings

You can configure the port speed and duplex mode settings for a port using the *Configured Speed* column in the *Switch VLAN Assignments* table.

**To configure port speed and duplex mode in the FortiSwitch Template:**

**1.** Go to *FortiSwitch Manager > FortiSwitch Templates*, and create or edit a *FortiSwitch Template*. **2.** Scroll down to the *Switch VLAN Assignments* table. The *Configured Speed* column has been added to match FortiOS.

**3.** Select the edit icon in the *Configured Speed* column to configure the port speed and duplex mode settings for the selected entry.

<!-- page 1124 -->

**4.** When editing an entry, the dropdown menu only shows available choices which correlate to the FortiSwitch type and port type.

**5.** Administrators have the option to select multiple ports from the table to simultaneously edit their port speed and duplex mode settings

<!-- page 1125 -->

<!-- page 1126 -->

### Importing FortiSwitch templates

FortiSwitch templates can be imported from connected devices, and then applied to other FortiSwitch devices of the same model.

**To import a FortiSwitch template:**

**1.** Go to *FortiSwitch Manager > FortiSwitch Template*. **2.** In the content pane, click *More > Import* in the toolbar. The *Import* window opens.

**3.** Select a FortiGate from the dropdown list. **4.** Select the FortiSwitch whose template will be imported from the dropdown list. **5.** (Optional) Enter a name for the template in the *New Name* field. **6.** Click *OK*. The template is imported from the device.

FortiSwitch templates can also be imported through the Device Manager. See Importing AP profiles and FortiSwitch templates on page 198.

<!-- page 1127 -->

### FortiSwitch templates with split ports

FortiSwitch templates using split ports can be imported into FortiManager. Before adding the FortiSwitch to FortiGate, the administrator must enable split ports through `phy-mode` on the FortiSwitch. Once the FortiSwitch has been authorized on the FortiGate, the FortiGate can be added to FortiManager, and the template can be imported.

**To import FortiSwitch templates with split ports:**

**1.** On the FortiSwitch, enable split ports using `phy-mode`. See FortiSwitch documentation on the Fortinet Document Library. **2.** Authorize the FortiSwitch device on FortiGate, and add the FortiGate device to FortiManager. See Add devices on page 100. **3.** Import the FortiSwitch template using the *Import* feature in *FortiSwitch Manager > FortiSwitch Templates*. See Importing FortiSwitch templates on page 1126. **4.** Once the import is complete, edit the imported template. To view FortiSwitch split ports, select *View Ports* from the Managed Switches menu. The split port configuration is retained and is visible in the list of *Switch VLAN Assignments*. See Managing FortiSwitches on page 1100.

Administrators can edit the split ports, and changes can be installed to the FortiGate when the template is assigned to a managed FortiSwitch. When per-device FortiSwitch management is enabled, users can edit split ports in the *Ports Configuration* page. See Configuring a port on a single FortiSwitch on page 1150.

<!-- page 1128 -->

### FortiSwitch VLANs

**To create a FortiSwitch VLAN:**

**1.** Go to *FortiSwitch Manager > FortiSwitch VLANs*. **2.** In the content pane, click *Create New* in the toolbar. The *Create New VLAN Definition* window opens.

**3.** Enter the following information, then click *OK* to add the new VLAN.

| **Interface Name** | Enter a name for the interface. |
|---|---|
| **VLAN ID** | Enter the VLAN ID |
| **Role** | Select the role for the interface: *DMZ*, *LAN*, *UNDEFINED*, or *WAN*. |
| **Estimated Bandwidth** | Enter the estimated upstream and downstream bandwidths. This option is only available when *Role* is *WAN*. |
| **Address** |  |

| **Addressing mode** | Select the addressing mode. |
|---|---|

| **When to** **use IPAM** | Choose *Always* or *Inherit IPAM auto-manage settings*. This setting is only available when the *IPAM Addressing* *Mode* is selected. |
|---|---|
| **Network** **Size** | Select the network size. IPAM will allocate an IP subnet with the selected size. This setting is only available when the *IPAM Addressing* *Mode* is selected. |

| **IP/Network Mask** | Enter the IP address and netmask. |
|---|---|
| **IPv6 Addressing mode** | Select the IPv6 addressing mode: *Manual* or *DHCP*. |

| **IPv6** **Address/Prefix** | Enter the IPv6 address. |
|---|---|
> This option is only available when *IPv6 Addressing mode* is *Manual*.
> **Restrict Access**

| **Administrative Access** | Select the allowed administrative service protocols from: *CAPWAP*, *DNP*, *FGFM*,*FTM*,*HTTP*, *HTTPS*, *PING*, *PROBE-* *RESPONSE*, *RADIUS-ACCT*, *SNMP*, *SSH*, and *TELNET*. |
|---|---|
| **IPv6 Administrative Access** | Select the allowed administrative service protocols from: *CAPWAP*, *FGFM*, *HTTP*, *HTTPS*, *PING*, *SNMP*, *SSH*, and *TELNET*. |
| **DHCP Server** | Turn the DHCP server on or off. This option is only available when *Role* is *LAN* or *UNDEFINED*. |

| **DHCP Server IP** | Enter the DHCP server IP address. This option is only available when *DHCP Server* is *ON* and *Mode* is *Relay*. |
|---|---|
| **Address Range** | Configure address ranges for DHCP. Click *Create* to create a new range. Ranges can also be edited and deleted as required. This option is only available when *DHCP Server* is *ON* and *Mode* is *Server*. |
| **Netmask** | Enter the netmask. This option is only available when *DHCP Server* is *ON* and *Mode* is *Server*. |
| **Default Gateway** | Configure the default gateway: *Same as Interface IP*, or *Specify*. If set to *Specify*, enter the gateway IP address in the field. This option is only available when *DHCP Server* is *ON* and *Mode* is *Server*. |
| **DNS Server** | Configure the DNS server: *Same as System DNS*, *Same as* *Interface IP*, or *Specify*. This option is only available when *DHCP Server* is *ON* and *Mode* is *Server*. |
| **DNS Server 1 - 3** | Enter the DNS server IP addresses. This option is only available when *DHCP Server* is *ON*, *Mode* is *Server*, and *DNS Server* is *Specify*. |
| **Mode** | Select the DHCP mode: *Server* or *Relay*. This option is only available when *DHCP Server* is *ON*. |
| **NTP Server** | Configure the NTP server: *Local*, *Same as System NTP*, or *Specify*. If set to *Specify*, enter the NTP server IP address in the field. |

<!-- page 1129 -->

<!-- page 1130 -->

|  |  | This option is only available when *DHCP Server* is *ON* and *Mode* is *Server*. |
|---|---|---|
|  | **Time Zone** | Configure the timezone: *Disable*, *Same as System*, or *Specify*. If set to *Specify*, select the timezone from the dropdown list. This option is only available when *DHCP Server* is *ON* and *Mode* is *Server*. |
|  | **Next Bootstrap** **Server** | Enter the IP address of the next bootstrap server. This option is only available when *DHCP Server* is *ON* and *Mode* is *Server*. |
|  | **Additional DHCP** **Options** | In the *Lease Time* field, enter the lease time, in seconds. Default: 604800 seconds (7 days). Add DHCP options to the table. See To add DHCP options: on page 1132 for details. Options can also be edited and deleted as required. This option is only available when *DHCP Server* is *ON* and *Mode* is *Server*. |
|  | **IP Address** **Assignment** **Rules** | Select the action to take with unknown MAC addresses and DHCP Relay Agents. See To add a IP address assignment rules: on page 1132 This option is only available when *DHCP Server* is *ON* and *Mode* is *Server*. |
|  | **Type** | Select the type: *Regular*, or *IPsec*. This option is only available when *DHCP Server* is *ON*. |
| **VRRP** |  | Configure VRRP settings for the VLAN template. Click *Create New* to create a new VRRP item. |

| **Networked Devices** | These options are only available when *Role* is *DMZ*, *LAN*, or *UNDEFINED*. |
|---|---|

| **Device Detection** | Turn device detection on or off. |
|---|---|

| **Active Scanning** | Turn active scanning on or off. This option is only available when *Device Detection* is on. |
|---|---|

| **Admission Control** | These options are only available when *Role* is *LAN* or *UNDEFINED*. |
|---|---|

| **Security Mode** | Select the security mode: *CAPTIVE-PORTAL*, or *NONE*. |
|---|---|

| **Authentication** **Portal** | Configure the authentication portal: *Local* or *External*. If *External* is selected, enter the portal in the field. This option is only available when *Security Mode* is *CAPTIVE-PORTAL*. |
|---|---|
| **User Access** | Select *Restricted to Groups* or *Allow All*. |
|  | This option is only available when *Security Mode* is *CAPTIVE-PORTAL*. |
| **User Groups** | Select user groups from the available groups. This option is available when *Security Mode* is *CAPTIVE-* *PORTAL* and *User Access* is *Restricted to Groups*. |
| **Exempt Sources** | Select sources that are exempt from the available firewall addresses. This option is only available when *Security Mode* is *CAPTIVE-PORTAL*. |
| **Device** | Select user devices, device categories, and/or device groups. This option is only available when *Security Mode* is *CAPTIVE-PORTAL*. |
| **Exempt** **Destinations** | Select destinations that are exempt from the available firewall addresses. This option is only available when *Security Mode* is *CAPTIVE-PORTAL*. |
| **Exempt Services** | Select services that are exempt from the available firewall services. This option is only available when *Security mode* is *CAPTIVE-PORTAL*. |

> **Miscellaneous**

| **Scan Outgoing Connections to** **Botnet Sites** | Select *Block*, *Disable*, or *Monitor*. |
|---|---|
| **Secondary IP Address** | Turn secondary IP addresses on or off. Add IP addresses to the table. See FortiSwitch VLANs on page 1128 for details. Addresses can also be edited and deleted as required. |

> **Status**

| **Comments** | Optionally, enter comments. |
|---|---|
| **Interface State** | Select if the interface is *Enabled* or *Disabled*. |

> **Advanced Options**

| **color** | Change the color of the interface to one of the 32 options. |
|---|---|

| **Per-Device Mapping** | Enable per-device mapping. Add mappings to the table. See To add per device mapping: on page 1133 for details. Mappings can also be edited and deleted as required. |
|---|---|

<!-- page 1131 -->

<!-- page 1132 -->

**To add DHCP options:**

**1.** Click *Create* in the *Additional DHCP Options* table toolbar. The *Additional DHCP Options* dialog box opens.

**2.** Enter the *Option Code*. **3.** Select the *Type*: *hex*, *ip*, or *string*. **4.** Enter the corresponding value. **5.** Click *OK* to create the option.

**To add a IP address assignment rules:**

**1.** Click *Create* in the *IP Address Assignment Rule* table toolbar. The *Create New IP Address Assignment Rule* dialog box opens.

**2.** Select the type as *MAC Address* or *DHCP Relay Agent*. **3.** Optionally, enter a description. **4.** Configure the *Match Criteria*. **5.** Select the *Action*.

<!-- page 1133 -->

**6.** Click *OK* to create the reservation.

**To add per device mapping:**

**1.** Click *Create New* in the *Per-Device Mapping* table toolbar. The *Per-Device Mapping* dialog box opens.

**2.** Select the device to be mapped from the *Mapped Device* drop-down list. **3.** Enter the VLAN ID. **4.** Enter the mapped IP address and netmask in the *Mapped IP/Netmask* field. **5.** Click *OK* to add the device mapping.

### FortiSwitch dynamic port policies

**To create a FortiSwitch dynamic port policy:**

**1.** Go to *FortiSwitch Manager > Port Policies > Dynamic Port Policies*. **2.** Click *Create New*. The *Create New Dynamic Port Policy* pane opens. **3.** Enter a name for the dynamic port policy. **4.** In the *Policy Information* section, click *Create New*. The *Create New Dynamic Port Policy Rule* pane opens. **5.** Enter the following information, and click *OK* to save the dynamic port policy rule.

| **Name** | Enter a unique name for the dynamic port policy rule. |
|---|---|
| **Status** | Set the rule to Enabled or Disabled. |
| **Description** | Optionally, enter a description for the rule. |

> **Device Patterns**

| **MAC Address** | Enable or disable matching a MAC address, then enter a MAC address. |
|---|---|
| **Host** | Enable or disable matching a host address, then enter a host address. |
| **Hardware Vendor** | Enable or disable matching a hardware vendor, then enter a hardware vendor name. |
| **Device Family** | Enable or disable matching a device family, then enter a device family name. |
| **Type** | Enable or disable matching a device type, then enter a device type. |

> **Switch Controller Action**

| **LLDP Profile** | Enable to select an LLDP profile for the switch controller action. |
|---|---|
| **QoS Policy** | Enable to select a QoS policy for the switch controller action. |
| **802.1X Policy** | Enable to select an 802.1X policy for the switch controller action. |
| **VLAN Policy** | Enable to select a QoS policy for the switch controller action. |

<!-- page 1134 -->

**6.** Click OK to save the dynamic port policy. The dynamic port policy can now be used in a FortiSwitch template. See Creating FortiSwitch templates on page 1119.

### FortiSwitch security policies

**To create a FortiSwitch security policy:**

**1.** Go to *FortiSwitch Manager > Port Policies > Security Policies*. **2.** In the content pane, click *Create New* in the toolbar. The *Create New Security Policies* window opens.

**3.** Enter the following information, then click *OK* to create the new security policy.

| **Name** | Type a name for the template. |
|---|---|
| **Security mode** | Select the security mode, *Port-based* or *MAC-based*. |
| **User groups** | Select the user groups that the security policy will apply to. |
| **Guest VLAN** | Enable a guest VLAN, and select the VLAN from the available VLAN objects. See FortiSwitch VLANs on page 1128. |
| **Guest authentication delay** **second(s)** | Set the guest authentication delay, in seconds (1 - 900, default = 30). |
| **Authentication fail VLAN** | Enable an authentication failure VLAN, and select the VLAN from the available VLAN objects. See FortiSwitch VLANs on page 1128. This option is not available when *Security mode* is *MAC-based*. |
| **MAC authentication bypass** | Enable MAC Authentication Bypass (MAB). |
| **EAP pass-through** | Enable EAP pass-through. |
| **Override RADIUS timeout** | Enable overriding the RADIUS timeout. |

<!-- page 1135 -->

### Viewing FortiSwitch security policies

**To view FortiSwitch security policies:**

**1.** Ensure that you are in the correct ADOM. **2.** Go to *FortiSwitch Manager > Port Policies > Security Policies*.

**3.** The following options are available in the toolbar and right-click menu:

| **Create New** | Create a new FortiSwitch security policy. See FortiSwitch security policies on page 1134. |
|---|---|
| **Edit** | Edit the selected policy. |
| **Clone** | Create a copy of the selected security policy. |
| **Delete** | Delete the selected policy or policies. |
| **Where Used** | See where the security policy is being used. |
| **Import** | Import security policies from a managed FortiGate device. |
| **Column Settings** | Select which columns are hidden or displayed in the security policy table. |
| **Search** | Enter a search string into the search field to search the policy list. |

**To edit a security policy:**

**1.** Either double-click a policy, right-click a policy and select *Edit*, or select a policy then click *Edit* in the toolbar. The *Edit Security Policies* pane opens. The name cannot be edited. **2.** Edit the settings as required, then click *OK* to apply your changes.

**To delete security policies:**

**1.** Select the policy or policies that will be deleted. **2.** Either click *Delete* from the toolbar, or right-click and select *Delete*.

<!-- page 1136 -->

**3.** Click *OK* in the confirmation dialog box to delete the selected policy or policies.

**To import security policies:**

**1.** Click *Import* on the toolbar. The *Import* dialog box opens. **2.** Select the FortiGate that the policies will be imported from in the drop-down list. **3.** Select the policies that will be imported. **4.** If only one policy is being imported, and its name is already used by a policy on the FortiManager, you can optionally enter a new name for the policy. If a new name is not entered, or if you are importing multiple policies, existing policies will be overwritten by imported policies. **5.** Click *OK* in the confirmation dialog box to import the policies.

### Custom commands

When creating or editing a new FortiSwitch template, you can include custom commands in the template. After the template has been assigned to the FortiSwitch, use the *Install Wizard* to install the custom command entry to the FortiGate.

**To create a custom command:**

**1.** Go to *FortiSwitch Manager > Custom Commands*. **2.** In the content pane, click *Create New* in the toolbar. The *Create New Custom Command* window opens. **3.** Enter the following information, then click *OK* to create the new custom command.

| **Name** | Type a name for the custom command template. |
|---|---|
| **Description** | Optionally, type a description. |
| **Command** | Enter the CLI commands. Commands must be added on a single line. You can use `%0a` to indicate a return. For more information on custom FortiSwitch scripts, see the FortiLink Guide. Quotation marks cannot be used within the command. |

<!-- page 1137 -->

Below is an example custom command.

You can now add the custom command to a FortiSwitch template. **4.** Go to *FortiSwitch Manager > FortiSwitch Templates*, and edit an existing template or create a new one. **5.** In the *Custom Command Entry* table, click *Create New*. The *Create New Custom Command Entry* dialog appears. **6.** Enter a name for the command entry and select your previously configured custom command. Click *OK*, and save your changes to the FortiSwitch template.

<!-- page 1138 -->

You can now install the custom command using the Install Wizard. See Installing changes to managed switches on page 1112.

### FortiLink settings

**To create a new FortiLink Setting template:**

**1.** Go to *FortiSwitch Manager > FortiLink Settings*, and click *Create New*. **2.** Configure the details of the FortiLink Settings template including the *Name*, *NAC VLAN Segmentation*, *Primary Interface*, *Onboarding VLAN*, and *Segment VLANs*. **3.** Click *OK* to save the template.

**4.** Go to *FortiSwitch Manager > VDOM Settings*, and edit a FortiGate's mapped FortiLink. Assign the *FortiLink* *Settings* template to a FortiGate in the *NAC Settings* field.

**5.** Install the FortiLink Settings template to FortiGate using the *Install Wizard*.

### Assigning templates to FortiSwitch devices

When central management is enabled for *FortiSwitch Manager*, you can assign templates to switches. For more information about creating and managing FortiSwitch templates, see FortiSwitch Templates on page 1118.

<!-- page 1139 -->

**To assign a templates:**

**1.** Go to *FortiSwitch Manager > Managed FortiSwitches*. **2.** In the tree menu, select a FortiGate to list its managed switches, or select *Managed FortiGate* to list all switches. The list of managed FortiSwitch units is displayed in the content pane. **3.** Use the quick status bar to filter the list of switches in the content pane and help locate the switch. **4.** Select the switch, and click *Assign Template* from the toolbar. **5.** Select a FortiSwitch template from the dropdown list, then click *OK* to assign it. **6.** Install the changes. See Installing changes to managed switches on page 1112.

Only templates that apply to the specific device model will be available for selection.

Templates can also be applied when editing a device. See Editing switches on page 1102.

### Override FortiSwitch template settings

FortiSwitch templates on FortiManager include an override option which allows an administrator to override settings from the template with a custom setting for the device. This feature can be used when a template is assigned to multiple FortiSwitch devices, but you need to make changes to the settings configured by the template for specific devices.

**To create an override for a FortiSwitch template:**

**1.** Create a FortiSwitch Template. **2.** Assign the template to a device. **3.** Select the FortiSwitch device in the *Manged FortiSwitches* table, and click *More > Assign Template >* *Configure Override* in the toolbar. **4.** Ensure the correct FortiSwitch template is assigned to the device, and toggle the *Enable Override* toggle to the ON position.

<!-- page 1140 -->

**5.** Click *OK* to accept the warning, and the template opens for editing.

**6.** Override the template settings by hovering over the cell and clicking the edit icon, or by right-clicking on a port and selecting *Edit*. Cells that have been edited are displayed with an tooltip icon making them easier to identify.

**7.** Click *OK* to save the device override options for the template. A tooltip icon is displayed in the *Template* column for the selected device in *FortiSwitch Manager* *> Managed FortiSwitches* when an override has been performed for that device.

**8.** (Optional) To discard all customizations made to a specific port included in the template, click *Revert All* when editing the port in the template. **9.** (Optional) To discard all customized configurations made for a device, select the FortiSwitch device and click *More > Assign Template > Configure Override*, and then move the *Enable Override* toggle to the OFF position. A message is displayed confirming that disabling override mode will revert all customized values.

<!-- page 1141 -->
