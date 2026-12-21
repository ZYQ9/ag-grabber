---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Access point configuration"
title: "Access point configuration"
pages: [241, 242]
---

# Access point configuration

<!-- page 241 -->

This section describes how to configure access points for your wireless network.

By default, FortiAPs have a feature called Auto Channel Selection (ACS) that automatically scans the RF spectrum (2.4 GHz, 5 GHz, or 6 GHz) to choose the least congested channel upon startup/bootup. It reduces interference by avoiding overlapping channels, optimizing performance without manual configuration. The system may periodically re-evaluate using DARRP to maintain optimal network conditions if enabled on the AP profile settings (see Understanding Distributed Automatic Radio Resource Provisioning on page 176).

After ACS runs, FortiAP units discover WiFi controllers. The administrator of the WiFi controller authorizes the FortiAP units that the controller can manage.

In most cases, FortiAP units can find WiFi controllers through the wired Ethernet without any special configuration. Review the Network topology of managed APs on page 242 section to make sure that your method of connecting the FortiAP unit to the WiFi controller is valid. Then, you are ready to follow the procedures in Discovery and authorization of APs on page 244.

If your FortiAP units are unable to find the WiFi controller, refer to Advanced WiFi controller discovery on page 264 for detailed information about the FortiAP unit controller discovery methods and how you can configure them.

<!-- page 242 -->

## Sections

- [Network topology of managed APs](network-topology-of-managed-aps.md) (p. 242)
- [Discovery and authorization of APs](discovery-and-authorization-of-aps.md) (p. 244)
- [Register a FortiAP to FortiCloud](register-a-fortiap-to-forticloud.md) (p. 250)
- [FortiAP CLI access](fortiap-cli-access.md) (p. 251)
- [FortiAP Configuration mode](fortiap-configuration-mode.md) (p. 252)
- [FortiAP unit firmware upgrade](fortiap-unit-firmware-upgrade.md) (p. 256)
- [Advanced WiFi controller discovery](advanced-wifi-controller-discovery.md) (p. 264)
- [Wireless client load balancing for high-density deployments](wireless-client-load-balancing-for-high-density-deployments.md) (p. 270)
- [FortiAP groups](fortiap-groups.md) (p. 271)
- [LAN port options](lan-port-options.md) (p. 272)
- [LAN port aggregation and redundancy](lan-port-aggregation-and-redundancy.md) (p. 281)
- [CAPWAP](capwap.md) (p. 283)
- [LED options](led-options.md) (p. 291)
- [Configure Energy Efficient Ethernet](configure-energy-efficient-ethernet.md) (p. 292)
- [Configure FortiAP MIMO values](configure-fortiap-mimo-values.md) (p. 292)
- [Configure Fortinet external antenna parameters](configure-fortinet-external-antenna-parameters.md) (p. 293)
- [Configure third-party antennas](configure-third-party-antennas.md) (p. 295)
- [Configure FortiAP USB port status](configure-fortiap-usb-port-status.md) (p. 297)
- [Configure 802.3af PoE output on FAP-23JK](configure-802-3af-poe-output-on-fap-23jk.md) (p. 299)
