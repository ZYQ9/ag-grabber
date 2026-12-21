---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Dashboard"
title: "WiFi dashboard"
pages: [193, 198]
---

# WiFi dashboard

<!-- page 193 -->

The *WiFi* dashboard provides an overview of your WiFi network's performance, including FortiAP status, channel utilization, WiFi clients and associated information, login failures, and signal strength.

To access the WiFi dashboard, go to *Dashboard > WiFi*.

The WiFi dashboard can be customized for your requirements. To learn more about using and modifying dashboards and widgets, see Dashboard on page 147.

This section describes the following monitors available for the WiFi Dashboard:

<!-- page 194 -->

- FortiAP Status monitor on page 194

- Clients by FortiAP monitor on page 195

## FortiAP Status monitor

The *FortiAP Status* monitor displays the status and the channel utilization of the radios of FortiAP devices connected to a FortiGate. It also provides access to tools to diagnose and analyze connected APs.

**To view the FortiAP Status monitor:**

**1.** Go to *Dashboard > WiFi*. **2.** Hover over the *FortiAP Status* widget, and click *Expand to Full Screen*. The *FortiAP Status* monitor opens.

**To view the Diagnostics and Tools menu:**

**1.** Right-click an *Access Point* in the table, and click *Diagnostics and Tools*. The *Diagnostics and Tools* dialog opens.

<!-- page 195 -->

**2.** To monitor and analyze the FortiAP device, click on the tabs in the *Diagnostics and Tools* dialog, such as *Clients*, *Spectrum Analysis*, *VLAN Probe*, and so on.

The *Diagnostics and Tools* dialog is similar to the device dialog from *WiFi & Switch Controller > Managed* *FortiAPs*. To learn more about the various tabs and their functions, see Spectrum analysis of FortiAP E models, VLAN probe report, and Standardize wireless health metrics.

## Clients by FortiAP monitor

The *Clients by FortiAP* monitor allows you to view detailed information about the health of individual WiFi connections in the network. It also provides access to tools to diagnose and analyze connected wireless devices.

**To view the Clients by FortiAP monitor:**

**1.** Go to *Dashboard > WiFi*. **2.** Hover over the *Clients by FortiAP* widget, and click *Expand to Full Screen*. The *Clients by FortiAP* monitor opens.

<!-- page 196 -->

**To view the summary page for a wireless client:**

**1.** Right-click a client in the table and select *Diagnostics and Tools*. The *Diagnostics and Tools - <device>* page is displayed.

**2.** (Optional) Click *Quarantine* to quarantine the client, **3.** (Optional) Click *Disassociate* to disassociate the client.

### Health status

The *Status* section displays the overall health for the wireless connection. The overall health of the connection is:

- Good if the value range for all three conditions are *Good*

- Fair or poor if one of the three conditions is *Fair* or *Poor* respectively.

| **Condition** | **Value Range** |
|---|---|
| **Signal Strength** | • *Good > -56dBm* • *-56dBm > Fair > -75dBm* • *Poor < -75dBm* |
| **Signal Strength/Noise** | • *Good > 39dBm* • *20dBm < Fair < 39dBm* • *Poor < 20dBm* |
| **Band** | • *Good = 5G band* • *Fair = 2.4G band* |

The summary page also has the following FortiView tabs:

<!-- page 197 -->

- *Performance*

- *Applications*

- *Destinations*

<!-- page 198 -->

- *Policies*

- *Logs*
