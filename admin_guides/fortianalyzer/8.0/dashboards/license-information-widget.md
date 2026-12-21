---
product: "FortiAnalyzer"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/96349350-e847-11f1-831c-8acd96f18539/FortiAnalyzer-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/8.0.3/administration-guide"
chapter: "Dashboards"
title: "License Information widget"
pages: [71, 82]
---

# License Information widget

<!-- page 71 -->

The *License Information* widget displays the number of devices connected to the FortiAnalyzer.

<!-- page 72 -->

| **VMS License** | VM license information and status. Click the *Add License* button to log in to FortiCloud and activate an add-on license. See Activating add-on licenses on page 76. Click the *Upload License* button to upload a new VM license file. This field is only visible for FortiAnalyzer VM. The *Duplicate* status appears when users try to upload a license that is already in use. Additionally, the following message will be displayed in the Notifications: *Duplicate License has been found! Your VM license will expire in XX hours* *(Grace time: 24 hours)* Users will have 24 hours to upload a valid license before the duplicate license is blocked. |
|---|---|
| **ADOM License** | ADOM license information and status. For Hardware models, the default number of ADOMs can be found in the Release Notes on docs.fortinet.com. For FortiAnalyzer-VM Subscription licenses, 5 ADOMs are included. They are non-stackable. Additional ADOMs can be purchased with an ADOM subscription license. |
| **FortiCloud** | License registration status with FortiCloud. Displays *Not Registered* or *Registered*. When *FortiCloud* displays *Not Registered*, a *Register Now* link is available. You can click the *Register Now* link to register the device or VM license with FortiCloud. See Registering with FortiCloud on page 74. If registered, you can enable/disable remote access from FortiCloud. See Enabling remote access from FortiCloud on page 74 |
| **FortiAI License** | FortiAI license information and status. See FortiAI on page 444. |
| **FortiGuard** |  |

| **FortiTIP** | The license status. For more information, see FortiTIP service integration on page 396. |
|---|---|
| **Indicators of** **Compromise** **Service** | The license status. Click the purchase button to go to the Fortinet Customer Service & Support website, where you can purchase a license. |
| **Outbreak** **Detection Service** | The license status. For more information, see Outbreak Alerts on page 391. |
| **Security** **Automation** | The license status. Click the purchase button to go to the Fortinet Customer Service & Support website, where you can purchase a license. |
| **Industrial Security** **Service** | The license status. Click the purchase button to go to the Fortinet Customer Service & Support website, where you can purchase a license. |
| **Security Rating** **Update** | The license status. Click the purchase button to go to the Fortinet Customer Service & Support website, where you can purchase a license. |
| **Storage Connector** **Service** | The license status. Click the purchase button to go to the Fortinet Customer Service & Support website, where you can purchase a license. |
| **Server Location** | The locations of the FortiGuard servers, either global or US only. Click the edit icon to adjust the location. Changing the server location will cause the FortiAnalyzer to reboot. |

| **Security Operations** | The license status. |
|---|---|
| **Logging** |  |

| **Device/VDOMs** | The total number of devices and VDOMs connected to the FortiAnalyzer and the total number of device and VDOM licenses. |
|---|---|
| **GB/Day** | The gigabytes per day of logs allowed and used for this FortiAnalyzer. Click the show details button to view the GB per day of logs used for the previous 6 days. FortiAnalyzer displays a warning after exceeding the quota for more than 7 days, and it is recommended that you review your daily logging or upgrade your license to accommodate the extra logs. The GB/Day log volume can be viewed per ADOM through the CLI using: `diagnose fortilogd logvol-adom <name>`. |

| **Storage Connector Service** | The cloud storage license status. Displays usage statistics as well as the license expiration date when a valid license is present. |
|---|---|

<!-- page 73 -->

<!-- page 74 -->

|  | Click the purchase button to go to the Fortinet Customer Service & Support website, where you can purchase a license. |
|---|---|
| **Update Server** |  |

| **AntiVirus and IPS** | The IP address and physical location of the Antivirus and IPS update server. |
|---|---|
| **Web and Email** **Filter** | The IP address and physical location of the web and email filter update server. |
| **FortiClient Update** | The IP address and physical location of the FortiClient update server. |

## Registering with FortiCloud

Register your device with FortiCloud to receive customer services, such as firmware updates and customer support.

To view a list of registered devices, go to the Fortinet Technical Support site (https://support.fortinet.com/), and use your FortiCloud credentials to log in. Go to *Asset* > *Manage/View Products*.

See also Activating VM licenses on page 20.

**To register a FortiAnalyzer device:**

**1.** Go to *Dashboards > Status*. **2.** In the *License Information* widget, click *Register Now* for FortiCloud. The registration dialog opens. **3.** Enter the device details. **4.** Click *OK*. FortiAnalyzer connects to FortiCloud and registers the device. A confirmation message appears at the top of the content pane, and the *Status* field changes to *Registered*.

## Enabling remote access from FortiCloud

Enable remote access to your device from FortiCloud.

The device must be registered with FortiCloud to enable remote access.

You cannot enable remote access from FortiCloud if the FortiAnalyzer is managed by a FortiManager. You must disable the management before enabling remote access.

For a FortiAnalyzer high availability (HA) cluster, only the primary unit needs to register and enable remote access from FortiCloud.

<!-- page 75 -->

**To enable remote access from FortiCloud using the GUI:**

**1.** Go to *Dashboards > Status*. **2.** In the *License Information* widget, click the edit icon for *Allow Access from FortiCloud*. The *Cloud Management* dialog displays. **3.** Enable *Allow Access from FortiCloud*. **4.** In the *Password* field, enter the password for the FortiCloud account the device is registered to. The *Serial Number* and FortiCloud *Account ID/Email* are automatically populated. **5.** Click *OK*.

**To enable remote access from FortiCloud using the CLI:**

**1.** Enter the following command to set central management to `cloud-management`:

```
config system central-management
   set type cloud-management
```

If the `central management` type is set to `fortimanager` (default) or `none`, remote access from FortiCloud will be disabled. **2.** Enter the following command to log in to FortiCloud:

```
execute cloud-remote-access login <id> <password> <domain> <email confirm>
```

## Enabling remote access for SOCaaS

With the *SOCaaS Managed FortiAnalyzer* service, the SOC analysts can remotely access your on-premise FortiAnalyzer to review configuration and logs. The SOC analysts will use this information to provide insight, recommendations, and remediation support. You must enable remote access for SOCaaS from your on-premise FortiAnalyzer.

To enable remote access for SOCaaS, the on-premise FortiAnalyzer must:

- be registered in FortiCloud,

- have a valid SOCaaS remote access Service (SOCA) license,

- and have remote access from FortiCloud enabled.

To check the SOCA license status, enter the following command in the FortiAnalyzer CLI:

```
diagnose license list
```

Once remote access for SOCaaS is enabled, a `socaas-service-admin` administrator account is automatically created with the *Super_User* admin profile. This is the admin account that will be used by the SOC analysts when remotely accessing the on-premise FortiAnalyzer.

**To enable remote access for SOCaaS from the GUI:**

**1.** Go to *Dashboards > Status*. **2.** In the *License Information* widget, click the edit icon for *Allow Access from FortiCloud*. The *Cloud Management* dialog displays. *Allow Access from FortiCloud* must be enabled. **3.** Enable *Allow Access for SOCaaS*. **4.** Click *OK*.

<!-- page 76 -->

A dialog confirms that you are about to grant the Fortinet SOCaaS team permission to remotely operate and manage the FortiAnalyzer unit. **5.** In the dialog, click *OK* to confirm the change.

**To enable remote access for SOCaaS using the CLI:**

```
config system central-management
   set type cloud-management
   set socaas-remote-access enable
end
```

Note that to enable remote access from FortiCloud (`type` = `cloud-management`), you must be signed into FortiCloud. You can sign into FortiCloud using the following command:

```
execute cloud-remote-access login <id> <password> <domain> <email confirm>
```

## Activating add-on licenses

If you have purchased an add-on license and have a FortiCloud account, you can use the *License Information* widget to activate an add-on license. You will need the contract registration code to activate the license.

After you enter the contract registration code for the license, FortiAnalyzer communicates with FortiCloud to activate the license.

**To purchase a new license:**

**1.** Go to the Fortinet Technical Support site at https://support.fortinet.com/. **2.** Log in by using your FortiCloud account credentials. **3.** Purchase a license. You will receive an email from Fortinet with a PDF attachment that includes a contract registration code.

**To add a license:**

**1.** Go to *Dashboards > Status*. **2.** In the *License Information* widget, beside the *VM License* option, click the *Add License* button. The *Add License* dialog box is displayed. **3.** Complete the following options, and click *OK*: **a.** In the *Account ID/Email* box, type the email for your FortiCloud account. **b.** In the *Password* box, type the password for your FortiCloud account. **c.** In the *Registration Code* box, enter the contract registration code for the add-on license. The *License Agreement* is displayed.

<!-- page 77 -->

**4.** Accept the license agreement: **a.** Read the license agreement. **b.** Select the *I have read and accept the terms in the License Agreement* checkbox. **c.** Click *OK*. The *Restart Device* dialog box is displayed.

**5.** Click *Restart Now* to apply the license. FortiAnalyzer restarts, and the license is applied. **6.** Go to *Dashboard > License Information* widget. The *VM License* option displays *Valid <license name>*.

<!-- page 78 -->

## Migrating FortiAnalyzer-VM licenses

You can apply a VM subscription license (VM-S) on top of an existing FortiAnalyzer-VM license, allowing you to migrate your FortiAnalyzer-VM (perpetual) to the VM-S (subscription) model. FortiAnalyzer will use the new license's serial number and notify all connected FortiGate models of the change.

Alternatively, you can migrate an existing subscription license to a perpetual license using the same process.

**To migrate a license:**

**1.** Download your new subscription license file from FortiCare, which includes the new serial number. **2.** In the FortiAnalyzer-VM CLI, run the following command:

```
execute migrate serial-number-list <new serial number>
```

After running the command, OFTP will automatically restart. **3.** After a short wait, run the following command in the FortiAnalyzer CLI to ensure that each FortiGate is connected to the FortiAnalyzer.

```
diagnose test application oftpd 3
```

**4.** Install the new license file through the FortiAnalyzer GUI. FortiAnalyzer will automatically reboot once the license file has been added. **5.** After the FortiAnalyzer reboots, use the following CLI commands on FortiAnalyzer to verify that FortiGate devices are able to connect and send logs, and check that the new serial number and license information has been migrated on FortiAnalyzer.

```
diagnose test application oftp 3
diagnose debug vminfo
get system status
```

## License expiration

This topic explains what licenses are available for FortiAnalyzer and what occurs when they expire.

You can see the current status of FortiAnalyzer licenses in the license information widget. See License Information widget on page 71.

| **License type** | **Expiration impact** |
|---|---|
| **FortiAnalyzer VM** |  |

| **Trial License** **(Evaluation)** | Expiration impact not applicable. The trial license is free, limited, and non- expiring. It is available with a FortiCare account. Only one free trial per product, per account, can be active at a time. For more information, see the FortiAnalyzer VM Trial License Guide. |
|---|---|

<!-- page 79 -->

| **License type** | **Expiration impact** |
|---|---|

| **VMS** **(Subscription)** | You will not be able to login to the FortiAnalyzer GUI. Instead, you will be prompted to upload a device license. You can login to the CLI, but you will not be able to run most critical commands. The CLI will display a critical error when you attempt to run these commands. For example: `FAZVM64 # diagnose fortilogd lograte` `Critical error: command 'diag.fortilogd' is not permitted if no` `valid license` `No permission to 'diag fortilogd'` `FAZVM64 # diagnose fortilogd msgstat` `Critical error: command 'diag.fortilogd' is not permitted if no` `valid license` `No permission to 'diag fortilogd'` `FAZVM64 # config system admin setting` `Critical error: command 'system.admin.setting' is not permitted if` `no valid license` `No permission to 'config system.admin.setting'` `FAZVM64 # config system interface` `(interface)# edit port1` `(port1)# next` Incoming logs will still be stored, but you will not be able to access them on FortiAnalyzer. If the FortiAnalyzer VM's license expires for an HA member, the unlicensed member will no longer be connected in the HA cluster. The configuration sync status is `negotiating` for the unlicensed member. You will not be able to show the HA status from the unlicensed member. |
|---|---|
| **VM (Perpetual)** | Expiration impact not applicable. The perpetual license does not expire. |
| **License type** | **Expiration impact** |

> The serial number prefix (first six characters) distinguishes if the FortiAnalyzer VM has a perpetual or subscription license: • Perpetual: FAZ-VM# • Subscription: FAZVMS# To migrate VM licenses, see Migrating FortiAnalyzer-VM licenses on page 78.

> The serial number prefix (first six characters) distinguishes if the FortiAnalyzer VM has a perpetual or subscription license: • Perpetual: FAZ-VM# • Subscription: FAZVMS# To migrate VM licenses, see Migrating FortiAnalyzer-VM licenses on page 78.

| **FortiCare Support** | FortiCare services included with *FortiCare Elite* or *FortiCare Premium* are suspended, including *Firmware & General Updates*, *Enhanced Support* coverage, and object updates from FortiGuard. |
|---|---|

| **Firmware** **& General Updates** `FMWR` | Firmware upgrades across major/minor versions (for example 7.4.0 to 7.6.0) are suspended. Mandatory upgrades to the latest patch release within the current major/minor version are enforced to receive critical security updates. The following objects are tied to the *Firmware & General Updates* contract and cannot be downloaded from FortiGuard when the contract is expired. • FortiGate metadata (NIDS) • Internet Service Database (FFDB) • GeoIP (GEIP) • Safeguarding (ESDB) |
|---|---|
| **Enhanced Support** `ENHN` | Access to FortiCare support services are suspended. FortiCare support is included as part of either your FortiCare Premium or FortiCare Elite subscription. |

| **FortiAI Assistant** **Subscription** `AISN` | Access to the FortiAI assistant is restricted and you can not access the assistant chat to prompt it with questions or commands. |
|---|---|
| **FortiGuard** | Access to features with the existing objects already retrieved from FortiGuard is still available; however, FortiAnalyzer will no longer receive updates or new objects from FortiGuard. |

| **FortiTIP** `TIPE` | Hyperlinks to outbreaks or threat intel are no longer accessible through the FortiAnalyzer GUI. |
|---|---|
| **Indicators of** **Compromise** **Service** `PBDS` | Indicators of compromise are still identified using the existing TIDB package on the FortiAnalyzer. The updated TIDB packages will not be downloaded by FortiAnalyzer. |
| **Outbreak** **Detection Service** | *Outbreaks Alerts* still displays alerts already received from FortiGuard and existing outbreak alert handlers and reports remain in the FortiAnalyzer. |
| **License type** | **Expiration impact** |

| `FOAS` | New alerts are not added to the *Outbreak Alerts* pane and new outbreak alert handlers and reports will not be downloaded from FortiGuard. |
|---|---|
| **Security** **Automation** `SOAR` | Previously downloaded content pack objects, including reports, handlers, log parsers, and playbooks, remain on the FortiAnalyzer. These objects will not be updated from FortiGuard and new content pack objects will not be added. |
| **Industrial Security** **Service** `ISSS` | OT information already received in FortiAnalyzer will still be visible in FortiAnalyzer dashboards and reports. Further OT information will not be added to FortiAnalyzer. |
| **Security Rating** **Update** `FGSA` | Security rating information already received in FortiAnalyzer will still be visible in FortiAnalyzer dashboards and reports. Further security rating information will not be added or updated in FortiAnalyzer. |
| **Storage Connector** **Service** `SCPC` | FortiAnalyzer can no longer be configured to forward logs to cloud storage. The logs already on the cloud storage will still be available. |

<!-- page 80 -->

<!-- page 81 -->

The table below displays the name of the licenses as found in FortiCare and the FortiAnalyzer GUI and CLI.

| **FortiCare** | **License Information widget** | **CLI*** |
|---|---|---|
| VM License | VMS License | VMLS VM license |
| ADOM Subscription** | ADOM License** | Not visible |
| Enhanced Support | Not visible | ENHN Enhanced Support |
| Firmware & General Updates | Not visible | FMWR Firmware & General Updates |
| Telephone Support | Not visible | COMP Telephone Support |
| Hardware Coverage | Not visible | Not visible |
| FortiAI Subscription | FortiAI License | AISN FortiAI Subscription |

> **FortiGuard**

| FortiTIP Enterprise Subscription | FortiTIP | TIPE FortiTIP Service |
|---|---|---|
| FortiGuard IOC | Indicators of Compromise Service | PBDS post breach detection / FortiGuard IOC |
| FAZ Outbreak Alert Service | Outbreak Detection Service | FOAS FAZ Outbreak Alert Service |
| FortiAnalyzer Security Automation | Security Automation | SOAR SOAR and SIEM bundle service / FortiAnalyzer Security Automation |
| FortiGuard OT Security Service | Industrial Security Service | ISSS FortiGuard OT Security Service |
| **FortiCare** | **License Information widget** | **CLI*** |
| FortiGuard Attack Surface Security Service | Security Rating Update | FGSA FortiGuard Attack Surface Security Service |
| Not visible | Storage Connector Service | SCPC cloud storage service |
| Not visible | Not visible | FRVS Vulnerability Management |

<!-- page 82 -->

*The licenses can be viewed in the FortiAnalyzer CLI using the following commands:

- `diagnose license list`

- `diagnose fmupdate dbcontract`

** Only displayed for the subscription VM license type. This option is not visible for perpetual licenses.

License expiration dates are different when viewed from the FortiAnalyzer (GUI or CLI) or from FortiCloud. This occurs for the following reasons:

- FortiCloud displays the actual contract expiration date.

- The FortiAnalyzer GUI/CLI displays the expiration date including a 3 day grace period. The grace period is designed to prevent service disruption. To avoid any risk of service disruption, always plan to renew licenses before the actual expiration date shown in FortiCloud. This ensures continuous entitlement coverage and uninterrupted functionality across all licensed services.
