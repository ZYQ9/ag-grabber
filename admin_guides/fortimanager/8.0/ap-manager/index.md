---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "AP Manager"
title: "AP Manager"
pages: [730, 731]
---

# AP Manager

<!-- page 730 -->

The *AP Manager* pane allows you to manage FortiAP access points that are controlled by FortiGate devices and are managed by FortiManager. FortiAP devices must be added to a FortiGate and cannot be directly added to FortiManager as a standalone device.

You can use *AP Manager* for the following modes of management:

| **Central management of** **managed access points** | When central management is enabled, you can view, create, edit, and import profiles. These profiles share a common database and can be applied to any device, regardless of which FortiGate controller it is connected to. Central management mode is recommended when you need to create common profiles to share between different FortiAP devices, for example in environments where you have many AP devices and managing the settings for each device individually is not practical. Configuration of AP settings is completed in the AP Manager. When an install occurs, only necessary configurations (configurations that are directly referenced in a profile assigned to the AP) are installed to the managing FortiGate. |
|---|---|
| **Per-device management of** **managed access points** | When per-device management is enabled, you can change settings for each managed access point. All FortiAP devices and WiFi profiles are managed at the device level with no shared objects. Per-device management mode is recommended when you want to manage each FortiAP configuration individually. Configuration of AP settings is completed in the AP Manager. When an install occurs, all configurations for the AP are synchronized to the managing FortiGate. |

For more information on wireless configuration scenarios and settings, see the FortiWiFi and FortiAP Configuration Guide.

The *AP Manager* tree menu contains the following items:

| **Managed FortiAPs** **on page 731** | Displays unauthorized and authorized FortiAP devices. You can view, authorize, and edit authorized FortiAP devices. |
|---|---|
| **WiFi Maps on page** **751** | View the locations of FortiAP devices on Google Maps. You can create a floor map, add an image of a floor map, and place the FortiAP devices on the map. |
| **SSIDs** | View and create SSIDs. SSIDs are profiles that can be applied to multiple controllers. (Central management only) |
| **Operational** **Profiles** | View and create operational profiles including FortiAP profiles, QoS profiles, FortiAP configuration profiles, and ARRP profiles. (Central management only) |
| **Connectivity** **Profiles** | View and create connectivity profiles including MPSK profiles, Bonjour profiles, and Bluetooth profiles. (Central management only) |
| **Protection Profiles** | View and create protection profiles including WIDS profiles and L3 firewall profiles. (Central management only) |
| **WiFi Settings** | View and configure WiFi settings. (Central management only) |

<!-- page 731 -->

## Sections

- [Managed FortiAPs](managed-fortiaps.md) (p. 731)
- [Device summary](device-summary.md) (p. 741)
- [WiFi Maps](wifi-maps.md) (p. 751)
- [WiFi profiles and settings for central management](wifi-profiles-and-settings-for-central-management.md) (p. 755)
- [WiFi profiles and settings for per-device management](wifi-profiles-and-settings-for-per-device-management.md) (p. 801)
