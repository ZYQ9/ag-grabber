---
product: "FortiAP"
version: "7.6.8"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/2eef3613-d7cf-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-7.6.8-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/7.6.8/fortiwifi-and-fortiap-configuration-guide"
chapter: "Getting started with FortiAP management"
title: "Setting up a mesh connection between FortiAP units"
pages: [27, 32]
---

# Setting up a mesh connection between FortiAP units

<!-- page 27 -->

The access points of a WiFi network are usually connected to the WiFi controller through Ethernet wiring. A wireless mesh eliminates the need for Ethernet wiring by connecting WiFi access points to the controller by radio. For more information about wireless mesh configurations, see Wireless mesh configuration on page 278.

To set up a WiFi mesh connection, a minimum of three devices are required:

**1.** A FortiGate as the AP Controller (AC) **2.** A FortiAP as the Mesh Root AP (MRAP) **3.** A FortiAP as a Mesh Leaf AP (MLAP).

<!-- page 28 -->

### Configuring the AC

These instructions assume that the Mesh Root AP (MRAP) is already being managed by the AC (see Configuring the FortiGate interface to manage FortiAP units on page 19 and Discovering, authorizing, and deauthorizing FortiAP units on page 20).

<!-- page 29 -->

**To configure the AC:**

**1.** Go to *WiFi and Switch Controller > SSIDs* and create a mesh SSID.

**2.** Go to *WiFi and Switch Controller > Managed FortiAPs*, edit the MRAP, and assign the mesh SSID to the MRAP, and wait for a connection.

<!-- page 30 -->

### Configuring the MLAP

The Mesh Leaf AP (MLAP) can be configured to use the mesh link as its Main uplink or a Backup link for Ethernet connections.

**To configure the MLAP:**

**1.** Go to the GUI interface of the FortiAP by entering the FortiAP IP in your web browser. **Note:** You can find the FortiAP IP address in *Managed WiFi & Switch Controller > Managed FortiAPs*.

<!-- page 31 -->

**2.** Under *Local configuration*, locate the *Connectivity* section.

**3.** Set *Uplink* to *Mesh* or *Ethernet with mesh backup support*. **4.** In *Mesh AP SSID*, enter the SSID name used for the mesh. **5.** In *Mesh AP Password*, enter the Mesh AP password. **6.** Optionally, select *Ethernet Bridge* (see Main uplink on page 31). This option is not available if *Uplink* is set to *Ethernet with mesh backup support*.

Once the MLAP has joined the AC, it can be managed in the same way as a wired AP.

A mesh SSID can also be assigned to an MLAP for other downstream MLAPs, creating a multi-hop WiFi mesh network. The maximum hop count has a default value of 4, and can be configured in the FAP console with the following commands:

```
cfg -a MESH_MAX_HOPS=n
cfg -c
```

### Main uplink

When a mesh link is set as the main uplink of the MLAP, the Ethernet port on the MLAP can be set up as a bridge to the mesh link. This allows downstream wired devices to use the mesh link to connect to the network.

To enable a mesh Ethernet bridge, select *Ethernet Bridge* in the FortiAP *Connectivity* section in the GUI, or use the following console commands:

```
cfg -a MESH_ETH_BRIDGE=1
cfg -c
```

### Backup link for Ethernet connections

When a mesh link is set to be the backup link for an Ethernet connection, the mesh link will not be established unless the Ethernet connection goes offline. When a mesh link is in this mode, the Ethernet port cannot be used as a bridge to the mesh link.

<!-- page 32 -->
