---
product: "FortiManager"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/88744714-e847-11f1-831c-8acd96f18539/FortiManager-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/7.6.9/administration-guide"
chapter: "AP Manager"
title: "Device summary"
pages: [648, 658]
---

# Device summary

<!-- page 648 -->

The *Device Summary* tab in *Diagnostics and Tools* displays the FortiAP serial number, status, version as well other information about the device. The *General Health* view in the summary tab displays key health statisics for the device, such as *CPU Usage*, *Memory Usage*, *Connection Uptime*, and *Temprature*.

<!-- page 649 -->

**To view the FortiAP device summary:**

**1.** Go to *AP Manager > Managed FortiAPs*. **2.** Select a managed device. Alternatively, you can select a device in a group, see FortiAP groups on page 647. **3.** Right-click a managed device and click *Diagnostics and Tools*. The *Summary* tab opens.

## Authorizing and deauthorizing FortiAP devices

**To authorize FortiAP devices:**

**1.** Go to *AP Manager > Managed FortiAPs*. **2.** Select the FortiGate that contains the unauthorized FortiAP devices. Alternatively, you can select a device in a group, see FortiAP groups on page 647. **3.** In the *Status* chart legend, click *Unauthorized*. The unauthorized FortiAP devices are displayed in the content pane. **4.** Select the FortiAP devices and click *More > Authorize* from the toolbar, or right-click and select *Authorize*. The *Authorize AP* dialog opens. **5.** Click *OK* to authorize the selected devices.

**To deauthorize FortiAP devices:**

**1.** Select the FortiGate that contains the FortiAP devices to be deauthorized. **2.** Select the FortiAP devices and either click *More > Deauthorize* from the toolbar, or right-click and select *Deauthorize*. The *Deauthorize AP* dialog opens. **3.** Select *OK* to deauthorize the selected devices.

## Installing changes to FortiAP devices

Changes can be installed using the Install Wizard in the toolbar. See Install wizard on page 192.

## Rogue APs

You can use Rogue AP detection to scan for and identify unauthorized wireless access points in the area. Detected APs are displayed in the *View Rogue APs* table where you can view details about the AP, including the SSID and network status. Rogue APs connected to your wired network can be identified using the *On-Wire* column in the table.

For more information about Rogue AP detection, see the FortiAP/FortiWiFi Configuration Guide.

<!-- page 650 -->

**To view Rogue APs:**

**1.** Go to *AP Manager > Managed FortiAPs*.. **2.** In the toolbar, click *More > View Rogue APs*. The rogue AP list is displayed.

The following options are available:

| **Mark As** | Mark a rogue AP as: • *Accepted*: for APs that are an authorized part of your network or are neighboring APs that are not a security threat. • *Rogue*: for unauthorized APs that On-wire status indicates are attached to your wired networks. • *Unclassified*: the initial status of a discovered AP. You can change an AP back to unclassified if you have mistakenly marked it as *Rogue* or *Accepted*. |
|---|---|
| **Suppress AP** | Suppress the selected APs. This will prevent users from connecting to the AP. When suppression is activated against an AP, the controller sends deauthentication messages to the rogue AP’s clients posing as the rogue AP, and also sends deauthentication messages to the rogue AP posing as its clients. Before enabling this feature, verify that operation of Rogue Suppression is compliant with the applicable laws and regulations of your region. |
| **Unsuppress AP** | Turn of suppression for the selected rogue APs. |
| **Refresh** | Refresh the rogue AP list. |
| **Column Settings** | Click to select which columns to display or select *Reset to Default* to display the default columns. |

The following columns are available:

<!-- page 651 -->

| **State** | The state of the AP: • Suppressed: red suppressed icon • Rogue: orange rogue icon • Accepted: green wireless signal mark • Unclassified: gray question mark |
|---|---|
| **Status** | Whether the AP is active (green) or inactive (orange). |
| **SSID** | The wireless service set identifier (SSID) or network name for the wireless interface. |
| **Security Type** | The type of security currently being used. |
| **Channel** | The wireless radio channel that the access point uses. |
| **MAC Address** | The MAC address of the wireless interface. |
| **Vendor Info** | The name of the vendor. |
| **Signal Strength** | The relative signal strength of the AP. |
| **Detected By** | The name or serial number of the AP unit that detected the signal. |
| **On-Wire** | A green up-arrow indicates a suspected rogue, based on the on-wire detection technique. An orange down-arrow indicates AP is not a suspected rogue. |
| **First Seen** | How long ago this AP was first detected. This column is not visible by default. |
| **Last Seen** | How long ago this AP was last detected. This column is not visible by default. |
| **Rate** | The data rate in, bps. This column is not visible by default. |

## Authorizing unknown APs

FortiManager can authorize unknown APs that are connected to a managed FortiGate.

**To authorize unknown APs:**

**1.** Enable *JSON API access* to *Read-Write*. See To enable read-write JSON API access.

You must enable *JSON API access* to *Read-Write* to authorize unknown FortiAP devices.

**2.** Go to *AP Manager > Managed FortiAPs*. **3.** Select the FortiGate that contains the unknown FortiAP devices to be authorized. Alternatively, you can select a device in a group, see FortiAP groups on page 647.

<!-- page 652 -->

**4.** Select the unknown FortiAP devices and either click *More > Authorize* from the toolbar, or right-click and select *Authorize*. Allow a few moments for the APs to authorize. **5.** Select the APs and click *More > Refresh*. The APs are now online and displayed.

## Connected clients

In the *Diagnostics and Tools* pane, the *Clients* tab displays detailed information about the health of individual WiFi connections.

**To view WiFi clients:**

**1.** Go to *AP Manager > Managed FortiAPs*. **2.** Select a managed device. Alternatively, you can select a device in a group, see FortiAP groups on page 647. **3.** Select a FortiAP from the table. **4.** In the toolbar, click *More > Diagnostics and Tools*. **5.** In the *Diagnostics and Tools* pane, click the *Clients* tab. The *Clients* table displays a list of clients in the selected FortiGate. The following columns are available:

| **IP** | The IP address assigned to the wireless client. |
|---|---|
| **SSID** | The SSID that the client connected to. |
| **FortiAP** | The name of the FortiAP unit that the client connected to. |
| **Device** | The type of device that the client is using. |
| **Channel** | The wireless radio channel that is used. |
| **Bandwidth Tx/Rx** | Client received and transmitted bandwidth, in Kbps. |
| **Signal Strength/Noise** | The signal-to-noise ratio in dBs calculated from signal strength and noise level. |
| **Signal Strength** | The relative signal strength of the AP. |
| **Association Time** | How long the client has been connected to this access point. |
| **Authentication** | The type of authentication used. |
| **Bandwidth RX** | Client received bandwidth, in Kbps. |
| **Bandwidth TX** | Client transmitted bandwidth, in Kbps. |
| **Device OS** | The connected client's OS name. |
| **Host Information** | The host name of the WiFi client, if available. |
| **Idle Time** | The amount of time that the client has been idle. |
| **Manufacturer** | The manufacturer of the client device. |
| **Rate** | The connection rate between the WiFi client and the AP. |
| **Name** | The name of the FortiGate device that the FortiAP is attached to. |

<!-- page 653 -->

## Spectrum analysis for managed APs

Spectrum analysis scans managed APs for channel conditions and sources of interference which can potentially impact efficiency.

AP capabilities will be limited during spectrum analysis.

**To assign an AP profile to a managed AP:**

**1.** Enable *JSON API access* to *Read-Write*. **2.** Create a new WiFi profile or modify an existing WiFi profile, by setting the *Radio* mode to *Dedicated Monitor*. See FortiAP profiles on page 673. **3.** Assign the profile to the managed AP. See Assigning profiles to FortiAP devices on page 704. **4.** Use the *Install Wizard* to install the changes to FortiGate. See Install device settings only on page 196.

**To view the spectrum analysis for a managed AP:**

**1.** Go to *AP Manager > Managed FortiAPs*. **2.** Select a managed device. Alternatively, you can select a device in a group, see FortiAP groups on page 647. **3.** Right-click a managed AP and select *Diagnostics and Tools*, or click *More > Diagnostics and Tools* in the toolbar. **4.** In the *Diagnostics and Tools* pane, click the *Spectrum Analysis* tab. The following information is displayed:

| **Chart** | **Description** |
|---|---|
| **Signal Interference** | The noise levels for each channel |
| **Chart** | **Description** |
| **Signal Interference** **Spectrogram** | A spectrogram of 60 samples of noise levels for different channels at specific time intervals. |
| **Duty Cycle** | The extent of a non-WiFi device/neighbouring AP is interfering with the signal. |
| **Duty Cycle Spectrogram** | A spectrogram of 60 duty samples for each channel over a period of time |
| **Detected Interference** | The detected interference *Type*, *Frequency*, and *Last Detected* date. |

<!-- page 654 -->

## Clients Monitor

The *Clients Monitor* displays detailed information about connected clients and the health of individual WiFi connections .

**To view the Clients Monitor:**

**1.** Go to *AP Manager > Managed FortiAPs*. **2.** Select a managed device. Alternatively, you can select a device in a group, see FortiAP groups on page 647. **3.** In the toolbar, click *More > Diagnostics and Tools*, or right-click and select *Diagnostics and Tools*. **4.** In The *Diagnostics and Tools* pane, click the *Clients* tab. **5.** (Optional) In the toolbar, enter a search term in the *Search* field to locate a specific device. **6.** (Optional) In the toolbar, click *Column Settings* to add and remove columns, or reset to default. The following columns are available:

| **IP** | The IP address assigned to the wireless client. |
|---|---|
| **SSID** | The SSID that the client connected to. |
| **FortiAP** | The serial number of the FortiAP unit that the client connected to. |
| **Device** | The type of device that the client is using. |
| **Channel** | The wireless radio channel that is used. |
| **Bandwidth TX/RX** | Client received and transmitted bandwidth, in Kbps. |
| **Signal Strength/Noise** | The signal-to-noise ratio in dBs calculated from signal strength and noise level. |
| **Signal Strength** | The relative signal strength of the AP. |
| **Association Time** | How long the client has been connected to this access point. |
| **Authentication** | The type of authentication used. |
| **Bandwidth RX** | Client received bandwidth, in Kbps. |
| **Bandwidth TX** | Client transmitted bandwidth, in Kbps. |
| **Device OS** | The OS version on the FortiAP. |
| **Host Information** | The host name of the WiFi client, if available. |
| **Idle Time** | The amount of time that the client has been idle. |
| **Manufacturer** | The manufacturer of the client device. |
| **Rate** | The connection rate between the WiFi client and the AP. |

<!-- page 655 -->

## Health Monitor

The *Health Monitor* is a collection of widgets that provide an overview of the AP status, clients counts, and wireless interference.

**To view the Health Monitor:**

**1.** Go to *AP Manager > Managed FortiAPs*. **2.** Select a managed device. Alternatively, you can select a device in a group, see FortiAP groups on page 647. **3.** In the toolbar, click *More > View Health Monitor*. **4.** (Optional) Click and drag a widget title to reposition the widget in the monitor. **5.** (Optional) Click the *Refresh* button to refresh the widget data.

<!-- page 656 -->

**6.** (Optional) Click the column heading in a table to sort the data in ascending or descending order. The following widgets are displayed:

| **Widget** | **Description** |
|---|---|
| **AP Status** | Displays a bar graph of: • *Uptime > 24 hours*: The number of APs that have been up for over 24 hours. • *Rebooted within 24 hours*: the number of APs that have been rebooted within the past 24 hours. • *Down/Missing*: Down or missing APs. Select a specific column to view a table of the APs represented in that column, along with other relevant information, such as the APs' IP address, and the time of its last reboot. Select the name of a column in the legend to add or remove it from the graph. This widget is only available when the *All FortiAPs* group is selected in the tree menu. |
| **Client Count Over Time** | A graph of the number of connected clients over the specified time period: 1 hour, 1 day, or 30 days. This widget is only available when the *All FortiAPs* group is selected in the tree menu. |
| **Top Client Count Per-AP (2.4 GHz or 5** **GHz Band)** | Lists the number of clients in the 2.4GHz and 5GHz band for each FortiAP. Also includes columns for the channel and bandwidth of the AP. |
| **Top Wireless Interference (2.4 GHz or** **5 GHz Band)** | Lists the number of interfering APs in the 2.4GHz and 5GHz band for each FortiAP. Also includes columns for the channel and the number of MAC Errors for each AP. |
| **Login Failures Information** | Lists the time of a log in failure, the SSID involved, the Host Name/MAC, and the User Name. |

## Replacing APs

FortiAP devices can be replaced from the *AP Manager > Device & Groups* pane.

**To replace a FortiAP device:**

**1.** Go to *AP Manager > Managed FortiAPs*. **2.** Select a managed FortiGate. **3.** Right-click on a FortiAP device in the table and click *Deauthorize*.

<!-- page 657 -->

**4.** When the device's status is *Unauthorized*, right-click on the same FortiAP device and click *Replace*.

**5.** Enter the new FortiAP serial number, and click *OK*.

After the FortiAP has been replaced successfully, refresh the page and the new FortiAP is displayed. **6.** Authorize the FortiAP device, then connect the FortiAP to the FortiGate. **7.** Power on the FortiAP device. After a few minutes, the FortiAP is displayed as *Online*.

You can view the replacement serial number in the *Replacement Serial Number* column in the Managed FortiSwitches table.

## Preview the JSON API or CLI script for FortiAP configurations

You can preview and copy the JSON API requests or CLI script changes for Managed FortiAPs and FortiAP configurations.

<!-- page 658 -->

**To preview the JSON request or CLI script when editing a FortiAP configuration:**

**1.** At the bottom of the editor window, click *Preview*. **2.** In the *Preview* page, you can view the JSON API request or requests.

- Click *Show modified changes only* to toggle between viewing the full JSON API request or modified changes only.

- Click *Copy to clipboard* to copy the JSON API request to your clipboard. **3.** Click the *CLI Script*tab to view the CLI script.

- Click *Copy to clipboard* to copy the CLI script to your clipboard.
