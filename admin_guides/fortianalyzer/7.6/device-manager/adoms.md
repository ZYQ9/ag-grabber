---
product: "FortiAnalyzer"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/9b4333c5-e847-11f1-831c-8acd96f18539/FortiAnalyzer-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/7.6.9/administration-guide"
chapter: "Device Manager"
title: "ADOMs"
pages: [93, 95]
---

# ADOMs

<!-- page 93 -->

You can organize connected devices into ADOMs to better manage the devices. ADOMs can be organized by:

- Firmware version: group all 7.0 devices into one ADOM, and all 7.2 devices into another.

- Geographic regions: group all devices for a specific geographic region into an ADOM, and devices for a separate region into another ADOM.

- Administrator users: group devices into separate ADOMs based for specific administrators responsible for the group of devices.

- Customers: group all devices for one customer into an ADOM, and devices for another customer into another ADOM. FortiAnalyzer, FortiCache, FortiClient, FortiDDos, FortiMail, FortiManager, FortiSandbox, FortiWeb, Chassis, and FortiCarrier devices are automatically placed in their own ADOMs.

- Security Fabric: group all devices that are within the Security Fabric.

Each administrator profile can be customized to provide read-only, read/write, or restrict access to various ADOM settings. When creating new administrator accounts, you can restrict which ADOMs the administrator can access, for enhanced control of your administrator users. For more information on ADOM configuration and settings, see Administrative Domains (ADOMs) on page 523.

<!-- page 94 -->

## FortiClient EMS devices

You can add FortiClient EMS servers to FortiAnalyzer. Authorized FortiClient EMS servers are added to the default FortiClient ADOM. You must enable ADOMs to work with FortiClient EMS servers in FortiAnalyzer. When you select the FortiClient ADOM and go to the *Device Manager* pane, the FortiClient EMS servers are displayed. See also FortiClient support and ADOMs on page 525.

## Unauthorized devices

When a device is configured to send logs to FortiAnalyzer but has not yet been authorized, it is displayed in *Device Manager > Device & Groups > Unauthorized Devices*. From this device group, you can authorize, delete, or hide devices by using the toolbar buttons or the right-click menu.

The *Unauthorized Devices* device group is not available when all added devices are authorized.

Enable *Display Hidden Devices* to view devices that were previously hidden.

Click *Return* to view the *Device Manager* pane containing authorized devices.

The *Unauthorized Devices* device group includes the following default columns:

| **Column** | **Description** |
|---|---|
| **Device Name** | Displays the name of the device. |
| **Platform** | Displays the platform for the device. |
| **Serial Number** | Displays the serial number of the device. The serial number is unique to the unit and does not change with firmware upgrades. |
| **Firmware Version** | Displays the firmware version of the device. |
| **IP Address** | Displays the IP address for the device. |
| **Management Mode** | Displays the management mode of the device. |

<!-- page 95 -->

## Using FortiManager to manage FortiAnalyzer devices

You can add FortiAnalyzer devices to FortiManager and manage them. When you add a FortiAnalyzer device to FortiManager, FortiManager automatically enables FortiAnalyzer features. FortiAnalyzer and FortiManager must be running the same OS version, at least 5.6 or later.

Logs are stored on the FortiAnalyzer device, not the FortiManager device. You configure log storage settings on the FortiAnalyzer device; you cannot change log storage settings using FortiManager.

For more information, see *Adding FortiAnalyzer devices* in the FortiManager Administration Guide.

In *Device Manager* on FortiAnalyzer, a message informs you the device is managed by FortiManager and all changes should be performed on FortiManager to avoid conflict. The top right of this pane displays a lock icon. If ADOMs are enabled, the *System Settings > ADOMs* pane displays a lock icon beside the ADOM managed by FortiManager. When you delete FortiAnalyzer from FortiManager, the ADOM on FortiAnalyzer should be unlocked. If the ADOM remains locked, you will not be able to manage the devices. To unlock the ADOM, enter the following command in the FortiAnalyzer CLI:

```
diagnose dvm adom unlock <adom>
```

For more information about this command, see the FortiAnalyzer CLI Reference.
