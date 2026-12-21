---
product: "FortiAP"
version: "7.6.8"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/2eef3613-d7cf-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-7.6.8-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/7.6.8/fortiwifi-and-fortiap-configuration-guide"
chapter: "Wireless network monitoring"
title: "Monitoring wireless clients"
pages: [362, 364]
---

# Monitoring wireless clients

<!-- page 362 -->

You can view detailed information about the health of individual WiFi connections from *WiFi and Switch* *Controller > WiFi Clients*. You can also Quarantine or Disassociate a wireless client from there.

<!-- page 363 -->

**To view connected clients on a FortiGate or FortiWiFi unit:**

**1.** Go to *WiFi and Switch Controller > WiFi Clients*. The following information is displayed by default on both the FortiGate and FortiWiFi units:

| **Column headers** | **Description** |
|---|---|
| **Association Time** | How long the client has been connected to this access point. |
| **Bandwidth Tx/Rx** | Client received and transmitted bandwidth, in Kbps. |
| **Channel** | WiFi radio channel in use. |
| **Device** | The name of the device. |
| **FortiAP** | The serial number of the FortiAP unit to which the client connected. |
| **IP** | The IP address assigned to the wireless client. |
| **MAC Address** | The MAC address of the device. **Note:** This column is available on the FortiGate only. |
| **Signal Strength** | The current signal strength and health. |
| **Signal Strength /** **Noise** | The signal-to-noise ratio in decibels calculated from signal strength and noise level. |
| **SSID** | The SSID that the client is connected to. |
| **User** | The user name associated with the device. |

You can hover over the columns and click the Settings icon to add more columns to the table.

You can also click each row and drill down for a summary about the applications, destinations, policies, and logs on each client. From the summary page, you can also choose to Quarantine or Disassociate the host.

**To quarantine the host:**

You can block a specific host for your network by quarantining it.

**1.** From the WiFi Clients page, double-click the client you want to quarantine. The client summary page loads. **2.** Click *Quarantine* to open the Quarantine Host dialog. **3.** Click *OK* to quarantine the selected wireless client, and close the dialog.

**To disassociate a host:**

You can remove a specific host from your network by disassociating it.

**1.** From the WiFi Clients page, double-click the client you want to disassociate. The client summary page loads. **2.** Click *Disassociate*. The Confirm dialog opens. **3.** Click *OK* to disassociate the selected wireless client, and close the dialog.

<!-- page 364 -->
