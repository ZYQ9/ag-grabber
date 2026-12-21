---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "SD-WAN Manager"
title: "SD-WAN rules"
pages: [705, 726]
---

# SD-WAN rules

<!-- page 705 -->

You can use SD-WAN templates to configure SD-WAN rules for one or more devices. When you assign SD-WAN templates to a device, you are using SD-WAN central management.

If you want to use SD-WAN per-device management, do not assign SD-WAN templates to devices, and see Device DB - Network SD-WAN on page 255.

SD-WAN templates help you do the following:

- Deploy a single SD-WAN template from FortiManager across multiple FortiGate devices.

- Perform a zero-touch deployment without manual configuration locally at the FortiGate devices.

- Roll out a uniform SD-WAN configuration across your network.

- Eliminate errors in SD-WAN configuration across multiple FortiGate devices since the SD-WAN template is applied centrally from FortiManager.

- Monitor network Performance SLA across multiple FortiGate devices centrally from FortiManager.

- Monitor the performance of your SD-WAN with multiple views.

If you are implementing overlays (IPsec tunnels) in your SD-WAN solution, you may consider SD-WAN Overlay Templates to automate and simplify the process using Fortinet's recommended IPsec and BGP templates. See SD-WAN overlay orchestration on page 678.

<!-- page 706 -->

**To use SD-WAN templates:**

**1.** Create an SD-WAN template. See SD-WAN templates on page 706. **2.** Assign the SD-WAN templates to FortiGate devices and device groups. See Assign SD-WAN templates to devices and device groups on page 717. **3.** Install device settings using the *Install Wizard*. See Install device settings only on page 203. Templates should be executed in the following order: **a.** Interface template **b.** IPsec template **c.** SD-WAN template **4.** Go to *SD-WAN > Monitor* to monitor the FortiGate devices. See SD-WAN Monitor on page 660.

The SD-WAN template takes effect on the FortiGate device only after it is installed using the *Install* *Wizard*. After installing the SD-WAN template on the FortiGate device, changing settings in *SD-WAN*, *Performance SLA*, or *SD-WAN Rules* locally on the FortiGate device will result in the SD-WAN template on the FortiManager being out of sync with the FortiGate device. You must configure the same settings on the FortiManager SD-WAN template, and install it again by using the *Install Wizard* to be in sync with the settings on the FortiGate.

Some FortiGate model devices include a default policy to allow initial management access to the device using a specified interface. As SD-WAN members may not use interfaces that are referenced directly in firewall policies, you must remove this reference by deleting the policy before installing the SD-WAN template. This can be done manually through the CLI or GUI, or by installing a new policy package to the device that does not contain the default policy.

## SD-WAN templates

You can create SD-WAN templates, and assign the templates to one or more devices.

**To create a new SD-WAN template:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *SD-WAN Manager > Rules .*

<!-- page 707 -->

**3.** Click *Create New* in the content pane toolbar. The *Create New SD-WAN Template* page opens.

**4.** In the *Name* box, type a name for the template. **5.** Complete the following sections: **a.** In the *SD-WAN Zones* section, create SD-WAN zones and interface members. See Zones and interface members on page 708. **b.** In the *SD-WAN Rules* section, create SD-WAN rules. See SD-WAN rules on page 711. **c.** In the *Performance SLA* section, use the defaults, or create new performance SLA. See Performance SLA on page 713. **d.** (Optional) In the *Neighbor* section, create neighbors. See Neighbors on page 715. **e.** (Optional) In the *Duplication* section, configure packet duplication. See Duplication on page 716. **f.** (Optional) In the *Advanced Options* section, set advanced options. Hover the mouse over each advanced option to view a description of the option. **6.** Click *OK* to create the SD-WAN template.

**To edit an SD-WAN template:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *SD-WAN Manager > Rules .* **3.** Double-click the template, or select the template, and click *Edit* in the toolbar. The *Edit* page opens. **4.** Edit the template as required, and click *OK* to apply your changes.

**To delete an SD-WAN template:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *SD-WAN Manager > Rules .* **3.** Select the template, and click *Delete* in the toolbar, or right-click the template and select *Delete*.

<!-- page 708 -->

**4.** Click *OK* in the confirmation dialog box to delete the template or templates.

**To import an SD-WAN template or templates:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *SD-WAN Manager > Rules .* **3.** Click *Import*. The Import SD-WAN templates screen is shown.

**4.** Configure the following settings and click *OK*:

- Name - specify a name for the SD-WAN template.

- Device - select the FortiGate device from where to select the SD-WAN template.

- Description - optionally provide a description. The SD-WAN template is imported.

A prefix *Import* is automatically added to SD-WAN templates that are imported from the FortiGate devices.

## Zones and interface members

When creating an SD-WAN template, you can create SD-WAN zones and add interface members. Normalized interfaces are not supported for SD-WAN templates. You must bind the interface members by name to physical interfaces or VPN interfaces.

You can select SD-WAN zones as source and destination interfaces in firewall policies. You cannot select interface members of SD-WAN zones in firewall policies.

The default SD-WAN zone is named `virtual-wan-link`.

You can use metadata variables for fields identified with the metadata variable icon . The following example shows the *Interface Member* option and the *Gateway IP* option with meta fields:

<!-- page 709 -->

This topic describes how to create SD-WAN interface members, create SD-WAN zones and add interface members, and how to edit and delete interface members.

**To create SD-WAN members:**

**1.** Go to *SD-WAN Manager > Rules .* The SD-WAN templates are displayed in the content pane. **2.** Double-click a template to open it for editing, or click *Create New* in the toolbar. The SD-WAN template opens. **3.** In the *SD-WAN Zones* section, click *Create New > SD-WAN Member*. The *Create New SD-WAN Member* page opens.

**4.** Enter the following information, then click *OK* to create the new WAN interface:

| **Sequence Number** | Type a number to identify the sequence of the interface in the SD- WAN zone. |
|---|---|
| **Interface Member** | Type the name of the port. You can use meta fields for *Interface Members*. |
| **SD-WAN Zone** | Select the SD-WAN zone for the interface member. |
| **Gateway IP** | The default gateway for this interface. Usually the default gateway of the Internet service provider that this interface is connected to. You can use meta fields for *Gateway IP*. |
| **Status** | Toggle On to enable the interface member. Toggle Off to disable the interface member. |
| **Installation Target** | Click the box to specify installation targets for the SD-WAN member. |

<!-- page 710 -->

The interface member is added to the SD-WAN zone.

**To create SD-WAN zones:**

**1.** Go to *SD-WAN Manager > Rules .* The SD-WAN templates are displayed in the content pane. **2.** Double-click an SD-WAN template to open it for editing, or click *Create New* in the toolbar. The SD-WAN template opens. **3.** In the *Interface Members* section, click *Create New > SD-WAN Zone*. The *Create New WAN Zone* page opens.

**4.** Enter the following information, and click *OK*:

| **Name** | Type a name for the SD-WAN zone. |
|---|---|
| **Interface Members** | Click the box to select interface members for the zone. |
| **Advanced Options** | Expand to specify advanced options. |

The SD-WAN zone with interface members is created.

**To edit an interface member:**

**1.** Go to *SD-WAN Manager > Rules .* The SD-WAN templates are displayed in the content pane. **2.** Double-click a template to open it for editing. The SD-WAN template opens. **3.** In the *Interface Members* section, double-click an interface member to open it for editing. The *Edit SD-WAN Member* page is displayed. **4.** Edit the interface as required, and click *OK* to apply your changes.

**To delete an interface member or members:**

**1.** Go to *SD-WAN Manager > Rules .* The SD-WAN templates are displayed in the content pane.

<!-- page 711 -->

**2.** Double-click a template to open it for editing. The SD-WAN template opens. **3.** Select the interface or interfaces from the list and click *Delete* in the toolbar, or right-click the interface and select *Delete*. A *Confirm Deletion* page is displayed. **4.** Click *OK* in the confirmation dialog box to delete the interface or interfaces.

## SD-WAN rules

Configure SD-WAN rules for WAN links by specifying the required network parameters. The SD-WAN rules are applied to the FortiGate device when the SD-WAN template is applied.

**To create a new SD-WAN rule:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *SD-WAN Manager > Rules .* The SD-WAN templates are displayed in the content pane. **3.** Double-click an SD-WAN template to open it for editing, or click *Create New* in the toolbar. The SD-WAN template opens. **4.** In the *SD-WAN Rules* toolbar, click *Create New*. The *Create New SD-WAN Rule* dialog-box opens.

<!-- page 712 -->

**5.** Enter the following information, then click *OK* to create the new SD-WAN rule:

| **Name** | Enter the name of the rule. |
|---|---|
| **IP Version** | Select either *IPv4* or *IPv6*. |
| **Source** |  |

| **Source** **Address** | Add one or more address from the dropdown. |
|---|---|
| **User Group** | Add one or more users or user groups from the dropdown. |

> **Destination**

| **Address** | Select addresses or address groups from the dropdown list. You can click the add icon to create new entries. |
|---|---|
| **Protocol** | Select the protocol, or specify the protocol number. |
| **Port Range** | Enter the port range. This option is only available when the protocol is *TCP* or *UDP*. |
| **Type of** **Service** | Specify the type of service and bit mask. This option is only available when the protocol is *Specify*. |
| **Internet** **Service** | Select internet services, internet service groups, custom internet services, or custom internet service groups from the dropdown list. You can click the add icon to create new entries. |
| **Application** | Select applications, application categories, and application groups from the dropdown list. You can click the add icon to create application groups. |

> **Outgoing Interface**

| **Strategy** | Select one of the following to specify how the traffic flows through the outgoing interface: • *Manual* to specify what outgoing interface members to use. • *Best Quality* to identify outgoing interface members and have traffic flow based on quality status. • *Lowest Cost (SLA)* to identify outgoing interface members and have traffic flow based on the lowest cost. |
|---|---|
| **Interface** **Preference** | For the selected strategy, specify what interfaces you would like to be used. The top of the list is the highest priority, if SLA targets are met. |
| **Zone** **Preference** | Select the zone preference. This option is only available when *Strategy* is *Lowest Cost (SLA)* or *Maximize Bandwidth (SLA)*. |
| **Measured** **SLA** | Select the SLA measurement for the selected strategy. This option is only available when *Strategy* is *Best Quality*. |
| **Required** **SLA Target** | Select the required SLA target. This option is only available when *Strategy* is *Lowest Cost (SLA)* or *Maximize Bandwidth (SLA)*. |

| **Advanced Options** | Expand to display the advanced options. |
|---|---|
> Hover the mouse over each advanced option to view a description of the option. Set the options as desired.

<!-- page 713 -->

## Performance SLA

Create a Performance SLA in FortiManager that can be used to monitor the SD-WAN performance in FortiGate devices.

If all links meet the SLA criteria, the FortiGate uses the first link, even if that link isn’t the best quality. If at any time, the link in use doesn’t meet the SLA criteria, and the next link in the configuration meets the SLA criteria, the FortiGate changes to that link. If the next link doesn’t meet the SLA criteria, the FortiGate uses the next link in the configuration if it meets the SLA criteria, and so on.

**To create a new performance SLA:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *SD-WAN Manager > Rules .* **3.** Double-click an SD-WAN template to open it for editing, or click *Create New* in the toolbar. The SD-WAN template opens.

<!-- page 714 -->

**4.** In the *Performance SLA* toolbar, click *Create New*. The *Create Performance SLA* dialog-box opens

**5.** Enter the following information, and click *OK* to create the performance SLA:

| **Name** | Enter the name of the performance SLA. |
|---|---|
| **IP Version** | Select *IPv4* or *IPv6*. |
| **Probe Mode** | Set the mode that determines how to detect the server: • *Active*: the probes are sent actively (default). • *Agent Based*: traffic health is measured using FortiMonitor. FortiMonitor mimics a real user, and the probes return accurate application level performance statistics. • *Passive*: the traffic measures health without probes. • *Prefer-passive*: the probes are sent in case of no new traffic. • *Remote*: the link health is obtained from remote peers. |
| **Enable Probe Packets** | Set *Enable probe packets* to enable or disable sending probe packets. |
| **Protocol** | Select the detection method for the profile check: • Ping • TCP ECHO |
|  | • UDP ECHO • HTTP • TWAMP • DNS • TCP Connect • FTP |
| **Server** | Click *Add* (+), and type the IP address of the health-check server. |
| **Participants** | Select available interface members or select *All SD-WAN Members*. The interfaces must already be added to the template. |
| **Embedded Measure Health** | Enable/disable embedding SLA information in ICMP probes (default = disable). |
| **Redistribute SLA ID** | Set the SLA entry (ID) that will be applied to the IKE routes (0 - 31, default = 0). |
| **Installation Target** | Click the box to specify installation targets for the performance SLA. |
| **SLA Targets** | Click *Add Target* to add a new SLA. Enable and enter the *Latency* *Threshold* (in milliseconds), *Jitter Threshold* (in milliseconds), *Packet* *Loss Threshold* (in percent), *Priority IN-SLA*, and *Priority OUT-SLA*, then click *OK* to create the SLA. SLAs can also be edited and deleted as required. |
| **Link Status** |  |

| **Interval** | Status check interval, or the time between attempting to connect to the server, in seconds (1 - 3600, default = 1). |
|---|---|
| **Failure Before** **Inactive** | Specify the number of failures before the link becomes inactive (1 - 10, default = 5). |
| **Restore Link After** | Specify the number of successful responses received before server is considered recovered (1 - 10, default = 5). |

| **Action When Inactive** | Specify what happens with the WAN link becomes inactive. |
|---|---|

| **Update Static** **Route** | Select to update the static route when the WAN link becomes inactive. |
|---|---|
| **Cascade** **Interfaces** | Select to cascade interfaces when the WAN link becomes inactive. |

| **Advanced Options** | Expand to display the advanced options. Hover the mouse over each advanced option to view a description of the option. Set the options as desired. |
|---|---|

<!-- page 715 -->

## Neighbors

You can create SD-WAN rules that include Border Gateway Protocol (BGP) neighbors.

<!-- page 716 -->

You must create BGP neighbors for FortiGate devices before you can add them to SD-WAN templates.

**To configure BGP neighbors for SD-WAN templates:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *SD-WAN Manager > Rules .* **3.** Double-click an SD-WAN template to open it for editing, or click *Create New* in the toolbar. The SD-WAN template opens. **4.** In the *Neighbor* toolbar, click *Create New*. The *Create New SD-WAN Neighbor* pane opens:

**5.** Configure the following:

| **IP** | Type the IP address for the BGP neighbor. |
|---|---|
| **Interface Member** | Click the box, and select interface members. Multiple interface members can be selected for a neighbor. This allows the SD-WAN neighbor feature to support topologies where there are multiple SD-WAN overlays and/or underlays to a neighbor. When multiple interface members are selected, route failover will only occur if both tunnels to a neighbor are down. |
| **Performance SLA** | Click the list, and select the performance SLA. |
| **Role** | Select *Standalone*, *Primary*, or *Secondary*. |
| **Installation Target** | Choose installation targets. |
| **Advanced Options** | Expand to display the advanced options. |

**6.** Click *OK*.

## Duplication

You can configure packet duplication for the SD-WAN network.

<!-- page 717 -->

**To configure packet duplication:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *SD-WAN Manager > Rules .* The SD-WAN templates are displayed in the content pane. **3.** Double-click an SD-WAN template to open it for editing, or click *Create New* in the toolbar. The SD-WAN template opens. **4.** In the *Duplication* toolbar, click *Create New*. The *Create New SD-WAN Duplication* dialog box opens.

**5.** Enter the options, then click *OK*:

## Assign SD-WAN templates to devices and device groups

You can assign SD-WAN templates to FortiGate devices. The network parameters specified in the SD-WAN template are used to measure the performance of the WAN link on the FortiGate device.

**To assign an SD-WAN template to a FortiGate device or device group:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *SD-WAN Manager > Rules .* The SD-WAN templates are displayed in the content pane. **3.** Select a template, and click *Assign to Device/Group*. The *Assign to Device/Group* dialog opens.

<!-- page 718 -->

**4.** In the *Available Entries* list, select a *FortiGate*, and click *>* to move the FortiGate to the *Selected Entries* list. **5.** Click *OK*.

**To edit an assigned device:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *SD-WAN Manager > Rules .* The SD-WAN templates are displayed in the content pane. **3.** Select the template with the assigned device, and click *Assign to Device/Groups* in the toolbar, or right-click the device and select *Assign to Device/Groups*. The *Assign to Device/Groups* page opens. **4.** Edit the assigned devices or device groups, and click *OK* to apply your changes.

## Migrate an SD-WAN Orchestrator configuration into SD-WAN templates

This topic includes an example of migrating your SD-WAN Orchestrator configuration into SD-WAN templates. As a part of this migration, the FortiManager and managed FortiGate devices are all upgraded to version 7.0 or later.

The SD-WAN network used in this example is based on the solution described in the *Planning your network* topic included in the FortiManager 6.4 SD-WAN Orchestrator Administration Guide.

- The ADOM is on version 6.4 ADOM.

- The FortiGate devices are on version 6.4.

- There are two regions, and each region has one hub and two branches. In the example used in this topic, region one includes hub1, branch11, and branch12, and region two includes hub2, branch21, and branch 22.

<!-- page 719 -->

**To migrate the SD-WAN Orchestrator configuration into SD-WAN templates:**

**1.** Upgrade the FortiManager to the latest 7.0 version. This example uses FortiManager 7.0.10. For more information, see the FortiManager 7.0.10 Upgrade Guide. **2.** Using FortiManager *Firmware Templates*, upgrade FortiGate devices to the latest 7.0 version. This example uses FortiOS 7.0.13. For more information, see Firmware templates on page 394. **a.** Go to *Device Manager > Firmware Templates*, and click *Create new*. **b.** Assign the firmware template to the device/group that contains the FortiGate devices.

**c.** Proceed with the upgrade.

<!-- page 720 -->

**3.** Upgrade the ADOM to version 7.0. For more information, seeUpgrading an ADOM on page 1215. **a.** Go to *System Settings > All ADOMs*. **b.** Select the ADOM and click *More > Upgrade*.

**c.** Click *OK*.

**4.** Go to *Device Manager > Provisioning Templates > SD-WAN Templates*, and import the SD-WAN configuration from hub devices (e.g. hub1 and hub2). When comparing the SD-WAN templates imported from hub1 and hub2, there are a number of differences. As a result of these differences, and the templates cannot be combined into a singular template for hubs. An example of the differences between imported templates include:

- In *Interface Members > Underlay*, there are different gateways.

- In *Performance SLA*, there are different names and health-check servers.

- In *SD-WAN Rules*, there is a different *Destination*, *Criteria*, and *Member* order which is not supported by meta variables.

<!-- page 721 -->

**Example Comparison of Imported HUB templates**

**Example of SD-WAN template imported from hub1:**

**Example of SD-WAN template imported from hub2:**

<!-- page 722 -->

**Example Comparison of Imported HUB templates**

**5.** Assign the imported hub1 SD-WAN template to the hub1 device, and the imported hub2 SD-WAN template to the hub 2 device. **6.** Go to *Device Manager > Provisioning Templates > SD-WAN Templates*, and import the SD-WAN templates from branch devices (e.g. branch11, branch12, branch21, and branch22). When comparing the SD-WAN templates imported from branch devices, there are a number of differences. An example of the differences between imported templates include:

- In *Interface Members > overlay_edge2hub*, there are different interface members.

- In *Performance SLA*, there are different names and health-check servers.

- In *SD-WAN Rules*, there is a different *Criteria* and *Member* order which is not supported by meta variables.

**Example Comparison of Imported Branch Templates**

**Example of SD-WAN template imported from branch11:**

<!-- page 723 -->

**Example Comparison of Imported Branch Templates**

**Example of SD-WAN template imported from branch12:**

<!-- page 724 -->

**Example Comparison of Imported Branch Templates**

**Example of SD-WAN template imported from branch21:**

<!-- page 725 -->

**Example Comparison of Imported Branch Templates**

**Example of SD-WAN template imported from branch22:**

<!-- page 726 -->

**Example Comparison of Imported Branch Templates**

**7.** Assign the imported branch SD-WAN template to each branch device from which it was imported. For example:

- Assign the template imported from branch11 to the branch11 device.

- Assign the template imported from branch12 to the branch12 device.

- Assign the template imported from branch21 to the branch21 device.

- Assign the template imported from branch22 to the branch22 device. **8.** (Optional) Continue to upgrade FortiManager to the latest available versions following the recommended upgrade path. For example, upgrade to FortiManager 7.2.4 and then to 7.4.2. See the FortiManager documentation for more information on upgrade paths and the latest available versions.
