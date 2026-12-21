---
product: "FortiAnalyzer"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/96349350-e847-11f1-831c-8acd96f18539/FortiAnalyzer-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/8.0.3/administration-guide"
chapter: "Setting up FortiAnalyzer"
title: "GUI overview"
pages: [36, 44]
---

# GUI overview

<!-- page 36 -->

When you log into the FortiAnalyzer GUI, the *Dashboard* pane is displayed. The *Dashboard* contains widgets that provide performance and status information. For more information about the *Dashboard*, see Dashboards on page 55

Use the navigation menu on the left to open another pane. The available panes vary depending on the privileges of the current user.

| **Device Manager** | Add and manage devices and VDOMs. See Device Manager on page 97. |
|---|---|
| **FortiView** | Summarizes SOC information in *FortiView* and *Monitors* dashboards, which include widgets displaying log data in graphical formats, network security, WiFi security, and system performance in real-time. |
|  | This pane is not available when the unit is in *Collector* mode. |
| **Log View** | View logs for managed devices. You can display, download, import, and delete logs on this page. You can also define custom views and create log groups. See Log View and Log Quota Management on page 160. |
| **Fabric View** | View user and entity behavior analytics (UEBA) and manage subnets. |
| **Incidents & Alerts** | Configure and view alerts for logging devices. See Incidents & Alerts on page 224. Configure fabric connectors and playbook automation. Playbook automation requires a SOC Automation Service subscription. See Automation on page 401. This pane is not available when the unit is in Collector mode. |
| **FortiAI** | Use the FortiAI assistant. See FortiAI on page 444. |
| **Reports** | Generate reports. You can also configure report templates, schedules, and output profiles, and manage charts and datasets. See Reports on page 467. This pane is not available when the unit is in Collector mode. |
| **System Settings** | Configure system settings such as network interfaces, administrators, system time, server settings, and others. You can also perform maintenance and firmware operations. See System Settings on page 518. |

<!-- page 37 -->

The banner at the top of the screen is available in every pane.

The following options are available in the banner:

| **Menu** | Click to collapse or expand the navigation menu on the left. When collapsed, you can mouse over the icons to view the available panes. |
|---|---|
| **ADOM** | If ADOMs are enabled, the required ADOM can be selected from the dropdown list. The ADOMs available from the ADOM menu will vary depending on the privileges of the current user. |
| **CLI Console** | Open the CLI console to configure the FortiAnalyzer unit using CLI commands directly from the GUI, without making a separate SSH, or local console connection to access the CLI. For more information, see Using the CLI console on page 41. **Note:** The *CLI Console* requires that your web browser support JavaScript. |
| **Online Help** | Click to open the FortiAnalyzer online help dropdown which contains the following options: **Relevant** **Documentation** Opens related online help topics on the Fortinet Document Library. This option is context-sensitive, so it will open to the relevant documentation for the pane you are in. |

| **Relevant** **Documentation** | Opens related online help topics on the Fortinet Document Library. This option is context-sensitive, so it will open to the relevant documentation for the pane you are in. |
|---|---|
> **Video Tutorials** Opens the Fortinet Video Library. **Release Notes** Opens the FortiAnalyzer's Release Notes for the current version. **FortiAnswers** Opens the Fortinet Community. **FortiCare Debug** **Report** Runs the `execute tac report` CLI command and downloads a local copy of the report. You can also open the FortiAnalyzer basic setup video (https://video.fortinet.com/products/fortianalyzer/6.2/).
| **Video Tutorials** | Opens the Fortinet Video Library. |
|---|---|
| **Release Notes** | Opens the FortiAnalyzer's Release Notes for the current version. |
| **FortiAnswers** | Opens the Fortinet Community. |
| **FortiCare Debug** **Report** | Runs the `execute tac report` CLI command and downloads a local copy of the report. |

| **Notifications** | Click to display a list of notifications. Select a notification from the list to take action on the issue. Notification icons also appear next to the relevant sections in the navigation tree. |
|---|---|
| **FortiAI assistant** | Open the *FortiAI Assistant* pane. This feature requires a license. For more information, see FortiAI on page 444. |
| **admin** | From this dropdown, you can access the following: **View firmware** **version** View the current firmware build of your FortiAnalyzer device. **Upgrade Firmware** Upgrade your FortiAnalyzer firmware. See Updating the system firmware on page 60. **Legal Third Party** View information about the third party software used by FortiAnalyzer, including the software name, version, and licensing information. The Included *Third Party Software* menu includes options for searching and exporting the list. **Process Monitor** Open the process monitor. See Using the Process Monitor on page 42 **Change Password** Change your password. **Change Profile** Update your profile information, including avatar and theme. **Log Out** Log out of the GUI. |

| **View firmware** **version** | View the current firmware build of your FortiAnalyzer device. |
|---|---|
| **Upgrade Firmware** | Upgrade your FortiAnalyzer firmware. See Updating the system firmware on page 60. |
| **Legal Third Party** | View information about the third party software used by FortiAnalyzer, including the software name, version, and licensing information. The Included *Third Party Software* menu includes options for searching and exporting the list. |
| **Process Monitor** | Open the process monitor. See Using the Process Monitor on page 42 |
| **Change Password** | Change your password. |
| **Change Profile** | Update your profile information, including avatar and theme. |
| **Log Out** | Log out of the GUI. |

<!-- page 38 -->

## Panes

In general, each pane four primary parts: the banner, toolbar, tree menu, and content pane.

| **Banner** | Along the top of the page. |
|---|---|

<!-- page 39 -->

|  | The banner includes the device name (next to the Fortinet logo) and options to open/close side menu, switch ADOMs (when enabled), open the CLI console, view notifications, view help content, and access the admin menu. In some panes, further options will be included in the banner. |
|---|---|
| **Tree menu** | On the left side of the screen. In some panes, further navigation will be available as tabs along the top of the content pane. This additional horizontal menu can be toggled to a vertical menu, if preferred. Use this navigation menu to open panes in the GUI. |
| **Content pane** | Contains widgets, lists, configuration options, or other information, depending on the pane, menu, or options that are selected. Most management tasks are handled in the content pane. |
| **Toolbar** | Directly above the content pane. The toolbar includes options for managing content in the content pane, such as *Create New* and *Delete*. |

## Color themes

You can choose a color theme for the FortiAnalyzer GUI. For example, you can choose a color or image such as jade, summer, or autumn.

By default, all users are assigned the global color theme. To change the global color theme, see Global administration settings on page 649.

**To change your color theme:**

**1.** In the banner, open the dropdown for your account and click *Change Profile*. The *Change Profile* dialog displays. **2.** In the *Theme Mode* field, select *Use Own Theme*. **3.** Enable the *High Contrast Theme* or select a color them from the list.

<!-- page 40 -->

## Switching between ADOMs

When ADOMs are enabled, you can move between ADOMs by selecting an ADOM from the *ADOM* button in the banner. You are also prompted to select an ADOM when you log in.

ADOM access is controlled by administrator accounts and the profile assigned to the administrator account. Depending on your account privileges, you might not have access to all ADOMs. See Managing administrator accounts on page 615 for more information.

**To switch ADOMs:**

**1.** In the banner, click the *ADOM* button. The *Select an ADOM* diaolog displays. **2.** Click the ADOM to switch to. The ADOM you are in displays on the *ADOM* button in the banner.

## Using the right-click menu

Options are sometimes available using the right-click menu. Right-click an item in the content pane to display the menu of available options. This menu often includes actions available in the toolbar, as well as some unique actions depending on the pane and its content.

<!-- page 41 -->

In the following example on the *Reports* pane, you can right-click a report, and select *Edit*, *Clone*, *Delete*, and more.

## Using the CLI console

The CLI console is a terminal window that enables you to configure the FortiAnalyzer unit using CLI commands directly from the GUI, without making a separate SSH, or local console connection to access the CLI.

When using the CLI console, you are logged in with the same administrator account that you used to access the GUI. You can enter commands by typing them, or you can copy and paste commands into or out of the console.

For more information about using the CLI, see the *FortiAnalyzer CLI Reference* on the Fortinet Documents Library.

The *CLI Console* requires that your web browser support JavaScript.

To open the CLI console in the GUI, click the CLI Console icon (>_) in the banner.

You can perform the following actions from the top of the CLI Console:

| **Option** | **Description** |
|---|---|
| **Clear Console** | Clear previous text in the console. |
| **Copy History to Clipboard** | Copy all text in the console. |
| **Record CLI Commands** | Begin recording the next commands entered in the console; click again to finish recording. The commands and outputs from the recording are copied to the clipboard. |
| **Download History** | Download all text in the console as a text file. |
| **Reconnect Console** | Reconnect to the console, clearing the previous text in the console and returning to the initial prompt. |
| **Option** | **Description** |
| **Run CLI Script** | Drag and drop or select a script file to run in the CLI. |
| **Detach** | Open the console in a new tab. |
| **CLI of Current Page (if** **available)** | Go to the commands for the current page of the GUI, if they are available. |
| **Minimize** | Minimize the console in the GUI. |
| **Full screen** | Expand the console to full screen within the GUI. |
| **Close** | Close the console. |

<!-- page 42 -->

## Avatars

When FortiClient sends logs to FortiAnalyzer, an avatar for each user can be displayed in the *Source* column in the *FortiView* and *Log View* panes. FortiAnalyzer can display an avatar when FortiClient is managed by FortiGate or FortiClient EMS with logging to FortiAnalyzer enabled.

- When FortiClient Telemetry connects to FortiGate, FortiClient sends logs (including avatars) to FortiGate, and the logs display in FortiAnalyzer under the FortiGate device as a sub-type of security. The avatar is synchronized from FortiGate to FortiAnalyzer by using the FortiOS REST API.

- When FortiClient Telemetry connects to FortiClient EMS, FortiClient sends logs (including avatars) directly to FortiAnalyzer, and logs display in a FortiClient ADOM.

If FortiAnalyzer cannot find the defined picture, a generic, gray avatar is displayed.

You can also optionally define an avatar for FortiAnalyzer administrators. See Creating administrators on page 617.

## Using the Process Monitor

The *Process Monitor* displays running processes with their CPU and memory usage as well as their disk I/O levels. Administrators can sort, filter, and terminate processes within the *Process Monitor* pane.

<!-- page 43 -->

**To use the Process Monitor:**

**1.** In the banner, click *[admin_name] > Process Monitor*. A line chart and a table view are available in the *Process Monitor* pane. Both the chart and the table refresh automatically unless paused. **2.** To change the line chart according to your needs, click *CPU*, *Memory (Percentage)*, *Memory (Bytes)*, or *Disk I/O*. The table view will automatically sort by the selection as well. **3.** To pause the chart and table from refreshing, click the pause button. You can click the play button to resume the automatic refresh. **4.** Use the search field to search for any field in the table view. **5.** To terminate a process, select it in the table view and click *Kill Process*.

## Showing and hiding passwords

In some fields, you can show and hide information by clicking the toggle icon.

For example, see the image of the *Change Password* dialog below. In this example, the *Old Password* is toggled to show the password. The other fields are toggled to hide the password.

<!-- page 44 -->

## Google Map integration

FortiAnalyzer integrates with Google Maps to provide map data for features including but not limited to the following:

- Device location in the Device Manager map view

- FortiView Monitors

Google Maps integration requires the following access. If this access is not available, map data will not be visible on FortiAnalyzer.

- FortiAnalyzer must have access to `https://mapserver.fortinet.com` to register and retrieve the Google Map license.

- The administrator PC must have an internet connection and be able to access to the following sites in order for the browser to be able to download and display the Google Maps and overlay:

- `https://maps.google.com`

- `https://maps.googleapis.com`

- `https://fonts.googleapis.com`

- `https://mapserver.fortinet.com`

### Connecting to the mapserver using a proxy

FortiAnalyzer can also obtain mapserver information from `https://mapserver.fortinet.com` using a web proxy. This can be useful when FortiAnalyzer is operating ina closed network and cannot connect directly to the map server to obtain Map View data to display in the GUI.

**To retrieve mapserver information using a web proxy:**

**1.** Ensure that the web proxy has internet access, a working DNS, and is able to access `https://mapserver.fortinet.com`. **2.** Configure web proxy settings on your FortiAnalyzer. See Enabling updates through a web proxy on page 610. **3.** Confirm that you can access the map server from the FortiAnalyzer using the `diagnose system mapserver` `test` command.
