---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "System Settings"
title: "Administrative Domains (ADOMs)"
pages: [1190, 1228]
---

# Administrative Domains (ADOMs)

<!-- page 1190 -->

Administrative domains (ADOMs) enable administrators to manage only those devices that they are specifically assigned, based on the ADOMs to which they have access. When the ADOM mode is advanced, FortiGate devices with multiple VDOMs can be divided among multiple ADOMs.

Administrator accounts can be tied to one or more ADOMs, or denied access to specific ADOMs. When a particular administrator logs in, they see only those devices or VDOMs that have been enabled for their account. Super user administrator accounts, such as the `admin` account, can see and maintain all ADOMs and the devices within them.

When FortiAnalyzer features are enabled, each ADOM specifies how long to store and how much disk space to use for its logs. You can monitor disk utilization for each ADOM and adjust storage settings for logs as needed.

The maximum number of ADOMs you can add depends on the FortiManager system model. Please refer to the FortiManager data sheet and Release Notes for more information.

By default, ADOMs are disabled. Enabling and configuring ADOMs can only be done by administrators with the *Super_User* profile. See Administrators on page 1253.

Non-FortiGate devices, except for FortiAnalyzer devices, are automatically located in specific ADOMs for their device type. They cannot be moved to other ADOMs. One FortiAnalyzer device can be added to each ADOM. For more information, see Add FortiAnalyzer or FortiAnalyzer BigData on page 155.

## Root ADOM

The *root ADOM* type is *FortiGate*.When ADOMs are disabled, only the root ADOM is visible. When ADOMs are enabled, other default ADOMs are visible too.

Unauthorized devices display in the root ADOM.

See also Default device type ADOMs on page 1190.

## Default device type ADOMs

When ADOMs are enabled, FortiManager includes default ADOMs for specific types of devices. When you add one or more of these devices to FortiManager, the devices are automatically added to the appropriate ADOM, and the ADOM becomes selectable. When a default ADOM contains no devices, the ADOM is not selectable.

For example, when you add a FortiClient EMS device to the FortiManager, the FortiClient EMS device is automatically added to the default FortiClient ADOM. After the FortiClient ADOM contains a FortiClient EMS device, the FortiClient ADOM is selectable when you log into FortiManager or when you switch between ADOMs.

You can view all of the ADOMs, including default ADOMs without devices, on the *System Settings > ADOMs* pane.

<!-- page 1191 -->

## ADOM types

When ADOMs are enabled, you can create ADOMs and select a type. The type of ADOM determines what types of devices you can add to the ADOM. FortiManager supports the following types of ADOMs:

| **Fabric** | You can add FortiGate and other types of devices from a Security Fabric to an ADOM with *Fabric* type selected. |
|---|---|
| **FortiGate** | You can add only FortiGate devices to an ADOM with *FortiGate* type selected. |
| **FortiCarrier** | You can add only FortiCarrier devices to an ADOM with *FortiCarrier* type selected. |
| **FortiFirewall** | You can add only FortiFirewall devices to an ADOM with *FortiFirewall* type selected. |
| **FortiFirewallCarrier** | You can add only FortiFirewall Carrier devices to an ADOM with *FortiFirewallCarrier* type selected. |
| **FortiProxy** | You can only add FortiProxy devices to an ADOM with *FortiProxy* type selected. See FortiProxy ADOMs on page 1191. |

See Creating ADOMs on page 1200.

### FortiProxy ADOMs

You can create FortiProxy ADOMs to centrally manage FortiProxy devices using FortiManager. See Creating ADOMs on page 1200.

The following FortiManager modules are available in FortiProxy ADOMs:

| **FortiManager Module** | **Features available in FortiProxy ADOM** |
|---|---|
| **Device Manager on page 97** | Use the *Device Manager* pane to add FortiProxy devices, manage device firmware, and install device and policy package configuration changes to managed devices. You can also monitor managed FortiProxy devices from the *Device Manger* pane. Using the device database, you can configure managed FortiProxy devices. FortiManager additionally supports managing FortiProxy devices operating in an HA cluster, including upgrading the firmware of the operating cluster. |
| **FortiManager Module** | **Features available in FortiProxy ADOM** |
|  | **Upgrading a FortiProxy cluster** When FortiManager initiates a firmware upgrade on a managed FortiProxy HA cluster, it performs an uninterrupted upgrade which follows this process: **1.** FortiManager sends the firmware image to the primary FortiProxy. **2.** The primary FortiProxy forwards the image to the secondary device. **3.** The secondary FortiProxy performs the upgrade first and then assumes the role of primary. **4.** The original primary device assumes the role of secondary and completes its upgrade. **5.** Once the upgrade is complete, the original primary FortiProxy again assumes the role of primary. For more information, see Device Manager on page 97. |

> **Upgrading a FortiProxy cluster** When FortiManager initiates a firmware upgrade on a managed FortiProxy HA cluster, it performs an uninterrupted upgrade which follows this process: **1.** FortiManager sends the firmware image to the primary FortiProxy. **2.** The primary FortiProxy forwards the image to the secondary device. **3.** The secondary FortiProxy performs the upgrade first and then assumes the role of primary. **4.** The original primary device assumes the role of secondary and completes its upgrade. **5.** Once the upgrade is complete, the original primary FortiProxy again assumes the role of primary.

| **Policy & Objects on page 419** | Configure policies and objects for FortiProxy devices, including: • Create a new FortiProxy firewall policy on page 517 • Create a new FortiProxy proxy auto-configuration (PAC) policy on page 519 • FortiProxy content analysis objects on page 645 For more information, see Policy & Objects on page 419. |
|---|---|
| **VPN Manager on page 802** | Use the *VPN Manager* pane to enable and use central VPN management. You can view and configure IPsec VPN and Agentless VPN settings that you can install to one or more devices. For more information, see VPN Manager on page 802. |
| **Fabric View on page 851** | The *Fabric View* module enables you to view and create fabric connectors. For more information, see Fabric View on page 851. |
| **FortiGuard on page 1037** | View and manage FortiGuard services for FortiProxy devices. For more information, see FortiGuard on page 1037. |
| **System Settings on page** **1165** | Configure FortiManager system settings. For more information, see System Settings on page 1165. |

<!-- page 1192 -->

FortiProxy ADOMs cannot be upgraded or downgraded. If another FortiProxy ADOM version is required, you can move your FortiProxy device(s) into another FortiProxy ADOM created on the selected version.

<!-- page 1193 -->

## Organizing devices into ADOMs

You can organize devices into ADOMs to allow you to better manage these devices. Devices can be organized by whatever method you deem appropriate, for example:

- Firmware version: group all devices with the same firmware version into an ADOM.

- Geographic regions: group all devices for a specific geographic region into an ADOM, and devices for a different region into another ADOM.

- Administrative users: group devices into separate ADOMs based for specific administrators responsible for the group of devices.

- Customers: group all devices for one customer into an ADOM, and devices for another customer into another ADOM.

## Enabling and disabling the ADOM feature

By default, ADOMs are disabled. Enabling and configuring ADOMs can only be done by super user administrators.

When ADOMs are enabled, the *Device Manager*, *Policy & Objects*, *AP Manager*, and *VPN Manager* panes are displayed per ADOM. If FortiAnalyzer features are enabled, the *FortiView*, *Log View*, *Incidents & Alerts*, and *Reports* panes are also displayed per ADOM. You select the ADOM you need to work in when you log into the FortiManager unit. Switching between ADOMs on page 42.

ADOMs must be enabled to support FortiMail and FortiWeb logging and reporting. When a FortiMail or FortiWeb device is authorized, the device is added to the respective default ADOM and is visible in the left-hand tree menu.

FortiGate and FortiCarrier devices cannot be grouped into the same ADOM. FortiCarrier devices are added to a specific default FortiCarrier ADOM.

**To enable the ADOM feature:**

**1.** Log in to the FortiManager as a super user administrator. **2.** Go to *Dashboard*. **3.** In the *System Information* widget, toggle the *Administrative Domain* switch to *ON*. You will be automatically logged out of the FortiManager and returned to the log in screen.

**To disable the ADOM feature:**

**1.** Remove all the devices from all non-root ADOMs. That is, add all devices to the root ADOM. **2.** Delete all non-root ADOMs. See Deleting ADOMs on page 1205. Only after removing all the non-root ADOMs can ADOMs be disabled. **3.** Go to *Dashboard*. **4.** In the *System Information* widget, toggle the *Administrative Domain* switch to *OFF*.

<!-- page 1194 -->

You will be automatically logged out of the FortiManager and returned to the log in screen.

The ADOMs feature cannot be disabled if ADOMs are still configured and have managed devices in them.

## ADOM device modes

ADOM deployment can have two device modes: *Normal* (default) and *Advanced*.

- In *Normal* mode, you cannot assign different FortiGate VDOMs to different ADOMs. The FortiGate unit can only be added to a single ADOM.

- In *Advanced* mode, you can assign a VDOM from a single device to a different ADOM. This allows you to analyze data for individual VDOMs, but will result in more complicated management scenarios. It is recommended only for advanced users.

FortiManager does not support splitting FortiGate VDOMs between multiple ADOMs in different ADOM modes (normal/backup).

To change from *Advanced* mode back to *Normal* mode, you must ensure no FortiGate VDOMs are assigned to an ADOM.

**To change the ADOM device mode:**

**1.** Go to *System Settings > Advanced > Miscellaneous Settings*. **2.** In the *ADOM Mode* field, select either *Normal* or *Advanced*. **3.** Select *Apply* to apply your changes.

While in *Workspace* mode with *Advanced* ADOM mode enabled, changes made to a managed device's database in the *Device Manager* are automatically saved and applied, and the *Save* button is not selectable.

## ADOM modes

When creating an ADOM, the mode can be set to *Normal* or *Backup*.

### Normal mode ADOMs

When creating an ADOM in normal mode, the ADOM is considered *Read/Write*, where you are able to make changes to the ADOM and managed devices from the FortiManager. FortiGate units in the ADOM will query their own configuration every 5 seconds. If there has been a configuration change, the FortiGate unit will send a diff revision on the change to the FortiManager using the FGFM protocol.

<!-- page 1195 -->

### Backup mode ADOMs

Backup mode ADOMs are used to store the configurations of managed devices.

In backup mode, you cannot push new configuration changes from FortiManager to managed devices directly. Instead, changes are made using scripts run on the managed device, or through the device's GUI or CLI directly.

When adding a device to a backup ADOM, the device's configuration is automatically stored in the FortiManager device database, and revisions are sent to the FortiManager when the following specific conditions are met:

- Configuration change and session timeout

- Configuration change and log out

- Configuration change and reboot

- Manual configuration backup from the managed device

You can monitor and review the revision history for managed devices, and you can push existing revisions to managed devices.

Optionally, you can also import a device's objects (for example, firewall addresses) into the FortiManager's ADOM database, which allows these objects to be stored and shared with other managed devices. See Importing objects to backup ADOMs on page 1196.

In backup mode, scripting is still allowed for pushing scripts directly to FortiGate units.

**Enable fcp-cfg-service for backup mode ADOMs** In order to perform configuration backups from the CLI of a FortiGate device that is in a backup mode ADOM, you must first enable "`fcp-cfg-service`" using the following command on the FortiManager:

```
config system global
   set fcp-cfg-service enable
end
```

### Creating backup ADOMs

You can create an ADOM with backup mode enabled, and then add devices to the ADOM.

When an ADOM is in backup mode, the following panes are available:

- *Dashboard*

- *Device Manager*

- *Policy & Objects*

- *SD-WAN Manager*

- *Fabric View*

- *FortiAI*

- *FortiGuard*

- *System Settings*

**To create backup ADOMs:**

**1.** Go to *System Settings > ADOMs*, and click *Create New*. **2.** Set the following options, and click *OK*:

<!-- page 1196 -->

| Name | Type a name for the ADOM. |
|---|---|
| Type | Select the type of device and ADOM version. |
| Devices | Select a device. Alternately, you can add a device to the ADOM later by using the *Add Device* wizard. |
| Mode | Select *Backup*. |

The ADOM in backup mode is created.

### Importing objects to backup ADOMs

You can use the *Add Device* wizard to add FortiGate devices to an ADOM in backup mode.

After the FortiGate device is added, its entire configuration (including objects and policies) is available in FortiManager's device database.

The wizard then offers the option to import the configuration from the device. However, in an ADOM operating in backup mode, only objects are imported from the device configuration. Policies are not. Objects imported this way are stored in the ADOM database and can be shared with other managed devices within the same ADOM.

Alternatively, you can import objects from an existing (already added) device at any time, for example, if you want to share specific objects with other managed devices. Objects imported using this method are also stored in the ADOM database and can be shared with other devices in the same ADOM.

Objects must be manually imported into the FortiManager backup ADOM. They are not automatically synchronized to FortiManager when they are created, edited or deleted on the FortiGate.

Objects created on FortiManager can also be imported into the FortiGate. See Managing synchronization of FortiManager objects on FortiGate on page 1197.

### Importing FortiGate objects

**To import FortiGate objects to the ADOM database when adding devices:**

**1.** Go to *Device Manager > Device & Groups*, and click *Add Device*. **2.** Follow the *Add Device* wizard, until the *Import Now* button is displayed. **3.** Click *Import Now* to import firewall address and service objects to the ADOM database. **4.** Go to the *Policy & Objects* pane to view the objects. You can also create, edit, and delete objects.

**To import FortiGate objects to the ADOM database after adding devices:**

**1.** Go to *Device Manager > Device & Groups*. **2.** Select a device and click *Import Configuration*. The objects are imported into the ADOM database. **3.** Go to the *Policy & Objects* pane to view the objects. You can also create, edit, and delete objects.

<!-- page 1197 -->

### Managing synchronization of FortiManager objects on FortiGate

**To manage synchronization of FortiManager objects on FortiGate:**

**1.** In the FortiGate GUI, click the *Central Management* icon in the toolbar.

**2.** Click *View Details* to view the FortiManager Backup Objects Table. The table displays information about objects by status:

| **New** | Objects stored on the FortiManager backup ADOM that are not available locally. To import new objects to the local FortiGate, select them and click *Import* or *Import* *All*. |
|---|---|
| **Conflicting** | Local and FortiManager objects that are in conflict. To view a comparison of the objects, click *View Properties*. To replace a local object with the FortiManager object, select the object and click *Update*. |
| **Local Only** | Local objects that have not been imported to the FortiManager backup ADOM. To import local objects to FortiManager, use the FortiManager Import Configuration wizard. See Importing FortiGate objects on page 1196. |

### Controlling shared object visibility in backup ADOMs

By default, objects imported into a backup mode ADOM will be visible as shared objects in the ADOM. You can disable shared objects in backup ADOMs using the FortiManager CLI:

```
config system global
    set bkup-mode-shared-objs
        disable
                   Disable shared objects in backup ADOMs
        enable
                   Enable shared objects in backup ADOMs (default)
```

<!-- page 1198 -->
### Viewing read-only polices in backup ADOMs

When an ADOM is in backup mode, you can view information about read-only policies

**To view read-only polices:**

**1.** Ensure you are in an ADOM with backup mode enabled. **2.** Go to *Device Manager > Device & Groups*. **3.** In the tree menu, select the device group, for example, *Managed Devices*. The list of devices display in the content pane and in the bottom tree menu. **4.** In the bottom tree menu, select a device. The *System dashboard* is displayed. For a description of the widgets, see Device DB - Dashboard on page 221.

<!-- page 1199 -->

**5.** In the dashboard toolbar, you can view the configuration for the current revision to view policy information.

## Managing ADOMs

The ADOMs feature must be enabled before ADOMs can be created or configured. See Enabling and disabling the ADOM feature on page 1193.

To create and manage ADOMs, go to *System Settings > ADOMs*.

| **Create New** | Create a new ADOM. See Creating ADOMs on page 1200. |
|---|---|
| **Edit** | Edit the selected ADOM. This option is also available from the right-click menu. See Editing an ADOM on page 1204. |
| **Delete** | Delete the selected ADOM or ADOMs. You cannot delete default ADOMs. This option is also available from the right-click menu. See Deleting ADOMs on page 1205. |
| **Enter ADOM** | Switch to the selected ADOM. This option is also available from the right- click menu. |
| **Disable ADOM** | Disable the selected ADOM. This option is also available from the right-click menu. |
| **More** | Select *Expand Devices* to expand all of the ADOMs to show the devices in each ADOM. Select *Collapse Devices* to collapses the device lists. Select *ADOM Health Check* to generate a report that identifies whether any ADOMs contain problematic devices. See Checking ADOM health on page 1205. Select an ADOM, and click *Upgrade* to upgrade the ADOM. See also ADOM versions on page 1209. Some of these options are also available from the right-click menu. |
| **Search** | Enter a search term to search the ADOM list. |
| **Name** | The name of the ADOM. ADOMs are listed in the following groups: *Security Fabric*, *Central* *Management*, *Backup Mode* (if there are any backup mode ADOMs), and *Other Device Types*. A group can be collapsed or expanded by clicking the triangle next to its name. |
| **Firmware Version** | The firmware version of the ADOM. Devices in the ADOM should have the same firmware version. See ADOM versions on page 1209 for more information. |
| **Central Management** | Whether or not central management for VPN, FortiAP, or FortiSwitch is enabled for the ADOM. |
| **Devices** | The number of devices and VDOMs that the ADOM contains. The device list can be expanded or by clicking the triangle. |

<!-- page 1200 -->

### Creating ADOMs

ADOMs must be enabled, and you must be logged in as a super user administrator to create a new ADOM.

Consider the following when creating ADOMs:

- The maximum number of ADOMs that can be created depends on the FortiManager model. For more information, see the FortiManager data sheet at https://www.fortinet.com/products/management/fortimanager.html.

- You must use an administrator account that is assigned the *Super_User* administrative profile.

- You can add a device to only one ADOM. You cannot add a device to multiple ADOMs.

- You cannot add FortiGate and FortiCarrier devices to the same ADOM. FortiCarrier devices are added to a specific, default FortiCarrier ADOM.

<!-- page 1201 -->

- You can add one or more VDOMs from a FortiGate device to one ADOM. If you want to add individual VDOMs from a FortiGate device to different ADOMs, you must first enable advanced device mode. See ADOM device modes on page 1194.

- When FortiAnalyzer features are enabled, you can configure how an ADOM handles log files from its devices. For example, you can configure how much disk space an ADOM can use for logs, and then monitor how much of the allotted disk space is used. You can also specify how long to keep logs indexed in the SQL database and how long to keep logs stored in a compressed format.

**To create an ADOM:**

**1.** Ensure that ADOMs are enabled. See Enabling and disabling the ADOM feature on page 1193. **2.** Go to *System Settings > ADOMs*. **3.** Click *Create New* in the toolbar. The *Create New ADOM* pane is displayed.

**4.** Configure the following settings, then click *OK* to create the ADOM.

| **Name** | Type a name that allows you to distinguish this ADOM from your other ADOMs. ADOM names must be unique. |
|---|---|
| **Type** | Select *Fabric*, *FortiCarrier*, *FortiFirewall*, *FortiFirewall Carrier*, *FortiGate*, or *FortiProxy* from the dropdown menu. The ADOM type cannot be edited. Other device types are added to their respective default ADOM when authorized for central management with FortiManager. |
| **Time Zone** | Select the time zone for the ADOM. The selected time zone is used by all modules in the ADOM (for example, *Policy & Objects* and *System Settings*) except in the *Event Log* which uses the system time zone regardless of the selected ADOM. When FortiAnalyzer features are enabled, this time zone will be used when displaying data in *Log View* and *FortiView*. When FortiManager is managing a FortiAnalyzer, each FortiAnalyzer ADOM synchronizes its time zone from the corresponding FortiManager ADOM. |
|  | The *Default* time zone is the time zone set for the FortiManager. For more information, see Configuring the system time on page 71. |
| **Version** | Select the version of the devices in the ADOM. The ADOM version cannot be edited. |
| **Devices** | Add a device or devices with the selected versions to the ADOM. The search field can be used to find specific devices. See Assigning devices to an ADOM on page 1203. |
| **Mode** | Select *Normal* mode if you want to manage and configure the connected devices from the FortiManager GUI. Select *Backup* mode if you want to backup the configurations to the FortiManager, but configure each device locally. See ADOM modes on page 1194 for more information. |
| **Central Management** | Select the *VPN* checkbox to enable central VPN management. Select the *FortiAP* checkbox to enable central FortiAP management. This checkbox is selected by default. Select the *FortiSwitch* checkbox to enable central FortiSwitch management. This option is only available when the *Mode* is *Normal*. |
| **Default Device Selection for** **Install** | Select either *Select All* or *Deselect All*. This option is only available when the *Mode* is *Normal*. |
| **Perform Policy Check Before** **Every Install** | Turn *On* to perform a policy consistency check before every install. Only added or modified policies are checked. See Perform a policy consistency check on page 441. |

| **Action When** **Conflicts Occur** **During Policy** **Check** | Select an action to take when a conflict occurs during the automatic policy consistency check , either *Continue Installation* or *Stop* *Installation*. |
|---|---|

| **Auto-Push Policy Packages** **When Device Back Online** | Automatically push policy package updates to currently offline managed devices when the devices come back online. |
|---|---|
| **Data Policy** | Specify how long to keep logs in the indexed and compressed states. This section is only available when FortiAnalyzer features are enabled. See FortiAnalyzer features on page 46. |

| **Keep Logs for** **Analytics** | Specify how long to keep logs in the indexed state. During the indexed state, logs are indexed in the SQL database for the specified amount of time. Information about the logs can be viewed in the *FortiView*, *Incidents & Alerts*, and *Reports* modules. After the specified length of time expires, Analytics logs are automatically purged from the SQL database. |
|---|---|
| **Keep Logs for** **Archive** | Specify how long to keep logs in the compressed state. |

<!-- page 1202 -->

<!-- page 1203 -->

> During the compressed state, logs are stored in a compressed format on the FortiManager unit. When logs are in the compressed state, information about the log messages cannot be viewed in the *FortiView*, *Incidents & Alerts*, or *Reports* modules. After the specified length of time expires, Archive logs are automatically deleted from the FortiManager unit.

| **Disk Utilization** | Specify how much disk space to use for logs. This section is only available when FortiAnalyzer features are enabled. See FortiAnalyzer features on page 46. |
|---|---|

| **Maximum Allowed** | Specify the maximum amount of FortiManager disk space to use for logs, and select the unit of measure. The total available space on the FortiManager unit is shown. |
|---|---|
| **Analytics :** **Archive** | Specify the percentage of the allotted space to use for Analytics and Archive logs. Analytics logs require more space than Archive logs. For example, a setting of 70% and 30% indicates that 70% of the allotted disk space will be used for Analytics logs, and 30% of the allotted space will be used for Archive logs. Select the *Modify* checkbox to change the setting. |
| **Alert and Delete** **When Usage** **Reaches** | Specify at what data usage percentage an alert messages will be generated and logs will be automatically deleted. The oldest Archive log files or Analytics database tables are deleted first. |

### Assigning devices to an ADOM

To assign devices to an ADOM you must be logged in as a super user administrator. Devices cannot be assigned to multiple ADOMs.

**To assign devices to an ADOM:**

**1.** Go to *System Settings > ADOMs*. **2.** Double-click on an ADOM, right-click on an ADOM and then select the *Edit* from the menu, or select the ADOM then click *Edit* in the toolbar. The *Edit ADOM* pane opens. **3.** Click *Select Device*. The *Select Device* list opens on the right side of the screen. **4.** Select the devices that you want to add to the ADOM. Only devices with the same version as the ADOM can be added. The selected devices are displayed in the *Devices* list. If the ADOM mode is *Advanced* you can add separate VDOMs to the ADOM as well as units. **5.** When done selecting devices, click *Close* to close the *Select Device* list. **6.** Click *OK*. The selected devices are removed from their previous ADOM and added to this one.

### Assigning VDOMs to an ADOM

To assign VDOMs to an ADOM you must be logged in as a super user administrator and the ADOM mode must be *Advanced* (see ADOM device modes on page 1194). VDOMs cannot be assigned to multiple ADOMs.

<!-- page 1204 -->

**To assign VDOMs to an ADOM:**

**1.** Go to *System Settings > ADOMs*. **2.** Double-click on an ADOM, right-click on an ADOM and then select the *Edit* from the menu, or select the ADOM then click *Edit* in the toolbar. The *Edit ADOM* pane opens. **3.** Click *Select Device*. The *Select Device* list opens on the right side of the screen. **4.** Select the VDOMs that you want to add to the ADOM. Only VDOMs on devices with the same version as the ADOM can be added. The selected VDOMs are displayed in the *Devices* list. **5.** When done selecting VDOMs, click *Close* to close the *Select Device* list. **6.** Click *OK*. The selected VDOMs are removed from their previous ADOM and added to this one.

### Assigning administrators to an ADOM

Super user administrators can create other administrators and either assign ADOMs to their account or exclude them from specific ADOMs, constraining them to configurations and data that apply only to devices in the ADOMs they can access.

By default, when ADOMs are enabled, existing administrator accounts other than *admin* are assigned to the *root* domain, which contains all devices in the device list. For more information about creating other ADOMs, see Creating ADOMs on page 1200.

**To assign an administrator to specific ADOMs:**

**1.** Log in as a super user administrator. Other types of administrators cannot configure administrator accounts when ADOMs are enabled. **2.** Go to *System Settings > Administrators*. **3.** Double-click on an administrator, right-click on an administrator and then select the *Edit* from the menu, or select the administrator then click *Edit* in the toolbar. The *Edit Administrator* pane opens. **4.** Edit the *Administrative Domain* field as required, either assigning or excluding specific ADOMs. **5.** Select *OK* to apply your changes.

The *admin* administrator account cannot be restricted to specific ADOMs.

### Editing an ADOM

To edit an ADOM you must be logged in as a super user administrator. The ADOM type and version cannot be edited. For the default ADOMs, the name cannot be edited.

**To edit an ADOM:**

**1.** Go to *System Settings > ADOMs*. **2.** Double-click on an ADOM, right-click on an ADOM and then select *Edit* from the menu, or select the ADOM then click *Edit* in the toolbar. The *Edit ADOM* pane opens.

<!-- page 1205 -->

**3.** Edit the settings as required, and then select *OK* to apply the changes.

### Deleting ADOMs

To delete an ADOM, you must be logged in as a super-user administrator (see Administrator profiles on page 1288), such as the *admin* administrator.

Prior to deleting an ADOM:

- All devices must be removed from the ADOM. Devices can be moved to another ADOM, or to the root ADOM. See Assigning devices to an ADOM on page 1203.

**To delete an ADOM:**

**1.** Go to *System Settings > ADOMs*. **2.** Ensure that the ADOM or ADOMs being deleted have no devices in them. **3.** Select the ADOM or ADOMs you need to delete. **4.** Click *Delete* in the toolbar, or right-click and select *Delete*. **5.** Click *OK* in the confirmation box to delete the ADOM or ADOMs. **6.** If there are users or policy packages referring to the ADOM, they are displayed in the *ADOM References* *Detected* dialog. Click *Delete Anyway* to delete the ADOM or ADOMs. The references to the ADOMs are also deleted.

Default ADOMs cannot be deleted.

### Checking ADOM health

From the *System Settings > ADOMs* pane, you can check the status of all devices in all ADOMs. You can check the status of the following criteria for all devices in all ADOMs:

- Device connection is down.

- Device configuration status is not synchronized.

- Device policy package status is not synchronized.

You can also choose whether to exclude model devices from the health check.

When the health check status is displayed, you can view what ADOMs contain problematic devices, and go directly to the *Device Manager* pane in the ADOM with problematic devices. You can also return to the *ADOM Health Check* dialog box, and continue checking ADOM statuses.

<!-- page 1206 -->

**To check ADOM health:**

**1.** Go to *System Settings > ADOMs*. **2.** From the *More* menu, select *ADOM Health Check*. The *ADOM Health Check* dialog box is displayed.

**3.** In the *Health Check Criteria* section, select what items to check, and click *Check Now*. The results of the check are displayed. In the following example, *Warning ADOMs <number>* is selected, and the list of ADOMs with warnings are displayed. The *root* ADOM has a warning.

**4.** Under *Warning ADOMs <number>*, click the ADOM name to display the *Device Manager* pane, and view details about the warning. The *Device Manager* pane is displayed for the ADOM with the warning. The *ADOM Health Check* button remains at the bottom of the pane.

**5.** At the bottom-right of the *Device Manager* pane, click the *ADOM Health Check* button to return to the *ADOM Health Check* dialog box, and continue checking ADOMs.

<!-- page 1207 -->

The *ADOM Health Check* dialog box is displayed. **6.** Click *All ADOMs <number>*. A summary of all ADOMs is displayed. In the following example, a warning status (orange triangle) displays beside the *root* ADOM, and a synchronized status (green checkmark) displays beside the *64* ADOM.

**7.** Click the *x* on the top-right corner to close the dialog box.

### Locking an ADOM

If workspace is enabled, you must lock an ADOM prior to making changes in Policy & Objects, AP Manager, VPN Manager, FortiSwitch Manager, and Extender Manager, as well as performing any device-level changes to a device, such as upgrading firmware for a device.

When using the FortiManager API, the ADOM does not need to be locked in order to perform device-level changes.

Policy packages, policies, objects, policy blocks, and devices can be individually locked. See:

- Locking a policy package on page 1312

- Locking a policy on page 1313

- Locking an object on page 1314

- Locking a Policy Block on page 1314

- Locking a device on page 1311

In the GUI, the padlock icon shown next to the ADOM name on the banner and in the *All ADOMs* list will turn green when you lock an ADOM. If it is red, it means that another administrator has locked the ADOM.

When an ADOM is locked, other administrators are unable to make changes in that ADOM until you either unlock the ADOM, or log out of the FortiManager. Optionally, ADOM lock override can be enabled, allowing an administrator to unlock an ADOM that has been locked by another administrator and discard all of their unsaved changes.

For more information about locking an ADOM, see Locking an ADOM on page 1309.

<!-- page 1208 -->

### Concurrent ADOM access

Concurrent ADOM access is controlled by enabling or disabling the workspace function. Concurrent access is enabled by default. To prevent multiple administrators from making changes to the FortiManager database at the same time and causing conflicts, the workspace function must be enabled.

When workspace mode is enabled, concurrent ADOM access is disabled. An administrator must lock the ADOM before they can make device-level changes to it, and only one administrator can hold the lock at a time, while other administrators have read-only access. Optionally, ADOM lock override can be enabled, allowing an administrator to unlock an ADOM that is locked by another administrator. See Locking an ADOM on page 1207

When workspace is disabled, concurrent ADOM access is enabled, and multiple administrators can log in and make changes to the same ADOM at the same time.

Workspace mode can be applied per ADOM or on all ADOMS. See Configure workspace mode settings on page 1307.

**To enable workspace mode, and disable concurrent ADOM access:**

**1.** Go to *Systems Settings > ADOMs*. **2.** Double-click an ADOM, or right-click the ADOM and select *Edit*. The *Edit ADOM* page is displayed. **3.** In the *Workspace Mode* area, click *Workspace*.

**4.** Click *OK*. Concurrent mode is disabled.

**To disable workspace mode, and enable concurrent ADOM access:**

**1.** Go to *Systems Settings > ADOMs*. **2.** Double-click an ADOM, or right-click the ADOM and select *Edit*. The *Edit ADOM* page is displayed.

<!-- page 1209 -->

**3.** In the *Workspace Mode* area, click *Disable*.

**4.** Click *OK*. Concurrent mode is enabled.

After changing the workflow mode, your session will end and you will be required to log back in to the FortiManager.

**To enable workspace mode, and disable concurrent ADOM access:**

```
config system global
   set workspace-mode normal
end
```

Concurrent ADOM access is disabled.

**To disable workspace mode, and enable concurrent ADOM access in the CLI:**

```
config system global
   set workspace-mode disabled
   Warning: disabling workspaces may cause some logged in users to lose their unsaved data. Do you
         want to continue? (y/n) y
end
```

## ADOM versions

Each ADOM created on FortiManager has its own version. The version of an ADOM refers to the specific FortiOS version that the ADOM’s central database is aligned with. For example, a version 8.0 ADOM uses FortiOS 8.0 syntax, and its Policy & Objects are based on FortiOS 8.0.

The ADOM version defines the features, configuration options, and policies that are available within that ADOM:

| **Firmware compatibility** | The ADOM version aligns with a specific FortiOS firmware version (for example, 7.4, 7.6, and 8.0), ensuring that devices running a compatible FortiOS version can be managed within that ADOM. This is important because different FortiOS versions may have different features, commands, or configurations, so the ADOM version must match to enable proper management. |
|---|---|

<!-- page 1210 -->

| **FortiOS feature set** | Each FortiOS version may introduce new features, security policies, or configuration settings. By setting the ADOM to a specific version, you define the feature set available to that ADOM, limiting the options to those compatible with the selected FortiOS version. |
|---|---|
| **Version control** | Using versioned ADOMs allows for consistent policy and configuration management across devices within the same ADOM, ensuring they all operate within the same FortiOS environment. |
| **FortiOS device allocation** | Only devices running a FortiOS version compatible with the ADOM’s version can be assigned to that ADOM, helping avoid misconfigurations or conflicts. See FortiOS version support by ADOM version on page 1211. |
| **ADOM version upgrades** | ADOMs can be upgraded to support newer FortiOS versions, allowing you to adopt the latest features and improvements as devices in that ADOM are upgraded. When planning upgrades, it’s essential to ensure that the FortiManager version supports the desired ADOM versions and that those ADOM versions are compatible with the FortiOS versions on your devices. See Upgrading an ADOM on page 1215 and Understanding the relationships between versions on page 1212. |

### Managing devices on different firmware versions

Some ADOM versions can also manage FortiGate devices that are on earlier or later firmware versions. For example, in 8.0.3, the 8.0 ADOM can also manage FortiGate devices on firmware versions 7.6.x, 7.4.x, 7.2.x, and 7.0.x.

Fig 1: Supported FortiOS versions for each FortiManager 8.0.3 ADOM version

When the ADOM is managing devices on earlier or later firmware versions, it does not include the exact FortiOS syntax for those versions, and instead uses a “downgrade” and “upgrade” mechanism to adapt to different versions of FortiOS syntax as needed.

For example:

<!-- page 1211 -->

| **Configuration upgrade** | If you install policies to a device with a higher FortiOS version than the ADOM version, FortiManager will leverage its upgrade capability. Automatic upgrade of CLI syntax is handled as follows: **1.** New CLI syntax that exists in the higher FortiGate version but not in the ADOM's version is not used. **2.** Modified CLI syntax is upgraded to the higher version's CLI syntax and used. **3.** Deleted CLI syntax is not installed to the higher version FortiGate. |
|---|---|
| **Configuration downgrade** | If you install policies to a device with a lower FortiOS version, FortiManager will leverage its downgrade capability. Automatic downgrade of CLI syntax is handled as follows: **1.** New CLI syntax that does not exist in the previous version is discarded during downgrade and isn't used. **2.** Modified CLI syntax is reverted to the previous version's CLI syntax and used. **3.** Deleted CLI syntax is converted to the previous version's CLI syntax and uses the default values from that version. |

The upgrade and downgrade process is performed on a best-effort basis. If FortiManager supports the necessary downgrade or upgrade capabilities for the target FortiOS versions, then the ADOM can manage devices with those versions. See FortiOS version support by ADOM version on page 1211.

**Mixed-use ADOMs** While some ADOM versions can manage multiple FortiOS versions, it’s generally recommended to minimize version discrepancies to avoid potential compatibility issues. It is not recommended to permanently leave devices on earlier or later firmware versions within the ADOM due to the restrictions the ADOM may have by not sharing the exact FortiOS syntax. For example, you cannot use features from higher firmware version, such as templates that reference syntax from the higher version.

### FortiOS version support by ADOM version

The table below outlines the FortiOS versions that can be managed by each ADOM version in FortiManager 8.0.3, including the ability to install and import configurations to and from FortiGate devices on that version.

ADOM version support can change between each release as additional support is added so it is recommended that you view the table below for **your specific FortiManager version** to see the firmware versions that are supported by each ADOM version.

<!-- page 1212 -->

**Supported ADOM versions in FortiManager 8.0.3:**

| **FortiOS Version** | **ADOM Versions** |
|---|---|

| **ADOM 8.0** | **ADOM 7.6** | **ADOM 7.4** |
|---|---|---|

| **Install** | **Import** | **Install** | **Import** | **Install** | **Import** |
|---|---|---|---|---|---|

| **8.0.x** | • | • | • | • | • | • |
|---|---|---|---|---|---|---|
| **7.6.x** | • | • | • | • | • | • |
| **7.4.x** | • | • | • | • | • | • |
| **7.2.x** | • | • | • | • | • | • |
| **7.0.x** | • | • | • | • | • | • |

**Product compatibility** The versions that each ADOM is able to support is also based on the FortiManager firmware version's overall compatibility with other products. For information on versions supported by your FortiManager firmware version, see the FortiManager Release Notes.

**New ADOM versions** New ADOM versions introduced to FortiManager will initially only support FortiOS on matching firmware versions. Additional upgrade/downgrade configuration support is typically added within one or two patch versions.

### Understanding the relationships between versions

When using ADOMs in FortiManager, there are three different versions to be aware of:

**1. FortiManager version**: This is the software version of the FortiManager system itself, which determines the overall capabilities and the range of ADOM versions available. **2. ADOM version**: An ADOM in FortiManager is a logical partition that allows for the separate management of devices and policies. Each ADOM is assigned to a specific version, which aligns with a particular FortiOS syntax version. This alignment ensures that the features and configurations within the ADOM are compatible with the devices it manages. **3. FortiOS version**: This is the firmware version running on Fortinet devices, such as FortiGate firewalls. The FortiOS version dictates the features and configurations available on the device.

By understanding the way these versions interact, you can effectively manage your Fortinet environment, ensuring compatibility and optimal performance across the FortiManager, ADOMs, and FortiOS versions.

<!-- page 1213 -->

**Relationship between FortiManager and ADOM versions:**

- A single FortiManager instance can support multiple ADOMs, each potentially set to different versions.

- The range of ADOM versions that FortiManager can support depends on its own version. For example, FortiManager 8.0 can support ADOM versions 8.0, 7.6 and 7.4.

**Relationship between ADOM and FortiGate versions:**

- An ADOM's version determines which FortiOS versions it can manage. For instance, in FortiManager 8.0.3 an ADOM set to version 8.0 can manage devices running FortiOS 7.6, 7.4, 7.2 and 7.0.

- This compatibility ensures that configurations and policies within the ADOM are appropriate for the device's firmware.

### Global database version

When deploying global policies using the Global Database ADOM, it is essential to consider both the Global ADOM version and the corresponding local ADOM version to ensure compatibility and successful policy installation.

**1. Global Database ADOM version**

- The Global Database ADOM version determines the FortiOS syntax that is used when creating policies and objects in the ADOM. For example, if the Global Database ADOM version is 7.6, then policies and objects created in the ADOM use FortiOS 7.6 syntax.

- The Global Database ADOM version also determines the local ADOM versions that can be selected for assignment. See Assigning a global policy package on page 1223

**2. Local ADOM version**

- Once a global policy package has been assigned to an ADOM, the local ADOM handles the installation of the policy package to managed devices.

- The local ADOM version controls what FortiOS versions the global policy package can be installed on. The local ADOM includes a configuration upgrade/downgrade mechanism so that the global policy package can be installed on FortiOS devices that are on higher or lower firmware versions. To see what FortiOS versions are supported by each local ADOM version and for more information on configuration upgrade/downgrades, see ADOM versions on page 1209.

### Global Database and local ADOM compatibility

The following table identifies the local ADOM versions that can be selected for assignment in FortiManager 8.0.3:

| **Global Database ADOM version** | **Assignable local ADOM versions** |
|---|---|
| 8.0 | 8.0, 7.6, 7.4 |
| 7.6 | 8.0, 7.6, 7.4 |
| 7.4 | 8.0, 7.6, 7.4 |

<!-- page 1214 -->

### Example

**1.** A global policy package is created in the Global Database ADOM on version 7.6. The global policy package uses FortiOS 7.6 syntax. **2.** The global policy package is assigned to a local ADOM using version 7.4. **3.** The local ADOM contains FortiOS devices on version 8.0, 7.6 and 7.4 because these versions are all supported by the local ADOM version. **4.** The administrator performs an install to these FortiGate devices from the local ADOM, and the global policy package is installed by the local ADOM.

- When the global policy package is installed to the FOS 8.0 devices, the local ADOM upgrades the syntax.

- When the global policy package is installed to the FOS 7.4 devices, the local ADOM downgrades the syntax.

- When the global policy package is installed to the FOS 7.6 devices, no syntax upgrade or downgrade is required.

### Upgrading Global Database ADOMs

The global database ADOM should only be upgraded after all the ADOMs that are using a global policy package have been upgraded to a supported version. See ADOM versions on page 1209.

**To upgrade the global database ADOM:**

**1.** Go to *System Settings > ADOMs*. **2.** Select *Global Database* then click *More > Upgrade* in the toolbar, or right-click *Global Database* and select *Upgrade*. If the ADOM has already been upgraded to the latest version, this option will not be available. **3.** Click *OK* in the *Upgrade ADOM* dialog box. **4.** After the upgrade finishes, click *Close* to close the dialog box.

**To edit the global database version:**

**1.** Go to *System Settings > ADOMs*. **2.** Select *Global Database* then click *Edit* in the toolbar, or right-click *Global Database* and select *Edit*. The *Edit* *Global Database* window opens. **3.** Select the version. **4.** Click *OK* to save the setting. **5.** A confirmation dialog box will be displayed. Click *OK* to continue.

### Using mixed versions in ADOMs

FortiManager is able to manage devices on mixed firmware versions in an ADOM. See ADOM versions on page 1209.

<!-- page 1215 -->

## Upgrading an ADOM

To upgrade an ADOM, you must be logged in as a super user administrator.

Before upgrading your ADOM, it is recommended to backup your configuration and/or take a VM snapshot so that you can roll back changes if required. See Creating a snapshot of VM instances and Backing up the system on page 77. You can also use the *ADOM Upgrade Readiness* tool to verify that your ADOM is ready to be upgraded. Verifying ADOM upgrade readiness on page 1216

**To upgrade an ADOM:**

**1.** Confirm that the lowest device firmware version in the ADOM is supported by the new ADOM version. If not, update these devices to a firmware version supported by the new ADOM version. **2.** Go to *System Settings > ADOMs*. **3.** Select an ADOM, and then select *More > Upgrade* from the toolbar. If the ADOM has already been upgraded to the latest version, this option will not be available.

For example, upgrade the ADOM from version 7.2 to 7.4. All of the database objects will be converted to 7.4 format, and the GUI content for the ADOM will change to reflect 7.4 features and behavior.

**4.** Select *OK* in the confirmation dialog box to upgrade the device. **5.** Update the FortiGate units in the ADOM to the new firmware version. For example, update the FortiGate from version 7.2 to 7.4, and then resynchronize the device.

### Upgrading multiple ADOMs

Multiple ADOMs of the same version can be upgraded at the same time in FortiManager. For example you can simultaneously update multiple 7.2 ADOMs to 7.4 but cannot upgrade a 6.4 and 7.2 ADOM at the same time.

**To upgrade multiple ADOMs at the same time:**

**1.** Go to *System Settings > ADOMs*. **2.** Select multiple ADOMs of the same version in the ADOM table and do one of the following: **a.** Right-click on a selected device in the table and select *Upgrade*. **b.** Select *More > Upgrade* in the toolbar. **3.** Select *OK* in the confirmation dialog box to upgrade the devices.

<!-- page 1216 -->

### Verifying ADOM upgrade readiness

An ADOM upgrade readiness tool is available in FortiManager that can be used to check for potential issues that would prevent an ADOM's version from being upgraded. For example, you can perform a check on a 7.4 ADOM to determine if it is ready to be upgraded to ADOM version 7.6.

Each FortiManager ADOM version is aligned with a particular FortiOS syntax version. For example, the 7.6 ADOM aligns with FortiOS 7.6. syntax. The ADOM upgrade readiness tool checks if devices in the ADOM(s) have any missing or invalid configurations that are not compatible with the new FortiOS syntax version. For more information on ADOM versions, see ADOM versions on page 1209

After performing the check, a report is generated that identifies any discovered issues. This report can be exported as a CSV or PDF. The ADOM readiness cannot automatically fix invalid values in ADOMs.

When there are no issues detected, the report will indicate that the ADOM is ready to be upgraded, and you can proceed with the upgrade. See Upgrading an ADOM on page 1215.

**To check an ADOM's upgrade readiness:**

**1.** Go to *System Settings > ADOMs*. **2.** In the ADOMs table, select one or more ADOMs on the same version. For example, you can test two 7.4 ADOMs simultaneously, but you cannot test a 7.2 and 7.4 ADOM together.

**Workspace Mode**

The ADOM must be locked before running the ADOM upgrade readiness check when Workspace settings are enabled for the ADOM.

**3.** In the toolbar, select *More > ADOM Upgrade Readiness*. **4.** Optionally, change which ADOMs will be checked by adding or removing them in the *Select ADOMs* selector. **5.** Click *Next* to begin the upgrade readiness check.

<!-- page 1217 -->

FortiManager will generate an upgrade readiness report and display any detected issues. If there are no detected issues, the report will indicate that the ADOM is ready to upgrade. **6.** Optionally, click *Export to PDF* or *Export to CSV* to export the report into the selected format. **7.** Click *Finish*.

## Global Database

The *Global Database* is a central ADOM that stores global object configurations, policy packages, and Intrusion Prevention System (IPS) header and footer sensors that can be applied across multiple ADOMs. To manage these components, you need to access the Global Database ADOM in FortiManager.

**To configure Global Database components:**

**1.** Change the ADOM to *Global Database*. **2.** Configure the following Global Database components:

| **Policy Packages** | *Policy Packages* contain global packages created with objects. You can also define firewall and traffic shaping header and footer policies. For more information, see Creating global policy packages on page 1223. |
|---|---|
| **Header/Footer IPS** | *Header/Footer IPS* allows you to configure header and footer sensors for use in IPS policies. For more information, see Header/Footer IPS on page 1219. |
| **Object Configuration panes** | You can view or create objects from the corresponding object configuration panes. For more information, see Creating global object configurations on page 1218. |

This section includes the following topics:

- Creating global object configurations on page 1218

- Header/Footer IPS on page 1219

- Creating global policy packages on page 1223

- Assigning a global policy package on page 1223

- Installing policy packages on devices on page 1223

<!-- page 1218 -->

- Assign and install global policies as a single operation on page 1224

- Rename global objects from the Global Database ADOM on page 1227

### Creating global object configurations

You can create new global object configurations. Global objects can be included in global policy packages.

Global objects can also be imported from FortiGate devices.

**To create objects in Global Database:**

**1.** Change the ADOM to *Global Database*. **2.** Go to *Policy & Objects*, and select your object type from the tree menu. **3.** Click *Create New* to create new objects. **4.** Click *OK* after creating the objects. **5.** (Optional) Additional object configuration options can be enabled in *Tools > Feature Visibility*.

### FortiGate global objects

FortiManager supports FortiGate global objects.

FortiGate global objects are identified with the prefix “`g-`“.

When a FortiGate configuration using FortiGate global objects is imported into FortiManager, the global objects are added to the FortiManager as ADOM-level objects. If FortiGate global objects (`g-`) are referenced in a FortiManager policy package, they are installed to the FortiGate Global VDOM and are usable in other VDOMs.

Below is a list of example FortiGate global objects supported by FortiManager:

- system replacemsg-group

- system external-resource

- webfilter profile

- firewall wildcard-fqdn custom

- ips sensor

- sctp-filter profile

- application list

- dlp data-type

- dlp dictionary

- dlp sensor

- dlp profile

- webfilter search-engine

- antivirus profile

- file-filter profile

- wireless-controller utm-profile

- firewall ssh local-key

- firewall ssh local-ca

- threat feeds

<!-- page 1219 -->

For more information, see the FortiGate Administration Guide.

### Header/Footer IPS

You can create new IPS headers and footers for use in Intrusion Prevention object configuration. When a IPS header/footer is created and assigned to an ADOM, all new and existing Intrusion Prevention objects in that ADOM will include the header and footer.

The Header/Footer IPS table includes the following features in the toolbar:

| **Create New** | Create a new IPS header/footer. |
|---|---|
| **Edit** | Edit an existing IPS header/footer. |
| **Delete** | Delete an existing IPS header/footer. |
| **More** | Access the following additional features: • Edit in CLI • Clone • Where Used |
| **ADOM Assignments** | Specify to which ADOM(s) an IPS header/footer can be assigned. |
| **Assign/Un-assign** | Assign the IPS header/footer to one or more ADOMs. ADOMs will not appear in the *Assign/Un-assign* list unless they have first been specified using *ADOM Assignment*. When the IPS header/footer is assigned to an ADOM, all new and existing Intrusion Prevention objects within this ADOM are updated to include the IPS headers and footers. |
| **Column Settings** | Configure which columns are displayed in the Header/Footer IPS table. |

**To create an IPS header or footer sensor:**

**1.** Change the ADOM to *Global Database*. **2.** Click *Header/Footer IPS* from the navigation menu, and click *Create New*. The *Create New Header/Footer* *IPS Sensor* page is displayed. **3.** Configure the IPS header/footer, and click *OK*. The following settings are available:

| **Name** | Enter a name. |
|---|---|
| **Comments** | Optionally, enter comments about the IPS header/footer. |
| **IPS Signatures and Filters** | Click *Create new*, and select *Header IPS* or *Footer IPS* to create new IPS signatures and filters. |

| **Filters** | When creating filters, the following settings are available: *Action (Allow,* *Monitor, Block, Reset, Default, Quarantine)*, *Packet Logging*, *Status*, and *Filter*. Click the edit filter icon to create a new filter. For information on hold-time and CVE filter options, see Intrusion prevention hold-time and CVE filtering on page 1276. |
|---|---|

<!-- page 1220 -->

| **Signatures** | When selecting signatures, the following settings are available: *Action* *(Allow, Monitor, Block, Reset, Default, Quarantine)*, *Packet Logging*, *Status*, *Rate-based Setting*, *Exempt IPs*, and *Signatures*. Click *Add* *Signature* to select a new signature. |
|---|---|

| **Revision** | Enter a change note for any changes made to the IPS header/footer sensor. Previous changes are displayed under *Revision History*. |
|---|---|

**To assign an IPS header/footer to an ADOM:**

**1.** Change the ADOM to *Global Database*. **2.** Click *Header/Footer IPS* from the navigation menu, and click *ADOM Assignments*. *ADOM Assignments* determines to which ADOM(s) an IPS header/footer can be assigned. **3.** From the ADOM selector, choose one or more ADOMs, and click *OK*.

In the Header/Footer IPS table, the header/footer displays that it is not yet applied to the ADOM(s) in the *Assign to ADOM* column.

<!-- page 1221 -->

**4.** Click *Assign/Unassign* in the toolbar, select the ADOM where the IPS header/footer will be assigned, and click *OK*.

In the Header/Footer IPS table, the header/footer displays that it is applied to the selected ADOM.

<!-- page 1222 -->

**5.** Navigate to the ADOM where the IPS header/footer was installed, and go to *Policy & Objects > Security* *Profiles > Intrusion Prevention*. All new and existing Intrusion Prevention objects within this ADOM include the IPS headers and footers that were assigned to the ADOM.

**To unassign a global IPS header and footer from an ADOM:**

**1.** Change the ADOM to *Global Database*. **2.** Click *Header/Footer IPS* from the navigation menu, and select the IPS header/footer that you want to un-assign. **3.** Click *Assign/Unassign* in the toolbar, and select the *Unassign* tab in the dialog window that appears. **4.** Select the ADOMs to be unassigned from the ADOM, and click *OK*.

<!-- page 1223 -->

### Creating global policy packages

In the *Global Database* ADOM of FortiManager, you can create global policy packages.

This feature allows you to define and manage global policies that can be applied to local policy packages in an ADOM, simplifying the process of configuring and deploying consistent security settings throughout your network. You can specify which local policy packages will receive the global policies when assigning the global policy package to an ADOM. See Assigning a global policy package on page 1223.

NGFW policy mode is not supported for global policy packages.

**To create a policy package:**

**1.** Change the ADOM to *Global Database*. **2.** Click *Policy Packages*. **3.** Select *Policy Package* > *Create New*. **4.** Specify a name for the policy package in the *Name* field. **5.** Select the folder where the policy package is to be saved. Click *OK*. **6.** Click the newly created policy package. **7.** Go to Firewall Header Policy and click *Create New*. **8.** Configure the Firewall Header Policy and click *OK*. For more information, see Creating policies on page 447. **9.** Go to Firewall Footer Policy and click *Create New*. **10.** Configure the Firewall Footer Policy and click *OK*. For more information, see Creating policies on page 447.

**Importing configs with global policies** When re-importing a managed device's configuration, global policies and objects that are installed on the device will not be re-imported, and the following error will be displayed: *The global* *header/footer policies will not be imported*. Global policy and objects can not be retrieved from a managed device. When a global policy package is unassigned from a device, you must perform an install to the target device to remove the global policies and objects.

### Assigning a global policy package

Once a global policy package is created, you can assign it to a all policy packages within an ADOM or to specific policy packages within an ADOM.

See Assign a global policy package on page 431.

### Installing policy packages on devices

After you assign a global policy package to a local policy package, the local policy package is marked as modified. You must install the changes on the target device to apply the global policy configuration.

You can initiate the installation using one of the following methods:

<!-- page 1224 -->

- Install the changes from the local ADOM using the install wizard. See Installing policy packages and device settings on page 200

- Install the changes for individual global policy packages during assignment using the *Automatically Install* *Policies to ADOM Devices* option. See Assign a global policy package on page 431.

- Assign and install multiple global policy packages in a single operation from the *All Policy Packages* view. This option includes the ability to see an *Install Preview* before proceeding with the installation. See Assign and install global policies as a single operation on page 1224.

### Assign and install global policies as a single operation

Administrators can assign, unassign, and/or install global policy packages from the *All Policy Packages* view.

This approach enables administrators to install multiple global policy packages in a single operation without switching between ADOMs. During an *Assign and Install* action, administrators can review the *Install Preview* before proceeding with the installation.

**To add ADOM assignment targets from a single view:**

**1.** In the *Global Database* ADOM, go to *Policy Packages > All Policy Packages*. **2.** Select any global policy package. **3.** Right-click and select *Add ADOM*.

The *Add Assignment Target* page opens

<!-- page 1225 -->

**4.** Select the target ADOM(s). **5.** Select the global policy packages that will be assigned to the specified ADOM(s) from one of the following options:

- *All Policy Packages*: Assigns the global policy package to all local policy packages in the ADOM.

- *All Policy Packages Except Specified Ones*: Assigns the global policy package to all local policy packages in the ADOM *except* the specified ones.

- *Specify Policy Packages to Assign*: Assigns the global policy package to *only* the specified local policy packages in the ADOM. **6.** Click *OK*.

**To assign multiple global policy packages in a single operation:**

**1.** In the *Global Database* ADOM, go to *Policy Packages > All Policy Packages*. **2.** Select one or multiple global policy packages and click *Assign* in the toolbar.

<!-- page 1226 -->

The *Assign Global Policy Package* page opens. **3.** Choose the assignment targets, and select *Assign Used Objects Only* or *Assign All Objects*. **4.** Click *Start Assignment* to begin the assignment process.

**To assign and install multiple global policy packages in a single operation:**

**1.** In the *Global Database* ADOM, go to *Policy Packages > All Policy Packages*. **2.** Select one or multiple global policy packages and click *Assign and Install* in the toolbar. The *Assign Global Policy Package* page opens. **3.** Choose the assignment targets, and select *Assign Used Objects Only* or *Assign All Objects*. **4.** Click *Start Assignment* to begin the assignment process. **5.** Once the assignment is complete, click the *Install Wizard* button on the assignment task page to initiate the installation for all assigned policy packages.

<!-- page 1227 -->

**6.** Follow the wizard to configure the installation settings, select the devices to install, and review the installation preparation. On the *Validate* Installation page, you can optionally review the *Install Preview*.

**7.** Click *Install* to begin installation to the selected devices.

### Rename global objects from the Global Database ADOM

Administrators can rename global objects directly from the Global Database ADOM.

When global objects are renamed and reassigned from the Global Database ADOM, the updated object name is propagated and displayed wherever the object is referenced and used.

**Example:**

**1.** Create global firewall address objects in the Global Database ADOM. **2.** Create a global policy that references those global objects.

<!-- page 1228 -->

**3.** Assign the global policy to a local ADOM. **4.** Use the assigned global objects in a local policy within the local ADOM. **5.** Rename the global objects in the Global Database ADOM. **6.** Re-assign the renamed global objects to the local ADOM. **7.** Verify that the renamed objects are correctly displayed in both the global policy package and the local policy.
