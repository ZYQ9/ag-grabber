---
product: "FortiAnalyzer"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/96349350-e847-11f1-831c-8acd96f18539/FortiAnalyzer-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/8.0.3/administration-guide"
chapter: "Administrators"
title: "Administrator profiles"
pages: [626, 634]
---

# Administrator profiles

<!-- page 626 -->

Administrator profiles are used to control administrator access privileges to devices or system features. Profiles are assigned to administrator accounts when an administrator is created. The profile controls access to both the FortiAnalyzer GUI and CLI.

There are the following predefined system profiles:

| **Restricted_User** | Restricted user profiles have no system privileges enabled, and have read-only access for all device privileges. |
|---|---|
| **Standard_User** | Standard user profiles have no system privileges enabled, and have read/write access for all device privileges. |
| **Super_User** | Super user profiles have all system and device privileges enabled. It cannot be edited. |

<!-- page 627 -->

> **CLI commands that require Super_User profiles** Some CLI commands which grant users some visibility or control across all ADOMs are only available to administrators with the Super_User permission profile. This includes but is not limited to the following commands: `execute fmscript {copy | list | run | run-task | showlog}` `execute fmpolicy ...` `clone-adom-object` `copy-adom-object` `install-config` `link-adom-object` `print-adom-database` `print-adom-object` `print-adom-package` `print-adom-package-assignment` `print-adom-policyblock` `print-device-database` `print-device-nonsync-config` `print-device-object` `promote-adom-object` `unlink-adom-object` `execute dmserver` `execute fmprofile` `execute reset adom-settings` `diagnose dvm adom list` `diagnose dvm device list` `diagnose fmupdate del-device` `diagnose fmupdate service-restart fds` `diagnose fmupdate service-restart fwm`

> **CLI commands that require Super_User profiles** Some CLI commands which grant users some visibility or control across all ADOMs are only available to administrators with the Super_User permission profile. This includes but is not limited to the following commands: `execute fmscript {copy | list | run | run-task | showlog}` `execute fmpolicy ...` `clone-adom-object` `copy-adom-object` `install-config` `link-adom-object` `print-adom-database` `print-adom-object` `print-adom-package` `print-adom-package-assignment` `print-adom-policyblock` `print-device-database` `print-device-nonsync-config` `print-device-object` `promote-adom-object` `unlink-adom-object` `execute dmserver` `execute fmprofile` `execute reset adom-settings` `diagnose dvm adom list` `diagnose dvm device list` `diagnose fmupdate del-device` `diagnose fmupdate service-restart fds` `diagnose fmupdate service-restart fwm`

| **No_Permission_User** | No permission user profiles have no system or device privileges enabled. |
|---|---|
| **Password_Change_User** | Password change user profiles can only change passwords using the CLI or API and have no access to the FortiAnalyzer GUI or other features. |

These profiles cannot be deleted, but standard and restricted profiles can be edited. New profiles can also be created as required. Only super user administrators can manage administrator profiles.

Go to *System Settings > Admin Profiles* to view and manage administrator profiles.

The following options are available:

| **Create New** | Create a new administrator profile. See Creating administrator profiles on page 631. |
|---|---|
| **Edit** | Edit the selected profile. See Editing administrator profiles on page 633. |
| **Clone** | Clone the selected profile. See Cloning administrator profiles on page 633. |
| **Delete** | Delete the selected profile or profiles. See Deleting administrator profiles on page 633. |
| **Search** | Search the administrator profiles list. |

<!-- page 628 -->

The following information is shown:

| **Name** | The name the administrator uses to log in. |
|---|---|
| **Type** | The profile type. |
| **Description** | A description of the system and device access permissions allowed for the selected profile. |

## Permissions

The below table lists the default permissions for the Super_User, Standard_User, and Restricted_User administrator profiles.

When *Read-Write* is selected, the user can view and make changes to the FortiAnalyzer system. When *Read-* *Only* is selected, the user can only view information. When *None* is selected, the user can neither view or make changes to the FortiAnalyzer system.

| **Setting** | **Predefined Administrator Profile** |
|---|---|

| **Super User** | **Standard User** | **Restricted User** |
|---|---|---|

| **System Settings** `system-setting` | Read-Write | None | None |
|---|---|---|---|
| **Administrative Domain** `adom-switch` | Read-Write | Read-Write | None |
| **Device Manager** `device-manager` | Read-Write | Read-Write | Read-Only |

| **Add/Delete/Edit Devices/Groups** `device-op` | Read-Write | Read-Write | None |
|---|---|---|---|

| **Log View/FortiView** `log-viewer` | Read-Write | Read-Write | Read-Only |
|---|---|---|---|
| **Incidents & Alerts** `event-management` | Read-Write | Read-Write | Read-Only |
| **Create & Update Incidents** `update-incidents` | Read-Write | Read-Write | None |
| **Triage Event** `triage-events` | Read-Write | Read-Write | None |
| **Execute Playbook** | Read-Write | Read-Write | None |

<!-- page 629 -->

| **Setting** | **Predefined Administrator Profile** |
|---|---|

| **Super User** | **Standard User** | **Restricted User** |
|---|---|---|

| `execute-playbook` |  |  |  |
|---|---|---|---|
| **Reports** `report-viewer` | Read-Write | Read-Write | Read-Only |
| **Run Report** `run-report` | Read-Write | Read-Write | None |
| **Fabric View** `fabric-viewer` | Read-Write | Read-Write | Read-Only |

> **CLI only settings**

| `device-wan-link-load-balance` | Read-Write | Read-Write | Read-Only |
|---|---|---|---|
| `device-ap` | Read-Write | Read-Write | Read-Only |
| `device-fortiswitch` | Read-Write | Read-Write | Read-Only |
| `adom-lock` | Read-Write | Read-Write | Read-Only |
| `device-policy-package-lock` | Read-Write | Read-Write | Read-Only |
| `extension-access` | Read-Write | Read-Write | None |
| `execute-playbook` | Read-Write | Read-Write | None |
| `script-access` | Read-Write | Read-Write | None |

For a description of each permission, see the FortiAnalyzer CLI Reference.

## Privacy Masking

Use *Privacy Masking* to help protect user privacy by masking user information. You can select which fields to mask. Masked fields show anonymous data. You can unmask and see the original data by entering the *Data* *Mask Key* that you specify in the administrator profile.

<!-- page 630 -->

When *Privacy Masking* is enabled in an administrator profile, the configured fields will be masked for those administrators. These administrators will have a *See Original Data* button in the banner, which they can use to unmask data when appropriate if they have the configured data mask key.

Administators with a *Privacy Masking*-enabled Admin Profile can download logs from *Log View*. However, the masked data is excluded from the output.

### Privacy Masking and GDPR

Privacy masking can be used to support compliance to the General Data Protection Regulation (GDPR). An Admin Profile can be created that masks all fields that may contain personal data relevant to the definitions of GDPR. The administrators assigned this profile can view the fields to perform their work in FortiAnalyzer, but the data will be anonymized. The anonymized data is different for each administrator and the anonymization is changed at each login to prevent opportunity for identification. When the anonymized data is required for processing, the administrator can use a data mask key to unmask the data. Only the selected data is unmasked, leaving all other masked data anonymized.

**To turn privacy masking on:**

**1.** In *System Settings > Admin Profiles*, create or edit a profile. **2.** Toggle *Privacy Masking* to *ON*. **3.** In the *Masked Data Fields* section, select the fields you want to mask. The fields you select are masked in all modules that display those fields, including reports generated by the administrator. If fields that must be masked are not available to select, they can be manually added using the CLI. For more information, see the FortiAnalyzer CLI Reference. **4.** In the *Data Mask Key* field, type the key that will allow users to unmask the data. **5.** In the *Data Unmasked Time* field, type the number of days the data is initially unmasked. You can enter a number between 0-365. Logs that are older than the number of days appear masked.

**To see the original, unmasked data:**

**1.** In any list showing masked data, click *See Original Data* in the banner and select *Screen Picker* or *Manual* *Input*. **2.** If you select *Screen Picker*, click a masked field in the current pane.

<!-- page 631 -->

The *Unmask Protected Data* dialog displays with the field you clicked already entered. If you select *Manual Input*, enter the *Masked Text*.

**3.** Enter the *Data Mask Key* that was configured in the Admin Profile and click *OK*. The original data appears in the *Unmasked Text* field.

## Creating administrator profiles

To create a new administrator profile, you must be logged in to an account with sufficient privileges, or as a super user administrator.

**To create a custom administrator profile:**

**1.** Go to *System Settings > Admin Profiles*. **2.** Click *Create New* in the toolbar. The *New Profile* pane is displayed. **3.** Configure the following settings:

| **Profile Name** | Enter a name for this profile. |
|---|---|
| **Description** | Optionally, enter a description for this profile. While not a requirement, a description can help to know what the profiles is for, or the levels it is set to. |
| **Permissions** | Select *None*, *Read Only*, or *Read-Write* access for the categories as required. |
| **Privacy Masking** | Enable/disable privacy masking. |

| **Masked Data Fields** | Select the fields to mask: *Destination Name*, *Source IP*, *Destination IP*, *User*, *Source Name*, *Email*, *Message*, and/or *Source MAC*. |
|---|---|
| **Data Mask Key** | Enter the data masking encryption key. You need the *Data* *Mask Key* to see the original data. |
| **Data Unmasked Time(0-** **365 Days)** | Enter the number of days the user assigned to this profile can see all logs without masking. |

<!-- page 632 -->

> The logs are masked if the time period in the *Log View* toolbar is greater than the number of days in the *Data Masked Time* field. • Only integers between 0-365 are supported. • Time frame masking does not apply to real time logs. • Time frame masking applies to custom view and drill-down data.

> • Only integers between 0-365 are supported. • Time frame masking does not apply to real time logs. • Time frame masking applies to custom view and drill-down data.

**4.** Click *OK* to create the new administrator profile.

**To apply a profile to an administrator:**

**1.** Go to *System Settings* > *Administrators*. **2.** Create a new administrator or edit an existing administrator. The *Edit Administrator* pane is displayed. **3.** From the *Admin Profile* list, select a profile. ADOM scoped admin profiles are only available when the *Administrative Domain* is *Specify* and the *Admin* *Profile* is *Single*.

## Creating administrator profiles for incident & alert management

Incident and alert profile permissions allow security analysts to access the *Incidents & Alerts* module while preventing them from making changes to configurations that will affect the SLA.

**To create an analyst profile:**

**1.** Go to *System Settings > Admin Profiles*. **2.** In the toolbar, click *Create New*. **3.** In the *Profile Name* field, give the profile a distinctive name such as, *Analyst*. **4.** Set *Incidents & Alerts* to *Read-Only*. **5.** Set one or more of the following settings to *Read-Write*.

| **Permission** | **Description** |
|---|---|
| **Create & Update Incidents** | Allows analysts to create and update incidents. |
| **Triage Event** | Allows analysts to acknowledge, comment, view logs, create new incidents, and add to existing incidents. |
| **Execute Playbook** | Allows analysts to view and run a playbook. |
| **Run Report** | Allows analysts to view, run, and export a report. |

**6.** Configure the other settings as required, and click *OK*.

<!-- page 633 -->

**To apply a profile to an administrator:**

**1.** Go to *System Settings > Administrators*. **2.** Create a new administrator or edit an existing administrator. The *Edit Administrator* pane is displayed. **3.** From the *Admin Profile* list, select a profile.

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

<!-- page 634 -->
