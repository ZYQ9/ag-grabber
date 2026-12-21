---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "Extender Manager"
title: "Extender profiles"
pages: [1156, 1161]
---

# Extender profiles

<!-- page 1156 -->

Extender Manager profiles allow you to configure a FortiExtender device settings remotely. To configure the device settings, create a SIM profile and dataplan and then assign them to a profile template. After the template

<!-- page 1157 -->

is configured, you can assign it to a device.

This section contains the following topics:

- FortiExtender profiles on page 1157

- Using Fortinet recommended extender profiles on page 1159

## FortiExtender profiles

You can create custom FortiExtender profiles, assign a profile to a device, and view where a profile is used.

For more information, see the FortiExtender Administration Guide.

**To create a FortiExtender profile:**

**1.** Go to *FortiExtender > Extender Profiles > FortiExtender Profile*. **2.** In the toolbar click *Create New*. The *Create New FortiExtender Profile* page opens. **3.** Configure the profile settings:

| **Name** | Enter a name for the profile. |
|---|---|
| **Model** | Choose the model for this profile. |
| **Mode** | Select a mode from LAN Extension or WAN Extension. |
| **Data Plan** | Select a data plan from the list, or click *Create New* to create a new data plan, and click *OK*. |

**4.** Configure the Extender Management settings:

| **Management Access** | Select which types of management access you want to allow to the FortiExtender. |
|---|---|
| **FortiExtender Login** **Password** | Select if you want set a new FortiExtender login password, set it the default password, or leave the current password unchanged. |

**5.** If you selected *LAN Extension* mode, configure the following LAN extension settings:

| **Link load balance** | Select a link load balance strategy. • **Active Backup**: Has only one active connection that automatically switches to a backup connection if the primary fails. • **Load Balance**: Actively distributes traffic across multiple connections to optimize performance. |
|---|---|
| **IPsec interface** | Select an IPsec interface. |
| **IPsec interface IP/FQDN** | Enter an IPsec IPv4/FQDN. This is used to specify the external IP/FQDN when the FortiGate unit is behind a NAT device. |
| **FortiExtender uplink port** | Create and add an uplink port. |

| **Name** | Enter a name. |
|---|---|

<!-- page 1158 -->

| **Uplink port** | Select a FortiExtender uplink port. |
|---|---|
| **Weight** | For load balance strategy only. Enter a Weighted round robin weight parameter. |

| **FortiExtender downlink** | Create and add a downlink port. |
|---|---|

| **Name** | Enter a name. |
|---|---|
| **Interface** | Select a FortiExtender LAN extension downlink port. |
| **VLAN ID** | Enter a FortiExtender LAN extension downlink port VLAN ID (PVID). |

**6.** If you have selected *LAN Extension* mode and a *Model* which supports WiFi, configure WiFi settings. See FortiExtender SSIDs on page 1162. **7.** For each model, configure the following:

| **Default SIM** | Define which SIM card starts to work first. • **SIM1**: Use SIM #1 by default. • **SIM2**: Use SIM#2 by default. • **Carrier**: Assign a default SIM based on your preferred carrier. • **Lowest cost**: Assign a default SIM based on cost. |
|---|---|
| **SIM 1/2 PIN** | Enable/disable the SIM PIN. If enabled, you can change the PIN. |
| **GPS** | Enable/disable the FortiExtender GPS. |
| **Auto SIM Switch** | Select how you want to determine when the SIM switches: • **By disconnecting**: Switch based on cellular disconnections. You can set a threshold or time period in seconds. • **By signal**: Switch based on cellular signal quality. • **By data plan**: Switch when data usage has reached the data limit in the plan. |

**8.** Optionally, expand the *Advanced Options* menu to configure additional advanced options.

**To edit a FortiExtender profile:**

**1.** In the tree menu, select a profile and do one of the following:

- Double-click the profile to open it.

- In the toolbar, click *Edit*.

- Right-click the profile , and select *Edit* from the menu.

The *Edit FortiExtender Profile* window opens.

**2.** Edit the profile details, and click *OK*.

**To clone a FortiExtender profile:**

**1.** Go to *FortiExtender > Extender Profiles > FortiExtender Profile*. **2.** Select a profile. **3.** In the toolbar, click *Clone*, or right-click the profile and select *Clone* from the menu. The *Clone FortiExtender* *Profile* window opens.

<!-- page 1159 -->

**4.** Edit the profile *Name* and settings as required. **5.** Click *OK*.

**To assign a FortiExtender profile to a device:**

**1.** Go to *FortiExtender > Extender Profiles > FortiExtender Profile*. **2.** Select a profile. **3.** In the toolbar, click *Assign to Device*, or right-click the profile and select *Assign to Device* from the menu. The *Assign to Device* window opens. **4.** Click the *FortiExtenders* field, and select a device(s) from the list. **5.** Click *OK*.

**To view where a FortiExtender profile is used:**

**1.** Go to *FortiExtender > Extender Profiles > FortiExtender Profile*. **2.** Select a profile. **3.** In the toolbar, click *Where Used*, or right-click the profile and select *Where Used* from the menu. The *Where* *<profile_name> is used* window opens. **4.** (Optional) Click *Edit* to edit the device. **5.** (Optional) Click *View*, to view the device. **6.** Click *Close*.

**To import a FortiExtender profile:**

**1.** Go to *FortiExtender > Extender Profiles > FortiExtender Profile*. **2.** In the toolbar, click *Import*. The *Import FortiExtender Profile* window opens. **3.** Configure the profile settings.

| **Devices** | Select a device from the dropdown list. |
|---|---|
| **Profile on Device** | Choose a profile from the selected device. |
| **New Profile Name** | Enter a name for the new profile. |

**4.** Click *OK*.

**To delete a FortiExtender profile:**

**1.** Go to *FortiExtender > Extender Profiles > FortiExtender Profile*. **2.** Select a profile. **3.** In the toolbar click *Delete*, or right-click the profile and select *Delete* from the menu. The *Confirm Delete* window opens. **4.** Click *OK*.

## Using Fortinet recommended extender profiles

FortiManager includes factory default extender profiles recommended by Fortinet.

<!-- page 1160 -->

The Fortinet recommended profiles are based on Fortinet security best practices, and they are created based on the most relevant network topologies Fortinet sees with customer implementation. The configuration is validated by Fortinet field engineers and security experts.

The following Fortinet recommended extender profile is available:

- *Fortinet_Default_FEXT_Profile*

You can use recommended profiles by activating them from the *Extender Manager > Extender Profiles* menu in FortiManager and then configuring them to meet your requirements.

**To use Fortinet recommended extender profiles:**

**To use recommended FortiExtender templates:**

**1.** The recommended Extender Profile is shown in *Extender Manager > Extender Profiles* on the *FortiExtender* *Profile* tab. **2.** An extender profile can be created by activating the recommended FortiExtender profile. **a.** Right-click on the recommended FortiExtender profile and click *Activate*. **b.** Choose a model for the template. **c.** Enter a name for the FortiExtender profile and configure the remaining settings as needed.

**3.** The created extender profile can be assigned to an extender, then the user can deploy the settings. **a.** Right-click on a managed FortiExtender and click *Assign Profiles*. **b.** Select the configured FortiExtender Profile, and click *OK*.

<!-- page 1161 -->
