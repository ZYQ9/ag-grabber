---
product: "FortiManager"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/88744714-e847-11f1-831c-8acd96f18539/FortiManager-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/7.6.9/administration-guide"
chapter: "Administrators"
title: "Administrator profiles"
pages: [1153, 1165]
---

# Administrator profiles

<!-- page 1153 -->

Administrator profiles are used to control administrator access privileges to devices or system features. Profiles are assigned to administrator accounts when an administrator is created. The profile controls access to both the FortiManager GUI and CLI.

There are the following predefined system profiles:

| **Restricted_User** | Restricted user profiles have no system privileges enabled, and have read-only access for all device privileges. |
|---|---|
| **Standard_User** | Standard user profiles have no system privileges enabled, and have read/write access for all device privileges. |
| **Super_User** | Super user profiles have all system and device privileges enabled. It cannot be edited. |
|  | **CLI commands that require Super_User profiles** Some CLI commands which grant users some visibility or control across all ADOMs are only available to administrators with the Super_User permission profile. This includes but is not limited to the following commands: `execute fmscript {copy \| list \| run \| run-task \|` `showlog}` `execute fmpolicy ...` `clone-adom-object` `copy-adom-object` `install-config` `link-adom-object` `print-adom-database` `print-adom-object` `print-adom-package` `print-adom-package-assignment` `print-adom-policyblock` `print-device-database` `print-device-nonsync-config` `print-device-object` `promote-adom-object` `unlink-adom-object` `execute dmserver` `execute fmprofile` `execute reset adom-settings` `diagnose dvm adom list` `diagnose dvm device list` `diagnose fmupdate del-device` `diagnose fmupdate service-restart fds` `diagnose fmupdate service-restart fwm` |
| **Package_User** | Package user profile have read/write policy and objects privileges enabled, and have read-only access for system and other privileges. |
| **No_Permission_User** | No permission user profiles have no system or device privileges enabled. |
| **Password_Change_User** | Password change user profiles can only change passwords using the CLI or API and have no access to the FortiManager GUI or other features. |

<!-- page 1154 -->

These profiles cannot be deleted, but standard and restricted profiles can be edited. New profiles can also be created as required. Only super user administrators can manage administrator profiles. Package user administrators can view the profile list.

<!-- page 1155 -->

Go to *System Settings > Admin Profiles* to view and manage administrator profiles.

The following options are available:

| **Create New** | Create a new administrator profile. See Creating administrator profiles on page 1159. |
|---|---|
| **Edit** | Edit the selected profile. See Editing administrator profiles on page 1161. |
| **Clone** | Clone the selected profile. See Cloning administrator profiles on page 1161. |
| **Delete** | Delete the selected profile or profiles. See Deleting administrator profiles on page 1161. |
| **Search** | Search the administrator profiles list. |

The following information is shown:

| **Name** | The name the administrator uses to log in. |
|---|---|
| **Type** | The profile type*: System Admin*, *Restricted Admin*, or *ADOM Scoped Admin*. |
| **Description** | A description of the system and device access permissions allowed for the selected profile. |

## Permissions

The below table lists the default permissions for the Super_User, Standard_User, Restricted_User and Package_ User administrator profiles.

When *Read-Write* is selected, the user can view and make changes to the FortiManager system. When *Read-* *Only* is selected, the user can only view information. When *None* is selected, the user can neither view or make changes to the FortiManager system.

The *FortiView* setting is only available in the GUI when FortiAnalyzer features are disabled. The *Log View/FortiView*, *Incidents & Events*, *Create & Update Incidents*, *Triage Event*, *Reports*, and *Run Report* settings are only available in the GUI when FortiAnalyzer features are enabled. See FortiAnalyzer Features on page 45.

<!-- page 1156 -->

| **Setting** | **Predefined Administrator Profile** |
|---|---|

| **Super User** | **Standard** **User** | **Restricted User** | **Package User** |
|---|---|---|---|

| **System Settings** `system-setting` | Read-Write | None | None | Read-Only |
|---|---|---|---|---|
| **Administrative Domain** `adom-switch` | Read-Write | Read-Write | None | Read-Write |
| **FortiGuard Center** `fgd_center` | Read-Write | None | None | Read-Only |

| **License Management** `fgd-center-` `licensing` | Read-Write | None | None | Read-Only |
|---|---|---|---|---|
| **Firmware** **Management** `fgd-center-fmw-mgmt` | Read-Write | None | None | Read-Only |
| **Settings** `fgd-center-advanced` | Read-Write | None | None | Read-Only |

| **Device Manager** `device-manager` | Read-Write | Read-Write | Read-Only | Read-Write |
|---|---|---|---|---|

| **Add/Delete/Edit** **Devices/Groups** `device-op` | Read-Write | Read-Write | None | Read-Write |
|---|---|---|---|---|
| **Retrieve** **Configuration from** **Devices** `config-retrieve` | Read-Write | Read-Write | Read-Only | Read-Only |
| **Revert Configuration** **from Revision History** `config-revert` | Read-Write | Read-Write | Read-Only | Read-Only |
| **Delete Device** **Revision** `device-revision-` `deletion` | Read-Write | Read-Write | Read-Only | Read-Write |
| **Terminal Access** `term-access` | Read-Write | Read-Write | Read-Only | Read-Only |
| **Manage Device** **Configurations** `device-config` | Read-Write | Read-Write | Read-Only | Read-Write |

<!-- page 1157 -->

| **Setting** | **Predefined Administrator Profile** |
|---|---|

| **Super User** | **Standard** **User** | **Restricted User** | **Package User** |
|---|---|---|---|

| **Firmware Upgrades** `device-fwm-profile` | Read-Write | Read-Write | Read-Only | Read-Write |
|---|---|---|---|---|
| **Provisioning** **Templates** `device-profile` | Read-Write | Read-Write | Read-Only | Read-Write |
| **Assign Templates to** **Devices** `device-assignment` | Read-Write | Read-Write | Read-Only | Read-Write |
| **SD-WAN** `device-wan-link-` `load-balance` | Read-Write | Read-Write | Read-Only | Read-Write |
| **Script Access** `script-access` | Read-Write | Read-Write | None | Read-Write |
| **Execute Script** `script-run` | Read-Write | Read-Write | None | Read-Write |

| **Policy & Objects** `policy-objects` | Read-Write | Read-Write | Read-Only | Read-Write |
|---|---|---|---|---|

| **Global Policy** **Packages & Objects** `global-policy-` `packages` | Read-Write | Read-Write | None | Read-Write |
|---|---|---|---|---|
| **Assign from Global** **ADOM** `assignment` | Read-Write | None | None | Read-Only |
| **Policy Packages &** **Objects** `adom-policy-` `packages` | Read-Write | Read-Write | Read-Only | Read-Write |
| **Policy Check** `consistency-check` | Read-Write | Read-Write | Read-Only | Read-Only |
| **Edit Installation** **Targets** `set-install-targets` | Read-Write | Read-Write | Read-Only | Read-Write |
| **IPS Objects** `ips-objects` | Read-Write | Read-Write | Read-Only | Read-Write |

<!-- page 1158 -->

| **Setting** | **Predefined Administrator Profile** |
|---|---|

| **Super User** | **Standard** **User** | **Restricted User** | **Package User** |
|---|---|---|---|

| **Edit Policy** **IPS Attributes** `policy-ips-attrs` | Read-Write | Read-Write | Read-Only | Read-Write |
|---|---|---|---|---|

| **Lock/Unlock ADOM** `adom-lock` | Read-Write | Read-Write | Read-Only | Read-Write |
|---|---|---|---|---|
| **Lock/Unlock Device/Policy** **Package** `device-policy-package-lock` | Read-Write | Read-Write | Read-Only | Read-Write |
| **Install Policy Package or Device** **Configuration** `deploy-management` | Read-Write | Read-Write | Read-Only | Read-Write |
| **Import Policy Package** `import-policy-packages` | Read-Write | Read-Write | Read-Only | Read-Write |
| **Interface Mapping** `intf-mapping` | Read-Write | Read-Write | Read-Only | Read-Write |
| **AP Manager** `device-ap` | Read-Write | Read-Write | Read-Only | Read-Write |
| **FortiSwitch Manager** `device-fortiswitch` | Read-Write | Read-Write | Read-Only | Read-Write |
| **Extender Manager** `device-fortiextender` | Read-Write | Read-Write | Read-Only | Read-Write |
| **VPN Manager** `vpn-manager` | Read-Write | Read-Write | Read-Only | Read-Write |
| **Extension Access** `extension-access` | Read-Write | Read-Write | None | Read-Only |
| **FortiView** `log-viewer` | Read-Write | Read-Write | Read-Only | Read-Only |
| **Log View/FortiView** `log-viewer` | Read-Write | Read-Write | Read-Only | Read-Only |
| **Incidents & Events** `event-management` | Read-Write | Read-Write | Read-Only | Read-Only |
| **Create & Update Incidents** `update-incidents` | Read-Write | Read-Write | None | None |

<!-- page 1159 -->

| **Setting** | **Predefined Administrator Profile** |
|---|---|

| **Super User** | **Standard** **User** | **Restricted User** | **Package User** |
|---|---|---|---|

| **Triage Event** `triage-events` | Read-Write | Read-Write | None | None |
|---|---|---|---|---|
| **Reports** `report-viewer` | Read-Write | Read-Write | Read-Only | Read-Only |
| **Run Report** `run-report` | Read-Write | Read-Write | None | None |
| **Fabric View** `fabric-viewer` | Read-Write | Read-Write | Read-Only | Read-Only |

> **CLI only settings**

| `ips-lock` | Read-Write | Read-Write | Read-Only | Read-Write |
|---|---|---|---|---|

For a description of each permission, see the FortiManager CLI Reference.

### Remote GUI access

The Remote GUI Access toggle can be enabled to grant administrators with the specified Admin Profile the ability to remotely access managed FortiGate devices. By default, this setting is enabled for the Super_User profile and is disabled when creating a new profile. See Remotely access a managed FortiGate on page 253.

## Creating administrator profiles

To create a new administrator profile, you must be logged in to an account with sufficient privileges, or as a super user administrator.

**To create a custom administrator profile:**

**1.** Go to *System Settings > Admin Profiles*. **2.** Click *Create New* in the toolbar. The *New Profile* pane is displayed. **3.** Configure the following settings:

| **Profile Name** | Enter a name for this profile. |
|---|---|
| **Description** | Optionally, enter a description for this profile. While not a requirement, a description can help to know what the profiles is for, or the levels it is set to. |
| **Type** | Select the type of profile: *System Admin*, *Restricted Admin*, or ADOM Scoped Admin. The ADOM Scoped Admin profile limits administrators to managing administrators within their own ADOM. When *ADOM* *Scoped Admin* is selected, you must set the *System Settings* permission to *None* if the administrators should not have access to global settings. |
| **Permission** | Select which permissions to enable from *Web Filter* , *Application* *Control*, and *Intrusion Prevention*. This option is only available when *Type* is *Restricted Admin*. See Restricted administrators on page 1131 for information. |

| **Allow to Install** | Allows restricted administrators to install Web Filters, Intrusion Prevention, and Application Control profiles. See Installing profiles as a restricted administrator on page 1151. |
|---|---|

| **Permissions** | Select *None*, *Read Only*, or *Read-Write* access for the categories as required. This option is only available when *Type* is *System Admin*. This option is not available when *Type* is *Restricted*. |
|---|---|
| **Privacy Masking** | Enable/disable privacy masking. This option is only available when FortiAnalyzer features are enabled. |

| **Masked Data Fields** | Select the fields to mask: *Destination Name*, *Source IP*, *Destination IP*, *User*, *Source Name*, *Email*, *Message*, and/or *Source MAC*. |
|---|---|
| **Data Mask Key** | Enter the data masking encryption key. You need the *Data Mask* *Key* to see the original data. |
| **Data Unmasked Time** **(0-365 Days)** | Enter the number of days the user assigned to this profile can see all logs without masking. The logs are masked if the time period in the *Log View* toolbar is greater than the number of days in the *Data Masked Time* field. • Only integers between 0-365 are supported. • Time frame masking does not apply to real time logs. • Time frame masking applies to custom view and drill-down data. |

<!-- page 1160 -->

**4.** Click *OK* to create the new administrator profile.

**To apply a profile to an administrator:**

**1.** Go to *System Settings* > *Administrators*. **2.** Create a new administrator or edit an existing administrator. The *Edit Administrator* pane is displayed. **3.** From the *Admin Profile* list, select a profile.

<!-- page 1161 -->

ADOM scoped admin profiles are only available when the *Administrative Domain* is *Specify* and the *Admin* *Profile* is *Single*.

## Editing administrator profiles

To edit an administrator profile, you must be logged in to an account with sufficient privileges, or as a super user administrator. The profile's name cannot be edited. The *Super_User* profile cannot be edited, and the predefined profiles cannot be deleted.

**To edit an administrator:**

**1.** Go to *System Settings > Admin Profiles*. **2.** Double-click on a profile, right-click on a profile and then select *Edit* from the menu, or select the profile then click *Edit* in the toolbar. The *Edit Profile* pane opens. **3.** Edit the settings as required, and then select *OK* to apply the changes.

## Cloning administrator profiles

To clone an administrator profile, you must be logged in to an account with sufficient privileges, or as a super user administrator.

**To edit an administrator:**

**1.** Go to *System Settings > Admin Profiles*. **2.** Right-click on a profile and select *Clone* from the menu, or select the profile then click *Clone* in the toolbar. The *Clone Profile* pane opens. **3.** Edit the settings as required, and then select *OK* to apply the changes.

## Deleting administrator profiles

To delete a profile or profiles, you must be logged in to an account with sufficient privileges, or as a super user administrator. The predefined profiles cannot be deleted.

**To delete a profile or profiles:**

**1.** Go to *System Settings > Admin Profiles*. **2.** Select the profile or profiles you need to delete. **3.** Click *Delete* in the toolbar, or right-click and select *Delete*. **4.** Select *OK* in the confirmation box to delete the profile or profiles.

<!-- page 1162 -->

## Role-based access control for provisioning templates and scripts example

In the following example, there are two administrator levels: *Level 1* and *Level 2*. *Level 1* administrators are tasked with the creation and maintenance of provisioning templates and scripts, whereas *Level 2* administrators are responsible for the assignment and installation of those scripts/templates to FortiGate devices, but should not have access to make changes to the script or template itself.

In order to create administrative profiles that can be applied to *Level 1* and *Level 2* administrators to grant them the appropriate capabilities, the following permissions are used:

| **Provisioning Templates** | This permission determines an administrators ability to create, edit, delete and assign provisioning templates to devices. • When set to *Read-Write*, administrators can create, edit, and delete provisioning templates. • When set to *Read-Only*, administrators can only view existing provisioning templates in read-only mode. |
|---|---|
| **Assign to Device** | This permission determines an administrators ability to assign provisioning templates to devices. • When set to *Read-Write*, administrators can assign provisioning templates to devices. • When set to *Read-Only*, administrators cannot assign provisioning templates to devices. |
| **Script Access** | This permission determines an administrators ability to create, edit, delete, and assign scripts. • When set to *Read-Write*, administrators can create, edit, delete and assign scripts. • When set to *Read-Only*, administrators can only view existing scripts in read-only mode. |
| **Execute Script** | This permission determines an administrators ability to assign and execute scripts: • When set to *Read-Write*, administrators can execute scripts on devices. • When set to *Read-Only*, administrators cannot execute scripts. |

The functioning of the permissions above will only work when other permissions related to the desired task are also set to the appropriate permission level. For example, in order to execute scripts against the *Device Database* or *Remote FortiGate Directly (via* *CLI)*, you must also set the *Manage Device Configurations* permission to *Read-Write*.

For example, the following permissions can be used for the *Level 1* administrator to allow them to manage provisioning templates and scripts without being able to assign and execute them:

- **Provisioning Template**: Read-Write

- **Assign to Device**: Read-Only

- **Script Access**: Read-Write

<!-- page 1163 -->

- **Execute Script**: Read-Only

The following permissions can be used for the *Level 2* administrator to allow them to have read-only access to provisioning templates and scripts but allow them to assign/execute them:

- **Provisioning Template**: Read-Only

- **Assign to Device**: Read-Write

- **Script Access**: Read-Only

<!-- page 1164 -->

- **Execute Script**: Read-Write

Using this combination of permissions for each administrator profile can ensure that *Level 1* administrators have full access to configure and modify provisioning template and scripts, and *Level 2* administrators retain only essential access required to install templates and execute scripts.

<!-- page 1165 -->
