---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "Device Manager"
title: "Provisioning Templates"
pages: [319, 394]
---

# Provisioning Templates

<!-- page 319 -->

With provisioning templates, you can create a consistent set of configurations that can be applied across multiple devices or device groups, reducing manual errors and increasing efficiency.

**To access provisioning templates in FortiManager:**

**1.** Go to *Device Manager > Provisioning Templates*. **2.** Optionally, select *Feature Visibility* in the toolbar to select which provisioning templates are displayed in the GUI.

This section has information on the following provisioning templates:

- Template groups on page 319

- IPsec tunnel templates on page 332

- BGP templates on page 354

- SD-WAN Templates on page 677

- SD-WAN overlay orchestration on page 678

- System templates

- Intrusion prevention templates on page 1279

- NSX-T service templates on page 386

- Static route templates on page 352

- Application control templates on page 367

- CLI templates on page 368

- Fabric authorization templates on page 323

- Threat Weight templates

- Certificate templates

The following information is available for the management of provisioning templates:

- Export and import provisioning template configurations on page 388

- Viewing the CLI preview for provisioning templates on page 390

- Provisioning template revision control on page 391

- Validate metadata variables in provisioning templates on page 393

## Template groups

The *Device Manager > Provisioning Templates > Template Group* pane allows you to create a template group, and add templates to the group. Then you can assign the template group to one or more devices or VDOMs or to a device group rather than assigning individual templates to devices or VDOMs.

You can assign one provisioning template from each of the following template types to a template group. Multiple AP profiles can be selected.

- System template

- Threat weight template

<!-- page 320 -->

- IPsec tunnel template

- Static route template

- BGP template

- NSX-T service template

- SD-WAN template

- AP Profile

- FortiSwitch template

- FortiExtender template

- CLI template

- CLI template group

When a template group is assigned to a device or device group, FortiManager ensures the templates in the group are installed to devices in the correct order. For example, if a template group contains both an IPsec template and an interface template, FortiManager ensures that the IPsec template is installed to devices before the interface template to allow the interface template to configure IP addresses on the interfaces created by the IPsec template.

When uninstalling template groups, FortiManager ensures the templates are uninstalled in the correct order too.

Following is an overview of how to use template groups:

**1.** Create a template group. See Creating template groups on page 320. **2.** Assign the template group to one or more devices or to one or more device groups. See Assigning template groups on page 322. **3.** Edit template groups as needed. See Editing template groups on page 322.

You can also delete template groups. See Deleting template groups on page 323.

### Creating template groups

You can create a template group, and add provisioning templates to it.

**To create a template group:**

**1.** Go to *Device Manager > Provisioning Templates > Template Group*. **2.** In the toolbar, click *Create New*. Alternately, you can select a template group, and click *Clone* to create a new template group. The *Create New Template Group* pane is displayed.

<!-- page 321 -->

**3.** In the *Name* box, type a name for the template group. **4.** (Optional) In the *Description* box, type a description of the template group. **5.** Beside *Provisioning Templates*, click the box to display a list of provisioning templates available for selection. The *Provisioning Templates - <name>* pane is displayed. At the top of the screen is a row of buttons that you can use to locate provisioning templates. Hover over each button for a tooltip. In the *Search* box, type the name of the provisioning template, and press *Enter* to locate it. You can also create a new provisioning template by clicking the *+* button.

**6.** Select one or more templates, and click *OK*. You can only select one template for each template type. The templates are selected.

<!-- page 322 -->

**7.** Click *OK*. The template group is created.

### Assigning template groups

You can assign a template group to one or more devices or to a device group.

**To assign template group:**

**1.** Go to *Device Manager > Provisioning Templates > Template Group*. **2.** In the content pane, select a template group, and click *Assigned to Device*. The *Assign to Devices/Groups* dialog box is displayed.

**3.** In the *Available Entries* list, select one or more devices or device groups, and click *>* to move them to the *Selected Entries* list, and then click *OK*. The devices and device groups assigned to the template group are shown in the *Assign to Device/Device* *Group* column. **4.** Go to *Device Manager > Device & Groups*, and view the list of devices in *Table View*. The *Provisioning Templates* column displays the name of the assigned template group.

### Editing template groups

After you create a template group, you can edit it to add or remove templates. You can also edit templates.

**To edit template groups:**

**1.** Go to *Device Manager > Provisioning Templates > Template Group*. **2.** In the content pane, select a template group, and click *Edit*. The *Edit Template Group - <group name>* dialog box is displayed.

<!-- page 323 -->

**3.** Beside *Provisioning Templates*, click the *Click here to edit* link. The *Provisioning Templates - <group name>* pane is displayed. **4.** Change the templates in the group by using any of the following methods:

- Expand a template type, and select a template to display or hide a checkmark. Templates with a checkmark are added to the template group, and templates without a checkmark are removed from the template group.

- Beside a template type, click the + button to create a new template.

- Expand a template type, select a template, and click the Edit button to edit the template. **5.** Click *OK*. The *Provisioning Templates - <group name>* pane closes, and the list of selected provisioning templates is displayed. **6.** Click *OK*. The template group changes are saved.

### Deleting template groups

You can delete template groups.

**To delete template groups:**

**1.** Go to *Device Manager > Provisioning Templates > Template Group*. **2.** In the content pane, select a template group, and click *Delete*. The *Confirm Deletion* dialog box is displayed. **3.** Click *OK*. The template group is deleted.

## Fabric authorization templates

Fabric authorization templates can be used to allow FortiManager to automatically authorize FortiAP, FortiSwitch, and FortiExtender devices as well as optionally apply profiles to them.

Fabric authorization templates can be created by going to *Device Manager > Provisioning Templates* *> Fabric Authorization Template*.

The following options are available:

| **Create New** | Create a new template. |
|---|---|
| **Edit** | Edit a template. Right-click a template, and select *Edit*. |
| **Delete** | Delete a template. Right-click a template, and select *Delete*. |
| **Generate** | Generate the Fabric devices using the template. |

<!-- page 324 -->

### Fabric authorization template workflow

**Fabric authorization template workflow for online devices**

**1.** Create the Fabric authorization template. **2.** Generate the template and select the required target FortiGate device(s). See Generating Fabric authorization templates on page 327.

- FortiManager will create or update the list of Fabric devices (FortiAP, FortiSwitch, and FortiExtender) on the device database according to the template configuration.

- The device's *Config Status* will be set to *Modified*. The newly created entries can be modified/deleted at this stage as required. **3.** Perform an install on the target FortiGate devices so the Fabric devices are pushed to the targets.

- When the real Fabric devices come online matching the specified prefix, it will replace the model device in the Device Manager. The list is followed from top to bottom until all devices have been replaced by real devices, at which point additional devices will not be automatically authorized.

- Fabric devices configured by FortiManager are displayed in the *Device Manager*. You can go to FortiAP Manager , FortiSwitch Manager, and FortiExtender Manager to view and configure the devices.

**Fabric authorization template workflow for model devices**

**1.** Create the Fabric authorization template. **2.** Add the template to a device blueprint. See Using device blueprints for model devices on page 120. **3.** Add model devices individually or by importing them from a CSV file, and select the device blueprint which includes the Fabric authorization template. **4.** After the device is added to FortiManager, the model FortiAP, FortiExtender and FortiSwitch devices will be automatically configured for the FortiGate(s) as defined in the Fabric authorization template.

- If a FortiAP profile, FortiSwitch Profile, and/or FortiExtender Template is specified in the Fabric Authorization Template, it will be automatically applied to the relevant model devices created using this template.

- When the real Fabric devices come online matching the specified prefix, it will replace the model device in the Device Manager. The list is followed from top to bottom until all devices have been replaced by real devices, at which point additional devices will not be automatically authorized.

<!-- page 325 -->

### Creating and applying the Fabric authorization template

**To create a new Fabric authorization template:**

**1.** Go to *Device Manager > Provisioning Templates > Fabric Authorization Template*. **2.** Click *Create New*. The *Create New Fabric Authorization Template* pane opens.

**3.** Enter the following information, then click *OK* to create the certificate template:

| **Name** | Enter a name for the Fabric authorization template. |
|---|---|
| **Description** | Optionally, provide a description for the template. |
| **FortiAP** | Toggle ON to enable FortiAP. Additional settings are available once this option is selected. By default, only one entry is listed. You can click the add button in the *Action* section to add another entry to the template. Click the remove icon in the *Action* section to delete the entry. |

| **Prefix** | Select the serial number prefix for the selected devices from the dropdown menu. |
|---|---|
| **Number of** **Devices** | Select the number of devices to pre-authorize. |
| **AP Profiles** | Select an AP profile. This profile will be automatically assigned to model FortiAP devices added using this firmware authorization template. Only profiles that match the selected prefix are displayed as option. Alternatively, you can click the add button to create a new profile. |
| **FortiSwitch** | Toggle ON to enable FortiSwitch. Additional settings are available once this option is selected. By default, only one entry is listed. You can click the add button in the *Action* section to add another entry to the template. Click the remove icon in the *Action* section to delete the entry. |

| **Prefix** | Select the serial number prefix for the selected devices from the dropdown menu. |
|---|---|
| **Number of** **Devices** | Select the number of devices to pre-authorize. |
| **FortiLink Interface** | Type the interface for FortiLink. |
| **FortiSwitch** **Profile** | Select an FortiSwitch template. This template will be automatically assigned to model FortiSwitch devices added using this firmware authorization template. Only templates that match the selected prefix are displayed as option. Alternatively, you can click the add button to create a new template. |

| **FortiExtender** | Toggle ON to enable FortiExtender. Additional settings are available once this option is selected. By default, only one entry is listed. You can click the add button in the *Action* section to add another entry to the template. Click the remove icon in the *Action* section to delete the entry. |
|---|---|

| **Prefix** | Select the serial number prefix for the selected devices from the dropdown menu. |
|---|---|
| **Number of** **Devices** | Select the number of devices to pre-authorize. |
| **Extension Type** | Select the extension type as either *WAN Extension* or *LAN Extension*. |
| **FortiExtender** **Profile** | Select a FortiExtender profile. This profile will be automatically assigned to model FortiExtender devices added using this firmware authorization template. Only profiles that match the selected prefix are displayed as option. Alternatively, you can click the add button to create a new profile. |

<!-- page 326 -->

Adding FortiSwitch/FortiAP profiles in an Fabric Authorization Template is only supported when Central Management for FortiSwitch/FortiAP is enabled in the ADOM settings. When the ADOM is operating in Per Device Mode, the FortiSwitch Profile/FortiAP Profile options are not displayed.

<!-- page 327 -->

### Generating Fabric authorization templates

**To generate a Fabric authorization template:**

**1.** Go to *Device Manager > Provisioning Templates > Fabric Authorization Template*. **2.** Select a previously created Fabric authorization template, and click *Generate* in the toolbar or right-click menu. **3.** Select the target FortiGate devices on which to generate the configuration. The *Generate authorization template* wizard runs and applies the authorization template to the selected device. **4.** Click *Finish*.

## System templates

The *Device Manager > Provisioning Templates > System Templates* pane allows you to create and manage device profiles. A system template is a subset of a model device configuration. Each device or device group can be linked with a system template. When linked, the selected settings come from the template and not from the *Device Manager* database.

By default, there is one generic default profile defined. System templates are managed in a similar manner to policy packages. You can use the context menus to create new device profiles. You can configure the settings in each section or import settings from a specific device.

Fields that support metadata variables are identified with the following magnifying glass icon . See ADOM-level metadata variables on page 617.

Go to *Device Manager > Provisioning Templates > System Templates* to configure system templates.

Some settings may not be available in all ADOM versions.

To import settings from a device, click *More > Import* and select the device.

Enable a section to expose the settings. The following sections and settings are available:

| **Widget** | **Description** |
|---|---|
| **DNS** | DNS includes the following settings: • Primary DNS Server • Secondary DNS Server • Local Domain Name • Interface Selected Method • Advanced Options |
| **NTP Server** | NTP Server includes the following settings: • Synchronize with NTP Server • Server Type • Sync Interval |
| **Widget** | **Description** |
|  | • Server • Interface • Server mode • Source IP • Advanced Options You can select to use the FortiGuard server or specify one or more other servers. |
| **Alert Email** | Alert Email includes the following settings: • SMTP Server • Authentication |
| **Admin Settings** | Admin Settings includes the following settings: • HTTP Port • HTTPS Port • SSH Port • SSH v1 compatibility • Idle Timeout • Enable SCP • Host Name • Time Zone • Geographic Coordinate |
| **SNMP** | SNMP v1/v2 and SNMP v3 settings. In the toolbar, you can select to create, edit, or delete the record. To create a new SNMP, click *Create New* and specify the community name, hosts, queries, traps, and SNMP events. |
| **Replacement Messages** | You can customize replacement messages. Click *Import* to select a device and the objects to import. |
| **FortiGuard** | Enable *Enable FortiGuard Security Updates* to retrieve updates from FortiGuard servers or from this FortiManager. You can define multiple servers and specify *Update*, *Rating*, or *Updates and Rating*. You can also select *Include Worldwide* *FortiGuard Servers*. |
| **Log Settings** | Select *Send Logs to FortiAnalyzer Cloud*, *Send Logs to* *FortiAnalyzer/FortiManager*, and/or *Send Logs to Syslog*. If selected, enter the requisite information for the option. |
| **Interface** | Zone and interface settings. In the toolbar, you can select to create, edit, or delete the record. By default the *Interface* widget is hidden. From the *Toggle Widgets* menu, select *Interface* to display the *Interface* widget. To create a new interface, click *Create New* and specify an action and identify what models will receive the action. |

<!-- page 328 -->

<!-- page 329 -->

You can create, edit, or delete templates. Select *System Templates* in the tree to display the *Create New*, *Edit*, *Delete*, and *Import* options in the content pane. You can also select the devices or device groups to be associated with the template by selecting *Assign to Devices/Groups*.

### Assigning system templates to devices and device groups

You must assign an interface template to devices when *Required* is enabled for device object meta fields.

A value must be defined for each device for the required meta fields before you can assign an interface template to the device.

See also Meta Fields on page 1242.

**To assign system templates to devices or device groups:**

**1.** Go to *Device Manager > Provisioning Templates*, and select your provisioning template type. **2.** In the content pane, select a template. **3.** Click *Assign to Devices/Groups* in the toolbar or right-click menu. **4.** In the *Available Entries* list, select one or more devices or device groups, and click *>* to move them to the *Selected Entries* list, and then click *OK*.

The devices and device groups assigned to the template group are shown in the *Assign to Device/Device* *Group* column.

### Previewing interface actions

After you create an interface action, you can preview the interface action per model or device.

**To preview interface actions:**

**1.** Go to *Device Manager > Provisioning Templates > System Templates*. **2.** In the tree menu, select a template with an interface. The template details are displayed in the content pane.

<!-- page 330 -->

**3.** In the *Interface* widget, select an interface, and click *Post Action View*. The *Post Action Preview* dialog box is displayed. **4.** Beside *Preview on*, click *Platform* or *Device*, and then select the platform or device from the list. In the following example, the selected platform has the same type of port.

In the following example, the selected platform does not have the same type of port, and an error is displayed.

In the following example, the selected device has the same type of port.

<!-- page 331 -->

**5.** Click *Cancel* to close the dialog box.

### Using meta field variables

You can use metadata variables in interface templates.

For information about creating a meta field, see ADOM-level metadata variables on page 617.

**To use meta variables in interface templates:**

**1.** Go to *Device Manager > Provisioning Templates > System Templates*. **2.** Edit the *default* template. **3.** Display the *Interface* widget by clicking *Toggle Widgets* and enabling *Interface*. **4.** In the *Interface* widget, create a new *Config Interface* action that uses the variable. **a.** In the *Interface* widget, click *Create New*. **b.** In the *Action* list, select *Config Interface*. **c.** In the *Model* list, select *all*. **d.** In the *Interface Name* list, type `port2`. **e.** In the *IP/Netmask* box, type the variable with the IP/netmask, such as `192.162.$(storenumber).254/25`, and click *OK*. Note that `$(storenumber)` is the metadata variable.

<!-- page 332 -->

The action is created.

## IPsec tunnel templates

IPsec templates are used to standardize IPsec tunnel configurations for consistency and scalability. Templates may be applied to one or more individual devices, or device groups. ADOM-level metadata variables are used to facilitate the templates being assigned to multiple FortiGates, and the tunnel interfaces may be mapped to normalized interfaces to be used in firewall policies and SD-WAN configuration.

This topic includes the following sections:

- Recommended IPsec templates on page 332.

- Creating new IPsec VPN templates on page 335

- Assigning IPsec VPN templates on page 338.

- Installing IPsec VPN configuration on page 339.

- Verifying IPsec template configuration status on page 339.

- Verifying IPsec VPN tunnel status on page 340.

- Un-assigning IPsec templates on page 340.

- IPsec tunnel template example on page 341.

### Recommended IPsec templates

FortiManager includes recommended IPsec templates that come preconfigured with FortiManager best practices recommendations for use within your environment. These templates can be used to simplify deployment of SD-WAN interconnected sites or to create IPsec VPN for FortiGate devices.

Once a new IPsec template has been created from a recommended template, it can be edited, deleted, and/or cloned.

<!-- page 333 -->

ADOM-level metadata variables can be used when configuring a recommended template's required fields to ensure that fields like *Local ID* are unique when the template is assigned to multiple devices. See ADOM-level metadata variables on page 617.

The following IPsec recommended templates are available.

| **Template Name** | **Description** |
|---|---|
| **FCT_IPsec_Recommended** | Fortinet's recommended template for configuration of FortiClient VPN tunnels. |
| **HUB_IPSec_Recommended** | This template was created for use with the SD-WAN provisioning template. The wizard prompts for input expected for HUB IPsec tunnels used by the SD-WAN template. The template assumes dialup clients by selecting *Dynamic* for *Remote Devices*. |
| **Branch_IPSec_Recommended** | Fortinet's recommended template for IPSec branch device configurations. The wizard prompts for the remote gateway (HUB) and requests a local ID to facilitate multiple tunnels for use in SD-WAN. |
| **IPSec_Fortinet_** **Recommended** | Fortinet's recommended template for IPSec configurations. Unlike the HUB and Branch templates above, this template does not make assumptions about the function of the assigned device/group. |

**To use a default IPsec template in your environment:**

**1.** Go to *Device Manager > Provisioning Templates > IPsec Tunnel*. **2.** Select a recommended template, and click *Activate* in the toolbar. **3.** Enter configuration details specific to your environment.

**4.** Click *OK* to save your changes. A new template is created in the template list based on the recommended template you selected and the configuration details provided.

<!-- page 334 -->

**5.** (Optional) Edit the template to view or change the automatically configured settings.

Any field with a magnifying glass indicates that a metadata variable may be used. See ADOM-level metadata variables on page 617.

**6.** (Optional) Once a template has been created, it can be added to a template group. See Template groups on page 319 **7.** Assign the new template (or template group) to one or more managed devices or device groups. **8.** Install the changes to the managed FortiGate device(s).

**To create a FCT_IPSec_Recommended template:**

**1.** Activate the *FCT_IPSec_Recommended* template. **2.** Enter the following requested information.

| **Template Name** | Enter a name for the template. |
|---|---|
| **Outgoing Interface** | Enter the outgoing interface. |
| **IPv4 Start IP** | Enter the first usable IP address in the range. |
| **IPv4 End IP** | Enter the last usable IP address in the range. |
| **IPv4 Netmask** | Enter the IPv4 netmask. |
| **Pre-shared Key** | Enter the pre-shared key. |

**3.** Click *OK* to create the template.

**To create a HUB_IPSec_Recommended template:**

**1.** Activate the *HUB_IPSec_Recommended* template. **2.** Enter the following requested information.

| **Template Name** | Enter a name for the template. |
|---|---|
| **Enable ADVPN** | Optionally, toggle this setting to enable Auto Discovery VPN (ADVPN). |
| **Outgoing Interface** | Enter the outgoing interface. This is the physical port that the branch devices will connect to. |
| **IPv4 Start IP** | Enter the first usable IP address in the range. |
| **IPv4 End IP** | Enter the last usable IP address in the range. |
| **IPv4 Netmask** | Enter the IPv4 netmask. |
| **Pre-shared Key** | Enter the pre-shared key. |

**3.** Click *OK* to create the template.

<!-- page 335 -->

**To create a Branch_IPSec_Recommended template:**

**1.** Activate the *Branch_IPSec_Recommended* template. **2.** Enter the following requested information.

| **Template Name** | Enter a name for the template. |
|---|---|
| **Enable ADVPN** | Optionally, enable or disable Auto Discovery VPN (ADVPN). |
| **Outgoing Interface** | Enter the outgoing interface. This is the physical port that the branch devices will use to connect to the HUB. |
| **Local ID** | Enter a Local ID. This is used by the HUB to identify the connecting device. |
| **Remote Gateway** | Enter the IP address of the HUB interface that the Branch will connect to. |
| **Pre-shared Key** | Enter the pre-shared key. |

**3.** Click *OK* to create the template.

**To create an IPSec_Fortinet_Recommended template:**

**1.** Activate the *IPSec_Recommended* template. **2.** Enter the following requested information.

| **Template Name** | Enter a name for the template. |
|---|---|
| **Outgoing Interface** | Enter the outgoing interface. This is the physical port that the branch devices will connect to. |
| **Remote Gateway** | Enter the IP address of the destination device’s interface that the assigned FortiGates will connect to. |
| **Pre-shared Key** | Enter the pre-shared key. |

**3.** Click *OK* to create the template.

### Creating new IPsec VPN templates

For more information on the settings used within IPsec tunnel template, see the FortiGate/FortiOS Administration Guide.

**To create an IPsec VPN template:**

**1.** Go to *Device Manager > Provisioning Templates > IPsec Tunnel*. **2.** Click *Create New* from the toolbar. The *Create New IPsec Template* dialog appears. **3.** Enter a *Name* for the template, optionally add a description, then click *OK*. **4.** Click *Create New* to create a new IPsec tunnel.

<!-- page 336 -->

Any field with a magnifying glass indicates that an ADOM-level metadata variable may be used. See ADOM-level metadata variables on page 617.

| **Setting** | **Value/Description** |
|---|---|
| **Tunnel Name** | Enter the name of the IPsec tunnel. |
| **Installation Target** | Select devices or device groups as the installation target for the IPsec tunnel. Installation of IPsec tunnels on a device is determined based on the following: **1.** The IPsec template must be assigned to the device or device group that contains the device. **2.** The device must be an eligible *Installation Target* based on the following rules: • When an *Installation Target* is set, the IPsec tunnel is only installed on the specified devices. • When no *Installation Target* is set, the IPsec tunnel is installed on all devices that are assigned to the IPsec template. • When a device group is set as an *Installation Target*, the IPsec tunnel is installed on all devices included in the device group. The IPsec tunnel will **not** be installed to devices that do not also have the IPsec template assigned to them. See Assigning IPsec VPN templates on page 338. These rules also apply when a device is assigned a template group that includes an IPsec template. Using installation targets for IPsec tunnels allows you to create a single IPsec template that can be applied to a large number of devices that may have different network configurations while ensuring the relevant IPsec tunnel configurations are installed only on the required devices. |

> The IPsec tunnel will **not** be installed to devices that do not also have the IPsec template assigned to them. See Assigning IPsec VPN templates on page 338.

> **Network**

| **Routing** | • *Automatic*: Static routes to remote subnet will be created. • *Manual*: Routes will not automatically created. |
|---|---|
| **IP Version** | Protocol, either IPv4 or IPv6. |
| **Remote Gateway** | • *Static IP Address*: Select when you know the static IP address of the VPN tunnel destination. • *Dynamic DNS*: Select when you will provide a FQDN for the VPN tunnel destination. • *Dialup User*: Select when the remote device will be dial-up clients where their IP address may vary or cannot be determined at the time of configuration. |
| **IP Address** | Enter the IP address of the VPN tunnel destination. Only available when *IP Address* is selected. |
| **Setting** | **Value/Description** |

| **Dynamic DNS** | Enter the FQDN of the VPN tunnel destination. Only available when *Dynamic DNS* is selected. |
|---|---|
| **Interface** | The interface through which remote peers or dialup clients connect. |
| **Local Gateway** | IP address for the local end of the VPN tunnel (Primary IP is used by default): • Main Interface IP: Uses the address of the interface selected in the Interface field. • Specify: manually enter an address. |
| **Transport** | Re-attempt IKE negotiations with TCP encapsulation before the negotiation timeout. The threshold for switching to TCP encapsulation can be adjusted in the CLI. • UDP • UDP Fallback TCP • TCP Encapsulation When *UDP Fallback TCP* or *TCP Encapsulation* is selected, you can optionally enable *Use Fortinet Encapsulation*. Fortinet encapsulation is an RFC 8229 compliant alternative to TCP encapsulation that allows NP8 inline offload. |
| **NAT Traversal** | • *Enable*: a NAT device exists between the local FortiGate and the VPN peer or client. Outbound encrypted packets are wrapped inside a UDP IP header that contains a port number. The local FortiGate and the VPN peer or client must have the same NAT traversal setting (both selected or both cleared) to connect reliably. • *Disable*: disable the NAT traversal setting. |
| **Keepalive** **Frequency** | This option is only available when NAT Traversal is set to Enable. The NAT device between the VPN peers may remove the session when the VPN connection remains idle for too long. The value represents an interval in seconds where the connection will be maintained with periodic keepalive packets. The keepalive interval must be smaller than the session lifetime value used by the NAT device. |
| **Dead Peer** **Detection** | Reestablishes VPN tunnels on idle connections and cleans up dead IKE peers if required. This feature minimizes the traffic required to check if a VPN peer is available or unavailable (dead). The available options are: • *Disable*: disable dead peer detection (DPD). • *On Idle*: triggers DPD when IPsec is idle. • *On Demand*: Passively sends DPD to reduce load on the firewall. Only triggers DPD when IPsec outbound packets are sent, but no reply is received from the peer. When there is no traffic and the last DPD-ACK has been received, IKE will not send DPDs periodically. When *Dead Peer Detection* is selected, optionally specify a retry count and a retry interval. |
| **Setting** | **Value/Description** |

| **Forward Error** **Correction** | Enable on both ends of the tunnel to correct errors in data transmission by sending redundant data across the VPN. |
|---|---|
| **Remote Subnet** | Enter one or more remote subnets, with netmask. This field is available when *Automatic* routing is selected. This subnet is used to generate a static route. |
| **FEC Health** **Check** | If FEC is to be used, this health check server allows the FortiGate to assess the link quality and adaptively increase redundancy levels as the link quality or throughput changes. |

> **Authentication**

| **Authentication** **Method** | • *Pre-shared Key*: Alphanumeric key used for device authentication. • *Signature*: Select a certificate to be used for authentication, including the Peer Certificate CA. |
|---|---|

| **Phase 1 Proposal** | Define the cipher suites offered when negotiating the VPN tunnel settings. |
|---|---|
| **Tunnel Interface Setup** | Configure the IP or remote IP for the tunnel to use in the IPsec template. |
| **Phase 2 selectors** | Click *Create New* to define the parameters for the phase 2 interface. |
| **Advanced Options** | Expand to access and set a number of advanced options. |

<!-- page 337 -->

<!-- page 338 -->

**5.** Click *OK* to save the settings. The IPsec template is created and ready to be assigned to devices.

### Assigning IPsec VPN templates

Before they can be installed, IPsec templates must be assigned to devices.

**To assign an IPsec VPN template to a device or device group:**

**1.** Go to *Device Manager > Provisioning Templates*, and select your provisioning template type. **2.** In the content pane, select a template. **3.** Click *Assign to Devices/Groups* in the toolbar or right-click menu. **4.** In the *Available Entries* list, select one or more devices or device groups, and click *>* to move them to the *Selected Entries* list, and then click *OK*.

<!-- page 339 -->

The devices and device groups assigned to the template group are shown in the *Assign to Device/Device* *Group* column.

### Installing IPsec VPN configuration

After the IPsec template is assigned to devices, it still must be installed to push the configuration to the devices.

In the *Device Manager*, if a template is assigned but not installed, a *caution* icon displays before the template name in the *Provisioning Template* column. You must install the IPsec VPN configuration and firewall policies to the devices for the IPsec template to push through all the settings.

**To install IPsec VPN to a device:**

**1.** Click *Install > Install Wizard* from the toolbar. The *Install Wizard* dialog appears. **2.** Continue with the installation on the appropriate devices. **3.** Click *Finish*. The IPsec VPN configurations are pushed to the devices. IPsec tunnels that have installation targets specified will only be installed on eligible devices. For more information, see Creating new IPsec VPN templates on page 335.

### Verifying IPsec template configuration status

**To verify IPsec template configuration status:**

**1.** Go to *Device Manager > Device & Groups > Managed Devices*. **2.** Click *Column Settings* from the toolbar and select *Provisioning Templates*. The *Provisioning Templates* column appears in the table.

<!-- page 340 -->

A green checkmark next to the template name indicates that the template is synchronized. A caution icon indicates that the template is modified.

### Verifying IPsec VPN tunnel status

**To verify IPsec VPN tunnel status:**

**1.** Go to *VPN Manager > IPsec VPN Map*. **2.** Select *Traffic View* and enable *Show Table*. **3.** Check the tunnel status from the *Status* column.

**To bring up downed IPsec tunnels:**

**1.** Go to *VPN Manager > IPsec VPN Map*. **2.** Select *Traffic View* and enable *Show Table*. **3.** Enable *Show Down Tunnels Only* to display only the tunnels that are currently down. **4.** Select the tunnels with a *Down* status and click *Bring Tunnel Up* from the toolbar. **5.** Click *OK* to confirm in the *Bring Tunnel Up* dialog. **6.** Click *Refresh* from the toolbar to verify that the tunnels now have an *Up* status.

### Un-assigning IPsec templates

When you un-assign an IPsec template from a device, FortiManager modifies the configuration for the affected devices. When you install the modified configuration to devices, FortiManager automatically uninstalls the configuration (phase1 and phase2 interfaces) generated by the IPsec template from the devices.

FortiManager does not remove dependencies, such as routing, policies, and normalized interfaces. You must manually remove those dependencies. For example, if the VPN tunnel is being used in a policy, you must edit the policy to manually remove the VPN tunnel interface from the source or destination interface.

**To un-assign IPsec templates:**

**1.** Go to *Device Manager > Provisioning Templates > IPsec Tunnel Templates*. **2.** Select the template, and click *Assign to Device*. The *Assign to Device* dialog box is displayed. **3.** In the *Selected Entries* list, select the device and click *<* to move the device to the *Available Entries* list. **4.** Click *OK*. The IPsec template is un-assigned from the device, and the configuration status changes to *Modified*.

<!-- page 341 -->

**5.** Go to *Device Manager > Device & Groups*, and select *Table View* to view the configuration status. In the following example, the IPsec template was removed from several devices, and the *Config Status* displays *Modified*:

**6.** Install the modified device configuration to remove the IPsec template configuration from the device. You can view the changes in the *Install Log*. For example, the *Install Log* for the device named *vlan171_0091* shows that FortiManager removed phase1 and phase2 interface settings.

### IPsec tunnel template example

The following example demonstrates the IPsec template features with the following assumptions:

- All three FortiGates are added in FortiManager without prior configuration.

- The branch FortiGates are added to a *Branches* device group. See Adding custom device groups on page 166.

- The hub *HQ* device is added to a *HUB* device group.

- Each FortiGate uses *port2* as the WAN and *port4* as LAN.

- These names are added as aliases.

- The WAN interface is configured as the default gateway (0.0.0.0/0) with a static route (you may use DHCP to receive the default route).

- Only the necessary policies for the VPN connections are specified.

- *Branch* FortiGates use the *Branches* policy package.

- *HQ* FortiGate uses the *HUB* policy package.

<!-- page 342 -->

- Static routes are used to direct traffic over the VPN tunnels.

- Auto Discovery VPN (ADVPN) is not configured. ADVPN may be enabled in the *HUB_IPsec_Recommended* or *BRANCH_IPsec_Recommended*

-  recommended templates during activation, or it may be enabled in advanced settings after activation in any IPsec template.

- See ADVPN in the FortiGate Administration Guide for more details.

- Policies only allow traffic from the branches to the hub.

- You may wish to create policies in each *Branch* and *HUB* policy package to allow traffic from the hub to the branches.

- A metadata variable `branch_id` is used in the configuration. See ADOM-level metadata variables on page 617. The branch_id allows you to dynamically configure each branch’s LAN subnet as follows:

- 

- `192.168.branch_id.0` = 192.168.**1**.0, 192.168.**2**.0, and so on. Set branch_id value for each branch

- 

- *Branch-A*: `1`.

- *Branch-B*: `2`.

- The below topology outlines the connected networks for each FortiGate.

<!-- page 343 -->

Once configured, the overlay will look like the following topology.

<!-- page 344 -->

### Defining the hub template

**1.** Go to *Device Manager > Provisioning Templates > IPsec Tunnel*. **2.** Right click *HUB_IPsec_Recommended* and select *Activate*. **3.** Provide a template name and fill out the *VPN1* section as follows:

| **Field** | **Value** |
|---|---|
| **Outgoing Interface** | `port2` |
| **IPv4 Start IP** | `10.0.0.1` |
| **IPv4 End IP** | `10.0.0.100` |
| **IPv4 Netmask** | `255.255.255.0` |
| **Pre-shared Key** | Enter a pre-shared key. |

<!-- page 345 -->

*IPv4 Start IP* and *IPv4 End IP* specify the range of IP addresses that connecting branches will use for their IPsec tunnel IP. These IP addresses can be adjusted to fit your needs. The current scheme only scales to 100 branches.

**4.** Click *OK*, and a new template is generated. **5.** Edit the newly created template, then edit the *VPN1* tunnel. **a.** Change *Routing* from *Manual* to *Automatic* **i.** Under *Remote Subnet*, enter `172.16.0.0/255.255.0.0`. **b.** Set the *Tunnel Interface Setup* to:

- *IP*: `10.0.0.101/32`.

- *Remote IP*: `10.0.0.254/24`. These settings configure the *HQ* FortiGate’s IPsec interface. The same can be done for the branch FortiGates. However, this example uses mode-config to assign addresses using the IPv4 range shown in the image above. **6.** Click *OK* to save.

### Defining the branch template

**1.** Go to *Device Manager > Provisioning Templates > IPsec Tunnel*. **2.** Right click *BRANCH_IPsec_Recommended* and click *Activate*. **3.** Provide a template name and fill out the *HUB1-VPN1* section as follows:

<!-- page 346 -->

| **Field** | **Value** |
|---|---|
| **Outgoing Interface** | `port2` |
| **Local ID** | `Branch$(branch_id)` |
| **Remote Gateway** | Enter the hub WAN IP address. |
| **Pre-shared Key** | Enter a pre-shared key. |

**4.** Click *OK* to save. **5.** Edit the newly created template, then edit the *HUB1-VPN1* tunnel. **6.** Change *Routing* from *Manual* to *Automatic* **7.** Under *Remote Subnet*, enter `172.16.0.0/255.255.255.0`. **8.** Click *OK* to save.

### Assigning templates to devices and groups

**To assign templates to devices:**

**1.** Go to *Device Manager > Provisioning Tempates > IPsec Tunnel*. **2.** Right click `ACME_BRANCH` and click *Assign to Devices/Groups*. **3.** Select `Branches` and move it to *Selected Entries*, then click *OK*.

<!-- page 347 -->

**4.** Repeat the same procedure to assign the `HUB` device group to `ACME_HUB`.

### Creating and installing the policy package and IPsec template

In order to establish an IPsec tunnel between the FortiGate devices, define policies to permit the traffic. When you install the policy package, the device settings (including provisioning templates) are installed at the same time.

<!-- page 348 -->

**To create and install the policy package and IPsec template:**

**1.** Map VPN interfaces to objects. **2.** Map LAN interfaces to LAN object. **3.** Map WAN interface to WAN object. **4.** Define the LAN address objects. **5.** Create the branch policy. **6.** Create the HUB policy. **7.** Install the policy packages.

**To map VPN interfaces to objects:**

**1.** In *Policy & Objects > Normalized Interface*, click *Create New*. **2.** Enter a name for the normalized interface. **3.** Under *Per-Device Mapping*, map the hub FortiGate as follows: **a.** Click *Create New*. **b.** In *Mapped Device*, select the hub FortiGate. **c.** In *Mapped Interface Name*, select *VPN1*. **d.** Click *OK* to save. **4.** Under *Per-Device Mapping*, map the two branch FortiGates as follows: **a.** Click *Create New*. **b.** In *Mapped Device*, select the first branch FortiGate. **c.** In *Mapped Interface Name*, select *HUB1-VPN1*. **d.** Click *OK* to save. **e.** Repeat for the other branch FortiGate. **5.** Enter a *Change Note* and click *OK* to save.

**To map the LAN interfaces to a LAN object:**

**1.** In *Policy & Objects > Normalized Interface*, click *Create New*. **2.** Under Per-Device Mapping, click *Create New*. **3.** Name it `LAN`. **a.** In *Matched Device*, select the first branch FortiGate. **b.** In *Mapped Interface Name*, enter `port4`. **c.** Click *OK* to save. **4.** Repeat for the other branch and the hub FortiGate. **5.** Enter a *Change Note* and click *OK* to save.

**To map the WAN interface to a WAN object:**

**1.** In *Policy & Objects > Normalized Interface*, click *Create New*. **2.** Under *Per-Platform Mapping*, click *Create New*. **3.** Name it `WAN`. **a.** In *Matched Platform*, select your platform (if consistent) or select all. **b.** In *Mapped Interface Name*, enter `port2`.

<!-- page 349 -->

**c.** Click *OK* to save. **4.** Enter a *Change Note* and click *OK* to save.

**To define the LAN address objects:**

**1.** In *Policy & Objects > Addresses*, go to *Create New > Address*. **2.** Repeat this procedure for each of the following address objects:

- Branch_LAN

- *Name*: `Branch_LAN`

- *IP/Netmask*: `172.16.0.0/16`

- *Per-Device Mapping*:

- Branch-A: `172.16.1.0/24`

- Branch-B: 172.16.2.0/24

- *HQ_LAN*

- *Name*: HQ_LAN

- *IP/Netmask*: 172.16.0.0/24

- Enter a *Change Note* and click *OK* to save.

<!-- page 350 -->

**To create the branch policy:**

**1.** In *Policy Packages*, select the *Branches* policy package and click *Create New*. **2.** Set the following values:

| **Field** | **Value** |
|---|---|
| **Name** | Branch to HQ |
| **Incoming Interface** | LAN |
| **Outgoing Interface** | IPsec |
| **IPv4 Source Address** | Branch_LAN |
| **IPv4 Destination Address** | HQ_LAN |
| **Action** | Accept |

**3.** Click *OK* to save.

**To create the HUB policy:**

**1.** In *Policy Packages*, select the *HUB* policy package and click *Create New*. **2.** Set the following values:

| **Field** | **Value** |
|---|---|
| **Name** | Branches to HQ |
| **Incoming Interface** | IPsec |
| **Outgoing Interface** | LAN |
| **IPv4 Source Address** | Overlay tunnels |
| **IPv4 Destination Address** | HQ_LAN |
| **Action** | Accept |

**3.** Click OK to save.

**To install the policy packages:**

FortiManager can only install one policy package at a time, so install each policy package in turn. The IPsec tunnel template configuration will be installed along with the policy package.

<!-- page 351 -->

For more information about installing policies and policy packages, see Install a policy package on page 432.

### Verifying VPN template and tunnel status

**To verify the template installation status:**

**1.** Go to *Device Manager > Device & Groups*. The list of *Managed FortiGate* devices is displayed. **2.** Verify that *Config Status*, *Policy Package Status*, and *Provisioning Templates* all display a green checkmark to indicate that the configuration is synchronized between FortiManager and FortiGate.

**To verify the VPN tunnel status:**

**1.** Go to *Device Manager > Monitors > VPN Monitor*. A map displays. **2.** Enable *Show Table* to display the table of tunnels below the map. **3.** Verify that the *Status* is *Up* for each tunnel.

<!-- page 352 -->

The devices are missing in this image due to the WAN IP addresses used. Because they are not public addresses (TEST-NET-2 and TEST-NET-3 are used, see RFC 5737), FortiManager cannot place them on the map.

## Static route templates

You can provision static routes to FortiGate devices by using a static route template.

When creating static routes for IPv4 and subnets, you can use meta field variables for objects of type *device* *VDOM*. See Meta Fields on page 1242.

**To create a new static route template:**

**1.** Go to *Device Manager > Provisioning Templates > Static Route Templates*. **2.** In the toolbar, click *Create New*. The *Create New Route Template* dialog box appears. **3.** In the *Name* box, type a name for the template.

<!-- page 353 -->

**4.** In the toolbar, click the *Create New* dropdown and select *IPv4 Static Route* or *IPv6 Static Route*. The *Create* *New IPv4/IPv6 Static Route* pane is displayed.

**5.** Configure the following options, and click *OK* to create the static route.

Fields that support metadata variables are identified with the following magnifying glass icon . See ADOM-level metadata variables on page 617.

| **Type** | Displays the type of static route selected (IPv4 or IPv6). |
|---|---|
| **Destination** | Select the destination for the route as one of the following: • Subnet • Named Address • Internet Service • Internet Service Custom |
| **Gateway Address** | Specify the IP address for the gateway. |
| **SD-WAN** | When this option is selected, you can specify an SD-WAN Zone instead of an interface. |
| **Interface** | Specify the interface. |
| **Administrative** **Distance** | Enter the distance value, which will affect which routes are selected first by different protocols for route management or load balancing. The default is 10. |
| **Priority** | When two routes have an equal distance, the route with a lower priority number will take precedence. The default is 1. |
| **Comments** | (Optional) Type a comment about the static route. |
| **Status** | Enable or disable this static route. |
| **Advanced Options** | Expand to display advanced options. |

<!-- page 354 -->

**6.** Repeat the previous steps to create additional static routes as needed, and then click *OK* to save the template. **7.** Assign the template of static routes to one or more devices or device groups. **8.** Install the configuration to devices.

## BGP templates

FortiManager includes Border Gateway Protocol (BGP) templates allowing you to provision BGP settings across multiple FortiGate devices.

BGP templates support the use of *Device VDOM* meta variables in the following places: router prefix-list, router-id, neighbor-range ( prefix ), router-map ( match-ip-address ), neighbor, and network ( prefix ).

**To create a BGP template:**

**1.** Go to *Device Manager > Provisioning Templates > BGP Template*. **2.** Click *Create New* in the toolbar. **3.** In the *Create BGP Template* pane, configure the following settings:

<!-- page 355 -->

| **Name** | Enter a name for the BGP template. |
|---|---|
| **Local AS** | Enter the Local AS. |
| **Router ID** | Enter the Router ID. |
| **Neighbors** | Click *Create New* to add a BGP neighbor. |
| **Neighbor Group** | The BGP neighbor group feature allows a large number of neighbors to be configured automatically based on a range of neighbors' source addresses. Click *Create New* to add a BGP neighbor group. |
| **Neighbor Ranges** | Configure the neighbor ranges to be used by neighbor groups. Click *Create New* to add a neighbor range and select the neighbor group to which the range applies. |
| **Networks** | Add IP/Netmask for networks. |
| **IPv6 Networks** | Add IP/Netmask for IPv6 networks. |
| **IPv4 Redistribute** | Enable *Connected*, *RIP*, *OSPF*, *Static*, and *ISIS* for IPv4 redistribute. |
| **IPv6 Redistribute** | Enable *Connected*, *RIP*, *OSPF*, *Static*, and *ISIS* for IPv6 redistribute. |
| **Dampening** | Expand to see dampening options. |
| **Graceful Restart** | Expand to see options for graceful restarting. |
| **Advanced Options** | Expand to see advanced options. |
| **Best Path Selection** | Expand to see options for best path selection. |

When configuring a BGP *Neighbor* or *Neighbor Group*, routing objects can be created and edited inline under *IPv4 Filtering* and *IPv6 Filtering*. You can configure the following:

- Route Map

- Access List

- IPv6 Access List

- Prefix List

- IPv6 Prefix List

- AS Path List

- Community List

**4.** Click *OK* to save the template. See the FortiGate Administration Guide on the Fortinet Docs Libary for more information on BGP.

### Importing BGP Templates

**To import a BGP template:**

**1.** Go to *Device Manager > Provisioning Templates > BGP Template*. **2.** Click *Import* in the toolbar.

<!-- page 356 -->

**3.** Enter a *Template Name*. **4.** Click the *Device* dropdown and select a device or VDOM from which to import the BGP template.

**5.** Click *OK*.

### Recommended BGP templates

FortiManager includes recommended BGP templates that come preconfigured with FortiManager best practices recommendations for use within your environment. These templates can be used to simplify deployment of SD-WAN interconnected sites.

Once a new BGP template has been created from a recommended template, it can be edited, deleted, and/or cloned.

Meta fields can be used when configuring a recommended template's required fields to ensure that fields like *Router ID* are unique when the template is assigned to multiple devices. See Meta Fields on page 1242.

The following BGP recommended templates are available.

| **Template Name** | **Description** |
|---|---|
| **BRANCH_BGP_** **Recommended** | Fortinet's recommended BGP template for branch device configurations. |
| **HUB_BGP_Recommended** | Fortinet's recommended BGP template for hub device configurations. |

**To use a default BGP template in your environment:**

**1.** Go to *Device Manager > Provisioning Templates > BGP Templates*.

<!-- page 357 -->

**2.** Select a recommended template, and click *Activate* in the toolbar. A dialog will appear where you can enter configuration details specific to your environment.

**3.** Click *OK* to save your changes. A new template is created in the template list based on the recommended template you selected and the configuration details provided. **4.** (Optional) Edit the template to view or change the automatically configured settings. **5.** (Optional) Once a template has been created, it can be added to a template group. SeeTemplate groups on page 319 **6.** Assign the new template or template group to a managed device/device group and then install the changes.

**To create a recommended BGP hub template:**

**1.** Activate the *HUB_BGP_Recommended* template. **2.** Enter the following requested information.

| **Template Name** | Enter a name for the template. |
|---|---|
| **Enable ADVPN** | Optionally, toggle this setting to enable Auto Discovery VPN (ADVPN). |
| **Local AS** | Enter the hub's local AS number. |
| **Router ID** | Enter the router ID. The router ID is the unique IP address used to identify the hub device. |
| **Neighbor** | Enter the neighbor *IP* and *Remote AS*. The neighbor IP is the IP address used while peering as a neighbor. |
| **Neighbor Group** | Enter the neighbor group's *Remote AS*. |
| **Neighbor Range** | Enter the neighbor range *Prefix*. This is the network range that branch devices use to connect to the hub. |
| **Networks** | Enter the networks *Prefix*. |

**3.** Select *OK* to create the template.

<!-- page 358 -->

**To create a recommended BGP branch template:**

**1.** Activate the *BRANCH_BGP_Recommended* template. **2.** Enter the following requested information.

| **Template Name** | Enter a name for the template. |
|---|---|
| **Enable ADVPN** | Optionally, toggle this setting to enable Auto Discovery VPN (ADVPN). |
| **Local AS** | Enter the branch's local AS number. |
| **Router ID** | Enter the router ID. The router ID is the unique IP address used to identify the branch device. |
| **Neighbor** | Enter the neighbor *IP* and *Remote AS*. |
| **Networks** | Enter the networks *Prefix*. |

**3.** Select *OK* to create the template.

## Certificate templates

The certificate templates menu allows you to create certificate templates for an external certificate authority (CA) or the local FortiManager CA.

FortiManager includes a certificate authority server for each ADOM. When you create an ADOM, the private and public key pair is created for the ADOM. The key pair is automatically used when you use FortiManager to define IPsec VPNs or Agentless VPNs for a device.

When you add a device to an IPsec VPN or Agentless VPN topology with a certificate template that uses the FortiManager CA, the local FortiManager CA is automatically used. No request for a pre-shared key (PSK) is generated. When the IPsec VPN or Agentless VPN topology is installed to the device, the following process completes automatically:

- The FortiGate device generates a certificate signing request (CSR) file.

- FortiManager signs the CSR file and installs the CSR file on the FortiGate device.

- The CA certificate with public key is installed on the FortiGate device.

Certificate templates can be managed by going to *Device Manager > Provisioning Templates > Certificate*.

Certificate must be enabled in Feature Visibility before it can be selected.

The following options are available:

| **Create New** | Create a new certificate template. |
|---|---|
| **Edit** | Edit a certificate template. Right-click a certificate template, and select *Edit*. |
| **Delete** | Delete a certificate template. Right-click a certificate template, and select *Delete*. |
| **More** | Access additional options including the following: |

<!-- page 359 -->

> **Certificate** **Operations** Allows you to generate and renew certificates.

| **Certificate** **Operations** | Allows you to generate and renew certificates. |
|---|---|

| **Full Screen/Exit Full Screen** | Swap the display between the expanded full screen mode and the regular view. |
|---|---|

This following topics include additional information:

- Managing certificates templates on page 359

- Generating certificates on page 360

- Renewing local certificates on page 362

### Managing certificates templates

Some settings may not be available in all ADOM versions.

**To create a new certificate template:**

**1.** Go to *Device Manager > Provisioning Templates > Certificate*. **2.** Click *Create New*. The *Create New Certificate Template* pane opens. **3.** Configure the certificate template, then click *OK* to create the template:

| **Name** | Type a name for the certificate. |
|---|---|

<!-- page 360 -->

| **Type** | Specify whether the certificate uses an external or local certificate authority (CA). • When you select *External*, you must specify details about online SCEP enrollment. • When you select *Local*, you are using the FortiManager CA server. |
|---|---|
| **Validity** | Configure a validity period for the certificate. You can select *3 years*, *5 years*, *10 years*, or *Specify* to select a custom time period of up to 3650 days. Local certificates can be renewed through FortiManager. See Renewing local certificates on page 362. This option is only available when the certificate type is *Local*. |
| **Optional Information** | Optionally, provide the following: • Organization Unit • Organization • Locality (city) • State/Province • Country/Region • Email • Key Type: Select *RSA* or *Elliptic Curve* • Key Size/Curve Name • Hash Algorithm |
| **Online SCEP Enrollment** | These options are only available when the certificate type is *External*. |

| **CA Server URL** | Type the server URL for the external CA. |
|---|---|
| **Challenge** **Password** | Type the challenge password for the external CA server. |
| **CA Identifier** | Type the optional CA identifier. |

| **Advanced Options** | Expand to view advanced options. |
|---|---|

**4.** Generate the certificate on a device. See Generating certificates on page 360.

**To edit a certificate template:**

**1.** Select a certificate template, and click *Edit*. **2.** Edit the settings as required in the *Edit Certificate Template* pane, and click *OK*.

**To delete a certificate template:**

**1.** Select a certificate template, and click *Delete*. **2.** Click *OK* in the confirmation dialog box.

### Generating certificates

You can generate certificates for a device using one of the following methods:

<!-- page 361 -->

- Generate a certificates on-demand on page 361

- Add the certificate template when adding a model device on page 362

After a certificate has been generated for a managed device, you can view it in the device's configuration menu. See View generated certificates in the device configuration on page 362

### Generate a certificates on-demand

**To generate a certificate:**

**1.** Go to *Device Manager > Provisioning Templates > Certificate*. **2.** Right-click on a configured certificate and click *Certificate Operations* or select *More > Certificate* *Operations* from the toolbar.

The *Certificate Operations* page opens. **3.** Select *Generate* as the *Certificate Action*. The device table shows managed devices. **4.** Select one or more devices, and click *OK*.

FortiManager generates the certificate for the selected devices.

<!-- page 362 -->

### Add the certificate template when adding a model device

You can select a certificate template when adding a model device/model HA device to FortiManager or in a device blueprint that can be assigned to a model device. A certificate is automatically generated for the model device when it is successfully added to FortiManager.

See the following topics for more information:

- Adding offline model devices on page 115

- Using device blueprints for model devices on page 120.

You can use a device blueprint with an applied certificate template, together with the ability to import model devices from a CSV file, to streamline the process of generating certificates for a large number of model devices. See Import model devices from a CSV file on page 122.

### View generated certificates in the device configuration

You can view certificates that have been generated on a device by going to *System > Certificates* in the device's configuration menu. See Device database (DB) on page 215.

### Renewing local certificates

local certificates generated using a FortiManager certificate template can be renewed through the Certificate Operations menu.

This topic includes the following:

- Renew a local certificate on page 363

- Viewing expiring certificates from the notifications pane on page 363

<!-- page 363 -->

### Renew a local certificate

**To renew local certificates:**

**1.** Go to *Device Manager > Provisioning Templates > Certificate*. **2.** Right-click on a configured certificate and click *Certificate Operations* or select *More > Certificate* *Operations* from the toolbar.

The *Certificate Operations* page opens. **3.** Select *Renew* as the *Certificate Action*. The device table shows managed devices along with the certificate's expiration date for each device. **4.** Select one or more devices and click *OK* to renew the local certificate for the selected device(s).

### Viewing expiring certificates from the notifications pane

A notification will be displayed in the Notifications pane when a managed device's certificate is expiring within 30 days.

<!-- page 364 -->

**To view expiring certificates notifications:**

**1.** From the top navigation bar in FortiManager, click the bell icon to open the *Notifications* pane. When there are certificates expiring within 30 days, a notification is displayed which indicates the number of affected devices.

**2.** Click *Details* to view the certificates that will be expiring. Expiring certificates are displayed in a table, organized by device.

**3.** Select a certificate and click *View* to see the default certificate. **4.** Select a certificate and click *Certificate Operations* to edit the certificate template.

<!-- page 365 -->

## IPS Templates

Administrators can use IPS templates to modify and assign IPS objects to devices. Once a template has been created, it can be assigned to a device or device group in the ADOM. See Intrusion prevention templates on page 1279.

## Threat Weight templates

User or client behavior can sometimes increase the risk of being attacked or becoming infected. For example, if one of your network clients receives email viruses on a daily basis while no other clients receive these attachments, extra measures may be required to protect that client, or a discussion with the user about this issue may be warranted.

Before you can decide on a course of action, you need to know the problem is occurring. Threat weight can provide this information by tracking client behavior and reporting on activities that you determine are risky or worth tracking.

Threat weight profiles can be created, edited, and assigned to devices. When Threat Weight Tracking is enabled, the *Log Allowed Traffic* setting is enabled on all policies.

**Enable feature visibility**

You must enable the visibility of this feature in *Policy & Objects* before it can be configured. To toggle feature visibility, go to *Policy & Objects > Tools > Feature Visibility*, and add or remove a checkmark for the corresponding feature.

**To create a new threat weight template:**

**1.** Go to the *Device Manager > Provisioning Templates > Threat Weight*. **2.** Click *Create New* in the toolbar. **3.** In the *Create Threat Weight Template* pane, type a name for the profile. **4.** Configure the template:

<!-- page 366 -->

| **Log Threat Weight** | Turn on threat weight tracking. |
|---|---|
| **Risk Level Values** | Adjust the values for the four risk levels (*Low*, *Medium*, *High*, and *Critical*) |
| **Reset** | Optionally, reset all the threat level definition values to their defaults. |
| **Import** | Optionally, import threat level definitions from a device in the ADOM. |
| **Application Protection** | Adjust the tracking levels for the different application types that can be tracked. |
| **Intrusion Protection** | Adjust the tracking levels for the different attack types that can be tracked. |
| **Malware Protection** | Adjust the tracking levels for the malware or botnet connections that can be detected. |
| **Packet Based Inspection** | Adjust the tracking levels for failed connection attempts and traffic blocked by firewall policies. |
| **Web Activity** | Adjust the tracking levels for various types of web activity. |

**5.** Click *OK* to save the template.

**To assign a threat weight profile to a device:**

**1.** Select a threat weight profile and click *Assign to Device*. **2.** Select devices to assign to, click the right arrow to move them into the *Selected Entries* field, and click *OK*.

<!-- page 367 -->

The devices assigned to the template are shown in the *Assign to Device* column.

## Application control templates

Administrators can use application control templates to apply application control configurations to FortiGate devices.

Once a template has been created, it can be assigned to a FortiGate device or device group in the ADOM.

Restricted administrators with permissions for *Application Control* can create, edit, and assign *Application* *Control Templates*. See Restricted administrators on page 1265.

**Enable feature visibility**

You must enable the visibility of this feature in *Device Manager > Provisioning Templates* before it can be configured.

**To create an application control template:**

**1.** Log in as an Administrator, and go to *Device Manager > Provisioning Templates > Application Control*. Alternatively, if you are using a restricted administrator profile, go to *Application Control > Application* *Control Templates*. **2.** Click *Create New*. **3.** Configure the following information in the template:

| **Name** | Enter a name for the template. |
|---|---|
| **Description** | Optionally, enter a description. |
| **System Application** | Enable system application. |

| **Override** **Signature Hold by** **ID** | This option gives administrator an option to override signature on-hold state , as follows: • When enabled, specific signatures identified by their rule ID can override (bypass) the hold and become fully active immediately, regardless of the signature hold time set. • When disabled, the hold time applies uniformly to all new signatures. |
|---|---|
| **Signature Hold** **Time** | Set the signature hold time in days and hours. If the *Signature Hold Time* is set, when FortiGuard pushes an signature update, brand-new signatures aren't immediately enforced. Instead, they're put "on hold" for the configured signature-hold-time. |

| **Revision** | Enter a change note. |
|---|---|

**4.** Click *OK*.

**To assign the template to devices/device groups:**

**1.** Go to *Device Manager > Provisioning Templates*, and select your provisioning template type. **2.** In the content pane, select a template.

<!-- page 368 -->

**3.** Click *Assign to Devices/Groups* in the toolbar or right-click menu. **4.** In the *Available Entries* list, select one or more devices or device groups, and click *>* to move them to the *Selected Entries* list, and then click *OK*.

The devices and device groups assigned to the template group are shown in the *Assign to Device/Device* *Group* column.

## CLI templates

You can create CLI templates and assign them to devices. You can also create CLI template groups of multiple CLI scripts, and assign the CLI template group to devices, instead of assigning individual scripts to devices.

Go to *Device Manager > Provisioning Templates > CLI Templates* to view entries in the content pane.

The following information is displayed:

| **Name** | The user-defined template name. |
|---|---|
| **Type** | The CLI template type (CLI or Jinja). |
| **Position** | The CLI template installation timing. See Adding CLI templates on page 370. |
| **Assigned** **Device/Group** | The device or device group to which the template is assigned. |
| **Metadata** **Variables** | The variables used in the script. |
| **Description** | User defined description for the template. |
| **Members** | Used for CLI template groups. Displays the CLI scripts that are members of the CLI template group. |
| **Last Modified** | The date and time the template was last modified. |

<!-- page 369 -->

The following options are available in the toolbar, in the *More* menu, or in the right-click menu.

| **Create New** | Create *Pre-Run CLI Templates* or *CLI Templates*. See Adding CLI templates on page 370. You can also create a CLI template group. See CLI template groups on page 375. |
|---|---|
| **Edit** | Edit the selected template or template group. See Editing CLI templates on page 372. |
| **Delete** | Delete the selected template or template group. See Deleting CLI templates on page 372. |
| **Assign to** **Device/Group** | Assign the selected template or template group to a managed device or device group. See Assigning CLI templates to managed devices on page 372. |
| **More** | Select a template or template group, and click the *More* menu to access additional options including *Clone*, *Validate*, *Import CLI Template*, and *Export CLI Template*. |

| **Clone** | Clone the selected CLI template or template group. See Cloning CLI templates on page 373. |
|---|---|
| **Import** | Import a template or template group from your management computer. See Importing CLI templates on page 373. |
| **Export** | Export a template or template group. See Exporting CLI templates on page 374. |
| **Validate** | Validate the selected CLI template. Template validation is used to determine if your template is producing the correct output based on the metadata variables used. See Validating CLI templates on page 374. |
| **Preview** **on device** | Preview the installation of the CLI template on an assigned device. |

| **Search** | Enter a search term in the search field to search a template or template group. |
|---|---|
| **Show Advanced** **Scripts** | Enable to show advanced CLI template scripts. These scripts are hidden by default. Advanced CLI template scripts includes: • **ZTP Factory Reset CLI Template**: These scripts are only applicable on model devices that have *ZTP Factory Reset* enabled. The CLI template will be installed on the assigned device during the ZTP factory reset process, overriding the default factory reset behavior. Using a ZTP Factory Reset CLI template, you can specify which factory reset command to use on the real FortiGate device. See Editing device information on page 172 and ZTP factory reset CLI template on page 382. |

<!-- page 370 -->

CLI templates can be put into groups so that multiple templates may be assigned to managed devices at the same time. See CLI template groups on page 375.

CLI templates do not support `execute` and `diagnose` commands. The use of `config global` and `config vdom` commands is not supported in CLI templates.

By design, the following FortiOS settings under `system central-management` cannot be modified using FortiManager database scripts or CLI templates: `fmg`, `fmg-source-ip`, `fmg-source-ip6`, `serial-number`, `type`, and `vdom`. Attempting to commit changes to these fields will result in the following error: *not allowed to change*. If you need to apply changes to these fields using FortiManager, a *CLI Script* can be used and run against the *Remote FortiGate Directly (via CLI)*.

### Adding CLI templates

You can add *Pre-Run CLI Templates* and *CLI templates*.

**To create a new CLI template:**

**1.** Go to *Device Manager > Provisioning Templates > CLI*. **2.** Click *Create New* , and select either *Pre-Run CLI Template* or *CLI Template*. The *Create New Pre-Run CLI Template*/*Create New CLI Template* pane is displayed.

**3.** Enter the required information:

| **Template Name** | Type a unique name for the template. |
|---|---|

<!-- page 371 -->

| **Type** | Select the template type from one of the following options: • CLI Script • Jinja Script |
|---|---|
| **Position** | Select one of the following options to determine when the CLI template will be installed to the device: *Pre-VDOM* *Copy* During installation, the CLI template is applied to the device before the policy package. Unlike *Pre-run CLI Templates*, *Pre-VDOM Copy* templates aren't restricted only to model devices and are not unassigned from the managed device once applied to the Device Database. *Post-* *VDOM Copy* During installation, the CLI template is applied to the device after the policy package. This is the default option. For more information for the sequence of installation operations, see: Sequence of operations for installation to managed devices on page 60. This setting is not available for pre-run CLI templates or template groups. |

| *Pre-VDOM* *Copy* | During installation, the CLI template is applied to the device before the policy package. Unlike *Pre-run CLI Templates*, *Pre-VDOM Copy* templates aren't restricted only to model devices and are not unassigned from the managed device once applied to the Device Database. |
|---|---|
| *Post-* *VDOM Copy* | During installation, the CLI template is applied to the device after the policy package. This is the default option. |

| **Comments** | Optionally, type a comment for the template. |
|---|---|
| **Script details** | Type the script itself, either manually using a keyboard, or by copying and pasting from another editor. |

**4.** Click *OK*. The CLI template is created and displayed under it's appropriate category. For example, if you created a pre-run CLI template, it displays under the *Pre-Run CLI Template* category.

### Using pre-run CLI templates

Pre-Run CLI templates run once on a model device to pre-configure them with required settings, for example to add interfaces to a FortiGate-VM. Pre-run CLI templates are exclusively available to model devices, and can only be assigned to model devices.

You can assign pre-run CLI templates to model devices directly or with the use of device blueprints. See Assigning CLI templates to managed devices on page 372 and Using device blueprints for model devices on page 120.

When a pre-run CLI template has been assigned to a model device, it will be automatically applied to the model device's *Device Database* once the *Add Device* wizard completes. Once applied, the pre-run CLI template is unassigned from the model device.

If the configuration fails to apply to the Device Database, FortiManager will display an error. When this occurs, administrators can review and update the pre-run CLI template as needed and then manually reassign it to the device and perform an install to reapply the configuration to the model device's *Device Database*.

For more information see Sequence of operations for installation to managed devices on page 60.

<!-- page 372 -->

### Editing CLI templates

You can edit CLI templates to change script details. You cannot change the name of the template or the type of template.

**To edit a template:**

**1.** Go to *Device Manager > Provisioning Templates > CLI Templates*. Alternately, you can double-click the name of the template, or right-click the template name, and select *Edit* from the menu. **2.** Select a template, and click *Edit*. The *Edit CLI Template* pane is displayed. **3.** Edit the script details, and click *OK*. The changes are saved.

### Deleting CLI templates

**To delete a template or templates:**

**1.** Go to *Device Manager > Provisioning Templates > CLI Templates*. **2.** Select the template to be deleted, or select multiple templates by holding down the *Ctrl* or *Shift* key. **3.** Right-click anywhere in the template list window, and select *Delete*, or click *Delete* from the toolbar above. **4.** Click *OK* in the confirmation dialog box to delete the template or templates.

### Assigning CLI templates to managed devices

**To assign a template or templates to managed devices:**

**1.** Go to *Device Manager > Provisioning Templates > CLI Templates*. **2.** Select a template, and click *Assign to Device/Group*. The *Assign to Devices/Groups* dialog box is displayed.

<!-- page 373 -->

**3.** In the *Available Entries* list, select devices or device groups, and click *>* to move those entries to the *Selected Entries* list. When a device is missing meta variables required by the script, an `X` icon is displayed next to the device's name, and you are not able to install the script to the device. You can hover your mouse over the icon to see which meta variables are not set. **4.** Click *OK*.

### Importing CLI templates

**To import a template:**

**1.** Go to *Device Manager > Provisioning Templates > CLI Templates*. **2.** In the toolbar, click *Import CLI Template*. The *Import CLI Template* dialog appears. **3.** Drag and drop the template file onto the dialog box, or click *Add Files* and locate the file to be imported from your local computer. **4.** Click *Import* to import the template. If the template cannot be read, due to an incorrect file type or other issue, an error message will be displayed and the import process will be canceled.

### Cloning CLI templates

Cloning a template is useful when there is a need for multiple templates that are very similar.

<!-- page 374 -->

**To clone a template:**

**1.** Go to *Device Manager > Provisioning Templates > CLI Templates*. **2.** Right-click a template, and select *Clone* from the menu, or select a template and click *More > Clone* from the toolbar. The *Clone Template* dialog appears, showing the exact same information as the original template, except *copy_* is prepended to the template name. **3.** Edit the template and its settings as needed then click *OK* to create the clone.

### Exporting CLI templates

Templates can be exported as text files (`.txt`) to your local computer.

**To export a template:**

**1.** Go to *Device Manager > Provisioning Templates > CLI Templates*. **2.** Right-click a template, and select *Export* from the menu, or select templates from the template list and click *More > Export* from the toolbar. **3.** If prompted by your web browser, open the text file to view it or select a location on your computer to save it. **4.** Click *OK*.

### Validating CLI templates

FortiManager will suggest commands as you type text into the editor. Select a command from the suggestion menu to auto-complete the command. FortiManager may suggest additional commands to use based on the previously entered command. For example, if you type `conf`, FortiManager will suggest the `config` command. When `config` is selected, FortiManager may present additional options related to the `config` command that can be added (for example, `firewall address`).

You can click the *Validate* option at the bottom of the editor to review for syntax errors.

A FortiManager warning message will appear if there are errors detected, and an error icon will indicate the line (s) in the editor that include the error.  Hover your mouse over the error icon to review the warning details. FortiManager will present suggested corrections where applicable, and you can click *Use Corrected Suggestion* to update the command in line. Once corrections have been made in the editor, you can click *Validate* again to confirm that there are no longer any syntax issues.

### Selecting the validation platform

In order to ensure the validated results align with the device platform the commands will be run on, you must choose the correct platform from the *Validation device platform* dropdown in the editor. Validation will use the syntax from the selected device platform.

### Performing validation on change

You can enable the *Validate on change* field to automatically validate the syntax when making changes in the editor

<!-- page 375 -->

### Validate results of metadata variables used in the template

Template validation can be used to determine if your template is producing the correct output based on the metadata variables used in the template. For more information, see Validate metadata variables in provisioning templates on page 393

### CLI template groups

CLI templates can be put into groups so that multiple templates may be assigned to managed devices at the same time.

Go to *Device Manager > Provisioning Templates* and click on *CLI Templates* from the tree menu to view the *CLI* *Template* and *CLI Template Group* entries in the content pane.

The information displayed and options available for *CLI Template Group* entries are the same as for *CLI* *Template* entries.

**To add a CLI template group:**

**1.** Go to *Device Manager > Provisioning Templates > CLI Templates*. **2.** Click *Create New > CLI Template Group*. The *Create New CLI Template Group* dialog appears.

<!-- page 376 -->

**3.** Enter the required information:

| **Template Group Name** | Type a unique name for the template group. |
|---|---|
| **Comments** | Optionally, type a comment for the template group. |
| **Members** | Click the **+** button to select templates or other template groups from the list, and click *OK* to add the selected entries as members. |

**4.** Click *OK*.

### Default CLI templates

FortiManager includes the following default CLI templates:

| **provision_interfaces_on_vm** | This predefined CLI template allows you to configure the number of ports that are created upon initialization of a FortiGate-VM. |
|---|---|
| **split_hardware_switch_ports_** **40_80_100** | This predefined CLI template allows you to configure splitting hardware switch ports for FortiGate 40F, 80E, 100E, and 100F models. |
| **split_hardware_switch_ports_** **60_90** | This predefined CLI template allows you to configure splitting hardware switch ports for FortiGate 60F and 90E models. |

These templates can be applied when adding offline model devices in the device manager by configuring *Port* *Provisioning* for FortiGate-VMs or *Split Switch Ports* for eligible FortiGate hardware devices. See Adding offline model devices on page 115.

### Using FortiManager predefined Jinja variables for Device Database

You can use FortiManager variables in Jinja script to retrieve data from the FortiManager Device Database.

The following FortiManager variables are supported:

| **Supported Device Database Variables** | **Supported System Interface Variables using the** `DEVDB_system_interface` **predefined variable** |
|---|---|
| • **Name**: `{{DVMDB.name}}` • **Serial**: `{{DVMDB.serial}}` • **OS TYPE**: `{{DVMDB.os_type}}` • **Platform**: `{{DVMDB.platform}}` • **Version**: `{{DVMDB.version}}` • **Hostname**: `{{DVMDB.hostname}}` • **UUID**: `{{DVMDB.mgmt_uuid}}` • **Mgmt Interface IP** : `{{DVMDB.mgmt_if}}` • **IP**: `{{DVMDB.ip}}` • **Tunnel IP**: `{{DVMDB.tunnel_ip}}` • **Description**: `{{DVMDB.description}}` | • **List of interfaces**: `{{DEVDB_system_` `interface}}` • **Interface Name**: `{{intf.name}}` • **Interface Alias**: `{{intf.alias}}` • **Interface Allowaccess**: `{{intf.allowaccess}}` • **Interface Type**: `{{intf.type}}` • **Interface IP**: `{{intf.ip}}` • **Interface Mode**: `{{intf.mode}}` • **Interface VDOM**: `{{intf.vdom}}` |

This topic includes the following:

<!-- page 377 -->

- Using FortiManager variables on page 377

- Example 1: Creating physical interfaces for FortiGate-VMs on page 378

- Example 2: View the device attributes for FortiGate-VMs on page 380

- Example 3: View the interface attributes for each physical interface on a device on page 381

### Using FortiManager variables

**To use variables in a Jinja template:**

**1.** Go to *Device Manager > Provisioning Templates > CLI Template*. **2.** Create a new CLI template. **3.** Select the *Type* as *Jinja Script*. **4.** Configure the *Script Details* with FortiManager variables. For example, you can use *DVMDB.name* as a variable to get the device name from the Device Database:

```
config system global
set hostname {{DVMDB.name}}
end
```

When viewing the *Install Preview* for the CLI Template, the variable *DVMDB.name* is replaced with the *Name* value for the selected device.

<!-- page 378 -->

### Example 1: Creating physical interfaces for FortiGate-VMs

A user is setting up a FGT-VM64 model device on FortiManager. When setting up a FortiGate-VM, the user needs to execute a script to create the physical interfaces, however, when deploying a FortiGate hardware platform, generating physical interfaces is not necessary. Previously, the user needed to create a separate device group for their FortiGate-VM devices and then runs a script to create the physical interfaces for VM devices inside the device group.

Using Jinja, the same CLI template can be applied to ANY new devices (hardware or VM-based) by using a script with FortiManager variables to determine the platform of the device and using an "if" statement to ensure that the script runs only on FortiGate-VM devices.

**Example script:**

```
{% if 'FortiGate-VM64' in DVMDB.platform -%}
config system interface
{%- for i in range(0, vm_interface_number|int) %}
edit port{{i+1}}
set vdom root
set type physical
next
{%- endfor %}
end
{%- endif %}
```

<!-- page 379 -->
Previewing the script on a device shows how the variables are applied.

<!-- page 380 -->

### Example 2: View the device attributes for FortiGate-VMs

**Example script:**

```
{%- if DVMDB.platform == 'FortiGate-VM64' %}
Name: {{DVMDB.name}}
Serial: {{DVMDB.serial}}
OS TYPE: {{DVMDB.os_type}}
Platform: {{DVMDB.platform}}
Version: {{DVMDB.version}}
hostname: {{DVMDB.hostname}}
UUID: {{DVMDB.mgmt_uuid}}
Mgmt Interface IP : {{DVMDB.mgmt_if}}
IP: {{DVMDB.ip}}
Tunnel IP : {{DVMDB.tunnel_ip}}
Description: {{DVMDB.description}}
os_type: {{DVMDB.os_type}}
{%- endif %}
```

<!-- page 381 -->
The rendered result for the script:

```
=======================
Name: vlan171_0040
Serial: FGVM08HZ20311040
OS TYPE: FortiGate
Platform: FortiGate-VM64
Version: 7.4.0
hostname: 3456-abc
UUID: 9c50812a-caa8-51ed-958a-4e7800e5139a
Mgmt Interface IP : port1
IP: 10.8.71.40
Tunnel IP : 169.254.0.12
Description:
os_type: FortiGate
```

### Example 3: View the interface attributes for each physical interface on a device

**Example script:**

```
{%- for intf in DEVDB_system_interface %}
{%- if intf.type == 'physical' %}
Interface Name: {{intf.name}}
-- Interface Allowaccess: {{intf.allowaccess}}
-- Interface Type: {{intf.type}}
-- Interface IP: {{intf.ip}}
-- Interface Mode: {{intf.mode}}
-- Interface VDOM: {{intf.vdom}}
{%- endif %}
{%- endfor %}
```

The rendered result for the script:

```
===============================
Interface Name: port1
-- Interface Allowaccess: ping
-- Interface Type: physical
-- Interface IP: 10.8.71.40
-- Interface Mode: static
-- Interface VDOM: "root"
Interface Name: port2
-- Interface Allowaccess: https
-- Interface Type: physical
-- Interface IP: 101.71.40.1
-- Interface Mode: static
-- Interface VDOM: "root"
Interface Name: port3
-- Interface Allowaccess: ping
-- Interface Type: physical
-- Interface IP: 200.71.40.1
-- Interface Mode: static
-- Interface VDOM: "root"
Interface Name: port4
-- Interface Allowaccess:
-- Interface Type: physical
-- Interface IP: 0.0.0.0
-- Interface Mode: static
-- Interface VDOM: "root"
Interface Name: port5
-- Interface Allowaccess: ping
-- Interface Type: physical
-- Interface IP: 172.71.40.1
-- Interface Mode: static
-- Interface VDOM: "root"
Interface Name: port6
-- Interface Allowaccess:
-- Interface Type: physical
-- Interface IP: 0.0.0.0
-- Interface Mode: static
-- Interface VDOM: "root"
Interface Name: port7
-- Interface Allowaccess:
-- Interface Type: physical
-- Interface IP: 0.0.0.0
-- Interface Mode: static
-- Interface VDOM: "root"
Interface Name: port8
-- Interface Allowaccess:
-- Interface Type: physical
-- Interface IP: 0.0.0.0
-- Interface Mode: static
-- Interface VDOM: "root"
Interface Name: port9
-- Interface Allowaccess:
-- Interface Type: physical
-- Interface IP: 0.0.0.0
-- Interface Mode: static
-- Interface VDOM: "root"
Interface Name: port10
-- Interface Allowaccess:
-- Interface Type: physical
-- Interface IP: 0.0.0.0
-- Interface Mode: static
-- Interface VDOM: "root"
```

<!-- page 382 -->
### ZTP factory reset CLI template

After a model device has been added to FortiManager, you can edit the model device to enable *ZTP Factory* *Reset*. When enabled, FortiManager automatically sends a factory reset command to the real FortiGate after the firmware update is completed during the LTP/ZTP process. This ensures that the configuration of the real FortiGate device is set to a ready state to receive any template configuration or policy packages defined on the model device without conflict.

By default, FortiManager sends the following command:

```
factoryreset-for-central-management
```

This command retains the device's central management settings while removing all other custom configurations.

<!-- page 383 -->

In some scenarios, such as when you want to retain some preconfigured network settings or when the FortiGate is already licensed, the default factory reset may remove those settings and require additional manual configuration.

You can use a *ZTP Factory Reset CLI Template* to specify an alternative FortiOS factory reset command so that required network and/or license settings are preserved during the factory reset process.

### Supported factory reset commands

Supported commands include:

| **Command** | **Description** |
|---|---|
| `execute factoryreset-for-central-` `management` | Keeps central management settings. |
| `execute factoryreset-for-central-` `management keepvmlicense` | Keeps central management settings and VM license. |
| `execute factoryreset2-for-central-` `management` | Keeps central management settings and network interface settings. |
| `execute factoryreset2-for-central-` `management keepvmlicense` | Keeps central management settings, network interface settings, and VM license. |

### Using ZTP Factory Reset CLI Templates

**To use ZTP Factory Reset CLI Templates:**

**1.** Create a model device on FortiManager. See Adding offline model devices on page 115. **2.** Create the ZTP Factory Reset CLI Template. **a.** Go to *Device Manager > Provisioning Templates*. **b.** Enable the *Show Advanced Scripts* toggle to display the *ZTP Factory Reset CLI Templates* category and creation option.

<!-- page 384 -->

**c.** Click *Create New > ZTP Factory Reset CLI Template*. **d.** Configure a name for the template. **e.** In the *Script Details* section, enter the preferred factory reset command to use. For example, `execute` `factoryreset2-for-centralmanagement`. **f.** Click *OK*.

**3.** Assign the ZTP Factory Reset CLI Template to the model device. **a.** In *Device Manager > Provisioning Templates*, select the ZTP Factory Reset CLI Template and select *Assign to Model Device* in the toolbar. **b.** Select the model device by adding it into the *Selected Entries* field, and then click *OK*.

<!-- page 385 -->

**4.** Enable *ZTP Factory Reset* on the model device. **a.** Go to *Device Manager > Device & Groups*. **b.** Right-click on the model device in the device table and select *Edit*. **c.** Enable the *ZTP Factory Reset* command. **d.** Click *OK*.

**5.** Connect the real FortiGate device to FortiManager to begin the ZTP process. When the physical FortiGate comes online and connects to FortiManager, the ZTP process starts and applies the model device configuration to the physical device. After enforcing the firmware version, FortiManager issues the factory reset command defined in the ZTP Factory Reset CLI Template.

<!-- page 386 -->

## NSX-T service templates

NSX-T Service templates allow you to manage multiple FortiGate VMs running on NSX-T by automatically applying VDOM, policy, and configuration settings to each VM that belongs on the same registered service.

There are two main use cases for this feature:

**1.** You need to deploy an additional VM in NSX-T. When a new VM is authorized in FortiManager, it has no configuration or policy. Using the NSX-T template, FortiManager automatically creates the VDOMs, links them to a policy package, and configures the service profile/VDOM association, log settings, etc. **2.** You need to change the existing configuration, for example adding a VDOM. FortiManager applies the same change to all VMs from the same service where the template is applied.

NSX-T templates can be created, cloned, deleted, and assigned in *Device Manager > Provisioning Templates* *> NSX-T Service Template*.

**To create a new NSX-T service template:**

**1.** Go to *Device Manager > Provisioning Templates > NSX-T Service Template*. **2.** Click *Create New* in the toolbar. **3.** In the *Create New Template* pane, type a name for the template. **4.** Adjust the settings as required.

| **NSXT Connector** | Select an NSX-T connector. See Creating VMware NSX-T connectors on page 943. After saving the template, this setting cannot be modified. |
|---|---|

<!-- page 387 -->

| **NSX-T Register Service** | Select NSX-t registered services. |
|---|---|
| **Firmware** | Select the template firmware device type. |
| **Description** | Enter a description for the NSX-T service template. |
| **VDOMs** | Click *Create New* to create a new VDOM in the template. See Create VDOMs in the NSX-T template on page 387. |
| **Service Chain** | Click *Create New* to create a new Service Chain in the template. See Create service chains in the NSX-T template on page 388. |

**5.** Click *OK* to save the template.

### Create VDOMs in the NSX-T template

**To create a new VDOM:**

**1.** When editing an NSX-T service template, click *Create New* under the *VDOMs* section. The *Create New VDOM* pane opens. **2.** Enter a name for the VDOM, and select a *Policy Package* from the dropdown which will be applied to the template. The *Virtual Wire Pair* will be automatically filled based on the VDOM name.

**3.** Dynamic interface mapping is mandatory to create a VDOM. Select the interface name and click *Edit* to configure the dynamic interface mapping for internal and external interfaces.

The dynamic interface dropdown will only show normalized interfaces that have a default mapping. The default mapping name must be the same as the name of the interface on the *Edit* *Interface* page. You can create new interfaces using the *+* icon in the dropdown.

<!-- page 388 -->

### Create service chains in the NSX-T template

**To assign an NSX-T service template to a device:**

**1.** Go to *Device Manager > Provisioning Templates > NSX-T Service Template*. **2.** Select a template to assign to managed devices. **3.** Right-click anywhere in the template list window, and select *Assign to Device* from the menu, or click *Assign to Device* from the toolbar above. **4.** Select the managed devices to which you want to assign the selected template from the *Available Entries* field, and move those entries to the *Selected Entries* field.

In order for a device to show up in the list it must meet the following conditions. **1.** The VDOM feature must be enabled on the FortiGate. **2.** The FortiGate platform type must match the one selected in the template. **3.** The NSX-T Service name should match with devices.

**5.** Once the template has been assigned to the device, you can install the changes using the *Install Wizard* at the top of the page.

## Export and import provisioning template configurations

Provisioning templates are available per-ADOM. Administrators can export templates and profiles as an unencrypted JSON file. The exported file can be edited offline, if needed, and imported to another FortiManager or ADOM.

**To export templates and import them to another FortiManager or ADOM:**

**1.** In the ADOM that contains the templates to export, go to *Device Manager > Provisioning Templates*. **2.** Click on the options icon next to *Provisioning Templates* in the tree menu, and click *Export Templates*.

The *Export Provisioning Templates* dialog displays.

<!-- page 389 -->

**3.** Select the template categories to export, and click *OK*.

The *Export Provisioning Templates* dialog displays the progress of the export by template category. **4.** When the export is complete, click *Finish*. The exported JSON file can be edited offline, if needed, before it is imported to another ADOM. **5.** Go to the second FortiManager and/or ADOM to import the template(s). **6.** In the ADOM, go to *Device Manager > Provisioning Templates*. **7.** Click on the options icon next to *Provisioning Templates* in the tree menu, and click *Import Templates*. The *Import Template* dialog displays. **8.** Drag and drop the exported JSON file in the *Upload Package* field, and click *OK*. The *Import* dialog displays the progress of the import by template category.

**9.** When the import is complete, click *Close*.

<!-- page 390 -->

The provisioning templates are now available to edit and assign in the ADOM.

## Viewing the CLI preview for provisioning templates

FortiManager includes the ability to preview CLI configuration changes for provisioning templates.

You can view the CLI preview for all provisioning template types, including: *Template Groups*, *IPsec Tunnel* *Templates*, *SD-WAN Templates*, *BGP Templates*, *SD-WAN Overlay Templates*, *System Templates*, *Static Route* *Templates*, *CLI Templates*, and *Threat Weight Templates*.

When a provisioning template includes CLI changes for multiple devices, you can select the device in the *Device* dropdown when previewing the CLI configuration. You can view the preview for both real and model devices.

If metadata variables are included in the template, the metadata variable names and not their resolved values are displayed in the preview.

**To view the CLI configuration preview for provisioning templates:**

**1.** Go to *Device Manager > Provisioning Templates*. Select a template type by choosing the corresponding tab. **2.** Right-click on a template, and choose *Preview CLI Configuration*. The *Preview CLI Configuration* window is displayed with the CLI configuration for the selected template.

**3.** When the provisioning template includes multiple devices, you can select a device from the *Device* dropdown. The CLI preview for the selected device is displayed in the content pane. **4.** In the *Preview CLI Configuration* window, you can search in the CLI using the search bar, and you can download the CLI preview by clicking the *Download* button.

<!-- page 391 -->

## Provisioning template revision control

FortiManager provisioning templates include revision control features that allows you to view the history of changes made a template or template group.

When a provisioning template is first created and each time that it is edited after that, the changes are recorded as a new revision that can be viewed while editing the provisioning template/template group.

Users can select a revision to view a JSON diff between a selected revision and the previous version, or select two revisions in the table to compare them.

Revisions can be permanently deleted from the table.

**To view provisioning template revisions:**

**1.** Go to *Device Manager > Provisioning Templates*. **2.** Select a template or template group category, and select a previously created template or template group. **3.** While editing a template/template group, the *Revision* section includes a list of all available revisions.

<!-- page 392 -->

**To view the diff between two revisions:**

**1.** Edit a template/template group and navigate to the *Revision* section. **2.** Select a revision from the template and click *View Diff* to view the difference between the selected revision and the previous one, or select two revisions in the list and click *View Diff* to compare the selected revisions.

**3.** The diff is displayed in the JSON format. While viewing the diff, the following options are available:

- **Download**: Download the diff as a text file.

- **Show Full Diff/Show Diff Only**: Toggle between displaying only the diff and displaying the full configuration. **4.** The following additional features are available for filter and navigation while viewing the diff:

- **Shortcuts**: Display the keyboard shortcuts you can use to interact with the diff.

- **Search**: Search for keywords in the diff.

- **Find Previous/Find Next**: Go to the previous/next match from your search.

- **Get Previous Diff/Get Next Diff**: Go to the previous/next change in the diff. **5.** Click *Close*.

<!-- page 393 -->

## Validate metadata variables in provisioning templates

Template validation can be used to determine if your provisioning template is producing the correct output based on the metadata variables used in the template.

For more information on using metadata variables in FortiManager, see ADOM-level metadata variables on page 617

**To validate the meta variables used in a provisioning template:**

**1.** Go to *Device Manager > Provisioning Templates*. **2.** Select your template type from the tab navigation menu (for example, *CLI*). **3.** Select a template from the table that is assigned to one or more devices. **4.** In the toolbar, click *More > Validate*. The *Validate CLI Template* dialog opens and displays each device to which the template is assigned. **5.** Click *Next* to begin the validation process.

**6.** The validation report runs and the results are displayed. When an error or warning is detected, information about the error is displayed in the *Status* column. The following features are available in the *Validation Results* table:

- Click a variable value in the table to edit the value.

- Click *Preview Script* to view the script that will be installed to the selected device.

<!-- page 394 -->

- Click *Re-validate* to run the validation again.
