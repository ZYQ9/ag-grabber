---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "Device Manager"
title: "Scripts"
pages: [276, 319]
---

# Scripts

<!-- page 276 -->

FortiManager scripts enable you to create, execute, and view the results of scripts executed on FortiGate devices, policy packages, the ADOM database, the global policy package, or the device database. Scripts can also be filtered based on different device information, such as OS type and platform.

At least one FortiGate device must be configured in the FortiManager system before you can use scripts.

Additional configuration options and short-cuts are available using the right-click menu. Right-click the mouse on different navigation panes in the GUI page to access these options.

Any scripts that are run on the global database must use complete commands. For example, if the full command is `config system global`, do not use `conf sys glob`.

Scripts can be written in one of the following formats:

- **CLI Script**: A sequence of FortiGate CLI commands, as you would type them at the command line. A comment line starts with the number sign (#). A comment line will not be executed.

- **TCL Script**: Tcl scripting commands to provide more functionality to your scripts including global variables and decision structures.

- **Jinja Script**: Jinja scripts can be used to create scalable, dynamic scripts which can be applied to the FortiManager ADOM database.

When writing your scripts, it is generally easier to write them in a context-sensitive editor, and then cut and paste them into the script editor on your FortiManager system. This can help avoid syntax errors and can reduce the amount of troubleshooting required for your scripts.

CLI scripts can be grouped together, allowing multiple scripts to be run on a target at the same time. See CLI script group on page 284 for information.

Go to *Device Manager > Scripts* to view the *Script* and *Script Group* entries.

For information about scripting commands, see the *FortiGate CLI reference*.

Before using scripts, ensure the `console-output` function has been set to `standard` in the FortiGate CLI. Otherwise, scripts and other output longer than a screen in length will not execute or display correctly.

When pushing a script from the FortiManager to the FortiGate with *workspace* enabled, you must save the changes in the *Policy & Objects* tab.

<!-- page 277 -->

By design, the following FortiOS settings under `system central-management` cannot be modified using FortiManager database scripts or CLI templates: `fmg`, `fmg-source-ip`, `fmg-source-ip6`, `serial-number`, `type`, and `vdom`. Attempting to commit changes to these fields will result in the following error: *not allowed to change*. If you need to apply changes to these fields using FortiManager, a *CLI Script* can be used and run against the *Remote FortiGate Directly (via CLI)*.

After running a script with configuration changes directly on a FortiGate, you can import the configuration from the FortiGate to FortiManager in order to bring the script's changes into the FortiManager database.

## Configuring scripts

To configure, import, export, or run scripts, go to *Device Manager > Scripts*, or *Policy & Objects > Scripts* if you are in the Global Database ADOM. The script list for your current ADOM displays.

FortiManager supports the creation of CLI scripts, Tcl scripts, and Jinja scripts.

The following information is displayed:

| **Name** | The user-defined script name. |
|---|---|
| **Type** | The script type. |
| **Target** | The script target. |
| **Comments** | User defined comment for the script. |
| **Members** | The members included in the script group. |
| **Last Modified** | The date and time the script was last modified. |

The following options are available in the toolbar, in the *More* menu, or in the right-click menu.

| **Create New** | Create a new script. See Add a script on page 278. |
|---|---|
| **Edit** | Edit the selected script. See Edit a script on page 280. |
| **Delete** | Delete the selected script. See Delete a script on page 281. |
| **Run Script** | Run the selected script. See Run a script on page 278. |
| **Schedule Script** | Schedule when the selected script will run. This setting must be enabled in the CLI before it appears. See Schedule a script on page 282. |
| **Clone** | Clone the selected script. See Clone a script on page 280. |
| **Import** | Import a script from your management computer. See Import a script on page 281. |
| **Export** | Export the selected script as a `.txt` file to your management computer. See Export a script on page 281. |
| **Select All** | Select all the scripts. This option is only available for Global Database scripts. |
| **Search** | Enter a search term in the search field to search the scripts. |

<!-- page 278 -->

### Run a script

You can select to enable automatic script execution or create a recurring schedule for the script (see Schedule a script on page 282).

**To run a script:**

**1.** Go to *Device Manager > Scripts*. **2.** Select a script then click *Run Script* in the toolbar, or right-click on a script and select *Run Script*. The *Run Script* dialog box will open. This dialog box will vary depending on the script target. You will either be able to select a device or devices, or a policy package. **3.** Select a device group, devices, or a policy package. **4.** Click *Run Now* to run the script. The progress of the operation will be shown, providing information on its success or failure.

- Scripts can also be re-run from the script execution history by selecting the run button. See Script history on page 289 for information.

- Scripts can also be run directly on a device using the right-click menu in *Device Manager >* *Device & Groups*.

**To run a script on the Global Database ADOM:**

**1.** Ensure you are in the global database ADOM. **2.** Go to *Policy & Objects > Scripts*. If it is not visible, enable it in the *Feature Visibility* (Feature visibility on page 426). **3.** Select a script then click *Run Script* in the toolbar, or right-click on a script and select *Run Script*. The *Run* *Script* dialog box will open. **4.** Select the policy package from the dropdown list. **5.** Click *Run Script* to run the script. The progress of the operation will be shown, providing information on its success or failure.

### Add a script

**To add a script to an ADOM:**

**1.** Go to *Device Manager > Scripts*, or *Policy & Objects > Scripts* for the Global Database ADOM. **2.** Click *Create New > Script*, or right-click anywhere in the script list and select *New* from the menu. The *Create Script* dialog box.

<!-- page 279 -->

**3.** Enter the required information, then select *OK* to create the new script.

| **View Sample Script** | This option points to the FortiManager online help. |
|---|---|
| **Script Name** | Enter a unique name for the script. |
| **Comments** | Optionally, type a comment for the script. |
| **Type** | Specify the type of script as either a *CLI Script*, *TCL Script*, or *Jinja* *Script*. Only *CLI Scripts* are supported in the Global Database ADOM. |
| **Run Script on** | Select the script target. This settings will affect the options presented when you go to run a script. • CLI scripts can be run on one of the following: • *Device Database* • *Policy Package or ADOM Database* • *Remote FortiGate Directly (via CLI)* • TCL scripts can only be run on the *Remote FortiGate Directly (via* *CLI)*. • Jinja scripts can only be run on the *ADOM Database*. • Global Database ADOM scripts can only be run on the *Policy* *Package or ADOM Database*. |
| **Validate on change** | When this feature is enabled, scripts are automatically validated when changes are made. This is only supported for CLI scripts. See Validate script syntax on page 283. |
| **Validate device platform** | Select the device platform to use when validating the script to ensure that the script syntax will run correctly on the selected platform. |
| **Script Detail** | Type the script itself, either manually using a keyboard, or by copying and pasting from another editor. |
| **Validate** | Validate the script syntax entered in the editor. This option is only available for CLI scripts. |
| **Format CLI script** | Formats the script in the editor. |
| **Revert All Changes** | Reverts all changes made to the script since to the last point that it was saved. |
| **Advanced Device Filters** | Select to adjust the advanced filters for the script. The options include: • *Platform* (select from the dropdown list) • *Build* • *Device* (select from the dropdown list) • *Host name* • *SN* These options are not available for Jinja scripts, Global Database ADOM scripts, or if *Run script on* is set to *Policy Package or ADOM* *Database*. |

<!-- page 280 -->

### Edit a script

All of the same options are available when editing a script as when creating a new script, except the name of the script cannot be changed.

To edit a script, either double click on the name of the script, or right-click on the script name and select *Edit* from the menu. The *Edit Script* dialog box will open, allowing you to edit the script and its settings.

### Clone a script

Cloning a script is useful when multiple scripts that are very similar.

**To clone a script:**

**1.** Go to *Device Manager > Scripts*, or *Policy & Objects > Object Configuration > Advanced > Scripts* if you are in the Global Database ADOM. **2.** Right-click a script, and select *Clone*. The *Clone Script* pane opens, showing the exact same information as the original, except *copy_* is prepended to the script name. **3.** Edit the script and its settings as needed then click *OK* to create the clone.

<!-- page 281 -->

### Delete a script

Scripts can be deleted from the script list as needed.

**To delete a script or scripts:**

**1.** Go to *Device Manager > Scripts*, or *Policy & Objects > Object Configuration > Advanced > Scripts* if you are in the Global Database ADOM. **2.** Select the script to be deleted, or selected multiple scripts by holding down the Ctrl or Shift keys. **3.** Right-click anywhere in the script list window, and select *Delete*. **4.** Click *OK* in the confirmation dialog box to delete the script or scripts.

### Export a script

CLI and Tcl scripts can be exported to text files on your local computer.

While FortiManager supports exporting both CLI and Tcl scripts, only CLI scripts can be re-imported using the FortiManager GUI. To import Tcl scripts, you must do so using the CLI. See Importing Tcl scripts on page 282.

**To export a script:**

**1.** Go to *Device Manager > Scripts*, or *Policy & Objects > Object Configuration > Advanced > Scripts* if you are in the Global Database ADOM. **2.** Right-click a script, and select *Export Script*. **3.** If prompted by your web browser, select a location to where save the file, or open the file without saving, then click *OK*.

### Import a script

CLI and Jinja scripts can be imported as text files from your local computer using the FortiManager GUI. See Importing CLI and Jinja scripts on page 281

Tcl scripts can be imported using the FortiManager CLI using FTP or SCP. See Importing Tcl scripts on page 282

### Importing CLI and Jinja scripts

**To import a script:**

**1.** Go to *Device Manager > Scripts*. **2.** Select *More > Import* from the toolbar. The *Import CLI Script* window opens. **3.** Drag-and-drop the script file onto the dialog box, or click *Add Files* and locate the file to be imported on your local computer. **4.** Click *Import* to import the script.

<!-- page 282 -->

**5.** Enter a *Script Name*, choose the *Script Type* (*CLI* or *Jinja*), and if applicable you can select where to *Run* *Script On* (*Device Database*, *Remote FortiGate Directly*, or *Policy Package or ADOM Database*. **6.** Click *OK*.

**To import a script in the Global Database ADOM:**

**1.** Go to *Policy & Objects > Object Configuration > Advanced > Scripts*. **2.** Select *Import* from the toolbar. The *Import Script* dialog box opens. **3.** Enter a name for the script and, optionally, comments, in the requisite fields. **4.** Click *Browse...* and locate the file to be imported on your local computer. **5.** Click *Import* to import the script.

You can also import scripts using the FortiManager CLI. For more information, see the FortiManager CLI Reference.

If the script cannot be read due to an incorrect file type or other issue, an error message will be displayed and the import process will be canceled.

### Importing Tcl scripts

Tcl scripts can only be imported using the FortiManager CLI.

Importing a Tcl script as a text file using the *Import CLI Script* function in the FortiManager GUI will import the script as CLI and it will not function correctly.

To import a Tcl script using the FortiManager CLI, enter the following command to import the script by FTP/SCP:

```
execute fmscript import {scp | ftp} <server> <finename> <username> <password> <scriptname> <TCL>
<target> <comment> <adom_name> <os_type> <os_version> <platform> <devicename> <buildno> <hostname>
<serial number>
```

### Schedule a script

Scripts and script groups can be scheduled to run at a specific time or on a recurring schedule. This option must be enabled in the CLI before it is available in the GUI.

Schedules cannot be used on scripts with the target *Policy Package or ADOM Database*.

**To enable script scheduling:**

**1.** From the toolbar, open the `CLI Console`, or connect to the FortiManager with terminal emulation software. **2.** Enter the following CLI command:

```
config system admin setting
   set show_schedule_script enable
end
```

<!-- page 283 -->
**To schedule a script or script group:**

**1.** Go to *Device Manager > Scripts*, or *Policy & Objects > Object Configuration > Advanced > Scripts* if you are in the Global Database ADOM. **2.** Right-click on the script or group and select *Schedule Script*, or select a script or group then click *Schedule* *Script* or *More > Schedule Script* in the toolbar. The *Schedule Script* window opens. **3.** Configure the following options, then click *OK* to create the schedule:

| **Devices** | Select the devices that the script will be run on. If required, use the search field to find the devices in the list. |
|---|---|
| **Enable Automatic execute** **after each device install** | Select to enable automatic execution of the script or script group after each device install. If this is selected, no schedule can be created. This option is only available is the target is *Remote FortiGate Directly (via* *CLI)*. |
| **Enable Schedule** | Select to schedule when the script or groups runs. This option is only available is the target is *Remote FortiGate Directly (via* *CLI)*. |
| **Recurring** | Select how frequently the script or script group will run: • *One Time*- Set the date and time that script or group will run. • *Daily* - Set the time that the script or group will run everyday. • *Weekly* - Set the day of the week and the time of day that the script or group will run. • *Monthly* - Set the day of the month and the time of day that the script or group will run. |

### Validate script syntax

FortiManager will suggest commands as you type text into the editor. Select a command from the suggestion menu to auto-complete the command. FortiManager may suggest additional commands to use based on the previously entered command. For example, if you type `conf`, FortiManager will suggest the `config` command. When `config` is selected, FortiManager may present additional options related to the `config` command that can be added (for example, `firewall address`).

You can click the *Validate* option at the bottom of the editor to review for syntax errors.

A FortiManager warning message will appear if there are errors detected, and an error icon will indicate the line (s) in the editor that include the error.  Hover your mouse over the error icon to review the warning details. FortiManager will present suggested corrections where applicable, and you can click *Use Corrected Suggestion* to update the command in line. Once corrections have been made in the editor, you can click *Validate* again to confirm that there are no longer any syntax issues.

### Selecting the validation platform

In order to ensure the validated results align with the device platform the commands will be run on, you must choose the correct platform from the *Validation device platform* dropdown in the editor. Validation will use the syntax from the selected device platform.

<!-- page 284 -->

### Performing validation on change

You can enable the *Validate on change* field to automatically validate the syntax when making changes in the editor

## CLI script group

CLI scripts can be put into groups so that multiple scripts can be run on a target at the same time.

To manage script groups, go to *Device Manager > Scripts* . *Script* and *Script Group* entries are displayed in the content pane.

The following information is displayed:

| **Name** | The user-defined script group name. |
|---|---|
| **Type** | The script type, for example *CLI Script*. |
| **Target** | The script group target. |
| **Comments** | User defined comment for the group. |
| **Members** | The scripts that are included in the script group. |
| **Last Modified** | The date and time the group was last modified. |

The following options are available in the toolbar, or right-click menu.

| **Create New** | Create a new script group. |
|---|---|
| **Edit** | Edit the selected group. |
| **Delete** | Delete the selected group or groups. |
| **Run Script** | Run the selected script group. If the target is *Device Database* or *Remote FortiGate Directly (via CLI)*, select the device or devices to run the scripts in the group on, then click *Run Now*. If the target is *Policy Package or ADOM Database*, select the policy package from the drop-down list, then click *Run Now*. |
| **Search** | Enter a search term in the search field to search the script groups. |

**To create a new CLI script group:**

**1.** Go to *Device Manager > Scripts* . **2.** Click *Create New > Script Group* in the toolbar. The *Create New CLI Script Group(s)* pane opens. **3.** Configure the following settings, then click *OK* to create the CLI script group.:

| **Script Group Name** | Enter a name for the script group. |
|---|---|
| **Comments** | Optionally, type a comment for the script group. |
| **Type** | CLI Script. This field is read-only. |
| **Run Script on** | Select the script target. This settings will affect the options presented when you go to run a script. The options include: • *Device Database* • *Policy Package or ADOM Database* • *Remote FortiGate Directly (via CLI)* |
| **Members** | Use the directional arrows to move available scripts to member scripts. |

<!-- page 285 -->

## Script syntax

Most script syntax is the same as that used by FortiOS. For information see the *FortiOS CLI Reference*, available in the Fortinet Document Library.

Some special syntax is required by the FortiManager to run CLI scripts on devices.

**Syntax applicable for address and address6**

```
config firewall address
    edit xxxx
    ...regular FOS command here...
    config dynamic_mapping
        edit "<dev_name>"-"<vdom_name>"
            set subnet x.x.x.x x.x.x.x
        next
end
```

**Syntax applicable for ippool and ippool6**

```
config firewall ippool
    edit xxxx
        ...regular FOS command here...
    config dynamic_mapping
        edit "<dev_name>"-"<vdom_name>"
            set startip x.x.x.x
            set endip x.x.x.x
        next
end
```

**Syntax applicable for vip, vip6, vip46, and vip64**

```
config firewall vip
    edit xxxx
        ...regular FOS command here...
    config dynamic_mapping
        edit "<dev_name>"-"<vdom_name>"
            set extintf "any"
            set extip x.x.x.x-x.x.x.x
            set mappedip x.x.x.x-x.x.x.x
            set arp-reply enable|disable
        next
end
```

<!-- page 286 -->
**Syntax applicable for dynamic zone**

```
config dynamic interface
    edit xxxx
        set single-intf disable
        set default-mapping enable|disable
        set defmap-intf xxxx
        config dynamic_mapping
            edit "<dev_name>"-"<vdom_name>"
                set local-intf xxxx
                set intrazone-deny enable|disable
            next
        end
    next
end
```

**Syntax applicable for dynamic interface**

```
config dynamic interface
    edit xxxx
        set single-intf enable
        set default-mapping enable|disable
        set defmap-intf xxxx
            config dynamic_mapping
                edit "<dev_name>"-"<vdom_name>"
                set local-intf xxxx
                set intrazone-deny enable|disable
            next
        end
    next
end
```

**Syntax applicable for dynamic multicast interface**

```
config dynamic multicast interface
    edit xxx
        set description xxx
        config dynamic_mapping
            edit "fgtname"-"vdom"
                set local-intf xxx
            next
        end
    next
end
```

<!-- page 287 -->
**Syntax applicable for local certificate (dynamic mapping)**

```
config dynamic certificate local
    edit xxxx
        config dynamic_mapping
            edit "<dev_name>"-"global"
                set local-cert xxxx
            next
        end
```

**Syntax applicable for vpn tunnel**

```
config dynamic vpntunnel
    edit xxxx
        config dynamic_mapping
            edit "<dev_name>"-"<vdom_name>"
                set local-ipsec "<tunnel_name>"
            next
        end
```

**Syntax applicable for vpn console table**

```
config vpnmgr vpntable
    edit xxxx
    set topology star|meshed|dial
    set psk-auto-generate enable|disable
    set psksecret xxxx
    set ike1proposal 3des-sha1 3des-md5 ...
    set ike1dhgroup XXXX
    set ike1keylifesec 28800
    set ike1mode aggressive|main
    set ike1dpd enable|disable
    set ike1nattraversal enable|disable
    set ike1natkeepalive 10
    set ike2proposal 3des-sha1 3des-md5
    set ike2dhgroup 5
    set ike2keylifetype seconds|kbyte|both
    set ike2keylifesec 1800
    set ike2keylifekbs 5120
    set ike2keepalive enable|disable
    set replay enable|disable
    set pfs enable|disable
    set ike2autonego enable|disable
    set fcc-enforcement enable|disable
    set localid-type auto|fqdn|user-fqdn|keyid|addressasn1dn
    set authmethod psk|signature
    set inter-vdom enable|disable
    set certificate XXXX
    next
end
```

<!-- page 288 -->
**Syntax applicable for vpn console node**

```
config vpnmgr node
    edit "1"
        set vpntable "<table_name>"
        set role hub|spoke
        set iface xxxx
        set hub_iface xxxx
        set automatic_routing enable|disable
        set extgw_p2_per_net enable|disable
        set banner xxxx
        set route-overlap use-old|use-new|allow
        set dns-mode manual|auto
        set domain xxxx
        set local-gw x.x.x.x
        set unity-support enable|disable
        set xauthtype disable|client|pap|chap|auto
        set authusr xxxx
        set authpasswd xxxx
        set authusrgrp xxxx
        set public-ip x.x.x.x
        config protected_subnet
            edit 1
                set addr xxxx xxxx ...
            next
        end
```

**Syntax applicable for setting installation target on policy package**

```
config firewall policy
    edit x
        ...regular policy command here...
        set _scope "<dev_name>"-"<vdom_name>"
    next
end
```

**Syntax applicable for global policy**

```
config global header policy
    ...regular policy command here...
end
config global footer policy
    ...regular policy command here...
end
```

<!-- page 289 -->
## Script history

The execution history of scripts run on specific devices can be viewed from a device’s dashboard. The script log can be viewed in the *Task Monitor*. The script execution history table also allows for viewing the script history, and re-running the script.

**To view the script execution history:**

**1.** Go to *Device Manager > Device & Groups*. **2.** In the tree menu, select the device group, for example, *Managed Devices*. The list of devices display in the content pane and in the bottom tree menu. **3.** In the bottom tree menu, select the device whose script history you want to view. The *Dashboard: Summary* for the device displays in the content pane. **4.** In the *Configuration and Installation* widget, select *Script Running History* in the *Script Status* field to open the *Script Running History* pane. **5.** To re-run a script, select the *Run Again* icon in the far right column of the table. The script is re-run. See Run a script on page 278. **6.** Select *Close* to return to the device dashboard.

**To view a script log:**

**1.** Go to *System Settings > Task Monitor*. **2.** Locate the script execution task whose log you need to view, and expand the task. **3.** Select *View Script Execution History* to open the script log window. For more information, see Task Monitor on page 1236.

## Script samples

This section helps familiarize you with FortiManager scripts, provides some script samples, and provides some troubleshooting tips.

The scripts presented in this section are in an easy to read format that includes:

- the purpose or title of the script

- the script itself

- the output from the script (blank lines are removed from some output)

- any variations that may be useful

<!-- page 290 -->

- which versions of FortiOS this script will execute on

Do not include `\r` in your scripts as this will cause the script to not process properly.

Script samples include:

- Example CLI scripts

- Example Tcl scripts

- Example Jinja scripts on page 310

### Example CLI scripts

CLI scripts include only FortiOS CLI commands as they are entered at the command line prompt on a FortiGate device. CLI scripts do not include Tool Command Language (Tcl) commands, and the first line of the script is not “#!” as it is for Tcl scripts.

CLI scripts are useful for specific tasks such as configuring a routing table, adding new firewall policies, or getting system information. These example tasks easily apply to any or all FortiGate devices connected to the FortiManager system.

However, the more complex a CLI script becomes the less it can be used with all FortiGate devices - it quickly becomes tied to one particular device or configuration. One example of this is any script that includes the specific IP address of a FortiGate device’s interfaces cannot be executed on a different FortiGate device.

Samples of CLI scripts have been included to help get you started writing your own scripts for your network administration tasks. See CLI script examples on page 290.

Error messages will help you determine the causes of any CLI scripting problems, and fix them. See Error Messages on page 295.

The troubleshooting tips section provides some suggestions on how to quickly locate and fix problems in your CLI scripts. See Troubleshooting Tips on page 295.

### CLI script examples

There are two types of CLI scripts. The first type is getting information from your FortiGate device. The second type is changing information on your FortiGate device.

- Scripts for getting information on page 290

- Scripts for device configuration on page 293

### Scripts for getting information

Getting information remotely is a main function of FortiManager, and CLI scripts allow you to access any information on your FortiGate devices. Getting information typically involves only one line of script as the following scripts show.

**View information for port1**

| **Script** | `show system interface port1` |
|---|---|

<!-- page 291 -->

| **Output** | `config system interface` `edit "port1"` `set vdom "root"` `set ip 172.20.120.148 255.255.255.0` `set allowaccess ping https ssh` `set type physical` `next` `end` |
|---|---|
| **Variations** | Remove the interface name to see a list that includes all the interfaces on the FortiGate device including virtual interfaces such as VLANs. |
| **Notes** | This script does not work when run on a policy package. |
|  | If the preceding script is to be run on the *FortiGate Directly (via CLI)* or run on the device database for a FortiGate that has VDOMs enabled, the script will have be modified to the following: `config global` `show system interface port1` `end` |
|  | Since running on device database does not yield any useful information, the script should be run on the FortiGate directly (via CLI). Example log of script run against the device database: `------- Executing time: 2013-10-15 13:27:32 ------` `Starting log (Run on database)` `config global` `end` `Running script on DB success` `------- The end of log ----------` Example log of script run on *FortiGate Directly (via CLI)*: `------- Executing time: 2013-10-15 13:52:02 ------` `Starting log (Run on device)` `FortiGate-VM64 $ config global` `FortiGate-VM64 (global) $ show system interface port1` `config system interface` `edit "port1"` `set vdom "root"` `set ip 10.2.66.181 255.255.0.0` `set allowaccess ping https ssh snmp http fgfm auto-ipsec radius-acct probe-` `response capwap` `set type physical` `set snmp-index 1` `next` `end` `FortiGate-VM64 (global) $ end` `------- The end of log ----------` |

**View entries in the static routing table**

| **Script** | `show route static` |
|---|---|
| **Output** | `config router static` `edit 1` `set device "port1"` |
|  | `set gateway 172.20.120.2` `next` `edit 2` `set device "port2"` `set distance 7` `set dst 172.20.120.0 255.255.255.0` `set gateway 172.20.120.2` `next` `end` |
| **Notes** | If VDOMs are enabled for the FortiGate, the script must be re-written as follows and run on the *FortiGate Directly (via CLI)*: `config vdom` `edit root` `show route static` `next` `end` Example log of script run on *FortiGate Directly (via CLI)*: `------- Executing time: 2013-10-15 14:24:10 ------` `Starting log (Run on device)` `FortiGate-VM64 $ config vdom` `FortiGate-VM64 (vdom) $ edit root` `current vf=root:0` `FortiGate-VM64 (root) $ show route static` `config router static` `edit 1` `set device "port1"` `set gateway 10.2.0.250` `next` `end` `FortiGate-VM64 (root) $ next` `FortiGate-VM64 (vdom) $ end` `------- The end of log ----------` |

<!-- page 292 -->

**View information about all configured FDN servers on the device**

| **Script** | `config global` `diag debug rating` `end` |
|---|---|
| **Output** | View the log of script running on device: FortiGate-VM64 `------- Executing time: 2013-10-15 14:32:15 ------` `Starting log (Run on device)` `FortiGate-VM64 $ config global` `FortiGate-VM64 (global) $ diagnose debug rating` `Locale : english` `License : Contract` `Expiration : Thu Jan 3 17:00:00 2030` `-=- Server List (Tue Oct 15 14:32:49 2013) -=-` `IP Weight RTT Flags TZ Packets Curr Lost Total Lost` `192.168.100.206 35 2 DIF -8 4068 72 305` `192.168.100.188 36 2 F -8 4052 72 308` `FortiGate-VM64 (global) $ end` `------- The end of log ----------` |
| **Variations** | Output for this script will vary based on the state of the FortiGate device. The preceding output is for a FortiGate device that has never been authorized. For an authorized FortiGate device without a valid license, the output would be similar to: `Locale : english` `License : Unknown` `Expiration : N/A` `Hostname : guard.fortinet.net` `-=- Server List (Tue Oct 3 09:34:46 2006) -=-` `IP Weight Round-time TZ Packets Curr Lost Total Lost` `** None **` |

<!-- page 293 -->

### Scripts for device configuration

Setting FortiGate device information with CLI scripts gives you access to more settings and allows for more granular control than you may have in the *Device Manager*. CLI commands also allow access to more advanced options that are not available in the FortiGate GUI. Scripts that set information require more lines.

Any scripts that you will be running on the global database must include the full CLI commands and not use short forms for the commands. Short form commands will not run on the global database.

**Create a new admin profile allowing read-only access to policy related areas**

| **Script** | `config global` `config system accprofile` `edit "policy_admin"` `set fwgrp read` `set loggrp read` `set sysgrp read` `next` `end` `end` |
|---|---|
| **Output** | View the log of script running on device: FortiGate-VM64: `------- Executing time: 2013-10-16 13:39:35 ------` `Starting log (Run on device)` `FortiGate-VM64 $ config global` `FortiGate-VM64 (global) $ config system accprofile` `FortiGate-VM64 (accprofile) $ edit "prof_admin"` `FortiGate-VM64 (prof_admin) $ set fwgrp read` `FortiGate-VM64 (prof_admin) $ set loggrp read` `FortiGate-VM64 (prof_admin) $ set sysgrp read` `FortiGate-VM64 (prof_admin) $ next` `FortiGate-VM64 (accprofile) $ end` `FortiGate-VM64 (global) $ end` `------- The end of log ----------` |
| **Variations** | This profile is read-only to allow a policy administrator to monitor this device’s configuration and traffic. |

<!-- page 294 -->

> Variations may include enabling other areas as read-only or write permissions based on that account type’s needs.

**Configure sandboxing using FortiSandbox Cloud on FortiGate**

| **Script** | `config system fortisandbox` `set status enable` `set forticloud enable` `set server fortisandboxcloud.com` `end` For more information on configuring FortiSandbox on FortiGate, see the FortiGate/FortiOS Administration Guide. |
|---|---|

> For more information on configuring FortiSandbox on FortiGate, see the FortiGate/FortiOS Administration Guide.

### Configure a firewall policy in the global database

You can run a CLI script in the FortiManager Global Database in addition to running it on a FortiGate unit directly. Compare the following sample scripts:

| **Running a CLI** **script on a** **FortiGate unit** | `config vdom` `edit “root”` `config firewall policy` `edit 10` `set srcintf “port5”` `set dstintf “port6”` `set srcaddr “all”` `set dstaddr “all”` `set status disable` `set schedule "always"` `set service "ALL"` `set logtraffic disable` `next` `end` |
|---|---|
| **Running a CLI** **script on the** **Global Database** | `config global footer policy` `edit 10` `set srcintf “any”` `set dstintf “any”` `set srcaddr "gall"` `set dstaddr "gall"` `set status disable` `set schedule "galways"` `set service "gALL"` `set logtraffic disable` `next` `end` |
| **Variations** | The command `config global footer policy` can be replaced with `config global` `header policy` to create a header policy in the Global Database. |

<!-- page 295 -->

### Error Messages

Most error messages you will see are regular FortiGate CLI error messages. If you are familiar with the CLI you will likely recognize them.

Other error messages indicate your script encountered problems while executing, such as:

- `command parse error`: It was not possible to parse this line of your script into a valid FortiGate CLI command. Common causes for this are misspelled keywords or an incorrect command format.

- `unknown action`: Generally this message indicates the previous line of the script was not executed, especially if the previous line accesses an object such as “config router static”.

- `Device XXX failed-1`: This usually means there is a problem with the end of the script. XXX is the name of the FortiGate unit the script is to be executed on. If a script has no end statement or that line has an error in it you may see this error message. You may also see this message if the FortiGate unit has not been synchronized by deploying its current configuration.

### Troubleshooting Tips

Here are some troubleshooting tips to help locate and fix problems you may experience with your scripts.

- Check the script output. Generally the error messages displayed here will help you locate and fix the problem.

- See the *FortiGate CLI Reference* for more information on all CLI commands.

- There is a limit to the number of scripts allowed on the FortiManager unit. Try removing an old script before trying to save your current one.

- As mentioned at the start of this chapter, ensure the `console more` command is disabled on the FortiGate devices where scripts execute. Otherwise a condition may occur where both the FortiGate device and the FortiManager system are waiting for each other to respond until they timeout.

- There should be no punctuation at the start or end of the lines.

- Only whitespace is allowed on the same line as the command. This is useful in lining up `end` and `next` commands for quick and easy debugging of the script.

- Keep your scripts short. They are easier to troubleshoot and it gives you more flexibility. You can easily execute a number of scripts after each other.

- Use full command names. For example instead of “set host test” use “set hostname test”. This is required for any scripts that are to be run on the global database.

- Use the number sign (#) to comment out a line you suspect contains an error.

### Example Tcl scripts

Tcl is a dynamic scripting language that extends the functionality of CLI scripting. In FortiManager Tcl scripts, the first line of the script is “#!” as it is for standard Tcl scripts.

Do not include the exit command that normally ends Tcl scripts; it will prevent the script from running.

This guide assumes you are familiar with the Tcl language and regular expressions, and instead focuses on how to use CLI commands in your Tcl scripts. Where you require more information about Tcl commands than this

<!-- page 296 -->

guide contains, please refer to resources such as the Tcl newsgroup, Tcl reference books, and the official Tcl website at https://www.tcl.tk.

Tcl scripts can do more than just get and set information. The benefits of Tcl come from:

- variables to store information,

- loops to repeats commands that are slightly different each time

- decisions to compare information from the device

The sample scripts in this section will contain procedures that you can combine to use your scripts. The samples will each focus on one of four areas:

- Tcl variables

- Tcl loops

- Tcl file IO

To enable Tcl scripting, use the following CLI commands:

```
config system admin setting
   set show_tcl_script enable
end
```

### Limitations of FortiManager Tcl

- FortiManager Tcl executes in a controlled environment. You do not have to know the location of the Tcl interpreter or environment variables to execute your scripts. This also means some of the commands normally found in Tcl are not used in FortiManager Tcl.

- Depending on the CLI commands you use in your Tcl scripts, you may not be able to run some scripts on some versions of FortiOS as CLI commands change periodically.

- Metadata variables are not supported in Tcl scripts.

Before testing a new script on a FortiGate device, you should backup that device’s configuration and data to ensure it is not lost if the script does not work as expected.

### Tcl variables

Variables allow you to store information from the FortiGate device, and use it later in the script. Arrays allow you to easily manage information by storing multiple pieces of data under a variable name. The next script uses an array to store the FortiGate system information.

**Example: Save system status information in an array**

**Script**

```
#!
proc get_sys_status aname {
   upvar $aname a
puts [exec "#This is an example Tcl script to get the system status of the FortiGate\n" "# " 15 ]
   set input [exec "get system status\n" "# " 15 ]
# puts $input
   set linelist [split $input \n]
# puts $linelist
```

<!-- page 297 -->
**Script**

```
foreach line $linelist {
   if {![regexp {([^:]+):(.*)} $line dummy key value]} continue
      switch -regexp -- $key {
      Version {
      regexp {FortiGate-([^ ]+) ([^,]+),build([\d]+),.*} $value dummy a(platform) a(version) a
           (build)
   }
Serial-Number {
   set a(serial-number) [string trim $value]
}
   Hostname {
      set a(hostname) [string trim $value]
      } }
   }
}
get_sys_status status
puts "This machine is a $status(platform) platform."
puts "It is running version $status(version) of FortiOS."
puts "The firmware is build# $status(build)."
puts "S/N: $status(serial-number)"
puts "This machine is called $status(hostname)"
```

**Output**

```
-------Executing time: Thu Jun 5 11:02:09 2025-----------
Starting log (Run on device)
#This is an example Tcl script to get the system status of the FortiGate
Branch_Office_02 #
This machine is a VM64-KVM platform.
It is running version v7.6.0 of FortiOS.
The firmware is build# ****
S/N: FGVM02TM2*******
This machine is called Branch_Office_02
----------------End of Log-------------------------
```

**Variations:**

Once the information is in the variable array, you can use it as part of commands you send to the FortiGate device or to make decisions based on the information. For example:

```
if {$status(version) == 7.6.2} {
# follow the version 7.6.2 commands
} elseif {$status(version) == 7.6.3} {
# follow the version 7.6.3 commands
}
```

This script introduces the concept of executing CLI commands within Tcl scripts using the following method:

```
set input [exec "get system status\n" "# "]
```

<!-- page 298 -->
This command executes the CLI command “`get system status`” and passes the result into the variable called `input`. Without the “\n” at the end of the CLI command, the CLI command will not execute to provide output.

In analyzing this script:

- line 1 is the required #! to indicate this is a Tcl script

- lines 2-3 open the procedure declaration

- lines 4-5 puts the output from the CLI command into a Tcl variable as a string, and breaks it up at each return character into an array of smaller strings

- line 6 starts a loop to go through the array of strings

- line 7 loops if the array element is punctuation or continues if it's text

- line 8 takes the output of line 7’s regular expression command and based on a match, performs one of the actions listed in lines 9 through 17

- lines 9-11 if regular expression matches ‘Version’ then parse the text and store values for the platform, version, and build number in the named array elements

- line 12-14 if regular expression matches ‘Serial-Number’ then store the value in an array element named that after trimming the string down to text only

- lines 15-17 is similar to line 12 except the regular expression is matched against ‘Hostname’

- line 17-19 close the switch decision statement, the for each loop, and the procedure

- line 20 calls the procedure with an array name of status

- lines 21-25 output the information stored in the status array

### Tcl loops

Even though the last script used a loop, that script’s main purpose was storing information in the array. The next script uses a loop to create a preset number of users on the FortiGate device, in this case 10 users. The output is only shown for the first two users due to space considerations.

**Example: Create 10 users from usr0001 to usr0010**

**Script**

```
#!
proc do_cmd {cmd} {
puts [exec "$cmd\n" "# " 15]
}
   set num_users 10
do_cmd "config vdom"
do_cmd "edit root"
do_cmd "config user local"
for {set i 1} {$i <= $num_users} {incr i} {
   set name [format "usr%04d" $i]
   puts "Adding user: $name"
   do_cmd "edit $name"
   do_cmd "set status enable"
   do_cmd "set type password"
   do_cmd "next"
}
do_cmd "end"
do_cmd "end"
```

<!-- page 299 -->
**Script**

```
do_cmd "config vdom"
do_cmd "edit root"
do_cmd "show user local"
do_cmd "end"
```

**Output**

```
View the log of script running on device:FortiGate-VM64
------- Executing time: 2013-10-16 15:27:18 ------
Starting log (Run on device)
config vdom
FortiGate-VM64 (vdom) #
edit root
current vf=root:0
FortiGate-VM64 (root) #
config user local
FortiGate-VM64 (local) #
Adding user: usr0001
edit usr0001
new entry 'usr0001' added
FortiGate-VM64 (usr0001) #
set status enable
FortiGate-VM64 (usr0001) #
set type password
FortiGate-VM64 (usr0001) #
next
FortiGate-VM64 (local) #
Adding user: usr0002
edit usr0002
new entry 'usr0002' added
FortiGate-VM64 (usr0002) #
set status enable
FortiGate-VM64 (usr0002) #
set type password
FortiGate-VM64 (usr0002) #
next
```

**Variations:**

There are a number of uses for this kind of looping script. One example is to create firewall policies for each interface that deny all non-HTTPS and non-SSH traffic by default. Another example is a scheduled script to loop through the static routing table to check that each entry is still reachable, and if not remove it from the table.

This script loops 10 times creating a new user each time whose name is based on the loop counter. The format command is used to force a four digit number.

In analyzing this script:

- line 1 is the required #! to indicate this is a Tcl script

- lines 2-4 open CLI command wrapper procedure

- line 5 declares the number of users to create

- line 6 gets the FortiGate ready for entering local users

<!-- page 300 -->

- line 7 opens the for loop that will loop ten times

- line 8 sets the user name based on the incremented loop counter variable

- line 9 is just a comment to the administrator which user is being created

- lines 10-13 create and configure the user, leaving the CLI ready for the next user to be added

- line 14 ends the for loop

- line 15 ends the adding of users in the CLI

- line 16 executes a CLI command to prove the users were added properly

### Additional Tcl Scripts

**Example: Get and display state information about the FortiGate device**

**Script**

```
#!
#Run on FortiOS v7.6.0
#This script will display FortiGate's CPU states,
#Memory states, and Up time
puts [exec "# This is an example Tcl script to get the system performance of the FortiGate\n" "# "
      15 ]
   set input [exec "get system status\n" "# " 15]
regexp {Version: *([^ ]+) ([^,]+),build([0-9]+),[0-9]+} $input dummy status(Platform) status
      (Version) status(Build)
if {$status(Version) eq "v7.6.0"} {
   puts -nonewline [exec "config global\n" "# " 30]
   puts -nonewline [exec "get system performance status\n" "# " 30]
   puts -nonewline [exec "end\n" "# " 30]
} else {
   puts -nonewline [exec "get system performance\n" "#" 30]
}
```

**Output**

```
-------Executing time: Mon May 12 10:30:22 2025-----------
Starting log (Run on device)
# This is an example Tcl script to get the system performance of the FortiGate
FortiGate-VM64 #
config global
FortiGate-VM64 (global) # get system performance status
CPU states: 2% user 2% system 0% nice 96% idle 0% iowait 0% irq 0% softirq
CPU0 states: 2% user 0% system 0% nice 98% idle 0% iowait 0% irq 0% softirq
CPU1 states: 2% user 3% system 0% nice 95% idle 0% iowait 0% irq 0% softirq
Memory: 4041496k total, 2029456k used (50.2%), 1481528k free (36.7%), 530512k freeable (13.1%)
Average network usage: 305 / 293 kbps in 1 minute, 319 / 308 kbps in 10 minutes, 574 / 563 kbps in
      30 minutes
Maximal network usage: 641 / 713 kbps in 1 minute, 1339 / 1378 kbps in 10 minutes, 48415 / 48414
      kbps in 30 minutes
Average sessions: 940 sessions in 1 minute, 995 sessions in 10 minutes, 992 sessions in 30 minutes
Maximal sessions: 973 sessions in 1 minute, 1113 sessions in 10 minutes, 1114 sessions in 30
      minutes
```

<!-- page 301 -->
**Output**

```
Average session setup rate: 12 sessions per second in last 1 minute, 11 sessions per second in
      last 10 minutes, 10 sessions per second in last 30 minutes
Maximal session setup rate: 36 sessions per second in last 1 minute, 40 sessions per second in
      last 10 minutes, 43 sessions per second in last 30 minutes
Average NPU sessions: 0 sessions in last 1 minute, 0 sessions in last 10 minutes, 0 sessions in
      last 30 minutes
Maximal NPU sessions: 0 sessions in last 1 minute, 0 sessions in last 10 minutes, 0 sessions in
      last 30 minutes
Virus caught: 0 total in 1 minute
IPS attacks blocked: 25 total in 1 minute
Uptime: 0 days, 2 hours, 50 minutes
FortiGate-VM64 (global) # end
FortiGate-VM64 #
------- The end of log ----------
```

**Example: Configure common global settings**

**Script**

```
#!
#Run on FortiOS v7.6.0
#This script will configure common global, user group and ntp settings
#if you do not want to set a parameter, comment the
#corresponding set command
#if you want to reset a parameter to it's default
#value, set it an empty string
puts [exec "# This is an example Tcl script to configure global, user group and ntp setting of
      FortiGate\n" "# " 15 ]
# global
set sys_global(admintimeout) ""
# user group
set sys_user_group(authtimeout) 20
# ntp
set sys_ntp(source-ip) "0.0.0.0"
set sys_ntp(ntpsync) "enable"
#procedure to execute FortiGate command
proc fgt_cmd cmd {
puts -nonewline [exec "$cmd\n" "# " 30]
}
#config system global---begin
fgt_cmd "config global"
fgt_cmd "config system global"
foreach key [array names sys_global] {
if {$sys_global($key) ne ""} {
fgt_cmd "set $key $sys_global($key)"
} else {
fgt_cmd "unset $key"
}
}
fgt_cmd "end"
fgt_cmd "end"
#config system global---end
```

<!-- page 302 -->
**Script**

```
#config system user group---begin
fgt_cmd "config vdom"
fgt_cmd "edit root"
fgt_cmd "config user group"
fgt_cmd "edit groupname"
foreach key [array names sys_user_group] {
if {$sys_user_group($key) ne ""} {
fgt_cmd "set $key $sys_user_group($key)"
} else {
fgt_cmd "unset $key"
}
}
fgt_cmd "end"
fgt_cmd "end"
#config system user group---end
#config system ntp---begin
fgt_cmd "config global"
fgt_cmd "config system ntp"
foreach key [array names sys_ntp] {
if {$sys_ntp($key) ne ""} {
fgt_cmd "set $key $sys_ntp($key)"
} else {
fgt_cmd "unset $key"
}
}
fgt_cmd "end"
fgt_cmd "end"
#config system ntp---end
```

**Output**

```
-------Executing time: Mon May 12 10:35:41 2025-----------
Starting log (Run on device)
# This is an example Tcl script to configure global, user group and ntp setting of FortiGate
FortiGate-VM64 #
config global
FortiGate-VM64 (global) # config system global
FortiGate-VM64 (global) # unset admintimeout
FortiGate-VM64 (global) # end
FortiGate-VM64 (global) # end
FortiGate-VM64 # config vdom
FortiGate-VM64 (vdom) # edit root
current vf=root:0
FortiGate-VM64 (root) # config user group
FortiGate-VM64 (group) # edit groupname
new entry 'groupname' added
FortiGate-VM64 (groupname) # set authtimeout 20
FortiGate-VM64 (groupname) # end
FortiGate-VM64 (root) # end
FortiGate-VM64 # config global
FortiGate-VM64 (global) # config system ntp
FortiGate-VM64 (ntp) # set ntpsync enable
```

<!-- page 303 -->
**Output**

```
FortiGate-VM64 (ntp) # set source-ip 0.0.0.0
FortiGate-VM64 (ntp) # end
FortiGate-VM64 (global) # end
FortiGate-VM64 #
----------------End of Log-------------------------
```

**Example: Configure syslogd settings and filters**

**Script**

```
#!
#Run on FortiOS v7.6.3
#This script will configure log syslogd setting and
#filter
#key-value pairs for 'config log syslogd setting', no
#value means default value.
set setting_list {{status enable} {facility alert} {port} {server 1.1.1.2}}
#key-value pairs for 'config log syslogd filter', no
#value means default value.
puts [exec "# This is an example Tcl script to configure log syslogd setting and filter setting of
FortiGate\n" "# " 15 ]
set filter_list {{forward-traffic enable} {local-traffic enable} {severity} {ztna-traffic enable}
{anomaly disable} {forti-switch enable}}
#set the number of syslogd server, "", "2" or "3"
set syslogd_no "2"
#procedure to execute FortiGate CLI command
proc fgt_cmd cmd {
puts -nonewline [exec "$cmd\n" "# "]
}
#procedure to set a series of key-value pairs
proc set_kv kv_list {
foreach kv $kv_list {
set len [llength $kv]
if {$len == 0} {
continue
} elseif {$len == 1} {
fgt_cmd "unset [lindex $kv 0]"
} else {
fgt_cmd "set [lindex $kv 0] [lindex $kv 1]"
} } }
fgt_cmd "config log syslogd$syslogd_no setting"
set_kv $setting_list
fgt_cmd "end"
fgt_cmd "config log syslogd$syslogd_no filter"
set_kv $filter_list
fgt_cmd "end"
```

<!-- page 304 -->
**Output**

```
Starting log (Run on device)
# This is an example Tcl script to configure log syslogd sett ing and filter setting of FortiGate
Branch_Office_01 #
config log syslogd2 setting
Branch_Office_01 (setting) # set status enable
Branch_Office_01 (setting) # set facility alert
Branch_Office_01 (setting) # unset port
Branch_Office_01 (setting) # set server 1.1.1.2
Branch_Office_01 (setting) # end
Branch_Office_01 # config log syslogd2 filter
Branch_Office_01 (filter) # set forward-traffic enable
Branch_Office_01 (filter) # set local-traffic enable
Branch_Office_01 (filter) # unset severity
Branch_Office_01 (filter) # set ztna-traffic enable
Branch_Office_01 (filter) # set anomaly disable
Branch_Office_01 (filter) # set forti-switch enable
Branch_Office_01 (filter) # end
Branch_Office_01 #
----------------End of Log-------------------------
```

**Example: Configure the FortiGate device to communicate with a FortiAnalyzer unit**

**Script**

```
#!
#This script will configure the FortiGate device to
#communicate with a FortiAnalyzer unit
#Enter the following key-value pairs for 'config
#system fortianalyzer'
   set status enable
   set enc-algorithm high
#localid will be set as the hostname automatically
#later
puts [exec "# This is an example Tcl script to configure the FortiGate to communicate with a
      FortiAnalyzer\n" "# " 15 ]
   set server 1.1.1.1
#for fortianalyzer, fortianalyzer2 or
#fortianalyzer3, enter the corresponding value "",
#"2", "3"
   set faz_no ""
#keys used for 'config system fortianalyzer', if you
#do not want to change the value of a key, do not put
#it in the list
   set key_list {status enc-algorithm server }
##procedure to get system status from a FortiGate
proc get_sys_status aname {
upvar $aname a
set input [split [exec "get system status\n" "# "] \n]
foreach line $input {
```

<!-- page 305 -->
**Script**

```
if {![regexp {([^:]+):(.*)} $line dummy key value]} continue
   set a([string trim $key]) [string trim $value]
}
}
#procedure to execute FortiGate command
proc fgt_cmd cmd {
puts -nonewline [exec "$cmd\n" "# "]
}
#set the localid as the FortiGate's hostname
#config system fortianalyzer---begin
fgt_cmd "config global"
fgt_cmd "config log fortianalyzer$faz_no setting"
foreach key $key_list {
if [info exists $key] {
   fgt_cmd "set $key [set $key]"
} else {
   fgt_cmd "unset $key"
}
}
fgt_cmd "end"
fgt_cmd "end"
#config system fortianalyzer---end
```

**Output**

```
Starting log (Run on device)
FortiGate-VM64 # config global
FortiGate-VM64 (global) # config log fortianalyzer setting
FortiGate-VM64 (setting) # set status enable
FortiGate-VM64 (setting) # set enc-algorithm high
FortiGate-VM64 (setting) # set localid FortiGate-VM64
FortiGate-VM64 (setting) # set server 1.1.1.1
FortiGate-VM64 (setting) # end
FortiGate-VM64 (global) # end
FortiGate-VM64 #
------- The end of log ---------
```

**Example: Create custom IPS signatures and add them to a custom group**

**Script**

```
#!
#Run on FortiOS v7.00
#This script will create custom ips signatures and
#change the settings for the custom ips signatures
puts [exec "# This is an example Tcl script to create custom ips signatures and change the
      settings for the custom ips signatures on a FortiGate\n" "# " 15 ]
#Enter custom ips signatures, signature names are the
#names of array elements
   set custom_sig(c1) {"F-SBID(--protocol icmp;--icmp_type 10; )"}
   set custom_sig(c2) {"F-SBID(--protocol icmp;--icmp_type 0; )"}
#Enter custom ips settings
```

<!-- page 306 -->
**Script**

```
   set custom_rule(c1) {{status enable} {action block} {log enable} {log-packet} {severity high}}
   set custom_rule(c2) {{status enable} {action pass} {log} {log-packet disable} {severity low}}
#procedure to execute FortiGate command
proc fgt_cmd cmd {
puts -nonewline [exec "$cmd\n" "# "]
}
#procedure to set a series of key-value pairs
proc set_kv kv_list {
foreach kv $kv_list {
set len [llength $kv]
if {$len == 0} {
   continue
} elseif {$len == 1} {
   fgt_cmd "unset [lindex $kv 0]"
} else {
   fgt_cmd "set [lindex $kv 0] [lindex $kv 1]"
}
} }
#config ips custom---begin
fgt_cmd "config vdom"
fgt_cmd "edit root"
fgt_cmd "config ips custom"
foreach sig_name [array names custom_sig] {
fgt_cmd "edit $sig_name"
fgt_cmd "set signature $custom_sig($sig_name)"
fgt_cmd "next"
}
fgt_cmd "end"
#config ips custom settings---begin
foreach rule_name [array names custom_rule] {
fgt_cmd "config ips custom"
fgt_cmd "edit $rule_name"
set_kv $custom_rule($rule_name)
fgt_cmd "end"
}
fgt_cmd "end"
#config ips custom settings---end
```

**Output**

```
Starting log (Run on device)
FortiGate-VM64 # config vdom
FortiGate-VM64 (vdom) # edit root
current vf=root:0
FortiGate-VM64 (root) # config ips custom
FortiGate-VM64 (custom) # edit c1
set signature "F-SBID(--protocol icmp;--icmp_type 10; )"
FortiGate-VM64 (c1) # set signature "F-SBID(--protocol icmp;--icmp_type 10; )"
FortiGate-VM64 (c1) # next
FortiGate-VM64 (custom) # edit c2
FortiGate-VM64 (c2) # set signature "F-SBID(--protocol icmp;--icmp_type 0; )"
FortiGate-VM64 (c2) # next
FortiGate-VM64 (custom) # end
FortiGate-VM64 (root) # config ips custom
```

<!-- page 307 -->
**Output**

```
FortiGate-VM64 (custom) # edit c1
FortiGate-VM64 (c1) # set status enable
FortiGate-VM64 (c1) # set action block
FortiGate-VM64 (c1) # set log enable
FortiGate-VM64 (c1) # unset log-packet
FortiGate-VM64 (c1) # set severity high
FortiGate-VM64 (c1) # end
FortiGate-VM64 (root) # config ips custom
FortiGate-VM64 (custom) # edit c2
FortiGate-VM64 (c2) # set status enable
FortiGate-VM64 (c2) # set action pass
FortiGate-VM64 (c2) # unset log
FortiGate-VM64 (c2) # set log-packet disable
FortiGate-VM64 (c2) # set severity low
FortiGate-VM64 (c2) # end
FortiGate-VM64 (root) # end
FortiGate-VM64 #
------- The end of log ----------
```

**Variations:**

None.

### Tcl file IO

You can write to and read from files using Tcl scripts. For security reasons there is only one directory on the FortiManager where scripts can access files. For this reason, there is no reason to include the directory in the file name you are accessing. For example “/var/temp/myfile” or “~/myfile” will cause an error, but “myfile” or “/myfile” is OK.

The Tcl commands that are supported for file IO are: `file`, `open`, `gets`, `read`, `tell`, `seek`, `eof`, `flush`, `close`, `fcopy`, `fconfigure`, and `fileevent`.

The Tcl file command only supports `delete` subcommand, and does not support the `-force` option.

There is 10MB of diskspace allocated for Tcl scripts. An error will be reported if this size is exceeded.

These files will be reset when the following CLI commands are run: `exec format`, `exec reset partition`, or `exec reset all`. The files will not be reset when the firmware is updated unless otherwise specified.

> To write to a file:

| **Script** | `#!` `set somefile [open “tcl_test” w]` `puts $somefile "Hello, world!"` `close $somefile` |
|---|---|

> To read from a file:

| **Script** | `#!` `set otherfile [open “tcl_test” r]` `while {[gets $otherfile line] >= 0} {` `puts [string length $line]` |
|---|---|

<!-- page 308 -->

|  | `}` `close $otherfile` |
|---|---|
| **Output** | `Hello, world!` |

These two short scripts write a file called `tcl_test` and then read it back.

Line 3 in both scripts opens the file either for reading (r) or writing (w) and assigns it to a filehandle (somefile or otherfile). Later in the script when you see these filehandles, its input or output passing to the open file.

When reading from the file, lines 4 and 5 loop through the file line by line until it reaches the end of the file. Each line that is read is put to the screen.

Both scripts close the file before they exit.

### Troubleshooting Tips

This section includes suggestions to help you find and fix problems you may be having with your scripts.

- Make sure the commands you are trying to execute are valid for the version of FortiOS running on your target FortiGate device.

- Do not use FortiManager metadata variables in Tcl scripts.

- You should always use braces when evaluating code that may contain user input, to avoid possible security breaches. To illustrate the danger, consider this interactive session:

```
% set userinput {[puts DANGER!]}
[puts DANGER!]
% expr $userinput == 1
DANGER!
0
% expr {$userinput == 1}
0
```

In the first example, the code contained in the user-supplied input is evaluated, whereas in the second the braces prevent this potential danger. As a general rule, always surround expressions with braces, whether using expr directly or some other command that takes an expression.

- A number that includes a leading zero or zeros, such as 0500 or 0011, is interpreted as an octal number, not a decimal number. So 0500 is actually 320 in decimal, and 0011 is 9 in decimal.

- There is a limit to the number of scripts allowed on the FortiManager unit. Try removing an old script before trying to save your current one.

- Using the Tcl command “catch” you can add custom error messages in your script to alert you to problems during the script execution. When catch encounters an error it will return 1, but if there is no error it will return 0. For example:

```
if { [catch {open $someFile w} fid] } {
   puts stderr "Could not open $someFile for writing\n$fid"
   exit 1 ;# error opening the file!
   } else {
# put the rest of your script here
   }
```

<!-- page 309 -->
### Use Tcl script to access FortiManager’s device database or ADOM database

You can use Tcl script to access FortiManager’s device database or ADOM database (local database). The option to run a TCL script on remote FortiGate directly (via CLI) should be still used. However, for any portion of a script that needs to be run on a local database, FortiManager uses a syntax within the TCL script `exec_ondb` to define it.

**Example 1:**

Run the Tcl script on an ADOM database for a specify policy package. For example, creating new a policy or object:

| **Syntax** | `puts [exec_ondb "/adom/<adom_name>/pkg/<pkg_fullpath>" "embedded cli commands"` `"# "]` |
|---|---|
| **Usage** | `puts [exec_ondb "/adom/52/pkg/default" "` `config firewall address` `edit port5_address` `next` `end` `" "# "]` |

**Example 2:**

Run the Tcl script on the current ADOM database for a specify policy package. For example, creating a new policy and object:

| **Syntax** | `puts [exec_ondb "/adom/./pkg/<pkg_fullpath>" "embedded cli commands" "# "]` or `puts [exec_ondb "/pkg/<pkg_fullpath>" "embeded cli commands" "# "]` |
|---|---|
| **Usage** | `puts [exec_ondb "/adom/./pkg/default" "` `config firewall address` `edit port5_address` `next` `end` `" "# "]` |

**Example 3:**

Run Tcl script on a specific device in an ADOM:

| **Syntax** | `puts [exec_ondb "/adom/<adom_name>/device/<dev_name>" "embedded cli commands"` `"# "]` |
|---|---|
| **Usage** | `puts [exec_ondb "/adom/v52/device/FGT60CA" "` `config global` `config system global` `set admintimeout 440` `end` `end` `" "# "]` |

<!-- page 310 -->

**Example 4:**

Run Tcl script on current devices in an ADOM:

| **Syntax** | `puts [exec_ondb "/adom/<adom_name>/device/." "embedded cli commands" "# "]` |
|---|---|
| **Usage** | `puts [exec_ondb "/adom/v52/device/." "` `config global` `config system global` `set admintimeout 440` `end` `end` `" "# "]` |

`exec_ondb` cannot be run on the Global ADOM.

### Example Jinja scripts

Jinja language scripts are a powerful feature in FortiManager that enables administrators to create CLI scripts which also utilize Jinja variables, filters, and functions.

The following topic provides some example Jinja scripts.

### Creating Jinja scripts

**To create Jinja scripts on FortiManager:**

**1.** Go to *Device Manager > Scripts*. **2.** Click *Create New > Script* to create a new script.

**3.** Enter a name for the script and select *Jinja Script* as the type. **4.** Enter the script details in the editor, and click *OK*.

<!-- page 311 -->

**5.** Run the Jinja script on the ADOM database. **6.** In the ADOM database, you can see the changes installed using the Jinja script.

### Keeping Jinja variables in a script

You can create firewall address objects using a Jinja CLI script.

By using `{% raw %}` and `{% endraw %}`, Jinja variables will remain unchanged and are stored in the ADOM database exactly as written (for example, `{{branch}}`).

This is useful when you want to keep templates dynamic for future resolution or automation.

Not all objects support Jinja variables `{{var1}}`. Most objects only support variable substitution in the form of `$(var1)`.

**Example Script: Generate policy objects/provisioning templates**

```
{% raw %}
config firewall address
  edit Addr_1
    set subnet 100.{{branch}}.1.0 255.255.255.0
  next
  edit Addr_2
    set subnet 200.{{branch}}.1.0 255.255.255.0
  next
end
{% endraw %}
```

In this example script, after running this Jinja script, the `{{branch}}` variable remains unchanged in the object that is created in the ADOM database.

<!-- page 312 -->

### Using Jinja variables within a script

You can use Jinja variables directly within a script. When executed on the ADOM database, the variables are evaluated and replaced with their values.

**Example: Using Jinja variables within a script**

```
{% set country = 'Canada' %}
{% set city = 'Burnaby' %}
config adom/pkg/{{country}}/PPKG_{{city}}
config firewall policy
  edit 1
    set srcintf "any"
    set dstintf "any"
    set action accept
    set srcaddr "Addr_1"
    set dstaddr "Addr_2"
    set schedule "always"
    set service "ALL"
  next
end
end
```

### Creating a Jinja script with FortiManager metadata variables

You can use FortiManager metadata variables in a Jinja script. Before creating the script, you must first create the required metadata variables. In this example the `DeviceInterface`, `LocalID`, `InterfaceIP`, and `BranchID` metadata variables.

<!-- page 313 -->

**Example: IPsec template with variables:**

```
config adom/template/_ipsec/spoke-ipsecvpn
config vpn ipsec phase1-interface
    edit "HUB1-VPN1"
        set interface $(DeviceInterface)
        set ike-version 2
        set proposal aes256-sha256 aes256-sha1
        set peertype any
        set localid $(LocalID)
        set remote-gw $(InterfaceIP)
        set net-device disable
        set auto-discovery-receiver enable
        set psksecret qa123456
        set network-overlay enable
        set network-id $(BranchID)
        set transport auto
    next
end
config vpn ipsec phase2-interface
    edit "HUB1-VPN1"
        set phase1name "HUB1-VPN1"
        set proposal aes256-sha256 aes256-sha1
    next
end
end
```

### Creating an SD-WAN overlay using a Jinja Script

In this example, the device (*sdwan-managed*) and spoke device groups are already set up, such as *FGT-7*,*FGT-* *8*, and *branch_gr* as shown in this script.

*FGT-7* and *FGT-8* are used as the HUB devices. The branch device group is named *branch_gr*.

All metadata variables used in the script must have default values defined in the ADOM database.

**Example: Create an SD-WAN overlay using a Jinja script**

**1.** Create policy packages used in the SD-WAN overlay.

```
config adom/pkg/hub
end
config adom/pkg/branch
end
```

**2.** Create an empty SD-WAN template used in the SD-WAN overlay;

<!-- page 314 -->

```
config adom/wanprof/sdwan1
config system sdwan
set status enable
end
end
```

**3.** Create a static route template used in the SD-WAN overlay.

```
config adom/template/_router_static/branches
config router static
end
end
```

**4.** Create a template to create SD-WAN overlay and define the FortiGate HUB devices in the SD-WAN overlay. In this example, the HUB devices are FGT-7 and FGT-8.

```
config adom/template/_sdwan_overlay/sdo_bby
    config sdwan overlay
      set topology dual-active-hub
      set hub-number 2
      set loopback-ip 172.18.0.0 255.255.0.0
      set overlay-network 10.10.0.0 255.255.0.0
      set advpn version2
      set sdwan_template "sdwan1"
      set sdwan_members enable
      set sdwan_health_check enable
      set normalized-interface enable
      set hub-package-path "hub"
      set branch-package-path "branch"
      set auto-branch-id-assignment enable
      set authmethod psk
      set router_template "branches"
      set segmentation disable
      set bgp_on_loopback enable
      set dynamic_bgp disable
      set route_reflection disable
      config nodes
        edit 1
          set _scope "FGT-7"-"root"
          set role hub
          set hub-role primary
          set cost 0
          set advertisement connected
          config underlay
            edit 1
              set interface "port2"
              set private-link disable
              set override-ip disable
              set cost 0
              set transport-group 0
            next
          end
        next
        edit 2
          set _scope "FGT-8"-"root"
          set role hub
          set hub-role primary
          set cost 0
          set advertisement connected
          config underlay
            edit 1
              set interface "port2"
              set private-link disable
              set override-ip disable
              set cost 0
              set transport-group 0
            next
          end
        next
        edit 3
          set _scope "branch_gr"
          set role spoke
          set hub-role standalone
          set cost 0
          set advertisement connected
          config underlay
            edit 1
              set interface "port2"
              set private-link disable
              set override-ip disable
              set cost 0
              set transport-group 0
            next
            edit 2
              set interface "port3"
              set private-link disable
              set override-ip disable
              set cost 0
              set transport-group 0
            next
          end
        next
      end
    end
    end
```

<!-- page 315 -->
## Script and script group revision control

FortiManager scripts and script groups include revision control features that allows you to view the history of changes made a template or template group.

When a provisioning template is first created and each time that it is edited after that, the changes are recorded as a new revision that can be viewed while editing the provisioning template/template group.

<!-- page 316 -->

Users can select a revision to view a JSON diff between a selected revision and the previous version, or select two revisions in the table to compare them.

Revisions can be permanently deleted from the table.

**To view revisions:**

**1.** Go to *Device Manager > Scripts*. **2.** Select a script or script group. **3.** While editing a script/script group, the *Revision History* section includes a list of all available revisions.

**To view the diff between two revisions:**

**1.** Edit a script group and navigate to the *Revision History* section. **2.** Select a revision and click *View Diff* to view the difference between the selected revision and the previous one, or select two revisions in the list and click *View Diff* to compare the selected revisions. **3.** The diff is displayed in the JSON format. **4.** Click *Close*.

## Generating ZTP URLs from scripts

You can define basic network and central management settings in a script and generate a ZTP URL from that script. The resulting URL contains the configuration and can be used by FortiGate end users to initiate the ZTP process.

A ZTP URL consists of the device's default management IP address and the base configuration in Base64 format.

For example:

```
https://192.168.1.99/login?ztp-provision=enc.[base64 ciphertext].[SHA256 hex]
```

ZTP URLs simplify the process for users to deploy a FortiGate remotely. After powering on the device and physically connecting to LAN port, the FortiGate end user can access the provided ZTP URL which triggers the FortiGate to automatically apply the initial network configuration and central management settings, allowing the device to connect to the network and establish central management from the FortiManager so that it can automatically retrieve its configuration from FortiManager and complete the ZTP process.

**Preconfiguration:**

- Before the FortiGate end user can access the ZTP URL and begin the ZTP process, the FortiGate device must be physically installed in the target environment. The end user must also be able to connect to the device through the default LAN port.

- A model device or automatic onboarding configuration that applies to the device must be configured for the physical FortiGate device. See Adding offline model devices on page 115 and Adding FortiGate devices using automatic onboarding on page 133.

- If you have enabled the *ZTP Factory Reset* command on the corresponding model device, you must configure a *ZTP Factory Reset CLI Template* to ensure that the network configurations specified by the ZTP URL are not removed following the factory reset. See ZTP factory reset CLI template on page 382 and

<!-- page 317 -->

Editing device information on page 172.

**To use ZTP URLs:**

**1.** Create a FortiManager script. **a.** Go to *Device Manager > Scripts*. **b.** Click *Create New > Script*. **c.** Create a script which includes the basic network configuration and central management settings required to allow the FortiGate to connect to the FortiManager. For example:

```
config system interface
    edit wan1
        set ip 10.214.1.101/24
        set allowaccess ping
    next
end
config router static
    edit 0
        set device wan1
        set gateway 10.214.1.1
    next
end
config system central-management
    set type fortimanager
    set fmg 10.214.1.59
end
```

**d.** Click *OK*. **2.** Generate the ZTP URL. **a.** In *Device Manager > Scripts*, select the script from the table. **b.** Click *More > Configure ZTP URL*.

**c.** In the *Devices* field, select the target model device. **d.** Optionally, enable *Encryption* to generate a decryption key along with the ZTP URL. The decryption key must be entered by the FortiGate end user when they accesses the ZTP URL link.

<!-- page 318 -->

**e.** Click *OK*. The *Generated URL* and *Decryption Key* (if *Encryption* was enabled) are displayed. Copy the values.

**3.** Share the generated URL link and decryption key with the FortiGate end-user. **4.** Initiate the ZTP process from the FortiGate. **a.** The FortiGate end user clicks on the ZTP URL. A prompt appears in the GUI to alert the user that zero-touch provisioning is available. **b.** The FortiGate end user can click Apply Configuration to apply the scripts configuration to the FortiGate and begin the ZTP process. The FortiGate applies the network configuration encoded in the URL, enabling connectivity to FortiManager. After the FortiGate connects to FortiManager, the standard ZTP process proceeds with firmware enforcement, if required, and deployment of the full configuration.

<!-- page 319 -->
