---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "Device Manager"
title: "Firmware templates"
pages: [394, 405]
---

# Firmware templates

<!-- page 394 -->

Firmware templates define what firmware version should be installed on FortiGates and all access devices, such as FortiAP, FortiSwitch, and FortiExtender. You can assign the templates to one or more devices.

After the template is assigned to a device, the device is required to have the specified version installed. You can use the *Firmware Template* column on the *Device Manager > Device & Groups* pane to view the status of the device with the firmware version specified in the assigned template.

The template can include a schedule to automatically start the firmware upgrades, or you can manually initiate firmware upgrades.

Following is an overview of how to use firmware templates:

**1.** Create a firmware template for one or more products. See Creating firmware templates on page 395. **2.** Assign the firmware template to one or more devices. See Assigning firmware templates to devices on page 399. Firmware templates with a schedule will automatically start the firmware upgrades on assigned devices at the scheduled day and time. For firmware templates without a schedule, you can manually initiate the firmware upgrades on assigned devices when you are ready. See Upgrading devices now on page 402. **3.** Preview the upgrade. See Previewing upgrades on page 402. **4.** Optionally, stage the upgrade by preloading the firmware image files for FortiAP, FortiSwitch and FortiExtender devices. See Staging firmware upgrades on FortiAP, FortiSwitch, and FortiExtender on page 400. **5.** View upgrade history. See Reviewing upgrade history on page 402. **6.** View the firmware upgrade report. See Viewing the firmware upgrade report on page 403.

<!-- page 395 -->

**7.** Monitor device adherence to the firmware template by using the *Firmware Template* column on the *Device* *Manager > Device & Groups* pane in *Table View*.

You can also edit and delete firmware templates. See Editing firmware templates on page 398 and Deleting firmware templates on page 399.

FortiGate devices must have a valid Firmware & General Updates (FMWR) contract in order for firmware updates to be performed through FortiManager. This applies to firmware images from FortiGuard and images that are manually uploaded to FortiManager. When a FortiGate device is added to the FortiManager, a 24 hour grace period is provided in which firmware updates can be applied without a license to allow time for the FMWR contract information to synchronize from FortiCare. FortiManager expects the managed device to be on the same FortiCloud account, or have the device serial number added in FortiGuard's auth list.

## Firmware template upgrade sequence

When a firmware template's upgrade process is triggered, assigned FortiGate devices and their fabric devices will be upgraded in the following order:

**1.** FortiGate **2.** FortiSwitch (when a FortiGate manages multiple FortiSwitch devices, the upgrade process occurs sequentially, with each FortiSwitch being updated one at a time) **3.** FortiAP **4.** FortiExtender

When a device in the sequence is offline, the upgrade process and all subsequent tasks will be forced to stop (for example, if a FortiSwitch upgrade fails because a device is offline, the firmware template will not proceed to upgrade the FortiAP devices). However, this does not affect other assigned FortiGate devices being upgraded concurrently under the same template.

## Creating firmware templates

With firmware templates, you can specify which firmware version to install on your FortiGate devices, as well as associated access devices including FortiAP, FortiSwitch, and FortiExtender. You have the option to schedule automatic firmware upgrades or create a template without a schedule, allowing for manual initiation of the upgrade process when needed. Additionally, you can choose the type of upgrade path to use.

Administrators can optionally stage firmware upgrades for FortiAP, FortiSwitch, and FortiExtender devices, allowing them to preload the firmware images.

**Local images**

Administrators can optionally download firmware images from FortiCloud and import the image as a local image on FortiManager using the FortiGuard module. See Firmware images on page 1059.

<!-- page 396 -->

**To create firmware templates:**

**1.** Go to *Device Manager > Firmware Templates*. **2.** In the toolbar, click *Create New*. The *Create New Firmware Template* pane is displayed.

**3.** In the *Name* box, type a name. **4.** Create upgrade details: **a.** In the *Upgrade Details* area, click *Create New*. The *Create New Upgrade Firmware* dialog box is displayed.

<!-- page 397 -->

**b.** In the *Product* dropdown, select a product to upgrade. **c.** In the *Platform* dropdown, select the platform for the product. **d.** In the *Upgrade to* dropdown, select the target firmware version for the upgrade. **e.** Click *OK*. The upgrade details are saved. **5.** In the *Install Window* area, you can schedule the upgrade:

| **Schedule Type** | Specify whether to schedule the upgrade by selecting one of the following options: • *None*: Select to have no schedule. When a schedule is set to none, the upgrade will only occur when it is manually triggered by an administrator on demand. See Upgrading devices now on page 402 . • *Once*: Select to schedule the upgrade to occur once. • *Daily*: Select to schedule the upgrade to occur daily. • *Weekly*: Select to schedule the upgrade to occur weekly. • *On Board*: The *On Board* setting is recommended during a deployment campaign. The firmware version of assigned devices will be checked every 10 minutes. All devices will be upgraded according to this template when they come online, or when their image versions mismatch. If a template using the *On Board* schedule remains assigned to the managing FortiGate, the firmware enforcement can trigger again any time the fabric device's firmware does not match the template's firmware and the device is online. |
|---|---|

> If a template using the *On Board* schedule remains assigned to the managing FortiGate, the firmware enforcement can trigger again any time the fabric device's firmware does not match the template's firmware and the device is online.

| **Day** | Available when you select *Weekly*. Select what day of the week to run the upgrade. |
|---|---|
| **Start Time** | Available when you select *Once*, *Daily*, or *Weekly*. Specify what time to start the upgrade. |
| **End Time** | Available when you select *Once*, *Daily*, or *Weekly*. Specify what time to end the upgrade. If the upgrade is not completed by the end time, the upgrade stops. |

**6.** In the *Upgrade Options* area, set the following options:

| **Boot from Alternate** **Partition After Upgrade** | Applies only to FortiGates. Select to upgrade the inactive partition. Clear to skip the inactive partition during upgrade. Selecting this option causes the device to reboot twice during the upgrade process: first to upgrade the inactive partition, and second to boot back into the active partition. |
|---|---|
| **Let Device Download** **Firmware from FortiGuard** | Select to have the device download the firmware from FortiGuard for the upgrade. Clear to have the device download the firmware from FortiManager. |
| **Upgrade Path** | Select one of the following options: • *Skip All Intermediate Steps in Upgrade Path If Possible*: Select to skip some builds in an upgrade path. • *Follow The Recommended Upgrade Path*: Select to install all builds in an upgrade path. The *Follow The Recommended Upgrade Path* feature is not supported when FortiManager is operating in a closed network. Each image in the path must instead be imported to FortiManager and manually pushed to the managed devices in the correct order. You can view the recommended upgrade path at support.fortinet.com. |

> The *Follow The Recommended Upgrade Path* feature is not supported when FortiManager is operating in a closed network. Each image in the path must instead be imported to FortiManager and manually pushed to the managed devices in the correct order. You can view the recommended upgrade path at support.fortinet.com.

| **Only upgrade FortiGate** **Clusters with all members** **up** | When enabled, if any HA secondary node is down, the firmware upgrade will be skipped for the HA cluster. |
|---|---|

<!-- page 398 -->

**7.** Optionally, enable *Staging Upgrade* to preload the firmware images on FortiAP, FortiSwitch and FortiExtender devices.

| **Staging Upgrade** | Enable to expand the *Staging Upgrade* section and configure staging options. When enabled, firmware image files are preloaded to FortiAP, FortiSwitch and FortiExtender devices according to the preloading schedule. This option is displayed only for *Firmware Templates* that include FortiAP, FortiSwitch, or FortiExtender platforms in the *Platform* table under the *Upgrade Details* section. |
|---|---|

> This option is displayed only for *Firmware Templates* that include FortiAP, FortiSwitch, or FortiExtender platforms in the *Platform* table under the *Upgrade Details* section.

| **Delete Preloaded Image** **After Upgrade** | Optionally, enable the *Delete Preload Images After Upgrade* option to remove the preloaded FortiAP, FortiSwitch, and FortiExtender images after the controller image upgrade task has been completed. By default, this option is toggled off. |
|---|---|
| **Preloading Schedule** | Under *Preloading Schedule*, select one of the following options: • **Immediate**: The controllers' image transmitting task is triggered manually by going to *Device Manager > Firmware Templates* and clicking *Upgrade Preload* found under the *More* dropdown menu. • **One-time**: The controllers' image transmitting task is performed according the set schedule. |

**8.** Click *OK*. The upgrade template is created. **9.** Assign the template to one or more devices. See Assigning firmware templates to devices on page 399.

## Editing firmware templates

After creating firmware templates, you can edit them as needed.

<!-- page 399 -->

**To upgrade devices now:**

**1.** Go to *Device Manager > Firmware Templates*. The firmware templates are displayed in the content pane. **2.** Select a template, and click *Edit*. Alternately you can double-click a template, or right-click the template, and select *Edit*. The template opens for editing. **3.** Make changes, and click *OK* to save the changes.

## Deleting firmware templates

After creating firmware templates, you can delete them.

**To delete firmware templates:**

**1.** Go to *Device Manager > Firmware Templates*. The firmware templates are displayed in the content pane. **2.** Select a template, and click *Delete*. Alternately you can right-click the template, and select *Delete*. The template is deleted.

## Assigning firmware templates to devices

You must assign firmware templates to one or more devices to use the templates.

**To assign firmware templates to devices:**

**1.** Go to *Device Manager > Firmware Templates*. The firmware templates are displayed in the content pane. **2.** Select a template, and click *Assign to Device*. Alternately you can right-click the template, and select *Assign to Device*. The *Select Installation Targets* dialog box is displayed.

<!-- page 400 -->

**3.** In the *Available Entries* list, select one or more devices, and click *>* to move the devices to the *Selected* *Entries List*. The firmware template will be applied to devices in the *Selected Entries List*. **4.** Click *OK*. The firmware template is assigned to the devices in the *Selected Entries List*.

## Staging firmware upgrades on FortiAP, FortiSwitch, and FortiExtender

Using Firmware Templates, administrators can stage firmware upgrades for FortiAP, FortiSwitch, and FortiExtender by preloading the firmware files and executing the upgrade at a scheduled time.

This feature requires FortiGates be on FortiOS version 8.0.0 or later.

**To stage firmware upgrades using a Firmware Template:**

**1.** Create a Firmware Template with *Staging Upgrade* enabled. See Creating firmware templates on page 395. **2.** Under *Install Window*, configure the upgrade schedule by selecting one of the following schedule types.

- *None*: Select to have no schedule. When a schedule is set to none, the upgrade will only occur when it is manually triggered by an administrator on demand. See Upgrading devices now on page 402 .

- *Once*: Select to schedule the upgrade to occur once.

- *Daily*: Select to schedule the upgrade to occur daily.

- *Weekly*: Select to schedule the upgrade to occur weekly.

- *On Board*: The *On Board* setting is recommended during a deployment campaign. The firmware version of assigned devices will be checked every 10 minutes. All devices will be upgraded according to this template when they come online, or when their image versions mismatch.

<!-- page 401 -->

If a template using the *On Board* schedule remains assigned to the managing FortiGate, the firmware enforcement can trigger again any time the fabric device's firmware does not match the template's firmware and the device is online.

**3.** Under *Staging Upgrade*, configure the *Preloading Schedule* as *Immediate* or *One-time*.

- **Immediate**: The controllers' image transmitting task is triggered manually by going to *Device Manager* *> Firmware Templates* and clicking *Upgrade Preload* found under the *More* dropdown menu.

- **One-time**: The controllers' image transmitting task is performed according the set schedule. **4.** Assign the template to a device/device group.

**To trigger firmware image preloading for immediate schedules:**

**1.** Go to *Device Manager > Firmware Templates*. **2.** Select the Firmware Template from the table. **3.** In the toolbar, select *More > Upgrade Preload*. **4.** Click *OK* in the confirmation dialog.

### Related CLI commands

You can use the following command to diagnose and control upgrade staging.

```
diagnose fwmanager extension-device { image-list | image-delete | image-download | image-upload
| trigger-update | update-status}
```

- `<image-list>`: Query FortiGate side controller's image list (via Proxy API-REST API). Image filenames starting with 'EXTDEV_IMG_' are uploaded from FortiManager. The full image ID is downloaded from FDS directly.

- `<image-delete>`: Delete the FortiGate side controllers' image (via Proxy API-REST API).

- `<image-download>`: Let FortiGate download the controller's images from FDS directly (via Proxy API-REST API).

- `<image-upload>`: Let FortiGate download the controller's images from FortiManager's local images (via Proxy API-REST API).

- `<trigger-update>`: This option is used to trigger the controller image upgrading task from the CLI. When triggered, both the pre-load task and the staged image upgrade task will be executed sequentially (via Proxy API-REST API).

- `<update-status>`: This option is used to track the staging firmware management state mechanism status. It includes three status, *staging*, *upgrade-devices* and *done*. It is implemented by REST API queries, not from the fwmanager-daemon, so it cannot be used as a contrast to the GUI status check in the *Preview Pane*.

### Troubleshooting firmware image preloading

- The `diagnose debug cli 8` command is the primary troubleshooting tool for this feature. It displays all API requests and responses in the console, making it useful for diagnosing and debugging feature-related issues.

<!-- page 402 -->

- The `fwm-log` tool is used for troubleshooting from a log-tracking perspective, providing visibility into feature-related events and operations.

## Previewing upgrades

After assigning templates to one or more devices, you can preview the upgrade changes.

**To preview upgrades:**

**1.** Go to *Device Manager > Firmware Templates*. The firmware templates are displayed in the content pane. **2.** Select a template, and from the *More* menu, select *Upgrade Preview*. Alternately you can right-click the template, and select *Upgrade Preview*. The *Firmware Upgrade Preview* dialog box is displayed. **3.** Review the upgrade details, and click *Close*.

## Reviewing upgrade history

After using a firmware template, you can review the upgrade history for the template.

**To review upgrade history:**

**1.** Go to *Device Manager > Firmware Templates*. The firmware templates are displayed in the content pane. **2.** Select a template, and from the *More* menu, select *Upgrade History*. Alternately you can right-click the template, and select *Upgrade History*. The *Upgrade History* dialog box is displayed. **3.** Review the history, and click *Close*.

## Upgrading devices now

You can manually initiate a firmware template upgrade to upgrade assigned devices right now.

**To upgrade devices now:**

**1.** Go to *Device Manager > Firmware Templates*. The firmware templates are displayed in the content pane. **2.** Select a template, and from the *More* menu, select *Upgrade Now*. Alternately you can right-click the template, and select *Upgrade Now*. The *Upgrade Now* dialog box is displayed. **3.** Click *OK* to upgrade devices assigned to the template.

<!-- page 403 -->

## Viewing the firmware upgrade report

In FortiManager, you can view the firmware upgrade report to see information about the firmware upgrade.

**To view the firmware upgrade report:**

**1.** After the firmware upgrade template has finished running, go to *Device Manager > Firmware Templates*. **2.** Open the firmware upgrade report dialog using one of the following methods: **a.** Right-click on a firmware template, and select *Upgrade Reports*. **b.** Select a firmware template, and click *More > Upgrade Reports*.

**3.** Select an entry from the table, and click *View Report Details* to view the report for the selected device.

The firmware report includes the following information:

<!-- page 404 -->

| **Upgrade Status** | Status information about the upgrade. |
|---|---|
| **Upgrade Steps** | The upgrade path applied by the firmware upgrade template. Click to expand and view the summary and CLI changes. |

| **Summary** | The upgrade time, retrieve time, and revision number. |
|---|---|
| **CLI Changes** | The CLI changes implemented with the upgraded version. |

| **System Health Check** | Reports the results of the following system health checks from the FortiGate: • `get system status` • `diagnose sys flash list` • `diagnose debug config-error-log read` • `diagnose hardware sysinfo memory` • `diagnose debug crashlog read` |
|---|---|
| **Download** | Download a PDF copy of the report. |

**To view the device-level firmware upgrade report:**

**1.** After the device's firmware is updated, go to *Device Manager* and right-click on the upgraded device. **2.** Click *Upgrade Firmware*.

<!-- page 405 -->

**3.** Under the *Firmware Upgrade History* header, select an entry and click *View Report Details*.
