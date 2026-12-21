---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "SD-WAN Manager"
title: "SD-WAN overlay orchestration"
pages: [678, 705]
---

# SD-WAN overlay orchestration

<!-- page 678 -->

Most SD-WAN deployments require complex overlay configurations for datacenter or cloud connectivity. The SD-WAN overlay template includes a wizard to automate and simplify the process using Fortinet's recommended IPsec and BGP templates.

Note that the overlay template does not provide any SD-WAN intelligence. Please configure an SD-WAN template to complete the SD-WAN configuration. The overlay template also assumes connectivity between the HUB and branch in order to build the overlay tunnels. This can be accomplished in a variety of ways, such as static routes, dynamic routing protocol (BGP) or through a DHCP provided static route.

When the SD-WAN overlay template has been configured, it generates the necessary IPsec, BGP and CLI provisioning templates that are required for the creation of your SD-WAN overlays. These provisioning templates are automatically assigned to the SD-WAN branch and hub devices identified in the template's wizard. Provisioning templates created by the SD-WAN overlay template are also automatically organized into template groups for each hub and branch configuration. See Template groups on page 319.

To deploy the SD-WAN overlays in your environment, you can install the branch and hub provisioning templates to your devices using the FortiManager Device Manager. See Using the SD-WAN overlay template on page 680.

By default, the `branch_id` metadata variable is created by the template and each SD-WAN branch device must be configured with a unique branch ID value. When *Automatic Branch ID Assignment* setting is enabled in the wizard, the branch ID is automatically applied to devices in the branch device group. See Automatic Branch ID Assignment on page 684.

Additional meta variables can be created for use in the template's text fields to further improve deployment scalability. See ADOM-level metadata variables on page 617.

<!-- page 679 -->

You can configure a new SD-WAN Overlay Template by going to *SD-WAN Manager > Overlay Orchestration*.

The following options are available:

| **Create New** | Create a new SD-WAN overlay template. |
|---|---|
| **Edit** | Edit a template. Right-click a template, and select *Edit*. |
| **Delete** | Delete a template. Right-click a template, and select *Delete*. |
| **AI Assistant** | Use the AI assistant to help configure the SD-WAN overlay. See FortiAI on page 975 and SD-WAN overlay configuration using FortiAI - Example on page 1010 |
| **More** | View additional options, including the option to clone a template. |
| **Column Settings** | Configure which columns are displayed in the SD-WAN overlay template table. |

## Template prerequisites and network planning

Before creating the SD-WAN overlay template, the following prerequisites and network planning steps should be completed:

**Prerequisites**

- Import the FortiGate devices that will make up the hub and branch devices into FortiManager. See Add devices on page 100.

- Configure the ISP links and other interfaces on your imported devices.

- Create one or more device groups for your branch devices. See Device groups on page 166

**Network planning**

- Allocate the overlay network address space. By default, the template uses `10.10.0.0/16`.

- Allocate the loopback IP address space. By default, the template uses `172.16.0.0/16`.

- Select an AS number for BGP for the new SD-WAN overlay region. By default, the template uses `65000`.

<!-- page 680 -->

For more information, see SD-WAN overlay template IP network design on page 700

Note that the overlay template does not provide any SD-WAN intelligence. Please configure an SD-WAN template to complete the SD-WAN configuration. The overlay template also assumes connectivity between the HUB and branch in order to build the overlay tunnels. This can be accomplished in a variety of ways, such as static routes, dynamic routing protocol (BGP) or through a DHCP provided static route.

## Using the SD-WAN overlay template

**To use the SD-WAN overlay template:**

**1.** Pre-configure your network and SD-WAN devices. See Template prerequisites and network planning on page 679. **2.** Create an SD-WAN overlay template. See Configuring an SD-WAN overlay template on page 680. **3.** Assign metadata variables to devices.

- The `branch_id` variable is automatically created by the template, and each branch device must be assigned a unique value. When *Automatic Branch ID Assignment* setting is enabled in the wizard, the branch ID is automatically applied to devices in the branch device group. See Automatic Branch ID Assignment on page 684.

- Additional custom metadata variables can be used if required. See ADOM-level metadata variables on page 617. **4.** Configure the SD-WAN rules to include the newly created overlays by creating or editing an SD-WAN template. See SD-WAN rules on page 711 and SD-WAN rules on page 705. **5.** Create the Policy Package for your branch and hub devices. See Managing policy packages on page 427. **6.** Install the changes to SD-WAN devices using the Install Wizard. See Install wizard on page 199 **7.** (Optional) Edit the SD-WAN overlay template. See Editing the SD-WAN overlay template on page 690. **8.** (Optional) Add new branch devices. See Onboarding new branch devices on page 690.

## Configuring an SD-WAN overlay template

The SD-WAN overlay template wizard guides you through deployment of SD-WAN overlays in your network. After the configuration of the template is finished, multiple provisioning templates are generated for use in your SD-WAN environment.

By default, the SD-WAN Overlay Template wizard is configured to enable the following recommended settings in the wizard:

- **BGP on Loopback**: Establish BGP peering sessions using the loopback interface of a router instead of a physical interface IP.

- **Dynamic BGP**: Allows SD-WAN devices to automatically exchange routing information and adapt to network changes in real time.

- **ADVPN 2.0**: ADVPN 2.0 incorporates intelligence into the spokes to ensure shortcut tunnels are established using underlays available on both spokes and chosen based on matching certain link health criteria.

<!-- page 681 -->

These settings are recommended for achieving optimal performance and security in your SD-WAN deployment but can be disabled or changed as required.

Fields that support metadata variables are identified with the following magnifying glass icon . See ADOM-level metadata variables on page 617.

See ADOM-level metadata variables on page 617.

The SD-WAN overlay template wizard can be run again to re-generate the provisioning templates later if required. See Editing the SD-WAN overlay template on page 690.

**To create an SD-WAN overlay template:**

**1.** Go to *SD-WAN Manager > Overlay Orchestration*. **2.** Click *Create New*. The Create New SD-WAN Overlay Template wizard opens. **3.** For the *Region Settings (1/6)*, configure the following settings and click *Next*.

| **Name** | Enter a name for the SD-WAN overlay template. |
|---|---|
| **Description** | Optionally, enter a description. |
| **Select New Topology** | Select a topology type based on your environment. Topologies include the following: • Single HUB • Dual HUB (Primary/Secondary) • Dual HUB (Primary/Primary) • Multi HUB |

<!-- page 682 -->

> The options presented in the wizard change based on the topology selected. Primary/Secondary and Primary/Primary are the same configuration, with the difference being that in a Primary/Secondary deployment, the Secondary hub is given a higher cost than the Primary. This cost is controlled by the SDWAN rule.

> Primary/Secondary and Primary/Primary are the same configuration, with the difference being that in a Primary/Secondary deployment, the Secondary hub is given a higher cost than the Primary. This cost is controlled by the SDWAN rule.

| **Overlay Authentication** **Method** | Select *Pre-shared Key* (default) or *Signature* as the overlay authentication method. When choosing *Signature* based authentication, you must specify a certificate. You can use a dynamic local certificate or metadata variable to specify the certificate name. See ADOM-level metadata variables on page 617. |
|---|---|
| **Advanced** | Expand to view additional configurable settings. These fields are preconfigured with settings that will work in many situations, but you may need to adjust these to match your own networking environment. They should match the addresses you identified when considering the SD-WAN overlay template prerequisites. SeeTemplate prerequisites and network planning on page 679 . |

| **Loopback** **IP Address** | Optionally, you can configure the loopback IP address. By default, this setting is set to `172.16.0.0/255.255.0.0`. |
|---|---|
| **Overlay** **Network** | Optionally, you can configure the overlay network. This setting is not available when *BGP on Loopback* is enabled. By default, this setting is set to `10.10.0.0/255.255.0.0`. |
| **BGP-** **AS Number** | Optionally, you can configure the BGP AS number. By default, this setting is set to `65000`. |
| **BGP on** **Loopback** | Optionally, you can enable this setting to configure BGP on loopback where SD-WAN devices peer with each other using a loopback address instead of a BGP peer per overlay tunnel. With BGP on loopback, there is only ever one BGP peer from the SD- WAN device to the HUB, regardless of how many overlays exist. This setting greatly reduces the number of routes advertised throughout the network. |
| **Dynamic BGP** | Optionally, you can enable dynamic BGP. Dynamic BGP allows ADVPN spokes to dynamically form a BGP session, removing the requirement to implement route reflection. When enabled, an additional option to enable or disable *Route Reflection* is available. |
| **Auto-Discovery** **VPN** | Choose the Auto Discovery VPN (ADVPN) settings from one of the following: |

<!-- page 683 -->

> **Disabled** ADVPN is disabled. **Legacy** Use the legacy ADVPN. **ADVPN 2.0** Use ADVPN 2.0. ADVPN 2.0 incorporates intelligence into the spokes to ensure shortcut tunnels are established using underlays available on both spokes and chosen based on matching certain link health criteria. See the FortiGate Administration Guide for more information on ADVPN 2.0.

| **Disabled** | ADVPN is disabled. |
|---|---|
| **Legacy** | Use the legacy ADVPN. |
| **ADVPN 2.0** | Use ADVPN 2.0. ADVPN 2.0 incorporates intelligence into the spokes to ensure shortcut tunnels are established using underlays available on both spokes and chosen based on matching certain link health criteria. See the FortiGate Administration Guide for more information on ADVPN 2.0. |

| **Segmentation** **Over Single** **Overlay** | Optionally, you can toggle this setting ON to enable traffic segmentation over a single overlay using BGP routing, virtual routing and forwarding (VRF), and VPNv4. When this option is selected, all VPN tunnels are configured with `vpn-id-ipip` encapsulation and the template generates a BGP configuration specific for VPNv4, VFRs, and PE/CE. |
|---|---|

**4.** For the *Role Assignment (2/6)*, configure the following settings and click *Next*.

| **Topology** | Optionally, you can change the topology type that you selected on the previous screen. **Single HUB** One standalone hub. **Dual HUB** **(Primary** **& Secondary)** One primary and one secondary hub. |
|---|---|

| **Single HUB** | One standalone hub. |
|---|---|
| **Dual HUB** **(Primary** **& Secondary)** | One primary and one secondary hub. |

<!-- page 684 -->

> **Dual HUB** **(Primary** **& Primary)** Two primary hubs. **Multiple HUBs** Multi-hub deployment which supports 3 or 4 hubs.

| **Dual HUB** **(Primary** **& Primary)** | Two primary hubs. |
|---|---|
| **Multiple HUBs** | Multi-hub deployment which supports 3 or 4 hubs. |

| **HUB Number** | When the *Multiple HUBs* topology is selected, you must choose the number of hubs to include in the configuration (3 or 4). |
|---|---|
| **HUB** | Select the SD-WAN hub devices or VDOMs. The number of hubs required depend on the topology selected. Hub devices/VDOMs must be added to FortiManager before creating the SD-WAN overlay template. When the *Multiple HUBs* topology is selected, you must also specify the *Cost* for each hub. The *Cost* applied to each hub is used for the SD- WAN interface cost. The *Cost* field supports metadata variables. |
| **Branch** |  |

| **Device Group** **Assignment** | Select the device group containing your SD-WAN branch devices. Devices included in this device group are configured as SD-WAN branch devices as a part of this template. Additional devices can be added to the selected device group later to receive the SD-WAN branch configuration when performing an installation on that device. This simplifies the onboarding of new branch devices. See Onboarding new branch devices on page 690. You can configure additional device groups by clicking the add (+) icon. Adding additional device groups can allow you to group devices based on WAN link types and numbers. |
|---|---|
| **Automatic** **Branch** **ID Assignment** | Enable to automatically assign a branch ID to each device in the branch device group. This will also apply to devices added to the branch device group in the future, as well as those added to the device group using a zero-touch provisioning device blueprint. Branch ID values are between one and the maximum number allowed by the subnet. For example, the default `10.10.0.0/255.255.0.0` overlay network uses the /19 subnet when your setup includes 5 - 8 overlays. The maximum allowed branch IDs in this range is 8190 based on the maximum number of number of usable IPs/FortiGates supported per overlay. See SD-WAN overlay template IP network design on page 700. When this setting is not enabled, you must manually configure the branch ID for each branch device. |

**5.** For the *Network Configuration (3/6)*, configure the following settings and click *Next*.

<!-- page 685 -->

| **HUB** | Configure the network settings for each hub in your configuration. The number and types of hubs present depend on the topology you selected. |
|---|---|

| **Underlay** | Type the interfaces for each WAN underlay. You can add additional WAN underlays by clicking the add icon. For each WAN underlay, you can optionally enable the following settings: **Private Link** No overlays will be created on private links. **Override IP** Override the IP address for the WAN underlay with the provided IP address. This option is not available when *Private Link* is enabled. |
|---|---|

| **Private Link** | No overlays will be created on private links. |
|---|---|
| **Override IP** | Override the IP address for the WAN underlay with the provided IP address. This option is not available when *Private Link* is enabled. |

| **Network** **Advertisement** | Configure network advertisement for the hub. Network advertisement can be set to one of the following: **Connected** Type the network interface to advertise. Additional interfaces can be added by clicking the add icon. |
|---|---|

| **Connected** | Type the network interface to advertise. Additional interfaces can be added by clicking the add icon. |
|---|---|
> **Static** Type the network prefix to advertise. Additional network prefixes can be added by clicking the add icon.
| **Static** | Type the network prefix to advertise. Additional network prefixes can be added by clicking the add icon. |
|---|---|

| **Advanced** | Expand to view advanced settings, including configuration of SD- WAN Neighbors, Neighbor Groups, and VRF. Click *Neighbors > Create New* to add a new SD-WAN neighbor for the hub. |
|---|---|

| **Branch Route Maps** | Optionally, move the toggle to the ON position to enable branch maps, and then select the corresponding route map. You can create a new route map by clicking the add icon, or select one of the default route maps. See also Using preconfigured route maps for self-healing with BGP on page 689. |
|---|---|

| **Branch** |  | Configure the network settings for the branch devices in your configuration. If multiple device groups have been added to the template then you must specify the following for each device group. |
|---|---|---|
|  | **WAN Underlay** | Type the interfaces for the SD-WAN branch WAN underlay. You can add additional WAN underlays by clicking the add icon. For each WAN underlay, you can optionally enable the following settings: **Private Link** No overlays will be created on private links. **Cost** Provide a cost for the underlay. The default value is 0. **Transport** **Group** Configure the transport group value. This field is only displayed when ADVPN 2.0 is selected in *Region Settings*. (The default is 0, or 1 when Private Link is selected). |

| **Private Link** | No overlays will be created on private links. |
|---|---|
| **Cost** | Provide a cost for the underlay. The default value is 0. |
| **Transport** **Group** | Configure the transport group value. This field is only displayed when ADVPN 2.0 is selected in *Region Settings*. (The default is 0, or 1 when Private Link is selected). |

| **Network** **Advertisement** | Configure network advertisement for the branch. Network advertisement can be set to one of the following: **Connected** Type the network interface to advertise. Additional interfaces can be added by clicking the add icon **Static** Type the network prefix to advertise. Additional network prefixes can be added by clicking the add icon. |
|---|---|

| **Connected** | Type the network interface to advertise. Additional interfaces can be added by clicking the add icon |
|---|---|
| **Static** | Type the network prefix to advertise. Additional network prefixes can be added by clicking the add icon. |

| **Advanced** | Expand to view advanced settings, including configuration of route maps for hub overlays. You can apply the route map settings to all hub overlays or specify them individually. See also Using preconfigured route maps for self-healing with BGP on page 689. |
|---|---|

<!-- page 686 -->

<!-- page 687 -->

**6.** For *Configure QoS Speed Test (4/6)*, you can optionally *Enable QoS Speed Test* to configure QoS speed test settings for overlay interfaces, and click *Next*. When this setting is enabled, you can configure the following information for each overlay. After the SD-WAN Overlay Template has been successfully created, the speed test configuration is generated as CLI templates and added to the SD-WAN overlay template's generated template groups. QoS speed tests can be run according to the set schedule or on-demand. For more information, see QoS speed tests and traffic shaping for SD-WAN on page 674.

| **Speed Test Schedule** | Select an existing speed test schedule from the dropdown list, or click the *Create New* option to create a new schedule. Once installed, the speed test is run on the FortiGate automatically according to the schedule. You can also trigger an on-demand speed test through the SD-WAN Monitor on page 660. When the speed test is run, it measures the available bandwidth between the hub and spoke. This allows the FortiGate to allocate a percentage of the actual bandwidth available to be prioritized for certain classes of traffic using a shaping profile. With QoS speed tests, the spoke device operates as the speed test server. This differs from FortiGuard based speed- test service which runs its speed test against the FortiGuard servers. |
|---|---|

> With QoS speed tests, the spoke device operates as the speed test server. This differs from FortiGuard based speed- test service which runs its speed test against the FortiGuard servers.

| **Shaping Profile** | Select an existing shaping profile from the dropdown list, or click the *Create New* option to create a new shaping profile. Administrators can apply traffic shaping rules to the overlay interface to prioritize certain classes of traffic (for example, web browsing) or reserve/limit bandwidth based on specific traffic types as a percentage of the total available bandwidth. |
|---|---|
> The shaping profile uses the information from the QoS speed test to measure the available bandwidth. For more information on creating shaping profiles, see Shaping profiles on page 629.

<!-- page 688 -->

**7.** For *SD-WAN Template Options (5/6)*, configure the following settings and click *Next*.

| **Add Overlay Objects to Branch SD-** **WAN Template** | Toggle this setting ON to automatically add the overlay objects configured by this template to a new or existing branch SD- WAN template. Select an existing SD-WAN template or click the add icon to create a new SD-WAN template. See SD-WAN rules on page 705. |
|---|---|

| **Add Overlay Interfaces** **and Zones** | You can toggle this setting ON to add overlay interfaces and zones. |
|---|---|
| **Add Healthcheck Servers** **for Each HUB as** **Performance SLA** | You can toggle this setting ON to add health check servers for each hub as performance SLAs. |

| **Add Overlay Objects to Hub SD-** **WAN Template** | Toggle this setting ON to automatically add the overlay objects configured by this template to a new or existing HUB SD- WAN template. Select an existing SD-WAN template or click the add icon to create a new SD-WAN template. See SD-WAN rules on page 705. |
|---|---|
| **Normalize Interfaces** | Enable this setting to automatically normalize the SD- WAN zones created by the template. The template creates the following normalized interfaces: • HUB-Lo with the following per-device mapping: |

<!-- page 689 -->

> • HUB1-Lo for HUB1. • HUB2-Lo for HUB2 (dual-HUB topology). • HUB1 SD-WAN zone mapped per-platform to HUB1. • HUB2 SD-WAN zone mapped per-platform to HUB2 (dual- HUB topology). • Normalized interfaces for VPN IPsec tunnel templates created by the wizard are added to the normalized interface list as VPN1/VPN2.

| **Add Health Check** **Firewall Policy to** **HUB/Branch Policy** **Package** | Enable this setting to automatically create health check firewall policies and policy blocks for HUBs and branches. When enabled, you must select a new or existing policy package. Based on the selection, firewall policies and policy blocks are created to allow SLA health checks to each device loopback. |
|---|---|

| **Add Default Route to SD-** **WAN Zones in Static Route** **Template** | Static Route Templates are integrated with the SD-WAN Overlay Template to deliver routing configuration to each Branch location. You can choose a new or previously configured Static Route Template. |
|---|---|

**8.** The *Summary (6/6)* window displays a summary of the SD-WAN overlay configurations that will be created by this template. When you click *Finish*, multiple provisioning templates are created based on the information you provided. The templates are automatically assigned to the devices specified by the wizard.

**9.** Once complete, you can continue to deploy the SD-WAN provisioning templates in your environment. See Using the SD-WAN overlay template on page 680.

### Using preconfigured route maps for self-healing with BGP

Preconfigured route maps are available for selection in the SD-WAN overlay template to take advantage of SD-WAN self-healing using BGP.

FortiManager includes the following preconfigured route maps:

<!-- page 690 -->

- **Hubs**: *RM-VPN-Priority*.

- **Branches**: *Priority_1*, *Priority_2*, *Priority_3*, *Priority_4*, and *Priority_999* (used as a catch all).

Hubs are automatically configured with five communities, with a corresponding route map matched to each community. Each route map will advertise a given community based on the SD-WAN overlay template AS. Based on the advertised community from the branch, the priority value will determine the preferred routing. For example, the *priority_1* route is preferred over *priority_2*.

## Editing the SD-WAN overlay template

When editing an existing SD-WAN overlay template, the provisioning templates that were generated by the SD-WAN overlay template previously are updated. These updated provisioning templates can then be reinstalled to applicable SD-WAN branch and hub devices.

You can also directly edit the provisioning templates generated by the SD-WAN overlay template (for example, BGP and IPsec templates), but further edits to the SD-WAN overlay template may overwrite those changes. For example, you can change the Local AS setting in the BGP hub template, but when the SD-WAN overlay template is run again, the field is updated with the value specified by the SD-WAN overlay template. Fields not included by the SD-WAN overlay template, such as descriptions, are not affected.

**To edit an SD-WAN overlay template:**

**1.** Go to *SD-WAN Manager > Overlay Orchestration*. **2.** Select a template from the list, and click *Edit* in the toolbar. **3.** Edit the template details by following the wizard, and click *Finish* to save your changes. Previously generated provisioning templates are updated to match the newly configured settings, and can be installed to devices.

## Onboarding new branch devices

The SD-WAN overlay template uses one or more device groups to determine which devices receive the SD-WAN provisioning templates.

When a new device is added to a device group specified in the SD-WAN overlay template, the SD-WAN provisioning templates are automatically assigned to the device, and you can install the changes using the Install Wizard.

Branch onboarding can be further simplified with the use of device blueprints and metadata variables:

- Device blueprints can be used when adding model devices to FortiManager to simplify configuration of device settings, including device groups, configuring pre-run templates, policy packages, provisioning templates, and more. See Using device blueprints for model devices on page 120.

- Metadata variables can be used as variables in provisioning templates. The `branch_id` variable is automatically created by the template and each branch device must be assigned a unique value. A branch ID value can be automatically assigned to devices in the SD-WAN branch device group when the *Automatic* *Branch ID Assignment* setting is enabled in the SD-WAN overlay template wizard. See ADOM-level metadata variables on page 617.

<!-- page 691 -->

When onboarding multiple new branch devices, you can import devices from a CSV file using device blueprints. Metadata fields including the `branch_id` variable can be specified directly in the CSV file. See Import model devices from a CSV file on page 122.

**To onboard new branch devices:**

**1.** Add the new FortiGate model device to FortiManager using the Device Manager. Optionally, you can configure a device blueprint to simplify device onboarding. See Using device blueprints for model devices on page 120. **2.** Assign the FortiGate device to the template's branch device group. The branch provisioning templates are automatically assigned to the device. **3.** Specify the metadata variables used by the SD-WAN overlay template. By default, the `branch_id` metadata variable must be specified. When *Automatic Branch ID Assignment* setting is enabled in the wizard, the branch ID is automatically applied to devices in the branch device group. See Automatic Branch ID Assignment on page 684. **4.** Assign policy package for the branch device, and then install the changes using the Install Wizard. See Install wizard on page 199.

## Objects and templates created by the SD-WAN overlay template

The SD-WAN overlay wizard automatically creates templates and objects required for deployment of SD-WAN in your environment. Generated templates and objects are assigned to the hub(s) specified by the template, and branch devices are identified by membership in the specified device group. See Configuring an SD-WAN overlay template on page 680.

The following template and objects are created by the SD-WAN overlay template wizard:

- IPsec templates

- BGP templates

- SD-WAN template configuration

- CLI templates

- Templates groups

- Metadata variables

Additional objects may be generated depending on the options that are selected when using the SD-WAN overlay template.

The SD-WAN overlay template wizard also configures the SD-WAN overlay network. The default overlay network used by the wizard is 10.10.0.0, but this can be configured for your environment. The number of subnets created from the overlay network depends on the number of overlays and hubs that are configured.

Below details the various templates and associated components that are defined in single, dual, and multi-hub deployment scenarios. These templates are generated with two WAN underlays per HUB and branch device group.

- Single-hub deployments on page 692

- Dual-hub deployments on page 694

- Multi-hub deployments on page 696

<!-- page 692 -->

### Single-hub deployments

| **Category** | **Templates and Objects** |
|---|---|
| **IPsec Templates** | The following IPsec templates are created for configuration of IPsec in your SD- WAN environment: • **BRANCH_IPsec**: The IPsec template for IPsec tunnels for branch devices. This template includes the following IPsec tunnels to allow connection from branch devices to the hubs through VPN1 and VPN2: *HUB1-VPN1* and *HUB1-VPN2*. • **HUB1_IPsec**: The IPsec template created for the hub. This template includes the IPsec tunnels *VPN1* and *VPN2* to allow secure communication from the hub to branch devices. |
| **BGP Templates** | The following BGP templates are created for configuration of BGP in your SD-WAN environment: • **BRANCH_BGP**:The BGP template generated for your SD-WAN branch devices. This template uses the *branch_id* metadata variable to configure the Router ID for each branch device. • **HUB1_BGP**: The BGP template created for the hub. |
| **SD-** **WAN Template** **configurations** | The following SD-WAN zones/members and health check servers are configured for the SD-WAN template specified in the wizard. **HUB SD-WAN template** • SD-WAN Zone/Interface Member: **ID** **Interface** OVERLAYS VPN 1, VPN2 |

| **ID** | **Interface** |
|---|---|
| OVERLAYS | VPN 1, VPN2 |
| **Category** | **Templates and Objects** |
|  | **Branch SD-WAN template** • SD-WAN Zone/Interface Member: **ID** **Interface** WAN1 port1 WAN2 port2 HUB1 HUB1-VPN1 • Performance SLA: HUB_HC These settings are only applied when the *Add Overlay Objects to SD-* *WAN Template* option is enabled in the wizard. |

| **ID** | **Interface** |
|---|---|
| WAN1 | port1 |
| WAN2 | port2 |
| HUB1 | HUB1-VPN1 |

> These settings are only applied when the *Add Overlay Objects to SD-* *WAN Template* option is enabled in the wizard.

| **CLI Templates** | The following CLI templates are created to configure the device interfaces and BGP router ID. • **BRANCH_CLI/BRANCH_CLI2**: Configure the loopback interface and BGP router id for branch devices. These template uses metadata variables to configure unique values for each branch device. These templates are added to the *BRANCH_* *CLIGRP* template group. • **HUB1_CLI1**: Configure the loopback interfaces on the hub device. Allow speed test access if QoS speed testing is enabled. • **HUB1_CLI2**: Sets the location ID in the form of an IPv4 address, and configures automated SD-WAN QoS performance testing over VPN tunnels if enabled. |
|---|---|
| **Template Groups** | A template group is created for hub and branch devices. These template groups include the provisioning templates created by the SD-WAN overlay template wizard for that device. • **HUB1**: Includes CLI templates for the hub 1 device. • **BRANCH**: Includes CLI templates for branch devices. The template is automatically applied to all devices included in the branch device group selected in the wizard. For information about onboarding new branch devices using template groups, see Onboarding new branch devices on page 690 |
| **Metadata** **Variables** | ADOM-level metadata variables are used as variables in scripts and templates. • **branch_id**: The `branch_id` variable is automatically created by the template. Each branch device must be assigned a unique value. The *branch_id* metadata variable is used in branch provisioning templates to configure certain settings, such as the BGP router ID. When *Automatic Branch ID Assignment* setting is enabled in the wizard, the branch ID is automatically applied to devices in the branch device group. See Automatic Branch ID Assignment on page 684. |
| **Normalized** **Interfaces** | When normalized interfaces is enabled in the template, the following normalized interfaces are created: |
| **Category** | **Templates and Objects** |
|  | • HUB1-Lo with the following per-device mapping: HUB1-Lo for HUB1. • HUB1 SD-WAN zone mapped per-platform to HUB1. • Normalized interfaces for VPN IPsec tunnel templates created by the wizard are added to the normalized interface list as VPN1/VPN2. |

<!-- page 693 -->

<!-- page 694 -->

### Dual-hub deployments

| **Category** | **Templates and Objects** |
|---|---|
| **IPsec Templates** | The following IPsec templates are created for configuration of IPsec in your SD- WAN environment: • **BRANCH_IPsec**: The IPsec template for IPsec tunnels for branch devices. This template includes the following IPsec tunnels to allow connection from branch devices to the hubs through VPN1 and VPN2: *HUB1-VPN1*, *HUB1-* *VPN2*, *HUB2-VPN1*, and *HUB2-VPN2*. • **HUB1_IPsec**: The IPsec template created for hub 1. This template includes the IPsec tunnels *VPN1* and *VPN2* to allow secure communication from hub 1 to branch devices. • **HUB2_IPsec**: The IPsec template created for hub 2. This template includes the IPsec tunnels *VPN1* and *VPN2* to allow secure communication from hub 2 to branch devices. |
| **Category** | **Templates and Objects** |
| **BGP Templates** | The following BGP templates are created for configuration of BGP in your SD- WAN environment: • **BRANCH_BGP**:The BGP template generated for your SD-WAN branch devices. This template uses the *branch_id* metadata variable to configure the Router ID for each branch device. • **HUB1_BGP**: The BGP template created for hub 1. • **HUB2_BGP**: The BGP template created for hub 2. |
| **SD-WAN Template** **configurations** | The following SD-WAN zones/members and health check servers are configured for the SD-WAN template specified in the wizard. **HUB SD-WAN template** • SD-WAN Zone/Interface Member: **ID** **Interface** OVERLAYS VPN 1, VPN2 • Performance SLA: FROM_EDGE **Branch SD-WAN template** • SD-WAN Zone/Interface Member: **ID** **Interface** WAN1 port1 WAN2 port2 HUB1 HUB1-VPN1 HUB2 HUB2-VPN1 • Performance SLA: HUB_HC These settings are only applied when the *Add Overlay Objects to SD-* *WAN Template* option is enabled in the wizard. |

| **ID** | **Interface** |
|---|---|
| OVERLAYS | VPN 1, VPN2 |

| **ID** | **Interface** |
|---|---|
| WAN1 | port1 |
| WAN2 | port2 |
| HUB1 | HUB1-VPN1 |
| HUB2 | HUB2-VPN1 |

> These settings are only applied when the *Add Overlay Objects to SD-* *WAN Template* option is enabled in the wizard.

| **CLI Templates** | The following CLI templates are created to configure the device interfaces and BGP router ID. • **BRANCH_CLI/BRANCH_CLI2**: Configure the loopback interface and BGP router id for branch devices. These template uses metadata variables to configure unique values for each branch device. These templates are added to the *BRANCH_CLIGRP* template group. • **HUB1_CLI1/HUB2_CLI1**: Configure the loopback interfaces on the hub device. Allow speed test access if QoS speed testing is enabled. |
|---|---|

<!-- page 695 -->

<!-- page 696 -->

| **Category** | **Templates and Objects** |
|---|---|
|  | • **HUB1_CLI2/HUB2_CLI2**: Sets the location ID in the form of an IPv4 address, and configures automated SD-WAN QoS performance testing over VPN tunnels if enabled. |
| **Template Groups** | A template group is created for hub and branch devices. These template groups include the provisioning templates created by the SD-WAN overlay template wizard for that device. • **HUB1_CLIGRP**: Includes CLI templates for the hub 1 device. • **HUB2_CLIGRP**: Includes CLI templates for the hub 2 device. • **BRANCH_CLIGRP**: Includes CLI templates for branch devices. This template is automatically applied to all devices included in the branch device group specified in the wizard. For information about onboarding new branch devices using template groups, see Onboarding new branch devices on page 690 |
| **Metadata Variables** | ADOM-level metadata variables are used as variables in scripts and templates. • **branch_id**: The `branch_id` variable is automatically created by the template. Each branch device must be assigned a unique value. The *branch_id* metadata variable is used in branch provisioning templates to configure certain settings, such as the BGP router ID. When *Automatic Branch* *ID Assignment* setting is enabled in the wizard, the branch ID is automatically applied to devices in the branch device group. See Automatic Branch ID Assignment on page 684. |
| **Normalized Interfaces** | When normalized interfaces is enabled in the template, the following normalized interfaces are created: • HUB-Lo with the following per-device mapping: • HUB1-Lo for HUB1. • HUB2-Lo for HUB2 (dual-HUB topology). • HUB1 SD-WAN zone mapped per-platform to HUB1. • HUB2 SD-WAN zone mapped per-platform to HUB2 (dual-HUB topology). • Normalized interfaces for VPN IPsec tunnel templates created by the wizard are added to the normalized interface list as VPN1/VPN2. |

### Multi-hub deployments

Multi-hub deployments will generate objects based on if you have selected 3 or 4 HUBs. The example below is based on a 4 HUB topology.

<!-- page 697 -->

| **Category** | **Templates and Objects** |
|---|---|
| **IPsec Templates** | The following IPsec templates are created for configuration of IPsec in your SD- WAN environment: • **BRANCH_IPsec**: The IPsec template for IPsec tunnels for branch devices. This template includes the following IPsec tunnels to allow connection from branch devices to the hubs through VPN1 and VPN2: • *HUB1-VPN1* and *HUB1-VPN2* • *HUB2-VPN1* and *HUB2-VPN2* • *HUB3-VPN1* and *HUB3-VPN2* • *HUB4-VPN1* and *HUB4-VPN2* • **HUB1_IPsec**: The IPsec template created for hub 1. This template includes the IPsec tunnels *VPN1* and *VPN2* to allow secure communication from hub 1 to branch devices. • **HUB2_IPsec**: The IPsec template created for hub 2. This template includes the IPsec tunnels *VPN1* and *VPN2* to allow secure communication from hub 2 to branch devices. • **HUB3_IPsec**: The IPsec template created for hub 3. This template includes the IPsec tunnels *VPN1* and *VPN2* to allow secure communication from hub 3 |
| **Category** | **Templates and Objects** |
|  | to branch devices. • **HUB4_IPsec**: The IPsec template created for hub 4. This template includes the IPsec tunnels *VPN1* and *VPN2* to allow secure communication from hub 4 to branch devices. |
| **BGP Templates** | The following BGP templates are created for configuration of BGP in your SD- WAN environment: • **BRANCH_BGP**:The BGP template generated for your SD-WAN branch devices. This template uses the *branch_id* metadata variable to configure the Router ID for each branch device. • **HUB1_BGP**: The BGP template created for hub 1. • **HUB2_BGP**: The BGP template created for hub 2. • **HUB3_BGP**: The BGP template created for hub 3. • **HUB4_BGP**: The BGP template created for hub 4. |
| **SD-WAN Template** **configurations** | The following SD-WAN zones/members and health check servers are configured for the SD-WAN template specified in the wizard. **HUB SD-WAN template** • SD-WAN Zone/Interface Member: **ID** **Interface** OVERLAYS VPN 1, VPN2 • Performance SLA: FROM_EDGE **Branch SD-WAN template** • SD-WAN Zone/Interface Member: **ID** **Interface** WAN1 port1 WAN2 port2 HUB1 HUB1-VPN1, HUB1-VPN2 HUB2 HUB2-VPN1, HUB2-VPN2 HUB3 HUB3-VPN1, HUB3-VPN2 HUB4 HUB4-VPN1, HUB4-VPN2 • Performance SLA: HUB_HC |

| **ID** | **Interface** |
|---|---|
| OVERLAYS | VPN 1, VPN2 |

| **ID** | **Interface** |
|---|---|
| WAN1 | port1 |
| WAN2 | port2 |
| HUB1 | HUB1-VPN1, HUB1-VPN2 |
| HUB2 | HUB2-VPN1, HUB2-VPN2 |
| HUB3 | HUB3-VPN1, HUB3-VPN2 |
| HUB4 | HUB4-VPN1, HUB4-VPN2 |
| **Category** | **Templates and Objects** |
|  | These settings are only applied when the *Add Overlay Objects to SD-* *WAN Template* option is enabled in the wizard. |

> These settings are only applied when the *Add Overlay Objects to SD-* *WAN Template* option is enabled in the wizard.

| **CLI Templates** | The following CLI templates are created to configure the device interfaces and BGP router ID. • **BRANCH_CLI/BRANCH_CLI2**: Configure the loopback interface and BGP router id for branch devices. These template uses metadata variables to configure unique values for each branch device. These templates are added to the *BRANCH_CLIGRP* template group. • **HUB1_CLI1/HUB2_CLI1/HUB3_CLI1/HUB4_CLI1**: Configure the loopback interfaces on the hub device. Allow speed test access if QoS speed testing is enabled. • **HUB1_CLI2/HUB2_CLI2/HUB3_CLI2/HUB4_CLI2**: Sets the location ID in the form of an IPv4 address, and configures automated SD-WAN QoS performance testing over VPN tunnels if enabled. |
|---|---|
| **Template Groups** | A template group is created for hub and branch devices. These template groups include the provisioning templates created by the SD-WAN overlay template wizard for that device. • **HUB1**: Includes provisioning templates for the hub 1 device. • **HUB2**: Includes provisioning templates for the hub 2 device. • **HUB3**: Includes provisioning templates for the hub 3 device. • **HUB4**: Includes provisioning templates for the hub 4 device. • **BRANCH**: Includes provisioning templates for branch devices. This template is automatically applied to all devices included in the branch device group specified in the wizard. For information about onboarding new branch devices using template groups, see Onboarding new branch devices on page 690 |
| **Metadata Variables** | ADOM-level metadata variables are used as variables in scripts and templates. • **branch_id**: The `branch_id` variable is automatically created by the template. Each branch device must be assigned a unique value. The *branch_id* metadata variable is used in branch provisioning templates to configure certain settings, such as the BGP router ID. When *Automatic Branch* *ID Assignment* setting is enabled in the wizard, the branch ID is automatically applied to devices in the branch device group. See Automatic Branch ID Assignment on page 684. |
| **Normalized Interfaces** | When normalized interfaces is enabled in the template, the following normalized interfaces are created: • HUB-Lo with the following per-device mapping: • HUB1-Lo for HUB1. • HUB2-Lo for HUB2 (dual-HUB topology). • HUB3-Lo for HUB3 (multi-HUB topology). • HUB4-Lo for HUB4 (multi-HUB topology). |
| **Category** | **Templates and Objects** |
|  | • HUB1 SD-WAN zone mapped per-platform to HUB1. • HUB2 SD-WAN zone mapped per-platform to HUB2 (dual-HUB topology). • HUB3 SD-WAN zone mapped per-platform to HUB3 (multi-HUB topology). • HUB4 SD-WAN zone mapped per-platform to HUB4 (multi-HUB topology) • Normalized interfaces for VPN IPsec tunnel templates created by the wizard are added to the normalized interface list as VPN1/VPN2. |

<!-- page 698 -->

<!-- page 699 -->

<!-- page 700 -->

## SD-WAN overlay template IP network design

The SD-WAN overlay template creates the overlay IP network and subnets for your SD-WAN environment. The wizard uses the default range of `10.10.0.0/16`, but this network range can be customized in the SD-WAN overlay template wizard under *Region Settings > Advanced*.

The overlay network is used to define the VPN tunnel interfaces for hubs and spokes, and is subnetted so that each overlay network is unique and distinct. The number of subnets created is determined based on the number of physical underlay ports that are identified in the *Network Configuration* section of the wizard. Each configured underlay requires one overlay subnet.

By default, each topology has a minimum of four subnets per hub (i.e. single-hub topologies have a minimum of four subnets and dual-hub topologies have a minimum of eight subnets). When more than four underlays are configured, the overlay network is further subnetted into the nearest power of two. For example, configuring five physical underlays in the wizard for a single-hub topology results in the creation of eight overlay subnets, with only the first five being used.

The table below shows an example of the subnet ranges that are created based on the number of underlay ports configured in the wizard using the default `10.10.0.0/16` network.

| **Number of Underlays** | **Overlay Subnet** **Address** | **Overlay's Usable IPs** | **Number of** **FortiGates per** **Overlay** |
|---|---|---|---|
| **1 - 4 underlays** Only possible with single-hub | 10.10.0.0/18 | 10.10.0.1 - 10.10.63.254 | 16382 |

| 10.10.64.0/18 | 10.10.64.1 - 10.10.127.254 | 16382 |
|---|---|---|
| 10.10.128.0/18 | 10.10.128.1 - 10.10.191.254 | 16382 |
| 10.10.192.0/18 | 10.10.192.1 - 10.10.255.254 | 16382 |

<!-- page 701 -->

| **Number of Underlays** | **Overlay Subnet** **Address** | **Overlay's Usable IPs** | **Number of** **FortiGates per** **Overlay** |
|---|---|---|---|
| **5 - 8 underlays** Minimum required for dual-hub. | 10.10.0.0/19 | 10.10.0.1 - 10.10.31.254 | 8190 |

| 10.10.32.0/19 | 10.10.32.1 - 10.10.63.254 | 8190 |
|---|---|---|
| 10.10.64.0/19 | 10.10.64.1 - 10.10.95.254 | 8190 |
| 10.10.96.0/19 | 10.10.96.1 - 10.10.127.254 | 8190 |
| 10.10.128.0/19 | 10.10.128.1 - 10.10.159.254 | 8190 |
| 10.10.160.0/19 | 10.10.160.1 - 10.10.191.254 | 8190 |
| 10.10.192.0/19 | 10.10.192.1 - 10.10.223.254 | 8190 |
| 10.10.224.0/19 | 10.10.224.1 - 10.10.255.254 | 8190 |

| **9 - 16 underlays** Minimum required for multi-hub. | 10.10.0.0/20 | 10.10.0.1 - 10.10.15.254 | 4094 |
|---|---|---|---|

| 10.10.16.0/20 | 10.10.16.1 - 10.10.31.254 | 4094 |
|---|---|---|
| … | … | … |

In dual-hub topologies, overlay subnets are assigned so that hub 1 receives the first half and hub 2 receives the second. The colors in the table above for "5 - 8 underlays" is an example of how the overlays are assigned when there are two hubs: Blue = Hub 1. Red = Hub 2.

It may be necessary to adjust the default overlay network to something larger than `10.10.0.0/16` if you have a large number of overlays and/or branches. For example, if you have a dual-hub topology with 18 total overlays, each overlay can only support 2046 FortiGates. If you have 2100 branches, you will need to supply a larger overlay network such as `10.0.0.0/8`.

### Examples

The wizard includes topologies for single-hub, dual-hub (primary & secondary), dual-hub (primary & primary), and multi-hub (3 or 4 hubs). Here you can find an example of how the IP overlay network is designed in a dual-hub (primary & secondary) and single-hub topology using the default overlay network.

### Dual-hub (primary & secondary)

In dual-hub topologies, overlay subnets are assigned so that hub 1 receives the first half and hub 2 receives the second.

In this example, four underlays (two for the primary hub and two for the secondary hub) are configured in the default dual-hub (primary & secondary) topology.

<!-- page 702 -->

With this configuration:

- Hub 1 uses overlay subnet 1 (`10.10.0.0/19`) for *HUB1_VPN1* and subnet 2 (`10.10.32.0/19`) for *HUB1_VPN2*.

- Hub 2 uses overlay subnet 5 (`10.10.128.0/19`) for *HUB2_VPN1* and subnet 6 (`10.10.160.0/19`) for *HUB2_* *VPN2*.

- Subnets 3, 4, 7, and 8 are not used because the wizard has only been configured with four underlays.

The topology diagram below demonstrates how the overlay subnets are applied in this dual-hub scenario:

<!-- page 703 -->

### Single-hub

In single-hub topologies, at least four overlay networks are created by the wizard. If more than four WAN underlays are configured, the overlay network will be further subnetted to allow for additional overlay subnets to be created.

In this example, two physical WAN underlays are configured in this single-hub topology.

<!-- page 704 -->

With this configuration:

- Hub 1 uses overlay subnet 1 (`10.10.0.0/18`) for *HUB1_VPN1* and subnet 2 (`10.10.64.0/18`) for *HUB1_VPN2*.

- Subnets 3 and 4 are not used because the wizard has only been configured with two underlays.

The topology diagram below demonstrates how the overlay subnets are applied in this single-hub scenario:

<!-- page 705 -->
