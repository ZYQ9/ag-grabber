---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "Extender Manager"
title: "Managed extenders"
pages: [1153, 1156]
---

# Managed extenders

<!-- page 1153 -->

Use the *Managed Extenders* pane to configure modems, associate data plans with a device, and authorize devices.

To view managed FortiExtender devices, go to *Extender Manager > Managed Extenders*.

LTE modems built into FortiGate 3G4G models will appear as managed devices in the tree menu. For example, *FortiGate-xxx-3G4G*. To view the modem's RSSI score and connection details, select the device and click *View Details*.

The following information is displayed:

| **Name** | The name of the FortiGate device that is managing the FortiExtender. |
|---|---|
| **Serial Number** | The serial number of the FortiExtender. |
| **Model** | The FortiExtender model. |
| **FortiExtender Template** | The FortiExtender template name. |
| **Management Status** | The FortiExtender management status, either *Authorized* or *Deauthorized*. |
| **RSSI** | The Received Signal Strength Indicator status, either *Excellent*, *Good*, or *Poor*. |
| **RSRP** | The Reference Signal Received Power status, either *Excellent*, *Good*, or *Poor*. |
| **RSRQ** | The Reference Signal Received Quality status, either *Excellent*, *Good*, or *Poor*. |
| **SINR** | The Signal-to-Interference-plus-Noise Ratio status, either *Excellent*, *Good*, or *Poor*. |
| **Network** | The FortiExtender network status and carrier name. |
| **Data Usage** | The current data usage. |
| **ENSI IMEI** | The FortiExtender electronic serial number (ESN) and international mobile equipment identity (IMEI). |
| **Phone Number** | The FortiExtender phone number. |
| **IMSI** | The FortiExtender international mobile subscriber identity (IMSI) number. |
| **ICCID** | The FortiExtender integrated circuit card identity (ICCID) number. |
| **Temperature** | The temperature information of FortiExtender. If temperature value is not available the value in the column will be empty. |
| **Version** | The FortiExtender firmware version. |
| **IP** | The FortiExtender IP address. |

<!-- page 1154 -->

The right-click menu and toolbar options include:

| **Refresh** | Select a FortiExtender in the list, right-click, and select *Refresh* in the menu to refresh the information displayed. |
|---|---|
| **Edit** | Select a FortiExtender in the list, right-click, and select *Edit* in the menu to edit the FortiExtender modem settings, PPP authentication, general, GSM/LTE, and CDMA settings. |
| **View Details** | Select a FortiExtender in the list, right-click, and select *View Details* in the menu to view the system status, modem status, and data usage. |
| **Upgrade** | Select a FortiExtender in the list, right-click, and select *Upgrade* in the menu to upgrade the FortiExtender firmware. |
| **Authorize** | Select a FortiExtender in the list, right-click, and select *Authorize* in the menu to authorize the unit for management. |
| **Deauthorize** | Select a FortiExtender in the list, right-click, and select *Deauthorize* in the menu to deauthorize the unit for management. |
| **Restart** | Select a FortiExtender in the list, right-click, and select *Restart* in the menu to restart the unit. |
| **Export to Excel** | Click to export the configuration as an Excel file. |
| **Export to CSV** | Click to export the configuration as a CSV file. |

To install the configurations on a device, click *Install Wizard*.

<!-- page 1155 -->

## Managing FortiExtender devices

You can use the Extender Manager to create new model devices, authorize devices, assign templates, and upgrade a device.

**To create a new model device:**

**1.** Go to *Extender Manager > Managed Extenders*. **2.** In the toolbar, click *Create New*. The *Create New Model FortiExtender* dialog is displayed. **3.** Configure the model device.

| **FortiGate** | Click the dropdown and select a device from the list. |
|---|---|
| **Serial Number** | Enter the serial number for the FortiExtender. |
| **Name** | Enter the device name. |
| **Mode** | Select *LAN Extension* or *WAN Extension*. |
| **FortiExtender Profile** | Click the dropdown and select a template from the list. |

**4.** Click *OK*.

**Adding model devices using a wildcard SN**

FortiExtender model devices can be added using wildcard serial numbers. The wildcard SN format is: *PREFIX***********

- *PREFIX*: The first 6 digits of the device's serial number. The prefix must be valid.

- ************: The wildcard characters.

**Enforcing firmware versions**

Firmware version enforcement can be configured using a firmware template with the *On Board* type schedule. See Creating firmware templates on page 395.

**To edit a FortiExtender:**

**1.** Go to *Extender Manager > Managed Extenders*. **2.** In the *Managed Extenders* pane do one of the following:

- Double-click a device to open it.

- In the toolbar, click *Edit*.

- Right-click a device, and select *Edit* from the menu. The *Edit FortiExtender* dialog is displayed. **3.** Edit the device settings as required, and click OK.

<!-- page 1156 -->

**To authorize a device:**

**1.** Go to *Extender Manager > Managed Extenders*. **2.** In the tree menu, click *Managed FortiGate*, and select a device in the list. **3.** In the *Managed Extender* pane, select a device, and do one of the following.

- In the toolbar, click *Authorize*.

- Right-click the device, and select *Authorize* from the menu. **4.** Click *OK*.

**To deauthorize a device:**

**1.** Go to *Extender Manager > Managed Extenders*. **2.** In the tree menu, click *Managed FortiGate*, and select a device in the list. **3.** In the Managed Extender pane, select a device, and do one of the following.

- In the toolbar, click *Deauthorize*.

- Right-click the device, and select *Deauthorize* from the menu. **4.** Click *OK*.

**To restart a device:**

**1.** Go to *Extender Manager > Managed Extenders*. **2.** In the tree menu, click *Managed FortiGate*, and select a device in the list. **3.** In the *Managed Extender* pane, select a device, and do one of the following.

- In the toolbar, click *Restart*.

- Right-click the device, and select *Restart* from the menu. The *Execute Extender Action* dialog is displayed. **4.** Click *OK*.

**To upgrade a device:**

**1.** Go to *Extender Manager > Managed Extenders*. **2.** In the tree menu, click *Managed FortiGate*, and select a device from the list. **3.** In the *Managed Extender* pane, select a device and do one of the following.

- In the toolbar, click *Upgrade*.

- Right-click the device, and select *Upgrade* from the menu. The *Upgrade Firmware* dialog is displayed. **4.** Select the firmware and click *Upgrade Now*. The status bar is displayed. **5.** Click *Close*.
