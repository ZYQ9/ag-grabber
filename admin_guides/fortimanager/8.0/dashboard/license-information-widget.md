---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "Dashboard"
title: "License Information widget"
pages: [84, 91]
---

# License Information widget

<!-- page 84 -->

The *License Information* widget displays the number of devices connected to the FortiManager.

| **VMS License** | VM license information and status. Click the *Add License* button to log in to FortiCloud and activate an add- on license. See Activating add-on licenses on page 86. Click the *Upload License* button to upload a new VM license file. This field is only visible for FortiManager VM. The *Duplicate* status appears when users try to upload a license that is already in use. Additionally, the following message will be displayed in the Notifications: *Duplicate License has been found! Your VM license will expire in XX* *hours (Grace time: 24 hours)* Users will have 24 hours to upload a valid license before the duplicate license is blocked. |
|---|---|
| **ADOM License** | ADOM license information and status. For Hardware models, the default number of ADOMs can be found in the Release Notes on docs.fortinet.com. |
| **FortiCloud** | License registration status with FortiCloud. Displays *Not Registered* or *Registered*. When *FortiCloud* displays *Not Registered*, a *Register Now* link is available. You can click the *Register Now* link to register the device or VM license with FortiCloud. See Registering with FortiCloud on page 85. |
| **FortiAI License** | FortiAI license information and status. See FortiAI on page 975. |
| **FortiGuard** |  |

| **VM Meter Service** | The license status. |
|---|---|

<!-- page 85 -->

|  | Click the purchase button to go to the Fortinet Customer Service & Support website, where you can purchase a license. |
|---|---|
| **Server Location** | The locations of the FortiGuard servers, either global or US only. Click the edit icon to adjust the location. Changing the server location will cause the FortiManager to reboot. |

> **Management**

| **Device/VDOMs** | The total number of devices and VDOMs connected to the FortiManager and the total number of device and VDOM licenses. |
|---|---|
| **FortiGates/Logging** **Devices** | The number of connected FortiGates and other logging devices. |
| **FortiAPs** | The number of connected FortiAPs. |
| **FortiSwitches** | The number of connected FortiSwitches. |

| **Logging** | This section is only shown when *FortiAnalyzer Features* is enabled. For more information, see FortiAnalyzer features on page 46. |
|---|---|

| **Device/VDOMs** | The total number of devices and VDOMs connected to the FortiManager and the total number of device and VDOM licenses. |
|---|---|
| **GB/Day** | The gigabytes per day of logs allowed and used for this FortiManager. Click the show details button to view the GB per day of logs used for the previous 6 days. FortiManager displays a warning after exceeding the quota for more than 7 days, and it is recommended that you review your daily logging or upgrade your license to accommodate the extra logs. The GB/Day log volume can be viewed per ADOM through the CLI using: `diagnose fortilogd logvol-adom <name>`. |

> **Update Server**

| **AntiVirus and IPS** | The IP address and physical location of the Antivirus and IPS update server. |
|---|---|
| **Web and Email Filter** | The IP address and physical location of the web and email filter update server. |
| **FortiClient Update** | The IP address and physical location of the FortiClient update server. |

## Registering with FortiCloud

Register your device with FortiCloud to receive customer services, such as firmware updates and customer support.

To view a list of registered devices, go to the Fortinet Technical Support site (https://support.fortinet.com/), and use your FortiCloud credentials to log in. Go to *Asset* > *Manage/View Products*.

<!-- page 86 -->

See also Activating VM licenses on page 22.

**To register a FortiManager device:**

**1.** Go to *Dashboard*. **2.** In the *License Information* widget, click *Register Now* for FortiCloud. The registration dialog opens. **3.** Enter the device details. **4.** Click *OK*. FortiManager connects to FortiCloud and registers the device. A confirmation message appears at the top of the content pane, and the *Status* field changes to *Registered*.

## Activating add-on licenses

If you have purchased an add-on license and have a FortiCloud account, you can use the *License Information* widget to activate an add-on license. You will need the contract registration code to activate the license.

After you enter the contract registration code for the license, FortiManager communicates with FortiCloud to activate the license.

**To purchase a new license:**

**1.** Go to the Fortinet Technical Support site at https://support.fortinet.com/. **2.** Log in by using your FortiCloud account credentials. **3.** Purchase a license. You will receive an email from Fortinet with a PDF attachment that includes a contract registration code.

**To add a license:**

**1.** Go to *Dashboard*. **2.** In the *License Information* widget, beside the *VM License* option, click the *Add License* button. The *Add License* dialog box is displayed.

**3.** Complete the following options, and click *OK*: **a.** In the *Account ID/Email* box, type the email for your FortiCloud account. **b.** In the *Password* box, type the password for your FortiCloud account.

<!-- page 87 -->

**c.** In the *Registration Code* box, enter the contract registration code for the add-on license. The *License Agreement* is displayed.

**4.** Accept the license agreement: **a.** Read the license agreement. **b.** Select the *I have read and accept the terms in the License Agreement* checkbox. **c.** Click *OK*. The *Restart Device* dialog box is displayed.

**5.** Click *Restart Now* to apply the license. FortiManager restarts, and the license is applied. **6.** Go to *Dashboard > License Information* widget. The *VM License* option displays *Valid <license name>*.

<!-- page 88 -->

## Understanding license count rules

License count rules for FortiManager-VM, Cloud (Fortinet, Azure, or AWS), and Hardware:

| **VDOM disabled** | 1 FortiGate = 1 license. |
|---|---|
| **VDOM enabled** | 1 VDOM = 1 license. **Excluded VDOMs** The Global VDOM and Admin type VDOMs are not counted towards the license count. See Excluded VDOMs on page 88. |

> **Excluded VDOMs** The Global VDOM and Admin type VDOMs are not counted towards the license count. See Excluded VDOMs on page 88.

| **VDOM enabled but no** **VDOMs** | root = 1 license. |
|---|---|
| **FortiGate in HA mode** | No license count for secondary FortiGate. |
| **Unregistered device in root** **ADOM** | 1 unregistered device = 1 license. Hidden devices are not counted. |
| **FortiGate with FMGC** **entitlement** | • FortiManager-VMs *do not* include FortiGate devices with FMGC entitlements in the license count. • FortiManager hardware devices (for example, FortiManager 3900E) *do* include FortiGate devices with FMGC entitlements in the license counts. |
| **FortiAnalyzer managed by** **FortiManager** | FortiAnalyzer is added to the device count. In addition, FortiManager and FortiAnalyzer synchronize the ADOM device list with each other, and synchronized devices are included in the license count on each of FortiManager and FortiAnalyzer. |
| **FortiSASE** | Each FortiSASE connector = 1 license. |

FortiAP, FortiSwitch, and FortiExtender are not included in the license count. For more information see the Fortinet Product Matrix.

### Excluded VDOMs

When VDOMs are enabled:

- The Global VDOM is not included in the license count. *Admin* type VDOMs are not included in the license count. Only *Traffic* type VDOMs are counted.

- 

In the following example, *root* and *vd_001* are *Traffic* VDOMs (the default configuration). FortiManager counts both of these VDOMs toward the license count.

<!-- page 89 -->

If *root* is changed to an *Admin* VDOM and *vd_001* remains a *Traffic* VDOM, FortiManager counts only *vd_001* toward the license count. The *root* VDOM is not counted.

## License expiration

This topic explains what occurs when a license used on FortiManager has expired.

You can see the current status of FortiManager licenses in the license information widget. See License Information widget on page 84.

<!-- page 90 -->

| **License type** | **Expiration impact** |
|---|---|
| **FortiManager VM** |  |

| **Trial License** **(Evaluation)** | Expiration impact not applicable. The trial license is free, limited, and non- expiring. It is available with a FortiCare account. Only one free trial per product, per account, can be active at a time. For more information, see the FortiManager VM Trial License Guide. |
|---|---|
| **VMS** **(Subscription)** | FortiManager can no longer manage devices or provide update services. |
| **VM (Perpetual)** | Expiration impact not applicable. The perpetual license does not expire. |

| **FortiCare Support** | FortiCare services included with *FortiCare Elite* or *FortiCare Premium* are suspended, including *Firmware & General Updates*, *Enhanced Support* coverage, and object updates from FortiGuard. |
|---|---|

| **Firmware** **& General Updates** `FMWR` | Firmware upgrades across major/minor versions (for example 7.4.0 to 7.6.0) are suspended. Mandatory upgrades to the latest patch release within the current major/minor version are enforced to receive critical security updates. |
|---|---|
| **Enhanced Support** `ENHN` | Access to FortiCare support services are suspended. FortiCare support is included as part of either your FortiCare Premium or FortiCare Elite subscription. |

| **FortiAI Assistant Subscription** `AISN` | Access to the FortiAI assistant is restricted and you can not access the assistant chat to prompt it with questions or commands. |
|---|---|

The table below displays the name of the licenses as found in FortiCare and the FortiManager GUI and CLI.

| **FortiCare** | **License Information widget** | **CLI*** |
|---|---|---|
| VM License | VMS License | VMLS VM license |
| ADOM Subscription** | ADOM License** | Not visible |
| Enhanced Support | Not visible | ENHN Enhanced Support |
| Firmware & General Updates | Not visible | FMWR Firmware & General Updates |
| Telephone Support | Not visible | COMP Telephone Support |
| Hardware Coverage | Not visible | Not visible |
| FortiAI Subscription | FortiAI License | AISN FortiAI Subscription |

*The licenses can be viewed in the FortiManager CLI using the following commands:

- `diagnose fmupdate dbcontract`

** Only displayed for the subscription VM license type. This option is not visible for perpetual licenses.

<!-- page 91 -->

License expiration dates are different when viewed from the FortiManager (GUI or CLI) or from FortiCloud. This occurs for the following reasons:

- FortiCloud displays the actual contract expiration date.

- The FortiManager GUI/CLI displays the expiration date including a 3 day grace period. The grace period is designed to prevent service disruption. To avoid any risk of service disruption, always plan to renew licenses before the actual expiration date shown in FortiCloud. This ensures continuous entitlement coverage and uninterrupted functionality across all licensed services.
