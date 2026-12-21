---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "System Settings"
title: "Miscellaneous Settings"
pages: [1248, 1250]
---

# Miscellaneous Settings

<!-- page 1248 -->

Go to *System Settings > Advanced > Miscellaneous Settings* to view and configure advanced settings and download WSDL files.

Configure the following settings and then select *Apply*:

| **Offline Mode** | Enabling *Offline Mode* shuts down the protocol used to communicate with managed devices. This allows you to configure, or troubleshoot, the FortiManager without affecting managed devices.The FortiManager cannot automatically connect to a FortiGate if offline mode is enabled. |
|---|---|
| **ADOM Mode** | Select the ADOM mode, either *Normal* or *Advanced*. Advanced mode will allow you to assign a VDOM from a single device to a different ADOM, but will result in more complicated management scenarios. It is recommended only for advanced users. Advanced ADOM mode cannot be enabled when a remote FortiAnalyzer is being managed by FortiManager. |

> Advanced ADOM mode cannot be enabled when a remote FortiAnalyzer is being managed by FortiManager.

| **Show SD-WAN Manager** | Enable/disable display of the SD-WAN Manager module. |
|---|---|

<!-- page 1249 -->

|  | The SD-WAN Manager centralizes the management and monitoring of SD- WAN devices and templates used in SD-WAN configurations. See SD-WAN Manager on page 659 When *Show SD-WAN Manager* is disabled, management of SD- WAN devices, templates, and monitoring can be performed from the *Device* *Manager*. |
|---|---|
| **Chassis Management** | Enable chassis management, then enter the chassis update interval, from 4 to 1440 minutes. Default: 15 minutes. |
| **Configuration Changes** **Received from FortiGate** | Select to either automatically accept changes (default) or to prompt the administrator to accept the changes. |
| **Task List Size** | Set a limit on the size of the task list. Default: 2000. |
| **Verify Installation** | Configure settings for installation verification. When FortiManager performs install verification, it compares the install script pushed to the target FortiGate with the post-install configuration returned by the FortiGate. **Disable** Installation verification is disabled. **Enable** Verification is always performed during the installation process (default). **Optimal** Verification is only performed when command errors are returned by the target FortiGate while the FortiManager is pushing the install script. If the FortiGate accepts the configuration without errors, verification does not occur. This setting is only available through the CLI. **To configure installation verification through the CLI:** `config system dm` `set verify-install {disable \| enable \| optimal}` `end` |

| **Disable** | Installation verification is disabled. |
|---|---|
| **Enable** | Verification is always performed during the installation process (default). |
| **Optimal** | Verification is only performed when command errors are returned by the target FortiGate while the FortiManager is pushing the install script. If the FortiGate accepts the configuration without errors, verification does not occur. This setting is only available through the CLI. |

| **Allow Install Interface Policy** **Only** | Select to manage and install only interface based policies, instead of all device and policy configuration. |
|---|---|
| **Display Device/Group tree** **view in Device Manager** | Enable to display devices and groups within a single tree menu and include *Add Device* and *Install Wizard* commands in the right-click menu. |
| **Display Policy & Objects in** **Dual Pane** | Enable to display both the *Policy Packages* and *Object Configurations* tabs on a single pane in the *Policy & Objects* module. See Feature visibility on page 426. |
| **Use Web Proxy** | If the FortiManager system’s built-in FDS must connect to the FDN through a web (HTTP or HTTPS) proxy, you can specify the IP address and port of the proxy server. See Enabling updates through a web proxy on page 1091. |

<!-- page 1250 -->
