---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Hotspot 2.0 ANQP configuration"
title: "Configure connection capability"
pages: [323, 324]
---

# Configure connection capability

<!-- page 323 -->

```
config wireless-controller hotspot20 h2qp-conn-capability
```

| `edit <name>` | Connection capability name. |
|---|---|
| `set icmp-port {option}` | Set ICMP port service status. |
| `set ftp-port {option}` | Set FTP port service status. |
| `set ssh-port {option}` | Set SSH port service status. |
| `set http-port {option}` | Set HTTP port service status. |
| `set tls-port {option}` | Set TLS VPN (HTTPS) port service status. |
| `set pptp-vpn-port {option}` | Set Point to Point Tunneling Protocol (PPTP) VPN port service status. |
| `set voip-tcp-port {option}` | Set VoIP TCP port service status. |
| `set voip-udp-port {option}` | Set VoIP UDP port service status. |
| `set ikev2-port {option}` | Set IKEv2 port service for IPsec VPN status. |
| `set ikev2-xx-port {option}` | Set UDP port 4500 (which may be used by IKEv2 for IPsec VPN) service status. |
| `set esp-port {option}` | Set ESP port service (used by IPsec VPNs) status. |

<!-- page 324 -->
