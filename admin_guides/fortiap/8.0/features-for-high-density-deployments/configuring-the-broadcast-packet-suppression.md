---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Features for high-density deployments"
title: "Configuring the broadcast packet suppression"
pages: [349, 351]
---

# Configuring the broadcast packet suppression

<!-- page 349 -->

You can use broadcast packet suppression to reduce the traffic on your WiFi networks. In addition, some broadcast packets are unnecessary or even potentially detrimental to the network and should be suppressed. To configure broadcast suppression for each virtual access point, enter the following commands:

```
config wireless-controller vap
   edit <name>
      set broadcast-suppression {dhcp-up | dhcp-down | dhcp-starvation | arp-known | arp-unknown |
           arp-reply | arp-poison | arp-proxy | netbios-ns | netbios-ds | ipv6 | all-other-mc | all-
           other-bc}
   end
```

<!-- page 350 -->
| **Broadcast suppression** **options** | **Description** |
|---|---|
| `dhcp-up` | Suppress DHCP discovery and request packets broadcast by WiFi clients. Forward DHCP packets to the Ethernet uplink only. Prevent malicious WiFi clients from acting as DHCP servers. Default setting. |
| `dhcp-down` | Suppress DHCP packets broadcast by the Ethernet downlink to WiFi clients. Prevent malicious WiFi clients from acting as DHCP servers. |
| `dhcp-starvation` | Suppress DHCP starvation attacks from malicious WiFi clients. Prevent malicious WiFi clients from depleting the DHCP address pool. |
| `arp-known` | Suppress ARP request packets broadcast to known WiFi clients. Instead, forward ARP packets as unicast packets to the known clients. Default setting. |
| `arp-unknown` | Suppress ARP request packets broadcast to unknown WiFi clients. |
| `arp-reply` | Suppress ARP reply packets broadcast by WiFi clients. Instead, forward the ARP packets as unicast packets to the clients with target MAC addresses. |
| `arp-poison` | Suppress ARP poison attacks from malicious WiFi clients. Prevent malicious WiFi clients from spoofing ARP packets. |
| `arp-proxy` | Suppress ARP request packets broadcast by the Ethernet downlink to known WiFi clients. Instead, send ARP reply packets to the Ethernet uplink, as a proxy for WiFi clients. The `arp-known` option must be set for `arp-proxy` to work. |
| `netbios-ns` | Suppress NetBIOS name services packets with UDP port 137. |
| `netbios-ds` | Suppress NetBIOS datagram services packets with UDP port 138. |
| `ipv6` | Suppress IPv6 broadcast packets. |
| `all-other-mc` | Suppress multicast packets not covered by any of the specific options. |
| `all-other-bc` | Suppress broadcast packets not covered by any of the specific options. |

The default configuration enables both the `dhcp-up` and `arp-known` options. The following example leaves the default settings in place and also configures a virtual access point to suppress:

unnecessary DHCP down link broadcast packets

- 

- broadcast ARP requests for unknown WiFi clients

- other broadcast packets not specifically identified

```
config wireless-controller vap
   edit <name>
      set broadcast-suppression dhcp-up arp-known dhcp-down arp-unknown all-other-bc
   end
```

<!-- page 351 -->
