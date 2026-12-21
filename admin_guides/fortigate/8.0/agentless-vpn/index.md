---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Agentless VPN"
title: "Agentless VPN"
pages: [3788, 3790]
---

# Agentless VPN

<!-- page 3788 -->

A Virtual Private Network (VPN) allows remote users to securely access private networks over the Internet, protecting data from unauthorized access. Employees working remotely can use a VPN to connect securely to their office network. VPNs also enable secure interconnectivity between multiple office locations.

Agentless VPN uses the Transport Layer Security (TLS) protocol (commonly referred to by its predecessor’s name, SSL, as in "SSL VPN") to establish a secure connection through a web browser, eliminating the need for a dedicated VPN client. Operating at the application layer of the OSI model, it provides clientless access to specific network resources without additional software installation.

Users authenticate to FortiGate's Agentless VPN web portal, which provides access to network services and resources, including HTTP/HTTPS, Telnet, FTP, SMB/CIFS, VNC, RDP, and SSH. When a user starts a connection to a server from the web portal, FortiOS proxies the communication with the server. All communication between the FortiGate and the user continues over HTTPS, regardless of the service being accessed.

Agentless VPN security restricts and validates HTTP messages sent from clients to FortiGate. With advanced checks and binary code verification, FortiGate automatically detects and blocks certain HTTP methods that could be exploited for unauthorized access attempts. By implementing this proactive defense, FortiGate enhances the security of its Agentless VPN feature, ensuring a safer environment for users.

Agentless VPN can be used when you require:

- A clientless solution in which all remote services are accessed through a web portal

- Tight control over the contents of the web portal

- Limited services to be provided to the remote users

Considerations to use Agentless VPN:

- Multiple applications and protocols are not supported.

- VNC and RDP access might have limitations, such as unsupported shortcut keys.

- In some configurations, RDP can consume a significant amount of memory and CPU resources.

- Firewall performance might decrease as remote usage increases.

- Highly customized web pages might render incorrectly.

Alternative remote-access solutions in FortiOS are IPsec VPN on page 3144 and Zero Trust Network Access on page 1848.

To overcome the limitations of Agentless VPN, consider using IPsec VPN, which requires the FortiClient VPN agent to be installed on the remote endpoint. The FortiClient VPN client is available in both free and paid tiers, offering enhanced security and performance. For supported operating systems, refer to the FortiClient Technical Specifications.

For the highest VPN throughput and reliability, configure a dial-up IPsec VPN, which provides superior performance compared to SSL-based VPN solutions. See FortiClient as dialup client on page 3380.

<!-- page 3789 -->

By default, the *VPN > Agentless VPN* and *VPN > Agentless VPN Settings* menus are hidden from the GUI and the CLI. To enable Agentless VPN, enter:

```
config system global
    set sslvpn-web-mode enable
end
```

To enable Agentless VPN feature visibility in the CLI, enter:

```
config system settings
    set gui-sslvpn enable
end
```

To enable Agentless VPN feature visibility in the GUI, go to *System > Feature Visibility*, enable *Agentless VPN*, and click *Apply*. When `sslvpn-web-mode` is disabled, an error message appears when users access the Agentless VPN web portal by navigating to the listening IP address, domain, or port.

A user must have valid username and password credentials to log in to an Agentless VPN web portal. Other multi-factor authentication components may also be configured and required, such as FortiTokens.

After logging in, the Agentless VPN web portal page appears:

An Agentless VPN web portal includes the following features:

- The session information is displayed in the right corner of the top banner. This includes the elapsed time since logging in and the volume of inbound and outbound HTTP and HTTPS traffic.

- The *Launch FortiClient* button appears if FortiClient is installed. Click the button to open the *FortiClient* *Remote Access* tab. FortiClient does not automatically create a VPN connection based on the web-mode connection information.

- The *Bookmarks* widget includes links to network resources (administrator-defined bookmarks), and users can create their own bookmarks.

- The *Quick Connection* dropdown menu enables a connection to network resources without using or creating a bookmark.

The following topics provide information about Agentless VPN in FortiOS:

- Agentless VPN portal configurations on page 3790

- Quick Connection tool on page 3792

- Agentless VPN bookmarks on page 3793

<!-- page 3790 -->

- Agentless VPN for remote users on page 3796

- Customizing the RDP display size on page 3800

- Showing the Agentless VPN web portal login page in the browser's language on page 3805

- Agentless VPN protocols on page 3811

- Agentless VPN security best practices on page 3812

- Agentless VPN authentication on page 3819

- Disable the clipboard for Agentless VPN RDP connections on page 3912

- Post-Quantum Cryptography for Agentless VPN on page 3917

- Agentless VPN troubleshooting on page 3921

## Sections

- [Agentless VPN portal configurations](agentless-vpn-portal-configurations.md) (p. 3790)
- [Quick Connection tool](quick-connection-tool.md) (p. 3792)
- [Agentless VPN bookmarks](agentless-vpn-bookmarks.md) (p. 3793)
- [Agentless VPN for remote users](agentless-vpn-for-remote-users.md) (p. 3796)
- [Customizing the RDP display size](customizing-the-rdp-display-size.md) (p. 3800)
- [Showing the Agentless VPN web portal login page in the browser's language](showing-the-agentless-vpn-web-portal-login-page-in-the-browser-s-language.md) (p. 3805)
- [Agentless VPN custom landing page](agentless-vpn-custom-landing-page.md) (p. 3806)
- [Agentless VPN protocols](agentless-vpn-protocols.md) (p. 3811)
- [Agentless VPN security best practices](agentless-vpn-security-best-practices.md) (p. 3812)
- [Agentless VPN authentication](agentless-vpn-authentication.md) (p. 3819)
- [Disable the clipboard for Agentless VPN RDP connections](disable-the-clipboard-for-agentless-vpn-rdp-connections.md) (p. 3912)
- [Post-Quantum Cryptography for Agentless VPN](post-quantum-cryptography-for-agentless-vpn.md) (p. 3917)
- [Agentless VPN troubleshooting](agentless-vpn-troubleshooting.md) (p. 3921)
