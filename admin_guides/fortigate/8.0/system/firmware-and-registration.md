---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "System"
title: "Firmware & Registration"
pages: [4203, 4261]
---

# Firmware & Registration

<!-- page 4203 -->

The *Firmware & Registration* page allows administrators to manage the firmware running on all supported devices, including FortiGate, FortiAP, FortiSwitch, and FortiExtender devices. You can upgrade individual devices or all devices. Supports Security Fabric and non-Security Fabric devices.

From the *Firmware & Registration* page, administrators can also authorize, deauthorize, and register devices.

<!-- page 4204 -->

The *Firmware & Registration* page displays a summary of devices that includes:

- Total number of devices and how many devices of each type

- Upgrade status of all devices

- Device name

- Device status

- Registration status

- Firmware version and maturity level

- Upgrade status

If the *Firmware & General Updates* (FMWR) license is invalid or the FortiGate appliance has reached End of Support (EOS), the FortiGate will enforce an automatic update to the latest patch of the current minor version. A valid FMWR license is required to update to the next minor or major version; without it, the FortiGate cannot be upgraded to these versions. See Required firmware upgrades for FortiGates with invalid support contracts or that have reached EOES on page 4226.

From the *Firmware & Registration* page, you can:

| Upgrade all | Click *Upgrade all* and choose whether to upgrade all devices, extension devices, FortiAPs, FortiSwitches, or FortiExtenders. Available for Security Fabric and non- Security Fabric devices. See Upgrading all devices on page 4216. |
|---|---|
| Upgrade | Select one or more FortiGate, FortiAP, FortiSwitch, or FortiExtender devices to display and click the *Upgrade* button. Available for Security Fabric and non-Security Fabric devices. See Upgrading individual devices on page 4212. |
| Register | Select one or more devices to display and click the *Register* button. Use to register selected devices to FortiCare. See Registering devices on page 4219. The FortiGate, and then its service contract, must be registered to have full access to Fortinet Customer Service and Support, and FortiGuard services. The FortiGate can be registered in either the FortiGate GUI or the FortiCloud support portal. The service contract can be registered from the FortiCloud support portal. See also Registering FortiGate on page 41. |
| Authorization | Select one or more devices to display and click the *Authorization* or *Deauthorize* buttons. Use to authorize, deauthorize, or reject selected devices. See Authorizing devices on page 4239. |
| Reports | After a successful upgrade, view the firmware upgrade report. It compares statistics and configurations before and after a firewall upgrade. See Viewing firmware upgrade reports on page 4235. |

Before upgrading FortiGate firmware, it is recommended to learn about firmware updates, firmware maturity levels, Special Technical Support (STS) firmware, and selected availability (SA) versions. See About firmware installations on page 4205 and Firmware labels on page 4206.

This section also includes the following topics:

<!-- page 4205 -->

- Enabling automatic firmware upgrades on page 4221 Firmware upgrade notifications on page 4241

- 

- Downloading a firmware image on page 4241

- Testing a firmware version on page 4242

- Installing firmware from system reboot on page 4243

- Restoring from a USB drive on page 4246

- Using controlled upgrades on page 4247

- Downgrading individual device firmware on page 4247

- Downloading the EOS support package for supported Fabric devices on page 4250

- How the FortiGate firmware license works on page 4253

- Enhanced firmware upgrade management for extension devices on page 4257

## About firmware installations

Fortinet periodically releases new FortiGate firmware to include new features and resolve important issues. After successful registration of your FortiGate unit, firmware updates are available from FortiGuard and from the Fortinet Customer Service & Support website. See Registering FortiGate on page 41 for more information.

The following RSS feed can be used to monitor firmware updates and FIPS/FIPS-CC firmware releases: https://support.fortinet.com/rss/firmware.xml

If the *Firmware & General Updates* (FMWR) license is invalid or the FortiGate appliance has reached End of Support (EOS), the FortiGate will enforce an automatic update to the latest patch of the current minor version. A valid FMWR license is required to update to the next minor or major version; without it, the FortiGate cannot be upgraded to these versions. See Required firmware upgrades for FortiGates with invalid support contracts or that have reached EOES on page 4226.

Installing a new firmware image replaces the current antivirus and attack definitions, along with the definitions included with the firmware release that is being installing. After you install new firmware, make sure that the antivirus and attack definitions are up to date.

It is recommended to back up your configuration before making any firmware changes. You will be prompted to back up your configuration as part of the upgrade process. See also Configuration backup and restore on page 4555.

Before you install any new firmware, follow the below steps:

**1.** Understand the maturity level of the current and target firmware releases to help you determine whether to upgrade. See Firmware maturity levels on page 4206. See also Selected availability (SA) versions on page 4211. **2.** Review the Release Notes for a new firmware release. **3.** Review the Supported Upgrade Paths. **4.** Download a copy of the currently installed firmware, in case you need to revert to it. See Downloading a firmware image on page 4241 and Downgrading individual device firmware on page 4247 for details.

<!-- page 4206 -->

**5.** Have a plan in place in case there is a critical failure, such as the FortiGate not coming back online after the update. This could include having console access to the device (Connecting to the CLI on page 80), ensuring that your TFTP server is working (Installing firmware from system reboot on page 4243), and preparing a USB drive (Restoring from a USB drive on page 4246). **6.** Back up the current configuration, including local certificates. The upgrade process prompts you to back up the current configuration. See also Configuration backup and restore on page 4555 for details. **7.** Test the new firmware until you are satisfied that it applies to your configuration. See Testing a firmware version on page 4242 and Using controlled upgrades on page 4247 for details.

Installing new firmware without reviewing release notes or testing the firmware may result in changes to settings and unexpected issues.

Only FortiGate admin users and administrators whose access profiles contain system read and write privileges can change the FortiGate firmware.

## Firmware labels

Fortinet uses the following labels to communicate important information about the version of FortiOS firmware running on FortiGate:

| Maturity level | Identifies whether the firmware includes new, major features in addition to bug fixes and vulnerability patches. See Firmware maturity levels on page 4206. |
|---|---|
| Special Technical Support | Identifies a non-GA build of firmware issued by Fortinet support. See Special Technical Support firmware on page 4209. |
| Selected Availability | Identifies a special build of firmware issued by Fortinet to use for a long time. See Selected availability (SA) versions on page 4211. |

### Firmware maturity levels

Starting with FortiOS 7.2.0, released FortiOS firmware images use tags to indicate the following maturity levels:

- The *Feature* tag indicates that the firmware release includes new features. It can also include bug fixes and vulnerability patches where applicable.

- The *Mature* tag indicates that the firmware release includes no new, major features. Mature firmware will contain bug fixes and vulnerability patches where applicable.

Administrators can use the tags to identify the maturity level of the current firmware in the GUI or CLI.

Administrators can view the maturity level of each firmware image that is available for upgrade on the *Firmware* *& Registration* page. When upgrading from mature firmware to feature firmware, a warning message is displayed.

<!-- page 4207 -->

**To view maturity levels for firmware in the GUI:**

**1.** Go to *Dashboard > Status*. The *Firmware* field in the *System Information* widget displays the version with build number and either *(Mature)* or *(Feature)*. The following is an example of firmware with the *(Mature)* tag:

The following is an example of firmware with the *(Feature)* tag:

**2.** Go to *System > Firmware & Registration*. The *Firmware Version* column displays the version with build number and either *(Mature)* or *(Feature)*.

**3.** Select a device and click *Upgrade*. The *FortiGate Upgrade* pane is displayed.

<!-- page 4208 -->

- Click the *Latest* tab to view the latest available firmware version with its maturity level.

- Click the *All Upgrades* tab to view all available firmware versions and their maturity levels. A gray box around the version number and the label *Feature* identifies feature firmware version. A green box around the version with the label *Mature* identifies a mature firmware version.

**4.** Select a version and click *Confirm and Backup Config*. When the firmware version is a feature release, a warning is displayed; click *Confirm Switch to Feature* *Maturity*.

<!-- page 4209 -->

**To view maturity levels for firmware in the CLI:**

In this example, the `Version` field includes `.F` to indicate that the maturity level is feature:

```
# get system status
Version: FortiWiFi-81F-2R-POE v7.2.4,build1396,230131 (GA.F)
...
```

In this example, the `Version` field includes `.M` to indicate that the maturity level is mature:

```
# get system status
Version: FortiWiFi-81F-2R-POE v7.0.10,build0450,230221 (GA.M)
...
```

### Special Technical Support firmware

Special Technical Support firmware was formerly known as Top3 builds. When Special Technical Support (STS) firmware is running on FortiGate instead of General Availability (GA) firmware, it is labeled as STS in the FortiOS GUI and CLI, and warning messages about the risks are displayed. STS builds are signed by Fortinet.

This example shows how to use the FortiOS GUI and CLI to identify when FortiGate is running an STS build of firmware.

The STS firmware warning message does not apply to FIPS-CC certified builds. FIPS-CC certified builds (non-GA) are categorized as STS builds, which means that the warning message might be displayed upon login even though, unlike STS builds, FIPS-CC certified builds are available to all customers and the warning does not apply.

See also BIOS-level signature and file integrity checking on page 4489.

**To view an STS build in the GUI:**

**1.** Log in to FortiOS. A warning message is displayed.

**2.** Click *I Understand The Risk* to acknowledge the warning and complete the login process. **3.** View the STS build label and warnings:

- Go to *Dashboard > Status > System Information* widget to view the red (STS) label in the *Firmware* field, for example, *7.4.1 build4291 (STS)*.

<!-- page 4210 -->

- Hover over the FortiGate name on the left corner of the banner to display a tooltip. The *Version* fields displays *(STS)*, for example, *7.4.1 build4295 (STS)*.

- Click *admin* on the top-right of the banner to display a menu. The *(STS)* label appears at the end of the version, for example, *7.4.1 build4295 (STS)*.

- Hover over the exclamation mark beside *STS* on the top-right of the banner. A *Special Technical* *Support (STS) firmware installed* warning is displayed.

**To view an STS build in the CLI:**

**1.** Log in to the CLI. The console prints the following warning message:

```
Login: admin
Password
******WARNING: This is a Special Technical Support (STS) firmware.******
STS firmware is issued by Fortinet to select customers in order to provide features and fixes
that are not yet generally available. Plesae use caution when running STS firmware in
production and consult with authorized Fortinet support personnel regarding configuration
changes, fabric integration, and firmware upgrades.
Welcome!
```

<!-- page 4211 -->
**2.** Get the system status. In this example, the STS build is identified by (STS) and a certified firmware signature.

```
# get system status
Version: FortiGate-201F v7.4.1,build4295,230817 (STS)
Security Level: 2
Firmware Signature: certified
...
```

### Selected availability (SA) versions

A selected availability (SA) version and label identifies special builds that are provided to customers to use for a long time. The SA version uses an odd number as the minor version and a four digit number for the patch version. The SA version and label are visible in the GUI and CLI.

SA builds are dual-signed by the Fortinet CA and a third-party CA.

In the following example, special build 0107 is based on FortiOS 7.4.0 build 8016 and is labeled *v7.5.0107* *build8016 (SA)*.

**To view the SA version and label in the GUI:**

**1.** Go to *Dashboard > Status > System Information*. The *Firmware* option displays the SA version and label of *v7.5.0107 build8016 (SA)*.

**2.** On the top-right of the banner, click *<administrator name>*, such as *admin*. The SA version and label is displayed.

**3.** On the top-left corner of the banner, click the FortiGate name. A tooltip displays the SA version and label.

<!-- page 4212 -->

**To view the SA version and label in the CLI:**

```
# get system
 status
Version: FortiGate-2600F v7.4.0,build8016,230711 (SA)
SA Version: v7.5.0107,build8016
Security Level: 0
Firmware Signature: certified
...
```

The `SA Version` is displayed as `v7.5.0107, build8016`.

## Upgrading individual devices

On the *System > Firmware & Registration* page, select one or more supported devices to display the *Upgrade* button. Supported devices include FortiGate, FortiAP, FortiExtender, or FortiSwitch. Click the *Upgrade* button to open the *FortiGate Upgrade* wizard and complete the following steps:

- Choose Upgrade Type

- Select Firmware

- Choose Schedule

- Review

**To upgrade individual device firmware in the GUI:**

**1.** Log in to the FortiGate GUI as an administrative user. **2.** Go to *System > Firmware & Registration*. **3.** Select one or more devices, and click *Upgrade* to open the *FortiGate Upgrade* wizard. The following devices and scenarios are supported:

- Select one or more FortiGate devices.

- Select one or more FortiAP devices.

- Select one or more FortiExtender devices.

- Select one or more FortiSwitch devices.

- Select a mix of FortiAP, FortiExtender, and/or FortiSwitch devices. When upgrading non-FortiGate devices, the wizard opens at the *Select Firmware* step. **4.** If the *Choose Upgrade Type* step is displayed, select *FortiGate only* then click *Next*.

<!-- page 4213 -->

**5.** For the *Select Firmware* step: **a.** Select firmware from one of the following tabs:

| *Recommended* | Displays the recommended firmware from FortiGuard. When FortiGate is running the latest firmware from FortiGuard, the following message is displayed: *The firmware is up to date*. |
|---|---|
| *All Upgrades* | Displays all available firmware from FortiGuard. When FortiGate is running the latest firmware from FortiGuard, the following message is displayed: *No upgrades available*. |
| *All Downgrades* | Displays all available firmware downgrades from FortiGuard. Downgrading the firmware is not recommended. See Downgrading individual device firmware on page 4247. |
| *File Upload* | Upload a firmware file that you previously downloaded from the Fortinet Customer Service & Support website. See Downloading a firmware image on page 4241. |

**b.** If the selected firmware version spans multiple builds in the upgrade path, choose one of the following options:

| *Follow upgrade path* | Automatically upgrade FortiGate to each firmware in the upgrade path before upgrading to the selected version. Recommended. FortiGate automatically completes the upgrades, including any required reboots, by downloading the chosen firmware directly from FortiGuard. |
|---|---|
| *Directly update to v<version* *and build number>* | Bypass the upgrade path to immediately upgrade FortiGate to the selected firmware. A warning message is displayed: *Upgrading to* *FortiOS v<version and build number> directly may result in the loss of* *configuration*. |

Information about the selected firmware is displayed for you to consider. For example, when upgrading from mature firmware to feature firmware, a warning message appears about the maturity level of the selected firmware for the upgrade. See Firmware maturity levels on page 4206 for more information.

<!-- page 4214 -->

**c.** Click *Next*. **6.** For the *Choose Schedule and Backup Config Settings* step: **a.** Choose a schedule:

| *Immediate* | Select to start the upgrade immediately after completing the *FortiGate Upgrade* wizard. |
|---|---|
| *Specify* | Select to schedule a date and time to start the upgrade after completing the *FortiGate Upgrade* wizard. |

Scheduling an upgrade using a manually uploaded file is only available for FortiGate devices that have physical disk storage.

- If the FortiGate has a disk, *File Upload* upgrades can be scheduled for it and its extension units both in the GUI and using the Security Fabric.

- If the FortiGate does not have a disk, *File Upload* upgrades cannot be scheduled for it or its extension units.

**b.** Choose how to protect the configuration backup:

| *Encrypt sensitive* *information only* | Passwords, certificates, etc. will be encrypted with the password of your choosing. Configuration can be restored with the same password. |
|---|---|
| *Encrypt entire configuration* *file* | The entire configuration file will be encrypted with the password of your choosing. Configuration can be restored with the same password. |

See Backing up the configuration on page 4556 for more information.

<!-- page 4215 -->

**c.** Enter a password, and enter it again to confirm it. **d.** Click *Next* to proceed to the *Review* step. **7.** For the *Review* step, review the upgrade plan, and click *Confirm and Backup Config* to proceed. The *Confirm* dialog box is displayed. **8.** Click *Yes* to start the upgrade. The *Important* dialog box is displayed. **9.** Read the information and click *Close*. **10.** Use the *Firmware Upgrade* tray to monitor upgrade progress. The FortiGate unit backs up the current configuration to the management computer, uploads the firmware image file, upgrades to the new firmware version, and restarts. This process takes a few minutes.

**To upgrade individual device firmware in the CLI:**

**1.** Make sure that the TFTP server is running. **2.** Copy the new firmware image file to the root directory of the TFTP server. **3.** Log in to the CLI. **4.** Ping the TFTP server to ensure that the FortiGate can connect to it:

```
# execute ping <tftp_ipv4>
```

**5.** Enter the following command to copy the firmware image from the TFTP server to the FortiGate unit:

```
# execute restore image tftp <filename> <tftp_ipv4>
```

The FortiGate unit responds with the message:

```
This operation will replace the current firmware version!
Do you want to continue? (y/n)
```

**6.** Type `y`. The FortiGate unit uploads the firmware image file, verifies the signature of the firmware image, and determines the firmware maturity level. When you are upgrading to a feature firmware image, you are asked to confirm whether to continue with the upgrade. When you proceed with the upgrade, the upgrade image is installed and FortiGate restarts. This process takes a few minutes.

```
  Please wait...
  Connect to tftp server 172.16.200.55 ...
  ##############################################################################
  Get image from tftp server OK.
  Verifying the signature of the firmware image.
  Warning: Upgrading to an image with Feature maturity notation.
  Image file uploaded is marked as a Feature image, are you sure you want to upgrade?
  Do you want to continue? (y/n)y
  Please confirm again. Are you sure you want to upgrade using uploaded file?
  Do you want to continue? (y/n)y
  Checking new firmware integrity ... pass
  Please wait for system to restart.
  Firmware upgrade in progress ...
Done.
The system is going down NOW !!
```

<!-- page 4216 -->
**7.** Reconnect to the CLI. **8.** Update the antivirus and attack definitions:

```
# execute update-now
```

## Upgrading all devices

On the *System > Firmware & Registration* page, use the *Upgrade all* button to upgrade firmware on all supported devices. Supported devices include FortiGate, FortiAP, FortiExtender, and FortiSwitch, and the option is available for Security Fabric and non-Security Fabric devices.

Click the *Upgrade all* button and choose what device types to upgrade. The *FortiGate Upgrade* wizard opens to help you complete the following steps:

- Choose Upgrade Type

- Select Firmware

- Choose Schedule

- Review

During a full Fabric upgrade, FortiGate upgrades devices by groups in the following order:

**1.** PoE PD (Power over Ethernet Powered Devices) **2.** PoE PSE (Power Source Equipment) and non-PoE devices **3.** FortiGate itself

Group 2 (PoE PSE and non-POE devices) waits until group 1 (PoE PD) finishes upgrading to new firmware before starting its upgrade.

Once all upgrades are complete, and the FortiGate is back up, it verifies that all devices are using the new firmware version before labeling the upgrade as done.

**To upgrade all device firmware in the GUI:**

**1.** Log in to the FortiGate GUI as an administrative user. When you are upgrading the Security Fabric, you must log in to the root FortiGate. **2.** Go to *System > Firmware & Registration*, click *Upgrade all*, and select one of the following options:

| *Upgrade all > Devices* | Upgrades all devices, including FortiGate, FortiAP, FortiSwitch, and FortiExtender devices. |
|---|---|
| *Upgrade all > Extension devices* | Upgrades all FortiAP, FortiSwitch, and FortiExtender devices. |
| *Upgrade all > FortiAPs* | Upgrades all FortiAP devices. |
| *Upgrade all > FortiExtenders* | Upgrades all FortiExtender devices. |
| *Upgrade all > FortiSwitches* | Upgrades all FortiSwitch devices. |

<!-- page 4217 -->

The *FortiGate Upgrade* wizard opens to the *Choose Upgrade Type* step.

**3.** On the *Choose Upgrade Type* step, select *Full Fabric upgrade*, and click *Next* to proceed to the *Select* *Firmware* step. **4.** For the *Select Firmware* step: **a.** Select firmware from one of the following tabs:

| *Recommended* | Displays the recommended firmware from FortiGuard. When the devices are running the latest firmware from FortiGuard, the following message is displayed: *The firmware is up to date*. |
|---|---|
| *All Upgrades* | Displays all available firmware from FortiGuard. When the devices are running the latest firmware from FortiGuard, the following message is displayed: *No upgrades available*. |
| *All Downgrades* | Displays all available firmware downgrades from FortiGuard. Downgrading the firmware is not recommended. See Downgrading individual device firmware on page 4247. |

On managed FortiAP, FortiExtender, and FortiSwitch devices, the upgrade adheres to the respective compatibility matrix information maintained on the FortiGuard Distribution Network (FDN).

**b.** If the selected firmware version spans multiple builds in the upgrade path, choose one of the following options:

<!-- page 4218 -->

| *Follow upgrade path* | Automatically upgrade to each firmware in the upgrade path before upgrading to the selected version. Recommended. FortiGate automatically completes the upgrades, including any required reboots, by downloading the chosen firmware directly from FortiGuard. |
|---|---|
| *Directly update to v<version* *and build number>* | Bypass the upgrade path to immediately upgrade FortiGate to the selected firmware. A warning message is displayed: *Upgrading to* *v<version and build number> directly may result in the loss of* *configuration*. |

Information about the selected firmware is displayed for you to consider. For example, when upgrading from mature firmware to feature firmware, a warning message appears about the maturity level of the selected firmware for the upgrade. See Firmware maturity levels on page 4206 for more information. **c.** Click *Next* to proceed to the *Choose Schedule* step. **5.** For the *Choose Schedule* step: **a.** Choose a schedule:

| *Immediate* | Select to start the upgrade immediately after completing the *FortiGate Upgrade* wizard. |
|---|---|
| *Specify* | Select to schedule a date and time to start the upgrade after completing the *FortiGate Upgrade* wizard. |

The configuration is backed up when the upgrade is scheduled, not when the upgrade occurs. If configuration changes are made after the upgrade is scheduled but before the upgrade occurs, those changes will not be saved in the configuration backup.

Scheduling an upgrade using a manually uploaded file is only available for FortiGate devices that have physical disk storage.

- If the FortiGate has a disk, *File Upload* upgrades can be scheduled for it and its extension units both in the GUI and using the Security Fabric.

- If the FortiGate does not have a disk, *File Upload* upgrades cannot be scheduled for it or its extension units.

**b.** Click *Next* to proceed to the *Review* step. **6.** For the *Review* step, review the upgrade plan, and click *Confirm and Backup Config* to proceed. The *Confirm* dialog box is displayed. **7.** Click *Yes* to start the upgrade. The *Important* dialog box is displayed. **8.** Read the information and click *Close*. **9.** Use the *Firmware Upgrade* tray to monitor upgrade progress. The FortiGate unit backs up the current configuration to the management computer, uploads the firmware image file, upgrades to the new firmware version, and restarts. This process takes a few minutes.

**To upgrade all device firmware in the CLI:**

The following options are available in `execute federated-upgrade <option>`:

<!-- page 4219 -->

| **Option** | **Description** |
|---|---|
| `cancel` | Cancel the currently configured upgrade. |
| `initialize` | Set up a federated upgrade. |
| `status` | Show the current status of a federated upgrade. |
| `restart` | Restart the currently configured federated upgrade. |

The `config system federated-upgrade` command is read-only. Attempting to configure federated upgrade using the `config` command will show the following error message:

```
Federated upgrade cannot be configured directly.
Please use 'execute federated-upgrade ...' to configure.
```

## Registering devices

All Fortinet devices (FortiGates, FortiAPs, and FortiSwitches) that are in the same Security Fabric can be registered to the same FortiCare account at the same time, as opposed to having to register each device individually.

**To register devices from the Firmware & Registration page:**

**1.** On the Fabric root FortiGate, go to *System > Firmware & Registration*. The *Registration Status* column shows whether or not a device has been registered to FortiCare.

**2.** Click *Register All*. **3.** Fill in the *Device registration* pane, adding all of the unregistered devices in the *Devices* field.

<!-- page 4220 -->

If the root FortiGate device is already registered, the *Email* address will already be set.

**4.** Click *Register*. A registration request for all of the selected devices is sent to FortiCare and the *Device* *registration summary* table is shown.

**5.** Click *Close*. The *Firmware & Registration* page shows the updated registration statuses.

<!-- page 4221 -->

## Enabling automatic firmware upgrades

Automatic firmware upgrades are enabled by default on all FortiGate models, including FortiGate VMs, for increased device security. The FortiGate automatically upgrades when a new FortiOS patch release is available.

Automatic firmware upgrades can be configured from the *FortiGate Setup* wizard, the *System > Firmware &* *Registration* pane, or in the CLI with the following commands:

```
config system fortiguard
    set auto-firmware-upgrade {enable | disable}
    set auto-firmware-upgrade-day {sunday monday tuesday wednesday thursday friday saturday}
    set auto-firmware-upgrade-delay <integer>
    set auto-firmware-upgrade-start-hour <integer>
    set auto-firmware-upgrade-end-hour <integer>
end
```

| `auto-firmware-upgrade` `{enable \| disable}` | Enable/disable automatic patch-level firmware upgrades from FortiGuard. |
|---|---|
| `auto-firmware-upgrade-day` `{sunday monday tuesday` `wednesday thursday` `friday saturday}` | Enter the allowed day or days of the week to start the automatic patch-level firmware upgrade from FortiGuard. |
| `auto-firmware-upgrade-delay` `<integer>` | Enter the number of days to wait before automatically installing the automatic patch-level firmware upgrade from FortiGuard (default = 3). |
| `auto-firmware-upgrade-start-` `hour <integer>` | Set the start time of the designated time window for the automatic patch- level firmware upgrade from FortiGuard (in hours, 0 - 23, default = 2). The actual upgrade time is randomly selected in the time window. See Reviewing upgrade status on page 4222 for more information on confirming the scheduled upgrade time. |
| `auto-firmware-upgrade-end-` `hour <integer>` | Set the end time of the designated time window for the automatic patch- level firmware upgrade from FortiGuard (in hours, 0 - 23, default = 4). When this value it is smaller than the start time, it will be treated as the same time in the next day. The actual upgrade time is randomly selected in the time window. See Reviewing upgrade status on page 4222 for more information on confirming the scheduled upgrade time. |

<!-- page 4222 -->

The `auto-firmware-upgrade-delay` and `auto-firmware-upgrade-day` commands are mutually exclusive. The `auto-firmware-upgrade-delay` command overrides the `auto-firmware-upgrade-day` command. Disable `auto-firmware-upgrade-delay` by setting it to zero if you would rather use the `auto-firmware-upgrade-day` command to select a day of the week for automatic installation, regardless of when the patch release is detected.

When enabled, FortiGates use the FortiGuard upgrade path to check FortiGuard for firmware updates within the same minor release. Checks are performed within a specified time period. When a new patch release is available, a firmware upgrade is scheduled.

After the patch release is successfully installed, an email is sent to the FortiCloud account that the FortiGate is registered to.

- Automatic firmware upgrades cannot be enabled for FortiGates that are part of a Security Fabric, managed by FortiManager, or serving as a secondary unit in a high availability (HA) pair. However, HA groups will still receive automatic firmware upgrades through the primary FortiGate. In such cases, the enforced upgrade proceeds as intended on the primary unit, while the secondary FortiGate receives the upgrade through a cluster upgrade initiated by the primary, since automatic upgrades are disabled on secondary units.

- Automatic upgrades will only upgrade to a newer patch within that minor version. For example, a FortiOS version 7.2.x image will only auto-upgrade to another 7.2.x image. It will not upgrade to a 7.4.x image. For information on special considerations when upgrading with an invalid FMWR license or a FortiGate at End of Support, see Required firmware upgrades for FortiGates with invalid support contracts or that have reached EOES on page 4226.

For FortiGates managed by FortiGate Cloud, automatic firmware patch may be enabled depending on the FortiGate Cloud version and portal in use. See the Administration Guide for the applicable FortiGate Cloud version and portal:

- Standard Portal Administration Guide

- 25.1.a Portal (Beta) Administration Guide

- Premium Portal Administration Guide

### Reviewing upgrade status

The following commands can be used to review the status of the automatic upgrade.

The `diagnose test application forticldd 13` command lists when the most recent firmware image upgrade check occurred as well as when the next check is scheduled.

<!-- page 4223 -->

If the FortiGate is part of a Fabric or managed by FortiManager, the `Automatic image upgrade` option will be set to `disabled`.

```
# diagnose test application forticldd 13
...
Automatic image upgrade: disabled.
```

If a newer, valid firmware patch is detected, the `show sys federated-upgrade` command will list when the firmware upgrade will occur. The firmware upgrade schedule will depend on the configured automatic upgrade settings. If the settings are changed before the upgrade occurs, the image installation will be rescheduled to respect the new requirements.

The `show sys federated-upgrade` command also lists previous firmware upgrades.

The following debug commands are available for troubleshooting:

```
# diagnose debug en
# diagnose debug application forticldd -1
# diagnose debug application sfupgraded -1
```

### Example

The following example demonstrates setting automatic firmware upgrades after a delay of three days.

**To configure automatic firmware upgrades in the GUI:**

**1.** Log in to the FortiGate GUI and click *Begin*.

**2.** Select *Enable automatic patch upgrades for v7.4* (default setting). **3.** Edit the upgrade and installation settings as needed (*Upgrade schedule*, *Delay by number of days*, *Install* *during specified time*), then click *Save and continue*.

<!-- page 4224 -->

If *Disable automatic patch upgrades* is selected, this can be changed later from the *System >* *Firmware & Registration* page by clicking the *Disable automatic patch upgrades* notification.

**4.** The *Enable Automatic Patch Upgrades* dialog opens. Select *I acknowledge* and click *OK* to proceed.

The FortiGate will be updated based on the configured schedule when a new patch is available. **5.** An email is sent to alert the administrator that the firmware upgrade schedule has changed. Sample email after configuring automatic firmware upgrades:

```
From: DoNotReply@fortinet-notifications.com <DoNotReply@fortinet-notifications.com>
Sent: Tuesday, July 25, 2023 11:08 AM
To: ********** <*****@fortinet.com>
Subject: Automatic firmware upgrade schedule changed
date=2023-07-25 time=11:07:34 devid="FG81EPTK19000000" devname="FortiGate-81E-POE"
eventtime=1690308454221334719 tz="-0700" logid="0100032263" type="event" subtype="system"
level="notice" vd="root" logdesc="Automatic firmware upgrade schedule changed" user="system"
msg="System patch-level auto-upgrade regular check enabled."
```

**6.** Once a patch is detected, an email is sent to alert the administrator that a new image installation is scheduled. Sample email after a new image installation is scheduled:

```
From: DoNotReply@fortinet-notifications.com <DoNotReply@fortinet-notifications.com>
Sent: Friday, July 21, 2023 1:17 PM
To: ********** <*****@fortinet.com>
Subject: Automatic firmware upgrade schedule changed
date=2023-07-21 time=13:16:50 devid="FG81EPTK19000000" devname="FortiGate-81E-POE"
eventtime=1689970609076391174 tz="-0700" logid="0100032263" type="event" subtype="system"
level="notice" vd="root" logdesc="Automatic firmware upgrade schedule changed" user="system"
msg="System patch-level auto-upgrade new image installation scheduled between local time Sat
Jul 22 13:03:56 2023 and local time Sat Jul 22 14:00:00 2023."
```

<!-- page 4225 -->
**7.** After the image installation is completed, an email is sent to alert the administrator that the federated upgrade is complete. Sample email after the federated upgrade is complete:

```
From: DoNotReply@fortinet-notifications.com <DoNotReply@fortinet-notifications.com>
Sent: Wednesday, February 4, 2026 4:24 PM
To: ****** <******@fortinet.com>
Subject: Firmware Update Notification : FGT-device
An automated firmware update has completed successfully. The device FGT-device, serial number
FGVM<serial number>, was updated to firmware version 8.0.0 on 2026-02-04 16:23:56.
This is an informational notification and was generated by automation stitch configuration on
FGT-device.
```

Sample event log after the federated upgrade is complete:

```
date=2026-02-04 time=16:23:56 id=7603170309633474560 itime="2026-02-04 16:23:57" euid=3
epid=104 dsteuid=3 dstepid=3 logflag=0 logver=800000123 logid=0100022094 type="event"
subtype="system" level="information" msg="Federated upgrade complete" logdesc="A federated
upgrade was completed by the root FortiGate" version="8.0.0" eventtime=1770251036796900232
tz="-0800" nodecount=1 fgtcount=1 devid="FGVM<serial number>" vd="root" csf="csf_97_vdom"
dtime="2026-02-04 16:23:56" itime_t=1770251037 devname="FGT-device"
```

**To configure automatic firmware upgrades in the CLI:**

**1.** Configure the automatic firmware upgrade schedule:

```
config system fortiguard
    set auto-firmware-upgrade enable
    set auto-firmware-upgrade-delay 3
    set auto-firmware-upgrade-start-hour 2
    set auto-firmware-upgrade-end-hour 4
end
```

The FortiGate will perform a check between the start and end hours set for the firmware upgrade to review if there is an upgrade available. **2.** Review the firmware upgrade check schedule:

```
# diagnose test application forticldd 13
Scheduled push image upgrade: no
Scheduled Config Restore: no
Scheduled Script Restore: no
Automatic image upgrade: Enabled.
        Next upgrade check scheduled at (local time) Thu Mar 29 03:10:56 2023
```

<!-- page 4226 -->
When an available patch upgrade is detected, the automatic firmware update will be scheduled based on the set upgrade delay.

**Sample event log after a new patch upgrade is detected:**

```
date=2023-03-29 time=03:10:56 eventtime=1679336380720695924 tz="-
0700"
logid="0100032263" type="event" subtype="system" level="notice" vd="vdom1"
logdesc="Automatic firmware upgrade schedule changed"
user="system"
msg="System patch-level auto-upgrade new image installation
scheduled
     between local time Sat Apr 01 03:10:56 2023 and local time Sat Apr 01 04:00:00 2023."
```

**3.** Review the installation window of the new patch release:

```
# diagnose test application forticldd 13
Scheduled push image upgrade: no
Scheduled Config Restore: no
Scheduled Script Restore: no
Automatic image upgrade: Enabled.
        Next upgrade check scheduled at (local time) Mon Mar 30 03:10:56 2023
        New image 7.4.1b2305(07004000FIMG0021204001) installation is scheduled to
                start at Sat Apr 01 03:10:56:21 2023
                end by Sat Apr 01 04:00:00 2023
```

Once the firmware patch is successfully installed, an event log is created to track the change and an email is sent to the FortiCloud account under which the FortiGate is registered.

**Sample event log after successfully updating firmware:**

```
date=2023-04-01 time=03:13:04 devid="FG3H1E5819904039" devname="D"
eventtime=1679590383750408029 tz="-
0700"
logid="0100022094" type="event" subtype="system" level="information" vd="vdom1"
logdesc="A federated upgrade was completed by the root
FortiGate"
msg="Federated upgrade complete" version="7.4.1"
```

### Required firmware upgrades for FortiGates with invalid support contracts or that have reached EOES

Since FortiOS 7.4.9 and 7.6.4, FortiGates are required to upgrade to the latest patch within their current minor version when:

- FortiGate has an invalid Firmware & General Updates (FMWR) license.

- FortiGate is running a minor FortiOS version that has reached end of engineering support (EOES).

This proactive measure ensures that all devices remain protected with the most up-to-date security features.

<!-- page 4227 -->

FortiGate checks FortiGuard daily for new patch upgrades. When a new patch is available, and the firmware license is invalid or the FortiGate firmware has reached EOES, FortiGate schedules a required upgrade to the new firmware image.

You cannot cancel required upgrades after they are scheduled; however, you can use the following method to adjust the installation schedule:

- Use the `execute auto-upgrade delay-installation` command to postpone the installation for a fixed 7-day period. This can be run an unlimited number of times. However, it cannot be run on the same day that the update is scheduled.

For required upgrades on FortiGates with an invalid license, the following information is communicated through the FortiGate FortiGuard communication protocol (FCPC) to FortiGuard:

- `ForcedUpdate` flag

- Current <major>.<minor>.<patch>-<build> version, for example `7.4.9-2829`

The `ForcedUpdate` flag instructs FortiGuard server to ignore the license check for the device and parse its firmware version. When the major and minor version on the upgrade-from and upgrade-to firmware are the same, the upgrade is allowed.

The firmware will upgrade to the latest patch in its current minor version. For example, if the current version is FortiOS 7.4.9, the firmware will automatically upgrade to the latest 7.4.x version. It will not upgrade to another minor version, such as 7.6.x. If there are multiple steps on the upgrade path, it will follow the upgrade path to reach the final patch.

The following decision tree summarizes when a required automatic upgrade occurs on a FortiGate:

### Notification methods

Several methods are used to notify administrators about a required upgrade. Before a required upgrade starts, the FortiOS GUI banner shows a new firmware version is available, for example, *A new firmware version is* *available: v7.6.8*. After FortiOS confirms a valid upgrade path for the required upgrade:

<!-- page 4228 -->

- On the *System > Firmware & Registration* page:

- The *Upgrade Status* column displays *Upgrade to v7.6.8 shortly*.

- The *Cancel Fabric Upgrade* button is grayed out because forced upgrades cannot be canceled.

- The Console prints the following information when scheduled to install the new image:

```
Auto-upgrade new image check triggered.
Firmware Update from Management Service
Upgrade to image 7.6.8b3800-F (07006000FIMG0025906008) has been scheduled between Sat Apr
                                                                                          4
14:08: 36 2026 and Sat Apr
                            4 15:00:00 2026.
This upgrade is forced and cannot be cancelled, to delay this upgrade, please use "execute
auto-upgrade delay-installation".
```

- Default automation stitches trigger FortiGate to send email notifications:

- FortiGate sends an email notification to the email address for the registered FortiCare account before and after upgrade using the `Firmware Upgrade Scheduled` and `Firmware Upgrade Complete` automation stitches. Following is an example of the email after upgrade:

```
An automated firmware update has completed successfully. The device FortiGate-40F (Serial
Number: FGT40FTK<number>) was updated to firmware version 7.6.8 on 2026-4-4 15:00:06.
```

See Default automation stitches on page 5082 for more information.

### Monitoring contract and license changes with event logs

FortiGate generates system event logs that record device-level and account-level contract and license changes. These logs provide visibility into contract state changes that determine a FortiGate's eligibility for automatic upgrades. The log messages help administrators track when and how the contract and license information changes that drive this behavior.

There are two system event log IDs:

| **Log ID** | **Log description** | **Records** |
|---|---|---|
| `0100041012` | FortiGate device license updated | Device-level contract changes, including contract renewal from the FortiGuard server and HA cluster synchronization |
| `0100041013` | FortiGate account license updated | Account-level contract changes, including FortiCare account registration and deregistration |

Both log messages are type `event`, subtype `system`, and level `notice`.

**Device license update after contract renewal**

When a standalone FortiGate renews its contract and performs an update, a device-level contract change log is generated with log ID 41012. The `msg` field shows each contract type with its old and new expiry dates in `YYYYMMDD` format. The `FSCI` prefix indicates that this log was generated when the FortiGate renewed its contract on https://support.fortinet.com/.

```
date=2026-07-21 time=14:32:43 eventtime=1784669562323026958 tz="-0700" logid="0100041012"
type="event" subtype="system" level="notice" vd="root" logdesc="FortiGate device license updated"
status="update" msg="Update FSCI device license HDWR(20270124->20270217) ENHN(20270124->20270217)
COMP(20270124->20270217) FMWR(20270124->20270217) FURL(20270124->20270217) SPAM(20270124-
>20270217) SBCL(20270124->20270217) ZHVO(20270124->20270217)"
```

<!-- page 4229 -->
**Account license update with FortiCare registration**

When a FortiGate registers to or deregisters from a FortiCare account, an account-level contract change log is generated with log ID 41013. The `ALCI` prefix indicates that this log was generated when the FortiGate registered to or deregistered from a FortiCare account.

```
date=2026-07-21 time=11:33:30 eventtime=1784658809506794000 tz="-0700" logid="0100041013"
type="event" subtype="system" level="notice" vd="root" logdesc="FortiGate account license updated"
status="update" msg="Reset ALCI account license (00000000->20270415)"
```

**HA cluster contract synchronization**

In an HA cluster, FortiGate units synchronize contract information after the cluster reaches full synchronization. Both the primary and secondary FortiGates generate a device-level contract change log with log ID 41012. On the primary FortiGate, the `FSSI` prefix indicates that the contract was updated through HA cluster synchronization with its peer(s):

```
date=2026-07-21 time=16:47:55 eventtime=1784677674294879026 tz="-0700" logid="0100041012"
type="event" subtype="system" level="notice" vd="root" logdesc="FortiGate device license updated"
status="update" msg="Update FSSI device license HDWR(20270217->20270124) ENHN(20270217->20270124)
COMP(20270217->20270124) FMWR(20270217->20270124) FURL(20270217->20270124) SPAM(20270217-
>20270124) SBCL(20270217->20270124) ZHVO(20270217->20270124)"
```

On the secondary FortiGate, the message uses the `HA secondary sync` prefix to indicate that the license was received through HA synchronization from the primary:

```
date=2026-07-21 time=16:47:54 eventtime=1784677674528100412 tz="-0700" logid="0100041012"
type="event" subtype="system" level="notice" vd="root" logdesc="FortiGate device license updated"
status="update" msg="HA secondary sync device license HDWR(00000000->20270124) ENHN(00000000-
>20270124) COMP(00000000->20270124) FMWR(00000000->20270124) FURL(00000000->20270124) SPAM
(00000000->20270124) SBCL(00000000->20270124) ZHVO(00000000->20270124)"
```

### Verifying contract and automatic upgrade status

You can verify the current contract status and automatic upgrade eligibility using the following commands.

To view current contracts:

```
# diagnose test update info
System contracts:
    FMWR,Fri Jan
                  2 2026
```

To check automatic upgrade status:

```
# execute auto-upgrade status
Current Image Reached End of Life: no
Is current firmware a special build: No
Support Contract Status: Expired
Scheduled push image upgrade: no
Scheduled Config Restore: no
Scheduled Script Restore: no
Automatic image upgrade: Enabled.
        New image information may be fetched.
        New image installation may be cancelled by the user.
        Next new image info fetch scheduled at (local time) Wed Apr
                                                                    1 21:07:59 2026
```

<!-- page 4230 -->
Because the Support Contract Status is Expired, the device will be required to update.

When a new firmware is available on the upgrade path on FortiGuard, FortiGate schedules a required upgrade. The automatic upgrade status changes to `Enabled (Forced)`:

```
# execute auto-upgrade status
Current Image Reached End of Life: no
Is current firmware a special build: No
Support Contract Status: Expired
Scheduled push image upgrade: no
Scheduled Config Restore: no
Scheduled Script Restore: no
Automatic image upgrade: Enabled (Forced).
        New image information may be fetched.
        New image installation will be forced.
        Next new image info fetch scheduled at (local time) Thu Apr
                                                                    2 21:19:00 2026
        New image 7.6.8b3800(07006000FIMG0025906008) installation is scheduled to:
                start at Sat Apr
                                  4 14:08:36 2026
                end by Sat Apr
                                4 15:00:00 2026
        Last new image info fetch executed at (local time) Wed Apr
                                                                   1 21:07:59 2026
```

### Example 1: FortiGate required upgrade when firmware license is invalid

In this hypothetical scenario, a FortiGate is running FortiOS 7.6.7, and its firmware license expired on Friday, January 2, 2026:

```
System contracts:
    FMWR,Fri Jan
                  2 2026
```

Checking its auto-upgrade status, the `Support Contract Status` is marked `Expired`:

```
# execute auto-upgrade status
Current Image Reached End of Life: no
Is current firmware a special build: No
Support Contract Status: Expired
Scheduled push image upgrade: no
Scheduled Config Restore: no
Scheduled Script Restore: no
Automatic image upgrade: Enabled.
        New image information may be fetched.
        New image installation may be cancelled by the user.
        Next new image info fetch scheduled at (local time) Wed Apr
                                                                    1 21:07:59 2026
```

<!-- page 4231 -->
A new firmware is available on the upgrade path on FortiGuard. FortiGate schedules an upgrade.

```
# execute auto-upgrade status
Current Image Reached End of Life: no
Is current firmware a special build: No
Support Contract Status: Expired
Scheduled push image upgrade: no
Scheduled Config Restore: no
Scheduled Script Restore: no
Automatic image upgrade: Enabled (Forced).
        New image information may be fetched.
        New image installation will be forced.
        Next new image info fetch scheduled at (local time) Thu Apr
                                                                    2 21:19:00 2026
        New image 7.6.8b3800(07006000FIMG0025906008) installation is scheduled to:
                start at Sat Apr
                                  4 14:08:36 2026
                end by Sat Apr
                                4 15:00:00 2026
        Last new image info fetch executed at (local time) Wed Apr
                                                                   1 21:07:59 2026
```

When the scheduled time is reached, FortiGate will request the download from the FortiGuard server. When FortiGuard server identifies this is a `Required-Upgrade`, it will bypass license check and allow the firmware image to be downloaded.

FortiGate will install the new image, reboot, and send an email notification to the administrator.

### Example 2: FortiGate required upgrade when EOES reached

In this hypothetical scenario, a FortiGate has a valid firmware license but the current firmware has reached the EOES date.

The current firmware version is lower than the patch level image released on FortiGuard server.

Current firmware:

```
# get system status | grep Version
Version: FortiGate-40F v7.6.7,build3679,260330
```

Available firmware on FortiGuard:

```
# diagnose fdsm image-list
Last update: 895 secs ago. Total: 5
... ...
07006000FIMG0025906008
                        v7.6 MR6-GA-F P8 b3800 (upgrade)
07002000FIMG0025902012
                        v7.2 MR2-GA-F P12 b1800 (downgrade)
07002000FIMG0025902011
                        v7.2 MR2-NA- b1737 (downgrade)
```

Upgrade path:

```
# diagnose fdsm image-upgrade-matrix
Last update: 1013 secs ago. Total: 315
v8.0.0.(b150) -> v8.0.1.F(b1234)
                                        (id:08000000FIMG0025900001)
v7.6.7.(b3679) -> v7.6.8.F(b3800)
                                        (id:07006000FIMG0025906008)
```

Checking its auto-upgrade status, the end of life status is set to `yes`.

<!-- page 4232 -->

```
FortiGate-40F (Interim)# execute auto-upgrade status
Current Image Reached End of Life: yes
Is current firmware a special build: No
Support Contract Status: Active
Scheduled push image upgrade: no
Scheduled Config Restore: no
Scheduled Script Restore: no
Automatic image upgrade: Enabled.
        New image information may be fetched.
        New image installation may be cancelled by the user.
        Next new image info fetch scheduled at (local time) Thu Apr
                                                                    2 14:33:55 2026
```

To force FortiGate to trigger a manual update-check, run this command:

```
# execute auto-upgrade check-for-new-image
Manually triggering auto-upgrade new image check...
Auto-upgrade new image check triggered.
Firmware Update from Management Service
Upgrade to image 7.6.8b3800-F (07006000FIMG0025906008) has been scheduled between Sat Apr
                                                                                          4
14:21:30 2026 and Sat Apr
                           4 15:00:00 2026.
This upgrade is forced and cannot be cancelled, to delay this upgrade, please use "execute auto-
upgrade delay-installation".
```

The FortiGate is now scheduled to perform the upgrade:

```
# execute auto-upgrade status
Current Image Reached End of Life: yes
Is current firmware a special build: No
Support Contract Status: Active
Scheduled push image upgrade: no
Scheduled Config Restore: no
Scheduled Script Restore: no
Automatic image upgrade: Enabled (Forced).
        New image information may be fetched.
        New image installation will be forced.
        Next new image info fetch scheduled at (local time) Thu Apr
                                                                    2 14:51:45 2026
        New image 7.6.8b3800(07006000FIMG0025906008) installation is scheduled to:
                start at Sat Apr
                                  4 14:21:30 2026
                end by Sat Apr
                                4 15:00:00 2026
        Last new image info fetch executed at (local time) Wed Apr
                                                                   1 17:41:10 2026
```

Upon the completion of the upgrade, FortiGate will trigger an automation stitch to send the registered FortiCare account owner an email stating:

```
An automated firmware update has completed successfully. The device FortiGate-40F (Serial Number:
      FGT40FTK19004135) was updated to firmware version 7.6.8 on 2026-4-4 15:00:06.
```

<!-- page 4233 -->
Administrators can delay an upgrade for one (1) week using the command:

```
# execute auto-upgrade delay-installation
Postponing auto-upgrade image installation to a week later...
Auto-upgrade image installation rescheduled to: start at local time Sat Apr 11 10:12:08
2026
        end by local time Sat Apr 11 11:00:00 2026
```

### Special considerations

The status of the FortiGate may affect required upgrades as follows:

- When FortiGate is running a special FortiOS build, required upgrades do not apply.

- When FortiGate is a part of the Security Fabric, it will not automatically upgrade the firmware. Alternatively, when a required upgrade is scheduled, FortiGate cannot join a Security Fabric.

- When FortiGate is connected to FortiManager, it will not automatically upgrade the firmware. Likewise, when a required upgrade is scheduled, FortiGate can still connect to FortiManager, and the required firmware upgrade is canceled.

- When FortiGate is part of an HA pair, the required firmware upgrade occurs for the primary FortiGate. The secondary FortiGate will not perform the required firmware upgrade on its own because automatic upgrade is disabled on secondary; however, the secondary FortiGate will receive the upgrade through a cluster upgrade initiated by the primary FortiGate.

- When a required firmware upgrade is scheduled, it will block any new federated upgrades from occurring.

## Upgrade prompt when a critical vulnerability is detected upon login

When FortiOS detects a critical vulnerability, an upgrade prompt is shown after logging into the FortiGate. A warning message is displayed in the GUI about the critical vulnerability and allows the administrator to either upgrade or skip it. This ensures that the administrator is aware of any potential security risks and can take immediate action to address them.

Clicking the hyperlinked vulnerability name opens the *Security Fabric > Security Rating* page, which displays more information about the vulnerability. See PSIRT-related notifications on page 5064 for more information.

<!-- page 4234 -->

Clicking the *Upgrade* button opens the *System > Firmware & Registration* page where the administrator can upgrade the device. See Firmware & Registration on page 4203 for more information.

Clicking the *Skip upgrade & I understand the risk* button continues the log in process as usual.

### Diagnostics

**To view vulnerability results after performing security rating scan:**

```
# diagnose report-runner vuln-read
Index: 0
Name: FG-IR-23-001: FortiOS / FortiManager / FortiAnalyzer / FortiWeb / FortiProxy /
FortiSwitchManager - Heap buffer underflow in administrative interface
FortiGate Serial: FGVM02TM23000000
```

<!-- page 4235 -->
**To clear the vulnerability result:**

```
# diagnose report-runner vuln-
clean
Deleted temporary critical vulnerability file
```

## Viewing firmware upgrade reports

FortiOS now includes a firmware upgrade report that compares statistics and configurations before and after a firewall upgrade. Automatic generation of the report is enabled by default, and the report enhances the upgrade process by providing detailed assurance of successful upgrades.

The `config system global` command includes a new option:

```
config system global
    set upgrade-report {enable | disable}
end
```

| **Command** | **Description** |
|---|---|
| `upgrade-report {enable \|` `disable}` | Enable/disable automatic generation of an upgrade report when upgrading firmware (default = enable). |

The `diagnose` command includes new options:

```
# diagnose sys upgrade-report
current
            Display the stats currently.
on-disk
            Display the stats saved on disk.
generate
            Generate upgrade report and replace the one on disk.
```

| **Command** | **Description** |
|---|---|
| `diagnose sys upgrade-report` `current` | Display the current statistics. |
| `diagnose sys upgrade-report` `on-disk` | Display the upgrade report saved on disk. |
| `diagnose sys upgrade-report` `generate` | Generate an upgrade report and replace the report saved on disk. |

For FortiGates without disks, the report is stored on flash memory. All FortiGate models are equipped with flash memory.

### Example

The firmware upgrade report is available after a successful FortiOS upgrade.

You can disable automatic generation of the firmware upgrade report in the CLI.

<!-- page 4236 -->

**To view the firmware upgrade report in the GUI:**

**1.** After a successful upgrade, log in to the GUI, and view the *Firmware Upgrade* monitor in the bottom-right corner. The following buttons are available:

- *View reports <number>* The <number> indicates how many FortiGates have an available firmware upgrade report.

- *View device list*

**2.** Click the *View reports <number>* button or the document icon beside *Done*. A *Firmware Upgrade Reports* pane opens to show the list of FortiGates with an available firmware upgrade report:

**3.** Double-click a FortiGate to display its firmware upgrade report. The firmware upgrade report contains the following tabs: *Statistics* and *Configuration diff*.

- The *Statistics* tab displays general information at the top about *Upgrade path*, *Upgrade time*, and *Initiated by*. Below the general section are categories of information from before and after the upgrade. The categories of information depend on whether the FortiGate is part of a Security Fabric. In this example, the FortiGate is not part of a Security Fabric, and the following categories of information are displayed: *FortiAPs*, *FortiSwitches*, *FortiExtenders*, *Endpoint Devices*, *Routing*, *Traffic*, *Connectivity*, and *Resources*.

<!-- page 4237 -->

- Click *Refresh* to retrieve the latest current statistics.

- Click the *Configuration diff* tab to display a comparison of the current (green) and previous (red) configurations.

**4.** In the *Firmware Upgrade* monitor, click *View device list* to display the *Firmware & Registration* pane.

<!-- page 4238 -->

**To display the firmware upgrade report in the CLI:**

**1.** After a successful firmware upgrade, display the firmware upgrade report:

```
# diagnose sys upgrade-report on-disk
```

**To regenerate the firmware upgrade report in the CLI:**

**1.** Regenerate the firmware upgrade report:

```
# diagnose sys upgrade-report generate
This act will delete the upgrade report on disk and create a new one.
Do you want to continue? (y/n)
```

**2.** Display the firmware upgrade report:

```
# diagnose sys upgrade-report on-disk
```

**To view current statistics in the CLI:**

```
# diagnose sys upgrade-report current
IPv4 session count = 24
IPv6 session count = 0
SSLVPN tunnel count = 0
IPSEC tunnel count = 6
CPU usage = 0%
Memory usage = 36%
Total routes = 18
Total OSPF routes = 0
Total BGP routes = 5
Total FortiGates = 1
  Online = 1
  Unauthorized = 0
Total FortiAPs = 0
  Online = 0
  Offline = 0
  Unauthorized = 0
  Rejected = 0
Total FortiSwitches = 0
  Online = 0
  Offline = 0
  Unauthorized = 0
  Rejected = 0
Total FortiExtenders = 0
  Online = 0
  Offline = 0
  Unauthorized = 0
  Rejected = 0
Total Endpoints = 0
  Online = 0
  Offline = 0
  Quarantined = 0
```

<!-- page 4239 -->
## Authorizing devices

If there are any notifications in the top banner dropdown for unauthorized devices or devices that require authorization, clicking the notification redirects the user to the *System > Firmware & Registration* page. In this example, two devices require authorization.

On the *Firmware & Registration* page, the unauthorized devices are grayed out, and their status is *Unauthorized*.

<!-- page 4240 -->

**To authorize a Security Fabric device from the Firmware & Registration page:**

**1.** Go to *System > Firmware & Registration*, and select an unauthorized device. **2.** Click *Authorization > Authorize* (below the donut charts), or right-click and select *Authorization > Authorize*. A notification appears when the device is authorized.

**3.** Refresh the page. The device's status should now be *Online*.

**To deauthorize a Security Fabric device from the Firmware & Registration page:**

**1.** Go to the *System > Firmware & Registration* page, and select a device. **2.** Click *Deauthorize*.

**3.** Refresh the page to see that the device has been deauthorized.

<!-- page 4241 -->

## Firmware upgrade notifications

FortiGates with a firmware upgrade license that are connected to FortiGuard display upgrade notifications in the setup window, banner, and FortiGuard menu. The firmware notifications are enabled by default.

**To configure firmware notifications in the CLI:**

```
config system global
    set gui-firmware-upgrade-warning {enable | disable}
end
```

**To use the firmware upgrade notifications in the GUI:**

**1.** When you log in to FortiGate, the *FortiGate Setup* window includes an *Upgrade firmware* step. Click *Begin*.

**2.** Follow the steps in the *Setup Progress*, then click *Review Firmware Upgrade*.

The *System > Firmware & Registration* page opens. **3.** Notifications appear below the *Notification* icon in the banner, and beside *Firmware & Registration* in the tree menu.

## Downloading a firmware image

Firmware images for all FortiGate units are available on the Fortinet Customer Service & Support website.

**To download firmware:**

**1.** Log into the support site with your user name and password. **2.** Go to *Support > Firmware Download*. A list of Release Notes is shown. If you have not already done so, download and review the Release Notes for the firmware version that you are upgrading your FortiGate unit to. **3.** Select the *Download* tab. **4.** Navigate to the folder for the firmware version that you are upgrading to.

<!-- page 4242 -->

**5.** Find your device model on the list. FortiWiFi devices have file names that start with *FWF*. **6.** Click *HTTPS* in the far right column to download the firmware image to your computer.

Firmware can also be downloaded using FTP, but as FTP is not an encrypted file transferring protocol, HTTPS downloading is recommended.

Security levels are pre-configured on the BIOS. See BIOS-level signature and file integrity checking on page 4489 and Real-time file system integrity checking on page 4494 for more information.

## Testing a firmware version

The integrity of firmware images downloaded from Fortinet's support portal can be verified using a file checksum. A file checksum that does not match the expected value indicates a corrupt file. The corruption could be caused by errors in transfer or by file modification. A list of expected checksum values for each build of released code is available on Fortinet’s support portal.

Image integrity is also verified when the FortiGate is booting up. This integrity check is done through a cyclic redundancy check (CRC). If the CRC fails, the FortiGate unit will encounter an error during the boot process.

Firmware images are signed and the signature is attached to the code as it is built. When upgrading an image, the running OS will generate a signature and compare it with the signature attached to the image. If the signatures do not match, the new OS will not load.

### Testing before installation

FortiOS lets you test a new firmware image by installing the firmware image from a system reboot and saving it to system memory. After completing this procedure, the FortiGate unit operates using the new firmware image with the current configuration. The new firmware image is not permanently installed. The next time the FortiGate unit restarts, it operates with the originally installed firmware image using the current configuration. If the new firmware image operates successfully, you can install it permanently using the procedure explained in Upgrading individual devices.

For this procedure, you must install a TFTP server that you can connect to from the FortiGate internal interface. The TFTP server should be on the same subnet as the internal interface.

**To test the new firmware version:**

**1.** Connect to the CLI using an RJ-45 to USB (or DB-9) or null modem cable. **2.** Ensure that the TFTP server is running. **3.** Copy the new firmware image file to the root directory on the TFTP server. **4.** Ensure that the FortiGate unit can connect to the TFTP server using the `execute ping` command. **5.** Restart the FortiGate unit: `execute reboot`. The following message is shown:

```
This operation will reboot the system!
Do you want to continue? (y/n)
```

**6.** Type `y`. As the FortiGate unit starts, a series of system startup messages appears.

<!-- page 4243 -->

**7.** When the following messages appears:

```
Press any key to display configuration menu..........
```

Immediately press any key to interrupt the system startup. You have only three seconds to press any key. If you do not press a key during this time, the FortiGate will reboot, and you will have to log in and repeat the `execute reboot` command. If you successfully interrupt the startup process, the following messages appears:

```
[G]: Get firmware image from TFTP server.
[F]: Format boot device.
[B]: Boot with backup firmware and set as default
[C]: Configuration and information
[Q]: Quit menu and continue to boot with default firmware.
[H]: Display this list of options.
Enter G, F, Q, or H:
```

**8.** Type *G* to get the new firmware image from the TFTP server. The following message appears: `Enter TFTP` `server address [192.168.1.168]:` **9.** Type the address of the TFTP server, then press *Enter*. The following message appears: `Enter Local` `Address [192.168.1.188]:` **10.** Type the IP address of the FortiGate unit to connect to the TFTP server.

The IP address must be on the same network as the TFTP server. Make sure that you do not enter the IP address of another device on this network.

The following message appears:

```
Enter File Name [image.out]:
```

**11.** Enter the firmware image file name then press *Enter*. The TFTP server uploads the firmware image file to the FortiGate unit and the following message appears:

```
Save as Default firmware/Backup firmware/Run image without saving: [D/B/R]
```

**12.** Type *R*. The FortiGate image is installed to system memory and the FortiGate unit starts running the new firmware image, but with its current configuration.

Test the new firmware image as required. When done testing, reboot the FortiGate unit, and the it will resume using the firmware that was running before you installed the test firmware.

## Installing firmware from system reboot

In the event that the firmware upgrade does not load properly and the FortiGate unit will not boot, or continuously reboots, it is best to perform a fresh install of the firmware from a reboot using the CLI. If configured, the firmware can also be automatically installed from a USB drive; see Restoring from a USB drive on page 4246 for details.

<!-- page 4244 -->

This procedure installs a firmware image and resets the FortiGate unit to factory default settings. You can use this procedure to upgrade to a new firmware version, revert to an older firmware version, or re-install the current firmware.

To use this procedure, you must connect to the CLI using the FortiGate console port and a RJ-45 to USB (or DB-9), or null modem cable. You must also install a TFTP server that you can connect to from the FortiGate internal interface. The TFTP server should be on the same subnet as the internal interface.

Before beginning this procedure, ensure that you backup the FortiGate unit configuration. See Configuration backup and restore on page 4555 for details. If you are reverting to a previous FortiOS version, you might not be able to restore the previous configuration from the backup configuration file.

Installing firmware replaces your current antivirus and attack definitions, along with the definitions included with the firmware release you are installing. After you install new firmware, make sure that antivirus and attack definitions are up to date.

**To install firmware from a system reboot:**

**1.** Connect to the CLI using the RJ-45 to USB (or DB-9) or null modem cable. **2.** Ensure that the TFTP server is running. **3.** Copy the new firmware image file to the root directory of the TFTP server. **4.** Ensure that the FortiGate unit can connect to the TFTP server using the `execute ping` command. **5.** Restart the FortiGate unit: `execute reboot`. The following message is shown:

```
This operation will reboot the system!
Do you want to continue? (y/n)
```

**6.** Type `y`. As the FortiGate unit starts, a series of system startup messages appears. **7.** When the following messages appears:

```
Press any key to display configuration menu..........
```

Immediately press any key to interrupt the system startup. You have only three seconds to press any key. If you do not press a key during this time, the FortiGate will reboot, and you will have to log in and repeat the `execute reboot` command. If you successfully interrupt the startup process, the following messages appears:

```
[C]: Configure TFTP parameters.
[R]: Review TFTP parameters.
[T]: Initiate TFTP firmware transfer.
[F]: Format boot device.
[I]: System information.
[B]: Boot with backup firmware and set as default.
[Q]: Quit menu and continue to boot.
[H]: Display this list of options.
Enter C,R,T,F,I,B,Q,or H:
```

**8.** If necessary, type `C` to configure the TFTP parameters, then type `Q` to return to the previous menu:

```
[P]: Set firmware download port.
[D]: Set DHCP mode.
[I]: Set local IP address.
[S]: Set local subnet mask.
[G]: Set local gateway.
[V]: Set local VLAN ID.
[T]: Set remote TFTP server IP address.
[F]: Set firmware file name.
[E]: Reset TFTP parameters to factory defaults.
[R]: Review TFTP parameters.
[N]: Diagnose networking(ping).
[Q]: Quit this menu.
[H]: Display this list of options.
Enter P,D,I,S,G,V,T,F,E,R,N,Q,or H:
```

<!-- page 4245 -->
The IP address must be on the same network as the TFTP server. Make sure that you do not enter the IP address of another device on this network.

**9.** Type `T` get the new firmware image from the TFTP server. The FortiGate unit loads the firmware. **10.** Save the firmware as the default (`D`) or backup (`B`) firmware image, or run the image without saving it (`R`). The FortiGate unit installs the new firmware image and restarts. The installation might take a few minutes to complete.

### Factory resetting the FortiGate when the password is lost

For security reasons, users who lose their password must have physical access to the FortiGate and perform a TFTP restore of the firmware in order to regain access to the FortiGate. They will not have access to the current running configurations through the FortiGate. Configurations will be reset to the factory default once the firmware is reloaded. This process requires a connection to the TFTP server where the firmware image is stored.

**To restore the FortiGate:**

This procedure may vary depending on whether the FortiGate is a physical appliance or a VM.

**1.** Connect to the console port. **2.** Ensure you can see the FortiGate prompt from the console terminal. **3.** Physically power off the device, then power on the device. **4.** Boot into the boot menu by pressing a key when prompted. **5.** Follow the steps in the previous procedure to reload the firmware. Configurations will be reset to the factory default once the firmware is installed. **6.** Once the firmware reload is complete, log in to the FortiGate to reconfigure the settings.

It is recommended to preform regular configuration backups and to store the backup on a secure server (see Configuration changes in the FortiOS Best Practices for more details). In the event that a password is lost, the configuration backup can be used to restore a configuration after the user completes the firmware installation process. This assumes the user knows the password from the previous backed up configuration. If the user does not know the password, they can still reload the configuration if it is not encrypted.

<!-- page 4246 -->

The following procedure describes how to edit an unencrypted backup configuration file so that the administrator password can be replaced before restoring the file.

**To edit the configuration file when a password is lost:**

**1.** Locate the line in the configuration file where `config system admin` is defined. **2.** Edit an administrator account with an `accprofile` set to `super_admin`. This will ensure you can log in and perform any operations afterward. **3.** Locate the line with `set password ENC xxxxxx`, and edit it to set a temporary new password in clear text (such as `set password cleartextpassword`). **4.** Reload the configuration file. **5.** Log in to the console using the temporary password, and then change the password.

The configuration backup allows the administrator to confirm the firmware that the FortiGate is running, so the same firmware can be restored. This information is listed in the first line of the configuration: `config-version=FGT61F-7.2.4-FW-build1396-230131:opmode=0:vdom=0:user=admin`.

## Restoring from a USB drive

The FortiGate firmware can be manually restored from a USB drive, or installed automatically from a USB drive after a reboot.

**To restore the firmware from a USB drive:**

**1.** Copy the firmware file to the root directory on the USB drive. **2.** Connect the USB drive to the USB port of the FortiGate device. **3.** Connect to the FortiGate CLI using the RJ-45 to USB (or DB-9) or null modem cable. **4.** Enter the following command:

```
execute restore image usb <filename>
```

The FortiGate unit responds with the following message:

```
This operation will replace the current firmware version! Do you want to continue? (y/n)
```

**5.** Type `y`. The FortiGate unit restores the firmware and restarts. This process takes a few minutes. **6.** Update the antivirus and attack definitions:

```
execute update-now
```

**To install firmware automatically from a USB drive:**

**1.** Go to *System > Settings > Device*. **2.** In the *Start up settings* section, enable *Detect firmware* and enter the name of the firmware file. **3.** Copy the firmware file to the root directory on the USB drive.

<!-- page 4247 -->

**4.** Connect the USB drive to the USB port of the FortiGate device. **5.** Reboot the FortiGate device.

## Using controlled upgrades

Using a controlled upgrade, you can upload a new version of the FortiOS firmware to a separate partition in the FortiGate memory for later upgrade. The FortiGate unit can be configured so that when it is rebooted, it will automatically load the new firmware. Using this option, you can stage multiple FortiGate units to upgrade simultaneously using FortiManager or a script.

**To load the firmware for later installation:**

```
execute restore secondary-image {ftp | tftp | usb} <filename_str>
```

**To set the FortiGate unit so that when it reboots, the new firmware is loaded:**

```
execute set-next-reboot {primary | secondary}
```

where `{primary | secondary}` is the partition with the preloaded firmware.

## Downgrading individual device firmware

Downgrading the firmware is not recommended. Downgrading FortiGates in an HA cluster causes all cluster members to be downgraded simultaneously. This process, also known as an interrupted downgrade, leads to a temporary interruption in the cluster’s communication.

This procedure downgrades the FortiGate to a previous firmware version. After downgrading, you may be unable to restore the backup configuration.

**To downgrade to a previous firmware version in the GUI:**

**1.** Log into the FortiGate GUI as the admin administrative user. **2.** Go to *System > Firmware & Registration*. The *Firmware Version* column displays the version and either *(Feature)* or *(Mature)*. **3.** Select the FortiGate, and click *Upgrade*. The *FortiGate Upgrade* pane opens.

<!-- page 4248 -->

**4.** Select *FortiGate* only, and click *Next* to proceed to the *Select Firmware* step. **5.** For the *Select Firmware* step:

**a.** On the *All Downgrades* tab, select a firmware version, and click *Select*.

You can also click the *File Upload* tab to upload a firmware file that you previously downloaded from the Fortinet Customer Service & Support website. See Downloading a firmware image on page 4241.

**b.** Click *Next*. A *Downgrade confirmation* message is displayed

<!-- page 4249 -->

**c.** Click *Yes* to proceed to the *Choose Schedule* step. **6.** For the *Choose Schedule* step: **a.** Choose a schedule:

| *Immediate* | Select to start the upgrade immediately after completing the *FortiGate Upgrade* wizard. |
|---|---|
| *Specify* | Select to schedule a date and time to start the upgrade after completing the *FortiGate Upgrade* wizard. |

**b.** Click *Next* to proceed to the *Review* step. **7.** For the *Review* step, review the downgrade plan, and click *Confirm and Backup Config* to proceed. The *Confirm* dialog box is displayed. **8.** Click *Yes* to continue with the downgrade. The FortiGate unit backs up the current configuration to the management computer, uploads the firmware image file, downgrades to the firmware version, and restarts. This process takes a few minutes.

**To downgrade to a previous firmware version in the CLI:**

**1.** Make sure that the TFTP server is running. **2.** Copy the new firmware image file to the root directory of the TFTP server. **3.** Log into the CLI. **4.** Ping the TFTP server to ensure that the FortiGate can connect to it:

```
execute ping <tftp_ipv4>
```

**5.** Enter the following command to copy the firmware image from the TFTP server to the FortiGate unit:

```
execute restore image tftp <filename> <tftp_ipv4>
```

The FortiGate unit responds with the message:

```
This operation will replace the current firmware version!
Do you want to continue? (y/n)
```

**6.** Type `y`. The FortiGate unit uploads the firmware image file, then a message similar to the following is shown:

```
Get image from tftp server OK.
Check image OK.
This operation will downgrade the current firmware version!
Do you want to continue? (y/n)
```

**7.** Type `y`. The FortiGate unit downgrades to the old firmware version and restarts. This process takes a few minutes. **8.** Reconnect to the CLI. **9.** Update the antivirus and attack definitions:

```
execute update-now
```

<!-- page 4250 -->
## Downloading the EOS support package for supported Fabric devices

FortiGates, FortiSwitches, FortiAPs, and FortiExtenders can download an EOS (end of support) package automatically from FortiGuard during the bootup process or by using manual commands. Based on the downloaded EOS package files, when a device passes the EOS date, a warning message is displayed in the device's tooltip. The device is also highlighted in the following GUI locations:

- *System > Firmware & Registration* page

- *Security Fabric > Physical Topology* and *Logical Topology* pages

- *Dashboard > Status > System Information* widget

### FortiGuard updates

The EOS packages can be downloaded automatically from FortiGuard, but they can also be downloaded manually.

**To manually download the EOS package from the FortiGuard server:**

```
# diagnose fortiguard-resources update <product>-end-of-support
```

| **Product** | **Description** |
|---|---|
| `fortigate-end-of-support` | FortiGate product life cycle information. |
| `fortiswitch-end-of-support` | FortiSwitch product life cycle information. |
| `fortiap-end-of-support` | FortiAP product life cycle information. |
| `fortiextender-end-of-support` | FortiExtender product life cycle information. |

In the event the EOS package files are not downloaded due to a connection issue, use `diagnose` `fortiguard-resources update <product>-end-of-support` to download the package files.

### GUI warnings

On the *System > Firmware & Registration* page, devices that have reached EOS are highlighted in red, and their *Status* is *EOS - Unable to upgrade*.

<!-- page 4251 -->

Hover over a device name to view the tooltip, which includes an EOS warning.

- Sample FortiGate tooltip:

- Sample FortiSwitch tooltip:

- Sample FortiAP tooltip:

<!-- page 4252 -->

On the *Security Fabric > Physical Topology* and *Logical Topology* pages, devices that have reached EOS are highlighted in red. The device tooltips also include an EOS warning.

- Sample *Security Fabric > Physical Topology* page with tooltip:

- Sample *Security Fabric > Logical Topology* page with tooltip:

<!-- page 4253 -->

The *Dashboard > Status > System Information* widget includes a warning at the bottom of the widget that the *Device has reached EOS status*.

## How the FortiGate firmware license works

Firmware upgrades are performed in the *System > Firmware & Registration* page or in the CLI. To demonstrate the functionality of this feature, the following explanations and examples use FortiGates that are running and upgrading to fictitious build numbers with fictitious release dates. For more information on performing an upgrade, see Upgrading individual devices on page 4212.

You can confirm the *Firmware & General Updates* (FMWR) contract expiry date in the *System > FortiGuard* page, by using the `diagnose test update info contract | grep FMWR` command, or by hovering your mouse over the *Updates* tile in the *Licenses* widget in *Dashboard > Status*.

Maintaining an active support contract for your FortiGate allows you to access the latest firmware upgrades and downgrades including:

- Updates between major versions, such as upgrading from FortiOS 7.0 to 8.0

- Updates between minor versions, such as upgrading from FortiOS 7.4 to 7.6

- Updates between patch versions, such as upgrading from FortiOS 7.6.1 to 7.6.2

If you have an invalid support contract or the FortiGate version is End of Support, enforced, automatic firmware upgrades will upgrade the FortiGate to the latest patch of the current, minor version. For example, if the current version is FortiOS 7.4.3, the firmware will automatically upgrade to the latest 7.4.x version. It will not upgrade to another minor version, such as 7.6.x. See Required firmware upgrades for FortiGates with invalid support contracts or that have reached EOES on page 4226.

<!-- page 4254 -->

In FortiOS 7.4.2 and above, enforcement is based on the expiry date of the current firmware license compared to the release date of the first GA release of a major or minor version. For example, for FortiOS 7.4.x firmware upgrades, enforcement is based on the expiry date of the current support contract compared to the release date of FortiOS 7.4.0 GA.

Therefore, upgrades and downgrades between major and minor versions are only allowed if the firmware license is valid relative to the release date of the first GA release of a major or minor version. If the firmware license expiry date is earlier than the firmware first GA major or minor release date, then the firmware update to that version will not be allowed.

For example, the release dates of minor versions are as follows:

- 7.4.0 GA release on May 8, 2023

- 7.6.0 GA release on March 31, 2024

- 7.8.0 GA release on March 31, 2025

This example is using fictitious GA release dates of future versions for illustrative purposes only. These dates do not indicate the official FortiOS release schedule.

| **Firmware license expiry date** | **Is a FortiGate firmware upgrade allowed to the target** **version?** |
|---|---|

| **7.4.x** | **7.6.x** | **7.8.x** |
|---|---|---|

| March 31, 2025 or later | Yes | Yes | Yes |
|---|---|---|---|
| March 25, 2025 | Yes | Yes | No |
| March 25, 2024 | Yes | No | No |
| May 2, 2023 | No | No | No |

Downgrades from one major or minor version to another are not blocked because the FortiGate should have had a firmware expiry date that is later than the release date of the older firmware major or minor version.

For example, if the firmware license expiry date was March 25, 2024, the FortiGate is currently running 7.4.2 and you wanted to downgrade to 7.2.7, since the release date of 7.2.0 GA was March 31, 2022 then this firmware downgrade would be allowed. The firmware license expiry date is later than the release date of the older firmware minor version, 7.2.0 GA.

### Upgrading firmware in the GUI through file upload

If the contract is expired relative to the major firmware GA .0 version release date, the following upgrade attempt will be blocked in the GUI *System > Firmware & Registration* page.

If the contract expiry date is earlier than the release date for the GA .0 version of a higher major, minor, or patch version of firmware that is being uploaded, then the upgrade is denied and an error is displayed.

<!-- page 4255 -->

### Upgrading firmware in the GUI through FortiGuard

Until the support contract is renewed, FortiGuard upgrades will be unavailable, namely, the *Confirm and Backup* *Config* button will be grayed out. However, you will be able to view the FortiGate firmware images available on FortiGuard using *Latest*, *All Upgrades*, and *All Downgrades* tabs and this functionality will be restored upon support contract renewal.

### Upgrading firmware in the CLI

The following example demonstrates what occurs when upgrading the firmware to a patch build and to a higher version with a license expiry date that is earlier than the major GA .0 version release date in the CLI. The major upgrade attempts and fails to upgrade the firmware from FortiOS 7.4.0 to 7.6.3.

This behavior is also observed for minor and patch upgrades with a license expiry date that is earlier than the major GA .0 version release date of the minor or patch firmware targeted for the upgrade.

<!-- page 4256 -->

**To upgrade the firmware to a higher major version:**

**1.** Confirm the current firmware version:

```
# get system status
Version: FortiGate-301E v7.4.0,build2303,230307 (interim)
```

**2.** Upgrade the firmware:

```
# execute restore image tftp
                              v763-B1505-GA-F_B234847_FGT_301E.out 172.16.200.55
......
Firmware update licence is expired! Please update to a valid licence.
Command fail. Return code -180
```

If your firmware support contract has expired, please contact your Fortinet Sales/Partner for details on renewing it.

### Troubleshooting

**To verify the presence of the FMWR license:**

```
# diagnose test update info contract
…
System contracts:
    ENHN,Thu May
                  1 2025
    COMP,Thu May
                  1 2025
    FMWR,Thu May
                  1 2025
…
Support contract: pending_registration=255 got_contract_info=1
    account_id=[xxxxxxxx@fortinet.com] company=[Fortinet] industry=[Technology]
SerialNumber=FGVMxxxxxxxxxx|Contract=AVDB-1-06-20250503:0:1:1:0*AVEN-1-06-20250503:0:1:1:0*NIDS-1-
06-20250503:0:1:1:0*SPRT-1-20-202
50503:0:1:1:0*ZHVO-1-06-20250503:0:1:1:0*SWNO-1-06-20250503:0:1:1:0*SWNM-1-06-
20250503:0:1:1:0*SWNC-1-06-20250503:0:1:1:0*FGSA-1-06-2
0250503:0:1:1:0*SPAM-1-06-20250503:0:1:1:0*ISSS-1-06-20250503:0:1:1:0*IPMC-1-06-
20250503:0:1:1:0*IOTH-1-06-20250503:0:1:1:0*FURL-1-06
-20250503:0:1:1:0*FRVS-1-06-20250503:0:1:1:0*FMWR-1-06-20250503:0:1:1:0*FMGC-1-06-
20250503:0:1:1:0*FCSS-1-10-20250503:0:1:1:0*FAZC-1-
06-20250503:0:1:1:0*DLDB-1-06-20250516:0:1:1:0*ENHN-1-20-20250503:0:1:1:0*COMP-1-20-
20250503:0:1:1:0|
…
```

In the special scenario where the FMWR license information is missing, the FortiGate will not be allowed to upgrade. This scenario may occur when running on an EVAL license, where FMWR license is not supported.

<!-- page 4257 -->

## Enhanced firmware upgrade management for extension devices

FortiGate allows users to dismiss specific firmware upgrade prompts for extension devices, helping reduce unnecessary notifications. When a recommended firmware release is available, an *Upgrade Available* notification appears on both the *System > Firmware & Registration* page and the device management pages. Users can choose to hide notifications for builds they do not intend to install.

Upgrade logs IDs have been added to distinguish between automatic and manual upgrades, and email alerts include detailed status updates. Logs are triggered when auto-upgrade is enabled or disabled, a new firmware is detected, and when the upgrade completes or fails. After disabling auto-upgrade and performing an update, the login GUI prompts users to manually confirm their auto-upgrade preference.

**New log IDs:**

- Log ID **22096**: Auto-upgrade completed successfully

```
date=2026-02-04 time=16:26:00 id=7603170842209419270 itime="2026-02-04 16:26:01" euid=3 epid=3
dsteuid=3 dstepid=3 logflag=0 logver=800000123 logid=0100022096 type="event" subtype="system"
level="information" msg="Automatic upgrade complete" logdesc="An automatic firmware upgrade
was completed" version="8.0.0" eventtime=1770251160711843738 tz="-0800" nodecount=1 fgtcount=1
upgradesource="auto-firmware-upgrade" devid="FGVM<serial number>" vd="root" csf="csf_97_vdom"
dtime="2026-02-04 16:26:00" itime_t=1770251161 devname="FGT-97-vdom-209"
```

- Log ID **22097**: Auto-upgrade failed

```
date=2025-07-12 time=18:12:58 eventtime=1752369177089407840 tz="-0700" logid="0100022097"
type="event" subtype="system" level="warning" vd="root" logdesc="An automatic firmware upgrade
failed" msg="Automatic upgrade failed after reaching state confirmed" upgradesource="auto-
firmware-upgrade" reason="firmware changed" version="7.6.7" nodecount=1 fgtcount=1
failuredev="FGT40F0000000000"
```

<!-- page 4258 -->
**Login prompt:**

- When auto-upgrade is disabled, no option is preselected in the setup wizard and Enable is marked as recommended. Enable or Disable must be selected to proceed.

- When auto-upgrade is enabled, *Enable* is pre-selected.

**To dismiss extension device upgrade notifications in the GUI:**

**1.** Go to *System > Firmware & Registration*. The recommended upgrade notifications are shown in the *Upgrade Status* column. **2.** Hover over a notification and click *Dismiss reminder* to remove the notification.

The page refreshes and the notification is no longer displayed.

<!-- page 4259 -->

**3.** Go to *WiFi & Switch Controller > Managed FortiSwitches*. The notification is also no longer displayed on the page.

**4.** Hover over a notification on this page and click *Dismiss reminder* to remove the notification.

<!-- page 4260 -->

The page refreshes and the notification is no longer displayed.

**To dismiss extension device upgrade notifications in the CLI:**

```
config system device-upgrade-exemptions
    edit 1
        set fortinet-device <device>
        set version <version>
    next
end
```

| **Option** | **Description** |
|---|---|
| `fortinet-device <device>` | Fortinet extension device (FortiAP, FortiSwitch, FortiExtender). |
| `version <version>` | Highest version of Fortinet firmware to exempt (format in Major.minor.patch, such as 7.6.4). |

For example, to dismiss the version 7.6.2 notification for the FortiSwitch 248E-POE:

```
config system device-upgrade-exemptions
    edit 1
        set fortinet-device "S248EP"
        set version 7.6.2
    next
end
```

<!-- page 4261 -->
