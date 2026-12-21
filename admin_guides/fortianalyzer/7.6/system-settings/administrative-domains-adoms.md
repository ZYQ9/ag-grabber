---
product: "FortiAnalyzer"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/9b4333c5-e847-11f1-831c-8acd96f18539/FortiAnalyzer-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/7.6.9/administration-guide"
chapter: "System Settings"
title: "Administrative Domains (ADOMs)"
pages: [523, 534]
---

# Administrative Domains (ADOMs)

<!-- page 523 -->

Administrative domains (ADOMs) enable administrators to manage only those devices that they are specifically assigned, based on the ADOMs to which they have access. When the ADOM mode is advanced, FortiGate devices with multiple VDOMs can be divided among multiple ADOMs.

Administrator accounts can be tied to one or more ADOMs, or denied access to specific ADOMs. When a particular administrator logs in, they see only those devices or VDOMs that have been enabled for their account. Super user administrator accounts, such as the `admin` account, can see and maintain all ADOMs and the devices within them.

Each ADOM specifies how long to store and how much disk space to use for its logs. You can monitor disk utilization for each ADOM and adjust storage settings for logs as needed.

The maximum number of ADOMs you can add depends on the FortiAnalyzer system model. Please refer to the FortiAnalyzer data sheet and Release Notes for more information.

When the maximum number of ADOMs has been reached, you will be unable to create a new ADOM.

When upgrading to FortiAnalyzer 6.2.1 or later, you will continue to have access to any ADOMs exceeding the limit, however, no additional ADOMs can be created, and an alert will be issued in the *Alert Message Console* in *Dashboards > Status*.

<!-- page 524 -->

By default, ADOMs are disabled and only the default root ADOM is available. The root ADOM is a Fabric ADOM and it supports all device types, including non-Fortinet products logging via Syslog. You do not need to enable ADOMs to support those devices.

Enabling and configuring ADOMs can only be done by administrators with the *Super_User* profile. See Administrators on page 581.

When ADOMs are enabled, you can create ADOMs for specific device types or you can create further Fabric ADOMs to contain a variety of device types. For more information about Fabric ADOMs, see Security Fabric ADOMs on page 209.

## Root ADOM

When ADOMs are enabled, the default root ADOM type is *Fabric*. Fabric ADOMs show combined results from all Security Fabric devices in the *Device Manager*, *Log View*, *FortiView*, *Incidents & Events* and *Reports* panes. For more information on Fabric ADOMs, see Security Fabric ADOMs on page 209.

## Default device type ADOMs

When ADOMs are enabled, FortiAnalyzer includes default ADOMs for specific device types. Whereas Fabric ADOMs (such as the root ADOM) can contain a variety of device types, ADOMs for specific device types can only contain those devices. For example, a FortiMail ADOM can only contain FortiMail devices. When a default ADOM contains no devices, the ADOM is not selectable.

When you add devices to FortiAnalyzer, you can select which ADOM to add them to. For example, when you add a FortiClient EMS device to the FortiAnalyzer, you can authorize the device within a Fabric ADOM or the FortiClient ADOM. After the FortiClient ADOM contains a FortiClient EMS device, the FortiClient ADOM is selectable when you log into FortiAnalyzer or when you switch between ADOMs.

You can view all of the ADOMs, including default ADOMs without devices, on the *System Settings > ADOMs* pane.

## Organizing devices into ADOMs

You can organize devices into ADOMs to allow you to better manage these devices. Devices can be organized by whatever method you deem appropriate, for example:

- Firmware version: group all devices with the same firmware version into an ADOM.

- Geographic regions: group all devices for a specific geographic region into an ADOM, and devices for a different region into another ADOM.

- Administrative users: group devices into separate ADOMs based for specific administrators responsible for the group of devices.

- Customers: group all devices for one customer into an ADOM, and devices for another customer into another ADOM.

<!-- page 525 -->

## FortiClient support and ADOMs

FortiClient logs are stored in the device that the FortiClient endpoint is registered to. For example, when endpoints are registered to a FortiGate device, FortiClient logs are viewed on the FortiGate device. When endpoints are registered to a FortiClient EMS, FortiClient logs are viewed in the FortiClient ADOM or Fabric ADOM that the FortiClient EMS device is added to.

### Merge FortiAnalyzer Logging Support for FortiClient EMS for Chromebooks

**1.** Add `https-logging` to the `allowaccess` list using the following CLI command:

```
config system interface
   edit "port1"
      set allowaccess https ssh https-logging
   next
end
```

**2.** Add SSL certificate to enable communication. An SSL certificate is required to support communication and send logs between FortiClient Web Filter extension and FortiAnalyzer. If you use a public SSL certificate, you only need to add the public SSL certificate to FortiAnalyzer. However, if you prefer to use a certificate that is not from a common CA, you must add the SSL certificate to FortiAnalyzer, and you must push the root CA of your certificate to the Google Chromebooks. Otherwise, the HTTPS connection between the FortiClient EMS Chromebook Web Filter extension and FortiAnalyzer will not work. The common name of the certificate must be the FortiAnalyzer IP address. **a.** In FortiAnalyzer, go to *System Settings > Certificates*. **b.** Click *Create New/Import > Certificate*. The *Import Local Certificate* dialog box appears. **c.** In the *Type* list, select *Certificate*. Or, In the *Type* list, select *PKCS#12 Certificate* to upload the certificate in PK12 format. **d.** Beside the *Certificate File* field, click *Browse* to select the certificate. **e.** Enter the *password* and *certificate name*. **f.** Click *OK*. **3.** Select certificates for HTTPS connections: **a.** In FortiAnalyzer, go to *System Settings > Settings*. **b.** In the *HTTPS & Web Service Certificate* box, select the certificate you want to use for HTTPS connections, and click *Apply*. **4.** If you want to add the FortiClient EMS to a FortiClient ADOM, you must enable ADOMs. To enable the FortiClient ADOM in FortiAnalyzer, you can use the following CLI command:

```
conf sys global
   set adom-status enable
end
```

**5.** Add FortiClient EMS for Chromebooks as a device to the Fabric or FortiClient ADOM: Go to *Device Manager > click the + Add Device button* to add FortiClient EMS for Chromebooks. **6.** Enable logging in FortiClient EMS for Chromebooks: You will need to enable logging in FortiClient EMS for Chromebooks, see the *FortiClient EMS for* *Chromebooks Administration Guide* for more information.

<!-- page 526 -->

### FortiClient EMS multitenancy support in FortiAnalyzer

With FortiClient EMS multitenancy, you can create multiple sites to provide granular access to different sites and to separate endpoint data and configurations.

On FortiAnalyzer, the FortiClient EMS device can be authorized to Fabric or FortiClient ADOM, as needed. When sites are configured as part of multitenancy, they will be nested under the device in *Device Manager* on FortiAnalyzer. For example, see below.

In *Log View > FortiClient*, multitenancy logs can be identified using the following two columns:

- *Registered to Device* = the FortiClient device

- *Virtual Domain* = the site name

When the *ADOM Mode* is set to *Advanced*, the sites can be assigned to different ADOMs, as needed. For example, see below. The lab site (VDOM) is assigned to the Lab ADOM in FortiAnalyzer. To set ADOM Mode to advanced, see ADOM device modes on page 528.

<!-- page 527 -->

## Enabling and disabling the ADOM feature

By default, ADOMs are disabled. Enabling and configuring ADOMs can only be done by super user administrators.

When ADOMs are enabled, the *Device Manager*, *FortiView*, *Log View*, *Incidents & Events*, and *Reports* panes are displayed per ADOM. You select the ADOM you need to work in when you log into the FortiAnalyzer unit. See Switching between ADOMs on page 37.

Note that there are separate default ADOMs for FortiGate and FortiCarrier device types. You can group these devices in a Fabric ADOM, or add them separately in FortiGate and FortiCarrier ADOMs.

**To enable the ADOM feature:**

**1.** Log in to the FortiAnalyzer as a super user administrator. **2.** Go to *Dashboards > Status*. **3.** In the *System Information* widget, toggle the *Administrative Domain* switch to *ON*. You will be automatically logged out of the FortiAnalyzer and returned to the log in screen.

<!-- page 528 -->

**To disable the ADOM feature:**

**1.** Remove all the devices from all non-root ADOMs. That is, add all devices to the root ADOM. **2.** Delete all non-root ADOMs. See Deleting ADOMs on page 534. Only after removing all the non-root ADOMs can ADOMs be disabled. **3.** Go to *Dashboard*. **4.** In the *System Information* widget, toggle the *Administrative Domain* switch to *OFF*. You will be automatically logged out of the FortiAnalyzer and returned to the log in screen.

The ADOMs feature cannot be disabled if ADOMs are still configured and have managed devices in them.

## ADOM device modes

ADOM deployment can have two device modes: *Normal* (default) and *Advanced*.

- In *Normal* mode, you cannot assign different FortiGate VDOMs to different ADOMs. The FortiGate unit can only be added to a single ADOM.

- In *Advanced* mode, you can assign a VDOM from a single device to a different ADOM. This allows you to analyze data for individual VDOMs, but will result in more complicated management scenarios. It is recommended only for advanced users.

FortiAnalyzer does not support splitting FortiGate VDOMs between multiple ADOMs in different ADOM modes (normal/backup).

To change from *Advanced* mode back to *Normal* mode, you must ensure no FortiGate VDOMs are assigned to an ADOM.

**To change the ADOM device mode:**

**1.** Go to *System Settings > Advanced > Misc Settings*. **2.** In the *ADOM Mode* field, select either *Normal* or *Advanced*. **3.** Select *Apply* to apply your changes.

## Managing ADOMs

The ADOMs feature must be enabled before ADOMs can be created or configured. See Enabling and disabling the ADOM feature on page 527.

<!-- page 529 -->

To create and manage ADOMs, go to *System Settings > ADOMs*.

| **Create New** | Create a new ADOM. See Creating ADOMs on page 530. |
|---|---|
| **Edit** | Edit the selected ADOM. This option is also available from the right-click menu. See Editing an ADOM on page 533. |
| **Delete** | Delete the selected ADOM or ADOMs. You cannot delete default ADOMs. This option is also available from the right-click menu. See Deleting ADOMs on page 534. |
| **Enter ADOM** | Switch to the selected ADOM. This option is also available from the right- click menu. |
| **Disable ADOM** | Disable the selected ADOM. This option is also available from the right-click menu. |
| **More** | Select *Expand Devices* to expand all of the ADOMs to show the devices in each ADOM. Select *Collapse Devices* to collapses the device lists. Some of these options are also available from the right-click menu. |
| **Search** | Enter a search term to search the ADOM list. |
| **Name** | The name of the ADOM. ADOMs are listed in the following groups: *Security Fabric*, *FortiGates* and *Other Device Types*. A group can be collapsed or expanded by clicking the triangle next to its name. |
| **Firmware Version** | The firmware version of the ADOM. Devices in the ADOM should have the same firmware version. |
| **Devices** | The number of devices and VDOMs that the ADOM contains. The device list can be expanded or by clicking the triangle. |

<!-- page 530 -->

### Creating ADOMs

ADOMs must be enabled, and you must be logged in as a super user administrator to create a new ADOM.

Consider the following when creating ADOMs:

- The maximum number of ADOMs that can be created depends on the FortiAnalyzer model. For more information, see the FortiAnalyzer data sheet at https://www.fortinet.com/products/management/fortianalyzer.html. When the maximum number of ADOMs has been exceeded, an alert will be issued in the *Alert Message* *Console* in *Dashboards > Status*.

- You must use an administrator account that is assigned the *Super_User* administrative profile.

- You can add a device to only one ADOM. You cannot add a device to multiple ADOMs.

- You cannot add FortiGate and FortiCarrier devices to the same ADOM, unless it is a Fabric ADOM. FortiCarrier devices are added to a specific, default FortiCarrier ADOM.

- You can add one or more VDOMs from a FortiGate device to one ADOM. If you want to add individual VDOMs from a FortiGate device to different ADOMs, you must first enable advanced device mode. See ADOM device modes on page 528.

- You can configure how an ADOM handles log files from its devices. For example, you can configure how much disk space an ADOM can use for logs, and then monitor how much of the allotted disk space is used. You can also specify how long to keep logs in the SQL database and how long to keep logs stored in compressed format.

- You can use Fabric ADOMs, such as the root ADOM, to authorize a variety of device types, including non-Fortinet device types logging via Syslog.

**To create an ADOM:**

**1.** Ensure that ADOMs are enabled. See Enabling and disabling the ADOM feature on page 527. **2.** Go to *System Settings > ADOMs*.

<!-- page 531 -->

**3.** Click *Create New* in the toolbar. The *Create New ADOM* pane is displayed.

**4.** Configure the following settings, then click *OK* to create the ADOM.

| **Name** | Type a name that allows you to distinguish this ADOM from your other ADOMs. ADOM names must be unique. |
|---|---|
| **Type** | Select the type of device that you are creating an ADOM for. The ADOM type cannot be edited. For Security Fabric ADOMs, select *Fabric*. Although you can create a different ADOM for each type of device, FortiAnalyzer does not enforce this setting. |
| **Time Zone** | Select the time zone for the ADOM. This time zone will be used when displaying data in *Log View* and *FortiView*. The *Default* time zone is the time zone set for the FortiAnalyzer. For more information, see Configuring the system time on page 56. |
| **DNS** | Select *Use System DNS* or specify a unique DNS server for the ADOM. When a unique DNS server is specified for the ADOM, all the resolution of IP address to hostnames in the ADOM are queried to the specified DNS server instead of the system DNS server in *Log View*, *FortiView*, *Reports*, and so on. To configure the system DNS, see Configuring network interfaces on page 502. |
| **Devices** | Add a device or devices with the selected versions to the ADOM. The search field can be used to find specific devices. See Assigning devices to an ADOM on page 532. |
| **Data Policy** | Specify how long to keep logs in the indexed and compressed states. |

| **Keep Logs for** **Analytics** | Specify how long to keep logs in the indexed state. During the indexed state, logs are indexed in the SQL database for the specified amount of time. Information about the logs can be viewed in the *FortiView*, *Incidents & Events*, and *Reports* modules. After the specified length of time expires, Analytics logs are automatically purged from the SQL database. |
|---|---|
| **Keep Logs for** **Archive** | Specify how long to keep logs in the compressed state. During the compressed state, logs are stored in a compressed format on the FortiAnalyzer unit. When logs are in the compressed state, information about the log messages cannot be viewed in the *FortiView*, *Incidents & Events*, or *Reports* modules. After the specified length of time expires, Archive logs are automatically deleted from the FortiAnalyzer unit. |

| **Disk Utilization** | Specify how much disk space to use for logs. |
|---|---|

| **Maximum Allowed** | Specify the maximum amount of FortiAnalyzer disk space to use for logs, and select the unit of measure. The total available space on the FortiAnalyzer unit is shown. For more information about the maximum available space for each FortiAnalyzer unit, see Disk space allocation on page 178. |
|---|---|
| **Analytics :** **Archive** | Specify the percentage of the allotted space to use for Analytics and Archive logs. Analytics logs require more space than Archive logs. For example, a setting of 70% and 30% indicates that 70% of the allotted disk space will be used for Analytics logs, and 30% of the allotted space will be used for Archive logs. Select the *Modify* checkbox to change the setting. |
| **Alert and Delete** **When Usage** **Reaches** | Specify at what data usage percentage an alert messages will be generated and logs will be automatically deleted. The oldest Archive log files or Analytics database tables are deleted first. |

<!-- page 532 -->

### Assigning devices to an ADOM

To assign devices to an ADOM you must be logged in as a super user administrator. Devices cannot be assigned to multiple ADOMs.

**To assign devices to an ADOM:**

**1.** Go to *System Settings > ADOMs*. **2.** Double-click on an ADOM, right-click on an ADOM and then select the *Edit* from the menu, or select the ADOM then click *Edit* in the toolbar. The *Edit ADOM* pane opens. **3.** Click *Select Device*. The *Select Device* list opens on the right side of the screen.

<!-- page 533 -->

**4.** Select the devices that you want to add to the ADOM. Only devices with the same version as the ADOM can be added. The selected devices are displayed in the *Devices* list. If the ADOM mode is *Advanced* you can add separate VDOMs to the ADOM as well as units. **5.** When done selecting devices, click *Close* to close the *Select Device* list. **6.** Click *OK*. The selected devices are removed from their previous ADOM and added to this one.

### Assigning administrators to an ADOM

Super user administrators can create other administrators and either assign ADOMs to their account or exclude them from specific ADOMs, constraining them to configurations and data that apply only to devices in the ADOMs they can access.

By default, when ADOMs are enabled, existing administrator accounts other than *admin* are assigned to the *root* domain, which contains all devices in the device list. For more information about creating other ADOMs, see Creating ADOMs on page 530.

**To assign an administrator to specific ADOMs:**

**1.** Log in as a super user administrator. Other types of administrators cannot configure administrator accounts when ADOMs are enabled. **2.** Go to *System Settings > Administrators*. **3.** Double-click on an administrator, right-click on an administrator and then select the *Edit* from the menu, or select the administrator then click *Edit* in the toolbar. The *Edit Administrator* pane opens. **4.** Edit the *Administrative Domain* field as required, either assigning or excluding specific ADOMs. **5.** Select *OK* to apply your changes.

The *admin* administrator account cannot be restricted to specific ADOMs.

### Editing an ADOM

To edit an ADOM you must be logged in as a super user administrator. The ADOM type and version cannot be edited. For the default ADOMs, the name cannot be edited.

**To edit an ADOM:**

**1.** Go to *System Settings > ADOMs*. **2.** Double-click on an ADOM, right-click on an ADOM and then select *Edit* from the menu, or select the ADOM then click *Edit* in the toolbar. The *Edit ADOM* pane opens. **3.** Edit the settings as required, and then select *OK* to apply the changes.

<!-- page 534 -->

### Deleting ADOMs

To delete an ADOM, you must be logged in as a super-user administrator (see Administrator profiles on page 593), such as the *admin* administrator.

Prior to deleting an ADOM:

- All devices must be removed from the ADOM. Devices can be moved to another ADOM, or to the root ADOM. See Assigning devices to an ADOM on page 532.

**To delete an ADOM:**

**1.** Go to *System Settings > ADOMs*. **2.** Ensure that the ADOM or ADOMs being deleted have no devices in them. **3.** Select the ADOM or ADOMs you need to delete. **4.** Click *Delete* in the toolbar, or right-click and select *Delete*. **5.** Click *OK* in the confirmation box to delete the ADOM or ADOMs. **6.** If there are users or policy packages referring to the ADOM, they are displayed in the *ADOM References* *Detected* dialog. Click *Delete Anyway* to delete the ADOM or ADOMs. The references to the ADOMs are also deleted.

Default ADOMs cannot be deleted.
