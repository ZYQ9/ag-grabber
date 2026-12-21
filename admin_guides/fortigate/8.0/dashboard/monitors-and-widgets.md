---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Dashboard"
title: "Monitors and widgets"
pages: [198, 206]
---

# Monitors and widgets

<!-- page 198 -->

FortiGate supports both FortiView and non-FortiView monitors and widgets.

FortiView monitors and widgets are driven by traffic information captured from logs and real-time data. See FortiView monitors and widgets on page 198.

Non-FortiView monitors and widgets capture information on various state tables, such as the routes in the routing table, devices in the device inventory, DHCP leases in the DHCP lease table, connected VPNs, clients logged into the wireless network, and much more. These monitors are useful when troubleshooting the current state of the FortiGate and when identifying whether certain objects are in the state table. See:

- Security Fabric widgets and monitors on page 200

- Network widgets and monitors on page 200

- System widgets and monitors on page 201

- Resource Usage widgets on page 201

- Security widgets and monitors on page 202

- User & Authentication widgets and monitors on page 202

- WiFi widgets and monitors on page 202

- WAN Opt. & Cache widgets and monitors on page 203

See also Widgets in VDOM mode on page 203.

## FortiView monitors and widgets

FortiView is the FortiOS log view tool and comprehensive monitoring system for your network. FortiView integrates real-time and historical data into a single view on your FortiGate. It can log and monitor network

<!-- page 199 -->

threats, keep track of administration activities, and more.

Use FortiView monitors and widgets to investigate traffic activity such as user uploads and downloads, or videos watched on YouTube. You can view the traffic on the whole network by user group or by individual. FortiView displays the information in both text and visual format, giving you an overall picture of your network traffic activity so that you can quickly decide on actionable items.

FortiView is integrated with many UTM functions. For example, you can quarantine an IP address directly in FortiView or create custom devices and addresses from a FortiView entry.

The logging range and depth will depend on the FortiGate model.

See Dashboard on page 147.

The following FortiView resources are available as widgets and monitors:

| **Resource** | **Widget** | **Monitor** |
|---|---|---|
| FortiView AI application | Yes | Yes |
| FortiView AI Use Cases | Yes | Yes |
| FortiView Application Bandwidth | Yes | No |
| FortiView Applications | Yes | Yes |
| FortiView Cloud Applications | Yes | Yes |
| FortiView Countries/Regions | Yes | Yes |
| FortiView Destination Firewall Objects | Yes | Yes |
| FortiView Destination Interfaces | Yes | Yes |
| FortiView Destination Owner | Yes | Yes |
| FortiView Destinations | Yes | Yes |
| FortiView Interface Pairs | Yes | Yes |
| FortiView Internal Hubs | No | Yes |
| FortiView Policies | Yes | Yes |
| FortiView Proxy Applications | Yes | Yes |
| FortiView Proxy Destinations | Yes | Yes |
| FortiView Proxy Policies | Yes | Yes |
| FortiView Proxy Sessions | Yes | Yes |
| FortiView Proxy Sources | Yes | Yes |
| FortiView Proxy Web Sites | Yes | Yes |
| FortiView SD-WAN Application Performance For an example, see Application performance monitoring analytics on page 230. | Yes | Yes |
| **Resource** | **Widget** | **Monitor** |
| FortiView Search Phrases | Yes | Yes |
| FortiView Servers | Yes | Yes |
| FortiView Sessions | Yes | Yes |
| FortiView Source Firewall Objects | Yes | Yes |
| FortiView Source Interfaces | Yes | Yes |
| FortiView Sources | Yes | Yes |
| FortiView Sources - WAN | Yes | Yes |
| FortiView Traffic Shaping | Yes | Yes |
| FortiView VPN | Yes | Yes |
| FortiView Web Categories | Yes | Yes |
| FortiView Web Sites | Yes | Yes |
| FortiView ZTNA Servers | Yes | Yes |

<!-- page 200 -->

## Security Fabric widgets and monitors

The following Security Fabric resources are available as widgets and monitors:

| **Resource** | **Widget** | **Monitor** |
|---|---|---|
| Fabric Connector | Yes | No |
| FortiGate Cloud | Yes | No |
| FortiTelemetry | Yes | Yes |
| Security Fabric Status | No | Yes |

## Network widgets and monitors

The following Network resources are available as widgets and monitors:

| **Resource** | **Widget** | **Monitor** |
|---|---|---|
| DHCP | Yes | Yes |
| DNS | Yes | No |
| Interface Bandwidth | Yes | No |
| IP Pool Utilization | Yes | Yes |
| **Resource** | **Widget** | **Monitor** |
| IPsec | Yes | Yes |
| Routing | Yes | Yes |
| SD-WAN | Yes | Yes |
| Top IP Pools by Assigned IPs | Yes | Yes |

<!-- page 201 -->

## System widgets and monitors

The following FortiGate System resources are available as widgets and monitors:

| **Widget** | **Widget** | **Monitor** |
|---|---|---|
| Administrators | Yes | No |
| Botnet Activity | Yes | No |
| Cluster Status | Yes | Yes |
| HA Status | Yes | No |
| License Status | Yes | No |
| System Information | Yes | No |
| Top System Events | Yes | Yes |
| Virtual Machine | Yes | No |

## Resource Usage widgets

The following Resource information is only available as widgets:

| **Resource** | **Widget** | **Monitor** |
|---|---|---|
| CPU Usage | Yes | No |
| Disk Usage | Yes | No |
| Log Rate | Yes | No |
| Logs Sent | Yes | No |
| Memory Usage | Yes | No |
| Session Rate | Yes | No |
| Sessions | Yes | No |

<!-- page 202 -->

## Security widgets and monitors

The following Security resources are available as widgets and monitors:

| **Resource** | **Widget** | **Monitor** |
|---|---|---|
| Advanced Threat Protection Statistics | Yes | Yes |
| Assets - Vulnerabilities | Yes | Yes |
| Compromised Hosts | Yes | Yes |
| FortiSandbox Files | Yes | Yes |
| Quarantine | Yes | Yes |
| Top Endpoint Vulnerabilities | Yes | Yes |
| Top Failed Authentication | Yes | Yes |
| Top Threats | Yes | Yes |
| Top Threats - WAN | Yes | Yes |

## User & Authentication widgets and monitors

The following User & Authentication resources are available as widgets and monitors:

| **Widget** | **Widget** | **Monitor** |
|---|---|---|
| Assets | Yes | Yes |
| Assets - FortiClient | Yes | Yes |
| Firewall Users | Yes | Yes |
| FortiGuard Quota | Yes | Yes |
| FortiSwitch 802.1X Clients | Yes | Yes |
| Identities | Yes | Yes |
| Matched Devices | Yes | Yes |
| Top Admin Logins | Yes | Yes |
| Top Cloud Users | Yes | Yes |

## WiFi widgets and monitors

The following WiFi resources are available as widgets and monitors:

<!-- page 203 -->

| **Resource** | **Widget** | **Monitor** |
|---|---|---|
| Channel Utilization | Yes | Yes |
| Clients by FortiAP | Yes | Yes |
| FortiAP Status | Yes | Yes |
| Historical Clients | Yes | Yes |
| Interfering SSIDs | Yes | Yes |
| Login Failures | Yes | Yes |
| Rogue APs | Yes | Yes |
| Signal Strength | Yes | Yes |
| Top WiFi Clients | Yes | Yes |

## WAN Opt. & Cache widgets and monitors

The following WAN Optimization and Cache resources are available as widgets and monitors:

| **Resource** | **Widget** | **Monitor** |
|---|---|---|
| Cache Monitor | Yes | Yes |
| Peer Monitor | Yes | Yes |
| WAN Opt. Monitor | Yes | No |

## Widgets in VDOM mode

Dashboards are created per VDOM when VDOM mode is enabled. For information about VDOM mode, see Virtual Domains on page 4307.

Some dashboards and widgets are not available in Multi-VDOM mode.

The following table lists the available widgets in VDOM mode:

| **Category** | **Widgets** |
|---|---|
| **FortiView** | • FortiView AI Applications • FortiView AI Use Cases • FortiView Application Bandwidth • FortiView Applications • FortiView Cloud Applications • FortiView Countries/Regions |
| **Category** | **Widgets** |
|  | • FortiView Destination Firewall Objects • FortiView Destination Interfaces • FortiView Destination Owner • FortiView Destinations • FortiView Interface Pairs • FortiView Policies • FortiView Proxy Applications • FortiView Proxy Destinations • FortiView Proxy Policies • FortiView Proxy Sessions • FortiView Proxy Sources • FortiView Proxy Web Sites • FortiView SD-WAN Application Performance • FortiView Search Phrases • FortiView Servers • FortiView Sessions • FortiView Source Firewall Objects • FortiView Source Interfaces • FortiView Sources • FortiView Sources - WAN • FortiView Traffic Shaping • FortiView VPN • FortiView Web Categories • FortiView Web Sites • FortiView ZTNA Servers |
| **Security Fabric** | • Fabric Connector • FortiGate Cloud • FortiTelemetry • Security Fabric Status |
| **Network** | • DHCP • DNS • Interface Bandwidth • IP Pool Utilization • IPsec • Routing • SD-WAN • Top IP Pools by Assigned IPs The *Interface Bandwidth* widget can monitor a maximum of 25 interfaces. |

> The *Interface Bandwidth* widget can monitor a maximum of 25 interfaces.

<!-- page 204 -->

<!-- page 205 -->

| **Category** | **Widgets** |
|---|---|
| **System** | • Administrators • Botnet Activity • Cluster Status • HA Status • License Status • System Information • Top System Events • Virtual Machine |
| **Resource Usage** | • CPU Usage • Disk Usage • Log Rate • Logs Sent • Memory Usage • Session Rate • Sessions |
| **Security** | • Advanced Threat Protection Statistics • Assets - Vulnerabilities • Compromised Hosts • FortiSandbox Files • Quarantine • Top Endpoint Vulnerabilities • Top Failed Authentication • Top Threats • Top Threats - WAN |
| **User &** **Authentication** | • Assets • Assets - FortiClient • Firewall Users • FortiGuard Quota • FortiSwitch 802.1X Clients • Identities • Matched Devices • Top Admin Logins • Top Cloud Users |
| **WiFi** | • Channel Utilization • Clients By FortiAP • FortiAP Status • Historical Clients • Interfering SSIDs • Login Failures |
| **Category** | **Widgets** |
|  | • Rogue APs • Signal Strength • Top WiFi Clients |
| **WAN Opt. & Cache** | • Cache Monitor • Peer Monitor • WAN Opt. Monitor |

<!-- page 206 -->
