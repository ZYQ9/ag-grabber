---
product: "FortiManager"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/88744714-e847-11f1-831c-8acd96f18539/FortiManager-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/7.6.9/administration-guide"
chapter: "AP Manager"
title: "Managed FortiAPs"
pages: [638, 648]
---

# Managed FortiAPs

<!-- page 638 -->

The *Managed FortiAPs* pane allows you to manage FortiAP devices that are controlled by FortiGate devices and are managed by the FortiManager.

FortiAP devices are grouped based on the controller that they are connected to. The devices can also be further divided into groups within a controller.

FortiAP devices can be managed centrally, or per-device (see Creating ADOMs on page 1072). In per-device mode, all WiFi profiles (SSIDs, AP profiles, and others), as well as managed FortiAP devices, are managed at the device level – there are no shared objects.

Additional configuration options and short-cuts are available using the right-click content menu. Right-click on the mouse on different parts of the navigation panes on the GUI page to access these context menus.

If workspace or workflow is enabled, the ADOM must be locked before changes can be made. See Locking an ADOM on page 1079.

**To manage FortiAP devices:**

**1.** Go to *AP Manager > Managed FortiAPs*. **2.** Select a *Managed FortiGate*. APs for the selected managed FortiGate device are displayed.

<!-- page 639 -->

**3.** (Optional) In the toolbar, click *List > Group*, to view FortiAP groups. See FortiAP groups on page 647

## Quick status bar

You can quickly view the status of devices on the *Managed FortiAPs* pane with the quick status bar, which contains the following charts:

- Status

- 2.4 GHz Radio Channel Utilization

- 5 GHz Radio Channel Utilization

You can click each status in the legend to display in the content pane only the devices referenced in the quick status.

Use the *Show Charts* dropdown and toggle to show or hide charts. From the dropdown, select or de-select checkboxes to show or hide the respective chart.

**To use charts in the quick status bar:**

**1.** Ensure that you are in the correct ADOM. **2.** Go to *AP Manager > Managed FortiAPs*. The quick status bar is displayed above the content pane.

**3.** Select a managed FortiGate. You can adjust the view by selecting *List*, *Radio*, or *Group* from the view dropdown. The default is *List*. The devices are displayed in the content pane, and the quick status bar updates the charts. **4.** Mouse over the charts to see more information about the data in a tooltip. **5.** Click items in the legend to filter the devices displayed on the content pane. For example, if *Offline* is available in the legend, click *Offline* to display only devices that are currently offline.

<!-- page 640 -->

You can click multiple items in the legend to apply multiple filters. A filter icon appears next to the chart title when it is being used to filter the devices on the *Managed FortiGate* pane. **6.** To remove the filters, click the chart title with the filter icon. **7.** Click *More > View Rogue APs* to open the rogue AP list in a pop-up window.

## Managing APs

FortiAP devices can be managed from the content pane below the quick status bar. To view the managed FortiGates go to *AP Manager > Devices & Groups > Managed FortiGates (#)*.

The following options are available from the toolbar and right-click menu:

| **Create New** | Add an AP or an AP group. The APs must be the same model to be grouped. See FortiAP groups on page 647. |
|---|---|
| **Edit** | Edit the selected AP. |
| **Delete** | Delete the selected AP. |
| **Authorization** | Authorize or deauthorize an AP. See Authorizing and deauthorizing FortiAP devices on page 649. |
| **Register** | Register the selected FortiAP device to your FortiCloud account. |
| **Refresh** | Refresh the AP list, or refresh the selected FortiAP devices. |
| **More** |  |

| **Assign Profile** | Assign a profile from the list to the AP. Only applicable profiles will be listed. See Assigning profiles to FortiAP devices on page 704. |
|---|---|
| **Grouping** | Add the AP to a new or existing group. The APs must be the same model to be grouped. See FortiAP groups on page 647. |
| **Deauthorize** | Deauthorize an AP. See Authorizing and deauthorizing FortiAP devices on page 649. This option is also available in the toolbar by selecting *More*. |
| **Upgrade** | Upgrade the AP. The AP must already be authorized. |
|  | You can also select two or more AP devices of the same model and upgrade the devices at the same time. Before upgrading FortiAP, go to *FortiGuard > Firmware Images > Product:* *FortiAP* and click the download icon to manually download the firmware images. |
| **Restart** | Restart the AP. |
| **Replace** | Replace a FortiAP device. Selecting this option allows you to enter a new FortiAP Serial Number for the selected device. See Replacing APs on page 656. |
| **Diagnostics and** **Tools** | View the device *Summary*, *Performance*, *Clients*, *Interfering SSIDs*, and *Spectrum Analysis*. View the clients connected to the AP. See Connected clients on page 652. View the spectrum analysis for managed APs. See Spectrum analysis for managed APs on page 653. |
| **View Rogue APs** | View the Rogue APs. See Rogue APs on page 649. |
| **View Health** **Monitor** | View the AP status, clients counts, and wireless interference. See Health Monitor on page 655. |
| **Export to** **Excel/CSV** | Export the selected device details to an Excel or CSV file. See Importing and exporting FortiAP devices on page 645. |
| **Import from CSV** | Import FortiAPs from an uploaded CSV file. See Importing and exporting FortiAP devices on page 645. |

| **LED Blink** | Start LED blink on the selected FortiAP for the specified period of time. This option is only available in the right-click menu. |
|---|---|
| **Show on Google Map** | Show the selected AP on Google Map. See Google map on page 658. This option is only available in the right-click menu. |
| **Show on Floor Map** | Show the selected AP on the floor map. See Floor map on page 660. This option is only available in the right-click menu. |
| **AP/Radio/Group** | Change the Managed FortiAPs view. The following views are available: AP, Radio, or Group. |
| **Search** | Enter a search string into the search field to search the AP list. |
| **Column Settings** | Click to select which columns to display or select *Reset to Default* to display the default columns. |

<!-- page 641 -->

The following information is available in the content pane:

| **FortiGate** | The FortiGate unit that is managing the AP. |
|---|---|
| **Access Point** | The name of the AP. |
| **SSIDs** | The SSIDs associated with the AP. |
| **Channel** | The wireless radio channels that the access point uses. |
| **Clients** | The number of clients connected to the AP. Select a value to open the View WiFi Clients window to view more details about the clients connected to that radio. See Connected clients on page 652. |
| **Temperature** | Device temperature information. |
| **OS Version** | The OS version on the FortiAP. |
| **AP Profile** | The AP Profile assigned to the device, if any. |
| **Connected Via** | The IP address of the AP. |
| **Model** |  |
| **Channel Utlization** |  |
| **Comments** | User entered comments. |
| **Country/Region** | The Country code that the FortiAP is using. |
| **Join Time** | The date and time that the FortiAP joined. |
| **LLDP** | The Link Layer Discovery Protocol |
| **Operating TX Power** | The transmit power of the wireless radios. |
| **Serial #** | The serial number of the device |
| **WTP Mode** | The Wireless Transaction Protocol (WTP) mode, or *0* if none. |

<!-- page 642 -->

### Add a FortiAP device

**To add a FortiAP device:**

**1.** From the*Create New* dropdown, select *Managed AP*. The *Add FortiAP* dialog box opens.

**2.** Enter the following information, then click *OK* to add the device:

| **FortiGate** | Select the FortiGate that the AP will be added to from the dropdown list. If you have already selected a FortiGate in the tree menu, this field will contain that FortiGate. |
|---|---|
| **Serials Number** | Enter the device's serial number. |
| **Name** | Enter a name for the device. |
| **FortiAP Profile** | Select an AP profile to apply to the device from the dropdown list. See FortiAP profiles on page 673. |
| **FortiAP Configuration** **Profile** | Select a FortiAP configuration profile to apply to the device from the dropdown list. |

<!-- page 643 -->

**Adding model devices using a wildcard SN**

FortiAP model devices can be added using wildcard serial numbers. The wildcard SN format is: *PREFIX****000001*

- *PREFIX*: The first 6 digits of the device's serial number. The prefix must be valid.

- *******: The wildcard characters.

- *000001*: The valid characters. For example: `PS221E****000001`.

**Enforcing firmware versions**

Firmware version enforcement can be configured using a firmware template with the *On Board* type schedule. See Creating firmware templates on page 361.

### Editing FortiAP devices

**To edit FortiAP devices:**

**1.** In the tree menu, go to *Managed FortiAPs*, and select the FortiGate that contains the FortiAP device to be edited. Alternatively, you can select a device in a group, see FortiAP groups on page 647. **2.** Locate the FortiAP device in the list in the content pane, or refine the list by selecting an option from the quick status bar. **3.** Either select the FortiAP and click *Edit* from the toolbar, double-click on the FortiAP, or right-click on the FortiAP and select *Edit*. The *Edit Managed AP* window opens.

**4.** Edit the following options, then click *Apply* to apply your changes:

<!-- page 644 -->

| **Serial Number** | The device’s serial number. This field cannot be edited. |
|---|---|
| **Name** | The name of the AP. |
| **Comments** | Comments about the AP, such as its location or function. |
| **Managed AP Status** | Various information about the AP. |

| **Status** | The status of the AP, such as *Connected*, or *Idle*. Click *Restart* to restart the AP. |
|---|---|
| **Connected Via** | The method by which the device is connected to the controller. |
| **Base MAC Address** | The MAC address of the device. |
| **Join Time** | The time that the AP joined. |
| **Clients** | The number of clients currently connected to the AP. |
| **State** | The state of the AP, such as *Authorized*, or *Discovered*. |
| **Current** | The AP's current firmware version. Select *Upgrade* to upgrade the firmware to a newer version if you have one available. |
| **FortiAP Profile** | Select a profile from the dropdown list (see FortiAP profiles on page 673) |
| **FortiAP Configuration** **Profile** | Select a configuration profile from the dropdown list. |
| **Bonjour Profile** | Select a profile from the dropdown list (see Bonjour profiles on page 684) |

| **Override Radio** | Override the selected AP profile's settings for this managed FortiAP. |
|---|---|

| **Band** | If applicable, select the wireless band, and select the wireless protocol from the dropdown list. The available options depend on the selected platform. In two radio devices, both radios cannot use the same band. |
|---|---|
| **Channels** | Select the channel or channels to include, or let them be automatically assigned. The available channels depend on the selected platform and band. |
| **TX Power Control** | Enable/disable automatic adjustment of transmit power. • *Auto*: Enter the TX power low and high values, in dBm. • *Manual*: Enter the TX power in the form of the percentage of the total available power. |
| **SSIDs** | Manually choose the SSIDs that APs using this profile will carry, or let them be selected automatically. For more information on *Tunnel*, *Bridge*, and *Manual* settings, see FortiAP profiles on page 673. |

| **Override AP Login Password** | Enable/disable overriding the login password: • *Set*: Set the AP login password. |
|---|---|

<!-- page 645 -->

|  | • *Leave Unchanged*: Leave the password unchanged. • *Set Empty*: Remove the password. |
|---|---|
| **Advanced Options** | Configure advanced options. For information, see the *FortiOS CLI* *Reference*. https://help.fortinet.com/cli/fos60hlp/60/index.htm. |

### Deleting FortiAP devices

**To delete FortiAP devices:**

**1.** Go to *Managed FortiAPs*, and select the FortiGate that contains the FortiAP device to be deleted. **2.** Locate the FortiAP device in the content pane, or refine the list by selecting an option from the quick status bar. **3.** Either select the FortiAP and click *Delete* from the toolbar, or right-click the FortiAP and select *Delete*. **4.** Click *OK* in the confirmation dialog box to delete the AP. **5.** Perform an install to apply the changes to the managed FortiGate. See Install wizard on page 192.

A FortiAP device cannot be deleted if it is currently being used. For example, if a firewall profile has been assigned to it.

### Upgrading FortiAP devices

**To upgrade multiple FortiAP devices:**

**1.** Go to *Managed FortiAPs*, and select the FortiGate that contains the FortiAP device to be upgraded. Alternatively, you can select a device in a group, see FortiAP groups on page 647. **2.** Select two or more FortiAP devices of the same model in the content pane. **3.** Right-click the selected FortiAP devices and select *Upgrade*. The Upgrade Firmware dialog box is displayed. **4.** Select the firmware version for upgrade, and click *Upgrade Now*.

Before upgrading FortiAP, go to *FortiGuard > Firmware Images > Product: FortiAP* and click the download icon to manually download the firmware images.

### Importing and exporting FortiAP devices

**To import FortiAP devices:**

**1.** Configure a CSV file with the following fields as column headers, and enter the corresponding information for each FortiAP to be imported in the cells below:

<!-- page 646 -->

| **Header** | **Cell** |
|---|---|
| FortiGate | The name of the FortiGate to which the FortiAP will be assigned. |
| Access Point | The access point name. |
| Serial # | The FortiAP serial number |
| FortiAP Profile | The profile to be assigned to the FortiAP. |
| VDOM name | (Optional) If VDOMs are enabled on the FortiGate, specify the VDOM to which the FortiAP will be assigned. If VDOMs are disabled, leave this field blank, and the default *root* VDOM will be applied automatically. |

For example:

**2.** Go to *AP Manager > Managed FortiAPs*, and select *More > Import from CSV* from the toolbar. **3.** Browse to the CSV file location, or drag and drop the file into the *Upload* field. The results are displayed in the import results window.

- Successfully imported fields are indicated with a checkmark icon.

- Fields with errors are indicated with an error icon. Hover your mouse over the error icon or the FortiAP's check box to view details about the error. Fields can be directly edited from the import results window. FortiAPs with errors will not be imported if you continue the import process.

<!-- page 647 -->

**4.** Click *Next* to complete the import.

**To export FortiAP devices:**

**1.** Go to *AP Manager > Managed FortiAPs* . **2.** Select a FortiGate in the table to view its FortiAPs or select *Managed FortiGate (#)* to view all FortiAP devices. **3.** Open the *More* menu in the toolbar, and select one of the following options:

- *Export to Excel*: The FortiAP information for the selected FortiGate(s) is exported to an Excel file

- *Export to CSV*: Configure the following information and click *OK*:

- *File Name*: Enter the name of the CSV file.

- *Options*: Select *Export all columns* or *Export customized columns* only.

- *Export All Devices*: In per-device mode only, enable this toggle to include all managed FortiGate's FortiAPs in the CSV file.

## FortiAP groups

FortiAP devices can be organized into groups. A FortiAP can only belong to one group.

**To view a FortiAP group:**

**1.** Go to *AP Manager > Managed FortiAPs*. **2.** Select a managed device. **3.** In the toolbar, click *List > Group*.

**To create a FortiAP group:**

**1.** Go to *AP Manager > Managed FortiAPs*. **2.** Select a managed device.

<!-- page 648 -->

**3.** From the *Create New* dropdown, select *Managed AP Group*. Alternatively, you can click *Create New* in the *Group* view. **4.** In the toolbar, click *Create New*. The *Create New FortiAP Group* dialog box opens.

**5.** Configure the following:

| **Name** | Enter a name for the group. |
|---|---|
| **FortiGate** | Select the FortiGate under which the group will be created. |
| **FortiAPs** | Select FortiAPs to add to the group. Only FortiAPs in the selected FortiGate of the selected platform will be available for selection. |

**6.** Click *OK* to create the group.

**To edit a group:**

**1.** Go to *AP Manager > Managed FortiAPs*. **2.** Select a managed device. **3.** Ensure *Group* view is enabled. **4.** In the device pane, right-click the group and select *Edit*. **5.** Edit the group name and devices in the group as needed. **6.** Select *OK* to apply your changes.

**To delete a group:**

**1.** Go to *AP Manager > Managed FortiAPs*. **2.** Select a managed device. **3.** Ensure *Group* view is enabled. **4.** In the device pane, right-click the group and select *Delete*. **5.** Select *OK* in the confirmation dialog box to delete the group.
