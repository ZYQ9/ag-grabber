---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "System Settings"
title: "Debug tool"
pages: [1250, 1253]
---

# Debug tool

<!-- page 1250 -->

The FortiManager debug tool is available to help users perform common troubleshooting tasks, including the ability to begin a screen recording while simultaneously enabling the common diagnose commands used to troubleshoot specific functionality of the FortiManager system.

By default, the debug tool is not enabled. You can enable the debug tool in the FortiManager CLI.

## Enabling the debug tool

The FortiManager debug tool must be enabled in the CLI before it can be viewed in the GUI.

**To enable the debug tool:**

```
config system global
    set debug-tool enable
end
```

After the tool has been enabled, you can view it in the GUI by going to *System Settings > Advanced > Debug* *Tool*.

## Recording activity for troubleshooting

You can use the *Record* tab to simultaneously start a screen recording and run common diagnose commands related to specific areas or functions of the FortiManager system.

For example, administrators can enable *Device Manager* in the debug tool recording menu to capture console logs for device database activity, GUI actions, and device communication or tunnel connections while simultaneously recording the screen. Users can then reproduce the observed behavior. This process generates a screen recording and debug logs that can be shared with support for troubleshooting.

The following options are available:

| **Device Manager** | Debugs device management operations. Captures console logs for device database activity, GUI actions, and device communication/tunnel connections. |
|---|---|
| **Policy & Objects** | Used to debug Policy and Objects-related operations at the ADOM level. Captures console logs for JSON API calls and GUI requests. |
| **SD-WAN Manager** | Used to debug SD-WAN Management-related operations. Captures console logs for device communication and SD-WAN configuration deployment. |
| **VPN Manager** | Used to debug VPN Management-related operations. |
|  | Captures console logs for VPN template handling and configuration generation. |
| **AP Manager** | Used to debug FortiAP management-related operations. Captures console logs for wireless profiles, SSID configuration, and configuration generation. |
| **FortiSwitch Manager** | Used to debug FortiSwitch management-related operations. Captures console logs for switch templates, VLAN configuration, and configuration generation. |
| **Extender Manager** | Used to debug FortiExtender management-related operations. Captures console logs for extender profiles, link configuration, and configuration generation. |
| **Fabric View** | Used to debug Fabric View operations. Captures console logs for device status, topology visualization, and data aggregation from managed devices. |
| **FortiGuard** | Used to debug FortiGuard operations. Captures console logs for update downloads, content processing, and distribution to managed devices. |
| **System Settings** | Used to debug System Settings operations. Captures console logs for core configuration, admin management, and system services. |
| **ADOM & Workspace** | Used to debug ADOM and workspace operations. Captures console logs for ADOM database changes, workspace locking, and user/admin access. |
| **Install Wizard** | Used to debug Install Wizard operations. Captures console logs for package deployment, pre-installation checks, and ADOM/device coordination. |
| **Custom** | Specify the system processes or services to capture during debugging. |

<!-- page 1251 -->

**To use the debug tool to make a recording for troubleshooting:**

**1.** Go to *System Settings > Advanced > Debug Tool*. **2.** Go to the *Record* tab. **3.** Enable one or more of the presented options. Selecting an option will display the corresponding diagnose command that will be run once the recording begins. The results of these commands are automatically downloaded when the recording ends, along with the recording. **4.** Click *Start* to begin the recording. FortiManager will request to see your screen and use your microphone. **5.** When finished, click the record icon in the FortiManager toolbar to stop the recording.

<!-- page 1252 -->

## Performing common diagnosis and troubleshooting actions

You can perform common diagnosis and troubleshooting actions using the *Diagnose* tab. Options include the following:

- Check database integrity

- Check download speed

- Download deployment manager installation log

- Download system log files from /var/tmp

- Download GUI log

- Check FortiGuard Product API

- Download auto-update log

- Download update manager or firmware manager log

- Download Apache log

- Download SAML Protocol log

- Troubleshooting GUI performance

- Download crash log

- Download upgrade error log

- Download Django log

**To perform common diagnosis:**

**1.** Go to *System Settings > Advanced > Debug Tool*. **2.** Go to the *Diagnose* tab. **3.** Select one of the option to begin the troubleshooting action, run the diagnosis, or download the output.

<!-- page 1253 -->
