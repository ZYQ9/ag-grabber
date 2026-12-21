---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "IPsec VPN"
title: "General IPsec VPN configuration"
pages: [2698, 2784]
---

# General IPsec VPN configuration

<!-- page 2698 -->

The following sections provide instructions on general IPsec VPN configurations:

- Network topologies on page 2699

- Phase 1 configuration on page 2699

- Phase 2 configuration on page 2728

- Post-Quantum readiness on page 2733

- VPN security policies on page 2752

- Encryption algorithms on page 2755

- Blocking unwanted IKE negotiations and ESP packets with a local-in policy on page 2764

- Configurable UDP port for IKE on page 2765

- IPsec VPN IP address assignments on page 2769

- Renaming IPsec tunnels on page 2772

<!-- page 2699 -->

## Network topologies

The topology of your network will determine how remote peers and clients connect to the VPN and how VPN traffic is routed.

| **Topology** | **Description** |
|---|---|
| Site-to-Site | Standard one-to-one VPN between two FortiGates. See Site-to-site VPN on page 2784. |
| Hub and spoke/ADVPN | One central FortiGate (hub) has multiple VPNs to other remote FortiGates (spokes). In ADVPN, shortcuts can be created between spokes for direct communication. See ADVPN on page 3054. |
| FortiClient dialup | Typically remote FortiClient dialup clients use dynamic IP addresses through NAT devices. The FortiGate acts as a dialup server allowing dialup VPN connections from multiple sources. See FortiClient as dialup client on page 2865. |
| FortiGate dialup | Similar to site-to-site except one end is a dialup server and the other end is a dialup client. This facilitates scenarios in which the remote dialup end has a dynamic address, or does not have a public IP, possibly because it is behind NAT. See FortiGate as dialup client on page 2856. |
| Aggregate VPN | Natively support aggregating multiple VPN tunnels to increase performance and provide redundancy over multiple links. See Packet distribution and redundancy for aggregate IPsec tunnels on page 3024. |
| Redundant VPN | Options for supporting redundant and partially redundant IPsec VPNs, using route-based approaches. See Redundant hub and spoke VPN on page 3047. |
| L2TP over IPsec | Configure VPN for Microsoft Windows dialup clients using the built in L2TP software. Users do not have to install any Fortinet software. See L2TP over IPsec on page 2898. |
| GRE over IPsec | Legacy support for routers requiring point-to-point GRE over IPsec for tunneling. See GRE over IPsec on page 2816. |

## Phase 1 configuration

Phase 1 configuration primarily defines the parameters used in IKE (Internet Key Exchange) negotiation between the ends of the IPsec tunnel. The local end can be an endpoint client or a FortiGate interface that initiates the IKE negotiations. The remote end is the remote gateway that responds and exchanges messages with the initiator. Hence, they are sometimes referred to as the initiator and responder. The purpose of phase 1 is to secure a tunnel with one bi-directional IKE SA (security association) for negotiating IKE phase 2 parameters.

The `auto-negotiate` and `negotiation-timeout` commands control how the IKE negotiation is processed when there is no traffic, and the length of time that the FortiGate waits for negotiations to occur.

<!-- page 2700 -->

IPsec tunnels can be configured in the GUI using the *VPN Wizard*. Go to *VPN > VPN Wizard*. The wizard includes several templates (site-to-site, hub and spoke, remote access), but a custom tunnel can be configured with the following settings.

The IPsec phase 1 interface type cannot be changed after it is configured. This is due to the tunnel ID parameter (`tun_id`), which is used to match routes to IPsec tunnels to forward traffic. If the IPsec phase 1 interface type needs to be changed, a new interface must be configured.

| **Name** | Phase 1 definition name. The maximum length is 15 characters for an interface mode VPN and 35 characters for a policy-based VPN. For a policy-based VPN, the name normally reflects where the remote connection originates. For a route-based tunnel, the FortiGate also uses the name for the virtual IPsec interface that it creates automatically. |
|---|---|
| **Network** |  |

| **IP Version** | Protocol, either IPv4 or IPv6. Note: FortiClient 7.4.4 does not support IPv6. Use FortiClient 7.4.6 or later. |
|---|---|
| **Remote Gateway** | Category of the remote connection: • *Static IP Address*: the remote peer has a static IP address. • *Dialup User*: one or more FortiClient or FortiGate dialup clients with dynamic IP addresses will connect to the FortiGate. • *Dynamic DNS*: a remote peer that has a domain name and subscribes to a dynamic DNS service will connect to the FortiGate. |
| **IP Address** | The IP address of the remote peer. This option is only available when the *Remote Gateway* is *Static IP Address*. |
| **Dynamic DNS** | The domain name of the remote peer. This option is only available when the *Remote Gateway* is *Dynamic DNS*. |
| **Interface** | The interface through which remote peers or dialup clients connect to the FortiGate. This option is only available in NAT mode. By default, the local VPN gateway IP address is the IP address of the interface that was selected (*Primary IP* in the *Local Gateway* field). |
| **Local Gateway** | IP address for the local end of the VPN tunnel (*Primary IP* is used by default): • *Secondary IP*: secondary address of the interface selected in the *Interface* field. • *Specify*: manually enter an address. Interface mode cannot be configured in a transparent mode VDOM. |
| **Mode Config** | This option is only available when the *Remote Gateway* is *Dialup User*. Configure the client IP address range, subnet mask/prefix length, DNS server, and split tunnel capability to automate remote client addressing. |
| **NAT Traversal** | This option is only available when the *Remote Gateway* is *Static IP Address* or *Dynamic DNS*. ESP (encapsulating security payload), the protocol for encrypting data in the VPN session, uses IP protocol 50 by default. However, it does not use any port numbers so when traversing a NAT device, the packets cannot be demultiplexed. Enabling NAT traversal encapsulates the ESP packet inside a UDP packet, thereby adding a unique source port to the packet. This allows the NAT device to map the packets to the correct session. • *Enable*: a NAT device exists between the local FortiGate and the VPN peer or client. Outbound encrypted packets are wrapped inside a UDP IP header that contains a port number. The local FortiGate and the VPN peer or client must have the same NAT traversal setting (both selected or both cleared) to connect reliably. When in doubt, enable NAT traversal. • *Disable*: disable the NAT traversal setting. • *Forced*: the FortiGate will use a port value of zero when constructing the NAT discovery hash for the peer. This causes the peer to think it is behind a NAT device, and it will use UDP encapsulation for IPsec, even if no NAT is present. This approach maintains interoperability with any IPsec implementation that supports the NAT-T RFC. |
| **Keepalive** **Frequency** | Keepalive frequency setting. This option is only available when *NAT Traversal* is set to *Enable* or *Forced*. The NAT device between the VPN peers may remove the session when the VPN connection remains idle for too long. The value represents an interval in seconds where the connection will be maintained with periodic keepalive packets. The keepalive interval must be smaller than the session lifetime value used by the NAT device. The keepalive packet is a 138-byte ISAKMP exchange. |
| **Dead Peer** **Detection** | Reestablishes VPN tunnels on idle connections and cleans up dead IKE peers if required. This feature minimizes the traffic required to check if a VPN peer is available or unavailable (dead). The available options are: • *Disable*: disable dead peer detection (DPD). • *On Idle*: triggers DPD when IPsec is idle. • *On Demand*: Passively sends DPD to reduce load on the firewall. Only triggers DPD when IPsec outbound packets are sent, but no reply is received from the peer. When there is no traffic and the last DPD-ACK has been received, IKE will not send DPDs periodically. Notifications are received whenever a tunnel goes up or down, or to keep the tunnel connection open when no traffic is being generated inside the tunnel. For example, in scenarios where a dialup client or dynamic DNS peer connects from an IP address that changes periodically, traffic may be suspended while the IP address changes. When *Dead Peer Detection* is selected, optionally specify a retry count and a retry interval using `dpd-retrycount` and `dpd-retryinterval`. See Dead peer detection on page 2708. |
| **Forward Error** **Correction** | Enable on both ends of the tunnel to correct errors in data transmission by sending redundant data across the VPN. |
| **Device creation** | Advanced option. When enabled, a dynamic interface (network device) is created for each dialup tunnel. |
| **Aggregate** **member** | Advanced option. When enabled, the tunnel can be used as an aggregate member candidate. |

> **Authentication**

| **Method** | Either *Pre-shared Key* or *Signature*. |
|---|---|
| **Pre-shared Key** | The pre-shared key that the FortiGate will use to authenticate itself to the remote peer or dialup client during phase 1 negotiations. The same key must be defined at the remote peer or client. See Pre-shared key. |
| **Certificate Name** | The server certificate that the FortiGate will use to authenticate itself to the remote peer or dialup client during phase 1 negotiations. See Digital certificates. |
| **IKE Version** | Either *1* or *2*. See Choosing IKE version 1 and 2 on page 2709. Note: When using FortiClient for remote access, IKEv1 is not supported on FortiClient 7.4.4 and later. |
| **Mode** | This option is only available when IKEv1 is selected. The two available options are: • *Aggressive*: the phase 1 parameters are exchanged in a single message with unencrypted authentication information. • *Main (ID protection)*: the phase 1 parameters are exchanged in multiple rounds with encrypted authentication information. When the remote VPN peer has a dynamic IP address and is authenticated by a pre-shared key, you must select *Aggressive* mode if there is more than one dialup phase 1 configuration for the interface IP address. When the remote VPN peer has a dynamic IP address and is authenticated by a certificate, you must select *Aggressive* mode if there is more than one phase 1 configuration for the interface IP address and these phase 1 configurations use different proposals. |
| **Peer Options** | Options to authenticate VPN peers or clients depending on the *Remote* *Gateway* and *Authentication Method* settings. |
| **Any peer ID** | Accepts the local ID of any remote VPN peer or client. The FortiGate does not check identifiers (local IDs). *Mode* can be set to *Aggressive* or *Main*. This option can be used with digital certificate authentication, but for higher security, use *Peer certificate*. |
| **Specific peer ID** | This option is only available when *Aggressive Mode* is enabled. Enter the identifier that is used to authenticate the remote peer. The identifier must match the local ID configured by the remote peer’s administrator. If the remote peer is a FortiGate, the identifier is specified in the *Local ID* field of the *Phase 1 Proposal* settings. |
|  | If the remote peer is a FortiClient user, the identifier is specified in the *Local* *ID* field. In circumstances where multiple remote dialup VPN tunnels exist, each tunnel must have a peer ID set. |
| **Peer certificate** | Define the CA certificate used to authenticate the remote peer when the authentication mode is *Signature*. If the FortiGate will act as a VPN client, and you are using security certificates for authentication, set the *Local ID* to the distinguished name (DN) of the local server certificate that the FortiGate unit will use for authentication purposes. |
| **Peer ID from dialup** **group** | Authenticate multiple FortiGate or FortiClient dialup clients that use unique identifiers and unique pre-shared keys (or unique pre-shared keys only) through the same VPN tunnel. You must create a dialup user group for authentication purposes. Select the group from the list next to the *Peer ID from dialup group* option. You must set *Mode* to *Aggressive* when the dialup clients use unique identifiers and unique pre-shared keys. If the dialup clients use unique pre- shared keys only, you can set *Mode* to *Main* if there is only one dialup Phase 1 configuration for this interface IP address. |

| **Phase 1 Proposal** | The encryption and authentication algorithms used to generate keys for the IKE SA. There must be a minimum of one combination. The remote peer or client must be configured to use at least one of the proposals that you define. |
|---|---|

| **Encryption** | The following symmetric-key encryption algorithms are available: • *DES*: Digital Encryption Standard, a 64-bit block algorithm that uses a 56-bit key. Not Recommended. • *3DES*: triple-DES; plain text is encrypted three times by three keys. Not Recommended. • *AES128*: Advanced Encryption Standard, a 128-bit block algorithm that uses a 128-bit key. • *AES128GCM*: AES in Galois/Counter Mode, a 128-bit block algorithm that uses a 128-bit key. Only available for IKEv2. • *AES192*: a 128-bit block algorithm that uses a 192-bit key. • *AES256*: a 128-bit block algorithm that uses a 256-bit key. • *AES256GCM*: AES in Galois/Counter Mode, a 128-bit block algorithm that uses a 256-bit key. Only available for IKEv2. • *CHACHA20POLY1305*: a 128-bit block algorithm that uses a 128-bit key and a symmetric cipher. Only available for IKEv2. See also HMAC settings. *DES* and *3DES* are considered insecure by Fortinet's Security Rating Insights. If a security rating warning appears, disable the use of the Encryption algorithms. |
|---|---|

<!-- page 2701 -->

<!-- page 2702 -->

<!-- page 2703 -->

<!-- page 2704 -->

| **Authentication** | The following message digests that check the message authenticity during an encrypted session are available: • *MD5*: message digest 5. Not Recommended. • *SHA1*: secure hash algorithm 1; a 160-bit message digest. Not Recommended. • *SHA256*: a 256-bit message digest. • *SHA384*: a 384-bit message digest. • *SHA512*: a 512-bit message digest. In IKEv2, encryption algorithms include authentication, but a PRF (pseudo random function) is still required (*PRFSHA1*, *PRFSHA256*, *PRFSHA384*, *PRFSHA512*). See also HMAC settings. MD5 and SHA1 are considered insecure by Fortinet's Security Rating Insights. If a security rating warning appears, disable the use of the Authentication algorithms. |
|---|---|
| **Diffie-Hellman** **Groups** | Asymmetric key algorithms used for public key cryptography. Select one or more from groups 1, 2, 5, and 14 through 32. At least one of the *Diffie-Hellman Groups* (DH) settings on the remote peer or client must match one the selections on the FortiGate. Failure to match one or more DH groups will result in failed negotiations. DH groups 1, 2, 5, 14, 22-27 are considered insecure by Fortinet's Security Rating Insights. If a security rating warning appears, disable the use of these DH groups. By default, FortiGate uses DH group 20 and 21 when configuring a VPN from the GUI or CLI. |
| **Key Lifetime** | The time (in seconds) that must pass before the IKE encryption key expires. When the key expires, a new key is generated without interrupting service. The keylife can be from 120 to 172 800 seconds. |
| **Local ID** | Optional setting. This value must match the peer ID value given for the remote VPN peer’s *Peer Options*. • If the FortiGate will act as a VPN client and you are using peer IDs for authentication purposes, enter the identifier that the FortiGate will supply to the VPN server during the phase 1 exchange. • If the FortiGate will act as a VPN client and you are using security certificates for authentication, select the distinguished name (DN) of the local server certificate that the FortiGate will use for authentication purposes. |

| **XAUTH** | This option supports the authentication of dialup clients. It is only available for IKE version 1. • *Disable*: do not use XAuth. • *Client*: available only if the *Remote Gateway* is set to *Static IP Address* or *Dynamic DNS*. If the FortiGate is a dialup client, enter the user name and password for the FortiGate to authenticate itself to the remote XAuth server. • *PAP Server*, *CHAP Server*, *Auto Server*: available only if *Remote* *Gateway* is set to *Dialup User*. Dialup clients authenticate as members |
|---|---|
> of a dialup user group. A user group must be created first for the dialup clients that need access to the network behind the FortiGate. The FortiGate must be configured to forward authentication requests to an external RADIUS or LDAP authentication server. Select the server type based on the encryption method used between the FortiGate, the XAuth client, and the external authentication server. Then select the user group (*Inherit from policy* or *Choose*). See Using XAuth authentication on page 2713.
| **Username** | User name used for authentication. |
|---|---|
| **Password** | Password used for authentication. |

<!-- page 2705 -->

### Additional CLI configurations

The following phase 1 settings can be configured in the CLI:

| **VXLAN over IPsec** | Packets with a VXLAN header are encapsulated within IPsec tunnel mode. **To configure VXLAN over IPsec:** `config vpn ipsec phase1-interface/phase1` `edit ipsec` `set interface <name>` `set encapsulation vxlan/gre` `set encapsulation-address ike/ipv4/ipv6` `set encap-local-gw4 xxx.xxx.xxx.xxx` `set encap-remote-gw xxx.xxx.xxx.xxx` `next` `end` |
|---|---|
| **IPsec tunnel idle timer** | Define an idle timer for IPsec tunnels. When no traffic has passed through the tunnel for the configured `idle-timeout` value, the IPsec tunnel will be flushed. **To configure IPsec tunnel idle timeout:** `config vpn ipsec phase1-interface` `edit p1` `set idle-timeout [enable \| disable]` `set idle-timeoutinterval <integer> IPsec tunnel idle timeout` `in minutes (10 - 43200).` `next` `end` |
| **Monitor tunnel for failover** | Monitor a site-to-site tunnel to guarantee operational continuity if the primary tunnel fails. Configure the secondary phase 1 interface to monitor the primary interface. |
|  | **To configure the monitor:** `config vpn ipsec phase1-interface` `edit <secondary phase1-interface>` `set monitor <primary phase1-interface>` `next` `end` |
| **Passive mode** | Passive mode turns one side of the tunnel to be a responder only. It does not initiate VPN tunnels either by auto-negotiation, rekey, or traffic initiated behind the FortiGate. **To configure passive mode:** `config vpn ipsec phase1-interface` `edit <example>` `set rekey {enable \| disable}` `set passive-mode {enable \| disable}` `set passive-tunnel-interface {enable \| disable}` `next` `end` |
| **Network ID** | The network ID is a Fortinet-proprietary attribute that is used to select the correct phase 1 between IPsec peers, so that multiple IKEv2 tunnels can be established between the same local/remote gateway pairs. In a dial-up VPN, `network-id` is in the first initiator message of an IKEv2 phase 1 negotiation. The responder (Hub) uses the `network-id` to match a phase 1 configuration with a matching `network-id`. The Hub can then differentiate multiple dial-up phase 1s that are bound to the same underlay interface and IP address. Without a `network-id`, the Hub cannot have multiple phase 1 dialup tunnels on the same interface. In static phase 1 configurations, `network-id` is used with the pair of gateway IPs to negotiate the correct tunnel with a matching `network-id`. This allows IPsec peers to use the same pair of underlay IPs to establish multiple IPsec tunnels. Without it, only a single tunnel can be established over the same pair of underlay IPs. **To configure the network ID:** `config vpn ipsec phase1-interface` `edit <example>` `set ike-version 2` `set network-overlay enable` `set network-id <integer>` `next` `end` |
| **Remote gateway matching** | FortiOS supports remote gateway matching in a dial-up IPsec tunnel connection based on the public source IP geolocation of dial-up clients. When a dial-up client first makes an IPsec connection to the FortiGate VPN gateway, the FortiGate will use the source IP to match the IPsec tunnel based on the IP subnet, address range, or country/region defined for that IPsec tunnel. IPv4 and IPv6 are supported. This feature requires the dynamic (dial-up) tunnel to be defined in IKEv2. See Matching IPsec tunnel gateway based on address parameters on page 2715 for more information. **To configure remote gateway matching:** `config vpn ipsec phase1-interface` `edit <name>` `set type dynamic` `set ike-version 2` `set remote-gw-match {any \| ipmask \| iprange \| geography \|` `ztna}` `next` `end` **Options** **Description** `any` Match any connecting clients. `ipmask` Use `src-ip` of the connecting client to match IP subnet of remote VPN gateway. You can then define the IP subnet by setting `remote-gw-subnet`. `iprange` Use `src-ip` of the connecting client to match IP range of remote VPN gateway. You can then define the IP address range by setting `remote-gw-` `start-ip` and `remote-gw-end-ip`. `geography` Use `src-ip` of the connecting client to match the specified country/region of the VPN gateway. You can then define the country by setting `remote-gw-` `country`. `ztna` Use `ztna` of the connecting client to match against ZTNA security posture tags. You can then define the tags by setting `remote-gw-ztna-tags`. |

| **Options** | **Description** |
|---|---|
| `any` | Match any connecting clients. |
| `ipmask` | Use `src-ip` of the connecting client to match IP subnet of remote VPN gateway. You can then define the IP subnet by setting `remote-gw-subnet`. |
| `iprange` | Use `src-ip` of the connecting client to match IP range of remote VPN gateway. You can then define the IP address range by setting `remote-gw-` `start-ip` and `remote-gw-end-ip`. |
| `geography` | Use `src-ip` of the connecting client to match the specified country/region of the VPN gateway. You can then define the country by setting `remote-gw-` `country`. |
| `ztna` | Use `ztna` of the connecting client to match against ZTNA security posture tags. You can then define the tags by setting `remote-gw-ztna-tags`. |

| **IKEv2 EAP certificate** **authentication** | IPsec IKEv2 VPNs support certificate authentication and EAP authentication at the same time from a dialup FortiClient. The `eap-cert-auth` setting controls whether a client certificate is required (`enable`) or optional (`disable`). When FortiClient presents a certificate, FortiGate validates it using FNBAM before proceeding with EAP authentication, regardless of the `eap-cert-auth` setting. `config vpn ipsec phase1-interface` |
|---|---|

<!-- page 2706 -->

<!-- page 2707 -->

<!-- page 2708 -->

> `edit <tunnel>` `set eap enable` `set eap-cert-auth {*disable | enable}` `set peer <user peer>` `next` `end` See IPsec IKEv2 VPN 2FA with EAP and certificate authentication on page 3001.

### Dead peer detection

By default, dead peer detection (DPD) sends probe messages every five seconds. If you are experiencing high network traffic, you can experiment with increasing the ping interval. However, longer intervals will require more traffic to detect dead peers, which will result in more traffic.

In a dynamic (dialup) connection, the *On Idle* option encourages dialup server configurations to more proactively delete tunnels if the peer is unavailable.

In the GUI, the dead peer detection option can be configured when defining phase 1 options. The following CLI commands support additional options for specifying a retry count and a retry interval.

For example, enter the following to configure DPD on the existing IPsec phase 1 configuration to use 15-second intervals and to wait for three missed attempts before declaring the peer dead and taking action.

**To configure DPD:**

```
config vpn ipsec phase1-interface
    edit <value>
        set dpd [disable | on-idle | on-demand]
        set dpd-retryinveral 15
        set dpd-retrycount 3
    next
end
```

### DPD scalability

On a dialup server, if many VPN connections are idle, the increased DPD exchange could negatively impact the performance/load of the daemon. The `on-demand` option in the CLI triggers DPD when IPsec traffic is sent, but no reply is received from the peer.

When there is no traffic and the last DPD-ACK had been received, IKE will not send DPDs periodically. IKE will only send out DPDs if there are outgoing packets to send, but no inbound packets have since been received.

<!-- page 2709 -->

### HMAC settings

The FortiGate uses the HMAC based on the authentication proposal that is chosen in phase 1 or phase 2 of the IPsec configuration. Each proposal consists of the encryption-hash pair (such as `3des-sha256`). The FortiGate matches the most secure proposal to negotiate with the peer.

**To view the chosen proposal and the HMAC hash used:**

```
# diagnose vpn ike gateway list
vd: root/0
name: MPLS
version: 1
interface: port1 3
addr: 192.168.2.5:500 -> 10.10.10.1:500
tun_id: 10.10.10.1
virtual-interface-addr: 172.31.0.2 -> 172.31.0.1
created: 1015820s ago
IKE SA: created 1/13 established 1/13 time 10/1626/21010 ms
IPsec SA: created 1/24 established 1/24 time 0/11/30 ms
  id/spi: 124 43b087dae99f7733/6a8473e58cd8990a
  direction: responder
  status: established 68693-68693s ago = 10ms
  proposal: 3des-sha256
  key: e0fa6ab8dc509b33-aa2cc549999b1823-c3cb9c337432646e
  lifetime/rekey: 86400/17436
  DPD sent/recv: 000001e1/00000000
```

### Choosing IKE version 1 and 2

If you create a route-based VPN, you have the option of selecting IKE version 2. Otherwise, IKE version 1 is used.

IKEv2, defined in RFC 4306, simplifies the negotiation process that creates the security association (SA).

If you select IKEv2:

- There is no choice in phase 1 of aggressive or main mode.

- Extended authentication (XAUTH) is not available.

- You can utilize EAP.

Starting with FortiClient 7.4.4, IKEv1 is no longer supported on the client. Therefore, plan accordingly when choosing your IKE version. Use IKEv2 if you plan on deploying FortiClient 7.4.4 and later. Also, FortiClient 7.4.4 does not support IPv6. Use FortiClient 7.4.6 or later.

<!-- page 2710 -->

### Repeated authentication in IKEv2

This feature provides the option to control whether a device requires its peer to re-authenticate or whether re-key is sufficient. It does not influence the re-authentication or re-key behavior of the device itself, which is controlled by the peer (the default being to re-key). This solution is in response to RFC 4478. As described by the IETF, "the purpose of this is to limit the time that security associations (SAs) can be used by a third party who has gained control of the IPsec peer".

To configure IKE SA re-authentication:

```
config vpn ipsec phase1-interface
    edit p1
        set reauth [enable | disable]
    next
end
```

### IKEv2 quick crash detection

There is support for IKEv2 quick crash detection (QCD) as described in RFC 6290.

RFC 6290 describes a method in which an IKE peer can quickly detect that the gateway peer it has and established an IKE session with has rebooted, crashed, or otherwise lost IKE state. When the gateway receives IKE messages or ESP packets with unknown IKE or IPsec SPIs, the IKEv2 protocol allows the gateway to send the peer an unprotected IKE message containing INVALID_IKE_SPI or INVALID_SPI notification payloads.

RFC 6290 introduces the concept of a QCD token, which is generated from the IKE SPIs and a private QCD secret, and exchanged between peers during the protected IKE AUTH exchange.

**To configure QCD:**

```
config system settings
    set ike-quick-crash-detect [enable | disable]
end
```

### IKEv1 quick crash detection

Based on the IKEv2 QCD feature previously described, IKEv1 QCD is implemented using a new IKE vendor ID (Fortinet Quick Crash Detection) so both endpoints must be FortiGates. The QCD token is sent in the phase 1 exchange and must be encrypted, so this is only implemented for IKEv1 in main mode (aggressive mode is not supported as there is no available AUTH message to include the token). Otherwise, the feature works the same as in IKEv2 (RFC 6290).

### IKEv1 fragmentation

UDP fragmentation can cause issues in IPsec when either the ISP or perimeter firewall(s) cannot pass or fragment the oversized UDP packets that occur when using a very large public security key (PSK). The result is that IPsec tunnels do not come up. The solution is IKE fragmentation.

For most configurations, enabling IKE fragmentation allows connections to automatically establish when they otherwise might have failed due to intermediate nodes dropping IKE messages containing large certificates, which typically push the packet size over 1500 bytes.

<!-- page 2711 -->

FortiOS will fragment a packet on sending if only all the following are true:

- Phase 1 contains `set fragmentation enable`.

- The packet is larger than the minimum MTU (576 for IPv4, 1280 for IPv6).

- The packet is being re-transmitted.

By default, IKE fragmentation is enabled.

**To configure IKEv1 fragmentation:**

```
config vpn ipsec phase1-interface
    edit 1
        set fragmentation [enable | disable]
    next
end
```

### IKEv2 fragmentation

RFC 7383 requires each fragment to be individually encrypted and authenticated. With IKEv2, a copy of the unencrypted payloads around for each outgoing packet would need to be kept in case the original single packet was never answered and would retry with fragments. With the following implementation, if the IKE payloads are greater than a configured threshold, the IKE packets are preemptively fragmented and encrypted.

**To configure IKEv2 fragmentation:**

```
config vpn ipsec phase1-interface
    edit ike
        set ike-version 2
        set fragmentation [enable|disable]
        set fragmentation-mtu <500-16000>
    next
end
```

### IPsec global IKE embryonic limit

When trying to establish thousands of tunnels simultaneously, a situation can arise where new negotiations starve other SAs from progressing to an established state in IKEv2. The IKE daemon can prioritize established SAs, offload groups 20 and 21 to CP9, and optimize the default embryonic limits for mid- and high-end platforms. The IKE embryonic limit can be configured in the CLI.

```
config system ike
    set embryonic-limit <integer>
end
```

| `embryonic-limit <integer>` | Set the maximum number of IPsec tunnels to negotiate simultaneously (50 - 20000, default = 1000). |
|---|---|

<!-- page 2712 -->

**To configure an IKE embryonic limit of 50:**

```
config system ike
    set embryonic-limit 50
end
```

### Pre-shared key vs digital certificates

A FortiGate can authenticate itself to remote peers or dialup clients using either a pre-shared key or a digital certificate.

### Pre-shared key

Using a pre-shared key is less secure than using certificates, especially if it is used alone, without requiring peer IDs or extended authentication (XAuth). There also needs to be a secure way to distribute the pre-shared key to the peers.

If you use pre-shared key authentication alone, all remote peers and dialup clients must be configured with the same pre-shared key. Optionally, you can configure remote peers and dialup clients with unique pre-shared keys. On the FortiGate, these are configured in user accounts, not in the phase 1 settings.

The pre-shared key must contain at least six printable characters and should be known by network administrators. For optimum protection against currently known attacks, the key must consist of a minimum of 16 randomly chosen alphanumeric characters. The limit is 128 characters.

If you authenticate the FortiGate using a pre-shared key, you can require remote peers or dialup clients to authenticate using peer IDs, but not client certificates.

**To authenticate the FortiGate using a pre-shared key:**

**1.** Go to *VPN > IPsec Tunnels* and create a new tunnel, or edit an existing one. **2.** Configure or edit the *Network* section as needed. **3.** Configure or edit the *Authentication* settings as follows:

| **Method** | *Pre-shared Key* |
|---|---|
| **Pre-shared Key** | <string> |
| **IKE Version** | *1* or *2* |
| **Mode** | *Aggressive* or *Main* |
| **Peer Options** | Select an *Accept Type* and the corresponding peer. Options vary based on the *Remote Gateway* and *Authentication Method* settings in the *Network* section. *Peer Options* are only available in *Aggressive* mode. |

**4.** For the *Phase 1 Proposal* section, keep the default settings unless changes are needed to meet your requirements. **5.** Optionally, for authentication parameters for a dialup user group, define *XAUTH* parameters. **6.** Click *OK*.

<!-- page 2713 -->

### Digital certificates

To authenticate the FortiGate using digital certificates, you must have the required certificates installed on the remote peer and on the FortiGate. The signed server certificate on one peer is validated by the presence of the root certificate installed on the other peer. If you use certificates to authenticate the FortiGate, you can also require the remote peers or dialup clients to authenticate using certificates. See Basic site-to-site VPN with digital certificate on page 2793 for a detailed example.

**To authenticate the FortiGate using a digital certificate:**

**1.** Go to *VPN > IPsec Tunnels* and create a new tunnel, or edit an existing one. **2.** Configure or edit the *Network* section as needed. **3.** Configure or edit the *Authentication* settings as follows:

| **Method** | *Signature* |
|---|---|
| **Certificate Name** | Select the certificate used to identify this FortiGate. If there are no imported certificates, use *Fortinet_Factory*. |
| **IKE Version** | *1* or *2* |
| **Mode** | *Aggressive* is recommended. |
| **Peer Options** | For *Accept Type*, select *Peer certificate* and select the peer and the CA certificate used to authenticate the peer. If the other end is using the Fortinet_Factory certificate, then use the *Fortinet_CA* certificate here. |

**4.** For the *Phase 1 Proposal* section, keep the default settings unless changes are needed to meet your requirements. **5.** Optionally, for authentication parameters for a dialup user group, define *XAUTH* parameters. **6.** Click *OK*.

### Using XAuth authentication

Extended authentication (XAuth) increases security by requiring remote dialup client users to authenticate in a separate exchange at the end of phase 1. XAuth draws on existing FortiGate user group definitions and uses established authentication mechanisms such as PAP, CHAP, RADIUS, and LDAP to authenticate dialup clients. You can configure a FortiGate to function either as an XAuth server or client. If the server or client is attempting a connection using XAuth and the other end is not using XAuth, the failed connection attempts that are logged will not specify XAuth as the reason.

### XAuth server

A FortiGate can act as an XAuth server for dialup clients. When the phase 1 negotiation completes, the FortiGate challenges the user for a user name and password. It then forwards the user’s credentials to an external RADIUS or LDAP server for verification.

If the user records on the RADIUS server have suitably configured Framed-IP-Address fields, you can assign client virtual IP addresses by XAuth instead of from a DHCP address range.

<!-- page 2714 -->

The authentication protocol you use for XAuth depends on the capabilities of the authentication server and the XAuth client:

- Select *PAP Server* whenever possible.

- You must select *PAP Server* for all implementations of LDAP and some implementations of Microsoft RADIUS.

- Select *Auto Server* when the authentication server supports *CHAP Server* but the XAuth client does not. The FortiGate will use PAP to communicate with the XAuth client and CHAP to communicate with the authentication server. You can also use *Auto Server* to allow multiple source interfaces to be defined in an IPsec/IKE policy.

Before you begin, create user accounts and user groups to identify the dialup clients that need to access the network behind the FortiGate dialup server. If password protection will be provided through an external RADIUS or LDAP server, you must configure the FortiGate dialup server to forward authentication requests to the authentication server.

**To configure XAuth to authenticate a dialup user group:**

**1.** On the FortiGate dialup server, go to *VPN > IPsec Tunnels* and create a new tunnel, or edit an existing one. **2.** Configure or edit the *Network*, *Authentication*, and *Phase 1 Proposal* sections as needed. **3.** In the *XAUTH* section, select the encryption method *Type* to use between the XAuth client, the FortiGate, and the authentication server. **4.** For *User Group*: **a.** Click *Inherit from policy* for multiple user groups defined in the IPsec/IKE policy, or **b.** Click *Choose* and in the dropdown, select the user group that needs to access the private network behind the FortiGate.

Only one user group may be defined for *Auto Server*.

**5.** Click *OK*. **6.** Create as many policies as needed, specifying the source user(s) and destination address.

### XAuth client

If the FortiGate acts as a dialup client, the remote peer, acting as an XAuth server, might require a username and password. You can configure the FortiGate as an XAuth client with its own username and password, which it provides when challenged.

**To configure the FortiGate dialup client as an XAuth client:**

**1.** On the FortiGate dialup client, go to *VPN > IPsec Tunnels* and create a new tunnel, or edit an existing one. **2.** Configure or edit the *Network*, *Authentication*, and *Phase 1 Proposal* sections as needed. **3.** In the *XAUTH* section, for *Type*, select *Client*. **4.** For *Username*, enter the FortiGate PAP, CHAP, RADIUS, or LDAP user name that the FortiGate XAuth server will compare to its records when the FortiGate XAuth client attempts to connect. **5.** Enter the *Password* for the user name.

<!-- page 2715 -->

**6.** Click *OK*.

### Dynamic IPsec route control

You can add a route to a peer destination selector by using the `add-route` option, which is available for all dynamic IPsec phases 1 and 2, for both policy-based and route-based IPsec VPNs.

The `add-route` option adds a route to the FortiGate routing information base when the dynamic tunnel is negotiated. You can use the distance and priority options to set the distance and priority of this route. If this results in a route with the lowest distance, it is added to the FortiGate forwarding information base.

You can also enable `add-route` in any policy-based or route-based phase 2 configuration that is associated with a dynamic (dialup) phase 1. In phase 2, `add-route` can be enabled, disabled, or set to use the same route as phase 1.

The `add-route` option is enabled by default.

**To configure add-route in phase 1:**

```
config vpn ipsec phase1
    edit <name>
        set type dynamic
        set add-route {enable | disable}
    next
end
```

**To configure add-route in phase 2:**

```
config vpn ipsec {phase2 | phase2-interface}
    edit <name>
        set add-route {phase1 | enable | disable}
    next
end
```

### Blocking IPsec SA negotiation

For interface-based IPsec, IPsec SA negotiation blocking can only be removed if the peer offers a wildcard selector. If a wildcard selector is offered, then the wildcard route will be added to the routing table with the distance/priority value configured in phase 1. If that is the route with the lowest distance, it will be installed into the forwarding information base.

In this scenario, it is important to ensure that the distance value configured for phase 1 is set appropriately.

### Matching IPsec tunnel gateway based on address parameters

FortiOS supports remote gateway matching in a dial-up IPsec tunnel connection based on the public source IP geolocation of dial-up clients. See Remote gateway matching on page 2707.

The following example uses the source IP address of the client to match the IPsec tunnel gateway based on the country/region parameters. The client, PC1, is behind a NAT'd device with address 160.106.x.x, which resolves

<!-- page 2716 -->

to Canada. Two IPsec tunnels, `TestMatchA` and `TestMatchB`, will be configured on the phase1 interface to test remote gateway country matching. The tunnel that is assigned to Canada will match while the other will not.

This example only includes configurations related to the `remote-gw-match` feature. Other configurations, such as those for the phase2 interface, are omitted for brevity.

**To match dialup IPsec tunnel gateway based on country:**

**1.** On the phase1 interface, configure two IPsec tunnels on the FGT VPN Gateway, with `TestMatchA` set to the United States (US) and `TestMatchB` set to Canada (CA):

```
config vpn ipsec phase1-interface
    edit "TestMatchA"
        set type dynamic
        set ike-version 2
        set remote-gw-match geography
        set remote-gw-country "US"
    next
    edit "TestMatchB"
        set type dynamic
        set ike-version 2
        set remote-gw-match geography
        set remote-gw-country "CA"
    next
end
```

**2.** From PC2, initiate a dial-up VPN connection. **3.** On the FortiGate, review the gateway list.

```
# diagnose vpn ike gateway list
vd: root/0
name: TestMatchB_0
version: 2
interface: port5 13
addr: 173.1.1.1:500 -> 160.106.x.x:500
tun_id: 160.106.x.x/::10.0.0.35
remote_location: 0.0.0.0
network-id: 0
created: 162s ago
peer-id: C = US, ST = California, L = Sunnyvale, O = Fortinet, OU = FortiGate, CN =
FG201EXXXXXXXXXX, emailAddress = support@fortinet.com
peer-id-auth: yes
PPK: no
IKE SA: created 1/1
                     established 1/1
                                      time 10/10/10 ms
IPsec SA: created 1/1
                       established 1/1
                                        time 0/0/0 ms
  id/spi: 10884 54ab158a7d192cbc/ef82ff5e91d72f59
  direction: responder
  status: established 162-162s ago = 10ms
  proposal: aes128-sha256
  child: no
  SK_ei: f1d74e0f026674b1-7687368f42305b31
  SK_er: b693bc06ea670ad3-643a6562cca05617
  SK_ai: 7edea8cfc3f82ce0-9a8ac426e05205b5-b71efc76d940589c-e9725108e7309cf5
  SK_ar: da3eaa37cc171369-1261fc51d4404bc7-c38bbaa9efa1bcfe-de3c285f3eb18617
  PPK: no
  message-id sent/recv: 0/8
  lifetime/rekey: 86400/85967
  DPD sent/recv: 00000000/00000000
  peer-id: C = US, ST = California, L = Sunnyvale, O = Fortinet, OU = FortiGate, CN =
FG201EXXXXXXXXXX, emailAddress = support@fortinet.com
```

<!-- page 2717 -->
Since the client IP address is geolocated in Canada, `TestMatchB` matched. **4.** Change the country assignments of the two IPsec tunnels so that `TestMatchA` is set to Canada (CA) and `TestMatchB` is set to China (CN):

```
config vpn ipsec phase1-interface
    edit "TestMatchA"
        set type dynamic
        set ike-version 2
        set remote-gw-match geography
        set remote-gw-country "CA"
    next
    edit "TestMatchB"
        set type dynamic
        set ike-version 2
        set remote-gw-match geography
        set remote-gw-country "CN"
    next
end
```

**5.** From PC2, initiate a dial-up VPN connection. **6.** On the FortiGate, review the gateway list again.

```
# diagnose vpn ike gateway list
vd: root/0
name: TestMatchA_0
version: 2
interface: port5 13
addr: 173.1.1.1:500 -> 160.106.x.x:500
tun_id: 160.106.x.x/::10.0.0.37
remote_location: 0.0.0.0
network-id: 0
created: 1856s ago
peer-id: C = US, ST = California, L = Sunnyvale, O = Fortinet, OU = FortiGate, CN =
FG201EXXXXXXXXXX, emailAddress = support@fortinet.com
peer-id-auth: yes
PPK: no
IKE SA: created 1/1
                     established 1/1
                                      time 0/0/0 ms
IPsec SA: created 1/1
                       established 1/1
                                        time 0/0/0 ms
  id/spi: 10886 fec7cd972847a2ac/0c1ee0b54ddc155e
  direction: responder
  status: established 1856-1856s ago = 0ms
  proposal: aes128-sha256
  child: no
  SK_ei: 7e8c8d05a6a9adab-bfcf9ff2705e8965
  SK_er: bdd6ee61fc38cd81-202b5f142cefa5ce
  SK_ai: 30f905722136bbce-0c96d365dd52957c-3d05b83efd026140-831fbc76fc677456
  SK_ar: 4363f29c44d49f30-7d798777766efb09-aca39e8a8ca0e6d7-5b83c113e46b339d
  PPK: no
  message-id sent/recv: 0/89
  lifetime/rekey: 86400/84273
  DPD sent/recv: 00000000/00000000
  peer-id: C = US, ST = California, L = Sunnyvale, O = Fortinet, OU = FortiGate, CN =
FG201EXXXXXXXXXX, emailAddress = support@fortinet.com
```

<!-- page 2718 -->
Since the client IP address is geolocated in Canada, `TestMatchA` matched.

### FQDN support for remote gateways

FortiGate supports FQDN when defining an IPsec remote gateway with a dynamically assigned IPv6 address. When FortiGate attempts to connect to the IPv6 device, FQDN will resolve the IPv6 address even when the address changes.

Using FQDN to configure the remote gateway is useful when the remote end has a dynamic IPv6 address assigned by their ISP or DHCPv6 server.

**To set the VPN to DDNS and configure FQDN:**

```
config vpn ipsec phase1-interface
    edit "ddns6"
        set type ddns
        set interface "agg1"
        set ip-version 6
        set ike-version 2
        set peertype any
        set net-device disable
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set dpd on-idle
        set remotegw-ddns "rgwa61.vpnlab.org"
        set psksecret **********
    next
end
config vpn ipsec phase2-interface
    edit "ddns6"
        set phase1name "ddns6"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm
chacha20poly1305
        set src-addr-type subnet6
        set dst-addr-type subnet6
        set src-subnet6 2003:1:1:1::/64
    next
end
```

<!-- page 2719 -->
**FQDN resolves the IPv6 address**

```
# diagnose test application dnsproxy 7
vfid=0, name=rgwa61.vpnlab.org, ttl=3600:3547:1747
         2003:33:1:1::22 (ttl=3600)
```

**FortiGate uses FQDN to connect to the IPv6 device**

```
# diagnose vpn tunnel list name ddns6
list ipsec tunnel by names in vd 0
------------------------------------------------------
name=ddns6 ver=2 serial=2 2003:33:1:1::1:0->2003:33:1:1::22:0 dst_mtu=1500
bound_if=32 lgwy=static/1 tun=intf/0 mode=auto/1 encap=none/520 options[0208]=npu frag-rfc
                                                                                           run_
state=0 accept_traffic=1 overlay_id=0
proxyid_num=1 child_num=0 refcnt=10 ilast=9 olast=9 ad=/0
stat: rxp=0 txp=0 rxb=0 txb=0
dpd: mode=on-idle on=1 idle=20000ms retry=3 count=0 seqno=72340
natt: mode=none draft=0 interval=0 remote_port=0
proxyid=ddns6 proto=0 sa=1 ref=2 serial=1
  src: 0:2003:1:1:1::/64:0
  dst: 0:::/0:0
  SA:
       ref=3 options=10226 type=00 soft=0 mtu=1422 expire=42680/0B replaywin=2048
       seqno=1 esn=0 replaywin_lastseq=00000000 itn=0 qat=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=42901/43200
  dec: spi=ac7a5718 esp=aes key=16 9976b66280cc49f500d8edca093e03fb
       ah=sha1 key=20 4d94d76fc18df5a180c52e0a6cd5f430fde48fe8
  enc: spi=7ab888ec esp=aes key=16 841a95d3ee5ea5108a2ba269b74998d1
       ah=sha1 key=20 ed0b52d27776e30149ee36af4fd4626681c2a3a1
  dec:pkts/bytes=0/0, enc:pkts/bytes=0/0
  npu_flag=00 npu_rgwy=2003:33:1:1::22 npu_lgwy=2003:33:1:1::1 npu_selid=0 dec_npuid=0 enc_npuid=0
run_tally=1
```

**The tunnel can still connect to the FQDN address when the IPv6 address changes**

```
# diagnose debug application ike -1
# diagnose debug enable
ike 0:ddns6: set oper down
ike 0:ddns6: carrier down
ike shrank heap by 159744 bytes
ike 0: cache rebuild start
ike 0:ddns6: sending DNS request for remote peer rgwa61.vpnlab.org
ike 0: send IPv6 DNS query : rgwa61.vpnlab.org
ike 0: cache rebuild done
ike 0:ddns6: remote IPv6 DDNS gateway is empty, retry to resolve it
ike 0: DNS response received for remote gateway rgwa61.vpnlab.org
ike 0: DNS rgwa61.vpnlab.org -> 2003:33:1:1::33
ike 2:test:46932: could not send IKE Packet(P1_RETRANSMIT):50.1.1.1:500->50.1.1.2:500, len=716:
error 101:Network is unreachable
ike 0:ddns6: remote IPv6 DDNS gateway is empty, retry to resolve it
ike 0:ddns6: 'rgwa61.vpnlab.org' resolved to 2003:33:1:1::33
ike 0: cache rebuild start
ike 0:ddns6: local:2003:33:1:1::1, remote:2003:33:1:1::33
ike 0:ddns6: cached as static-ddns.
ike 0: cache rebuild done
ike 0:ddns6: auto-negotiate connection
ike 0:ddns6: created connection: 0x155aa510 32 2003:33:1:1::1->2003:33:1:1::33:500.
..................................................................................................
...................
ike 0:ddns6:46933:ddn6:47779: add IPsec SA: SPIs=ac7a5719/7ab888ed
ike 0:ddns6:46933:ddn6:47779: IPsec SA dec spi ac7a5719 key 16:0F27F1D1D02496F90D15A30E2C032678
auth 20:46564E0E86A054374B31E58F95E4458340121BCE
ike 0:ddns6:46933:ddn6:47779: IPsec SA enc spi 7ab888ed key 16:926B12908EE670E1A5DDA6AD8E96607B
auth 20:42BF438DC90867B837B0490EAB08E329AB62CBE3
ike 0:ddns6:46933:ddn6:47779: added IPsec SA: SPIs=ac7a5719/7ab888ed
ike 0:ddns6:46933:ddn6:47779: sending SNMP tunnel UP trap
ike 0:ddns6: carrier up
```

<!-- page 2720 -->
### Resuming sessions for IPsec tunnel IKE version 2

FortiOS supports session resumptions for IPsec tunnel IKE version 2. This feature enhances the user experience by maintaining the tunnel in an idle state, which allows for uninterrupted usage even after a client resumes from sleep or when connectivity is restored after a disruption. Furthermore, it removes the necessity for re-authentication when reconnecting, making the process more efficient.

```
config vpn ipsec phase1-interface
    edit <phase 1 name>
        set client-resume enable
        set client-resume-interval {integer length of idle time}
    next
end
```

### Example

In the following example, the client FortiGate will be configured to enable session resumption after returning from an idle state. The resume interval will be set as 120 seconds and the interface status will be tested when the client resumes within and past this interval.

<!-- page 2721 -->

This example uses a pre-shared key for authentication, although signature authentication can also be used.

**To enable session resumption for IPsec tunnel IKE version 2:**

**1.** Configure IPsec VPN for the dialup client FortiGate: **a.** Configure the IPsec phase 1 interface:

```
config vpn ipsec phase1-interface
    edit "toServer"
        set interface "port9"
        set ike-version 2
        set peertype any
        set net-device enable
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set dpd on-idle
        set remote-gw 173.1.1.1
        set psksecret *****************
        set dpd-retryinterval 60
    next
end
```

**b.** Configure the IPsec phase 2 interface:

```
config vpn ipsec phase2-interface
    edit "toServer"
        set phase1name "toServer"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm
aes256gcm chacha20poly1305
    next
end
```

**c.** Configure the firewall policy:

```
config firewall policy
    edit 1
        set srcintf "port2"
        set dstintf "toServer"
        set action accept
        set srcaddr "10.1.100.0"
        set dstaddr "192.168.5.0"
        set schedule "always"
        set service "ALL"
    next
    edit 2
        set srcintf "toServer"
        set dstintf "port2"
        set action accept
        set srcaddr "192.168.5.0"
        set dstaddr "10.1.100.0"
        set schedule "always"
        set service "ALL"
   next
end
```

<!-- page 2722 -->
**2.** Configure IPsec VPN for the dialup server FortiGate: **a.** Configure the IPsec phase 1 interface:

```
config vpn ipsec phase1-interface
    edit "toClient"
        set type dynamic
        set interface "port8"
        set ike-version 2
        set peertype any
        set net-device enable
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set dpd on-idle
        set client-resume enable
        set client-resume-interval 120
        set psksecret *****************
        set dpd-retryinterval 60
    next
end
```

**b.** Configure the IPsec phase 2 interface:

```
config vpn ipsec phase2-interface
    edit "toClient"
        set phase1name "toClient"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm
aes256gcm chacha20poly1305
    next
end
```

**c.** Configure the firewall policy:

```
config firewall policy
    edit 1
        set srcintf "port2"
        set dstintf "toClient"
        set action accept
        set srcaddr "192.168.5.0"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
    next
    edit 2
        set srcintf "toClient"
        set dstintf "port2"
        set action accept
        set srcaddr "all"
        set dstaddr "192.168.5.0"
        set schedule "always"
        set service "ALL"
    next
end
```

<!-- page 2723 -->
**3.** Check the IPsec phase 1 and phase 2 interface status and the client resume messages: **a.** In the following scenario, the client becomes idle or has connectivity issues but resumes within the set 120 second interval:

```
# diagnose debug application ike -1
ike V=root:0:toClient_0: starting client-resume sleep period 120 sec (1)
ike V=root:0: comes 11.101.1.1:500->173.1.1.1:500,ifindex=16,vrf=0,len=632....
ike V=root:0: IKEv2 exchange=SA_INIT id=dfa40e0473d89550/0000000000000000 len=632
ike V=root:0:toClient_0: client has resumed (1)
ike 0:toClient_0:10: out
6749C602DDF25B141E24AC649641D2242E2025000000000200000050000000343F9A56C6D16E93E2F5D7BC7F66
DC7CBDB3E44EA75F0A87A3238DCC08EE0BF478817EC93DF72EB2B3E027D695FACECF4E
ike V=root:0:toClient_0:11:toClient:30: sending SNMP tunnel UP trap
ike V=root:0:toClient_0: tunnel up event
```

**b.** In the following scenario, the client becomes idle or has connectivity issues but the set 120 second interval expires before it resumes. Therefore, the tunnel is not maintained:

```
# diagnose debug application ike -1
ike V=root:0:toClient_0:9: sent IKE msg (RETRANSMIT_INFORMATIONAL): 173.1.1.1:500-
>11.101.1.1:500, len=80, vrf=0, id=e50861aebc1e5b1a/6457ea1e8512148c, oif=16
ike V=root:0:toClient_0: link is idle 16 173.1.1.1->11.101.1.1:0 dpd=1 seqno=2 rr=0
ike V=root:0:toClient_0:9: send IKEv2 DPD probe, seqno 2
ike V=root:0:toClient_0:9: e50861aebc1e5b1a/6457ea1e8512148c retransmission timeout
ike V=root:0:toClient_0: starting client-resume sleep period 120 sec (1)
ike V=root:0:toClient_0: client-resume sleep period has expired (1)
ike V=root:0:toClient_0: going to be deleted
ike V=root:0:toClient_0: flushing
ike V=root:0:toClient_0: deleting IPsec SA with SPI 30c477cd
ike V=root:0:toClient_0:toClient: deleted IPsec SA with SPI 30c477cd, SA count: 0
ike V=toClient_0:0:toClient_0:23: del route 0.0.0.0/0.0.0.0 tunnel 11.101.1.1 oif
toClient_0(45) metric 15 priority 1
ike V=root:0:toClient_0: sending SNMP tunnel DOWN trap for toClient
ike V=root:0:toClient_0: last dialup SA expired while client sleeping
ike V=root:0:toClient_0: flushed
```

### Multipath IPsec VPN

IPsec multipath allows encrypted tunnel traffic to be distributed across multiple sub-tunnels and CPU queues simultaneously. By grouping these sub-tunnels into a single logical super tunnel, FortiGate can utilize multiple CPU cores in parallel, significantly increasing VPN throughput without requiring changes to the overall tunnel design or addressing plan.

<!-- page 2724 -->

When multipath is enabled on the spoke and the hub supports the feature, multiple sub-tunnels are negotiated between the two peers. Each sub-tunnel uses a different source UDP port on the spoke side while sharing the same destination port on the hub:

```
Tunnel 1:
            [spoke, 4500] <---> [hub, 4500]
Tunnel 2:
            [spoke, 4501] <---> [hub, 4500]
Tunnel 3:
            [spoke, 4502] <---> [hub, 4500]
...
Tunnel N:
            [spoke, 4500 + N - 1] <---> [hub, 4500]
```

These sub-tunnels are aggregated into one super tunnel. Each sub-tunnel carries its own Child Security Association (SA), which can be created on demand or triggered by traffic.

On the transmit side, when a traffic flow enters the IPsec driver, the super tunnel is selected based on destination/gateway, then a specific sub-tunnel is selected based on the 5-tuple of the flow. On the receive side, because each sub-tunnel uses a different port, traffic arrives on different queues and can be processed by different CPUs.

All multipath sub-tunnels share a single IKE connection and a single Dead Peer Detection (DPD) instance. Each sub-tunnel maintains its own keepalive message. Up to 31 extra (child) paths are supported per IPsec tunnel, for 32 paths in total.

The following configurations are supported:

- `phase1-interface` only

- One `phase2-interface` per `phase1-interface`

- IKEv2 only

- NAT traversal must be set to `forced`

- Supported on all platforms (NPU and non-NPU)

Not supported: IKEv1, ADVPN, ,Aggregate tunnels, IPsec-over-TCP, and Forward Error Correction (FEC).

**To configure multipath:**

```
config vpn ipsec phase1-interface
    edit <name>
        set multipath <integer>
    next
end
```

| **Parameter** | **Description** |
|---|---|
| `multipath` | Number of additional phase2 SA copies (sub-tunnels) to create on this phase1 interface (0 - 31, default = 0). When set to 0, the initiator (spoke) automatically selects a value. The responder (hub) accepts whichever is smaller: its own configured maximum or the value proposed by the spoke. |

### Example: Hub-and-spoke multipath IPsec between two FortiGates

In this example, an enterprise uses a FortiGate-VM as a hub (FGTD) connecting a branch office spoke (FGTA). The administrator enables multipath with 8 sub-tunnels on both devices. Traffic from the branch LAN to the hub

<!-- page 2725 -->

LAN is distributed across 8 sub-tunnels and processed in parallel across available CPU cores, increasing throughput without any topology changes.

**Prerequisites:**

- Site-to-site VPN between two FortiGates only

- IKEv2 enabled on both peers

- NAT traversal set to `forced` on both peers

**To configure FGTA (spoke) as the initiator:**

```
config vpn ipsec phase1-interface
    edit "multipath"
        set interface "port5"
        set ike-version 2
        set peertype any
        set net-device disable
        set multipath 8
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set dhgrp 20 21
        set nattraversal forced
        set transport udp
        set remote-gw 10.10.10.17
        set psksecret <password>
    next
end
config vpn ipsec phase2-interface
    edit "multipath"
        set phase1name "multipath"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm
chacha20poly1305
        set dhgrp 20 21
    next
end
config firewall policy
    edit 1
        set name "vpn_multipath_local"
        set srcintf "port2"
        set dstintf "vpn_multipath_zone"
        set action accept
        set srcaddr "10.160.1.0/24"
        set dstaddr "10.10.80.0/24"
        set schedule "always"
        set service "ALL"
    next
    edit 2
        set name "vpn_multipath_remote"
        set srcintf "vpn_multipath_zone"
        set dstintf "port2"
        set action accept
        set srcaddr "10.160.1.0/24"
        set dstaddr "10.10.80.0/24"
        set schedule "always"
        set service "ALL"
    next
end
config router static
    edit 1
        set dstaddr 10.10.80.0/24
        set device "multipath"
    next
end
```

<!-- page 2726 -->
**To configure FGTD (Hub) as the responder:**

```
config vpn ipsec phase1-interface
    edit "multipath"
        set type dynamic
        set interface "port5"
        set ike-version 2
        set peertype any
        set net-device disable
        set multipath 8
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set dhgrp 20 21
        set nattraversal forced
        set transport udp
        set psksecret <password>
    next
end
config vpn ipsec phase2-interface
    edit "multipath"
        set phase1name "multipath"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm
chacha20poly1305
        set dhgrp 20 21
    next
end
config firewall policy
    edit 1
        set name "vpn_multipath_local"
        set srcintf "any"
        set dstintf "any"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set srcaddr6 "all"
        set dstaddr6 "all"
        set schedule "always"
        set service "ALL"
    next
    edit 2
        set name "vpn_multipath_remote"
        set srcintf "vpn_multipath_zone"
        set dstintf "port8"
        set action accept
        set srcaddr "10.160.1.0/24"
        set dstaddr "10.10.80.0/24"
        set schedule "always"
        set service "ALL"
    next
end
```

<!-- page 2727 -->
**To check the results and output:**

**1.** Verify CPU distribution on FGTA:

```
# diagnose vpn ipsec cpu
Software crypto CPU distributions:
CPU#
                enc
                                dec-in
                                                dec
                                                               dec-out
0
                217130271
                                0
                                                0
                                                               0
1
                0
                                0
                                                0
                                                               0
2
                0
                                0
                                                0
                                                               0
3
                0
                                0
                                                379
                                                               0
4
                0
                                0
                                                0
                                                               0
5
                0
                                0
                                                0
                                                               0
6
                0
                                0
                                                0
                                                               0
7
                0
                                0
                                                0
                                                               0
```

Traffic is distributed across multiple CPUs. The spread of `enc` and `dec` values across CPU cores confirms multipath is active. **2.** Verify sub-tunnel list on FGTA:

```
# diagnose vpn tunnel list
list all ipsec tunnel in vd 0
------------------------------------------------------
name=multipath#1 ver=2 serial=22 10.10.10.16:4501->10.10.10.17:4500 ... status=up
...
name=multipath#2 ver=2 serial=23 10.10.10.16:4502->10.10.10.17:4500 ... status=up
...
name=multipath ver=2 serial=1 10.10.10.16:4500->10.10.10.17:4500 ... status=up
```

<!-- page 2728 -->
Each sub-tunnel (`multipath#1`, `multipath#2`, etc.) uses a different source port, confirming independent paths are established. **3.** Verify the bundle list on FGTA:

```
# diagnose vpn tunnel bundle-list
list all ipsec bundle
------------------------------------------------------
1: vf=0 bundle=multipath algo=MPATH member=9
members:
  tunnel=multipath
                     weight=1
  tunnel=multipath#1 weight=0
  tunnel=multipath#2 weight=0
  tunnel=multipath#3 weight=0
  tunnel=multipath#4 weight=0
  tunnel=multipath#5 weight=0
  tunnel=multipath#6 weight=0
  tunnel=multipath#7 weight=0
  tunnel=multipath#8 weight=0
```

The parent tunnel (`multipath`) and all 8 sub-tunnels are grouped in the bundle with `algo=MPATH`, confirming the super tunnel is active.

### Troubleshooting and debugging

- 

```
diagnose vpn ipsec cpu
```

Use to verify that encryption/decryption work is distributed across CPUs. If all traffic is on a single CPU, check that `multipath` is set to a non-zero value on both peers and that IKEv2 and `nattraversal forced` are configured.

- 

```
diagnose vpn tunnel list
```

Use to confirm sub-tunnels are established and in `status=up`. Sub-tunnels appear as `<phase1name>#<index>` with incrementing source ports (4501, 4502, ...).

- 

```
diagnose vpn tunnel bundle-list
```

Use to confirm the bundle is formed with `algo=MPATH` and the expected number of members. If the bundle shows fewer members than the configured `multipath` value, check that the responder's `multipath` value is sufficient to accept the proposed count.

## Phase 2 configuration

After phase 1 negotiations end successfully, phase 2 begins. In Phase 2, the VPN peer or client and the FortiGate exchange keys again to establish a secure communication channel. The phase 2 proposal parameters select the encryption and authentication algorithms needed to generate keys for protecting the implementation details of security associations (SAs). The keys are generated automatically using a Diffie-Hellman algorithm.

The basic phase 2 settings associate IPsec phase 2 parameters with the phase 1 configuration that specifies the remote end point of the VPN tunnel. In most cases, you need to configure only basic Phase 2 settings.

<!-- page 2729 -->

Some settings can be configured in the CLI. The following options are available in the *VPN Creation Wizard* after the tunnel is created:

> **New Phase 2**

| **Name** | Phase 2 definition name. |
|---|---|
| **Local Address** | A value of `0.0.0.0/0` means all IP addresses behind the local VPN peer. Add a specific address or range to allow traffic from and to only this local address. See Quick mode selectors on page 2730. |
| **Remote Address** | Enter the destination IP address that corresponds to the recipients or network behind the remote VPN peer. A value of `0.0.0.0/0` means all IP addresses behind the remote VPN peer. See Quick mode selectors on page 2730. |

| **Advanced** | Select the encryption and authentication algorithms that will be proposed to the remote VPN peer. To establish a VPN connection, at least one of the proposals specified must match the configuration on the remote peer. |
|---|---|

| **Encryption** | The following symmetric-key encryption algorithms are available: • *NULL*: do not use an encryption algorithm. • *DES*: Digital Encryption Standard, a 64-bit block algorithm that uses a 56-bit key. • *3DES*: triple-DES; plain text is encrypted three times by three keys. • *AES128*: Advanced Encryption Standard, a 128-bit block algorithm that uses a 128-bit key. • *AES128GCM*: AES in Galois/Counter Mode, a 128-bit block algorithm that uses a 128-bit key. Only available for IKEv2. • *AES192*: a 128-bit block algorithm that uses a 192-bit key. • *AES256*: a 128-bit block algorithm that uses a 256-bit key. • *AES256GCM*: AES in Galois/Counter Mode, a 128-bit block algorithm that uses a 256-bit key. Only available for IKEv2. • *CHACHA20POLY1305*: a 128-bit block algorithm that uses a 128- bit key and a symmetric cipher. Only available for IKEv2. See ChaCha20 and Poly1305 AEAD cipher on page 2732, AES-GCM for IKEv2 phase 1 on page 2733, and HMAC settings. |
|---|---|
| **Authentication** | The following message digests that check the message authenticity during an encrypted session are available: • NULL: do not use a message digest. • *MD5*: message digest 5. • *SHA1*: secure hash algorithm 1; a 160-bit message digest. • *SHA256*: a 256-bit message digest. • *SHA384*: a 384-bit message digest. • *SHA512*: a 512-bit message digest. See also HMAC settings. |

<!-- page 2730 -->

| **Enable Replay** **Detection** | Replay attacks occur when an unauthorized party intercepts a series of IPsec packets and replays them back into the tunnel. Replay detection allows the FortiGate to check all IPsec packets to see if they have been received before. If any encrypted packets arrive out of order, the FortiGate discards them. Note that 64-bit extended sequence numbers (as described in RFC 4303, RFC 4304 as an addition to IKEv1, and RFC 5996 for IKEv2) are supported for IPsec when replay detection is enabled. |
|---|---|
| **Enable Perfect** **Forward Secrecy** **(PFS)** | Perfect forward secrecy (PFS) improves security by forcing a new Diffie-Hellman exchange whenever keylife expires. |
| **Diffie-Hellman** **Group** | Asymmetric key algorithms used for public key cryptography. Select one or more from groups 1, 2, 5, and 14 through 32. At least one of the *Diffie-Hellman Groups* (DH) settings on the remote peer or client must match one the selections on the FortiGate. Failure to match one or more DH groups will result in failed negotiations. |
| **Local Port** | Enter the port number that the local VPN peer uses to transport traffic related to the specified service (protocol number). The range is from 0 to 65535. To specify all ports, select *All*, or enter `0`. |
| **Remote Port** | Enter the port number that the remote VPN peer uses to transport traffic related to the specified service (protocol number). To specify all ports, select *All*, or enter `0`. |
| **Protocol** | Enter the IP protocol number of the service. To specify all services, select *All*, or enter `0`. |
| **Auto-negotiate** | Select this option for the tunnel to be automatically renegotiated when the it expires. See Auto-negotiate on page 2731. |
| **Autokey Keep** **Alive** | Select this option for the tunnel to remain active when no data is being processed. |
| **Key Lifetime** | Select the method for determining when the phase 2 key expires: • *Seconds* • *Kilobytes* • *Both* Enter a corresponding value for *Seconds* and/or *Kilobytes* in the text boxes. If *Both* is selected, the key expires when either the time has passed or the number of kilobytes have been processed. |

### Quick mode selectors

Quick mode selectors determine which IP addresses can perform IKE negotiations to establish a tunnel. By only allowing authorized IP addresses access to the VPN tunnel, the network is more secure.

<!-- page 2731 -->

The default settings are as broad as possible: any IP address or configured address object using any protocol on any port.

While the dropdown menus for specifying an address also show address groups, the use of address groups may not be supported on a remote endpoint device that is not a FortiGate.

When configuring a quick mode selector for *Local Address* and *Remote Address*, valid options include IPv4 and IPv6 single addresses, subnets, or ranges.

There are some configurations that require specific selectors:

- The VPN peer is a third-party device that uses specific phase2 selectors.

- The FortiGate connects as a dialup client to another FortiGate, in which case (usually) you must specify a local IP address, IP address range, or subnet. However, this is not required if you are using dynamic routing and `mode-cfg`.

With FortiOS VPNs, your network has multiple layers of security, with quick mode selectors being an important line of defense:

- Routes guide traffic from one IP address to another.

- Phase 1 and phase 2 connection settings ensure there is a valid remote end point for the VPN tunnel that agrees on the encryption and parameters.

- Quick mode selectors allow IKE negotiations only for allowed peers.

- Security policies control which IP addresses can connect to the VPN.

- Security policies also control what protocols are allowed over the VPN along with any bandwidth limiting.

If you are editing an existing phase 2 configuration, the local address and remote address fields are unavailable if the tunnel has been configured to use firewall addresses as selectors. This option exists only in the CLI.

### Using the add-route option

Consider using the `add-route` option to add a route to a peer destination selector in phase 2 to automatically match the settings in phase 1.

**To configure add-route:**

```
config vpn ipsec {phase2 | phase2-interface}
    edit <name>
        set add-route {phase1 | enable | disable}
    next
end
```

### Auto-negotiate

By default, the phase 2 security association (SA) is not negotiated until a peer attempts to send data. The triggering packet and some subsequent packets are dropped until the SA is established. Applications normally resend this data, so there is no loss, but there might be a noticeable delay in response to the user.

<!-- page 2732 -->

If the tunnel goes down, the auto-negotiate feature (when enabled) attempts to re-establish the tunnel. Auto-negotiate initiates the phase 2 SA negotiation automatically, repeating every five seconds until the SA is established.

Automatically establishing the SA can be important for a dialup peer. It ensures that the VPN tunnel is available for peers at the server end to initiate traffic to the dialup peer. Otherwise, the VPN tunnel does not exist until the dialup peer initiates traffic.

**To configure auto-negotiate:**

```
config vpn ipsec phase2
    edit <phase2_name>
        set auto-negotiate enable
    next
end
```

### Installing dynamic selectors via auto-negotiate

The IPsec SA connect message generated is used to install dynamic selectors. These selectors can be installed via the auto-negotiate mechanism. When phase 2 has `auto-negotiate` enabled, and phase 1 has `mesh-selector-type` set to `subnet`, a new dynamic selector will be installed for each combination of source and destination subnets. Each dynamic selector will inherit the auto-negotiate option from the template selector and begin SA negotiation. Phase 2 selector sources from dialup clients will all establish SAs without traffic being initiated from the client subnets to the hub.

### DHCP

The `dhcp-ipsec` option lets the FortiGate assign VIP addresses to FortiClient dialup clients through a DHCP server or relay. This option is only available if the remote gateway in the phase 1 configuration is set to dialup user, and it only works in policy-based VPNs.

With `dhcp-ipsec`, the FortiGate dialup server acts as a proxy for FortiClient dialup clients that have VIP addresses on the subnet of the private network behind the FortiGate. In this case, the FortiGate dialup server acts as a proxy on the local private network for the FortiClient dialup client. A host on the network behind the dialup server issues an ARP request, corresponding to the device MAC address of the FortiClient host (when a remote server sends an ARP to the local FortiClient dialup client). The FortiGate then answers the ARP request on behalf of the FortiClient host, and then forwards the associated traffic to the FortiClient host through the tunnel.

Acting as a proxy prevents the VIP address assigned to the FortiClient dialup client from causing possible ARP broadcast problems—the normal and VIP addresses can confuse some network switches when two addresses have the same MAC address.

### ChaCha20 and Poly1305 AEAD cipher

In IKEv2 to support RFC 7634, the ChaCha20 and Poly1305 crypto algorithms can be used together as a combined mode AEAD cipher (like AES-GCM) in the `crypto_ftnt` cipher in `cipher_chacha20poly1305.c`:

<!-- page 2733 -->

```
config vpn ipsec phase2-interface
    edit <name>
        set phase1name <name>
        set proposal chacha20poly1305
    next
end
```

### AES-GCM for IKEv2 phase 1

In IKEv2 to support RFC 5282, the AEAD algorithm AES-GCM supports 128- and 256-bit variants:

```
config vpn ipsec phase2-interface
    edit <name>
        set phase1name <name>
        set proposal [aes128gcm | aes256gcm]
    next
end
```

## Post-Quantum readiness

- IPsec key retrieval with a QKD system on page 2733

- Post-Quantum Cryptography for IPsec key exchange on page 2738

- Applying hybrid QKD and PQC in IPsec key establishment on page 2746

### IPsec key retrieval with a QKD system

FortiGates support IPsec key retrieval with a quantum key distribution (QKD) system using the ETSI standardized API. A QKD server, which is also referred to as Key Management Entity (KME) or Key Management Server (KMS) is responsible for delivering quantum-generated cryptographic keys for FortiGate to use in IKE SAs.

This eliminates the Key Exchange and negotiation process by delivering keys directly for use for the IPSec SA (Security Association). This has the advantage of being quantum-safe, no longer depending on the DH key exchange, higher entropy and more resilience in case IKE negotiations is compromised. This also enhances efficiency in IPsec key management.

```
config vpn qkd
    edit <name>
        set server <string>
        set port <integer>
        set id <string>
        set peer <string>
        set certificate <certificate_name>
    next
end
```

<!-- page 2734 -->
| `server <string>` | Enter the IPv4, IPv6, or DNS address of the key management entity (KME). |
|---|---|
| `port <integer>` | Enter the port to connect to on the KME, 1 - 65535. |
| `id <string>` | Enter the quantum key distribution ID assigned by the KME. |
| `peer <string>` | Enter the peer or peer group to authenticate with the quantum key device's certificate. |
| `certificate <certificate_` `name>` | Enter the name of up to four certificates to offer to the KME. |

```
config ipsec phase1-interface
    edit <name>
        set qkd {disable | allow | require}
        set qkd-profile <profile>
    next
end
```

| `qkd {disable \| allow \|` `require}` | • `disable`: Do not use QKD server. • `allow`: Allowed but does not require the use of QKD server. • `require`: Requires the use of QKD server. |
|---|---|
| `qkd-profile <profile>` | Name of the profile created from `config vpn qkd`. |

When QKD is enabled, PFS (Perfect Forward Secrecy) is disabled, and DH Group cannot be configured in Phase 2.

### Example

In this example, a quantum key distribution (QKD) system is deployed to perform central IPsec key management. The FortiGates installed as security gateways will terminate large amount of IPsec tunnels.

<!-- page 2735 -->

**To configure IPsec key retrieval with a QKD system:**

**1.** Configure FGT-A: **a.** Configure the QKD profile:

```
config vpn qkd
    edit "qkd_1"
        set server "172.16.200.83"
        set port 8989
        set id "FGT-A"
        set peer "qkd"
        set certificate "FGT_qkd1"
    next
end
```

**b.** Configure the IPsec phase 1 interface settings:

```
config vpn ipsec phase1-interface
    edit "site1"
        set interface "wan1"
        set peertype any
        set net-device disable
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set qkd allow
        set qkd-profile "qkd_1"
        set remote-gw 173.1.1.1
        set psksecret **********
    next
end
```

**c.** Configure the IPsec phase 2 interface settings:

```
config vpn ipsec phase2-interface
    edit "site1"
        set phase1name "site1"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm
aes256gcm chacha20poly1305
    next
end
```

**2.** Configure FGT-D: **a.** Configure the QKD profile:

```
config vpn qkd
    edit "qkd_1"
        set server "172.16.200.83"
        set port 8989
        set id "FGT-D"
        set peer "qkd"
        set certificate "FGT_qkd3"
    next
end
```

<!-- page 2736 -->
**b.** Configure the IPsec phase 1 interface settings:

```
config vpn ipsec phase1-interface
    edit "site2"
        set interface "port25"
        set peertype any
        set net-device disable
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set qkd require
        set qkd-profile "qkd_1"
        set remote-gw 11.101.1.1
        set psksecret **********
    next
end
```

**c.** Configure the IPsec phase 2 interface settings:

```
config vpn ipsec phase2-interface
    edit "site2"
        set phase1name "site2"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm
aes256gcm chacha20poly1305
    next
end
```

**To verify the configuration:**

**1.** Generate traffic between PC1 and PC4. **2.** Run diagnostics on FGT-A: **a.** Verify the IPsec phase 1 interface status:

```
# diagnose vpn ike gateway list
vd: root/0
name: site1
version: 1
interface: wan1 17
addr: 11.101.1.1:500 -> 173.1.1.1:500
tun_id: 172.16.200.4/::172.16.200.4
remote_location: 0.0.0.0
network-id: 0
transport: UDP
created: 3s ago
peer-id: 173.1.1.1
peer-id-auth: no
IKE SA: created 1/1
                     established 1/1
                                      time 0/0/0 ms
IPsec SA: created 1/1
                       established 1/1
                                        time 30/30/30 ms
  id/spi: 21 ad7d995677250c7e/053f958ea7be66c8
  direction: initiator
  status: established 3-3s ago = 0ms
  proposal: aes128-sha256
  key: 5b198e1a431c20fb-c08135cf0c007704
  QKD: yes
  lifetime/rekey: 86400/86096
  DPD sent/recv: 00000000/00000000
  peer-id: 173.1.1.1
```

<!-- page 2737 -->
**b.** Verify the IPsec phase 2 tunnel status:

```
# diagnose vpn tunnel list
list all ipsec tunnel in vd 0
------------------------------------------------------
name=site1 ver=1 serial=2 11.101.1.1:0->173.1.1.1:0 tun_id=172.16.200.4 tun_
id6=::172.16.200.4 dst_mtu=1500 dpd-link=on weight=1
bound_if=17 lgwy=static/1 tun=intf mode=auto/1 encap=none/552 options[0228]=npu frag-rfc
run_state=0 role=primary accept_traffic=1 overlay_id=0
proxyid_num=1 child_num=0 refcnt=4 ilast=12 olast=11 ad=/0
stat: rxp=1 txp=2 rxb=84 txb=168
dpd: mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=0
natt: mode=none draft=0 interval=0 remote_port=0
fec: egress=0 ingress=0
proxyid=site1 proto=0 sa=1 ref=3 serial=2
  src: 0:0.0.0.0-255.255.255.255:0
  dst: 0:0.0.0.0-255.255.255.255:0
  SA:
       ref=6 options=10226 type=00 soft=0 mtu=1438 expire=42883/0B replaywin=2048
       seqno=3 esn=0 replaywin_lastseq=00000002 qat=0 rekey=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=42897/43200
  dec: spi=b2af532f esp=aes key=16 c1d5d17e6bdecd5b145f672a5054cde1
       ah=sha1 key=20 084f1c0fee48994f59a125606f9c757838dc2421
  enc: spi=3d14392a esp=aes key=16 66277c8cf2bdbd2d12a9d829dde356ad
       ah=sha1 key=20 fdbaa42cca5c3a9bffb1cf0fc74ff29a643a2b9f
  dec:pkts/bytes=1/84, enc:pkts/bytes=2/304
  npu_flag=03 npu_rgwy=173.1.1.1 npu_lgwy=11.101.1.1 npu_selid=4 dec_npuid=2 enc_npuid=2
```

The IPsec tunnel is up and traffic passes through. **c.** Verify the IKE debug messages:

```
  # diagnose debug application ike -1
  ...
  ike V=root:0:site1:site1: IPsec SA connect 17 11.101.1.1->173.1.1.1:0
  ike V=root:0:site1:site1: using existing connection
  ike V=root:0:site1:site1: config found
  ike V=root:0:site1:site1: IPsec SA connect 17 11.101.1.1->173.1.1.1:500 negotiating
  ike 0:site1:20:site1:22: QKD initiator request
  ike 0:site1:20:site1:22: QKD initiator key-id '4e0592fe-9568-11ee-97b8-5fb93000b0c2'
  ...
  ike V=root:0:site1:20:site1:22: add IPsec SA: SPIs=b2af532d/3d143928
  ike 0:site1:20:site1:22: IPsec SA dec spi b2af532d key 16:958EE561ABD2B6F0F4C6E042202F451E
  auth 20:4D694E6951ADB425A2A1C3261140957C9469A4DC
  ike 0:site1:20:site1:22: IPsec SA enc spi 3d143928 key 16:6016E26398B70E55A17EF73611B30028
  auth 20:357880E885F3ED23092233737B9FD0573DCB0D08
ike V=root:0:site1:20:site1:22: added IPsec SA: SPIs=b2af532d/3d143928
ike V=root:0:site1:20:site1:22: sending SNMP tunnel UP trap
```

<!-- page 2738 -->
**d.** Verify the statistics for qkd_1:

```
# diagnose vpn ike qkd qkd_1
client.count.fd: now 0
                        max 1
                               total 3
client.count.fp: now 0
                        max 1
                               total 3
client.count.mmap: now 2
                          max 2
                                 total 9
client.event: 4
client.retry: 0
client.cmd.request.initiator: 4
client.cmd.request.responder: 0
client.cmd.reply.initiator: 4
client.cmd.reply.responder: 0
server.boot.count: 3
server.boot.last.time: 4295388395
server.boot.last.ago: 247
server.stop.budget: 0
server.stop.error: 0
server.stop.auth.count: 0
server.cmd.reading: 7
server.cmd.read: 4
server.cmd.request.initiator: 4
server.cmd.request.responder: 0
server.cmd.reply.initiator: 4
server.cmd.reply.responder: 0
server.auth.request.sending.count: 4
server.auth.request.sending.last.time: 4295389413
server.auth.request.sending.last.ago: 237
server.auth.request.sent.count: 4
server.auth.request.sent.last.time: 4295389413
server.auth.request.sent.last.ago: 237
server.auth.reply.reading.count: 4
server.auth.reply.reading.last.time: 4295389413
server.auth.reply.reading.last.ago: 237
server.auth.reply.read.count: 4
server.auth.reply.read.last.time: 4295389413
server.auth.reply.read.last.ago: 237
server.dns.addrs:
server.curl.get.count: 4
server.curl.get.last.time: 4295389413
server.curl.get.last.ago: 237
server.curl.json.parse: 4
server.curl.json.parsed: 4
```

### Post-Quantum Cryptography for IPsec key exchange

IPsec key exchange supports Post-Quantum Cryptography (PQC) to enhance security with algorithms that protect against quantum computer attacks. This update ensures future-proof encryption and addresses vulnerabilities in traditional methods, aligning with upcoming security standards.

<!-- page 2739 -->

PQC in IPsec applies Hybrid Key Exchange per RFC 9370, which extends IKEv2 to perform multiple key exchanges in a single IKE SA establishment. It uses the IKE_INTERMEDIATE exchange from RFC 9242 to carry extra Key Exchanges (KEs) during initial SA setup. And it uses IKE_FOLLOWUP_KE for additional key exchanges when rekeying the IKE SA or creating additional child SAs in IKEv2 Phase 2.

In addition to the classic DH key exchange, one or more post quantum Key Exchange Mechanisms (KEMs), such as ML KEM (Kyber), BIKE, HQC and FRODO are supported. When configuring Phase1 VPN settings, choose up to three KE groups in each round of additional key exchanges. Choose up to seven rounds of additional key exchanges (for example, ADDKE1, ADDKE2, and so on).

While FortiOS allows users to specify various KE groups and mechanisms, only the following KE groups are standardized by NIST and are FIPS 203 compliant:

- ML-KEM-512

- ML-KEM-768

- ML-KEM-1024

FIPS 203, also known as the Module-Lattice-Based Key-Encapsulation Mechanism (ML-KEM) Standard, is a set of guidelines established by the National Institute of Standards and Technology (NIST). These guidelines specify the use of lattice-based cryptographic algorithms for key encapsulation mechanisms, which are crucial for secure communication in various applications.

The three parameter sets offer different levels of security and performance:

| **ML-KEM-512** | Provides a balance between security and efficiency, suitable for environments where moderate security is sufficient. |
|---|---|
| **ML-KEM-768** | Offers a higher level of security compared to ML-KEM-512, making it suitable for more sensitive applications. |
| **ML-KEM-1024** | Delivers the highest level of security among the three, ideal for highly sensitive data and critical applications. |

See FIPS203 and Module-Lattice-Based Key-Encapsulation Mechanism Standard for more information.

### CLI configuration

The following commands can be used to enable and configure PQC:

```
config vpn ipsec phase1-interface
    edit <name>
        set addke1 <option1>, <option2>, <option3>
        set addke2 <option1>, <option2>, <option3>
        set addke3 <option1>, <option2>, <option3>
        set addke4 <option1>, <option2>, <option3>
        set addke5 <option1>, <option2>, <option3>
        set addke6 <option1>, <option2>, <option3>
        set addke7 <option1>, <option2>, <option3>
        set childless-ike enable
    next
end
config vpn ipsec phase2-interface
    edit <name>
        set addke1 <option1>, <option2>, <option3>
        set addke2 <option1>, <option2>, <option3>
        set addke3 <option1>, <option2>, <option3>
        set addke4 <option1>, <option2>, <option3>
        set addke5 <option1>, <option2>, <option3>
        set addke6 <option1>, <option2>, <option3>
        set addke7 <option1>, <option2>, <option3>
    next
end
```

<!-- page 2740 -->
### Example

A financial institution uses IPsec VPN to move sensitive customer data, such as account numbers, social insurance numbers, and credit card information. The current encryption used is based on traditional algorithms, which could be vulnerable to attacks from quantum computers in the future. By implementing Post-Quantum Cryptography, the financial institution can ensure that their data remains secure even as technology advances, protecting themselves and their customers from potential breaches due to advancements in computing power. This ensures compliance with regulatory requirements and maintains customer trust.

**To enable PQC in the GUI:**

This is a site-to-site VPN setup. Only the new configuration is being demonstrated in the GUI for this example. For more information, see Basic site-to-site VPN with pre-shared key on page 2784.

**1.** Go to *VPN > VPN Tunnels*.

**2.** Double-click the VPN Tunnel to open it for editing. **3.** Scroll down to *Post Quantum Cryptography Additional Key Exchanges*, and click *Create new*.

<!-- page 2741 -->

**4.** Set *Transform  type*. Each transform type represents an additional round of KE exchange in addition to the DH group Key Exchange. A total of seven transform types can be created. **5.** For each *Transform  type*, select up to three *KE groups*, and click *OK*.

**6.** In *Phase 2 selectors*, click *Create new* and repeat the steps above.

<!-- page 2742 -->

**7.** Click *OK* to save the tunnel.

**To enable PQC key exchange for an IPsec tunnel in the CLI:**

**1.** Configure FGT-C:

```
config vpn ipsec phase1-interface
    edit "site_002"
        set interface "port1"
        set ike-version 2
        set peertype any
        set net-device disable
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set addke1 35 36 37
        set addke2 1083
        set childless-ike enable
        set transport auto
        set remote-gw 172.16.200.9
        set psksecret XXXXXX
    next
end
config vpn ipsec phase2-interface
    edit "site_002"
        set phase1name "site_002"
        set addke1 1090
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm
chacha20poly1305
    next
end
```

<!-- page 2743 -->
**2.** Configure FGT-D:

```
config vpn ipsec phase1-interface
    edit "site_001"
        set interface "port1"
        set ike-version 2
        set peertype any
        set net-device disable
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set addke1 35 36 37
        set addke2 1083
        set childless-ike enable
        set transport auto
        set remote-gw 172.16.200.8
        set psksecret XXXXXX
    next
end
config vpn ipsec phase2-interface
    edit "site_001"
        set phase1name "site_001"
        set addke1 1090
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm
chacha20poly1305
    next
end
```

**3.** Verify the IPsec VPN tunnel state on FGT-D:

```
#diagnose vpn ike gateway list
vd: root/0
name: site_001PPPPPP1
version: 2
interface: port1 9
addr: 172.16.200.9:500 -> 172.16.200.8:500
tun_id: 172.16.200.8/::172.16.200.8
remote_location: 0.0.0.0
network-id: 0
transport: UDP
created: 88s ago
peer-id: 172.16.200.8
peer-id-auth: no
pending-queue: 0
PPK: no
IKE SA: created 1/1
                     established 1/1
                                      time 0/0/0 ms
IPsec SA: created 1/1
                       established 1/1
                                        time 0/0/0 ms
  id/spi: 111 7316ebc639a46c4b/4be2fd15d7304333
  direction: responder
  status: established 88-88s ago = 0ms
  proposal: aes128-sha256
  child: no
  SK_ei: 5a81d7880641e298-3c6cd9753e62c482
  SK_er: b52ad6f1590ca132-86245f3df596eb32
  SK_ai: 00d051d432556218-5708374c8496c37e-aef06d7d0457bebd-506bd9034bdd1c30
  SK_ar: 15dac6f288163198-2c34b87dda107af7-6db98a53b29cf757-0d6d5b8020cc8d47
  PPK: no
  message-id sent/recv: 0/6
  QKD: no
  PQC-KEM (IKE): yes
  PQC-KEM (all IPsec): yes
  lifetime/rekey: 86400/86041
  DPD sent/recv: 00000000/00000000
  peer-id: 172.16.200.8
```

<!-- page 2744 -->
**4.** Verify the IKE debug output:

```
#diagnose debug enable
#diagnose debug application ike -1
ike V=root:0:site_002PPPPPP1:14: initiator received SA_INIT response
ike V=root:0:site_002PPPPPP1:14: processing notify type NAT_DETECTION_SOURCE_IP
ike V=root:0:site_002PPPPPP1:14: processing NAT-D payload
ike V=root:0:site_002PPPPPP1:14: NAT not
detected
ike V=root:0:site_002PPPPPP1:14: process NAT-D
ike V=root:0:site_002PPPPPP1:14: processing notify type NAT_DETECTION_DESTINATION_IP
ike V=root:0:site_002PPPPPP1:14: processing NAT-D payload
ike V=root:0:site_002PPPPPP1:14: NAT not
detected
ike V=root:0:site_002PPPPPP1:14: process NAT-D
ike V=root:0:site_002PPPPPP1:14: processing notify type FRAGMENTATION_SUPPORTED
ike V=root:0:site_002PPPPPP1:14: processing notify type CHILDLESS_IKEV2_SUPPORTED
ike V=root:0:site_002PPPPPP1:14: processing notify type INTERMEDIATE_EXCHANGE_SUPPORTED
ike V=root:0:site_002PPPPPP1:14: incoming proposal:
ike V=root:0:site_002PPPPPP1:14: proposal id = 1:
ike V=root:0:site_002PPPPPP1:14:
                                   protocol = IKEv2:
ike V=root:0:site_002PPPPPP1:14:
                                      encapsulation = IKEv2/none
ike V=root:0:site_002PPPPPP1:14:
                                         type=ENCR, val=AES_CBC (key_len = 128)
ike V=root:0:site_002PPPPPP1:14:
                                         type=INTEGR, val=AUTH_HMAC_SHA2_256_128
ike V=root:0:site_002PPPPPP1:14:
                                         type=PRF, val=PRF_HMAC_SHA2_256
ike V=root:0:site_002PPPPPP1:14:
                                         type=DH_GROUP, val=MODP2048.
ike V=root:0:site_002PPPPPP1:14:
                                         type=ADDKE1, val=ML-KEM-512.
ike V=root:0:site_002PPPPPP1:14:
                                         type=ADDKE2, val=FRODO L1.
ike V=root:0:site_002PPPPPP1:14: matched proposal id 1
ike V=root:0:site_002PPPPPP1:14: proposal id = 1:
ike V=root:0:site_002PPPPPP1:14:
                                   protocol = IKEv2:
ike V=root:0:site_002PPPPPP1:14:
                                      encapsulation = IKEv2/none
ike V=root:0:site_002PPPPPP1:14:
                                         type=ENCR, val=AES_CBC (key_len = 128)
ike V=root:0:site_002PPPPPP1:14:
                                         type=INTEGR, val=AUTH_HMAC_SHA2_256_128
ike V=root:0:site_002PPPPPP1:14:
                                         type=PRF, val=PRF_HMAC_SHA2_256
ike V=root:0:site_002PPPPPP1:14:
                                         type=DH_GROUP, val=MODP2048.
ike V=root:0:site_002PPPPPP1:14:
                                         type=ADDKE1, val=ML-KEM-512.
ike V=root:0:site_002PPPPPP1:14:
                                         type=ADDKE2, val=FRODO L1.
ike V=root:0:site_002PPPPPP1:14: lifetime=86400
ike V=root:0:site_002PPPPPP1:14: compute DH shared secret request pending
ike 0:site_002PPPPPP1:14: IKE SA 1d7b30eb8916377b/bcc3ac86051fd55c SK_ei
16:636BFFEC63FB7B02AC3C55CBC2A615ED
ike 0:site_002PPPPPP1:14: IKE SA 1d7b30eb8916377b/bcc3ac86051fd55c SK_er
16:EBA51E65F2E101A6922C728D8507B1D6
ike 0:site_002PPPPPP1:14: IKE SA 1d7b30eb8916377b/bcc3ac86051fd55c SK_ai
32:146F21B8D780175B7CF3C13475754B5296D11E0658695F77E7688C33681AA8A6
ike 0:site_002PPPPPP1:14: IKE SA 1d7b30eb8916377b/bcc3ac86051fd55c SK_ar
32:ADA3A9275B35CD2309B73FCE7A17AD0A75DC5F98A4D4FF008D7503CD6A69EA94
ike V=root:0:site_002PPPPPP1:14: initiator preparing INTERMEDIATE msg
ike V=root:0:site_002PPPPPP1:14: generating KE for group 35
ike 0:site_002PPPPPP1:14:
enc
ike V=root:0:site_002PPPPPP1:14: initiator received INTEREMDIATE response
ike V=root:0:site_002PPPPPP1:14: processing KE group 35
ike V=root:0:site_002PPPPPP1:14: KEM decapsulate okay
ike 0:site_002PPPPPP1:14: IKE SA 1d7b30eb8916377b/bcc3ac86051fd55c SK_ei
16:7D54A38F71768F91B32EA828521E56D7
ike 0:site_002PPPPPP1:14: IKE SA 1d7b30eb8916377b/bcc3ac86051fd55c SK_er
16:AC66EF35E670D558A5704519E348BFD2
ike 0:site_002PPPPPP1:14: IKE SA 1d7b30eb8916377b/bcc3ac86051fd55c SK_ai
32:39DED1A07EF0D0A37D2FA51AF478EC981E17D4092FA1DE3CF3A46EC8E28DD9E9
ike 0:site_002PPPPPP1:14: IKE SA 1d7b30eb8916377b/bcc3ac86051fd55c SK_ar
32:3E8BB857F90943DD289DDCDE742AC18DFBF0DA7590F9CEA5E413B02463BE4303
ike V=root:0:site_002PPPPPP1:14: initiator preparing INTERMEDIATE msg
ike V=root:0:site_002PPPPPP1:14: generating KE for group 1083
ike V=root:0:site_002PPPPPP1:14: splitting payload len=9624 into 10 fragments
ike V=root:0:site_002PPPPPP1:14:site_002:17: phase2 matched by subset
ike V=root:0:site_002PPPPPP1:14:site_002:17: accepted proposal:
ike V=root:0:site_002PPPPPP1:14:site_002:17: TSr_0 0:10.1.100.0-10.1.100.255:0
ike V=root:0:site_002PPPPPP1:14:site_002:17: TSi_0 0:10.1.200.0-10.1.200.255:0
ike V=root:0:site_002PPPPPP1:14:site_002:17: autokey
ike V=root:0:site_002PPPPPP1:14:site_002:17: incoming child SA proposal:
ike V=root:0:site_002PPPPPP1:14:site_002:17: proposal id = 1:
ike V=root:0:site_002PPPPPP1:14:site_002:17:
                                               protocol = ESP:
ike V=root:0:site_002PPPPPP1:14:site_002:17:
                                                 encapsulation = TUNNEL
ike V=root:0:site_002PPPPPP1:14:site_002:17:
                                                    type=ENCR, val=AES_CBC (key_len = 128)
ike V=root:0:site_002PPPPPP1:14:site_002:17:
                                                    type=INTEGR, val=SHA
ike V=root:0:site_002PPPPPP1:14:site_002:17:
                                                    type=DH_GROUP, val=MODP2048
ike V=root:0:site_002PPPPPP1:14:site_002:17:
                                                    type=ESN, val=NO
ike V=root:0:site_002PPPPPP1:14:site_002:17:
                                                    type=ADDKE1, val=BIKE L3.
ike V=root:0:site_002PPPPPP1:14:site_002:17:
                                                    type=ADDKE1, val=BIKE L5.
ike V=root:0:site_002PPPPPP1:14:site_002:17:
                                                    type=ADDKE1, val=HQC128.
ike V=root:0:site_002PPPPPP1:14:site_002:17:
                                                    type=ADDKE1, val=HQC192.
ike V=root:0:site_002PPPPPP1:14:site_002:17:
                                                    type=ADDKE1, val=HQC256.
ike V=root:0:site_002PPPPPP1:14:site_002:17:
                                                    type=ADDKE1, val=1090.
ike V=root:0:site_002PPPPPP1:14:site_002:17: matched proposal id 1
ike V=root:0:site_002PPPPPP1:14:site_002:17: proposal id = 1:
ike V=root:0:site_002PPPPPP1:14:site_002:17:
                                               protocol = ESP:
ike V=root:0:site_002PPPPPP1:14:site_002:17:
                                                 encapsulation = TUNNEL
ike V=root:0:site_002PPPPPP1:14:site_002:17:
                                                    type=ENCR, val=AES_CBC (key_len = 128)
ike V=root:0:site_002PPPPPP1:14:site_002:17:
                                                    type=INTEGR, val=SHA
ike V=root:0:site_002PPPPPP1:14:site_002:17:
                                                    type=DH_GROUP, val=MODP2048
ike V=root:0:site_002PPPPPP1:14:site_002:17:
                                                    type=ESN, val=NO
ike V=root:0:site_002PPPPPP1:14:site_002:17:
                                                    type=ADDKE1, val=BIKE L3.
ike V=root:0:site_002PPPPPP1:14:site_002:17:
                                                    type=ADDKE1, val=BIKE L5.
ike V=root:0:site_002PPPPPP1:14:site_002:17:
                                                    type=ADDKE1, val=HQC128.
ike V=root:0:site_002PPPPPP1:14:site_002:17:
                                                    type=ADDKE1, val=HQC192.
ike V=root:0:site_002PPPPPP1:14:site_002:17:
                                                    type=ADDKE1, val=HQC256.
ike V=root:0:site_002PPPPPP1:14:site_002:17:
                                                    type=ADDKE1, val=1090.
ike V=root:0:site_002PPPPPP1:14:site_002:17: lifetime=43200
ike V=root:0:site_002PPPPPP1:14:site_002:17: ADDKE negotiated
ike V=root:0:site_002PPPPPP1:17: initiator preparing FOLLOWUP_KE message (CHILD_SA)
ike V=root:0:site_002PPPPPP1:17: construct KE grp (1090) payload
ike V=root:0:site_002PPPPPP1:14: splitting payload len=3103 into 3 fragments
```

<!-- page 2746 -->
### Applying hybrid QKD and PQC in IPsec key establishment

Independently, Quantum Key Distribution (IPsec key retrieval with a QKD system) and Post-Quantum Cryptography (Post-Quantum Cryptography for IPsec key exchange) can be used to secure the IPsec tunnel against future quantum threats. Together, FortiGate also supports the hybrid approach of applying QKD and PQC and Diffie-Hellman Exchange (DHE) together.

This allows you to mix keys from QKD, PQC, and traditional Diffie-Hellman (DH) key exchange in establishing the IKE SA and IPsec SA, ensuring robust security and defense-in-depth. By combining different types of keys, users can achieve maximum resilience against potential threats.

This feature can be used in environments handling highly sensitive data, necessitating the highest level of security. For example, a financial institution might use this feature in its network infrastructure to secure communications between different system components. This ensures that even if one key exchange method is compromised, the other methods will still provide secure communication.

```
config ipsec phase1-interface
    edit <name>
        set qkd {disable | allow | require}
        set qkd-profile <profile>
        set qkd-hybrid {disable | allow | require}
    next
end
```

| `qkd-hybrid {disable \|` `allow \| require}` | • `disable`: Do not use QKD hybrid keys. • `allow`: Allowed but do not require the use of QKD hybrid keys. • `require`: Require the use of QKD hybrid keys. |
|---|---|

<!-- page 2747 -->

### Example

**To configure IPsec key establishment with a QKD and PQC keys together by CLI:**

**1.** Configure FGT-A **a.** Configure the QKD profile:

```
config vpn qkd
    edit "qkdtest"
        set server "10.1.100.9"
        set port 8989
        set id "123456"
        set peer "qkdtest"
    next
end
```

**b.** Configure the IPsec phase1 interface:

```
config vpn ipsec phase1-interface
    edit "test_qkd"
        set interface "port9"
        set peertype any
        set net-device disable
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set dhgrp 21
        set addke1 1080
        set qkd require
        set qkd-hybrid require
        set qkd-profile "qkdtest"
        set remote-gw 173.1.1.1
        set psksecret **********
    next
end
```

**c.** Configure the IPsec phase2 interface :

```
config vpn ipsec phase2-interface
    edit "test_qkd"
        set phase1name "test_qkd"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm
aes256gcm chacha20poly1305
        set dhgrp 20 21
        set addke1 35
    next
end
```

<!-- page 2748 -->
**2.** Configure FGT-D **a.** Configure the QKD profile:

```
config vpn qkd
    edit "qkdtest"
        set server "10.1.100.9"
        set port 8989
        set id "123456"
        set peer "qkdtest"
    next
end
```

**b.** Configure the IPsec phase1 interface:

```
config vpn ipsec phase1-interface
    edit "test_qkd"
        set interface "test_qkd"
        set peertype any
        set net-device disable
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set dhgrp 21
        set addke1 1080
        set qkd require
        set qkd-hybrid require
        set qkd-profile "qkdtest"
        set remote-gw 11.101.1.1
        set psksecret **********
    next
end
```

**c.** Configure the IPsec phase2 interface :

```
config vpn ipsec phase2-interface
    edit "test_qkd"
        set phase1name "test_qkd"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm
aes256gcm chacha20poly1305
        set dhgrp 20 21
        set addke1 35
    next
end
```

**To verify the configuration on FGT-A:**

**1.** Generate traffic between PC1 and PC4. **2.** Verify the IPsec phase1 interface status:

<!-- page 2749 -->

```
# diagnose vpn ike gateway list
vd: root/0
name: test_qkd
version: 2
interface: port9 15
addr: 11.101.1.1:500 -> 173.1.1.1:500
tun_id: 173.1.1.1/::173.1.1.1
remote_location: 0.0.0.0
network-id: 0
transport: UDP
created: 1557s ago
peer-id: 173.1.1.1
peer-id-auth: no
pending-queue: 0
PPK: no
IKE SA: created 1/18
                      established 1/18
                                        time 0/2/10 ms
IPsec SA: created 1/33
                        established 1/18
                                          time 0/16/20 ms
  id/spi: 67 bc882e536cbc7f1d/ede854f1e0dc71bb
  direction: responder
  status: established 17-17s ago = 0ms
  proposal: aes128-sha256
  child: yes
  SK_ei: 4e415c84e086e980-059f1be89239ec30
  SK_er: fb14db5b3718dad4-e7f5158308ba00c0
  SK_ai: 8894937bd4e66304-a5c64941dc08d544-c7d725408247cfc4-489a292a3fb44b51
  SK_ar: 0bbf85dcd9daaa1b-1f1e04318b69aaae-befc871e40f9ab4c-0d005f0f980a3d60
  message-id sent/recv: 0/1
  QKD: yes
  PQC-KEM (IKE): yes
  PQC-KEM (all IPsec): yes
  lifetime/rekey: 86400/86112
  DPD sent/recv: 00000000/00000000
  peer-id: 173.1.1.1
```

**3.** Verify the IPsec phase2 interface status:

```
# diagnose vpn tunnel list
list all ipsec tunnel in vd 0
------------------------------------------------------
name=test_qkd ver=2 serial=1 11.101.1.1:0->173.1.1.1:0 nexthop=11.101.1.2 tun_id=173.1.1.1
tun_id6=::173.1.1.1 status=up dst_mtu=1500 weight=1
bound_if=15 real_if=15 lgwy=static/1 tun=intf mode=auto/1 encap=none/552 options[0228]=npu
frag-rfc
          run_state=0 role=primary accept_traffic=1 overlay_id=0
proxyid_num=1 child_num=0 refcnt=3 ilast=1270 olast=1270 ad=/0
stat: rxp=69 txp=70 rxb=10420 txb=5880
dpd: mode=off
natt: mode=none draft=0 interval=0 remote_port=0
fec: egress=0 ingress=0
proxyid=test_qkd proto=0 sa=1 ref=2 serial=2 auto-negotiate
  src: 0:0.0.0.0-255.255.255.255:0
  dst: 0:0.0.0.0-255.255.255.255:0
  SA:
       ref=6 options=18227 type=00 soft=0 mtu=1438 expire=3297/0B replaywin=2048
       seqno=1 esn=0 replaywin_lastseq=00000000 qat=0 rekey=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=3329/3600
  dec: spi=450287b6 esp=aes key=16 42551cf97c77fb110f44574e0b33b36a
       ah=sha1 key=20 640b627fb80f4342a488349bdd35437db381640c
  enc: spi=a8a6afc3 esp=aes key=16 238c43ac7ee569c20ba5861fb8336c9a
       ah=sha1 key=20 d1226a16bfecb186148aafbce42a5da34e246afb
  dec:pkts/bytes=0/0, enc:pkts/bytes=0/0
  npu_flag=03 npu_rgwy=173.1.1.1 npu_lgwy=11.101.1.1 npu_selid=1 dec_npuid=1 enc_npuid=1
```

<!-- page 2750 -->
**4.** Verify IKE debug messages on:

```
# diagnose debug application ike -1
...
ike V=root:0:64555dc0381b820e/0000000000000000:70: received notify type USE_QKD
ike V=root:0:64555dc0381b820e/0000000000000000:70: received notify type INTERMEDIATE_EXCHANGE_
SUPPORTED
ike V=root:0:64555dc0381b820e/0000000000000000:70: incoming proposal:
ike V=root:0:64555dc0381b820e/0000000000000000:70: proposal id = 1:
ike V=root:0:64555dc0381b820e/0000000000000000:70:
                                                    protocol = IKEv2:
ike V=root:0:64555dc0381b820e/0000000000000000:70:
                                                       encapsulation = IKEv2/none
ike V=root:0:64555dc0381b820e/0000000000000000:70:
                                                          type=ENCR, val=AES_CBC (key_len =
128)
ike V=root:0:64555dc0381b820e/0000000000000000:70:
                                                          type=INTEGR, val=AUTH_HMAC_SHA2_
256_128
ike V=root:0:64555dc0381b820e/0000000000000000:70:
                                                          type=PRF, val=PRF_HMAC_SHA2_256
ike V=root:0:64555dc0381b820e/0000000000000000:70:
                                                          type=DH_GROUP, val=ECP521.
ike V=root:0:64555dc0381b820e/0000000000000000:70:
                                                          type=ADDKE1, val=KYBER512.
...
ike V=root:0:test_qkd:70: process NAT-D
ike V=root:0:test_qkd:70: processing notify type FRAGMENTATION_SUPPORTED
ike V=root:0:test_qkd:70: processing notify type USE_QKD
ike V=root:0:test_qkd:70: responder preparing SA_INIT msg
...
ike V=root:0:test_qkd:70: responder received INTEREMDIATE msg
ike V=root:0:test_qkd:70: processing KE group 1080
ike V=root:0:test_qkd:70: KEM encapsulate okay
ike V=root:0:test_qkd:70: responder INTERMEDIATE send
ike V=root:0:test_qkd:70: construct KE (1080) payload
...
ike V=root:0:test_qkd:73: received followup-ke request
ike V=root:0:test_qkd:73: responder received FOLLOWUP_KE msg
ike V=root:0:test_qkd:73: processing notify type ADDITIONAL_KEY_EXCHANGE
ike V=root:0:test_qkd:73: received ADDKE notify link data size (len=4)
ike V=root:0:test_qkd:73: FOLLOWUP_KE continuation for IKE SA
1d5770c3f3044565/b2cb648b2f8e064d
ike V=root:0:test_qkd:74: KEM encapsulate okay
ike V=root:0:test_qkd:74: responder preparing IKE SA FOLLOWUP_KE message
ike V=root:0:test_qkd:74: construct KE grp (1080) payload
...
ike V=root:0:test_qkd:74::80: QKD responder request '49d2bff4-0e61-11f0-8e8b-6bdf091987ab'
ike V=root:0:test_qkd:74::80: QKD responder key-id '49d2bff4-0e61-11f0-8e8b-6bdf091987ab'
ike V=root:0:test_qkd:74:80: peer proposal:
ike V=root:0:test_qkd:74:80: TSi_0 0:0.0.0.0-255.255.255.255:0
ike V=root:0:test_qkd:74:80: TSr_0 0:0.0.0.0-255.255.255.255:0
ike V=root:0:test_qkd:74:test_qkd:80: comparing selectors
ike V=root:0:test_qkd:74:test_qkd:80: matched by rfc-rule-2
ike V=root:0:test_qkd:74:test_qkd:80: phase2 matched by subset
ike V=root:0:test_qkd:74:test_qkd:80: accepted proposal:
ike V=root:0:test_qkd:74:test_qkd:80: TSi_0 0:0.0.0.0-255.255.255.255:0
ike V=root:0:test_qkd:74:test_qkd:80: TSr_0 0:0.0.0.0-255.255.255.255:0
ike V=root:0:test_qkd:74:test_qkd:80: autokey
ike V=root:0:test_qkd:74:test_qkd:80: incoming child SA proposal:
ike V=root:0:test_qkd:74:test_qkd:80: proposal id = 1:
ike V=root:0:test_qkd:74:test_qkd:80:
                                        protocol = ESP:
ike V=root:0:test_qkd:74:test_qkd:80:
                                           encapsulation = TUNNEL
ike V=root:0:test_qkd:74:test_qkd:80:
                                              type=ENCR, val=AES_CBC (key_len = 128)
ike V=root:0:test_qkd:74:test_qkd:80:
                                              type=INTEGR, val=SHA
ike V=root:0:test_qkd:74:test_qkd:80:
                                              type=DH_GROUP, val=ECP384
ike V=root:0:test_qkd:74:test_qkd:80:
                                              type=DH_GROUP, val=ECP521
ike V=root:0:test_qkd:74:test_qkd:80:
                                              type=ESN, val=NO
ike V=root:0:test_qkd:74:test_qkd:80:
                                              type=ADDKE1, val=ML-KEM-512.
...
ike V=root:0:test_qkd:74:test_qkd:80: ADDKE negotiated
...
ike V=root:0:test_qkd:74: responder received FOLLOWUP_KE msg
ike V=root:0:test_qkd:74: processing notify type ADDITIONAL_KEY_EXCHANGE
ike V=root:0:test_qkd:74: received ADDKE notify link data size (len=4)
ike V=root:0:test_qkd:74: FOLLOWUP_KE continuation for IPsec SA bc870245/c9afa6a8
ike V=root:0:test_qkd:80: KEM encapsulate okay
ike V=root:0:test_qkd:80: responder preparing CHILD SA FOLLOWUP_KE message
ike V=root:0:test_qkd:80: construct KE grp (35) payload
```

<!-- page 2751 -->
**5.** Verify the statistics of QKD profile:

```
# diagnose vpn ike qkd qkdtest
ike.qkd.server.dns.addrs:
ike.qkd.server.curl.initiator.error.request.send.count: 10
ike.qkd.server.curl.initiator.error.request.send.last.ticks: 4295033761
ike.qkd.server.curl.initiator.error.request.send.last.ago: 1986
ike.qkd.server.curl.initiator.error.request.send.last.local: 2025-04-01 06:12:40 +1200
ike.qkd.server.curl.initiator.error.request.send.last.utc: 2025-03-31 18:12:40
ike.qkd.server.curl.initiator.error.request.send.value: 7
ike.qkd.server.curl.inflight: now 0
                                     max 2
                                            total 48
ike.qkd.server.curl.ssl.verify.count: 3952
ike.qkd.server.curl.ssl.verify.last.ticks: 4295231030
ike.qkd.server.curl.ssl.verify.last.ago: 13
ike.qkd.server.curl.ssl.verify.last.local: 2025-04-01 06:45:33 +1200
ike.qkd.server.curl.ssl.verify.last.utc: 2025-03-31 18:45:33
```

<!-- page 2752 -->
## VPN security policies

This section explains how to specify the source and destination IP addresses of traffic transmitted through an IPsec VPN, and how to define appropriate security policies.

### Topology

### Defining policy addresses

In a gateway-to-gateway, hub-and-spoke, dynamic DNS, redundant tunnel, or transparent configuration, you need to define a policy address for the private IP address of the network behind the remote VPN peer (for example, `192.168.10.0/255.255.255.0` or `192.168.10.0/24`).

In a peer-to-peer configuration, you need to define a policy address for the private IP address of a server or host behind the remote VPN peer (for example, `172.16.5.1/255.255.255.255`, `172.16.5.1/32`, or `172.16.5.1`).

For a FortiGate dialup server in a dialup-client or internet-browsing configuration, the source IP should reflect the IP addresses of the dialup clients:

### Defining security policies

Policy-based and route-based VPNs require different security policies.

- A policy-based VPN requires an IPsec policy. You specify the interface to the private network, the interface to the remote peer and the VPN tunnel. A single policy can enable traffic inbound, outbound, or in both directions.

- A route-based VPN requires an accept policy for each direction. For the source and destination interfaces, you specify the interface to the private network and the virtual IPsec interface (phase 1 configuration) of the VPN. The IPsec interface is the destination interface for the outbound policy and the source interface for the inbound policy. One security policy must be configured for each direction of each VPN interface.

<!-- page 2753 -->

If the policy that grants the VPN connection is limited to certain services, DHCP must be included, otherwise the client will not be able to retrieve a lease from the FortiGate’s (IPsec) DHCP server because the DHCP request (coming out of the tunnel) will be blocked.

### Policy-based VPN

An IPsec policy enables the transmission and reception of encrypted packets, specifies the permitted direction of VPN traffic, and selects the VPN tunnel. In most cases, a single policy is needed to control both inbound and outbound IP traffic through a VPN tunnel. For a detailed example, see Policy-based IPsec tunnel on page 2821. Be aware of the following before creating an IPsec policy.

**Allow traffic to be initiated from the remote site**

Policies specify which IP addresses can initiate a tunnel. By default, traffic from the local private network initiates the tunnel. When the *Allow traffic to be initiated from the remote site* option is selected, traffic from a dialup client, or a computer on a remote network, initiates the tunnel. Both can be enabled at the same time for bi-directional initiation of the tunnel.

**Outbound and inbound NAT**

When a FortiGate operates in NAT mode, you can enable inbound or outbound NAT. Outbound NAT may be performed on outbound encrypted packets or IP packets in order to change their source address before they are sent through the tunnel. Inbound NAT is performed to intercept and decrypt emerging IP packets from the tunnel.

By default, these options are not selected in security policies and can only be set through the CLI.

**Defining multiple IPsec policies for the same tunnel**

You must define at least one IPsec policy for each VPN tunnel. If the same remote server or client requires access to more than one network behind a local FortiGate, the FortiGate must be configured with an IPsec policy for each network. Multiple policies may be required to configure redundant connections to a remote destination or control access to different services at different times.

To ensure a secure connection, the FortiGate must evaluate policies with *Action* set to *IPsec* before *ACCEPT* and *DENY*. Because the FortiGate unit reads policies starting at the top of the list, you must move all IPsec policies to the top of the list, and be sure to reorder your multiple IPsec policies that apply to the tunnel so that specific constraints can be evaluated before general constraints. If you create two equivalent IPsec policies for two different tunnels, the system will select the correct policy based on the specified source and destination addresses.

Adding multiple IPsec policies for the same VPN tunnel can cause conflicts if the policies specify similar source and destination addresses, but have different settings for the same service. When policies overlap in this manner, the system may apply the wrong IPsec policy or the tunnel may fail.

<!-- page 2754 -->

### Route-based VPN

When you define a route-based VPN, you create a virtual IPsec interface on the physical interface that connects to the remote peer. You create ordinary accept policies to enable traffic between the IPsec interface and the interface that connects to the private network. This makes configuration simpler than for policy-based VPNs.

**To configure policies for a route-based VPN:**

**1.** Go to *Policy & Objects > Firewall Policy*. **2.** Click *Create New* and define an *ACCEPT* policy to permit communication between the local private network and the private network behind the remote peer and enter these settings in particular:

| **Name** | Enter a name for the security policy. |
|---|---|
| **Incoming Interface** | Select the interface that connects to the private network behind this FortiGate. |
| **Outgoing Interface** | Select the IPsec interface you configured. |
| **Source** | Select the address name you defined for the private network behind this FortiGate. |
| **Destination** | Select the address name you defined for the private network behind the remote peer. |
| **Action** | Select *ACCEPT*. |
| **NAT** | Disable *NAT*. |

**3.** Click *OK*. To permit the remote client to initiate communication, you need to define a security policy for communication in that direction. **4.** Click *Create New* and enter these settings in particular:

| **Name** | Enter a name for the security policy. |
|---|---|
| **Incoming Interface** | Select the IPsec interface you configured. |
| **Outgoing Interface** | Select the interface that connects to the private network behind this FortiGate. |
| **Source** | Select the address name you defined for the private network behind the remote peer. |
| **Destination** | Select the address name you defined for the private network behind this FortiGate. |
| **Action** | Select *ACCEPT*. |
| **NAT** | Disable *NAT*. |

**5.** Click *OK*.

<!-- page 2755 -->

## Encryption algorithms

This topic provides a brief introduction to IPsec phase 1 and phase 2 encryption algorithms and includes the following sections:

- IKEv2 phase 1 encryption algorithm

- IKEv2 phase 2 encryption algorithm

- IKEv1 phase 1 encryption algorithm

- IKEv1 phase 2 encryption algorithm

- HMAC settings

### IKEv2 phase 1 encryption algorithm

The default encryption algorithm is:

```
aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384 chacha20poly1305-prfsha256
```

While MD5 and SHA1 may be configurable, they are not recommended.

DES is a symmetric-key algorithm, which means the same key is used for encrypting and decrypting data. FortiOS supports the following; however, they are not recommended:

- des-md5

- des-sha1

- des-sha256

- des-sha384

- des-sha512

3DES applies the DES algorithm three times to each data. FortiOS supports the following; however, they are not recommended.

- 3des-md5

- 3des-sha1

- 3des-sha256

- 3des-sha384

- 3des-sha512

AES is a symmetric-key algorithm with different key lengths (128, 192, and 256 bits). FortiOS supports:

- aes128-md5*

- aes128-sha1*

- aes128-sha256

- aes128-sha384

- aes128-sha512

- aes128gcm-prfsha1

- aes128gcm-prfsha256

- aes128gcm-prfsha384

- aes128gcm-prfsha512

- aes192-md5*

<!-- page 2756 -->

- aes192-sha1*

- aes192-sha256

- aes192-sha384

- aes192-sha512

- aes256-md5*

- aes256-sha1*

- aes256-sha256

- aes256-sha384

- aes256-sha512

- aes256gcm-prfsha1

- aes256gcm-prfsha256

- aes256gcm-prfsha384

- aes256gcm-prfsha512

*Not recommended

The ARIA algorithm is based on AES with different key lengths (128, 192, and 256 bits). FortiOS supports:

- aria128-md5*

- aria128-sha1*

- aria128-sha256

- aria128-sha384

- aria128-sha512

- aria192-md5*

- aria192-sha1*

- aria192-sha256

- aria192-sha384

- aria192-sha512

- aria256-md5*

- aria256-sha1*

- aria256-sha256

- aria256-sha384

- aria256-sha512

*Not recommended

With the chacha20poly1305 encryption algorithm, FortiOS supports:

- chacha20poly1305-prfsha1

- chacha20poly1305-prfsha256

- chacha20poly1305-prfsha384

- chacha20poly1305-prfsha512

SEED is a symmetric-key algorithm. FortiOS supports:

- seed128-md5*

- seed128-sha1*

- seed128-sha256

- seed128-sha384

<!-- page 2757 -->

- seed128-sha512

*Not recommended

Suite-B is a set of AES encryption with ICV in GCM mode. IPsec traffic can be offloaded on NP6XLite and NP7 platforms. They cannot be offloaded on other NP6 processors and below. CP9 supports Suite-B offloading, otherwise packets are encrypted and decrypted by software. FortiOS supports:

- suite-b-gcm-128

- suite-b-gcm-256

See Network processors (NP7, NP7Lite, NP6, NP6XLite, and NP6Lite) and Content processors (CP10, CP9, CP9XLite, CP9Lite) in the Hardware Acceleration guide for more information.

### IKEv2 phase 2 encryption algorithm

The default encryption algorithm is:

```
aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305
```

With null encryption, IPsec traffic can offload NPU/CP. FortiOS supports the following, however, they are not recommended:

- null-md5

- null-sha1

- null-sha256

- null-sha384

- null-sha512

With the DES encryption algorithm, IPsec traffic can offload NPU/CP. FortiOS supports the following, however, they are not recommended:

- des-null

- des-md5

- des-sha1

- des-sha256

- des-sha384

- des-sha512

With the 3DES encryption algorithm, IPsec traffic can offload NPU/CP. FortiOS supports the following, however, they are not recommended:

- 3des-null

- 3des-md5

- 3des-sha1

- 3des-sha256

- 3des-sha384

- 3des-sha512

With the AES encryption algorithm, IPsec traffic can offload NPU/CP. FortiOS supports:

- aes128-null*

- aes128-md5*

<!-- page 2758 -->

- aes128-sha1*

- aes128-sha256

- aes128-sha384

- aes128-sha512

- aes192-null*

- aes192-md5*

- aes192-sha1*

- aes192-sha256

- aes192-sha384

- aes192-sha512

- aes256-null*

- aes256-md5*

- aes256-sha1*

- aes256-sha256

- aes256-sha384

- aes256-sha512

*Not recommended

NP7 and NP6XLite can offload the AESGCM encryption algorithm for IPsec traffic. CP9 supports AESGCM offloading. FortiOS supports:

- aes128gcm

- aes256gcm

With the chacha20poly1305 encryption algorithm, IPsec traffic **cannot** offload NPU/CP. FortiOS supports:

- chacha20poly1305

With the ARIA encryption algorithm, IPsec traffic **cannot** offload NPU/CP. FortiOS supports:

- aria128-null*

- aria128-md5*

- aria128-sha1*

- aria128-sha256

- aria128-sha384

- aria128-sha512

- aria192-null*

- aria192-md5*

- aria192-sha1*

- aria192-sha256

- aria192-sha384

- aria192-sha512

- aria256-null*

- aria256-md5*

- aria256-sha1*

- aria256-sha256

- aria256-sha384

<!-- page 2759 -->

- aria256-sha512

*Not recommended

With the SEED encryption algorithm, IPsec traffic **cannot** offload NPU/CP. FortiOS supports:

- seed-null*

- seed-md5*

- seed-sha1*

- seed-sha256

- seed-sha384

- seed-sha512

*Not recommended

### Post-Quantum Cryptography (PQC) algorithm for IKEv2

The following PQC key exchange mechanisms and cryptographic algorithms are supported:

| ml-kem-512 | ML-KEM-512. Module-Lattice-Based Key-Encapsulation Mechanism. |
|---|---|
| ml-kem-768 | ML-KEM-768. |
| ml-kem-1024 | ML-KEM-1024. |
| frodo-l1 | FRODO L1. Frodo-KEM Level 1 |
| frodo-l3 | FRODO L3. |
| frodo-l5 | FRODO L5. |
| bike-l1 | BIKE L1. Bit Flipping Key Encapsulation Level 1 |
| bike-l3 | BIKE L3. |
| bike-l5 | BIKE L5. |

### IKEv1 phase 1 encryption algorithm

The default encryption algorithm is:

```
aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
```

While MD5 and SHA1 may be configurable, they are not recommended.

DES is a symmetric-key algorithm, which means the same key is used for encrypting and decrypting data. FortiOS supports the following, however, they are not recommended:

- des-md5

- des-sha1

- des-sha256

- des-sha384

- des-sha512

<!-- page 2760 -->

3DES applies the DES algorithm three times to each data. FortiOS supports the following, however, they are not recommended:

- 3des-md5

- 3des-sha1

- 3des-sha256

- 3des-sha384

- 3des-sha512

AES is a symmetric-key algorithm with different key lengths (128, 192, and 256 bits). FortiOS supports:

- aes128-md5*

- aes128-sha1*

- aes128-sha256

- aes128-sha384

- aes128-sha512

- aes192-md5*

- aes192-sha1

- aes192-sha256

- aes192-sha384

- aes192-sha512

- aes256-md5*

- aes256-sha1*

- aes256-sha256

- aes256-sha384

- aes256-sha512

*Not recommended

The ARIA algorithm is based on AES with different key lengths (128, 192, and 256 bits). FortiOS supports the following from the CLI only:

- aria128-md5*

- aria128-sha1*

- aria128-sha256

- aria128-sha384

- aria128-sha512

- aria192-md5*

- aria192-sha1*

- aria192-sha256

- aria192-sha384

- aria192-sha512

- aria256-md5*

- aria256-sha1*

- aria256-sha256

- aria256-sha384

- aria256-sha512

<!-- page 2761 -->

*Not recommended

SEED is a symmetric-key algorithm. FortiOS supports:

- seed128-md5*

- seed128-sha1*

- seed128-sha256

- seed128-sha384

- seed128-sha512

*Not recommended

Suite-B is a set of AES encryption with ICV in GCM mode. IPsec traffic can be offloaded on NP6XLite and NP7 platforms. They cannot be offloaded on other NP6 processors and below. CP9 supports Suite-B offloading, otherwise packets are encrypted and decrypted by software. FortiOS supports:

- suite-b-gcm-128

- suite-b-gcm-256

See Network processors (NP7, NP7Lite, NP6, NP6XLite, and NP6Lite) and Content processors (CP10, CP9, CP9XLite, CP9Lite) in the Hardware Acceleration guide for more information.

### IKEv1 phase 2 encryption algorithm

The default encryption algorithm is:

```
aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305
```

With null encryption, IPsec traffic can offload NPU/CP. FortiOS supports the following, however, they are not recommended:

- null-md5

- null-sha1

- null-sha256

- null-sha384

- null-sha512

With the DES encryption algorithm, IPsec traffic can offload NPU/CP. FortiOS supports the following, however, they are not recommended:

- des-null

- des-md5

- des-sha1

- des-sha256

- des-sha384

- des-sha512

With the 3DES encryption algorithm, IPsec traffic can offload NPU/CP. FortiOS supports the following, however, they are not recommended:

- 3des-null

- 3des-md5

- 3des-sha1

<!-- page 2762 -->

- 3des-sha256

- 3des-sha384

- 3des-sha512

With the AES encryption algorithm, IPsec traffic can offload NPU/CP. FortiOS supports:

- aes128-null*

- aes128-md5*

- aes128-sha1*

- aes128-sha256

- aes128-sha384

- aes128-sha512

- aes192-null*

- aes192-md5*

- aes192-sha1*

- aes192-sha256

- aes192-sha384

- aes192-sha512

- aes256-null*

- aes256-md5*

- aes256-sha1*

- aes256-sha256

- aes256-sha384

- aes256-sha512

*Not recommended

With the AESGCM encryption algorithm, IPsec traffic **cannot** offload NPU/CP. FortiOS supports:

- aes128gcm

- aes256gcm

With the chacha20poly1305 encryption algorithm, IPsec traffic **cannot** offload NPU/CP. FortiOS supports:

- chacha20poly1305

With the ARIA encryption algorithm, IPsec traffic **cannot** offload NPU/CP. FortiOS supports:

- aria128-null*

- aria128-md5*

- aria128-sha1*

- aria128-sha256

- aria128-sha384

- aria128-sha512

- aria192-null*

- aria192-md5*

- aria192-sha1*

- aria192-sha256

- aria192-sha384

<!-- page 2763 -->

- aria192-sha512

- aria256-null*

- aria256-md5*

- aria256-sha1*

- aria256-sha256

- aria256-sha384

- aria256-sha512

*Not recommended

With the SEED encryption algorithm, IPsec traffic **cannot** offload NPU/CP. FortiOS supports:

- seed-null*

- seed-md5*

- seed-sha1*

- seed-sha256

- seed-sha384

- seed-sha512

*Not recommended

### HMAC settings

The FortiGate uses the HMAC based on the authentication proposal that is chosen in phase 1 or phase 2 of the IPsec configuration. Each proposal consists of the encryption-hash pair (such as 3des-sha256). The FortiGate matches the most secure proposal to negotiate with the peer.

**To view the chosen proposal and the HMAC hash used:**

```
# diagnose vpn ike gateway list
vd: root/0
name: MPLS
version: 1
interface: port1 3
addr: 192.168.2.5:500 -> 10.10.10.1:500
tun_id: 10.10.10.1
virtual-interface-addr: 172.31.0.2 -> 172.31.0.1
created: 1015820s ago
IKE SA: created 1/13 established 1/13 time 10/1626/21010 ms
IPsec SA: created 1/24 established 1/24 time 0/11/30 ms
  id/spi: 124 43b087dae99f7733/6a8473e58cd8990a
  direction: responder
  status: established 68693-68693s ago = 10ms
  proposal: 3des-sha256
  key: e0fa6ab8dc509b33-aa2cc549999b1823-c3cb9c337432646e
  lifetime/rekey: 86400/17436
  DPD sent/recv: 000001e1/00000000
```

<!-- page 2764 -->
## Blocking unwanted IKE negotiations and ESP packets with a local-in policy

It is not unusual to receive IPsec connection attempts or malicious IKE packets from all over the internet. Malicious parties use these probes to try to establish an IPsec tunnel in order to gain access to your private network. A good way to prevent this is to use local-in policies to deny such traffic.

Sometimes there are malicious attempts using crafted invalid ESP packets. These invalid attempts are automatically blocked by the FOS IPsec local-in handler when it checks the SPI value against the SAs of existing tunnels. The IPsec local-in handler processes the packet instead of the firewall's local-in handler. So when these attempts are blocked, you will notice an `unknown SPI` message in your VPN logs instead of being silently blocked by your local-in policy. These log messages are rate limited.

**Sample log and alert email**

```
Message meets Alert condition
date=2020-08-11 time=09:28:40 devname=toSite1 devid=FGT60Fxxxxxxxxxx logid="0101037131"
type="event" subtype="vpn" level="error" vd="root" eventtime=1597163320747963100 tz="-0700"
logdesc="IPsec ESP" msg="IPsec ESP" action="error" remip=131.62.25.102 locip=192.157.116.88
remport=40601 locport=500 outintf="wan1" cookies="N/A" user="N/A" group="N/A" xauthuser="N/A"
xauthgroup="N/A" assignip=N/A vpntunnel="N/A" status="esp_error" error_num="Received ESP packet
with unknown SPI." spi="f6c9e2x1" seq="02000400"
```

The ESP packet handling process has the detection of unknown ESP packets enabled by default. You can disable the detection of unknown ESP packets using the `detect-unknown-esp` command.

**To configure unknown ESP packet detection:**

```
config system settings
    set detect-unknown-esp {enable | disable}
end
```

Note that invalid SPIs may not always indicate malicious activity. For example, the SPI may not match during rekey, or when one unit flushes its tunnel SAs. Administrators should collect as much information as possible before making a conclusion.

**To block undesirable IPsec connection attempts and IKE packets using a local-in policy:**

**1.** Configure an address group that excludes legitimate IPs:

```
config firewall addrgrp
    edit "All_exceptions"
        set member "all"
        set exclude enable
        set exclude-member "remote-vpn"
    next
end
```

**2.** Create a local-in policy that blocks IKE traffic from the address group:

<!-- page 2765 -->

```
config firewall local-in-policy
    edit 1
        set intf "wan1"
        set srcaddr "All_exceptions"
        set dstaddr "all"
        set service "IKE"
        set schedule "always"
    next
end
```

The default action is deny.

**3.** Verify the traffic blocked by the local-in policy:

```
# diagnose debug flow filter dport 500
# diagnose debug flow trace start 10
# diagnose debug enable
id=20085 trace_id=290 func=print_pkt_detail line=5588 msg="vd-root:0 received a packet
(proto=17, 10.10.10.13:500->10.10.10.1:500) from wan1. "
id=20085 trace_id=290 func=init_ip_session_common line=5760 msg="allocate a new session-
003442e7"
id=20085 trace_id=290 func=vf_ip_route_input_common line=2598 msg="find a route: flag=84000000
gw-10.10.10.1 via root"
id=20085 trace_id=290 func=fw_local_in_handler line=430 msg="iprope_in_check() check failed on
policy 1, drop"
```

## Configurable UDP port for IKE

Some ISPs block UDP port 500 or UDP port 4500, preventing an IPsec VPN from being negotiated and established. FortiOS allows the IKE port to be changed to an alternate UDP port to work around this restriction. Additionally, up to three extra UDP ports can be configured to receive IKE negotiations simultaneously. These ports are automatically added to the local-in policy so that IKE traffic can pass through the firewall without manual policy configuration.

Even if the IKE port is changed, FortiGate will continue to listen on UDP port 50 and 4500, per RFC requirements.

**To set the IKE port:**

```
config system settings
    set ike-port <integer>
end
```

<!-- page 2766 -->
| **Command** | **Description** |
|---|---|
| `ike-port <integer>` | UDP port for IKE/IPsec traffic (1024 - 65535, default = 500, special = 500 and 443). |

**To set the IKE extra port:**

```
config system settings
    set ike-extra-ports <value> [<value>] [<value>]
end
```

| **Command** | **Description** |
|---|---|
| `ike-extra-ports <value>` `[<value>] [<value>]` | Additional UDP ports to listen on for IKE negotiations, beyond ports 500 and 4500 (1024 - 65535, special = 443). Cannot be set to 500 or 4500. Cannot overlap with `ike-port`. |

### Example 1: site-to-site VPN without NAT

In this example, the IKE port is set to 6000 on the two site-to-site VPN gateways. There is no NAT between the VPN gateways, but the ISP has blocked UDP port 500. A site-to-site VPN is established using the defined IKE port.

**To set the IKE port:**

```
config system settings
    set ike-port 6000
end
```

**To configure and check the site-to-site VPN:**

**1.** Configure the phase1 and phase2 interfaces:

```
config vpn ipsec phase1-interface
    edit "s2s"
        set interface "port27"
        set ike-version 2
        set peertype any
        set net-device disable
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set wizard-type static-fortigate
        set remote-gw 11.101.1.1
        set psksecret **********
    next
end
config vpn ipsec phase2-interface
    edit "s2s"
        set phase1name "s2s"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm
chacha20poly1305
        set src-addr-type name
        set dst-addr-type name
        set src-name "s2s_local"
        set dst-name "s2s_remote"
    next
end
```

<!-- page 2767 -->
**2.** Check the IKE gateway list and confirm that the specified port is used:

```
# diagnose vpn ike gateway list
vd: root/0
name: s2s
version: 2
interface: port27 17
addr: 173.1.1.1:6000 -> 11.101.1.1:6000
tun_id: 11.101.1.1
remote_location: 0.0.0.0
created: 194s ago
PPK: no
IKE SA: created 1/2
                     established 1/2
                                      time 0/4500/9000 ms
IPsec SA: created 1/2
                       established 1/2
                                        time 0/4500/9000 ms
...
```

**3.** Check the VPN tunnel list:

```
# diagnose vpn tunnel list
list all ipsec tunnel in vd 0
------------------------------------------------------
name=s2s ver=2 serial=1 173.1.1.1:6000->11.101.1.1:6000 tun_id=11.101.1.1 dst_mtu=1500 dpd-
link=on remote_location=0.0.0.0 weight=1
bound_if=17 lgwy=static/1 tun=tunnel/15 mode=auto/1 encap=none/520 options[0208]=npu frag-rfc
run_state=0 accept_traffic=1 overlay_id=0
...
```

### Example 2: dialup VPN with NAT

In this example, the IKE port is set to 5000 on the VPN gateway and the dialup peer. The dialup peer is behind NAT, so NAT traversal (NAT-T) is used. The ISP blocks both UDP port 500 and UDP port 4500. The VPN connection is initiated on UDP port 5000 from the dialup VPN client and remains on port 5000 since NAT-T floating to 4500 is only required when the IKE port is 500.

**To set the IKE port:**

```
config system settings
    set ike-port 5000
end
```

<!-- page 2768 -->
**To configure and check the dialup VPN with NAT:**

**1.** Configure the phase1 and phase2 interfaces:

```
config vpn ipsec phase1-interface
    edit "server"
        set type dynamic
        set interface "port27"
        set ike-version 2
        set peertype any
        set net-device disable
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set dpd on-idle
        set wizard-type static-fortigate
        set psksecret **********
        set dpd-retryinterval 60
    next
end
config vpn ipsec phase2-interface
    edit "server"
        set phase1name "server"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm
chacha20poly1305
        set src-addr-type name
        set dst-addr-type name
        set src-name "server_local"
        set dst-name "server_remote"
    next
end
```

**2.** Check the IKE gateway list and confirm that the specified port is used:

```
# diagnose vpn ike gateway list
vd: root/0
name: server_0
version: 2
interface: port27 17
addr: 173.1.1.1:5000 -> 173.1.1.2:65416
tun_id: 173.1.1.2
remote_location: 0.0.0.0
created: 90s ago
nat: peer
PPK: no
IKE SA: created 1/1
                     established 1/1
                                      time 0/0/0 ms
IPsec SA: created 1/1
                       established 1/1
                                        time 0/0/0 ms
...
```

**3.** Check the VPN tunnel list:

```
# diagnose vpn tunnel list
list all ipsec tunnel in vd 0
------------------------------------------------------
name=server_0 ver=2 serial=a 173.1.1.1:5000->173.1.1.2:65416 tun_id=173.1.1.2 dst_mtu=1500
dpd-link=on remote_location=0.0.0.0 weight=1
bound_if=17 lgwy=static/1 tun=tunnel/15 mode=dial_inst/3 encap=none/904 options[0388]=npu
rgwy-chg rport-chg frag-rfc
                             run_state=0 accept_traffic=1 overlay_id=0
...
```

<!-- page 2769 -->
## IPsec VPN IP address assignments

When a user disconnects from a VPN tunnel, it is not always desirable for the released IP address to be used immediately. In IPsec VPN, IP addresses can held for the specified delay interval before being released back into the pool for assignment. The first-available address assignment method is still used.

### Example

In this example, two PCs connect to the VPN. The IP address reuse delay interval is used to prevent a released address from being reused for at least four minutes. After the interval elapses, the IP address becomes available to clients again. Dual stack address assignment (both IPv4 and IPv6) is used.

**To configure IPsec VPN with an IP address reuse delay interval:**

**1.** Configure the IPsec phase1 interface, setting the IP address reuse delay interval to 240 seconds:

```
config vpn ipsec phase1-interface
    edit "FCT"
        set type dynamic
        set interface "port27"
        set mode aggressive
        set peertype any
        set net-device disable
        set mode-cfg enable
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set wizard-type dialup-forticlient
        set xauthtype auto
        set authusrgrp "local-group"
        set ipv4-start-ip 10.20.1.1
        set ipv4-end-ip 10.20.1.100
        set dns-mode auto
        set ipv4-split-include "FCT_split"
        set ipv6-start-ip 2001::1
        set ipv6-end-ip 2001::2
        set ip-delay-interval 240
        set save-password enable
        set psksecret **********
    next
end
```

<!-- page 2770 -->
**2.** Configure the IPsec phase2 interface:

```
config vpn ipsec phase2-interface
    edit "FCT"
        set phase1name "FCT"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm
chacha20poly1305
    next
    edit "FCT6"
        set phase1name "FCT"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm
chacha20poly1305
        set src-addr-type subnet6
        set dst-addr-type subnet6
    next
end
```

**To test the results:**

**1.** Connect to the VPN with FortiClient 1 on PC1 then check the assigned IP address:

```
# diagnose vpn ike gateway list
vd: root/0
name: FCT_0
version: 1
interface: port27 17
addr: 173.1.1.1:4500 -> 173.1.1.2:60417
tun_id: 173.1.1.2
remote_location: 0.0.0.0
virtual-interface-addr: 169.254.1.1 -> 169.254.1.1
created: 14s ago
xauth-user: userc
2FA: no
FortiClient UID: 7C0897D80C8E4B6DAC775DD6B0F93BAA
assigned IPv4 address: 10.20.1.1/255.255.255.255
assigned IPv6 address: 2001::1/128
nat: peer
IKE SA: created 1/1
                     established 1/1
                                      time 100/100/100 ms
IPsec SA: created 2/2
                       established 2/2
                                        time 0/5/10 ms
  id/spi: 2 66140ba3e38b9b07/b64668f110ca4a48
  direction: responder
  status: established 14-14s ago = 100ms
  proposal: aes256-sha256
  key: 356637ee6e9a9cb5-fade432c09efb8aa-54be307fc1eeeab5-6e4b9ef19f98d5fa
  lifetime/rekey: 86400/86115
  DPD sent/recv: 00000000/00000394
```

<!-- page 2771 -->
**2.** Disconnect FortiClient 1 and connect with FortiClient 2. The IP address assigned to FortiClient 1 is not released to the pool, and a different IP address is assigned to FortiClient 2:

```
# diagnose vpn ike gateway list
vd: root/0
name: FCT_0
version: 1
interface: port27 17
addr: 173.1.1.1:4500 -> 173.1.1.2:64916
tun_id: 173.1.1.2
remote_location: 0.0.0.0
virtual-interface-addr: 169.254.1.1 -> 169.254.1.1
created: 6s ago
xauth-user: usera
2FA: no
FortiClient UID: EAF90E297393456AB546A041066C0720
assigned IPv4 address: 10.20.1.2/255.255.255.255
assigned IPv6 address: 2001::2/128
nat: peer
IKE SA: created 1/1
                     established 1/1
                                      time 110/110/110 ms
IPsec SA: created 2/2
                       established 2/2
                                        time 0/5/10 ms
  id/spi: 3 b25141d5a915e67e/b32decdb8cf98318
  direction: responder
  status: established 6-6s ago = 110ms
  proposal: aes256-sha256
  key: 374ab753f3207ea0-83496b5cb24b5a8d-c51da1fd505cf3a4-727884839897808a
  lifetime/rekey: 86400/86123
  DPD sent/recv: 00000000/00000453
```

**3.** Wait for 240 seconds, then disconnect and reconnect FortiClient 2. The IP address previously assigned to FortiClient 1 has been released back to the pool, and is assigned to FortiClient 2:

```
# diagnose vpn ike gateway list
vd: root/0
name: FCT_0
version: 1
interface: port27 17
addr: 173.1.1.1:4500 -> 173.1.1.2:64916
tun_id: 173.1.1.2
remote_location: 0.0.0.0
virtual-interface-addr: 169.254.1.1 -> 169.254.1.1
created: 20s ago
xauth-user: usera
2FA: no
FortiClient UID: EAF90E297393456AB546A041066C0720
assigned IPv4 address: 10.20.1.1/255.255.255.255
assigned IPv6 address: 2001::1/128
nat: peer
IKE SA: created 1/1
                     established 1/1
                                      time 100/100/100 ms
IPsec SA: created 2/2
                       established 2/2
                                        time 0/0/0 ms
  id/spi: 4 fb1fbad0c12f5476/aa06a2de76964f63
  direction: responder
  status: established 20-20s ago = 100ms
  proposal: aes256-sha256
  key: af43f1bb876dc79c-16448592fe608dc3-f251746d71b2c35d-c848e8c03bf738e9
  lifetime/rekey: 86400/86109
  DPD sent/recv: 00000000/000000a9
```

<!-- page 2772 -->
Instead of waiting for 240 seconds, you can instead use the `diagnose vpn ike` `gateway flush` command to release the previously used IP addresses back into the pool.

## Renaming IPsec tunnels

IPsec tunnels can be renamed. When you rename an IPsec tunnel, all references to the tunnel, such as routing and policies, are automatically updated to reflect the new name.

```
config vpn ipsec phase1-interface
    rename <string> to <string>
end
```

In this example, the IPsec tunnel named *tofgtd* is renamed to *tofgtd-New*, and all associated references are updated.

**To rename an IPsec tunnel in the GUI:**

**1.** Go to *VPN > IPsec Tunnels* and double-click an IPsec tunnel to open it for editing. In this example, the IPsec tunnel name is *tofgtd*.

<!-- page 2773 -->

**2.** In the *Name* box, type a new name, and click *OK*. The IPsec tunnel is renamed, and all associated references are updated. In this example, the IPsec tunnel is renamed to *tofgtd-New*.

**3.** Check the associated references: In this example, all associated references show the new IPsec tunnel name of *tofgtd-New*.

- Go to *Network > Interfaces* to see that the interface references the new IPsec tunnel name.

- Go to *Network > Static Routes* to see that the static route references the new IPsec tunnel name.

- Go to *Policy & Objects > Firewall Policy* to see that the policy references the new IPsec tunnel name

<!-- page 2774 -->

**To rename an IPsec tunnel in the CLI:**

**1.** Rename the IPsec tunnel. In this example, the IPsec tunnel named *tofgtd* is renamed to *tofgtd-New*:

```
config vpn ipsec phase1-interface
    rename tofgtd to tofgtd-New
end
```

**2.** Show the configuration to confirm that the IPsec tunnel was renamed. In this example, the IPsec tunnel was renamed to *tofgtd-New*:

```
show
config vpn ipsec phase1-interface
    edit "tofgtd-New"
        set interface "port3"
        set peertype any
        set net-device disable
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set dpd disable
        set remote-gw 173.1.1.1
        ...
    next
end
```

**3.** Check the associated references. In this example, all associated references show the new IPsec tunnel name of *tofgtd-New*. Confirm that the interfaces reference the new IPsec tunnel name:

- 

```
config router
static
show
config router static
    edit 3
        set dst 192.168.5.0 255.255.255.0
        set device "tofgtd-New"
    next
end
```

Confirm that the static route references the new IPsec tunnel name:

- 

```
config system
interface
show
    edit "tofgtd-New"
    ....
end
```

Confirm that the policies references the new IPsec tunnel name:

- 

```
config firewall
policy
show
config firewall policy
    edit 1
        set uuid 802c6c2e-8368-51ee-bf40-6c3c32da1024
        set srcintf "port2"
        set dstintf "tofgtd-New"
        set action accept
        ...
    next
    edit 2
        set uuid 80d136aa-8368-51ee-cc52-b0b06306fb80
        set srcintf "tofgtd-New"
        set dstintf "port2"
        set action accept
        ...
    next
end
```

<!-- page 2775 -->
## Encapsulate ESP packets within TCP headers

FortiOS supports encapsulation of IKE and ESP packets within Transmission Control Protocol (TCP) headers, in accordance with RFC 8229. This allows IKE & ESP packets to be assigned a TCP port number that enables them to traverse over carrier networks where direct IPsec traffic is blocked or impeded by carrier-grade NAT. This standards-based TCP encapsulation method is also supported across multiple vendors, ensuring that you can maintain a secure and efficient network, while also having the flexibility to choose the hardware that aligns best with your requirements.

This feature only works with IKE version 2, and it does not support ADVPN or NPU offloading.

You can choose between a standards-based (RFC 8229) or Fortinet-proprietary method to encapsulate IKE and ESP traffic within TCP headers, depending on your deployment requirements. This table can help you determine the appropriate encapsulation method based on your VPN scenario:

| **Encapsulation method** | **Dialup IPsec VPN** **using FortiClient** | **IPsec VPN between** **FortiGate to FortiGate** | **IPsec VPN between** **FortiGate and 3rd** **party device** |
|---|---|---|---|
| Fortinet propriety (`fortinet-esp` enabled) | Not supported | Supported. See Example on page 2777. | Not supported |
| RFC 8229 compliant (`fortinet-esp` disabled) | Supported. For example, see Dialup IPsec VPN using custom TCP port on page 2942. | Supported. | Supported. |

<!-- page 2776 -->

**To configure TCP encapsulation for IPsec VPN:**

```
config vpn ipsec phase1-interface
    edit <name>
        set ike-version 2
        set transport {auto | udp | tcp}
        set fortinet-esp {enable | disable}
        set fallback-tcp-threshold <integer>
    next
end
```

| **Option** | **Description** |
|---|---|
| `transport {udp \| udp-` `fallback-tcp \| tcp}` | Set the IKE transport protocol: • `auto`: use UDP transport for IKE and ESP, with automatic fallback to TCP transport if UDP attempt fails for timeout threshold. • `udp`: use UDP transport for IKE and ESP. • `tcp`: use TCP transport for IKE and ESP. |
| `fortinet-esp {enable \|` `disable}` | The Fortinet propriety feature is designed to offload IPsec VPN traffic to Fortinet’s NP (Network Processor) ASICs to improve performance. This command enables or disables encapsulation of ESP (Encapsulating Security Payload) packets within non-standard TCP headers. • `disable`: Encapsulates ESP packets using standard TCP headers. This is the default option. • `enable`: Encapsulates ESP packets using non-standard TCP headers. This feature is not supported in the following scenarios: • When FortiGate is configured as Dialup IPsec VPN server for remote access when using FortiClient as dialup client. • In multi-vendor environments that use TCP encapsulation for ESP packets. Make sure that this setting is disabled for these two scenarios to ensure uninterrupted ESP packet flow encapsulated within standard TCP headers. |
| `fallback-tcp-threshold` `<integer>` | Set the timeout before IKE/IPsec traffic falls back to TCP, in seconds (1 - 300, default = 15). |

**To configure a custom TCP port for IKE/IPsec traffic:**

By default, FortiGate encapsulates IKE and ESP traffic within TCP header using TCP port 4500. If required, the TCP port number can be customized to use a different port, based on network requirements or to avoid conflicts.

```
config system settings
    set ike-tcp-port <port>
end
```

<!-- page 2777 -->
| **Option** | **Description** |
|---|---|
| `ike-tcp-port <port>` | Set the TCP port for IKE/IPsec traffic (1 - 65535, default = 4500). By default, IKE listens on port 4500 when `ike-tcp-port` is configured as 4500. If `ike-tcp-port` is configured on any other port, the IKE daemon listens on port 4500 and port 11443 while traffic enters on the `ike-tcp-` `port` and redirects to port 11443. |

When using TCP port 443 for IKE/IPsec traffic, GUI access can be affected for interfaces that are bound to an IPsec tunnel when the GUI admin port is also using port 443. To ensure continued functionality, change either the IKE/IPsec port or the administrative access port. See GUI warnings for IKE-TCP port conflicts on page 2782.

**To change the administrative access port:**

```
config system global
    set admin-sport <port>
end
```

| `admin-sport <port>` | Set the administrative access port for HTTPS (1 - 65535, default = 443). |
|---|---|

For port conflicts with ZTNA and Agentless VPN, ZTNA and Agentless VPN will take precedence. To avoid any port conflicts with other services, review the FortiOS Ports guide for other incoming ports used on the FortiGate.

### Example

In this example, IPsec VPN crosses over a carrier network and UDP packets are not allowed.

<!-- page 2778 -->

**To encapsulate ESP packets within TCP headers:**

**1.** On each FortiGate, configure the IKE TCP port setting:

```
config system settings
    set ike-tcp-port 1443
end
```

**2.** Disable anti-replay in the global settings on the FGT_B (NAT) FortiGate (see step 7 for more information):

```
config system global
    set anti-replay disable
    set hostname "FGT-B"
end
```

**3.** Configure the FGT_A (spoke) FortiGate. **a.** Configure the IPsec phase 1 settings:

```
config vpn ipsec phase1-interface
    edit "spoke"
        set interface "wan1"
        set ike-version 2
        set peertype any
        set net-device disable
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set transport tcp
        set fortinet-esp enable
        set remote-gw 173.1.1.1
        set psksecret **********
    next
end
```

<!-- page 2779 -->
**b.** Configure the IPsec phase 2 settings:

```
config vpn ipsec phase2-interface
    edit "spoke"
        set phase1name "spoke"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm
aes256gcm chacha20poly1305
        set src-subnet 10.1.100.0 255.255.255.0
    next
end
```

IKE and ESP will be encapsulated into TCP, and ESP packets encapsulated into a non-standard TCP header. **4.** Configure the FGT_C (spoke) FortiGate. **a.** Configure the IPsec phase 1 settings:

```
config vpn ipsec phase1-interface
    edit "Spoke"
        set interface "wan1"
        set ike-version 2
        set peertype any
        set net-device disable
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set transport auto
        set fortinet-esp enable
        set auto-transport-threshold 10
        set remote-gw 173.1.1.1
        set psksecret **********
    next
end
```

**b.** Configure the IPsec phase 2 settings:

```
config vpn ipsec phase2-interface
    edit "Spoke"
        set phase1name "Spoke"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm
aes256gcm chacha20poly1305
        set src-subnet 192.168.4.0 255.255.255.0
    next
end
```

IKE will use UDP encapsulation first. If it fails to establish in 10 seconds, it will fall back to TCP. ESP packets are encapsulated into a non-standard TCP header. **5.** Configure the FGT_D (hub) FortiGate.

<!-- page 2780 -->

**a.** Configure the IPsec phase 1 settings:

```
config vpn ipsec phase1-interface
    edit "Hub"
        set type dynamic
        set interface "port25"
        set ike-version 2
        set peertype any
        set net-device disable
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set dpd on-idle
        set transport tcp
        set fortinet-esp enable
        set psksecret **********
        set dpd-retryinterval 60
    next
end
```

**b.** Configure the IPsec phase 2 settings:

```
config vpn ipsec phase2-interface
    edit "Hub"
        set phase1name "Hub"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm
aes256gcm chacha20poly1305
    next
end
```

**6.** Verify the IPsec VPN tunnel state on FGT_D (hub):

```
# diagnose vpn ike gateway list
vd: root/0
name: Hub_0
version: 2
interface: port25 33
addr: 173.1.1.1:1443 -> 173.1.1.2:23496
tun_id: 173.1.1.2/::10.0.0.4
remote_location: 0.0.0.0
network-id: 0
transport: TCP
created: 733s ago
peer-id: 11.101.1.1
peer-id-auth: no
nat: peer
PPK: no
IKE SA: created 1/1
                     established 1/1
                                      time 0/0/0 ms
IPsec SA: created 1/1
                       established 1/1
                                        time 0/0/0 ms
  id/spi: 3 f050ac7a151a3b31/3b46b71108eea2e2
  direction: responder
  status: established 733-733s ago = 0ms
  proposal: aes128-sha256
  child: no
  SK_ei: 619dfbeb679345f7-531692a72da85727
  SK_er: 5b6a1625b2ce71cf-13b339289ca99b9d
  SK_ai: a61818128c0d5390-b6d15cf9eb58e0f6-4e8c552e6265387b-4f79dc3acdd5d092
  SK_ar: 64fb56b13ee65bd2-6ea1fb268b3ffad9-818c8e4d302a1176-c8978a8ce91d9856
  PPK: no
  message-id sent/recv: 11/2
  QKD: no
  lifetime/rekey: 86400/85396
  DPD sent/recv: 0000000c/0000000c
  peer-id: 11.101.1.1
vd: root/0
name: Hub_2
version: 2
interface: port25 33
addr: 173.1.1.1:1443 -> 173.1.1.2:12186
tun_id: 10.0.0.4/::10.0.0.6
remote_location: 0.0.0.0
network-id: 0
transport: TCP
created: 645s ago
peer-id: 172.16.200.3
peer-id-auth: no
nat: peer
PPK: no
IKE SA: created 1/1
                     established 1/1
                                      time 0/0/0 ms
IPsec SA: created 1/1
                       established 1/1
                                        time 0/0/0 ms
  id/spi: 17 7eb5a40cd324d2fc/f04fec6d8d77d996
  direction: responder
  status: established 645-645s ago = 0ms
  proposal: aes128-sha256
  child: no
  SK_ei: c1fe2027086b046b-0f15c6e2d25a255d
  SK_er: 3eac9a73b4dd2961-900c0af7f0e18abf
  SK_ai: e21ca3934cca7a85-af425d12baf40693-0c30e3f6d98a6a7d-273b33cc49155092
  SK_ar: 1bef95d13784e8e1-9894c1b3628e158a-3cbfe4f7a730d9de-c9150844e3ff2002
  PPK: no
  message-id sent/recv: 10/2
  QKD: no
  lifetime/rekey: 86400/85484
  DPD sent/recv: 0000000b/0000000b
  peer-id: 172.16.200.3
```

<!-- page 2781 -->
**7.** Verify the ESP packets sniffed on the NAT device.

<!-- page 2782 -->

In the packet capture, ESP packets are encapsulated into TCP ACK packets with the same sequence number. This is why anti-replay must be disabled on the NAT FortiGate.

## GUI warnings for IKE-TCP port conflicts

For FortiOS 7.6.1 and above, TCP port 443 is used by default to encapsulate ESP packets within TCP headers. See Encapsulate ESP packets within TCP headers on page 2775 for more information.

Starting in FortiOS 7.6.3, if administrators assign port 443 for HTTPS administrative access on an interface that is also bound to an IPsec tunnel, FortiOS will display a warning indicating that HTTPS access on that port will no longer be available. This is because port 443 is also used for IKE over TCP, and in such cases, IKE takes precedence over HTTPS, resulting in the loss of GUI access on that interface.

The default IKE-TCP value of port 443 is only applicable to new FortiGate configurations with FortiOS 7.6.1 and above. If FortiOS is upgraded to 7.6.1 and above, the `ike-tcp-port` value from before the upgrade is retained. Furthermore, by default IKE listens on port 4500 when `ike-tcp-port` is configured as 4500. If `ike-tcp-port` is configured on any other port, the IKE daemon listens on port 4500 and port 11443 while traffic enters on the `ike-tcp-port` and redirects to port 11443. Therefore, when the `ike-tcp-port` is set to 443 by default, do not use port 443, 11443, or 4500 for HTTPS GUI access.

Warnings that may appear include the following:

- In *System > Settings*, a warning is displayed for the *Administrator Settings > HTTPS port* field when the entered HTTPS port conflicts with the IKE-TCP port.

- In *VPN > VPN Tunnels*, a warning is displayed for the *Network > Interfaces* field when the HTTPS port conflicts with IKE-TCP port and the selected port has HTTPS allow access.

<!-- page 2783 -->

- In *VPN > VPN Tunnels*, a warning is displayed in the *Local Site > Outgoing interface that binds to tunnel* field when the HTTPS port conflicts with IKE-TCP port and the selected port has HTTPS allow access.

- In *Security Fabric > Security Rating*, a *Security Posture* failure is flagged for the *HTTPS Port Conflict with* *IKE Port* check, indicating a configuration issue. Likewise, a *Security Ratings Insights* recommendation is listed. This occurs when the HTTPS port conflicts with the IKE port.

<!-- page 2784 -->
