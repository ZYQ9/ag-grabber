---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "Fabric View"
title: "Security Fabric Topology"
pages: [851, 855]
---

# Security Fabric Topology

<!-- page 851 -->

You can see the Security Fabric topology in the FortiManager GUI, in the *Fabric View* menu. You can choose the Physical Topology or Logical Topology views. In both topology views, you can hover over device icons and use filtering and sorting options to see more information about devices and your organization's network. Go to *Fabric View* and select the Fabric group to see the whole topology for that Fabric group.

### Upstream

The *Upstream* dropdown in the Physical and Logical Topology views allows you to receive destination data from the following options in the drop-down menu: *Internet*, *Owner*, *IP Address*, and *Country/Region*. These options are available in the Physical Topology and the Logical Topology view, when you select Device Traffic in the menu in the top right corner.

When you set the upstream to *Owner*, the destination hosts are simplified to a donut chart. This chart shows the percentage division between Internal hosts (with private IP addresses) and Internet hosts. To see which color represents each host, hover over either color. To zoom in on the total number of hosts, click on the donut graph.

### Switch stacking

FortiAP and FortiSwitch links are enhanced in the Security Fabric’s Logical and Topological views to show Link Aggregation Groups for the Inter-switch Link (ISL-LAG). This makes it easier to identify which links are physical links and which links are ISL-LAG. To quickly understand connectivity when you look at multiple link connections, ISL-LAG is identified with a thicker single line. To identify ISL-LAG groups with more than two links, you can also look at the port endpoint circles as references.

<!-- page 852 -->

## Physical Topology

The physical topology view shows the devices in the Security Fabric and the devices they are connected to. You can also select whether or not to view access layer devices in this topology. To see the physical topology, in FortiManager GUI, select *Fabric View > Physical Topology*.

From the dropdown list beside the search bar, select one of the following views:

- *Device Traffic*: organize devices by traffic.

- *Device Count*: organize devices by the number of devices connected to it.

- *Device Operating System*: organize devices by operating system.

- *Device Hardware Vendor*: organize devices by hardware vendor.

- *Risk*: only include devices that have endpoints with medium, high, or critical risk values of the specified type: All, Compromised Host, Vulnerability, or Threat Score.

- *No Devices*: do not show endpoints.

The physical topology view displays your network as a chart of interconnected devices. These devices are grouped based on the upstream device they are connected to. You can click a device in the topology to view additional information.

The following fields are displayed in when viewing device information:

- *FortiGate*: hostname, serial number, model, version, and management IP.

- *FortiAnalyzer*: hostname, version, IP address, and model.

- *FortiSwitch*: label, serial number, and version.

- *Device*: name, IP address, hostname, MAC, interfaces, online interfaces, hardware type, hardware vendor, OS, and user.

<!-- page 853 -->

Security Fabric Rating recommendations are also shown in the topology, beside the icon of the device the recommendations apply to. Click the icon to view the rating report.

## Logical Topology

The Logical Topology view is similar to the Physical Topology view, but it shows the network interfaces, logical or physical, that are used to connect devices in the Security Fabric.

To see the Logical Topology, in FortiManager GUI, select *Fabric View > Logical Topology*.

The Logical Topology view displays your network as a chart of network connection endpoints. These devices are grouped based on the upstream device interface they are connected to.

<!-- page 854 -->

You can hover over the icon for each device to see information, such as serial number, hostname, and firmware version. You can also see each FortiGate interface that has upstream and downstream devices connected to it.

Security Fabric Rating recommendations are also shown in the topology, beside the icon of the device the recommendations apply to.

## Filter Topology Views

You can use filters to narrow down the data on the topology views to find specific information.

**To filter the topology views by device or vulnerability:**

In the dropdown menu to the right of the *Search* field, select one of the following:

- Device Traffic

- Device Count

- Device Operating System

- Device Hardware Vendor

- Risk

- No Devices

**To filter the topology views by metrics:**

To sort the topology by metrics, in the *Metrics* dropdown menu, select one of the following:

<!-- page 855 -->

- Bytes (Sent/Received)

- Packets (Sent/Received)

- Bandwidth

- Sessions

## Search Topology Views

The search bar, located above the Physical and Logical Topology views, can help you easily find what you're looking for in the network topology and quickly resolve security issues. The search highlights devices that match your search criteria, and grays out devices that don't match.

- For *FortiGate* you can search for device information including IP address, model, serial number, and version.

- For *FortiAnalyzer* you can search for device information including IP address, version, and model.

- For *FortiSwitch* you can search by serial number.

- For *Other Devices*, you can search by IP address, hostname, and MAC address.
