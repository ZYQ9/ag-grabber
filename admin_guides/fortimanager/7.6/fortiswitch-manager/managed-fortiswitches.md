---
product: "FortiManager"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/88744714-e847-11f1-831c-8acd96f18539/FortiManager-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/7.6.9/administration-guide"
chapter: "FortiSwitch Manager"
title: "Managed FortiSwitches"
pages: [972, 991]
---

# Managed FortiSwitches

<!-- page 972 -->

Go to *FortiSwitch Manager > Manged FortiSwitches* and select a FortiGate to access managed FortiSwitches. Managed switches are organized by their FortiGate controller.

<!-- page 973 -->

Additional configuration options and short-cuts are available using the right-click content menu. Right-click on the mouse on different parts of the navigation panes on the GUI page to access these context menus.

If workspace or workflow is enabled, the ADOM must be locked before changes can be made. See Locking an ADOM on page 1079.

This topic includes the following information:

- Quick status bar on page 973

- Authorizing and deauthorizing FortiSwitch devices on page 982

- Managing FortiSwitches on page 974

- Upgrading firmware for managed switches on page 982

- Using zero-touch deployment for FortiSwitch on page 983

- Creating a FortiSwitch group on page 984

- Installing changes to managed switches on page 985

- Diagnostics and tools on page 986

- Monitors on page 989

## Quick status bar

You can quickly view the status of devices on the *Managed Switches* pane by using the quick status bar, which contains the following information:

- Status Chart

- Platform Chart

Use the *Show Charts* dropdown and toggle to show or hide charts. From the dropdown, select or de-select the checkboxes for *Status* and *Platform* to show or hide the respective chart.

**To use charts in the quick status bar:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *FortiSwitch Manager > Managed FortiSwitches*. The quick status bar is displayed above the content pane.

**3.** In the tree menu, select a FortiGate or *Managed FortiGate*. The devices for the group are displayed in the content pane, and the quick status bar updates. **4.** Mouse over the charts to see more information about the data in a tooltip.

<!-- page 974 -->

**5.** Click items in the legend to filter the devices displayed on the content pane. For example, if *Offline* is available in the legend, click *Offline* to display only devices that are currently offline.

You can click multiple items in the legend to apply multiple filters. A filter icon appears next to the chart title when it is being used to filter the *Managed Switches* pane. **6.** To remove the filters, click the chart title with the filter icon.

## Managing FortiSwitches

FortiSwitch devices can be managed from the content pane below the quick status bar on the *FortiSwitch* *Manager > Managed FortiSwitches* pane when *Managed FortiSwitch* is selected.

The following options are available from the toolbar and right-click menu:

| **Create New** | From the dropdown, add a FortiSwitch device using the model device wizard or add a new FortiSwitch group. For adding FortiSwitch devices, see Using zero-touch deployment for FortiSwitch on page 983. For adding FortiSwitch groups, see Creating a FortiSwitch group on page 984. |
|---|---|
| **Edit** | Edit the selected FortiSwitch. |
| **Delete** | Delete the selected FortiSwitch or ForiSwitches. |
| **Authorize** | Authorize a switch. See Authorizing and deauthorizing FortiSwitch devices on page 982. |
| **Deauthorize** | Deauthorize a switch. See Authorizing and deauthorizing FortiSwitch devices on page 982. |
| **Upgrade** | Upgrade the switch. The FortiSwitch must already be authorized. Before upgrading FortiSwitch, you can optionally go to *FortiGuard >* *Firmware Images > Product: FortiSwitch*, and click the download icon to manually download the firmware images. |
| **Assign Template** | Available when central management is enabled for *FortiSwitch Manager*. Assign a template to the FortiSwitch. Only applicable templates will be listed. See Assigning templates to FortiSwitch devices on page 1013. |
| **Packet Capture** | Performs packet capture on the selected device. When performing packet capture, a filter can be created by clicking *Create New*, and then run by clicking *Start Capture*. You can also configure a schedule for the packet capture. See Configuring FortiSwitch packet captures on page 980. |
| **More** | Select *More* from the toolbar to view additional options. These options are also available from the right-click menu. |
| **View Ports** | Available when per-device management is enabled for *FortiSwitch* *Manager*. View and configure ports for the selected FortiSwitch. See Configuring a port on a single FortiSwitch on page 1022. |
| **Faceplates** | View the faceplate monitor. See Monitors on page 989. |
| **Replace** | Replace a FortiSwitch device. Selecting this option allows you to enter a new FortiSwitch Serial Number for the selected device. See Replacing switches on page 978. |
| **Restart** | Restart the FortiSwitch. |
| **Refresh** | Refresh the FortiSwitch list. |
| **Factory Reset** | Reset the FortiSwitch to factory settings. |
| **Register** | View the registration status and/or register the FortiSwitch to a FortiCloud account. |
| **Export to** **Excel/CSV** | Export the selected device details to an Excel or CSV file. See Importing and exporting FortiSwitch devices on page 979. |
| **Import from CSV** | Import FortiSwitches from an uploaded CSV file. See Importing and exporting FortiSwitch devices on page 979. |
| **Diagnostics** **and Tools** | View additional diagnostic and tool information, including device summary and cable tests. See Diagnostics and tools on page 986. See Run a cable test on FortiSwitch ports from FortiManager on page 988. |

| **LED Blink** | Start LED blink on the selected FortiSwitch for the specified period of time. This option is only available in the right-click menu. |
|---|---|
| **Show Charts** | Toggle between hiding and showing the charts in the quick status bar. Click the dropdown to toggle a specific chart in the quick status bar. See Quick status bar on page 973. |
| **List/Group/Topology** | Use the dropdown to toggle between the following views: *List*: Display the individiual FortiSwitches in the list chart. This is the default. *Group*: Display the FortiSwitch groups in a list chart. *Topology*: Display the topology monitor. To return to the list view, click *Back to Managed Switches*. See Monitors on page 989 |
| **Search** | Enter a search string into the search field to search the switch list. This option is only available in the toolbar. |
| **Column Settings** | Click to select which columns to display or select *Reset to Default* to display the default columns. This option is only available in the toolbar. |

<!-- page 975 -->

<!-- page 976 -->

The following information is available in the content pane:

| **FortiSwitch Name** | The name assigned to the switch. |
|---|---|
| **Serial Number** | The serial number of the switch. |
| **Platform** | The FortiSwitch model. |
| **Status** | The online status of the switch. |
| **FortiLink** | The FortiLink of the switch. |
| **FortiGate** | The FortiGate that the FortiSwitch is connected to. |
| **Connecting From** | The IP address of the switch. |
| **OS Version** | The OS version on the switch. |
| **Join Time** | The date and time that the switch joined. |
| **Comments** | User entered comments. |
| **Template** | The FortiSwitch template assigned to the device, if any. |

### Editing switches

FortiSwitch devices can be edited from the *FortiSwitch Manager > Managed FortiSwitches* pane.

**To edit FortiSwitch devices:**

**1.** In the tree menu, select the FortiGate that contains the FortiSwitch device to be edited, or select *Managed* *FortiGate* to list all of the switches. **2.** In the content pane, select the switch and click *Edit* from the toolbar, or right-click on the switch and select *Edit*. The *Edit Managed FortiSwitch* window opens. The following example is of *FortiSwitch Manager* with central management enabled.

<!-- page 977 -->

**3.** Edit the following options, then click *Apply* to apply your changes.

| **Serial Number** | The device’s serial number. This field cannot be edited. |
|---|---|
| **Name** | The name of the FortiSwitch. |
| **Description** | A description of the FortiSwitch, such as its model. |
| **Template** | Available when central management is enabled for *FortiSwitch Manager*. Select the template that will be applied to the FortiSwitch from the dropdown list. Only applicable templates are available. |
| **Custom Command Entry** | Available when per-device management is enabled for *FortiSwitch* *Manager*. Click *Create New* to create a new custom command entry that will be applied to the FortiSwitch. See Creating custom commands on page 1019. |
| **Status** | The status of the FortiSwitch, such as *Online*. Click *Restart* to restart the switch. Click *View Ports* to view the switches configured ports. |
| **Connecting From** | The IP address of the switch. |
| **Join Time** | The date and time that the switch joined. |
| **Authorized State** | The state of the AP, such as *Authorized*. If the switch is authorized, click *Deauthorize* to deauthorize the switch. If the switch is not authorized, click *Authorize* to authorize it. See Authorizing and deauthorizing FortiSwitch devices on page 982. |
| **FortiSwitch OS Version** | The OS version on the switch. Click *Upgrade* to upgrade the firmware to a newer version if you have one available. |
| **Enforce Firmware Version** | Toggle the switch to the *On* position to enable enforced firmware versioning. |

### Deleting switches

FortiSwitch devices can be deleted from the *FortiSwitch Manager > Managed FortiSwitches* pane.

**To delete FortiSwitch devices:**

**1.** In the tree menu, select the FortiGate that contains the switch or switches to be deleted, or select *Managed* *FortiGate* to list all of the switches. **2.** In the content pane, select the switch or switches, and click *Delete* from the toolbar, or right-click and select *Delete*. **3.** Click *OK* in the confirmation dialog box to delete the switch or switches. **4.** Perform an install to apply the changes to the managed FortiGate. See Install wizard on page 192.

<!-- page 978 -->

### Replacing switches

FortiSwitch devices can be replaced from the *FortiSwitch Manager > Managed FortiSwitches* pane.

**To replace a FortiSwitch device:**

**1.** Go to *FortiSwitch Manager > Managed FortiSwitches*, and select a managed FortiGate. To replace a FortiSwitch device, the FortiGate device must be online and the FortiSwitch must be *Deauthorized*. **2.** Select FortiSwitch device and click *Deauthorize* in the toolbar or right-click menu. **3.** Right-click on the FortiSwitch device and click *Replace*.

**4.** Enter the new FortiSwitch serial number, and click *OK*.

After the operation is complete, refresh the FortiSwitch list. The new FortiSwitch serial number is displayed

<!-- page 979 -->

and the original template is kept.

**5.** Authorize the FortiSwitch, and the replacement is complete.

### Importing and exporting FortiSwitch devices

**To import FortiSwitch devices:**

**1.** Configure a CSV file with the following fields as column headers, and enter the corresponding information for each FortiSwitch to be imported in the cells below:

| **Header** | **Cell** |
|---|---|
| FortiGate | The name of the FortiGate to which the FortiSwitch will be assigned. |
| FortiSwitch Name | The FortiSwitches name. |
| Serial Number | The FortiSwitches serial number |
| FortiLink | The FortiLink interface used to allow the FortiGate to manage the FortiSwitch. |
| Template | The template to be assigned to the FortiSwitch. |
| VDOM Name | (Optional) If VDOMs are enabled on the FortiGate, specify the VDOM to which the FortiSwitch will be assigned. If VDOMs are disabled, leave this field blank, and the default *root* VDOM will be applied automatically. |

For example:

**2.** Go to *FortiSwitch Manager > Managed FortiSwitches*, and select *More > Import from CSV* from the toolbar. **3.** Browse to the CSV file location, or drag and drop the file into the *Upload* field. The results are displayed in the import results window.

<!-- page 980 -->

- Successfully imported fields are indicated with a checkmark icon.

- Fields with errors are indicated with an error icon. Hover your mouse over the error icon or the FortiSwitch's check box to view details about the error. Fields can be directly edited from the import results window. FortiSwitches with errors will not be imported if you continue the import process.

**4.** Click *Next* to complete the import.

**To export FortiSwitch devices:**

**1.** Go to *FortiSwitch Manager > Managed FortiSwitches*. **2.** Select a FortiGate in the table to view its FortiSwitches or select *Managed FortiGate (#)* to view all FortiSwitch devices. **3.** Open the *More* menu in the toolbar, and select one of the following options:

- *Export to Excel*: The FortiSwitch information for the selected FortiGate(s) is exported to an Excel file

- *Export to CSV*: Configure the following information and click *OK*:

- *File Name*: Enter the name of the CSV file.

- *Options*: Select *Export all columns* or *Export customized columns* only.

- *Export All Devices*: In per-device mode only, enable this toggle to include all managed FortiGate's FortiSwitches in the CSV file.

### Configuring FortiSwitch packet captures

You can run or schedule a FortiSwitch packet capture on FortiManager.

<!-- page 981 -->

**To configure a FortiSwitch packet capture:**

**1.** Go to *FortiSwitch Manager > Managed FortiSwitches*. **2.** From the devices menu, select a FortiGate or choose *Managed FortiGate (#)*. The FortiSwitch devices for the selected FortiGate(s) are displayed in the table. **3.** Select a FortiSwitch from the table, and click *Packet Capture* from the toolbar. The *Packet Capture* window is displayed. **4.** Click *Create New* to create a new packet capture filter. **5.** (Optional) Enable the *Schedule Run* setting to schedule the packet capture to run between the specified start and end time. **6.** Configure the remaining filter settings, and click *OK* to save the filter.

**7.** You can view, edit, delete and run the configured filter in the Packet Capture window.

- Select the packet capture filter, and click *Start Capture*. After the packet capture is run, you can download the results by clicking *Save as PCAP*.

- If a schedule is configured, the schedule is displayed in the *Scheduled Packet Capture* field. You can download the results by clicking the capture in the *Captures* field, or see the results in FortiManager by clicking *View*.

<!-- page 982 -->

## Authorizing and deauthorizing FortiSwitch devices

FortiSwitch devices can be authorized and deauthorized from the *Managed FortiSwitches* pane, or from the *Edit* *Managed FortiSwitch* pane (see Editing switches on page 976).

**To authorize FortiSwitch devices:**

**1.** In the tree menu, select a FortiGate that contains the unauthorized FortiSwitch devices, or select *Managed* *FortiGate* to list all of the switches. **2.** In the legend for the *Status* chart, click *Unauthorized*. The unauthorized FortiSwitch devices are displayed in the content pane. **3.** Select the switches and either click *Authorize* in the toolbar, or right-click and select *Authorize*. **4.** Select *OK* in the confirmation dialog box to authorize the selected devices.

**To deauthorize FortiSwitch devices:**

**1.** In the tree menu, select a FortiGate that contains the FortiSwitch devices to be deauthorized. **2.** Select the FortiSwitch devices and either click *Deauthorize* in the toolbar, or right-click and select *Deauthorize*. **3.** Select *OK* in the confirmation dialog box to deauthorize the selected devices.

## Upgrading firmware for managed switches

You can use FortiManager to upgrade firmware for FortiSwitch units. By default, FortiManager retrieves the firmware from FortiGuard.

You can also optionally import special firmware images for FortiSwitch to the FortiGuard module, and then use them to upgrade FortiSwitch units.

**To upgrade firmware for managed switches:**

**1.** Go to *FortiSwitch Manager > Managed FortiSwitches* **2.** In the tree menu, select a FortiGate. The managed FortiSwitches are displayed in the content pane. **3.** Select a FortiSwitch, and click *Upgrade* in the toolbar. The *FortiSwitch Firmware Upgrade* dialog box is displayed.

<!-- page 983 -->

**4.** Select the firmware, and click *Upgrade Now*.

## Using zero-touch deployment for FortiSwitch

Configure FortiSwitch on FortiManager using its serial number and deploy FortiSwitch devices across the network using zero touch deployment. After configuring FortiSwitch on FortiManager, you can deploy remote FortiSwitch devices by just plugging them into remote FortiGate devices.

Requirements:

- FortiManager version 5.6 ADOM or later.

- FortiGate is managed by FortiManager.

- The managed FortiGate unit is configured to work with FortiSwitch.

- The FortiSwitch serial number is available.

**To enable zero touch deployment:**

**1.** Go to *FortiSwitch Manager > Managed FortiSwitches*. **2.** From the *Create New* dropdown, select *FortiSwitch*. The *Add Model FortiSwitch* pane is displayed.

<!-- page 984 -->

**3.** Configure the following settings, and click *OK*:

| **FortiGate** | Select the FortiGate device or VDOM from the drop-down. |
|---|---|
| **Device Interface** | Select the port where the FortiSwitch will be connected. |
| **Serial Number** | Specify the FortiSwitch serial number. |
| **Name** | Specify a name. |
| **Enforce Firmware Version** | Toggle *ON* to enforce a firmware version and select the firmware version from the drop-down menu. Toggle *OFF* to disable this feature. |

**Adding model devices using a wildcard SN**

FortiSwitch model devices can be added using wildcard serial numbers. The wildcard SN format is: *PREFIX****000001*

- *PREFIX*: The first 6 digits of the device's serial number. The prefix must be valid.

- *******: The wildcard characters.

- *000001*: The valid characters. For example: `S108DV****000001`.

**Enforcing firmware versions**

Firmware version enforcement can be configured using a firmware template with the *On Board* type schedule. See Creating firmware templates on page 361.

A model FortiSwitch is created and added to the managed FortiGate. **4.** Click *Close* to close the *Add Model FortiSwitch* pane. **5.** Configure the switch.

- For *FortiSwitch Manager* with central management enabled, see Assigning templates to FortiSwitch devices on page 1013.

- For FortiSwitch Manager with per-device management enabled, see Configuring a port on a single FortiSwitch on page 1022. Because this is a model device, FortiManager saves the changes to the FortiGate database. **6.** Connect FortiSwitch to FortiGate. The FortiSwitch settings are deployed to FortiSwitch. You can view the progress on the notification toolbar in FortiManager.

You can also use the Zero Touch Deployment process to deploy FortiGate devices. For more information, see Adding offline model devices on page 111.

## Creating a FortiSwitch group

You can configure FortiSwitch groups to manage from the *Group* view in the *FortiSwitch Manager* pane.

<!-- page 985 -->

**To create a FortiSwitch group:**

**1.** Go to *FortiSwitch Manager > Managed FortiSwitches*. **2.** From the *Create New* dropdown, click *FortiSwitch Group*. The *Create New FortiSwitch Group* dialog displays.

**3.** Configure the following options:

| **Option** | **Description** |
|---|---|
| **Name** | Enter a name for the FortiSwitch group. |
| **FortiGate** | Select the FortiGate device that controls the FortiSwitches. |
| **Switch FortiLink** | Select the port. |
| **FortiSwitches** | Select the FortiSwitches to add to the group. |

**4.** To save the group, click *OK*. The Group is now available in the *Group* view of *FortiSwitch Manager > Device & Groups*. From this view, you can *Authorize*, *Deauthorize*, *Upgrade*, or *Restart* all switches in the group at once. See Managing FortiSwitches on page 974

**To edit a FortiSwitch group:**

**1.** Go to *FortiSwitch Manager > Managed FortiSwitches*. **2.** From the *List/View/Topology* dropdown, select *Group*. **3.** Select the checkbox for the FortiSwitch group. **4.** To edit the group, click *Edit*. Alternatively, you can delete the group by clicking *Delete*.

## Installing changes to managed switches

On the *FortiSwitch Manager* pane, you can use the *Install Wizard* to install changes to managed FortiSwitch devices. Alternately you can install changes when you install a configuration to the FortiGate that manages the

<!-- page 986 -->

switch.

**To install changes to managed switches:**

**1.** Go to *FortiSwitch Manager > Managed FortiSwitches*. **2.** In the tree menu, select the FortiGate device that controls the FortiSwitch, and click *Install Wizard*. The managed switches are displayed in the content pane. **3.** In the content pane, select the switch, and click *Install Wizard*. The *Install Wizard* is displayed.

**4.** Select *Install Device Settings (only)*, and click *Next*. The *Device Settings only* pane is displayed. **5.** Select the device, and click *Next*. The *Device Settings* pane is displayed. **6.** (Optional) Click *Install Preview* to review the changes. **7.** Click *Install*.

## Diagnostics and tools

The *Diagnostics and Tools* form reports the general health of the FortiSwitch unit, displays details about the FortiSwitch unit, and allows you to run diagnostic tests.

You can perform the following tasks from the *Diagnostics and Tools* form:

- Authorize or deauthorize the FortiSwitch

- Upgrade the firmware running on the switch

- Restart the FortiSwitch unit

- Register the FortiSwitch unit

- Run a Cable Test

- Start and Stop an LED Blink

- Packet Capture: Packet capture is only available when traffic sniffing is configured for the device in the FortiGate's CLI. See Performing a packet capture on page 988.

<!-- page 987 -->

**To view the Diagnostics and Tools form:**

**1.** Go to *FortiSwitch Manager > Managed FortiSwitches* **2.** In the tree menu, select a FortiGate that contains the FortiSwitch you want to view and then select the unit in the FortiSwitch pane. **3.** In the toolbar, click *More > Diagnostics and Tools*, or right-click the unit and select *Diagnostics and Tools*.

### Making the LEDs blink

When you have multiple FortiSwitch units and need to locate a specific switch, you can flash all port LEDs on and off for a specified number of minutes.

**To identify a specific FortiSwitch unit:**

**1.** In the FortiSwitch pane, select the unit you want to identify. **2.** Right-click the unit and select *LED Blink > Start* and then select *5 minutes*, *15 minutes*, *30 minutes*, or *60* *minutes*. You can also start the LED Blink from the *Actions* menu in the *Diagnostics and Tools* form. **3.** After you locate the FortiSwitch unit, click *LED Blink > Stop*.

For the 5xx switches, LED Blink flashes only the SFP port LEDs, instead of all the port LEDs.

<!-- page 988 -->

### Performing a packet capture

**To perform a packet capture on managed FortiSwitch devices:**

**1.** In the FortiGate CLI, configure the `switch-controller traffic-sniffer` setting. For example:

```
config switch-controller traffic-sniffer
   set mode rspan
   config target-mac
      edit 00:0c:29:1a:2b:3c
         set description "ABC123"
      next
   end
   config target-ip
      edit 192.168.11.11
         set description "ABC123IP"
      next
   end
   config target-port
      edit "S000DN4K15000050"
         set description "ABC123switch"
         set out-ports "port1"
      next
   end
```

**2.** Go to *Managed FortiSwitches*, select a FortiSwitch device, right-click and select *Diagnostics and Tools*. When the FortiSwitch is configured in `switch-controller traffic-sniffer`, the *Packet Capture* tab is displayed and can be selected. **3.** Configure the *Max Number of Packets* and/or *Filters*, and click *Start Capture* to begin capturing packets. **4.** Select *Graph*, *Headers* or *Packet Data* to view details of the packet. **5.** When the packet capture stops, the captured packets can be saved as a .pcap file.

### Run a cable test on FortiSwitch ports from FortiManager

You can trigger a FortiSwitch cable test from FortiManager.

The FortiSwitch cable test is only available on ADOM 6.4 and later.

**To perform a FortiSwitch cable test:**

**1.** Go to *FortiSwitch Manager > Managed FortiSwitches*. **2.** In the tree menu, select a FortiGate that contains the FortiSwitch and then select the unit in the FortiSwitch pane. **3.** In the toolbar, click *More > Diagnositcs and Tools* from the toolbar, or right-click the FortiSwitch and select *Diagnositcs and Tools*. The *Diagnostics and Tools* form opens.

<!-- page 989 -->

**4.** Click *Cable Test*.

**5.** In the *Cable Test* pane, select the FortiSwitch ports you want to test, and click *Diagnose*. Once the cable test is run, the results are displayed

## Monitors

The *FortiSwitch Manager > Managed FortiSwitches* pane includes both a graphical representation and a port status or faceplates view of the connected FortiSwitch devices. You can see a block-style topology view or a faceplates view similar to FortiOS for selected devices. This gives you the visibility of the managed FortiSwitch status, connection topology, and MC-LAG status among others.

Go to *FortiSwitch Manager > Managed FortiSwitches*. From the *List/Group/Topology* dropdown, select *Topology* to display a block-style topology representation of the connected FortiSwitch devices. Use the search box to find a specific device or filter the view, and hover over connections or ports to get more information.

<!-- page 990 -->

Go to *FortiSwitch Manager > Managed FortiSwitches* and click *Faceplates* from the *More* menu in the toolbar to see a port status or faceplate view of the connected FortiSwitch devices. Use the search box to find a specific device or filter the view, and hover over connections or ports to get more information.

Hovering the cursor over a port group will open a pop-up showing the type of port in the group. Hovering the cursor over a port will open a pop-up showing information about the port, including:

| **Port** | The port number. |
|---|---|
| **FortiSwitch** | The name of the FortiSwitch. |
| **Peer Device** | The device that this switch is connected to. The current port, as well as the port that it is connected to on the connected, and the connection between the two devices, will be highlighted. This item is only displayed when the port is connected to another FortiSwitch device. |
| **Link** | The state of the link, either *up* or *down*. |
| **Native VLAN** | The native VLAN of the port. |
| **Speed** | The speed of the port, such as *1000Mbps/Full Duplex*. The value is *0Mbps* if the link is down. |
| **Bytes Sent** | The total number of bytes sent by the port. |
| **Bytes Received** | The total number of bytes received by the port. |

<!-- page 991 -->

## Preview the JSON API or CLI script for FortiSwitch configurations

You can preview and copy the JSON API requests or CLI script changes for FortiSwitch Manager configurations.

**To preview the JSON request or CLI script when editing a FortiSwitch configuration:**

**1.** At the bottom of the editor window, click *Preview*. **2.** In the *Preview* page, you can view the JSON API request or requests.

- Click *Show modified changes only* to toggle between viewing the full JSON API request or modified changes only.

- Click *Copy to clipboard* to copy the JSON API request to your clipboard. **3.** Click the *CLI Script*tab to view the CLI script.

- Click *Copy to clipboard* to copy the CLI script to your clipboard.
