---
product: "FortiManager"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/88744714-e847-11f1-831c-8acd96f18539/FortiManager-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/7.6.9/administration-guide"
chapter: "Device Manager"
title: "Firmware templates"
pages: [359, 368]
---

# Firmware templates

<!-- page 359 -->

Firmware templates define what firmware version should be installed on FortiGates and all access devices, such as FortiAP, FortiSwitch, and FortiExtender. You can assign the templates to one or more devices.

<!-- page 360 -->

After the template is assigned to a device, the device is required to have the specified version installed. You can use the *Firmware Template* column on the *Device Manager > Device & Groups* pane to view the status of the device with the firmware version specified in the assigned template.

The template can include a schedule to automatically start the firmware upgrades, or you can manually initiate firmware upgrades.

Following is an overview of how to use firmware templates:

**1.** Create a firmware template for one or more products. See Creating firmware templates on page 361. **2.** Assign the firmware template to one or more devices. See Assigning firmware templates to devices on page 364. Firmware templates with a schedule will automatically start the firmware upgrades on assigned devices at the scheduled day and time. For firmware templates without a schedule, you can manually initiate the firmware upgrades on assigned devices when you are ready. See Upgrading devices now on page 366. **3.** Preview the upgrade. See Previewing upgrades on page 365. **4.** View upgrade history. See Reviewing upgrade history on page 366. **5.** View the firmware upgrade report. See Viewing the firmware upgrade report on page 366. **6.** Monitor device adherence to the firmware template by using the *Firmware Template* column on the *Device* *Manager > Device & Groups* pane in *Table View*.

You can also edit and delete firmware templates. See Editing firmware templates on page 364 and Deleting firmware templates on page 364.

FortiGate devices must have a valid Firmware & General Updates (FMWR) contract in order for firmware updates to be performed through FortiManager. This applies to firmware images from FortiGuard and images that are manually uploaded to FortiManager. When a FortiGate device is added to the FortiManager, a 24 hour grace period is provided in which firmware updates can be applied without a license to allow time for the FMWR contract information to synchronize from FortiCare. FortiManager expects the managed device to be on the same FortiCloud account, or have the device serial number added in FortiGuard's auth list.

## Firmware template upgrade sequence

When a firmware template's upgrade process is triggered, assigned FortiGate devices and their fabric devices will be upgraded in the following order:

**1.** FortiGate **2.** FortiSwitch (when a FortiGate manages multiple FortiSwitch devices, the upgrade process occurs sequentially, with each FortiSwitch being updated one at a time) **3.** FortiAP **4.** FortiExtender

When a device in the sequence is offline, the upgrade process and all subsequent tasks will be forced to stop (for example, if a FortiSwitch upgrade fails because a device is offline, the firmware template will not proceed to

<!-- page 361 -->

upgrade the FortiAP devices). However, this does not affect other assigned FortiGate devices being upgraded concurrently under the same template.

## Creating firmware templates

With firmware templates, you can specify what firmware to install on FortiGate and the following associated access device: FortiAP, FortiSwitch, and FortiExtender.

Firmware images for FortiExtender are not available on FortiGuard. Before you can select a firmware image for FortiExtender in a firmware template, you must download the firmware image from the Customer Service & Support site, and import the image to FortiManager by using the FortiGuard module. See Firmware images on page 934.

You can schedule when to automatically start the firmware upgrades. Alternately, you can create a firmware template without a schedule, and manually initiate the firmware upgrade when you are ready.

You can also specify what type of upgrade path to use.

**To create firmware templates:**

**1.** Go to *Device Manager > Firmware Templates*. **2.** In the toolbar, click *Create New*. The *Create New Firmware Template* pane is displayed.

<!-- page 362 -->

**3.** In the *Name* box, type a name. **4.** Create upgrade details: **a.** In the *Upgrade Details* area, click *Create New*. The *Create New Upgrade Firmware* dialog box is displayed.

**b.** In the *Product* dropdown, select a product to upgrade. **c.** In the *Platform* dropdown, select the platform for the product. **d.** In the *Upgrade to* dropdown, select the target firmware version for the upgrade. **e.** Click *OK*. The upgrade details are saved. **5.** In the *Install Window* area, you can schedule the upgrade:

<!-- page 363 -->

| **Schedule Type** | Specify whether to schedule the upgrade by selecting one of the following options: • *None*: Select to have no schedule. When a schedule is set to none, the upgrade will only occur when it is manually triggered by an administrator on demand. See Upgrading devices now on page 366. • *Once*: Select to schedule the upgrade to occur once. • *Daily*: Select to schedule the upgrade to occur daily. • *Weekly*: Select to schedule the upgrade to occur weekly. • *On Board*: Select to enforce the firmware version for managed fabric devices (FortiAP, FortiSwitch, or FortiExtender). Firmware version enforcement is performed whenever the device is online and its version does not match the template's. The chosen firmware version will be installed on the device even if the device is already on a later firmware version. If the template remains assigned to the managing FortiGate, the firmware enforcement will trigger again any time the fabric device's firmware does not match the template's firmware and the device is online. |
|---|---|
| **Day** | Available when you select *Weekly*. Select what day of the week to run the upgrade. |
| **Start Time** | Available when you select *Once*, *Daily*, or *Weekly*. Specify what time to start the upgrade. |
| **End Time** | Available when you select *Once*, *Daily*, or *Weekly*. Specify what time to end the upgrade. If the upgrade is not completed by the end time, the upgrade stops. |

**6.** In the *Upgrade Options* area, set the following options:

| **Boot from Alternate** **Partition After Upgrade** | Applies only to FortiGates. Select to upgrade the inactive partition. Clear to skip the inactive partition during upgrade. Selecting this option causes the device to reboot twice during the upgrade process: first to upgrade the inactive partition, and second to boot back into the active partition. |
|---|---|
| **Let Device Download** **Firmware from FortiGuard** | Select to have the device download the firmware from FortiGuard for the upgrade. Clear to have the device download the firmware from FortiManager. |
| **Upgrade Path** | Select one of the following options: • *Skip All Intermediate Steps in Upgrade Path If Possible*: Select to skip some builds in an upgrade path. • *Follow The Recommended Upgrade Path*: Select to install all builds in an upgrade path. |
|  | The *Follow The Recommended Upgrade Path* feature is not supported when FortiManager is operating in a closed network. Each image in the path must instead be imported to FortiManager and manually pushed to the managed devices in the correct order. You can view the recommended upgrade path at support.fortinet.com. |
| **Only upgrade FortiGate** **Clusters with all members** **up** | When enabled, if any HA secondary node is down, the firmware upgrade will be skipped for the HA cluster. |

<!-- page 364 -->

**7.** Click *OK*. The upgrade template is created. **8.** Assign the template to one or more devices. See Assigning firmware templates to devices on page 364.

## Editing firmware templates

After creating firmware templates, you can edit them as needed.

**To upgrade devices now:**

**1.** Go to *Device Manager > Firmware Templates*. The firmware templates are displayed in the content pane. **2.** Select a template, and click *Edit*. Alternately you can double-click a template, or right-click the template, and select *Edit*. The template opens for editing. **3.** Make changes, and click *OK* to save the changes.

## Deleting firmware templates

After creating firmware templates, you can delete them.

**To delete firmware templates:**

**1.** Go to *Device Manager > Firmware Templates*. The firmware templates are displayed in the content pane. **2.** Select a template, and click *Delete*. Alternately you can right-click the template, and select *Delete*. The template is deleted.

## Assigning firmware templates to devices

You must assign firmware templates to one or more devices to use the templates.

<!-- page 365 -->

**To assign firmware templates to devices:**

**1.** Go to *Device Manager > Firmware Templates*. The firmware templates are displayed in the content pane. **2.** Select a template, and click *Assign to Device*. Alternately you can right-click the template, and select *Assign to Device*. The *Select Installation Targets* dialog box is displayed.

**3.** In the *Available Entries* list, select one or more devices, and click *>* to move the devices to the *Selected* *Entries List*. The firmware template will be applied to devices in the *Selected Entries List*. **4.** Click *OK*. The firmware template is assigned to the devices in the *Selected Entries List*.

## Previewing upgrades

After assigning templates to one or more devices, you can preview the upgrade changes.

**To preview upgrades:**

**1.** Go to *Device Manager > Firmware Templates*. The firmware templates are displayed in the content pane. **2.** Select a template, and from the *More* menu, select *Upgrade Preview*. Alternately you can right-click the template, and select *Upgrade Preview*. The *Firmware Upgrade Preview* dialog box is displayed. **3.** Review the upgrade details, and click *Close*.

<!-- page 366 -->

## Reviewing upgrade history

After using a firmware template, you can review the upgrade history for the template.

**To review upgrade history:**

**1.** Go to *Device Manager > Firmware Templates*. The firmware templates are displayed in the content pane. **2.** Select a template, and from the *More* menu, select *Upgrade History*. Alternately you can right-click the template, and select *Upgrade History*. The *Upgrade History* dialog box is displayed. **3.** Review the history, and click *Close*.

## Upgrading devices now

You can manually initiate a firmware template upgrade to upgrade assigned devices right now.

**To upgrade devices now:**

**1.** Go to *Device Manager > Firmware Templates*. The firmware templates are displayed in the content pane. **2.** Select a template, and from the *More* menu, select *Upgrade Now*. Alternately you can right-click the template, and select *Upgrade Now*. The *Upgrade Now* dialog box is displayed. **3.** Click *OK* to upgrade devices assigned to the template.

## Viewing the firmware upgrade report

In FortiManager, you can view the firmware upgrade report to see information about the firmware upgrade.

**To view the firmware upgrade report:**

**1.** After the firmware upgrade template has finished running, go to *Device Manager > Firmware Templates*. **2.** Open the firmware upgrade report dialog using one of the following methods:

<!-- page 367 -->

**a.** Right-click on a firmware template, and select *Upgrade Reports*. **b.** Select a firmware template, and click *More > Upgrade Reports*.

**3.** Select an entry from the table, and click *View Report Details* to view the report for the selected device.

The firmware report includes the following information:

<!-- page 368 -->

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

**1.** After the device's firmware is updated, go to *Device Manager* and right-click on the upgraded device. **2.** Click *Upgrade Firmware*. **3.** Under the *Firmware Upgrade History* header, select an entry and click *View Report Details*.
