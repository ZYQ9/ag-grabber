---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "Device Manager"
title: "FortiGate chassis devices"
pages: [413, 419]
---

# FortiGate chassis devices

<!-- page 413 -->

Select FortiManager systems can work with the Shelf Manager to manage FortiGate 5050, 5060, 5140, and 5140B chassis. The Shelf Manager runs on the Shelf Management Mezzanine hardware platform included with the FortiGate 5050, 5060, 5140, and 5140B chassis. You can install up to five FortiGate 5000 series blades in the five slots of the FortiGate 5050 ATCA chassis and up to 14 FortiGate 5000 series blades in the 14 slots of the FortiGate 5140 ATCA chassis. For more information on FortiGate 5000 series including Chassis and Shelf manager, see the Fortinet Document Library.

You need to enable chassis management before you can work with the Shelf Manager through the FortiManager system.

**To enable chassis management:**

**1.** Go to *System Settings > Advanced > Advanced Settings*. See Miscellaneous Settings on page 1248 for more information. **2.** Under *Advanced Settings*, select *Chassis Management*. **3.** Set the *Chassis Update Interval*, from 4 to 1440 minutes. **4.** Click *Apply*.

**To add a chassis:**

**1.** Go to *Device Manager > Device & Groups*, **2.** Right-click in the tree menu and select *Chassis > Add*. The *Create Chassis* window opens. **3.** Complete the following fields, then click *OK*:

| **Name** | Type a unique name for the chassis. |
|---|---|

<!-- page 414 -->

| **Description** | Optionally, type any comments or notes about this chassis. |
|---|---|
| **Chassis Type** | Select the chassis type: Chassis 5050, 5060, 5140 or 5140B. |
| **IP Address** | Type the IP address of the Shelf Manager running on the chassis. |
| **Authentication Type** | Select Anonymous, MD5, or Password from the dropdown list. |
| **Admin User** | Type the administrator user name. |
| **Password** | Type the administrator password. |
| **Chassis Slot Assignment** | You cannot assign FortiGate-5000 series blades to the slot until after the chassis has been added. |

**To edit a chassis and assign FortiGate 5000 series blade to the slots:**

**1.** Go to *Device Manager > Device & Groups*. **2.** Right-click the chassis, and select *Edit*. **3.** Modify the fields, except *Chassis Type*. **4.** For *Chassis Slot Assignment*, from the dropdown list of a slot, select a FortiGate 5000 series blade to assign it to the slot. You can select a FortiGate, FortiCarrier, or FortiSwitch unit.

You can only assign FortiSwitch units to slot 1 and 2.

**5.** Click *OK*.

## Viewing chassis dashboard

You can select a chassis from the chassis list in the content pane, and view the status of the FortiGate blades in the slots, power entry module (PEM), fan tray (FortiGate-5140 only), Shelf Manager, and shelf alarm panel (SAP).

### Viewing the status of the FortiGate blades

In the *Device Manager* tab, select the Blades under the chassis whose blade information you would like to view.

The following is displayed:

| **Refresh** | Select to update the current page. If there are no entries, Refresh is not displayed. |
|---|---|
| **Slot #** | The slot number in the chassis. • The FortiGate 5050 chassis contains five slots numbered 1 to 5. • The FortiGate 5060 chassis contains six slots numbered 1 to 6. • The FortiGate 5140 and 5140B chassis contains fourteen slots numbered 1 to 14. |
| **Extension Card** | If there is an extension card installed in the blade, this column displays an arrow you can select to expand the display. The expanded display shows details about the extension card as well as the blade. |
| **Slot Info** | Indicates whether the slot contains a node card (for example, a FortiGate 5001SX blade) or a switch card (for example, a FortiSwitch 5003 blade) or is empty. |
| **State** | Indicates whether the card in the slot is installed or running, or if the slot is empty. |
| **Temperature Sensors** | Indicates if the temperature sensors for the blade in each slot are detecting a temperature within an acceptable range. • *OK*: All monitored temperatures are within acceptable ranges. • *Critical*: A monitored temperature is too high (usually about 75°C or higher) or too low (below 10°C). |
| **Current Sensors** | Indicates if the current sensors for the blade in each slot are detecting a current within an acceptable range. • *OK*: All monitored currents are within acceptable ranges. • *Critical*: A monitored current is too high or too low. |
| **Voltage Sensors** | Indicates if the voltage sensors for the blade in each slot are detecting a voltage within an acceptable range. • *OK*: All monitored voltages are within acceptable ranges. • *Critical*: A monitored voltage is too high or too low. |
| **Power Allocated** | Indicates the amount of power allocated to each blade in the slot. |
| **Action** | Select *Activate* to turn the state of a blade from *Installed* into *Running*. Select *Deactivate* to turn the state of a blade from *Running* into *Installed*. |
| **Edit** | Select to view the detailed information on the voltage and temperature of a slot, including sensors, status, and state. You can also edit some voltage and temperature values. |
| **Update** | Select to update the slot. |

<!-- page 415 -->

**To edit voltage and temperature values:**

**1.** Go to *[chassis name] > Blades* and, in the content pane, select the *Edit* icon of a slot. The detailed information on the voltage and temperature of the slot including sensors, status, and state is displayed. **2.** Select the *Edit* icon of a voltage or temperature sensor. **3.** For a voltage sensor, you can modify the *Upper Non-critical, Upper Critical, Lower Non-critical*, and *Lower* *Critical* values. **4.** For a temperature sensor, you can modify the *Upper Non-critical* and *Upper Critical* values. **5.** Select *OK*.

<!-- page 416 -->

### Viewing the status of the power entry modules

You can view the status of the PEMs by going to *[chassis name] > PEM*. The FortiGate 5140 chassis displays more PEM information than the FortiGate 5050.

The following is displayed:

| **Refresh** | Select to update the current page. |
|---|---|
| **PEM** | The order numbers of the PEM in the chassis. |
| **Presence** | Indicates whether the PEM is present or absent. |
| **Temperature** | The temperature of the PEM. |
| **Temperature State** | Indicates whether the temperature of the PEM is in the acceptable range. • *OK*: The temperature is within acceptable range. |
| **Threshold** | PEM temperature thresholds. |
| **Feed -48V** | Number of PEM fuses. There are four pairs per PEM. |
| **Status** | PEM fuse status: present or absent. |
| **Power Feed** | The power feed for each pair of fuses. |
| **Maximum External Current** | Maximum external current for each pair of fuses. |
| **Maximum Internal Current** | Maximum internal current for each pair of fuses. |
| **Minimum Voltage** | Minimum voltage for each pair of fuses. |
| **Power Available** | Available power for each pair of fuses. |
| **Power Allocated** | Power allocated to each pair of fuses. |
| **Used By** | The slot that uses the power. |

### Viewing fan tray status (FG-5140 and FG-5140B chassis only)

Go to *[chassis name] > Fan Tray* to view the chassis fan tray status.

The following is displayed:

| **Refresh** | Select to update the current page. |
|---|---|
| **Thresholds** | Displays the fan tray thresholds. |
| **Fan Tray** | The order numbers of the fan trays in the chassis. |
| **Model** | The fan tray model. |
| **24V Bus** | Status of the 24V Bus: present or absent. |
| **-48V Bus A** | Status of the -48V Bus A: present or absent. |
| **-48V Bus B** | Status of the -48V Bus B: present or absent. |
| **Power Allocated** | Power allocated to each fan tray. |
| **Fans** | Fans in each fan tray. |
| **Status** | The fan status. • *OK*: It is working normally. |
| **Speed** | The fan speed. |

<!-- page 417 -->

### Viewing shelf manager status

Go to *[chassis name] > Shelf Manager* to view the shelf manager status.

The following is displayed:

| **Refresh** | Select to update the current page. |
|---|---|
| **Shelf Manager** | The order numbers of the shelf managers in the chassis. |
| **Model** | The shelf manager model. |
| **State** | The operation status of the shelf manager. |
| **Temperature** | The temperature of the shelf manager. |
| **-48V Bus A** | Status of the -48V Bus A: present or absent. |
| **-48V Bus B** | Status of the -48V Bus B: present or absent. |
| **Power Allocated** | Power allocated to each shelf manager. |
| **Voltage Sensors** | Lists the voltage sensors for the shelf manager. |
| **State** | Indicates if the voltage sensors for the shelf manager are detecting a voltage within an acceptable range. • *OK*: All monitored voltages are within acceptable ranges. • *Below lower critical*: A monitored voltage is too low. |
| **Voltage** | Voltage value for a voltage sensor. |
| **Edit** | Select to modify the thresholds of a voltage sensor. |

### Viewing shelf alarm panel (SAP) status

You can view the shelf alarm panel (SAP) status for a chassis. The shelf alarm panel helps you monitor the temperature and state of various sensors in the chassis.

Go to *[chassis name] > SAP* to view the chassis SAP status.

The following is displayed:

| **Presence** | Indicates if the SAP is present or absent. |
|---|---|

<!-- page 418 -->

| **Telco Alarm** | Telco form-c relay connections for minor, major and critical power faults provided by the external dry relay Telco alarm interface (48VDC). |
|---|---|
| **Air Filter** | Indicates if the air filter is present or absent. |
| **Model** | The SAP model. |
| **State** | The operation status of the shelf manager. |
| **Power Allocated** | Power allocated to the SAP. |
| **Temperature Sensors** | The temperature sensors of the SAP |
| **Temperature** | The temperature of the SAP read by each sensor. |
| **State** | Indicates if the temperature sensors for the SAP are detecting a temperature below the set threshold. |
| **Edit** | Select to modify the thresholds of a temperature sensor. |

<!-- page 419 -->
