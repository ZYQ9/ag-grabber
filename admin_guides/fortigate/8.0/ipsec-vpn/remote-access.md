---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "IPsec VPN"
title: "Remote access"
pages: [3368, 3593]
---

# Remote access

<!-- page 3368 -->

Remote access allows users to connect to the office network over VPN for remote work from home scenarios. This could be for accessing servers and services in the office network, or routing the entire Internet access over the VPN gateway. The latter scenario, often called Secure Internet Access (SIA), allows remote workers to secure the Internet traffic through the corporate firewall which will perform standard NGFW inspection on the traffic.

The following topics provide instructions on configuring remote access:

- FortiGate as dialup client on page 3369

- FortiClient as dialup client on page 3380

- Add FortiToken multi-factor authentication on page 3391

- Add LDAP user authentication on page 3395

- Configure FortiClient SIA for IPsec VPN tunnels on page 3400

- Remote access VPNs with IPAM addressing on page 3409

- LDAP authentication with TCP as transport on page 3414

- VPN 2FA with EAP and certificate authentication on page 3426

- Using single or multiple user groups for user authentication on page 3432

- VPN with FortiClient Standalone and FortiIdentity Cloud on page 3434

- Native VPN as dialup client - Windows on page 3450

- Native VPN as dialup client - iOS on page 3471

- Windows native IKEv2 VPN with user certificate on page 3478

<!-- page 3369 -->

- Dialup VPN with certificate authentication on page 3502

- SAML-based authentication for FortiClient remote access VPNs on page 3532

- Enhancing IPsec security using EMS SN verification on page 3555

- IKE Mode Config clients on page 3555

- IPsec DNS suffix on page 3562

- Defining gateway IP addresses in IPsec with mode-config and DHCP on page 3567

- Dialup IPsec VPN using custom TCP port on page 3568

- Matching IPsec tunnel gateway based on address parameters on page 3579

- Enforcing security posture verification before dial-up VPN connection on page 3581

## FortiGate as dialup client

A FortiGate configured as a dial-up client initiates an IPsec VPN connection to a remote IPsec VPN gateway while using a dynamically assigned WAN IP address, making it useful in networks with no static IP availability. It is also suitable for environments where the client FortiGate is located behind a NAT device.

The dial-up VPN significantly reduces configuration complexity and overhead when deploying new branches. Because the IPsec VPN server or IPsec VPN hub is preconfigured to accept dynamic IPsec connections, there is no need to reconfigure it for each new branch FortiGate deployment. This makes scaling easier, allowing organizations to add new sites without delays.

In this example, users in the Branch LAN subnet require connectivity with the HQ DMZ subnet to access servers over VPN. The IP address of the Branch's Internet (port1) interface is assigned dynamically using DHCP.

The Branch FortiGate is configured as a dialup VPN client to authenticate and connect to the HQ FortiGate. For mutual authentication, the default Fortinet_Factory certificates are used. This method is more secure than using a pre-shared key.

After the IPsec VPN tunnel is successfully established, PC1 (192.168.111.101) can ping the Finance server (10.100.99.101).

**To configure the HQ FortiGate as an IPsec VPN dialup server using the VPN Wizard:**

**1.** Go to *VPN > VPN Wizard*. **2.** Enter a name for the VPN in the *Tunnel name* field. In this example, *vpn-server* **3.** Set *Select a template* to *Site to Site*. **4.** Click *Begin*. **5.** Configure the *VPN tunnel* settings:

<!-- page 3370 -->

| **Field** | **Value** |
|---|---|
| Authentication method | *Signature* |
| Certificate name | Fortinet_Factory |
| Peer certificate CA | Fortinet_CA |
| IKE | *Version 2* |
| Transport | Use default *UDP*. If IKE over TCP is required, enable *Allow VPN negotiation over TCP* in *VPN > VPN Tunnels > Settings* before using the VPN wizard, and then set *Transport* to *Auto* in the wizard. |
| NAT traversal | *Enable* Set *Keepalive frequency* to *10*. |

**6.** Click *Next*. **7.** Configure the *Remote site* settings:

| **Field** | **Value** |
|---|---|
| Remote site device type | *FortiGate* |
| Remote site device | *Behind NAT or dynamic* |
| Remote site subnets that can access VPN | *192.168.111.0/24* (The Branch’s LAN subnet) |

**8.** Click *Next*. **9.** Configure the *Local site* settings:

| **Field** | **Value** |
|---|---|
| Outgoing interface that binds to tunnel | *WAN (port1)* Disable *Create and add interface to zone*. |
| Local interface | *DMZ (port2)* |
| Local subnets that can access VPN | This field automatically uses the IP address related to the selected local interface. In this example, 10.100.99.0/24 |
| Allow remote site's internet traffic through this device | Disabled |

**10.** Click *Next*. **11.** Review the configuration and, if everything is correct, click *Submit*.

<!-- page 3371 -->

The *vpn-server* IPsec tunnel is configured by the wizard and is visible in *VPN > VPN Tunnels* under *Dialup -* *FortiGate tunnels*.

**To configure Branch FortiGate as IPsec VPN dialup client using the VPN Wizard:**

**1.** Go to *VPN > VPN Wizard*. **2.** Enter a name for the VPN in the *Tunnel name* field. In this example, *vpn-client* **3.** Set *Select a template* to *Site to Site*. **4.** Click *Begin*. **5.** Configure the *VPN tunnel* settings:

| **Field** | **Value** |
|---|---|
| Authentication method | *Signature* |
| Certificate name | Fortinet_Factory |
| Peer certificate CA | Fortinet_CA |
| **Field** | **Value** |
| IKE | *Version 2* |
| Transport | Use default *UDP*. If IKE over TCP is required, enable *Allow VPN negotiation over TCP* in *VPN > VPN Tunnels > Settings* before using the VPN wizard, and then set *Transport* to *Auto* in the wizard. |
| NAT traversal | *Enable* Set *Keepalive frequency* to *10*. |

<!-- page 3372 -->

**6.** Click *Next*. **7.** Configure the *Remote site* settings:

| **Field** | **Value** |
|---|---|
| Remote site device type | *FortiGate* |
| Remote site device | *Accessible and static* Set *IP/FQDN* to *203.0.113.249*. The WAN interface IP address of the HQ FortiGate, or its FQDN (the FQDN must resolve to the WAN IP address). |
| Route this device's internet traffic through the remote site. | Disabled |
| Remote site subnets that can access VPN | *10.100.99.0/24* (The HQ’s DMZ subnet). |

**8.** Click *Next*. **9.** Configure the *Local site* settings:

| **Field** | **Value** |
|---|---|
| Outgoing interface that binds to tunnel | *WAN (port1)* Disable *Create and add interface to zone*. |
| Local interface | *LAN (port4)* |
| Local subnets that can access VPN | This field automatically uses the IP address related to the selected local interface. In this example, 192.168.111.0/24 |
| Allow remote site's internet traffic through this device | Disabled |

**10.** Click *Next*. **11.** Review the configuration and, if everything is correct, click *Submit*. The *vpn-client* IPsec tunnel is configured by the wizard and is visible under *VPN > VPN Tunnels*.

<!-- page 3373 -->

**To configure the HQ FortiGate as an IPsec VPN dialup server in the CLI:**

**1.** Configure the WAN interface and default route. The WAN interface is the interface connected to the ISP and it is recommended to configure it with a static IP address to ensure that the IPsec VPN configuration on the Branch stays unchanged if the WAN IP changes on the HQ. The IPsec tunnel is established over the WAN interface.

```
config system interface
    edit "port1"
        set vdom "root"
        set ip 203.0.113.249 255.255.255.0
        set alias "WAN"
    next
end
config router static
    edit 1
        set gateway 203.0.113.250
        set device "port1"
    next
end
```

**2.** Configure address objects for the HQ server DMZ subnet (10.100.99.0/24) and Branch LAN subnet (192.168.111.0/24):

```
config firewall address
    edit "HQ Server DMZ"
        set subnet 10.100.99.0 255.255.255.0
    next
    edit "Branch LAN"
        set subnet 192.168.111.0 255.255.255.0
    next
end
```

**3.** Configure the DMZ interface:

```
config system interface
    edit "port2"
        set vdom "root"
        set alias "DMZ"
        set ip 10.100.99.1 255.255.255.0
    next
end
```

**4.** Create a peer user:

```
config user peer
    edit "vpn-server_peer"
        set ca "Fortinet_CA"
    next
end
```

**5.** Configure the IPsec phase1-interface:

<!-- page 3374 -->

```
config vpn ipsec phase1-interface
    edit "vpn-server"
        set type dynamic
        set interface "port1"
        set ike-version 2
        set authmethod signature
        set net-device disable
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set dhgrp 20 21
        set certificate "Fortinet_Factory"
        set peer "vpn-server_peer"
    next
end
```

**6.** Configure the IPsec phase2-interface:

```
config vpn ipsec phase2-interface
    edit "vpn-server"
        set phase1name "vpn-server"
        set proposal aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305
        set dhgrp 20 21
        set src-addr-type name
        set dst-addr-type name
        set src-name "HQ Server DMZ"
        set dst-name "Branch LAN"
    next
end
```

**7.** Configure two firewall policies to allow the Branch LAN users to access the HQ DMZ subnet over the IPsec tunnel and vice versa:

```
config firewall policy
    edit 1
        set name "HQ DMZ to Branch LAN"
        set srcintf "port2"
        set dstintf "vpn-server"
        set action accept
        set srcaddr "HQ Server DMZ"
        set dstaddr "Branch LAN"
        set schedule "always"
        set service "ALL"
    next
    edit 2
        set name "Branch LAN to HQ DMZ"
        set srcintf "vpn-server"
        set dstintf "port2"
        set action accept
        set srcaddr "Branch LAN"
        set dstaddr "HQ Server DMZ"
        set schedule "always"
        set service "ALL"
    next
end
```

<!-- page 3375 -->
**To configure Branch FortiGate as IPsec VPN dialup client in the CLI:**

**1.** Configure the WAN interface and default route. The WAN interface is the interface connected to the ISP. It can work in static mode, DHCP (as in this example), or PPPoE. The IPsec tunnel is established over the WAN interface.

```
config system interface
    edit "port1"
        set vdom "root"
        set mode dhcp
        set alias "WAN"
        set defaultgw enable
    next
end
```

Setting `defaultgw` to `enable` automatically injects a default route with an administrative distance (AD) of five, using the gateway IP address provided in DHCP Option 3 by the DHCP server. If the DHCP server does not supply this information, administrators will need to manually configure a default route. **2.** Configure address objects for the HQ server DMZ subnet (10.100.99.0/24) and Branch LAN subnet (192.168.111.0/24):

```
config firewall address
    edit "HQ Server DMZ"
        set allow-routing enable
        set subnet 10.100.99.0 255.255.255.0
    next
    edit "Branch LAN"
        set subnet 192.168.111.0 255.255.255.0
    next
end
```

Setting `allow-routing` to `enable` is optional. It allows address objects to be directly referenced when defining static routes. When this setting is disabled, administrators must manually specify subnets instead of using address objects for static route configuration. Enabling this option streamlines route management and ensures consistency by leveraging predefined address objects. **3.** Configure the LAN interface:

```
config system interface
    edit "port4"
        set vdom "root"
        set alias "LAN"
        set ip 192.168.111.0 255.255.255.0
    next
end
```

**4.** Create a peer user:

<!-- page 3376 -->

```
config user peer
    edit "vpn-server_peer"
        set ca "Fortinet_CA"
    next
end
```

**5.** Configure the IPsec phase1-interface:

```
config vpn ipsec phase1-interface
    edit "vpn-client"
        set interface "port1"
        set ike-version 2
        set authmethod signature
        set net-device disable
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set dhgrp 20 21
        set remote-gw 203.0.113.249
        set certificate "Fortinet_Factory"
        set peer "vpn-client_peer"
    next
end
```

**6.** Configure the IPsec phase2-interface:

```
config vpn ipsec phase2-interface
    edit "vpn-client"
        set phase1name "vpn-client"
        set proposal aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305
        set dhgrp 20 21
        set src-addr-type name
        set dst-addr-type name
        set src-name "Branch LAN"
        set dst-name "HQ Server DMZ"
    next
end
```

**7.** Configure the static routes on the Branch to route traffic from the LAN subnet to the DMZ subnet. The blackhole route is important to ensure that IPsec traffic does not match the default route when the IPsec tunnel is down.

```
config router static
    edit 1
        set device "vpn-client"
        set dstaddr "HQ Server DMZ"
    next
    edit 2
        set distance 254
        set blackhole enable
        set dstaddr "HQ Server DMZ"
    next
end
```

<!-- page 3377 -->
**8.** Configure two firewall policies to allow the Branch LAN users to access the HQ DMZ subnet over the IPsec tunnel and vice versa:

```
config firewall policy
    edit 1
        set name "Branch LAN to HQ DMZ"
        set srcintf "port4"
        set dstintf "vpn-client"
        set action accept
        set srcaddr "Branch LAN"
        set dstaddr "HQ Server DMZ"
        set schedule "always"
        set service "ALL"
    next
    edit 2
        set name "HQ DMZ to Branch LAN"
        set srcintf "vpn-client"
        set dstintf "port4"
        set action accept
        set srcaddr "HQ Server DMZ"
        set dstaddr "Branch LAN"
        set schedule "always"
        set service "ALL"
    next
end
```

**To verify the tunnel status in the GUI:**

**1.** On the Branch FortiGate, go to *Dashboard > Network Monitor > VPN*. **2.** Find the new tunnel and check the statuses of the *Phase 1* and *Phase 2* selectors.

**3.** If the Phase 2 selector is not up, click on the tunnel, and select *Bring Up > All Phase 2 Selectors*.

**To verify the tunnel status in the CLI:**

**1.** Verify the IPsec Phase 1 tunnel status on either the Branch or HQ using following diagnose command or the command palette (CTRL+P) > CLI diagnostics:

```
Branch # diagnose vpn ike gateway list name vpn-client
vd: root/0
name: vpn-client
version: 2
interface: port1 3
addr: 198.51.100.41:4500 -> 203.0.113.249:4500
tun_id: 203.0.113.249/::203.0.113.249
remote_location: 0.0.0.0
network-id: 0
transport: UDP
created: 84005s ago
peer-id: C = US, ST = California, L = Sunnyvale, O = Fortinet, OU = FortiGate, CN =
FGVM02TM2500xxxx, emailAddress = support@fortinet.com
peer-id-auth: yes
nat: peer
pending-queue: 0
IKE SA: created 1/1
                     established 1/1
                                      time 10/10/10 ms
IPsec SA: created 1/3
                       established 1/3
                                        time 10/13/20 ms
  id/spi: 0 1b29fe469e07695f/bb46729f1ce4b621
  direction: initiator
  status: established 84005-84005s ago = 10ms
  proposal: aes128-sha256
  key: 03b3a13938d3691d-b0b74a7a6e480f74
  QKD: no
  PQC-KEM (IKE): no
  PQC-KEM (all IPsec): no
  lifetime/rekey: 86400/2094
  DPD sent/recv: 00000000/00000000
  peer-id: C = US, ST = California, L = Sunnyvale, O = Fortinet, OU = FortiGate, CN =
FGVM02TM2500xxxx, emailAddress = support@fortinet.com
```

<!-- page 3378 -->
Note that the IPsec tunnel is established using port 4500 due to NAT Traversal (NAT-T) detection, and the Branch FortiGate acts as the initiator, thus functioning as IPsec VPN dialup client. **2.** Verify the IPsec Phase 2 tunnel status on either the Branch or HQ using following diagnose command or the command palette (CTRL+P) > CLI diagnostics:

```
Branch # diagnose vpn tunnel list name vpn-client
list all ipsec tunnel in vd 0
------------------------------------------------------
name=vpn-client ver=2 serial=1 198.51.100.41:4500->203.0.113.249:4500 nexthop=203.0.113.1 tun_
id=203.0.113.249 tun_id6=::203.0.113.249 status=up dst_mtu=1200 weight=1
bound_if=3 real_if=3 lgwy=static/1 tun=intf mode=auto/1 encap=none/552 options[0228]=npu frag-
rfc
     run_state=0 role=primary accept_traffic=1 overlay_id=0
proxyid_num=1 child_num=0 refcnt=5 ilast=43039795 olast=43039795 ad=/0
stat: rxp=0 txp=0 rxb=0 txb=0
dpd: mode=on-demand on=1 status=ok idle=20000ms retry=3 count=0 seqno=0
natt: mode=keepalive draft=32 interval=10 remote_port=4500
fec: egress=0 ingress=0
proxyid=vpn-client proto=0 sa=1 ref=2 serial=1
  src: 0:192.168.111.0-192.168.111.255:0
  dst: 0:10.100.99.0-10.100.99.255:0
  SA:
       ref=3 options=30202 type=00 soft=0 mtu=1134 expire=42272/0B replaywin=2048
       seqno=1 esn=0 replaywin_lastseq=00000000 qat=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=42903/43200
  dec: spi=4e2a9b08 esp=aes key=16 4413bc083820d4e3dc1a8a96fd72a784
       ah=sha256 key=32 bc1ffd76e9774f9149f6d7774255e2a4f2efe3f031043019683145465e75b154
  enc: spi=4237b164 esp=aes key=16 14529e0eb279f74acf5cea3ea0d14c53
       ah=sha256 key=32 0ce4b1ff3c7b3b107a4f8a66c5ea76761c2ca7c923855702be9d58b293cb0678
  dec:pkts/bytes=0/0, enc:pkts/bytes=0/0
  npu_flag=00 npu_rgwy=203.0.113.249 npu_lgwy=198.51.100.41 npu_selid=0 dec_npuid=0 enc_
npuid=0
```

<!-- page 3379 -->
Note the decryption, encryption, and authentication keys negotiated in Phase 2 to protect subnets under the `src` and `dst` fields.

**To verify the traffic flow from PC1 to the Finance server:**

**1.** From a PC1 (192.168.111.101), ping the Finance server (10.100.99.101). The ping should be successful.

```
C:\>ping 10.100.99.101
Pinging 10.100.99.101 with 32 bytes of data:
Reply from 10.100.99.101: bytes=32 time=5ms TTL=62
Reply from 10.100.99.101: bytes=32 time=2ms TTL=62
Reply from 10.100.99.101: bytes=32 time=9ms TTL=62
Reply from 10.100.99.101: bytes=32 time=2ms TTL=62
Ping statistics for 10.100.99.101:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 2ms, Maximum = 9ms, Average = 4ms
```

**To verify the traffic flow on the Branch and HQ FortiGate in the GUI:**

**1.** On either FortiGate, go to *Log & Report > Forward Traffic*. **2.** Filter the content using the search bar based on the respective Policy ID.

To make sure that the logs are collected and shown under *Forward Traffic*, set *Log Allowed Traffic* to *All Sessions* in the corresponding firewall policy configured under *Policy & Objects > Firewall Policy*.

**To verify the traffic flow on the Branch and HQ FortiGate in the CLI:**

**1.** Verify traffic on the Branch:

```
Branch # diagnose sniffer packet any 'host 10.100.99.101 and icmp' 4 0 l
Using Original Sniffing Mode
interfaces=[any]
filters=[host 10.100.99.101 and icmp]
2025-01-16 08:37:22.515436 port4 in 192.168.111.101 -> 10.100.99.101: icmp: echo request
2025-01-16 08:37:22.515478 vpn-client out 192.168.111.101 -> 10.100.99.101: icmp: echo request
2025-01-16 08:37:22.520118 vpn-client in 10.100.99.101 -> 192.168.111.101: icmp: echo reply
2025-01-16 08:37:22.520141 port4 out 10.100.99.101 -> 192.168.111.101: icmp: echo reply
```

**2.** Verify traffic on the HQ:

<!-- page 3380 -->

```
HQ # diagnose sniffer packet any 'host 10.100.99.101 and icmp' 4 0 l
Using Original Sniffing Mode
interfaces=[any]
filters=[host 10.100.99.101 and icmp]
2025-01-16 08:37:22.518421 vpn-server in 192.168.111.101 -> 10.100.99.101: icmp: echo request
2025-01-16 08:37:22.518459 port2 out 192.168.111.101 -> 10.100.99.101: icmp: echo request
2025-01-16 08:37:22.518900 port2 in 10.100.99.101 -> 192.168.111.101: icmp: echo reply
2025-01-16 08:37:22.518914 vpn-server out 10.100.99.101 -> 192.168.111.101: icmp: echo reply
```

For more information, see Performing a sniffer trace or packet capture on page 5605. **3.** Optionally, run real time IKE debug using appropriate filters for troubleshooting if the IPsec tunnel does not come up:

```
Branch # diagnose vpn ike log filter rem-addr4 203.0.113.249
Branch # diagnose debug application ike -1
Branch # diagnose debug enable
```

For more information, see VPN IPsec troubleshooting on page 3770.

## FortiClient as dialup client

When FortiGate is configured as a dial-up VPN gateway, remote FortiClient users with dynamic IP addresses can establish secure connections over the Internet to access private resources protected by FortiGate.

This topic demonstrates using the *Remote Access* template on the VPN Wizard to configure FortiClient as a dialup client.

The FortiClient *Secure Internet Access (SIA)* template for the *VPN Wizard* also creates a remote access VPN with the addition of routing all Internet traffic through the FortiGate IPsec VPN tunnel for security inspection. For more information, see Configure FortiClient SIA for IPsec VPN tunnels on page 3400.

### Example

In this example, the FortiGate protects a local network (10.88.0.0/24) that a remote FortiClient user needs to securely access over the Internet using a VPN connection. The FortiGate is configured as a dialup VPN server on port3, and the FortiClient is the dialup IPsec VPN client.

This example uses IKE version 2 over UDP transport. For remote user authentication, a local user is configured to be a part of a local user group on the FortiGate.

<!-- page 3381 -->

Starting with FortiClient 7.4.4, IKEv1 is no longer supported on the client. IKEv1 is now considered a legacy configuration. Also, FortiClient 7.4.4 does not support IPv6. Use FortiClient 7.4.6 or later.

For other authentication methods, see the following topics:

- Add FortiToken multi-factor authentication on page 3391

- Add LDAP user authentication on page 3395

- VPN 2FA with EAP and certificate authentication on page 3426

- SAML-based authentication for FortiClient remote access VPNs on page 3532

Some ISPs may block ESP and UDP ports. Therefore, consider using TCP as Transport. Go to *VPN > VPN Tunnels > Settings* and enable *Allow VPN negotiations over TCP*. Once enabled, dialup VPNs will use *Auto* for *Transport* mode, allowing clients to attempt a UDP connection first before failing over to TCP. For more details, see LDAP authentication with TCP as transport on page 3414.

**To configure IPsec VPN with FortiClient as the dialup client in the GUI:**

**1.** Configure a local user: **a.** Go to *User & Authentication > User Definition* and click *Create New*. **b.** Set the *User Type* to *Local User*, then click *Next*. **c.** Set the *Login Credentials*, then click *Next*:

- *Username*: *vpnuser1*

- *Password*: Enter a suitable password **d.** Disable *Two-factor Authentication*, then click *Next*. **e.** Set *User Account Status* to *Enabled* and disable *User Group*, then click *Submit*. **2.** Configure a local user group: **a.** Go to *User & Authentication > User Groups* and click *Create New*. **b.** Configure the following:

| **Field** | **Value** |
|---|---|
| Name | *vpngroup* |
| Type | *Firewall* |
| Members | *vpnuser1* |

**c.** Click *OK*. For other types of authentication, such as LDAP, PKI, or SAML, see User & Authentication on page 3924. **3.** Go to *VPN > VPN Wizard*. **4.** Enter a name for the VPN in the *Tunnel name* field. In this example, *remote_vpn* **5.** Set *Select a template* to *FortiClient remote access*. **6.** Click *Begin*. **7.** Configure the *VPN tunnel* settings:

<!-- page 3382 -->

| **Field** | **Value** |
|---|---|
| Secure Internet Access (SIA) | *Off* |
| FortiClient management type | *EMS* (default) In most enterprise deployments, EMS is used to manage FortiClients and remote VPN settings. FortiClients managed this way are licensed through EMS. In 8.0 and later, standalone FortiClients can be purchased that are directly licensed through FortiCloud and FortiIdentity Cloud. See VPN with FortiClient Standalone and FortiIdentity Cloud on page 3434. |
| Authentication method | *Pre-shared key* |
| Pre-shared key | Enter a suitable key. The same pre-shared key is used by all remote users on the FortiClient to connect to the dialup VPN. For better security, use a digital certificate instead. |
| IKE | *Version 2* |
| NAT traversal | *Enable* Set *Keepalive frequency* to *10*. |
| EAP peer identification | *EAP identity request* |
| User authentication method | *Phase 1 interface* Select *vpngroup* from the drop-down list. Optionally, if you have multiple user groups configured, select *Inherit* *from policy* and then specify the groups. See Using single or multiple user groups for user authentication on page 3432 for details. |
| DNS Server | *Use System DNS* |

<!-- page 3383 -->

**8.** Click *Next*. **9.** Configure the *Remote endpoint* settings:

| **Field** | **Value** |
|---|---|
| Addressing mode for connected endpoints | *Manual* IPAM is the preferred method. For more information, see Remote access VPNs with IPAM addressing on page 3409. |
| Addresses to assign to connected endpoints | *10.10.2.1-10.10.2.200* |
| Subnet for connected endpoints | *255.255.255.255* |
| Security posture gateway matching | Disable |
| EMS SN verification | Disable |
| **Field** | **Value** |
| Save password | Enable |
| Auto Connect | Disable |
| Always up (keep alive) | Disable |

<!-- page 3384 -->

**10.** Click *Next*. **11.** Configure the *Local FortiGate* settings:

| **Field** | **Value** |
|---|---|
| Incoming interface that binds to tunnel | *WAN (port3)* Disable *Create and add interface to zone*. |
| Local interface | *DMZ (port2)* |
| Local address | *DMZ_network* Click + to create a new address object with *Type* set to *Subnet* and *IP/Netmask* set to *10.88.0.0/24*, if not already configured. |

**12.** Click *Next*. **13.** Review the configuration and, if everything is correct, click *Submit*.

Because internet traffic is not routed through this firewall, the VPN Wizard automatically configures split tunneling. Only traffic destined for the Split address group remote_vpn_split will go through this tunnel.

<!-- page 3385 -->

**To configure IPsec VPN with FortiClient as the dialup client in the CLI:**

**1.** Configure a local user:

```
config user local
    edit "vpnuser1"
        set type password
        set passwd ******
    next
end
```

**2.** Configure a local user group:

```
config user group
    edit "vpngroup"
        set member "vpnuser1"
    next
end
```

**3.** Configure the DMZ (port2) interface that connects to the corporate internal network:

```
config system interface
    edit "port2"
        set vdom "root"
        set ip 10.88.0.254 255.255.255.0
    next
end
```

**4.** Configure the address group for split tunneling:

```
config firewall address
    edit "DMZ_Network"
        set subnet 10.88.0.0 255.255.255.0
    next
end
config firewall addrgrp
    edit "remote_vpn_split"
        set member "DMZ_Network"
    next
end
```

**5.** Configure the WAN interface. The WAN interface is the interface connected to the ISP. It can be configured in static mode (as shown here), DHCP, or PPPoE mode. It is recommended to configure it with a static IP address to ensure that the IPsec VPN configuration on the on the FortiClient stays unchanged if the WAN IP changes on the FortiGate. The IPsec tunnel is established over the WAN interface.

```
  config system interface
     edit "port3"
         set vdom "root"
         set ip 203.0.113.249 255.255.255.0
    next
end
```

<!-- page 3386 -->
**6.** Configure the client address pool. You must create a firewall address to assign an IP address to a VPN client from the address pool.

```
config firewall address
    edit "remote_vpn_range"
        set type iprange
        set start-ip 10.10.2.1
        set end-ip 10.10.2.200
    next
end
```

**7.** Configure the IPsec phase1-interface. PSK is used as the authentication method in this example. Signature authentication is also an option.

```
config vpn ipsec phase1-interface
    edit "remote_vpn"
        set type dynamic
        set interface "port3"
        set ike-version 2
        set peertype any
        set net-device disable
        set mode-cfg enable
        set proposal es128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set dhgrp 20 21
        set eap enable
        set eap-identity send-request
        set wizard-type dialup-forticlient
        set authusrgrp "vpngroup"
        set assign-ip-from name
        set dns-mode auto
        set ipv4-split-include "remote_vpn_split"
        set ipv4-name "remote_vpn_range"
        set save-password enable
        set psksecret *****
    next
end
```

**8.** Configure the IPsec phase2-interface:

```
config vpn ipsec phase2-interface
    edit "remote_vpn"
        set phase1name "remote_vpn"
        set proposal aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305
        set dhgrp 20 21
    next
end
```

<!-- page 3387 -->
**9.** Configure a firewall policy to allow client traffic flow over the IPsec VPN tunnel to the FortiGate’s lan interface:

```
config firewall policy
   edit 1
        set name "inbound"
        set srcintf "remote_vpn"
        set dstintf "port2"
        set action accept
        set srcaddr "remote_vpn_range"
        set dstaddr "DMZ_Network"
        set schedule "always"
        set service "ALL"
        set nat enable
    next
end
```

One or more user groups for user authentication can be configured under a single IPsec VPN tunnel. See Using single or multiple user groups for user authentication on page 3432 for details.

**To configure a VPN directly on the FortiClient:**

**1.** In FortiClient, go to *Remote Access* and click *Add a new connection*. **2.** Set *VPN* to *IPsec VPN* and specify a *Connection Name*. **3.** Set *Remote Gateway* to the FortiGate’s WAN IP address (203.0.113.249). **4.** Set *Authentication Method* to *Pre-Shared Key* and enter the key. **5.** Configure the remaining settings as needed, then click *Save*. **6.** Go to the *Remote Access* tab, select the VPN, and then click *Connect*.

<!-- page 3388 -->

To establish an IPsec tunnel, the Phase 1 and Phase 2 configurations of the dial-up IPsec VPN on FortiGate must precisely match the corresponding settings on FortiClient.

**To verify the tunnel status in the GUI:**

**1.** On the FortiGate, go to *Dashboard > Network Monitor > VPN*. **2.** Find the new tunnel, *remote_vpn_0* in this example.

<!-- page 3389 -->

Successfully established dialup IPsec VPN tunnels are displayed using a parent name followed by an index, creating a structured and organized association with the parent tunnel. For example, the parent name *remote_vpn* results in tunnel names such as *remote_vpn_0*, *remote_* *vpn_1*, and so on.

**3.** Hover the cursor over the tunnel name to see additional details.

**To verify the tunnel status:**

**1.** Verify the IPsec Phase 1 tunnel status on the FortiGate, either using the CLI or the Command palette (CTRL+P) > CLI diagnostics:

```
# diagnose vpn ike gateway list name remote_vpn_0
vd: root/0
name: remote_vpn_0
version: 2
interface: port3 5
addr: 203.0.113.249:4500 -> 198.51.100.2:61978
tun_id: 10.10.2.1/::10.0.0.3
remote_location: 0.0.0.0
network-id: 0
transport: UDP
created: 496s ago
eap-user: vpnuser1
2FA: no
peer-id: 198.51.100.2
peer-id-auth: no
FortiClient UID: 9A016B5A6E914B42AD4168C066EB04CA
assigned IPv4 address: 10.10.2.1/255.255.255.255
nat: me peer
pending-queue: 0
PPK: no
IKE SA: created 1/1
                     established 1/1
                                      time 7880/7880/7880 ms
IPsec SA: created 1/1
                       established 1/1
                                        time 20/20/20 ms
  id/spi: 21718 0fd2b81ac558640c/66ea3061dc95301d
  direction: responder
  status: established 496-488s ago = 7880ms
  proposal: aes256-sha256
  child: no
  SK_ei: e88f1ac99983dd5f-08e807aeb605a06f-ddcbde523c652452-b7bf877a8ef9020e
  SK_er: f57903b04ab2e9a2-da36555aada93571-0d0343dd4bee6e89-f69d2394c415ae6e
  SK_ai: b2a1d56be7354fa1-2d761f2f3027c3ca-ae20e2f2a322d1f2-57d878b39febe294
  SK_ar: c2448f95a13ace5d-b6aa2f93f78f6f6c-6c3af0a16d221264-bebb43fa1897938f
  PPK: no
  message-id sent/recv: 0/6
  QKD: no
  PQC-KEM (IKE): no
  PQC-KEM (all IPsec): no
  lifetime/rekey: 86400/85641
  DPD sent/recv: 00000000/00000000
  peer-id: 198.51.100.2
```

<!-- page 3390 -->
Note that FortiGate acts as the responder, establishes the IKEv2 VPN tunnel with remote FortiClient user with IP 198.51.100.2 over UDP NAT-T port 4500 on its port3 interface, and dynamically assigns a VPN IP of 10.10.2.1 to FortiClient endpoint. The authenticated username is also displayed in the `eap-user` field. **2.** Verify the IPsec Phase 2 tunnel status on the FortiGate:

```
# diagnose vpn tunnel list name remote_vpn_0
list all ipsec tunnel in vd 0
------------------------------------------------------
name=remote_vpn_0 ver=2 serial=8 203.0.113.249:4500->198.51.100.2:61978 nexthop=203.0.113.3
tun_id=10.10.2.1 tun_id6=::10.0.0.3 status=up dst_mtu=1500 weight=1 country=ZZ
bound_if=5 real_if=5 lgwy=static/1 tun=intf mode=dial_inst/3 encap=none options[0x23a8]=npu
rgwy-chg rport-chg frag-rfc
                             run_state=0 role=primary accept_traffic=1 overlay_id=0
parent=remote_vpn index=0
proxyid_num=1 child_num=0 refcnt=6 ilast=1 olast=44059296 ad=/0
stat: rxp=369 txp=0 rxb=29687 txb=0
dpd: mode=on-demand on=1 status=ok idle=20000ms retry=3 count=0 seqno=0
natt: mode=keepalive draft=0 interval=10 remote_port=61978
fec: egress=0 ingress=0
proxyid=remote_vpn proto=0 sa=1 ref=2 serial=1 add-route
  src: 0:0.0.0.0-255.255.255.255:0
  dst: 0:10.10.2.1-10.10.2.1:0
  SA:
       ref=3 options=20682 type=00 soft=0 mtu=1422 expire=42480/0B replaywin=2048
       seqno=1 esn=0 replaywin_lastseq=00000171 qat=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=43189/43200
  dec: spi=4237d1be esp=aes key=32
28080aad5adb7d3c766c5be609c355e2a8be09d4f80793be7cd2aa0291d5a5a5
       ah=sha256 key=32 77e0869053c451223f138ba2f8b9f53b6a319cd13e1486de90f5b3b86be62715
  enc: spi=476588dc esp=aes key=32
87a2d4ff73c053e5f8c528a14ec12914fb5f7f5f3737f8b6db70f28f4aef7047
       ah=sha256 key=32 73cfdadc0fdf96b844d67d9a49f30944043134be7e14dd054fca7295cf32c194
  dec:pkts/bytes=369/29687, enc:pkts/bytes=0/0
  npu_flag=00 npu_rgwy=0.0.0.0:0 npu_lgwy=0.0.0.0:0 npu_selid=0
  dec_npuid=0 enc_npuid=0 dec_engid=-1 enc_engid=-1 dec_saidx=-1 enc_saidx=-1
```

<!-- page 3391 -->
Note the decryption, encryption, and authentication keys negotiated in Phase 2 to protect subnets under the src and dst fields. FortiOS also automatically adds the dynamically assigned VPN IP of 10.10.2.1 to its traffic selectors for dialup tunnel remote_vpn_0.

**To verify traffic through the IPsec tunnel:**

**1.** 1. On the remote FortiClient user, initiate ICMP traffic to a machine in the 10.88.0.0/24 network and verify that traffic goes through:

```
# ping 10.88.0.7
Pinging 10.88.0.7 with 32 bytes of data:
Reply from 10.88.0.7: bytes=32 time=2ms TTL=63
Reply from 10.88.0.7: bytes=32 time=2ms TTL=63
```

**2.** On FortiGate, run a sniffer trace for ICMP packets destined to 10.88.0.7:

```
# diagnose sniffer packet any 'host 10.88.0.7' 4 0 l
Using Original Sniffing Mode
interfaces=[any]
filters=[host 10.88.0.7]
2026-04-13 12:08:17.297621 remote_vpn in 10.10.2.1 -> 10.88.0.7: icmp: echo request
2026-04-13 12:08:17.297733 port2 out 10.88.0.254 -> 10.88.0.7: icmp: echo request
2026-04-13 12:08:17.298459 port2 in 10.88.0.7 -> 10.88.0.254: icmp: echo reply
2026-04-13 12:08:17.298487 remote_vpn out 10.88.0.7 -> 10.10.2.1: icmp: echo reply
```

The ICMP request packets are received on remote_vpn_0 tunnel interface and routed to the port2 interface. ICMP reply packets are received on the port2 interface and routed back out on remote_vpn_0 tunnel interface. For more information, see Performing a sniffer trace or packet capture on page 5605. **3.** Optionally, run real time IKE debug using appropriate filters for troubleshooting if the IPsec tunnel does not come up:

```
# diagnose vpn ike log filter rem-addr4 198.51.100.2
# diagnose debug application ike -1
# diagnose debug enable
```

For more information, see VPN IPsec troubleshooting on page 3770.

## Add FortiToken multi-factor authentication

This configuration adds multi-factor authentication (MFA) to the FortiClient dialup VPN configuration (FortiClient as dialup client on page 3380). It uses one of the two free mobile FortiTokens that is already installed on the

<!-- page 3392 -->

FortiGate.

For large number of users, it is recommended to use FortiAuthenticator for user and identity management. Also consider FortiIdentity Cloud for mass deployments of mobile tokens. FortiGates with FortiCare Premium or FortiCare Elite has 3 free seats to FortiIdentity Cloud. See FortiCloud Subscriptions for details.

**To configure MFA using the GUI:**

**1.** Edit the user: **a.** Go to *User & Authentication > User Definition* and edit local user *vpnuser1*. **b.** Enable *Two-factor Authentication*. **c.** For *Authentication Type*, click *FortiToken* and select one mobile *Token* from the list. **d.** Enter the user's *Email Address*. **e.** Enable *Send Activation Code* and select *Email*.

<!-- page 3393 -->

**f.** Click *OK*. **2.** Activate the mobile token. When a FortiToken is added to user *vpnuser1*, an email is sent to the user's email address. Follow the instructions to install your FortiToken mobile application on your device and activate your token.

**To configure MFA using the CLI:**

**1.** Edit the user and user group:

```
config user local
    edit "vpnuser1"
        set type password
        set two-factor fortitoken
        set fortitoken <select mobile token for the option list>
        set email-to <user's email address>
        set passwd <user's password>
    next
end
```

<!-- page 3394 -->
**2.** Activate the mobile token. When a FortiToken is added to user *vpnuser1*, an email is sent to the user's email address. Follow the instructions to install your FortiToken mobile application on your device and activate your token.

**To verify the connection:**

**1.** On the FortiClient, go to *Remote Access* and find the VPN tunnel to connect. **2.** Click *Connect*. **3.** When prompted, enter the username and password. **4.** On the next screen, when prompted for your FortiToken code, locate the code on your FortiToken Mobile app and enter the code.

**5.** Click *Connect*. **6.** Once connected, go to the *FortiGate > Dashboard > Network Monitor > VPN*. The user will be shown in the *Member* column. There will not be any warning icon indicating the need for 2FA.

<!-- page 3395 -->

**7.** In the debug command `diagnose vpn ike gateway list`, confirm that the `2FA` field displays `Yes`:

```
# diagnose vpn ike gateway list
vd: root/0
name: remote_vpn_0
version: 2
interface: port3 5
addr: 203.0.113.249:4500 -> 198.51.100.2:49720
tun_id: 10.10.2.1/::10.0.0.5
remote_location: 0.0.0.0
network-id: 0
transport: UDP
created: 443s ago
eap-user: vpnuser1
2FA: yes
peer-id: 198.51.100.2
peer-id-auth: no
FortiClient UID: 9A016B5A6E914B42AD4168C066EB04CA
assigned IPv4 address: 10.10.2.1/255.255.255.255
```

## Add LDAP user authentication

This configuration adds LDAP user authentication to the FortiClient dialup VPN configuration (FortiClient as dialup client on page 3380). You must have already generated and exported a CA certificate from your AD server.

Since IPsec uses IKEv2 by default, the FortiClient must utilize EAP-TTLS for authenticating against the FortiGate and the LDAPS authentication server. This requires FortiClient running 7.4.3 or later, and configurations synchronized from FortiClient EMS.

This example demonstrates the EMS configurations needed to configure the Remote Access profile.

For a complete end-to-end configuration with options to configure VPN over TCP, see LDAP authentication with TCP as transport on page 3414.

**To configure LDAP user authentication using the GUI:**

**1.** Import the CA certificate into FortiGate: **a.** Go to *System > Certificates*. If the *Certificates* option is not visible, enable it in *Feature Visibility*. See Feature visibility on page 4435 for details. **b.** Click *Import > CA Certificate*. **c.** Set *Type* to *File*. **d.** Click *Upload* then find and select the certificate file.

<!-- page 3396 -->

**e.** Click *OK*. The CA certificate now appears in the list of *External CA Certificates*. In this example, it is called *CA_* *Cert_1*. **f.** Optionally, rename the system generated *CA_Cert_1* to something more descriptive:

```
config vpn certificate ca
    rename CA_Cert_1 to LDAPS-CA
end
```

**2.** Configure the LDAP user: **a.** Go to *User & Authentication > LDAP Servers* and click *Create New*. **b.** Set *Name* to *ldaps-server* and specify *Server IP/Name*. **c.** Specify *Common Name Identifier* and *Distinguished Name*. **d.** Set *Bind Type* to *Regular*. **e.** Specify *Username* and *Password*. **f.** Set *Protocol* to *LDAPS*. **g.** Enable *Certificate* and select *LDAPS-CA* from the list. **h.** Optionally, enable *Server identity check* if you need to verify the server domain name/IP address against the server certificate. **i.** Click *Test Connectivity*. The *Connection status* should change to *Successful*.

<!-- page 3397 -->

**j.** Click *OK*. **3.** Add the LDAP user to the user group: **a.** Go to *User & Authentication > User Groups* and edit the *vpngroup* group. **b.** In *Remote Groups*, click *Add* to add the *ldaps-server* remote server. **c.** Click *OK*.

**To configure LDAP user authentication using the CLI:**

**1.** Import the CA certificate using the GUI. **2.** Configure the LDAP user:

```
config user ldap
    edit "ldaps-server"
        set server "10.88.0.1"
        set server-identity-check disable
        set cnid "sAMAccountName"
        set dn "dc=fortiad,dc=info"
        set type regular
        set username "fortiad\\Administrator"
        set password ENC **********
        set secure ldaps
        set ca-cert "LDAPS-CA"
        set port 636
    next
end
```

<!-- page 3398 -->
**3.** Add the LDAP user to the user group:

```
config user group
    edit "vpngroup"
        append member "ldaps-server"
    next
end
```

**To configure the Remote Access profile from EMS:**

**1.** On FortiClient EMS, navigate to *Endpoint Profiles > Remote Access* and click *Edit* on the *Default* endpoint profile. **2.** Under *VPN Tunnels*, click *Add Tunnel*. **3.** Set *VPN type* as *Manual*. **4.** Click *Next*. **5.** Under *Basic Settings*, enter the following:

| **Field** | **Value** |
|---|---|
| **Name** | *Corp_remote* |
| **Remote Gateway** | *203.0.113.249* |
| **Authentication Method** | *Pre-shared Key* |
| **Pre-Shared Key** | Enter pre-shared key that was configured on FortiGate’s dialup VPN configuration. |
| **Prompt for Username** | *Enabled* |

**6.** Click *VPN Settings*, enter the following:

| **Field** | **Value** |
|---|---|
| **IKE** | *Version 2* |
| **Address Assignment** | *Mode Config* |
| **Encapsulation** | *IKE UDP Port* |
| **IKE TCP Port** | *500* |

**7.** Click *Phase 1*, enter the following details:

<!-- page 3399 -->

| **Field** | **Value** |
|---|---|

> **IKE Proposal**

| **Encryption,** **Authentication** | *AES128, SHA256* |
|---|---|
| **Encryption,** **Authentication** | *AES256, SHA256* |

| **DH Groups** | *20, 21* |
|---|---|
| **Key Life** | *86400* |
| **EAP Authentication Method** | *EAP-TTLS* |
| **Dead Peer Detection** | *Enable* |
| **NAT Traversal** | *Enable* |

**8.** Click *Phase 2*, enter the following details:

| **Field** | **Value** |
|---|---|

> **IKE Proposal**

| **Encryption,** **Authentication** | *AES128, SHA256* |
|---|---|
| **Encryption,** **Authentication** | *AES256, SHA256* |

| **DH Groups** | *20* |
|---|---|
| **Key Life** | *43200* |
| **Enable Replay Detection** | *Enable* |
| **Enable Perfect Forward** **Secrecy (PFS)** | *Enable* |

**9.** Click *Save* to save the VPN Tunnel configuration. **10.** Click *Save* to save *Remote Access* endpoint profile.

**To verify the connection:**

**1.** On the FortiClient, go to *Remote Access* and find the VPN tunnel Corp_remote to connect. **2.** Click *Connect*. **3.** When prompted, enter the LDAP username and password. **4.** Once connected, go to the *FortiGate > Dashboard > Network Monitor > VPN*. The LDAP user will be shown in the *Member* column:

**5.** In the debug command `diagnose vpn ike gateway list`, the `eap-user` field displays the LDAP user name:

<!-- page 3400 -->

```
# diagnose vpn ike gateway list
vd: root/0
name: remote_vpn_0
version: 2
interface: port3 5
addr: 203.0.113.249:4500 -> 198.51.100.2:58861
tun_id: 10.10.2.1/::10.0.0.6
remote_location: 0.0.0.0
network-id: 0
transport: UDP
created: 1048s ago
eap-user: tsmith
2FA: no
peer-id: 198.51.100.2
peer-id-auth: no
FortiClient UID: 9A016B5A6E914B42AD4168C066EB04CA
assigned IPv4 address: 10.10.2.1/255.255.255.255
```

## Configure FortiClient SIA for IPsec VPN tunnels

The FortiClient *Secure Internet Access (SIA)* template for the *VPN Wizard* enables the configuration of a remote access IPsec VPN to ensure all FortiClient traffic is routed through the FortiGate IPsec VPN tunnel for security inspection. The template allows administrators to select the desired security profile, including certificate or deep inspection, and configure policies to block access to botnet and C&C servers. Additionally, it provides an option to allow remote VPN users access to specified local subnets and local interfaces.

Typical deployment scenarios can be broken down into these topologies:

In the first use case, port2 acts as the VPN Gateway interface as well as the shared WAN interface. Therefore, when VPN is established, a policy needs to be created to allow traffic from the VPN interface to port2.

In the second use case, port3 acts as a dedicated VPN Gateway interface. Traffic entering the VPN interface will egress on port2 which is the acting shared WAN.

The following example uses the second use case.

<!-- page 3401 -->

**To configure IPsec VPN with FortiClient as the dialup client in the GUI:**

**1.** Configure a user and user group: **a.** Go to *User & Authentication > User Definition* and create a user. See Users on page 3925 for different types of users. **b.** Go to *User & Authentication > User Groups* and create a user group with the new user added as a member. See User groups on page 3927. **2.** Go to *VPN > VPN Wizard* and configure the tunnel settings: **a.** Enter a VPN *Tunnel name*. **b.** For *Select a template*, select *FortiClient remote access*. **c.** Click *Begin*. **3.** Configure the following *VPN tunnel* settings: **a.** Set *Secure Internet Access (SIA)* to *On*. **b.** Set *Authentication method* to *Pre-shared key*. **c.** Enter the *Pre-shared key*. **d.** Set *IKE* to *Version 2*. **e.** For *User authentication method*, select *Phase 1 interface*.

One or more user groups for user authentication can be configured under a single IPsec VPN tunnel. See Using single or multiple user groups for user authentication on page 3432 for details.

**f.** Click *Next*. **4.** Configure the following *Remote endpoint* settings:

<!-- page 3402 -->

**a.** In Address mode, the default is *IPAM*. To use this option, IPAM must be enabled and a subnet must be assigned, then you can configure the *Network size* and *Subnet for connected endpoints* according to the number of remote endpoints. Alternatively, change the Address mode to *Manual*. Configure *Addresses to assign to connected* *endpoints* by entering the client address range manually. Enter the *Subnet* for connected endpoints. **b.** Enable *FortiClient settings* as needed:

| **Field** | **Description** |
|---|---|
| Security posture gateway matching | A tunnel connection will only be established when the endpoint is matched by a security posture tag. See Enforcing security posture verification before dial-up VPN connection on page 3581. |
| EMS SN verification | Enable/disable verification of EMS serial number. Requires both the FortiGate and FortiClient endpoints must be connected to the same FortiClient EMS. See Enhancing IPsec security using EMS SN verification on page 3555. |
| Save password | Enable/disable saving username and password on VPN clients. |
| Auto Connect | Enable/disable allowing the VPN client to bring up the tunnel when there is no traffic. |
| Always up (keep alive) | Enable/disable allowing the VPN client to keep the tunnel up when there is no traffic. |

**c.** Click *Next*. **5.** Configure the following *Local FortiGate* and *Secure Internet Access (SIA)* settings:

<!-- page 3403 -->

**a.** From the *Incoming interface that binds to tunnel* dropdown list, select the port. This port may be your WAN interface, or a dedicated interface designated for establishing the IPsec tunnel on. **b.** Enable *Local subnets that remote endpoints can access*. **c.** Set the *Local interface* and *Local Address*. **d.** From the *Shared WAN* dropdown list, select WAN interface. This interface can also be the same interface used for establishing the IPsec tunnel if your internet access is through it. **e.** Enable the other *Secure Internet Access (SIA)* fields, as needed.

The *Block external feeds* field is an optional feature that allows you to block specific external feeds. After enabling the field, select an *Address External Feed* or *Dynamic* *Address* option to proceed.

**f.** Enable the required *Security Profiles*. These profiles protect the internet traffic that is passing through the SIA connection.

**g.** Click *Next*. **6.** Click *Submit*.

<!-- page 3404 -->

The VPN wizard creates three policies:

- *Remote to local policy* allows traffic to the local subnet without any inspection.

- *Botnet deny policy* blocks any internet traffic to Botnet and C&C server destinations.

- *Internet Access Policy* applies the Security Profiles to the Secure Internet Access policy.

**To configure IPsec tunnels for FortiClient Secure Internet Access (SIA) in the CLI:**

**1.** Configure the user and user group:

```
config user local
    edit "vpnuser1"
        set type password
        set passwd ********
    next
end
config user group
    edit "vpngroup"
        set member "vpnuser1"
    next
end
```

**2.** Configure the LAN interface, such as port1:

```
config system interface
    edit "port1"
        set vdom "root"
        set ip 192.168.5.4 255.255.255.0
    next
end
config firewall address
    edit "local_subnet_1"
        set subnet 192.168.5.0 255.255.255.0
    next
end
config firewall addrgrp
    edit "local_network"
        set member "local_subnet_1"
    next
end
```

<!-- page 3405 -->
**3.** Configure the WAN interface for establishing the IPsec tunnel. Additionally, configure a separate WAN interface for internet access if applicable. If both functions use the same interface, configure only that single interface. **a.** Configure the interface on which the IPsec tunnel is established:

```
config system interface
    edit "port3"
        set vdom "root"
        set ip 172.16.200.4 255.255.255.0
    next
end
```

**b.** Configure the interface on which Internet access is enabled:

```
config system interface
    edit "port2"
        set vdom "root"
        set ip 172.17.200.4 255.255.255.0
    next
end
```

**4.** Configure the client address pool:

```
config firewall address
    edit "client_range"
        set type iprange
        set comment "VPN client range"
        set start-ip 10.10.2.1
        set end-ip 10.10.2.200
    next
end
```

**5.** Configure the IPsec Phase 1 interface:

```
config vpn ipsec phase1-interface
    edit "SIA"
        set type dynamic
        set interface "port3"
        set ike-version 2
        set peertype any
        set mode-cfg enable
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set dhgroup 20 21
        set eap enable
        set authusrgrp "vpngroup"
        set assign-ip-from name
        set ipv4-start-ip 10.10.2.1
        set ipv4-end-ip 10.10.2.200
        set dns-mode auto
        set eap-identity send-request
        set save-password enable
        set psksecret ********
        set transport auto
    next
end
```

<!-- page 3406 -->
One or more user groups for user authentication can be configured under a single IPsec VPN tunnel. See Using single or multiple user groups for user authentication on page 3432 for details.

**6.** Configure the IPsec Phase 2 interface:

```
config vpn ipsec phase2-interface
    edit "SIA"
        set phase1name "SIA"
        set dhgroup 20 21
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm
chacha20poly1305
    next
end
```

**7.** Configure the firewall policy to allow client traffic to flow over the IPsec VPN tunnel:

```
config firewall policy
    edit 1
        set name "vpn_SIA_local_allow"
        set srcintf "SIA"
        set dstintf "port1"
        set action accept
        set srcaddr "SIA_range"
        set dstaddr "local_network"
        set schedule "always"
        set service "ALL"
        set nat enable
    next
    edit 2
        set name "vpn_SIA_botnet_deny"
        set srcintf "SIA"
        set dstintf "port2"
        set srcaddr "all"
        set internet-service enable
        set internet-service-name "Botnet-C&C.Server"
        set schedule "always"
        set logtraffic all
    next
    edit 3
        set name "vpn_SIA_utm_allow"
        set srcintf "SIA"
        set dstintf "port2"
        set action accept
        set srcaddr "SIA_range"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set av-profile "default"
        set webfilter-profile "default"
        set dnsfilter-profile "default"
        set file-filter-profile "default"
        set ips-sensor "default"
        set application-list "default"
        set logtraffic all
        set nat enable
    next
end
```

<!-- page 3407 -->
**8.** Configure the FortiClient to connect to IPsec tunnel using the IP address configured on port 3. Review the IPsec tunnel details using CLI once it establishes:

```
# diagnose vpn ike gateway
list
vd: root/0
name: SIA_0
version: 2
interface: port3 7
addr: 172.16.200.4:500 -> 172.16.200.242:500
tun_id: 10.10.2.1/::10.0.0.3
remote_location: 0.0.0.0
network-id: 0
transport: UDP
created: 119s ago
eap-user: userc
2FA: no
peer-id: 172.16.200.242
peer-id-auth: no
FortiClient UID: 6108A9179A5C40D7BD57504E15114C1F
assigned IPv4 address: 10.10.2.1/255.255.255.255
pending-queue: 0
PPK: no
IKE SA: created 1/1
                     established 1/1
                                      time 20/20/20 ms
IPsec SA: created 1/1
                       established 1/1
                                        time 0/0/0 ms
  id/spi: 1 f5244df351756ec7/8183f1f8f03b9f05
  direction: responder
  status: established 119-119s ago = 20ms
  proposal: aes256-sha256
  child: no
  SK_ei: 1d527193fb58b2dd-7019c0a5270cd57c-37e49e110ca64975-072b54563e4c1556
  SK_er: 4b393c9433147a16-eb5f2232fc46af80-bdfa28048275f780-7e7f0bf6da06db2c
  SK_ai: 98ed685e72dfd297-a049598cde672f86-e1e65682148cbe5b-ad6ceca024fcced4
  SK_ar: 655ee500ab17ed12-6fdb69e82ac827ee-21943cd3f206b69a-9e81df2b21ee0aab
  PPK: no
  message-id sent/recv: 0/29
  QKD: no
  PQC-KEM (IKE): no
  PQC-KEM (all IPsec): no
  lifetime/rekey: 86400/86010
  DPD sent/recv: 00000000/00000000
  peer-id: 172.16.200.242
```

<!-- page 3408 -->
**9.** Review the tunnel information:

```
# diagnose vpn tunnel
list
list all ipsec tunnel in vd 0
------------------------------------------------------
name=SIA ver=2 serial=3 172.16.200.4:0->0.0.0.0:0 nexthop= tun_id=10.0.0.2 tun_id6=::10.0.0.2
status=up dst_mtu=0 weight=1
bound_if=7 real_if=0 lgwy=static/1 tun=intf mode=dialup/2 encap=none/552 options[0228]=npu
frag-rfc
          role=primary accept_traffic=1 overlay_id=0
proxyid_num=0 child_num=1 refcnt=3 ilast=42968340 olast=42968340 ad=/0
stat: rxp=681 txp=0 rxb=92088 txb=0
dpd: mode=on-demand on=0 status=ok idle=20000ms retry=3 count=0 seqno=0
natt: mode=none draft=0 interval=0 remote_port=0
fec: egress=0 ingress=0
------------------------------------------------------
name=SIA_0 ver=2 serial=4 172.16.200.4:0->172.16.200.242:0 nexthop= tun_id=10.10.2.1 tun_
id6=::10.0.0.3 status=up dst_mtu=0 weight=1
bound_if=7 real_if=0 lgwy=static/1 tun=intf mode=dial_inst/3 encap=none/74408 options
[122a8]=npu rgwy-chg frag-rfc
                               run_state=0 role=primary accept_traffic=1 overlay_id=0
parent=SIA index=0
proxyid_num=1 child_num=0 refcnt=5 ilast=0 olast=42968340 ad=/0
stat: rxp=681 txp=0 rxb=92088 txb=0
dpd: mode=on-demand on=1 status=ok idle=20000ms retry=3 count=0 seqno=0
natt: mode=none draft=0 interval=0 remote_port=0
fec: egress=0 ingress=0
proxyid=SIA proto=0 sa=1 ref=2 serial=1 add-route
  src: 0:0.0.0.0-255.255.255.255:0
  dst: 0:10.10.2.1-10.10.2.1:0
  SA:
       ref=4 options=6a6 type=00 soft=0 mtu=1280 expire=43058/0B replaywin=2048
       seqno=1 esn=0 replaywin_lastseq=00000003 qat=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=43186/43200
  dec: spi=731984eb esp=aes key=16 cff89f9d407cb6e89f385a3cc92d1d2f
       ah=sha1 key=20 aaa09fadca2939fab551eaf1a7c79889ec6f1fb5
  enc: spi=15ee0fee esp=aes key=16 73f1af3bebd239e395aa42fe7e6a9687
       ah=sha1 key=20 814b04456e1f04eb8c6fadd057b54baa3dab47fa
  dec:pkts/bytes=3/120, enc:pkts/bytes=0/0
  npu_flag=02 npu_rgwy=172.16.200.242 npu_lgwy=172.16.200.4 npu_selid=1 dec_npuid=1 enc_
npuid=0
```

<!-- page 3409 -->
## Remote access VPNs with IPAM addressing

The VPN wizard for creating remote access and SIA tunnels defaults to using IPAM for addressing, instead of manually entering the client IP range. When IPAM is not enabled, an option is displayed in the wizard to enable it and to assign basic IPAM parameters. Once enabled, administrators only need to select a network size in order to automatically assign a block of addresses from the IPAM address pool to the VPN clients.

### Example 1

In this example, we enable IPAM and assign a default block of addresses for use by IPAM. Using the Remote Access VPN Wizard, we create the VPN settings and reserve a 256 address block for VPN client address assignments. IPAM automatically assigns the address range with 256 addresses from the default address block. This simplifies the role of the admin in reserving and defining an address range manually for client endpoints.

**To enable IPAM and IPAM Subnet in the GUI:**

**1.** Go to *Network > IPAM > IPAM Settings*. **2.** Set *Status* to *Enabled*. **3.** Click *OK*. **4.** Go to the *IPAM Subnets* tab. **5.** Define a subnet to allow IPAM to assign addresses from, for example 172.31.0.0 255.255.0.0. **6.** Click *OK*.

**To configure an IPsec tunnel from template in the GUI:**

**1.** Go to *VPN > VPN Wizard*. **2.** Enter a *Tunnel name* and select *FortiClient remote access*, then click *Begin*. **3.** Set *Secure Internet Access (SIA)* to *Off* and *FortiClient management type* to *EMS*. **4.** Set *Authentication method* to *Pre-shared key* and enter the *Pre-shared key*. **5.** Set *User authentication method* to *Phase 1 interface* and select a user group.

<!-- page 3410 -->

**6.** Click *Next*. *Addressing mode for connected endpoints* is set to *IPAM* by default. If IPAM was not previously enabled, an option *Edit IPAM Settings* is shown. **7.** Set the *Network size*. This will reserve a range of addresses in the IPAM address range for VPN clients.

**8.** Leave *Subnet for connected endpoints* as is, and click *Next*. **9.** Set the *Incoming interface that binds to tunnel*, *Local interface*, and *Local Address*.

<!-- page 3411 -->

**10.** Click *Next*.

**11.** Review the settings, then click *Submit*.

**To enable IPAM and IPAM Subnet in the CLI:**

```
config system ipam
    set status enable
    config pools
        edit "default-pool"
            set subnet 172.31.0.0 255.255.0.0
        next
    end
end
```

<!-- page 3412 -->
**To configure an IPsec tunnel in the CLI:**

```
config vpn ipsec phase1-interface
    edit "ipam_tunnel"
        set type dynamic
        set interface "port1"
        set ike-version 2
        set peertype any
        set net-device disable
        set mode-cfg enable
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set comments "VPN: ipam_tunnel -- Created by VPN wizard"
        set dhgrp 20 21
        set eap enable
        set eap-identity send-request
        set wizard-type dialup-forticlient
        set authusrgrp "local-group"
        set assign-ip-from name
        set dns-mode auto
        set ipv4-split-include "ipam_tunnel_split"
        set ipv4-name "ipam_tunnel_range"
        set save-password enable
        set psksecret PLAIN "0x313233343536"
    next
end
config vpn ipsec phase2-interface
    edit "ipam_tunnel"
        set phase1name "ipam_tunnel"
        set proposal aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305
        set dhgrp 20 21
        set comments "VPN: ipam_tunnel -- Created by VPN wizard"
    next
end
config firewall address
    edit "ipam_tunnel_range"
        set type ipam
        set comment "VPN: ipam_tunnel -- Created by VPN wizard"
        set subnet 172.31.0.0 255.255.255.0
    next
end
config firewall policy
    edit 1
        set srcintf "any"
        set dstintf "any"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set nat enable
    next
    edit 2
        set name "vpn_ipam_tunnel_local_allow"
        set srcintf "ipam_tunnel"
        set dstintf "port9"
        set action accept
        set srcaddr "ipam_tunnel_range"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set nat enable
        set comments "VPN: ipam_tunnel -- Created by VPN wizard"
    next
end
```

<!-- page 3413 -->
The firewall address type is set to `ipam`, see IPAM firewall address on page 2332.

### Example 2: Extending the VPN for IPv6

Building on Example 1 on page 3409, you can add an IPv6 pool to IPAM, create a rule to map that pool to a tunnel address object, and configure a firewall IPv6 address object for this subnet. The existing tunnel can then assign IPv6 addresses from that pool alongside its IPv4 range for dual-stack VPN clients.

Creating and editing IPv6 subnets and rules is supported in the CLI only.

**To add an IPv6 pool and rule to IPAM:**

```
config system ipam
    config pool6
        edit "1"
            set subnet 2001:1::/48
            config exclude
                edit 1
                    set exclude-subnet 2001:1:0:2::/64
                next
                edit 2
                    set exclude-subnet 2001:1:0:5::/64
                next
            end
        next
    end
    config rule
        edit "IPv6 rule"
            set item-type address
            set item-name "IPsec_tunnel_v6_range"
            set device "*"
            set vdom "*"
            set pool6 "1"
        next
    end
end
```

<!-- page 3414 -->
**To create an IPv6 firewall address with the IPAM type:**

```
config firewall address6
    edit "2001:1::0"
        set type ipam
        set ip6 2001:1:0:3::/64
    next
end
```

**To extend the existing tunnel for IPv6:**

```
config vpn ipsec phase1-interface
    edit "IPsec_tunnel_v6"
        set ipv6-name "2001:1::0"
    next
end
```

**To verify:**

**1.** Confirms that the tunnel has assigned both an IPv4 and IPv6 address to the client:

```
# diagnose vpn ike gateway list
vd: root/0
name: ipam_tunnel
version: 2
[...]
tun_id: 172.31.0.254/2001:1:0:3::
assigned IPv4 address: 172.31.0.254/255.255.255.255
assigned IPv6 address: 2001:1:0:3::/128
[...]
```

**2.** Confirms the IPv6 address is drawn from the IPAM pool:

```
# diagnose sys ipam list entries ipv6
Entries: (sn, vdom, item-type, item, subnet, conflict)
  IPAM Entries:
  FG4H1FT922900569 root firewall.address6 2001:1::0 2001:1:0:3::/64
```

## LDAP authentication with TCP as transport

### EAP-TTLS for LDAP based user authentication in IKEv2

When configuring IPsec VPNs, the user authentication mechanism used depends on the IKE version in use:

<!-- page 3415 -->

- IKE version 1 uses XAUTH (Extended Authentication) for user authentication.

- IKE version 2 uses EAP (Extensible Authentication Protocol) for user authentication.

XAUTH in IKEv1 natively supports LDAP based user authentication. In IKEv2, LDAP based user authentication is not directly supported through all EAP methods. To authenticate users against an LDAP server in IKEv2, you must use EAP-TTLS (Tunneled Transport Layer Security). EAP-TTLS allows credentials to be securely transmitted between FortiClient and FortiGate over a TLS tunnel, ensuring secure user authentication.

EAP-TTLS configuration is supported on FortiClient EMS and FortiClient version 7.4.3 and later, see EAP-TTLS support for IPsec VPN.

Both FortiClient and FortiClient EMS must be running compatible versions to enable this functionality, see EMS Compatibility chart.

### Transport options: UDP, TCP or Auto mode

Different options can be selected between transport methods such as UDP, TCP, or Auto mode for IKE negotiation and encapsulation of ESP packets.

Traditionally, dial-up IPsec VPNs use UDP as the transport protocol for IKE negotiations and encrypted traffic. IPsec VPNs can now operate over TCP, providing greater flexibility and compatibility in restrictive network environments. Using TCP as transport is beneficial in scenarios where ISPs, firewalls, or proxy servers only allow inbound and outbound TCP traffic and block UDP traffic. You can also specify a custom TCP port for IPsec communication for both FortiGate and FortiClient. For details on configuring a custom TCP port on FortiClient, see IPsec VPN over TCP. For details on configuring a custom TCP port on FortiGate, see Dialup IPsec VPN using custom TCP port on page 3568.

Requirements for using TCP as transport:

- IKE version 2

- FortiClient version 7.4.1 or later, that supports TCP as transport

VPN over TCP can be enabled on a per-VDOM basis. When configured, a dialup VPN tunnel defaults to Auto mode. In Auto mode, IKE initially uses UDP encapsulation. If the UDP connection fails to establish within the defined time threshold, it uses TCP encapsulation as fallback.

**To configure the transport mode in the GUI:**

**1.** Go to *VPN > VPN Tunnels > Settings*. **2.** Enable *Allow VPN negotiation over TCP*. Use TLS is supported with FortiGate as a client. It is not currently supported by FortiClient in 7.4. **3.** Change TCP port for IKE/IPsec traffic as needed.

**To configure the transport mode in the CLI:**

```
config system settings
    set ike-tcp-service enable
    set ike-tcp-port <port>
end
```

On FortiClient EMS, you can configure the transport method using the FortiClient EMS GUI (see Example) or the XML tag `<transport_mode>`.

<!-- page 3416 -->

### Example

This example demonstrates how to configure an IPsec VPN tunnel using IKEv2 with Auto transport protocol and LDAP for user authentication.

On FortiGate, an LDAP server named *LDAP-Server* is pre-configured to connect to LDAP directory server and is referenced in user group named *LDAP-Group*. For configuration steps, see Configuring an LDAP server on page 3949 and User groups on page 3927.

The *Group Name* option is configured to match users who belong to the *Domain Users* group on the LDAP server. As a result, only members of the *Domain Users* group are permitted to connect to the IPsec VPN. For more information on group-based user matching, see Tracking users in each Active Directory LDAP group on page 3958.

FortiClient is managed by FortiClient EMS. To enable support for both TCP transport and EAP-TTLS (required for secure LDAP authentication with IKEv2), ensure that both FortiClient and FortiClient EMS are running version 7.4.3 or later.

**To configure dialup IPsec VPN using IKE version 2 and TCP as transport using GUI:**

**1.** Enable VPN over TCP: **a.** Go to *VPN > VPN Tunnels > Settings*. **b.** Enable *Allow VPN negotiation over TCP*. **c.** Optionally, change the TCP port. **d.** Click *Apply*. **2.** Go to *VPN > VPN Wizard*. **3.** Enter a name for the VPN in the *Tunnel name* field. In this example, it is *dialup_vpn*. **4.** Set *Select a template* to *FortiClient remote access*. **5.** Click *Begin*. **6.** Configure the *VPN tunnel* settings:

| **Field** | **Value** |
|---|---|
| **Secure Internet Access** **(SIA)** | *Off* |
| **FortiClient Management** **Type** | *EMS* |
| **Authentication method** | *Pre-shared key* |
| **Pre-shared key** | Enter a suitable key. The same pre-shared key is configured on FortiClient EMS to connect to this IPsec tunnel. |
| **IKE** | *Version 2* |
| **Field** | **Value** |
| **NAT traversal** | *Enable* |
| **Keepalive frequency** | *10* |
| **EAP peer identification** | *EAP identity request* |
| **User authentication method** | *Phase 1 interface* Select *LDAP-Group* from the dropdown list. Optionally, if you have multiple user groups configured, select *Inherit* *from policy* and then specify the groups. See Using single or multiple user groups for user authentication on page 3432 for details. |
| **DNS Server** | *Use System DNS* |

<!-- page 3417 -->

**7.** Click *Next*. **8.** Configure the *Remote endpoint* settings:

| **Field** | **Value** |
|---|---|
| **Addressing mode for** **connected endpoints** | Manual |
| **Addresses to assign to** **connected endpoints** | *10.10.2.1-10.10.2.200* |
| **Subnet for connected** **endpoints** | *255.255.255.255* |
| **Security posture gateway** **matching** | *Disable* |
| **EMS SN verification** | *Disable* |
| **Save password** | *Enable* |
| **Auto Connect** | *Disable* |
| **Always up (keep alive)** | *Disable* |

**9.** Click *Next*. **10.** Configure the *Local FortiGate* settings:

| **Field** | **Value** |
|---|---|
| **Incoming interface that** **binds to tunnel** | *port3* |
| **Create and add interface to** **zone** | *Disable* |
| **Local interface** | *port2* |
| **Local Address** | *local_network* Click *+* to create a new address object with *Type* set to *Subnet* and *IP/Netmask* set to *10.88.0.0/24*, if not already configured. |

<!-- page 3418 -->

**11.** Click *Next*. **12.** Review the configuration and click *Submit*.

**To configure dialup IPsec VPN using IKE version 2 and TCP as transport using CLI:**

**1.** Configure a LDAP server on FortiGate:

```
config user ldap
    edit "ldaps-server"
        set server "10.88.0.1"
        set server-identity-check disable
        set cnid "sAMAccountName"
        set dn "dc=fortiad,dc=info"
        set type regular
        set username "fortiad\\Administrator"
        set password ENC **********
        set secure ldaps
        set ca-cert "LDAPS-CA"
        set port 636
    next
end
```

**2.** Configure a user group that uses the LDAP server along with group matching (`group-name`):

```
config user group
    edit "LDAP-Group"
        set member "ldaps-server"
        config match
            edit 1
                set server-name "ldaps-server"
                set group-name "CN=Administrators,CN=Builtin,DC=fortiad,DC=info"
            next
        end
    next
end
```

**3.** Configure the internal interface:

```
config system interface
    edit "port2"
        set vdom "root"
        set ip 10.88.0.254 255.255.255.0
    next
end
config firewall address
    edit "local_subnet_1"
        set subnet 10.88.0.0 255.255.255.0
    next
end
config firewall addrgrp
    edit "local_network"
        set member "local_subnet_1"
    next
end
```

<!-- page 3419 -->
**4.** Configure the WAN interface. The WAN interface is the interface connected to the ISP. It can be configured in static mode (as shown here), DHCP, or PPPoE mode. It is recommended to configure it with a static IP address to ensure that the IPsec VPN configuration on the FortiClient stays unchanged if the WAN IP changes on the FortiGate. The IPsec tunnel is established over the WAN interface.

```
config system interface
    edit "port3"
        set vdom "root"
        set ip 203.0.113.249 255.255.255.0
    next
end
```

**5.** Configure the client address pool. You must create a firewall address to assign an IP address to a client from the address pool.

```
config firewall address
    edit "client_range"
        set type iprange
        set start-ip 10.10.2.1
        set end-ip 10.10.2.200
    next
end
```

**6.** Enable VPN over TCP. Optionally change the TCP port:

```
config system settings
    set ike-tcp-service enable
    set ike-tcp-port <port>
end
```

<!-- page 3420 -->
> When using TCP port 443 for IKE/IPsec traffic, GUI access can be affected for interfaces that are bound to an IPsec tunnel when the GUI admin port is also using port 443. To ensure continued functionality, change either the IKE/IPsec port or the administrative access port. **To change the administrative access port:** `config system global` `set admin-sport <port>` `end` **Command** **Description** `admin-sport <port>` Set the administrative access port for HTTPS (1 - 65535, default = 443). For port conflicts with ZTNA and SSL VPN, ZTNA and SSL VPN will take precedence. To avoid any port conflicts with other services, review the FortiOS Ports guide for other incoming ports used on the FortiGate.

> `config system global` `set admin-sport <port>` `end`

| **Command** | **Description** |
|---|---|
| `admin-sport <port>` | Set the administrative access port for HTTPS (1 - 65535, default = 443). |

**7.** Configure the IPsec phase 1 interface:

```
config vpn ipsec phase1-interface
    edit "dialup_vpn"
        set type dynamic
        set interface "port3"
        set ike-version 2
        set peertype any
        set net-device disable
        set mode-cfg enable
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set dhgrp 20 21
        set eap enable
        set eap-identity send-request
        set authusrgrp "LDAP-Group"
        set assign-ip-from name
        set ipv4-name "client range"
        set dns-mode auto
        set ipv4-split-include "local_network"
        set save-password enable
        set psksecret ******
    next
end
```

**8.** Configure the IPsec phase 2 interface:

```
  config vpn ipsec phase2-interface
     edit "dialup_vpn"
         set phase1name "dialup_vpn"
         set proposal aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305
         set dhgrp 20 21
    next
end
```

<!-- page 3421 -->
**9.** Configure a firewall policy to allow client traffic flow over the IPsec VPN tunnel to the FortiGate’s LAN (port2) interface:

```
config firewall policy
    edit 1
        set name "inbound"
        set srcintf "dialup_vpn"
        set dstintf "port2"
        set srcaddr "client_range"
        set dstaddr "local_network"
        set action accept
        set schedule "always"
        set service "ALL"
    next
end
```

One or more user groups for user authentication can be configured under a single IPsec VPN tunnel. See Using single or multiple user groups for user authentication on page 3432 for details.

**To configure the Remote Access profile to use EAP-TTLS with IKEv2 on FortiClient EMS:**

**1.** On FortiClient EMS, navigate to *Endpoint Profiles > Remote Access* and click *Edit* on the *Default* endpoint profile. **2.** Under *VPN Tunnels*, click *Add Tunnel*. **3.** Set *VPN type* as *Manual*. **4.** Click *Next*. **5.** Under *Basic Settings*, enter the following:

| **Field** | **Value** |
|---|---|
| **Name** | *IPsec-IKEv2* |
| **Remote Gateway** | *203.0.113.249* |
| **Authentication Method** | *Pre-shared Key* |
| **Pre-Shared Key** | Enter pre-shared key that was configured on FortiGate’s dialup VPN configuration. |
| **Prompt for Username** | *Enabled* |

**6.** Click *VPN Settings*, enter the following:

| **Field** | **Value** |
|---|---|
| **IKE** | *Version 2* |
| **Address Assignment** | *Mode Config* |
| **Field** | **Value** |
| **Encapsulation** | *Auto* (Optional) To use TCP mode only, set to *IPsec over TCP*. Otherwise Auto will attempt UDP first, and fallback to TCP. |
| **IKE TCP Port** | *443* |
| **IKE UDP Port** | *500* |

<!-- page 3422 -->

**7.** Click *Phase 1*, enter the following details:

| **Field** | **Value** |
|---|---|

> **IKE Proposal**

| **Encryption,** **Authentication** | *AES128, SHA256* |
|---|---|
| **Encryption,** **Authentication** | *AES256, SHA256* |

| **DH Groups** | *20, 21* |
|---|---|
| **Key Life** | *86400* |
| **EAP Authentication Method** | *EAP-TTLS* This setting is available in the GUI of FortiClient 7.4.4 and later. |
| **Dead Peer Detection** | *Enable* |
| **NAT Traversal** | *Enable* |

**8.** Click *Phase 2*, enter the following details:

| **Field** | **Value** |
|---|---|

> **IKE Proposal**

| **Encryption,** **Authentication** | *AES128, SHA256* |
|---|---|
| **Encryption,** **Authentication** | *AES256, SHA256* |

| **DH Groups** | *20* |
|---|---|
| **Key Life** | *43200* |
| **Enable Replay Detection** | *Enable* |
| **Enable Perfect Forward** **Secrecy (PFS)** | *Enable* |

**9.** Click *Save* to save the VPN Tunnel configuration. **10.** Click *Save* to save *Remote Access* endpoint profile.

<!-- page 3423 -->

**To connect and fallback to TCP:**

In this example, UDP is blocked by the ISP. FortiClient will detect that connection over TCP fails, so it will connect over TCP.

**1.** On FortiClient endpoint that received the configuration, in the *Remote Access* tab, find the tunnel *IPsec-* *IKEv2* and click *Connect*. The client will first initiate the connection over UDP. After some time, it will fallback to TCP. **2.** Once the VPN connection is initiated over TCP, user is prompted for their LDAP credentials. Do not wait too long to enter the username and password or the connection will timeout. Once the correct credentials are entered, the connection will establish.

**To verify VPN tunnel status using FortiGate GUI:**

**1.** On the FortiGate, go to *Dashboard > Network Monitor > VPN*. **2.** Find the new tunnel, *dialup_vpn_0* in this example, and check the statuses of the *Phase 1* and *Phase 2* selectors.

Successfully established dialup IPsec VPN tunnels are displayed using a parent name followed by an index, creating a structured and organized association with the parent tunnel. For example, the parent name *dialup_vpn* results in tunnel names such as *dialup_vpn_0*, *dialup_vpn_* *1*, and so on.

**3.** Hover the cursor over the tunnel name to see additional details.

**To verify VPN tunnel status:**

**1.** Verify the IPsec Phase 1 tunnel status on the FortiGate, either using the CLI or the Command palette (CTRL+P) > CLI diagnostics:

```
# diagnose vpn ike gateway list name dialup_vpn_0
vd: root/0
name: dialup_vpn_0
version: 2
interface: port3 5
addr: 203.0.113.249:443 -> 198.51.100.2:1243
tun_id: 10.10.2.1/::10.0.0.8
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
created: 276s ago
eap-user: tsmith
2FA: no
peer-id: 198.51.100.2
peer-id-auth: no
FortiClient UID: 9A016B5A6E914B42AD4168C066EB04CA
assigned IPv4 address: 10.10.2.1/255.255.255.255
nat: me peer
pending-queue: 0
PPK: no
IKE SA: created 1/1
                     established 1/1
                                      time 15390/15390/15390 ms
IPsec SA: created 1/1
                       established 1/1
                                        time 20/20/20 ms
  id/spi: 22915 7d15b5fbc22c6251/41ed29e125e71ad3
  direction: responder
  status: established 276-261s ago = 15390ms
  proposal: aes128-sha256
  child: no
  SK_ei: c8bde5a7fb91c50c-b2e8f23654b5f4e7
  SK_er: e9a54853408a154f-9e2221740b993822
  SK_ai: 70eec5f71fa1c630-307098f3d8d3c88e-1ce71f56708aecde-29d779709f7f59cf
  SK_ar: c7cf4ea6936ac970-c45518b44b3b4820-6e0ed1e34b3f140e-37e24a58cf868a29
  PPK: no
  message-id sent/recv: 0/37
  QKD: no
  PQC-KEM (IKE): no
  PQC-KEM (all IPsec): no
  lifetime/rekey: 86400/85868
```

<!-- page 3424 -->
Note that FortiGate acts as the responder, establishes the IPsec tunnel with remote FortiClient user with IP 198.51.100.2 over TCP port 443 on its port3 interface, and dynamically assigns a VPN IP of 10.10.2.1 to FortiClient endpoint. The authenticated username is also displayed in eap-user field. **2.** Verify the IPsec Phase 2 tunnel status on the FortiGate:

```
# diagnose vpn tunnel list name dialup_vpn_0
list all ipsec tunnel in vd 0
------------------------------------------------------
name=dialup_vpn_0 ver=2 serial=d 203.0.113.249:443->198.51.100.2:1243 nexthop= tun_
id=10.10.2.1 tun_id6=::10.0.0.8 status=up dst_mtu=0 weight=1 country=ZZ
bound_if=5 real_if=0 lgwy=static/1 tun=intf mode=dial_inst/3 encap=none options[0x23a8]=npu
rgwy-chg rport-chg frag-rfc
                             run_state=0 role=primary accept_traffic=1 overlay_id=0
parent=dialup_vpn index=0
proxyid_num=1 child_num=0 refcnt=6 ilast=27 olast=44096403 ad=/0
stat: rxp=404 txp=0 rxb=32239 txb=0
dpd: mode=on-demand on=1 status=ok idle=20000ms retry=3 count=0 seqno=0
natt: mode=none draft=0 interval=0 remote_port=0
proxyid=remote_vpn proto=0 sa=1 ref=2 serial=1 add-route
  src: 0:0.0.0.0-255.255.255.255:0
  dst: 0:10.10.2.1-10.10.2.1:0
  SA:
       ref=3 options=20682 type=00 soft=0 mtu=1280 expire=42697/0B replaywin=2048
       seqno=1 esn=0 replaywin_lastseq=00000194 qat=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=43186/43200
  dec: spi=0cbfd916 esp=aes key=16 8b28c31eb8705e1f9ccce460dc38c0bd
       ah=sha256 key=32 deaabb9a355830bcad14a28a8ed46932cf52ea8b4eec0dc381714d90c7173931
  enc: spi=215028aa esp=aes key=16 f4f6b1d4bde88bda7b98bd1210e298e6
       ah=sha256 key=32 d4da5de14ef9b6270540e5a3f75b69b229b0506c6fc7ecc4dc1816e2c15d861a
  dec:pkts/bytes=404/32239, enc:pkts/bytes=0/0
  npu_flag=00 npu_rgwy=0.0.0.0:0 npu_lgwy=0.0.0.0:0 npu_selid=0
  dec_npuid=0 enc_npuid=0 dec_engid=-1 enc_engid=-1 dec_saidx=-1 enc_saidx=-1
```

<!-- page 3425 -->
Note the decryption, encryption, and authentication keys negotiated in Phase 2 to protect subnets under the `src` and `dst` fields. FortiOS also automatically adds the dynamically assigned VPN IP of 10.10.2.1 to its traffic selectors for dialup tunnel dialup_vpn_0.

**To verify traffic through the IPsec tunnel:**

**1.** On the remote FortiClient user with IP address 198.51.100.2, initiate ICMP traffic to a machine in the 10.88.0.0/24 network and verify that traffic goes through:

```
# ping 10.88.0.7
Pinging 10.88.0.7 with 32 bytes of data:
Reply from 10.88.0.7: bytes=32 time=2ms TTL=63
Reply from 10.88.0.7: bytes=32 time=2ms TTL=63
```

**2.** On FortiGate, run a sniffer trace for ICMP packets destined to 10.10.111.3:

```
# diagnose sniffer packet any 'host 10.10.111.3’ 4 0 l
Using Original Sniffing Mode
interfaces=[any]
filters=[host 10.88.0.7 and icmp]
2026-04-13 21:06:46.543624 dialup_vpn in 10.10.2.1 -> 10.88.0.7: icmp: echo request
2026-04-13 21:06:46.543694 port2 out 10.88.0.254 -> 10.88.0.7: icmp: echo request
2026-04-13 21:06:46.544223 port2 in 10.88.0.7 -> 10.88.0.254: icmp: echo reply
2026-04-13 21:06:46.544247 dialup_vpn out 10.88.0.7 -> 10.10.2.1: icmp: echo reply
```

The ICMP request packets are received on dialup_vpn_0 tunnel interface and routed to the port2 interface. ICMP reply packets are received on the port2 interface and routed back out on dialup_vpn_0 tunnel interface. For more information, see Performing a sniffer trace or packet capture on page 5605.

<!-- page 3426 -->

**3.** Optionally, run real time IKE debug using appropriate filters for troubleshooting if the IPsec tunnel does not come up:

```
# diagnose vpn ike log filter rem-addr4 198.51.100.2
# diagnose debug application ike -1
# diagnose debug enable
```

For more information, see VPN IPsec troubleshooting on page 3770.

**To verify LDAP authentication using EAP-TTLS on FortiClient:**

**1.** Ensure that the logging level is set to *Debug* on FortiClient. **2.** After the VPN tunnel establishes on FortiClient, go to the folder located under *C:\%ProgramFiles%\Fortinet\FortiClient\logs\trace\* and open the file *FortiIKE_1.log*. The following shows expected log output for this feature:

```
[7868:11132] [FortiIKE
                        524
                               info] IPsec daemon start ipsec.exe -s FC_{73EFB30F-1CAD-4a7a-
AE2E-150282B6CE25}_000002 -i 2 -g 198.51.100.2 IPsec-IKEv2
[7868:11132] [FortiIKE
                        419
                              debug] EAP-TTLS method loaded
[7868:11132] [FortiIKE
                        427
                              debug] EAP-GTC method loaded
[7868:11132] [FortiIKE
                        4939
                               debug] 0:IPsec-IKEv2:0: initiator received EAP msg
[7868:11132] [FortiIKE
                        400
                              debug] EAP: Initialize selected EAP method: vendor 0 method 21
(TTLS)
[7868:11132] [FortiIKE
                        145
                              debug] EAP-TTLS: Phase2 type: PAP
[7868:11132] [FortiIKE
                        4779
                               debug] 0:IPsec-IKEv2:0: authentication succeeded
```

## VPN 2FA with EAP and certificate authentication

IPsec IKEv2 VPNs support certificate authentication and EAP authentication at the same time from a dialup FortiClient. The `eap-cert-auth` setting controls whether a client certificate is required or optional when EAP is enabled. Regardless of this setting, when FortiClient presents a certificate, FortiGate's FNBAM daemon validates the certificate and matches the peer ID to the phase1 gateway. This ensures consistent peer ID matching behavior across all FortiOS authentication features.

The behavior of `eap-cert-auth disable` changed in FortiOS 7.4.12 and 7.6.7. In earlier releases, when `eap-cert-auth` was disabled, FortiClient certificates were ignored and gateway matching was performed by the IKE daemon using the ID payload. In 7.4.12/7.6.7 and later, FortiClient certificates are always passed to FNBAM for validation and gateway matching, regardless of the `eap-cert-auth` setting.

```
config vpn ipsec phase1-interface
    edit <tunnel>
        set eap enable
        set eap-cert-auth {*disable | enable}
        set peer <user peer>
    next
end
```

<!-- page 3427 -->
| **Setting** | **Description** |
|---|---|
| `eap enable` | Enable EAP to perform user authentication. |
| `eap-cert-auth {*disable \|` `enable}` | Controls whether a client certificate is required (enable) or optional (disable) when EAP is in use (default = disable). When enabled, only clients that present a valid certificate are allowed to connect; FNBAM validates the certificate and matches the peer ID to the phase1 gateway. When disabled, certificate authentication is optional: third-party clients that use EAP-only authentication can connect without a certificate (gateway is matched by IKE using the ID payload), but FortiClient connections that include a certificate are still validated by FNBAM. |
| `peer <user peer>` | Specifies the peer object used to validate the client certificate. When FortiClient presents a certificate, the peer object is evaluated by FNBAM regardless of the `eap-cert-auth` setting. |

### Example

In this example, FortiClient is configured to use an X.509 certificate and EAP to perform certificate and user authentication. The certificate is issued by a CA that is trusted by the FortiGate.

**To configure FortiClient:**

**1.** Go to *Remote Access*, click the sandwich menu, and select *Add a new connection*. **2.** Configure the new VPN connection.

<!-- page 3428 -->

| **Field** | **Value** |
|---|---|
| VPN | IPsec VPN |
| Connection Name | IPsec-EAP-Cert |
| Description | (Optional) |
| Remote Gateway | 173.1.1.1 |
| Authentication Method | X.509 Certificate |
| Authentication (EAP) | Prompt on login |
| Failover SSL VPN | [None] |

> **Advanced Settings > VPN Settings**

| IKE | Version 2 |
|---|---|
| Options | Mode Config |

**3.** Click *Save*.

**To configure local users and peer (certificate authentication):**

```
config user group
    edit "local-group"
        set member "usera" "userc" "bi_local"
    next
end
config user peer
    edit "peer-test3"
        set ca "Eternity-CA"
        set subject "test3"
    next
end
```

<!-- page 3429 -->
A certificate issued by Eternity-CA with `test3` in the subject will be trusted by the FortiGate.

**To configure the IPsec VPN phase1:**

```
config vpn ipsec phase1-interface
    edit "fct-eapcert"
        set type dynamic
        set interface "port5"
        set ike-version 2
        set authmethod signature
        set net-device disable
        set mode-cfg enable
        set proposal aes128-sha1 aes256-sha256
        set comments "VPN: fct3459 -- Created by VPN wizard"
        set dhgrp 20
        set eap enable
        set eap-identity send-request
        set eap-cert-auth enable
        set wizard-type dialup-forticlient
        set authusrgrp "local-group"
        set certificate "test1"
        set peer "peer-test3"
        set ipv4-start-ip 3.3.1.1
        set ipv4-end-ip 3.3.1.100
        set dns-mode auto
        set ipv4-split-include "fct3459_split1"
        set save-password enable
        set client-auto-negotiate enable
        set client-keep-alive enable
    next
end
```

The FortiGate will validate the client certificate based on the eap-cert-auth setting. The following examples show different outcomes from different configuration scenarios.

### Scenario 1: eap-cert-auth is enabled and FortiGate receives a valid and trusted certificate

Using IKE debugs, we can observe the steps when FortiGate receives the connection request with the client certificate, validates it, and continues to perform EAP authentication before establishing the VPN connection.

```
# diagnose debug application ike -1
# diagnose debug enable
ike V=root:0:fct-eapcert:11: received FCT-UID : 4E98BCE511844FA8B161FA5DF047B12C
ike V=root:0:fct-eapcert:11: received peer identifier DER_ASN1_DN 'C = CA, ST = BC, L = Burnaby, O
= Fortinet, OU = QA, CN = test3'
ike V=root:0:fct-eapcert:11: re-validate gw ID
ike V=root:0:fct-eapcert:11: gw validation OK
ike V=root:0:fct-eapcert:11: Validating X.509 certificate
ike V=root:0:fct-eapcert:11: peer cert, subject='test3', issuer='Eternity-CA'
ike V=root:0:fct-eapcert:11: peer ID verified
ike V=root:0:fct-eapcert:11: building fnbam peer candidate list
ike V=root:0:fct-eapcert:11: FNBAM_GROUP_NAME candidate 'peer-test3'
ike V=root:0:fct-eapcert:11: certificate validation before eap pending
ike V=root:0:fct-eapcert:11: fnbam reply 'peer-test3'
ike V=root:0:fct-eapcert:11: certificate validation complete
ike V=root:0:fct-eapcert:11: responder preparing EAP identity request
ike V=root:0:fct-eapcert:11: local cert, subject='test1', issuer='Eternity-CA'
ike 0:fct-eapcert:11: enc
…
ike V=root:0:fct-eapcert:11: sent IKE msg (AUTH_RESPONSE): 173.1.1.1:500->10.1.100.111:500,
len=1420, vrf=0, id=e955507be9a857eb/b48a41c47db35bdb:00000001, oif=13
ike V=root:0: comes 10.1.100.111:500->173.1.1.1:500,ifindex=13,vrf=0,len=92....
…
ike V=root:0:fct-eapcert:11: responder received EAP msg
ike V=root:0:fct-eapcert:11: send EAP message to FNBAM
ike V=root:0:fct-eapcert:11: initiating EAP authentication
ike V=root:0:fct-eapcert: EAP user "bi_local"
ike V=root:0:fct-eapcert: auth group local-group
ike V=root:0:fct-eapcert: EAP 1600011514 pending
ike V=root:0:fct-eapcert:11 EAP 1600011514 result FNBAM_CHALLENGED
ike V=root:0:fct-eapcert: EAP challenged for user "bi_local"
ike V=root:0:fct-eapcert:11: responder preparing EAP pass through message
…
```

<!-- page 3430 -->
Checking the IPsec VPN tunnel list:

```
# diagnose vpn tunnel list
list all ipsec tunnel in vd 0
…
name=fct-eapcert_0 ver=2 serial=6 173.1.1.1:0->10.1.100.111:0 tun_id=3.3.1.1 tun_id6=::10.0.0.5
dst_mtu=1500 dpd-link=on weight=1
bound_if=13 lgwy=static/1 tun=intf mode=dial_inst/3 encap=none/74408 options[122a8]=npu rgwy-chg
frag-rfc
          run_state=0 role=primary accept_traffic=1 overlay_id=0
parent=fct-eapcert index=0
proxyid_num=1 child_num=0 refcnt=5 ilast=1 olast=13 ad=/0
stat: rxp=2 txp=97 rxb=16460 txb=53465
dpd: mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=0
natt: mode=none draft=0 interval=0 remote_port=0
fec: egress=0 ingress=0
proxyid=fct3459 proto=0 sa=1 ref=6 serial=1 add-route
  src: 0:0.0.0.0-255.255.255.255:0
  dst: 0:3.3.1.1-3.3.1.1:0
…
```

The result shows that the tunnel is established.

### Scenario 2: eap-cert-auth is enabled and FortiGate receives an invalid certificate

In this example, a user peer object is used that does not trust the issuer Eternity-CA.

<!-- page 3431 -->

```
# diagnose debug application ike -1
# diagnose debug enable
ke V=root:0:fct-eapcert:9: received FCT-UID : 4E98BCE511844FA8B161FA5DF047B12C
ike V=root:0:fct-eapcert:9: received peer identifier DER_ASN1_DN 'C = CA, ST = BC, L = Burnaby, O
= Fortinet, OU = QA, CN = test3'
ike V=root:0:fct-eapcert:9: re-validate gw ID
ike V=root:0:fct-eapcert:9: gw validation OK
ike V=root:0:fct-eapcert:9: Validating X.509 certificate
ike V=root:0:fct-eapcert:9: peer cert, subject='test3', issuer='Eternity-CA'
ike V=root:0:fct-eapcert:9: peer ID verified
ike V=root:0:fct-eapcert:9: building fnbam peer candidate list
ike V=root:0:fct-eapcert:9: FNBAM_GROUP_NAME candidate 'peer-test3'
ike V=root:0:fct-eapcert:9: certificate validation before eap pending
ike V=root:0:fct-eapcert:9: fnbam cert group matching failed
ike V=root:0:fct-eapcert:9: certificate validation failed
```

The result shows that the tunnel is not established.

### Scenario 3: eap-cert-auth is disabled and FortiGate receives an invalid certificate

When `eap-cert-auth` is disabled, certificate authentication is optional. However, when FortiClient presents a certificate, FortiGate still passes it to FNBAM for validation and peer ID matching. A FortiClient connection with an untrusted or invalid certificate is rejected even when `eap-cert-auth` is disabled.

In this example, `eap-cert-auth` is disabled and FortiClient presents a certificate that is not trusted by the configured peer object. (The peer object does not trust the issuer Eternity-CA.) FNBAM validates the certificate and rejects the connection.

```
# diagnose debug application ike -1
# diagnose debug enable
ike V=root:0:fct-eapcert:3: received FCT-UID : 4E98BCE511844FA8B161FA5DF047B12C
ike V=root:0:fct-eapcert:3: received peer identifier DER_ASN1_DN 'C = CA, ST = BC, L = Burnaby, O
= Fortinet, OU = QA, CN = test3'
ike V=root:0:fct-eapcert:3: re-validate gw ID
ike V=root:0:fct-eapcert:3: gw validation OK
ike V=root:0:fct-eapcert:3: Validating X.509 certificate
ike V=root:0:fct-eapcert:3: peer cert, subject='test3', issuer='Eternity-CA'
ike V=root:0:fct-eapcert:3: peer ID verified
ike V=root:0:fct-eapcert:3: building fnbam peer candidate list
ike V=root:0:fct-eapcert:3: FNBAM_GROUP_NAME candidate 'peer-test3'
ike V=root:0:fct-eapcert:3: certificate validation before eap pending
ike V=root:0:fct-eapcert:3: fnbam cert group matching failed
ike V=root:0:fct-eapcert:3: certificate validation failed
```

The result shows that the tunnel is not established.

For third-party clients that connect using EAP only (without presenting a certificate), gateway matching continues to be performed by IKE using the ID payload.

<!-- page 3432 -->

## Using single or multiple user groups for user authentication

User groups enable remote users to authenticate themselves before establishing a connection to the IPsec VPN tunnel. One or more user groups for user authentication can be configured under a single IPsec VPN tunnel. For information about configuring user groups, see User groups on page 3927.

When configuring dialup or remote access IPsec VPNs, user groups can be specified in either the phase 1 settings or the firewall policy associated with the tunnel. They must not be configured in both.

The workflow for configuring user groups varies depending on whether the IPsec tunnel is set up using the VPN Wizard or a custom IPsec configuration.

### VPN Wizard IPsec tunnel configuration

When configuring the tunnel, you can specify one or more user groups in the *User authentication method* option.

- Single user group: Set *User Authentication Method* to either:

- *Phase 1 Interface*: Select the required user group.

- *Inherit from Policy*: Select the user group, which will automatically populate the *User/Group* fields in the firewall policies created by the wizard.

- Multiple user groups: Set *User Authentication Method* to *Inherit from Policy* and select the required user groups. These will be added to the *User/Group* fields in the firewall policies created by the wizard.

- For any additional firewall policies created outside the VPN Wizard, administrators must manually assign the appropriate user group or groups in the *User/Group* fields.

### Custom IPsec tunnel configuration

The custom IPsec tunnel configuration offers more granular settings to configure IPsec VPN. To configure a custom IPsec VPN tunnel, go to *VPN > VPN Tunnels* and click *Create New > Custom IPsec tunnel*.

- Single user group:

- GUI: In the VPN tunnel configuration, enable XAUTH for IKEv1 or EAP for IKEv2, and either:

- Set *User Group* to *Specify* and select the required user group, or

- Set *User Group* to *Inherit from Policy* and in the policy configuration, specify the user group in the *User/group* field.

- CLI: For IKEv1, enable XAUTH:

```
config vpn ipsec phase1-interface
    edit <tunnel-name>
        set xauthtype {pap | chap | auto}
    next
end
```

<!-- page 3433 -->
For IKEv2, enable EAP:

```
config vpn ipsec phase1-interface
    edit <tunnel-name>
        set eap enable
        set eap-identity send-request
    next
end
```

In the VPN tunnel configuration, either:

- Set the user group (`set authusrgrp <group-name>`), or

- Remove any configured user group (`unset authusrgrp`), then specify the user group in the firewall policy (`set groups <group-name>`).

- Multiple user groups:

- GUI: In the VPN tunnel configuration, enable XAUTH for IKEv1 or EAP for IKEv2, and set *User Group* to *Inherit* *from Policy*. In the policy configuration, specify the user groups in the *User/group* field.

- CLI: For IKEv1, enable XAUTH:

```
config vpn ipsec phase1-interface
    edit <tunnel-name>
        set xauthtype {pap | chap | auto}
    next
end
```

For IKEv2, enable EAP:

```
config vpn ipsec phase1-interface
    edit <tunnel-name>
        set eap enable
        set eap-identity send-request
    next
end
```

In the VPN tunnel configuration, remove any configured user group (`unset authusrgrp`), then specify the user groups in the firewall policy (`set groups <group-name> ... <group-name>`).

Starting with FortiClient 7.4.4, IKEv1 is no longer supported on the client. IKEv1 is now considered a legacy configuration. Also, FortiClient 7.4.4 does not support IPv6. Use FortiClient 7.4.6 or later.

<!-- page 3434 -->

## VPN with FortiClient Standalone and FortiIdentity Cloud

The FortiClient Standalone client can be licensed without FortiClient EMS, and operates as an unmanaged VPN client. This FortiClient is licensed through FortiCloud with the FortiClient Standalone license. Once registered, the end-users can be provisioned through FortiIdentity Cloud (FIC), which offers Single-Sign-On (SSO) via SAML.

The VPN Wizard on the FortiGate integrates FortiIdentity Cloud configurations into the wizard for simple Remote Access VPN setup for FortiClient Standalone. SAML configurations configured through the VPN wizard are automatically synchronized with FortiIdentity Cloud.

For more information about FortiIdentity Cloud SSO integration with the FortiGate, see SSO integration with FortiIdentity Cloud on page 4056.

### Topology

### Prerequisites

- FortiClient Standalone license registered on the FortiCloud account

- FIC is licensed

- A realm and user group is already configured on FIC (the default realm can be used)

- A user has been activated and FortiClient invitation has been sent

<!-- page 3435 -->

- The FortiGate is registered to the same FortiCloud account as FIC

- The FortiClient Standalone client is installed on the user’s endpoint FortiClient EMS is not required

### Example

In this example, a Local User group with users hosted on FIC is provisioned. Users are activated and FortiClient VPN invitations are sent to each user. The FortiGate VPN Gateway is configured to allow remote access from standalone clients instead of EMS managed clients. Remote users can access the servers behind the FortiGate.

**To configure the VPN with the VPN Wizard:**

**1.** Go to *VPN > VPN Wizard*. **2.** Name the VPN tunnel *StandaloneUser*, select *FortiClient remote access* template, and click *Begin* **3.** Set *Secure Internet Access (SIA)* to *Off*. **4.** Set *FortiClient management type* to *Standalone*. **5.** In the pop-up, click *Setup SSO*: **a.** Edit the *SSO Service Provider Configuration* as needed. **b.** Under *Identity Provider Configuration* select the following values, which are retrieved from the FIC account:

| **Field** | **Value** |
|---|---|
| Realm | default |
| User source | LocalIDP_default |
| Certificate | FIC_Default_Cert |

**c.** Under *Additional SAML Attributes*, set *Attribute used to identify groups* to *group*. **d.** Click *OK*. **6.** Enter *Pre-Shared key* or switch to *Signature* for certificate authentication. **7.** Verify *EAP peer identification* is set to *EAP identity request*. **8.** Ensure *SAML* is configured to the SAML server created for FIC.

<!-- page 3436 -->

**9.** For *User/group*, select the individual users.

**10.** Click *Next*. **11.** For *Addressing mode*, either use *IPAM* and select your *Network size*, or switch to *Manual* and assign address range for your endpoints. **12.** Click *Next*. **13.** Select *Incoming interface*, *Local interface*, and *Local Address*. **14.** Disable *Create and add interface to zone*. **15.** Click *Next*. **16.** Review your settings.

<!-- page 3437 -->

- Split tunneling will be enabled to route only traffic to the local subnet to the tunnel.

- A policy will be created to allow traffic to the local subnet.

- A user group will be created containing the user(s) you selected. **17.** Click *Submit*.

**To verify SAML settings on FortiIdentity Cloud:**

**1.** Login to FIC. **2.** Go to *Applications > SSO*. A new SSO Application called “FortiIdentity Cloud” is automatically created when the FortiGate SSO configurations were set up. **3.** Click *Edit* to see the details. **4.** On the *Interface Detail* tab, the IdP and SP information are displayed:

<!-- page 3438 -->

**5.** Click *Cancel* to exit the page.

**To configure the VPN on FortiClient Standalone:**

**1.** On the remote endpoint, open FortiClient Standalone. **2.** Use the invitation code sent to the user email when the FIC account was created to login and activate FortiClient Standalone.

<!-- page 3439 -->

**3.** A SAML authentication window will open on a browser requiring the end user to authenticate to FortiIdentity Cloud. Enter the user credentials and password.

<!-- page 3440 -->

**4.** Once successful, a page will appear indicating the license is activated.

<!-- page 3441 -->

**5.** Go to the FortiClient Standalone Client, and click *Add New VPN*. **6.** Configure the following:

| **Field** | **Value** |
|---|---|
| Connection Name | standalone_tunnel |
| Remote Gateway | 198.51.100.87 |
| Authentication Method | Pre-shared key |
| Key | <enter key> |
| Single Sign-On | Click *Enable Single Sign On (SSO) for VPN Tunnel* |
| SSO port | 1001 |
| Use external browser as user-agent for saml user authentication | Enable if you want to use your browser to authenticate |

Leave the remaining settings as their default values.

<!-- page 3442 -->

### Testing and verification

**To test the connection from the FortiClient:**

**1.** Find the new tunnel and click *Connect*. **2.** When prompted, enter the FIC credentials.

<!-- page 3443 -->

**3.** After passing 2-factor authentication, the user will be authenticated and the tunnel will come up.

<!-- page 3444 -->

**4.** In the CLI, try to ping a server behind the FortiGate:

<!-- page 3445 -->

**5.** Login to FortiIdentity Cloud. **6.** Go to the *Monitor > IdP Sessions* page. The user that logged into VPN is displayed. **7.** Click on Details to see more information about the User and session. **8.** On the FortiGate, go to *Dashboard > Network Monitor > VPN* to view the user that is connected.

**9.** From the Command palette (CTRL+P) > CLI Diagnostics, search for *ike gateway* to list all VPN gateway tunnels.

```
vd: root/0
name: StandaloneUser_1
version: 2
interface: port2 6
addr: 198.51.100.87:4500 -> 198.51.100.210:58718
tun_id: 10.130.1.1/::10.0.0.1
remote_location: 0.0.0.0
network-id: 0
transport: UDP
created: 7326s ago
eap-user: krad
2FA: no
peer-id: 198.51.100.210
peer-id-auth: no
FortiClient UID: 7B95C78E064144C2B69BF772A8BDF999
assigned IPv4 address: 10.130.1.1/255.255.255.255
nat: me peer
pending-queue: 0
PPK: no
IKE SA: created 1/1
                     established 1/1
                                      time 1030/1030/1030 ms
IPsec SA: created 1/1
                       established 1/1
                                        time 40/40/40 ms
  id/spi: 7 110117e334c433de/38a77cd3d2bfccab
  direction: responder
  status: established 7326-7325s ago = 1030ms
  proposal: aes128-sha256
  child: no
  SK_ei: eec35c4e030308d3-fa7dcd8befebf685
  SK_er: 263313c9ddfdecaa-6b6c4af04f25755d
  SK_ai: 8bf501d144851c9e-4e53f231ee00e426-2f8325e2cba85127-21b5e615baea764a
  SK_ar: 40c40ae07a71187a-78fb7e7c42e29101-f5a517d281467544-0c20b16413f715a6
  PPK: no
  message-id sent/recv: 0/372
  QKD: no
  PQC-KEM (IKE): no
  PQC-KEM (all IPsec): no
  lifetime/rekey: 86400/78804
  DPD sent/recv: 00000000/00000000
  peer-id: 198.51.100.210
```

<!-- page 3446 -->
**10.** For troubleshooting real-time IKE debugs, use the following commands and observe the output when a tunnel is negotiated and authenticated:

```
# diagnose debug enable
# diagnose debug application ike -1
Debug messages will be on for 30 minutes.
# diagnose debug application fnbamd -1
Debug messages will be on for 29 minutes.
# diagnose debug application samld -1
Debug messages will be on for 29 minutes.
...
<saml:NameID xmlns:saml="urn:oasis:names:tc:SAML:2.0:assertion"
Format="urn:oasis:names:tc:SAML:2.0:attrname-format:unspecified" SPNameQualifier=
"http://198.51.100.87:1001/remote/saml/metadata/">krad</saml:NameID>
</NidAndSessionIndex>
</Session>
samld_send_common_reply [134]:
                                   Attr: 17, 31, magic=050c0d8097995b5e
samld_send_common_reply [134]:
                                   Attr: 18, 29, 2026-05-12T18:30:49Z
samld_send_common_reply [131]:
                                   Attr: 10, 22, 'username' 'krad'
samld_send_common_reply [131]:
                                   Attr: 10, 25, 'first_name' 'Kenny'
samld_send_common_reply [131]:
                                   Attr: 10, 22, 'last_name' 'Rad'
samld_send_common_reply [131]:
                                   Attr: 10, 30, 'email' 'krad@xxxxx.com'
samld_send_common_reply [131]:
                                   Attr: 10, 25, 'fic_tags' 'fct-vpn'
...
ike V=root:0: udp comes 198.51.100.210:58718->198.51.100.87:4500,ifindex=6,vrf=0,len=610....
ike V=root:0: IKEv2 exchange=SA_INIT id=110117e334c433de/0000000000000000 len=606
ike 0: in
110117E334C433DE000000000000000021202208000000000000025E22000114020000440101000703000008030000
0C0300000C0100000C800E0080030000080400001
4030000080200000503000008020000060300000802000007000000080200000202000044020100070300000803000
00C0300000C0100000C800E0080030000080400001503000008
020000050300000802000006030000080200000700000008020000020200004403010007030000080300000C030000
0C0100000C800E0100030000080400001403000008020000050
300000802000006030000080200000700000008020000020000004404010007030000080300000C0300000C0100000
C800E0100030000080400001503000008020000050300000802
000006030000080200000700000008020000022800006800140000D7979154F89601E66A62A2E1BA98D026E97F75E5
759F1D5A80EC8A83BE94993C967AEAAFD3D2FDB6FA7B04E5C41
2DD1183F1C825A76A7036B83550355C975F49978101C8BED3474AA1BFEABDC01F2EF0C85C8A785BC7E9DE6A491DFF3
72609572B0000249215BB5D55C4A4538D90B1D5DC48A5E6B32C
F780E22B72FA2474E8C4388F299F2B00001C4C53427B6D465D1B337BB755A37A7FEF006C0054F77F00002B00001CB4
F01CA951E9DA8D0BAFBBD34AD3044E206C0054F77F000029000
01CC1DC4350476B98A429B91781914CA43E7097189DB7020000290000080000402E2900001C0000400489E6FC10A83
44FE335C4980062904516C2A810C62900001C00004005AE8829
933D63E8A43390B613553733D4D705FAD50000000E0000402F000200030004
ike V=root:0:110117e334c433de/0000000000000000:7: responder received SA_INIT msg
ike V=root:0:110117e334c433de/0000000000000000:7: VID forticlient connect license
4C53427B6D465D1B337BB755A37A7FEF006C0054F77F0000
ike V=root:0:110117e334c433de/0000000000000000:7: VID Fortinet Endpoint Control
B4F01CA951E9DA8D0BAFBBD34AD3044E206C0054F77F0000
ike V=root:0:110117e334c433de/0000000000000000:7: VID Forticlient EAP Extension
C1DC4350476B98A429B91781914CA43E7097189DB7020000
ike V=root:0:110117e334c433de/0000000000000000:7: received notify type FRAGMENTATION_SUPPORTED
ike V=root:0:110117e334c433de/0000000000000000:7: received notify type NAT_DETECTION_SOURCE_IP
ike V=root:0:110117e334c433de/0000000000000000:7: received notify type NAT_DETECTION_
DESTINATION_IP
ike V=root:0:110117e334c433de/0000000000000000:7: received notify type SIGNATURE_HASH_
ALGORITHMS
ike V=root:0:110117e334c433de/0000000000000000:7: incoming proposal:
ike V=root:0:110117e334c433de/0000000000000000:7: proposal id = 1:
ike V=root:0:110117e334c433de/0000000000000000:7:
                                                   protocol = IKEv2:
ike V=root:0:110117e334c433de/0000000000000000:7:
                                                      encapsulation = IKEv2/none
ike V=root:0:110117e334c433de/0000000000000000:7:
                                                         type=ENCR, val=AES_CBC (key_len =
128)
ike V=root:0:110117e334c433de/0000000000000000:7:
                                                         type=INTEGR, val=AUTH_HMAC_SHA2_256_
128
ike V=root:0:110117e334c433de/0000000000000000:7:
                                                         type=PRF, val=PRF_HMAC_SHA2_256
ike V=root:0:110117e334c433de/0000000000000000:7:
                                                         type=PRF, val=PRF_HMAC_SHA2_384
ike V=root:0:110117e334c433de/0000000000000000:7:
                                                         type=PRF, val=PRF_HMAC_SHA2_512
ike V=root:0:110117e334c433de/0000000000000000:7:
                                                         type=PRF, val=PRF_HMAC_SHA
ike V=root:0:110117e334c433de/0000000000000000:7:
                                                         type=DH_GROUP, val=ECP384.
ike V=root:0:110117e334c433de/0000000000000000:7: proposal id = 2:
ike V=root:0:110117e334c433de/0000000000000000:7:
                                                   protocol = IKEv2:
ike V=root:0:110117e334c433de/0000000000000000:7:
                                                      encapsulation = IKEv2/none
ike V=root:0:110117e334c433de/0000000000000000:7:
                                                         type=ENCR, val=AES_CBC (key_len =
128)
ike V=root:0:110117e334c433de/0000000000000000:7:
                                                         type=INTEGR, val=AUTH_HMAC_SHA2_256_
128
ike V=root:0:110117e334c433de/0000000000000000:7:
                                                         type=PRF, val=PRF_HMAC_SHA2_256
ike V=root:0:110117e334c433de/0000000000000000:7:
                                                         type=PRF, val=PRF_HMAC_SHA2_384
ike V=root:0:110117e334c433de/0000000000000000:7:
                                                         type=PRF, val=PRF_HMAC_SHA2_512
ike V=root:0:110117e334c433de/0000000000000000:7:
                                                         type=PRF, val=PRF_HMAC_SHA
ike V=root:0:110117e334c433de/0000000000000000:7:
                                                         type=DH_GROUP, val=ECP521.
ike V=root:0:110117e334c433de/0000000000000000:7: proposal id = 3:
ike V=root:0:110117e334c433de/0000000000000000:7:
                                                   protocol = IKEv2:
ike V=root:0:110117e334c433de/0000000000000000:7:
                                                      encapsulation = IKEv2/none
ike V=root:0:110117e334c433de/0000000000000000:7:
                                                         type=ENCR, val=AES_CBC (key_len =
256)
ike V=root:0:110117e334c433de/0000000000000000:7:
                                                         type=INTEGR, val=AUTH_HMAC_SHA2_256_
128
ike V=root:0:110117e334c433de/0000000000000000:7:
                                                         type=PRF, val=PRF_HMAC_SHA2_256
ike V=root:0:110117e334c433de/0000000000000000:7:
                                                         type=PRF, val=PRF_HMAC_SHA2_384
ike V=root:0:110117e334c433de/0000000000000000:7:
                                                         type=PRF, val=PRF_HMAC_SHA2_512
ike V=root:0:110117e334c433de/0000000000000000:7:
                                                         type=PRF, val=PRF_HMAC_SHA
ike V=root:0:110117e334c433de/0000000000000000:7:
                                                         type=DH_GROUP, val=ECP384.
ike V=root:0:110117e334c433de/0000000000000000:7: proposal id = 4:
ike V=root:0:110117e334c433de/0000000000000000:7:
                                                   protocol = IKEv2:
ike V=root:0:110117e334c433de/0000000000000000:7:
                                                      encapsulation = IKEv2/none
ike V=root:0:110117e334c433de/0000000000000000:7:
                                                         type=ENCR, val=AES_CBC (key_len =
256)
ike V=root:0:110117e334c433de/0000000000000000:7:
                                                         type=INTEGR, val=AUTH_HMAC_SHA2_256_
128
ike V=root:0:110117e334c433de/0000000000000000:7:
                                                         type=PRF, val=PRF_HMAC_SHA2_256
ike V=root:0:110117e334c433de/0000000000000000:7:
                                                         type=PRF, val=PRF_HMAC_SHA2_384
ike V=root:0:110117e334c433de/0000000000000000:7:
                                                         type=PRF, val=PRF_HMAC_SHA2_512
ike V=root:0:110117e334c433de/0000000000000000:7:
                                                         type=PRF, val=PRF_HMAC_SHA
ike V=root:0:110117e334c433de/0000000000000000:7:
                                                         type=DH_GROUP, val=ECP521.
ike V=root:0: cache rebuild start
ike V=root:0:StandaloneUser: cached as dynamic
ike V=root:0:auto-nego: local:10.152.95.87, remote:10.11.23.45
ike V=root:0:auto-nego: cached as static-ddns.
ike V=root:0: cache rebuild done
ike V=root:0:110117e334c433de/0000000000000000:7: matched proposal id 1
ike V=root:0:110117e334c433de/0000000000000000:7: proposal id = 1:
ike V=root:0:110117e334c433de/0000000000000000:7:
                                                   protocol = IKEv2:
ike V=root:0:110117e334c433de/0000000000000000:7:
                                                      encapsulation = IKEv2/none
ike V=root:0:110117e334c433de/0000000000000000:7:
                                                         type=ENCR, val=AES_CBC (key_len =
128)
ike V=root:0:110117e334c433de/0000000000000000:7:
                                                         type=INTEGR, val=AUTH_HMAC_SHA2_256_
128
ike V=root:0:110117e334c433de/0000000000000000:7:
                                                         type=PRF, val=PRF_HMAC_SHA2_256
ike V=root:0:110117e334c433de/0000000000000000:7:
                                                         type=DH_GROUP, val=ECP384.
ike V=root:0:110117e334c433de/0000000000000000:7: lifetime=86400
ike V=root:0:110117e334c433de/0000000000000000:7: SA proposal chosen, matched gateway
StandaloneUser
ike V=root:0:StandaloneUser:StandaloneUser: created connection: 0x556befa429a0 6
198.51.100.87->198.51.100.210:58718.
...
ike V=root:0:StandaloneUser:7: responder received EAP msg
ike V=root:0:StandaloneUser:7: send EAP message to FNBAM
ike V=root:0:StandaloneUser:7: initiating EAP authentication
ike V=root:0:StandaloneUser: EAP user "7B95C78E064144C2B69BF772A8BDF999"
ike V=root:0:StandaloneUser: auth group StandaloneUser_user_groups
ike V=root:0:StandaloneUser: EAP 12708923928577 pending
...
[781] fnbam_user_auth_group_match-req id: 12708923928577, server: FortiIdentity Cloud, local
auth: 0, dn match: 0
[658] __group_match-Updating saml username from 7B95C78E064144C2B69BF772A8BDF999 to krad
[672] __group_match-Use 'krad' for user group matching.
[704] __group_match-Group 'StandaloneUser_user_groups' passed group matching
[707] __group_match-Add matched group 'StandaloneUser_user_groups'(3)
[269] find_matched_usr_grps-Passed group matching
[1012] update_auth_token_session-config does not require 2fa
[357] fnbamd_comm_send_result-Sending result 0 (nid 0) for req 12708923928577, len=2784
[2048] handle_child_rsp-Auth rsp 12708923928577, session created, line 15
ike V=root:0:StandaloneUser:7 EAP 12708923928577 result FNBAM_SUCCESS
ike V=root:0:StandaloneUser: EAP succeeded for user "7B95C78E064144C2B69BF772A8BDF999" group
"StandaloneUser_user_groups" 2FA=no
ike V=root:0:StandaloneUser:7: responder preparing EAP pass through message
...
ike V=root:0:StandaloneUser:7:StandaloneUser:0: comparing selectors
ike V=root:0:StandaloneUser:7:StandaloneUser:0: matched by rfc-rule-2
ike V=root:0:StandaloneUser:7:StandaloneUser:0: phase2 matched by subset
ike V=root:0:StandaloneUser:7:StandaloneUser:0: using mode-cfg override 0:10.130.1.1-
10.130.1.1:0
ike V=root:0:StandaloneUser:7:StandaloneUser:0: accepted proposal:
ike V=root:0:StandaloneUser:7:StandaloneUser:0: TSi_0 0:10.130.1.1-10.130.1.1:0
ike V=root:0:StandaloneUser:7:StandaloneUser:0: TSr_0 0:0.0.0.0-255.255.255.255:0
...
ike V=root:0:StandaloneUser_1:7: processed INITIAL-CONTACT
ike V=root:0:StandaloneUser_1:7: mode-cfg assigned (1) IPv4 address 10.130.1.1
ike V=root:0:StandaloneUser_1:7: mode-cfg assigned (2) IPv4 netmask 255.255.255.255
ike V=root:0:StandaloneUser_1:7: mode-cfg send (13) 0:10.10.3.0/255.255.255.0:0
ike V=root:0:StandaloneUser_1:7: mode-cfg send (3) IPv4 DNS(1) 96.45.45.45
ike V=root:0:StandaloneUser_1:7: mode-cfg send (3) IPv4 DNS(2) 96.45.46.46
ike V=root:0:StandaloneUser_1:7: mode-cfg send INTERNAL_IP6_SUBNET
ike V=root:0:StandaloneUser_1:7: mode-cfg IPv6 DNS ignored, no IPv6 DNS servers found
ike V=root:0:StandaloneUser_1:7: mode-cfg send (28673) UNITY_SAVE_PASSWD
ike V=root:0:StandaloneUser_1:7: client auto-negotiate is disabled
ike V=root:0:StandaloneUser_1:7: client-keep-alive is disabled
ike V=root:0:StandaloneUser_1:7:StandaloneUser:0: replay protection enabled
ike V=root:0:StandaloneUser_1:7:StandaloneUser:0: set sa life soft seconds=43186.
ike V=root:0:StandaloneUser_1:7:StandaloneUser:0: set sa life hard seconds=43200.
ike V=root:0:StandaloneUser_1:7:StandaloneUser:0: IPsec SA selectors #src=1 #dst=1
ike V=root:0:StandaloneUser_1:7:StandaloneUser:0: src 0 7 0:0.0.0.0-255.255.255.255:0
ike V=root:0:StandaloneUser_1:7:StandaloneUser:0: dst 0 7 0:10.130.1.1-10.130.1.1:0
ike V=root:0:StandaloneUser_1:7:StandaloneUser:0: add dynamic IPsec SA selectors 682
ike V=root:0:StandaloneUser_1:7:StandaloneUser:0: added dynamic IPsec SA proxyids new 1 682
ike V=root:0:StandaloneUser:0: add route 10.130.1.1/255.255.255.255 gw 10.130.1.1 oif
StandaloneUser(45) metric 15 priority 1
ike V=root:0:StandaloneUser_1:7:StandaloneUser:0: tunnel 1 of VDOM limit 0/0
ike V=root:0:StandaloneUser_1:7:StandaloneUser:0: add IPsec SA: SPIs=5aaaa081/07ee57c0
ike 0:StandaloneUser_1:7:StandaloneUser:0: IPsec SA dec spi 5aaaa081 key
16:60E1E90B6E808912FBD1CF183EADF8D3 auth 32:38632B9AFC5B5E4BB70D7166F83D
3366D9B976B0F97206B90DE9D003A3A5163B
ike 0:StandaloneUser_1:7:StandaloneUser:0: IPsec SA enc spi 07ee57c0 key
16:560B856E06BB458E90901285A6DA0163 auth 32:F7D180A7EA6FF227196964C28EA1
319B6ADA092126382F78D1422231728FE746
ike V=root:0:StandaloneUser_1:7:StandaloneUser:0: added IPsec SA: SPIs=5aaaa081/07ee57c0
ike V=root:0:StandaloneUser_1: scope=(3):(0), sync=1. Ignored
ike V=root:0:StandaloneUser_1:7:StandaloneUser:0: sending SNMP tunnel UP trap
ike V=root:0:StandaloneUser_1: tunnel up event assigned address 10.130.1.1
```

<!-- page 3450 -->
## Native VPN as dialup client - Windows

Native VPN remote access configurations have been improved on the VPN wizard. For supported OS's, configurations from the VPN wizard will work out of the box. Native VPN client defaults to using L2TP over IPsec for Windows, Android, and macOS/iOS clients. Administrators can also configure IKEv2 for Windows and Android clients. DH groups and proposals have been updated to work with native clients.

In L2TP over IPsec mode:

- Only pre-shared key is supported; signature cannot be chosen as Authentication method.

- L2TP over IPsec connects over IKEv1.

- Addressing mode must be set to Manual.

- Only one L2TP over IPsec tunnel can be configured per VDOM.

These limitations do not apply to IKEv2 mode.

<!-- page 3451 -->

Organizations that manage a mixed environment (Windows, macOS, iOS, Android) can use the wizard to deploy a VPN tunnel that automatically aligns with each OS’s native VPN client defaults.

### Example 1: Configure L2TP over IPsec tunnel for native VPN clients

In this example, the FortiGate acts as a VPN gateway to provide secure internet access (SIA) through the shared WAN on port2, and for remote access to the Internal network through port9. The settings are compatible for Windows, Android, and macOS/iOS clients connecting through L2TP over IPsec. However, connecting from a Windows client is demonstrated here. User authentication is based on pre-defined usergroup *local-group* that contains a local user called *userc*.

**To configure L2TP IPsec tunnel from a template for Windows, Android, and macOS:**

**1.** Go to *VPN > VPN Wizard*. **2.** Name the VPN tunnel, select *Native client remote access* template, and click *Begin*. **3.** Configure the VPN tunnel settings, then click *Next*:

| **Parameter** | **Value** |
|---|---|
| *Protocol* | L2TP over IPsec |
| *Client OS* | Windows |
| **Parameter** | **Value** |
| *Authentication method* | Pre-Shared key |
| *Pre-Shared key* | Enter the pre-shared key |
| *User group* | local-group |

<!-- page 3452 -->

**4.** Set *Addresses to assign to connected endpoints* to *10.130.1.1-10.130.1.20*, then click *Next*.

**5.** Configure the local FortiGate options, then click *Next*:

<!-- page 3453 -->

| **Parameter** | **Value** |
|---|---|
| *Incoming interface that binds* *to tunnel* | port2 |
| *Local interface* | port9 |
| *Local Address* | all |

**6.** Review the configuration, then click *Submit*.

Only Android 12 and below are supported for L2TP VPN.

**To configure L2TP connection for Windows:**

**1.** Open *VPN* or go to *Settings > Network & internet*. **2.** Add and configure a VPN:

<!-- page 3454 -->

| **Parameter** | **Value** |
|---|---|
| *VPN provider* | Windows (built-in) |
| *Connection name* | Enter a connection name. |
| *Server name or address* | Enter your FortiGate Firewall's hostname or IP address. |
| *VPN type* | L2TP/IPsec with pre-shared key |
| *Pre-shared key* | Enter the pre-shared key. |
| *Type of sign-in info* | Username and password |
| *Username (optional)* | Enter the username. |
| *Password (optional)* | Enter the password. |

**3.** Click *Save*.

**To configure L2TP IPsec tunnel in the CLI:**

```
config user group
    edit "local-group"
        set member "usera" "userc"
    next
end
config vpn ipsec phase1-interface
    edit "windows"
        set type dynamic
        set interface "port1"
        set ike-version 1
        set peertype any
        set net-device disable
        set proposal aes256-sha512 aes256-sha256 aes256-sha1
        set dhgrp 19 14 2
        set wizard-type dialup-l2tp
        set psksecret <password>
    next
end
config vpn ipsec phase2-interface
    edit "windows"
        set phase1name "windows"
        set proposal aes256-sha512 aes256-sha256 aes256-sha1
        set pfs disable
        set keepalive enable
        set encapsulation transport-mode
        set l2tp enable
    next
end
config vpn l2tp
    set status enable
    set eip 10.130.1.20
    set sip 10.130.1.1
    set enforce-ipsec enable
    set usrgrp "local-group"
end
config firewall address
    edit "windows_range"
        set type iprange
        set start-ip 10.130.1.1
        set end-ip 10.130.1.20
    next
end
```

<!-- page 3455 -->
Three policies are created:

- One to allow L2TP traffic into the WAN interface

- One to allow VPN traffic to the local subnet

- One to allow VPN traffic to the Internet

```
config firewall policy
    edit 3
        set name "vpn_windows_l2tp"
        set srcintf "windows"
        set dstintf "port2"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "L2TP"
    next
    edit 4
        set name "vpn_windows_local_allow"
        set srcintf "l2t.root"
        set dstintf "port9"
        set action accept
        set srcaddr "windows_range"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set nat enable
    next
    edit 5
        set name "vpn_windows_utm_allow"
        set srcintf "l2t.root"
        set dstintf "port2"
        set action accept
        set srcaddr "windows_range"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set nat enable
    next
end
config router static
    edit 2
        set dst 10.130.0.0 255.255.0.0
        set device "l2t.root"
    next
end
```

<!-- page 3456 -->
**To check the IPsec phase1/phase2 interface status:**

```
  # diagnose vpn ike gateway list
  vd: root/0
  name: windows_0
  version: 1
  interface: port1 7
  addr: 172.16.200.1:4500 -> 172.16.200.254:64916
  tun_id: 172.16.200.254/::10.0.0.15
  remote_location: 0.0.0.0
  network-id: 0
  transport: UDP
  created: 19s ago
  peer-id: 31.1.1.198
  peer-id-auth: no
  nat: me peer
  pending-queue: 0
  IKE SA: created 1/1
                      established 1/1
                                       time 20/20/20 ms
  IPsec SA: created 1/1
                        established 1/1
                                         time 0/0/0 ms
   id/spi: 16 ccfbf5c901e3899f/547217d62b9bc1ef
   direction: responder
   status: established 19-19s ago = 20ms
   proposal: aes256-sha1
   key: cd7c7a2385ef9085-30a95bab3c1a6178-4dea8ede135046e0-fbb2c44074b6fd74
   QKD: no
   PQC-KEM (IKE): no
   PQC-KEM (all IPsec): no
   lifetime/rekey: 28800/28510
   DPD sent/recv: 00000000/00000000
   peer-id: 31.1.1.198
  # diagnose vpn tunnel list
  list all ipsec tunnel in vd 0
  ------------------------------------------------------
  name=windows_0 ver=1 serial=10 172.16.200.1:4500->172.16.200.254:64916 nexthop=0.0.0.0 tun_
  id=172.16.200.254 tun_id6=::10.0.0.15 status=up dst_mtu=1500 weight=1 country=ZZ
  bound_if=7 real_if=7 lgwy=static/1 tun=intf mode=dial_inst/3 encap=none options[0x23a8]=npu rgwy-
  chg rport-chg frag-rfc
                         run_state=0 role=primary accept_traffic=1 overlay_id=0
  parent=windows index=0
  proxyid_num=1 child_num=0 refcnt=6 ilast=0 olast=42955707 ad=/0
  stat: rxp=6 txp=0 rxb=696 txb=0
  dpd: mode=on-demand on=1 status=ok idle=60000ms retry=3 count=0 seqno=0
  natt: mode=keepalive draft=32 interval=10 remote_port=64916
  fec: egress=0 ingress=0
  proxyid=windows proto=17 sa=1 ref=2 serial=1 transport-mode add-route
   src: 17:172.16.200.1-172.16.200.1:1701
   dst: 17:172.16.200.254-172.16.200.254:0
   SA:
        ref=3 options=1a7 type=00 soft=0 mtu=1454 expire=3563/0B replaywin=2048
        seqno=401 esn=0 replaywin_lastseq=00000006 qat=0 hash_search_len=1
   life: type=01 bytes=0/0 timeout=3589/3600
   dec: spi=a91127c2 esp=aes key=32
  e54c49f9205f06ff55e9e974eefa00079bd57466041cf0a0512a11193a533a36
        ah=sha1 key=20 3eca7a57dda0ae2dbdf589f2798a2539b3ca774b
   enc: spi=c8be2f10 esp=aes key=32
  008379628c4d67a232fb43dd2b7606bb43c8e02a731df7b90833485e2bb9f522
        ah=sha1 key=20 0291e163d22963ebe01bc8cc075cfabef935c10d
   dec:pkts/bytes=6/696, enc:pkts/bytes=0/0
   npu_flag=00 npu_rgwy=0.0.0.0:0 npu_lgwy=0.0.0.0:0npu_selid=e
   dec_npuid=0 enc_npuid=0 dec_engid=-1 enc_engid=-1 dec_saidx=-1 enc_saidx=-1
  ------------------------------------------------------
  name=windows ver=1 serial=2 172.16.200.1:0->0.0.0.0:0 nexthop=0.0.0.0 tun_id=10.0.0.1 tun_
  id6=::10.0.0.1 status=up dst_mtu=0 weight=1
  bound_if=7 real_if=0 lgwy=static/1 tun=intf mode=dialup/2 encap=none options[0x228]=npu frag-rfc
  role=primary accept_traffic=1 overlay_id=0
  proxyid_num=0 child_num=1 refcnt=3 ilast=42955707 olast=42955707 ad=/0
  stat: rxp=30 txp=0 rxb=3480 txb=0
  dpd: mode=on-demand on=0 status=ok idle=20000ms retry=3 count=0 seqno=0
natt: mode=none draft=0 interval=0 remote_port=0
fec: egress=0 ingress=0
  # diagnose debug enable
  # diagnose debug app ike -1
  # diagnose debug app fnbam -1
  ike V=root:0:ccfbf5c901e3899f/0000000000000000:16: responder: main mode get 1st message...
  ...
  ike V=root:0:windows: adding new dynamic tunnel for 172.16.200.254:64916
  ike V=root:0:windows_0: tunnel created tun_id 172.16.200.254/::10.0.0.15 remote_location 0.0.0.0
  ike V=root:0:windows_0: added new dynamic tunnel for 172.16.200.254:64916
  ike V=root:0:windows_0:16: established IKE SA ccfbf5c901e3899f/547217d62b9bc1ef
  ike V=root:0:windows_0: DPD disabled, not negotiated
  ike V=root:0:windows_0:16: check peer route: if_addr4_rcvd=0, if_addr6_rcvd=0, mode_cfg=0
  ike V=root:0:windows_0:16: no pending Quick-Mode negotiations
  ike V=root:0: udp comes 172.16.200.254:64916->172.16.200.1:4500,ifindex=7,vrf=0,len=448....
  ike V=root:0: IKEv1 exchange=Quick id=ccfbf5c901e3899f/547217d62b9bc1ef:00000001 len=444 vrf=0
  ...
  ike V=root:0:windows_0:16:61: received NATOA-i 31.1.1.198
  ike V=root:0:windows_0:16:61: received NATOA-r 172.18.68.206
  ike V=root:0:windows_0:16:61: peer proposal is: peer:17:31.1.1.198-31.1.1.198:1701,
  me:17:172.18.68.206-172.18.68.206:1701
  ike V=root:0:windows_0:16:windows:61: trying
  ike V=root:0:windows_0:16:61: L2TP selectors 17:172.18.68.206-172.18.68.206:1701 -> 17:31.1.1.198-
  31.1.1.198:1701
  ike V=root:0:windows_0:16:61: transport mode, override with 17:172.16.200.1-172.16.200.1:1701 ->
  17:172.16.200.254-172.16.200.254:0
  ike V=root:0:windows_0:16:windows:61: matched phase2
  ike V=root:0:windows_0:16:windows:61: dynamic client
  ike V=root:0:windows_0:16:windows:61: my proposal:
  ike V=root:0:windows_0:16:windows:61: proposal id = 1:
  ike V=root:0:windows_0:16:windows:61:
                                         protocol id = IPSEC_ESP:
  ike V=root:0:windows_0:16:windows:61:
                                            trans_id = ESP_AES_CBC (key_len = 256)
  ike V=root:0:windows_0:16:windows:61:
                                            encapsulation = ENCAPSULATION_MODE_TRANSPORT
  ike V=root:0:windows_0:16:windows:61:
                                               type = AUTH_ALG, val=SHA2_512
  ike V=root:0:windows_0:16:windows:61:
                                            trans_id = ESP_AES_CBC (key_len = 256)
  ike V=root:0:windows_0:16:windows:61:
                                            encapsulation = ENCAPSULATION_MODE_TRANSPORT
  ike V=root:0:windows_0:16:windows:61:
                                               type = AUTH_ALG, val=SHA2_256
  ike V=root:0:windows_0:16:windows:61:
                                            trans_id = ESP_AES_CBC (key_len = 256)
  ike V=root:0:windows_0:16:windows:61:
                                            encapsulation = ENCAPSULATION_MODE_TRANSPORT
  ike V=root:0:windows_0:16:windows:61:
                                               type = AUTH_ALG, val=SHA1
  ike V=root:0:windows_0:16:windows:61: incoming proposal:
  ike V=root:0:windows_0:16:windows:61: proposal id = 1:
  ike V=root:0:windows_0:16:windows:61:
                                         protocol id = IPSEC_ESP:
  ike V=root:0:windows_0:16:windows:61:
                                            trans_id = ESP_AES_CBC (key_len = 256)
  ike V=root:0:windows_0:16:windows:61:
                                            encapsulation = UDP_ENCAPSULATION_MODE_TRANSPORT_
  RFC3947
  ike V=root:0:windows_0:16:windows:61:
                                               type = AUTH_ALG, val=SHA1
  ike V=root:0:windows_0:16:windows:61: negotiation result
  ike V=root:0:windows_0:16:windows:61: proposal id = 1:
  ike V=root:0:windows_0:16:windows:61:
                                         protocol id = IPSEC_ESP:
  ike V=root:0:windows_0:16:windows:61:
                                            trans_id = ESP_AES_CBC (key_len = 256)
  ike V=root:0:windows_0:16:windows:61:
                                            encapsulation = ENCAPSULATION_MODE_TRANSPORT
  ike V=root:0:windows_0:16:windows:61:
                                               type = AUTH_ALG, val=SHA1
  ike V=root:0:windows_0:16:windows:61: using udp transport mode.
  ike V=root:0:windows_0:16:61: sending NATOA-i 172.16.200.254
  ike V=root:0:windows_0:16:61: sending NATOA-r 172.16.200.1
  ike V=root:0:windows_0:16:windows:61: replay protection enabled
  ike V=root:0:windows_0:16:windows:61: SA life soft seconds=3589.
  ike V=root:0:windows_0:16:windows:61: SA life hard seconds=3600.
  ike V=root:0:windows_0:16:windows:61: IPsec SA selectors #src=1 #dst=1
  ike V=root:0:windows_0:16:windows:61: src 0 7 17:172.16.200.1-172.16.200.1:1701
  ike V=root:0:windows_0:16:windows:61: dst 0 7 17:172.16.200.254-172.16.200.254:0
  ike V=root:0:windows_0:16:windows:61: add dynamic IPsec SA selectors 183
  ike V=root:0:windows_0:16:windows:61: added dynamic IPsec SA proxyids new 1 183
  ike V=root:0:windows:61: add route 172.16.200.254/255.255.255.255 gw 172.16.200.254 oif windows
  (51) metric 15 priority 1
  ike V=root:0:windows_0:16:windows:61: tunnel 1 of VDOM limit 0/0
  ike V=root:0:windows_0:16:windows:61: add IPsec SA: SPIs=a91127c2/c8be2f10
  ike 0:windows_0:16:windows:61: IPsec SA dec spi a91127c2 key
  32:E54C49F9205F06FF55E9E974EEFA00079BD57466041CF0A0512A11193A533A36 auth
  20:3ECA7A57DDA0AE2DBDF589F2798A2539B3CA774B
  ike 0:windows_0:16:windows:61: IPsec SA enc spi c8be2f10 key
  32:008379628C4D67A232FB43DD2B7606BB43C8E02A731DF7B90833485E2BB9F522 auth
  20:0291E163D22963EBE01BC8CC075CFABEF935C10D
  ike V=root:0:windows_0:16:windows:61: transport mode encapsulation is enabled
  ike V=root:0:windows_0:16:windows:61: added IPsec SA: SPIs=a91127c2/c8be2f10
  ike V=root:0:windows_0:16:windows:61: sending SNMP tunnel UP trap
  ike V=root:0:windows_0: tunnel up event
  ...
```

<!-- page 3459 -->
### Additional configuration: LDAP authentication for L2TP over IPsec

The L2TP over IPsec tunnel example above uses local user authentication. As an alternative, LDAP can be used to authenticate against an Active Directory. However, due to PPP protocol limitations, LDAP authentication over L2TP requires PAP as the authentication protocol on the Windows client. MS-CHAPv2 (the Windows default) is not compatible with LDAP and will cause the connection to fail.

**To configure LDAP authentication on FortiGate:**

**1.** Configure the LDAP server in *User & Authentication > LDAP Servers*. **2.** Create a user group in *User & Authentication > User Groups*, and add the LDAP server as a remote group member mapped to the appropriate AD group. **3.** In the `config vpn l2tp configuration`, replace the local user group with the LDAP-backed user group:

```
config vpn l2tp
    set status enable
    set eip 10.130.1.20
    set sip 10.130.1.1
    set enforce-ipsec enable
    set usrgrp "ldap-group"
end
```

<!-- page 3460 -->
**To configure PAP on the Windows VPN client:**

After saving the VPN connection, PAP must be explicitly set on the VPN adapter. Without this step, the connection will fail at the PPP authentication stage.

**1.** Open *Network Connections* and locate the VPN adapter. **2.** Right-click the adapter and select *Properties*. **3.** On the *Security* tab, under *Allow these protocols*, select *Unencrypted password (PAP)*. **4.** Click *OK*.

PAP transmits credentials in plaintext at the PPP layer. However, the L2TP session runs inside an IPsec tunnel, so credentials are protected by IPsec encryption in transit.

**Troubleshooting:**

If PAP is not configured on the Windows client, the connection fails at the PPP authentication stage. The following errors appear in the L2TP debug log on FortiGate (`diagnose debug app l2tp -1`):

```
RCV: CHAP Response id(1)
SND: CHAP Failure id(1) msg(Authentication Fail!O1)
MSCHAP-v2 peer authentication failed for remote host <username>: LCP Terminate_Request id(5) len
(25)
Connection terminated.
```

If this occurs, verify that PAP is selected in the Windows VPN adapter *Security* tab and retry the connection.

### Example 2: Configure IKEv2 IPsec tunnel for native VPN clients

In this example, the FortiGate acts as a VPN gateway to provide secure internet access (SIA) through the shared WAN on port13, and for remote access to the Internal network through port2. The settings are compatible for Windows and Android clients only connecting through IKEv2. However, connecting from a Windows client is demonstrated here. Signature authentication is used, and user authentication is based on RADIUS authentication. Alternatively, local user authentication can also be used.

Signature authentication must be used, which means an appropriate server certificate signed by a CA should be used. The CA certificate also needs to be installed on the endpoints to verify the server certificate. Furthermore, the certificate requires a proper SAN definition. On the client configuration, the server IP or FQDN must match the SAN.

This example assumes certificates and RADIUS server have already been configured and installed. For detailed information about certificate and RADIUS configurations, see Windows native IKEv2 VPN with user certificate on page 3478.

<!-- page 3461 -->

**To configure IKEv2 IPsec tunnel from a template for Windows:**

**1.** Go to *VPN > VPN Wizard*. **2.** Name the VPN tunnel, select *Native client remote access* template, and click *Begin*. **3.** Configure the VPN tunnel settings, then click *Next*:

| **Parameter** | **Value** |
|---|---|
| *Protocol* | IKEv2 |
| *Shared WAN* | port13 |
| *Authentication method* | Signature |
| *Certificate names* | test1 The certificate should have a proper SAN defined with either the IP or FQDN of the VPN gateway. |
| *Peer Certificate CA* | CA_Cert_1 CA certificate to verify the client’s user certificate. Must be configured but not applicable in this scenario. |
| *User group* | radius-group Alternatively, you can also use a local user and group here. |

**4.** Set *Addressing mode for connected endpoints* to *Manual* and set *Addresses to assign to connected* *endpoints* to *10.130.1.1-10.130.1.20*, then click *Next*.

<!-- page 3462 -->

**5.** Configure the local FortiGate options, then click *Next*:

| **Parameter** | **Value** |
|---|---|
| *Incoming interface that binds* *to tunnel* | port1 |
| *Local interface* | port2 |
| *Local Address* | all |

**6.** Review the configuration, then click *Submit*.

<!-- page 3463 -->

**To configure IKEv2 VPN connection for Windows:**

**1.** Open *VPN* or go to *Settings > Network & internet*. **2.** Add and configure a VPN:

<!-- page 3464 -->

| **Parameter** | **Value** |
|---|---|
| *VPN provider* | Windows (built-in) |
| *Connection name* | Enter a connection name. |
| *Server name or address* | Enter your VPN Gateway’s FQDN or IP address. Windows uses the server name or address to verify the SAN field. Therefore this must match. In case it doesn’t match, the connection will fail with an error: |
| *VPN type* | IKEv2 |
| *Type of sign-in info* | Username and password |
| *Username (optional)* | Enter the username. |
| *Password (optional)* | Enter the password. |

<!-- page 3465 -->

**3.** Click *Save*. Windows VPN can support many types of EAP methods. When username and password is used, it defaults to EAP-MSCHAP v2. This can be seen when you edit the properties of the VPN network adapter, and view the *Security tab*.

**To configure IKEv2 IPsec tunnel for Windows in the CLI:**

```
config vpn ipsec phase1-interface
    edit "ikev2_native"
        set type dynamic
        set interface "port1"
        set ike-version 2
        set authmethod signature
        set net-device disable
        set mode-cfg enable
        set proposal aes256-sha256 aes256gcm-prfsha256 aes256gcm-prfsha384
        set dhgrp 20 14 2
        set eap enable
        set eap-identity send-request
        set wizard-type dialup-ikev2
        set authusrgrp "radius-group"
        set certificate "test1"
        set peer "ikev2_native_peer"
        set assign-ip-from name
        set dns-mode auto
        set ipv4-name "ikev2_native_range"
    next
end
config vpn ipsec phase2-interface
    edit "ikev2_native"
        set phase1name "ikev2_native"
        set proposal aes256gcm aes256-sha1 aes128-sha1
        set pfs disable
        set keepalive enable
    next
end
config firewall policy
    edit 1
        set name "vpn_ikev2_native_local_allow"
        set uuid 402dbbe2-0de4-51f1-202f-ea123f6da629
        set srcintf "ikev2_native"
        set dstintf "port2"
        set action accept
        set srcaddr "ikev2_native_range"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set nat enable
    next
    edit 2
        set name "vpn_ikev2_native_utm_allow"
        set uuid 402fbab4-0de4-51f1-97c2-2e4456a64492
        set srcintf "ikev2_native"
        set dstintf "port13"
        set action accept
        set srcaddr "ikev2_native_range"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set nat enable
    next
end
config firewall address
    edit "ikev2_native_range"
        set uuid 402b4d9e-0de4-51f1-c355-1375e255836b
        set type iprange
        set start-ip 10.130.1.1
        set end-ip 10.130.1.20
    next
end
config router static
    edit 1
        set gateway 172.16.200.254
        set device "port1"
    next
end
```

<!-- page 3467 -->
**To check the IPsec phase1/phase2 interface status:**

```
# diagnose vpn ike gateway list
vd: root/0
name: ikev2_native_0
version: 2
interface: port1 7
addr: 172.16.200.4:4500 -> 172.16.200.254:64917
tun_id: 10.130.1.1/::10.0.0.5
remote_location: 0.0.0.0
network-id: 0
transport: UDP
created: 9s ago
eap-user: test_rad
2FA: no
assigned IPv4 address: 10.130.1.1/0.0.0.0
nat: me peer
pending-queue: 0
PPK: no
IKE SA: created 1/1
                     established 1/1
                                      time 230/230/230 ms
IPsec SA: created 1/1
                       established 1/1
                                        time 0/0/0 ms
  id/spi: 89 bc5aa3bb99c0963c/290cf660b0977bf5
  direction: responder
  status: established 9-8s ago = 230ms
  proposal: aes256-sha256
  child: no
  SK_ei: 1f769b39b6e45680-bc358b9bbd82e462-5f0843ec67ac6a5a-56ef87e3cd629067
  SK_er: 094a6134c1e9e472-8730eb86ceb92a04-292ea04fa3514643-1ad51077fc429420
  SK_ai: 1cb620c46998be6e-aaa2136a04ccae9a-d478963782112a87-c35806662125531b
  SK_ar: 9d3c9205a68e9efb-3d95fce5b3bbb81a-b2642e584c509f6c-08be1b3cd27a2a02
  PPK: no
  message-id sent/recv: 0/7
  QKD: no
  PQC-KEM (IKE): no
  PQC-KEM (all IPsec): no
  lifetime/rekey: 86400/86121
  DPD sent/recv: 00000000/00000000
# diagnose vpn tunnel list
list all ipsec tunnel in vd 0
------------------------------------------------------
name=ikev2_native ver=2 serial=4 172.16.200.4:0->0.0.0.0:0 nexthop= tun_id=10.0.0.2 tun_
id6=::10.0.0.2 status=up dst_mtu=0 weight=1
bound_if=7 real_if=0 lgwy=static/1 tun=intf mode=dialup/2 encap=none options[0x228]=npu frag-rfc
role=primary accept_traffic=1 overlay_id=0
proxyid_num=0 child_num=1 refcnt=3 ilast=42973580 olast=42973580 ad=/0
stat: rxp=203 txp=0 rxb=31104 txb=0
dpd: mode=on-demand on=0 status=ok idle=20000ms retry=3 count=0 seqno=0
natt: mode=none draft=0 interval=0 remote_port=0
fec: egress=0 ingress=0
------------------------------------------------------
name=ikev2_native_0 ver=2 serial=6 172.16.200.4:4500->172.16.200.254:64917 nexthop= tun_
id=10.130.1.1 tun_id6=::10.0.0.5 status=up dst_mtu=0 weight=1 country=ZZ
bound_if=7 real_if=0 lgwy=static/1 tun=intf mode=dial_inst/3 encap=none options[0x23a8]=npu rgwy-
chg rport-chg frag-rfc
                        run_state=0 role=primary accept_traffic=1 overlay_id=0
parent=ikev2_native index=0
proxyid_num=1 child_num=0 refcnt=6 ilast=0 olast=42973580 ad=/0
stat: rxp=72 txp=0 rxb=11248 txb=0
dpd: mode=on-demand on=1 status=ok idle=20000ms retry=3 count=0 seqno=0
natt: mode=keepalive draft=0 interval=10 remote_port=64917
fec: egress=0 ingress=0
proxyid=ikev2_native proto=0 sa=1 ref=2 serial=1 add-route
  src: 0:0.0.0.0-255.255.255.255:0
  dst: 0:10.130.1.1-10.130.1.1:0
  SA:
       ref=4 options=4a7 type=00 soft=0 mtu=1280 expire=43173/0B replaywin=2048
       seqno=1 esn=0 replaywin_lastseq=00000002 qat=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=43189/43200
  dec: spi=5c8e4a53 esp=aes key=32
34420e33f9e18eea020278fdeadfc111aa099f84e1dd2a0f25ec20fd242bff9f
       ah=sha1 key=20 4a4f61a0a89017d5ac711be76adb3631b1f24be5
  enc: spi=ec7bfcfc esp=aes key=32
80a0b64bdf7e1caca170a0641dca00dd657629af8913c5baeacc209edc4ccac3
       ah=sha1 key=20 ebd8bc8a2f88cd2dc8a2232fdadb7fc627694a77
  dec:pkts/bytes=72/11248, enc:pkts/bytes=0/0
  npu_flag=02 npu_rgwy=172.16.200.254:64917 npu_lgwy=172.16.200.4:4500npu_selid=3
  dec_npuid=1 enc_npuid=0 dec_engid=-1 enc_engid=-1 dec_saidx=3 enc_saidx=-1
# diagnose debug enable
# diagnose debug app ike -1
# diagnose debug app fnbam -1
ike V=root:0: udp comes 172.16.200.254:1012->172.16.200.4:500,ifindex=7,vrf=0,len=624....
ike V=root:0: IKEv2 exchange=SA_INIT id=bc5aa3bb99c0963c/0000000000000000 len=624
...
ike V=root:0:ikev2_native:89: reassembled fragmented message
ike V=root:0:ikev2_native:89: responder received AUTH msg
ike V=root:0:ikev2_native:89: processing notify type MOBIKE_SUPPORTED
ike V=root:0:ikev2_native:89: peer identifier IPV4_ADDR 172.17.249.189
ike V=root:0:ikev2_native:89: eap-peer=yes
ike V=root:0:ikev2_native:89: re-validate gw ID
ike V=root:0:ikev2_native:89: gw validation OK
...
ike V=root:0:ikev2_native:89: responder preparing EAP identity request
ike V=root:0:ikev2_native:89: local cert, subject='172.18.68.209', issuer='eku-ca'
ike V=root:0:ikev2_native:89: local CA cert, subject='eku-ca', issuer='eku-ca'
...
ike V=root:0:ikev2_native:89: sent IKE msg (AUTH_RESPONSE): 172.16.200.4:4500-
>172.16.200.254:64917, len=148, vrf=0, id=bc5aa3bb99c0963c/290cf660b0977bf5:00000001, oif=7
ike V=root:0: udp comes 172.16.200.254:64917->172.16.200.4:4500,ifindex=7,vrf=0,len=100....
ike V=root:0: IKEv2 exchange=AUTH id=bc5aa3bb99c0963c/290cf660b0977bf5:00000002 len=96
ike 0: in
BC5AA3BB99C0963C290CF660B0977BF52E2023080000000200000060300000442BFE21A653DCF88A4F0CA11AD6C68644EC
CF0388EE7FB9AB1E00C94DD75AE4A1D24007C230347591E0B69DADA0D9878F315EDC6D47851E78EF816D43CBA95A67
ike 0:ikev2_native:89: dec
BC5AA3BB99C0963C290CF660B0977BF52E20230800000002000000313000000400000011025A000D01746573745F726164
ike V=root:0:ikev2_native:89: responder received EAP msg
ike V=root:0:ikev2_native:89: send EAP message to FNBAM
ike V=root:0:ikev2_native:89: initiating EAP authentication
ike V=root:0:ikev2_native: EAP user "test_rad"
ike V=root:0:ikev2_native: auth group radius-group
ike V=root:0:ikev2_native: EAP 24730597347332 pending
...
ike V=root:0:ikev2_native:89 EAP 24730597347332 result FNBAM_CHALLENGED
[1098] __rad_del_job_timer-
[1386] freeze_auth_session-
ike V=root:0:ikev2_native: EAP challenged for user "test_rad"
ike V=root:0:ikev2_native:89: responder preparing EAP pass through message
ike 0:ikev2_native:89: enc 0000001A015B00160410812E67D63D7945B8A54A6049EEA98733050403020105
ike 0:ikev2_native:89: out
BC5AA3BB99C0963C290CF660B0977BF52E202320000000020000006030000044669A4D0DFD7FC82E33253FD3AEB8ED5D55
0976ED0D67F21B71DB16A0ABEB36BC652DCC055A81D59E5A36C27E1BE94EF9135A01ED5E27E4009BBB1DEF26EC8925
ike V=root:0:ikev2_native:89: sent IKE msg (AUTH_RESPONSE): 172.16.200.4:4500-
>172.16.200.254:64917, len=96, vrf=0, id=bc5aa3bb99c0963c/290cf660b0977bf5:00000002, oif=7
ike V=root:0: udp comes 172.16.200.254:64917->172.16.200.4:4500,ifindex=7,vrf=0,len=84....
ike V=root:0: IKEv2 exchange=AUTH id=bc5aa3bb99c0963c/290cf660b0977bf5:00000003 len=80
ike 0: in
BC5AA3BB99C0963C290CF660B0977BF52E20230800000003000000503000003439E6158679F4F96936D70706661FE64307
3C60362D82775DCB70395B4B3FC89F31EF9D45E142EB6BB224B76BE92F1EE3
ike 0:ikev2_native:89: dec
BC5AA3BB99C0963C290CF660B0977BF52E202308000000030000002A300000040000000A025B0006031A
ike V=root:0:ikev2_native:89: responder received EAP msg
ike V=root:0:ikev2_native:89: send EAP message to FNBAM
ike V=root:0:ikev2_native: EAP 24730597347332 pending
...
[672] __group_match-Use 'test_rad' for user group matching.
[710] __group_match-Check if radius-server is a group member
[716] __group_match-Group 'radius-group' passed group matching
[719] __group_match-Add matched group 'radius-group'(7)
[276] find_matched_usr_grps-Passed group matching
[1024] update_auth_token_session-config does not require 2fa
[336] fnbamd_comm_send_result-Sending result 0 (nid 0) for req 24730597347332, len=2784
[668] destroy_auth_silent-delete session 24730597347332
[1938] handle_child_rsp-Auth rsp 24730597347332, session created, line 126
[1650] fnbamd_rad_stop-
[1271] __rad_stop-
[545] __rad_udp_close-closed.
[1266] __rad_conn_stop-Stop rad conn timer.
[1098] __rad_del_job_timer-
ike V=root:0:ikev2_native:89 EAP 24730597347332 result FNBAM_SUCCESS
ike V=root:0:ikev2_native: EAP succeeded for user "test_rad" group "radius-group" 2FA=no
ike V=root:0:ikev2_native:89: responder preparing EAP pass through message
...
ike V=root:0:ikev2_native:89: responder received AUTH msg
ike V=root:0:ikev2_native:89: peer identifier IPV4_ADDR 172.17.249.189
ike V=root:0:ikev2_native:89: eap-peer=yes
ike V=root:0:ikev2_native:89: auth verify done
ike V=root:0:ikev2_native:89: responder AUTH continuation
ike V=root:0:ikev2_native:89: authentication succeeded
ike V=root:0:ikev2_native:89: responder creating new child
ike V=root:0:ikev2_native:89: mode-cfg type 1 request 0:''
ike V=root:0:ikev2_native: mode-cfg allocate 10.130.1.1/0.0.0.0
ike V=root:0:ikev2_native:89: mode-cfg using allocated IPv4 10.130.1.1
...
ike V=root:0:ikev2_native_0: tunnel created tun_id 10.130.1.1/::10.0.0.5 remote_location 0.0.0.0
ike V=root:0:ikev2_native_0: added new dynamic tunnel for 172.16.200.254:64917
ike V=root:0:ikev2_native_0:89: established IKE SA bc5aa3bb99c0963c/290cf660b0977bf5
ike V=root:0:ikev2_native_0:89: check peer route: if_addr4_rcvd=0, if_addr6_rcvd=0, mode_cfg=1
ike V=root:0:ikev2_native_0:89: mode-cfg assigned (1) IPv4 address 10.130.1.1
ike V=root:0:ikev2_native_0:89: mode-cfg send (3) IPv4 DNS(1) 172.17.254.148
ike V=root:0:ikev2_native_0:89: mode-cfg send (3) IPv4 DNS(2) 8.8.8.8
ike V=root:0:ikev2_native_0:89: mode-cfg IPv6 DNS ignored, no IPv6 DNS servers found
ike V=root:0:ikev2_native_0:89:ikev2_native:1: replay protection enabled
ike V=root:0:ikev2_native_0:89:ikev2_native:1: set sa life soft seconds=43189.
ike V=root:0:ikev2_native_0:89:ikev2_native:1: set sa life hard seconds=43200.
ike V=root:0:ikev2_native_0:89:ikev2_native:1: IPsec SA selectors #src=1 #dst=1
ike V=root:0:ikev2_native_0:89:ikev2_native:1: src 0 7 0:0.0.0.0-255.255.255.255:0
ike V=root:0:ikev2_native_0:89:ikev2_native:1: dst 0 7 0:10.130.1.1-10.130.1.1:0
ike V=root:0:ikev2_native_0:89:ikev2_native:1: add dynamic IPsec SA selectors 483
ike V=root:0:ikev2_native_0:89:ikev2_native:1: added dynamic IPsec SA proxyids new 1 483
ike V=root:0:ikev2_native:1: add route 10.130.1.1/255.255.255.255 gw 10.130.1.1 oif ikev2_native
(49) metric 15 priority 1
ike V=root:0:ikev2_native_0:89:ikev2_native:1: tunnel 1 of VDOM limit 0/0
ike V=root:0:ikev2_native_0:89:ikev2_native:1: add IPsec SA: SPIs=5c8e4a53/ec7bfcfc
ike 0:ikev2_native_0:89:ikev2_native:1: IPsec SA dec spi 5c8e4a53 key
32:34420E33F9E18EEA020278FDEADFC111AA099F84E1DD2A0F25EC20FD242BFF9F auth
20:4A4F61A0A89017D5AC711BE76ADB3631B1F24BE5
ike 0:ikev2_native_0:89:ikev2_native:1: IPsec SA enc spi ec7bfcfc key
32:80A0B64BDF7E1CACA170A0641DCA00DD657629AF8913C5BAEACC209EDC4CCAC3 auth
20:EBD8BC8A2F88CD2DC8A2232FDADB7FC627694A77
ike V=root:0:ikev2_native_0:89:ikev2_native:1: added IPsec SA: SPIs=5c8e4a53/ec7bfcfc
ike V=root:0:ikev2_native_0:89:ikev2_native:1: sending SNMP tunnel UP trap
ike V=root:0:ikev2_native_0: tunnel up event assigned address 10.130.1.1
...
```

<!-- page 3471 -->
## Native VPN as dialup client - iOS

When FortiGate is configured as a dialup VPN server, Apple devices, such as iPhones or iPads, with dynamic or unknown IP addresses can establish secure connections over the Internet to access private resources protected by FortiGate.

In this example, the FortiGate protects a local network (10.10.111.0/24) that a remote user on an iOS device needs to securely access over the Internet using a VPN connection. The FortiGate is configured as a dialup VPN server on wan1, and the iOS device is the dial-up IPsec VPN client.

You can configure dialup IPsec VPN with an iOS device as the dialup client using the VPN Wizard in the GUI or the CLI.

**To configure IPsec VPN with an iOS device as the dialup client in the GUI:**

**1.** Configure a local user: **a.** Go to *User & Authentication > User Definition* and click *Create New*. **b.** Set the *User Type* to *Local User*, then click *Next*. **c.** Set the *Login Credentials*, then click *Next*:

- *Username*: *vpnuser1*

- *Password*: Enter a suitable password **d.** Disable *Two-factor Authentication*, then click *Next*. **e.** Set *User Account Status* to *Enabled* and disable *User Group*, then click *Submit*. **2.** Configure a local user group: **a.** Go to *User & Authentication > User Groups* and click *Create New*. **b.** Configure the following:

| **Field** | **Value** |
|---|---|
| Name | vpngroup |
| Type | Firewall |
| Members | vpnuser1 |

**c.** Click *OK*. For other types of authentication, such as LDAP, PKI, or SAML, see User & Authentication on page 3924.

<!-- page 3472 -->

**3.** Go to *VPN > VPN Wizard*. **4.** Enter a name for the VPN in the *Tunnel name* field. In this example, *ios_client* **5.** Set *Select a template* to *Native client remote access*. **6.** Click *Begin*. **7.** Configure the *VPN tunnel* settings:

| **Field** | **Value** |
|---|---|
| Protocol | L2TP over IPsec |
| Client OS | macOS/iOS |
| Share WAN | wan1 |
| Authentication method | Pre-shared key |
| Pre-shared key | Enter a suitable key. The same pre-shared key is used by the remote user on the iOS device to connect to the dialup VPN. |
| User group | vpngroup |

**8.** Click *Next*. **9.** Configure the *Remote endpoint* settings:

| **Field** | **Value** |
|---|---|
| Addresses to assign to connected endpoints | 10.10.2.1-10.10.2.200 |

**10.** Click *Next*. **11.** Configure the *Local FortiGate* settings:

| **Field** | **Value** |
|---|---|
| Incoming interface that binds to tunnel | wan1 Disable Create and add interface to zone. |
| Local interface | lan |
| Local address | local_network Click + to create a new address object with *Type* set to *Subnet* and *IP/Netmask* set to *10.10.111.0/24*, if not already configured. |

**12.** Click *Next*. **13.** Review the configuration and, if everything is correct, click *Submit*. The IPsec VPN is configured and is visible on the *VPN > VPN Tunnels* page.

<!-- page 3473 -->

**To configure IPsec VPN with an iOS device as the dialup client in the CLI:**

**1.** Configure a local user:

```
config user local
    edit "vpnuser1"
        set type password
        set passwd ******
    next
end
```

**2.** Configure a local user group:

```
config user group
    edit "vpngroup"
        set member "vpnuser1"
    next
end
```

**3.** Configure the internal interface. The LAN interface connects to the corporate internal network. Traffic from this interface routes out the IPsec VPN tunnel. Creating an address group for the protected network behind this FortiGate causes traffic to this network group to go through the IPsec tunnel.

```
config system interface
    edit "lan"
        set vdom "root"
        set ip 10.10.111.1 255.255.255.0
    next
end
config firewall address
    edit "local_subnet_1"
        set subnet 10.10.111.0 255.255.255.0
    next
end
config firewall addrgrp
    edit "local_network"
        set member "local_subnet_1"
    next
end
```

**4.** Configure the WAN interface. The WAN interface is the interface connected to the ISP. It can be configured in static mode (as shown here), DHCP, or PPPoE mode. It is recommended to configure it with a static IP address to ensure that the IPsec VPN configuration on the on the iOS device stays unchanged if the WAN IP changes on the FortiGate. The IPsec tunnel is established over the WAN interface.

```
config system interface
    edit "wan1"
        set vdom "root"
        set ip 203.0.113.249 255.255.255.0
    next
end
```

<!-- page 3474 -->
**5.** Configure the client address pool. You must create a firewall address to assign an IP address to a client from the address pool.

```
config firewall address
    edit "client_range"
        set type iprange
        set comment "VPN client range"
        set start-ip 10.10.2.1
        set end-ip 10.10.2.200
    next
end
```

**6.** Configure the IPsec phase1-interface. PSK is used as the authentication method in this example. Signature authentication is also an option.

```
config vpn ipsec phase1-interface
    edit "ios_client"
        set type dynamic
        set interface "wan1"
        set ike-version 1
        set peertype any
        set net-device disable
        set proposal aes256-sha512 aes256-sha256 aes256-sha1
        set dhgrp 19 14 2
        set wizard-type dialup-l2tp
        set psksecret ********
    next
end
```

**7.** Configure the IPsec phase2-interface:

```
config vpn ipsec phase2-interface
    edit "ios_client"
        set phase1name "ios_client"
        set proposal aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305
        set pfs disable
    next
end
```

**8.** Configure a firewall policy to allow client traffic flow over the IPsec VPN tunnel to the FortiGate’s lan interface:

```
config firewall policy
    edit 1
        set name "inbound"
        set srcintf "ios_client"
        set dstintf "lan"
        set srcaddr "client_range"
        set dstaddr "local_network"
        set action accept
        set schedule "always"
        set service "ALL"
    next
end
```

<!-- page 3475 -->
**To configure the iOS device:**

**1.** On the iOS device, go to *Settings > General > VPN & Device Management > VPN* and select *Add VPN* *Configuration*. **2.** Configure the following details:

| **Field** | **Value** |
|---|---|
| Type | IPsec |
| Description | Enter a suitable description. |
| Server | 203.0.113.249 (the wan1 IP address of the FortiGate the is configured as the IPsec VPN dialup server) |
| Account | vpnuser1 (the local user configured on the FortiGate) |
| Password | Enter the password configured for the user. |
| Secret | Enter the pre-shared key that is configured on the FortiGate. |

**3.** Leave the remaining settings as their default values and press *Done*. **4.** Go to *Settings > General > VPN & Device Management > VPN* **5.** Highlight the IPsec VPN configuration (indicated by a checkmark) and press the *Not Connected* toggle to enable the VPN. **6.** If prompted, enter your user credentials. **7.** The *VPN Status* changes to *Connected* and a VPN icon appears at the top of the screen.

**To verify the tunnel status in the GUI:**

**1.** On the FortiGate, go to *Dashboard > Network Monitor > VPN*. **2.** Find the new tunnel, *ios_client_0* in this example, and check the statuses of the *Phase 1* and *Phase 2* selectors.

Successfully established dialup IPsec VPN tunnels are displayed using a parent name followed by an index, creating a structured and organized association with the parent tunnel. For example, the parent name *ios_client* results in tunnel names such as *ios_client_0*, *ios_client_1*, and so on.

**3.** Hover the cursor over the tunnel name to see additional details.

<!-- page 3476 -->

**To verify the tunnel status in the CLI:**

**1.** Verify the IPsec Phase 1 tunnel status on the FortiGate:

```
FortiGate # diagnose vpn ike gateway list name ios_client_0
vd: root/0
name: ios_client_0
version: 1
interface: wan1 3
addr: 203.0.113.249:4500 -> 198.51.100.171:40398
tun_id: 198.51.100.171/::10.0.0.8
remote_location: 0.0.0.0
network-id: 0
transport: UDP
created: 22s ago
xauth-user: vpnuser1
2FA: no
peer-id: 0.0.0.0
peer-id-auth: no
assigned IPv4 address: 10.10.2.1/255.255.255.255
nat: me peer
pending-queue: 0
IKE SA: created 1/1
                     established 1/1
                                      time 330/330/330 ms
IPsec SA: created 1/1
                       established 1/1
                                        time 280/280/280 ms
  id/spi: 5 456ee87e1ccab0d5/a2d3d3f43d7c1147
  direction: responder
  status: established 22-22s ago = 330ms
  proposal: aes256-sha256
  key: c5b56bf00a715ad4-7332f707363766b5-9d7fc85b5003227c-18ab12ec2a8c4823
  QKD: no
  PQC-KEM (IKE): no
  PQC-KEM (all IPsec): no
  lifetime/rekey: 3600/3307
  DPD sent/recv: 00000000/00000000
  peer-id: 0.0.0.0
```

Note that FortiGate acts as the responder, establishes the IPsec tunnel with remote iOS device with IP 198.51.100.171 over UDP NAT-T port 4500 on its wan1 interface, and dynamically assigns a VPN IP of 10.10.2.1 to the iOS device. The authenticated username is also displayed in `xauth-user` field. **2.** Verify the IPsec Phase 2 tunnel status on either the Branch or HQ:

```
FortiGate # diagnose vpn tunnel list name ios_client_0
list ipsec tunnel by names in vd 0
------------------------------------------------------
name=ios_client_0 ver=1 serial=a 203.0.113.249:4500->198.51.100.171:40398
nexthop=203.0.113.250 tun_id=198.51.100.171 tun_id6=::10.0.0.8 status=up dst_mtu=1200 weight=1
bound_if=3 real_if=3 lgwy=static/1 tun=intf mode=dial_inst/3 encap=none/74664 options
[123a8]=npu rgwy-chg rport-chg frag-rfc
                                         run_state=0 role=primary accept_traffic=1 overlay_
id=0
parent=ios_client index=0
proxyid_num=1 child_num=0 refcnt=7 ilast=42956699 olast=42956699 ad=/0
stat: rxp=0 txp=0 rxb=0 txb=0
dpd: mode=on-demand on=1 status=ok idle=20000ms retry=3 count=0 seqno=0
natt: mode=keepalive draft=32 interval=10 remote_port=40398
fec: egress=0 ingress=0
proxyid=ios_client proto=0 sa=1 ref=2 serial=1 add-route
  src: 0:10.10.111.0-10.10.111.255:0
  dst: 0:10.10.2.1-10.10.2.1:0
  SA:
       ref=3 options=20083 type=00 soft=0 mtu=1118 expire=3032/0B replaywin=2048
       seqno=1 esn=0 replaywin_lastseq=00000000 qat=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=3588/3600
  dec: spi=1bddf144 esp=aes key=32
7b869ab5470bcd36ea84772b526081067fedbfb3c82347d67da27624d757750c
       ah=sha256 key=32 e25c84a309cdb0ab1dd2b1fd2953e5c74a4b0b9a8ad20cbcf046edf5edd3174e
  enc: spi=01e1446e esp=aes key=32
030d2fd16ce78591ccc87ff28e8bc74b7a4a11acaab7fe54f5abea9609f02cd1
       ah=sha256 key=32 45a02f1476faa30afcf55fdb4a058464702983076bf7877ef27201e75e9ba786
  dec:pkts/bytes=0/0, enc:pkts/bytes=0/0
  npu_flag=00 npu_rgwy=198.51.100.171 npu_lgwy=203.0.113.249 npu_selid=4 dec_npuid=0 enc_
npuid=0
```

<!-- page 3477 -->
Note the decryption, encryption, and authentication keys negotiated in Phase 2 to protect subnets under the `src` and `dst` fields. FortiOS also automatically adds the dynamically assigned VPN IP of 10.10.2.1 to its traffic selectors for dialup tunnel for_client_0.

**To verify traffic through the IPsec tunnel:**

**1.** On the iOS device with public IP 198.51.100.171 open an app that has the ping utility and initiate ICMP requests the a machine in the 10.10.111.0/24 network, then verify that traffic goes through:

```
# ping 10.10.111.3
PING 10.10.111.3 (10.10.111.3) 56(84) bytes of data.
64 bytes from 10.10.111.3: icmp_seq=1 ttl=62 time=9.82 ms
64 bytes from 10.10.111.3: icmp_seq=2 ttl=62 time=0.809 ms
```

**2.** On FortiGate, run a sniffer trace for ICMP packets destined to 10.10.111.3:

```
# diagnose sniffer packet any 'host 10.10.111.3’ 4 0 l
Using Original Sniffing Mode
interfaces=[any]
filters=[host 10.10.111.3]
2024-11-05 12:06:05.509711 ios_client_0 in 10.10.2.1 -> 10.10.111.3: icmp: echo request
2024-11-05 12:06:05.509791 lan out 10.10.2.1 -> 10.10.111.3: icmp: echo request
2024-11-05 12:06:05.518809 lan in 10.10.111.3 -> 10.10.2.1: icmp: echo reply
2024-11-05 12:06:05.518899 ios_client_0 out 10.10.111.3 -> 10.10.2.1: icmp: echo reply
```

The ICMP request packets are received on ios_client_0 tunnel interface and routed to the lan interface. ICMP reply packets are received on the lan interface and routed back out on ios_client_0 tunnel interface. For more information, see Performing a sniffer trace or packet capture on page 5605. **3.** Optionally, run real time IKE debug using appropriate filters for troubleshooting if the IPsec tunnel does not come up:

<!-- page 3478 -->

```
FortiGate # diagnose vpn ike log filter rem-addr4 198.51.100.171
FortiGate # diagnose debug application ike -1
FortiGate # diagnose debug enable
```

For more information, see VPN IPsec troubleshooting on page 3770.

## Windows native IKEv2 VPN with user certificate

In this example, we configure remote access VPN for a Windows environment where remote clients use the built-in VPN client to connect over IKEv2 to the FortiGate VPN gateway. IKEv2 with Extensible Authentication Protocol – Transport Layer Security (EAP-TLS) using mutual certificate authentication is configured. Mutual certificate authentication means that both the client and server use certificates to identify themselves. Pre-shared Keys and password authentication are not used.

EAP-TLS is compatible with RADIUS, which is handled by the Network Policy Server (NPS) on the Windows server. Certificates are generated and distributed through Active Directory Certificate Services (AD CS). An additional certificate is used to identify the VPN gateway.

### Topology

### Prerequisites

### Windows server

This example assumes that the following Windows server roles are installed and available:

- NPS (RADIUS)

- AD CS with a generated CA

- Group Policy Management

- DNS server

It is also assumed that a connection is established between the NPS and FortiGate, and a DNS entry exists for the NPS that the FortiGate can resolve.

### Domain and users

Users are defined in the Active Directory and belong to various groups. The NPS (RADIUS) server defines a different policy for each group and returns the name of each group in a FortiGate Vendor-specific attribute (12356).

<!-- page 3479 -->

This example has 2 groups in the fortiad.info domain:

| **AD Group** | **Vendor-specific attribute group name** | **User** |
|---|---|---|
| FortiAD\MIS | rad_mis | tsmith (Tom Smith) |
| FortiAD\Finance | rad_finance | dparker (Dan Parker) |

### Certificates

The following certificates are required:

- CA certificate for EAP-TLS to sign the client and server certificates.

- Client certificate for EAP-TLS used by the windows client.

- Server certificate for EAP-TLS used by the server providing RADIUS authentication.

- VPN certificate used to identify the FortiGate dialup gateway.

To further detail the purpose of each type of certificate:

| **Certificate Type** | **Details** |
|---|---|
| CA certificate | The CA certificate must be able to sign other certificates. It is created after AD CSs CA role installation.The CA certificate is automatically installed on the server that is hosting the AD CS role. In this example, that server is also hosting the NPS and DNS server. The *Key Usage* specifies *Certificate Signing*. In this example: |
| **Certificate Type** | **Details** |
| Client certificate | The client certificate is stored in the personal user certificate store and is used to authenticate the user. The certificate has *Client Authentication* and a SAN of the user's name, and is signed by the CA. The CA is stored in *Current User > Trusted Root Certification Authorities*. In this example: |
| **Certificate Type** | **Details** |
| Server certificate | The NPS certificate must be in the hosting server's certificate store so that the NPS can access it. It has *Server Authentication* and a SAN DNS name to match the server's IP address. |
| VPN gateway certificate | The FortiGate generates a CSR and stores the private key for this VPN gateway certificate. This CSR is signed by the Windows CA and uploaded to the FortiGate. The certificate has a SAN indicating the FQDN which resolves to the VPN gateway’s WAN interface. Clients should use the FQDN to connect to the VPN. In this example: |
| **Certificate Type** | **Details** |

<!-- page 3480 -->

<!-- page 3481 -->

<!-- page 3482 -->

For instructions on how to configure various parts of the Windows server and certificates, see the following sections:

- Configure the Windows server on page 3496

- To create a certificate template to enable automatic enrollment for the user groups: on page 3496

- To create a group policy to enable automatic enrollment: on page 3497

- To verify that users are receiving certificates: on page 3498

- To generate and sign a CSR and import the signed certificate to the FortiGate: on page 3498

<!-- page 3483 -->

- To configure network policies on the RADIUS server: on page 3499

- To add the FortiGate as a RADIUS client: on page 3501

- To create a DNS entry for the VPN connection: on page 3502

### Configure the FortiGate

An VPN tunnel is configured using the VPN wizard to allow native windows clients to connect to the VPN using their built-in VPN clients. In this example, EAP-TLS is used, where each client uses their CA issued user certificate to authenticate against the NPS (RADIUS) server. FortiGate acts as a relay to pass the authentication requests to the RADIUS server. Subsequently, when the RADIUS identifies the user and user group from the client certificate, it returns the group-name via the Fortinet Vendor-Specific attribute 12356 to the FortiGate.

All traffic, including internet traffic, is routed through the tunnel. Role-based access control is used with different policies defined for each user group.

**To configure the RADIUS server and user groups in the GUI:**

**1.** Go to *User & Authentication > RADIUS Servers* and click *Create New*. **2.** Configure the following:

| **Field** | **Value** |
|---|---|
| **Name** | win-10.88.0.1 |
| **IP/Name** | 10.88.0.1 |
| **Secret** | <secret> |

For better security, use RADSEC. **3.** Click *OK*. **4.** Go to *User & Authentication > User Groups* and click *Create new*. **5.** Set *Name* to *rad_finance*. **6.** In the *Remote Groups* section, click *Add*. **a.** Set *Remote Server* to *win-10.88.0.1*. **b.** Set *Groups* to Specify and enter the group name: *rad_finance* **c.** Click *OK*. **7.** Click *OK*. **8.** Click *Create new* again to create a second group named *rad_mis*.

**To configure IPsec VPN in the GUI:**

**1.** Go to *VPN > IPsec Wizard*. **2.** Enter a name for the VPN, such as *ikev2_native*. **3.** Set *Template type* to *Remote Access*, then click *Begin*.

<!-- page 3484 -->

**4.** In the *VPN tunnel* settings page, configure the following:

| **Field** | **Value** |
|---|---|
| **VPN Client Type** | Native |
| **Protocol** | IKEv2 |
| **Client OS** | Defaults to Windows and Android |
| **Shared WAN** | WAN (port3) |
| **Authentication method** | Signature (For IKEv2 native VPNs, PSK is not supported) |
| **Certificate name** | vpn.fortiad.local The VPN gateway certificate |
| **Peer certificate CA** | FortiAD_CA_Cert CA certificate the signed the remote, server and VPN certificates |
| **EAP peer identification** | EAP identity request |
| **User group** | rad_mis Authentication on individual policies is configured later. |
| **DNS Server** | Use System DNS |

<!-- page 3485 -->

**5.** Click *Next*. **6.** In the *Remote endpoint* settings page, configure the following:

| **Field** | **Value** |
|---|---|
| **Addressing mode for** **connected endpoints** | Manual |
| **Addresses to assign to** **connected endpoints** | 10.130.1.1-10.130.1.20 |
| **Subnet for connected** **endpoints** | 255.255.255.255 |

**7.** Click *Next*. **8.** In the *Local FortiGate* settings page, configure the following:

<!-- page 3486 -->

| **Field** | **Value** |
|---|---|
| **Incoming interface that** **binds to tunnel** | (WAN) port3 |
| **Create and add interface to** **zone** | Disable |
| **Local interface** | DMZ (port2) |
| **Local Address** | DMZ_Network (10.88.0.0/24) |

**9.** Click *Next*. **10.** On the final review page, review the settings that will be installed. Since we will configure additional local policies, we will rename the current Remote to local policy to *vpn_* *ikev2_native_mis_allow*.

**11.** Click *Submit*. **12.** After the VPN tunnel is configured, edit the tunnel:

<!-- page 3487 -->

**a.** Under *Authentication*, change *User group* from *Specify* to *Inherit from policy*. **b.** Click *OK*.

**To configure the firewall policies in the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy*. Two policies are configured by default for from the ikev2_native to local, and ikev2_native to Internet. **2.** Edit the ikev2_native to local policy. **a.** Set *User/group* to *rad_mis*. **b.** Set *Destination* to specific servers accessible by MIS. For instance, EMS, FAZ, FAC, Webserver1 and Webserver2. **c.** Click *OK*. **3.** Copy and Paste the previous policy then click *Edit*. **a.** Set the name to *vpn_ikev2_native_finance_allow*. **b.** Change the *User/group* to *rad_finance*. **c.** Set the *Destination* to specific servers accessible by MIS. For instance, Webserver1, Webserver2 and Finance. **d.** Enable the policy. **e.** Click *OK*. **4.** Edit the ikev2_native to Internet policy to apply inspection that is appropriate for Internet traffic.

**To review the configurations in CLI:**

```
config vpn ipsec phase1-interface
    edit "VPN1"
        set type dynamic
        set interface "port1"
        set ike-version 2
        set authmethod signature
        set peertype any
        set net-device disable
        set mode-cfg enable
        set ipv4-dns-server1 192.168.1.100
        set proposal aes128-sha256 aes256-sha256 aes128-sha1
        set localid "vpn.lab.local"
        set dpd on-idle
        set dhgrp 14 5 2
        set eap enable
        set eap-identity send-request
        set certificate "vpn.lab.local"
        set ipv4-start-ip 10.58.58.1
        set ipv4-end-ip 10.58.58.10
        set ipv4-split-include "10/8_net"
        set dpd-retryinterval 60
    next
end
config vpn ipsec phase2-interface
    edit "VPN1"
        set phase1name "VPN1"
        set proposal aes128-sha256 aes256-sha256 aes128-sha1
        set pfs disable
        set keepalive enable
        set src-addr-type name
        set dst-addr-type name
        set src-name "all"
        set dst-name "all"
    next
end
```

<!-- page 3488 -->
### Configure the Windows client

The configuration is done on a Windows 10 endpoint.

**To add VPN connection and configure a VPN interface:**

**1.** Open the *Settings* page and go to *Network & Internet > VPN*. **2.** Click *Add a VPN connection*. **3.** Configure the following:

| **VPN provider** | Windows (built-in) |
|---|---|
| **Connection name** | vpn.lab.local |
| **Server name or address** | vpn.lab.local |
| **VPN type** | IKEv2 |
| **Type of sign-in info** | Certificate |

<!-- page 3489 -->

**4.** Click *Save*. **5.** If you connected immediately but not all the certificates are in place or trusted, you may get an error like the following:

Click *Connect* to continue anyway. **6.** To explicitly trust the signing CA, go to *Network & Internet > Status* and, under *Advanced network settings*, click *Change adapter options*. **7.** Select the VPN connection then click *Change settings of this connection*, or right-click on the connection and select *Properties*: **a.** Go to the *Security* tab and, in the *Authentication* section, click *Properties*. **b.** Enable *Verify the server's identity by validating the certificate*. **c.** Disable *Connect to these servers*. **d.** In the *Trusted Root Certificate Authorities* list, select the CA *fortiad-WIN-EMS-CA*.

<!-- page 3490 -->

**e.** Click *OK*, then click *OK* again.

**To test the connection:**

**1.** Log in to the Windows endpoint as user1. **2.** Open the network settings and connect to the *VPN_IKEv2_Cert* VPN.

<!-- page 3491 -->

**3.** In the Windows command prompt, use ipconfig /all to see the interface details:

```
C:\Users\tsmith.FORTIAD\Downloads>ipconfig /all
Windows IP Configuration
   Host Name . . . . . . . . . . . . : WIN10-01
   Primary Dns Suffix
                       . . . . . . . : fortiad.info
   Node Type . . . . . . . . . . . . : Hybrid
   IP Routing Enabled. . . . . . . . : No
   WINS Proxy Enabled. . . . . . . . : No
   DNS Suffix Search List. . . . . . : fortiad.info
…
PPP adapter VPN_IKEv2_Cert:
   Connection-specific DNS Suffix
                                   . :
   Description . . . . . . . . . . . : VPN_IKEv2_Cert
   Physical Address. . . . . . . . . :
   DHCP Enabled. . . . . . . . . . . : No
   Autoconfiguration Enabled . . . . : Yes
   IPv4 Address. . . . . . . . . . . : 10.130.1.1 (Preferred)
   Subnet Mask . . . . . . . . . . . : 255.255.255.255
   Default Gateway . . . . . . . . . : 0.0.0.0
   DNS Servers . . . . . . . . . . . : 8.8.8.8
                                       208.91.112.52
   NetBIOS over Tcpip. . . . . . . . : Enabled
```

<!-- page 3492 -->
**4.** Pinging the internet and server should be successful.

**5.** Pinging unauthorized devices should be unsuccessful.

<!-- page 3493 -->

**6.** On the FortiGate, view the remote user on the *Dashboard > Network Monitor > VPN* page.

**7.** Go to the *Command Palette* (CTRL+P) *> CLI Diagnostics*. Search for *vpn ike gateway* and open the debug console. The outputs of the tunnel debugs are displayed.

```
vd: root/0
name: ikev2_native_0
version: 2
interface: port3 5
addr: 203.0.113.249:4500 -> 198.51.100.3:4500
tun_id: 10.130.1.1/::10.0.0.18
remote_location: 0.0.0.0
network-id: 0
transport: UDP
created: 4678s ago
eap-user: tsmith@fortiad.info
2FA: no
groups:
  rad_mis 9
assigned IPv4 address: 10.130.1.1/0.0.0.0
pending-queue: 0
PPK: no
IKE SA: created 1/1
                     established 1/1
                                      time 80/80/80 ms
IPsec SA: created 1/2
                       established 2/2
                                        time 0/0/0 ms
  id/spi: 6 020e1a72f1bf999a/e218cfa16a453939
  direction: responder
  status: established 4678-4678s ago = 80ms
  proposal: aes256-sha256
  child: no
  SK_ei: 7da383e491891e5d-d62d626f5acbe51d-8832e851c4f073ea-87789a94fde89285
  SK_er: 1f47117a7826662b-ee20090c11fa947a-6688c2ee7a2aa15e-19de24909f48cda6
  SK_ai: 9e7b3ee3b514acab-702ebb53eba7495a-7c82f9dcf03c8cb3-9968d852aca1ddbf
  SK_ar: 9cd8ac3ac823e4ab-a641c7ce3610ba72-403e39f1e17a25a7-1029eb2b51c49d4a
  PPK: no
  message-id sent/recv: 25/11
  QKD: no
  PQC-KEM (IKE): no
  PQC-KEM (all IPsec): no
  lifetime/rekey: 86400/81451
  DPD sent/recv: 00000019/00000019
```

<!-- page 3494 -->
**8.** Running real-time debugs shows the negotiations as the tunnel comes up.

```
# diagnose debug application ike -1
Debug messages will be on for 30 minutes.
# diagnose debug application fnbamd -1
Debug messages will be on for 30 minutes.
# diagnose debug enable
# ike V=root:0: udp comes 198.51.100.3:500->203.0.113.249:500,ifindex=5,vrf=0,len=1104....
…
ike V=root:0:1b7426f242a51912/0000000000000000:7: SA proposal chosen, matched gateway ikev2_
native
ike V=root:0:ikev2_native:ikev2_native: created connection: 0x55f5098c82f0 5 203.0.113.249-
>198.51.100.3:500.
ike V=root:0:ikev2_native:7: processing notify type NAT_DETECTION_SOURCE_IP
ike V=root:0:ikev2_native:7: processing NAT-D payload
ike V=root:0:ikev2_native:7: NAT not detected
ike V=root:0:ikev2_native:7: process NAT-D
ike V=root:0:ikev2_native:7: processing notify type NAT_DETECTION_DESTINATION_IP
ike V=root:0:ikev2_native:7: processing NAT-D payload
ike V=root:0:ikev2_native:7: NAT not detected
ike V=root:0:ikev2_native:7: process NAT-D
ike V=root:0:ikev2_native:7: processing notify type FRAGMENTATION_SUPPORTED
ike V=root:0:ikev2_native:7: responder preparing SA_INIT msg
ike V=root:0:ikev2_native:7: create NAT-D hash local 203.0.113.249/500 remote 198.51.100.3/500
ike V=root:0:ikev2_native:7: sending CERTREQ payload (len=21)
…
ike V=root:0:ikev2_native:7: sent IKE msg (SA_INIT_RESPONSE): 203.0.113.249:500-
>198.51.100.3:500, len=341, vrf=0, id=1b7426f242a51912/63966ac9bbf0227d, oif=5
…
ike V=root:0: IKEv2 exchange=AUTH
…
ike V=root:0:ikev2_native:7: reassembled fragmented message
ike V=root:0:ikev2_native:7: responder received AUTH msg
ike V=root:0:ikev2_native:7: processing notify type MOBIKE_SUPPORTED
ike V=root:0:ikev2_native:7: peer identifier IPV4_ADDR 198.51.100.3
ike V=root:0:ikev2_native:7: eap-peer=yes
ike V=root:0:ikev2_native:7: re-validate gw ID
ike V=root:0:ikev2_native:7: gw validation OK
ike V=root:0:ikev2_native:7: received peer certreq '0D905DFB98916D025BF658D03BF82C3C1F399EFD'
…
ike V=root:0:ikev2_native:7: responder preparing EAP identity request
ike V=root:0:ikev2_native:7: local cert, subject='vpn.fortiad.local', issuer='fortiad-WIN-EMS-
CA'
ike V=root:0:ikev2_native:7: local CA cert, subject='fortiad-WIN-EMS-CA', issuer='fortiad-WIN-
EMS-CA'
ike V=root:0:ikev2_native:7: splitting payload len=2759 into 3 fragments
…
ike V=root:0:ikev2_native:7: sent IKE msg (AUTH_RESPONSE): 203.0.113.249:4500-
>198.51.100.3:4500, len=1124, vrf=0, id=1b7426f242a51912/63966ac9bbf0227d:00000001, oif=5
…
ike V=root:0:ikev2_native:7: responder received EAP msg
ike V=root:0:ikev2_native:7: send EAP message to FNBAM
ike V=root:0:ikev2_native:7: initiating EAP authentication
ike V=root:0:ikev2_native: EAP user "tsmith@fortiad.info"
ike V=root:0:ikev2_native: auth candidate group 'rad_mis' 9
ike V=root:0:ikev2_native: auth candidate group 'rad_finance' 10
…
ike V=root:0:ikev2_native:7 EAP 128797701255176 result FNBAM_CHALLENGED
ike V=root:0:ikev2_native: EAP challenged for user "tsmith@fortiad.info"
ike V=root:0:ikev2_native:7: responder preparing EAP pass through message
…
[672] __group_match-Use 'tsmith@fortiad.info' for user group matching.
[710] __group_match-Check if win-10.88.0.1 is a group member
[716] __group_match-Group 'rad_mis' passed group matching
[719] __group_match-Add matched group 'rad_mis'(9)
[710] __group_match-Check if win-10.88.0.1 is a group member
[269] find_matched_usr_grps-Passed group matching
[1012] update_auth_token_session-config does not require 2fa
[357] fnbamd_comm_send_result-Sending result 0 (nid 0) for req 128797701255176, len=2838
[2048] handle_child_rsp-Auth rsp 128797701255176, session created, line 36
ike V=root:0:ikev2_native:7 EAP 128797701255176 result FNBAM_SUCCESS
ike V=root:0:ikev2_native: user 'tsmith@fortiad.info' authenticated group 'rad_mis' 9
ike V=root:0:ikev2_native:7: responder preparing EAP pass through message
…
ike V=root:0:ikev2_native:7: responder received AUTH msg
ike V=root:0:ikev2_native:7: peer identifier IPV4_ADDR 198.51.100.3
ike V=root:0:ikev2_native:7: eap-peer=yes
ike V=root:0:ikev2_native:7: auth verify done
ike V=root:0:ikev2_native:7: responder AUTH continuation
ike V=root:0:ikev2_native:7: authentication succeeded
ike V=root:0:ikev2_native:7: responder creating new child
ike V=root:0:ikev2_native:7: mode-cfg type 1 request 0:''
ike V=root:0:ikev2_native: mode-cfg allocate 10.130.1.1/0.0.0.0
ike V=root:0:ikev2_native:7: mode-cfg using allocated IPv4 10.130.1.1
…
ike V=root:0:ikev2_native:7:ikev2_native:38: comparing selectors
ike V=root:0:ikev2_native:7:ikev2_native:38: matched by rfc-rule-3
ike V=root:0:ikev2_native:7:ikev2_native:38: phase2 matched by subset
ike V=root:0:ikev2_native:7:ikev2_native:38: using mode-cfg override 0:10.130.1.1-10.130.1.1:0
…
ike V=root:0:ikev2_native_0:7:ikev2_native:38: added IPsec SA: SPIs=e996330c/449bb83a
ike V=root:0:ikev2_native_0:7:ikev2_native:38: sending SNMP tunnel UP trap
ike V=root:0:ikev2_native_0: tunnel up event assigned address 10.130.1.1
ike V=root:0:ikev2_native_0: user 'tsmith@fortiad.info' 10.130.1.1 groups 1
```

<!-- page 3496 -->
### Configure the Windows server

The Windows server includes AD-CS, a RADIUS server, and a DNS server.

After the AD CS role has been installed and configured, the CA is ready to sign certificates.

Users and groups are defined first. The groups are configured to automatically receive certificates and relay membership to the FortiGate for granular access control through group matching in policies.

RADIUS is used to authorize connecting users. The RADIUS server returns users' groups with the access-accept response, to indicate to the FortiGate what groups the users belong to.

**To create a certificate template to enable automatic enrollment for the user groups:**

**1.** Open *Certification Authority*. **2.** In the navigation pane, expand the new CA, right-click *Certificate Template* and click *Manage*. **3.** Configure a new certificate template: **a.** Right-click the *User* template and click *Duplicate Template*. **b.** On the *General* tab, enter a *Template display name*, such as *User Auto Enroll*. **c.** Enable *Publish certificate in Active Directory* and *Do not automatically reenroll...*.

<!-- page 3497 -->

**d.** Configure the remaining settings as required, then go to the *Request Handling* tab. **e.** Disable *Allow private key to be exported* and select *Enroll subject without requiring any user input*. **f.** On the *Security* tab, in *Group or user name*, click *Add*. **g.** Add AD groups where users needs to enroll. **h.** Select each group and, under *Permissions*, enable *Read*, *Enroll*, and *Autoenroll*. **i.** On the *Extensions* tab, click *Application Policies* then click *Edit*. **j.** Remove all of the policies expect for *Client Authentication*. **k.** Click *OK* then close the *Certificate Templates* console. **4.** In the navigation pane, right-click *Certificate Template* and click *New > Certificate Template to Issue*. **5.** Select the new certificate template, *User Auto Enroll*, then click *OK*.

**To create a group policy to enable automatic enrollment:**

**1.** Open the *Group Policy Management* console. **2.** In the navigation pane, go to *Forest:fortiad.info > Domains > fortiad.info*, and then click *Group Policy* *Objects*. **3.** Click *Action*, and then click *New*. **4.** Set a *Name* for the new GPO then click *OK*. **5.** Right-click the new GPO and click *Edit*. **6.** In the *Group Policy Management Editor* navigation pane, go to *User configuration > Policies > Windows* *Settings > Security Settings > Public Key Policies*. **7.** In the content pane, double-click *Certificate Services Client - Auto-Enrollment*. **8.** Set *Configuration Model* to *Enabled*. **9.** Enable *Renew expired certificates...* and *Update certificates...*.

<!-- page 3498 -->

**10.** Click *OK*.

**To verify that users are receiving certificates:**

**1.** Log into an endpoint with a domain user. **2.** On the server, open Certification Authority. **3.** Expand the CA and select *Issued Certificates*. **4.** Verify that the user logged into the endpoint is listed under *Requested Name*. You can also check the local user certificate store on the endpoint.

**To generate and sign a CSR and import the signed certificate to the FortiGate:**

**1.** On the FortiGate and go to *System > Certificates* and click *Create/Import > Generate CSR*. **2.** Configure the CSR:

| **Field** | **Value** |
|---|---|
| **Certificate Name** | vpn.fortiad.local |
| **ID Type** | Domain Name |
| **Domain Name** | vpn.fortiad.local |
| **Subject Alternative Name** | DNS:vpn.fortiad.local |

**3.** Configure the remaining settings as required, then click *OK*. **4.** Download the CSR to a location that is accessible to the CA server. **5.** Sign the CSR with the previously created CA: **a.** Open the command prompt as an administrator and enter the following:

```
certreq -submit -attrib "CertificateTemplate:WebServer" C:\CSR\vpn.fortiad.local.csr
```

The *Certification Authority List* window opens.

<!-- page 3499 -->

**b.** Select the CA and click *OK*. **c.** Save the signed certificate with a .cer file extension to a location that is accessible from the FortiGate. **6.** Import the signed certificate to the FortiGate: **a.** On the FortiGate, go to *System > Certificates* and click *Create/Import > Certificate*. **b.** Click *Import Certificate*. **c.** Set *Type* to *Local Certificate*. **d.** Click *Upload* and locate and select the signed certificate **e.** Click *Create* then click *OK*.

**To configure network policies on the RADIUS server:**

**1.** Open the *Network Policy Server* and, in the console tree, expand *Policies*. **2.** Right-click on *Network Policies* and click *New*. **3.** Enter a *Policy name*, such as *VPN-group-MIS*, then click *Next*. **4.** Under *Condition description* click *Add*: **a.** Select *User Groups*, then click *Add*. **b.** Click *Add Groups*. **c.** Enter the group name, *MIS*, click *Check Names* to confirm the group. **d.** Click *OK* in both windows. **5.** Click *Next*. **6.** Make sure that *Access granted* is selected, then click *Next*. **7.** On the *Configure Authentication Methods* page, click *Add* and add the EAP type *Microsoft: Smart Care or* *other certificate*. **8.** Edit the EAP type, select the previously generated certificate, then click *OK*. **9.** Deselect all of the *Less secure authentication methods* then click *Next*. **10.** Configure constraints as needed, then click *Next*. **11.** On the *Configure Settings* page, under *RADIUS Attributes*, select *Vendor Specific*, then click *Add*: **a.** In the *Attributes* list, select *Vendor-Specific*, then click *Add*.

**b.** In the *Attribute Information* window, click *Add*.

<!-- page 3500 -->

**c.** In the *Vendor-Specific Attribute Information* window, enter the *Vendor Code*, *12356*, and select *Yes. It* *conforms*. **d.** Click *Configure Attribute* and configure the following:

| **Field** | **Value** |
|---|---|
| **Vendor-assigned attribute** **number** | 1 |
| **Attribute format** | String |
| **Attribute value** | <Group Name returned to FortiGate> |

**e.** Click *OK* on all three windows and on the *Add Vendor Specific Attribute* window click *Close*. **12.** Click *Next*. **13.** On the *Completing New Network Policy* page, review the configuration, then click *Finish*. **14.** Duplicate the policy for *Finance*, and call the new policy *VPN-group-Finance*. **15.** Reorder the policies so that the two groups are one and two in the processing order.

<!-- page 3501 -->

**To add the FortiGate as a RADIUS client:**

**1.** Open the *Network Policy Server* and, in the console tree, expand *RADIUS Clients and Servers*.

**2.** Right-click on *RADIUS Clients* and click *New*.

**3.** Add the FortiGate as a RADIUS client:

| **Field** | **Value** |
|---|---|
| **Friendly name** | FGT |
| **Address** | 10.88.0.254 |
| **Shared Secret** | Manually enter the shared secret. |

<!-- page 3502 -->

**4.** Click *OK*.

**To create a DNS entry for the VPN connection:**

**1.** Open the *DNS Manager*. **2.** Go to *DC > Forward Lookup Zones* and select *lab.local*. **3.** Right click in the content pane and select *New Host (A or AAAA)*. **4.** Enter the VPN name. The FQDN should be auto-filled with *vpn.fortiad.local*. **5.** Enter an IP address (203.0.113.249). **6.** Click *Add Host*.

## Dialup VPN with certificate authentication

In a dialup VPN setup, a company may choose to use X.509 certificates as their authentication solution for remote users. This method verifies the remote user using a user certificate instead of a username and password. This method can be simpler for end users and more secure as it uniquely identifies each user.

<!-- page 3503 -->

Administrators need to issue unique user certificates to each user for remote access management. The user certificate can be verified by one of three methods: the subject field, common name, or the subject identity such as the user principle name in the Subject Alternative Name (SAN) field.

### Subject field verification

This is the basic method that verifies the subject string defined in the PKI user setting matches a substring in the subject field of the user certificate. For example:

```
config user peer
    edit "tsmith"
        set ca "CA_Cert_1"
        set subject "CN=Tom Smith"
    next
end
```

### Common name verification

In this method, administrators can define the CN string to match the common name (CN) in the subject field of the certificate. For example:

```
config user peer
    edit "tsmith"
        set ca "CA_Cert_1"
        set cn "Tom Smith"
    next
end
```

The matching certificate looks like the following:

<!-- page 3504 -->

A PKI user must be created on the FortiGate for each remote user that connects to the VPN with a unique user certificate.

### Principal name with LDAP integration

In this method, the PKI user setting references an LDAP server. When `mfa-mode` is set to `subject-identity`, the UPN in the user certificate’s SAN field is used to look up the user in the LDAP directory. If a match is found, then authentication succeeds. For example:

```
config user peer
    edit "ldap-peer"
        set ca "CA_Cert_1"
        set mfa-mode subject-identity
        set mfa-server "LDAP-fortiad"
    next
end
```

The matching certificate looks like the following:

<!-- page 3505 -->

This method is more scalable because only one PKI user needs to be created on the FortiGate. Remote users connect with their unique user certificate that are matched against users in the LDAP server.

The `two-factor` and `passwd` settings in the user peer configuration are not supported by IPsec. If enabled, the setting will be ignored.

```
config user peer
    edit <user>
        set two-factor enable
        set passwd **********
    next
end
```

### Certificate management

Dialup IPsec VPN with certificate authentication requires careful certificate management planning. Assuming that a company’s private certificate authority (CA) is used to generate and sign all the certificates, the following

<!-- page 3506 -->

certificates are needed:

| **Certificate type** | **Description** |
|---|---|
| Server certificate | The server certificate is used to identify the FortiGate IPsec dialup gateway. A CSR can be generated on the FortiGate and signed by the CA, or the CA can generate the private and public keys and export the certificate package to the FortiGate. |
| User certificate | The user certificate is generated and signed by the CA with unique CNs in the subject field and/or unique Principal Names in the SAN field. They are used to identify the user that is connecting to the VPN. User certificates must be installed on client machines. They should have an Enhanced Key Usage with Client Authentication. |
| CA certificate | The root CA certificate, and any subordinate CA that signed the actual user and server certificates, must be imported into the FortiGate and client machines. The CA certificate is used to verify the certificate chain of the server and user certificates. |

### Example

In this example, a dialup IPsec VPN tunnel is configured with certificate authentication using the subject field verification method and the LDAP integration method.

The company CA, named root CA, signs all the server and user certificates. The user, tsmith@fortiad.info, has a user certificate signed by root CA installed on their endpoint. The corresponding user account is also present under the company’s Active Directory.

This example shows VPN configurations in IKEv2. Starting with FortiClient 7.4.4, IKEv1 is no longer supported on the client. Therefore, plan accordingly when choosing your IKE version. Use IKEv2 if you plan on deploying FortiClient 7.4.4 and later.

There are five major steps to configure this example:

**1.** Importing the certificates **2.** Configuring user authentication **3.** Configuring the VPN **4.** Configuring FortiClient and the endpoints **5.** Testing and verifying the certificate authentication

<!-- page 3507 -->

### Importing the certificates

The server certificate and CA certificate need to be imported into the FortiGate.

**To import the server certificate:**

**1.** Go to *System > Certificates* and select *Import > Local Certificate*. **2.** For *Type*, select *PKCS #12 Certificate*. **3.** Upload the key file exported from the CA and enter the password. **4.** Click *OK*. The certificate now appears in the *Local Certificate* section.

<!-- page 3508 -->

<!-- page 3509 -->

**To import the CA certificate:**

**1.** Go to *System > Certificates* and select *Import > CA Certificate*. **2.** For *Type*, select *File*. **3.** Upload the CA certificate (usually a .CRT file). This certificate only contains the public key. **4.** Click *OK*. The certificate now appears in the *Remote CA Certificate* section.

<!-- page 3510 -->

If any subordinate CA is involved in signing the certificates, you need to import its certificate.

### Configuring user authentication

FortiGate PKI users do not appear in the GUI until at least one PKI user has been created in the CLI. The following instructions create the PKI users in the CLI.

**To configure PKI users for subject field verification:**

**1.** Create the PKI user and choose the CA certificate that was imported (if the certificate was signed by a subordinate CA, choose the subordinate CA’s certificate):

```
config user peer
    edit "tsmith"
        set ca "CA_Cert_1"
        set subject "CN=Tom Smith"
    next
end
```

For an example of CN field matching, see Common name verification. **2.** Create additional users as needed. **3.** Place the users into a peer group:

```
config user peergrp
    edit "pki-users"
        set member "tsmith" <user> ... <user>
    next
end
```

**To configure PKI users for LDAP integration:**

**1.** Configure the LDAP server that users connect to for authentication:

```
config user ldap
    edit "LDAP-fortiad"
        set server "10.88.0.1"
        set cnid "sAMAccountName"
        set dn "dc=fortiad,dc=info"
        set type regular
        set username "fortiad\\Administrator"
        set password ************
        set secure ldaps
        set ca-cert "CA_Cert_1"
        set port 636
    next
end
```

**2.** Configure the PKI user to reference the LDAP server using the CA certificate that was imported:

<!-- page 3511 -->

```
config user peer
    edit "ldap-peer"
        set ca "CA_Cert_1"
        set mfa-mode subject-identity
        set mfa-server "LDAP-fortiad"
    next
end
```

**3.** Place the user into a peer group:

```
config user peergrp
    edit "pki-ldap"
        set member "ldap-peer"
    next
end
```

### Configuring the VPN

To configure the tunnel, use the custom IPsec tunnel configuration method.

**To configure the remote access VPN:**

**1.** Go to *VPN > VPN Tunnels*. **2.** Click *Create new > Custom IPsec tunnel*. **3.** Enter the following *Network* configurations:

| **Field** | **Value** |
|---|---|
| Name | dialup_cert |
| IP version | IPv4 |
| Remote gateway | Dialup user |
| Interface | port3 |
| Mode config | Enabled. Select IPv4 |
| Assign client IP | Enabled. Select Range |
| IPv4 client IP range | 172.18.200.10-172.18.200.99 |
| IPv4 subnet mask | 255.255.255.255 |
| Certificate name | Choose your server certificate. In this example, vpn.fortiad.local |
| DNS | Use System DNS |
| IPv4 split tunnel | Enable if you do not want Internet traffic routed through this tunell. Select the subnet range which will be routed to this tunnel. |

**4.** Enter the following *Authentication* configurations:

<!-- page 3512 -->

| **Field** | **Value** |
|---|---|
| Method | Signature |
| Certificate name | Choose your server certificate, in this example, *vpn.fortiad.local*. |
| IKE | Version 2 |
| Accepted peer ID | Peer certificate group |
| Peer certificate group | Choose the PKI peer group based on the method you chose. For subject field verification, select *pki-users*. For LDAP integration, select *pki-ldap*. |
| EAP | Disabled. |

**5.** For Phase 1 proposal, use the default or select your custom settings. **6.** For Phase 2 selectors, click *Create new*:

| **Field** | **Value** |
|---|---|
| Name | dialup_cert |
| Local address | Subnet Address. Enter the address of the local subnet, in this case *10.88.0.0* *255.255.255.255*. |

**7.** Configure the remaining as needed then click *OK* to save. **8.** Review the tunnel settings:

<!-- page 3513 -->

<!-- page 3514 -->

**To configure the address objects:**

**1.** Create the address range for the dialup clients: **a.** Go to *Policy & Objects > Addresses* and select *Address*. **b.** Click *Create new*. **c.** For *Name*, enter *dialup_cert_client_range* . **d.** For *Type*, select *IP Range* and enter *172.18.200.10-172.18.200.99* in the *IP Range* field. **e.** Click *OK*. **2.** Create the address subnet for the destination 10.88.0.0/24: **a.** Click *Create new*. **b.** For *Name*, enter *DMZ_Network*. **c.** For *Type*, select *Subnet* and enter *10.88.0.0/24* in the *IP/Netmask* field. **d.** Click *OK*.

**To configure the firewall policy:**

**1.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **2.** Configure the following:

| **Field** | **Value** |
|---|---|
| Name | dialup_cert_in |
| Schedule | always |
| Action | ACCEPT |
| Incoming interface | dialup_cert |
| Outgoing Interface | port2 |
| Source | dialup_cert_client_range |
| Destination | DMZ_Network |
| Service | ALL |
| NAT | Enabled |

**3.** Configure the other settings as needed. **4.** Click *OK*.

### Configuring FortiClient and the endpoints

The following example is configured on a Windows PC with FortiClient 7.4.4. The VPN tunnel is directly configured on the client. However, for mass deployments, it is recommended to use EMS.

The user certificate and CA certificate must be installed on the endpoint device. They may be pushed by the administrator through group policies or another method. This example assumes that the user certificate and CA certificate are already installed on the endpoint.

<!-- page 3515 -->

**To verify the user and CA certificates:**

**1.** Open the Windows certificate manager (certmgr): **a.** In the Control Panel, type *Manage user certificate* in the search box. **b.** Click the result, *Manage user certificates*. **2.** Go to *Personal > Certificate*. The user certificate should be listed.

**3.** Go to *Trusted Root Certification Authorities > Certificates*. The company CA certificate should be listed.

**To configure the FortiClient endpoint settings:**

**1.** In FortiClient, click the *Remote Access* tab and add a new connection. **2.** Configure the following:

| **Field** | **Value** |
|---|---|
| Connection Name | vpn.fortiad.local |
| Remote Gateway | vpn.fortiad.local (This should resolve to 203.113.0.249) |
| Authentication Method | X.509 Certificate |
| Client Certificate | Select the user certificate from the Certificate Store. |
| Authentication (EAP) | Disable |

**3.** For other VPN settings, you can leave as default or update to match your FortiGate VPN settings.

<!-- page 3516 -->

**4.** Click *Save*.

### Testing and verifying the certificate authentication

**1.** On the client PC, open FortiClient and click the *Remote Access* tab. **2.** Select the VPN tunnel, *vpn.fortiad.local*, and click *Connect*. If the connection is successful, the tunnel will flash Connected and then minimize. When you open the *Remote Access* window, it now displays *VPN Connected* and the associated VPN tunnel details. **3.** On the FortiGate, go to *Dashboard > Network Monitor > VPN* to view the VPN tunnel monitor. The widget displays tunnel information, including the *Peer ID* containing the subject field of the user certificate.

<!-- page 3517 -->

**4.** Go to *Log & Report > System Events* and switch to *VPN Events* from the drop-down. Several tunnel related logs are recorded. **5.** The same logs can be viewed in the CLI:

```
# execute log filter category 1
# execute log filter field subtype vpn
# execute log display
…
1: date=2026-05-01 time=09:07:17 eventtime=1777651637248046212 tz="-0700" logid="0101037141"
type="event" subtype="vpn" level="notice" vd="root" logdesc="IPsec tunnel statistics"
msg="IPsec tunnel statistics" action="tunnel-stats" remip=198.51.100.2 locip=203.0.113.249
remport=50740 locport=4500 outintf="port3" srccountry="Reserved"
cookies="7db260751a851715/6ecbb03d925502b2" user="CN = Tom Smith, emailAddress =
tsmith@ztnademo.com" group="pki-users" useralt="CN = Tom Smith, emailAddress =
tsmith@ztnademo.com" eapuser="N/A" eapauthgroup="N/A" assignip=172.18.200.10
vpntunnel="dialup_cert_0" tunnelip=172.18.200.10 tunnelid=244014039 tunneltype="ipsec"
duration=31218 sentbyte=0 rcvdbyte=714964 nextstat=600
fctuid="9A016B5A6E914B42AD4168C066EB04CA" advpnsc=0
```

**6.** To view tunnel info, go to the command palette (CTRL+P) > CLI diagnostics and look for `ike gateway` list to see the detail tunnel information:

```
vd: root/0
name: dialup_cert_0
version: 2
interface: port3 5
addr: 203.0.113.249:4500 -> 198.51.100.2:50740
tun_id: 172.18.200.10/::10.0.0.6
remote_location: 0.0.0.0
network-id: 0
transport: UDP
created: 31508s ago
peer-id: CN = Tom Smith, emailAddress = tsmith@ztnademo.com
peer-id-auth: yes
FortiClient UID: 9A016B5A6E914B42AD4168C066EB04CA
assigned IPv4 address: 172.18.200.10/255.255.255.255
nat: me peer
pending-queue: 0
PPK: no
IKE SA: created 1/1
                     established 1/1
                                      time 400/400/400 ms
IPsec SA: created 1/1
                       established 1/1
                                        time 0/0/0 ms
  id/spi: 5 7db260751a851715/6ecbb03d925502b2
  direction: responder
  status: established 31508-31507s ago = 400ms
  proposal: aes256-sha256
  child: no
  SK_ei: 04ef0646caca17d4-97649b02b2af7afc-63ab28adde368e9a-ba7b4104f4af99a1
  SK_er: 88b93d53c4171875-c8b4a34ec08766c4-0864cac0c9f19d62-c01e15d4228fd5a6
  SK_ai: a8e30642d7887e0f-772a8f8d0895b185-9921013fcdbe3c4d-26a5f794bd4d7258
  SK_ar: d92ac300d86c8cdc-6bb9ec2b86c1412e-46ccb2c49458461a-da618ac5e2b5deca
  PPK: no
  message-id sent/recv: 0/2
  QKD: no
  PQC-KEM (IKE): no
  PQC-KEM (all IPsec): no
  lifetime/rekey: 86400/54622
  DPD sent/recv: 00000000/00000000
  peer-id: CN = Tom Smith, emailAddress = tsmith@ztnademo.com
  peer-group: pki-users
```

<!-- page 3518 -->
**7.** If any issues arise during the connection, run the following debug commands to troubleshoot the issue:

```
# diagnose debug application ike -1
# diagnose debug application fnbamd -1
# diagnose debug enable
```

Successful connection should look similar to this:

```
ike V=root:0: udp comes 198.51.100.2:55434->203.0.113.249:4500,ifindex=5,vrf=0,len=466....
ike V=root:0: IKEv2 exchange=SA_INIT id=312cb44890199231/0000000000000000 len=462
ike 0: in …
 chosen, matched gateway dialup_cert
ike V=root:0:dialup_cert:dialup_cert: created connection: 0x55dd379857f0 5 203.0.113.249-
>198.51.100.2:55434.
ike V=root:0:dialup_cert:7: processing notify type NAT_DETECTION_SOURCE_IP
ike V=root:0:dialup_cert:7: processing NAT-D payload
ike V=root:0:dialup_cert:7: NAT detected: PEER
ike V=root:0:dialup_cert:7: process NAT-D
ike V=root:0:dialup_cert:7: processing notify type NAT_DETECTION_DESTINATION_IP
ike V=root:0:dialup_cert:7: processing NAT-D payload
ike V=root:0:dialup_cert:7: NAT detected: ME PEER
ike V=root:0:dialup_cert:7: process NAT-D
ike V=root:0:dialup_cert:7: processing notify type SIGNATURE_HASH_ALGORITHMS
ike V=root:0:dialup_cert:7: FEC vendor ID received FEC but IP not set
ike 0:dialup_cert:7: FCT EAP 2FA extension vendor ID received
ike V=root:0:dialup_cert:7: responder preparing SA_INIT msg
ike V=root:0:dialup_cert:7: create NAT-D hash local 203.0.113.249/4500 remote
198.51.100.2/55434
ike V=root:0:dialup_cert:7: sending CERTREQ payload (len=21)
ike V=root:0:dialup_cert:7: certreq[0]: '000E16E711D247159D734740B429AEC35543F80E'
ike 0:dialup_cert:7: out
…
ike V=root:0:dialup_cert:7: sent IKE msg (SA_INIT_RESPONSE): 203.0.113.249:4500-
>198.51.100.2:55434, len=301, vrf=0, id=312cb44890199231/816a1bc34346d2e3, oif=5
…
ike V=root:0: udp comes 198.51.100.2:55434->203.0.113.249:4500,ifindex=5,vrf=0,len=2468....
ike V=root:0: IKEv2 exchange=AUTH id=312cb44890199231/816a1bc34346d2e3:00000001 len=2464
ike 0: in
…
ike V=root:0:dialup_cert:7: responder received AUTH msg
ike V=root:0:dialup_cert:7: processing notify type INITIAL_CONTACT
ike V=root:0:dialup_cert:7: received peer identifier DER_ASN1_DN 'CN = Tom Smith, emailAddress
= tsmith@ztnademo.com'
ike V=root:0:dialup_cert:7: eap-peer=no
ike V=root:0:dialup_cert:7: match gw peer ID by FNBAM
ike V=root:0:dialup_cert:7: Validating X.509 certificate
ike V=root:0:dialup_cert:7: peer cert, subject='Tom Smith', issuer='fortiad-WIN-EMS-CA'
ike V=root:0:dialup_cert:7: peer ID verified
ike V=root:0:dialup_cert:7: building fnbam peer candidate list
ike V=root:0:dialup_cert:7: FNBAM_GROUP_NAME candidate 'pki-users'
ike V=root:0:dialup_cert:7: certificate validation pending
…
[554] fnbamd_cert_verify-Following cert chain depth 0
[628] fnbamd_cert_verify-Issuer found: CA_Cert_1 (SSL_DPI opt 1)
[554] fnbamd_cert_verify-Following cert chain depth 1
[1057] __cert_verify-peer_info.no_ocsp_query:0 cert->status:640.
[769] fnbamd_cert_check_group_list-checking group with name 'pki-users'
[581] __check_add_peer-check 'tsmith'
[440] peer_san_subject_check-SAN: host_good 1; email_good 1; ip_good 1
[454] peer_subject_cn_check-Cert subject 'CN = Tom Smith, emailAddress = tsmith@ztnademo.com'
[349] __RDN_match-Checking 'CN' val 'Tom Smith' -- match.
[378] __cert_subject_RDN_compare-Total matched RDNs in cert: 1
[479] peer_subject_cn_check-Subject is good.
[589] __check_add_peer-'tsmith' check ret:good
[704] __peer_user_clear_unmatched-Clear all user(s) other than 'tsmith'
[724] __peer_user_clear_unmatched-
[202] __get_default_ocsp_ctx-def_ocsp_ctx=(nil), no_ocsp_query=0, ocsp_enabled=0
[841] fnbamd_cert_check_group_list-Peer users
[848] fnbamd_cert_check_group_list-
                                       'tsmith' ('N/A','N/A','N/A')
[1069] __cert_verify_do_next-req_id=9711170703366
[109] __cert_chg_st- 'Validation' -> 'Done'
[1163] __cert_done-req_id=9711170703366
[1742] fnbamd_auth_session_done-Session done, id=9711170703366
[1209] __fnbamd_cert_auth_run-Exit, req_id=9711170703366
[1786] create_auth_cert_session-fnbamd_cert_auth_init returns 0, id=9711170703366
[1698] auth_cert_success-id=9711170703366
[1321] fnbamd_cert_auth_copy_cert_status-req_id=9711170703366
[1330] fnbamd_cert_auth_copy_cert_status-Matched peer user 'tsmith'
[969] fnbamd_cert_check_matched_groups-checking group with name 'pki-users', peer_ctx->peer_
user->setting.name:tsmith
[1033] fnbamd_cert_check_matched_groups-matched
[1362] fnbamd_cert_auth_copy_cert_status-Leaf cert status is unchecked.
[1459] fnbamd_cert_auth_copy_cert_status-Cert st 2c0, req_id=9711170703366
[357] fnbamd_comm_send_result-Sending result 0 (nid 672) for req 9711170703366, len=2787
[2048] handle_child_rsp-Auth rsp 9711170703366, session not created, line 85
ike V=root:0:dialup_cert:7: fnbam reply 'pki-users'
ike V=root:0:dialup_cert:7: fnbam matched peergrp 'pki-users'
ike V=root:0:dialup_cert:7: certificate validation succeeded
ike V=root:0:dialup_cert:7: signature verification succeeded
ike V=root:0:dialup_cert:7: auth verify done
ike V=root:0:dialup_cert:7: responder AUTH continuation
ike V=root:0:dialup_cert:7: authentication succeeded
ike V=root:0:dialup_cert:7: processing notify type FORTICLIENT_CONNECT
ike V=root:0:dialup_cert:7: received FCT data len = 288, data = 'VER=1
FCTVER=7.4.4.1887
UID=9A016B5A6E914B42AD4168C066EB04CA
IP=172.16.7.3
MAC=02-09-0f-00-03-03;02-09-0f-00-04-03;
HOST=WIN10-01
USER=tsmith
OSVER=Microsoft Windows 8.0 Professional Edition, 64-bit (build 9200)
REG_STATUS=0
EMSSN=FCTEMS8825007166
EMSID=00000000000000000000000000000000
'
…
ike V=root:0:dialup_cert:7:dialup_cert:11: phase2 matched by intersection
ike V=root:0:dialup_cert:7:dialup_cert:11: using mode-cfg override 0:172.18.200.10-
172.18.200.10:0
…
ike V=root:0:dialup_cert:7: responder preparing AUTH msg
ike V=root:0:dialup_cert: adding new dynamic tunnel for 198.51.100.2:55434
ike V=root:0:dialup_cert_0: tunnel created tun_id 172.18.200.10/::10.0.0.7 remote_location
0.0.0.0
…
ike V=root:0:dialup_cert_0:7: established IKE SA 312cb44890199231/816a1bc34346d2e3
…
ike V=root:0:dialup_cert_0:7:dialup_cert:11: add dynamic IPsec SA selectors 682
ike V=root:0:dialup_cert_0:7:dialup_cert:11: added dynamic IPsec SA proxyids new 1 682
ike V=root:0:dialup_cert:11: add route 172.18.200.10/255.255.255.255 gw 172.18.200.10 oif
dialup_cert(13) metric 15 priority 1
ike V=root:0:dialup_cert_0:7:dialup_cert:11: tunnel 1 of VDOM limit 0/0
ike V=root:0:dialup_cert_0:7:dialup_cert:11: add IPsec SA: SPIs=4bac9b08/f4f33fa6
…
ike V=root:0:dialup_cert_0:7:dialup_cert:11: added IPsec SA: SPIs=4bac9b08/f4f33fa6
ike V=root:0:dialup_cert_0:7:dialup_cert:11: sending SNMP tunnel UP trap
ike V=root:0:dialup_cert_0: tunnel up event assigned address 172.18.200.10
ike V=root:0:dialup_cert_0: sent tunnel-up message to EMS: (fct-
uid=9A016B5A6E914B42AD4168C066EB04CA, intf=dialup_cert_0, addr=172.18.200.10, vdom=root)
```

<!-- page 3520 -->
Alternatively, if LDAP peer user is used, the user authentication will look slightly different:

```
ike V=root:0:dialup_cert:8: Validating X.509 certificate
ike V=root:0:dialup_cert:8: peer cert, subject='Tom Smith', issuer='fortiad-WIN-EMS-CA'
ike V=root:0:dialup_cert:8: peer ID verified
ike V=root:0:dialup_cert:8: building fnbam peer candidate list
ike V=root:0:dialup_cert:8: FNBAM_GROUP_NAME candidate 'pki-ldap'
ike V=root:0:dialup_cert:8: certificate validation pending
…
[554] fnbamd_cert_verify-Following cert chain depth 0
[628] fnbamd_cert_verify-Issuer found: CA_Cert_1 (SSL_DPI opt 1)
[554] fnbamd_cert_verify-Following cert chain depth 1
[1057] __cert_verify-peer_info.no_ocsp_query:0 cert->status:640.
[769] fnbamd_cert_check_group_list-checking group with name 'pki-ldap'
[581] __check_add_peer-check 'ldap-peer'
[440] peer_san_subject_check-SAN: host_good 1; email_good 1; ip_good 1
[454] peer_subject_cn_check-Cert subject 'CN = Tom Smith, emailAddress = tsmith@ztnademo.com'
[84] fnbamd_peer_ldap_push-Check LDAP setting of peer user 'ldap-peer'
[351] fnbamd_ldap_get-vfid=0, name='LDAP-fortiad'
[589] __check_add_peer-'ldap-peer' check ret:pending
[802] fnbamd_cert_check_group_list-LDAP servers
[808] fnbamd_cert_check_group_list-
                                       'LDAP-fortiad', (Principle-Name), ref=2
[202] __get_default_ocsp_ctx-def_ocsp_ctx=(nil), no_ocsp_query=0, ocsp_enabled=0
[841] fnbamd_cert_check_group_list-Peer users
[848] fnbamd_cert_check_group_list-
                                       'ldap-peer' ('LDAP-fortiad','N/A','N/A')
..
[771] __get_san_value-Obtained GEN_OTHERNAME 'tsmith@fortiad.info'
[472] __cert_ldap_query-cert_field_val: 'tsmith@fortiad.info'
[1899] fnbamd_ldap_auth_ctx_init-User: tsmith@fortiad.info, password query: 0, group list
query: 0, group only: 0, UPN query: 1, user domain query: 0
…
[1482] __ldap_tcps_connect-tcps_connect(10.88.0.1) is established. Current state: Connecting.
[1161] __ldap_auth_ctx_reset-
[1004] __ldap_next_state-State: Connecting -> Admin Binding
…
[1004] __ldap_next_state-State: Admin Binding -> DN Search
[1443] __ldap_rxtx-Start ldap conn timer.
[1341] __ldap_rxtx-fd 14, state 4(DN Search)
[1342] __ldap_rxtx-Stop ldap conn timer.
[1349] __ldap_rxtx-
[902] fnbamd_ldap_build_dn_search_req-base:'dc=fortiad,dc=info' filter:(&
(userPrincipalName=tsmith@fortiad.info)(!(UserAccountControl:1.2.840.113556.1.4.803:=2)))
[1273] fnbamd_ldap_send-sending 146 bytes to 10.88.0.1
…
[1500] fnbamd_ldap_recv-Response len: 16, svr: 10.88.0.1
[1176] fnbamd_ldap_parse_response-Got one MESSAGE. ID:2, type:search-result
[1211] fnbamd_ldap_parse_response-ret=0
[806] __ldap_membership_next-Auth accepted
[1161] __ldap_auth_ctx_reset-
[1004] __ldap_next_state-State: DN Search -> Done
[403] __cert_ldap_query_cb-LDAP ret=0, server='LDAP-fortiad', req_id=9711170703367
[414] __cert_ldap_query_cb-Matched peer 'ldap-peer'
…
[1330] fnbamd_cert_auth_copy_cert_status-Matched peer user 'ldap-peer'
[969] fnbamd_cert_check_matched_groups-checking group with name 'pki-ldap', peer_ctx->peer_
user->setting.name:ldap-peer
[1033] fnbamd_cert_check_matched_groups-matched
…
ike V=root:0:dialup_cert:8: fnbam reply 'pki-ldap'
ike V=root:0:dialup_cert:8: fnbam matched peergrp 'pki-ldap'
ike V=root:0:dialup_cert:8: certificate validation succeeded
ike V=root:0:dialup_cert:8: signature verification succeeded
ike V=root:0:dialup_cert:8: auth verify done
ike V=root:0:dialup_cert:8: responder AUTH continuation
ike V=root:0:dialup_cert:8: authentication succeeded
```

<!-- page 3522 -->
## Dialup VPN with certificate and LDAP authentication

The previous example demonstrated how to use a client certificate as the primary authentication method for connecting to an IKEv2 remote access VPN. This example extends on that by utilizing EAP to authentication the client using username and password against the same Active Directory.

The topology and configurations remain largely the same. We will use the Principal name with LDAP integration verification method for the user certificate.

```
config user peer
    edit "ldap-peer"
        set ca "CA_Cert_1"
        set mfa-mode subject-identity
        set mfa-server "LDAP-fortiad"
    next
end
```

This example extends on the previous configurations with the addition of an LDAP user group for the user Tom Smith, that belongs to the MIS group on Active Directory.

Additionally, since the FortiClient endpoint must use EAP-TTLS for user authentication, it is important to configure the endpoint VPN settings on FortiClient EMS. The Remote Access endpoint profile settings will be pushed out to all connected FortiClient endpoints.

**To configure an LDAP user group and assign it to the VPN:**

**1.** On the FortiGate, go to *User & Authentication > User Groups* and click *Create new*. **2.** Set the name to *ldap-mis*. **3.** Under *Remote Groups*, click *+Add*. **4.** For the *Remote Server*, select *LDAP-fortiad*. **5.** When the groups are displayed, find the MIS group, right-click and select *Add Selected*.

<!-- page 3523 -->

**6.** Click *OK*. **7.** Click *OK* to save the new user group.

**To assign the LDAP user group to the VPN tunnel:**

**1.** Go to *VPN > VPN Tunnels*. **2.** Edit the *dialup_cert tunnel*. **3.** In the *Authentication* section, configure the following: **a.** Enable *EAP* and select *EAP Identity request*. **b.** Set *User group* to *Specify*. **c.** Select the *ldap-mis* user group

<!-- page 3524 -->

**4.** Click *OK* to save the VPN changes.

**To configure a remote access endpoint profile on EMS:**

**1.** On FortiClient EMS, go to *Endpoint Profiles > Remote Access*. **2.** Edit the *Default* profile. **3.** Enable *IPsec VPN*. **a.** Enable *User Windows Store Certificates*. **b.** Enable *Current User Windows Store Certificates*. **4.** Under *VPN Tunnels*, click *Add Tunnel*. **5.** Select *Manual* and click *Next*. **6.** In *Basic settings*, configure the following:

| **Field** | **Value** |
|---|---|
| Name | ldap_cert_vpn |
| Remote Gateway | vpn.fortiad.local |
| Authentication Method | System Store Certificate |
| Prompt for Username | Enable |

**7.** Switch to *VPN Settings* and confirm that the *IKE version* is *Version 2* and *Mode config* is selected. **8.** Switch to *Phase 1* and edit the following:

<!-- page 3525 -->

| **Field** | **Value** |
|---|---|
| IKE Proposal | AES128-SHA256 AES256-SHA256 |
| DH Groups | 20 |
| EAP Authentication Method | EAP-TTLS |

**9.** Switch to *Phase 2* and update the *IKE Proposal* to *AES128-SHA256* and *AES256-SHA256*. **10.** Click *Save* to save the tunnel settings **11.** Click *Save* to save the profile settings **12.** Under *Endpoint Policy & Components*, ensure that the enabled profile has the Default VPN profile selected. The *Remote Access* profile and VPN tunnel configurations will be pushed to the FortiClient.

### Verification

This example is based on using the Windows version of FortiClient 7.4.4. Using other versions of FortiClient may differ slightly.

**To connect to the VPN:**

**1.** Open FortiClient on your endpoint and navigate to the *Remote Access* tab. **2.** Find the new *ldap_cert_vpn* tunnel and click *View*. **3.** Scroll through the VPN configurations to confirm the details.

<!-- page 3526 -->

**4.** Click *Close*. **5.** Click *Connect* to start the VPN connection **6.** You will first be prompted to select your client certificate

<!-- page 3527 -->

**7.** Once selected, you will be prompted for the username and password

**8.** After both of these pass, your VPN will be connected. **9.** From the command prompt, try to ping a server in the internal network.

<!-- page 3528 -->

**To verify from the FortiGate:**

**1.** On the FortiGate, go to Dashboard > Network Monitor > VPN to view the VPN tunnel monitor. The widget displays tunnel information and displays username from EAP authentication

**2.** Go to *Log & Report > System Events* and switch to *VPN Events* from the drop-down. Several tunnel related logs are recorded. The same logs can be viewed in the CLI:

```
# execute log filter category 1
# execute log filter field subtype vpn
# execute log display
1: date=2026-05-01 time=11:37:17 eventtime=1777660637248678009 tz="-0700" logid="0101037141"
type="event" subtype="vpn" level="notice" vd="root" logdesc="IPsec tunnel statistics"
msg="IPsec tunnel statistics" action="tunnel-stats" remip=198.51.100.2 locip=203.0.113.249
remport=62915 locport=4500 outintf="port3" srccountry="Reserved"
cookies="3019f6aa301bd504/49d22338a0eaf8a3" user="CN = Tom Smith, emailAddress =
tsmith@ztnademo.com" group="pki-ldap" useralt="CN = Tom Smith, emailAddress =
tsmith@ztnademo.com" eapuser="tsmith" eapauthgroup="ldap-mis" assignip=172.18.200.10
vpntunnel="dialup_cert_0" tunnelip=172.18.200.10 tunnelid=244014029 tunneltype="ipsec"
duration=335 sentbyte=240 rcvdbyte=25554 nextstat=600
fctuid="9A016B5A6E914B42AD4168C066EB04CA" advpnsc=0
```

<!-- page 3529 -->
**3.** To view tunnel info, go to the command palette (CTRL+P) > CLI diagnostics and look for `ike gateway` list to see the detail tunnel information:

```
vd: root/0
name: dialup_cert_0
version: 2
interface: port3 5
addr: 203.0.113.249:4500 -> 198.51.100.2:62915
tun_id: 172.18.200.10/::10.0.0.11
remote_location: 0.0.0.0
network-id: 0
transport: UDP
created: 538s ago
eap-user: tsmith
2FA: no
peer-id: CN = Tom Smith, emailAddress = tsmith@ztnademo.com
peer-id-auth: yes
FortiClient UID: 9A016B5A6E914B42AD4168C066EB04CA
assigned IPv4 address: 172.18.200.10/255.255.255.255
nat: me peer
pending-queue: 0
PPK: no
IKE SA: created 1/1
                     established 1/1
                                      time 18140/18140/18140 ms
IPsec SA: created 1/1
                       established 1/1
                                        time 0/0/0 ms
  id/spi: 18 3019f6aa301bd504/49d22338a0eaf8a3
  direction: responder
  status: established 538-520s ago = 18140ms
  proposal: aes128-sha256
  child: no
  SK_ei: a17ecf0653ffdf34-1ec96e42ce289564
  SK_er: 28cdf2ba3fbf52e6-f447d097ba692e32
  SK_ai: 7319afe842921189-3cd73c44959294dc-f8c25592be553265-3bd47fafc816652e
  SK_ar: 0cb5eaee634df9d9-f7dce1763e9dbb3c-0bbcea6e5c1ef0b0-4bf63141d9af4124
  PPK: no
  message-id sent/recv: 0/62
  QKD: no
  PQC-KEM (IKE): no
  PQC-KEM (all IPsec): no
  lifetime/rekey: 86400/85609
  DPD sent/recv: 00000000/00000000
  peer-id: CN = Tom Smith, emailAddress = tsmith@ztnademo.com
  peer-group: pki-ldap
```

<!-- page 3530 -->
**4.** If any issues arise during the connection, run the following debug commands to troubleshoot the issue:

```
# diagnose debug application ike -1
# diagnose debug application fnbamd -1
# diagnose debug enable
```

**5.** Successful connection will have similar FNBAM debugs as these:

```
[554] fnbamd_cert_verify-Following cert chain depth 0
[628] fnbamd_cert_verify-Issuer found: CA_Cert_1 (SSL_DPI opt 1)
[554] fnbamd_cert_verify-Following cert chain depth 1
[1057] __cert_verify-peer_info.no_ocsp_query:0 cert->status:640.
[769] fnbamd_cert_check_group_list-checking group with name 'pki-ldap'
[581] __check_add_peer-check 'ldap-peer'
[440] peer_san_subject_check-SAN: host_good 1; email_good 1; ip_good 1
[454] peer_subject_cn_check-Cert subject 'CN = Tom Smith, emailAddress = tsmith@ztnademo.com'
[84] fnbamd_peer_ldap_push-Check LDAP setting of peer user 'ldap-peer'
[351] fnbamd_ldap_get-vfid=0, name='LDAP-fortiad'
[589] __check_add_peer-'ldap-peer' check ret:pending
[802] fnbamd_cert_check_group_list-LDAP servers
[808] fnbamd_cert_check_group_list-
                                       'LDAP-fortiad', (Principle-Name), ref=2
[202] __get_default_ocsp_ctx-def_ocsp_ctx=(nil), no_ocsp_query=0, ocsp_enabled=0
[841] fnbamd_cert_check_group_list-Peer users
[848] fnbamd_cert_check_group_list-
                                       'ldap-peer' ('LDAP-fortiad','N/A','N/A')
[1069] __cert_verify_do_next-req_id=9711170703385
[109] __cert_chg_st- 'Validation' -> 'Status-Query'
[793] __cert_status_query-req_id=9711170703385
[446] __cert_ldap_query-req_id=9711170703385
[457] __cert_ldap_query-LDAP query, idx 0
[771] __get_san_value-Obtained GEN_OTHERNAME 'tsmith@fortiad.info'
[472] __cert_ldap_query-cert_field_val: 'tsmith@fortiad.info'
[1899] fnbamd_ldap_auth_ctx_init-User: tsmith@fortiad.info, password query: 0, group list
query: 0, group only: 0, UPN query: 1, user
 domain query: 0
…
[1482] __ldap_tcps_connect-tcps_connect(10.88.0.1) is established. Current state: Connecting.
[1161] __ldap_auth_ctx_reset-
[1004] __ldap_next_state-State: Connecting -> Admin Binding
[1496] __ldap_tcps_connect-Start ldap conn timer.
[1341] __ldap_rxtx-fd 14, state 2(Admin Binding)
[1342] __ldap_rxtx-Stop ldap conn timer.
[1349] __ldap_rxtx-
[472] __ldap_build_bind_req-Binding to 'fortiad\Administrator'
…
[1004] __ldap_next_state-State: Admin Binding -> DN Search
[1443] __ldap_rxtx-Start ldap conn timer.
[1341] __ldap_rxtx-fd 14, state 4(DN Search)
[1342] __ldap_rxtx-Stop ldap conn timer.
[1349] __ldap_rxtx-
[902] fnbamd_ldap_build_dn_search_req-base:'dc=fortiad,dc=info' filter:(&
(userPrincipalName=tsmith@fortiad.info)(!(UserAccountControl
:1.2.840.113556.1.4.803:=2)))
…
[806] __ldap_membership_next-Auth accepted
[1161] __ldap_auth_ctx_reset-
[1004] __ldap_next_state-State: DN Search -> Done
[403] __cert_ldap_query_cb-LDAP ret=0, server='LDAP-fortiad', req_id=9711170703385
[414] __cert_ldap_query_cb-Matched peer 'ldap-peer'
…
[1330] fnbamd_cert_auth_copy_cert_status-Matched peer user 'ldap-peer'
[969] fnbamd_cert_check_matched_groups-checking group with name 'pki-ldap', peer_ctx->peer_
user->setting.name:ldap-peer
[1033] fnbamd_cert_check_matched_groups-matched
…
[2500] handle_req-Rcvd auth req 9711170703386 for tsmith in ldap-mis opt=00000000 prot=7 svc=9
[399] __compose_group_list_from_req-Group 'ldap-mis', type 1
[574] create_auth_session-Session created for req id 9711170703386
[317] radius_start-eap_local=1
[892] fnbamd_cfg_get_radius_list-
[457] fnbamd_rad_get-vfid=0, name='EAP_PROXY'
…
[2500] handle_req-Rcvd auth req 9552247767045 for tsmith in
                                                            opt=00000000 prot=0 svc=9
[399] __compose_group_list_from_req-Group 'ldap-mis', type 1
[763] fnbamd_saml_auth_cache_lookup-Authenticating 'tsmith'.
[574] create_auth_session-Session created for req id 9552247767045
[419] auth_local-started for tsmith
…
[1482] __ldap_tcps_connect-tcps_connect(10.88.0.1) is established. Current state: Connecting.
[1161] __ldap_auth_ctx_reset-
[1004] __ldap_next_state-State: Connecting -> Admin Binding
…
[472] __ldap_build_bind_req-Binding to 'fortiad\Administrator'
…
[1004] __ldap_next_state-State: Admin Binding -> DN Search
…
[1004] __ldap_next_state-State: DN Search -> User Binding
[1443] __ldap_rxtx-Start ldap conn timer.
[1341] __ldap_rxtx-fd 16, state 3(User Binding)
[1342] __ldap_rxtx-Stop ldap conn timer.
[1349] __ldap_rxtx-
[708] fnbamd_ldap_build_userbind_req-Trying DN 'CN=Tom Smith,CN=Users,DC=fortiad,DC=info'
[472] __ldap_build_bind_req-Binding to 'CN=Tom Smith,CN=Users,DC=fortiad,DC=info'
…
[1004] __ldap_next_state-State: User Binding -> Attr Query
[1443] __ldap_rxtx-Start ldap conn timer.
[1341] __ldap_rxtx-fd 16, state 5(Attr Query)
[1342] __ldap_rxtx-Stop ldap conn timer.
[1349] __ldap_rxtx-
[763] fnbamd_ldap_build_attr_search_req-Adding attr 'memberOf'
[780] fnbamd_ldap_build_attr_search_req-base:'CN=Tom Smith,CN=Users,DC=fortiad,DC=info'
filter:cn=*
…
[745] __retrieve_group_values- attr='memberOf', found 4 values
[754] __retrieve_group_values-val[0]='CN=MIS,CN=Users,DC=fortiad,DC=info'
[754] __retrieve_group_values-val[1]='CN=Domain Users,CN=Users,DC=fortiad,DC=info'
[754] __retrieve_group_values-val[2]='CN=Remote Desktop Users,CN=Builtin,DC=fortiad,DC=info'
[754] __retrieve_group_values-val[3]='CN=Administrators,CN=Builtin,DC=fortiad,DC=info'
…
[1004] __ldap_next_state-State: Primary Group Query -> Done
[1997] ldap_copy_grp_list-copied CN=MIS,CN=Users,DC=fortiad,DC=info
[1997] ldap_copy_grp_list-copied CN=Domain Users,CN=Users,DC=fortiad,DC=info
[1997] ldap_copy_grp_list-copied CN=Remote Desktop Users,CN=Builtin,DC=fortiad,DC=info
[1997] ldap_copy_grp_list-copied CN=Administrators,CN=Builtin,DC=fortiad,DC=info
[1997] ldap_copy_grp_list-copied CN=Remote-Allowed,CN=Users,DC=fortiad,DC=info
[781] fnbam_user_auth_group_match-req id: 9552247767045, server: LDAP-fortiad, local auth: 0,
dn match: 1
[672] __group_match-Use 'tsmith' for user group matching.
[710] __group_match-Check if LDAP-fortiad is a group member
[716] __group_match-Group 'ldap-mis' passed group matching
[719] __group_match-Add matched group 'ldap-mis'(10)
[269] find_matched_usr_grps-Passed group matching
[3442] fnbamd_ldap_result-Result for ldap svr LDAP-fortiad is SUCCESS
…
[672] __group_match-Use 'tsmith' for user group matching.
[710] __group_match-Check if LDAP-fortiad is a group member
[716] __group_match-Group 'ldap-mis' passed group matching
[719] __group_match-Add matched group 'ldap-mis'(10)
[269] find_matched_usr_grps-Passed group matching
[1012] update_auth_token_session-config does not require 2fa
[357] fnbamd_comm_send_result-Sending result 0 (nid 0) for req 9711170703386, len=3012
```

<!-- page 3532 -->
## SAML-based authentication for FortiClient remote access VPNs

SAML-based authentication for FortiClient remote access VPNs can be configured using FortiClient 7.2.4 and later. Support is only available using IKEv2. Two factor authentication using FortiToken push is also supported.

The FortiGate authd daemon can support SAML authentication by listening for authentication messages from the FortiClient on the TCP port number configured in the `auth-ike-saml-port` setting (0 - 65535, default = 1001). This setting can be configured in the CLI:

```
config system global
    set auth-ike-saml-port <integer>
end
```

This allows the FortiGate to act as a SAML service provider (SP) for IKEv2 FortiClient remote access IPsec VPN clients by forwarding the FortiClient’s SAML request to the configured SAML identity provider (IdP) for user authentication.

In 7.6.1 and later, FortiGate can also listen for SAML authentication messages on the port defined in `ike-tcp-port`. This is helpful in the scenario where administrators have configured IPsec VPN over TCP and they are constrained by the port(s) allowed by their ISP provider. Usually in these cases, VPN can only be established on port 443. As such, the single port defined in `ike-tcp-port` will be used by the iked process to listen for VPN

<!-- page 3533 -->

traffic as well as authentication messages. If the packet does not contain the IKE TCP special message, it will pass the traffic to the authd daemon.

In this scenario, it is recommended to use different ports for `ike-tcp-port` and `auth-ike-saml-port` to prevent the authd daemon from accidentally processing IKE TCP packets and dropping them.

```
config system setting
    set ike-tcp-port <port listened by iked>
end
config system global
    set auth-ike-saml-port <unique port>
end
```

Using TCP as transport requires FortiClient 7.4.1 or later. See IPsec VPN over TCP.

For more information and an example on using a single port for VPN over TCP and SAML authentication, see the community article Using the same TCP port for IPsec SAML authentication and IKE TCP encapsulation in FortiOS v7.6.1.

The `ike-saml-server` setting enables a configured SAML server to listen on a FortiGate interface for SAML authentication requests from FortiClient remote access IPsec VPN clients. It must be configured on the interface that is directly receiving the SAML authentication requests from FortiClient. This setting can be configured in the CLI:

```
config system interface
    edit <name>
        set ike-saml-server <saml_server>
    next
end
```

<!-- page 3534 -->
The `ike-saml-server` setting must be configured on the interface that is the first point of contact for FortiClient traffic. For example, if FortiClient user SAML authentication traffic is always routed to the FortiGate on the WAN1 interface, then `ike-saml-server` must be configured for WAN1. If it is configured for WAN2, then the authentication traffic will not reach it on WAN1, even if the FortiGate allows traffic to flow from WAN1 to WAN2. In a hairpin, or U-turn, scenario, FortiClient users on an internal network connect to the IPsec VPN by targeting the FortiGate’s public WAN IP, so the SAML authentication traffic first enters the FortiGate on the internal interface, not the WAN interface. For example, if FortiClient users on a guest WiFi VLAN connect to the VPN using the FortiGate’s WAN IP, and the guest WiFi VLAN traffic arrives on the `guest-wlan` interface, then `ike-saml-server` must be configured for `guest-wlan`. If it is only configured for the WAN interface, the FortiClient SAML authentication request does not reach the SAML listener, and the connection fails during Phase 1 negotiation. Configuring `ike-saml-server` on the internal interface that is the first point of contact allows the FortiGate to natively process the SAML authentication request and the tunnel to establish successfully. A similar situation arises when the IPsec VPN dial-up is built on a loopback interface to limit incoming access and protect the authentication service. Although FortiClient targets the loopback interface IP, the SAML authentication traffic first enters the FortiGate on the physical ingress interface. For example, if the VPN tunnel is built on the `Loopback0` interface and FortiClient traffic arrives on the `WAN1` interface, then `ike-saml-server` must be configured for both `Loopback0` and `WAN1`. If it is only configured for `Loopback0`, the SAML authentication request does not reach the SAML listener on the ingress interface, and the authentication fails. Configuring `ike-saml-server` on both the loopback interface and the ingress interface that is the first point of contact allows the FortiGate to natively process the SAML authentication request and the tunnel to establish successfully.

FortiClient will validate the certificate presented to it by FortiGate during its initial SAML connection. This certificate can be configured on the FortiGate from the GUI under *User & Authentication > Authentication* *Settings > Certificate* under *User Authentication Options*. To import the certificate on the FortiGate, see Import a certificate on page 4446.

This certificate can also be configured in the CLI:

```
config user setting
     set auth-cert <certificate>
end
```

To prevent an invalid server certificate prompt on FortiClient, the certificate’s common name (CN) should match the IPsec VPN remote gateway’s FQDN. If the certificate is signed by a custom Certificate Authority or one that is not well-known, the Certificate Authority’s (CA) certificate should be imported in FortiClient endpoint’s Trusted Root Certificate Authority store. For details on installing a CA certificate on the endpoint, see Installing certificates on the client.

Dialup IPsec VPN with SAML using an external browser for authentication is supported starting from FortiOS 7.6.1, FortiClient (Windows) and (macOS) 7.2.5 and 7.4.1 and FortiClient (Linux) 7.4.3.

<!-- page 3535 -->

### SAML authentication flow with IPsec

The SAML Authentication flow when using IPsec where FortiGate is the Service Provider (SP), FortiAuthenticator, Entra ID, Okta, or another SAML IdP is the Identity Provider (IdP) and FortiClient is the web-browser:

**1.** When the FortiClient user clicks on Connect on FortiClient to connect to IPsec VPN Gateway (i.e. FortiGate), FortiClient first initiates a connection to FortiGate on the `auth-ike-saml-port` configured on FortiGate. **2.** The FortiGate sends a SAML Authentication Requests inside a redirect to FortiClient. The redirect consists of URLs to reach the IdP. **3.** FortiClient uses these redirects to send SAML Authentication Request to the IdP after which the login page on the IdP opens up. **4.** The user authenticates to the IdP using their SAML credentials configured on the IdP. **5.** The IdP sends a SAML Authentication Response that contains the user and group information in form of SAML Assertions to FortiClient. **6.** FortiClient sends a SAML Authentication Response to FortiGate. **7.** The FortiGate consumes the SAML Authentication Response and SAML Assertions after verifying the IdP using its IdP’s certificate and provides FortiClient with a temporary token ID. **8.** FortiClient initiates IPsec tunnel and presents the token ID for authentication. Upon successful verification of token ID, IPsec tunnel establishes.

### SAML configuration example with different IdPs

The following example shows configuring IPsec with SAML authentication using different IdPs on FortiGate and FortiClient. These examples are based on VPN over UDP.

The configuration steps on the FortiGate, different IdPs and FortiClient are as follows:

**1.** Configure IKE-SAML authentication port number on FortiGate. **2.** Configure IPsec VPN certificate on FortiGate. **3.** Configure SAML IdP and SAML SP. **4.** Configure IPsec IKEv2 on FortiGate. **5.** Configure firewall policies on FortiGate. **6.** Configure IPsec VPN profile on FortiClient. **7.** Verify the IPsec connection.

Only Configuring SAML IdP and SAML SP on page 3536 is unique to individual IdPs. All other steps listed above are the same on FortiGate and FortiClient when using different IdPs.

<!-- page 3536 -->

### Configuring IKE-SAML authentication port number on FortiGate

Configure a suitable TCP port number for SAML authentication (`auth-ike-saml-port`) used by FortiGate. This example uses port 9443 and the setting is configurable using the CLI.

```
config system global
    set auth-ike-saml-port 9443
end
```

If VPN over TCP is used, then the port defined in ike-tcp-port takes precedence:

```
config system setting
    set ike-tcp-port <port listened by iked>
end
```

Use the `ike-tcp-port` in your user.saml definitions. Do not assign the same port to `ike-tcp-port` and `auth-ike-saml-port` when VPN over TCP is used.

### Configuring IPsec VPN certificate

In this step, using either the GUI or the CLI, configure the IPsec VPN certificate that is presented to FortiClient upon its initial connection.

**To configure the IPsec VPN certificate in the GUI:**

**1.** Go to *User & Authentication > Authentication Settings*. **2.** Select the certificate from the *Certificate* dropdown menu. To import the certificate on FortiGate, see Import a certificate on page 4446.

**To configure the IPsec VPN certificate in the CLI:**

If the certificate *VPN_Certificate* has already been imported on the FortiGate, then use the following CLI commands:

```
config user setting
    set auth-cert "VPN_Certificate"
end
```

### Configuring SAML IdP and SAML SP

The SAML configuration on SP (FortiGate) will vary based on selected IdPs from the list below. Select the preferred combination of SP and IdP as per your requirement from the following list.

**1.** Configure FortiAuthenticator as SAML IdP and FortiGate as SAML SP **2.** Configure Microsoft Entra ID as SAML IdP and FortiGate as SAML SP

<!-- page 3537 -->

SAML IdPs other than FortiAuthenticator or Microsoft Entra ID can be used. Please refer to the documentation of the respective SAML IdP for details.

### Configuring IPsec IKEv2 on FortiGate

Configuring Remote access VPN on FortiGate enables FortiClient to connect to the IPsec VPN gateway configured on FortiGate. FortiClient 7.2.4 GA and above supports only IKEv2 for SAML authentication.

Different options can be selected between transport methods such as UDP, TCP, or Auto mode for IKE negotiation and encapsulation of ESP packets.

Traditionally, dial-up IPsec VPNs use UDP as the transport protocol for IKE negotiations and encrypted traffic. IPsec VPNs can now operate over TCP, providing greater flexibility and compatibility in restrictive network environments. Using TCP as transport is beneficial in scenarios where ISPs, firewalls, or proxy servers only allow inbound and outbound TCP traffic and block UDP traffic. You can also specify a custom TCP port for IPsec communication for both FortiGate and FortiClient. For details on configuring a custom TCP port on FortiClient, see IPsec VPN over TCP. For details on configuring a custom TCP port on FortiGate, see Dialup IPsec VPN using custom TCP port on page 3568.

Using TCP as transport requires IKEv2 and FortiClient 7.4.1 or later. See IPsec VPN over TCP.

The example discussed uses full-tunnel IPsec VPN. For split-tunnel configuration and other advanced configurations as per your requirement, see Remote access on page 3368.

**To configure IPsec VPN on FortiGate with FortiClient as the dialup client:**

**1.** Go to *VPN > VPN Tunnels*. **2.** Click *Create New > Custom IPsec Tunnel*. **3.** Configure the following options:

| **Field** | **Value** |
|---|---|
| **Name** | *FCT_SAML* |
| **Comments** | (Optional) |

> **Network**

| **IP Version** | *IPv4* |
|---|---|
| **Remote Gateway** | *Dialup User* |
| **Interface** | *port1* Select the IPsec tunnel gateway interface. |
| **Mode Config** | *Enable* Select *IPv4*. |
| **Assign client IP** | *Enable* Select *Address/Address Group* from the dropdown list. |
| **IPv4 client IP range** | *VPN_Client_IP_Range* |
| **Field** | **Value** |
|  | *VPN_Client_IP_Range* is configured from *10.212.134.1* to *10.212.134.200*. If it is not already created, select *Create > Address* from the dropdown menu to create a new address object. See IP range on page 2319 for more information. |
| **Subnet Mask** | *255.255.255.255* |
| **DNS** | *Specify* |
| **IPv4 DNS** | *8.8.8.8* |
| **IPv4 split tunnel** | *Disable* |
| **Transport** | *UDP* Optionally, if using FortiClient 7.4.1 or later for remote access: • Select *TCP encapsulation* to use TCP as transport. • Select *Auto* to use Auto mode. |

> **Authentication**

| **Method** | *Pre-shared key* |
|---|---|
| **Pre-shared key** | Enter the unique pre-shared key. Use the same key on FortiClient. |
| **IKE** | *version 2* |
| **EAP** | *Enable* Select *EAP identity request* |
| **Network overlay** | Enable when multiple dialup tunnels are configured. Specify a different network ID for each. |
| **User group** | *Inherit from policy* One or more user groups can be used; see Using single or multiple user groups for user authentication on page 3432. |

<!-- page 3538 -->

**4.** In the *Phase 2 selectors* table click *Create New*: **a.** Set *Name* to *FCT_SAML*. **b.** Click *OK*. **5.** Click *OK*. The newly created IPsec tunnel would be now visible under *VPN > IPsec Tunnels*.

For other advanced custom configurations as per your requirement, see Remote access on page 3368.

The SAML group configured, `<group-name>`, must be either configured inside the IPsec Phase 1 setting, `set authusrgrp <group-name>`, or in the firewall policy, `set groups <group-name>`, to allow the traffic to flow through the IPsec tunnel. If the SAML group is configured in both IPsec Phase 1 and firewall policy, the traffic stops to flow through the IPsec tunnel. In the example discussed, it is configured it in the firewall policy. See Using single or multiple user groups for user authentication on page 3432 for more information.

<!-- page 3539 -->

### Configuring firewall policies for IPsec tunnel

**To configure firewall policies for IPsec tunnel:**

**1.** Go to *Policy & Object > Firewall Policy*. **2.** Click *Create New*. **3.** Enter the following configuration:

| **Name** | *IPsec to DMZ* Enter the desired name. |
|---|---|
| **Incoming interface** | *FCT_SAML* Select the configured IPsec tunnel. |
| **Outgoing interface** | *DMZ* Select the interfaces that FortiClient needs access to when it connects to VPN. |
| **Source** | Under *Address*, select *VPN_Client_IP_Range*. Under *User*, select *SAML-FAC-Group* (or *SAML-ENTRA-ID-Group*). The group under *User* is the SAML user group configured in the earlier steps. |

> The group under *User* is the SAML user group configured in the earlier steps.

| **Destination** | *DMZ subnet* Click *Create* if it is not already created. See Subnet on page 2315 for more information. |
|---|---|
| **Service** | *ALL* |

**4.** Click *OK*. **5.** As IPsec tunnel configured as full-tunnel, create another policy to allow traffic from *IPsec to Internet*, to allow FortiClient to access Internet through IPsec tunnel.

For additional custom settings as per your requirement, see Firewall policy on page 2109.

### Configuring IPsec VPN profile on FortiClient

**To configure an IPsec VPN profile on FortiClient:**

**1.** In FortiClient, go to *Remote Access > Configure VPN* or *Add a new connection*. **2.** Set the following settings to configure an IPsec IKEv2 profile on FortiClient:

| **Field** | **Value** |
|---|---|
| **Connection Name** | *VPN-Tunnel* |
| **Remote Gateway** | *<VPN Gateway FQDN>* or *<VPN Gateway IP>* |
| **Field** | **Value** |
| **Authentication Method** | *Pre-shared key* with *Enable Single Sign On (SSO) for VPN Tunnel* enabled. |
| **Customize port** | *9443* |

> **Advanced Settings > VPN Settings**

| **IKE** | *Version 2* |
|---|---|
| **Options** | *Mode Config* |

> **Advanced Settings > Phase 1**

| **IKE Proposal** | Encryption: *AES 128*, Authentication: *SHA 256* Encryption: *AES 256*, Authentication: *SHA 256* |
|---|---|
| **DH Group** | *20*, *21* |

> **Advanced Settings > Phase 2**

| **IKE Proposal** | Encryption: *AES 128*, Authentication: *SHA 256* Encryption: *AES 256*, Authentication: *SHA 256* |
|---|---|
| **DH Group** | *20* |

<!-- page 3540 -->

**3.** Make sure that the Phase 1 and Phase 2 settings, including encryption algorithms, authentication methods, Diffie-Hellman (DH) groups, and other parameters, that are configured on FortiClient exactly match the corresponding Phase 1 and Phase 2 settings defined on the FortiGate IPsec tunnel. A mismatch in any of these parameters will cause the tunnel negotiation to fail. **4.** Click *Save*.

To explore additional custom options to configure IPsec VPN profile, see Configuring an IPsec VPN connection.

FortiClient EMS 7.4.4 and later support configuring the Network ID on the IPsec VPN Phase 1 settings in the GUI. For earlier versions, refer to the XML reference guide for IKE settings for details on configuring the `<networkid>` setting.

### Verifying IPsec connection

**To verify the IPsec connection in the GUI:**

**1.** On the client PC, open FortiClient and select the *Remote Access* tab. **2.** Select the VPN tunnel, *VPN-Tunnel*, and click *Connect*. **3.** If the connection is successful, a FortiClient pop-up will appear briefly indicating that the IKE negotiation succeeded. The *Remote Access* window now displays *VPN Connected* and the associated VPN tunnel details. **4.** In FortiOS, go to *Dashboard > Network Monitor > VPN*.

**To verify the IPsec connection in the CLI:**

The following debugs are from FortiGate when used with FortiAuthenticator as the IdP. The debugs should be similar for other IdPs depending on the SAML attributes supported and sent by the IdP.

<!-- page 3541 -->

**1.** Verify the IKE gateway list:

```
# diagnose vpn ike gateway list
vd: root/0
name: FCT_SAML_0
version: 2
interface: port1 3
addr: 10.100.66.99:4500 -> 208.91.115.30:64917
tun_id: 10.212.134.1/::10.0.0.18
remote_location: 0.0.0.0
network-id: 0
transport: UDP
created: 33s ago
eap-user: testuser
2FA: no
groups:
  SAML-FAC-Group 5
peer-id: 172.19.50.196
peer-id-auth: no
FortiClient UID: 19E1FA565259468FB46EDAA9D595176F
assigned IPv4 address: 10.212.134.1/255.255.255.255
nat: me peer
PPK: no
IKE SA: created 1/1
                     established 1/1
                                      time 1680/1680/1680 ms
IPsec SA: created 1/1
                       established 1/1
                                        time 40/40/40 ms
  id/spi: 1049 f883b783547b0c64/f45745cd8b228850
  direction: responder
  status: established 33-31s ago = 1680ms
  proposal: aes256-sha256
  child: no
  SK_ei: 09d0e99e4ee86518-82da5e46c7ef0425-0816ef283fed3ca6-3fa0eeb56ac863a5
  SK_er: 50e94be11ece32f8-aa13e54400e29531-684473a924ff04c5-8ebf45d854a59412
  SK_ai: 3d95eec2deb54cf1-a59a945f0156c214-fe9aa188a96dd70c-f2394e1f7bb647b0
  SK_ar: 0c0a478b800c7c9c-9dc56c05e9657200-7399b15d13ab8ad9-13984182abea936c
  PPK: no
  message-id sent/recv: 0/12
  QKD: no
  lifetime/rekey: 86400/86098
  DPD sent/recv: 00000000/00000000
  peer-id: 172.19.50.196
```

**2.** Verify the authd daemon debug output:

```
# diagnose debug application authd -1
...
[authd_http_on_method_post:5151]: src 10.1.100.253 flag 00008000
[authd_local_saml_auth:5602]: SAML login with UID '19E1FA565259468FB46EDAA9D595176F'.
[authd_http_prepare_javascript_redir:3852]: https://<VPN Gateway
FQDN>:9443/saml?0704048f9683e491
...
```

**3.** Verify the samld daemon debug output:

<!-- page 3542 -->

```
# diagnose debug application samld -1
...
</Session>
samld_send_common_reply [99]:
                                  Attr: 17, 31, magic=040c07809dafc13e
samld_send_common_reply [99]:
                                  Attr: 18, 29, 2024-03-19T21:42:21Z
samld_send_common_reply [95]:
                                  Attr: 10, 26, 'username' 'testuser'
samld_send_common_reply [95]:
                                  Attr: 10, 17, 'group' 'IT'
...
```

**4.** Verify the fnbamd daemon debug output:

```
# diagnose debug application fnbamd -1
...
[2426] handle_req-Rcvd auth cache message
[133] __saml_auth_cache_push-Auth cache created, user='19E1FA565259468FB46EDAA9D595176F',
SAML_server='saml-fac', vfid=0
[140] __saml_auth_cache_push-Hash bucket 227
[182] __saml_auth_cache_push-New auth cache entry is created,
user='19E1FA565259468FB46EDAA9D595176F', expires=1648598587, SAML_server='saml-fac', vfid=0
[1918] handle_req-Rcvd auth req 994781475 for 19E1FA565259468FB46EDAA9D595176F in ipsec
opt=00000000 prot=5
[466] __compose_group_list_from_req-Group 'saml-fac', type 1
[971] fnbamd_saml_auth_cache_lookup-Authneticating '19E1FA565259468FB46EDAA9D595176F'.
[1005] fnbamd_saml_auth_cache_lookup-Authentication passed.
```

**5.** Verify the IPsec daemon debug output:

```
# diagnose debug application ike -1
...
ike V=root:0:FCT_SAML: user 'testuser' authenticated group 'SAML-FAC-Group' 5
ike V=root:0:FCT_SAML:1180: responder preparing EAP pass through message
...
ike V=root:0:FCT_SAML_0:1180: mode-cfg assigned (1) IPv4 address 10.212.134.1
ike V=root:0:FCT_SAML_0:1180: mode-cfg assigned (2) IPv4 netmask 255.255.255.255
ike V=root:0:FCT_SAML_0:1180: mode-cfg send (13) 0:0.0.0.0/0.0.0.0:0
ike V=root:0:FCT_SAML_0:1180: mode-cfg send (3) IPv4 DNS(1) 8.8.8.8
...
ike V=root:0:FCT_SAML_0: sent tunnel-up message to EMS: (fct-
uid=19E1FA565259468FB46EDAA9D595176F, intf=FCT_SAML_0, addr=10.212.134.1, vdom=root)
ike V=root:0:FCT_SAML_0: user 'testuser' 10.212.134.1 groups 1
...
```

### Configuring FortiAuthenticator as SAML IdP and FortiGate as SAML SP

This topic discusses the configuration steps required on FortiAuthenticator to act as the Identity Provider (IdP) and FortiGate to act as Service Provider (SP) during SAML Authentication for IPsec connection, as a part of the overall configuration in SAML-based authentication for FortiClient remote access VPNs on page 3532.

<!-- page 3543 -->

In FortiOS 7.6.1 and later, if TCP is used as the transport protocol for IPsec connections, you can use the same TCP port for both IKEv2 IPsec tunnels and the SAML Service Provider (SP) configuration. This reduces open ports and helps simplify deployment, particularly in restrictive network environments. When the same port is used, the `ike-tcp-port` setting takes precedence, and the `auth-ike-saml-port` setting is irrelevant; FortiGate automatically handles both services over the shared port. Using TCP as transport requires FortiClient 7.4.1 or later. See IPsec VPN over TCP.

In the example discussed, the following assumptions and configuration steps are used:

**1.** FortiAuthenticator is configured with local user (*testuser*) inside a User group (*IT*). **2.** This user belongs to a unique realm (*samlrealm*). **3.** FortiAuthenticator also requires a server certificate (also called as IdP certificate) for itself signed by a well-known CA or trusted by FortiClient endpoint and FortiGate. **4.** The IdP certificate must be imported into FortiGate after which FortiAuthenticator can use the certificate to sign the SAML messages. **5.** FortiAuthenticator must then be configured as SAML IdP and FortiGate as SAML SP.

**To configure a local user on FortiAuthenticator:**

**1.** Go to *Authentication > User Management > Local Users* and select *Create New*. **2.** Enter the following details shown below and leave other settings as the defaults.

| **Username** | *testuser* |
|---|---|
| **Password creation** | *Specify a password* |
| **Password** | Enter a desired password |
| **Password confirmation** | Re-enter the password |

**3.** Click *Save*.

For more advanced and custom configuration options, see Local users.

<!-- page 3544 -->

**To configure a user group on FortiAuthenticator:**

**1.** Go to *Authentication > User Management > User Groups* and select *Create New*. **2.** To create a user group with a local user: **a.** In the *Name* field, enter the group name as *IT*. **b.** Set the *Type* as *Local*. **c.** Under *Users*, from the *Available Users* table, select *testuser* and move it to the *Chosen Users* table. **3.** Click *Save*.

For more advanced options, see User Groups.

**To configure a user realm on FortiAuthenticator:**

**1.** Go to *Authentication > User Management > Realms* and select *Create New*. **2.** Name the realm as *samlrealm*. **3.** In *User source*, from the dropdown, select *Local Users*. **4.** Click *Save*.

For more advanced options, see Realms.

**To import a server certificate on FortiAuthenticator:**

**1.** Go to *Certificate Management > End Entities > Local Services* and select *Import*. **2.** Depending on which file format your certificate is in, select the suitable *Type*. **3.** Select *Upload a file* to locate the certificate file on your computer. **4.** Click *Import*.

See End entities for more information on certificates on FortiAuthenticator.

**To configure general SAML IdP settings on FortiAuthenticator for SAML:**

**1.** Go to *Authentication > SAML IdP > General*, and select *Enable SAML Identity Provider portal*. **2.** Configure the following settings:

| **Device FQDN** | *<FortiAuthenticator FQDN>* To configure this setting, you must enter a *Device FQDN* in the *System* *Information* widget in the *Dashboard*. |
|---|---|
| **Server address** | *<FortiAuthenticator FQDN>* Enter the IP address or FQDN of the FortiAuthenticator device. This address must be accessible by the FortiClient endpoint. |
| **Username input format** | *username@realm* |
| **Use default realm when** **user-provided realm is** **different from all configured** **realms** | *Disabled* |
| **Realms** | *Realm*: *samlrealm* |
|  | (Optional) *Groups > Filter*: *IT* Use *Groups* and *Filter* to add specific user groups. These user groups may be local users configured on the FortiAuthenticator itself or remote users populated from different remote authentication servers. See User Groups and Remote users for more information. |
| **Legacy login sequence** | *Disabled* |
| **Default IdP certificate** | *<IdP certificate>* This certificate is used by IdP to sign SAML messages before sending it to IdP. To import this certificate on FortiAuthenticator see Importing a server certificate. This certificate also needs to be imported on the SP (FortiGate) to be used in the SAML configuration. See Remote certificate on page 4452. |

<!-- page 3545 -->

**3.** Select *Save* to apply any changes that you have made.

**To configure service provider SAML settings on FortiAuthenticator for SAML:**

**1.** Go to *SAML IdP > Service Providers*. **2.** Click *Create New*. **3.** Enter the following:

| **SP name** | *FortiGate* Use any suitable SP name. |
|---|---|
| **Server certificate** | *<IdP certificate>* This certificate is used by IdP to sign SAML messages before sending it to IdP. To import this certificate on FortiAuthenticator, see Importing a server certificate. This certificate also needs to be imported on the SP (FortiGate) to be used in the SAML configuration. See Remote certificate on page 4452. |

> **IdP Metadata**

| **Select an identifier to** **display IdP info** | Click *+* to create a new IdP prefix. In the *IdP identifier* field, enter the prefix as *fac* and click *OK*. Fields such as *IdP entity id*, *IdP single sign-on URL*, and *IdP single logout* *URL* will populate automatically with this prefix information. These URLs must be accessible by FortiClient endpoints. Copy and paste this URL information in a separate notepad file as it will be used to configure IdP information on SP (FortiGate) later. |
|---|---|

> **Authentication**

| **Authentication Method** | *Password-only* |
|---|---|
| **Assertion Attributes** | Click *+* to expand it. Configure two SAML assertion attributes (*username* and *group*) as follows: |

> **Assertion attribute**

<!-- page 3546 -->

| **SAML attribute** | *username* |
|---|---|
| **User attribute** | *FortiAuthenticator > Username* |

> **Assertion attribute**

| **SAML attribute** | *group* |
|---|---|
| **User attribute** | *FortiAuthenticator > Group* |

**4.** Click *Save*.

**To export SAML IdP server certificate and import it on FortiGate:**

**1.** On FortiAuthenticator, go to *Certificate Management > End Entities > Local Services*. **2.** Select the certificate, *<IdP certificate>*, by selecting the left checkbox for the certificate entry in the table and clicking *Export Certificate*. **3.** Go to the file location on your local computer and click *Save*. **4.** On FortiGate, go to *System > Certificates*, and from the *Create/Import* dropdown, select *Remote* *Certificate*. **5.** Select *Upload* to locate and upload the .cer remote certificate from your computer. **6.** Click *OK*. The new certificate is now visible in the *System > Certificates* page under *Remote Certificate*.

**To configure SAML server on FortiGate:**

**1.** Go to *User & Authentication > Single Sign-On*. **2.** Click *Create New*. **3.** Enter the *Name* as *saml-fac*. **4.** In the *Address* field, enter the FQDN/IP information in the following format: *<ipsec-vpn-gateway-fqdn/ip-address>:<saml-ike-authentication-port>* The *Address* field is used by FortiClient to initiate IPsec connection to FortiGate. If your IPsec VPN is configured to use TCP as the transport protocol on a specific port, the same TCP port can be configured for the saml-ike-authentication-port setting (FortiOS 7.4.1 and later). This allows using a shared TCP port for both IPsec VPN and SAML SP configuration. **5.** On the FortiGate, from *Service Provider Configuration*, copy the following URLs (*Entity ID*, *Assertion* *consumer service URL*, *Single logout service URL*). In FortiAuthenticator, enter it in *Authentication > SAML* *IdP > Service Providers > FortiGate*, inside the *SP Metadata* fields according to following mapping:

| **FortiGate settings** | **FortiAuthenticator settings** |
|---|---|
| Entity ID | SP entity ID |
| Assertion consumer service URL | SP ACS (login) URL |
| Single logout service URL | SP SLS (logout) URL |

The following demonstrates on the FortiGate:

<!-- page 3547 -->

The following demonstrates on FortiAuthenticator:

**6.** Click *Save* on FortiAuthenticator to save the SP URLs. **7.** Return to FortiGate GUI, and click *Next*. Set the *Type* as *Custom*.The *Entity ID*, *Assertion consumer service URL*, and *Single logout service URL* fields required are available from FortiAuthenticator. **8.** To copy the following URLs (*IdP entity id*, *IdP single sign-on URL*, *IdP single logout URL*) from FortiAuthenticator, go to *Authentication > SAML IdP > Service Providers > FortiGate* under *IdP Metadata*. Copy the URLs from FortiAuthenticator and paste it on FortiGate according to the following mapping:

| **FortiAuthenticator settings** | **FortiGate settings** |
|---|---|
| IdP entity ID | Entity ID |
| IdP single sign-onURL | Assertion consumer service URL |
| IdP single logout URL | Single logout service URL |

The following demonstrates on FortiAuthenticator:

The following demonstrates on the FortiGate:

<!-- page 3548 -->

**9.** In the *Certificate* dropdown, select the IdP certificate that was imported on FortiGate. **10.** Enter the following details in *Additional SAML Attributes*.

| **Attribute used to identify** **users** | *username* |
|---|---|
| **Attribute used to identify** **groups** | *group* |

**11.** Click *Submit* to save the changes.

**To create SAML user group on FortiGate:**

**1.** Go to *User & Authentication > User Groups* . **2.** Click *Create New*. **3.** Enter *Name* as *SAML-FAC-Group*. **4.** In *Remote Groups*, click *Add*. **5.** From the *Remote Server* dropdown, select *saml-fac* SAML server. **6.** In the *Groups* field, click *Specify* and enter *IT*.

**7.** Click *OK*. **8.** Click *OK*.

**To associate SAML server with IPsec gateway interface:**

Use FortiGate CLI to bind and associate the SAML server with the VPN gateway interface (port1) as follows:

```
config system interface
    edit "port1"
        set ike-saml-server "saml-fac"
    next
end
```

Configuring SAML on IdP and SP is now complete. The next step is to use SAML configuration inside IPsec configuration. To configure IPsec, see Configuring IPsec IKEv2 on FortiGate on page 3537.

<!-- page 3549 -->

### Configuring Microsoft Entra ID as SAML IdP and FortiGate as SAML SP

This topic discusses the configurations steps required if your users are managed through Microsoft Entra ID (formerly Azure Active Directory), as a part of the overall configuration in SAML-based authentication for FortiClient remote access VPNs on page 3532. Microsoft Entra ID will be configured as Identity Provider (IdP) and FortiGate as Service Provider (SP) during SAML Authentication for IPsec connection.

In FortiOS 7.6.1 and later, if TCP is used as the transport protocol for IPsec connections, you can use the same TCP port for both IKEv2 IPsec tunnels and the SAML Service Provider (SP) configuration. This reduces open ports and helps simplify deployment, particularly in restrictive network environments. When the same port is used, the `ike-tcp-port` setting takes precedence, and the `auth-ike-saml-port` setting is irrelevant; FortiGate automatically handles both services over the shared port. Using TCP as transport requires FortiClient 7.4.1 or later. See IPsec VPN over TCP.

**To configure a user on Microsoft Entra ID:**

**1.** Login to the Azure portal (portal.azure.com). **2.** Search for *Microsoft Entra ID service* in the search bar and click on it. **3.** In the left side menu, go to *Users*. **4.** Select *New user > Create new user*. **5.** In the *Basic* properties: **a.** In the *Display name* field, enter *testuser*. **b.** In the *User principal name* field, enter the username@companydomain.extension. For example, *testuser@<mydomain>.onmicrosoft.com*. **c.** Select *Show password* and then write down the value that's displayed in the *Password* box. **d.** Select *Review + create*. **6.** Select *Create*.

**To configure a Security group and add user to it on Microsoft Entra ID:**

In this section, we create a security group named *IT* in Microsoft Entra ID for the *testuser*. FortiGate will use this security group to grant the user network access through the VPN.

**1.** In the Azure portal, navigate to *Microsoft Entra ID* service. **2.** In the left side menu, go to *Groups*. **a.** Select *New Group*. **b.** In the *Group type* list, select *Security*. **c.** In the *Group name* field, enter *IT*. **d.** (Optional) In the *Group description* field, enter *Group for granting FortiGate VPN access*. **e.** For the *Microsoft Entra roles can be assigned to the group (Preview) settings*, select *No*. **f.** In the *Membership type* field, select *Assigned*. **g.** Under *Members*, select *No members selected*. **h.** In the *Users and groups* dialog field, select *testuser* from the *Users* list, and then click *Select*.

<!-- page 3550 -->

**i.** Select *Create*. **3.** Back in the *Groups* section in Microsoft Entra ID, find the *IT* group and note the *Object Id*. This will be needed later.

**To configure Enterprise application on Azure portal:**

**1.** Configure user and groups: **a.** In the Azure portal, search for *Enterprise applications service* in the search bar. **b.** Click on *New application* and search for *FortiGate SSL VPN*.

The application is named for “SSL VPN” but should still work with the IPsec VPN configuration.

**c.** Once the application is found, select it, change the *Name* to *FortiGate IPsec VPN*, and click *Create*. It may take a few seconds to create the application. **d.** Once the application is created, go to *Enterprise application > All applications > FortiGate IPsec VPN*. **e.** On the application's overview page, in the *Manage* section, select *Users and groups*. **f.** Select *Add user/group*, then select *Users* in the *Add Assignment* dialog. **g.** In the *Users and groups* dialog, select *testuser* in the *Users* list, and then click *Select*. **h.** (Optional) If you are expecting any role value in the SAML assertion, in the *Select Role* dialog, select the appropriate role for the user from the list. Click *Select*. **i.** In the *Add Assignment* dialog, select *Assign*. **2.** Configure single sign-on: **a.** Browse to *Enterprise application > All applications > FortiGate IPsec VPN application*. **b.** In the *Manage* section, select *Single sign-on*. **c.** In the *Select a single sign-on method* page, select *SAML*. **d.** In the *Set up Single Sign-On with SAML* page, select *Edit* for *Basic SAML Configuration* to edit the settings:

**i.** In *Identifier*, enter a URL in the pattern https://<FortiGate IP or FQDN address>:<Custom SAML-IKE port>/remote/saml/metadata **ii.** In *Reply URL*, enter a URL in the pattern https://<FortiGate IP or FQDN address>:<Custom SAML-IKE port>/remote/saml/login **iii.** In *Sign on URL*, enter a URL in the pattern https://<FortiGate IP or FQDN address>:< Custom SAML-IKE port >/remote/saml/login

<!-- page 3551 -->

**iv.** In *Logout URL*, enter a URL in the pattern https://<FortiGate IP or FQDN address>:< Custom SAML-IKE port >/remote/saml/logout These URLs can be retrieved and copied directly from the FortiGate. Go to To configure SAML server on FortiGate: on page 3546 to get these URLs. **e.** Click *Save*. **f.** The FortiGate IPsec VPN application expects SAML assertions in a specific format, which requires you to add custom attribute mappings to the configuration. **g.** The claims required by FortiGate IPsec VPN are shown in the following table. Names are case-sensitive.

To create these additional claims: **i.** Next to *User Attributes & Claims*, select *Edit*. **ii.** Select *Add new claim*. **iii.** For *Name*, enter *username*. **iv.** For *Source attribute*, select *user.userprincipalname*. **v.** Select *Save*. **vi.** Select *Add a group claim*. **vii.** Select *All groups*.

When *All groups* is selected, Entra ID includes group claims only for users who belong to 150 or fewer groups for SAML (200 for JWT). If a user exceeds this limit, the groups claim is omitted and an overage indicator is returned instead. Use *Groups assigned to* *the application* if your users belong to many groups.

**viii.** Under *Advanced options*, select the *Customize the name of the group claim*. **ix.** For *Name*, enter *group*. **x.** Select *Save*. **h.** In the *Set up Single Sign-On with SAML* page, in the *SAML Signing Certificate* section, select *Download* next to *Certificate (Base64)* to download the certificate and save it on your computer. This will be needed in the step To export SAML IdP server certificate and import it on FortiGate: on page 3552

**i.** In the *SAML Signing Certificate* section, click *Edit*, set *Signing Option* to *Sign SAML response and* *assertion*, then click *Save*. **j.** In the *Set up FortiGate SAML IPsec* section, copy the URLs (*Login URL*, *Microsoft Entra Identifier*, *Logout URL*) and paste it inside FortiGate’s SAML server configuration, discussed in To configure SAML server on FortiGate: on page 3552.

<!-- page 3552 -->

**To export SAML IdP server certificate and import it on FortiGate:**

**1.** On FortiGate, go to *System > Certificates*, and from the *Create/Import* dropdown, select *Remote* *Certificate*. **2.** Select *Upload* to locate and upload the .cer remote certificate from your computer. **3.** Click *OK*. The certificate will now be visible under *System > Certificates > Remote Certificate*.

**To configure SAML server on FortiGate:**

**1.** On the FortiGate, go to *User & Authentication > Single Sign-On > Create new*. **2.** Enter the *Name* as *saml-entra-id*. **3.** In the *Address* field, enter the FQDN/IP information in the following format: *<ipsec-vpn-gateway-fqdn/ip-address>:<saml-ike-authentication-port>* The *Address* field is used by FortiClient to initiate IPsec connection to FortiGate. If your IPsec VPN is configured to use TCP as the transport protocol on a specific port, the same TCP port can be configured for the saml-ike-authentication-port setting (FortiOS 7.4.1 and later). This allows using a shared TCP port for both IPsec VPN and SAML SP configuration. **4.** In *Service Provider Configuration*, copy the following URLs (*Entity ID*, *Assertion consumer service URL*, *Single logout service URL*) and use it in *Azure in Enterprise application > All applications > FortiGate IPsec* *VPN > Single sign-on page > Basic SAML Configuration*. Use the following mapping to copy the required values:

| **FortiGate settings** | **Microsoft Entra ID settings** |
|---|---|
| Entity ID | Identifier (Entity ID) |
| Assertion consumer service URL | Reply URL (Assertion Consumer Service URL) |
| Assertion consumer service URL | Sign on URL |
| Single logout service URL | Logout URL (Optional) |

The following demonstrates on the FortiGate:

<!-- page 3553 -->

The following demonstrates on Microsoft Entra ID:

**5.** On the FortiGate GUI, click *Next*. **6.** In *Identity Provider Details*, set the *Type* as *Custom*. **7.** Paste the URLs copied from last step of section To configure Enterprise application on Azure portal: on page 3550 according to the following mapping:

| **Microsoft Entra IDsettings** | **FortiGate settings** |
|---|---|
| Login URL | Assertion consumer service URL |
| **Microsoft Entra IDsettings** | **FortiGate settings** |
| Microsoft Entra Identifier | Entity ID |
| Logout URL | Single logout service URL |

<!-- page 3554 -->

**8.** Select the *Certificate* from the dropdown. This certificate was imported into FortiGate in section To export SAML IdP server certificate and import it on FortiGate: on page 3552. **9.** In the *Additional SAML Attributes* section, enter the following attributes:

| **Attribute used to identify** **users** | *username* |
|---|---|
| **Attribute used to identify** **groups** | *group* |

**10.** Click *Submit* to save the changes.

**To configure SAML user group on FortiGate:**

**1.** Go to *User & Authentication > User Groups > Create New*. **2.** Enter *Name* as *SAML-ENTRA-ID-Group*. **3.** In *Remote Groups*, click *Add*. **4.** From the *Remote Server* dropdown, select *saml-entra-id SAML server*. **5.** In *Groups*, click *Specify* and paste the Object ID copied in the section To configure a Security group and add user to it on Microsoft Entra ID: on page 3549.

**6.** Click *OK*. **7.** Click *OK*.

**To associate SAML server with IPsec gateway interface:**

Use the FortiGate CLI to bind and associate the SAML server with the VPN gateway interface (port1) as follows:

```
config system interface
    edit "port1"
        set ike-saml-server "saml-entra-id"
    next
end
```

Configuring SAML on IdP and SP is now complete. The next step is to use SAML configuration inside IPsec configuration. To configure IPsec, see Configuring IPsec IKEv2 on FortiGate on page 3537.

<!-- page 3555 -->

## Enhancing IPsec security using EMS SN verification

This feature ensures that only licensed FortiClient endpoints can establish an IPsec VPN connection with FortiGate. The FortiGate performs EMS SN verification, and for this feature to work, both the FortiGate and FortiClient endpoints must be connected to the same FortiClient EMS.

**To enable the EMS SN verification in the CLI:**

```
config vpn ipsec phase1-interface
    edit <name>
        set ems-sn-check {enable | disable}
    next
end
```

| **Command** | **Description** |
|---|---|
| `set ems-sn-check` | Enable or disable EMS serial number verification. |

## IKE Mode Config clients

FortiGate supports dynamic configuration assignments to VPN clients using:

- IKEv1 Mode Config

- IKEv2 Configuration Payload (CP)

For both IKEv1 and IKEv2, FortiGate refers to these mechanisms simply as Mode Config. Mode Config allows the FortiGate to assign networking parameters to remote clients during tunnel establishment, enabling centralized configuration and simplifying client deployment.

### Mode Config parameters

A FortiGate can be configured as an IKE Mode Config server or client. As a server (type dialup), FortiGate can assign common parameters such as:

- IPv4 or IPv6 address

- IPv4 subnets

- DNS servers

- WINS servers

- Domain suffix (IKEv1)

- Multiple DNS domains suffix (IKEv2)

- Split tunnel routes

With Mode Config extensions, FortiGate can also assign these in IKEv2:

- Split DNS

- Split services

<!-- page 3556 -->

As a Mode Config client (type static or ddns), the FortiGate can get IP address and other parameters from the server.

An IKE Mode Config server or client is configured using `config vpn ipsec phase1-interface` and involves the following parameters:

| **Parameter** | **Description** |
|---|---|
| ike-version {1 \| 2} | IKEv2 is the default for FortiGate IPsec VPNs. IKEv1 is considered legacy configuration. |
| mode-cfg {enable \| disable} | Enable/disable IKE Mode Config. |
| type {static \| dynamic \| ddns} | If you set `type` to `dynamic`, an IKE Mode Config server is created. The other settings create an IKE Mode Config client. |
| assign-ip {enable \| disable} | Enable to request an IP address from the server. |
| ip-version {4 \| 6} | By default, IPsec VPNs use IPv4 addressing. |
| assign-ip-from { range \| dhcp \| name } | • range: Assign IP address from locally defined range. • dhcp: Assign IP address via DHCP. • name: Assign IP address from firewall address or group. |
| ipv4-start-ip {ipv4-address} ipv6-start-ip {ipv6-address} | The start of the IPv4 or IPv6 range. |
| ipv4-end-ip {ipv4-address} ipv6-end-ip {ipv6-address} | The end of the IPv4 or IPv6 range. |
| ipv4-netmask {ipv4-netmask} | The IPv4 network mask assigned to each client (default = 255.255.255.255). |
| ipv4-dns-server1 {ipv4- address} ipv4-dns-server2 {ipv4- address} ipv4-dns-server3 {ipv4- address} ipv6-dns-server1 {ipv6- address} ipv6-dns-server2 {ipv6- address} ipv6-dns-server3 {ipv6- address} | Up to 3 DNS servers. |
| Ipv4-wins-server1 {ipv4- address} Ipv4-wins-server2 {ipv4- address} | Up to 2 WINS servers. |
| ipv4-split-include <string> ipv6-split-include <string> | Mode Config server configuration. Applicable to IKEv1 and IKEv2. |
| **Parameter** | **Description** |
|  | Specify the firewall address or address group that represents the subnets that the clients will have access to. This information is sent to the clients so that default traffic should not flow over the IPsec tunnel except for the specified subnets. |
| split-include-service <string> | Mode Config server configuration. Applicable to IKEv1 and IKEv2. Specify the service or service group that represents the services that the clients will have access to. This information is sent to the clients so that default traffic should not flow over the IPsec tunnel except for the specified services. |
| ipv4-split-exclude <string> ipv6-split-exclude <string> | Specify the subnets that should not be accessed over the IPsec tunnel. This information is sent to the clients so that all default traffic should flow over the IPsec tunnel except for the specified subnets. See Split-exclude in IKEv1. |
| domain <string> | Allows the configuration of a DNS suffix and is available only in IKEv1. To enable this feature, unity-support must be enabled using the `set unity-` `support enable` command in the phase 1 configuration. A maximum of one DNS suffix can be specified per IPsec tunnel. |
| internal-domain-list <domain name list> | Domains within the domain name list will be resolved by the tunnel’s DNS. Other DNS queries will be resolved by the local DNS. This requires IKEv2. See Split DNS on page 3561 for information. |
| dns-suffix-search <dns suffix list> | Pass the configured DNS suffix list to the FortiClient to be installed when it connects over IKEv2. |

<!-- page 3557 -->

### Creating an IKE Mode Config client

In this example, the FortiGate connects to a VPN gateway with a static IP address that can be reached through port1. Only the port, gateway, and proposal information needs to be configured. All other configuration information will come from the IKE Mode Config server.

**To configure an IKE Mode Config client:**

```
config vpn ipsec phase1-interface
    edit vpn1
        set ip-version 4
        set type static
        set remote-gw <gw_address>
        set interface port1
        set proposal aes128-sha256 aes256-sha256
        set mode-cfg enable
        set assign-ip enable
    next
end
```

<!-- page 3558 -->
### Creating an IKE Mode Config server

**To configure IKE Mode config settings, the following must be configured first :**

```
config vpn ipsec phase1-interface
    edit "vpn-p1"
        set type dynamic
        set interface <interface_name>
        set ike-version {1 | 2}
        set mode-cfg enable
        set proposal <encryption_combination>
        set ip-version {4 | 6}
    next
end
```

### Assigning IP addresses

While mode config can do more than assigning IPs and DNS to clients, this is typically the most basic use case. For IKEv1, mode-config is triggered after IKE Phase 1 authentication. For IKEv2, Configuration Payload (CP) is exchanged during IKE_AUTH using CFG_REQUEST and CFG_REPLY payloads.

There are several methods to assign IPs from.

**To assign an IP from an address range:**

```
config vpn ipsec phase1-interface
    edit vpn1
        set ip-version 4
        set assign-ip enable
        set assign-ip-from range
        set ipv4-start-ip <range_start>
        set ipv4-end-ip <range_end>
        set ipv4-netmask <netmask>
    next
end
```

**To assign an IP from a named firewall address or group:**

```
config vpn ipsec phase1-interface
    edit vpn1
        set type dynamic
        set assign-ip-from name
        set ipv4-name <name>
        set ipv6-name <name>
    next
end
```

<!-- page 3559 -->
**To assign an IP from IPAM:**

This method is the default in configuring remote access using the VPN Wizard.

Internally, an address is defined using the IPAM type. See IPAM firewall address on page 2332.

```
config firewall address
    edit "ipam"
        set type ipam
        set fabric-object enable
        set subnet 192.168.0.0 255.255.255.0
        set ipam-allocate-unique enable
    next
end
```

Once defined, the address object is applied to the phase1 configs:

```
config vpn ipsec phase1-interface
    edit vpn1
        set type dynamic
        set assign-ip-from name
        set ipv4-name “ipam”
    next
end
```

### Assigning from a DHCP server

IKE Mode Config can use a remote DHCP server to assign the client IP addresses. Up to eight server addresses can be selected for either IPv4 or IPv6. The DHCP proxy must be enabled first.

**To assign an IP from a DHCP server:**

```
config system settings
    set dhcp-proxy enable
    set dhcp-server-ip <address>
    set dhcp6-server-ip <address>
end
config vpn ipsec phase1-interface
    edit vpn1
        set mode-cfg enable
        set assign-ip-from dhcp
    next
end
```

### Assigning from a RADIUS server

If the client is authenticated by a RADIUS server, you can obtain the user’s IP address assignment from the Framed-IP-Address attribute. The user must be authenticated using XAuth in IKEv1 or EAP in IKEv2.

The users must be authenticated by a RADIUS server and assigned to the FortiGate user group `<grp_name>`.

<!-- page 3560 -->

**To assign an IP from a RADIUS server:**

```
config vpn ipsec phase1-interface
    edit vpn1
        set type dynamic
        set mode-cfg enable
        set assign-ip enable
        set assign-ip-from usrgrp
        set eap enable
        set authusrgrp <grp_name>
    next
end
```

### Split tunneling

### Split-include and Split-exclude

The `split-exclude` setting specifies that default traffic flows over the IPsec tunnel except for specified subnets. This is the opposite of `split-include`, which specifies that default traffic should not flow over the IPsec tunnel except for specified subnets. The `split-include` and `split-exclude` settings can be specified at the same time.

**To configure split-exclude:**

```
config vpn ipsec phase1-interface
    edit <name>
        set ike-version {1 | 2}
        set type dynamic
        set mode-cfg enable
        set ipv4-split-exclude <string>
        set ipv6-split-exclude <string>
    next
end
```

### DNS suffix

The DNS suffix enables DNS resolution of network resources using their hostnames, without requiring clients to specify their fully qualified domain names (FQDN). This feature is particularly useful in environments where users access internal resources over VPN connections. By appending a DNS suffix to unqualified domain names (such as hostnames), it enables end systems to generate FQDNs required for DNS resolution.

### IKEv2 DNS suffix search

The configuration of a DNS suffix on an IPsec IKEv2 tunnel requires phase 1 to be a dynamic gateway with mode-cfg enabled:

```
config vpn ipsec phase1-interface
    edit <tunnel_name>
        set mode-cfg enable
        set ike-version 2
        set type dynamic
        set dns-suffix-search example.com
    next
end
```

<!-- page 3561 -->
| **Command** | **Description** |
|---|---|
| dns-suffix-search <suffix> | Specify one or more DNS suffixes in quotes separated by spaces. |

For IKE version 2, DNS suffix is supported when connecting from a Windows FortiClient running 7.4.4 or later. More than one DNS suffix can be configured per IPsec tunnel.

For more information, see IPsec DNS suffix on page 3562.

### IKEv1 DNS suffix

DNS suffix configuration is natively supported for IKE version 1. Only one DNS suffix is configurable per IPsec tunnel.

The configuration of a DNS suffix on an IPsec IKEv1 tunnel requires enabling unity-support in the phase 1 configuration of the IPsec tunnel:

```
config vpn ipsec phase1-interface
    edit <name>
        set unity-support enable
        set domain <string>
    next
end
```

For more information, see IPsec DNS suffix on page 3562.

### Split DNS

This functionality empowers clients to determine whether DNS traffic should utilize the tunnel’s DNS or the local DNS server for query resolution. This is achieved by letting users specify a list of FQDNs. Only FQDNs that match the specified list are directed to the tunnel for resolution, while all other queries are handled by the local DNS server.

The `internal-domain-list` option is available on IKEv2 phase1 dialup gateways if `mode-cfg` is enabled.

**To enable IPsec Split DNS in the CLI:**

```
config vpn ipsec phase1-interface
    edit <name>
        set type dynamic
        set ike-version 2
        set mode-cfg enable
        set dns-mode {manual | auto}
        set internal-domain-list <domain name>
    next
end
```

<!-- page 3562 -->
| **Command** | **Description** |
|---|---|
| `internal-domain-list <domain` `name>` | One or more internal domain names in quotes separated by spaces. |

Two scenarios need attention:

**1.** When there is no split tunnel, or the split tunnel is set to address *all*, the user must manually select the *Enable Local LAN* checkbox in the FortiClient by navigating to *Advanced Settings > Phase 1*. If not, only the FQDN matching the `internal-domain-list` will be resolved, discarding other DNS queries. However, once this setting is enabled on FortiClient, any non-matching DNS query will be resolved through the local DNS server. **2.** If the `dns-mode` is set to `manual`, but the *ipv4-dns-server1* is not configured, the VPN tunnel's DNS will default to 0.0.0.0 and all DNS queries will be routed through the local DNS server.

## IPsec DNS suffix

The DNS suffix enables DNS resolution of network resources using their hostnames, without requiring clients to specify their fully qualified domain names (FQDN). This feature is particularly useful in environments where users access internal resources over VPN connections. By appending a DNS suffix to unqualified domain names (such as hostnames), it enables end systems to generate FQDNs required for DNS resolution.

When a DNS suffix is configured for an IPsec tunnel, the configuration is pushed to FortiClient during VPN negotiations and is added to the DNS suffix list for the VPN adapter on the endpoint machine. This setting ensures accurate name resolution for unqualified domain names by appending the specified DNS suffix, which is essential for proper DNS resolution.

DNS suffix configuration is natively supported for IKE version 1. Only one DNS suffix is configurable per IPsec tunnel. For IKE version 2, DNS suffix is supported when connecting from a Windows FortiClient running 7.4.4 or later. More than one DNS suffix can be configured per IPsec tunnel.

If we assume that a DNS suffix named example.com is set for an IPsec tunnel, when a VPN client performs DNS query for server1 using only its hostname server1, the end system appends the DNS suffix it to make the FQDN server1.example.com. A DNS query is sent using this FQDN to the DNS servers configured for VPN clients.

**Split Tunneling:**

If split tunneling is enabled on the IPsec tunnel, ensure that the address object used for split tunneling includes the IP address of the DNS server used by VPN clients. This ensures that DNS traffic flows correctly through the VPN adapter. Without this configuration, the DNS suffix is not applied, as DNS queries will bypass the VPN adapter.

<!-- page 3563 -->

**Unqualified domains:**

The DNS suffix is only appended if VPN clients make DNS queries for unqualified domain names. The DNS suffix is not appended for DNS queries made for FQDNs (such as server1.example.com) or partially qualified domain names (such as server1.example).

### Configuration

DNS suffix for IKEv2 can be configured in the GUI on a custom VPN configuration. It requires phase 1 to be a dynamic gateway with mode-cfg enabled:

```
config vpn ipsec phase1-interface
    edit <tunnel_name>
        set mode-cfg enable
        set ike-version 2
        set type dynamic
        set dns-suffix-search <list of suffixes>
    next
end
```

| **Command** | **Description** |
|---|---|
| `dns-suffix-search <list of` `suffixes>` | Specify one or more DNS suffixes in quotes separated by spaces. |

**Prerequisites:**

- In the GUI, the DNS suffix search field is only visible when the IKE version is IKEv2, Mode config is enabled and DNS mode is set to auto OR a valid IP is specified.

- The internal-domain-list setting is not enabled on the phase1-interface configuration.

The configuration of a DNS suffix on an IPsec IKEv1 tunnel requires enabling unity-support in the phase 1 configuration of the IPsec tunnel:

```
config vpn ipsec phase1-interface
    edit <name>
        set unity-support enable
        set domain <string>
    next
end
```

| **Command** | **Description** |
|---|---|
| `unity-support enable` | Enables unity support to allow pushing DNS suffixes to VPN clients. |
| `domain <string>` | Specify the DNS suffix that is required to be pushed to VPN clients. |

<!-- page 3564 -->

### Example

In a dialup VPN configuration, such as the one described in FortiClient as dialup client on page 3380, a DNS suffix is added to help the remote client resolve the names of devices in the local network. Subsequently, the client can reach a device simply by its hostname, and the domain suffix will be appended to it. This example demonstrates a client pinging *host1* and the suffix *ngvpndemo.com* added to the name.

It is assumed that the remote_vpn tunnel was already configured from FortiClient as dialup client on page 3380. The following settings are added to the remote_vpn tunnel

**1.** Go to *Network > Interfaces* and edit the *remote_vpn* interface. **2.** Set the *IP address* to *10.10.2.254*. **3.** Click *OK*. **4.** Go to *VPN > VPN Tunnels* and edit the *remote_vpn* tunnel. **5.** Set *DNS* to *Specify*, and enter *10.10.2.254*. **6.** Add an entry for *DNS suffix search* and set it to *ngvpndemo.com*.

<!-- page 3565 -->

**7.** Click *OK*. This assumes that your VPN interface is configured as a DNS server or can recursively resolve the DNS queries. Use another DNS server if you have another internal DNS server.

### Testing and verification

**1.** On the client, connect to the tunnel with the user *vpnuser1*. **2.** Once connected, open a command prompt and enter `ipconfig /all`.

<!-- page 3566 -->

FortiClient has installed the DNS suffix `ngvpndemo.com` onto this computer. **3.** Ping the device `host1`.

The client appended the suffix and resolved `host1.ngvpndemo.com` to `10.88.0.3`. Pinging www.google.com, the suffix is not added.

### Troubleshooting and debugging

When the tunnel is formed, use real-time ike debugs (`diagnose debug application ike -1`) to see the `mode-cfg` message that FortiGate sends to the FortiClient.

<!-- page 3567 -->

Alternatively, go to *VPN > VPN Tunnel*, right-click on the *remote_vpn* tunnel and click *CLI diagnostics*. This will capture the real-time IKE debugs.

```
ike V=root:0:remote_vpn_0:3: processed INITIAL-CONTACT
ike V=root:0:remote_vpn_0:3: mode-cfg assigned (1) IPv4 address 10.10.2.1
ike V=root:0:remote_vpn_0:3: mode-cfg assigned (2) IPv4 netmask 255.255.255.255
ike V=root:0:remote_vpn_0:3: mode-cfg send (13) 0:10.88.0.0/255.255.255.0:0
ike V=root:0:remote_vpn_0:3: mode-cfg send (3) IPv4 DNS(1) 10.10.2.1
ike V=root:0:remote_vpn_0:3: mode-cfg send INTERNAL_IP6_SUBNET
ike V=root:0:remote_vpn_0:3: mode-cfg IPv6 DNS ignored, no IPv6 DNS servers found
ike V=root:0:remote_vpn_0:3: mode-cfg send (28673) UNITY_SAVE_PASSWD
ike V=root:0:remote_vpn_0:3: client auto-negotiate is disabled
ike V=root:0:remote_vpn_0:3: client-keep-alive is disabled
ike V=root:0:remote_vpn_0:3: mode-cfg send IKEV2_CFG_DNS_SUFFIX_SEARCH 'ngvpndemo.com'
```

## Defining gateway IP addresses in IPsec with mode-config and DHCP

For an IPsec tunnel, the gateway IP address (giaddr) can be defined on a DHCP relay agent. Both IPv4 and IPv6 addresses are supported. An IPsec tunnel with mode-config and DHCP relay cannot specify a DHCP subnet range to the DHCP server.

The DHCP server assigns an IP address based on the giaddr set on the IPSec phase1 interface and sends an offer to this subnet. The DHCP server must have a route to the specified subnet giaddr.

### Example

**To define the gateway IP address on the DHCP relay server:**

**1.** Configure the VPN IPsec phase1 interface:

```
config vpn ipsec phase1-interface
    edit "ipv4"
        set type dynamic
        set interface "port2"
        set peertype any
        set net-device disable
        set mode-cfg enable
        set proposal des-md5 des-sha1
        set dpd on-idle
        set dhgrp 5
        set assign-ip-from dhcp
        set dhcp-ra-giaddr 11.11.11.1
        set psksecret ***********
        set dpd-retryinterval 60
    next
end
```

<!-- page 3568 -->
IPv6 could also be configured:

```
config vpn ipsec phase1-interface
    edit "ipv6"
        set type dynamic
        set interface "port2"
        set peertype any
        set net-device disable
        set mode-cfg enable
        set proposal des-md5 des-sha1
        set dpd on-idle
        set dhgrp 5
        set assign-ip-from dhcp
        set dhcp6-ra-linkaddr 2000:11:11:11::1
        set psksecret **********
        set dpd-retryinterval 60
    next
end
```

**2.** Enable DHCP proxy and configure the DHCP server IP address:

```
config system settings
    set dhcp-proxy enable
    set dhcp-server-ip "10.1.1.1"
end
```

**3.** Repeat the above steps for FGT_C and subnet B.

## Dialup IPsec VPN using custom TCP port

Dialup IPsec VPN may operate over UDP or TCP, enabling VPN traffic from FortiClient to traverse restrictive firewalls that only permit TCP-based traffic. You can configure an IPsec VPN tunnel to exclusively use UDP, or you can configure the tunnel to automatically switch to TCP mode when the firewall blocks UDP.

<!-- page 3569 -->

In high-latency or congested networks, UDP-based VPN connections may suffer from packet loss or performance degradation. TCP, with its built-in error correction and retransmission mechanisms, enhances the reliability and stability of VPN connections in such environments.

Dialup IPsec over TCP is particularly advantageous in mobile or dynamic settings such as public WiFi, hotel networks, or cellular data where network conditions and restrictions often vary. This feature ensures more seamless and dependable VPN connectivity across a broader range of scenarios.

The custom TCP port functionality for IPsec is exclusively supported with IKE version 2 (IKEv2), and does not support NPU offloading.

### Example

In this example, FortiGate is configured as a dialup IPsec server using IKE version 2 (IKEv2) and operating on a custom TCP port (5500). IKEv2 is configured to use EAP for user authentication. The initial setup leverages the VPN wizard to create the dialup IPsec tunnel.

On the client side, FortiClient is managed by FortiClient EMS and configured to act as the dialup IPsec client. The client is configured to connect to the FortiGate server over the custom TCP port 5500. This feature requires FortiClient 7.4.1 or later.

For a detailed description of the steps to configure FortiClient EMS to use the custom TCP port 5500 for IPsec VPN connections, see IPsec VPN over TCP.

**To enable TCP and configure a custom port in the GUI:**

**1.** Go to *VPN > VPN Tunnels* and select the *Settings* tab. **2.** Enable *Allow VPN negotiation over TCP*. **3.** Set *TCP port for IKE/IPsec traffic* to port *5500*. **4.** Click *Apply*.

**To enable TCP and configure a custom port in the CLI:**

```
  config system settings
     set ike-tcp-service enable
    set ike-tcp-port 5500
end
```

<!-- page 3570 -->
| **Command** | **Description** |
|---|---|
| `ike-tcp-servicer {enable \|` `disable}` | Enable/disable VPN over TCP. This is a per-vdom setting. |
| `ike-tcp-port <port>` | Set the TCP port for IKE/IPsec traffic (1 - 65535, default = 443). |

> When using TCP port 443 for IKE/IPsec traffic, GUI access can be affected for interfaces that are bound to an IPsec tunnel when the GUI admin port is also using port 443. To ensure continued functionality, change either the IKE/IPsec port or the administrative access port. **To change the administrative access port:** `config system global` `set admin-sport <port>` `end` **Command** **Description** `admin-sport <port>` Set the administrative access port for HTTPS (1 - 65535, default = 443). For port conflicts with ZTNA and Agentless VPN, ZTNA and Agentless VPN will take precedence. To avoid any port conflicts with other services, review the FortiOS Ports guide for other incoming ports used on the FortiGate.

> `config system global` `set admin-sport <port>` `end`

| **Command** | **Description** |
|---|---|
| `admin-sport <port>` | Set the administrative access port for HTTPS (1 - 65535, default = 443). |

**To configure FortiGate as IPsec dialup server using VPN Wizard:**

**1.** Go to *VPN > VPN Wizard*, and enter the following:

| **Field** | **Value** |
|---|---|
| Tunnel name | v2_psk-120 |
| Select a template | FortiClient remote access |

**2.** Click *Begin*. **3.** In the *VPN Tunnel* section, enter the following:

| **Field** | **Value** |
|---|---|
| Secure Internet Access (SIA) | Off |
| FortiClient management type | EMS |
| Authentication method | Pre-shared key |
| Pre-shared key | Enter suitable key |
| IKE | Version 2 |
| **Field** | **Value** |
| NAT traversal | Enable |
| Keepalive frequency | 10 |
| EAP peer identification | EAP identity request |
| User authentication method | Phase 1 interface Use dropdown to select user group *IPSEC*. To configure user groups for authentication, see User groups on page 3927. (Optional) To use multiple user groups, select *Inherit from policy*. See Using single or multiple user groups for user authentication on page 3432 for details. |
| DNS Server | Specify |
| Server IP | 8.8.8.8 |

<!-- page 3571 -->

**4.** Click *Next*.

<!-- page 3572 -->

**5.** Under *Remote endpoint* section, enter the following:

| **Field** | **Value** |
|---|---|
| Addressing mode for connected endpoints | Manual |
| Address to assign to connected endpoints | 9.5.6.7-9.5.6.70 |
| Subnet for connected endpoints | 255.255.255.255 |
| FortiClient settings |  |
| Security posture gateway matching | Disable |
| EMS SN verification | Disable |
| Save password | Enable |
| Auto Connect | Enable |
| Always up (keep alive) | Enable |

**6.** Click *Next*.

<!-- page 3573 -->

**7.** Under *Local FortiGate* section, enter the following:

| **Field** | **Value** |
|---|---|
| Incoming interface that binds to tunnel | wan1(port1) |
| Create and add interface to Zone | Enable |
| Local interface | internal (port3) |
| Local Address | internal network |

**8.** Click *Next*. **9.** Under *Review* section, review the configuration pending configuration by the wizard.

<!-- page 3574 -->

**10.** Click *Submit*. The tunnel is configured and visible under *VPN > VPN Tunnels*.

**To configure FortiGate as IPsec dialup server using the CLI:**

**1.** Configure a local user:

```
config user local
    edit "ipsec"
        set type password
        set passwd *****
    next
end
```

**2.** Configure a local user group:

```
config user group
    edit "IPSEC"
        set member "ipsec"
    next
end
```

<!-- page 3575 -->
**3.** Configure the internal interface and its address group. The internal interface connects to the corporate internal network. Traffic from this interface routes out the IPsec VPN tunnel. Creating an address group for the protected network behind this FortiGate causes traffic to this network group to go through the IPsec tunnel.

```
config system interface
    edit "port3"
        set vdom "root"
        set ip 10.100.55.1 255.255.255.0
        set type physical
        set alias "internal"
    next
end
config firewall address
    edit "internal network"
        set subnet 10.10.111.0 255.255.255.0
    next
end
config firewall addrgrp
    edit "v2_psk-120_split"
        set member "internal network"
    next
end
```

**4.** Configure the WAN interface and default route. The WAN interface is the interface connected to the ISP and it is recommended to configure it with a static IP address to ensure that the IPsec VPN configuration on the branch stays unchanged if the WAN IP changes on the HQ. The IPsec tunnel is established over the WAN interface.

```
config system interface
    edit "port1"
        set vdom "root"
        set ip 10.152.35.150 255.255.255.0
        set type physical
        set alias "wan1"
    next
end
config router static
    edit 1
        set gateway 10.152.35.151
        set device "port1"
    next
end
```

**5.** Configure IPsec Phase 1 interface:

```
config vpn ipsec phase1-interface
    edit "v2_psk-120"
        set type dynamic
        set interface "port1"
        set ike-version 2
        set peertype any
        set net-device disable
        set mode-cfg enable
        set ipv4-dns-server1 8.8.8.8
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set dhgrp 20 21
        set eap enable
        set eap-identity send-request
        set authusrgrp "IPSEC"
        set ipv4-start-ip 9.5.6.7
        set ipv4-end-ip 9.5.6.70
        set ipv4-split-include "v2_psk-120_split"
        set save-password enable
        set client-auto-negotiate enable
        set client-keep-alive enable
        set psksecret *******
    next
end
```

<!-- page 3576 -->
One or more user groups for user authentication can be configured under a single IPsec VPN tunnel. See Using single or multiple user groups for user authentication on page 3432 for details.

**6.** Configure IPsec Phase 2 interface:

```
config vpn ipsec phase2-interface
    edit "v2_psk-120"
        set phase1name "v2_psk-120"
        set proposal aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305
        set dhgrp 20 21
    next
end
```

**7.** Configure firewall policies to allow traffic from IPsec tunnel to internal network:

```
config firewall policy
    edit 1
        set name "vpn_v2_psk-120_local_allow"
        set srcintf "vpn_v2_psk-120_zone"
        set dstintf "port3"
        set action accept
        set srcaddr "v2_psk-120_range"
        set dstaddr "internal network"
        set schedule "always"
        set service "ALL"
        set nat enable
    next
end
```

<!-- page 3577 -->
**To verify the VPN connection:**

**1.** Using FortiClient, connect to the IPsec VPN gateway.

**2.** On FortiGate, run `diagnose vpn ike gateway list` to verify the IPsec VPN tunnel status. Note that `addr` shows the custom TCP port value, and `transport` shows `TCP`:

```
vd: root/0
name: v2_psk-120_0
version: 2
interface: port1 3
addr: 10.152.35.150:5500 -> 10.152.35.193:54854
tun_id: 9.5.6.7/::10.0.0.23
remote_location: 0.0.0.0
network-id: 0
transport: TCP
virtual-interface-addr: 169.254.1.1 -> 169.254.1.1
created: 592s ago
eap-user: ipsec
2FA: no
peer-id: 120
peer-id-auth: no
FortiClient UID: B70BAD123010487E86DB102969115E99
assigned IPv4 address: 9.5.6.7/255.255.255.255
nat: me peer
pending-queue: 0
PPK: no
IKE SA: created 1/1
                     established 1/1
                                      time 80/80/80 ms
IPsec SA: created 1/1
                       established 1/1
                                        time 0/0/0 ms
  id/spi: 23 93b6803bff7cff00/f89d6f9965fbf3a7
  direction: responder
  status: established 592-592s ago = 80ms
  proposal: aes256-sha256
  child: no
  SK_ei: f93108f3f8d9a94e-3e0a78289defb329-4d1ae67365f2cb56-e0d471a57ccb4f8d
  SK_er: 58b37cf4d2e96cb3-cb7e334a48905459-ac8e4ff743c86e5c-630454f2e35b97e6
  SK_ai: fc83b139808121a2-1dd68396d804e28d-bd619c0c4778dbda-9a1eb9e6fdf13808
  SK_ar: edad89ee56bf9ecc-81443426c00c78f5-0574d6b71163a43b-d9ebf04c3ae4b87f
  PPK: no
  message-id sent/recv: 0/124
  QKD: no
  lifetime/rekey: 86400/85537
  DPD sent/recv: 00000000/00000000
  peer-id: 120
```

<!-- page 3578 -->
**3.** Run a packet capture using the packet capture tool on FortiGate GUI under *Network > Diagnostic* tab for wan1(port1) interface with TCP port number 5500.

For more information, see Using the packet capture tool on page 1151. **4.** (Optional) Run the packet capture using the following command:

```
diagnose sniffer packet wan1 “port 5500” 4 0 l.
```

For more information, see Performing a sniffer trace or packet capture on page 5605.

Because there is no NP offloading for the RFC compliant version of IPsec over TCP, its performance is lower than standard ESP and ESP over UDP, which fully utilizes NP offloading to accelerate the performance.

<!-- page 3579 -->

## Matching IPsec tunnel gateway based on address parameters

FortiOS supports remote gateway matching in a dial-up IPsec tunnel connection based on the public source IP geolocation of dial-up clients. See Remote gateway matching on page 3150.

The following example uses the source IP address of the client to match the IPsec tunnel gateway based on the country/region parameters. The client, PC1, is behind a NAT'd device with address 160.106.x.x, which resolves to Canada. Two IPsec tunnels, `TestMatchA` and `TestMatchB`, will be configured on the phase1 interface to test remote gateway country matching. The tunnel that is assigned to Canada will match while the other will not.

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

<!-- page 3580 -->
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

<!-- page 3581 -->
Since the client IP address is geolocated in Canada, `TestMatchA` matched.

## Enforcing security posture verification before dial-up VPN connection

IPsec dial-up VPN can enforce ZTNA security posture verification before clients establish a VPN tunnel. This ensures the client has appropriate security posture before FortiGate grants a tunnel connection. The endpoint must be managed by FortiClient EMS, and its tags are synchronized with both EMS and FortiGate.

When a tag is defined on an IKEv2 IPsec tunnel, only the client IP addresses resolved by the tag can establish connection to the tunnel. When multiple tags are used, tags are checked sequentially until a match is made. If no tags match, then the client cannot establish a VPN connection.

Furthermore, to enhance resiliency, FortiClient endpoints can send security posture tags in JSON Web Token (JWT) format directly to FortiGate. The JWT tags are received during the VPN establishment process after authentication. They are also received periodically on tag changes and tag token expiration. This provides a backup mechanism for FortiGate to verify tags when FortiClient EMS is unreachable or slow to respond. FortiGate continues to prioritize querying FortiClient EMS for tag verification as the primary method.

JWT format security posture tags requires FortiClient 7.4.5 and FortiClient EMS 7.4.4 or above. See Improvements to tag compliance check for VPN connection for more background on FortiClient settings.

<!-- page 3582 -->

### CLI syntax

```
config vpn ipsec phase1-interface
    edit <name>
        set ike-version 2
        set remote-gw-match {any | ipmask | iprange | geography | ztna}
        set remote-gw-ztna-tags <IPv4 ZTNA posture tags>
    next
end
```

When `set remote-gw-match ztna` is enabled, `remote-gw-ztna-tags` can be configured.

### Example 1: basic configurations

A PC (172.16.200.242) makes a connection to the dial-up VPN gateway (172.16.200.4). The following example configuration and outputs show a successful connection with a matching ZTNA security posture tag (`EMS1_` `ZTNA_all_registered_clients`) and an unsuccessful connection when a ZTNA security posture tag cannot be matched.

It is assumed that the following mandatory pre-configurations are complete before configuring VPN:

- FortiGate has established a connection with FortiClient EMS and has synchronized the ZTNA security posture tags, including the `EMS1_ZTNA_all_registered_clients` tag.

- FortiClient is registered to EMS and has the ZTNA security posture tag (`EMS1_ZTNA_all_registered_` `clients`).

In this example, the VPN Wizard is used in the GUI to configure the IPsec tunnel and use the ZTNA tag EMS1_ ZTNA_all_registered_clients. This requires that IKEv2 is enabled. The example mostly uses the default settings in the wizard, but these can be modified as required by your use case.

**To configure the VPN gateway with the GUI:**

**1.** Go to *VPN > VPN Wizard*. **2.** Enter the *Tunnel name*, such as *dialup*. **3.** Set *Select a Template* to *FortiClient remote access* then click *Begin*. **4.** Configure the *VPN tunnel*:

<!-- page 3583 -->

| **Secure Internet Access** **(SIA)** | Off |
|---|---|
| **FortiClient management typ** | EMS |
| **Authentication method** | Pre-shared key |
| **Pre-shared key** | Enter the pre-shared key. |
| **IKE** | Version 2 |
| **NAT traversal** | Enable |
| **EAP peer identification** | EAP identity request |
| **User authentication method** | Phase1 interface Select a user group for user authentication from the drop-down list. |
| **DNS Server** | Use System DNS |

**5.** Click *Next*. **6.** Configure the *Remote endpoint*:

<!-- page 3584 -->

| **Addressing mode for** **connected endpoints** | IPAM or Manual. This example uses Manual. |
|---|---|
| **Addresses to assign to** **connected endpoints** | Enter the VPN IP address range that needs to be assigned to VPN endpoints: 10.212.134.200-10.212.134.254 |
| **Subnet for connected** **endpoints** | 255.255.255.255 |
| **Security posture gateway** **matching** | Enable |
| **Security posture tags** | Add one or more ZTNA Tags, for example: *IP TAG all_registered_clients* |
| **EMS SN verification** | Enable |
| **Save password** | Enable |
| **Auto Connect** | Disable |
| **Always up (keep alive)** | Disable |

**7.** Click *Next*. **8.** Configure the *Local FortiGate*:

<!-- page 3585 -->

| **Incoming interface that** **binds to tunnel** | Select the WAN Interface. In this example, that is the interface with IP address 172.16.200.4. |
|---|---|
| **Create and add interface to** **zone** | Enable |
| **Local interface** | Select the LAN interface. In this example, that is the interface that is connected to PC4. |
| **Local Address** | Select a local address to allow access from the VPN. In this example, that is the IP address of PC4. |

**9.** Click *Next*. **10.** Review the configuration. If everything looks correct, click *Submit*.

**To configure the VPN gateway with the CLI:**

```
config firewall address
    edit "dialup_range"
        set type iprange
        set start-ip 10.212.134.200
        set end-ip 10.212.134.254
    next
end
config vpn ipsec phase1-interface
    edit "dialup"
        set type dynamic
        set interface "port1"
        set ike-version 2
        set peertype any
        set net-device disable
        set mode-cfg enable
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set eap enable
        set eap-identity send-request
        set authusrgrp "local-group"
        set ems-sn-check enable
        set remote-gw-match ztna
        set assign-ip-from name
        set dns-mode auto
        set ipv4-split-include "dialup_split"
        set ipv4-name "dialup_range"
        set save-password enable
        set psksecret xxxxxxxx
        set remote-gw-ztna-tags "EMS1_ZTNA_all_registered_clients"
    next
end
config vpn ipsec phase2-interface
    edit "DY"
        set phase1name "dialup"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm
chacha20poly1305
    next
end
```

<!-- page 3586 -->
### Results

When a client (172.16.200.242) has the appropriate ZTNA security posture tag, it is synchronized to FortiClient EMS and FortiGate.

**To view the IP address that is resolved to tag:**

```
# diagnose firewall dynamic list EMS1_ZTNA_all_registered_clients
CMDB name: EMS1_ZTNA_all_registered_clients
TAG name: all_registered_clients
EMS1_ZTNA_all_registered_clients: ID(6)
        ADDR(172.16.200.242)
Total IP dynamic range blocks: 0.
Total IP dynamic addresses: 1.
```

The address resolves to the IP address that is configured on the client endpoint. It does not resolve to the NAT’d public IP address when the client is behind NAT. In other words, the address resolves to the `IP Address` in the following output, and not the `Public IP Address`:

```
# diagnose endpoint ec-shm list
Record #0:
                IP Address = 172.16.200.242
                MAC Address = **:**:**:**:67:74
                MAC list =
                VDOM = root (0)
                TOKEN VDOM =
                              (-1)
                EMS serial number: FCTEMS***********
                EMS tenant id: *************1EDB589FBC4626
                Client cert SN: *************60ACA9FE283DEEC3B
                Public IP address: *************
                Quarantined: no
                Online status: online
                Registration status: registered
                On-net status: on-net
                Gateway Interface: port1
                FortiClient version: 7.2.4
                …
                Number of Routes: (1)
                        Gateway Route #0:
                                - IP:172.16.200.242, MAC: **:**:**:**:67:74, VPN: no
                                - Interface:port1, VDOM:root (0), SN: FG5H*************
```

<!-- page 3587 -->
From the PC1 client, establish a tunnel with the FortiGate VPN gateway. When enabled, the following debug information displays the output when the security posture tag is matched:

```
# diagnose debug application ike -1
…
ike V=root:0:DY:155: received FCT-UID : 6108A9179A5C40D7BD57504E15114C1F
ike V=root:0:DY:155: received EMS SN : FCTEMS***********
ike V=root:0:DY:155: received EMS tenant ID : *************1EDB589FBC4626
ike V=root:0:DY:155: peer identifier IPV4_ADDR 172.16.200.242
ike V=root:0:DY:155: re-validate gw ID
ike V=root:0:DY:155: gw validation OK
ike V=root:0:DY:155: responder preparing EAP identity request
…
ike V=root:0:FCT:22: responder received AUTH msg
ike V=root:0:FCT:22: peer identifier IPV4_ADDR 172.16.200.242
ike V=root:0:FCT:22: auth verify done
ike V=root:0:FCT:22: responder AUTH continuation
ike V=root:0:FCT:22: authentication succeeded
ike V=root:0:FCT:22: EMS SN check passed
ike V=root:0:FCT:22: EMS ZTNA tags check success ZTNA_all_registered_clients
ike V=root:0:FCT:22: responder creating new child
```

The following tunnel output indicates a dial-up tunnel has been established:

```
# diagnose vpn ike gateway list
vd: root/0
name: dialup_0
version: 2
interface: port1 9
addr: 172.16.200.4:500 -> 172.16.200.242:500
tun_id: 10.212.134.200/::10.0.0.5
remote_location: 0.0.0.0
network-id: 0
transport: UDP
created: 34s ago
eap-user: userc
2FA: no
peer-id: 172.16.200.242
peer-id-auth: no
FortiClient UID: 6108A9179A5C40D7BD57504E15114C1F
assigned IPv4 address: 10.212.134.200/255.255.255.255
pending-queue: 0
PPK: no
IKE SA: created 1/1
                     established 1/1
                                      time 10/10/10 ms
IPsec SA: created 1/1
                       established 1/1
                                        time 0/0/0 ms
…
# diagnose vpn tunnel list
list all ipsec tunnel in vd 0
------------------------------------------------------
name=dialup ver=2 serial=1 172.16.200.4:0->0.0.0.0:0 nexthop= tun_id=10.0.0.1 tun_id6=::10.0.0.1
status=up dst_mtu=0 weight=1
bound_if=9 real_if=0 lgwy=static/1 tun=intf mode=dialup/2 encap=none/552 options[0228]=npu frag-
rfc
     role=primary accept_traffic=1 overlay_id
=0
proxyid_num=0 child_num=1 refcnt=3 ilast=42978277 olast=42978277 ad=/0
stat: rxp=1290 txp=40 rxb=65588 txb=34472
dpd: mode=on-demand on=0 status=ok idle=20000ms retry=3 count=0 seqno=0
natt: mode=none draft=0 interval=0 remote_port=0
fec: egress=0 ingress=0
------------------------------------------------------
name=dialup_0 ver=2 serial=5 172.16.200.4:0->172.16.200.242:0 nexthop=172.16.200.242 tun_
id=10.212.134.200 tun_id6=::10.0.0.5 status=up dst_mtu=1
500 weight=1
bound_if=9 real_if=9 lgwy=static/1 tun=intf mode=dial_inst/3 encap=none/74408 options[122a8]=npu
rgwy-chg frag-rfc
                   run_state=0 role=primary
accept_traffic=1 overlay_id=0
parent=dialup index=0
…
```

<!-- page 3588 -->
In the scenario where a client without a matching tag tries to establish a tunnel, the following debug information indicates that the tunnel cannot match the remote IP of the client.

```
ike V=root:0:FCT:23: responder received AUTH msg
ike V=root:0:FCT:23: peer identifier IPV4_ADDR 172.16.200.242
ike V=root:0:FCT:23: auth verify done
ike V=root:0:FCT:23: responder AUTH continuation
ike V=root:0:FCT:23: authentication succeeded
ike V=root:0:FCT:23: EMS SN check passed
ike V=root:0:FCT:23: EMS ZTNA tags check failure, abort
ike V=root:FCT Negotiate SA Error: EMS ZTNA tags check failed
ike V=root:0:FCT:23: sending IKE_AUTH ZTNA TAGS check failure notification response
```

<!-- page 3589 -->
### Example 2: EMS unreachable

In this example, FortiClient EMS is configured to use ZTNA token, which enables FortiClient to send security posture tags in JWT format.

A remote employee connects to the FortiGate VPN gateway while the FortiClient EMS connection is temporarily unavailable. FortiGate falls back to verifying the JWT security posture tag and allows the VPN connection to be established.

This example includes the following sections:

- Configuring FortiClient EMS on page 3589

- Configuring FortiGate on page 3590

- Verifying on page 3591

### Configuring FortiClient EMS

**To configure FortiClient EMS:**

**1.** On FortiClient EMS, go to *System Settings > EMS Settings*, and enable *Enable ZTNA Token*. **2.** Set the *ZTNA Token Timeout* and interval time.

**3.** Go to *Endpoints Profiles > Remote Access*, and edit a Remote Access profile.

<!-- page 3590 -->

**4.** Under *General*, enable *Enable Secure Remote Access*.

**5.** Under *VPN Tunnels*, add or edit a tunnel. **6.** In *Advanced Settings*, select the security posture tags. **7.** Save the profile and push to FortiClient endpoints.

### Configuring FortiGate

These steps assume FortiClient EMS fabric settings are already configured, and security posture tags have been synchronized to the FortiGate.

**To configure the VPN tunnel on FortiGate:**

**1.** On FortiGate, configure VPN phase1. Enable `remote-gw-match-ztna` and choose your ZTNA tags:

```
config vpn ipsec phase1-interface
    edit "FCT_EMS_TAG_ph2"
        set type dynamic
        set interface "vlan160"
        set ike-version 2
        set peertype any
        set net-device disable
        set mode-cfg enable
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set dpd on-idle
        set dhgrp 20 21
        set eap enable
        set eap-identity send-request
        set authusrgrp "local_group"
        set ems-sn-check enable
        set remote-gw-match ztna
        set ipv4-start-ip 10.139.1.2
        set ipv4-end-ip 10.139.1.20
        set dns-mode auto
        set ipv4-split-include "all"
        set save-password enable
        set psksecret <password>
        set dpd-retryinterval 60
        set remote-gw-ztna-tags "EMS3_ZTNA_a"
    next
end
```

<!-- page 3591 -->
**2.** Configure VPN phase2:

```
config vpn ipsec phase2-interface
    edit "FCT_EMS_TAG_ph2"
        set phase1name "FCT_EMS_TAG_ph2"
        set proposal aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305
        set dhgrp 20 21
    next
end
```

**3.** Configure a firewall policy:

```
config firewall policy
    edit 14
        set name "FCT_EMS_TAG_ph2"
        set srcintf "FCT_EMS_TAG_ph2"
        set dstintf "mgmt1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set nat enable
    next
end
```

### Verifying

**To verify:**

**1.** Initiate a VPN connection from the remote FortiClient endpoint while the EMS connection failed. **2.** During the VPN negotiation, use these commands to view the real-time debugs:

```
# diagnose debug application ike -1
# diagnose debug enable
ike V=root:0: udp comes 10.160.1.197:55846->10.160.1.1:4500,ifindex=1123,vrf=0,len=466....
…
ike V=root:0:FCT_EMS_TAG_ph2:FCT_EMS_TAG_ph2: created connection: 0x55e62c7d8a50 1123
10.160.1.1->10.160.1.197:55846.
,,,
ike V=root:0:FCT_EMS_TAG_ph2:40481: responder received AUTH msg
ike V=root:0:FCT_EMS_TAG_ph2:40481: processing notify type INITIAL_CONTACT
ike V=root:0:FCT_EMS_TAG_ph2:40481: peer identifier IPV4_ADDR 10.160.1.197
ike V=root:0:FCT_EMS_TAG_ph2:40481: eap-peer=yes
ike V=root:0:FCT_EMS_TAG_ph2:40481: re-validate gw ID
ike V=root:0:FCT_EMS_TAG_ph2:40481: gw validation OK
ike V=root:0:FCT_EMS_TAG_ph2:40481: responder preparing EAP identity request
…
ike V=root:0:FCT_EMS_TAG_ph2:40481: authentication succeeded
ike V=root:0:FCT_EMS_TAG_ph2:40481: processing notify type FORTICLIENT_CONNECT
ike V=root:0:FCT_EMS_TAG_ph2:40481: received FCT data len = 309, data = 'VER=1
FCTVER=7.4.5.1949
UID=F8A6AFF3531843B4972CBDBEEEB30E3C
IP=10.160.1.197
MAC=00-0c-29-2c-4d-d7;00-0c-29-2c-4d-e1;00-0c-29-2c-4d-eb;
HOST=DESKTOP-EMS-TAG-PH2
USER=tester
OSVER=Microsoft Windows 8.0 , 64-bit (build 9200)
REG_STATUS=0
EMSSN=FCTEMS8826000120
EMSID=00000000000000000000000000000000
FCTTAGS=1
```

<!-- page 3592 -->
The tag `FCTTAGS=1` indicates that FortiClient has JWT enabled and is sending security posture tags to FortiGate directly.

```
ike V=root:0:FCT_EMS_TAG_ph2:40481: received FCT-UID : F8A6AFF3531843B4972CBDBEEEB30E3C
…
ike V=root:0:FCT_EMS_TAG_ph2_0:40481: processing notify type ZTNA_TAG
```

This indicates FortiClient JWT has been received by the FortiGate:

```
...
ike V=root:0:FCT_EMS_TAG_ph2_0:40481: received ZTNA tags update token (len=791)
data=eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9.eyJlbmRwb2ludCI6eyJ1aWQiOiJGOEE2QUZGMzUzMTg0M0I0OTcy
Q0JEQkVFRUIzMEUzQyIsInRhZ3MiOlt7Im5hbWUiOiJhIiwidHlwZSI6MSwibGV2bCI6bnVsbH0seyJuYW1lIjoiYWxsX3
JlZ2lzdGVyZWRfY2xpZW50cyIsInR5cGUiOjEsImxldmwiOm51bGx9LHsibmFtZSI6IkxvdyIsInR5cGUiOjMsImxldmwi
Om51bGx9XSwibndpZnMiOm51bGwsInp0bmFfY2VydF9zbiI6IkIwOUQ5NzE3ODEyMUI1ODhFRDMwNTUxMzc1Nzc1MjJDN0
I2ODlCNzkiLCJvd25lciI6bnVsbH0sImV4cCI6MTc2OTc2MTM4NywiaWF0IjoxNzY5NzU3Nzg3fQ.GT4B2wuDJcVKn1LCb
6UW1by0pXxvW5vdQD2DzvCmRxODoy-gk9-XKaXZtvlRyFVAVG6BGDOZR0UIW--
Eduhps4zCr0PdQhy2cFnhsKu7tygdxSEEHpm_ESXi6t3EcIbxPb5y4xQflb1ny4TscB-OVN68pXT_
BwgfuszBcYON2ZzgEiRbcJmfwzAkmjThfHik59EZBOOC_lQv1pkQ3-
IQHJVSq0QhBIPx8seYhSIMtto9vJwIEciaZ8DPGbHtJ1WlOtm7SKbkoIDer4xSDVhKO03McJ0hlxFQpjc7AufONrN1jbgW
3ydJJ03u3tQHbWETufayz3-eN9GlufTpidUBgQ
ike V=root:0:FCT_EMS_TAG_ph2_0: EMS ZTNA token tags check success ZTNA_a
ike V=root:0:FCT_EMS_TAG_ph2_0:40481: send EMS_ZTNA_TAGS_CHECK_SUCCESS
```

This indicates the JWT security posture tags have been validated. **3.** Verify the VPN is established:

<!-- page 3593 -->

```
# diagnose vpn ike gateway list name FCT_EMS_TAG_ph2_0
vd: root/0
name: FCT_EMS_TAG_ph2_0
version: 2
interface: vlan160 1123
addr: 10.160.1.1:4500 -> 10.160.1.197:55846
tun_id: 10.139.1.2/::10.0.0.183
remote_location: 0.0.0.0
network-id: 0
transport: UDP
created: 39081s ago
eap-user: u1
2FA: no
peer-id: 10.160.1.197
peer-id-auth: no
FortiClient UID: F8A6AFF3531843B4972CBDBEEEB30E3C
assigned IPv4 address: 10.139.1.2/255.255.255.255
nat: me peer
pending-queue: 0
PPK: no
IKE SA: created 1/1
                     established 1/1
                                      time 20/20/20 ms
IPsec SA: created 1/2
                       established 1/2
                                        time 0/0/0 ms
  id/spi: 40481 db9b0112a09c6850/ac673ffc75f4cdca
  direction: responder
  status: established 39081-39081s ago = 20ms
...
# diagnose vpn tunnel list name FCT_EMS_TAG_ph2_0
list ipsec tunnel by names in vd 0
------------------------------------------------------
name=FCT_EMS_TAG_ph2_0 ver=2 serial=196 10.160.1.1:4500->10.160.1.197:55846 nexthop=0.0.0.0
tun_id=10.139.1.2 tun_id6=::10.0.0.183 status=up dst_mtu=1500 weight=1 country=ZZ
bound_if=1123 real_if=1123 lgwy=static/1 tun=intf mode=dial_inst/3 encap=none options
[0x23a8]=npu rgwy-chg rport-chg frag-rfc
                                          run_state=0 role=sync-primary accept_traffic=1
overlay_id=0
parent=FCT_EMS_TAG_ph2 index=0
proxyid_num=1 child_num=0 refcnt=7 ilast=15 olast=15 ad=/0
stat: rxp=11054 txp=11874 rxb=3338588 txb=4823896
dpd: mode=on-idle on=1 status=ok idle=60000ms retry=3 count=0 seqno=2
natt: mode=keepalive draft=0 interval=10 remote_port=55846
fec: egress=0 ingress=0
proxyid=FCT_EMS_TAG_ph2 proto=0 sa=1 ref=4 serial=1 add-route
```
