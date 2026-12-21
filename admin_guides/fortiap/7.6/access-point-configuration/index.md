---
product: "FortiAP"
version: "7.6.8"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/2eef3613-d7cf-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-7.6.8-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/7.6.8/fortiwifi-and-fortiap-configuration-guide"
chapter: "Access point configuration"
title: "Access point configuration"
pages: [223, 224]
---

# Access point configuration

<!-- page 223 -->

This section describes how to configure access points for your wireless network.

By default, FortiAPs have a feature called Auto Channel Selection (ACS) that automatically scans the RF spectrum (2.4 GHz, 5 GHz, or 6 GHz) to choose the least congested channel upon startup/bootup. It reduces interference by avoiding overlapping channels, optimizing performance without manual configuration. The system may periodically re-evaluate using DARRP to maintain optimal network conditions if enabled on the AP profile settings (see Understanding Distributed Radio Resource Provisioning on page 164).

After ACS runs, FortiAP units discover WiFi controllers. The administrator of the WiFi controller authorizes the FortiAP units that the controller can manage.

In most cases, FortiAP units can find WiFi controllers through the wired Ethernet without any special configuration. Review the Network topology of managed APs on page 224 section to make sure that your method of connecting the FortiAP unit to the WiFi controller is valid. Then, you are ready to follow the procedures in Discovery and authorization of APs on page 226.

If your FortiAP units are unable to find the WiFi controller, refer to Advanced WiFi controller discovery on page 243 for detailed information about the FortiAP unit controller discovery methods and how you can configure them.

<!-- page 224 -->

## Sections

- [Network topology of managed APs](network-topology-of-managed-aps.md) (p. 224)
- [Discovery and authorization of APs](discovery-and-authorization-of-aps.md) (p. 226)
- [Register a FortiAP to FortiCloud](register-a-fortiap-to-forticloud.md) (p. 232)
- [FortiAP CLI access](fortiap-cli-access.md) (p. 233)
- [FortiAP Configuration mode](fortiap-configuration-mode.md) (p. 234)
- [FortiAP unit firmware upgrade](fortiap-unit-firmware-upgrade.md) (p. 237)
- [Advanced WiFi controller discovery](advanced-wifi-controller-discovery.md) (p. 243)
- [Wireless client load balancing for high-density deployments](wireless-client-load-balancing-for-high-density-deployments.md) (p. 250)
- [FortiAP groups](fortiap-groups.md) (p. 251)
- [LAN port options](lan-port-options.md) (p. 252)
- [LAN port aggregation and redundancy](lan-port-aggregation-and-redundancy.md) (p. 261)
- [CAPWAP](capwap.md) (p. 263)
- [LED options](led-options.md) (p. 269)
- [Configure Energy Efficient Ethernet](configure-energy-efficient-ethernet.md) (p. 270)
- [Configure FortiAP MIMO values](configure-fortiap-mimo-values.md) (p. 270)
- [Configure Fortinet external antenna parameters for specific FortiAPs](configure-fortinet-external-antenna-parameters-for-specific-fortiaps.md) (p. 272)
- [Configure third-party antennas in select FortiAP models](configure-third-party-antennas-in-select-fortiap-models.md) (p. 273)
- [Configure FortiAP USB port status](configure-fortiap-usb-port-status.md) (p. 276)
