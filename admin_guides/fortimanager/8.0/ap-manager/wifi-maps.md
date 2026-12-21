---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "AP Manager"
title: "WiFi Maps"
pages: [751, 755]
---

# WiFi Maps

<!-- page 751 -->

The *WiFi Map* pane in AP Manager displays the global and local locations of your FortiAP devices.

There are two types of maps in *WiFi Maps*:

- **Google Map**: Shows all of the FortiGate devices on an interactive world map. See Google map on page 751.

- **Floor Map**: Allows you to create a customized map of your building, add an image of the floor layout, and place FortiAP devices on the map. See Floor map on page 753

## Google map

Google Map shows all of the FortiGate devices on an interactive world map. Each FortiGate is designated by a map pin in its geographic location on the map. The number of APs connected to the FortiGate is listed in the pin.

<!-- page 752 -->

**To view the Google Map:**

**1.** Go to *AP Manager > WiFi Maps > Google Maps*. **2.** Click a pin on the map to view a list of the APs connected to that FortiGate. The AP information pane is displayed at the right side of the map. **3.** (Optional) In the toolbar, click *Connection Down APs Only*. **4.** View the AP on a Google Map.

| **Google Map** | After selecting a FortiGate in the map, the following information is displayed for its FortiAPs. AP status information is obtained from JSON response and from AP monitoring data obtained from FortiGate. **Name** The name of the FortiAP. **FortiAP SN** The serial number of the FortiAP. Click the serial number to open the *Edit Managed* *AP* pane. See Editing FortiAP devices on page 736. **Last Seen** The last time the FortiAP reported online. Last Seen reporting is based on the WTP management status received from FortiGate. If FortiGate has a *N/A* status for this AP, FortiManager also displays *N/A*. Clicking *Refresh* on the *AP Manager > Managed* *FortiAPs* page will update the information instantly. |
|---|---|

| **Name** | The name of the FortiAP. |
|---|---|
| **FortiAP SN** | The serial number of the FortiAP. Click the serial number to open the *Edit Managed* *AP* pane. See Editing FortiAP devices on page 736. |
| **Last Seen** | The last time the FortiAP reported online. Last Seen reporting is based on the WTP management status received from FortiGate. If FortiGate has a *N/A* status for this AP, FortiManager also displays *N/A*. Clicking *Refresh* on the *AP Manager > Managed* *FortiAPs* page will update the information instantly. |

<!-- page 753 -->

> **IP Address** The IP address of the FortiAP. **Clients** Displays the number of connected clients. Click on the number of clients to open the *View WiFi* *Clients* pane. See Connected clients on page 745. **Usage (RX/TX)** The bytes received (bytes_rx) and transmitted (bytes_tx) by the FortiAP, displayed in KB/MB. Usage information is obtained through the FortiGate. Reporting is updated on a default time interval of 600 seconds for fields excluding *IP Address*. This interval can be changed using the following command in the FortiManager CLI: `diagnose rtm profile update check-interval fap`.

| **IP Address** | The IP address of the FortiAP. |
|---|---|
| **Clients** | Displays the number of connected clients. Click on the number of clients to open the *View WiFi* *Clients* pane. See Connected clients on page 745. |
| **Usage (RX/TX)** | The bytes received (bytes_rx) and transmitted (bytes_tx) by the FortiAP, displayed in KB/MB. Usage information is obtained through the FortiGate. |

> Reporting is updated on a default time interval of 600 seconds for fields excluding *IP Address*. This interval can be changed using the following command in the FortiManager CLI: `diagnose rtm profile update check-interval fap`.

| **Show on Floor Map** | Click the menu icon next to the AP *Name*, and click *Show on Floor Map*, to view AP's physical location. See Floor map on page 753. |
|---|---|

## Floor map

Floor Map allows you to create a customized map of your building, add an image of the floor layout, and place FortiAP devices on the map.

**To create a Floor Map:**

**1.** Go to *AP Manager > WiFi Maps > Floor Map* **2.** In the banner, click *Create New*. The *Add Floor Map* dialog is displayed. **3.** From the *Location* dropdown, select a location or specify a new one, and click *Next*. **4.** Specify the *Building Name* and *Address*, and then click *Next*.

<!-- page 754 -->

**5.** Specify the floor details:

- **Floor Description**: Enter a description of the floor. This is displayed as the name of the floor map.

- **Floor Index**: Enter a numeric value. Floors are sorted from highest to lowest based on the Floor Index.

- **Contact**: Enter a contact name for the floor.

- **Phone Number**: Enter a phone number for this location.

- **Floor Map** - Upload a file by dragging and dropping onto the field, or click *Browse* to select an image of your floor map.

Floor map images can be uploaded in the following file types: PNG, JPG, GIF and BMP.

**6.** Click *Finish*. The map is added to *AP Manager > Map View > Floor Map*.

**To position FortiAP devices on the floor map:**

**1.** Click *Floor Map > [Map Name] > [Floor Map name]*. **2.** In the toolbar, click *Edit Mode* to list the FortiAP devices in the *Positioning APs* pane. **3.** Drag and drop the FortiAP devices from the *Positioning APs* pane to the image of the floor map. **4.** In the toolbar click, *Save*. **5.** Click *Save and Return*. The FortiAP devices are added to the floor map.

**To view the properties of a FortiAP device:**

**1.** Click *Floor Map > [Floor Map name]*. **2.** Click the image of the floor map. **3.** Hover over the FortiAP device to view the following details:

- FortiAP Serial Number

- IP Address

- Number of Clients connected

- Usage

- Base MAC Address

- State

- Rogue APs

**To remove FortiAP devices from the floor map:**

**1.** Click *Floor Map > [Floor Map name]*. **2.** Click the image of the floor map. **3.** Click *Edit Mode* . **4.** Right-click the FortiAP device and select *Remove from Floor Map*. **5.** Click *Save and Return*. The FortiAP device is now removed from the Floor Map and added to the *Positioning APs* pane.

<!-- page 755 -->
