---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Wireless network configuration"
title: "Wireless network configuration"
pages: [34, 35]
---

# Wireless network configuration

<!-- page 34 -->

When working with a FortiGate WiFi controller, you can configure your wireless network before you install any access points. If you are working with a standalone FortiWiFi unit, the access point hardware is already present but the configuration is quite similar. Both are covered in this section.

The FortiGate WiFi controller configuration is composed of three types of object: the SSID, the AP Profile and the physical Access Point.

- An **SSID** (service set identifier) defines a virtual wireless network interface, including security settings. One SSID is sufficient for a wireless network, regardless how many physical access points are provided. However, you may want to create multiple SSIDs to provide different services or privileges to different groups of users. Each SSID has separate firewall policies and authentication. Each radio in an access point can support up to eight SSIDs. A more common use of the term SSID is for the identifier that clients must use to connect to the wireless network. Each SSID (wireless interface) that you configure will have an SSID field for this identifier. In Managed Access Point configurations, you choose wireless networks by SSID values. In firewall policies, you choose wireless interfaces by their SSID name.

- An **AP Profile** defines the radio settings, such as band (802.11n for example) and channel selection. The AP Profile identifies the SSIDs to which it applies. Managed APs can use automatic profile settings or the settings of the AP profiles that you create.

- **Managed Access Points** represent local wireless APs on FortiWiFi units and FortiAP units that the FortiGate unit has discovered. There is one managed access point definition for each AP device. An access point definition can use automatic AP profile settings or select a FortiAP Profile. When automatic profile settings are used, the managed AP definition also selects the SSIDs to be carried on the AP.

<!-- page 35 -->

**Conceptual view of FortiGate WiFi controller configuration**

## Sections

- [SSIDs on FortiWiFi units](ssids-on-fortiwifi-units.md) (p. 35)
- [Reserved VLAN IDs](reserved-vlan-ids.md) (p. 36)
- [Wireless network configuration tasks](wireless-network-configuration-tasks.md) (p. 36)
- [Setting your geographic location](setting-your-geographic-location.md) (p. 37)
- [Configuring the network interface for the AP unit](configuring-the-network-interface-for-the-ap-unit.md) (p. 38)
- [Creating a FortiAP profile](creating-a-fortiap-profile.md) (p. 41)
- [Defining a wireless network interface (SSID)](defining-a-wireless-network-interface-ssid.md) (p. 51)
- [Increasing the number of supported VAPs per radio](increasing-the-number-of-supported-vaps-per-radio.md) (p. 64)
- [Configuring security](configuring-security.md) (p. 66)
- [Defining SSID groups](defining-ssid-groups.md) (p. 128)
- [Configuring dynamic user VLAN assignment](configuring-dynamic-user-vlan-assignment.md) (p. 128)
- [Configuring wireless NAC support](configuring-wireless-nac-support.md) (p. 137)
- [Configuring user authentication](configuring-user-authentication.md) (p. 143)
- [Configuring firewall policies for the SSID](configuring-firewall-policies-for-the-ssid.md) (p. 169)
- [Configuring the built-in access point on a FortiWiFi unit](configuring-the-built-in-access-point-on-a-fortiwifi-unit.md) (p. 171)
- [Enforcing UTM policies on a local bridge SSID](enforcing-utm-policies-on-a-local-bridge-ssid.md) (p. 171)
- [Configuring a Syslog profile](configuring-a-syslog-profile.md) (p. 172)
- [Understanding Distributed Automatic Radio Resource Provisioning](understanding-distributed-automatic-radio-resource-provisioning.md) (p. 176)
- [Translating WiFi QoS WMM marking to DSCP values](translating-wifi-qos-wmm-marking-to-dscp-values.md) (p. 187)
- [Configuring Layer 2 and Layer 3 roaming](configuring-layer-2-and-layer-3-roaming.md) (p. 189)
- [Advanced Wireless Features](advanced-wireless-features.md) (p. 206)
- [Configuring Agile Multiband Operation](configuring-agile-multiband-operation.md) (p. 227)
- [Configuring Wi-Fi 7 Multi-Link Operation](configuring-wi-fi-7-multi-link-operation.md) (p. 232)
- [Configuring EST and SCEP servers for CA requests](configuring-est-and-scep-servers-for-ca-requests.md) (p. 236)
