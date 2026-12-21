---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "FortiSwitch Manager"
title: "FortiSwitch Manager"
pages: [1097, 1098]
---

# FortiSwitch Manager

<!-- page 1097 -->

The *FortiSwitch Manager* pane allows you to manage FortiSwitch devices that are controlled by FortiGate devices that are managed by FortiManager. FortiSwitch devices must be added to a FortiGate and cannot be directly added to FortiManager as a standalone device.

When a configuration is installed, changes made under *FortiSwitch Manager* overwrite existing configurations made in the *Device Manager* by design. For more information, see Indirect device database editing on page 52

You can use *FortiSwitch Manager* for the following modes of management:

| **Central management of** **managed switches** | When central management is enabled, you can view, create, edit, and import profiles. These profiles share a common database and can be applied to any device. Central management mode is recommended when you need to create common profiles to share between different FortiSwitch devices, for example in environments where you have many FortiSwitches and managing the settings for each device individually is not practical. Configuration of FortiSwitch settings is completed in the FortiSwitch Manager. When an install occurs, only necessary configurations (configurations that are directly referenced in a profile assigned to the FortiSwitch) are installed. |
|---|---|
| **Per-device management of** **managed switches** | When per-device management is enabled, you can change settings for each managed switch. All FortiSwitch devices are managed at the device level with no shared objects. Per-device management mode is recommended when you want to manage each FortiSwitch configuration individually. Configuration of FortiSwitch settings is completed in the FortiSwitch Manager. When an install occurs, all configurations for the FortiSwitch are synchronized to the managing FortiGate. |

The panes available in the *FortiSwitch Manager* tree menu depend on whether you have central management or per-device management enabled.

When central management is enabled, the *FortiSwitch Manager* pane includes the following in the tree menu:

| **Managed** **FortiSwitches on** **page 1098** | Displays unauthorized and authorized FortiSwitch devices. You can view, authorize, and edit authorized switches, as well as apply templates to switches. |
|---|---|
| **FortiSwitch** **Templates** | View, create, and edit FortiSwitch templates, VLANs, security policies, and custom commands. Templates can also be imported. |
| **FortiSwitch** **VLANs on page** **1128** | Configure FortiSwitch VLANs. |
| **FortiLink settings** **on page 1138** | Configure FortiLink settings templates. |
| **VDOM Settings** | View and edit VDOM settings. |
| **Port Policies** | Configure FortiSwitch security and dynamic port policies. • FortiSwitch security policies on page 1134 • FortiSwitch dynamic port policies on page 1133 |
| **LLDP Profiles** | Configure LLDP profiles. See Creating LLDP profiles on page 1142. |
| **QoS** | Configure *QoS Policies*, *Egress Queue Policies*, *IP Precedence/DSCP*, and *802.1p*. See Creating QoS policies on page 1143. |
| **Custom** **commands on** **page 1136** | Create custom commands using the CLI. |

<!-- page 1098 -->

When per-device management is enabled, the *FortiSwitch Manager* module includes the following in the tree menu:

| **Managed** **FortiSwitches** **on page 1098** | Displays unauthorized and authorized FortiSwitch devices. You can view, authorize, and edit authorized switches as well as configure ports for each managed switch. View, create, and edit *VLANs*, *Port Policies*, *NAC Policies*, *LLDP Policies*, *QoS*, and *Custom* *Commands*. Use the CLI to configure switches in the *CLI Configurations* tab. |
|---|---|

## Sections

- [Managed FortiSwitches](managed-fortiswitches.md) (p. 1098)
- [FortiSwitch central management](fortiswitch-central-management.md) (p. 1117)
- [FortiSwitch per-device management](fortiswitch-per-device-management.md) (p. 1141)
