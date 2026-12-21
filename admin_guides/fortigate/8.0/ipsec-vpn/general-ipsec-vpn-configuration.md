---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "IPsec VPN"
title: "General IPsec VPN configuration"
pages: [3144, 3263]
---

# General IPsec VPN configuration

<!-- page 3144 -->

The following sections provide instructions on general IPsec VPN configurations:

- Network topologies on page 3145

- Phase 1 configuration on page 3145

- Phase 2 configuration on page 3184

- Post-Quantum readiness on page 3210

- VPN security policies on page 3246

- Blocking unwanted IKE negotiations and ESP packets with a local-in policy on page 3258

- Configurable UDP port for IKE on page 3192

- Renaming IPsec tunnels on page 3260

<!-- page 3145 -->

## Network topologies

The topology of your network will determine how remote peers and clients connect to the VPN and how VPN traffic is routed.

| **Topology** | **Description** |
|---|---|
| Site-to-Site | Standard one-to-one VPN between two FortiGates. See Site-to-site VPN on page 3263. |
| Hub and spoke/ADVPN | One central FortiGate (hub) has multiple VPNs to other remote FortiGates (spokes). In ADVPN, shortcuts can be created between spokes for direct communication. See ADVPN on page 3642. |
| FortiClient dialup | Typically remote FortiClient dialup clients use dynamic IP addresses through NAT devices. The FortiGate acts as a dialup server allowing dialup VPN connections from multiple sources. See FortiClient as dialup client on page 3380. |
| FortiGate dialup | Similar to site-to-site except one end is a dialup server and the other end is a dialup client. This facilitates scenarios in which the remote dialup end has a dynamic address, or does not have a public IP, possibly because it is behind NAT. See FortiGate as dialup client on page 3369. |
| Aggregate VPN | Natively support aggregating multiple VPN tunnels to increase performance and provide redundancy over multiple links. See Packet distribution and redundancy for aggregate IPsec tunnels on page 3612. |
| Redundant VPN | Options for supporting redundant and partially redundant IPsec VPNs, using route-based approaches. See Redundant hub and spoke VPN on page 3635. |
| L2TP over IPsec | Configure VPN for Microsoft Windows dialup clients using the built in L2TP software. Users do not have to install any Fortinet software. See Native VPN as dialup client - Windows on page 3450. |
| GRE over IPsec | Legacy support for routers requiring point-to-point GRE over IPsec for tunneling. See GRE over IPsec on page 3318. |

## Phase 1 configuration

Phase 1 configuration primarily defines the parameters used in IKE (Internet Key Exchange) negotiation between the ends of the IPsec tunnel. The local end can be an endpoint client or a FortiGate interface that initiates the IKE negotiations. The remote end is the remote gateway that responds and exchanges messages with the initiator. Hence, they are sometimes referred to as the initiator and responder. The purpose of phase 1 is to secure a tunnel with one bi-directional IKE SA (security association) for negotiating IKE phase 2 parameters.

The `auto-negotiate` and `negotiation-timeout` commands control how the IKE negotiation is processed when there is no traffic, and the length of time that the FortiGate waits for negotiations to occur.

<!-- page 3146 -->

IPsec tunnels can be configured in the GUI using the *VPN Wizard*. Go to *VPN > VPN Wizard*. The wizard includes several templates (site-to-site, hub and spoke, FortiClient remote access, and Native client remote access), but a custom tunnel can be configured with the following settings.

The IPsec phase 1 interface type cannot be changed after it is configured. This is due to the tunnel ID parameter (`tun_id`), which is used to match routes to IPsec tunnels to forward traffic. If the IPsec phase 1 interface type needs to be changed, a new interface must be configured.

| **Option** | **Description** |
|---|---|
| **Name** | Phase 1 definition name. The maximum length is 15 characters for an interface mode VPN. FortiGate also uses the name for the virtual IPsec interface that it creates automatically. |
| **Network** |  |

| **IP Version** | Protocol, either IPv4 or IPv6. FortiClient 7.4.4 does not support IPv6. Use FortiClient 7.4.6 or later. |
|---|---|

> FortiClient 7.4.4 does not support IPv6. Use FortiClient 7.4.6 or later.

| **Remote Gateway** | Category of the remote connection: • *Static IP Address*: the remote peer has a static IP address. • *Dialup User*: one or more FortiClient, FortiGate, or remote dialup clients will connect to the FortiGate. • *Dynamic DNS*: a remote peer that has a domain name and subscribes to a dynamic DNS service will connect to the FortiGate. |
|---|---|
| **IP Address** | The IP address of the remote peer. This option is only available when the *Remote Gateway* is *Static IP Address*. |
| **Dynamic DNS** | The domain name of the remote peer. This option is only available when the *Remote Gateway* is *Dynamic DNS*. |
| **Interface** | The interface through which remote peers or dialup clients connect to the FortiGate. This option is only available in NAT mode. |
| **Local Gateway** | IP address for the local end of the VPN tunnel. When this setting is disabled, 0.0.0.0 is used. • *Primary IP*: defaults to the IP address of the interface chosen as the *Remote Gateway* interface. • *Secondary IP*: secondary address of the interface selected in the *Interface* field. • *Specify*: manually enter an address. Interface mode cannot be configured in a transparent mode VDOM. |
| **Mode Config** | Enable in Dialup VPNs to select the IP stack (IPv4 and/or IPv6), select the method in which client IPs are assigned and configure the client IP address range, subnet mask/prefix length, DNS server, and split tunnel capability to automate remote client addressing. |
| **Option** | **Description** |

| **Transport** | By default, IPsec uses encapsulating security payload (ESP) for encrypting data in the VPN session. However, because it uses IP protocol 50 without port numbers, when traversing over a NAT device the packets cannot be demultiplexed. NAT traversal encapsulates the ESP packets inside a UDP packet, thereby adding a unique source port to the packet, allowing the NAT device to map the packet to the correction session. Furthermore, FortiGate also allows ESP and IKE packets to be encapsulated in TCP and encrypted in TLS. See Encapsulate ESP packets within TCP headers on page 3199. Transport mode is configurable only when the *Remote gateway* type is *Static*. In *Static* mode, the Transport is defaulted to UDP. Go to *VPN >* *VPN Tunnels > Settings* to enable VPN over TCP to allow setting the Transport mode to *Auto*. When Transport mode is in *Auto*, UDP will be attempted first. If the transport threshold has been reached, then connection over TCP will be attempted. When the *Remote gateway* type is *Dialup* and VPN over TCP is allowed, it will behave as if Transport mode is *Auto*. |
|---|---|
| **NAT Traversal** | • *Enable*: a NAT device exists between the local FortiGate and the VPN peer or client. Outbound encrypted packets are wrapped inside a UDP IP header that contains a port number. The local FortiGate and the VPN peer or client must have the same NAT traversal setting (both selected or both cleared) to connect reliably. When in doubt, enable NAT traversal. • *Disable*: disable the NAT traversal setting. • *Forced*: the FortiGate will use a port value of zero when constructing the NAT discovery hash for the peer. This causes the peer to think it is behind a NAT device, and it will use UDP encapsulation for IPsec, even if no NAT is present. This approach maintains interoperability with any IPsec implementation that supports the NAT-T RFC. |
| **Keepalive Frequency** | Keepalive frequency setting. This option is only available when *NAT Traversal* is set to *Enable* or *Forced*. The NAT device between the VPN peers may remove the session when the VPN connection remains idle for too long. The value represents an interval in seconds where the connection will be maintained with periodic keepalive packets. The keepalive interval must be smaller than the session lifetime value used by the NAT device. The keepalive packet is a 138-byte ISAKMP exchange. |
| **Dead Peer Detection** | Reestablishes VPN tunnels on idle connections and cleans up dead IKE peers if required. This feature minimizes the traffic required to check if a VPN peer is available or unavailable (dead). The available options are: • *Disable*: disable dead peer detection (DPD). • *On Idle*: triggers DPD when IPsec is idle. |
| **Option** | **Description** |

|  | • *On Demand*: Passively sends DPD to reduce load on the firewall. Only triggers DPD when IPsec outbound packets are sent, but no reply is received from the peer. When there is no traffic and the last DPD-ACK has been received, IKE will not send DPDs periodically. Notifications are received whenever a tunnel goes up or down, or to keep the tunnel connection open when no traffic is being generated inside the tunnel. For example, in scenarios where a dialup client or dynamic DNS peer connects from an IP address that changes periodically, traffic may be suspended while the IP address changes. When *Dead Peer Detection* is selected, optionally specify a retry count and a retry interval using `dpd-retrycount` and `dpd-retryinterval`. See Dead peer detection on page 3156. |
|---|---|
| **Forward Error** **Correction** | Enable on both ends of the tunnel to correct errors in data transmission by sending redundant data across the VPN. |
| **EMS SN verification** | Ensures that only licensed FortiClient endpoints can establish an IPsec VPN connection with FortiGate. Both the FortiGate and FortiClient endpoints must be connected to the same FortiClient EMS |

> **Advanced network settings**

| **Add route** | In a dialup VPN, add a route to a peer destination selector when a dynamic tunnel is negotiated. See Dynamic IPsec route control on page 3157. |
|---|---|
| **Auto discovery** **sender** | In ADVPN, enable or disable sending of auto-discovery short-cut messages |
| **Auto discovery** **receiver** | In ADVPN, enable or disable accepting auto-discovery short-cut messages |
| **Auto discovery** **forwarder** | In ADVPN, enable or disable forwarding auto-discovery short-cut messages |
| **Exchange interface** **IP** | A Fortinet-specific setting to allow two FortiGates to exchange their overlay tunnel IP. This allows a dialup server to learn the tunnel IP of each client, or in ADVPN, it allow spokes to learn others’ tunnel IP during shortcut negotiation. |
| **Device creation** | When enabled, a dynamic interface (network device) is created for each dialup tunnel. |
| **Aggregate member** | When enabled, the tunnel can be used as an aggregate member candidate. |

> **Authentication**

| **Method** | Either *Pre-shared Key* or *Signature*. |
|---|---|

<!-- page 3147 -->

<!-- page 3148 -->

<!-- page 3149 -->

| **Option** | **Description** |
|---|---|

| **Pre-shared Key** | The pre-shared key that the FortiGate will use to authenticate itself to the remote peer or dialup client during phase 1 negotiations. The same key must be defined at the remote peer or client. See Pre-shared key. |
|---|---|
| **Certificate Name** | When Authentication *Method* is *Signature*, select the server certificate that the FortiGate will use to authenticate itself to the remote peer or dialup client during phase 1 negotiations. See Digital certificates. |
| **IKE** | Either *Version 1* or *Version 2*. See Choosing IKE version 1 and 2 on page 3158. Note: When using FortiClient for remote access, IKEv1 is not supported on FortiClient 7.4.4 and later. |
| **Mode** | This option is only available when IKEv1 is selected. The two available options are: • *Aggressive*: the phase 1 parameters are exchanged in a single message with unencrypted authentication information. • *Main (ID protection)*: the phase 1 parameters are exchanged in multiple rounds with encrypted authentication information. When the remote VPN peer has a dynamic IP address and is authenticated by a pre-shared key, you must select *Aggressive* mode if there is more than one dialup phase 1 configuration for the interface IP address. When the remote VPN peer has a dynamic IP address and is authenticated by a certificate, you must select *Aggressive* mode if there is more than one phase 1 configuration for the interface IP address and these phase 1 configurations use different proposals. |
| **Accepted Peer ID** | Options to authenticate VPN peers or clients depending on the *Remote* *Gateway* and *Authentication Method* settings. |
| **Any peer ID** | Accepts the local ID of any remote VPN peer or client. The FortiGate does not check identifiers (local IDs). *Mode* can be set to *Aggressive* or *Main* in IKEv1. This option can be used with digital certificate authentication, but for higher security, use *Peer certificate*. |
| **Specific peer ID** | This option is only applicable when *Aggressive Mode* is enabled in IKEv1. Enter the identifier that is used to authenticate the remote peer. The identifier must match the local ID configured by the remote peer’s administrator. For more details, see Customizing IPsec tunnel settings. If the remote peer is a FortiGate, the identifier is specified in the *Local ID* field of the *Phase 1 Proposal* settings. If the remote peer is a FortiClient user, the identifier is specified in the *Local ID* field. In circumstances where multiple remote dialup VPN tunnels exist, each tunnel must have a peer ID set. In IKEv2, use *Network ID*. |
| **Option** | **Description** |

| **Peer ID from** **dialup group** | Authenticate multiple FortiGate or FortiClient dialup clients that use unique identifiers and unique pre-shared keys (or unique pre-shared keys only) through the same VPN tunnel. You must create a dialup user group for authentication purposes. Select the group from the list next to the *Peer ID from dialup group* option. You must set *Mode* to *Aggressive* in IKEv1 when the dialup clients use unique identifiers and unique pre-shared keys. If the dialup clients use unique pre-shared keys only, you can set *Mode* to *Main* if there is only one dialup Phase 1 configuration for this interface IP address. |
|---|---|
| **Peer certificate** | Define the CA certificate used to authenticate the remote peer when the authentication mode is *Signature*. If the FortiGate will act as a VPN client, and you are using security certificates for authentication, set the *Local ID* to the distinguished name (DN) of the local server certificate that the FortiGate unit will use for authentication purposes. |
| **Peer certificate** **group** | Select a group from the User Peer Group. |
| **Remote gateway** **matching** | FortiOS supports remote gateway matching in a dial-up IPsec tunnel connection based on the public source IP, geolocation or Security Posture of dial-up clients. When a dial-up client first makes an IPsec connection to the FortiGate VPN gateway, the FortiGate will use the source IP to match the IPsec tunnel based on the IP subnet, address range, or country/region defined for that IPsec tunnel. IPv4 and IPv6 are supported. This feature requires the dynamic (dial-up) tunnel to be defined in IKEv2. For geolocation-based matching, see Matching IPsec tunnel gateway based on address parameters. **To configure remote gateway matching:** `config vpn ipsec phase1-interface` `edit <name>` `set type dynamic` `set ike-version 2` `set remote-gw-match {any \| ipmask \| iprange \| geography \|` `ztna}` `next` `end` **Options** **Description** `any` Match any connecting clients. |

| **Options** | **Description** |
|---|---|
| `any` | Match any connecting clients. |
| **Option** | **Description** |

> **Options** **Description** `ipmask` Use `src-ip` of the connecting client to match IP subnet of remote VPN gateway. You can then define the IP subnet by setting `remote-gw-` `subnet`. `iprange` Use `src-ip` of the connecting client to match IP range of remote VPN gateway. You can then define the IP address range by setting `remote-` `gw-start-ip` and `remote-gw-end-ip`. `geography` Use `src-ip` of the connecting client to match the specified country/region of the VPN gateway. You can then define the country by setting `remote-gw-country`. `ztna` Use `ztna` of the connecting client to match against ZTNA security posture tags. You can then define the tags by setting `remote-gw-ztna-` `tags`. Alternatively, select the security posture tag(s) directly in the GUI.

| **Options** | **Description** |
|---|---|
| `ipmask` | Use `src-ip` of the connecting client to match IP subnet of remote VPN gateway. You can then define the IP subnet by setting `remote-gw-` `subnet`. |
| `iprange` | Use `src-ip` of the connecting client to match IP range of remote VPN gateway. You can then define the IP address range by setting `remote-` `gw-start-ip` and `remote-gw-end-ip`. |
| `geography` | Use `src-ip` of the connecting client to match the specified country/region of the VPN gateway. You can then define the country by setting `remote-gw-country`. |
| `ztna` | Use `ztna` of the connecting client to match against ZTNA security posture tags. You can then define the tags by setting `remote-gw-ztna-` `tags`. Alternatively, select the security posture tag(s) directly in the GUI. |

| **Network Overlay** | This option is only available when IKEv2 is selected. In a SD-WAN configuration where a Hub has multiple dialup VPN overlays across different interfaces, enable Network overlay and assign a Network ID to the VPN tunnel to identify the tunnels. This can also be used to differentiate multiple dial-up VPNs terminating on the same interface and local IP address. The Network ID is used to VPN gateway lookup since it is included in the first packet from the initiator. Finally, in ADVPN, use the auto-discovery-crossover setting to enable or disable shortcuts to be setup between different network IDs. |
|---|---|
| **Network ID** | When *Network Overlay* is enabled, specify the *Network ID*. The network ID is a Fortinet-proprietary attribute that is used to select the correct phase 1 between IPsec peers, so that multiple IKEv2 tunnels can be established between the same local/remote gateway pairs. In a dial-up VPN, `network-id` is in the first initiator message of an IKEv2 phase 1 negotiation. The responder (Hub) uses the `network-id` to match a phase 1 configuration with a matching `network-id`. The Hub can then differentiate multiple dial-up phase 1s that are bound to the same underlay interface and IP address. Without a `network-id`, the Hub cannot have multiple phase 1 dialup tunnels on the same interface. |
| **Option** | **Description** |

|  | In static phase 1 configurations, `network-id` is used with the pair of gateway IPs to negotiate the correct tunnel with a matching `network-id`. This allows IPsec peers to use the same pair of underlay IPs to establish multiple IPsec tunnels. Without it, only a single tunnel can be established over the same pair of underlay IPs. |
|---|---|
| **XAUTH** | This option supports the authentication of dialup clients. It is only available for IKE version 1. • *Disable*: do not use XAuth. • *XAuth client*: available only if the *Remote Gateway* is set to *Static IP* *Address* or *Dynamic DNS*. If the FortiGate is a dialup client, enter the user name and password for the FortiGate to authenticate itself to the remote XAuth server. • *PAP Server*, *CHAP Server*, *Auto Server*: available only if *Remote* *Gateway* is set to *Dialup User*. Dialup clients authenticate as members of a dialup user group. A user group must be created first for the dialup clients that need access to the network behind the FortiGate. The FortiGate must be configured to forward authentication requests to an external RADIUS or LDAP authentication server. Select the server type based on the encryption method used between the FortiGate, the XAuth client, and the external authentication server. Then select the user group (*Inherit from policy* or *Specify*). See XAuth user authentication on page 3163. |
| **EAP** | In IKEv2, use EAP to configure user authentication. • IKEv2 IDi payload: Client uses the Identification – Initiator (IDi) payload in the IKE_AUTH exchange to identify itself using unique IDs like IP address, email address, or FQDN. • EAP identity request: Request the client to send their identity when authentication is initiated. Use this method when using EAP- MSCHAPv2, EAP-TLS with RADIUS, and LDAP. IPsec IKEv2 VPNs support certificate authentication and EAP authentication at the same time from a dialup FortiClient. The `eap-cert-` `auth` setting controls whether a client certificate is required (`enable`) or optional (`disable`). When FortiClient presents a certificate, FortiGate validates it using FNBAM before proceeding with EAP authentication, regardless of the `eap-cert-auth` setting. `config vpn ipsec phase1-interface` `edit <tunnel>` `set eap enable` `set eap-cert-auth {*disable \| enable}` `set peer <user peer>` `next` `end` |
| **Option** | **Description** |

|  | See VPN 2FA with EAP and certificate authentication on page 3426. |
|---|---|
| **User Group** | When EAP is chosen, you can specify a single user group directly in the VPN phase 1 configurations, or inherit the user groups from the firewall policy. |

| **Phase 1 Proposal** | The encryption and authentication algorithms used to generate keys for the IKE SA. There must be a minimum of one combination. The remote peer or client must be configured to use at least one of the proposals that you define. |
|---|---|

| **Time, Encryption,** **Authentication** | These parameters define the proposal that is used to create the IKE SA and secure the tunnel. The FortiGate proposes algorithms in the order that they are configured, and the peer accepts the first algorithm it supports. For best security, the remote peer must be configured with the same parameters. If you do not know which algorithms to use, accept the recommended proposals. |
|---|---|
| **Local ID** | If the FortiGate will act as a VPN client and uses the Aggressive mode in IKEv1, the Local ID field can be used to identify the FortiGate to the remote peer. This is optional for Aggressive mode and required for Main mode. |
| **Enableipseckeygen** | When enabled (default), the FortiGate will automatically generate a key. When disabled, you must set the key manually using `set key`. |
| **Key** | When Enableipseckeygen is disabled, enter a key. The key is manually generated. This field only accepts hexadecimal. |

<!-- page 3150 -->

<!-- page 3151 -->

<!-- page 3152 -->

<!-- page 3153 -->

### Additional CLI configurations

The following phase 1 settings can be configured in the CLI:

| **Option** | **Description** |
|---|---|
| **GRE over IPsec** | Packets with a GRE header are encapsulated within IPsec tunnel mode. **To configure GRE over IPsec:** `config vpn ipsec {phase1-interface \| phase1}` `edit ipsec` `set interface <name>` `set encapsulation gre` `set encapsulation-address ike/ipv4/ipv6` `set encap-local-gw4 xxx.xxx.xxx.xxx` `set encap-remote-gw xxx.xxx.xxx.xxx` `next` |
| **Option** | **Description** |
|  | `end` |
| **IPsec tunnel idle timer** | Define an idle timer for IPsec tunnels. When no traffic has passed through the tunnel for the configured `idle-timeout` value, the IPsec tunnel will be flushed. **To configure IPsec tunnel idle timeout:** `config vpn ipsec phase1-interface` `edit p1` `set idle-timeout [enable \| disable]` `set idle-timeoutinterval <integer> IPsec tunnel idle timeout` `in minutes (10 - 43200).` `next` `end` |
| **Monitor tunnel for failover** | Monitor a site-to-site tunnel to guarantee operational continuity if the primary tunnel fails. Configure the secondary phase 1 interface to monitor the primary interface. **To configure the monitor:** `config vpn ipsec phase1-interface` `edit <secondary phase1-interface>` `set monitor <primary phase1-interface>` `next` `end` |
| **Passive mode** | Passive mode turns one side of the tunnel to be a responder only. It does not initiate VPN tunnels either by auto-negotiation, rekey, or traffic initiated behind the FortiGate. **To configure passive mode:** `config vpn ipsec phase1-interface` `edit <example>` `set rekey {enable \| disable}` `set passive-mode {enable \| disable}` `set passive-tunnel-interface {enable \| disable}` `next` `end` |
| **Send certificate chain** | When signature authentication is used, control whether the FortiGate sends only its server certificate (`disable`) or the full certificate chain — the server certificate followed by the intermediate CA certificate(s) and the root CA certificate (`enable`, the default) — in the IKE_AUTH certificate payload. |
| **Option** | **Description** |
|  | Enabling `send-cert-chain` allows the peer to validate the server certificate when the server certificate is signed by an intermediate CA and the peer does not have the intermediate CA installed locally. See Sending the certificate chain on page 3162. **To configure sending the certificate chain:** `config vpn ipsec phase1-interface` `edit <tunnel>` `set authmethod signature` `set certificate <server certificate>` `set send-cert-chain {enable \| disable}` `next` `end` |

<!-- page 3154 -->

<!-- page 3155 -->

### Show only recommended IKE proposals by default

FortiGate by default only shows recommended configurations for IKE proposals in the CLI. This helps administrators more easily define secured and recommended cryptographic algorithms in the VPN configurations that adheres to security best practices.

The following DH groups are available in the CLI by default:

- 15, 16, 17, 18, 19, 20, 21, 28, 29, 30, 31, 32 (1,2,5,14,27 are hidden)

The following encryption algorithms are available in the CLI by default:

- AES128_CBC

- AES128_GCM

- AES192_CBC

- AES256_CBC

- AES256_GCM

- CHACHA20POLY1305

The following authentication algorithms are available in the CLI by default:

- SHA256

- SHA384

- SHA512

**To set your preference for displaying IKE proposals:**

```
config system settings
    set ike-proposal-visibility {recommended | all}
end
```

This setting is set to `recommended` by default.

<!-- page 3156 -->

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

<!-- page 3157 -->
### Dynamic IPsec route control

The `add-route` option adds a route to peer destination selector into the FortiGate routing information base when the dynamic tunnel is negotiated. You can use the distance and priority options to set the distance and priority of this route. If this results in a route with the lowest distance, it is added to the FortiGate forwarding information base.

You can also enable `add-route` in phase 2 configuration that is associated with a dynamic (dialup) phase 1. In phase 2, `add-route` can be enabled, disabled, or set to use the same route as phase 1.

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

IPsec SA negotiation blocking can only be removed if the peer offers a wildcard selector. If a wildcard selector is offered, then the wildcard route will be added to the routing table with the distance/priority value configured in phase 1. If that is the route with the lowest distance, it will be installed into the forwarding information base.

In this scenario, it is important to ensure that the distance value configured for phase 1 is set appropriately.

<!-- page 3158 -->

### Choosing IKE version 1 and 2

FortiGate supports IKEv1 and IKEv2, and both are configured similarly. The underlying protocol for IKEv2 defined in RFC 7296 is more streamlined, requiring fewer message exchanges to negotiate the SAs compared to IKEv1. The major difference is IKEv1 uses XAuth (Extended Authentication) for user authentication, and IKEv2 uses EAP (Extensible Authentication Protocol). IKEv2 also supports using TCP as transport enabling IPsec to negotiate over TCP, encapsulate ESP packets within TCP and operate on custom TCP port such as port 443.

IKEv1 is generally well used and well understood, with a more rigid protocol that is simpler to troubleshoot. Whereas IKEv2 offers more flexibility, resulting in more variations when troubleshooting.

However, starting with FortiClient 7.4.4, IKEv1 is no longer supported on the client. Therefore, plan accordingly when choosing your IKE version. Use IKEv2 if you plan on deploying FortiClient 7.4.4 and later for remote access. New tunnel configurations on the FortiGate also default to using IKEv2.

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

<!-- page 3159 -->
### IKEv1 quick crash detection

Based on the IKEv2 QCD feature previously described, IKEv1 QCD is implemented using a new IKE vendor ID (Fortinet Quick Crash Detection) so both endpoints must be FortiGates. The QCD token is sent in the phase 1 exchange and must be encrypted, so this is only implemented for IKEv1 in main mode (aggressive mode is not supported as there is no available AUTH message to include the token). Otherwise, the feature works the same as in IKEv2 (RFC 6290).

### IKEv1 fragmentation

UDP fragmentation can cause issues in IPsec when either the ISP or perimeter firewall(s) cannot pass or fragment the oversized UDP packets that occur when using a very large public security key (PSK). The result is that IPsec tunnels do not come up. The solution is IKE fragmentation.

For most configurations, enabling IKE fragmentation allows connections to automatically establish when they otherwise might have failed due to intermediate nodes dropping IKE messages containing large certificates, which typically push the packet size over 1500 bytes.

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

<!-- page 3160 -->
### IPsec global IKE embryonic limit

When trying to establish thousands of tunnels simultaneously, a situation can arise where new negotiations starve other SAs from progressing to an established state in IKEv2. The IKE daemon can prioritize established SAs, offload groups 20 and 21 to CP9, and optimize the default embryonic limits for mid- and high-end platforms. The IKE embryonic limit can be configured in the CLI.

```
config system ike
    set embryonic-limit <integer>
end
```

| `embryonic-limit <integer>` | Set the maximum number of IPsec tunnels to negotiate simultaneously (50 - 20000, default = 1000). |
|---|---|

**To configure an IKE embryonic limit of 50:**

```
config system ike
    set embryonic-limit 50
end
```

### Authentication method

For site-to-site IPsec tunnels between two FortiGates or a FortiGate and another VPN gateway, authentication is typically done using pre-shared keys or certificates. For remote access dialup VPN, users can authenticate using pre-shared keys or certificates and through Extended Authentication (XAuth) in IKEv1 tunnels or EAP in IKEv2 tunnels. Authentication can be any of the following methods supported by the FortiGate:

| **Authentication Methods** | **IKE Version** | **Requirement** |
|---|---|---|
| • Pre-shared key • PKI (Signature) | IKEv1 and IKEv2 | Required to configure one of these authentication methods |
| • LDAP | IKEv1 and IKEv2 (requires EAP- TTLS) | Optional user authentication methods. (IPsec IKEv1 uses XAUTH, and IPsec IKEv2 uses EAP for user authentication.) |

| • Local • RADIUS | IKEv1 and IKEv2 |
|---|---|
| • SAML | IKEv2 |

| • Two-factor authentication | IKEv1 and IKEv2 | Optional |
|---|---|---|

Pre-shared key and PKI authentication can be paired with any of the other user authentication methods. Two-factor authentication using FortiToken is also supported and can work in combination with Local, LDAP, RADIUS, or SAML authentication. Two-factor authentication with client certificate is also supported.

### Pre-shared key

Using a pre-shared key is less secure than using certificates, especially if it is used alone, without requiring peer IDs or extended user authentication like XAuth or EAP. There also needs to be a secure way to distribute the

<!-- page 3161 -->

pre-shared key to the peers.

If you use pre-shared key authentication alone, all remote peers and dialup clients must be configured with the same pre-shared key. Optionally, you can configure remote peers and dialup clients with unique pre-shared keys. On the FortiGate, these are configured in user accounts, not in the phase 1 settings.

The pre-shared key must contain at least six printable characters and should be known by network administrators. For optimum protection against currently known attacks, the key must consist of a minimum of 16 randomly chosen alphanumeric characters. The limit is 128 characters.

If you use a pre-shared key as the authentication method, you cannot also use client certificate as another authentication method.

**To authenticate the FortiGate using a pre-shared key:**

**1.** Go to *VPN > VPN Tunnels* and create a new tunnel, or edit an existing one. **2.** Configure or edit the *Network* section as needed. **3.** Configure or edit the *Authentication* settings as follows:

| **Method** | *Pre-shared Key* |
|---|---|
| **Pre-shared Key** | <string> |
| **IKE** | *Version 1* or *Version 2* |
| **Mode** | In IKEv1, select *Aggressive* or *Main* mode. |
| **Accepted Peer ID** | Select an *Accept Type* and the corresponding peer. Options vary based on the *Remote Gateway* and *Authentication Method* settings in the *Network* section. *Peer Options* are only available in IKEv1 *Aggressive* mode. For IKEv2, use Network overlay. |
| **Network Overlay** | In IKEv2, enable to require peers to configure a *Network ID*. When multiple tunnels are configured on the same interface, *Network ID* is used to match the tunnel. |

**4.** For the *Phase 1 Proposal* section, keep the default settings unless changes are needed to meet your requirements. **5.** Optionally, for authentication parameters for a dialup user group, define *XAUTH* parameters. **6.** Click *OK*.

### Digital certificates

To authenticate the FortiGate using digital certificates, you must have the required certificates installed on the remote peer and on the FortiGate. The signed server certificate on one peer is validated by the presence of the root certificate installed on the other peer. If you use certificates to authenticate the FortiGate, you can also require the remote peers or dialup clients to authenticate using certificates. See Basic site-to-site VPN with digital certificate on page 3273 for a detailed example.

<!-- page 3162 -->

**To authenticate the FortiGate using a digital certificate:**

**1.** Go to *VPN > VPN Tunnels* and create a new tunnel, or edit an existing one. **2.** Configure or edit the *Network* section as needed. **3.** Configure or edit the *Authentication* settings as follows:

| **Method** | *Signature* |
|---|---|
| **Certificate Name** | Select the certificate used to identify this FortiGate. If there are no imported certificates, consider first to generate a certificate from a Certificate Authority and import it into the FortiGate. See Import a certificate on page 4446. If that is not possible, consider using the *Fortinet_Factory* certificate. |
| **IKE** | *Version 1* or *Version 2* |
| **Mode** | In IKEv1, *Aggressive* is recommended. |
| **Accepted Peer ID** | For *Accept Type*, select *Peer certificate* and select the peer and the CA certificate used to authenticate the peer. You can define more granular parameters for the peer when you create or edit a PKI user. See Configuring a PKI user on page 4105. If the other end is using the *Fortinet_Factory* certificate, then use the *Fortinet_CA* certificate here. |

**4.** For the *Phase 1 Proposal* section, keep the default settings unless changes are needed to meet your requirements. **5.** Optionally, for authentication parameters for a dialup user group, define XAUTH or EAP parameters. **6.** Click *OK*.

When using signature as an authentication method in IKEv2, FortiClient supports submitting a certificate to FortiOS IKEv2 for validation, then continuing to the configured EAP method (EAP-MSCHAPv2 or EAP-TTLS) for authentication.

The `eap-cert-auth` setting controls whether a client certificate is required (`enable`) or optional (`disable`). When FortiClient presents a certificate, FortiOS validates it through FNBAM regardless of this setting.

```
config vpn ipsec phase1-interface
    edit <tunnel>
        set authmethod signature
        set peertype peer
        set eap enable
        set eap-cert-auth {*disable | enable}
        set peer <user peer>
    next
end
```

For an example, see VPN 2FA with EAP and certificate authentication on page 3426.

**Sending the certificate chain**

When the FortiGate uses signature authentication and its server certificate is signed by an intermediate CA, the peer must be able to build the full trust chain from the server certificate back to a root CA it trusts. The `send-`

<!-- page 3163 -->

`cert-chain` setting controls whether the FortiGate sends only its server certificate, or the full certificate chain — the server certificate followed by the intermediate CA certificate(s) and the root CA certificate — in the IKE_ AUTH certificate payload.

When `send-cert-chain` is enabled (the default), the FortiGate sends the full certificate chain. This allows the peer to validate the server certificate even if the peer only has the root CA installed locally and does not have the intermediate CA in its trusted store. This is essential when the server certificate is signed by an intermediate CA.

When `send-cert-chain` is disabled, the FortiGate sends only the server certificate. In this case, the peer must have all intermediate CA certificates in its local trusted store to validate the server certificate.

```
config vpn ipsec phase1-interface
    edit <tunnel>
        set authmethod signature
        set certificate <server certificate>
        set send-cert-chain {*enable | disable}
    next
end
```

**Verifying the certificate chain with IKE debug**

To verify that the FortiGate is sending the full certificate chain during the IKE_AUTH exchange, enable IKE debugging and observe the certificate payload lines in the debug output:

```
# diagnose debug application ike -1
# diagnose debug enable
```

The following sample debug output shows the FortiGate sending the full certificate chain when `send-cert-chain` is enabled. The server certificate is followed by the intermediate CA certificate and the root CA certificate, and the payload is split into multiple fragments:

```
ike V=root:0:t1:1: responder preparing EAP identity request
ike V=root:0:t1:1: local cert, subject='fgt.fortinet.local', issuer='subca'
ike V=root:0:t1:1: local CA cert, subject='subca', issuer='rootCA'
ike V=root:0:t1:1: local CA cert, subject='rootCA', issuer='rootCA'
ike V=root:0:t1:1: splitting payload len=4701 into 5 fragments
```

When `send-cert-chain` is disabled, only the server certificate is sent, and the payload is smaller:

```
ike V=root:0:t1:1: responder preparing EAP identity request
ike V=root:0:t1:1: local cert, subject='fgt.fortinet.local', issuer='subca'
ike V=root:0:t1:1: splitting payload len=2013 into 2 fragments
```

### XAuth user authentication

Extended authentication (XAuth) increases security for IKEv1 by requiring remote dialup client users to authenticate in a separate exchange at the end of phase 1. XAuth draws on existing FortiGate user group definitions and uses established authentication mechanisms such as PAP, CHAP, RADIUS, and LDAP to authenticate dialup clients. You can configure a FortiGate to function either as an XAuth server or client. If the

<!-- page 3164 -->

server or client is attempting a connection using XAuth and the other end is not using XAuth, the failed connection attempts that are logged will not specify XAuth as the reason.

### XAuth server

A FortiGate can act as an XAuth server for dialup clients. When the phase 1 negotiation completes, the FortiGate challenges the user for a user name and password. It then forwards the user’s credentials to an external RADIUS or LDAP server for verification.

If the user records on the RADIUS server have suitably configured Framed-IP-Address fields, you can assign client virtual IP addresses by XAuth instead of from a DHCP address range.

The authentication protocol you use for XAuth depends on the capabilities of the authentication server and the XAuth client:

- Select *CHAP Server* whenever possible for higher challenge-response based security.

- Select *PAP Server* for all implementations of LDAP and some implementations of Microsoft RADIUS that do not support CHAP.

- Select *Auto Server* when the authentication server supports *CHAP Server* but the XAuth client does not. The FortiGate will use PAP to communicate with the XAuth client and CHAP to communicate with the authentication server. You can also use *Auto Server* to allow multiple source interfaces to be defined in an IPsec/IKE policy.

Before you begin, create user accounts and user groups to identify the dialup clients that need to access the network behind the FortiGate dialup server. If password protection will be provided through an external RADIUS or LDAP server, you must configure the FortiGate dialup server to forward authentication requests to the authentication server.

**To configure XAuth to authenticate a dialup user group:**

**1.** On the FortiGate dialup server, go to *VPN > IPsec Tunnels* and create a new tunnel, or edit an existing one. **2.** Set *Remote gateway* to *Dialup user*. **3.** Set *IKE* to *Version 1*. **4.** Enable *XAUTH* and select the method to use between the XAuth client, the FortiGate, and the authentication server. **5.** For *User Group*: **a.** Select *Inherit from policy* for multiple user groups defined in the IPsec/IKE policy, or **b.** Select *Specify* and, in the dropdown, select the user group that needs to access the private network behind the FortiGate.

Only one user group may be defined for *Auto Server*.

**6.** Configure the remaining *Network*, *Authentication*, and *Phase 1 Proposal* options as needed. **7.** Click *OK*. **8.** Create as many policies as needed, specifying the source user(s) and destination address.

<!-- page 3165 -->

### XAuth client

If the FortiGate acts as a dialup client, the remote peer, acting as an XAuth server, might require a username and password. You can configure the FortiGate as an XAuth client with its own username and password, which it provides when challenged.

**To configure the FortiGate dialup client as an XAuth client:**

**1.** On the FortiGate dialup client, go to *VPN > IPsec Tunnels* and create a new tunnel, or edit an existing one. **2.** Set *Remote gateway* to either *Static IP address* or *Dynamic DNS*. **3.** Set *IKE* to *Version 1*. **4.** Enable *XAUTH*, *XAuth client* is selected as the only option. **5.** Enter the *Username* and *Password* that will be used to authenticate this FortiGate. **6.** Configure the remaining *Network*, *Authentication*, and *Phase 1 Proposal* options as needed. **7.** Click *OK*.

### EAP user authentication

EAP is a native authentication mechanism of IKEv2 that occurs during the IKE_AUTH exchange. The IKE SA is only completed when EAP authentication completes successfully. EAP allows the VPN gateway to authenticate the initiator using a variety of methods, including EAP-MSCHAPv2, EAP-TLS, and EAP-TTLS.

However, the EAP method must be supported by the client endpoint as well as the external authentication servers. FortiClient IKEv2 only supports initiating EAP-MSCHAPv2 and EAP-TTLS authentication.

### EAP-MSCHAPv2 or EAP-TTLS with External RADIUS server

If an external RADIUS server is configured for the VPN, EAP-MSCHAPv2 or EAP-TTLS can be used for end to end communication.

FortiOS does not terminate the EAP-TTLS tunnel on its internal eap_proxy RADIUS server. Instead, it passes the EAP-TTLS connection attempt through to the external RADIUS server. EAP-TTLS with PAP as an inner method must be supported and properly configured on the external RADIUS server, or the authentication attempt will fail.

The EAP method attempted is configured on the client, and the default is EAP-MSCHAPv2. If EAP-TTLS/PAP is in use, the EAP server certificate is configured on the remote RADIUS server. Unlike EAP-TLS, EAP-TTLS does not require the use of client certificates.

Multiple RADIUS servers associated with the same dial-up gateway are not supported.

<!-- page 3166 -->

### EAP-TTLS with LDAP server

If EAP-TTLS is used and no external RADIUS server is configured for the VPN (like when LDAP is used), the EAP-TTLS tunnel terminates on the FortiGate's own internal RADIUS server.

Because the firewall can view the user’s original plaintext credentials in this case, FortiOS attempts to authenticate them against the set of local users and remote LDAP servers configured for the tunnel.

To support EAP-TTLS on the client side, FortiClient 7.4.3 and later should be used.

FortiGate cannot authenticate Active Directory users against an LDAP server directly using EAP-MSCHAPv2. See IKEv2 dial up VPN with LDAP authentication.

The TLS certificate that FortiOS uses for EAP-TTLS is *Fortinet_Wifi* by default and is signed by a public CA. The certificate is configured in global settings with the `wifi-certificate` command. If the certificate is not trusted by the client, VPN connections will fail with certificate errors showing in debug messages. See EAP-TTLS connection failing with FortiClient and IPsec IKEv2 connection due to certificate error.

### Two-factor authentication with FortiToken and FortiAuthenticator

When the user's FortiToken is hosted on a FortiAuthenticator, EAP-MSCHAPv2 must be used for the user to see a token prompt or get a push notification. This can be used to trigger token prompts for on-premises Active Directory users when the FortiAuthenticator is joined to the Active Directory domain. See Authenticating users using MSCHAP2 PEAP.

When authenticating against a remote RADIUS server that performs 2FA, extending the RADIUS timeout is usually required.

```
config user radius
    edit <server name>
        set timeout 60
    next
end
```

When EAP-TTLS must be used, FortiAuthenticator does not support sending the prompt, but the user may append the token code to their password as a workaround. See Multi-Factor Authentication support for Windows FortiClient with LDAP (EAP-TTLS).

The default IPsec negotiation timeout is 30 seconds. If OTP entry takes longer, the IPsec connection may expire, preventing access even after successful authentication. Consider increasing the IPsec negotiation timeout to allow enough time for users to enter their one-time password (OTP) or accept the token prompt.

<!-- page 3167 -->

```
config vpn ipsec phase1-interface
    edit <tunnel name>
        set negotiate-timeout 60
    next
end
```

If using FortiTokens provisioned on FortiGate, EAP-TTLS authentication requires FortiOS 7.4.9 or later and FortiClient Windows 7.4.4. See Multi-Factor Authentication support for Windows FortiClient with LDAP (EAP-TTLS) and FortiOS 7.4.9 Resolved issue 1031789.

### SAML authentication

SAML authentication is not an EAP method. When SAML authentication is in use, FortiClient initiates an HTTPS connection to the FortiGate as the SAML Service Provider (SP) first. After SAML redirect and authentication with the SAML IDP, FortiClient presents the SAML cookie to the FortiGate, which caches a user authentication entry internally.

FortiClient attempts to connect to the IKEv2 dial-up gateway. FortiClient authenticates FortiGate using pre-shared key or signature authentication, then proves ownership of the cached user authentication by authenticating itself against the FortiGate eap_proxy using EAP-MSCHAPv2 or EAP-TTLS.

For this reason, it is still required to enable EAP in the FortiGate phase1-interface configuration, even though SAML is not an EAP method.

When configuring a single-sign-on tunnel on FortiClient, it is recommended leave eap_method in its default value. FortiClient 7.2.4 and later support using SAML authentication with IKEv2. See IPsec VPN SAML-based authentication.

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

<!-- page 3168 -->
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

<!-- page 3169 -->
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

<!-- page 3170 -->
### Example

In the following example, the client FortiGate will be configured to enable session resumption after returning from an idle state. The resume interval will be set as 120 seconds and the interface status will be tested when the client resumes within and past this interval.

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

<!-- page 3171 -->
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

<!-- page 3172 -->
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

<!-- page 3173 -->
### Fragmenting IP packets before IPsec encapsulation

The `ip-fragmentation` command controls packet fragmentation before IPsec encapsulation, which can benefit packet loss in some environments.

For example, when a packet is encapsulated and exceeds the MTU size but it is NP-offloaded, the NPU cannot generate an ICMP unreachable, need to frag message. This message can only be generated when NPU offloading is disabled. This can lead to packet loss because the sender cannot be notified and the IP fragments cannot be transmitted.

By enabling pre-encapsulation, the TCP packet is fragmented before it is encapsulated, so all fragments are encapsulated and transmitted as ESP packets.

The following options are available for the `ip-fragmentation` variable.

| **Option** | **Description** |
|---|---|
| `pre-encapsulation` | Fragment before IPsec encapsulation. |
| `post-encapsulation` | Fragment after IPsec encapsulation (RFC compliant) (default value). |

**To configure packet fragmentation using the CLI:**

```
config vpn ipsec phase1-interface
    edit "demo"
        set interface "port1"
        set authmethod signature
        set peertype any
        set net-device enable
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set ip-fragmentation pre-encapsulation
        set remote-gw 172.16.200.4
        set certificate "Fortinet_Factory"
    next
end
```

When TCP traffic goes through an IPsec tunnel and a TCP packet is larger than the tunnel's MTU, FortiGate reduces the TCP MSS size. In FortiOS 7.6.1 to 7.6.7 and 8.0.0, FortiGate did not reduce the MSS size and instead relied on the ICMP_FRAG_NEEDED message to notify the sender of the MTU size. However, as described above, when traffic is NP-offloaded the NPU cannot generate this message, which can lead to packet loss. On those versions, enabling `ip-fragmentation pre-encapsulation` avoids this limitation. Starting in FortiOS 7.6.8 and 8.0.1, FortiGate again reduces the TCP MSS size.

### Cross-validation for IPsec VPN

FortiOS supports a cross-validation mechanism for IPsec VPN, aimed at bolstering security and user authentication by mitigating the risk of unauthorized access and identity spoofing. This mechanism functions by cross-checking whether the username provided by the client matches the identity field specified in the peer

<!-- page 3174 -->

certificate. The identity field, which could be an Othername, RFC 822 Name, or CN, serves as a unique identifier for the client.

```
config vpn ipsec phase1-interface
    edit <name>
        set cert-peer-username-validation {none | othername | rfc822name | cn}
        set cert-peer-username-strip {enable | disable}
    next
end
```

Validation can be enabled for IPsec VPN when the peer sends certificates for authentication and XAUTH, EAP, SAML, or `azure-ad-autoconnect` is used. Name matching is not case sensitive.

**To configure cross-validation for IPsec VPN:**

**1.** Configure IPsec VPN phase1:

```
config vpn ipsec phase1-interface
    edit "toclient"
        set type dynamic
        set interface "port8"
        set authmethod signature
        set peertype any
        set net-device disable
        set proposal aes128-sha256 aes256-sha256
        set dpd on-idle
        set dhgrp 5
        set xauthtype auto
        set authusrgrp "vpnad01- ldap-group"
        set cert-peer-username-validation othername
        set cert-peer-username-strip enable
        set certificate "FTG-D"
    next
end
```

**2.** Configure IPsec VPN phase2:

```
config vpn ipsec phase2-interface
    edit "toclient"
        set phase1name "toclient"
        set proposal aes128-sha256 aes256-sha256
        set dhcp-ipsec enable
    next
end
```

**3.** In FortiClient, input a username that corresponds with the identity in the certificate, such as *tester2*. **4.** Verify that the cross-validation succeeded and the tunnel is established:

```
# diagnose vpn ike gateway list
vd: root/0
name: toclient_0
version: 1
interface: port8 16
addr: 173.1.1.1:4500 -> 173.1.1.2:64917
tun_id: 173.1.1.2/::10.0.0.12
remote_location: 0.0.0.0
network-id: 0
transport: UDP
created: 17s ago
xauth-user: tester2
2FA: no
peer-id: DC=com, DC=vpnfosqa, CN=Users, CN=tester2
peer-id-auth: yes
FortiClient UID: 43B7079E9D244365A91CB0F139EA470F
nat: peer
pending-queue: 0
IKE SA: created 1/1  established 1/1  time 20/20/20 ms
IPsec SA: created 1/2  established 1/2  time 0/95/190 ms
  id/spi: 26 df4fd267a4ba2093/a9161305effacd5a
  direction: responder
  status: established 17-17s ago = 20ms
  proposal: aes128-sha256
  key: 3cbdc74916c1b2aa-e00b39fda1b2e324
  QKD: no
  lifetime/rekey: 86400/86112
  DPD sent/recv: 00000000/00000002
  peer-id: DC=com, DC=vpnfosqa, CN=Users, CN=tester2
```

<!-- page 3175 -->
**5.** In FortiClient, input a username that does not correspond with the identity in the certificate, such as *tester1*. **6.** Verify that the cross-validation failed:

```
# diagnose debug application fnbamd -1
# diagnose debug enable
ike V=root:0:toclient:23: received p1 notify type INITIAL-CONTACT
ike V=root:0:toclient:23: received peer identifier DER_ASN1_DN 'DC=com, DC=vpnfosqa, CN=Users,
CN=tester2'
ike V=root:0:toclient:23: re-validate gw ID
ike V=root:0:toclient:23: gw validation OK
ike V=root:0:toclient:23: Validating X.509 certificate
[984] __ldap_next_state-State: Primary Group Query -> Done
[1982] ldap_copy_grp_list-copied CN=Domain Admins,CN=Users,DC=vpnfosqa,DC=com
[1982] ldap_copy_grp_list-copied CN=Administrators,CN=Builtin,DC=vpnfosqa,DC=com
[1982] ldap_copy_grp_list-copied CN=Domain Users,CN=Users,DC=vpnfosqa,DC=com
[626] fnbam_user_auth_group_match-req id: 2207758716938, server: vpnad01, local auth: 0, dn
match: 1
[580] __group_match-Check if vpnad01 is a group member
[586] __group_match-Group 'vpnad01- ldap-group' passed group matching
[589] __group_match-Add matched group 'vpnad01- ldap-group'(17)
[202] find_matched_usr_grps-Passed group matching
[2423] fnbamd_ldap_result-Result for ldap svr vpnad01 is SUCCESS
[626] fnbam_user_auth_group_match-req id: 2207758716938, server: vpnad01, local auth: 0, dn
match: 1
[580] __group_match-Check if vpnad01 is a group member
[586] __group_match-Group 'vpnad01- ldap-group' passed group matching
[589] __group_match-Add matched group 'vpnad01- ldap-group'(17)
[2431] fnbamd_ldap_result-Passed group matching
[239] fnbamd_comm_send_result-Sending result 0 (nid 0) for req 0x20208AC900A, len=2750
ike V=root:0:toclient_0:23: XAUTH 2207758716938 result FNBAM_SUCCESS
ike V=root:0:toclient_0: XAUTH succeeded for user "tester1" group "vpnad01- ldap-group" 2FA=no
[1254] fnbamd_rads_destroy-
ike V=root:0:toclient_0: client cert username validation failed. Input username [tester1] does
not match name [tester2@vpnfosqa.com] in client cert.
[1830] fnbamd_ldaps_destroy-
ike V=root:0:toclient_0: connection expiring due to client cert username validation failure
[442] fnbamd_ldap_auth_ctx_free-Freeing 'vpnad01' ctx
ike V=root:0:toclient_0: going to be deleted
```

<!-- page 3176 -->
### IPsec VPN IP address assignments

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

<!-- page 3177 -->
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

<!-- page 3178 -->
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

<!-- page 3179 -->
Instead of waiting for 240 seconds, you can instead use the `diagnose vpn ike gateway flush` command to release the previously used IP addresses back into the pool.

### Multipath IPsec VPN

IPsec multipath allows encrypted tunnel traffic to be distributed across multiple sub-tunnels and CPU queues simultaneously. By grouping these sub-tunnels into a single logical super tunnel, FortiGate can utilize multiple CPU cores in parallel, significantly increasing VPN throughput without requiring changes to the overall tunnel design or addressing plan.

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

On the transmit side, when a traffic flow enters the IPsec driver, the super tunnel is selected based on destination/gateway, then a specific sub-tunnel is selected based on the 5-tuple of the flow. On the receive

<!-- page 3180 -->

side, because each sub-tunnel uses a different port, traffic arrives on different queues and can be processed by different CPUs.

All multipath sub-tunnels share a single IKE connection and a single Dead Peer Detection (DPD) instance. Each sub-tunnel maintains its own keepalive message. Up to 31 extra (child) paths are supported per IPsec tunnel, for 32 paths in total.

The following configurations are supported:

- `phase1-interface` only

- One `phase2-interface` per `phase1-interface`

- IKEv2 only

- NAT traversal must be set to `forced`

- Supported on all platforms (NPU and non-NPU)

- ADVPN and multipath can co-exist on the same IPsec gateway. See ADVPN co-existence with multipath (FortiOS 8.0.1).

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

In this example, an enterprise uses a FortiGate-VM as a hub (FGTD) connecting a branch office spoke (FGTA). The administrator enables multipath with 8 sub-tunnels on both devices. Traffic from the branch LAN to the hub LAN is distributed across 8 sub-tunnels and processed in parallel across available CPU cores, increasing throughput without any topology changes.

**Prerequisites:**

- Site-to-site VPN between two FortiGates only

- IKEv2 enabled on both peers

- NAT traversal set to `forced` on both peers

<!-- page 3181 -->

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

<!-- page 3182 -->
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

<!-- page 3183 -->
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

<!-- page 3184 -->
The parent tunnel (`multipath`) and all 8 sub-tunnels are grouped in the bundle with `algo=MPATH`, confirming the super tunnel is active.

### Troubleshooting and debugging

- Use to verify that encryption/decryption work is distributed across CPUs. If all traffic is on a single CPU, check that `multipath` is set to a non-zero value on both peers and that IKEv2 and `nattraversal forced` are configured.

```
diagnose vpn ipsec cpu
```

- Use to confirm sub-tunnels are established and in `status=up`. Sub-tunnels appear as `<phase1name>#<index>` with incrementing source ports (4501, 4502, ...).

```
diagnose vpn tunnel list
```

- Use to confirm the bundle is formed with `algo=MPATH` and the expected number of members. If the bundle shows fewer members than the configured `multipath` value, check that the responder's `multipath` value is sufficient to accept the proposed count.

```
diagnose vpn tunnel bundle-list
```

### ADVPN co-existence with multipath

ADVPN and multipath can co-exist on the same IPsec gateway. This allows both features to be configured together, though not extending multipath to ADVPN shortcut tunnels. The behavior is as follows:

- **Primary and static tunnels** (for example, a spoke-to-hub tunnel) continue to operate with multipath as described above — multiple sub-tunnels are negotiated and traffic is distributed across CPU cores.

- **ADVPN shortcut tunnels** (for example, spoke-to-spoke tunnels created by ADVPN auto-discovery) remain standard single-path tunnels. Multipath sub-tunnels (child SAs) are not created over ADVPN shortcuts.

No additional CLI configuration is required to enable co-existence. The `multipath` setting on the phase1-interface is unchanged. Enabling `multipath` on a phase1 that also has `auto-discovery-receiver` enabled is accepted.

## Phase 2 configuration

After phase 1 negotiations end successfully, phase 2 begins. In Phase 2, the VPN peer or client and the FortiGate exchange keys again to establish a secure communication channel. The phase 2 proposal parameters select the encryption and authentication algorithms needed to generate keys for protecting the implementation details of security associations (SAs). The keys are generated automatically using a Diffie-Hellman algorithm. Post-Quantum cryptographic algorithms can also be used in additional Key Exchange just like in phase 1.

<!-- page 3185 -->

The basic phase 2 settings associate IPsec phase 2 parameters with the phase 1 configuration that specifies the remote end point of the VPN tunnel. In most cases, you need to configure only basic Phase 2 settings.

Some settings can be configured in the CLI. The following options can be configured when you create a custom VPN tunnel by clicking *Create New* in the *Phase 2 selectors* table.

| **Command** | **Description** |
|---|---|
| **Name** | Phase 2 definition name. |
| **Encapsulation** | Define whether you encapsulate the entire IP packet or leave the original IP headers intact. • *Tunnel Mode*: The original IP header and payload are encrypted and encapsulated in ESP with a new IP header. Used for site-to-site and remote access VPNs where the gateway is the endpoint for the outer IP header. • *Transport Mode*: Only the payload is encrypted and encapsulated in ESP. The original header is used for the outer IP header. Used for VPNs between two hosts. For NAT traversal and IKEv2 over TCP, the ESP packet is further encapsulated in UDP or TCP. |
| **IP version** | *Tunnel Mode* only. Choose the IP version for the packet |
| **Named address** | *Tunnel Mode* only. Instead of defining the local and remote selector address directly in Phase 2 settings, select address objects instead. |
| **Local Address** | *Tunnel Mode* only. A value of `0.0.0.0/0` means all IP addresses behind the local VPN peer. Add a specific address or range to allow traffic from and to only this local address. See Quick mode selectors on page 3187. |
| **Remote Address** | *Tunnel Mode* only. Enter the destination IP address that corresponds to the recipients or network behind the remote VPN peer. A value of `0.0.0.0/0` means all IP addresses behind the remote VPN peer. See Quick mode selectors on page 3187. |

| **Advanced** | Select the encryption and authentication algorithms that will be proposed to the remote VPN peer. To establish a VPN connection, at least one of the proposals specified must match the configuration on the remote peer. |
|---|---|

| **Encryption** | The following symmetric-key encryption algorithms are available: • *NULL*: do not use an encryption algorithm. **Not recommended**. • *DES*: Digital Encryption Standard, a 64-bit block algorithm that uses a 56-bit key. **Not recommended**. • *3DES*: triple-DES; plain text is encrypted three times by three keys. **Not recommended**. • *AES128*: Advanced Encryption Standard, a 128-bit block algorithm that uses a 128-bit key. • *AES128GCM*: AES in Galois/Counter Mode, a 128-bit block algorithm that uses a 128-bit key. Only available for IKEv2. |
|---|---|

<!-- page 3186 -->

| **Command** | **Description** |
|---|---|

|  | • *AES192*: a 128-bit block algorithm that uses a 192-bit key. • *AES256*: a 128-bit block algorithm that uses a 256-bit key. • *AES256GCM*: AES in Galois/Counter Mode, a 128-bit block algorithm that uses a 256-bit key. Only available for IKEv2. • *CHACHA20POLY1305*: a 128-bit block algorithm that uses a 128-bit key and a symmetric cipher. Only available for IKEv2. See ChaCha20 and Poly1305 AEAD cipher on page 3189, AES-GCM for IKEv2 phase 1 on page 3190, and HMAC settings. |
|---|---|
| **Authentication** | The following message digests that check the message authenticity during an encrypted session are available: • *NULL*: do not use a message digest. **Not recommended**. • *MD5*: message digest 5. **Not recommended**. • *SHA1*: secure hash algorithm 1; a 160-bit message digest. **Not** **recommended**. • *SHA256*: a 256-bit message digest. • *SHA384*: a 384-bit message digest. • *SHA512*: a 512-bit message digest. See also HMAC settings. |
| **L2TP** | Enable or disable L2TP over IPsec. Typically used by native VPN clients such as Windows VPN client. See Native VPN as dialup client - Windows on page 3450. |
| **Replay Detection** | Replay attacks occur when an unauthorized party intercepts a series of IPsec packets and replays them back into the tunnel. Replay detection allows the FortiGate to check all IPsec packets to see if they have been received before. If any encrypted packets arrive out of order, the FortiGate discards them. Note that 64-bit extended sequence numbers (as described in RFC 4303, RFC 4304 as an addition to IKEv1, and RFC 5996 for IKEv2) are supported for IPsec when replay detection is enabled. |
| **Perfect Forward** **Secrecy (PFS)** | Perfect forward secrecy (PFS) improves security by forcing a new Diffie-Hellman exchange whenever keylife expires. |
| **Diffie-Hellman** **Group** | Asymmetric key algorithms used for public key cryptography. Select one or more from groups 1, 2, 5, and 14 through 32. At least one of the *Diffie-Hellman Groups* (DH) settings on the remote peer or client must match one the selections on the FortiGate. Failure to match one or more DH groups will result in failed negotiations. Fortinet recommends choosing DH groups in the range 15-21 and 28-32 for security best practices. |
| **Command** | **Description** |

| **Post Quantum** **Cryptography** **Additional Key** **Exchanges** | Enable quantum-resistant encryption by applying hybrid key exchange per RFC 9370 and RFC 9242. When creating a new PQC Additional KE group: • *Transform Type*: Each Transform type represents an additional round of KE exchange. Choose up to seven rounds or groups • *KE Groups*: Choose up to three Key Exchange groups from these Key Exchange Mechanisms (KEMs): *ML KEM (Kyber)*, *BIKE*, *HQC*, and *FRODO*. For more information, see Post-Quantum Cryptography for IPsec key exchange on page 3213. |
|---|---|
| **Local Port** | *Tunnel Mode* only. Enter the port number that the local VPN peer uses to transport traffic related to the specified service (protocol number). The range is from 0 to 65535. To specify all ports, select *All*, or enter `0`. |
| **Remote Port** | *Tunnel Mode* only. Enter the port number that the remote VPN peer uses to transport traffic related to the specified service (protocol number). To specify all ports, select *All*, or enter `0`. |
| **Protocol** | *Tunnel Mode* only. Enter the IP protocol number of the service. To specify all services, select *All*, or enter `0`. |
| **Auto-negotiate** | Select this option for the tunnel to be automatically renegotiated when the it expires. See Auto-negotiate on page 3188. This option is only available when the *Remote Gateway* mode in phase 1 is not a dialup user. |
| **Autokey Keep** **Alive** | Select this option for the tunnel to remain active when no data is being processed. |
| **Key Lifetime** | Select the method for determining when the phase 2 key expires: • *Seconds* • *Kilobytes* • *Both* Enter a corresponding value for *Seconds* and/or *Kilobytes* in the text boxes. If *Both* is selected, the key expires when either the time has passed or the number of kilobytes have been processed. |

<!-- page 3187 -->

### Quick mode selectors

Quick mode selectors determine which IP addresses can perform IKE negotiations to establish a tunnel. By only allowing authorized IP addresses access to the VPN tunnel, the network is more secure.

The default settings are as broad as possible: any IP address or configured address object using any protocol on any port.

<!-- page 3188 -->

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

If the tunnel goes down, the auto-negotiate feature (when enabled) attempts to re-establish the tunnel. Auto-negotiate initiates the phase 2 SA negotiation automatically, repeating every five seconds until the SA is established.

<!-- page 3189 -->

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

The `dhcp-ipsec` option lets the FortiGate assign IP addresses to FortiClient dialup clients through a DHCP server or relay in IKEv1. This option is only available if the remote gateway in the phase 1 configuration is set to dialup user and `mode-cfg` is disabled.

With `dhcp-ipsec`, the FortiGate dialup server acts as a proxy for FortiClient dialup clients that have VIP addresses on the subnet of the private network behind the FortiGate. In this case, the FortiGate dialup server acts as a proxy on the local private network for the FortiClient dialup client. A host on the network behind the dialup server issues an ARP request, corresponding to the device MAC address of the FortiClient host (when a remote server sends an ARP to the local FortiClient dialup client). The FortiGate then answers the ARP request on behalf of the FortiClient host, and then forwards the associated traffic to the FortiClient host through the tunnel.

Acting as a proxy prevents the VIP address assigned to the FortiClient dialup client from causing possible ARP broadcast problems—the normal and VIP addresses can confuse some network switches when two addresses have the same MAC address.

Bypassing the FortiGate and using DHCP is not recommended. Using `mode-cfg` or IPAM is preferred.

### ChaCha20 and Poly1305 AEAD cipher

In IKEv2 to support RFC 7634, the ChaCha20 and Poly1305 crypto algorithms can be used together as a combined mode AEAD cipher (like AES-GCM) in the `crypto_ftnt` cipher in `cipher_chacha20poly1305.c`:

<!-- page 3190 -->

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

## Tunneling protocol and encapsulation

Fortinet’s IPsec VPN offers the following options for tunneling and encapsulation:

- Native ESP

- UDP encapsulation

- TCP encapsulation with Fortinet proprietary extension

- TCP encapsulation using RFC 8229

- TCP encapsulation using RFC 8229 with TLS 1.3

When ESP is used without encapsulation, it connects directly over IP Protocol 50. When ESP is encapsulated within UDP, it uses UDP/500 and UDP/4500 for NAT traversal, which are the options for dialup IPsec VPN. Furthermore the port can be modified on a per-VDOM basis.

FortiGate can also operate in an Auto-transport mode where UDP will be attempted first before failing over to TCP or TCP with TLS. By default, TCP encapsulation and Auto-transport is disabled per VDOM. However, once enabled, tunnels can be changed to use Auto-transport mode.

This allows IPsec to encapsulate ESP packets within TCP and operate on TCP port 443 (default), enabling ESP packets to traverse carrier networks where direct IPsec traffic is blocked or impeded by carrier-grade NAT.

This feature requires using IKE version 2. For remote access over dialup tunnels, it also requires FortiClient 7.4.1 or later.

### Tunnel and encapsulation settings

In the GUI, go to *VPN > VPN Tunnels* and select the *Settings* tab:

<!-- page 3191 -->

In the CLI:

```
config system settings
    set ike-tcp-service {enable | disable}
    set ike-tls-service {enable | disable}
end
```

Both settings are per-vdom settings to control whether IKE over TCP and TLS is used in VPN tunnels. These settings are disabled by default.

When `ike-tcp-service` is enabled, dialup VPNs configured in the VDOM will behave as the *Auto* transport option - transport over UDP will be preferred, but when the IKE connection cannot be made over UDP, communication will be attempted in TCP or TLS. For site-to-site VPNs, you must set the transport option to *Auto* to use TCP or TLS.

When disabled (default), dialup VPNs will not attempt to connect over TCP.

Upgrading from 7.6 and lower:

**1.** If a dynamic-type dialup VPN with auto or TCP transport mode exists, the `ike-tcp-service` setting is enabled for the VDOM. **2.** If a static VPN with TCP transport mode exists, the `ike-tcp-service` setting is enabled for the VDOM. **3.** If a static VPN with auto transport mode exists, that VPN will be changed to use transport UDP.

<!-- page 3192 -->

For more information:

- Configurable UDP port for IKE on page 3192

- Encapsulate ESP packets within TCP headers on page 3199

- GUI warnings for IKE-TCP port conflicts on page 3201

- TLS 1.3 based VPN over TCP on page 3205

### Configurable UDP port for IKE

Some ISPs block UDP port 500 or UDP port 4500, preventing an IPsec VPN from being negotiated and established. FortiOS allows the IKE port to be changed to an alternate UDP port to work around this restriction. Additionally, up to three extra UDP ports can be configured to receive IKE negotiations simultaneously. These ports are automatically added to the local-in policy so that IKE traffic can pass through the firewall without manual policy configuration.

Even if the IKE port is changed, FortiGate will continue to listen on UDP port 50 and 4500, per RFC requirements.

**To set the IKE port in the GUI:**

**1.** Go to *VPN > VPN Tunnels* and select the *Settings* tab. **2.** Edit the *UDP port for IKE/IPsec traffic* field.

**3.** Click *OK*.

**To set the IKE port in the CLI:**

```
config system settings
    set ike-port <integer>
end
```

| **Command** | **Description** |
|---|---|
| `ike-port <integer>` | UDP port for IKE/IPsec traffic (1024 - 65535, default = 500, special = 500 and 443). |

<!-- page 3193 -->

**To set the IKE extra port in the CLI:**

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

<!-- page 3194 -->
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

<!-- page 3195 -->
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

<!-- page 3196 -->
### Example 3: UDP port 443 for dialup IPsec VPN

This example demonstrates a simple VPN configuration utilizing IKEv2 over UDP/443 between a Dialup VPN Gateway (FGTD) and a VPN Client (FGTA) where both ends utilize UDP/443 for IKEv2 negotiations.

**To configure the hub FortiGate, FGTD:**

**1.** Configure the IKE port:

```
config system settings
    set ike-port 443
end
```

**2.** Configure an IPSec VPN tunnel:

```
config vpn ipsec phase1-interface
    edit "tofgta"
        set type dynamic
        set interface "port13"
        set ike-version 2
        set peertype any
        set net-device disable
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set dhgrp 20 21
        set transport auto
        set psksecret <password>
    next
end
config vpn ipsec phase2-interface
    edit "tofgta"
        set phase1name "tofgta"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm
chacha20poly1305
        set dhgrp 20 21
    next
end
```

**3.** Configure a firewall policy:

```
config firewall policy
    edit 1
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
end
```

<!-- page 3197 -->
**To configure the spoke FortiGate, FGTA:**

**1.** Configure the IKE port:

```
config system settings
    set ike-port 443
end
```

**2.** Configure an IPSec VPN tunnel:

```
config vpn ipsec phase1-interface
    edit "tofgtd"
        set interface "port9"
        set ike-version 2
        set peertype any
        set net-device disable
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set dhgrp 20 21
        set transport auto
        set remote-gw 173.1.1.1
        set psksecret <password>
    next
end
config vpn ipsec phase2-interface
    edit "tofgtd"
        set phase1name "tofgtd"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm
chacha20poly1305
        set dhgrp 20 21
    next
end
```

**3.** Configure a firewall policy:

```
config firewall policy
    edit 1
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
end
```

<!-- page 3198 -->
**To verify the IPsec VPN tunnel status:**

Note that `addr` shows the UDP custom port value and `transport` shows `UDP`.

```
# diagnose vpn ike gateway list
vd: root/0
name: tofgtd
version: 2
interface: port9 15
addr: 11.101.1.1:443-> 173.1.1.1:443
tun_id: 173.1.1.1/::173.1.1.1
remote_location: 0.0.0.0
network-id: 0
transport: UDP
created: 642s ago
peer-id: 173.1.1.1
peer-id-auth: no
nat: me
pending-queue: 0
PPK: no
IKE SA: created 1/1
                     established 1/1
                                      time 10/10/10 ms
IPsec SA: created 1/1
                       established 1/1
                                        time 10/10/10 ms
  id/spi: 5 ea6ed73ac96d8151/df3decebc465a65f
  direction: initiator
  status: established 642-642s ago = 10ms
  proposal: aes128-sha256
  child: no
  SK_ei: d09da40c2a7b9989-cf5538d9462a81e4
  SK_er: 6a9d32b1b60a201b-aec078baabffa9c7
  SK_ai: 248682bcff1866ea-444582d14090b9ac-de08d11d6a5f58a7-5e3fdb29f53d25c2
  SK_ar: caa2d26a92aac4ad-bcd92aa0018aa398-e3088448964778cb-499e8b05acffb64b
  PPK: no
  message-id sent/recv: 2/0
  QKD: no
  PQC-KEM (IKE): no
  PQC-KEM (all IPsec): no
  lifetime/rekey: 86400/85457
  DPD sent/recv: 00000000/00000000
  peer-id: 173.1.1.1
```

<!-- page 3199 -->
### Encapsulate ESP packets within TCP headers

FortiOS supports encapsulation of IKE and ESP packets within Transmission Control Protocol (TCP) headers, in accordance with RFC 8229. This allows IKE & ESP packets to be assigned a TCP port number that enables them to traverse over carrier networks where direct IPsec traffic is blocked or impeded by carrier-grade NAT. This standards-based TCP encapsulation method is also supported across multiple vendors, ensuring that you can maintain a secure and efficient network, while also having the flexibility to choose the hardware that aligns best with your requirements.

This feature only works with IKE version 2, and it does not support ADVPN or NPU offloading.

You can choose between a standards-based (RFC 8229) or Fortinet-proprietary method to encapsulate IKE and ESP traffic within TCP headers. This table compares the encapsulation methods. Using the standards-based method is recommended.

| **Encapsulation** **method** | **Dialup IPsec VPN** **using FortiClient** | **IPsec VPN** **between** **FortiGate to** **FortiGate** | **IPsec VPN** **between** **FortiGate and 3rd** **party device** | **Support TLS 1.3** |
|---|---|---|---|---|
| RFC 8229 compliant (`fortinet-esp` disabled) | Supported. For example, see Dialup IPsec VPN using custom TCP port on page 3568. | Supported. | Supported. | Yes. See TLS 1.3 based VPN over TCP on page 3205. |
| Fortinet propriety (`fortinet-esp` enabled) | Not supported | Supported. See VPN over TCP with Fortinet proprietary encapsulation on page 3312. | Not supported | No |

**To configure TCP encapsulation for IPsec VPN:**

**1.** Go to *VPN > VPN Tunnels* and select the *Settings* tab. **2.** Enable *Allow VPN negotiation over TCP*. **3.** Optionally, enable *TCP*. **4.** Optionally, change the *TCP port*. **5.** Click *OK*.

**To configure TCP encapsulation for IPsec VPN in the CLI:**

```
config system settings
    set ike-tcp-service {enable | disable}
    set ike-tls-service {enable | disable}
    set ike-tcp-port <port>
end
```

<!-- page 3200 -->
| **Command** | **Description** |
|---|---|
| `ike-tcp-service {enable \|` `disable}` | Enable/disable the use of TCP transport for IKE and ESP. Disabled by default. This is a per-VDOM setting |
| `ike-tls-service {enable \|` `disable}` | When ike-tcp-service is enabled, enable/disable the use of TLS 1.3 |
| `ike-tcp-port <port>` | Set the TCP port for IKE/IPsec traffic (1 - 65535, default = 443). By default, IKE listens on port 4500 when ike-tcp-port is configured as 4500. If ike-tcp-port is configured on any other port, the IKE daemon listens on port 4500 and port 11443 while traffic enters on the ike-tcp-port and redirects to port 11443 |

```
config vpn ipsec phase1-interface
    edit <name>
        set ike-version 2
        set transport {auto | udp}
        set fortinet-esp {enable | disable}
    next
end
```

| **Command** | **Description** |
|---|---|
| `transport {auto \| udp}` | This setting is only available in a site-to-site VPN configuration (type is either static or ddns). Set the IKE transport protocol: • `auto`: use UDP transport for IKE and ESP, with automatic fallback to TCP transport if UDP attempt fails for timeout threshold. • `udp`: use UDP transport for IKE and ESP only. |
| `fortinet-esp {enable \|` `disable}` | The Fortinet propriety feature is designed to offload IPsec VPN traffic to Fortinet’s NP (Network Processor) ASICs to improve performance. This command enables or disables encapsulation of ESP (Encapsulating Security Payload) packets within non-standard TCP headers. • `disable`: Encapsulates ESP packets using standard TCP headers. This is the default option. • `enable`: Encapsulates ESP packets using non-standard TCP headers. This feature is not supported in the following scenarios: • When FortiGate is configured as Dialup IPsec VPN server for remote access when using FortiClient as dialup client. • In multi-vendor environments that use TCP encapsulation for ESP packets. Make sure that this setting is disabled for these two scenarios to ensure uninterrupted ESP packet flow encapsulated within standard TCP headers. |

> This feature is not supported in the following scenarios: • When FortiGate is configured as Dialup IPsec VPN server for remote access when using FortiClient as dialup client. • In multi-vendor environments that use TCP encapsulation for ESP packets. Make sure that this setting is disabled for these two scenarios to ensure uninterrupted ESP packet flow encapsulated within standard TCP headers.
> When using TCP port 443 for IKE/IPsec traffic, GUI access can be affected for interfaces that are bound to an IPsec tunnel when the GUI admin port is also using port 443. To ensure continued functionality, change either the IKE/IPsec port or the administrative access port. See GUI warnings for IKE-TCP port conflicts on page 3201. **To change the administrative access port:** `config system global` `set admin-sport <port>` `end` `admin-sport <port>` Set the administrative access port for HTTPS (1 - 65535, default = 443). For port conflicts with ZTNA and Agentless VPN, ZTNA and Agentless VPN will take precedence. To avoid any port conflicts with other services, review the FortiOS Ports guide for other incoming ports used on the FortiGate.
> `config system global` `set admin-sport <port>` `end`

| `admin-sport <port>` | Set the administrative access port for HTTPS (1 - 65535, default = 443). |
|---|---|

<!-- page 3201 -->

### GUI warnings for IKE-TCP port conflicts

TCP port 443 is used by default when TCP over VPN is enabled to encapsulate ESP packets within TCP headers.

If administrators assign port 443 for HTTPS administrative access on an interface that is also bound to an IPsec tunnel, FortiOS will display a warning indicating that HTTPS access on that port will no longer be available. This is because port 443 is also used for IKE over TCP, and in such cases, IKE takes precedence over HTTPS, resulting in the loss of GUI access on that interface.

The default IKE-TCP value of port 443 is only applicable to new FortiGate configurations with FortiOS 7.6.1 and above. If FortiOS is upgraded to 7.6.1 and above, the `ike-tcp-port` value from before the upgrade is retained. Furthermore, by default IKE listens on port 4500 when `ike-tcp-port` is configured as 4500. If `ike-tcp-port` is configured on any other port, the IKE daemon listens on port 4500 and port 11443 while traffic enters on the `ike-tcp-port` and redirects to port 11443. Therefore, when the `ike-tcp-port` is set to 443 by default, do not use port 443, 11443, or 4500 for HTTPS GUI access.

Warnings that may appear include the following:

- In *System > Settings > Access*, a warning is displayed for the *Administrator Settings > HTTPS port* field when the entered HTTPS port conflicts with the IKE-TCP port. This happens even if *Allow VPN negotiation* *over TCP* is disabled.

<!-- page 3202 -->

- In *VPN > VPN Tunnels*, a warning is displayed for the *Network > Interfaces* field when the HTTPS port conflicts with IKE-TCP port and the selected port has HTTPS allow access.

<!-- page 3203 -->

- In *VPN > VPN Wizard*, a warning is displayed in the *Local FortiGate* configuration page where *Incoming* *interface that binds to tunnel* field has a port conflicts with IKE-TCP port and the selected port has HTTPS allow access.

<!-- page 3204 -->

- In *Security Fabric > Security Rating*, a *Security Posture* failure is flagged for the *HTTPS Port Conflict with* *IKE Port* check, indicating a configuration issue. Likewise, a *Security Ratings Insights* recommendation is listed. This occurs when the HTTPS port conflicts with the IKE port when a tunnel is configured and TCP over VPN is enabled.

<!-- page 3205 -->

### TLS 1.3 based VPN over TCP

IKE based VPN tunnels can be configured to be ESP, UDP or TCP based. When TCP is used as the transport protocol, IKE and ESP packets are encapsulated in TCP in the port that you specified.

In this enhancement, TLS 1.3 is added as an option for VPN over TCP. The TLS option can be selected when *Allow VPN negotiation over TCP* is enabled in the *VPN > VPN Tunnels > Settings* page. With TLS enabled, IKE and ESP traffic are transported over TLS.

This option is supported for Site-to-Site and Dial-up VPN between FortiGates. FortiClient endpoints do not currently support TLS based VPN over TCP.

For information about configurations and usage, see Tunnel and encapsulation settings on page 3190.

### Example

An IKEv2 over TLS 1.3 VPN tunnel is formed between a VPN Client (FGTA) and a dialup VPN Gateway (FGTD).

**To configure the hub FortiGate, FGTD, in the GUI:**

**1.** Go to *VPN > VPN Tunnels* and select the *Settings* tab. **2.** Enable *Allow VPN negotiation over TCP*. **3.** Enable *Use TLS*. **4.** Click *OK*. **5.** Go to *VPN > VPN Tunnels*, select the *Tunnels* tab, and click *Create new > Custom IPsec tunnel*. **6.** Configure the following settings:

| **Field** | **Value** |
|---|---|
| *Name* | tofgta |
| *Remote gateway* | Dialup user |
| *Interface* | port13 |
| *Authentication Method* | Signature |
| *Certificate name* | Select your certificate |
| *IKE* | Version 2 (default) |

**7.** In the *Phase 2 selectors* table, click *Create New* and configure the following:

| **Field** | **Value** |
|---|---|
| *Name* | tofgta |
| *Encryption – authentication* | Remove all SHA1 based entries |

<!-- page 3206 -->

**8.** Click *OK* to save the phase 2 selector. **9.** Click *OK* to save the tunnel. **10.** Create firewall policies to allow traffic from *tofgta* to a protected network, and to allow traffic from a protected network to *tofgta*.

**To configure the hub FortiGate, FGTD, in the CLI:**

```
config system settings
    set ike-tcp-service enable
    set ike-tls-service enable
end
config vpn ipsec phase1-interface
    edit "tofgta"
        set type dynamic
        set interface "port13"
        set ike-version 2
        set authmethod signature
        set peertype any
        set net-device disable
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set dhgrp 20 21
        set certificate "test1"
    next
end
config vpn ipsec phase2-interface
    edit "tofgta"
        set phase1name "tofgta"
        set proposal aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305
        set dhgrp 20 21
    next
end
config firewall policy
    edit 1
        set srcintf "port2"
        set dstintf "tofgta"
        set action accept
        set srcaddr "192.168.5.0"
        set dstaddr "10.1.100.0"
        set schedule "always"
        set service "ALL"
    next
    edit 2
        set srcintf "tofgta"
        set dstintf "port2"
        set action accept
        set srcaddr "10.1.100.0"
        set dstaddr "192.168.5.0"
        set schedule "always"
        set service "ALL"
    next
end
```

<!-- page 3207 -->
**To configure the dialup client FortiGate, FGTA, on the GUI:**

**1.** Go to *VPN > VPN Tunnels* and select the *Settings* tab. **2.** Enable *Allow VPN negotiation over TCP*. **3.** Enable *Use TLS*. **4.** Click *OK*. **5.** Go to *VPN > VPN Tunnels*, select the *Tunnels* tab, and click *Create new > Custom IPsec tunnel*. **6.** Configure the following settings:

| **Field** | **Value** |
|---|---|
| *Name* | tofgtd |
| *Remote gateway* | Static IP address |
| *IP address* | 173.1.1.1 |
| *Interface* | port9 |
| *Transport* | Auto |
| *Authentication Method* | Signature |
| *Certificate name* | Select your certificate |
| *IKE* | Version 2 (default) |

**7.** In the *Phase 2 selectors* table, click *Create New* and configure the following:

| **Field** | **Value** |
|---|---|
| *Name* | tofgtd |
| *Encryption – authentication* | Remove all SHA1 based entries |

**8.** Click *OK* to save the phase 2 selector. **9.** Click *OK* to save the tunnel. **10.** Create firewall policies to allow traffic from *tofgtd* to a protected network, and to allow traffic from a protected network to *tofgtd*.

**To configure the dialup client FortiGate, FGTA, on the CLI:**

```
config system settings
    set ike-tcp-service enable
    set ike-tls-service enable
end
config vpn ipsec phase1-interface
    edit "tofgtd"
        set interface "port9"
        set ike-version 2
        set authmethod signature
        set peertype any
        set net-device disable
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set dhgrp 20 21
        set transport auto
        set remote-gw 173.1.1.1
        set certificate "test3"
    next
end
config vpn ipsec phase2-interface
    edit "tofgtd"
        set phase1name "tofgtd"
        set proposal aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305
        set dhgrp 20 21
    next
end
config firewall policy
    edit 1
        set srcintf "port2"
        set dstintf "tofgtd"
        set action accept
        set srcaddr "10.1.100.0"
        set dstaddr "192.168.5.0"
        set schedule "always"
        set service "ALL"
    next
    edit 2
        set srcintf "tofgtd"
        set dstintf "port2"
        set action accept
        set srcaddr "192.168.5.0"
        set dstaddr "10.1.100.0"
        set schedule "always"
        set service "ALL"
    next
end
```

<!-- page 3208 -->
### Verification

When the tunnel is established, run the following debugs on FGTA to verify:

```
# diagnose vpn ike gateway list
vd: root/0
name: tofgtd
version: 2
interface: port9 15
addr: 11.101.1.1:443 -> 173.1.1.1:7179
tun_id: 173.1.1.1/::173.1.1.1
remote_location: 0.0.0.0
network-id: 0
transport: TLS
tcp-tx-1m-rate : 0 kbps
tcp-tx-5m-rate : 0 kbps
tcp-tx-drop
               : 0
tcp-rx-1m-rate : 0 kbps
tcp-rx-5m-rate : 0 kbps
tcp-rx-drop
               : 0
created: 4968s ago
peer-id: C = CA, ST = BC, L = Burnaby, O = Fortinet, OU = QA, CN = test3
peer-id-auth: yes
pending-queue: 0
PPK: no
IKE SA: created 1/2
                     established 0/1
                                      time 0/0/0 ms
IPsec SA: created 1/2
                       established 1/1
                                        time 0/0/0 ms
  id/spi: 3 823c08a1ddd29111/9e2f8c8339d5ba43
  direction: responder
  status: established 4948-4948s ago = 0ms
  proposal: aes128-sha256
  child: no
  SK_ei: bf126e0a84efa7ff-8d6e8c56694a1850
  SK_er: 78c57cbadd9d949c-ff88391ff06083ee
  SK_ai: 451eec850591848d-10d9deae1e58df5a-741e1cadf1922d98-a81086392bcfd0e2
  SK_ar: c83ecb5fb337286a-908b54e1454e859f-8e5ad8c4fd5184c3-48ea79a494ad6bef
  PPK: no
  message-id sent/recv: 0/2
  QKD: no
  PQC-KEM (IKE): no
  PQC-KEM (all IPsec): no
  lifetime/rekey: 86400/81181
  DPD sent/recv: 00000000/00000000
  peer-id: C = CA, ST = BC, L = Burnaby, O = Fortinet, OU = QA, CN = test3
```

<!-- page 3209 -->
**To verify the TLS connection in IPsec VPN tunnel real-time debugs:**

```
# diagnose debug application ike 127
ike V=root:0:tofgtd: going to be deleted
ike V=root:0:tofgtd: reset TCP ports and transport mode
...
ike V=root:tcp deletes tcp-transport(vd=0, vrf=0, intf=15:15, 11.101.1.1:443->173.1.1.1:7179
sock=43 refcnt=2 ph1=0x55c2b67379e0) (1).
ike V=root:tcp destroys tcp-transport(vd=0, vrf=0, intf=15:15, 11.101.1.1:443->173.1.1.1:7179
sock=43 refcnt=0 ph1=(nil)) (0).
ike V=root:0:tofgtd: set oper down
ike V=root:0:tofgtd: schedule auto-negotiate
ike V=root:0:tofgtd: auto-negotiate connection
ike V=root:0:tofgtd:tofgtd: created connection: 0x55c2b673f5d0 15 11.101.1.1->173.1.1.1:443.
ike V=root:0:tofgtd:tofgtd: chosen to populate IKE_SA traffic-selectors
ike V=root:0:tofgtd: no suitable IKE_SA, queuing CHILD_SA request and initiating IKE_SA
negotiation
ike V=root:tls connection is inprogress tcp-transport(vd=0, vrf=0, intf=15:15, 11.101.1.1:7007-
>173.1.1.1:443 sock=41 refcnt=2 ph1=0x55c2b6730a10) (1).
ike V=root:0:tofgtd:4: generate DH public value request pending
ike V=root:tcp accepts ike tcp-transport(vd=0, vrf=0, intf=0:15, 11.101.1.1:443->173.1.1.1:4205
sock=43 refcnt=2 ph1=(nil)) (2).
ike V=root:tls connecting, ssl_want(2)
ike V=root:tls accepting.
ike V=root:tls connected, IKE tcp prefix sent
ike V=root:0:tofgtd:4: create NAT-D hash local 11.101.1.1/7007 remote 173.1.1.1/443
ike V=root:tls accepted tcp-transport(vd=0, vrf=0, intf=0:15, 11.101.1.1:443->173.1.1.1:4205
sock=43 refcnt=2 ph1=(nil)).
ike V=root:tls verified connection tcp-transport(vd=0, vrf=0, intf=0:15, 11.101.1.1:443-
>173.1.1.1:4205 sock=43 refcnt=2 ph1=(nil)).
ike V=root:0: tcp comes 173.1.1.1:443->11.101.1.1:7007,ifindex=15,vrf=0,len=264....
...
```

<!-- page 3210 -->
## Post-Quantum readiness

Post-quantum readiness is the ability of a system to remain secure and trustworthy in the presence of large scale quantum computers. A strategy for post-quantum readiness should build on top of existing frameworks without requiring disruptive design changes when quantum attacks become practical.

Practically speaking, systems must ensure:

- Confidentiality is protected against Harvest Now, Decrypt Later (HNDL) attacks

- Authentication and trust do not solely depend on traditional methods that can be broken, such as RSA and ECC

- Multiple cryptographic paths can inter-operate together

Harvest Now, Decrypt Later (HNDL) attacks can capture encrypted VPN traffic today, and decrypt it later once quantum computers become viable and available for breaking current public-key cryptography. This could enable attackers to recover session secrets by breaking key exchange mechanisms and retroactively decrypt stored traffic. It may also allow the recovery of private keys used for authentication.

In IKEv2-based VPN, post-quantum readiness requires adhering to new standards around key establishments and authentication. Traditionally, IKEv2 relies on Diffie-Hellman (DH) for key exchange and RSA or ECDSA for authentication. Post-quantum readiness requires that DH be replaced or augmented with Post Quantum Cryptography (PQC) or Quantum Key Distribution (QKD). Additionally, traditional signature authentication algorithms are replaced with PQC-based signatures.

In terms of RFCs, the following enables post-quantum readiness in IKEv2:

<!-- page 3211 -->

| **RFC** | **Security Property** | **Effect** |
|---|---|---|
| RFC 9370 | Quantum-safe secrecy | Introduce Key Encapsulation Mechanisms (KEMs) to IKEv2, allowing post-quantum algorithms such as ML-KEM to participate directly in the IKE_SA_INIT exchange. This effectively prevents future decryption of captured traffic. This aligns with NIST FIPS 203 (ML-KEM). |
| RFC 9242 | Hybrid Key Exchange | Migrate to defense-in-depth by allowing multiple key exchange methods to be combined in a single IKEv2 exchange. This is typically applied using classical DH and post-quantum KEM together, effectively ensuring interoperability during migration but protecting against weaknesses of a single algorithm. |
| RFC 8784 | Out-of-band entropy | This allows IKEv2 to mix an external preshared key (PPK) into the key derivation process, adding entropy and enabling integration of offline secrets or QKD- derived keys. |
| RFC 7427 | Quantum-safe authentication | Modernize IKEv2 signature authentication making it algorithm-agnostic rather than based on RSA or ECDSA. This effectively allows certificates with PQC public keys to be used, and post-quantum signature algorithms like ML-DSA (FIPS 204) and SLH-DSA (FIPS 205) to be used in IKE_AUTH. |

To further illustrate the interaction between these standards with IKEv2’s message exchanges:

<!-- page 3212 -->

FortiGate’s post-quantum strategy for IPsec VPNs is a layered and modular approach based on the aforementioned standards. It ensures that both key establishment and authentication are protected against future quantum exploits. Furthermore, it preserves current IKEv2 interoperability, allowing companies to continue using IKEv2-based VPNs while adopting new emerging standards.

Administrators can consider a progressive adoption of the features in phases:

| **Phase** | **What administrators deploy** | **Standards anchor** |
|---|---|---|
| Near term | IKEv2 + Hybrid PQC key exchange | RFC 9242, RFC 9370, FIPS 203 |
| Authentication upgrade | PQC-based VPN authentication | RFC 7427, FIPS 204/205 |
| Advanced environments | QKD-backed IPsec keys | ETSI GS QKD 014 |
| Target state | Full hybrid (DH + PQC + QKD + PQ signatures) | Combined |

<!-- page 3213 -->

For more information:

| Post-Quantum Cryptography for IPsec key exchange | Explore applying PQC with classical DH for a hybrid key exchange. |
|---|---|
| Signature authentication for VPNs using Post Quantum Cryptography | Modernize IKEv2 authentication by decoupling from RSA/ECDSA and enabling post-quantum signature algorithms for VPN authentication. |
| IPsec key retrieval with a QKD system | Retrieve keying material from an external QKD system, bypassing computational key exchange entirely for IPsec SAs. |
| Applying hybrid QKD and PQC in IPsec key establishment | Apply both PQC in hybrid key exchange and QKD together. |
| Post-Quantum Preshared Key support | PPK adds a separate pre-shared key that is mixed into the IKEv2 key- derivation process, restoring quantum resistance. |

Post-quantum cryptographic algorithms are applied to the key encapsulation mechanism (ML-KEM) and the digital signatures (ML-DSA) used during IKE tunnel setup. The symmetric encryption applied to tunneled traffic is unchanged. The added encapsulation/decapsulation compute for ML-KEM key exchange in IKE introduces a small per-negotiation delay, which can reduce aggregate tunnel setup and rekey rates on gateways handling large numbers of concurrent SAs. However, once the tunnel is established, bulk ESP traffic encryption and decryption uses the same symmetric ciphers as a traditional deployment, such as AES-256-GCM, which continue to be fully offloaded by NP7, so sustained IPsec throughput is unaffected.

### Post-Quantum Cryptography for IPsec key exchange

IPsec key exchange supports Post-Quantum Cryptography (PQC) to enhance security with algorithms that protect against quantum computer attacks. This update ensures future-proof encryption and addresses vulnerabilities in traditional methods, aligning with upcoming security standards.

PQC in IPsec applies Hybrid Key Exchange per RFC 9370, which extends IKEv2 to perform multiple key exchanges in a single IKE SA establishment. It uses the IKE_INTERMEDIATE exchange from RFC 9242 to carry extra Key Exchanges (KEs) during initial SA setup. And it uses IKE_FOLLOWUP_KE for additional key exchanges when rekeying the IKE SA or creating additional child SAs in IKEv2 Phase 2.

In addition to the classic DH key exchange, one or more post quantum Key Exchange Mechanisms (KEMs), such as ML KEM (Kyber), BIKE, HQC and FRODO are supported. When configuring Phase1 VPN settings, choose up to three KE groups in each round of additional key exchanges. Choose up to seven rounds of additional key exchanges (for example, ADDKE1, ADDKE2, and so on).

While FortiOS allows users to specify various KE groups and mechanisms, only the following KE groups are standardized by NIST and are FIPS 203 compliant:

- ML-KEM-512

- ML-KEM-768

- ML-KEM-1024

FIPS 203, also known as the Module-Lattice-Based Key-Encapsulation Mechanism (ML-KEM) Standard, is a set of guidelines established by the National Institute of Standards and Technology (NIST). These guidelines

<!-- page 3214 -->

specify the use of lattice-based cryptographic algorithms for key encapsulation mechanisms, which are crucial for secure communication in various applications.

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

### Example

A financial institution uses IPsec VPN to move sensitive customer data, such as account numbers, social insurance numbers, and credit card information. The current encryption used is based on traditional algorithms, which could be vulnerable to attacks from quantum computers in the future. By implementing Post-Quantum Cryptography, the financial institution can ensure that their data remains secure even as technology advances, protecting themselves and their customers from potential breaches due to advancements in computing power. This ensures compliance with regulatory requirements and maintains customer trust.

<!-- page 3215 -->

**To enable PQC in the GUI:**

This is a site-to-site VPN setup. Only the new configuration is being demonstrated in the GUI for this example. For more information, see Basic site-to-site VPN with pre-shared key on page 3264.

**1.** Go to *VPN > VPN Tunnels*.

**2.** Double-click the VPN Tunnel to open it for editing. **3.** Scroll down to *Post Quantum Cryptography Additional Key Exchanges*, and click *Create new*.

**4.** Set *Transform  type*. Each transform type represents an additional round of KE exchange in addition to the DH group Key Exchange. A total of seven transform types can be created. **5.** For each *Transform  type*, select up to three *KE groups*, and click *OK*.

<!-- page 3216 -->

**6.** In *Phase 2 selectors*, click *Create new* and repeat the steps above.

**7.** Click *OK* to save the tunnel.

<!-- page 3217 -->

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

<!-- page 3218 -->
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

<!-- page 3220 -->
### IPsec key retrieval with a QKD system

FortiGates support IPsec key retrieval with a quantum key distribution (QKD) system using the ETSI standardized API. A QKD server, which is also referred to as Key Management Entity (KME) or Key Management

<!-- page 3221 -->

Server (KMS) is responsible for delivering quantum-generated cryptographic keys for FortiGate to use in IKE SAs.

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

<!-- page 3222 -->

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

**2.** Configure FGT-D:

<!-- page 3223 -->

**a.** Configure the QKD profile:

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

<!-- page 3224 -->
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
       seqno=3 esn=0 replaywin_lastseq=00000002 qat=0 hash_search_len=1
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

<!-- page 3225 -->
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

<!-- page 3226 -->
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

### Example

<!-- page 3227 -->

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

<!-- page 3228 -->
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

<!-- page 3229 -->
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
       seqno=1 esn=0 replaywin_lastseq=00000000 qat=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=3329/3600
  dec: spi=450287b6 esp=aes key=16 42551cf97c77fb110f44574e0b33b36a
       ah=sha1 key=20 640b627fb80f4342a488349bdd35437db381640c
  enc: spi=a8a6afc3 esp=aes key=16 238c43ac7ee569c20ba5861fb8336c9a
       ah=sha1 key=20 d1226a16bfecb186148aafbce42a5da34e246afb
  dec:pkts/bytes=0/0, enc:pkts/bytes=0/0
  npu_flag=03 npu_rgwy=173.1.1.1 npu_lgwy=11.101.1.1 npu_selid=1 dec_npuid=1 enc_npuid=1
```

**4.** Verify IKE debug messages on:

<!-- page 3230 -->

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

<!-- page 3231 -->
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

### Post-Quantum Preshared Key support

IKEv2, by design, does not mix the pre-shared key (PSK) into the Diffie-Hellman (DH) secret when generating the IKE SA keys. This means an attacker with a quantum computer who breaks the DH exchange could derive the IKE SA keys. Post-Quantum Preshared Key (PPK) fixes this by introducing a separate pre-shared key that is mixed into the IKEv2 key-derivation process, restoring quantum resistance.

PPK defends against Harvest Now, Decrypt Later (HNDL) attacks, where adversaries capture encrypted VPN traffic today with the intent of decrypting it once sufficiently powerful quantum computers become available.

PPK is based on RFC 8784: Mixing Preshared Keys in IKEv2 for Post-quantum Security. It is supported in IKEv2 IPsec VPN tunnels between two FortiGates. Starting with FortiClient 8.0, FortiClient-to-FortiGate VPN tunnels also support PPK, providing an extra layer of security against quantum threats. On the FortiGate (responder) side, PPK is enabled in the IPsec phase1-interface configuration. On the FortiClient (initiator) side, it is enabled

<!-- page 3232 -->

through FortiClient EMS XML profile options. Both sides must share the same PPK secret and identity for the tunnel to establish.

PPK is one of two post-quantum approaches available in FortiOS. FortiOS 7.6.1+ also supports PQC Key Encapsulation Mechanisms (KEM) via RFC 9370 (Multiple Key Exchanges) and RFC 9242 (IKE_ INTERMEDIATE), using NIST FIPS 203-compliant algorithms such as ML-KEM (Kyber). PPK uses a pre-shared secret mixed into key derivation; PQC KEM uses algorithmic key encapsulation and requires no pre-shared secret. The two mechanisms are separate and parallel. For an overview of all post-quantum options, see Post-Quantum readiness on page 3210.

### How it works

PPK works by mixing a shared secret into the IKEv2 key-derivation process. The exchange uses three IANA-allocated notify types:

| **Notify type** | **IANA ID** | **Purpose** |
|---|---|---|
| USE_PPK | 16435 | Sent in IKE_SA_INIT to signal PPK support |
| PPK_IDENTITY | 16436 | Sent in IKE_AUTH by the initiator to identify which PPK to use |
| NO_PPK_AUTH | 16437 | Allows fallback authentication when a PPK_ID is not configured on the responder |

The negotiation sequence is:

**1.** IKE_SA_INIT: the initiator (FortiClient) signals support for PPK by sending a `USE_PPK` notify. If both sides agree to use PPK, the responder (FortiGate) also returns `USE_PPK`. **2.** IKE_AUTH: the initiator sends a `PPK_IDENTITY` notify so the responder knows which PPK secret to apply. The PPK is mixed into the key-derivation function (`prf+` for SK_d and SK_pi/SK_pr) alongside the DH secret. **3.** The PPK itself is never transmitted over the network — only the identity is sent. Authentication succeeds only when the PPK identity matches and the derived keys verify. **4.** If the responder does not have a matching PPK, `NO_PPK_AUTH` allows the responder to fall back and authenticate without PPK (when `ppk` is set to `allow`).

Quantum resistance does not extend to the initial `SK_ei` and `SK_er` keys. An implementation may rekey the initial IKE SA immediately after negotiating it to reduce the amount of data available to an attacker with a quantum computer. In practice the IKE SA is only used to negotiate IPsec SAs or child IKE SAs, so reading this plaintext does not by itself pose a security concern.

### FortiGate CLI syntax (responder side)

PPK is configured under the IPsec phase1-interface on the FortiGate. The ppk setting controls whether IKEv2 can use PPK:

```
config vpn ipsec phase1-interface
    edit "<phase1-name>"
        set ike-version 2
        set ppk {disable | allow | require}
        set ppk-secret "<ppk-secret-string>"
        set ppk-identity "<ppk-identity-string>"
    next
end
```

<!-- page 3233 -->
| **Parameter** | **Description** | **Values** |
|---|---|---|
| `ppk` | Enable or disable the use of IKEv2 Post- quantum Preshared Key (PPK). Default is `disable`. | `disable`: Do not use PPK `allow`: Allow (but do not require) PPK; tunnel establishes with or without PPK `require`: Require PPK; tunnel will not establish if the peer does not present a valid PPK |
| `ppk-secret` | The confidential shared PPK secret. Never sent over the network. | ASCII string, or hexadecimal encoded with a leading `0x`. Should be at least 256 bits (32 octets). |
| `ppk-identity` | The PPK identifier the initiator sends to tell the responder which PPK to apply. Only an initiator can send a PPK identity. | Quoted string |

PPK secret length: RFC 8784 recommends the PPK be at least 256 bits (32 octets) of entropy, because quantum computers can run Grover's algorithm, which effectively halves the key size. FortiOS enforces this as a warning (not a hard error), if you enter a shorter secret the CLI warns you but allows it:

```
FortiGate (to-right) # set ppk-secret 1234578
IKEv2 Postquantum Preshared Key (PPK) is 56-bits / 7 octets, must be at least 256-bits / 32 octets
```

PPK is not tied to PSK authentication: PPK can be used alongside `set authmethod psk` or `set authmethod` `signature` (certificate-based authentication). PPK is an additional layer, independent of the authentication method.

**Dialup VPN — per-user PPK secret**

When the phase1-interface is `set type dynamic` with `set peertype dialup`, the `ppk-secret` and `ppk-identity` options are not available on the phase1-interface itself. Instead:

- The ppk-secret must be defined per-user in `config user local` entries that are members of the `config` `user group` referenced by `set usrgrp` in the phase1-interface.

- The ppk-identity is not available because only a PPK initiator can send a PPK identity (the FortiGate is the responder in a dialup VPN).

A `config user local` entry only exposes the `ppk-secret` option when `set type password` is configured:

```
config user local
    edit "<username>"
        set type password
        set passwd "<password>"
        set ppk-secret "<ppk-secret-string>"
    next
end
```

<!-- page 3234 -->
When a phase1-interface has `set ppk require`, the `config user group` it references can only include `config` `user local` members that have a `ppk-secret` defined. Users without a `ppk-secret` are automatically excluded from the candidate list:

```
config user group
    edit "<group-name>"
        set member <user1> <user2>
    next
end
```

**FortiClient EMS XML syntax (initiator side)**

PPK is configured on the FortiClient (initiator) side through FortiClient EMS under *Endpoint Profile > Remote* *Access* as XML options on the IPsec VPN tunnel (see the IKE settings XML reference for full details):

| **XML tag** | **Description** |
|---|---|
| `<ppk_mode>` | Enable or disable IKEv2 PPK: `0`: Disable `1`: Allow (not required) `2`: Require |
| `<ppk_secret>` | The confidential shared PPK secret (must match the FortiGate `ppk-secret`) |
| `<ppk_identity>` | The PPK identifier sent to the responder (must match the FortiGate `ppk-` `identity`) |

### Scope and limitations

- IKEv2 only PPK is not supported in IKEv1. PPK requires IKEv2 on both sides. FortiClient does not support IKEv1 starting in 7.4.4. Therefore, migrate to IKEv2 for post-quantum protection.

- PPK with EAP requires FortiOS 8.0.0 or later On FortiOS versions before 8.0.0, PPK is silently not applied when IKEv2 EAP authentication is enabled — the tunnel establishes but without PPK protection, even when `ppk require` is configured. Verify with `diagnose vpn ike gateway list` (look for `PPK: yes`). On earlier versions, PPK combined with PSK or certificate authentication (without EAP) is supported.

- Secret never transmitted Only the PPK identity is sent over the network. The secret must be shared out-of-band between the FortiGate administrator and the EMS administrator.

- Single PPK per phase1 FortiOS only allows one PPK to be configured per phase1-interface (or per `user local` entry in dialup mode). As a responder, FortiOS ignores any received PPK identity and always uses the single configured `ppk-secret`. The `ppk-identity` option exists for compatibility with third-party responders that require an identity to select among multiple PPKs.

- PPK works with both PSK and certificate auth PPK is not tied to `set authmethod psk`; it can also be used with `set authmethod signature`.

- `ppk allow` versus `ppk require`

<!-- page 3235 -->

Use `allow` for gradual introduction — peers can use PPK if both support it. Once all devices are upgraded, switch to `require` to enforce PPK. With `require`, the tunnel will not establish if the peer does not present a valid PPK.

- Initial IKE SA keys are not quantum-protected Quantum resistance does not extend to the initial `SK_ei` and `SK_er` keys. The IKE SA is typically only used to negotiate IPsec/child SAs, so this is not a security concern in most deployments.

- ADVPN + PPK behavior When ADVPN and PPK are both enabled, FortiOS never sends ADVPN messages over an initial IKE SA — all such messages are sent on a child IKE SA (using childless IKE SA support, RFC 6023). This prevents an attacker from reading the PPK distributed by the hub to spokes. Consequently, the `childless-ike` and `rekey` options are hidden and hard-wired to enabled in the CLI, disabling them would weaken security.

**Example: Dialup FortiClient VPN with PPK required**

This example shows a dialup IPsec VPN configured on the FortiGate for FortiClient remote-access clients, with PPK required on both sides.

### Topology

### Pre-requisites

- FortiClient 8.0.0 or later with an EMS-managed IPsec VPN profile.

- FortiGate running FortiOS 8.0.0 or later. This example uses IKEv2 EAP authentication together with PPK; PPK with EAP requires FortiOS 8.0.0 or later (see Scope & Limitations). PPK without EAP (for example, FortiGate-to-FortiGate) is supported on FortiOS 6.0 or later.

- An IKEv2 dialup VPN (dialup-forticlient wizard type) already functional without PPK.

- The PPK secret and identity pre-shared out-of-band between the FortiGate administrator and the EMS administrator.

**To configure the FortiGate from the CLI:**

This example uses a static phase1-interface (not dialup per-user mode), so the PPK secret is set directly on the phase1-interface:

```
config vpn ipsec phase1-interface
    edit "IKEV2-PSK"
        set type dynamic
        set interface "port1"
        set ike-version 2
        set peertype any
        set net-device disable
        set mode-cfg enable
        set ipv4-dns-server1 10.152.35.196
        set proposal aes128gcm-prfsha256 aes256gcm-prfsha512
        set negotiate-timeout 300
        set dpd on-idle
        set dhgrp 20
        set eap enable
        set eap-identity send-request
        set ppk require
        set ppk-secret "abcdefghijklmnopqrstuvwxyz#!@0123456789"
        set ppk-identity "info@popit.internal"
        set wizard-type dialup-forticlient
        set authusrgrp "VPN_Group"
        set network-overlay enable
        set network-id 4
        set assign-ip-from name
        set ipv4-name "IPsec_Tunnel_Add"
        set ipv6-name "IPsec_Tunnel_Add6"
        set save-password enable
        set client-auto-negotiate enable
        set client-keep-alive enable
        set psksecret ENC <encrypted-psk-value>
    next
end
```

<!-- page 3236 -->
The PSK is a separate, pre-existing tunnel credential. It is not the PPK secret.

**To configure FortiClient EMS:**

**1.** In FortiClient EMS, go to *Endpoint Profile > Remote Access*. **2.** Configure the IPsec VPN tunnel XML options to enable PPK (see IKE settings XML reference):

- Set `<ppk_mode>` to `2` (require).

- Set `<ppk_secret>` to the same secret configured on the FortiGate.

- Set `<ppk_identity>` to the same identity configured on the FortiGate.

<!-- page 3237 -->

**3.** Deploy the profile to the FortiClient endpoints.

### Results / output

**FortiGate IKE debug log** (`diagnose debug application ike -1`):

```
ike V=root:0:ccd9687779765bd2/0000000000000000:84: responder received SA_INIT msg
ike V=root:0:ccd9687779765bd2/0000000000000000:84: VID forticlient connect license
4C53427B6D465D1B337BB755A37A7FEFA0872AB1F77F0000
ike V=root:0:ccd9687779765bd2/0000000000000000:84: VID Fortinet Endpoint Control
B4F01CA951E9DA8D0BAFBBD34AD3044EC0872AB1F77F0000
ike V=root:0:ccd9687779765bd2/0000000000000000:84: VID Forticlient EAP Extension
C1DC4350476B98A429B91781914CA43E20FD65D013020000
ike V=root:0:ccd9687779765bd2/0000000000000000:84: received notify type CLIENT_RESUME
ike V=root:0:ccd9687779765bd2/0000000000000000:84: received notify type VPN_NETWORK_ID
ike V=root:0:ccd9687779765bd2/0000000000000000:84: NETWORK ID : 4
ike V=root:0:ccd9687779765bd2/0000000000000000:84: received notify type USE_PPK
...
---- <FortiGate receives the payload to use PPK> ----
...
ike V=root:0:IKEV2-PSK:IKEV2-PSK: created connection: 0x563e648820c0 3 10.152.35.183-
>172.19.200.190:61484.
ike V=root:0:IKEV2-PSK:84: processing notify type NAT_DETECTION_SOURCE_IP
ike V=root:0:IKEV2-PSK:84: processing NAT-D payload
ike V=root:0:IKEV2-PSK:84: NAT detected: PEER
ike V=root:0:IKEV2-PSK:84: process NAT-D
ike V=root:0:IKEV2-PSK:84: processing notify type NAT_DETECTION_DESTINATION_IP
ike V=root:0:IKEV2-PSK:84: processing NAT-D payload
ike V=root:0:IKEV2-PSK:84: NAT detected: ME PEER
ike V=root:0:IKEV2-PSK:84: process NAT-D
ike V=root:0:IKEV2-PSK:84: processing notify type FRAGMENTATION_SUPPORTED
ike V=root:0:IKEV2-PSK:84: processing notify type SIGNATURE_HASH_ALGORITHMS
ike V=root:0:IKEV2-PSK:84: processing notify type USE_PPK
ike V=root:0:IKEV2-PSK:84: processing notify type CLIENT_RESUME
ike V=root:0:IKEV2-PSK:84: FEC vendor ID received FEC but IP not set
ike 0:IKEV2-PSK:84: FCT EAP 2FA extension vendor ID received
ike V=root:0:IKEV2-PSK:84: PPK enabled
...
ike V=root:0:IKEV2-PSK:84: responder received AUTH msg
ike V=root:0:IKEV2-PSK:84: processing notify type PPK_IDENTITY
ike V=root:0:IKEV2-PSK:84: received PPK identity: info@popit.internal
ike V=root:0:IKEV2-PSK:84: peer identifier IPV4_ADDR 10.1.100.44
ike V=root:0:IKEV2-PSK:84: eap-peer=yes
ike V=root:0:IKEV2-PSK:84: verifying PPK identity
ike V=root:0:IKEV2-PSK:84: my PPK identity: "info@popit.internal"
ike V=root:0:IKEV2-PSK:84: PPK identity verified
ike V=root:0:IKEV2-PSK:84: calculate PPK keys
ike V=root:0:IKEV2-PSK:84: auth verify done
ike V=root:0:IKEV2-PSK:84: responder AUTH continuation
ike V=root:0:IKEV2-PSK:84: authentication succeeded
```

<!-- page 3238 -->
Key log lines that confirm a successful PPK exchange:

- `received notify type USE_PPK`: initiator signals PPK support in SA_INIT.

- `PPK enabled`: FortiGate acknowledges PPK after proposal selection.

- `processing notify type PPK_IDENTITY` / `received PPK identity: info@popit.internal`: initiator sends PPK identity in AUTH.

- `PPK identity verified` / `calculate PPK keys`: responder matches the identity and derives keys.

- `authentication succeeded`: IKE_AUTH completes with PPK mixed in.

**Active IKE gateway status** (`diagnose vpn ike gateway list`):

```
ForGate# diagnose vpn ike gateway list
vd: root/0
name: IKEV2-PSK_0
version: 2
interface: port1 3
addr: 10.152.35.183:4500 -> 172.19.200.190:58674
tun_id: 192.168.183.100/2000:192:168:183::100
remote_location: 0.0.0.0
network-id: 4
transport: UDP
created: 40s ago
eap-user: vpn_user1
2FA: no
peer-id: 10.1.100.44
peer-id-auth: no
FortiClient UID: 365DA6E88336489D9125121CEB8B462B
assigned IPv4 address: 192.168.183.100/255.255.255.255
assigned IPv6 address: 2000:192:168:183::100/128
nat: me peer
pending-queue: 0
PPK: yes
IKE SA: created 1/1
                     established 1/1
                                      time 20/20/20 ms
IPsec SA: created 1/1
                       established 1/1
                                        time 0/0/0 ms
  id/spi: 156 6e54f4c0f71066ed/e1babbe296c7c80b
  direction: responder
  status: established 40-40s ago = 20ms
  proposal: aes128gcm
  child: no
  SK_ei: 068e3f1d9d2381e8-94970a9b4fa48f67-adc1d6ad
  SK_er: 7c1f17b692a7663d-4e44ac9f58f02bb8-9d877afe
  SK_ai:
  SK_ar:
  PPK: yes
  message-id sent/recv: 0/11
  QKD: no
  PQC-KEM (IKE): no
  PQC-KEM (all IPsec): no
  lifetime/rekey: 86400/86089
  DPD sent/recv: 00000000/00000000
  peer-id: 10.1.100.44
```

<!-- page 3239 -->
**Reading the** `diagnose vpn ike gateway list` **output for PPK:**

- `PPK: yes` at the **gateway level**: indicates PPK was negotiated during the initial IKE SA negotiation.

- `PPK: yes` at the **IKE SA level**: indicates PPK was negotiated on this IKE SA. This only appears on the initial IKE SA.

- `child: no`: indicates this is the initial IKE SA (not a child IKE SA created by rekey).

- After the IKE SA rekeys, the new SA shows `child: yes` and the `PPK` field is no longer displayed at the IKE SA level, because PPK is only an attribute of the initial IKE SA. The gateway-level `PPK: yes` remains.

### Troubleshooting and debugging

**Enable IKE debug:**

```
diagnose debug reset
diagnose debug application ike -1
diagnose debug enable
```

**Verify PPK is active on a gateway:**

```
diagnose vpn ike gateway list
```

Look for `PPK: yes` at the gateway level and the IKE SA level (initial SA only).

### See also

For the broader FortiGate post-quantum landscape, see Post-Quantum readiness on page 3210 and Post-Quantum Cryptography for IPsec key exchange on page 3213 (PQC KEM via RFC 9370 / RFC 9242, ML-KEM).

<!-- page 3240 -->

### Signature authentication for VPNs using Post Quantum Cryptography

Based on the IETF draft Signature Authentication in the Internet Key Exchange Version 2 (IKEv2) using PQC, post-quantum cryptographic (PQC) digital signature algorithms can be integrated into the IKEv2 protocol using the existing authentication framework as defined in RFC 7427. Moreover, two NIST-standardized algorithms ML-DSA (standardized as FIPS 204) and SLH-DSA (standardized as FIPS 205) are supported.

FortiGate now supports RFC 7427 which modernizes the digital signature framework used for authentication in IKEv2 to be algorithm-agnostic instead of relying on the traditional RSA/ECDSA based algorithms. This enables FortiGates to use both NIST-standardized algorithms ML-DSA and SLH-DSA in its IKEv2 signature authentication exchange. When building site-to-site VPNs, using these algorithms allows certificates containing PQC public keys to be used, providing quantum resistance in case of future attacks.

The following commands have been added:

```
config vpn ipsec phase1-interface
    edit <name>
        set authmethod signature
        set digital-signature-auth <enable | disable>
        set signature-hash-alg {sha1 | sha2-256 | sha2-384 | sha2-512 | identity}
    next
end
```

| **Option** | **Description** |
|---|---|
| digital-signature-auth enable | Enable to utilize RFC 7427 IKEv2 digital signature authentication framework. |
| signature-hash-alg identity | Set to identity to value 5 (“identity”) per RFC 8420, which passes the raw IKEv2 AUTH data to the signature algorithm without hashing. |

### Example

A financial institution needs to adhere to post-quantum signature compliance by implementing PQC in its IKEv2 VPN’s signature authentication. They must meet either FIPS-204 or FIPS-205 by implementing ML-DSA or SLH-DSA respectively.

They have two sites that are connected by site-to-site VPN:

**Prerequisites**

This company has generated the following certificates that have been imported into the FortiGate:

<!-- page 3241 -->

| **Certificate** | **Details** |
|---|---|
| CA certificate "ml-dsa-ca.crt” | Signed with ML-DSA (ml-dsa-65) post-quantum digital signature algorithm |
| FGTA’s digital certificate “fgta-ml- dsa.p12” | Client certificate signed by the CA using ml-dsa-65 |
| FGTB’s digital certificate “fgtb-ml- dsa.p12” | Client certificate signed by the CA using ml-dsa-65 |
| CA certificate " slh-dsa-ca.crt” | Signed with SLH-DSA (SLH-DSA-SHA2-128f) post-quantum digital signature algorithm |
| FGTA’s digital certificate "fgta-slh- dsa.p12" | Client certificate signed by the CA using SLH-DSA-SHA2-128f |
| FGTB’s digital certificate "fgtb-slh- dsa.p12" | Client certificate signed by the CA using SLH-DSA-SHA2-128f |

**To configure FGTA in the CLI:**

**1.** Configure the user peer with the CA certificate:

```
config user peer
    edit "PKI-PQC-ML"
        set ca "ml-dsa-ca"
    next
end
```

**2.** Configure Phase1 with signature authentication, identity hashing algorithm, the client certificate for this FortiGate and the peer user above:

```
config vpn ipsec phase1-interface
    edit "to401a-ipsec-ce"
        set interface "port16"
        set ike-version 2
        set authmethod signature
        set net-device disable
        set proposal aes256-sha512
        set dhgrp 21 20
        set nattraversal disable
        set digital-signature-auth enable
        set signature-hash-alg identity
        set remote-gw 10.1.16.2
        set certificate "FGTA-ms-dsa-65"
        set peer "PKI-PQC-ML"
    next
end
```

**3.** Configure Phase2 where the local subnet is 192.168.1.0/24 and the remote subnet is 192.168.2.0/24:

```
config vpn ipsec phase2-interface
    edit "to401a-ipsec-ce"
        set phase1name "to401a-ipsec-ce"
        set proposal aes256-sha512
        set dhgrp 21 20
        set src-addr-type name
        set dst-addr-type name
        set src-name "to401a-ipsec-ce_local"
        set dst-name "to401a-ipsec-ce_remote"
    next
end
```

<!-- page 3242 -->
**4.** Configure the firewall policies:

```
config firewall policy
    edit 16
        set name "vpn_to401a-ipsec-ce_local"
        set srcintf “port2"
        set dstintf "to401a-ipsec-ce"
        set action accept
        set srcaddr "to401a-ipsec-ce_local"
        set dstaddr "to401a-ipsec-ce_remote"
        set schedule "always"
        set service "ALL"
    next
    edit 17
        set name "vpn_to401a-ipsec-ce_remote"
        set uuid 5a5561ca-21ba-51f1-405e-04024f84bcf1
        set srcintf "to401a-ipsec-ce"
        set dstintf "port2"
        set action accept
        set srcaddr "to401a-ipsec-ce_remote"
        set dstaddr "to401a-ipsec-ce_local"
        set schedule "always"
        set service "ALL"
    next
end
```

**To configure FGTB in the CLI:**

**1.** Configure the user peer with the CA certificate:

```
config user peer
    edit "PKI-PQC-ML"
        set ca "ml-dsa-ca"
    next
end
```

**2.** Configure Phase1 with signature authentication, identity hashing algorithm, the client certificate for this FortiGate and the peer user above:

```
config vpn ipsec phase1-interface
    edit "to401a-ipsec-ce"
        set interface "port16"
        set ike-version 2
        set authmethod signature
        set net-device disable
        set proposal aes256-sha512
        set dhgrp 21 20
        set nattraversal disable
        set digital-signature-auth enable
        set signature-hash-alg identity
        set remote-gw 10.1.16.1
        set certificate "FGTB-ms-dsa-65"
        set peer "PKI-PQC-ML"
    next
end
```

<!-- page 3243 -->
**3.** Configure Phase2 where the local subnet is 192.168.2.0/24 and the remote subnet is 192.168.1.0/24:

```
config vpn ipsec phase2-interface
    edit "to401a-ipsec-ce"
        set phase1name "to401a-ipsec-ce"
        set proposal aes256-sha512
        set dhgrp 21 20
        set src-addr-type name
        set dst-addr-type name
        set src-name "to401a-ipsec-ce_local"
        set dst-name "to401a-ipsec-ce_remote"
    next
end
```

**4.** Configure the firewall policies:

```
  config firewall policy
     edit 16
         set name "vpn_to401a-ipsec-ce_local"
         set srcintf “port2"
         set dstintf "to401a-ipsec-ce"
         set action accept
         set srcaddr "to401a-ipsec-ce_local"
         set dstaddr "to401a-ipsec-ce_remote"
         set schedule "always"
         set service "ALL"
     next
     edit 17
         set name "vpn_to401a-ipsec-ce_remote"
         set uuid 5a5561ca-21ba-51f1-405e-04024f84bcf1
         set srcintf "to401a-ipsec-ce"
         set dstintf "port2"
         set action accept
         set srcaddr "to401a-ipsec-ce_remote"
         set dstaddr "to401a-ipsec-ce_local"
         set schedule "always"
         set service "ALL"
    next
end
```

<!-- page 3244 -->
**Verification**

After the tunnel is being brought up, enable realtime IKE debugs to confirm certificate validation succeeded.

The following debugs are taken from FGTA as the VPN responder:

```
FGTA # diagnose debug application ike -1
Debug messages will be on for unlimited time.
# diagnose debug enable
ike V=root:0:to401a-ipsec-ce:1056: reassembled fragmented message
ike V=root:0:to401a-ipsec-ce:1056: responder received AUTH msg
ike V=root:0:to401a-ipsec-ce:1056: processing notify type INITIAL_CONTACT
ike V=root:0:to401a-ipsec-ce:1056: processing notify type MESSAGE_ID_SYNC_SUPPORTED
ike V=root:0:to401a-ipsec-ce:1056: received peer identifier DER_ASN1_DN 'C = CA, ST = BC, L = BN,
O = FNT, OU = QA, CN = FGTB, emailAddress = www@fortinet.com'
ike V=root:0:to401a-ipsec-ce:1056: eap-peer=no
ike V=root:0:to401a-ipsec-ce:1056: received peer certreq
'7A5B4605CC584516BB5EEB982E7331A67ECE9007'
ike V=root:0:to401a-ipsec-ce:1056: Validating X.509 certificate
ike V=root:0:to401a-ipsec-ce:1056: peer cert, subject='FGTB', issuer='PQC_Root_CA'
ike V=root:0:to401a-ipsec-ce:1056: peer CA cert, subject='PQC_Root_CA', issuer='PQC_Root_CA'
ike V=root:0:to401a-ipsec-ce:1056: peer ID verified
ike V=root:0:to401a-ipsec-ce:1056: building fnbam peer candidate list
ike V=root:0:to401a-ipsec-ce:1056: FNBAM_GROUP_NAME candidate 'PKI-PQC-ml'
ike V=root:0:to401a-ipsec-ce:1056: certificate validation pending
ike V=root:0:to401a-ipsec-ce:1056: certificate validation succeeded
ike V=root:0:to401a-ipsec-ce:1056: signature verification succeeded using ML-DSA-65,
oid=2.16.840.1.101.3.4.3.18
ike V=root:0:to401a-ipsec-ce:1056: auth verify done
ike V=root:0:to401a-ipsec-ce:1056: responder AUTH continuation
ike V=root:0:to401a-ipsec-ce:1056: authentication succeeded
ike V=root:0:to401a-ipsec-ce:1056: responder creating new child
ike V=root:0:to401a-ipsec-ce:1056:957: peer proposal:
ike V=root:0:to401a-ipsec-ce:1056:957: TSi_0 0:192.168.2.0-192.168.2.255:0
ike V=root:0:to401a-ipsec-ce:1056:957: TSr_0 0:192.168.1.0-192.168.1.255:0
```

View the tunnel either from the command palette (CTRL+P) > CLI diagnostic, or run the command `diagnose vpn` `ike gateway list` from the CLI:

```
# diagnose vpn ike gateway list
vd: root/0
name: to401a-ipsec-ce
version: 2
interface: port16 22
addr: 10.1.16.1:500 -> 10.1.16.2:500
tun_id: 10.1.16.2/::10.1.16.2
remote_location: 0.0.0.0
network-id: 0
transport: UDP
created: 2818s ago
peer-id: C = CA, ST = BC, L = BN, O = FNT, OU = QA, CN = FGTB, emailAddress = www@fortinet.com
peer-id-auth: yes
pending-queue: 0
PPK: no
IKE SA: created 1/2
                     established 0/1
                                      time 50/50/50 ms
IPsec SA: created 1/2
                       established 1/1
                                        time 0/0/0 ms
  id/spi: 1024 d1229a3d75fcbe87/ce44896882753680
  direction: responder
  status: established 2818-2818s ago = 50ms
  proposal: aes256-sha512
  child: no
  SK_ei: e54a5d169729d3a8-f50e7f5f5540237d-724e30630c3ecaa9-403156d1164476fa
  SK_er: 373b97f05bb891b4-b96c177b5d1b95ce-2d28b1280232216f-a3424ee3170cf91c
  SK_ai: 66bbe963e3d4dd87-65ed2b5c162ccd26-0cf87d1f61d45054-cbbd659b345ddd18-2e0f91d818cd8d18-
259a67871c6e9d75-160cbd15e69d632e-bb3aa2a4d0ee0916
  SK_ar: 3486c80d312af4e3-1c2f1d4cae340d00-37f7a1c31a8712d1-4fe5b23e5ef24d7e-0886a254d52a2a23-
f6dfc3d41b6e099c-16f36f9fb8852fce-d86d5b1e0124fe8d
  PPK: no
  message-id sent/recv: 0/2
  QKD: no
  PQC-KEM (IKE): no
  PQC-KEM (all IPsec): no
  lifetime/rekey: 86400/83311
  DPD sent/recv: 00000000/00000000
  peer-id: C = CA, ST = BC, L = BN, O = FNT, OU = QA, CN = FGTB, emailAddress = www@fortinet.com
```

<!-- page 3245 -->
From FGTA, send some pings across the tunnel:

```
FGTA # execute ping 192.168.2.1
PING 192.168.2.1 (192.168.2.1): 56 data bytes
64 bytes from 192.168.2.1: icmp_seq=0 ttl=255 time=0.3 ms
64 bytes from 192.168.2.1: icmp_seq=1 ttl=255 time=0.1 ms
....
--- 192.168.2.1 ping statistics ---
5 packets transmitted, 5 packets received, 0% packet loss
round-trip min/avg/max = 0.1/0.1/0.3 ms
```

Alternatively, switch the tunnel to use SLH-DSA certificates. When the tunnel connects, enable real-time debugs to show that SLH-DSA-SHA2-128f post-quantum digital certificate verification is successful.

```
FGTA # diagnose debug application ike -1
Debug messages will be on for unlimited time.
FGTA # diagnose debug enable
ike V=root:0:to401a-ipsec-ce:1083: reassembled fragmented message
ike V=root:0:to401a-ipsec-ce:1083: initiator received AUTH msg
ike V=root:0:to401a-ipsec-ce:1083: received peer identifier DER_ASN1_DN 'C = CA, ST = BC, L = BN,
O = FNT, OU = QA, CN = FGTB, emailAddress = www@fortinet.com'
ike V=root:0:to401a-ipsec-ce:1083: Validating X.509 certificate
ike V=root:0:to401a-ipsec-ce:1083: peer cert, subject='FGTB', issuer='SLH-DSA Root CA'
ike V=root:0:to401a-ipsec-ce:1083: peer CA cert, subject='SLH-DSA Root CA', issuer='SLH-DSA Root
CA'
ike V=root:0:to401a-ipsec-ce:1083: peer ID verified
ike V=root:0:to401a-ipsec-ce:1083: building fnbam peer candidate list
ike V=root:0:to401a-ipsec-ce:1083: FNBAM_GROUP_NAME candidate 'PKI-PQC-sh'
ike V=root:0:to401a-ipsec-ce:1083: certificate validation pending
ike V=root:0:to401a-ipsec-ce:1083: certificate validation succeeded
ike V=root:0:to401a-ipsec-ce:1083: signature verification succeeded using SLH-DSA-SHA2-128f,
oid=2.16.840.1.101.3.4.3.21
ike V=root:0:to401a-ipsec-ce:1083: auth verify done
ike V=root:0:to401a-ipsec-ce:1083: initiator AUTH continuation
ike V=root:0:to401a-ipsec-ce:1083: authentication succeeded
ike V=root:0:to401a-ipsec-ce:1083: processing notify type MESSAGE_ID_SYNC_SUPPORTED
ike V=root:0:to401a-ipsec-ce:1083: established IKE SA 177874f660215a41/8ba20ada8ef20510
ike V=root:0:to401a-ipsec-ce:1083: check peer route: if_addr4_rcvd=0, if_addr6_rcvd=0, mode_cfg=0
ike V=root:0:to401a-ipsec-ce: set oper up
ike V=root:0:to401a-ipsec-ce: schedule auto-negotiate
ike V=root:0:to401a-ipsec-ce:1083:974: peer proposal:
ike V=root:0:to401a-ipsec-ce:1083:974: TSr_0 0:192.168.2.0-192.168.2.255:0
ike V=root:0:to401a-ipsec-ce:1083:974: TSi_0 0:192.168.1.0-192.168.1.255:0
```

<!-- page 3246 -->
## VPN security policies

This section explains how to specify the source and destination IP addresses of traffic transmitted through an IPsec VPN, and how to define appropriate security policies.

### Topology

### Defining policy addresses

In a gateway-to-gateway, hub-and-spoke, dynamic DNS, redundant tunnel, or transparent configuration, you need to define a policy address for the private IP address of the network behind the remote VPN peer (for example, `192.168.10.0/255.255.255.0` or `192.168.10.0/24`).

<!-- page 3247 -->

In a peer-to-peer configuration, you need to define a policy address for the private IP address of a server or host behind the remote VPN peer (for example, `172.16.5.1/255.255.255.255`, `172.16.5.1/32`, or `172.16.5.1`).

For a FortiGate dialup server in a dialup-client or internet-browsing configuration, the source IP should reflect the IP addresses of the dialup clients:

### Defining security policies

Policy-based and route-based VPNs require different security policies.

- A policy-based VPN requires an IPsec policy. You specify the interface to the private network, the interface to the remote peer and the VPN tunnel. A single policy can enable traffic inbound, outbound, or in both directions.

- A route-based VPN requires an accept policy for each direction. For the source and destination interfaces, you specify the interface to the private network and the virtual IPsec interface (phase 1 configuration) of the VPN. The IPsec interface is the destination interface for the outbound policy and the source interface for the inbound policy. One security policy must be configured for each direction of each VPN interface.

If the policy that grants the VPN connection is limited to certain services, DHCP must be included, otherwise the client will not be able to retrieve a lease from the FortiGate’s (IPsec) DHCP server because the DHCP request (coming out of the tunnel) will be blocked.

### Policy-based VPN

An IPsec policy enables the transmission and reception of encrypted packets, specifies the permitted direction of VPN traffic, and selects the VPN tunnel. In most cases, a single policy is needed to control both inbound and outbound IP traffic through a VPN tunnel. For a detailed example, see Policy-based IPsec tunnel on page 3324. Be aware of the following before creating an IPsec policy.

**Allow traffic to be initiated from the remote site**

Policies specify which IP addresses can initiate a tunnel. By default, traffic from the local private network initiates the tunnel. When the *Allow traffic to be initiated from the remote site* option is selected, traffic from a dialup client, or a computer on a remote network, initiates the tunnel. Both can be enabled at the same time for bi-directional initiation of the tunnel.

**Outbound and inbound NAT**

When a FortiGate operates in NAT mode, you can enable inbound or outbound NAT. Outbound NAT may be performed on outbound encrypted packets or IP packets in order to change their source address before they are sent through the tunnel. Inbound NAT is performed to intercept and decrypt emerging IP packets from the tunnel.

By default, these options are not selected in security policies and can only be set through the CLI.

**Defining multiple IPsec policies for the same tunnel**

You must define at least one IPsec policy for each VPN tunnel. If the same remote server or client requires access to more than one network behind a local FortiGate, the FortiGate must be configured with an IPsec

<!-- page 3248 -->

policy for each network. Multiple policies may be required to configure redundant connections to a remote destination or control access to different services at different times.

To ensure a secure connection, the FortiGate must evaluate policies with *Action* set to *IPsec* before *ACCEPT* and *DENY*. Because the FortiGate unit reads policies starting at the top of the list, you must move all IPsec policies to the top of the list, and be sure to reorder your multiple IPsec policies that apply to the tunnel so that specific constraints can be evaluated before general constraints. If you create two equivalent IPsec policies for two different tunnels, the system will select the correct policy based on the specified source and destination addresses.

Adding multiple IPsec policies for the same VPN tunnel can cause conflicts if the policies specify similar source and destination addresses, but have different settings for the same service. When policies overlap in this manner, the system may apply the wrong IPsec policy or the tunnel may fail.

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

<!-- page 3249 -->

**5.** Click *OK*.

## Encryption algorithms

This topic provides a brief introduction to IPsec phase 1 and phase 2 encryption algorithms and includes the following sections:

- IKEv2 phase 1 encryption algorithm

- IKEv2 phase 2 encryption algorithm

- IKEv1 phase 1 encryption algorithm

- IKEv1 phase 2 encryption algorithm

- HMAC settings

FortiGate by default only shows recommended configurations for IKE proposals in the CLI.

To set your preference for displaying IKE proposals:

```
config system settings
    set ike-proposal-visibility {recommended | all}
end
```

This setting is set to recommended by default. See Show only recommended IKE proposals by default on page 3155.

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

<!-- page 3250 -->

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

<!-- page 3251 -->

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

- seed128-sha512

*Not recommended

Suite-B is a set of AES encryption with ICV in GCM mode. IPsec traffic can be offloaded on NP6XLite and NP7 platforms. They cannot be offloaded on other NP6 processors and below. CP9 supports Suite-B offloading, otherwise packets are encrypted and decrypted by software. FortiOS supports:

- suite-b-gcm-128

- suite-b-gcm-256

See Network processors (NP7, NP7Lite, NP6, NP6XLite, and NP6Lite) and Content processors (CP10, CP9, CP9XLite, CP9Lite) in the Hardware Acceleration guide for more information.

ShangMi SM4 is a 128-bit block cipher that uses a 128-bit key and a symmetric cipher. SM3 is a cryptographic hash function that produces a 256 bit digest. See SM3/SM4 cryptographic algorithms for IKEv1/ IKEv2 on page 3331 for model limitations. FortiOS supports:

- SM4-SM3

SM4-SM3 does not support hardware acceleration and offloading. It is only available to physical or FortiGate-VMs using x86_64 processors.

### IKEv2 phase 2 encryption algorithm

The default encryption algorithm is:

```
aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305
```

<!-- page 3252 -->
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

<!-- page 3253 -->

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

ShangMi SM4 is a 128-bit block cipher that uses a 128-bit key and a symmetric cipher. SM3 is a cryptographic hash function that produces a 256 bit digest. See SM3/SM4 cryptographic algorithms for IKEv1/ IKEv2 on page 3331 for model limitations. FortiOS supports:

- SM4-SM3

<!-- page 3254 -->

SM4-SM3 does not support hardware acceleration and offloading. It is only available to physical or FortiGate-VMs using x86_64 processors.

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

3DES applies the DES algorithm three times to each data. FortiOS supports the following, however, they are not recommended:

- 3des-md5

- 3des-sha1

- 3des-sha256

- 3des-sha384

- 3des-sha512

<!-- page 3255 -->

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

*Not recommended

SEED is a symmetric-key algorithm. FortiOS supports:

- seed128-md5*

- seed128-sha1*

- seed128-sha256

- seed128-sha384

- seed128-sha512

<!-- page 3256 -->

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

- 3des-sha256

- 3des-sha384

- 3des-sha512

With the AES encryption algorithm, IPsec traffic can offload NPU/CP. FortiOS supports:

- aes128-null*

- aes128-md5*

- aes128-sha1*

<!-- page 3257 -->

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

- aria192-sha512

- aria256-null*

- aria256-md5*

- aria256-sha1*

- aria256-sha256

- aria256-sha384

- aria256-sha512

*Not recommended

<!-- page 3258 -->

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

## Blocking unwanted IKE negotiations and ESP packets with a local-in policy

It is not unusual to receive IPsec connection attempts or malicious IKE packets from all over the internet. Malicious parties use these probes to try to establish an IPsec tunnel in order to gain access to your private network. A good way to prevent this is to use local-in policies to deny such traffic.

<!-- page 3259 -->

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

<!-- page 3260 -->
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

<!-- page 3261 -->

**2.** In the *Name* box, type a new name, and click *OK*. The IPsec tunnel is renamed, and all associated references are updated. In this example, the IPsec tunnel is renamed to *tofgtd-New*.

**3.** Check the associated references: In this example, all associated references show the new IPsec tunnel name of *tofgtd-New*.

- Go to *Network > Interfaces* to see that the interface references the new IPsec tunnel name.

- Go to *Network > Static Routes* to see that the static route references the new IPsec tunnel name.

- Go to *Policy & Objects > Firewall Policy* to see that the policy references the new IPsec tunnel name

<!-- page 3262 -->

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

<!-- page 3263 -->
