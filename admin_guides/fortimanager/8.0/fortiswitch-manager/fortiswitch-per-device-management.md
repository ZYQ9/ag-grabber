---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "FortiSwitch Manager"
title: "FortiSwitch per-device management"
pages: [1141, 1153]
---

# FortiSwitch per-device management

<!-- page 1141 -->

When per-device management is enabled, you can configure changes on each managed switch.

The following steps provide an overview of using per-device FortiSwitch management:

**1.** Enable per-device management. See Enabling per-device management on page 1141. **2.** Configure policies and profiles for managed switches. You can configure VLANs, security policies, LLDP profiles, and QoS policies, and the changes are saved to the FortiGate database. **3.** Configure ports for each managed switch. When you configure ports, you can assign the profiles and policies that you created. See Configuring a port on a single FortiSwitch on page 1150. **4.** Install changes to managed switches. See Installing changes to managed switches on page 1112.

## Enabling per-device management

When per-device management is enabled, you can configure changes on each managed switch.

**To enable FortiSwitch per-device management:**

**1.** Go to *System Settings > ADOMs*. **2.** Double-click the ADOM to open it for editing. **3.** Beside *Central Management*, clear the *FortiSwitch* checkbox, and click *OK*. Central management is disabled, and per-device management is enabled for FortiSwitch.

**4.**

## Creating VLANs

**To create VLANs:**

**1.** Go to *FortiSwitch Manager > Managed FortiSwitches*, and select *VLAN* from the tab. **2.** In the tree menu, select a FortiGate. **3.** Click *Create New*. **4.** The *Create New VLAN Interface* pane opens.

<!-- page 1142 -->

**5.** Edit the options, and click *OK*. The changes are saved to the FortiGate database.

For more information on available settings, see the FortiSwitch documentation on the Fortinet Document Library.

## Creating NAC policies

**To create NAC policies:**

**1.** Go to *FortiSwitch Manager > Managed FortiSwitches*, and select *NAC Policy* from the tab. **2.** In the tree menu, select a FortiGate. The NAC policies are displayed. **3.** Click *Create New*. The *Create New NAC Policies* pane opens. **4.** Set the options, and click *OK*. See Create a new NAC policy on page 515 for more information.

For more information on available settings, see the FortiSwitch documentation on the Fortinet Document Library.

## Creating security policies

**To create security policies:**

**1.** Go to *FortiSwitch Manager > Managed FortiSwitches*, and select *Security Policy* from the *Port Policies* tab. **2.** In the tree menu, select a FortiGate. The security policies are displayed. **3.** Click *Create New*. The *Create New Security Policies* pane opens. **4.** Edit the options, and click *OK*. The changes are saved to the FortiGate database.

For more information on available settings, see the FortiSwitch documentation on the Fortinet Document Library.

## Creating LLDP profiles

**To create LLDP profiles:**

**1.** Go to *FortiSwitch Manager > Managed FortiSwitches*, and select *LLDP Profile* from the tab. **2.** In the tree menu, select a FortiGate.

<!-- page 1143 -->

The *VLAN* profiles are displayed.

**3.** Click *Create New*. The *Create New FortiSwitch LLDP Profiles* pane opens.

**4.** Edit the options, and click *OK*. The changes are saved to the FortiGate database.

For more information on available settings, see the FortiSwitch documentation on the Fortinet Document Library.

## Creating QoS policies

You can set the following types of QoS policies for each managed switch:

- QoS policies

- QoS egress queue policies

- QoS IP precedence/DSCP policies

- QoS 802.1 policies

**To create QoS policies:**

**1.** Go to *FortiSwitch Manager > Managed FortiSwitches*, and select *QoS Policies* from the *QoS* tab. **2.** In the tree menu, select a FortiGate. **3.** Click *Create New*. The *Create New QoS Policy* pane opens.

<!-- page 1144 -->

**4.** Set the options, and click *OK*. The changes are saved to the FortiGate database.

**To create QoS egress queue policies:**

**1.** Go to *FortiSwitch Manager > Managed FortiSwitches*, and select *Egress Queue Policies* from the *QoS* tab. **2.** In the tree menu, select a FortiGate. The QoS egress queued policies are displayed in the content pane. **3.** Click *Create New*. The *Create New Egress Queue Policy* pane opens.

**4.** Set the options, and click *OK*. The changes are saved to the FortiGate database.

**To create QoS IP precedence/DSCP policies:**

**1.** Go to *FortiSwitch Manager > Managed FortiSwitches*, and select *IP Precedence/DSCP* from the *QoS* tab. **2.** In the tree menu, select a FortiGate. The QoS IP precedence/DSCP policies are displayed in the content pane. **3.** Click *Create New*. The *Create New QoS IP precedence/DSCP* pane opens.

<!-- page 1145 -->

**4.** Set the options, and click *OK*. The changes are saved to the FortiGate database.

**To create QoS 802.1p policies:**

**1.** Go to *FortiSwitch Manager > Managed FortiSwitches*, and select *802.1P* from the *QoS* tab. **2.** In the tree menu, select a FortiGate. The *QoS 802.1p* policies are displayed in the content pane. **3.** Click *Create New*. The *Create New 802.1* pane opens.

<!-- page 1146 -->

**4.** Set the options, and click *OK*. The changes are saved to the FortiGate database.

For more information on available settings, see the FortiSwitch documentation on the Fortinet Document Library.

## Creating custom commands

When per-device management is enabled, FortiSwitch custom commands can be created and edited in the *Custom Commands* tab. Once created, the custom command can be added to one or more managed FortiSwitch. Once selected, use the Install Wizard to deploy the changes to FortiGate.

<!-- page 1147 -->

**To create a custom command:**

**1.** Go to *FortiSwitch Manager > Managed FortiSwitches* and select the *Custom Commands* tab. **2.** In the content pane, click *Create New* in the toolbar. The *Create New Custom Command* window opens.

**3.** Enter the following information, then click *OK* to create the new custom command.

| **Name** | Type a name for the custom command template. |
|---|---|
| **Description** | Optionally, type a description. |
| **Command** | Enter the CLI commands. |

You can now add the custom command to one or more managed FortiSwitch device.

**To add custom commands to a single FortiSwitch:**

**1.** Go to *FortiSwitch Manager > Managed FortiSwitches* and select a FortiGate, then edit a managed FortiSwitch. **2.** In the *Edit Manged FortiSwitch* pane, select *Create New* under *Custom Command Entry.* **3.** Enter a name for the command entry and select your previously configured custom command. Click *OK*, and save your changes to the managed FortiSwitch.

<!-- page 1148 -->

You can now install the custom command using the Install Wizard. See Installing changes to managed switches on page 1112.

**To assign or unassign custom commands on multiple FortiSwitches:**

**1.** Go to *FortiSwitch Manager > Managed FortiSwitches* and select a FortiGate. **2.** Select multiple FortiSwitch devices in the table. **3.** Right-click and select *Assign/Unassign Custom Commands* from the context menu. **4.** Assign custom commands: **a.** Select the *Assign* tab. **b.** In the *Custom Commands* field, select one or more commands to assign to the selected devices. **c.** Click *OK*.

<!-- page 1149 -->

**5.** Unassign custom commands: **a.** Select the *Unassign* tab. **a.** In the *Custom Commands* field, select which commands to unassign from the selected devices. **a.** Click *OK*.

**6.** You can now install the changes using the Install Wizard. See Installing changes to managed switches on page 1112.

## CLI Configurations

You can use the CLI for per-device configuration to access settings that might not yet be available in the GUI.

**To use the CLI:**

**1.** Go to *FortiSwitch Manager > Managed FortiSwitches*, and select the *CLI Configurations* tab. **2.** In the tree menu, select a FortiGate. The commands are displayed in the content pane. **3.** Use the tree menu to navigate between the commands. The options display in the content pane.

<!-- page 1150 -->

**4.** Set the options, and click *Apply*. The changes are saved to the FortiGate database.

## Configuring a port on a single FortiSwitch

When per-device management is enabled, you can use the *FortiSwitch Manager* pane to configure ports for each managed switch.

**To configure ports on a managed FortiSwitch:**

**1.** Go to *FortiSwitch Manager > Managed FortiSwitches*. **2.** In the tree menu, select a FortiGate. The list of managed switches is displayed in the content pane. **3.** Double-click a switch. The *FortiSwitch Ports* pane opens.

**4.** Double-click a port to open it for editing. The *Edit Port* dialog box is displayed.

<!-- page 1151 -->

**5.** Edit the options, and click *OK*. The changes are saved to the FortiGate database.

Right-click each port to modify POE, DHCP Blocking, IGMP Snooping, IGMP Snooping, STP, Loop Guard, Edge Port, STP BPDU Guard, and STP Root Guard directly from the context-menu.

## Exporting FortiSwitch ports to another VDOM

For FortiGate's with VDOM enabled, you can export FortiSwitch ports to another VDOM when operating in per-device management mode.

To export ports to another VDOM, *FortiSwitch Central Management* must be disabled in the ADOM, and a Multi-VDOM enabled FortiGate with assigned FortiSwitch must be added to FortiManager.

**To export FortiSwitch ports to another VDOM:**

**1.** Disable *FortiSwitch Central Management*. See Enabling per-device management on page 1141. **2.** Add a Multi-VDOM enabled FortiGate with assigned FortiSwitch to FortiManager. **3.** Go to *FortiSwitch Manager > Managed FortiSwitches*, right-click on a FortiSwitch, and select *Ports* *Configuration*.

<!-- page 1152 -->

**4.** Edit a port to enter the *Edit VLAN Assignment* pane, and choose the new VDOM in the *Export To* field.

**5.** After the port is exported, users can edit the port's configuration in the chosen VDOM. **6.** After the settings are configured, the changes can be installed to the FortiGate.

<!-- page 1153 -->
