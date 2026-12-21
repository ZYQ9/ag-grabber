---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "IPsec VPN"
title: "Site-to-site VPN"
pages: [3263, 3368]
---

# Site-to-site VPN

<!-- page 3263 -->

A site-to-site VPN connection lets branch offices use the Internet to access the main office's intranet. A site-to-site VPN allows offices in multiple, fixed locations to establish secure connections with each other over a public network such as the Internet.

The following sections provide instructions for configuring site-to-site VPNs:

- FortiGate-to-FortiGate on page 3263

- FortiGate-to-third-party on page 3342

## FortiGate-to-FortiGate

This section contains the following topics about FortiGate-to-FortiGate VPN configurations:

- Basic site-to-site VPN with pre-shared key on page 3264

- Basic site-to-site VPN with digital certificate on page 3273

- Site-to-site VPN with overlapping subnets on page 3285

- Tunneled Internet browsing on page 3298

- Geography-based tunneled internet browsing on page 3307

- VPN over TCP with Fortinet proprietary encapsulation on page 3312

- GRE over IPsec on page 3318

- Policy-based IPsec tunnel on page 3324

- SM3/SM4 cryptographic algorithms for IKEv1/ IKEv2 on page 3331

- Securely exchange serial numbers between FortiGates connected with IPsec VPN on page 3337

<!-- page 3264 -->

### Basic site-to-site VPN with pre-shared key

This example shows how to configure a basic site-to-site IPsec tunnel between two FortiGates. This IKEv2 tunnel will use a pre-shared key to authenticate. Only traffic from the local subnets are permitted through the tunnel.

Individual options may vary. However, in order for the tunnel to come up, options configured on one FortiGate should be identical to the other.

For more information on IPsec settings, see Phase 1 configuration on page 3145 and Phase 2 configuration on page 3184.

For optimal security, it is advised to use digital certificates for authentication rather than pre-shared keys. See Basic site-to-site VPN with digital certificate on page 3273.

**To configure an IPsec VPN using the VPN Wizard in the GUI:**

**1.** Configure the HQ1 FortiGate. **a.** Go to *VPN > VPN Wizard* and configure the following settings for VPN Setup: **i.** Enter a VPN name in the *Tunnel name* field. In this example, *HQ2B2*. **ii.** From the *Select a template* options, select *Site to Site*. **iii.** Click *Begin*. **b.** Configure the VPN tunnel: **i.** For *Authentication Method*, select *Pre-shared Key*. **ii.** In the *Pre-shared Key* field, enter your key. **iii.** For *IKE*, select *Version 2*. **iv.** For *Transport*, if the option is grayed out and set to *UDP*, this means that *Allow VPN negotiation* *over TCP* has not been enabled. If the *Transport* can be selected, select *Auto*. Leave the *Use* *Fortinet encapsulation* option toggled off.

When *Auto* is selected, UDP transport will be attempted first. If this fails, VPN negotiations over TCP will be attempted.

**v.** For *NAT traversal*, select *Enable*. **vi.** For *Keepalive frequency*, enter *10*. **vii.** Click *Next*. **c.** Configure the *Remote site*: **i.** For *Remote site device type*, select *FortiGate*. **ii.** For *Remote site device*, select *Accessible and static*.

<!-- page 3265 -->

**iii.** For the *IP address*, enter *198.51.100.5*. **iv.** For *Remote site subnets that can access VPN*, enter 10.2.0.0/24. **v.** Click *Next*. **d.** Configure the *Local site*: **i.** For *Outgoing interface that binds to tunnel*, select the WAN interface. In this example, *port1*. Disable the *Create and add interface to zone* toggle, if you do not want a zone created. **ii.** For *Local Interface*, select an interface from the *Select Entries* slide-out panel. In this example, *port2*. **iii.** The *Local subnets that can access VPN* field should automatically fill with the IP address related to the selected local interface (*10.100.77.0/24*). **iv.** Leave the *Allow remote site’s internet traffic through this device* toggle disabled. **v.** Click *Next*. **e.** Review the configuration and click *Submit*. **2.** Configure the HQ2 FortiGate **a.** Go to *VPN > VPN Wizard* and configure the following settings for VPN Setup: **i.** Enter a VPN name in the *Tunnel name* field. In this example, *B2toHQ*. **ii.** From the *Select a template* options, select *Site to Site*. **iii.** Click *Begin*. **b.** Configure the *VPN tunnel*: **i.** For *Authentication Method*, select *Pre-shared Key*. **ii.** In the *Pre-shared Key* field, enter your key. **iii.** For *IKE*, select *Version 2*. **iv.** If *Transport* can be selected, select *Auto*. Leave the *Use Fortinet encapsulation* option toggled off. **v.** For *NAT traversal*, select *Enable*. **vi.** For *Keepalive frequency*, enter *10*. **vii.** Click *Next*. **c.** Configure the *Remote site*: **i.** For *Remote site device type*, select *FortiGate*. **ii.** For *Remote site device*, select *Accessible and static*. **iii.** For the *IP address*, enter *203.0.113.101*. **iv.** For *Remote site subnets that can access VPN*, enter *10.100.77.0/24*. **v.** Click *Next*. **d.** Configure the *Local site*: **i.** For *Outgoing interface that binds to tunnel*, select the WAN interface. In this example, *port1*. Leave the *Create and add interface to zone* toggle enabled. **ii.** For *Local Interface*, select an interface from the *Select Entries* slide-out panel. In this example, *port3*. **iii.** The *Local subnets that can access VPN* field should automatically fill with the IP address related to the selected local interface (*10.2.0.0/24*). **iv.** Leave the *Allow remote site’s internet traffic through this device* toggle disabled. **v.** Click *Next*.

<!-- page 3266 -->

**Verify the VPN tunnel configurations created in the VPN Wizard**

Verify the VPN tunnel configurations for HQ1 and HQ2 created in the *VPN Wizard* using the CLI.

**Verify the HQ1 configuration**

```
config firewall address
    edit "HQ2B2_local_subnet_0"
        set allow-routing enable
        set subnet 10.100.77.0 255.255.255.0
    next
    edit "HQ2B2_remote_subnet_0"
        set allow-routing enable
        set subnet 10.2.0.0 255.255.255.0
    next
end
config firewall addrgrp
    edit "HQ2B2_local"
        set allow-routing enable
        set member "HQ2B2_local_subnet_0"
        set comment "VPN: HQ2B2 -- Created by VPN wizard"
    next
    edit "HQ2B2_remote"
        set allow-routing enable
        set member "HQ2B2_remote_subnet_0"
        set comment "VPN: HQ2B2 -- Created by VPN wizard"
    next
end
config vpn ipsec phase1-interface
    edit "HQ2B2"
        set interface "port1"
        set ike-version 2
        set peertype any
        set net-device disable
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set comments "VPN: HQ2B2 -- Created by VPN wizard"
        set dhgrp 20 21
        set wizard-type static-fortigate
        set remote-gw 198.51.100.5
        set psksecret ENC <encrypted key>
    next
end
config vpn ipsec phase2-interface
    edit "HQ2B2"
        set phase1name "HQ2B2"
        set proposal aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305
        set dhgrp 20 21
        set comments "VPN: HQ2B2 -- Created by VPN wizard"
        set src-addr-type name
        set dst-addr-type name
        set src-name "HQ2B2_local"
        set dst-name "HQ2B2_remote"
    next
end
config router static
    edit 14
        set device "HQ2B2"
        set comment "VPN: HQ2B2 -- Created by VPN wizard"
        set dstaddr "HQ2B2_remote"
    next
    edit 16
        set distance 254
        set comment "VPN: HQ2B2 -- Created by VPN wizard"
        set blackhole enable
        set dstaddr "HQ2B2_remote"
        set vrf 0
    next
end
config firewall policy
    edit 29
        set name "vpn_HQ2B2_local"
        set srcintf "port2"
        set dstintf "HQ2B2"
        set action accept
        set srcaddr "HQ2B2_local"
        set dstaddr "HQ2B2_remote"
        set schedule "always"
        set service "ALL"
        set comments "VPN: HQ2B2 -- Created by VPN wizard"
    next
    edit 32
        set name "vpn_HQ2B2_remote"
        set srcintf "HQ2B2"
        set dstintf "port2"
        set action accept
        set srcaddr "HQ2B2_remote"
        set dstaddr "HQ2B2_local"
        set schedule "always"
        set service "ALL"
        set comments "VPN: HQ2B2 -- Created by VPN wizard"
    next
end
```

<!-- page 3267 -->
**Verify the HQ2 configuration**

```
config firewall address
    edit "B2toHQ_local_subnet_0"
        set allow-routing enable
        set subnet 10.2.0.0 255.255.255.0
    next
    edit "B2toHQ_remote_subnet_0"
        set allow-routing enable
        set subnet 10.100.77.0 255.255.255.0
    next
end
config firewall addrgrp
    edit "B2toHQ_local"
        set allow-routing enable
        set member "B2toHQ_local_subnet_0"
        set comment "VPN: B2toHQ -- Created by VPN wizard"
    next
    edit "B2toHQ_remote"
        set allow-routing enable
        set member "B2toHQ_remote_subnet_0"
        set comment "VPN: B2toHQ -- Created by VPN wizard"
    next
end
config vpn ipsec phase1-interface
    edit "B2toHQ"
        set interface "port1"
        set ike-version 2
        set peertype any
        set net-device disable
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set comments "VPN: B2toHQ -- Created by VPN wizard"
        set dhgrp 20 21
        set wizard-type static-fortigate
        set remote-gw 203.0.113.101
        set psksecret ENC <encrypted key>
    next
end
config vpn ipsec phase2-interface
    edit "B2toHQ"
        set phase1name "B2toHQ"
        set proposal aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305
        set dhgrp 20 21
        set comments "VPN: B2toHQ -- Created by VPN wizard"
        set src-addr-type name
        set dst-addr-type name
        set src-name "B2toHQ_local"
        set dst-name "B2toHQ_remote"
    next
end
config firewall policy
    edit 5
        set name "vpn_B2toHQ_local"
        set uuid dbc31212-9326-51ef-fea3-ea8cb4e2a064
        set srcintf "port3"
        set dstintf "B2toHQ"
        set action accept
        set srcaddr "B2toHQ_local"
        set dstaddr "B2toHQ_remote"
        set schedule "always"
        set service "ALL"
        set comments "VPN: B2toHQ -- Created by VPN wizard"
    next
    edit 6
        set name "vpn_B2toHQ_remote"
        set uuid dbc58e3e-9326-51ef-1896-d5d2f3c1932d
        set srcintf "B2toHQ"
        set dstintf "port3"
        set action accept
        set srcaddr "B2toHQ_remote"
        set dstaddr "B2toHQ_local"
        set schedule "always"
        set service "ALL"
        set comments "VPN: B2toHQ -- Created by VPN wizard"
    next
end
config router static
    edit 7
        set device "B2toHQ"
        set comment "VPN: B2toHQ -- Created by VPN wizard"
        set dstaddr "B2toHQ_remote"
    next
    edit 9
        set distance 254
        set comment "VPN: B2toHQ -- Created by VPN wizard"
        set blackhole enable
        set dstaddr "B2toHQ_remote"
        set vrf 0
    next
end
```

<!-- page 3269 -->
**Testing the tunnel**

To verify that a tunnel is established, goo to *Dashboard > Network Monitor > VPN*, or use the `diagnose vpn ike` `gateway list name <tunnel>` CLI command.

You can also use the command palette for CLI diagnostics. Open the command palette from the Find icon at the top of the page and then search for the command to run:

<!-- page 3270 -->

**To verify the HQ1 tunnel in the GUI:**

**1.** Go to *Dashboard > Network Monitor* and select the *VPN* tab. **2.** Look for the newly created tunnel, in this example, *HQ2B2*, and hover the cursor over the tunnel name and observe additional details.

**To verify the HQ1 tunnel in the CLI:**

```
# diagnose vpn ike gateway list name HQ2B2
vd: root/0
name: HQ2B2
version: 2
interface: port1 3
addr: 203.0.113.101:500 -> 198.51.100.5:500
tun_id: 198.51.100.5/::198.51.100.5
remote_location: 0.0.0.0
network-id: 0
transport: UDP
created: 852804s ago
peer-id: 198.51.100.5
peer-id-auth: no
pending-queue: 0
PPK: no
IKE SA: created 1/11
                      established 1/11
                                        time 0/820/9010 ms
IPsec SA: created 1/21
                        established 1/21
                                          time 0/433/9010 ms
id/spi: 8895 45e69522bd784183/69be2940ae314677
direction: responder
status: established 77898-77898s ago = 0ms
proposal: aes128-sha256
child: yes
SK_ei: 07446ef38bd406fa-18e45bec886a2bd3
SK_er: b940f4338b27f369-7beaa308b7241a1b
SK_ai: 61eeb720d062c70b-e606340beab6f9d5-3a4da2966373ab15-e5766540cf6c7dd1
SK_ar: bbdd888b98dbda7b-669da7a726ce2148-3f08940f802f580c-52b6ef93f48672aa
message-id sent/recv: 0/1783
QKD: no
lifetime/rekey: 86400/8231
DPD sent/recv: 00000000/00000000
peer-id: 198.51.100.5
```

<!-- page 3271 -->
HQ1 acted as the responder, and established the tunnel with remote peer *198.51.100.5* over UDP/500.

**To verify the HQ2 tunnel in the GUI:**

**1.** Go to *Dashboard > Network Monitor > VPN*. **2.** Look for the newly created tunnel, in this example, *B2toHQ*, and hover the cursor over the tunnel name and observe additional details.

**Verify the HQ2 tunnel**

**1.** Go to *Dashboard > Network Monitor > VPN*. **2.** Look for the newly created tunnel, in this example, *B2toHQ*, and hover the cursor over the tunnel name and observe additional details.

**To verify the HQ2 tunnel in the CLI:**

```
# diagnose vpn ike gateway list name B2toHQ
vd: root/0
name: B2toHQ
version: 2
interface: port1 3
addr: 198.51.100.5:500 -> 203.0.113.101:500
tun_id: 203.0.113.101/::203.0.113.101
remote_location: 0.0.0.0
network-id: 0
transport: UDP
created: 853181s ago
peer-id: 203.0.113.101
peer-id-auth: no
pending-queue: 0
PPK: no
IKE SA: created 1/11
                      established 1/11
                                        time 0/5/10 ms
IPsec SA: created 1/21
                        established 1/21
                                          time 0/0/10 ms
id/spi: 5788 45e69522bd784183/69be2940ae314677
direction: initiator
status: established 78281-78281s ago = 10ms
proposal: aes128-sha256
child: yes
SK_ei: 07446ef38bd406fa-18e45bec886a2bd3
SK_er: b940f4338b27f369-7beaa308b7241a1b
SK_ai: 61eeb720d062c70b-e606340beab6f9d5-3a4da2966373ab15-e5766540cf6c7dd1
SK_ar: bbdd888b98dbda7b-669da7a726ce2148-3f08940f802f580c-52b6ef93f48672aa
message-id sent/recv: 1792/0
QKD: no
lifetime/rekey: 86400/7818
DPD sent/recv: 00001ed7/00001ed7
peer-id: 203.0.113.101
```

<!-- page 3272 -->
HQ2 acted as the initiator, and established the tunnel with remote peer *203.0.113.101* over UDP/500.

**Verifying traffic flow**

Send traffic from *PC1 10.100.77.101* to the *10.2.0.0/24* network and verify traffic goes through.

**To verify traffic on PC1 (10.100.77.101):**

```
root@dmz-public-server:~# ping 10.2.0.7
PING 10.2.0.7 (10.2.0.7) 56(84) bytes of data.
64 bytes from 10.2.0.7: icmp_seq=1 ttl=62 time=9.84 ms
64 bytes from 10.2.0.7: icmp_seq=2 ttl=62 time=0.808 ms
```

**To verify traffic on HQ1:**

In the CLI, run `diagnose sniffer packet any 'host 10.2.0.7' 4 0 l` and observe the output:

```
HQ1 # diagnose sniffer packet any 'host 10.2.0.7' 4 0 l
Using Original Sniffing Mode
interfaces=[any]
filters=[host 10.2.0.7]
2024-11-05 12:06:05.509027 port2 in 10.100.77.101 -> 10.2.0.7: icmp: echo request
2024-11-05 12:06:05.509074 HQ2B2 out 10.100.77.101 -> 10.2.0.7: icmp: echo request
2024-11-05 12:06:05.518607 HQ2B2 in 10.2.0.7 -> 10.100.77.101: icmp: echo reply
2024-11-05 12:06:05.518632 port2 out 10.2.0.7 -> 10.100.77.101: icmp: echo reply
```

<!-- page 3273 -->
The ICMP request is received on port2 and routed to the HQ2B2 tunnel. The ICMP reply is received on the HQ2B2 tunnel and routed back out port2.

**To verify traffic on HQ2:**

In the CLI, run `diagnose sniffer packet any 'host 10.100.77.101' 4 0 l` and observe the output:

```
HQ2 # diagnose sniffer packet any 'host 10.100.77.101' 4 0 l
Using Original Sniffing Mode
interfaces=[any]
filters=[host 10.100.77.101]
2024-11-05 12:06:05.509711 B2toHQ in 10.100.77.101 -> 10.2.0.7: icmp: echo request
2024-11-05 12:06:05.509791 port3 out 10.100.77.101 -> 10.2.0.7: icmp: echo request
2024-11-05 12:06:05.518809 port3 in 10.2.0.7 -> 10.100.77.101: icmp: echo reply
2024-11-05 12:06:05.518899 B2toHQ out 10.2.0.7 -> 10.100.77.101: icmp: echo reply
```

The ICMP request is received on the B2toHQ tunnel and routed to port3. The ICMP reply is received on port3 and routed back out the B2toHQ tunnel.

### Basic site-to-site VPN with digital certificate

This is a sample configuration of IPsec VPN authenticating a remote FortiGate peer with a certificate. The certificate on one peer is validated by the presence of the CA certificate that is installed on the other peer.

The VPN Wizard is used to configure a site-to-site VPN tunnel.

It is assumed that the certificates have been configured and imported to the FortiGates. For information about configuring certificates using third party tools, such as XCA, see Creating certificates with XCA on page 4467. For information about importing a certificate, see Import a certificate on page 4446.

Individual settings can vary, but in order for the tunnel to come up, the configuration must be the same on both FortiGates.

For more information on IPsec settings, see Phase 1 configuration on page 3145 and Phase 2 configuration on page 3184.

**To configure an IPsec VPN using the VPN Wizard on the HQ1 FortiGate:**

**1.** Go to *VPN > VPN Wizard*. **2.** Enter a name for the VPN in the *Tunnel name* field. In this example, *HQ2B2*. **3.** Set *Select a template* to *Site to Site*.

<!-- page 3274 -->

**4.** Click *Begin*. **5.** Configure the *VPN tunnel* settings:

| **Field** | **Value** |
|---|---|
| Authentication method | *Signature* |
| Certificate name | Select a certificate. |
| Peer certificate CA | Select a peer CA certificate. |
| IKE | *Version 2* |
| Transport | If the option is grayed out and set to *UDP*, this means that *Allow VPN* *negotiation over TCP* has not been enabled. If the *Transport* can be selected, select *Auto*. Leave *Use Fortinet encapsulation* toggled off. |
| NAT traversal | *Enable* Set *Keepalive frequency* to *10*. |

**6.** Click *Next*. **7.** Configure the *Remote site* settings:

| **Field** | **Value** |
|---|---|
| Remote site device type | *FortiGate* |
| Remote site device | *Accessible and static* Set *IP/FQDN* to *198.51.100.5*. |
| Route this device's internet traffic through the remote site. | Disabled |
| Remote site subnets that can access VPN | *10.2.0.0/24* |

**8.** Click *Next*. **9.** Configure the *Local site* settings:

| **Field** | **Value** |
|---|---|
| Outgoing interface that binds to tunnel | *port1* (the WAN interface in this example) Disable *Create and add interface to zone* if you do not need a zone to be created. |
| Local interface | *port2* (in this example) |
| Local subnets that can access VPN | This field automatically uses the IP address related to the selected local interface. In this example, 10.100.77.0/24 |
| Allow remote site's internet traffic through this device | Disabled |

**10.** Click *Next*.

<!-- page 3275 -->

**11.** Review the configuration and, if everything is correct, click *Submit*.

**To configure an IPsec VPN using the VPN Wizard on the HQ2 FortiGate:**

**1.** Go to *VPN > VPN Wizard*. **2.** Enter a name for the VPN in the *Tunnel name* field. In this example, *B2toHQ*. **3.** Set *Select a template* to *Site to Site*. **4.** Click *Begin*. **5.** Configure the *VPN tunnel* settings:

| **Field** | **Value** |
|---|---|
| Authentication method | *Signature* |
| Certificate name | Select a certificate. |
| Peer certificate CA | Select a peer CA certificate. |
| IKE | *Version 2* |
| Transport | If the option is grayed out and set to *UDP*, this means that *Allow VPN* *negotiation over TCP* has not been enabled. If the *Transport* can be selected, select *Auto*. Leave *Use Fortinet encapsulation* toggled off. |
| NAT traversal | *Enable* Set *Keepalive frequency* to *10*. |

**6.** Click *Next*. **7.** Configure the *Remote site* settings:

| **Field** | **Value** |
|---|---|
| Remote site device type | *FortiGate* |
| Remote site device | *Accessible and static* Set *IP/FQDN* to *203.0.113.101*. |
| Route this device's internet traffic through the remote site. | Disabled |
| Remote site subnets that can access VPN | *10.100.77.0/24* |

**8.** Click *Next*. **9.** Configure the *Local site* settings:

| **Field** | **Value** |
|---|---|
| Outgoing interface that binds to tunnel | *port1* (the WAN interface in this example) Enable *Create and add interface to zone*. |
| **Field** | **Value** |
| Local interface | *port3* (in this example) |
| Local subnets that can access VPN | This field automatically uses the IP address related to the selected local interface. In this example, 10.2.0.0/24 |
| Allow remote site's internet traffic through this device | Disabled |

<!-- page 3276 -->

**10.** Click *Next*. **11.** Review the configuration and, if everything is correct, click *Submit*.

**To configure HQ1 for IPsec VPN authenticating a remote FortiGate peer with a digital certificate using the CLI:**

**1.** Configure the WAN interface and default route. The WAN interface is the interface connected to the ISP. The IPsec tunnel is established over the WAN interface.

```
config system interface
    edit "port1"
        set vdom "root"
        set ip 203.0.113.101 255.255.255.0
    next
end
config router static
    edit 1
        set gateway 203.0.113.102
        set device "port1"
    next
end
```

**2.** Configure address objects for internal protected networks.

```
config firewall address
    edit "10.2.0.0"
        set subnet 10.2.0.0 255.255.255.0
    next
    edit "10.100.77.0"
        set subnet 10.100.77.0 255.255.255.0
    next
end
```

**3.** Configure the internal (protected subnet) interface. The internal interface connects to the corporate internal network. Traffic from this interface routes out the IPsec VPN tunnel.

```
config system interface
    edit "port2"
        set vdom "root"
        set ip 10.100.77.0 255.255.255.0
    next
end
```

<!-- page 3277 -->
**4.** Configure the import certificate and its CA certificate information. The certificate and its CA certificate must be imported on the remote peer FortiGate and on the primary FortiGate before configuring IPsec VPN tunnels. If the built-in *Fortinet_Factory* certificate and the *Fortinet_* *CA* CA certificate are used for authentication, you can skip this step.

```
config vpn certificate local
    edit "test1"
        ...
        set range global
    next
end
config vpn certificate ca
    edit "CA_Cert_1"
        ...
        set range global
    next
end
```

**5.** Configure the peer user. The peer user is used in the IPsec VPN tunnel peer setting to authenticate the remote peer FortiGate.

- If not using the built-in *Fortinet_Factory* certificate and *Fortinet_CA* CA certificate, use the certificate the you imported (CA_Cert_1):

```
config user peer
    edit "peer1"
        set ca "CA_Cert_1"
    next
end
```

- If the built-in *Fortinet_Factory* certificate and *Fortinet_CA* CA certificate are used for authentication, the peer user must be configured based on *Fortinet_CA*:

```
config user peer
    edit "peer1"
        set ca "Fortinet_CA"
    next
end
```

**6.** Configure the IPsec phase1-interface.

```
config vpn ipsec phase1-interface
    edit "HQ2B2"
        set interface "port1"
        set ike-version 2
        set authmethod signature
        set net-device enable
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set dhgrp 20 21
        set remote-gw 198.51.100.5
        set certificate "test1"
        set peer "peer1"
    next
end
```

<!-- page 3278 -->
**7.** Configure the IPsec phase2-interface.

```
config vpn ipsec phase2-interface
    edit "HQ2B2"
        set phase1name "HQ2B2 "
        set proposal aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305
        set dhgrp 20 21
        set auto-negotiate enable
        set src-addr-type name
        set dst-addr-type name
        set src-name "10.100.77.0"
        set dst-name "10.2.0.0"
    next
end
```

**8.** Configure the static routes. Two static routes are added to reach the remote protected subnet. The blackhole route is important to ensure that IPsec traffic does not match the default route when the IPsec tunnel is down.

```
config router static
    edit 2
        set dst 10.20.0.0 255.255.255.0
        set device "HQ2B2"
    next
    edit 3
        set dst 10.20.0.0 255.255.255.0
        set blackhole enable
        set distance 254
    next
end
```

**9.** Configure two firewall policies to allow bidirectional IPsec traffic flow over the IPsec VPN tunnel.

```
config firewall policy
    edit 1
        set name "inbound"
        set srcintf "HQ2B2"
        set dstintf "port2"
        set srcaddr "10.2.0.0"
        set dstaddr "10.100.77.0"
        set action accept
        set schedule "always"
        set service "ALL"
    next
    edit 2
        set name "outbound"
        set srcintf "port2"
        set dstintf "HQ2B2"
        set srcaddr "10.100.77.0"
        set dstaddr "10.2.0.0"
        set action accept
        set schedule "always"
        set service "ALL"
    next
end
```

<!-- page 3279 -->
**To configure HQ2 for IPsec VPN authenticating a remote FortiGate peer with a digital certificate using the CLI:**

**1.** Configure the WAN interface and default route.

```
config system interface
    edit "port1"
        set vdom "root"
        set ip 198.51.100.5 255.255.255.0
    next
end
config router static
    edit 1
        set gateway 198.51.100.2
        set device "port1"
    next
end
```

**2.** Configure address objects for internal protected networks.

```
config firewall address
    edit "10.2.0.0"
        set subnet 10.2.0.0 255.255.255.0
    next
end
config firewall address
    edit "10.100.77.0"
        set subnet 10.100.77.0 255.255.255.0
    next
end
```

**3.** Configure the internal (protected subnet) interface.

```
config system interface
    edit "port3"
        set vdom "root"
        set ip 10.2.0.0 255.255.255.0
    next
end
```

**4.** Configure the import certificate and its CA certificate information.

<!-- page 3280 -->

```
config vpn certificate local
    edit "test2"
        ...
        set range global
    next
end
config vpn certificate ca
    edit "CA_Cert_1"
        ...
        set range global
    next
end
```

**5.** Configure the peer user.

- If not using the built-in *Fortinet_Factory* certificate and *Fortinet_CA* CA certificate, use the certificate the you imported (CA_Cert_1):

```
config user peer
    edit "peer2"
        set ca "CA_Cert_1"
    next
end
```

- If the built-in *Fortinet_Factory* certificate and *Fortinet_CA* CA certificate are used for authentication, the peer user must be configured based on *Fortinet_CA*:

```
config user peer
    edit "peer2"
        set ca "Fortinet_CA"
    next
end
```

**6.** Configure the IPsec phase1-interface.

```
config vpn ipsec phase1-interface
    edit "HQ2B2"
        set interface "port1"
        set ike-version 2
        set authmethod signature
        set net-device enable
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set dhgrp 20 21
        set remote-gw 198.51.100.5
        set certificate "test1"
        set peer "peer1"
    next
end
```

**7.** Configure the IPsec phase2-interface.

```
config vpn ipsec phase2-interface
    edit "B2toHQ"
        set phase1name "B2toHQ"
        set proposal aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305
        set dhgrp 20 21
        set auto-negotiate enable
        set src-addr-type name
        set dst-addr-type name
        set src-name "10.2.0.0"
        set dst-name "10.100.77.0"
    next
end
```

<!-- page 3281 -->
**8.** Configure the static routes.

```
config router static
    edit 2
        set dst 10.100.77.0 255.255.255.0
        set device "B2toHQ"
    next
    edit 3
        set dst 10.100.77.0 255.255.255.0
        set blackhole enable
        set distance 254
    next
end
```

**9.** Configure two firewall policies to allow bidirectional IPsec traffic flow over the IPsec VPN tunnel.

```
config firewall policy
    edit 1
        set name "inbound"
        set srcintf "B2toHQ"
        set dstintf "port3"
        set srcaddr "10.100.77.0"
        set dstaddr "10.2.0.0"
        set action accept
        set schedule "always"
        set service "ALL"
    next
    edit 2
        set name "outbound"
        set srcintf "port3"
        set dstintf "B2toHQ"
        set srcaddr "10.2.0.0"
        set dstaddr "10.100.77.0"
        set action accept
        set schedule "always"
        set service "ALL"
    next
end
```

<!-- page 3282 -->
**To verify the tunnel status in the GUI:**

**1.** On FortiGate HQ1, go to *Dashboard > Network Monitor > VPN*. **2.** Find the new tunnel, *HQ2B2* in this example, and check that both *Phase 1* and *Phase 2 Tunnel* are up.

**3.** Verify the tunnel status on HQ2 in the same way.

**To verify the tunnel status in the CLI:**

**1.** On FortiGate HQ1, run the following command:

```
# diagnose vpn ike gateway list name HQ2B2
vd: root/0
name: HQ2B2
version: 2
interface: port1 3
addr: 203.0.113.101:500 -> 198.51.100.5:500
tun_id: 198.51.100.5/::198.51.100.5
remote_location: 0.0.0.0
network-id: 0
transport: UDP
created: 852804s ago
peer-id: 198.51.100.5
peer-id-auth: no
pending-queue: 0
PPK: no
IKE SA: created 1/11
                      established 1/11
                                        time 0/820/9010 ms
IPsec SA: created 1/21
                        established 1/21
                                          time 0/433/9010 ms
id/spi: 8895 45e69522bd784183/69be2940ae314677
direction: responder
status: established 77898-77898s ago = 0ms
proposal: aes128-sha256
child: yes
SK_ei: 07446ef38bd406fa-18e45bec886a2bd3
SK_er: b940f4338b27f369-7beaa308b7241a1b
SK_ai: 61eeb720d062c70b-e606340beab6f9d5-3a4da2966373ab15-e5766540cf6c7dd1
SK_ar: bbdd888b98dbda7b-669da7a726ce2148-3f08940f802f580c-52b6ef93f48672aa
message-id sent/recv: 0/1783
QKD: no
lifetime/rekey: 86400/8231
DPD sent/recv: 00000000/00000000
peer-id: 198.51.100.5
```

<!-- page 3283 -->
Note that HQ1 acted as the *responder*, and established the tunnel with remote peer 198.51.100.5 over UDP/500. **2.** On FortiGate HQ2, run the following command:

```
# diagnose vpn ike gateway list name B2toHQ
vd: root/0
name: B2toHQ
version: 2
interface: port1 3
addr: 198.51.100.5:500 -> 203.0.113.101:500
tun_id: 203.0.113.101/::203.0.113.101
remote_location: 0.0.0.0
network-id: 0
transport: UDP
created: 853181s ago
peer-id: 203.0.113.101
peer-id-auth: no
pending-queue: 0
PPK: no
IKE SA: created 1/11
                      established 1/11
                                        time 0/5/10 ms
IPsec SA: created 1/21
                        established 1/21
                                          time 0/0/10 ms
id/spi: 5788 45e69522bd784183/69be2940ae314677
direction: initiator
status: established 78281-78281s ago = 10ms
proposal: aes128-sha256
child: yes
SK_ei: 07446ef38bd406fa-18e45bec886a2bd3
SK_er: b940f4338b27f369-7beaa308b7241a1b
SK_ai: 61eeb720d062c70b-e606340beab6f9d5-3a4da2966373ab15-e5766540cf6c7dd1
SK_ar: bbdd888b98dbda7b-669da7a726ce2148-3f08940f802f580c-52b6ef93f48672aa
message-id sent/recv: 1792/0
QKD: no
lifetime/rekey: 86400/7818
DPD sent/recv: 00001ed7/00001ed7
peer-id: 203.0.113.101
```

Note that HQ2 acted as the *initiator*, and established the tunnel with remote peer 203.0.113.101 over UDP/500.

<!-- page 3284 -->

You can also use the command palette for CLI diagnostics. Open the command palette from the Find icon at the top of the page and then search for the command to run:

**To verify traffic through the IPsec tunnel:**

**1.** On a PC connected behind the port2 interface of HQ1, initiate ICMP traffic to the 10.2.0.0/24 network and verify that traffic goes through:

```
root@dmz-public-server:~# ping 10.2.0.7
PING 10.2.0.7 (10.2.0.7) 56(84) bytes of data.
64 bytes from 10.2.0.7: icmp_seq=1 ttl=62 time=9.84 ms
64 bytes from 10.2.0.7: icmp_seq=2 ttl=62 time=0.808 ms
```

**2.** Verify the traffic on HQ1:

```
# diagnose sniffer packet any 'host 10.2.0.7' 4 0 l
Using Original Sniffing Mode
interfaces=[any]
filters=[host 10.2.0.7]
2024-11-05 12:06:05.509027 port2 in 10.100.77.101 -> 10.2.0.7: icmp: echo request
2024-11-05 12:06:05.509074 HQ2B2 out 10.100.77.101 -> 10.2.0.7: icmp: echo request
2024-11-05 12:06:05.518607 HQ2B2 in 10.2.0.7 -> 10.100.77.101: icmp: echo reply
2024-11-05 12:06:05.518632 port2 out 10.2.0.7 -> 10.100.77.101: icmp: echo reply
```

The ICMP request packets are received on port2 and routed to the HQ2B2 tunnel. ICMP reply packets are received on the HQ2B2 tunnel and routed back out port2. **3.** Verify the traffic on HQ12:

<!-- page 3285 -->

```
# diagnose sniffer packet any 'host 10.100.77.101' 4 0 l
Using Original Sniffing Mode
interfaces=[any]
filters=[host 10.100.77.101]
2024-11-05 12:06:05.509711 B2toHQ in 10.100.77.101 -> 10.2.0.7: icmp: echo request
2024-11-05 12:06:05.509791 port3 out 10.100.77.101 -> 10.2.0.7: icmp: echo request
2024-11-05 12:06:05.518809 port3 in 10.2.0.7 -> 10.100.77.101: icmp: echo reply
2024-11-05 12:06:05.518899 B2toHQ out 10.2.0.7 -> 10.100.77.101: icmp: echo reply
```

The ICMP request is received on the B2toHQ tunnel and routed to port3. The ICMP reply is received on port3 and routed back out the B2toHQ. **4.** Optionally, run real time IKE debug using appropriate filters for troubleshooting if the IPsec tunnel does not come up:

```
# diagnose debug application ike -1
```

If the remote FortiGate certificate cannot be validated, the following error is shown in the debug output:

```
ike 0: to_HQ2:15314: certificate validation failed
```

You can also quickly access the *CLI diagnostic* console to run the above command directly from the *VPN > VPN Tunnels > Tunnel* page. Select the Tunnel, click *More > CLI diagnostics*, and click the *Run* button to start collecting real-time debugs.

### Site-to-site VPN with overlapping subnets

Overlapping subnets in IPsec occur when two or more networks involved in a VPN tunnel use the same or overlapping IP address ranges. This creates a conflict, as IPsec relies on unique network subnets to route traffic

<!-- page 3286 -->

securely between them. Overlapping subnets often occur when two networks with the same IP ranges need to communicate, such as in mergers or acquisitions.

This example shows the configuration steps required to set up an IPsec VPN that enables communication between two overlapping networks located behind separate FortiGates using a route-based tunnel. Both source NAT (SNAT) and destination NAT (DNAT) are used to resolve IP conflicts.

Both the HQ and Branch FortiGates use the same overlapping internal subnet, 192.168.111.0/24. To establish communication between these networks over the IPsec tunnel, address translation is required to distinguish between the identical subnets. Without SNAT and DNAT, routing traffic between these overlapping networks would lead to conflicts, as networking devices cannot differentiate between identical IP addresses.

To resolve this issue, a unique and non-overlapping subnet is used on both FortiGates for address translation during transit.

- On the HQ FortiGate, the IP addresses of the HQ original subnet are logically one-to-one mapped to IP address in the HQ virtual subnet of 10.1.1.0/24.

- On the Branch FortiGate, the IP addresses of the Branch original subnet are logically one-to-one mapped to IP address in the Branch virtual subnet of 10.2.2.0/24.

The virtual subnets must be the same size as the overlapping subnet to cover the entire IP address range in the subnet and avoid network issues. The virtual subnets are used for SNAT using IP Pools and DNAT using virtual IP (VIP) configurations, ensuring that traffic originating from the overlapped subnets is translated according to the respective virtual subnets for communication.

After the configuration is complete, users that are in the HQ original subnet (192.168.111.0/24) are required to use the Branch virtual subnet (10.2.2.0/24) to communicate with users that are behind the Branch. Users that are in the Branch original subnet (192.168.111.0/24) are required to use the HQ virtual subnet (10.1.1.0/24) to communicate with users that are behind the HQ.

| **Source** | **Destination** | **Used subnet** |
|---|---|---|
| HQ | Branch | Branch virtual subnet (10.2.2.0/24) |
| Branch | HQ | HQ virtual subnet (10.1.1.0/24) |

This ensures seamless communication across the IPsec tunnel while resolving the challenges posed by overlapping subnets.

<!-- page 3287 -->

### HQ FortiGate configuration

**To configure IPsec VPN:**

**1.** Go to *VPN > VPN Tunnels* and click on *Create New > Custom IPsec tunnel*. **2.** Set the *Name*, such as *HQtoBranchVPN*. **3.** Configure the *Network* settings:

| **Field** | **Value** |
|---|---|
| IP version | *IPv4* |
| Remote gateway | *Static IP address* |

| IP address | *203.0.113.193* |
|---|---|
| Interface | *Internet (port1)* |

| Transport | If the option is grayed out and set to *UDP*, this means that *Allow VPN* *negotiation over TCP* has not been enabled. If the *Transport* can be selected, select *Auto*. |
|---|---|

**4.** Leave the remaining *Network* settings as their default values. **5.** Configure the *Authentication* settings:

| **Field** | **Value** |
|---|---|
| Method | *Pre-shared Key* |
| Pre-shared key | Enter a suitable key. The same pre-shared key must be configured on the Branch FortiGate. For better security, use a digital certificate. |
| IKE | Version 2 |

**6.** Leave the remaining *Authentication* settings as their default values. **7.** Leave the *Phase 1 proposal* settings as their default values. **8.** Configure the *Phase 2 selectors* settings: **a.** In the table, click *Create New*. **b.** Configure the new phase 2 selector:

| **Field** | **Value** |
|---|---|
| Name | *HQtoBranchVPN* |
| Local address | *Subnet Address* *10.1.1.0/24* |
| Remote address | *Subnet Address* *10.2.2.0/24* |
| Auto-negotiate | (Optional) *Enable* |

<!-- page 3288 -->

Only traffic matching the subnets specified in the *Local address* and *Remote address* fields in the Phase 2 configuration can pass through the IPsec tunnel.

- Outgoing traffic exiting through the IPsec tunnel is first matched against a firewall policy, then Source NAT (if configured) is applied, and finally, is checked against the traffic selectors in the IPsec tunnel settings.

- Incoming traffic on IPsec tunnel is first evaluated against the traffic selectors, then matched to a firewall policy, and finally, DNAT (if configured) is applied.

**c.** Leave the remaining settings as their default values and click *OK*. **9.** Click *OK*.

**To configure static routes:**

**1.** Go to *Network > Static Routes* and click *Create New*. **2.** Configure the static route for the Branch virtual subnet:

| **Field** | **Value** |
|---|---|
| Destination | *Subnet* *10.2.2.0/24* |
| Interface | *HQtoBranchVPN* (the IPsec tunnel interface) |
| Administrative Distance | *10* |
| Status | *Enabled* |

**3.** Click *OK*. **4.** Create a second static route with the same *Destination* that uses the blackhole interface. This is a best practice for route-based IPsec VPN tunnels because it ensures that traffic for the remote FortiGate's subnet is not sent using the default route in the event that the IPsec tunnel goes down and is instead sent to the blackhole.

| **Field** | **Value** |
|---|---|
| Destination | *Subnet* *10.2.2.0/24* |
| Interface | *Blackhole* |
| Administrative Distance | *254* |
| Status | *Enable* |

**To configure the address objects:**

**1.** Go to *Policy & Objects > Addresses* and select *Address*. **2.** Click *Create new* and configure an address object for HQ original subnet:

<!-- page 3289 -->

| **Field** | **Value** |
|---|---|
| Name | *HQ original subnet* |
| Interface | *Any* |
| Type | *Subnet* |
| IP/Netmask | *192.168.111.0/24* |
| Routing configuration | Disable |

**3.** Click *OK*. **4.** Click *Create new* again and configure an address object for Branch virtual subnet:

| **Field** | **Value** |
|---|---|
| Name | *Branch virtual subnet* |
| Interface | *Any* |
| Type | *Subnet* |
| IP/Netmask | *10.2.2.0/24* |
| Routing configuration | Disable |

**5.** Click *OK*

**To configure the IP pool for SNAT:**

**1.** Go to *Policy & Objects > IP Pools* and click *Create new*. **2.** Configure the dynamic IP pool:

| **Field** | **Value** |
|---|---|
| Name | *HQ SNAT subnet* |
| Type | *Fixed Port Range* |
| External IP Range | *10.1.1.1-10.1.1.254* |
| Internal IP Range | *192.168.111.1-192.168.111.254* |

**3.** Leave the remaining settings as their default values and click *OK*.

**To configure the VIP for DNAT:**

**1.** Go to *Policy & Objects > Virtual IPs > Virtual IP* and click *Create new*. **2.** Configure the virtual IP:

| **Field** | **Value** |
|---|---|
| Name | *HQ VIP subnet* |
| Type | *Static NAT* |
| **Field** | **Value** |
| External IP address/range | *10.1.1.1-10.1.1.254* |
| Map to IPv4 address/range | *192.168.111.1* |

<!-- page 3290 -->

**3.** Click *OK*.

**To configure the firewall policies:**

**1.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **2.** Configure the policy to allow traffic to flow from the HQ original subnet to the Branch virtual subnet and to perform SNAT:

| **Field** | **Value** |
|---|---|
| Name | *HQ to Branch* |
| Incoming interface | *LAN (port4)* |
| Outgoing interface | *HQtoBranchVPN* |
| Source | *HQ original subnet* |
| Destination | *Branch virtual subnet* |
| Service | *ALL* |
| NAT | Enable |
| IP pool configuration | *Use Dynamic IP Pool* *HQ SNAT subnet IP* |

**3.** Configure the remaining settings as needed, then click *OK*. **4.** Click *Create New* again and configure the policy to allow traffic to flow from the Branch virtual subnet to the HQ original subnet and to perform DNAT:

| **Field** | **Value** |
|---|---|
| Name | *Branch to HQ* |
| Incoming interface | *HQtoBranchVPN* |
| Outgoing interface | *LAN (port4)* |
| Source | *Branch virtual subnet* |
| Destination | *HQ VIP subnet* (the virtual IP/server to perform DNAT) |
| Service | *ALL* |
| NAT | Disable |

**5.** Configure the remaining settings as needed, then click *OK*.

<!-- page 3291 -->

### Branch FortiGate configuration

**To configure IPsec VPN:**

**1.** Go to *VPN > VPN Tunnels* and click on *Create New > Custom IPsec tunnel*. **2.** Set the *Name*, such as *BranchtoHQVPN*. **3.** Configure the *Network* settings:

| **Field** | **Value** |
|---|---|
| IP version | *IPv4* |
| Remote gateway | *Static IP address* |

| IP address | *203.0.113.249* |
|---|---|
| Interface | *Internet (port1)* |

| Transport | If the option is grayed out and set to *UDP*, this means that *Allow VPN* *negotiation over TCP* has not been enabled. If the *Transport* can be selected, select *Auto*. |
|---|---|

**4.** Leave the remaining *Network* settings as their default values. **5.** Configure the *Authentication* settings:

| **Field** | **Value** |
|---|---|
| Method | *Pre-shared Key* |
| Pre-shared key | Enter a suitable key. The same pre-shared key must be configured on the HQ FortiGate. For better security, use a digital certificate. |
| IKE | Version 2 |

**6.** Leave the remaining *Authentication* settings as their default values. **7.** Leave the *Phase 1 proposal* settings as their default values. **8.** Configure the *Phase 2 selectors* settings: **a.** In the table, click *Create New*. **b.** Configure the new phase 2 selector:

| **Field** | **Value** |
|---|---|
| Name | *BranchtoHQVPN* |
| Local address | *Subnet Address* *10.2.2.0/24* |
| Remote address | *Subnet Address* *10.1.1.0/24* |
| Auto-negotiate | (Optional) *Enable* |

<!-- page 3292 -->

Only traffic matching the subnets specified in the *Local address* and *Remote address* fields in the Phase 2 configuration can pass through the IPsec tunnel.

- Outgoing traffic exiting through the IPsec tunnel is first matched against a firewall policy, then Source NAT (if configured) is applied, and finally, is checked against the traffic selectors in the IPsec tunnel settings.

- Incoming traffic on IPsec tunnel is first evaluated against the traffic selectors, then matched to a firewall policy, and finally, DNAT (if configured) is applied.

**c.** Leave the remaining settings as their default values and click *OK*. **9.** Click *OK*.

**To configure static routes:**

**1.** Go to *Network > Static Routes* and click *Create New*. **2.** Configure the static route for the Branch virtual subnet:

| **Field** | **Value** |
|---|---|
| Destination | *Subnet* *10.1.1.0/24* |
| Interface | *BranchtoHQVPN* (the IPsec tunnel interface) |
| Administrative Distance | *10* |
| Status | *Enabled* |

**3.** Click *OK*. **4.** Create a second static route with the same *Destination* that uses the blackhole interface. This is a best practice for route-based IPsec VPN tunnels because it ensures that traffic for the remote FortiGate's subnet is not sent using the default route in the event that the IPsec tunnel goes down and is instead sent to the blackhole.

| **Field** | **Value** |
|---|---|
| Destination | *Subnet* *10.1.1.0/24* |
| Interface | *Blackhole* |
| Administrative Distance | *254* |
| Status | *Enable* |

**To configure the address objects:**

**1.** Go to *Policy & Objects > Addresses > Address*. **2.** Click *Create new* and configure an address object for HQ original subnet:

<!-- page 3293 -->

| **Field** | **Value** |
|---|---|
| Name | *Branch original subnet* |
| Interface | *Any* |
| Type | *Subnet* |
| IP/Netmask | *192.168.111.0/24* |
| Routing configuration | Disable |

**3.** Click *OK*. **4.** Click *Create new* again and configure an address object for Branch virtual subnet:

| **Field** | **Value** |
|---|---|
| Name | *HQ virtual subnet* |
| Interface | *Any* |
| Type | *Subnet* |
| IP/Netmask | *10.1.1.0/24* |
| Routing configuration | Disable |

**5.** Click *OK*

**To configure the IP pool for SNAT:**

**1.** Go to *Policy & Objects > IP Pools* and click *Create new*. **2.** Configure the dynamic IP pool:

| **Field** | **Value** |
|---|---|
| Name | *Branch SNAT subnet* |
| Type | *Fixed Port Range* |
| External IP Range | *10.2.2.1-10.2.2.254* |
| Internal IP Range | *192.168.111.1-192.168.111.254* |

**3.** Leave the remaining settings as their default values and click *OK*.

**To configure the VIP for DNAT:**

**1.** Go to *Policy & Objects > Virtual IPs > Virtual IP* and click *Create New*. **2.** Configure the virtual IP:

| **Field** | **Value** |
|---|---|
| Name | *Branch VIP subnet* |
| Type | *Static NAT* |
| **Field** | **Value** |
| External IP address/range | *10.2.2.1-10.2.2.254* |
| Map to IPv4 address/range | *192.168.111.1* |

<!-- page 3294 -->

**3.** Click *OK*.

**To configure the firewall policies:**

**1.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **2.** Configure the policy to allow traffic to flow from the HQ original subnet to the Branch virtual subnet and to perform SNAT:

| **Field** | **Value** |
|---|---|
| Name | *Branch to HQ* |
| Incoming interface | *LAN (port4)* |
| Outgoing interface | *BranchtoHQVPN* |
| Source | *Branch original subnet* |
| Destination | *HQ virtual subnet* |
| Service | *ALL* |
| NAT | Enable |
| IP pool configuration | *Use Dynamic IP Pool* *Branch SNAT subnet IP* |

**3.** Configure the remaining settings as needed, then click *OK*. **4.** Click *Create New* again and configure the policy to allow traffic to flow from the Branch virtual subnet to the HQ original subnet and to perform DNAT:

| **Field** | **Value** |
|---|---|
| Name | *HQ to Branch* |
| Incoming interface | *BranchtoHQVPN* |
| Outgoing interface | *LAN (port4)* |
| Source | *HQ virtual subnet* |
| Destination | *Branch VIP subnet* (the virtual IP/server to perform DNAT) |
| Service | *ALL* |
| NAT | Disable |

**5.** Configure the remaining settings as needed, then click *OK*.

<!-- page 3295 -->

### Verification

**To verify the status of IPsec tunnel in the GUI:**

**1.** On either FortiGate, go to *Dashboard > Network Monitor > VPN*. **2.** The tunnels should be up on both FortiGates. If you did not enable *Auto-negotiate* in the IPsec VPN settings, you may have to select the tunnel and click *Bring Up*.

**To verify the status of IPsec tunnel in the CLI:**

**1.** Verify the status of Phase 1:

```
Branch # diagnose vpn ike gateway list name BranchtoHQVPN
vd: root/0
name: BranchtoHQVPN
version: 2
interface: port1 3
addr: 203.0.113.193:4500 -> 203.0.113.249:4500
tun_id: 203.0.113.249/::203.0.113.249
remote_location: 0.0.0.0
network-id: 0
transport: UDP
created: 58s ago
peer-id: 203.0.113.249
peer-id-auth: no
nat: me peer
pending-queue: 0
PPK: no
IKE SA: created 1/1
                     established 1/1
                                      time 10/10/10 ms
IPsec SA: created 1/1
                       established 1/1
                                        time 10/10/10 ms
  id/spi: 5 8d6f155741b90831/54940957144cdd82
  direction: initiator
  ...
  peer-id: 203.0.113.249
```

**2.** Verify the status of Phase 2:

```
Branch # diagnose vpn tunnel list name BranchtoHQVPN
list ipsec tunnel by names in vd 0
------------------------------------------------------
name=BranchtoHQVPN ver=2 serial=1 203.0.113.193:4500->203.0.113.249:4500 nexthop=203.0.113.1
tun_id=203.0.113.249 tun_id6=::203.0.113.249 status=up dst_mtu=1200 weight=1
bound_if=3 real_if=3 lgwy=static/1 tun=intf mode=auto/1 encap=none/552 options[0228]=npu frag-
rfc
     run_state=0 role=primary accept_traffic=1 overlay_id=0
proxyid_num=1 child_num=0 refcnt=6 ilast=8103 olast=8103 ad=/0
stat: rxp=0 txp=0 rxb=0 txb=0
dpd: mode=on-demand on=1 status=ok idle=20000ms retry=3 count=0 seqno=0
natt: mode=keepalive draft=0 interval=10 remote_port=4500
fec: egress=0 ingress=0
proxyid=BranchtoHQVPN proto=0 sa=1 ref=2 serial=2 auto-negotiate
  src: 0:10.2.2.0-10.2.2.255:0
  dst: 0:10.1.1.0-10.1.1.255:0
  SA:
       ref=3 options=38203 type=00 soft=0 mtu=1134 expire=42550/0B replaywin=2048
       seqno=1 esn=0 replaywin_lastseq=00000000 qat=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=42899/43200
  dec: spi=617afb8e esp=aes key=16 c930949dfb07586bf59621f7371bcf6d
       ah=sha1 key=20 53ef18c8d261ba13ca6faa130f1bcbb3eb9987c8
  enc: spi=03ec3c88 esp=aes key=16 88f4d37c477b5198c75ecfe19b3053c0
       ah=sha1 key=20 5bbaa833a7e099dc49557877f0023267db2f08ac
  dec:pkts/bytes=0/0, enc:pkts/bytes=0/0
  npu_flag=00 npu_rgwy=203.0.113.249 npu_lgwy=203.0.113.193 npu_selid=2 dec_npuid=0 enc_
npuid=0
```

<!-- page 3296 -->
Note that the protected subnet in the IPsec tunnel are the virtual subnets for Branch and HQ, respectively.

**To verify the traffic flow from PC1 to PC2:**

**1.** From a PC in the HQ network (PC1, 192.168.111.101), ping a PC in the Branch network (PC2, 192.168.111.102) using the virtual IP of PC2, 10.2.2.102. The ping should be successful.

```
C:\>ping 10.2.2.102
Pinging 10.2.2.102 with 32 bytes of data:
Reply from 10.2.2.102: bytes=32 times=10ms TTL=126
Reply from 10.2.2.102: bytes=32 times=3ms TTL=126
Reply from 10.2.2.102: bytes=32 times=3ms TTL=126
Reply from 10.2.2.102: bytes=32 times=3ms TTL=126
Ping statistics for 10.2.2.102:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 3ms, Maximum = 10ms, Average = 4ms
```

**To verify the traffic flow from PC1 to PC2 in the GUI:**

**1.** On either FortiGate, go to *Log & Report > Forward Traffic*. **2.** Filter the content using the search bar and add the required columns to see the logs.

<!-- page 3297 -->

To make sure that the logs are collected and shown under *Forward Traffic*, set *Log Allowed Traffic* to *All Sessions* in the corresponding firewall policy configured under *Policy & Objects > Firewall Policy*.

**To verify the traffic flow from PC1 to PC2 in the CLI:**

**1.** Verify the SNAT operation for traffic flowing from PC1 to PC2 on HQ: **a.** Using sniffer trace:

```
HQ # diagnose sniffer packet any 'icmp' 4 10
Using Original Sniffing Mode
interfaces=[any]
filters=[icmp]
6.141932 port4 in 192.168.111.101 -> 10.2.2.102: icmp: echo request
6.144532 HQtoBranchVPN out 10.1.1.101 -> 10.2.2.102: icmp: echo request
6.149731 HQtoBranchVPN in 10.2.2.102 -> 10.1.1.101: icmp: echo reply
6.149770 port4 out 10.2.2.102 -> 192.168.111.101: icmp: echo reply
```

**b.** Using session table:

```
HQ # diagnose sys session filter proto 1
HQ # diagnose sys session list
session info: proto=1 proto_state=00 duration=1 expire=58 timeout=0 refresh_dir=both
flags=00000000 socktype=0 sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ tun_id=203.0.113.193/0.0.0.0 vlan_cos=0/255
state=may_dirty
statistic(bytes/packets/allow_err): org=60/1/1 reply=60/1/1 tuples=2
tx speed(Bps/kbps): 31/0 rx speed(Bps/kbps): 31/0
orgin->sink: org pre->post, reply pre->post dev=6->16/16->6 gwy=203.0.113.193/0.0.0.0
hook=post dir=org act=snat 192.168.111.101:1->10.2.2.102:8(10.1.1.101:5437)
hook=pre dir=reply act=dnat 10.2.2.102:5437->10.1.1.101:0(192.168.111.101:1)
misc=0 policy_id=2 pol_uuid_idx=15849 auth_info=0 chk_client_info=0 vd=0
serial=00008136 tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
npu_state=0x000100
no_ofld_reason:
                 npu-flag-off
total session: 1
```

**2.** Verify the DNAT operation for traffic flowing from PC1 to PC2 on Branch: **a.** Using sniffer trace:

```
Branch # diagnose sniffer packet any 'icmp' 4 10
Using Original Sniffing Mode
interfaces=[any]
filters=[icmp]
5.738981 BranchtoHQVPN in 10.1.1.101 -> 10.2.2.102: icmp: echo request
5.739058 port4 out 10.1.1.101 -> 192.168.111.102: icmp: echo request
5.740026 port4 in 192.168.111.102 -> 10.1.1.101: icmp: echo reply
5.740068 BranchtoHQVPN out 10.2.2.102 -> 10.1.1.101: icmp: echo reply
```

<!-- page 3298 -->
**b.** Using session table:

```
Branch # diagnose sys session filter proto 1
Branch # diagnose sys session list
session info: proto=1 proto_state=00 duration=3 expire=56 timeout=0 refresh_dir=both
flags=00000000 socktype=0 sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ tun_id=0.0.0.0/203.0.113.249 vlan_cos=0/255
state=may_dirty
statistic(bytes/packets/allow_err): org=60/1/1 reply=60/1/1 tuples=2
tx speed(Bps/kbps): 15/0 rx speed(Bps/kbps): 15/0
orgin->sink: org pre->post, reply pre->post dev=16->6/6->16 gwy=0.0.0.0/203.0.113.249
hook=pre dir=org act=dnat 10.1.1.101:5437->10.2.2.102:8(192.168.111.102:5437)
hook=post dir=reply act=snat 192.168.111.102:5437->10.1.1.101:0(10.2.2.102:5437)
misc=0 policy_id=3 pol_uuid_idx=15862 auth_info=0 chk_client_info=0 vd=0
serial=00005b94 tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
npu_state=0x000100
no_ofld_reason:
                 npu-flag-off
total session: 1
```

For more information on running sniffer trace, see Performing a sniffer trace or packet capture on page 5605. For more information about using session table, see Using a session table on page 5618.

### Tunneled Internet browsing

This is a sample configuration of tunneled internet browsing using a dialup VPN. To centralize network management and control, all branch office traffic is tunneled to HQ, including Internet browsing.

<!-- page 3299 -->

**To configure a dialup VPN to tunnel Internet browsing using the GUI:**

**1.** Configure the dialup VPN server FortiGate at HQ: **a.** Go to *VPN > VPN Wizard* and configure the following settings for *VPN Setup*: **i.** Enter a VPN name, in this example, *HQ*. **ii.** For *Template Type*, select *Site to Site*. **iii.** Click *Begin*. **b.** Configure the VPN tunnel: **i.** For *Authentication Method*, select *Pre-shared Key*. **ii.** In the *Pre-shared Key* field, enter your key. **iii.** For *IKE*, select *Version 2*. **iv.** Keep *Transport* set to *UDP*. If TCP is required, enable *Allow VPN negotiation over TCP* in *VPN >* *VPN Tunnels > Settings* before using the VPN wizard. **v.** Click *Next*. **c.** Configure the *Remote site*: **i.** For *Remote site device type*, select *FortiGate*. **ii.** For *Remote site device*, select *Behind NAT or dynamic*. **iii.** For *Remote site subnets that can access VPN*, depending on whether you need to allow each branch individually, entire their subnets. Use 0.0.0.0/0 if you need to allow any subnets. **iv.** Click *Next*. **d.** Configure the *Local site*: **i.** For *Outgoing interface that binds to tunnel*, select *port3*. **ii.** Disable *Create and add interface to zone*. **iii.** For *Local Interface*, select *port1*. **iv.** The *Local subnets that can access VPN* field should automatically fill with the local subnet on port1. **v.** Enable *Allow remote site’s internet traffic through this device*. **vi.** Set *Shared WAN* to *port3*. This is the interface that will provide internet access. If this is an interface other than the interface used for your VPN tunnel, specify it here. **vii.** Click *Next*. **e.** Review the configuration and click *Submit*.

<!-- page 3300 -->

This effectively creates a VPN dialup gateway on the HQ, which allows tunneled traffic to access the internet through the internet access policy *vpn_HQ_share_Internet*. **2.** Configure the dialup VPN client FortiGate on Branch 1: **a.** Go to *VPN > VPN Wizard* and configure the following settings for *VPN Setup*: **i.** Enter a VPN name, in this example, *Branch1*. **ii.** For *Template Type*, select *Site to Site*. **iii.** Click *Begin*. **b.** Configure the VPN tunnel: **i.** For *Authentication Method*, select *Pre-shared Key*. **ii.** In the *Pre-shared Key* field, enter *sample* as the key. **iii.** For *IKE*, select *Version 2*. **iv.** Keep *Transport* set to *UDP*. If TCP is required, enable *Allow VPN negotiation over TCP* in *VPN >* *VPN Tunnels > Settings* before using the VPN wizard. **v.** Click *Next*. **c.** Configure the *Remote site*: **i.** For *Remote site device type*, select *FortiGate*. **ii.** For *Remote site device*, select *Accessible and static*.

<!-- page 3301 -->

**iii.** Set *IP* to *203.0.113.2*. **iv.** Enable *Route this device’s internet traffic through the remote site*. **v.** Click *Next*. **d.** Configure the *Local site*: **i.** For *Outgoing interface that binds to tunnel*, select *port2*. **ii.** Disable *Create and add interface to zone*. **iii.** For *Local Interface*, select *port3*. **iv.** The *Local subnets that can access VPN* field should automatically fill with the local subnet on port1. **v.** For *Local Gateway*, specify the next hop of the outgoing interface. **vi.** Click *Next*. **e.** Review the configuration and click *Submit*.

**3.** Configure the dialup VPN client FortiGate similarly on other branches.

<!-- page 3302 -->

**To configure a dialup VPN to tunnel Internet browsing using the CLI:**

**1.** Configure the WAN interface and static route on the FortiGate at HQ:

```
config system interface
    edit "port1"
        set ip 10.0.1.254 255.255.255.0
        set alias "Clients_LAN"
    next
    edit "port3"
        set ip 203.0.113.2 255.255.255.0
        set alias "WAN"
        set role wan
    next
end
config router static
    edit 1
        set gateway 203.0.113.254
        set device "port3"
    next
end
```

**2.** Configure IPsec phase1-interface and phase2-interface configuration at HQ:

```
config vpn ipsec phase1-interface
    edit "HQ"
        set type dynamic
        set interface "port3"
        set ike-version 2
        set peertype any
        set net-device disable
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set dhgrp 20 21
        set psksecret <secret>
    next
end
config vpn ipsec phase2-interface
    edit "HQ"
        set phase1name "HQ"
        set proposal aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305
        set dhgrp 20 21
        set src-addr-type name
        set dst-addr-type name
        set src-name "all"
        set dst-name "HQ_remote"
    next
end
```

**3.** Configure the firewall policies at HQ:

```
config firewall policy
    edit 19
        set name "vpn_HQ_local"
        set srcintf "port1"
        set dstintf "HQ"
        set action accept
        set srcaddr "HQ_local"
        set dstaddr "HQ_remote"
        set schedule "always"
        set service "ALL"
    next
    edit 20
        set name "vpn_HQ_remote"
        set srcintf "HQ"
        set dstintf "port1"
        set action accept
        set srcaddr "HQ_remote"
        set dstaddr "HQ_local"
        set schedule "always"
        set service "ALL"
    next
    edit 21
        set name "vpn_HQ_share_internet"
        set srcintf "HQ"
        set dstintf "port3"
        set action accept
        set srcaddr "HQ_remote"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set nat enable
    next
end
```

<!-- page 3303 -->
**4.** Configure the WAN interface and static route on Branch 1:

```
config system interface
    edit "port2"
        set ip 203.0.113.3 255.255.255.0
    next
    edit "port3"
        set ip 172.16.7.8 255.255.255.0
    next
end
config router static
    edit 1
        set gateway 203.0.113.254
        set device "wan1"
    next
end
```

**5.** Configure the address objects on Branch 1:

<!-- page 3304 -->

```
config firewall address
    edit "Branch1_local_subnet_0"
        set allow-routing enable
        set subnet 172.16.7.0 255.255.255.0
    next
    edit "Branch1_remote_subnet_0"
        set allow-routing enable
        set subnet 0.0.0.0 0.0.0.0
    next
end
config firewall addrgrp
    edit "Branch1_local"
        set allow-routing enable
        set member "Branch1_local_subnet_0"
    next
    edit "Branch1_remote"
        set allow-routing enable
        set member "Branch1_remote_subnet_0"
    next
end
```

**6.** Configure IPsec phase1-interface and phase2-interface configuration on Branch 1:

```
config vpn ipsec phase1-interface
    edit "Branch1"
        set interface "port2"
        set ike-version 2
        set peertype any
        set net-device disable
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set dhgrp 20 21
        set wizard-type static-fortigate
        set transport udp
        set remote-gw 203.0.113.2
        set psksecret <secret>
    next
end
config vpn ipsec phase2-interface
    edit "Branch1"
        set phase1name "Branch1"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm
chacha20poly1305
        set dhgrp 20 21
        set src-addr-type name
        set dst-addr-type name
        set src-name "Branch1_local"
        set dst-name "Branch1_remote"
    next
end
```

**7.** Configure the firewall policies on Branch 1:

<!-- page 3305 -->

```
config firewall policy
    edit 5
        set name "vpn_Branch1_local"
        set srcintf "port3"
        set dstintf "Branch1"
        set action accept
        set srcaddr "Branch1_local"
        set dstaddr "Branch1_remote"
        set schedule "always"
        set service "ALL"
    next
    edit 6
        set name "vpn_Branch1_remote"
        set srcintf "Branch1"
        set dstintf "port3"
        set action accept
        set srcaddr "Branch1_remote"
        set dstaddr "Branch1_local"
        set schedule "always"
        set service "ALL"
    next
end
```

**8.** Configure the static routes to route traffic to the tunnel and the gateway on Branch 1:

```
config router static
    edit 4
        set distance 1
        set device "Branch1"
        set dstaddr "Branch1_remote"
    next
    edit 5
        set distance 254
        set blackhole enable
        set dstaddr "Branch1_remote"
        set vrf 0
    next
    edit 6
        set gateway 203.0.113.254
        set distance 1
        set device "port2"
        set dstaddr "Branch1_remote_gateway"
    next
end
```

### Verifying the tunnel connectivity

After the branch’s tunnel has been created, it should come up automatically.

On the branch, go to the VPN monitor to see the tunnel status.

<!-- page 3306 -->

Optionally, view the VPN tunnel list on a branch with the `diagnose vpn tunnel list` command, or using the command palette (ctrl-p) > CLI diagnostics:

```
# diagnose vpn tunnel list
list all ipsec tunnel in vd 0
------------------------------------------------------
name=Branch1 ver=2 serial=2 203.0.113.3:0->203.0.113.2:0 nexthop=203.0.113.254 tun_id=203.0.113.2
tun_id6=::203.0.113.2 status=up dst_mtu=1500 weight=1
bound_if=4 real_if=4 lgwy=static/1 tun=intf mode=auto/1 encap=none/552 options[0228]=npu frag-rfc
run_state=0 role=primary accept_traffic=1 overlay_id=0
proxyid_num=1 child_num=0 refcnt=4 ilast=42951134 olast=42951134 ad=/0
stat: rxp=0 txp=0 rxb=0 txb=0
dpd: mode=on-demand on=1 status=ok idle=20000ms retry=3 count=0 seqno=0
natt: mode=none draft=0 interval=0 remote_port=0
fec: egress=0 ingress=0
proxyid=Branch1 proto=0 sa=1 ref=2 serial=1
  src: 0:172.16.7.0-172.16.7.255:0
  dst: 0:0.0.0.0-255.255.255.255:0
  SA:
       ref=3 options=30202 type=00 soft=0 mtu=1438 expire=41683/0B replaywin=2048
       seqno=1 esn=0 replaywin_lastseq=00000000 qat=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=42898/43200
  dec: spi=aaed4265 esp=aes key=16 cc41eec111559e7214a9f27ab1c50162
       ah=sha256 key=32 e34e02d1b4232973422389751f4b63e88d34f36e5e03cd5bec2075441d4f0f80
  enc: spi=42379cc8 esp=aes key=16 2dd731af6c93b11b28d9e13245231c23
       ah=sha256 key=32 872e556acb840a19e56ff2af3caf8a2af6303e5b72c1ca386d72d48fedda24db
  dec:pkts/bytes=0/0, enc:pkts/bytes=0/0
  npu_flag=00 npu_rgwy=0.0.0.0:0 npu_lgwy=0.0.0.0:0 npu_selid=0
  dec_npuid=0 enc_npuid=0 dec_engid=-1 enc_engid=-1 dec_saidx=-1 enc_saidx=-1
```

Optionally, view static routing table on a branch with the `get router info routing-table all` command, or from the command palette:

<!-- page 3307 -->

```
# get router info routing-table all
Routing table for VRF=0
S*
        0.0.0.0/0 [5/0] is directly connected, branch1
S*
        22.1.1.1/32 [1/0] via 15.1.1.1, wan1
```

### Geography-based tunneled internet browsing

A FortiGate VPN gateway can be configured to route egress traffic to the Internet through a specific interface (port2 or port3) based on the originating geolocation of the ingress client traffic (Canada or US). This can be achieved using FortiClient Secure Internet Access (SIA) configuration together with a policy route to route traffic to the proper egress interface.

<!-- page 3308 -->

Previously, using the supported configuration of Matching IPsec tunnel gateway based on address parameters, IPsec clients with public source IP addresses originating from a specific geolocation (country/region) were matched by specifying the source geography within the IPsec tunnel configuration itself, namely, in the Phase 1 configuration. This meant that for every geolocation to be matched, a new IPsec tunnel, consisting of Phase 1 and Phase 2 settings, needed to be configured.

FortiOS has added support for specifying source geography addresses in firewall policies and policy routes on a FortiGate configured for dial-up IPsec remote access. With this enhancement, a single IPsec tunnel can be used while matching client source IP addresses based on geolocation can be achieved by configuring source geography addresses in the firewall policies and policy routes.

### Example

In this example, the client PC1 behind FGTA with NAT enabled is located in Canada. FGTD is configured as the VPN Gateway with:

- Firewall source address (geo-CA) configured with CA country

- VPN IPsec tunnel

- Firewall policy with geo-CA selected as the source address

This example shows how a firewall policy and policy route involving a dialup IPsec tunnel can both be matched based on the source IP geolocation of incoming dialup clients. FortiOS internally keeps track of the original geolocation of incoming dialup traffic and integrates with firewall policies and with policy routing.

To configure FGTD:

<!-- page 3309 -->

**1.** On FGTD, configure a firewall address with a geolocation country/region:

```
config firewall address
    edit "geo-CA"
        set uuid 3c2d2398-9d91-51f0-4c8d-58f43ee65c8a
        set type geography
        set country "CA"
    next
end
```

**2.** Configure an IPsec VPN tunnel:

```
config vpn ipsec phase1-interface
    edit "Dialup"
        set type dynamic
        set interface "wan1"
        set ike-version 2
        set peertype any
        set net-device disable
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set dhgrp 20 21
        set wizard-type dialup-fortigate
        set transport auto
        set psksecret ENC *
    next
end
config vpn ipsec phase2-interface
    edit "Dialup"
        set phase1name "Dialup"
        set proposal aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305
        set dhgrp 20 21
    next
end
```

**3.** Configure a firewall policy and select `geo-CA` as the source address:

```
config firewall policy
    edit 1
        set name "vpn_Dialup_local"
        set uuid 9378cc0e-9d8e-51f0-4e0d-a90274db10fb
        set srcintf "port1"
        set dstintf "Dialup"
        set action accept
        set srcaddr "Dialup_local"
        set dstaddr "Dialup_remote"
        set schedule "always"
        set service "ALL"
        set comments "VPN: Dialup -- Created by VPN wizard"
    next
    edit 2
        set name "vpn_Dialup_remote"
        set uuid 937abc9e-9d8e-51f0-c288-04ad4bb6f72f
        set srcintf "Dialup"
        set dstintf "port1"
        set action accept
        set srcaddr "geo-CA"
        set dstaddr "192.168.5.0"
        set schedule "always"
        set service "ALL"
        set comments "VPN: Dialup -- Created by VPN wizard"
    next
end
```

<!-- page 3310 -->
**4.** Configure a policy route to ensure client traffic from Canada is routed out of port2:

```
config router policy
    edit 1
        set input-device "Dialup"
        set srcaddr "geo-CA"
        set dstaddr "all"
        set gateway 198.51.100.2
        set output-device "port2"
    next
end
```

**5.** Verify using the VPN IKE gateway list and the VPN tunnel list:

- VPN IKE gateway list:

```
# diagnose vpn ike gateway
list
vd: root/0
name: Dialup_0
version: 2
interface: port13 19
addr: 198.51.100.1:500 -> 192.0.2.1:500
tun_id: 192.0.2.1/::10.0.0.7
remote_location: 0.0.0.0
network-id: 0
transport: UDP
created: 263s ago
peer-id: 192.0.2.1
peer-id-auth: no
pending-queue: 0
PPK: no
IKE SA: created 1/1
                     established 1/1
                                      time 10/10/10 ms
IPsec SA: created 1/2
                       established 1/2
                                        time 0/0/0 ms
  id/spi: 5 7608e6dac7750e94/564ba227bdbd6dee
  direction: responder
  status: established 263-263s ago = 10ms
  proposal: aes128-sha256
  child: no
  SK_ei: 933120ad1055a39a-1c27f7ed4dfb258a
  SK_er: 32520d03666c4cbe-b79c65eff6b69c12
  SK_ai: 37da2c44ddb06cef-ab93d092d0c3ef7b-a182b40e35c98c60-2a6937a90a089707
  SK_ar: 4afc71586c84b9bd-e7e6a247bde21748-072dbdeb992b005c-c8466694bd177444
  PPK: no
  message-id sent/recv: 0/11
  QKD: no
  PQC-KEM (IKE): no
  PQC-KEM (all IPsec): no
  lifetime/rekey: 86400/85866
  DPD sent/recv: 00000000/00000000
  peer-id: 192.0.2.1
```

<!-- page 3311 -->
- VPN tunnel list:

```
  # diagnose vpn tunnel
  list
  list all ipsec tunnel in vd 0
  ------------------------------------------------------
  name=Dialup_0 ver=2 serial=7 198.51.100.1:0->192.0.2.1:0 nexthop=198.51.100.2 tun_
  id=192.0.2.1 tun_id6=::10.0.0.7 status=up dst_mtu=1500 weight=1 country=CA
  bound_if=19 real_if=19 lgwy=static/1 tun=intf mode=dial_inst/3 encap=none options
  [0x22a8]=npu rgwy-chg frag-rfc
                                 run_state=0 role=primary accept_traffic=1 overlay_id=0
  parent=Dialup index=0
  proxyid_num=1 child_num=0 refcnt=5 ilast=105 olast=106 ad=/0
  stat: rxp=159 txp=4 rxb=24588 txb=336
  dpd: mode=on-demand on=1 status=ok idle=20000ms retry=3 count=0 seqno=0
  natt: mode=none draft=0 interval=0 remote_port=0
  fec: egress=0
  ingress=0
  proxyid=Dialup proto=0 sa=1 ref=2 serial=2 add-route
   src: 0:192.168.5.0-192.168.5.255:0
   dst: 0:10.1.100.0-10.1.100.255:0
   SA:
        ref=6 options=6a6 type=00 soft=0 mtu=1438 expire=43075/0B replaywin=2048
        seqno=405 esn=0 replaywin_lastseq=00000013 qat=0 hash_search_len=1
   life: type=01 bytes=0/0 timeout=43186/43200
   dec: spi=9dc42e9e esp=aes key=16 e3c82f72ce497d27736b120cda74f23a
        ah=sha256 key=32 b9702181e33b8b4986b4d3b847bfe0307231ee423dc8651085dcfe58d88771c8
   enc: spi=c8e99d60 esp=aes key=16 c40474714b560d0855653089b4cea604
        ah=sha256 key=32 45bf85337226f86b9a7774657170b206db1df5b40a9eb31a3ec2bb79949c9b32
   dec:pkts/bytes=2/168, enc:pkts/bytes=4/624
   npu_flag=03 npu_rgwy=192.0.2.1:0 npu_lgwy=198.51.100.1:0npu_selid=8
   dec_npuid=1 enc_npuid=1 dec_engid=-1 enc_engid=-1 dec_saidx=11 enc_saidx=8
  ------------------------------------------------------
  name=Dialup ver=2 serial=1 198.51.100.1:0->0.0.0.0:0 nexthop=198.51.100.2 tun_id=10.0.0.1
  tun_id6=::10.0.0.1 status=up dst_mtu=0 weight=1
  bound_if=19 real_if=0 lgwy=static/1 tun=intf mode=dialup/2 encap=none options[0x228]=npu
  frag-rfc
           role=primary accept_traffic=1 overlay_id=0
  proxyid_num=0 child_num=1 refcnt=3 ilast=42952401 olast=42952401 ad=/0
  stat: rxp=734 txp=114 rxb=113640 txb=9576
  dpd: mode=on-demand on=0 status=ok idle=20000ms retry=3 count=0 seqno=0
natt: mode=none draft=0 interval=0 remote_port=0
fec: egress=0 ingress=0
```

<!-- page 3312 -->
### VPN over TCP with Fortinet proprietary encapsulation

In this example, IPsec VPN crosses over a carrier network which blocks UDP and ESP packets. NAT is also applied between the Spokes and the Hub. Therefore, using Fortinet’s proprietary encapsulation, IPsec VPN traffic is encapsulated in TCP on port 1443 to be transported over the carrier.

**To configure the IKE TCP port settings in the GUI:**

**1.** On each FortiGate, go to *VPN > VPN Tunnels > Settings*. **2.** Enable *Allow VPN negotiations over TCP* and change the *TCP port* to *1443*. **3.** Click *Apply*.

**To configure the IKE TCP port settings in the CLI:**

```
config system settings
    set ike-tcp-service enable
    set ike-tcp-port 1443
end
```

**To disable anti-replay in the global settings on the FGT_B (NAT) FortiGate:**

```
config system global
    set anti-replay disable
    set hostname "FGT-B"
end
```

<!-- page 3313 -->
See Verify the ESP packets sniffed on the NAT device for more details.

**To configure the FGT_D (hub) FortiGate in the GUI:**

**1.** Go to *VPN > VPN Wizard*. **2.** Set *Tunnel name* to *Hub*. **3.** Set *Select a template* to *Site to Site*. **4.** Click *Begin*. **5.** Configure the *VPN tunnel* settings:

| **Field** | **Value** |
|---|---|
| Authentication method | *Pre-shared key* For better security, use *Signature*. |
| Pre-shared key | Enter an appropriate key |
| IKE | *Version 2* |
| Transport | *Auto* |
| Use Fortinet encapsulation | *Enable* |

**6.** Click *Next*. **7.** Configure the *Remote site* settings:

| **Field** | **Value** |
|---|---|
| Remote site device type | *FortiGate* |
| Remote site device | *Behind NAT or dynamic* |
| Remote site subnets that can access VPN | *0.0.0.0/0* For better security, enter the remote subnets individually. |

**8.** Click *Next*. **9.** Configure the *Local site* settings:

| **Field** | **Value** |
|---|---|
| Outgoing interface that binds to tunnel | *WAN (port3)* |
| Create and add interface to zone | Disable |
| Local interface | *DMZ (port2)* |
| Local subnets that can access VPN | *10.88.0.0/24* |

**10.** Click *Next*.

<!-- page 3314 -->

**11.** Review the configuration and, if everything is correct, click *Submit*.

**To configure the FGT_A (spoke) FortiGate in the GUI:**

**1.** Go to *VPN > VPN Wizard*. **2.** Set *Tunnel name* to *Spoke*. **3.** Set *Select a template* to *Site to Site*. **4.** Click *Begin*. **5.** Configure the *VPN tunnel* settings:

| **Field** | **Value** |
|---|---|
| Authentication method | *Pre-shared key* For better security, use *Signature*. |
| Pre-shared key | Enter an appropriate key |
| IKE | *Version 2* |
| Transport | *Auto* |
| Use Fortinet encapsulation | *Enable* |

**6.** Click *Next*. **7.** Configure the *Remote site* settings:

| **Field** | **Value** |
|---|---|
| Remote site device type | *FortiGate* |
| Remote site device | *Accessible and static* |
| IP/FQDN | *203.0.113.249* |
| Route this device's internet traffic through the remote site | *Disable* |
| Remote site subnets that can access VPN | *0.0.0.0/0* For better security, enter the remote subnets individually. |

**8.** Click *Next*. **9.** Configure the *Local site* settings:

| **Field** | **Value** |
|---|---|
| Outgoing interface that binds to tunnel | *wan1* |
| Create and add interface to zone | Disable |
| Local interface | *port4* |
| Local subnets that can access VPN | *192.168.111.0/24* |

<!-- page 3315 -->

**10.** Click *Next*. **11.** Review the configuration and, if everything is correct, click *Submit*.

Configure the FGT_C (spoke) FortiGate similar to FGT_A.

**To configure the FGT_D (hub) FortiGate in the CLI:**

**1.** Configure the IPsec phase 1 settings:

```
config vpn ipsec phase1-interface
    edit "Hub"
        set type dynamic
        set interface "port3"
        set ike-version 2
        set peertype any
        set net-device disable
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set dhgrp 20 21
        set fortinet-esp enable
        set psksecret **********
    next
end
```

**2.** Configure the IPsec phase 2 settings:

```
config vpn ipsec phase2-interface
    edit "Hub"
        set proposal aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305
        set dhgrp 20 21
    next
end
```

**To configure the FGT_A (spoke) FortiGate in the CLI:**

**1.** Configure the IPsec phase 1 settings:

```
config vpn ipsec phase1-interface
    edit "spoke"
        set interface "wan1"
        set ike-version 2
        set peertype any
        set net-device disable
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set dhgrp 20 21
        set transport auto
        set fortinet-esp enable
        set remote-gw 203.0.113.249
        set psksecret **********
    next
end
```

<!-- page 3316 -->
**2.** Configure the IPsec phase 2 settings:

```
config vpn ipsec phase2-interface
    edit "spoke"
        set phase1name "spoke"
        set proposal aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305
        set dhgrp 20 21
    next
end
```

IKE and ESP will be encapsulated into TCP, and ESP packets encapsulated into a non-standard TCP header.

Configure the FGT_C (spoke) FortiGate similar to FGT_A.

**To verify the tunnel:**

**1.** On the Hub, go to *Dashboard > Network Monitor > VPN*.

The tunnel shows the remote member’s IP address (198.51.100.41), and the NAT’d IP (203.0.113.3) as the Remote Gateway. **2.** Verify the IPsec VPN tunnel state from the CLI or from the Command palette (CTRL+P) > CLI diagnostics:

```
# diagnose vpn ike gateway list
vd: root/0
name: Hub_1
version: 2
interface: port3 5
addr: 203.0.113.249:1443 -> 203.0.113.3:7782
tun_id: 10.0.0.7/::10.0.0.11
remote_location: 0.0.0.0
network-id: 0
transport: TCP
tcp-tx-1m-rate : 0 kbps
tcp-tx-5m-rate : 0 kbps
tcp-tx-drop
               : 0
tcp-rx-1m-rate : 0 kbps
tcp-rx-5m-rate : 0 kbps
tcp-rx-drop
               : 0
created: 485s ago
peer-id: 198.51.100.41
peer-id-auth: no
nat: peer
pending-queue: 0
PPK: no
IKE SA: created 1/1
                     established 1/1
                                      time 150/150/150 ms
IPsec SA: created 1/1
                       established 1/1
                                        time 0/0/0 ms
  id/spi: 2 089657727774ac21/4dde1b606f0602d6
  direction: responder
  status: established 485-485s ago = 150ms
  proposal: aes128-sha256
  child: no
  SK_ei: 25e18afd01da3dbf-74885d4e54ec223c
  SK_er: 35d8eb67940c92a8-32a7407626149f08
  SK_ai: 91cc3bf8b0c06216-5c32132ecac319c7-ff5d08f1bbbf5f1b-540cf4d98a403663
  SK_ar: 5a9c70e487a1709f-b5824d00ca25e6c0-9208ab6413c73258-72df047d0ee05736
  PPK: no
  message-id sent/recv: 0/2
  QKD: no
  PQC-KEM (IKE): no
  PQC-KEM (all IPsec): no
  lifetime/rekey: 86400/85644
  DPD sent/recv: 00000000/00000000
  peer-id: 198.51.100.41
```

<!-- page 3317 -->
**3.** Use the following command to see the tunnel information:

```
# diagnose vpn tunnel list
list all ipsec tunnel in vd 0
------------------------------------------------------
name=Hub ver=2 serial=e 203.0.113.249:0->0.0.0.0:0 nexthop= tun_id=10.0.0.6 tun_id6=::10.0.0.6
status=up dst_mtu=0 weight=1
bound_if=5 real_if=0 lgwy=static/1 tun=intf mode=dialup/2 encap=none options[0x20228]=npu
frag-rfc
          role=primary accept_traffic=1 overlay_id=0
proxyid_num=0 child_num=1 refcnt=3 ilast=44162444 olast=44162444 ad=/0
stat: rxp=25 txp=25 rxb=2100 txb=2100
dpd: mode=on-demand on=0 status=ok idle=20000ms retry=3 count=0 seqno=0
natt: mode=none draft=0 interval=0 remote_port=0
fec: egress=0 ingress=0
------------------------------------------------------
name=Hub_1 ver=2 serial=11 203.0.113.249:1443->203.0.113.3:7782 nexthop=0.0.0.0 tun_
id=10.0.0.7 tun_id6=::10.0.0.11 status=up dst_mtu=1500 weight=1 country=ZZ
bound_if=5 real_if=5 lgwy=static/1 tun=intf mode=dial_inst/3 encap=none options[0x223a8]=npu
rgwy-chg rport-chg frag-rfc
                             run_state=0 role=primary accept_traffic=1 overlay_id=0
parent=Hub index=1
proxyid_num=1 child_num=0 refcnt=6 ilast=650 olast=650 ad=/0
stat: rxp=10 txp=10 rxb=840 txb=840
dpd: mode=on-demand on=1 status=ok idle=20000ms retry=3 count=0 seqno=0
natt: mode=none draft=0 interval=0 remote_port=0
proxyid=Hub proto=0 sa=1 ref=2 serial=1 add-route
  src: 0:10.88.0.0-10.88.0.255:0
  dst: 0:192.168.111.0-192.168.111.255:0
  SA:
       ref=3 options=20682 type=00 soft=0 mtu=1406 expire=42469/0B replaywin=2048
       seqno=b esn=0 replaywin_lastseq=0000000b qat=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=43190/43200
  dec: spi=81de5114 esp=aes key=16 20a323f2850fc89bd274f5192893c178
       ah=sha256 key=32 3f8af0b8c4352a1d169651abed35190921929c81eacc68c09c0986ec30ec04f4
  enc: spi=ec013982 esp=aes key=16 e91b4810924fcf2d1b031abfd47d4b7f
       ah=sha256 key=32 5dca604e0171ec94ed2c997040a97fabf9eecf7dd91ad604e2e8e3d479316863
  dec:pkts/bytes=10/840, enc:pkts/bytes=10/840
  npu_flag=00 npu_rgwy=0.0.0.0:0 npu_lgwy=0.0.0.0:0 npu_selid=0
  dec_npuid=0 enc_npuid=0 dec_engid=-1 enc_engid=-1 dec_saidx=-1 enc_saidx=-1
```

<!-- page 3318 -->
**4.** Verify the ESP packets sniffed on the NAT device:

In the packet capture, when data traffic passes through the tunnel, ESP packets are encapsulated into TCP ACK packets with the same sequence number. This is why anti-replay must be disabled on the NAT FortiGate.

### GRE over IPsec

This is an example of GRE over an IPsec tunnel using a static route over GRE tunnel and `tunnel-mode` in the `phase2-interface` settings.

<!-- page 3319 -->

**To configure GRE over an IPsec tunnel:**

**1.** Enable subnet overlapping at both HQ1 and HQ2.

```
config system settings
    set allow-subnet-overlap enable
end
```

**2.** Configure the WAN interface and static route. **a.** HQ1.

```
config system interface
    edit "port1"
        set ip 172.16.200.1 255.255.255.0
    next
    edit "dmz"
        set ip 10.1.100.1 255.255.255.0
    next
end
config router static
    edit 1
        set gateway 172.16.200.3
        set device "port1"
    next
end
```

**b.** HQ2.

```
config system interface
    edit "port25"
        set ip 172.16.202.1 255.255.255.0
    next
    edit "port9"
        set ip 172.16.101.1 255.255.255.0
    next
end
config router static
    edit 1
        set gateway 172.16.202.2
        set device "port25"
    next
end
```

**3.** Configure IPsec phase1-interface and phase2-interface.

<!-- page 3320 -->

**a.** HQ1.

```
config vpn ipsec phase1-interface
    edit "greipsec"
        set interface "port1"
        set peertype any
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set remote-gw 172.16.202.1
        set psksecret sample
        next
end
config vpn ipsec phase2-interface
    edit "greipsec"
        set phase1name "greipsec"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm
aes256gcm chacha20poly1305
        set protocol 47
    next
end
```

**b.** HQ2.

```
config vpn ipsec phase1-interface
    edit "greipsec"
        set interface "port25"
        set peertype any
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set remote-gw 172.16.200.1
        set psksecret sample
        next
end
config vpn ipsec phase2-interface
    edit "greipsec"
        set phase1name "greipsec"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm
aes256gcm chacha20poly1305
        set protocol 47
    next
end
```

**4.** Configure IPsec tunnel interface IP address. **a.** HQ1.

```
config system interface
    edit "greipsec"
        set ip 10.10.10.1 255.255.255.255
        set remote-ip 10.10.10.2 255.255.255.255
    next
end
```

**b.** HQ2.

<!-- page 3321 -->

```
config system interface
    edit "greipsec"
        set ip 10.10.10.2 255.255.255.255
        set remote-ip 10.10.10.1 255.255.255.255
    next
end
```

**5.** Configure the GRE tunnel. **a.** HQ1.

```
config system gre-tunnel
    edit "gre_to_HQ2"
        set interface "greipsec"
        set remote-gw 10.10.10.2
        set local-gw 10.10.10.1
    next
end
```

**b.** HQ2.

```
config system gre-tunnel
    edit "gre_to_HQ1"
        set interface "greipsec"
        set remote-gw 10.10.10.1
        set local-gw 10.10.10.2
    next
end
```

**6.** Configure the firewall policy. **a.** HQ1.

```
config firewall policy
    edit 1
        set srcintf "dmz"
        set dstintf "gre_to_HQ2"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
    next
    edit 2
        set srcintf "gre_to_HQ2"
        set dstintf "dmz"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
    next
    edit 3
        set srcintf "greipsec"
        set dstintf "greipsec"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
    next
end
```

<!-- page 3322 -->
**b.** HQ2.

```
config firewall policy
    edit 1
        set srcintf "port9"
        set dstintf "gre_to_HQ1"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
    next
    edit 2
        set srcintf "gre_to_HQ1"
        set dstintf "port9"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
    next
    edit 3
        set srcintf "greipsec"
        set dstintf "greipsec"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
    next
end
```

**7.** Configure the static route. **a.** HQ1.

```
config router static
    edit 2
        set dst 172.16.101.0 255.255.255.0
        set device "gre_to_HQ2"
    next
end
```

**b.** HQ2.

<!-- page 3323 -->

```
config router static
    edit 2
        set dst 10.1.100.0 255.255.255.0
        set device "gre_to_HQ1"
    next
end
```

**To view the VPN tunnel list on HQ1:**

```
diagnose vpn tunnel list
list all ipsec tunnel in vd 0
----
name=greipsec ver=1 serial=1 172.16.200.1:0->172.16.202.1:0 tun_id=172.16.202.1
bound_if=5 lgwy=static/1 tun=intf/0 mode=auto/1 encap=none/16 options[0010]=create_dev
proxyid_num=1 child_num=0 refcnt=12 ilast=19 olast=861 ad=/0
stat: rxp=347 txp=476 rxb=58296 txb=51408
dpd: mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=8
natt: mode=none draft=0 interval=0 remote_port=0
proxyid=greipsec proto=47 sa=1 ref=2 serial=2
  src: 47:0.0.0.0/0.0.0.0:0
  dst: 47:0.0.0.0/0.0.0.0:0
  SA:
       ref=3 options=10226 type=00 soft=0 mtu=1438 expire=41689/0B replaywin=2048
       seqno=15c esn=0 replaywin_lastseq=0000015c itn=0
  life: type=01 bytes=0/0 timeout=42898/43200
  dec: spi=9897bd09 esp=aes key=16 5a60e67bf68379309715bd83931680bf
       ah=sha1 key=20 ff35a329056d0d506c0bfc17ef269978a4a57dd3
  enc: spi=e362f336 esp=aes key=16 5574acd8587c5751a88950e1bf8fbf57
       ah=sha1 key=20 d57ec76ac3c543ac89b2e4d0545518aa2d06669b
  dec:pkts/bytes=347/37476, enc:pkts/bytes=347/58296
```

**To view the static routing table on HQ1:**

```
get router info routing-table static
Routing table for VRF=0
S*
        0.0.0.0/0 [10/0] via 172.16.200.3, port1
S
        172.16.101.0/24 [10/0] is directly connected, gre_to_HQ2
```

<!-- page 3324 -->
### Policy-based IPsec tunnel

This is an example of policy-based IPsec tunnel using site-to-site VPN between branch and HQ. HQ is the IPsec concentrator.

### Sample topology

### Sample configuration

To configure a policy-based IPsec tunnel using the GUI:

- Configure the IPsec VPN at HQ.

- Configure the IPsec concentrator at HQ.

- Configure the firewall policy at HQ.

- Configure IPsec VPN at branch 1.

- Configure the firewall policy at branch 1.

- Configure IPsec VPN at branch 2.

- Configure the firewall policy at branch 2.

**To configure the IPsec VPN at HQ:**

**1.** Go to *VPN > IPsec Wizard* to set up branch 1. **a.** Enter a VPN *Name*. In this example, *to_branch1*. **b.** For *Template Type*, click *Custom*. Click *Next*. **c.** Uncheck *Enable IPsec Interface Mode*. **d.** For *Remote Gateway*, select *Static IP Address*. **e.** Enter IP address, in this example, *15.1.1.2*. **f.** For *Interface*, select *port9*.

<!-- page 3325 -->

**g.** In the *Authentication* section, for *Method*, select *Pre-shared Key* and enter the *Pre-shared Key*. **h.** Click *OK*. **2.** Go to *VPN > IPsec Wizard* to set up branch 2. **a.** Enter a VPN *Name*. In this example, *to_branch2*. **b.** For *Template Type*, click *Custom*. Click *Next*. **c.** Uncheck *Enable IPsec Interface Mode*. **d.** For *Remote Gateway*, select *Static IP Address*. **e.** Enter IP address, in this example, *13.1.1.2*. **f.** For *Interface*, select *port9*. **g.** In the *Authentication* section, for *Method*, select *Pre-shared Key* and enter the *Pre-shared Key*. **h.** Click *OK*.

**To configure the IPsec concentrator at HQ:**

**1.** Go to *VPN > IPsec Concentrator* and click *Create New*. **2.** Enter a name. In this example, *branch*. **3.** Add the *Membersto_branch1* and *to_branch2*. **4.** Click *OK*.

**To configure the firewall policy at HQ:**

**1.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **2.** Enter a policy *Name*. **3.** For *Incoming Interface*, select *port10*. **4.** For *Outgoing Interface*, select *port9*. **5.** Select the *Source*, *Destination*, *Schedule*, *Service*, and set *Action* to *IPsec*. **6.** Select the *VPN Tunnel*, in this example, *Branch1/Branch2*. **7.** In this example, enable *Allow traffic to be initiated from the remote site*. **8.** Click *OK*.

**To configure IPsec VPN at branch 1:**

**1.** Go to *VPN > IPsec Wizard* to set up branch 1. **2.** Enter a VPN name. In this example, *to_HQ*. **3.** For *Template Type*, click *Custom*. Click *Next*. **4.** Uncheck *Enable IPsec Interface Mode*. **5.** For *Remote Gateway*, select *Static IP Address*. **6.** Enter IP address, in this example, *22.1.1.1*. **7.** For *Interface*, select *wan1*. **8.** In the *Authentication* section, for *Method*, select *Pre-shared Key* and enter the *Pre-shared Key*. **9.** Click *OK*.

<!-- page 3326 -->

**To configure the firewall policy at branch 1:**

**1.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **2.** Enter a policy *Name*. **3.** Choose the *Incoming Interface*, in this example, *internal*. **4.** Choose the *Outgoing Interface*, in this example, *wan1*. **5.** Select the *Source*, *Destination*, *Schedule*, *Service*, and set *Action* to *IPsec*. **6.** Select the *VPN Tunnel*, in this example, *Branch1/Branch2*. **7.** In this example, enable *Allow traffic to be initiated from the remote site*. **8.** Click *OK*.

**To configure IPsec VPN at branch 2:**

**1.** Go to *VPN > IPsec Wizard* to set up branch 1. **2.** Enter a VPN name. In this example, *to_HQ*. **3.** For *Template Type*, click *Custom*. Click *Next*. **4.** Uncheck *Enable IPsec Interface Mode*. **5.** For *Remote Gateway*, select *Static IP Address*. **6.** Enter IP address, in this example, *22.1.1.1*. **7.** For *Interface*, select *wan1*. **8.** In the *Authentication* section, for *Method*, select *Pre-shared Key* and enter the *Pre-shared Key*. **9.** Click *OK*.

**To configure the firewall policy at branch 2:**

**1.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **2.** Enter a policy *Name*. **3.** Choose the *Incoming Interface*, in this example, *internal*. **4.** Choose the *Outgoing Interface*, in this example, *wan1*. **5.** Select the *Source*, *Destination*, *Schedule*, *Service*, and set *Action* to *IPsec*. **6.** Select the *VPN Tunnel*, in this example, *to_HQ*. **7.** In this example, enable *Allow traffic to be initiated from the remote site*. **8.** Click *OK*.

**To configure a policy-based IPsec tunnel using the CLI:**

**1.** Configure the HQ WAN interface and static route.

```
config system interface
    edit "port9"
        set alias "WAN"
        set ip 22.1.1.1 255.255.255.0
    next
    edit "port10"
        set alias "Internal"
        set ip 172.16.101.1 255.255.255.0
    next
end
config router static
    edit 1
        set gateway 22.1.1.2
        set device "port9"
    next
end
```

<!-- page 3327 -->
**2.** Configure the HQ IPsec phase1 and phase2.

```
config vpn ipsec phase1
    edit "to_branch1"
        set interface "port9"
        set peertype any
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set remote-gw 15.1.1.2
        set psksecret sample
        next
    edit "to_branch2"
        set interface "port9"
        set peertype any
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set remote-gw 13.1.1.2
        set psksecret sample
        next
end
config vpn ipsec phase2
    edit "to_branch1"
        set phase1name "to_branch1"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm
chacha20poly1305
    next
    edit "to_branch2"
        set phase1name "to_branch2"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm
chacha20poly1305
    next
end
```

**3.** Configure the firewall policy at HQ.

```
config firewall policy
    edit 1
        set srcintf "port10"
        set dstintf "port9"
        set srcaddr "all"
        set dstaddr "10.1.100.0"
        set action ipsec
        set schedule "always"
        set service "ALL"
        set inbound enable
        set vpntunnel "to_branch1"
    next
    edit 2
        set srcintf "port10"
        set dstintf "port9"
        set srcaddr "all"
        set dstaddr "192.168.4.0"
        set action ipsec
        set schedule "always"
        set service "ALL"
        set inbound enable
        set vpntunnel "to_branch2"
    next
end
```

<!-- page 3328 -->
**4.** Configure the IPsec concentrator at HQ.

```
config vpn ipsec concentrator
    edit 1
        set name "branch"
        set member "to_branch1" "to_branch2"
    next
end
```

**5.** Configure the branch WAN interface and static route. **a.** For branch 1.

```
config system interface
    edit "wan1"
        set alias "primary_WAN"
        set ip 15.1.1.2 255.255.255.0
    next
    edit "internal"
        set ip 10.1.100.1 255.255.255.0
    next
end
config router static
    edit 1
        set gateway 15.1.1.1
        set device "wan1"
    next
end
```

**b.** For branch 2.

```
config system interface
    edit "wan1"
        set alias "primary_WAN"
        set ip 13.1.1.2 255.255.255.0
    next
    edit "internal"
        set ip 192.168.4.1 255.255.255.0
    next
end
config router static
    edit 1
        set gateway 13.1.1.1
        set device "wan1"
    next
end
```

<!-- page 3329 -->
**6.** Configure the branch IPsec phase1 and phase2. **a.** For branch 1.

```
config vpn ipsec phase1
    edit "to_HQ"
        set interface "wan1"
        set peertype any
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set remote-gw 22.1.1.1
        set psksecret sample
        next
end
config vpn ipsec phase2
    edit "to_HQ"
        set phase1name "to_HQ"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm
aes256gcm chacha20poly1305
    next
end
```

**b.** For branch 2.

```
config vpn ipsec phase1
    edit "to_HQ"
        set interface "wan1"
        set peertype any
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set remote-gw 22.1.1.1
        set psksecret sample
        next
end
config vpn ipsec phase2
    edit "to_HQ"
        set phase1name "to_HQ"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm
aes256gcm chacha20poly1305
    next
end
```

**7.** Configure the branch firewall policy.

<!-- page 3330 -->

**a.** For branch 1.

```
config firewall policy
    edit 1
        set srcintf "internal"
        set dstintf "wan1"
        set srcaddr "10.1.100.0"
        set dstaddr "all"
        set action ipsec
        set schedule "always"
        set service "ALL"
        set inbound enable
        set vpntunnel "to_HQ"
    next
end
```

**b.** For branch 2.

```
config firewall policy
    edit 1
        set srcintf "internal"
        set dstintf "wan1"
        set srcaddr "192.168.4.0"
        set dstaddr "all"
        set action ipsec
        set schedule "always"
        set service "ALL"
        set inbound enable
        set vpntunnel "to_HQ"
    next
end
```

**To view the IPsec VPN tunnel list at HQ:**

```
# diagnose vpn tunnel list
list all ipsec tunnel in vd 0
----
name=to_branch1 ver=1 serial=4 22.1.1.1:0->15.1.1.2:0 tun_id=15.1.1.2
bound_if=42 lgwy=static/1 tun=tunnel/1 mode=auto/1 encap=none/8 options[0008]=npu
proxyid_num=1 child_num=0 refcnt=8 ilast=0 olast=0 ad=/0
stat: rxp=305409 txp=41985 rxb=47218630 txb=2130108
dpd: mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=0
natt: mode=none draft=0 interval=0 remote_port=0
proxyid=to_branch1 proto=0 sa=1 ref=3 serial=1
  src: 0:0.0.0.0/0.0.0.0:0
  dst: 0:0.0.0.0/0.0.0.0:0
  SA:
       ref=6 options=10226 type=00 soft=0 mtu=1438 expire=42604/0B replaywin=2048
       seqno=1 esn=0 replaywin_lastseq=00000680 itn=0
  life: type=01 bytes=0/0 timeout=42932/43200
  dec: spi=ca646442 esp=aes key=16 58c91d4463968dddccc4fd97de90a4b8
       ah=sha1 key=20 c9176fe2fbc82ef7e726be9ad4af83eb1b55580a
  enc: spi=747c10c4 esp=aes key=16 7cf0f75b784f697bc7f6d8b4bb8a83c1
       ah=sha1 key=20 cdddc376a86f5ca0149346604a59af07a33b11c5
  dec:pkts/bytes=1664/16310, enc:pkts/bytes=0/16354
  npu_flag=03 npu_rgwy=15.1.1.2 npu_lgwy=22.1.1.1 npu_selid=3 dec_npuid=2 enc_npuid=2
----
name=to_branch2 ver=1 serial=5 22.1.1.1:0->13.1.1.2:0 tun_id=13.1.1.2
bound_if=42 lgwy=static/1 tun=tunnel/1 mode=auto/1 encap=none/8 options[0008]=npu
proxyid_num=1 child_num=0 refcnt=7 ilast=2 olast=43228 ad=/0
stat: rxp=0 txp=0 rxb=0 txb=0
dpd: mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=0
natt: mode=none draft=0 interval=0 remote_port=0
proxyid=to_branch2 proto=0 sa=1 ref=2 serial=1
  src: 0:0.0.0.0/0.0.0.0:0
  dst: 0:0.0.0.0/0.0.0.0:0
  SA:
       ref=3 options=10226 type=00 soft=0 mtu=1280 expire=40489/0B replaywin=2048
       seqno=1 esn=0 replaywin_lastseq=00000000 itn=0
  life: type=01 bytes=0/0 timeout=42931/43200
  dec: spi=ca646441 esp=aes key=16 57ab680d29d4aad4e373579fb50e9909
       ah=sha1 key=20 12a2bc703d2615d917ff544eaff75a6d2c17f1fe
  enc: spi=f9cffb61 esp=aes key=16 3d64da9feb893874e007babce0229259
       ah=sha1 key=20 f92a3ad5e56cb8e89c47af4dac10bf4b4bebff16
  dec:pkts/bytes=0/0, enc:pkts/bytes=0/0
  npu_flag=00 npu_rgwy=13.1.1.2 npu_lgwy=22.1.1.1 npu_selid=4 dec_npuid=0 enc_npuid=0
```

<!-- page 3331 -->
**To view the IPsec VPN concentrator at HQ:**

```
# diagnose vpn concentrator list
list all ipsec concentrator in vd 0
name=branch
                         ref=3
                                        tuns=2 flags=0
```

### SM3/SM4 cryptographic algorithms for IKEv1/ IKEv2

The ShangMi SM4 encryption algorithm and SM3 hash algorithm are supported proposals for IKEv1 and IKEv2 site-to-site VPN configurations. The SM4-SM3 pair can be selected for Phase1 IKE proposal and Phase2 ESP tunnel proposal.

These encryption algorithms are often used in regulatory requirements in China. They are incorporated into ISO/IEC standards and recognized by IETF in the Internet-Draft for Using ShangMi in the Internet Key Exchange Protocol Version 2 (IKEv2).

**For IKEv2:**

FortiGate supports the following transform types and names for IKEv2:

| **Transform Type** | **Type** | **Name** |
|---|---|---|
| 1 | Encryption Algorithm Transform | ENCR_SM4_CBC |
| **Transform Type** | **Type** | **Name** |
| 2 | Pseudorandom Function Transform | PRF_HMAC_SM3 |
| 3 | Integrity Algorithm Transform | AUTH_HMAC_SM3 |

<!-- page 3332 -->

In IKEv2, when SM4-SM3 proposal is chosen:

- HMAC-SM3 is used as the PRF and integrity algorithm.

- SM4-CBC is used for IKE encryption.

- 128-bit IV length defined by SM4-CBC block size.

- For IPsec:

- SM4-CBC is used for payload encryption. IV length: 128 bits.

- HMAC-SM3 is used for ESP integrity. ICV uses the full 256-bit hash output without truncation.

**For IKEv1:**

Similarly, IKEv1 uses the following transform identifiers:

- OAKLEY_ATTR_ENC_ALG_SM4

- OAKLEY_ATTR_HASH_ALG_SM3

- IPSECDOI_ESP_SM4_CBC

- IPSECDOI_ATTR_AUTH_HMAC_SM3_256

**Supported FortiGate models:**

- 200G series

- 400F

- 600F

- 900G All high-end F-series from 1000F and above

- 

- 7000F

- FG-VM64

### Limitations

- Any tunnels using SM4-SM3 proposal do not support hardware acceleration.

- It is only available to physical or FortiGate-VMs using x86_64 processors.

- FGT using 3.2 Linux kernel are not supported

### Example

SM4-SM3 is used in the IKE proposal in IKEv2 to meet regulatory requirement for a site-to-site VPN.

<!-- page 3333 -->

**To configure in the GUI:**

Exact steps are not provided in detail. See CLI configuration for exact configurations.

**1.** On FGT-A, go to *VPN > VPN Tunnels* and create a new tunnel. **2.** Set *Remote gateway* to *Static IP address*, and configure the *Network* and *Authentication* settings as needed. **3.** For Phase 1 proposal: **a.** Remove all default proposals. **b.** Select *SM4* for the *Encryption* algorithm. SM3 will be selected automatically for the *authentication* algorithm.

<!-- page 3334 -->

**4.** For Phase 2, create a new selector: **a.** Under *Advanced*, remove all default proposals. **b.** Select *SM4* for the *Encryption* algorithm. SM3 will be selected automatically for the *authentication* algorithm. **c.** Click *OK*.

**5.** Click *OK*. **6.** Similarly configure SM4-SM3 proposals in the VPN configurations on your remote FortiGate FGT-D.

**To configure in the CLI:**

```
  config system settings
     set ike-proposal-visibility all
  end
  config vpn ipsec phase1-interface
     edit "HUB"
         set type dynamic
         set interface "port13"
         set ike-version 2
         set peertype any
         set net-device disable
         set proposal sm4-sm3
         set dhgrp 20 21
         set psksecret <password>
    next
end
  config vpn ipsec phase2-interface
     edit "HUB"
         set phase1name "HUB"
         set proposal sm4-sm3
         set dhgrp 20 21
     next
  end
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

<!-- page 3335 -->
This policy is for example purposes only. Do not configure an any-to-any allow policy in production.

**Verification**

Use the following CLI commands to view the real-time debugs when establishing the VPN tunnel. Note the proposals that were offered and matched in the three transform types (ENCRYPTION, INTEGRITY, PRF) for IKE (P1) and for ESP (P2).

```
# diagnose debug application ike -1
# diagnose debug enable
ike V=root:0:toHUB:376: incoming proposal:
ike V=root:0:toHUB:376: proposal id = 1:
ike V=root:0:toHUB:376:
                          protocol = IKEv2:
ike V=root:0:toHUB:376:
                             encapsulation = IKEv2/none
ike V=root:0:toHUB:376:
                                type=ENCR, val=SM4_CBC (key_len = 128)
ike V=root:0:toHUB:376:
                                type=INTEGR, val=AUTH_HMAC_SM3
ike V=root:0:toHUB:376:
                                type=PRF, val=PRF_HMAC_SM3
ike V=root:0:toHUB:376:
                                type=DH_GROUP, val=ECP384.
ike V=root:0:toHUB:376: matched proposal id 1
ike V=root:0:toHUB:376: proposal id = 1:
ike V=root:0:toHUB:376:
                          protocol = IKEv2:
ike V=root:0:toHUB:376:
                             encapsulation = IKEv2/none
ike V=root:0:toHUB:376:
                                type=ENCR, val=SM4_CBC (key_len = 128)
ike V=root:0:toHUB:376:
                                type=INTEGR, val=AUTH_HMAC_SM3
ike V=root:0:toHUB:376:
                                type=PRF, val=PRF_HMAC_SM3
ike V=root:0:toHUB:376:
                                type=DH_GROUP, val=ECP384.
...
ike V=root:0:toHUB:376:toHUB:495: incoming child SA proposal:
ike V=root:0:toHUB:376:toHUB:495: proposal id = 1:
ike V=root:0:toHUB:376:toHUB:495:
                                    protocol = ESP:
ike V=root:0:toHUB:376:toHUB:495:
                                       encapsulation = TUNNEL
ike V=root:0:toHUB:376:toHUB:495:
                                          type=ENCR, val=SM4_CBC (key_len = 128)
ike V=root:0:toHUB:376:toHUB:495:
                                          type=INTEGR, val=SM3
ike V=root:0:toHUB:376:toHUB:495:
                                          type=ESN, val=NO
ike V=root:0:toHUB:376:toHUB:495:
                                          PFS is disabled
ike V=root:0:toHUB:376:toHUB:495: matched proposal id 1
ike V=root:0:toHUB:376:toHUB:495: proposal id = 1:
ike V=root:0:toHUB:376:toHUB:495:
                                    protocol = ESP:
ike V=root:0:toHUB:376:toHUB:495:
                                       encapsulation = TUNNEL
ike V=root:0:toHUB:376:toHUB:495:
                                          type=ENCR, val=SM4_CBC (key_len = 128)
ike V=root:0:toHUB:376:toHUB:495:
                                          type=INTEGR, val=SM3
ike V=root:0:toHUB:376:toHUB:495:
                                          type=ESN, val=NO
ike V=root:0:toHUB:376:toHUB:495:
                                          PFS is disabled
...
ike V=root:0:toHUB:376:toHUB:495: sending SNMP tunnel UP trap
ike V=root:0:toHUB: static tunnel up event 0.0.0.0 (dev=53)
ike V=root:0:toHUB: static tunnel up event :: (dev=53)
```

<!-- page 3336 -->
Use the following CLI commands to verify the tunnel is established with the SM4-SM3 proposal:

```
# diagnose vpn ike gateway list name <tunnel>
vd: root/0
name: toHUB
version: 2
interface: port9 15
addr: 11.101.1.1:500 -> 173.1.1.1:500
tun_id: 173.1.1.1/::173.1.1.1
remote_location: 0.0.0.0
network-id: 0
transport: UDP
created: 146s ago
peer-id: 173.1.1.1
peer-id-auth: no
pending-queue: 0
PPK: no
IKE SA: created 1/1
                     established 1/1
                                      time 10/10/10 ms
IPsec SA: created 1/1
                       established 1/1
                                        time 10/10/10 ms
  id/spi: 375 b276017ea711477c/e963d7bfba066129
  direction: initiator
  status: established 146-146s ago = 10ms
  proposal: sm4_128-sm3
  child: no
  SK_ei: 152ebe7d097da0e6-459a04571cc85cc0
  SK_er: 8613e0506e88b1df-2129cd5e00349db8
  SK_ai: d3a2a1a84a6581c1-1a97633532fa0d51-829a21602f0276f7-b8e79b2a888e2204
  SK_ar: fa08e32590ed6d7c-f27a4e6dc8159c12-be0f8cf0b1b56483-a955315d5caf2fa2
  PPK: no
  message-id sent/recv: 9/1
  QKD: no
  PQC-KEM (IKE): no
  PQC-KEM (all IPsec): no
  lifetime/rekey: 86400/85953
  DPD sent/recv: 00000033/00000033
  peer-id: 173.1.1.1
```

<!-- page 3337 -->
Similarly, use the following CLI commands to show the encryption and authentication algorithms used in the IPsec SAs.

```
# diagnose vpn tunnel list name <tunnel>
list all ipsec tunnel in vd 0
------------------------------------------------------
name=toHUB ver=2 serial=3 11.101.1.1:0->173.1.1.1:0 nexthop=11.101.1.2 tun_id=173.1.1.1 tun_
id6=::173.1.1.1 status=up dst_mtu=1500 weight=1 country=US
bound_if=15 real_if=15 lgwy=static/1 tun=intf mode=auto/1 encap=none options[0x228]=npu frag-rfc
run_state=0 role=primary accept_traffic=1 overlay_id=0
proxyid_num=1 child_num=0 refcnt=4 ilast=15 olast=0 ad=/0
stat: rxp=0 txp=146 rxb=0 txb=12264
dpd: mode=on-demand on=1 status=ok idle=20000ms retry=3 count=0 seqno=51
natt: mode=none draft=0 interval=0 remote_port=0
fec: egress=0 ingress=0
proxyid=toHUB proto=0 sa=1 ref=3 serial=4
  src: 0:0.0.0.0-255.255.255.255:0
  dst: 0:0.0.0.0-255.255.255.255:0
  SA:
       ref=3 options=10226 type=00 soft=0 mtu=1422 expire=42749/0B replaywin=2048
       seqno=93 esn=0 replaywin_lastseq=00000000 qat=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=42900/43200
  dec: spi=c7c6a1b5 esp=sm4 key=16 869f98b2bd18bdfd7211c0db9488e850
       ah=sm3 key=32 bfaff448ea0b23bca803420429d871a8d349ff12089bf277f89258d2567b3f3d
  enc: spi=d5e84636 esp=sm4 key=16 83ac4c93abfb1b57e6d06d3e4da595bf
       ah=sm3 key=32 832da674f1beb4fd9a8a01c3a992a55cff12792fb72e7bd38f0d21ca17cc586a
  dec:pkts/bytes=0/0, enc:pkts/bytes=146/12264
  npu_flag=20 npu_rgwy=0.0.0.0:0 npu_lgwy=0.0.0.0:0 npu_selid=6
  dec_npuid=0 enc_npuid=0 dec_engid=-1 enc_engid=-1 dec_saidx=-1 enc_saidx=-1
```

### Securely exchange serial numbers between FortiGates connected with IPsec VPN

Serial numbers can be securely exchanged between FortiGates connected with IPsec VPN. This feature is supported in IKEv2, IKEv1 main mode, and IKEv1 aggressive mode. The exchange is only performed with participating FortiGates that have enabled the `exchange-fgt-device-id` setting under `config vpn ipsec` `phase1-interface`.

<!-- page 3338 -->

### Example

In this example, FortiGates A and B are in an HA cluster, so the serial numbers will not exchange after failover. The cluster is connected to FortiGate D through IPsec VPN.

**To securely exchange serial numbers between the FortiGates:**

**1.** Configure the IPsec settings on FortiGate A. **a.** Configure the phase 1 interface settings:

```
config vpn ipsec phase1-interface
    edit "to_FGTD"
        set interface "port1"
        set peertype any
        set net-device disable
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set exchange-fgt-device-id enable
        set remote-gw 172.16.200.4
        set psksecret **********
    next
end
```

**b.** Configure the phase 2 interface settings:

```
config vpn ipsec phase2-interface
    edit "to_FGTD"
        set phase1name "to_FGTD"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm
aes256gcm chacha20poly1305
        set src-addr-type name
        set dst-addr-type name
        set src-name "to_FGTD_local"
        set dst-name "to_FGTD_remote"
    next
end
```

**2.** Configure the IPsec settings on FortiGate D. **a.** Configure the phase 1 interface settings:

```
config vpn ipsec phase1-interface
    edit "to_FGTA"
        set interface "port2"
        set peertype any
        set net-device disable
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set exchange-fgt-device-id enable
        set remote-gw 172.16.200.1
        set psksecret **********
    next
end
```

<!-- page 3339 -->
**b.** Configure the phase 2 interface settings:

```
config vpn ipsec phase2-interface
    edit "to_FGTA"
        set phase1name "to_FGTA"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm
aes256gcm chacha20poly1305
        set src-addr-type name
        set dst-addr-type name
        set src-name "to_FGTA_local"
        set dst-name "to_FGTA_remote"
    next
end
```

**3.** Verify the peer serial numbers. **a.** On FortiGate A:

```
# diagnose vpn ike gateway list
vd: root/0
name: to_FGTD
version: 1
interface: port1 19
addr: 172.16.200.1:500 -> 172.16.200.4:500
tun_id: 172.16.200.4/::172.16.200.4
remote_location: 0.0.0.0
network-id: 0
created: 783s ago
peer-id: 172.16.200.4
peer-id-auth: no
peer-SN: FG181FTK19900083
IKE SA: created 1/1
                     established 1/1
                                      time 0/0/0 ms
IPsec SA: created 1/1
                       established 1/1
                                        time 0/0/0 ms
  id/spi: 2 a8b2df203ef134e8/955fafbd10a04fa0
  direction: initiator
  status: established 783-783s ago = 0ms
  proposal: aes128-sha256
  key: 644db099e1178d1f-119fee3141f1e2a6
  lifetime/rekey: 86400/85316
  DPD sent/recv: 00000000/00000000
  peer-id: 172.16.200.4
```

**b.** On FortiGate D:

<!-- page 3340 -->

```
# diagnose vpn ike gateway list
vd: root/0
name: to_FGTA
version: 1
interface: port2 10
addr: 172.16.200.4:500 -> 172.16.200.1:500
tun_id: 172.16.200.1/::172.16.200.1
remote_location: 0.0.0.0
network-id: 0
created: 723s ago
peer-id: 172.16.200.1
peer-id-auth: no
peer-SN: FG200E4Q17904575
IKE SA: created 1/1
                     established 1/1
                                      time 10/10/10 ms
IPsec SA: created 0/0
  id/spi: 7 a8b2df203ef134e8/955fafbd10a04fa0
  direction: responder
  status: established 723-723s ago = 10ms
  proposal: aes128-sha256
  key: 644db099e1178d1f-119fee3141f1e2a6
  lifetime/rekey: 86400/85406
  DPD sent/recv: 00000000/00000000
  peer-id: 172.16.200.1
```

**4.** After an HA failover, verify that the peer serial numbers have not changed. **a.** On FortiGate B:

```
# diagnose vpn ike gateway
                            list
vd: root/0
name: to_FGTD
version: 2
interface: port1 19
addr: 172.16.200.1:500 -> 172.16.200.4:500
tun_id: 172.16.200.4/::172.16.200.4
remote_location: 0.0.0.0
network-id: 0
created: 104s ago
peer-id: 172.16.200.4
peer-id-auth: no
peer-SN: FG181FTK19900083
PPK: no
IKE SA: created 1/2
                     established 1/2
                                      time 0/0/0 ms
IPsec SA: created 1/2
                       established 1/2
                                        time 0/0/0 ms
  id/spi: 8 3aab6778ea613bcd/e28dd0a1251a2eb1
  direction: responder
  status: established 101-101s ago = 0ms
  proposal: aes128-sha256
  child: no
  SK_ei: c05f59ac726e4c3c-0d273aa8bf5dde35
  SK_er: 5be947724fbbd85b-d1e090a757823e6a
  SK_ai: 11f85a5c896a897f-2d7a551a91d5c1e2-63394ec02414ddb2-33598a09e77c8207
  SK_ar: 4291445e00062982-f7c5a848c9ada403-6ce7e4394e3a4fd5-bf2dc03492576cfc
  PPK: no
  message-id sent/recv: 12/3
  lifetime/rekey: 86400/86028
  DPD sent/recv: 00000000/00000000
  peer-id: 172.16.200.4
```

<!-- page 3341 -->
**b.** On FortiGate D:

```
# diagnose vpn ike gateway list
vd: root/0
name: to_FGTA
version: 2
interface: port2 10
addr: 172.16.200.4:500 -> 172.16.200.1:500
tun_id: 172.16.200.1/::172.16.200.1
remote_location: 0.0.0.0
network-id: 0
created: 132s ago
peer-id: 172.16.200.1
peer-id-auth: no
peer-SN: FG200E4Q17904575
PPK: no
IKE SA: created 1/2
                     established 1/2
                                      time 0/10500/21000 ms
IPsec SA: created 1/2
                       established 1/2
                                        time 0/10500/21000 ms
  id/spi: 9 3aab6778ea613bcd/e28dd0a1251a2eb1
  direction: initiator
  status: established 132-111s ago = 21000ms
  proposal: aes128-sha256
  child: no
  SK_ei: c05f59ac726e4c3c-0d273aa8bf5dde35
  SK_er: 5be947724fbbd85b-d1e090a757823e6a
  SK_ai: 11f85a5c896a897f-2d7a551a91d5c1e2-63394ec02414ddb2-33598a09e77c8207
  SK_ar: 4291445e00062982-f7c5a848c9ada403-6ce7e4394e3a4fd5-bf2dc03492576cfc
  PPK: no
  message-id sent/recv: 3/12
  lifetime/rekey: 86400/85988
  DPD sent/recv: 00000000/00000000
  peer-id: 172.16.200.1
```

**To retrieve the peer serial number in FortiManager:**

**1.** Add and authorize FortiGate A (see Adding online devices using Discover mode for more details). **2.** Go to *Device Manager > Device & Groups* and select the FortiGate A. **3.** Add the *IPsec VPN* widget (see Customizing the dashboard for more details). **4.** Open the developer tools in your browser and select the *Network* tab. **5.** Refresh the *IPsec VPN* widget.

<!-- page 3342 -->

**6.** In the *Network* tab, there should be a JSON POST request that FortiManager will proxy request to the FortiGate for the IPsec API. The response should contain the peer serial number.

## FortiGate-to-third-party

This section contains the following topics about FortiGate-to-third-party VPN configurations:

- IKEv2 IPsec site-to-site VPN to an AWS VPN gateway on page 3342

- IPsec VPN to Azure with virtual network gateway on page 3349

- IPsec VPN to an Azure with virtual WAN on page 3357

- IPSec VPN between a FortiGate and a Cisco ASA with multiple subnets on page 3361

- Cisco GRE-over-IPsec VPN on page 3362

- Cloud SDN Orchestration VPN wizard for AWS on page 3368

### IKEv2 IPsec site-to-site VPN to an AWS VPN gateway

This is a sample configuration of an IPsec site-to-site VPN connection between an on-premise FortiGate and an AWS virtual private cloud (VPC).

AWS uses unique identifiers to manipulate a VPN connection's configuration. Each VPN connection is assigned an identifier and is associated with two other identifiers: the customer gateway ID for the FortiGate and virtual private gateway ID.

This example includes the following IDs:

- VPN connection ID: vpn-07e988ccc1d46f749

- Customer gateway ID: cgw-0440c1aebed2f418a

- Virtual private gateway ID

This example assumes that you have configured VPC-related settings in the AWS management portal.

This example includes creating and configuring two tunnels. You must configure both tunnels on your FortiGate.

**To configure IKEv2 IPsec site-to-site VPN to an AWS VPN gateway:**

**1.** Configure the first VPN tunnel: **a.** Configure Internet Key Exchange (IKE). **b.** Configure IPsec. **c.** Configure the tunnel interface. **d.** Configure border gateway protocol (BGP). **e.** Configure firewall policies. **2.** Configure the second VPN tunnel: **a.** Configure Internet Key Exchange (IKE). **b.** Configure IPsec. **c.** Configure the tunnel interface. **d.** Configure BGP. **e.** Configure firewall policies.

<!-- page 3343 -->

**To configure IKE for the first VPN tunnel:**

A policy is established for the supported ISAKMP encryption, authentication, Diffie-Hellman (DH), lifetime, and key parameters. These sample configurations fulfill the minimum requirements for AES128, SHA1, and DH Group 2. Category VPN connections in the GovCloud AWS region have a minimum requirement of AES128, SHA2, and DH Group 14. To take advantage of AES256, SHA256, or other DH groups such as 14-18, 22, 23, and 24, you must modify these sample configuration files. Higher parameters are only available for VPNs of category "VPN", not for "VPN-Classic".

Your FortiGate's external interface's address must be static. Your FortiGate may reside behind a device performing NAT. To ensure NAT traversal can function, you must adjust your firewall rules to unblock UDP port 4500. If not behind NAT, it is recommended to disable NAT traversal.

Begin configuration in the root VDOM. The interface name must be shorter than 15 characters. It is best if the name is shorter than 12 characters. IPsec dead peer detection (DPD) causes periodic messages to be sent to ensure a security association remains operational.

```
config vpn ipsec phase1-interface
    edit vpn-07e988ccc1d46f749-0
        set interface "wan1"
        set dpd enable
        set local-gw 35.170.66.108
        set dhgrp 2
        set proposal aes128-sha1
        set keylife 28800
        set remote-gw 3.214.239.164
        set psksecret iCelks0UOob8z4SYMRM6zlx.rU2C3jth
        set dpd-retryinterval 10
    next
end
```

**To configure IPsec for the first VPN tunnel:**

The IPsec transform set defines the encryption, authentication, and IPsec mode parameters.

```
config vpn ipsec phase2-interface
    edit "vpn-07e988ccc1d46f749-0"
        set phase1name "vpn-07e988ccc1d46f749-0"
        set proposal aes128-sha1
        set dhgrp 2
        set pfs enable
        set keylifeseconds 3600
    next
end
```

**To configure the tunnel interface for the first VPN tunnel:**

You must configure a tunnel interface as the logical interface associated with the tunnel. All traffic routed to the tunnel interface must be encrypted and transmitted to the VPC. Similarly, traffic from the VPC will be logically received on this interface.

You must configure the interface's address with your FortiGate's address. If the address changes, you must recreate the FortiGate and VPN connection with Amazon VPC.

<!-- page 3344 -->

The `tcp-mss` option causes the router to reduce the TCP packets' maximum segment size to prevent packet fragmentation.

```
config system interface
    edit "vpn-07e988ccc1d46f749-0"
        set vdom "root"
        set ip 169.254.45.90 255.255.255.255
        set allowaccess ping
        set type tunnel
        set tcp-mss 1379
        set remote-ip 169.254.45.89
        set mtu 1427
        set interface "wan1"
    next
end
```

**To configure BGP for the first VPN tunnel:**

BGP is used within the tunnel to exchange prefixes between the virtual private gateway and your FortiGate. The virtual private gateway announces the prefix according to your VPC.

The local BGP autonomous system number (ASN) (65000) is configured as part of your FortiGate. If you must change the ASN, you must recreate the FortiGate and VPN connection with AWS.

Your FortiGate may announce a default route (0.0.0.0/0) to AWS. This is done using a prefix list and route map in FortiOS.

```
config router bgp
    set as 65000
    config neighbor
        edit 169.254.45.89
            set remote-as 64512
        next
    end
end
config router bgp
    config neighbor
        edit 169.254.45.89
            set capability-default-originate enable
        next
    end
end
config router prefix-list
    edit "default_route"
        config rule
            edit 1
                set prefix 0.0.0.0 0.0.0.0
            next
        end
    next
end
config router route-map
    edit "routemap1"
        config rule
            edit 1
                set match-ip-address "default_route"
            next
        end
    next
end
```

<!-- page 3345 -->
To advertise additional prefixes to the Amazon VPC, add these prefixes to the network statement and identify the prefix you want to advertise. Ensure that the prefix is present in the routing table of the device with a valid next-hop. If you want to advertise 192.168.0.0/16 to Amazon, you would do the following:

```
config router bgp
    config network
        edit 1
            set prefix 192.168.0.0 255.255.0.0
        next
    end
end
```

**To configure firewall policies for the first VPN tunnel:**

Create a firewall policy permitting traffic from your local subnet to the VPC subnet, and vice-versa.

This example policy permits all traffic from the local subnet to the VPC. First, view all existing policies using the `show firewall policy` command. Then, create a new firewall policy starting with the next available policy ID. In this example, running `show firewall policy` displayed policies 1, 2, 3, and 4, so you would proceed to create policy 5.

```
config firewall policy
    edit 5
        set srcintf "vpn-07e988ccc1d46f749-0"
        set dstintf internal
        set srcaddr all
        set dstaddr all
        set action accept
        set schedule always
        set service ANY
    next
end
config firewall policy
    edit 5
        set srcintf internal
        set dstintf "vpn-07e988ccc1d46f749-0"
        set srcaddr all
        set dstaddr all
        set action accept
        set schedule always
        set service ANY
    next
end
```

<!-- page 3346 -->
**To configure IKE for the second VPN tunnel:**

A policy is established for the supported ISAKMP encryption, authentication, DH, lifetime, and key parameters. These sample configurations fulfill the minimum requirements for AES128, SHA1, and DH Group 2. Category VPN connections in the GovCloud AWS region have a minimum requirement of AES128, SHA2, and DH Group 14. To take advantage of AES256, SHA256, or other DH groups such as 14-18, 22, 23, and 24, you must modify these sample configuration files. Higher parameters are only available for VPNs of category "VPN", not for "VPN-Classic".

Your FortiGate's external interface's address must be static. Your FortiGate may reside behind a device performing NAT. To ensure NAT traversal can function, you must adjust your firewall rules to unblock UDP port 4500. If not behind NAT, it is recommended to disable NAT traversal.

Begin configuration in the root VDOM. The interface name must be shorter than 15 characters. It is best if the name is shorter than 12 characters. IPsec DPD causes periodic messages to be sent to ensure a security association remains operational.

```
config vpn ipsec phase1-interface
    edit vpn-07e988ccc1d46f749-1
        set interface "wan1"
        set dpd enable
        set local-gw 35.170.66.108
        set dhgrp 2
        set proposal aes128-sha1
        set keylife 28800
        set remote-gw 100.25.187.58
        set psksecret IjFzyDneUtDdAT4RNmQ85apUG3y4Akre
        set dpd-retryinterval 10
    next
end
```

**To configure IPsec for the second VPN tunnel:**

The IPsec transform set defines the encryption, authentication, and IPsec mode parameters.

```
config vpn ipsec phase2-interface
    edit "vpn-07e988ccc1d46f749-1"
        set phase1name "vpn-07e988ccc1d46f749-1"
        set proposal aes128-sha1
        set dhgrp 2
        set pfs enable
        set keylifeseconds 3600
    next
end
```

**To configure the tunnel interface for the second VPN tunnel:**

You must configure a tunnel interface as the logical interface associated with the tunnel. All traffic routed to the tunnel interface must be encrypted and transmitted to the VPC. Similarly, traffic from the VPC will be logically received on this interface.

You must configure the interface's address with your FortiGate's address. If the address changes, you must recreate the FortiGate and VPN connection with Amazon VPC.

<!-- page 3347 -->

The `tcp-mss` option causes the router to reduce the TCP packets' maximum segment size to prevent packet fragmentation.

```
config system interface
    edit "vpn-07e988ccc1d46f749-1"
        set vdom "root"
        set ip 169.254.44.162 255.255.255.255
        set allowaccess ping
        set type tunnel
        set tcp-mss 1379
        set remote-ip 169.254.44.161
        set mtu 1427
        set interface "wan1"
    next
end
```

**To configure BGP for the second VPN tunnel:**

BGP is used within the tunnel to exchange prefixes between the virtual private gateway and your FortiGate. The virtual private gateway announces the prefix according to your VPC.

The local BGP ASN (65000) is configured as part of your FortiGate. If you must change the ASN, you must recreate the FortiGate and VPN connection with AWS.

Your FortiGate may announce a default route (0.0.0.0/0) to AWS. This is done using a prefix list and route map in FortiOS.

```
config router bgp
    set as 65000
    config neighbor
        edit 169.254.44.161
            set remote-as 64512
        next
    end
end
config router bgp
    config neighbor
        edit 169.254.44.161
            set capability-default-originate enable
        next
    end
end
config router prefix-list
    edit "default_route"
        config rule
            edit 1
                set prefix 0.0.0.0 0.0.0.0
            next
        end
    next
end
config router route-map
    edit "routemap1"
        config rule
            edit 1
                set match-ip-address "default_route"
            next
        end
    next
end
```

<!-- page 3348 -->
To advertise additional prefixes to the Amazon VPC, add these prefixes to the network statement and identify the prefix you want to advertise. Ensure that the prefix is present in the routing table of the device with a valid next-hop. If you want to advertise 192.168.0.0/16 to Amazon, you would do the following:

```
config router bgp
    config network
        edit 1
            set prefix 192.168.0.0 255.255.0.0
        next
    end
end
```

**To configure firewall policies for the second VPN tunnel:**

Create a firewall policy permitting traffic from your local subnet to the VPC subnet, and vice-versa.

This example policy permits all traffic from the local subnet to the VPC. First, view all existing policies using the `show firewall policy` command. Then, create a new firewall policy starting with the next available policy ID. In this example, running `show firewall policy` displayed policies 1, 2, 3, 4, and 5, so you would proceed to create policy 6.

```
config firewall policy
    edit 6
        set srcintf "vpn-07e988ccc1d46f749-1"
        set dstintf internal
        set srcaddr all
        set dstaddr all
        set action accept
        set schedule always
        set service ANY
    next
end
config firewall policy
    edit 6
        set srcintf internal
        set dstintf "vpn-07e988ccc1d46f749-1"
        set srcaddr all
        set dstaddr all
        set action accept
        set schedule always
        set service ANY
    next
end
```

<!-- page 3349 -->
### IPsec VPN to Azure with virtual network gateway

This example shows how to configure a site-to-site IPsec VPN tunnel to Microsoft Azure. It shows how to configure a tunnel between each site, avoiding overlapping subnets, so that a secure tunnel can be established.

### Prerequisites

- A FortiGate with an Internet-facing IP address

- A valid Microsoft Azure account

### Sample topology

### Sample configuration

This sample configuration shows how to:

**1.** Configure an Azure virtual network **2.** Specify the Azure DNS server **3.** Configure the Azure virtual network gateway **4.** Configure the Azure local network gateway **5.** Configure the FortiGate tunnel **6.** Create the Azure firewall object **7.** Create the FortiGate firewall policies **8.** Create the FortiGate static route **9.** Create the Azure site-to-site VPN connection **10.** Check the results

**To configure an Azure virtual network:**

**1.** Log in to Azure and click *New*. **2.** In *Search the Marketplace*, type *Virtual network*. **3.** Click *Virtual network* to open the *Virtual network* pane.

<!-- page 3350 -->

**4.** At the bottom of the *Virtual network* pane, click the *Select a deployment model* dropdown list and select *Resource Manager*. **5.** Click *Create*.

**6.** On the *Create virtual network* pane, enter you virtual network settings, and click *Create*.

<!-- page 3351 -->

**To specify the Azure DNS server:**

**1.** Open the virtual network you just created. **2.** Click *DNS servers* to open the *DNS servers* pane. **3.** Enter the IP address of the DNS server and click *Save*.

**To configure the Azure virtual network gateway:**

**1.** In the portal dashboard, go to *New*. **2.** Search for *Virtual Network Gateway* and click it to open the *Virtual network gateway* pane.

<!-- page 3352 -->

**3.** Click *Create Virtual network gateways* and enter the settings for your virtual network gateway.

**4.** If needed, create a Public IP address.

**5.** Click *Create*. Creating the virtual network gateway might take some time. When the provisioning is done, you'll receive a notification.

<!-- page 3353 -->

**To configure the Azure local network gateway:**

**1.** In the portal dashboard, click *All resources*. **2.** Click *Add* and then click *See all*.

**3.** In the *Everything* pane, search for *Local network gateway* and then click *Create local network gateway*.

**4.** For the *IP address*, enter the local network gateway IP address, that is, the FortiGate's external IP address.

<!-- page 3354 -->

**5.** Set the remaining values for your local network gateway and click *Create*.

**To configure the FortiGate tunnel:**

**1.** In the FortiGate, go to *VPN > IP Wizard*. **2.** Enter a *Name* for the tunnel, click *Custom*, and then click *Next*. **3.** Configure the *Network* settings. **a.** For *Remote Gateway*, select *Static IP Address* and enter the IP address provided by Azure. **b.** For *Interface*, select *wan1*. **c.** For *NAT Traversal*, select *Disable*, **d.** For *Dead Peer Detection*, select *On Idle*. **e.** In the Authentication section, select **4.** Configure the *Authentication* settings. **a.** For *Method*, select *Pre-shared Key* and enter the *Pre-shared Key*. **b.** For *IKE*, select *2*. **5.** Configure the *Phase 1 Proposal* settings. **a.** Set the Encryption and Authentication combination to the three supported encryption algorithm combinations accepted by Azure.

- AES256 and SHA1

- 3DES and SHA1

<!-- page 3355 -->

- AES256 and SHA256 **b.** For *Diffie-Hellman Groups*, select *2*. **c.** Set *Key Lifetime (seconds)* to *28800*. **6.** In *Phase 2 Selectors*, expand the *Advanced* section to configure the *Phase 2 Proposal* settings. **a.** Set the Encryption and Authentication combinations:

- AES256 and SHA1

- 3DES and SHA1

- AES256 and SHA256 **b.** Uncheck *Enable Perfect Forward Secrecy (PFS)*. **c.** Set *Key Lifetime (seconds)* to *27000*. **7.** Click *OK*.

**To create the Azure firewall object:**

**1.** In the FortiGate, go to *Policy & Objects > Addresses*. **2.** Create a firewall object for the Azure VPN tunnel.

**To create the FortiGate firewall policies:**

**1.** In the FortiGate, go to *Policy & Objects > Firewall Policy*. **2.** Create a policy for the site-to-site connection that allows outgoing traffic. **a.** Set the *Source* address and *Destination* address using the firewall objects you just created. **b.** Disable *NAT*. **3.** Create another policy that allows incoming traffic. **a.** For this policy, reverse the *Source* address and *Destination* address. **4.** We recommend limiting the TCP maximum segment size (MSS) being sent and received so as to avoid packet drops and fragmentation. To do this, use the following CLI commands on both policies.

```
config firewall policy
   edit <policy-id>
      set tcp-mss-sender 1350
      set tcp-mss-receiver 1350
   next
end
```

**To create the FortiGate static route:**

**1.** In the FortiGate, go to *Network > Static Routes*. **2.** Create an IPv4 Static Route that forces outgoing traffic going to Azure to go through the route-based tunnel. **3.** Set the *Administrative Distance* to a value lower than the existing default route value.

<!-- page 3356 -->

**To create the Azure site-to-site VPN connection:**

**1.** In the Azure portal, locate and select your virtual network gateway. **2.** In the *Settings* pane, click *Connections* and then click *Add*.

**3.** Enter the settings for your connection. Ensure the *Shared Key (PSK)* matches the *Pre-shared Key* for the FortiGate tunnel.

**To check the results:**

**1.** In the FortiGate, go to *Monitor > IPsec Monitor* and check that the tunnel is up. If the tunnel is down, right-click the tunnel and select *Bring Up*. **2.** In the FortiGate, go to *Log & Report > System Events*. **a.** Select an event card to view more information and verify the connection.

<!-- page 3357 -->

**3.** In the Azure portal dashboard, click *All resources* and locate your virtual network gateway. **a.** In your virtual network gateway pane, click *Connections* to see the status of each connection.

**b.** Click a connection to open the *Essentials* pane to view more information about that connection.

- If the connection is successful, the *Status* shows *Connected*.

- See the *ingress* and *egress* bytes to confirm traffic flowing through the tunnel.

### IPsec VPN to an Azure with virtual WAN

This is a sample configuration of an IPsec site-to-site VPN connection between an on-premise FortiGate and an Azure virtual network (VNet). This example uses Azure virtual WAN (vWAN) to establish the VPN connection.

- Azure must use IPsec v2 for this configuration.

- Azure uses overlapped subnet IP addresses for the IPsec interfaces.

**To configure IKEv2 IPsec site-to-site VPN to an Azure VPN gateway:**

**1.** In the Azure management portal, configure vWAN-related settings as described in Tutorial: Create a Site-to-Site connection using Azure Virtual WAN. If a custom BGP IP address is configured on Azure's vWAN, such as 169.254.21.6 and 169.254.21.7, you must configure the FortiGate `remote-IP` to the corresponding *Custom BGP IP Address* value. If a custom BGP IP address is not configured, FortiGate `remote-IPs` should point to the *Default BGP IP Address* value. **2.** Download the VPN configuration. The following shows an example VPN configuration:

<!-- page 3358 -->

```
[ {"configurationVersion":{"LastUpdatedTime":"2019-07-16T22:16:28.0409002Z","Version":"be5c5787-
      b903-43b1-a237-49eae1b373e4"},"vpnSiteConfiguration":
      {"Name":"toaws","IPAddress":"3.220.252.93","BgpSetting":
      {"Asn":7225,"BgpPeeringAddress":"169.254.24.25","PeerWeight":32768},"LinkName":"toaws"},"v
      pnSiteConnections":[{"hubConfiguration":{"AddressSpace":"10.1.0.0/16","Region":"West
      US","ConnectedSubnets":["10.2.0.0/16"]},"gatewayConfiguration":{"IpAddresses":
      {"Instance0":"52.180.90.47","Instance1":"52.180.89.94"},"BgpSetting":
      {"Asn":65515,"BgpPeeringAddresses":
      {"Instance0":"10.1.0.7","Instance1":"10.1.0.6"},"PeerWeight":0}},"connectionConfiguration":
      {"IsBgpEnabled":true,"PSK":"Fortinet123#","IPsecParameters":
      {"SADataSizeInKilobytes":102400000,"SALifeTimeInSeconds":3600}}}]} ]
```

**3.** Configure the following on the FortiGate. Note for `set proposal`, you can select from several proposals.

```
config vpn ipsec phase1-interface
    edit "toazure1"
        set interface "port1"
        set ike-version 2
        set keylife 28800
        set peertype any
        set proposal aes256-sha1
        set dhgrp 2
        set remote-gw 52.180.90.47
        set psksecret **********
    next
    edit "toazure2"
        set interface "port1"
        set ike-version 2
        set keylife 28800
        set peertype any
        set proposal aes256-sha1
        set dhgrp 2
        set remote-gw 52.180.89.94
        set psksecret **********
    next
end
config vpn ipsec phase2-interface
    edit "toazure1"
        set phase1name "toazure1"
        set proposal aes256-sha1
        set dhgrp 2
        set keylifeseconds 3600
    next
    edit "toazure2"
        set phase1name "toazure2"
        set proposal aes256-sha1
        set dhgrp 2
        set keylifeseconds 3600
    next
end
config system settings
    set allow-subnet-overlap enable
end
config system interface
    edit "toazure1"
        set vdom "root"
        set ip 169.254.24.25 255.255.255.255
        set type tunnel
        set remote-ip 10.1.0.7 255.255.255.255
        set snmp-index 4
        set interface "port1"
    next
    edit "toazure2"
        set vdom "root"
        set ip 169.254.24.25 255.255.255.255
        set type tunnel
        set remote-ip 10.1.0.6 255.255.255.255
        set snmp-index 5
        set interface "port1"
    next
end
config router bgp
    set as 7225
    set router-id 169.254.24.25
    config neighbor
        edit "10.1.0.7"
            set remote-as 65515
        next
        edit "10.1.0.6"
            set remote-as 65515
        next
    end
    config network
        edit 1
            set prefix 172.30.101.0 255.255.255.0
        next
    end
    config redistribute "connected"
        set status enable
    end
    config redistribute "rip"
    end
    config redistribute "ospf"
    end
    config redistribute "static"
    end
    config redistribute "isis"
    end
    config redistribute6 "connected"
    end
    config redistribute6 "rip"
    end
    config redistribute6 "ospf"
    end
    config redistribute6 "static"
    end
    config redistribute6 "isis"
    end
end
```

<!-- page 3360 -->
**4.** Run `diagnose vpn tunnel list`. If the configuration was successful, the output should resemble the following:

```
name=toazure1 ver=2 serial=3 172.30.1.83:4500->52.180.90.47:4500 tun_id=52.180.90.47
bound_if=3 lgwy=static/1 tun=intf/0 mode=auto/1 encap=none/0
proxyid_num=1 child_num=0 refcnt=15 ilast=16 olast=36 ad=/0
stat: rxp=41 txp=41 rxb=5104 txb=2209
dpd: mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=1
natt: mode=keepalive draft=0 interval=10 remote_port=4500
proxyid=toazure1 proto=0 sa=1 ref=2 serial=4
  src: 0:0.0.0.0/0.0.0.0:0
  dst: 0:0.0.0.0/0.0.0.0:0
  SA:
       ref=3 options=10226 type=00 soft=0 mtu=8926 expire=2463/0B replaywin=2048
       seqno=2a esn=0 replaywin_lastseq=00000029 itn=0
  life: type=01 bytes=0/0 timeout=3300/3600
  dec: spi=c13f7928 esp=aes key=32
009a86bb0d6f5fee66af7b8232c8c0f22e6ec5c61ba19c93569bd0cd115910a9
       ah=sha1 key=20 f05bfeb0060afa89d4afdfac35960a8a7a4d4856
  enc: spi=b40a6c70 esp=aes key=32
a1e361075267ba72b39924c5e6c766fd0b08e0548476de2792ee72057fe60d1d
       ah=sha1 key=20 b1d24bedb0eb8fbd26de3e7c0b0a3a799548f52f
  dec:pkts/bytes=41/2186, enc:pkts/bytes=41/5120
------------------------------------------------------
name=toazure2 ver=2 serial=4 172.30.1.83:4500->52.180.89.94:4500 tun_id=52.180.89.94
bound_if=3 lgwy=static/1 tun=intf/0 mode=auto/1 encap=none/0
proxyid_num=1 child_num=0 refcnt=16 ilast=16 olast=16 ad=/0
stat: rxp=40 txp=40 rxb=4928 txb=2135
dpd: mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=1
natt: mode=keepalive draft=0 interval=10 remote_port=4500
proxyid=toazure2 proto=0 sa=1 ref=2 serial=4
  src: 0:0.0.0.0/0.0.0.0:0
  dst: 0:0.0.0.0/0.0.0.0:0
  SA:
       ref=3 options=10626 type=00 soft=0 mtu=8926 expire=2427/0B replaywin=2048
       seqno=29 esn=0 replaywin_lastseq=00000028 itn=0
  life: type=01 bytes=0/0 timeout=3299/3600
  dec: spi=c13f791d esp=aes key=32
759898cbb7fafe448116b1fb0fb6d2f0eb99621ea6ed8dd4417ffdb901eb82be
       ah=sha1 key=20 533ec5dc8a1910221e7742b12f9de1b41205622c
  enc: spi=67934bfe esp=aes key=32
9b5710bfb4ba784722241ec371ba8066629febcd75da6f8471915bdeb874ca80
       ah=sha1 key=20 5099fed7edac2b960294094f1a8188ab42f34d7b
  dec:pkts/bytes=40/2087, enc:pkts/bytes=40/4976
Routing table for VRF=0
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP
       O - OSPF, IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2
       i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area
       * - candidate default
S*
        0.0.0.0/0 [5/0] via 172.30.1.1, port1
B
        10.1.0.0/16 [20/0] via 10.1.0.6, toazure2, 00:15:01
C
        10.1.0.6/32 is directly connected, toazure2
C
        10.1.0.7/32 is directly connected, toazure1
B
        10.2.0.0/16 [20/0] via 10.1.0.6, toazure2, 00:15:01
C
        169.254.24.25/32 is directly connected, toazure1
                         is directly connected, toazure2
C
        172.30.1.0/24 is directly connected, port1
C
        172.30.101.0/24 is directly connected, port2
```

<!-- page 3361 -->
### IPSec VPN between a FortiGate and a Cisco ASA with multiple subnets

When a Cisco ASA unit has multiple subnets configured, multiple phase 2 tunnels must be created on the FortiGate to allocate to each subnet (rather than having multiple subnets on one phase 2 tunnel).

The FortiGate uses the same SPI value to bring up the phase 2 negotiation for all of the subnets, while the Cisco ASA expects different SPI values for each of its configured subnets. Using multiple phase 2 tunnels on the FortiGate creates different SPI values for each subnet.

**To configure multiple phase 2 interfaces in route-based mode:**

```
config vpn ipsec phase2-interface
    edit "First subnet"
        set phase1name "VPN to Cisco"
        set src-subnet 192.168.227.253 255.255.255.255
        set dst-subnet 10.142.0.0 255.255.254.0
    next
    edit "Second subnet"
        set phase1name "VPN to Cisco"
        set src-subnet 192.168.227.253 255.255.255.255
        set dst-subnet 10.143.0.0 255.255.254.0
    next
end
```

**To configure multiple phase 2 interfaces in policy-based mode:**

```
config vpn ipsec phase2
    edit "First subnet"
        set phase1name "VPN to Cisco"
        set src-subnet 192.168.227.253 255.255.255.255
        set dst-subnet 10.142.0.0 255.255.254.0
    next
    edit "Second subnet"
        set phase1name "VPN to Cisco"
        set src-subnet 192.168.227.253 255.255.255.255
        set dst-subnet 10.143.0.0 255.255.254.0
    next
end
```

<!-- page 3362 -->
### Cisco GRE-over-IPsec VPN

This is a sample configuration of a FortiGate VPN that is compatible with Cisco-style VPNs that use GRE in an IPsec tunnel. Cisco products with VPN support often use the GRE protocol tunnel over IPsec encryption. Cisco VPNs can use either transport mode or tunnel mode IPsec.

### Topology

In this example, LAN1 users are provided with access to LAN2.

### Configuring the FortiGate

There are five steps to configure GRE-over-IPsec with a FortiGate and Cisco router:

**1.** Enable overlapping subnets. **2.** Configure a route-based IPsec VPN on the external interface. **3.** Configure a GRE tunnel on the virtual IPsec interface. **4.** Configure security policies. **5.** Configure the static route.

### Enabling overlapping subnets

Overlapping subnets are required because the IPsec and GRE tunnels will use the same addresses. By default, each FortiGate network interface must be on a separate network. This configuration assigns an IPsec tunnel endpoint and the external interface to the same network.

**To enable overlapping subnets:**

```
config system settings
    set allow-subnet-overlap enable
end
```

<!-- page 3363 -->
### Configuring a route-based IPsec VPN

A route-based VPN that use encryption and authentication algorithms compatible with the Cisco router is required. Pre-shared key authentication is used in this configuration.

**To configure route-based IPsec in the GUI:**

**1.** Go to *VPN > IPsec Wizard* and select the *Custom* template. **2.** Enter the tunnel name (*tocisco*) and click *Next*. **3.** Enter the following:

| **Remote Gateway** | Static IP Address |
|---|---|
| **IP Address** | Cisco router public interface (192.168.5.113) |
| **Interface** | FortiGate public interface (172.20.120.141) |
| **Authentication Method** | Pre-shared Key |
| **Pre-shared Key** | Entry must match the pre-shared key on the Cisco router |
| **Mode** | Main (ID Protection) |
| **Phase 1 Proposal** | 3DES-SHA1, AES128-SHA1 (at least one proposal must match the settings on the Cisco router) |
| **Local Address** | GRE local tunnel endpoint IP address (172.20.120.141) |
| **Remote Address** | GRE remote tunnel endpoint IP address (192.168.5.113) |
| **Phase 2 Proposal** | 3DES-MD5 (at least one proposal must match the settings on the Cisco router) |
| **Local Port** | 0 |
| **Remote Port** | 0 |
| **Protocol** | 47 |

**4.** Click *OK*. **5.** If the Cisco router is configured to use transport mode IPsec, configure transport mode on the FortiGate:

```
config vpn phase2-interface
    edit tocisco_p2
        set encapsulation transport-mode
    next
end
```

**To configure route-based IPsec in the CLI:**

```
config vpn ipsec phase1-interface
    edit tocisco
        set interface port1
        set proposal 3des-sha1 aes128-sha1
        set remote-gw 192.168.5.113
        set psksecret xxxxxxxxxxxxxxxx
    next
end
config vpn ipsec phase2-interface
    edit tocisco_p2
        set phase1name tocisco
        set proposal 3des-md5
        set encapsulation [tunnel-mode | transport-mode]
        set protocol 47
        set src-addr-type ip
        set dst-start-ip 192.168.5.113
        set src-start-ip 172.20.120.141
    next
end
```

<!-- page 3364 -->
**To add the IPsec tunnel end addresses:**

```
config system interface
    edit tocisco
        set ip 172.20.120.141 255.255.255.255
        set remote-ip 192.168.5.113
    next
end
```

### Configuring the GRE tunnel

The local gateway and remote gateway addresses must match the local and remote gateways of the IPsec tunnel. The GRE tunnel runs between the virtual IPsec public interface on the FortiGate unit and the Cisco router.

**To configure the GRE tunnel:**

```
config system gre-tunnel
    edit gre1
        set interface tocisco
        set local-gw 172.20.120.141
        set remote-gw 192.168.5.113
        set keepalive-interval <integer>
        set keepalive-failtimes <integer>
    next
end
```

The Cisco router configuration requires an address for its end of the GRE tunnel, so you need to add the tunnel end addresses.

**To add the tunnel end addresses:**

```
config system interface
    edit gre1
        set ip 10.0.1.1 255.255.255.255
        set remote-ip 10.0.1.2
    next
end
```

<!-- page 3365 -->
### Configuring the security policies

Two sets of security policies are required:

- Policies to allow traffic to pass in both directions between the GRE virtual interface and the IPsec virtual interface.

- Policies to allow traffic to pass in both directions between the protected network interface and the GRE virtual interface.

**To configure security policies in the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **2.** Enter the following to allow traffic between the protected network and the GRE tunnel:

| **Name** | LANtoGRE |
|---|---|
| **Incoming Interface** | Interface that connects to the private network behind the FortiGate (port2) |
| **Outgoing Interface** | GRE tunnel virtual interface (gre1) |
| **Source** | All |
| **Destination** | All |
| **Action** | ACCEPT |
| **NAT** | Disable |

**3.** Click *OK*. **4.** Create a new policy and enter the following to allow traffic between the GRE tunnel and the protected network:

| **Name** | GREtoLAN |
|---|---|
| **Incoming Interface** | GRE tunnel virtual interface (gre1) |
| **Outgoing Interface** | Interface that connects to the private network behind the FortiGate (port2) |
| **Source** | All |
| **Destination** | All |
| **Action** | ACCEPT |
| **NAT** | Disable |

**5.** Click *OK*. **6.** Create a new policy and enter the following to allow traffic between the GRE virtual interface and the IPsec virtual interface:

<!-- page 3366 -->

| **Name** | GREtoIPsec |
|---|---|
| **Incoming Interface** | GRE tunnel virtual interface (gre1) |
| **Outgoing Interface** | Virtual IPsec interface (tocisco) |
| **Source** | All |
| **Destination** | All |
| **Action** | ACCEPT |
| **NAT** | Disable |

**7.** Click *OK*. **8.** Create a new policy and enter the following to allow traffic between the IPsec virtual interface and the GRE virtual interface:

| **Name** | IPsectoGRE |
|---|---|
| **Incoming Interface** | Virtual IPsec interface (tocisco) |
| **Outgoing Interface** | GRE tunnel virtual interface (gre1) |
| **Source** | All |
| **Destination** | All |
| **Action** | ACCEPT |
| **NAT** | Disable |

**9.** Click *OK*.

**To configure security policies in the CLI:**

```
config firewall policy
    edit 1
        set name LANtoGRE
        set srcintf port2
        set dstintf gre1
        set srcaddr all
        set dstaddr all
        set action accept
        set schedule always
        set service ALL
    next
    edit 2
        set name GREtoLAN
        set srcintf gre1
        set dstintf port2
        set srcaddr all
        set dstaddr all
        set action accept
        set schedule always
        set service ALL
    next
    edit 3
        set name GREtoIPsec
        set srcintf gre1
        set dstintf tocisco
        set srcaddr all
        set dstaddr all
        set action accept
        set schedule always
        set service ALL
    next
    edit 4
        set name IPsectoGRE
        set srcintf tocisco
        set dstintf gre1
        set srcaddr all
        set dstaddr all
        set action accept
        set schedule always
        set service ALL
    next
end
```

<!-- page 3367 -->
### Configuring routing

to direct traffic destined for the network behind the Cisco router into the GRE-over-IPsec tunnelTraffic destined for the network behind the Cisco router must be routed to the GRE tunnel. To do this, create a static route

**To create the static route in the GUI:**

**1.** Go to *Network > Static Routes* and click *Create New*. **2.** Enter the following:

| **Destination** | IP and netmask for the network behind the Cisco router (10.21.101.0 255.255.255.0) |
|---|---|
| **Interface** | GRE tunnel virtual interface (gre1) |
| **Administrative Distance** | Leave the default setting |

**3.** Click *OK*.

**To create the static route in the CLI:**

```
config router static
    edit 0
        set device gre1
        set dst 10.21.101.0 255.255.255.0
    next
end
```

<!-- page 3368 -->
### Configuring the Cisco router

For more information, refer to Configuring and verifying a GRE over IPsec tunnel in the Fortinet Knowledge Base.

In this type of deployment where you configure GRE over IPsec VPN, NP7 offloading is not natively supported, even though it is supported individually for GRE and for IPsec. To workaround this, configure two separate VDOMs where one performs IPsec tunneling and the other performs GRE encapsulation. For more information, see the following KB: Technical Tip: GRE + IPSec not supported for NP7 offloading.

### Cloud SDN Orchestration VPN wizard for AWS

The Cloud SDN Orchestration VPN wizard simplifies configuration of a VPN tunnel between a FortiGate and a virtual private gateway or transit gateway on AWS. When a FortiGate has an SDN connector with the proper permissions established with AWS, the VPN wizard creates the FortiGate VPN configurations and pushes the necessary customer gateway and VPN tunnel configurations to AWS under the configured VPC. This reduces the chance of mis-configurations and the number of steps needed to configure a VPN tunnel.

See FortiGate AWS cloud orchestration VPN TGW for details.
