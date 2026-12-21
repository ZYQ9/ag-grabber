---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "IPsec VPN"
title: "Remote access"
pages: [2855, 3006]
---

# Remote access

<!-- page 2855 -->

Remote access lets users connect to the Internet using a dialup connection over traditional POTS or ISDN telephone lines. Virtual private network (VPN) protocols are used to secure these private connections.

The following topics provide instructions on configuring remote access:

- FortiGate as dialup client on page 2856

- FortiClient as dialup client on page 2865

- Configure FortiClient SIA for IPsec VPN tunnels on page 2873

- Add FortiToken multi-factor authentication on page 2883

- Add LDAP user authentication on page 2884

- iOS device as dialup client on page 2885

- IKE Mode Config clients on page 2892

- L2TP over IPsec on page 2898

- Tunneled Internet browsing on page 2902

- Dialup IPsec VPN with certificate authentication on page 2909

- SAML-based authentication for FortiClient remote access VPNs on page 2918

- Restricting VPN access to rogue/non-compliant devices with Security Fabric

- Enhancing IPsec security using EMS SN verification on page 2941

- IPsec split DNS on page 2941

- Dialup IPsec VPN using custom TCP port on page 2942

- IPsec DNS suffix on page 2953

- SSL VPN to dial-up VPN migration on page 2955

- SSL VPN tunnel mode to IPsec VPN migration on page 2955

- LDAP authentication with IKEv2 using UDP or TCP as transport on page 2979

- Using single or multiple user groups for user authentication on page 2992

- Enforcing security posture tag match before dial-up IPsec VPN connection on page 2994

- IPsec IKEv2 VPN 2FA with EAP and certificate authentication on page 3001

<!-- page 2856 -->

## FortiGate as dialup client

A FortiGate configured as a dial-up client initiates an IPsec VPN connection to a remote IPsec VPN server or IPsec VPN hub (like another FortiGate or a third-party gateway) while using a dynamically assigned WAN IP address. Unlike traditional site-to-site VPNs that require static public IP addresses on both endpoints, the dial-up client relies on dynamic IP allocation, such as through DHCP, making it useful in networks with no static IP availability. It is also suitable for environments where the client FortiGate is located behind a NAT device.

The dial-up VPN significantly reduces configuration complexity and overhead when deploying new branches. Because the IPsec VPN server or IPsec VPN hub is preconfigured to accept dynamic IPsec connections, there is no need to reconfigure it for each new branch FortiGate deployment. This makes scaling easier, allowing organizations to add new sites without delays.

In this example, users in the Branch LAN subnet require connectivity with the HQ DMZ subnet to access servers with IPsec VPN. The IP address of the Branch's Internet (port1) interface is assigned dynamically using DHCP.

The Branch FortiGate is configured as a dialup VPN client to authenticate and connect to the HQ FortiGate. For mutual authentication, a pre-shared key is used.

After the IPsec VPN tunnel is successfully established, PC1 (192.168.111.101) can ping the Finance server (10.100.99.101).

**To configure the HQ FortiGate as an IPsec VPN dialup server using the VPN Wizard:**

**1.** Go to *VPN > VPN Wizard*. **2.** Enter a name for the VPN in the *Tunnel name* field. In this example, *vpn-server* **3.** Set *Select a template* to *Site to Site*. **4.** Click *Begin*. **5.** Configure the *VPN tunnel* settings:

| **Field** | **Value** |
|---|---|
| Authentication method | *Pre-shared key* |
| Pre-shared key | Enter a suitable key. The same pre-shared key must be configured on the Branch FortiGate. |
| IKE | *Version 1* |
| NAT traversal | *Enable* Set *Keepalive frequency* to *10*. |

**6.** Click *Next*. **7.** Configure the *Remote site* settings:

<!-- page 2857 -->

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

**10.** Click *Next*. **11.** Review the configuration and, if everything is correct, click *Submit*. The *vpn-server* IPsec tunnel is configured by the wizard and is visible under *VPN > VPN Tunnels*.

**To configure Branch FortiGate as IPsec VPN dialup client using the VPN Wizard:**

**1.** Go to *VPN > VPN Wizard*. **2.** Enter a name for the VPN in the *Tunnel name* field. In this example, *vpn-client* **3.** Set *Select a template* to *Site to Site*. **4.** Click *Begin*. **5.** Configure the *VPN tunnel* settings:

| **Field** | **Value** |
|---|---|
| Authentication method | *Pre-shared key* |
| Pre-shared key | Enter a suitable key. The same pre-shared key must be configured on the HQ FortiGate. |
| IKE | *Version 1* |
| NAT traversal | *Enable* Set *Keepalive frequency* to *10*. |

**6.** Click *Next*. **7.** Configure the *Remote site* settings:

<!-- page 2858 -->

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
| Local subnets that can access VPN | This field automatically uses the IP address related to the selected local interface. In this example, 192.168.11.0/24 |
| Allow remote site's internet traffic through this device | Disabled |

**10.** Click *Next*. **11.** Review the configuration and, if everything is correct, click *Submit*. The *vpn-client* IPsec tunnel is configured by the wizard and is visible under *VPN > VPN Tunnels*.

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

<!-- page 2859 -->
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

**3.** Configure the DMZ interface.

```
config system interface
    edit "port2"
        set vdom "root"
        set alias "DMZ"
        set ip 10.100.99.1 255.255.255.0
    next
end
```

**4.** Configure the IPsec phase1-interface.

```
config vpn ipsec phase1-interface
    edit "vpn-server"
        set type dynamic
        set interface "port1"
        set peertype any
        set net-device disable
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set psksecret ****
    next
end
```

**5.** Configure the IPsec phase2-interface.

```
config vpn ipsec phase2-interface
    edit "vpn-server"
        set phase1name "vpn-server"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm
chacha20poly1305
        set src-addr-type name
        set dst-addr-type name
        set src-name "HQ Server DMZ"
        set dst-name "Branch LAN"
    next
end
```

<!-- page 2860 -->
**6.** Configure two firewall policies to allow the Branch LAN users to access the HQ DMZ subnet over the IPsec tunnel and vice versa:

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

<!-- page 2861 -->
Setting `allow-routing` to `enable` is optional. It allows address objects to be directly referenced when defining static routes. When this setting is disabled, administrators must manually specify subnets instead of using address objects for static route configuration. Enabling this option streamlines route management and ensures consistency by leveraging predefined address objects. **3.** Configure the LAN interface.

```
config system interface
    edit "port4"
        set vdom "root"
        set alias "LAN"
        set ip 192.168.111.0 255.255.255.0
    next
end
```

**4.** Configure the IPsec phase1-interface.

```
config vpn ipsec phase1-interface
    edit "vpn-client"
        set interface "port1"
        set peertype any
        set net-device disable
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set remote-gw 203.0.113.249
        set psksecret ****
    next
end
```

**5.** Configure the IPsec phase2-interface.

```
config vpn ipsec phase2-interface
    edit "vpn-client"
        set phase1name "vpn-client"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm
chacha20poly1305
        set src-addr-type name
        set dst-addr-type name
        set src-name "Branch LAN"
        set dst-name "HQ Server DMZ"
    next
end
```

**6.** Configure the static routes on the Branch to route traffic from the LAN subnet to the DMZ subnet. The blackhole route is important to ensure that IPsec traffic does not match the default route when the IPsec tunnel is down.

<!-- page 2862 -->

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

**7.** Configure two firewall policies to allow the Branch LAN users to access the HQ DMZ subnet over the IPsec tunnel and vice versa:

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

**1.** On the Branch FortiGate, go to *Dashboard > Network* and expand the *IPsec* widget. **2.** Find the new tunnel and check the statuses of the *Phase 1* and *Phase 2* selectors. **3.** If the Phase 2 selector is not up, click on the tunnel, and select *Bring Up > All Phase 2 Selectors*.

**To verify the tunnel status in the CLI:**

**1.** Verify the IPsec Phase 1 tunnel status on either the Branch or HQ:

```
Branch # diagnose vpn ike gateway list name vpn-client
vd: root/0
name: vpn-client
version: 1
interface: port1 3
addr: 198.51.100.41:4500 -> 203.0.113.249:4500
tun_id: 203.0.113.249/::203.0.113.249
remote_location: 0.0.0.0
network-id: 0
transport: UDP
created: 84005s ago
peer-id: 198.51.100.41
peer-id-auth: no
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
  peer-id: 10.100.66.99
```

<!-- page 2863 -->
Note that the IPsec tunnel is established using port 4500 due to NAT Traversal (NAT-T) detection, and the Branch FortiGate acts as the initiator, thus functioning as IPsec VPN dialup client. **2.** Verify the IPsec Phase 2 tunnel status on either the Branch or HQ:

```
Branch # diagnose vpn tunnel list name vpn-client
list all ipsec tunnel in vd 0
------------------------------------------------------
name=vpn-client ver=1 serial=1 198.51.100.41:4500->203.0.113.249:4500 nexthop=203.0.113.1 tun_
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
       seqno=1 esn=0 replaywin_lastseq=00000000 qat=0 rekey=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=42903/43200
  dec: spi=91413880 esp=aes key=16 b8e635145e5ce33fa595c4eba51cabec
       ah=sha1 key=20 148ff3db0deeeb9458fabc072d1ba7ea60500af2
  enc: spi=ae79c01d esp=aes key=16 c95b50e5a29e404813ccd947400c89a6
       ah=sha1 key=20 91e76f45e7c1970c9476c886a9d394b4cffdd863
  dec:pkts/bytes=0/0, enc:pkts/bytes=0/0
  npu_flag=00 npu_rgwy=203.0.113.249 npu_lgwy=198.51.100.41 npu_selid=0 dec_npuid=0 enc_
npuid=0
```

<!-- page 2864 -->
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

To make sure that the logs are collected and shown under *Forward Traffic*, set *Log* *Allowed Traffic* to *All Sessions* in the corresponding firewall policy configured under *Policy & Objects > Firewall Policy*.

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

<!-- page 2865 -->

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

For more information, see Performing a sniffer trace or packet capture on page 4808. **3.** Optionally, run real time IKE debug using appropriate filters for troubleshooting if the IPsec tunnel does not come up:

```
Branch # diagnose vpn ike log filter rem-addr4 203.0.113.249
Branch # diagnose debug application ike -1
Branch # diagnose debug enable
```

For more information, see VPN IPsec troubleshooting on page 3193.

## FortiClient as dialup client

When FortiGate is configured as a dial-up VPN server, remote FortiClient users with dynamic or unknown IP addresses can establish secure connections over the Internet to access private resources protected by FortiGate.

This topic demonstrates using the *Remote Access* template to configure FortiClient as a dialup client. The FortiClient *Secure Internet Access (SIA)* template for the *VPN Wizard* also enables the GUI configuration of a remote access IPsec VPN to ensure all FortiClient traffic is routed through the FortiGate IPsec VPN tunnel for security inspection. For more information, see Configure FortiClient SIA for IPsec VPN tunnels on page 2873.

### Example

In this example, the FortiGate protects a local network (10.10.111.0/24) that a remote FortiClient user needs to securely access over the Internet using a VPN connection. The FortiGate is configured as a dialup VPN server on wan1, and the FortiClient is the dialup IPsec VPN client.

This example uses IKE version 1. For remote user authentication, a local user is configured to be a part of a local user group on the FortiGate. After completing the initial tunnel configuration using VPN Wizard, the VPN mode is switched to use Aggressive mode so that the FortiGate can utilize Peer IDs for selecting a specific IPsec tunnel when multiple dial-up IPsec tunnels are configured on the same WAN interface.

<!-- page 2866 -->

In IKE version 1 Aggressive mode, FortiGate utilizes peer IDs as unique identifiers to distinguish and manage multiple dialup tunnels configured on the same WAN interface. During the IPsec negotiation process, FortiClient transmits its configured Local ID, which FortiGate matches against the defined peer IDs to identify the appropriate tunnel. The local ID configured on FortiClient must align with the corresponding peer ID set on FortiGate to successfully establish an IPsec tunnel.

Starting with FortiClient 7.4.4, IKEv1 is no longer supported on the client. Therefore, plan accordingly when choosing your IKE version. Use IKEv2 if you plan on deploying FortiClient 7.4.4 and later. Also, FortiClient 7.4.4 does not support IPv6. Use FortiClient 7.4.6 or later.

**To configure IPsec VPN with FortiClient as the dialup client in the GUI:**

**1.** Configure a local user: **a.** Go to *User & Authentication > User Definition* and click *Create New*. **b.** Set the *User Type* to *Local User*, then click *Next*. **c.** Set the *Login Credentials*, then click *Next*:

- *Username*: *vpnuser1*

- *Password*: Enter a suitable password **d.** Disable *Two-factor Authentication*, then click *Next*. **e.** Set *User Account Status* to *Enabled* and disable *User Group*, then click *Submit*. **2.** Configure a local user group: **a.** Go to *User & Authentication > User Groups* and click *Create New*. **b.** Configure the following:

| **Field** | **Value** |
|---|---|
| Name | *vpngroup* |
| Type | *Firewall* |
| Members | *vpnuser1* |

**c.** Click *OK*. For other types of authentication, such as LDAP, PKI, or SAML, see User & Authentication on page 3342. **3.** Go to *VPN > VPN Wizard*. **4.** Enter a name for the VPN in the *Tunnel name* field. In this example, *for_client* **5.** Set *Select a template* to *Remote Access*. **6.** Click *Begin*. **7.** Configure the *VPN tunnel* settings:

| **Field** | **Value** |
|---|---|
| VPN client type | *FortiClient* |
| Authentication method | *Pre-shared key* |
| **Field** | **Value** |
| Pre-shared key | Enter a suitable key. The same pre-shared key is used by the remote user on the FortiClient to connect to the dialup VPN. |
| IKE | *Version 1* |
| NAT traversal | *Enable* Set *Keepalive frequency* to *10*. |
| User authentication method | *Phase 1 interface* Select *vpngroup* from the drop-down list. Optionally, if you have multiple user groups configured, select *Inherit* *from policy* and then specify the groups. See Using single or multiple user groups for user authentication on page 2992 for details. |
| DNS Server | *Use System DNS* |
| Enable IPv4 Split Tunnel | Enable |

<!-- page 2867 -->

**8.** Click *Next*. **9.** Configure the *Remote Endpoint* settings:

| **Field** | **Value** |
|---|---|
| Addresses to assign to connected endpoints | *10.10.2.1-10.10.2.200* |
| Subnet for connected endpoints | *255.255.255.255* |
| Security posture gateway matching | Disable |
| EMS SN verification | Disable |
| Save password | Enable |
| Auto Connect | Disable |
| Always up (keep alive) | Disable |

**10.** Click *Next*. **11.** Configure the *Local FortiGate* settings:

| **Field** | **Value** |
|---|---|
| Incoming interface that binds to tunnel | *wan1* Disable *Create and add interface to zone*. |
| Local interface | *lan* |
| Local address | *local_network* Click + to create a new address object with *Type* set to *Subnet* and *IP/Netmask* set to *10.10.111.0/24*, if not already configured. |

<!-- page 2868 -->

**12.** Click *Next*. **13.** Review the configuration and, if everything is correct, click *Submit*. **14.** Go to *VPN > VPN Tunnels* and edit the *for_client* VPN. **15.** On the *Tunnel Settings* tab, under *Authentication*, set *Accepted peer ID* to *Specific peer ID*. **16.** Set *Peer ID* to *dialup1*. **17.** Click *OK*.

The DNS suffix can be configured in the phase 1 configuration using the command `set` `domain <string>` .This feature is available only in IKE version 1 and requires enabling unity-support using in the Phase 1 configuration. See IPsec DNS suffix on page 2953 for more information.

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

<!-- page 2869 -->
**4.** Configure the WAN interface. The WAN interface is the interface connected to the ISP. It can be configured in static mode (as shown here), DHCP, or PPPoE mode. It is recommended to configure it with a static IP address to ensure that the IPsec VPN configuration on the on the FortiClient stays unchanged if the WAN IP changes on the FortiGate. The IPsec tunnel is established over the WAN interface.

```
config system interface
    edit "wan1"
        set vdom "root"
        set ip 203.0.113.123 255.255.255.0
    next
end
```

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
    edit "for_client"
        set type dynamic
        set interface "wan1"
        set mode aggressive
        set peertype one
        set peerid "dialup1"
        set net-device enable
        set mode-cfg enable
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set dpd on-demand
        set dpd-retryinterval 20
        set xauthtype auto
        set authusrgrp "vpngroup"
        set assign-ip-from name
        set ipv4-name "client_range"
        set dns-mode auto
        set ipv4-split-include "local_network"
        set save-password enable
        set psksecret *****
    next
end
```

<!-- page 2870 -->
**7.** Configure the IPsec phase2-interface:

```
config vpn ipsec phase2-interface
    edit "for_client"
        set phase1name "for_client"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm
chacha20poly1305
    next
end
```

**8.** Configure a firewall policy to allow client traffic flow over the IPsec VPN tunnel to the FortiGate’s lan interface:

```
config firewall policy
    edit 1
        set name "inbound"
        set srcintf "for_client"
        set dstintf "lan"
        set srcaddr "client_range"
        set dstaddr "local_network"
        set action accept
        set schedule "always"
        set service "ALL"
    next
end
```

One or more user groups for user authentication can be configured under a single IPsec VPN tunnel. See Using single or multiple user groups for user authentication on page 2992 for details.

**To configure FortiClient:**

**1.** In FortiClient, go to *Remote Access* and click *Add a new connection*. **2.** Set *VPN* to *IPsec VPN* and specify a *Connection Name*. **3.** Set *Remote Gateway* to the FortiGate wan1 IP address. **4.** Set *Authentication Method* to *Pre-Shared Key* and enter the key. **5.** Expand *Advanced Settings > Phase 1* and set *Local ID* to *dialup1*. **6.** Configure the remaining settings as needed, then click *Save*. **7.** Go to the *Remote Access* tab, select the VPN, enter the username and password, then click*Connect*.

To establish an IPsec tunnel, the Phase 1 and Phase 2 configurations of the dial-up IPsec VPN on FortiGate must precisely match the corresponding settings on FortiClient.

<!-- page 2871 -->

**To verify the tunnel status in the GUI:**

**1.** On the FortiGate, go to *Dashboard > Network* and expand the *IPsec* widget. **2.** Find the new tunnel, *for_client_0* in this example, and check the statuses of the *Phase 1* and *Phase 2* selectors.

Successfully established dialup IPsec VPN tunnels are displayed using a parent name followed by an index, creating a structured and organized association with the parent tunnel. For example, the parent name *for_client* results in tunnel names such as *for_client_0*, *for_client_1*, and so on.

**3.** Hover the cursor over the tunnel name to see additional details.

**To verify the tunnel status in the CLI:**

**1.** Verify the IPsec Phase 1 tunnel status on the FortiGate:

```
FortiGate# diagnose vpn ike gateway list name for_client_0
vd: root/0
name: for_client_0
version: 1
interface: wan1 15
addr: 203.0.113.123:4500 ->198.51.100.254:64916
created: 37s ago
xauth-user: vpnuser1
assigned IPv4 address: 10.10.2.1/255.255.255.255
nat: me peer
IKE SA: created 1/1 established 1/1 time 10/10/10 ms
IPsec SA: created 1/1 established 1/1 time 0/0/0 ms
  id/spi: 1 b40a32d878d5e262/8bba553563a498f4
  direction: responder
  status: established 37-37s ago = 10ms
  proposal: aes256-sha256
  key: f4ad7ec3a4fcfd09-787e2e9b7bceb9a7-0dfa183240d838ba-41539863e5378381
  lifetime/rekey: 86400/86092
  DPD sent/recv: 00000000/00000a0e
```

Note that FortiGate acts as the responder, establishes the IPsec tunnel with remote FortiClient user with IP 198.51.100.254 over UDP NAT-T port 4500 on its wan1 interface, and dynamically assigns a VPN IP of 10.10.2.1 to FortiClient endpoint. The authenticated username is also displayed in `xauth-user` field. **2.** Verify the IPsec Phase 2 tunnel status on the FortiGate:

```
FortiGate # diagnose vpn tunnel list name for_client_0
list all ipsec tunnel in vd 0
------------------------------------------------------
name=for_client_0 ver=1 serial=3 203.0.113.123:4500->198.51.100.254:64916 tun_
id=198.51.100.254
bound_if=15 lgwy=static/1 tun=intf/0 mode=dial_inst/3 encap=none/984 options[03d8]=npucreate_
dev no-sysctlrgwy-chgrport-chg frag-rfcaccept_traffic=1
parent=for_client index=0
proxyid_num=1 child_num=0 refcnt=12 ilast=3 olast=3 ad=/0
stat: rxp=1 txp=0 rxb=16402 txb=0
dpd: mode=on-idle on=1 idle=20000ms retry=3 count=0 seqno=0
natt: mode=keepalive draft=32 interval=10 remote_port=64916
proxyid=for_client proto=0 sa=1 ref=2 serial=1 add-route
  src: 0:0.0.0.0-255.255.255.255:0
  dst: 0:10.10.2.1-10.10.2.1:0
  SA: ref=4 options=2a6 type=00 soft=0 mtu=1422 expire=42867/0B replaywin=2048
      seqno=1 esn=0 replaywin_lastseq=00000001 itn=0
  life: type=01 bytes=0/0 timeout=43189/43200
  dec: spi=36274d14 esp=aes key=16 e518b84b3c3b667b79f2e61c64a225a6
       ah=sha1 key=20 9cceaa544ed042fda800c4fe5d3fd9d8b811984a
  enc: spi=8b154deb esp=aes key=16 9d50f004b45c122e4e9fb7af085c457c
       ah=sha1 key=20 f1d90b2a311049e23be34967008239637b50a328
  dec:pkts/bytes=1/16330, enc:pkts/bytes=0/0
  npu_flag=02 npu_rgwy=198.51.100.254 npu_lgwy=203.0.113.123 npu_selid=0 dec_npuid=2 enc_
npuid=0
------------------------------------------------------
name=for_clientver=1 serial=2 203.0.113.123:0->0.0.0.0:0
bound_if=15 lgwy=static/1 tun=intf/0 mode=dialup/2 encap=none/536 options[0218]=npucreate_dev
frag-rfcaccept_traffic=1
proxyid_num=0 child_num=1 refcnt=11 ilast=350 olast=350 ad=/0
stat: rxp=0 txp=0 rxb=0 txb=0
dpd: mode=on-idle on=0 idle=20000ms retry=3 count=0 seqno=0
natt: mode=none draft=0 interval=0 remote_port=0
```

<!-- page 2872 -->
Note the decryption, encryption, and authentication keys negotiated in Phase 2 to protect subnets under the `src` and `dst` fields. FortiOS also automatically adds the dynamically assigned VPN IP of 10.10.2.1 to its traffic selectors for dialup tunnel for_client_0.

**To verify traffic through the IPsec tunnel:**

**1.** On the remote FortiClient user with IP 198.51.100.254, initiate ICMP traffic to a machine in the 10.10.111.0/24 network and verify that traffic goes through:

```
# ping 10.10.111.3
PING 10.10.111.3 (10.10.111.3) 56(84) bytes of data.
64 bytes from 10.10.111.3: icmp_seq=1 ttl=62 time=9.84 ms
64 bytes from 10.10.111.3: icmp_seq=2 ttl=62 time=0.808 ms
```

**2.** On FortiGate, run a sniffer trace for ICMP packets destined to 10.10.111.3:

```
  # diagnose sniffer packet any 'host 10.10.111.3’ 4 0 l
  Using Original Sniffing Mode
  interfaces=[any]
  filters=[host 10.10.111.3]
  2024-11-05 12:06:05.509711 for_client_0 in 10.10.2.1 -> 10.10.111.3: icmp: echo request
  2024-11-05 12:06:05.509791 lan out 10.10.2.1 -> 10.10.111.3: icmp: echo request
2024-11-05 12:06:05.518809 lan in 10.10.111.3 -> 10.10.2.1: icmp: echo reply
2024-11-05 12:06:05.518899 for_client_0 out 10.10.111.3 -> 10.10.2.1: icmp: echo reply
```

<!-- page 2873 -->
The ICMP request packets are received on for_client_0 tunnel interface and routed to the lan interface. ICMP reply packets are received on the lan interface and routed back out on for_client_0 tunnel interface. For more information, see Performing a sniffer trace or packet capture on page 4808. **3.** Optionally, run real time IKE debug using appropriate filters for troubleshooting if the IPsec tunnel does not come up:

```
FortiGate # diagnose vpn ike log filter rem-addr4 198.51.100.254
FortiGate # diagnose debug application ike -1
FortiGate # diagnose debug enable
```

For more information, see VPN IPsec troubleshooting on page 3193.

## Configure FortiClient SIA for IPsec VPN tunnels

The FortiClient *Secure Internet Access (SIA)* template for the *VPN Wizard* enables the configuration of a remote access IPsec VPN to ensure all FortiClient traffic is routed through the FortiGate IPsec VPN tunnel for security inspection. The template allows administrators to select the desired security profile, including certificate or deep inspection, and configure policies to block access to botnet and C&C servers. Additionally, it provides an option to allow remote VPN users access to specified local subnets and local interfaces.

Typical deployment scenarios can be broken down into these topologies:

In the first use case, port2 acts as the VPN Gateway interface as well as the shared WAN interface. Therefore, when VPN is established, a policy needs to be created to allow traffic from the VPN interface to port2.

In the second use case, port3 acts as a dedicated VPN Gateway interface. Traffic entering the VPN interface will egress on port2 which is the acting shared WAN.

The following example uses the second use case.

<!-- page 2874 -->

**To configure IPsec VPN with FortiClient as the dialup client in the GUI:**

**1.** Configure a user and user group: **a.** Go to *User & Authentication > User Definition* and create a user. See Users on page 3343 for different types of users. **b.** Go to *User & Authentication > User Groups* and create a user group with the new user added as a member. See User groups on page 3345. **2.** Go to *VPN > VPN Wizard* and configure the tunnel settings: **a.** Enter a VPN *Tunnel name*. **b.** For *Select a template*, select *FortiClient Secure Internet Access (SIA)*.

**c.** Click *Begin*. **3.** Configure the following *VPN tunnel* settings: **a.** Set *Authentication method* to *Pre-shared key*. **b.** Enter the *Pre-shared key*. **c.** Set *IKE* to *Version 2*. **d.** For *User authentication method*, select *Phase 1 interface*.

One or more user groups for user authentication can be configured under a single IPsec VPN tunnel. See Using single or multiple user groups for user authentication on page 2992 for details.

<!-- page 2875 -->

**e.** Click *Next*. **4.** Configure the following *Remote endpoint* settings: **a.** In *Addresses to assign to connected endpoints*, enter the client address range. **b.** Enter the *Subnet for connected endpoints*. **c.** Enable the *FortiClient settings*, as needed.

| **Field** | **Description** |
|---|---|
| Security posture gateway matching | A tunnel connection will only be established when the endpoint is matched by a security posture tag. See Enforcing security posture tag match before dial-up IPsec VPN connection on page 2994. |
| EMS SN verification | Enable/disable verification of EMS serial number. Requires both the FortiGate and FortiClient endpoints must be connected to the same FortiClient EMS. See Enhancing IPsec security using EMS SN verification on page 2941. |
| Save password | Enable/disable saving username and password on VPN clients. |
| Auto Connect | Enable/disable allowing the VPN client to bring up the tunnel when there is no traffic. |
| Always up (keep alive) | Enable/disable allowing the VPN client to keep the tunnel up when there is no traffic. |

<!-- page 2876 -->

**d.** Click *Next*. **5.** Configure the following *Local FortiGate* and *Secure Internet Access (SIA)* settings: **a.** From the *Incoming interface that binds to tunnel* dropdown list, select the port. This port may be your WAN interface, or a dedicated interface designated for establishing the IPsec tunnel on. **b.** Enable *Local subnets that remote endpoints can access*. **c.** Set the *Local interface* and *Local Address*. **d.** From the *Shared WAN* dropdown list, select WAN interface. This interface can also be the same interface used for establishing the IPsec tunnel if your internet access is through it. **e.** Enable the other *Secure Internet Access (SIA)* fields, as needed.

The *Block external feeds* field is an optional feature that allows you to block specific external feeds. After enabling the field, select an *Address External Feed* or *Dynamic Address* option to proceed.

**f.** Enable the required *Security Profiles*. These profiles protect the Internet traffic that is passing through the SIA connection.

<!-- page 2877 -->

**g.** Click *Next*. **6.** Click *Submit*.

<!-- page 2878 -->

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

<!-- page 2879 -->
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

<!-- page 2880 -->
One or more user groups for user authentication can be configured under a single IPsec VPN tunnel. See Using single or multiple user groups for user authentication on page 2992 for details.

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

<!-- page 2881 -->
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

<!-- page 2882 -->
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
       seqno=1 esn=0 replaywin_lastseq=00000003 qat=0 rekey=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=43186/43200
  dec: spi=731984eb esp=aes key=16 cff89f9d407cb6e89f385a3cc92d1d2f
       ah=sha1 key=20 aaa09fadca2939fab551eaf1a7c79889ec6f1fb5
  enc: spi=15ee0fee esp=aes key=16 73f1af3bebd239e395aa42fe7e6a9687
       ah=sha1 key=20 814b04456e1f04eb8c6fadd057b54baa3dab47fa
  dec:pkts/bytes=3/120, enc:pkts/bytes=0/0
  npu_flag=02 npu_rgwy=172.16.200.242 npu_lgwy=172.16.200.4 npu_selid=1 dec_npuid=1 enc_
npuid=0
```

<!-- page 2883 -->
## Add FortiToken multi-factor authentication

This configuration adds multi-factor authentication (MFA) to the FortiClient dialup VPN configuration (FortiClient as dialup client on page 2865). It uses one of the two free mobile FortiTokens that is already installed on the FortiGate.

For large number of users, it is recommended to use FortiAuthenticator for user and identity management. Also consider FortiIdentity Cloud for mass deployments of mobile tokens. FortiGates with FortiCare Premium or FortiCare Elite have 3 free seats to FortiIdentity Cloud. See FortiCloud Subscriptions for details.

**To configure MFA using the GUI:**

**1.** Edit the user: **a.** Go to *User & Authentication > User Definition* and edit local user *vpnuser1*. **b.** Enable *Two-factor Authentication*. **c.** For *Authentication Type*, click *FortiToken* and select one mobile *Token* from the list. **d.** Enter the user's *Email Address*. **e.** Enable *Send Activation Code* and select *Email*. **f.** Click *Next* and click *Submit*. **2.** Activate the mobile token. **a.** When a FortiToken is added to user *vpnuser1*, an email is sent to the user's email address. Follow the instructions to install your FortiToken mobile application on your device and activate your token.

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

<!-- page 2884 -->
**2.** Activate the mobile token. **a.** When a FortiToken is added to user *vpnuser1*, an email is sent to the user's email address. Follow the instructions to install your FortiToken mobile application on your device and activate your token.

## Add LDAP user authentication

This configuration adds LDAP user authentication to the FortiClient dialup VPN configuration (FortiClient as dialup client on page 2865). You must have already generated and exported a CA certificate from your AD server.

**To configure LDAP user authentication using the GUI:**

**1.** Import the CA certificate into FortiGate: **a.** Go to *System > Certificates*. If the *Certificates* option is not visible, enable it in *Feature Visibility*. See Feature visibility on page 4017 for details. **b.** Click *Import > CA Certificate*. **c.** Set *Type* to *File*. **d.** Click *Upload* then find and select the certificate file. **e.** Click *OK*. The CA certificate now appears in the list of *External CA Certificates*. In this example, it is called *CA_* *Cert_1*. **f.** Optionally, rename the system generated *CA_Cert_1* to something more descriptive:

```
config vpn certificate ca
    rename CA_Cert_1 to LDAPS-CA
end
```

**2.** Configure the LDAP user: **a.** Go to *User & Authentication > LDAP Servers* and click *Create New*. **b.** Set *Name* to *ldaps-server* and specify *Server IP/Name*. **c.** Specify *Common Name Identifier* and *Distinguished Name*. **d.** Set *Bind Type* to *Regular*. **e.** Specify *Username* and *Password*. **f.** Enable *Secure Connection* and set *Protocol* to *LDAPS*. **g.** For *Certificate*, select *LDAP server CA LDAPS-CA* from the list. **h.** Click *OK*. **3.** Add the LDAP user to the user group: **a.** Go to *User & Authentication > User Groups* and edit the *vpngroup* group. **b.** In *Remote Groups*, click *Add* to add the *ldaps-server* remote server. **c.** Click *OK*.

<!-- page 2885 -->

**To configure LDAP user authentication using the CLI:**

**1.** Import the CA certificate using the GUI. **2.** Configure the LDAP user:

```
config user ldap
    edit "ldaps-server"
        set server "172.20.120.161"
        set cnid "cn"
        set dn "cn=Users,dc=qa,dc=fortinet,dc=com"
        set type regular
        set username "CN=Administrator,cn=users,DC=qa,DC=fortinet,DC=com"
        set password **********
        set group-member-check group-object
        set secure ldaps
        set ca-cert "LDAPS-CA"
        set port 636
    next
end
```

**3.** Add the LDAP user to the user group:

```
config user group
    edit "vpngroup"
        append member "ldaps-server"
    next
end
```

## iOS device as dialup client

When FortiGate is configured as a dialup VPN server, Apple devices, such as iPhones or iPads, with dynamic or unknown IP addresses can establish secure connections over the Internet to access private resources protected by FortiGate.

In this example, the FortiGate protects a local network (10.10.111.0/24) that a remote user on an iOS device needs to securely access over the Internet using a VPN connection. The FortiGate is configured as a dialup VPN server on wan1, and the iOS device is the dial-up IPsec VPN client.

You can configure dialup IPsec VPN with an iOS device as the dialup client using the VPN Wizard in the GUI or the CLI.

This example shows VPN configurations in IKEv1. Starting with FortiClient 7.4.4, IKEv1 is no longer supported on the client. Therefore, plan accordingly when choosing your IKE version. Use IKEv2 if you plan on deploying FortiClient 7.4.4 and later.

<!-- page 2886 -->

**To configure IPsec VPN with an iOS device as the dialup client in the GUI:**

**1.** Configure a local user: **a.** Go to *User & Authentication > User Definition* and click *Create New*. **b.** Set the *User Type* to *Local User*, then click *Next*. **c.** Set the *Login Credentials*, then click *Next*:

- *Username*: *vpnuser1*

- *Password*: Enter a suitable password **d.** Disable *Two-factor Authentication*, then click *Next*. **e.** Set *User Account Status* to *Enabled* and disable *User Group*, then click *Submit*. **2.** Configure a local user group: **a.** Go to *User & Authentication > User Groups* and click *Create New*. **b.** Configure the following:

| **Field** | **Value** |
|---|---|
| Name | *vpngroup* |
| Type | *Firewall* |
| Members | *vpnuser1* |

**c.** Click *OK*. For other types of authentication, such as LDAP, PKI, or SAML, see User & Authentication on page 3342. **3.** Go to *VPN > VPN Wizard*. **4.** Enter a name for the VPN in the *Tunnel name* field. In this example, *ios_client* **5.** Set *Select a template* to *Remote Access*. **6.** Click *Begin*. **7.** Configure the *VPN tunnel* settings:

| **Field** | **Value** |
|---|---|
| VPN client type | *iOS* |
| Authentication method | *Pre-shared key* |
| Pre-shared key | Enter a suitable key. The same pre-shared key is used by the remote user on the iOS device to connect to the dialup VPN. |
| IKE | *Version 1* |
| NAT traversal | *Enable* Set *Keepalive frequency* to *10*. |
| User group | *vpngroup* |
| Require 'Group Name' on VPN client | Disable |
| DNS Server | *Use System DNS* |
| Enable IPv4 Split Tunnel | Enable |

<!-- page 2887 -->

**8.** Click *Next*. **9.** Configure the *Remote Endpoint* settings:

| **Field** | **Value** |
|---|---|
| Addresses to assign to connected endpoints | *10.10.2.1-10.10.2.200* |
| Subnet for connected endpoints | *255.255.255.255* |

**10.** Click *Next*. **11.** Configure the *Local FortiGate* settings:

| **Field** | **Value** |
|---|---|
| Incoming interface that binds to tunnel | *wan1* Disable *Create and add interface to zone*. |
| Local interface | *lan* |
| Local address | *local_network* Click + to create a new address object with *Type* set to *Subnet* and *IP/Netmask* set to *10.10.111.0/24*, if not already configured. |

**12.** Click *Next*. **13.** Review the configuration and, if everything is correct, click *Submit*. The IPsec VPN is configured and is visible on the *VPN > VPN Tunnels* page.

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

<!-- page 2888 -->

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
        set mode main
        set peertype any
        set net-device disable
        set mode-cfg enable
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set dpd on-demand
        set dpd-retryinterval 20
        set xauthtype auto
        set authusrgrp "vpngroup"
        set assign-ip-from name
        set ipv4-name "client_range"
        set dns-mode auto
        set ipv4-split-include "local_network"
        set save-password enable
        set psksecret *****
    next
end
```

<!-- page 2889 -->
**7.** Configure the IPsec phase2-interface:

```
config vpn ipsec phase2-interface
    edit "ios_client"
        set phase1name "ios_client"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm
chacha20poly1305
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

**To configure the iOS device:**

**1.** On the iOS device, go to *Settings > General > VPN & Device Management > VPN* and select *Add VPN* *Configuration*. **2.** Configure the following details:

<!-- page 2890 -->

| **Field** | **Value** |
|---|---|
| Type | *IPsec* |
| Description | Enter a suitable description. |
| Server | *203.0.113.249* (the wan1 IP address of the FortiGate the is configured as the IPsec VPN dialup server) |
| Account | *vpnuser1* (the local user configured on the FortiGate) |
| Password | Enter the password configured for the user. |
| Secret | Enter the pre-shared key that is configured on the FortiGate. |

**3.** Leave the remaining settings as their default values and press *Done*. **4.** Go to *Settings > General > VPN & Device Management > VPN* **5.** Highlight the IPsec VPN configuration (indicated by a checkmark) and press the *Not Connected* toggle to enable the VPN. **6.** If prompted, enter your user credentials. **7.** The *VPN Status* changes to *Connected* and a VPN icon appears at the top of the screen.

**To verify the tunnel status in the GUI:**

**1.** On the FortiGate, go to *Dashboard > Network* and expand the *IPsec* widget. **2.** Find the new tunnel, *ios_client_0* in this example, and check the statuses of the *Phase 1* and *Phase 2* selectors.

Successfully established dialup IPsec VPN tunnels are displayed using a parent name followed by an index, creating a structured and organized association with the parent tunnel. For example, the parent name *ios_client* results in tunnel names such as *ios_client_0*, *ios_client_1*, and so on.

**3.** Hover the cursor over the tunnel name to see additional details.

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

<!-- page 2891 -->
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
       seqno=1 esn=0 replaywin_lastseq=00000000 qat=0 rekey=0 hash_search_len=1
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

<!-- page 2892 -->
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

The ICMP request packets are received on ios_client_0 tunnel interface and routed to the lan interface. ICMP reply packets are received on the lan interface and routed back out on ios_client_0 tunnel interface. For more information, see Performing a sniffer trace or packet capture on page 4808. **3.** Optionally, run real time IKE debug using appropriate filters for troubleshooting if the IPsec tunnel does not come up:

```
FortiGate # diagnose vpn ike log filter rem-addr4 198.51.100.171
FortiGate # diagnose debug application ike -1
FortiGate # diagnose debug enable
```

For more information, see VPN IPsec troubleshooting on page 3193.

## IKE Mode Config clients

IKE Mode Config allows dialup VPN clients to obtain virtual IP address, network, and DNS configurations amongst others from the VPN server.

IKE Mode Config can configure the host IP address, domain, DNS addresses ,and WINS addresses. IPsec parameters such as gateway address, encryption, and authentication algorithms must be configured. Several network equipment vendors support IKE Mode Config.

<!-- page 2893 -->

An IKE Mode Config server or client is configured using `config vpn ipsec phase1-interface` and involves the following parameters:

| **Parameter** | **Description** |
|---|---|
| ike-version {1 \| 2} | IKE v1 is the default for FortiGate IPsec VPNs. IKE Mode Config is also compatible with IKE v2. |
| mode-cfg {enable \| disable} | Enable/disable IKE Mode Config. |
| type {static \| dynamic \| ddns} | If you set `type` to `dynamic`, an IKE Mode Config server is created. The other settings create an IKE Mode Config client. |
| assign-ip {enable \| disable} | Enable to request an IP address from the server. This configuration is for IKE Mode Config clients only. |
| interface <interface_name> | Specify the physical, aggregate, or VLAN interface to which the IPsec tunnel will be bound. |
| proposal <encryption_ combination> | The encryption and authentication settings that the client will accept. |
| ip-version {4 \| 6} | By default, IPsec VPNs use IPv4 addressing. |
| ipv4-split-include <string> ipv6-split-include <string> | Mode Config server configuration. Applicable to IKEv1 and IKEv2. Specify the firewall address or address group that represents the subnets that the clients will have access to. This information is sent to the clients so that default traffic should not flow over the IPsec tunnel except for the specified subnets. |
| split-include-service <string> | Mode Config server configuration. Applicable to IKEv1 and IKEv2. Specify the service or service group that represents the services that the clients will have access to. This information is sent to the clients so that default traffic should not flow over the IPsec tunnel except for the specified services. |
| ipv4-split-exclude <string> ipv6-split-exclude <string> | Specify the subnets that should not be accessed over the IPsec tunnel. This information is sent to the clients so that all default traffic should flow over the IPsec tunnel except for the specified subnets. See Split-exclude in IKEv1. |
| domain <string> | Allows the configuration of a DNS suffix and is available only in IKE v1. To enable this feature, unity-support must be enabled using the `set unity-` `support enable` command in the phase 1 configuration. A maximum of one DNS suffix can be specified per IPsec tunnel. |

### Creating an IKE Mode Config client

In this example, the FortiGate connects to a VPN gateway with a static IP address that can be reached through port 1. Only the port, gateway, and proposal information needs to be configured. All other configuration information will come from the IKE Mode Config server.

<!-- page 2894 -->

**To configure an IKE Mode Config client:**

```
config vpn ipsec phase1-interface
    edit vpn1
        set ip-version 4
        set type static
        set remote-gw <gw_address>
        set interface port1
        set proposal 3des-sha1 aes128-sha1
        set mode-cfg enable
        set assign-ip enable
    next
end
```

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

In this example, the FortiGate assigns IKE Mode Config clients addresses in the range of 10.11.101.160 -10.11.101.180. DNS and WINS server addresses are also provided. The public interface of the FortiGate unit is port1.

When IKE Mode-Configuration is enabled, multiple server IPs can be defined in IPsec phase 1.

The `ipv4-split-include` parameter specifies a firewall address (`OfficeLAN`), which represents the networks that the clients will have access to. This destination IP address information is sent to the clients.

**To configure an IKE Mode Config server:**

```
config vpn ipsec phase1-interface
    edit "vpn-p1"
        set type dynamic
        set interface "wan1"
        set xauthtype auto
        set mode aggressive
        set mode-cfg enable
        set proposal 3des-sha1 aes128-sha1
        set dpd disable
        set dhgrp 2
        set authusrgrp "FG-Group1"
        set ipv4-start-ip 10.10.10.10
        set ipv4-end-ip 10.10.10.20
        set ipv4-dns-server1 1.1.1.1
        set ipv4-dns-server2 2.2.2.2
        set ipv4-dns-server3 3.3.3.3
        set ipv4-wins-server1 4.4.4.4
        set ipv4-wins-server2 5.5.5.5
        set domain "fgt1c-domain"
        set banner "fgt111C-banner"
        set backup-gateway "100.100.100.1" "host1.com" "host2"
        set ipv4-split-include OfficeLAN
    next
end
```

<!-- page 2895 -->
### Assigning IP addresses

Once the basic configuration is enabled, you can configure IP address assignment for clients, as well as DNS and WINS server assignments. Usually you will want to assign IP addresses to clients. The easiest way is to assign addresses from a specific range, similar to a DHCP server.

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

### RADIUS server

If the client is authenticated by a RADIUS server, you can obtain the user’s IP address assignment from the Framed-IP-Address attribute. The user must be authenticated using XAuth.

<!-- page 2896 -->

The users must be authenticated by a RADIUS server and assigned to the FortiGate user group `<grp_name>`. Since the IP address is not static, type is set to dynamic and `mode-cfg` is enabled. With IKE Mode Config, compatible clients can configure themselves with settings provided by the FortiGate.

**To assign an IP from a RADIUS server:**

```
config vpn ipsec phase1-interface
    edit vpn1
        set type dynamic
        set mode-cfg enable
        set assign-ip enable
        set assign-ip-from usrgrp
        set xauthtype auto
        set authusrgrp <grp_name>
    next
end
```

### DHCP server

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

### Certificate groups

IKE certificate groups consisting of up to four RSA certificates can be used in IKE phase 1. Since CA and local certificates are global, the IKE daemon loads them once for all VDOMs and indexes them into trees based on subject and public key hash (for CA certificates), or certificate name (for local certificates). Certificates are linked together based on the issuer, and certificate chains are built by traversing these links. This reduces the need to keep multiple copies of certificates that could exist in multiple chains.

<!-- page 2897 -->

**To configure the IKE local ID:**

```
config vpn certificate local
    edit <name>
        set ike-localid <string>
        set ike-localid-type {asnldn | fqdn}
    next
end
```

### Split-exclude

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

DNS suffix configuration is natively supported for IKE version 1. Only one DNS suffix is configurable per IPsec tunnel. For IKE version 2, DNS suffix is supported when connecting from a Windows FortiClient running 7.4.4 or later. More than one DNS suffix can be configured per IPsec tunnel.

The configuration of a DNS suffix on an IPsec IKEv1 tunnel requires enabling unity-support in the phase 1 configuration of the IPsec tunnel:

```
config vpn ipsec phase1-interface
    edit <name>
        set unity-support enable
        set domain <string>
    next
end
```

<!-- page 2898 -->
For more information, see IPsec DNS suffix on page 2953.

## L2TP over IPsec

This is an example of L2TP over IPsec.

This example uses a locally defined user for authentication, a Windows PC or Android tablet as the client, and `net-device` is set to `enable` in the `phase1-interface` settings. If `net-device` is set to `disable`, only one device can establish an L2TP over IPsec tunnel behind the same NAT device.

**To configure L2TP over an IPsec tunnel using the GUI:**

**1.** Go to *VPN > IPsec Wizard*. **2.** Enter a VPN *Name*. In this example, *L2tpoIPsec*. **3.** Configure the following settings for *VPN Setup*: **a.** For *Template Type*, select *Remote Access*. **b.** For *Remote Device Type*, select *Native* and *Windows Native*. **c.** Click *Next*. **4.** Configure the following settings for *Authentication*: **a.** For *Incoming Interface*, select *port9*. **b.** For *Authentication Method*, select *Pre-shared Key*. **c.** In the *Pre-shared Key* field, enter *your-psk* as the key. **d.** For *User Group*, select *L2tpusergroup* **e.** Click *Next*. **5.** Configure the following settings for *Policy & Routing*: **a.** From the *Local Interface* dropdown menu, select *port10*. **b.** Configure the *Local Address* as *172.16.101.0*. **c.** Configure the *Client Address Range* as *10.10.10.1-10.10.10.100*. **d.** Leave the *Subnet Mask* at its default value. **e.** Click *Create*.

<!-- page 2899 -->

**To configure L2TP over an IPsec tunnel using the CLI:**

**1.** Configure the WAN interface and static route on HQ.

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

**2.** Configure IPsec phase1-interface and phase2-interface on HQ.

```
config vpn ipsec phase1-interface
    edit "L2tpoIPsec"
        set type dynamic
        set interface "port9"
        set peertype any
        set proposal aes256-md5 3des-sha1 aes192-sha1
        set dpd on-idle
        set dhgrp 2
        set net-device enable
        set psksecret sample
        set dpd-retryinterval 60
    next
end
config vpn ipsec phase2-interface
    edit "L2tpoIPsec"
        set phase1name "L2tpoIPsec"
        set proposal aes256-md5 3des-sha1 aes192-sha1
        set pfs disable
        set encapsulation transport-mode
        set l2tp enable
    next
end
```

**3.** Configure a user and user group on HQ.

```
config user local
    edit "usera"
        set type password
        set passwd usera
        next
end
config user group
    edit "L2tpusergroup"
        set member "usera"
    next
end
```

<!-- page 2900 -->
**4.** Configure L2TP on HQ.

```
config vpn l2tp
    set status enable
    set eip 10.10.10.100
    set sip 10.10.10.1
    set usrgrp "L2tpusergroup"
end
```

**5.** Configure a firewall address that is applied in L2TP settings to assign IP addresses to clients once the L2TP tunnel is established.

```
config firewall address
    edit "L2TPclients"
        set type iprange
        set start-ip 10.10.10.1
        set end-ip 10.10.10.100
    next
end
```

**6.** Configure a firewall policy.

```
config firewall policy
    edit 1
        set name "Bridge_IPsec_port9_for_l2tp negotiation"
        set srcintf "L2tpoIPsec"
        set dstintf "port9"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "L2TP"
    next
    edit 2
        set srcintf "L2tpoIPsec"
        set dstintf "port10"
        set srcaddr "L2TPclients"
        set dstaddr "172.16.101.0"
        set action accept
        set schedule "always"
        set service "ALL"
        set nat enable
    next
end
```

<!-- page 2901 -->
**To view the VPN tunnel list on HQ:**

```
# diagnose vpn tunnel list
list all ipsec tunnel in vd 0
----
name=L2tpoIPsec_0 ver=1 serial=8 22.1.1.1:0->10.1.100.15:0 tun_id=10.10.100.15
bound_if=4 lgwy=static/1 tun=intf/0 mode=dial_inst/3 encap=none/216 options[00d8]=npu create_dev
no-sysctl rgwy-chg
 parent=L2tpoIPsec index=0
proxyid_num=1 child_num=0 refcnt=13 ilast=0 olast=0 ad=/0
stat: rxp=470 txp=267 rxb=57192 txb=12679
dpd: mode=on-idle on=1 idle=60000ms retry=3 count=0 seqno=0
natt: mode=none draft=0 interval=0 remote_port=0
proxyid=L2tpoIPsec proto=17 sa=1 ref=3 serial=1 transport-mode add-route
  src: 17:22.1.1.1-22.1.1.1:1701
  dst: 17:10.1.100.15-10.1.100.15:0
  SA:
       ref=3 options=1a6 type=00 soft=0 mtu=1470 expire=2339/0B replaywin=2048
       seqno=10c esn=0 replaywin_lastseq=000001d6 itn=0
  life: type=01 bytes=0/0 timeout=3585/3600
  dec: spi=ca646443 esp=3des key=24 af62a0fffe85d3d534b5bfba29307aafc8bfda5c3f4650dc
       ah=sha1 key=20 89b4b67688bed9be49fb86449bb83f8c8d8d7432
  enc: spi=700d28a0 esp=3des key=24 5f68906eca8d37d853814188b9e29ac4913420a9c87362c9
       ah=sha1 key=20 d37f901ffd0e6ee1e4fdccebc7fdcc7ad44f0a0a
  dec:pkts/bytes=470/31698, enc:pkts/bytes=267/21744
  npu_flag=00 npu_rgwy=10.1.100.15 npu_lgwy=22.1.1.1 npu_selid=6 dec_npuid=0 enc_npuid=0
----
name=L2tpoIPsec_1 ver=1 serial=a 22.1.1.1:4500->22.1.1.2:64916 tun_id=22.1.1.2
bound_if=4 lgwy=static/1 tun=intf/0 mode=dial_inst/3 encap=none/472 options[01d8]=npu create_dev
no-sysctl rgwy-chg rport-chg
 parent=L2tpoIPsec index=1
proxyid_num=1 child_num=0 refcnt=17 ilast=2 olast=2 ad=/0
stat: rxp=5 txp=4 rxb=592 txb=249
dpd: mode=on-idle on=1 idle=60000ms retry=3 count=0 seqno=0
natt: mode=keepalive draft=32 interval=10 remote_port=64916
proxyid=L2tpoIPsec proto=17 sa=1 ref=3 serial=1 transport-mode add-route
  src: 17:22.1.1.1-22.1.1.1:1701
  dst: 17:22.1.1.2-22.1.1.2:0
  SA:
       ref=3 options=1a6 type=00 soft=0 mtu=1454 expire=28786/0B replaywin=2048
       seqno=5 esn=0 replaywin_lastseq=00000005 itn=0
  life: type=01 bytes=0/0 timeout=28790/28800
  dec: spi=ca646446 esp=aes key=32
ea60dfbad709b3c63917c3b7299520ff7606756ca15d2eb7cbff349b6562172e
       ah=md5 key=16 2f2acfff0b556935d0aab8fc5725c8ec
  enc: spi=0b514df2 esp=aes key=32
a8a92c2ed0e1fd7b6e405d8a6b9eb3be5eff573d80be3f830ce694917d634196
       ah=md5 key=16 e426c33a7fe9041bdc5ce802760e8a3d
  dec:pkts/bytes=5/245, enc:pkts/bytes=4/464
  npu_flag=00 npu_rgwy=22.1.1.2 npu_lgwy=22.1.1.1 npu_selid=8 dec_npuid=0 enc_npuid=0
```

<!-- page 2902 -->
**To view the L2TP VPN status:**

```
# diagnose debug enable
# diagnose vpn l2tp status
----
----
HQ # Num of tunnels: 2
----
Tunnel ID = 1 (local id), 42 (remote id)
                                          to 10.1.100.15:1701
   control_seq_num = 2, control_rec_seq_num = 4,
   last recv pkt = 2
Call ID = 1 (local id), 1 (remote id), serno = 0, dev=ppp1,
      assigned ip = 10.10.10.2
      data_seq_num = 0,
      tx = 152 bytes (2), rx= 21179 bytes (205)
Tunnel ID = 3 (local id), 34183 (remote id)
                                             to 22.1.1.2:58825
   control_seq_num = 2, control_rec_seq_num = 4,
   last recv pkt = 2
Call ID = 3 (local id), 18820 (remote id), serno = 2032472593, dev=ppp2,
      assigned ip = 10.10.10.3
      data_seq_num = 0,
      tx = 152 bytes (2), rx= 0 bytes (0)
----
--VD 0: Startip = 10.10.10.1, Endip = 10.10.10.100
        enforece-ipsec = false
----
```

## Tunneled Internet browsing

This is a sample configuration of tunneled internet browsing using a dialup VPN. To centralize network management and control, all branch office traffic is tunneled to HQ, including Internet browsing.

<!-- page 2903 -->

**To configure a dialup VPN to tunnel Internet browsing using the GUI:**

**1.** Configure the dialup VPN server FortiGate at HQ: **a.** Go to *VPN > IPsec Wizard* and configure the following settings for *VPN Setup*: **i.** Enter a VPN name, in this example, *HQ*. **ii.** For *Template Type*, select *Site to Site*. **iii.** For *Remote Device Type*, select *FortiGate*. **iv.** For *NAT Configuration*, select *The remote site is behind NAT*. **v.** Click *Next*. **b.** Configure the following settings for *Authentication*: **i.** For *Incoming Interface*, select *port9*. **ii.** For *Authentication Method*, select *Pre-shared Key*. **iii.** In the *Pre-shared Key* field, enter *sample* as the key. **iv.** Click *Next*. **c.** Configure the following settings for *Policy & Routing*: **i.** From the *Local Interface* dropdown menu, select *port10*. **ii.** Configure the *Local Subnets* as *172.16.101.0*. **iii.** Configure the *Remote Subnets* as *0.0.0.0/0*. **iv.** For *Internet Access*, select *Share Local*. **v.** For *Shared WAN*, select *port9*. **vi.** Click *Create*. **2.** Configure the dialup VPN client FortiGate at a branch: **a.** Go to *VPN > IPsec Wizard* and configure the following settings for *VPN Setup*: **i.** Enter a VPN name, in this example, *Branch1* or *Branch2*. **ii.** For *Template Type*, select *Site to Site*. **iii.** For *Remote Device Type*, select *FortiGate*.

<!-- page 2904 -->

**iv.** For *NAT Configuration*, select *The remote site is behind NAT*. **v.** Click *Next*. **b.** Configure the following settings for *Authentication*: **i.** For *IP Address*, select *Remote Device* and enter *22.1.1.1*. **ii.** For *Outgoing Interface*, select *wan1*. **iii.** For *Authentication Method*, select *Pre-shared Key*. **iv.** In the *Pre-shared Key* field, enter *sample* as the key. **v.** Click *Next*. **c.** Configure the following settings for *Policy & Routing*: **i.** From the *Local Interface* dropdown menu, select *internal*. **ii.** Configure the *Local Subnets* as *10.1.100.0/192.1684.0*. **iii.** Configure the *Remote Subnets* as *0.0.0.0/0*. **iv.** For *Internet Access*, select *Use Remote*. **v.** Configure the *Local Gateway* to *15.1.1.1/13.1.1.1*. **vi.** Click *Create*.

**To configure a dialup VPN to tunnel Internet browsing using the CLI:**

**1.** Configure the WAN interface and static route on the FortiGate at HQ.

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

**2.** Configure IPsec phase1-interface and phase2-interface configuration at HQ.

```
config vpn ipsec phase1-interface
    edit "HQ"
        set type dynamic
        set interface "port9"
        set peertype any
        set net-device enable
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set dpd on-idle
        set psksecret sample
        set dpd-retryinterval 60
    next
end
config vpn ipsec phase2-interface
    edit "HQ"
        set phase1name "HQ"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm
chacha20poly1305
    next
end
```

<!-- page 2905 -->
**3.** Configure the firewall policy at HQ.

```
config firewall policy
    edit 1
        set srcintf "HQ"
        set dstintf "port9" "port10"
        set srcaddr "10.1.100.0" "192.168.4.0"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set nat enable
    next
end
```

**4.** Configure the WAN interface and static route on the FortiGate at the branches. **a.** Branch1.

```
config system interface
    edit "wan1"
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

**b.** Branch2.

```
config system interface
    edit "wan1"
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

<!-- page 2906 -->
**5.** Configure IPsec phase1-interface and phase2-interface configuration at the branches. **a.** Branch1.

```
config vpn ipsec phase1-interface
    edit "branch1"
        set interface "wan1"
        set peertype any
        set net-device enable
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set dpd on-idle
        set remote-gw 22.1.1.1
        set psksecret sample
        set dpd-retryinterval 5
    next
end
config vpn ipsec phase2-interface
    edit "branch1"
        set phase1name "branch1"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm
aes256gcm chacha20poly1305
        set auto-negotiate enable
        set src-subnet 10.1.100.0 255.255.255.0
    next
end
```

**b.** Branch2.

```
config vpn ipsec phase1-interface
    edit "branch2"
        set interface "wan1"
        set peertype any
        set net-device enable
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set dpd on-idle
        set remote-gw 22.1.1.1
        set psksecret sample
        set dpd-retryinterval 5
    next
end
config vpn ipsec phase2-interface
    edit "branch2"
        set phase1name "branch2"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm
aes256gcm chacha20poly1305
        set auto-negotiate enable
        set src-subnet 192.168.4.0 255.255.255.0
    next
end
```

<!-- page 2907 -->
**6.** Configure the firewall policy at the branches. **a.** Branch1.

```
config firewall policy
    edit 1
        set name "outbound"
        set srcintf "internal"
        set dstintf "branch1"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
    next
    edit 2
        set name "inbound"
        set srcintf "branch1"
        set dstintf "internal"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
    next
end
```

**b.** Branch2.

```
config firewall policy
    edit 1
        set name "outbound"
        set srcintf "internal"
        set dstintf "branch2"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
    next
    edit 2
        set name "inbound"
        set srcintf "branch2"
        set dstintf "internal"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
    next
end
```

<!-- page 2908 -->
**7.** Configure the static routes at the branches. **a.** Branch1.

```
config router static
    edit 2
        set dst 22.1.1.1/32
        set gateway 15.1.1.1
        set device "wan1"
        set distance 1
    next
    edit 3
        set device "branch1"
        set distance 5
    next
end
```

**b.** Branch2.

```
config router static
    edit 2
        set dst 22.1.1.1/32
        set gateway 13.1.1.1
        set device "wan1"
        set distance 1
    next
    edit 3
        set device "branch2"
        set distance 5
    next
end
```

**8.** Optionally, view the VPN tunnel list on a branch with the `diagnose vpn tunnel list` command:

```
list all ipsec tunnel in vd 0
----
name=branch1 ver=1 serial=2 15.1.1.2:0->22.1.1.1:0 tun_id=22.1.1.1.1
bound_if=7 lgwy=static/1 tun=intf/0 mode=auto/1 encap=none/536 options[0218]=npu create_dev
frag-rfc
          accept_traffic=1
proxyid_num=1 child_num=1 refcnt=19 ilast=0 olast=0 ad=r/2
stat: rxp=1 txp=1661 rxb=65470 txb=167314
dpd: mode=on-idle on=1 idle=5000ms retry=3 count=0 seqno=2986
natt: mode=none draft=0 interval=0 remote_port=0
proxyid=branch1 proto=0 sa=1 ref=5 serial=1 auto-negotiate adr
  src: 0:0.0.0.0/0.0.0.0:0
  dst: 0:0.0.0.0/0.0.0.0:0
  SA:
       ref=6 options=1a227 type=00 soft=0 mtu=1438 expire=697/0B replaywin=1024
       seqno=13a esn=0 replaywin_lastseq=00000000 itn=0
  life: type=01 bytes=0/0 timeout=2368/2400
  dec: spi=c53a8f7e esp=aes key=16 ecee0cd48664d903d3d6822b1f902fd2
       ah=sha1 key=20 2440a189126c222093ca9acd8b37127285f1f8a7
  enc: spi=6e3636fe esp=aes key=16 fdaa20bcc96f74ae9885e824d3efa29d
       ah=sha1 key=20 70c0891c769ad8007ea1f31a39978ffbc73242d0
  dec:pkts/bytes=0/16348, enc:pkts/bytes=313/55962
  npu_flag=03 npu_rgwy=22.1.1.1 npu_lgwy=15.1.1.2 npu_selid=1 dec_npuid=1 enc_npuid=1
```

<!-- page 2909 -->
**9.** Optionally, view static routing table on a branch with the `get router info routing-table static` command:

```
Routing table for VRF=0
S*
        0.0.0.0/0 [5/0] is directly connected, branch1
S*
        22.1.1.1/32 [1/0] via 15.1.1.1, wan1
```

## Dialup IPsec VPN with certificate authentication

In a dialup IPsec VPN setup, a company may choose to use X.509 certificates as their authentication solution for remote users. This method includes the option to verify the remote user using a user certificate, instead of a username and password. This method can be simpler for end users.

Administrators need to issue unique user certificates to each user for remote access management. The user certificate can be verified by the subject field, common name, or the subject identity in the Subject Alternative Name (SAN) field.

### Subject field verification

This is the basic method that verifies the subject string defined in the PKI user setting matches a substring in the subject field of the user certificate. For example:

```
config user peer
    edit "tgerber"
        set ca "CA_Cert_2"
        set subject "CN=tgerber"
    next
end
```

### Common name verification

In this method, administrators can define the CN string to match the common name (CN) in the subject field of the certificate. For example:

```
  config user peer
     edit "tgerber"
         set ca "CA_Cert_2"
         set cn "tgerber"
    next
end
```

<!-- page 2910 -->
The matching certificate looks like the following:

A PKI user must be created on the FortiGate for each remote user that connects to the VPN with a unique user certificate.

### Principal name with LDAP integration

In this method, the PKI user setting references an LDAP server. When `mfa-mode` is set to `subject-identity`, the UPN in the user certificate’s SAN field is used to look up the user in the LDAP directory. If a match is found, then authentication succeeds. For example:

```
config user peer
    edit "ldap-peer"
        set ca "CA_Cert_2"
        set mfa-server "WIN2K16-KLHOME-LDAPS"
        set mfa-mode subject-identity
    next
end
```

<!-- page 2911 -->
The matching certificate looks like the following:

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

<!-- page 2912 -->
### Certificate management

Dialup IPsec VPN with certificate authentication requires careful certificate management planning. Assuming that a company’s private certificate authority (CA) is used to generate and sign all the certificates, the following certificates are needed:

| **Certificate type** | **Description** |
|---|---|
| Server certificate | The server certificate is used to identify the FortiGate IPsec dialup gateway. A CSR can be generated on the FortiGate and signed by the CA, or the CA can generate the private and public keys and export the certificate package to the FortiGate. |
| User certificate | The user certificate is generated and signed by the CA with unique CNs in the subject field and/or unique Principal Names in the SAN field. They are used to identify the user that is connecting to the VPN. User certificates must be installed on client machines. |
| CA certificate | The root CA certificate, and any subordinate CA that signed the actual user and server certificates, must be imported into the FortiGate and client machines. The CA certificate is used to verify the certificate chain of the server and user certificates. |

### Example

In this example, a dialup IPsec VPN tunnel is configured with certificate authentication using the subject field verification method and the LDAP integration method.

The company CA, named root CA, signs all the server and user certificates. The user, tgerber@klhome.local, has a user certificate signed by root CA installed on their endpoint. The corresponding user account is also present under the company’s Active Directory.

This example shows VPN configurations in IKEv1. Starting with FortiClient 7.4.4, IKEv1 is no longer supported on the client. Therefore, plan accordingly when choosing your IKE version. Use IKEv2 if you plan on deploying FortiClient 7.4.4 and later.

There are five major steps to configure this example:

**1.** Importing the certificates **2.** Configuring user authentication **3.** Configuring the VPN **4.** Configuring FortiClient and the endpoints

<!-- page 2913 -->

**5.** Testing and verifying the certificate authentication

### Importing the certificates

The server certificate and CA certificate need to be imported into the FortiGate.

**To import the server certificate:**

**1.** Go to *System > Certificates* and select *Import > Local Certificate*. **2.** For *Type*, select *PKCS #12 Certificate*. **3.** Upload the key file exported from the CA and enter the password. **4.** Click *OK*. The certificate now appears in the *Local Certificate* section.

**To import the CA certificate:**

**1.** Go to *System > Certificates* and select *Import > CA Certificate*. **2.** For *Type*, select *File*. **3.** Upload the CA certificate (usually a .CRT file). This certificate only contains the public key. **4.** Click *OK*. The certificate now appears in the *Remote CA Certificate* section.

If any subordinate CA is involved in signing the certificates, you need to import its certificate.

### Configuring user authentication

FortiGate PKI users do not appear in the GUI until at least one PKI user has been created in the CLI. The following instructions create the PKI users in the CLI.

**To configure PKI users for subject field verification:**

**1.** Create the PKI user and choose the CA certificate that was imported (if the certificate was signed by a subordinate CA, choose the subordinate CA’s certificate):

```
config user peer
    edit "tgerber"
        set ca "CA_Cert_2"
        set subject "CN=tgerber"
    next
end
```

For an example of CN field matching, see Common name verification. **2.** Create additional users as needed. **3.** Place the users into a peer group:

```
config user peergrp
    edit "pki-users"
        set member "tgerber" <user> ... <user>
    next
end
```

<!-- page 2914 -->
**To configure PKI users for LDAP integration:**

**1.** Configure the LDAP server that users connect to for authentication:

```
config user ldap
    edit "WIN2K16-KLHOME-LDAPS"
        set server "192.168.20.6"
        set cnid "sAMAccountName"
        set dn "dc=KLHOME,dc=local"
        set type regular
        set username "KLHOME\\Administrator"
        set password ************
        set secure ldaps
        set ca-cert "CA_Cert_1"
        set port 636
    next
end
```

**2.** Configure the PKI user to reference the LDAP server using the CA certificate that was imported:

```
config user peer
    edit "ldap-peer"
        set ca "CA_Cert_2"
        set mfa-server "WIN2K16-KLHOME-LDAPS"
        set mfa-mode subject-identity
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

To configure the VPN, the address objects must be defined first so they can be used in the VPN and policy configurations. In this example, the VPN is configured in custom mode to define the authentication settings.

**To configure the address objects:**

**1.** Create the address range for the dialup clients: **a.** Go to *Policy & Objects > Addresses* and select *Address*. **b.** Click *Create new*. **c.** For *Name*, enter *remote-user-range*. **d.** For *Type*, select *IP Range* and enter *172.18.200.10-172.18.200.99* in the *IP Range* field.

<!-- page 2915 -->

**e.** Click *OK*. **2.** Create the address subnet for the destination 192.168.20.0/24: **a.** Click *Create new*. **b.** For *Name*, enter *192.168.20.0*. **c.** For *Type*, select *Subnet* and enter *192.168.20.0/24* in the *IP/Netmask* field. **d.** Click *OK*.

**To configure the IPsec dialup tunnel:**

**1.** Go to *VPN > IPsec Tunnels* and click *Create New > IPsec Tunnel*. **2.** Enter a name for the tunnel, *Dialup-cert_0*. **3.** For *Template type*, select *Custom* then click *Next*. **4.** In the *Network* section, enter the following:

| **Remote Gateway** | *Dialup User* |
|---|---|
| **Interface** | *port1* |
| **Mode Config** | Enable |
| **Assign IP From** | *Range* |
| **IPv4 mode config > Client** **Address Range** | *172.18.200.10-172.18.200.99* |
| **Enable IPv4 Split Tunnel** | Enable |
| **Accessible Networks** | *192.168.20.0* |

**5.** In the *Authentication* section, enter the following:

| **Method** | *Signature* |
|---|---|
| **Certificate Name** | Select the server certificate that was imported. |
| **Mode** | *Aggressive* |
| **Peer Options > Accept** **Types** | *Peer certificate group* |
| **Peer Options > Peer** **certificate group** | Select the group based on the preferred method: • For subject verification, select *pki-users*. • For LDAP integration, select *pki-ldap*. |

When IKEv1 is used, aggressive mode should be selected so that the connecting endpoint will provide its peer ID in the first message of the IKE exchange. The peer identifier allows the FortiGate to match the correct tunnel when multiple dialup tunnels are defined. **6.** For *Phase 2 Selectors*, leave the local and remote selectors as *0.0.0.0/0.0.0.0*. **7.** Click *OK*.

**To configure the firewall policy:**

**1.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **2.** Configure the following:

<!-- page 2916 -->

| **Name** | Enter a policy name. |
|---|---|
| **Incoming interface** | *Dialup-cert_0* |
| **Outgoing Interface** | *port3* |
| **Source** | *remote-user-range* |
| **Destination** | *192.168.20.0* |
| **Schedule** | *always* |
| **Service** | *ALL* |
| **Action** | *ACCEPT* |

**3.** Configure the other settings as needed. **4.** Click *OK*.

### Configuring FortiClient and the endpoints

The following example is configured on a Windows PC with FortiClient 7.0.0. Other configurations may differ slightly.

The user certificate and CA certificate must be installed on the endpoint device. They may be pushed by the administrator through group policies or another method. This example assumes that the user certificate and CA certificate are already installed on the endpoint.

**To verify the user and CA certificates:**

**1.** Open the Windows certificate manager (certmgr): **a.** In the Control Panel, type *Manage user certificate* in the search box. **b.** Click the result, *Manage user certificates*. **2.** Go to *Personal > Certificate*. The user certificate should be listed.

**3.** Go to *Trusted Root Certification Authorities > Certificates*. The company CA certificate should be listed.

<!-- page 2917 -->

**To configure the FortiClient endpoint settings:**

**1.** In FortiClient, click the *Remote Access* tab and add a new connection: **a.** If there are no existing connections, click *Configure VPN*. **b.** If there are existing connections, click the menu icon and select *Add a new connection*. **2.** Configure the following:

| **VPN** | *IPsec VPN* |
|---|---|
| **Connection Name** | *Dialup-cert_0* |
| **Remote Gateway** | *192.168.2.5* |
| **Authentication Method** | *X.509 Certificate* Select the user certificate, *tgerber/root CA*, from the dropdown. |
| **Authentication (XAuth)** | *Disable* |

**3.** Click *Save*.

### Testing and verifying the certificate authentication

**1.** On the client PC, open FortiClient and click the *Remote Access* tab. **2.** Select the VPN tunnel, *Dialup-cert_0*, and click *Connect*. If the connection is successful, a FortiClient pop-up will appear briefly indicating that the IKE negotiation succeeded. The *Remote Access* window now displays *VPN Connected* and the associated VPN tunnel details. **3.** On the FortiGate, go to *Dashboard > Network* and locate the *IPsec* widget to view the VPN tunnel monitor. Click the widget to expand to full view. The widget displays tunnel information, including the *Peer ID* containing the subject field of the user certificate.

<!-- page 2918 -->

**4.** Go to *Log & Report > System Events* and select the *VPN Events* card. Several tunnel related logs are recorded. **5.** The same logs can be viewed in the CLI:

```
# execute log filter category 1
# execute log filter field subtype vpn
# execute log display
7: date=2021-08-23 time=15:53:08 eventtime=1629759188862005740 tz="-0700" logid="0101037138"
type="event" subtype="vpn" level="notice" vd="root" logdesc="IPsec connection status changed"
msg="IPsec connection status change" action="tunnel-up" remip=192.168.2.1 locip=192.168.2.5
remport=64916 locport=4500 outintf="port1" cookies="19f05ebc8c2f7a0d/7716190005538db5" user="C
= CA, ST = British Columbia, L = Burnaby, O = FortiKeith, OU = TAC, CN = tgerber" group="pki-
ldap" useralt="C = CA, ST = British Columbia, L = Burnaby, O = FortiKeith, OU = TAC, CN =
tgerber" xauthuser="N/A" xauthgroup="N/A" assignip=172.18.200.10 vpntunnel="Dialup-cert_0"
tunnelip=172.18.200.10 tunnelid=3418215253 tunneltype="ipsec" duration=0 sentbyte=0 rcvdbyte=0
nextstat=0
```

**6.** If any issues arise during the connection, run the following debug commands to troubleshoot the issue:

```
# diagnose debug application ike -1
# diagnose debug application fnbamd -1
# diagnose debug enable
```

## SAML-based authentication for FortiClient remote access VPNs

SAML-based authentication for FortiClient remote access VPNs can be configured using FortiClient 7.2.4 and later. Support is only available using IKEv2. Two factor authentication using FortiToken push is also supported.

The FortiGate authd daemon can support SAML authentication by listening for authentication messages from the FortiClient on the TCP port number configured in the `auth-ike-saml-port` setting (0 - 65535, default = 1001). This setting can be configured in the CLI:

```
config system global
    set auth-ike-saml-port <integer>
end
```

This allows the FortiGate to act as a SAML service provider (SP) for IKEv2 FortiClient remote access IPsec VPN clients by forwarding the FortiClient’s SAML request to the configured SAML identity provider (IdP) for user authentication.

<!-- page 2919 -->

In 7.6.1 and later, FortiGate can also listen for SAML authentication messages on the port defined in `ike-tcp-port`. This is helpful in the scenario where administrators have configured IPsec VPN over TCP and they are constrained by the port(s) allowed by their ISP provider. Usually in these cases, VPN can only be established on port 443. As such, the single port defined in `ike-tcp-port` will be used by the iked process to listen for VPN traffic as well as authentication messages. If the packet does not contain the IKE TCP special message, it will pass the traffic to the authd daemon.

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

<!-- page 2920 -->
The `ike-saml-server` setting must be configured on the interface that is the first point of contact for FortiClient traffic. For example, if FortiClient user SAML authentication traffic is always routed to the FortiGate on the WAN1 interface, then `ike-saml-server` must be configured for WAN1. If it is configured for WAN2, then the authentication traffic will not reach it on WAN1, even if the FortiGate allows traffic to flow from WAN1 to WAN2. In a hairpin, or U-turn, scenario, FortiClient users on an internal network connect to the IPsec VPN by targeting the FortiGate’s public WAN IP, so the SAML authentication traffic first enters the FortiGate on the internal interface, not the WAN interface. For example, if FortiClient users on a guest WiFi VLAN connect to the VPN using the FortiGate’s WAN IP, and the guest WiFi VLAN traffic arrives on the `guest-wlan` interface, then `ike-saml-server` must be configured for `guest-wlan`. If it is only configured for the WAN interface, the FortiClient SAML authentication request does not reach the SAML listener, and the connection fails during Phase 1 negotiation. Configuring `ike-saml-server` on the internal interface that is the first point of contact allows the FortiGate to natively process the SAML authentication request and the tunnel to establish successfully. A similar situation arises when the IPsec VPN dial-up is built on a loopback interface to limit incoming access and protect the authentication service. Although FortiClient targets the loopback interface IP, the SAML authentication traffic first enters the FortiGate on the physical ingress interface. For example, if the VPN tunnel is built on the `Loopback0` interface and FortiClient traffic arrives on the `WAN1` interface, then `ike-saml-server` must be configured for both `Loopback0` and `WAN1`. If it is only configured for `Loopback0`, the SAML authentication request does not reach the SAML listener on the ingress interface, and the authentication fails. Configuring `ike-saml-server` on both the loopback interface and the ingress interface that is the first point of contact allows the FortiGate to natively process the SAML authentication request and the tunnel to establish successfully.

FortiClient will validate the certificate presented to it by FortiGate during its initial SAML connection. This certificate can be configured on the FortiGate from the GUI under *User & Authentication > Authentication* *Settings > Certificate* under *User Authentication Options*. To import the certificate on the FortiGate, see Import a certificate on page 4026.

This certificate can also be configured in the CLI:

```
config user setting
     set auth-cert <certificate>
end
```

To prevent an invalid server certificate prompt on FortiClient, the certificate’s common name (CN) should match the IPsec VPN remote gateway’s FQDN. If the certificate is signed by a custom Certificate Authority or one that is not well-known, the Certificate Authority’s (CA) certificate should be imported in FortiClient endpoint’s Trusted Root Certificate Authority store. For details on installing a CA certificate on the endpoint, see Installing certificates on the client.

Dialup IPsec VPN with SAML using an external browser for authentication is supported starting from FortiOS 7.6.1, FortiClient (Windows) and (macOS) 7.2.5 and 7.4.1 and FortiClient (Linux) 7.4.3.

<!-- page 2921 -->

### SAML authentication flow with IPsec

The SAML Authentication flow when using IPsec where FortiGate is the Service Provider (SP), FortiAuthenticator, Entra ID, Okta, or another SAML IdP is the Identity Provider (IdP) and FortiClient is the web-browser:

**1.** When the FortiClient user clicks on Connect on FortiClient to connect to IPsec VPN Gateway (i.e. FortiGate), FortiClient first initiates a connection to FortiGate on the `auth-ike-saml-port` configured on FortiGate. **2.** The FortiGate sends a SAML Authentication Requests inside a redirect to FortiClient. The redirect consists of URLs to reach the IdP. **3.** FortiClient uses these redirects to send SAML Authentication Request to the IdP after which the login page on the IdP opens up. **4.** The user authenticates to the IdP using their SAML credentials configured on the IdP. **5.** The IdP sends a SAML Authentication Response that contains the user and group information in form of SAML Assertions to FortiClient. **6.** FortiClient sends a SAML Authentication Response to FortiGate. **7.** The FortiGate consumes the SAML Authentication Response and SAML Assertions after verifying the IdP using its IdP’s certificate and provides FortiClient with a temporary token ID. **8.** FortiClient initiates IPsec tunnel and presents the token ID for authentication. Upon successful verification of token ID, IPsec tunnel establishes.

### SAML configuration example with different IdPs

The following example shows configuring IPsec with SAML authentication using different IdPs on FortiGate and FortiClient. These examples are based on VPN over UDP.

The configuration steps on the FortiGate, different IdPs and FortiClient are as follows:

**1.** Configure IKE-SAML authentication port number on FortiGate. **2.** Configure IPsec VPN certificate on FortiGate. **3.** Configure SAML IdP and SAML SP. **4.** Configure IPsec IKEv2 on FortiGate. **5.** Configure firewall policies on FortiGate. **6.** Configure IPsec VPN profile on FortiClient. **7.** Verify the IPsec connection.

Only Configuring SAML IdP and SAML SP on page 2922 is unique to individual IdPs. All other steps listed above are the same on FortiGate and FortiClient when using different IdPs.

<!-- page 2922 -->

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

**1.** Go to *User & Authentication > Authentication Settings*. **2.** Select the certificate from the *Certificate* dropdown menu. To import the certificate on FortiGate, see Import a certificate on page 4026.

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

<!-- page 2923 -->

SAML IdPs other than FortiAuthenticator or Microsoft Entra ID can be used. Please refer to the documentation of the respective SAML IdP for details.

### Configuring IPsec IKEv2 on FortiGate

Configuring Remote access VPN on FortiGate enables FortiClient to connect to the IPsec VPN gateway configured on FortiGate. FortiClient 7.2.4 GA and above supports only IKEv2 for SAML authentication.

Different options can be selected between transport methods such as UDP, TCP, or Auto mode for IKE negotiation and encapsulation of ESP packets.

Traditionally, dial-up IPsec VPNs have used UDP as the transport protocol for IKE negotiations and encrypted traffic. With recent enhancements, IPsec VPNs can now operate over TCP, providing greater flexibility and compatibility in restrictive network environments. Using TCP as transport is beneficial in scenarios where ISPs, firewalls, or proxy servers only allow inbound and outbound TCP traffic and block UDP traffic. You can also specify a custom TCP port for IPsec communication for both FortiGate and FortiClient. For details on configuring a custom TCP port on FortiClient, see IPsec VPN over TCP. For details on configuring a custom TCP port on FortiGate, see Dialup IPsec VPN using custom TCP port on page 2942.

Using TCP as transport requires IKEv2 and FortiClient 7.4.1 or later. See IPsec VPN over TCP.

The example discussed uses full-tunnel IPsec VPN. For split-tunnel configuration and other advanced configurations as per your requirement, see Remote access on page 2855.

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
| **Field** | **Value** |
| **IPv4 client IP range** | *VPN_Client_IP_Range* *VPN_Client_IP_Range* is configured from *10.212.134.1* to *10.212.134.200*. If it is not already created, select *Create > Address* from the dropdown menu to create a new address object. See IP range on page 1994 for more information. |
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
| **User group** | *Inherit from policy* One or more user groups can be used; see Using single or multiple user groups for user authentication on page 2992. |

<!-- page 2924 -->

**4.** In the *Phase 2 selectors* table click *Create New*: **a.** Set *Name* to *FCT_SAML*. **b.** Click *OK*. **5.** Click *OK*. The newly created IPsec tunnel would be now visible under *VPN > IPsec Tunnels*.

For other advanced custom configurations as per your requirement, see Remote access on page 2855.

The SAML group configured, `<group-name>`, must be either configured inside the IPsec Phase 1 setting, `set authusrgrp <group-name>`, or in the firewall policy, `set groups` `<group-name>`, to allow the traffic to flow through the IPsec tunnel. If the SAML group is configured in both IPsec Phase 1 and firewall policy, the traffic stops to flow through the IPsec tunnel. In the example discussed, it is configured it in the firewall policy. See Using single or multiple user groups for user authentication on page 2992 for more information.

<!-- page 2925 -->

### Configuring firewall policies for IPsec tunnel

**To configure firewall policies for IPsec tunnel:**

**1.** Go to *Policy & Object > Firewall Policy*. **2.** Click *Create New*. **3.** Enter the following configuration:

| **Name** | *IPsec to DMZ* Enter the desired name. |
|---|---|
| **Incoming interface** | *FCT_SAML* Select the configured IPsec tunnel. |
| **Outgoing interface** | *DMZ* Select the interfaces that FortiClient needs access to when it connects to VPN. |
| **Source** | Under *Address*, select *VPN_Client_IP_Range*. Under *User*, select *SAML-FAC-Group* (or *SAML-ENTRA-ID-Group*). The group under *User* is the SAML user group configured in the earlier steps. |
| **Destination** | *DMZ subnet* Click *Create* if it is not already created. See Subnet on page 1991 for more information. |
| **Service** | *ALL* |

**4.** Click *OK*. **5.** As IPsec tunnel configured as full-tunnel, create another policy to allow traffic from *IPsec to Internet*, to allow FortiClient to access Internet through IPsec tunnel.

For additional custom settings as per your requirement, see Firewall policy on page 1796.

### Configuring IPsec VPN profile on FortiClient

**To configure an IPsec VPN profile on FortiClient:**

**1.** In FortiClient, go to *Remote Access > Configure VPN* or *Add a new connection*. **2.** Set the following settings to configure an IPsec IKEv2 profile on FortiClient:

| **Connection Name** | *VPN-Tunnel* |
|---|---|
| **Remote Gateway** | *<VPN Gateway FQDN>* or *<VPN Gateway IP>* |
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

<!-- page 2926 -->

**3.** Make sure that the Phase 1 and Phase 2 settings, including encryption algorithms, authentication methods, Diffie-Hellman (DH) groups, and other parameters, that are configured on FortiClient exactly match the corresponding Phase 1 and Phase 2 settings defined on the FortiGate IPsec tunnel. A mismatch in any of these parameters will cause the tunnel negotiation to fail. **4.** Click *Save*.

To explore additional custom options to configure IPsec VPN profile, see Configuring an IPsec VPN connection.

FortiClient EMS 7.4.4 and later support configuring the Network ID on the IPsec VPN Phase 1 settings in the GUI. For earlier versions, refer to the XML reference guide for IKE settings for details on configuring the `<networkid>` setting.

### Verifying IPsec connection

**To verify the IPsec connection in the GUI:**

**1.** On the client PC, open FortiClient and select the *Remote Access* tab. **2.** Select the VPN tunnel, *VPN-Tunnel*, and click *Connect*. **3.** If the connection is successful, a FortiClient pop-up will appear briefly indicating that the IKE negotiation succeeded. The *Remote Access* window now displays *VPN Connected* and the associated VPN tunnel details. **4.** In FortiOS, go to *Dashboard > Network* and locate the *IPsec* widget. Click the widget to expand to full view and view more details.

**To verify the IPsec connection in the CLI:**

The following debugs are from FortiGate when used with FortiAuthenticator as the IdP. The debugs should be similar for other IdPs depending on the SAML attributes supported and sent by the IdP.

<!-- page 2927 -->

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

<!-- page 2928 -->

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

This topic discusses the configuration steps required on FortiAuthenticator to act as the Identity Provider (IdP) and FortiGate to act as Service Provider (SP) during SAML Authentication for IPsec connection, as a part of the overall configuration in SAML-based authentication for FortiClient remote access VPNs on page 2918.

<!-- page 2929 -->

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

<!-- page 2930 -->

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
| **Default IdP certificate** | *<IdP certificate>* This certificate is used by IdP to sign SAML messages before sending it to IdP. To import this certificate on FortiAuthenticator see Importing a server certificate. This certificate also needs to be imported on the SP (FortiGate) to be used in the SAML configuration. See Remote certificate on page 4032. |

<!-- page 2931 -->

**3.** Select *Save* to apply any changes that you have made.

**To configure service provider SAML settings on FortiAuthenticator for SAML:**

**1.** Go to *SAML IdP > Service Providers*. **2.** Click *Create New*. **3.** Enter the following:

| **SP name** | *FortiGate* Use any suitable SP name. |
|---|---|
| **Server certificate** | *<IdP certificate>* This certificate is used by IdP to sign SAML messages before sending it to IdP. To import this certificate on FortiAuthenticator, see Importing a server certificate. This certificate also needs to be imported on the SP (FortiGate) to be used in the SAML configuration. See Remote certificate on page 4032. |

> **IdP Metadata**

| **Select an identifier to** **display IdP info** | Click *+* to create a new IdP prefix. In the *IdP identifier* field, enter the prefix as *fac* and click *OK*. Fields such as *IdP entity id*, *IdP single sign-on URL*, and *IdP single logout* *URL* will populate automatically with this prefix information. These URLs must be accessible by FortiClient endpoints. Copy and paste this URL information in a separate notepad file as it will be used to configure IdP information on SP (FortiGate) later. |
|---|---|

> **Authentication**

| **Authentication Method** | *Password-only* |
|---|---|
| **Assertion Attributes** | Click *+* to expand it. Configure two SAML assertion attributes (*username* and *group*) as follows: |

> **Assertion attribute**

<!-- page 2932 -->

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

<!-- page 2933 -->

The following demonstrates on FortiAuthenticator:

**6.** Click *Save* on FortiAuthenticator to save the SP URLs. **7.** Return to FortiGate GUI, and click *Next*. Set the *Type* as *Custom*.The *Entity ID*, *Assertion consumer service URL*, and *Single logout service URL* fields required are available from FortiAuthenticator. **8.** To copy the following URLs (*IdP entity id*, *IdP single sign-on URL*, *IdP single logout URL*) from FortiAuthenticator, go to *Authentication > SAML IdP > Service Providers > FortiGate* under *IdP Metadata*. Copy the URLs from FortiAuthenticator and paste it on FortiGate according to the following mapping:

| **FortiAuthenticator settings** | **FortiGate settings** |
|---|---|
| IdP entity ID | Entity ID |
| IdP single sign-onURL | Assertion consumer service URL |
| IdP single logout URL | Single logout service URL |

The following demonstrates on FortiAuthenticator:

The following demonstrates on the FortiGate:

<!-- page 2934 -->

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

Configuring SAML on IdP and SP is now complete. The next step is to use SAML configuration inside IPsec configuration. To configure IPsec, see Configuring IPsec IKEv2 on FortiGate on page 2923.

<!-- page 2935 -->

### Configuring Microsoft Entra ID as SAML IdP and FortiGate as SAML SP

This topic discusses the configurations steps required if your users are managed through Microsoft Entra ID (formerly Azure Active Directory), as a part of the overall configuration in SAML-based authentication for FortiClient remote access VPNs on page 2918. Microsoft Entra ID will be configured as Identity Provider (IdP) and FortiGate as Service Provider (SP) during SAML Authentication for IPsec connection.

In FortiOS 7.6.1 and later, if TCP is used as the transport protocol for IPsec connections, you can use the same TCP port for both IKEv2 IPsec tunnels and the SAML Service Provider (SP) configuration. This reduces open ports and helps simplify deployment, particularly in restrictive network environments. When the same port is used, the `ike-tcp-port` setting takes precedence, and the `auth-ike-saml-port` setting is irrelevant; FortiGate automatically handles both services over the shared port. Using TCP as transport requires FortiClient 7.4.1 or later. See IPsec VPN over TCP.

**To configure a user on Microsoft Entra ID:**

**1.** Login to the Azure portal (portal.azure.com). **2.** Search for *Microsoft Entra ID service* in the search bar and click on it. **3.** In the left side menu, go to *Users*. **4.** Select *New user > Create new user*. **5.** In the *Basic* properties: **a.** In the *Display name* field, enter *testuser*. **b.** In the *User principal name* field, enter the username@companydomain.extension. For example, *testuser@<mydomain>.onmicrosoft.com*. **c.** Select *Show password* and then write down the value that's displayed in the *Password* box. **d.** Select *Review + create*. **6.** Select *Create*.

**To configure a Security group and add user to it on Microsoft Entra ID:**

In this section, we create a security group named *IT* in Microsoft Entra ID for the *testuser*. FortiGate will use this security group to grant the user network access through the VPN.

**1.** In the Azure portal, navigate to *Microsoft Entra ID* service. **2.** In the left side menu, go to *Groups*. **a.** Select *New Group*. **b.** In the *Group type* list, select *Security*. **c.** In the *Group name* field, enter *IT*. **d.** (Optional) In the *Group description* field, enter *Group for granting FortiGate VPN access*. **e.** For the *Microsoft Entra roles can be assigned to the group (Preview) settings*, select *No*. **f.** In the *Membership type* field, select *Assigned*. **g.** Under *Members*, select *No members selected*. **h.** In the *Users and groups* dialog field, select *testuser* from the *Users* list, and then click *Select*.

<!-- page 2936 -->

**i.** Select *Create*. **3.** Back in the *Groups* section in Microsoft Entra ID, find the *IT* group and note the *Object Id*. This will be needed later.

**To configure Enterprise application on Azure portal:**

**1.** Configure user and groups: **a.** In the Azure portal, search for *Enterprise applications service* in the search bar. **b.** Click on *New application* and search for *FortiGate SSL VPN*.

The application is named for “SSL VPN” but should still work with the IPsec VPN configuration.

**c.** Once the application is found, select it, change the *Name* to *FortiGate IPsec VPN*, and click *Create*. It may take a few seconds to create the application. **d.** Once the application is created, go to *Enterprise application > All applications > FortiGate IPsec VPN*. **e.** On the application's overview page, in the *Manage* section, select *Users and groups*. **f.** Select *Add user/group*, then select *Users* in the *Add Assignment* dialog. **g.** In the *Users and groups* dialog, select *testuser* in the *Users* list, and then click *Select*. **h.** (Optional) If you are expecting any role value in the SAML assertion, in the *Select Role* dialog, select the appropriate role for the user from the list. Click *Select*. **i.** In the *Add Assignment* dialog, select *Assign*. **2.** Configure single sign-on: **a.** Browse to *Enterprise application > All applications > FortiGate IPsec VPN application*. **b.** In the *Manage* section, select *Single sign-on*. **c.** In the *Select a single sign-on method* page, select *SAML*. **d.** In the *Set up Single Sign-On with SAML* page, select *Edit* for *Basic SAML Configuration* to edit the settings:

**i.** In *Identifier*, enter a URL in the pattern https://<FortiGate IP or FQDN address>:<Custom SAML-IKE port>/remote/saml/metadata **ii.** In *Reply URL*, enter a URL in the pattern https://<FortiGate IP or FQDN address>:<Custom SAML-IKE port>/remote/saml/login

<!-- page 2937 -->

**iii.** In *Sign on URL*, enter a URL in the pattern https://<FortiGate IP or FQDN address>:< Custom SAML-IKE port >/remote/saml/login **iv.** In *Logout URL*, enter a URL in the pattern https://<FortiGate IP or FQDN address>:< Custom SAML-IKE port >/remote/saml/logout These URLs can be retrieved and copied directly from the FortiGate. Go to To configure SAML server on FortiGate: on page 2932 to get these URLs. **e.** Click *Save*. **f.** The FortiGate IPsec VPN application expects SAML assertions in a specific format, which requires you to add custom attribute mappings to the configuration. **g.** The claims required by FortiGate IPsec VPN are shown in the following table. Names are case-sensitive.

To create these additional claims: **i.** Next to *User Attributes & Claims*, select *Edit*. **ii.** Select *Add new claim*. **iii.** For *Name*, enter *username*. **iv.** For *Source attribute*, select *user.userprincipalname*. **v.** Select *Save*. **vi.** Select *Add a group claim*. **vii.** Select *All groups*.

When *All groups* is selected, Entra ID includes group claims only for users who belong to 150 or fewer groups for SAML (200 for JWT). If a user exceeds this limit, the groups claim is omitted and an overage indicator is returned instead. Use *Groups assigned to the application* if your users belong to many groups.

**viii.** Under *Advanced options*, select the *Customize the name of the group claim*. **ix.** For *Name*, enter *group*. **x.** Select *Save*. **h.** In the *Set up Single Sign-On with SAML* page, in the *SAML Signing Certificate* section, select *Download* next to *Certificate (Base64)* to download the certificate and save it on your computer. This will be needed in the step To export SAML IdP server certificate and import it on FortiGate: on page 2938

**i.** In the *SAML Signing Certificate* section, click *Edit*, set *Signing Option* to *Sign SAML response and* *assertion*, then click *Save*. **j.** In the *Set up FortiGate SAML IPsec* section, copy the URLs (*Login URL*, *Microsoft Entra Identifier*, *Logout URL*) and paste it inside FortiGate’s SAML server configuration, discussed in To configure SAML

<!-- page 2938 -->

server on FortiGate: on page 2938.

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

<!-- page 2939 -->

The following demonstrates on Microsoft Entra ID:

**5.** On the FortiGate GUI, click *Next*. **6.** In *Identity Provider Details*, set the *Type* as *Custom*. **7.** Paste the URLs copied from last step of section To configure Enterprise application on Azure portal: on page 2936 according to the following mapping:

| **Microsoft Entra IDsettings** | **FortiGate settings** |
|---|---|
| Login URL | Assertion consumer service URL |
| **Microsoft Entra IDsettings** | **FortiGate settings** |
| Microsoft Entra Identifier | Entity ID |
| Logout URL | Single logout service URL |

<!-- page 2940 -->

**8.** Select the *Certificate* from the dropdown. This certificate was imported into FortiGate in section To export SAML IdP server certificate and import it on FortiGate: on page 2938. **9.** In the *Additional SAML Attributes* section, enter the following attributes:

| **Attribute used to identify** **users** | *username* |
|---|---|
| **Attribute used to identify** **groups** | *group* |

**10.** Click *Submit* to save the changes.

**To configure SAML user group on FortiGate:**

**1.** Go to *User & Authentication > User Groups > Create New*. **2.** Enter *Name* as *SAML-ENTRA-ID-Group*. **3.** In *Remote Groups*, click *Add*. **4.** From the *Remote Server* dropdown, select *saml-entra-id SAML server*. **5.** In *Groups*, click *Specify* and paste the Object ID copied in the section To configure a Security group and add user to it on Microsoft Entra ID: on page 2935.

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

Configuring SAML on IdP and SP is now complete. The next step is to use SAML configuration inside IPsec configuration. To configure IPsec, see Configuring IPsec IKEv2 on FortiGate on page 2923.

<!-- page 2941 -->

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

## IPsec split DNS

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

| **Command** | **Description** |
|---|---|
| `set internal-domain-list` | One or more internal domain names in quotes separated by spaces. |

Two scenarios need attention:

<!-- page 2942 -->

**1.** When there is no split tunnel, or the split tunnel is set to address *all*, the user must manually select the *Enable Local LAN* checkbox in the FortiClient by navigating to *Advanced Settings > Phase 1*. If not, only the FQDN matching the `internal-domain-list` will be resolved, discarding other DNS queries. However, once this setting is enabled on FortiClient, any non-matching DNS query will be resolved through the local DNS server. **2.** If the `dns-mode` is set to `manual`, but the *ipv4-dns-server1* is not configured, the VPN tunnel's DNS will default to 0.0.0.0 and all DNS queries will be routed through the local DNS server.

## Dialup IPsec VPN using custom TCP port

Dialup IPsec VPN traditionally relies on UDP but can now operate over TCP. This enhancement enables VPN traffic from FortiClient to traverse restrictive firewalls that only permit TCP-based traffic. You can configure an IPsec VPN tunnel to exclusively use UDP or TCP, or you can configure the tunnel automatically switch to TCP mode when the firewall blocks UDP.

In high-latency or congested networks, UDP-based VPN connections may suffer from packet loss or performance degradation. TCP, with its built-in error correction and retransmission mechanisms, enhances the reliability and stability of VPN connections in such environments.

Dialup IPsec over TCP is particularly advantageous in mobile or dynamic settings such as public WiFi, hotel networks, or cellular data where network conditions and restrictions often vary. This feature ensures more seamless and dependable VPN connectivity across a broader range of scenarios.

The custom TCP port functionality for IPsec is exclusively supported with IKE version 2 (IKEv2), and does not support NPU offloading.

### Example

In this example, FortiGate is configured as a dialup IPsec server using IKE version 2 (IKEv2) and operating on a custom TCP port (5500). IKEv2 is configured to use EAP for user authentication. The initial setup leverages the VPN wizard to create the dialup IPsec tunnel. After the tunnel is created by the wizard, you use the CLI to customize the IKE settings and enable the use of TCP port 5500.

On the client side, FortiClient is managed by FortiClient EMS and configured to act as the dialup IPsec client. The client is configured to connect to the FortiGate server over the custom TCP port 5500. This feature requires FortiClient 7.4.1 or later.

For a detailed description of the steps to configure FortiClient EMS to use the custom TCP port 5500 for IPsec VPN connections, see IPsec VPN over TCP.

<!-- page 2943 -->

**To configure FortiGate as IPsec dialup server using VPN Wizard:**

**1.** Go to *VPN > VPN Wizard*, and enter the following:

| **Field** | **Value** |
|---|---|
| Tunnel name | v2_psk-120 |
| Select a template | Remote Access |

**2.** Click *Begin*. **3.** Under *VPN Tunnel* section, enter the following:

| **Field** | **Value** |
|---|---|
| VPN client type | FortiClient |
| Authentication method | Pre-shared key |
| Pre-shared key | Enter suitable key |
| IKE | Version 2 |
| Transport | Auto This can be changed to TCP encapsulation in the CLI. |
| Use Fortinet encapsulation | Disable The Fortinet propriety feature is designed to offload IPsec VPN traffic to Fortinet’s NP (Network Processor) ASICs to improve performance. This command enables or disables encapsulation of ESP (Encapsulating Security Payload) packets within non-standard TCP headers. • `disable`: Encapsulates ESP packets using standard TCP headers. This is the default option. • `enable`: Encapsulates ESP packets using non-standard TCP headers. |
| **Field** | **Value** |
|  | This feature is not supported in the following scenarios: • When FortiGate is configured as Dialup IPsec VPN server for remote access when using FortiClient as dialup client. • In multi-vendor environments that use TCP encapsulation for ESP packets. Make sure that this setting is disabled for these two scenarios to ensure uninterrupted ESP packet flow encapsulated within real TCP headers. |
| NAT traversal | Enable |
| Keepalive frequency | 10 |
| EAP peer identification | EAP identity request |
| User authentication method | Phase 1 interface Use dropdown to select user group *IPSEC*. To configure user groups for authentication, see User groups on page 3345. (Optional) To use multiple user groups, select *Inherit from policy*. See Using single or multiple user groups for user authentication on page 2992 for details. |
| DNS Server | Specify |
| Server IP | 8.8.8.8 |

<!-- page 2944 -->

<!-- page 2945 -->

**4.** Click *Next*. **5.** Under *Remote Endpoint* section, enter the following:

| **Field** | **Value** |
|---|---|
| Address to assign to connected endpoints | 9.5.6.7-9.5.6.70 |
| Subnet for connected endpoints | 255.255.255.255 |
| FortiClient settings |  |
| Security posture gateway matching | Disable |
| EMS SN verification | Disable |
| Save password | Enable |
| Auto Connect | Enable |
| Always up (keep alive) | Enable |

<!-- page 2946 -->

**6.** Click *Next*. **7.** Under *Local FortiGate* section, enter the following:

| **Field** | **Value** |
|---|---|
| Incoming interface that binds to tunnel | wan1(port1) |
| Create and add interface to Zone | Enable |
| Local interface | internal (port3) |
| Local Address | internal network |

<!-- page 2947 -->

**8.** Click *Next*. **9.** Under *Review* section, review the configuration pending configuration by the wizard.

**10.** Click *Submit*. The tunnel is configured and visible under *VPN > VPN Tunnels*.

<!-- page 2948 -->

**11.** Change the transport protocol to TCP encapsulation in the CLI:

```
config vpn ipsec phase1-interface
    edit "v2_psk-120"
        set transport tcp
    next
end
```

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

<!-- page 2949 -->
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
        set transport tcp
        set fortinet-esp disable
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

<!-- page 2950 -->
One or more user groups for user authentication can be configured under a single IPsec VPN tunnel. See Using single or multiple user groups for user authentication on page 2992 for details.

**6.** Configure IPsec Phase 2 interface:

```
config vpn ipsec phase2-interface
    edit "v2_psk-120"
        set phase1name "v2_psk-120"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm
chacha20poly1305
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

**To view and modify the TCP port used by IKEv2 using the CLI:**

**1.** On the top-right corner of the FortiGate GUI, click the *_>* icon to open a CLI console. For other methods to connect to CLI, see Connecting to the CLI on page 74. **2.** Enter the following command to see the default TCP IKE port used by FortiGate:

```
show full-configuration system settings | grep ike-tcp
    set ike-tcp-port 443
```

Notice the setting `ike-tcp-port` set to `443` by default. **3.** Use the following commands to modify the default TCP port to use a custom port 5500:

```
config system settings
    set ike-tcp-port 5500
end
```

| ike-tcp-port <port> | Set the TCP port for IKE/IPsec traffic (1 - 65535, default = 443). |
|---|---|

<!-- page 2951 -->

When using TCP port 443 for IKE/IPsec traffic, GUI access can be affected for interfaces that are bound to an IPsec tunnel when the GUI admin port is also using port 443. To ensure continued functionality, change either the IKE/IPsec port or the administrative access port.

**To change the administrative access port:**

```
config system global
    set admin-sport <port>
end
```

| admin-sport <port> | Set the administrative access port for HTTPS (1 - 65535, default = 443). |
|---|---|

For port conflicts with ZTNA and Agentless VPN, ZTNA and Agentless VPN will take precedence. To avoid any port conflicts with other services, review the FortiOS Ports guide for other incoming ports used on the FortiGate.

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

<!-- page 2952 -->
**3.** Run a packet capture using the packet capture tool on FortiGate GUI under *Network > Diagnostic* tab for wan1(port1) interface with TCP port number 5500.

<!-- page 2953 -->

For more information, see Using the packet capture tool on page 970. **4.** (Optional) Run the packet capture using the following command:

```
diagnose sniffer packet wan1 “port 5500” 4 0 l.
```

For more information, see Performing a sniffer trace or packet capture on page 4808.

Because there is no NP offloading for the RFC compliant version of IPsec over TCP, its performance is lower than standard ESP and ESP over UDP, which fully utilizes NP offloading to accelerate the performance. When picking the transport, it is recommended to configure auto, which allows clients to select the transport automatically, preferring UDP over TCP.

## IPsec DNS suffix

The DNS suffix enables DNS resolution of network resources using their hostnames, without requiring clients to specify their fully qualified domain names (FQDN). This feature is particularly useful in environments where users access internal resources over VPN connections. By appending a DNS suffix to unqualified domain names (such as hostnames), it enables end systems to generate FQDNs required for DNS resolution.

When a DNS suffix is configured for an IPsec tunnel, the configuration is pushed to FortiClient during VPN negotiations and is added to the DNS suffix list for the VPN adapter on the endpoint machine. This setting ensures accurate name resolution for unqualified domain names by appending the specified DNS suffix, which is essential for proper DNS resolution.

DNS suffix configuration is natively supported for IKE version 1. Only one DNS suffix is configurable per IPsec tunnel. For IKE version 2, DNS suffix is supported when connecting from a Windows FortiClient running 7.4.4 or later. More than one DNS suffix can be configured per IPsec tunnel.

If we assume that a DNS suffix named example.com is set for an IPsec tunnel, when a VPN client performs DNS query for server1 using only its hostname server1, the end system appends the DNS suffix it to make the FQDN server1.example.com. A DNS query is sent using this FQDN to the DNS servers configured for VPN clients.

<!-- page 2954 -->

**Split Tunneling:**

If split tunneling is enabled on the IPsec tunnel, ensure that the address object used for split tunneling includes the IP address of the DNS server used by VPN clients. This ensures that DNS traffic flows correctly through the VPN adapter. Without this configuration, the DNS suffix is not applied, as DNS queries will bypass the VPN adapter.

**Unqualified domains:**

The DNS suffix is only appended if VPN clients make DNS queries for unqualified domain names. The DNS suffix is not appended for DNS queries made for FQDNs (such as server1.example.com) or partially qualified domain names (such as server1.example).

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

The configuration of a DNS suffix on an IPsec IKEv2 tunnel requires phase 1 to be a dynamic gateway with `mode-cfg enabled`:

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

| **Command** | **Description** |
|---|---|
| `dns-suffix-search <suffix>` | Specify one or more DNS suffixes in quotes separated by spaces. |

<!-- page 2955 -->

## SSL VPN to dial-up VPN migration

FortiOS 7.6.1 and later does not support SSL VPN on some FortiGate models:

| **FortiGate models** | **Supports** **SSL VPN?** | **FortiOS upgrade impact on SSL VPN** **configuration** |
|---|---|---|
| FortiGate models with 2GB of RAM or less | No | Deleted during upgrade to FortiOS 7.6.0 or later |
| FortiGate models with more than 2GB of RAM | Yes | Retained after upgrade to FortiOS 7.6.0 or later |

See the FortiOS 7.6 Release Notes for information about affected models.

You may want to use IPsec VPN instead of SSL VPN. Depending on your needs and FortiGate model, you may want to migrate the VPN configuration before or after upgrade to FortiOS 7.6:

- For information about migrating before upgrade to FortiOS 7.6, see the FortiOS 7.4 SSL VPN to IPsec VPN Migration guide.

- For information about migrating after upgrade to FortiOS 7.6, see the FortiOS 7.6 SSL VPN to IPsec VPN Migration guide.

The migration guide covers:

- Background information, such as a security comparison between SSL VPN and IPsec VPN, the differences between IKEv1 and IKEv2, and information about TLS protocol for tunneling.

- Design differences between SSL VPN and IPsec VPN to consider, such as authentication methods, user groups, full tunneling versus split tunneling, client address assignments, policy configurations, FortiClient or endpoint configurations, and whether to migrate VPNs before or after FortiOS upgrade.

- Instructions for configuring IPsec tunnels using the FortiOS IPsec wizard.

- Instructions for migrating FortiClient endpoint configurations.

See also SSL VPN tunnel mode to IPsec VPN migration on page 2955.

## SSL VPN tunnel mode to IPsec VPN migration

In FortiOS 7.6.3 and later, the proprietary SSL VPN tunnel mode is replaced with standards-based IPsec VPN tunnel. Users will be able to configure IPsec to use TCP port 443 for communication. As a result, all existing configurations related to SSL VPN tunnel mode, including associated firewall policies, are not upgraded from previous versions to FortiOS 7.6.3. To get a list of SSL VPN tunnel mode CLI commands that are not supported, see Unsupported SSL VPN tunnel mode commands on page 2970.

Therefore to ensure uninterrupted remote access, you must manually migrate your SSL VPN tunnel mode configuration to IPsec VPN before upgrading to FortiOS 7.6.3. If your current SSL VPN tunnel mode setup uses TCP port 443 for remote access, IPsec VPN also supports using TCP as its transport that allows IKE negotiation on TCP and encapsulates of ESP packets within TCP header. This configuration uses TCP port 443 by default and is ideal for environments where traditional IPsec traffic on UDP/500 and UDP/4500 is blocked or impeded by ISPs and carrier-grade NAT. Configuring TCP as transport is supported on FortiGate firmware version 7.4.2

<!-- page 2956 -->

and later. See Encapsulate ESP packets within TCP headers. FortiClient is also required to be configured to use TCP as transport and is supported in FortiClient version 7.4.1 and later. See IPsec VPN over TCP.

If you are using SSL VPN web mode, your existing configurations will persist after the upgrade. Thus, SSL VPN web mode remains functional and continues to operate under its new name *Agentless VPN*, see Agentless VPN on page 3207 for more information.

FortiGates set up as SSL VPN clients are no longer supported. All existing configurations related to SSL VPN clients, including firewall policies, are not upgraded from previous versions to FortiOS 7.6.3. To configure remote access using IPsec VPN, see FortiGate as dialup client on page 2856.

This topic includes the following sections:

- IPsec and SSL VPN comparison on page 2956

- Migration planning and design considerations on page 2957

- Migration steps for SSL VPN tunnel mode to IPsec VPN on page 2957

- Key components comparison on page 2958

- Examples on page 2960

- Unsupported SSL VPN tunnel mode commands on page 2970

- FortiClient XML on page 2972

### IPsec and SSL VPN comparison

IPsec VPN and SSL VPN tunnel mode each offer distinct advantages, depending on the use case. Some key benefits of IPsec VPN include:

- **Supports both UDP and TCP**: IPsec VPN can be configured to work on UDP or TCP or Auto mode as its transport protocols. The Auto mode is a fallback mechanism that automatically switches to IKE negotiation from UDP to TCP if connection attempts using UDP are not successful.

- **Strong security**: Uses robust encryption standards to protect data from cyber threats.

- **Efficient performance**: Optimized bandwidth usage and low latency improve overall network performance.

- **Seamless integration**: Works well with enterprise security policies and authentication mechanisms.

- **Advanced Networking Features**: Supports split tunneling, split DNS, traffic shaping, and QoS for better traffic management.

- **Scalability**: Suitable for large-scale enterprise deployments with both site-to-site IPsec VPNs and remote access options.

- **Interoperability**: Compatible with a wide range of networking devices and operating systems.

- **End-to-End Encryption**: Ensures data integrity and confidentiality throughout transmission.

- **Automatic Key Management**: Uses protocols like IKEv1, IKEv2 for secure and automated key exchanges.

- **Multi-Factor Authentication (MFA) Support**: Enhances security by integrating with strong authentication methods such as LDAP, Radius, SAML, and so on.

- **Resilience**: Supports failover and redundancy for high availability and business continuity.

- **Traffic Segmentation**: Enables policy-based routing and access controls to restrict and optimize traffic flow.

- **Compliance Readiness**: Helps meet security standards and regulatory requirements like GDPR and HIPAA.

- **Device Identity Verification**: Uses certificates or pre-shared keys for secure endpoint authentication.

- **Support for Mobile and Remote Users**: Efficiently handles varying network conditions, including broadband and cellular connections.

<!-- page 2957 -->

For more details, see the Migration background section of the SSL VPN to IPsec VPN Migration guide.

### Migration planning and design considerations

You are strongly advised to plan a detailed migration strategy to transition your SSL VPN tunnel mode configuration to IPsec VPN. Key considerations for a successful migration include:

**1.** Assessing current SSL VPN tunnel mode usage and identifying its key configurations on FortiGate. **2.** Ensuring IPsec VPN compatibility with existing authentication methods, routing configurations, and network policies. **3.** Testing the new IPsec VPN configuration before deploying it organization-wide. **4.** Communicating the transition plan to users and providing necessary training on IPsec VPN usage.

For information about different design considerations when migrating from SSL VPN tunnel mode to IPsec VPN, see Design Considerations.

### Migration steps for SSL VPN tunnel mode to IPsec VPN

Migrating from SSL VPN tunnel mode to IPsec VPN involves multiple steps, depending on factors such as the migration method (GUI or CLI), whether the FortiGate is managed by FortiManager, and the specific FortiOS version in use. Follow the steps below for a smooth transition:

**1.** Back up existing configuration. Before making any changes, back up the current SSL VPN tunnel mode configuration to prevent data loss and facilitate rollback if needed. See Backing up and restoring configurations from the GUI on page 4130. **2.** Convert FortiGate and FortiClient configurations in their existing versions. The SSL VPN tunnel mode configuration can be converted to IPsec VPN using either the GUI, CLI, or FortiConverter service. **a.** Migrating FortiGate and FortiClient using GUI: **i.** For FortiGate devices running FortiOS 7.4.4 and planned for an upgrade to FortiOS 7.6.3, migration to IPsec VPN is required before upgrading. For detailed steps, see the FortiOS 7.4 SSL VPN to IPsec VPN Migration guide. **ii.** For FortiGate devices running FortiOS 7.6.0, 7.6.1, or 7.6.2 and planned for an upgrade to FortiOS 7.6.3, migration to IPsec VPN is also required before upgrading. For detailed steps, see the FortiOS 7.6 SSL VPN to IPsec VPN Migration guide. **iii.** For FortiClient endpoint configuration migration, see FortiClient endpoint configuration migration. **b.** Migrating FortiGate using CLI and FortiClient using XML configuration: **i.** For CLI-based migration of FortiGate and XML-based configuration migration for FortiClient, see Examples on page 2960. **c.** Use the FortiConverter service to perform the conversion. **3.** Enable IPsec VPN alongside SSL VPN during transition. **a.** Apply the converted IPsec VPN configuration to the current FortiOS version, and configure the IPsec VPN profile in FortiClient EMS. **b.** Deploy the IPsec VPN profile from FortiClient EMS to endpoints. **4.** Verify IPsec VPN functionality.

<!-- page 2958 -->

Test the IPsec VPN connection between FortiClient and FortiGate to confirm successful migration and ensure reliable IPsec VPN connectivity. **5.** Upgrade steps for FortiGate managed by FortiManager. If FortiGate is managed by FortiManager, follow these steps to ensure compatibility and centralized management after completing the IPsec VPN migration on one of the FortiGate devices: **a.** Upgrade FortiManager to version 7.6.3 before upgrading FortiOS to maintain compatibility. **b.** Re-import the new FortiGate configuration to FortiManager 7.6.3 to ensure centralized management consistency. **c.** Use FortiManager to upgrade FortiOS to version 7.6.3. **d.** Re-validate the IPsec VPN configuration after upgrade to confirm full functionality. **6.** Upgrade steps for standalone FortiGate. For unmanaged or standalone FortiGate devices: **a.** Upgrade the FortiGate to FortiOS 7.6.3 after completing the IPsec VPN migration. The unsupported SSL VPN tunnel mode configuration is automatically removed after upgrade. For a list of unsupported CLI commands, see Unsupported SSL VPN tunnel mode commands on page 2970. **b.** After upgrade, re-validate the IPsec VPN configuration to ensure IPsec VPN’s functionality. **7.** Enforce IPsec VPN and disable SSL VPN on FortiClient EMS. After verifying that IPsec VPN is functioning correctly, update the FortiClient EMS VPN profile: **a.** Remove SSL VPN tunnel mode configurations. **b.** Enforce IPsec VPN usage across all managed endpoints to complete the transition.

### Key components comparison

This section aims to help you understand how your existing SSL VPN tunnel CLI setup maps to an IPsec VPN CLI setup. By understanding these mappings, you can effectively convert your SSL VPN tunnel configuration to IPsec VPN while maintaining equivalent functionality and security.

### Key configuration components of SSL VPN tunnel mode on FortiOS

SSL VPN configuration on FortiOS consists of several key elements, each defined by specific CLI settings. The following sections outline these components and their respective configuration commands:

| **SSL VPN configuration** | **Configured under** | **Function/Purpose** | **CLI reference** |
|---|---|---|---|
| SSL VPN portal | `#config vpn ssl web` `portal` | Defines portal settings such as user access permissions, bookmarks, and tunnel mode and web mode configurations. | For FortiOS 7.6.2, see config vpn ssl web portal. |
| **SSL VPN configuration** | **Configured under** | **Function/Purpose** | **CLI reference** |
| SSL VPN portal | `#config vpn ssl` `settings` | Specifies global SSL VPN settings, including listening ports, encryption methods, authentication parameters, and routing options. | For FortiOS 7.6.2, see config vpn ssl settings. |
| Firewall policies | `#config firewall policy` | Defines firewall policies that regulate SSL VPN traffic by specifying source/destination, allowed services, and security rules. The SSL- VPN tunnel interface (ssl.root) is used in the *Incoming* or *Outgoing* interface fields. | For FortiOS 7.6.2, see config firewall policy. |

<!-- page 2959 -->

### Key configuration components of IPsec VPN tunnel mode on FortiOS

IPsec VPN setup consists of multiple configuration elements, including Phase 1 and Phase 2 settings that establish and maintain the tunnel, as well as firewall policies that control traffic flow. Depending on your use cases, you can configure multiple SSL VPN web portals, each tailored to specific user groups or access requirements. For each SSL VPN web portal, you might also need one or more corresponding IPsec Phase 1 and Phase 2 tunnel configurations to support your current use cases.

Following is an overview of key configurations of IPsec VPN:

| **IPsec VPN** **configuration** | **Configured under** | **Function/Purpose** | **CLI reference** |
|---|---|---|---|
| IPsec Phase 1 | `#config vpn ipsec` `phase1-interface` | Defines phase 1 settings for IPsec VPN tunnels, including authentication, encryption, and key exchange parameters. | For FortiOS 7.6.2, see config vpn ipsec phase1- interface. |
| IPsec Phase 2 | `#config vpn iphase` `phase2-interface` | Specifies phase 2 settings for IPsec VPN, including security proposals and traffic selectors. | For FortiOS 7.6.2, see config vpn iphase phase2-interface. |
| **IPsec VPN** **configuration** | **Configured under** | **Function/Purpose** | **CLI reference** |
| Firewall policies | `#config firewall policy` | Defines firewall policies that regulate IPsec VPN traffic by specifying source/destination, allowed services, and security rules. The IPsec VPN tunnel interface is used in the *Incoming* or *Outgoing* interface fields. | For FortiOS 7.6.2, see config firewall policy. |

<!-- page 2960 -->

### Examples

You can convert the SSL VPN tunnel mode settings to IPsec using CLI/XML on FortiGate and FortiClient EMS. Use the following examples to understand your current SSL VPN tunnel mode configuration and its equivalent IPsec VPN configuration after conversion. The XML configuration for SSL VPN tunnel mode to IPsec VPN remains same in both examples.

The configurations provided in these examples are for demonstration purposes only. Customers must evaluate their own environments and, with the help of these example configurations, develop an IPsec equivalent setup suitable for their transition. It is essential to test and validate the configurations before applying them to production environments.

### Topology

### Example 1

Corp1 uses the following SSL VPN tunnel mode configuration. This configuration enables remote users to securely connect to corporate network using SSL VPN tunnel mode configuration. It enforces full tunnel mode, meaning all user traffic is routed through the VPN tunnel without split tunneling. In addition, features such as auto-connect, keep alive, and save password are enabled.

The following network setup is in use:

- WAN Interface (listening for SSL VPN connections on port 443): wan1

- LAN Interface: port1

- IP address assigned to VPN users: REMOTE-CLIENT-ADDRESS-RANGE

- User group for user authentication: vpn-user-group

- Address object for LAN: Local-LAN

- Other features: auto-connect, keep alive, save password.

<!-- page 2961 -->

If your SSL VPN configuration assigns IP addresses to remote clients from multiple IP ranges, you can achieve similar behavior with IPsec VPN using mode config. IPsec mode config supports assigning client IP addresses from multiple IP ranges by referencing an address group that contains the desired IP range objects. During IKE negotiation, the FortiGate dynamically allocates an available IP address from the specified address group to the connecting IPsec client.

**CLI configuration for SSL VPN on FortiGate:**

**1.** SSL VPN web portal:

```
config vpn ssl web portal
    edit "full-access"
        set tunnel-mode disable
        set web-mode disable
    next
    edit "my-full-tunnel-portal"
        set tunnel-mode enable
        set auto-connect enable
        set keep-alive enable
        set save-password enable
        set ip-pools "REMOTE-CLIENT-ADDRESS-RANGE"
        set split-tunneling disable
    next
end
```

**2.** SSL VPN settings:

```
config vpn ssl settings
    set banned-cipher SHA1 SHA256 SHA384
    set servercert "SSL_CERTIFICATE"
    set tunnel-ip-pools "REMOTE-CLIENT-ADDRESS-RANGE"
    set port 443
    set source-interface "wan1"
    set source-address "all
    set default-portal "full-access"
    config authentication-rule
        edit 1
            set groups "vpn-user-group"
            set portal "my-full-tunnel-portal"
        next
    end
end
```

**3.** SSL VPN firewall policy:

```
config firewall policy
    edit 1
        set name "SSL VPN to LAN"
        set srcintf "ssl.root"
        set dstintf "port1"
        set srcaddr "REMOTE-CLIENT-ADDRESS-RANGE"
        set dstaddr "Local-LAN"
        set schedule "always"
        set service "ALL"
        set groups "vpn-user-group"
    next
    edit 2
        set name "SSL VPN to Internet"
        set srcintf "ssl.root"
        set dstintf "wan1"
        set srcaddr "REMOTE-CLIENT-ADDRESS-RANGE"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set groups "vpn-user-group"
        set nat enable
    next
end
```

<!-- page 2962 -->
**XML configuration for SSL VPN on FortiClient EMS**

To view the XML configuration on FortiClient EMS for SSL VPN configuration, see the XML configuration for SSL VPN on page 2972 section in FortiClient XML on page 2972.

**CLI configuration for IPsec VPN on FortiGate**

The following configuration provides an equivalent setup to the existing SSL VPN configuration, enabling a seamless migration to IPsec VPN while maintaining secure remote access.

Using `set transport tcp` for TCP mode ensures VPN traffic can pass through restrictive firewalls that block UDP traffic but allow TCP, such as port 443 (HTTPS). You can specify a custom port to avoid conflict with the management port on the FortiGate.

IPsec VPN can be configured to use either pre-shared key (PSK) or certificate-based authentication for peer identity authentication. This deployment example uses PSK for simplicity and ease of configuration. When using certificate-based authentication, administrators must configure a certificate authority (CA), issue certificates to all FortiClient endpoints, and ensure the FortiGate is properly configured to validate client certificates during IKE negotiation. For more information about certificate-based authentication, see Dialup IPsec VPN with certificate authentication on page 2909.

**1.** IPsec Phase 1 settings:

```
config vpn ipsec phase1-interface
    edit "my-full-tunnel"
        set type dynamic
        set interface "wan1"
        set ike-version 2
        set peertype any
        set net-device disable
        set mode-cfg enable
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set eap enable
        set eap-identity send-request
        set authusrgrp "vpn-user-group"
        set network-overlay enable
        set network-id 1
        set transport tcp
        set assign-ip-from name
        set ipv4-name "REMOTE-CLIENT-ADDRESS-RANGE"
        set save-password enable
        set client-auto-negotiate enable
        set client-keep-alive enable
        set psksecret ******
    next
end
```

<!-- page 2963 -->
In IKE version 2, FortiGate utilizes Network ID as unique identifiers to distinguish between multiple dialup tunnels configured on the same WAN interface. During the IPsec negotiation process, FortiClient transmits its configured Network ID, which FortiGate matches against its defined Network IDs to identify the appropriate tunnel. The Network ID configured on FortiClient must align with the corresponding Network ID set on FortiGate to successfully establish an IPsec tunnel.

**2.** IPsec Phase 2 settings:

```
config vpn ipsec phase2-interface
    edit "my-full-tunnel"
        set phase1name "my-full-tunnel"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm
chacha20poly1305
    next
end
```

**3.** Default port number when TCP is used as transport:

```
config system settings
    set ike-tcp-port 443
end
```

**4.** SSL VPN firewall policy:

```
config firewall policy
    edit 1
        set name "IPsec VPN to LAN"
        set srcintf "my-full-tunnel"
        set dstintf "port1"
        set action accept
        set srcaddr "REMOTE-CLIENT-ADDRESS-RANGE"
        set dstaddr "Local-LAN"
        set schedule "always"
        set service "ALL"
    next
    edit 2
        set name "IPsec VPN to WAN"
        set srcintf "my-full-tunnel"
        set dstintf "wan1"
        set action accept
        set srcaddr "REMOTE-CLIENT-ADDRESS-RANGE"
        set dstaddr "Local-LAN"
        set schedule "always"
        set service "ALL"
        set nat enable
    next
end
```

<!-- page 2964 -->
**XML configuration for IPsec VPN on FortiClient EMS**

To view the XML configuration on FortiClient EMS for IPsec VPN configuration, see the XML configuration for IPsec VPN on page 2975 section in FortiClient XML on page 2972.

### Example 2

Corp2 uses the following SSL VPN tunnel mode configuration. The company has different types of users. Based on their specific requirements, users are assigned different SSL VPN portals, each offering distinct connectivity and security settings.

- **dhcpra**: The dhcpra portal enforces full tunneling, ensuring that all internet traffic from VPN users is routed through the FortiGate firewall. VPN users obtain an IP address dynamically from an external DHCP server, with FortiGate acting as a DHCP relay agent to facilitate it. In addition, features such as auto-connect, keep alive and save password enabled.

- **split-dns**: The split-dns portal is designed for users who need access to specific corporate networks while allowing direct internet access for non-corporate traffic. VPN users are assigned custom DNS servers for their DNS queries. Certain domains are routed to internal DNS servers using split DNS feature. In addition, features such as auto-connect, keep alive and save password enabled.

If your SSL VPN configuration assigns IP addresses to remote clients from multiple IP ranges, you can achieve similar behavior with IPsec VPN using mode config. IPsec mode config supports assigning client IP addresses from multiple IP ranges by referencing an address group that contains the desired IP range objects. During IKE negotiation, the FortiGate dynamically allocates an available IP address from the specified address group to the connecting IPsec client.

**CLI configuration for SSL VPN on FortiGate**

**1.** SSL VPN web portal:

```
config vpn ssl web portal
    edit "full-access"
        set tunnel-mode disable
        set web-mode disable
    next
    edit "dhcpra"
        set tunnel-mode enable
        set ip-mode dhcp
        set client-auto-negotiate enable
        set keep-alive enable
        set save-password enable
        set split-tunneling disable
        set dhcp-ra-giaddr 10.1.1.1
    next
    edit "split-dns"
        set tunnel-mode enable
        set client-auto-negotiate enable
        set keep-alive enable
        set save-password enable
        set dns-server1 10.10.10.8
        set dns-server2 10.10.10.9
        set split-tunneling enable
        config split-dns
            edit 1
                set domains "domain1.com"
                set dns-server1 10.10.10.10
            next
        end
    next
end
```

<!-- page 2965 -->
**2.** SSL VPN settings:

```
  config vpn ssl settings
     set banned-cipher SHA1 SHA256 SHA384
     set servercert "SSL_Certificate"
     set tunnel-ip-pools "REMOTE-CLIENT-ADDRESS-RANGE”
     set dns-server1 172.17.254.148
     set dns-server2 172.17.254.151
     set port 443
     set source-interface "wan1"
     set source-address "all"
     set source-address6 "all"
     set default-portal "full-access"
     config authentication-rule
         edit 1
             set group "group-dhcpra"
             set portal "dhcpra"
         next
         edit 2
             set groups "group-split-dns"
             set portal "split-dns"
         next
    end
end
```

<!-- page 2966 -->
**3.** SSL VPN firewall policy:

```
config firewall policy
    edit 1
        set name "SSL VPN to LAN"
        set srcintf "ssl.root"
        set dstintf "port1"
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set groups "group-dhcpra" "group-split-dns"
    next
    edit 2
        set name "SSL-VPN to Internet"
        set srcintf "ssl.root"
        set dstintf "wan1"
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set nat enable
        set groups "group-dhcpra" "group-split-dns"
    next
end
```

**XML configuration for SSL VPN on FortiClient EMS**

To view the XML configuration on FortiClient EMS for SSL VPN configuration, see the XML configuration for SSL VPN on page 2972 section in FortiClient XML on page 2972.

**CLI configuration for IPsec VPN on FortiGate**

Since IPsec VPN does not support portals, you may be required to configure separate IPsec VPN tunnels to accommodate the various use cases your current SSL VPN tunnel mode web portals support. Each IPsec VPN tunnel should be configured based on the specific security, authentication, and routing requirements of the associated SSL VPN portal.

Using `set transport tcp` for TCP mode ensures VPN traffic can pass through restrictive firewalls that block UDP traffic but allow TCP, such as port 443 (HTTPS). You can specify a custom port to avoid conflict with the management port on the FortiGate.

<!-- page 2967 -->

IPsec VPN can be configured to use either pre-shared key (PSK) or certificate-based authentication for peer identity authentication. This deployment example uses PSK for simplicity and ease of configuration. When using certificate-based authentication, administrators must configure a certificate authority (CA), issue certificates to all FortiClient endpoints, and ensure the FortiGate is properly configured to validate client certificates during IKE negotiation. For more information about certificate-based authentication, see Dialup IPsec VPN with certificate authentication on page 2909.

**1.** IPsec Phase 1 settings:

```
config vpn ipsec phase1-interface
    edit "dhcpra"
        set type dynamic
        set interface "wan1"
        set ike-version 2
        set peertype any
        set net-device disable
        set mode-cfg enable
        set ipv4-dns-server1 172.17.254.148
        set ipv4-dns-server2 172.17.254.151
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set eap enable
        set eap-identity send-request
        set authusrgrp "group-dhcpra"
        set network-overlay enable
        set network-id 2
        set transport tcp
        set psksecret *****
        set save-password enable
        set client-auto-negotiate enable
        set client-keep-alive enable
    next
    edit "split-dns"
        set type dynamic
        set interface "wan1"
        set ike-version 2
        set authmethod psk
        set peertype any
        set net-device disable
        set mode-cfg enable
        set ipv4-dns-server1 10.10.10.8
        set ipv4-dns-server2 10.10.10.9
        set ipv4-dns-server3 10.10.10.10
        set internal-domain-list "domain1.com"
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set eap enable
        set eap-identity send-request
        set authusrgrp "group-split-dns"
        set network-overlay enable
        set network-id 3
        set transport tcp
        set psksecret *****
        set assign-ip-from name
        set ipv4-split-include "Local-LAN"
        set ipv4-name "REMOTE-CLIENT-ADDRESS-RANGE"
        set save-password enable
        set client-auto-negotiate enable
        set client-keep-alive enable
    next
end
```

<!-- page 2968 -->
SSL VPN in tunnel mode supports the configuration of both split DNS and DNS suffix. For dialup IPsec tunnels, the availability of these features depends on the IKE version in use.

- IKE version 1: Supports DNS suffix configuration but requires enabling unity-support in the Phase 1 configuration. See IPsec DNS suffix on page 2953.

- IKE version 2: Supports split DNS. See IPsec split DNS on page 2941. When configuring your environment, consider reviewing the existing SSL VPN settings to determine the most suitable IKE version for your requirements.

In IKE version 2, FortiGate utilizes Network ID as unique identifier to distinguish between multiple dialup tunnels configured on the same WAN interface. During the IPsec negotiation process, FortiClient transmits its configured Network ID, which FortiGate matches against its defined Network IDs to identify the appropriate tunnel. The Network ID configured on FortiClient must align with the corresponding Network ID set on FortiGate to successfully establish an IPsec tunnel.

**2.** IPsec Phase 2 configuration:

```
config vpn ipsec phase2-interface
    edit "split-dns"
        set phase1name "split-dns"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm
chacha20poly1305
    next
    edit "dhcpra"
        set phase1name "dhcpra"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm
chacha20poly1305
       set dhcp-ipsec enable
    next
end
```

**3.** IPsec tunnel interface configuration for DHCP relay:

```
config system interface
    edit "dhcpra"
        set vdom "root"
        set dhcp-relay-service enable
        set type tunnel
        set snmp-index 9
        set dhcp-relay-ip "10.1.1.1"
        set dhcp-relay-type ipsec
        set interface "wan1"
    next
end
```

<!-- page 2969 -->
**4.** Default port number when TCP is used as transport:

```
config system settings
    set ike-tcp-port 443
end
```

**5.** Firewall policy configuration:

```
config firewall policy
    edit 1
        set name "IPsec to LAN"
        set srcintf "split-dns" "dhcpra"
        set dstintf "port1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
    next
    edit 2
        set name "IPsec to Internet"
        set srcintf "split-dns" "dhcpra"
        set dstintf "wan1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set nat enable
    next
end
```

The configured user group, `<group-name>`, must be either configured inside the IPsec Phase 1 setting, `set authusrgrp <group-name>`, or in the firewall policy, `set groups` `<group-name>`, to allow the traffic to flow through the IPsec tunnel. If the user group is configured in both IPsec Phase 1 and firewall policy, the traffic does not flow through the IPsec tunnel. In the example discussed, the user group is configured it in the IPsec tunnel.

<!-- page 2970 -->

**XML configuration for IPsec VPN on FortiClient EMS**

To view the XML configuration on FortiClient EMS for IPsec VPN configuration, see the XML configuration for IPsec VPN on page 2975 section in FortiClient XML on page 2972.

### Unsupported SSL VPN tunnel mode commands

After upgrade to FortiOS 7.6.3, the following configuration commands for SSL VPN tunnel mode are no longer supported or configurable. These configurations will be lost once upgraded to FortiOS 7.6.3. Administrators should migrate their SSL VPN tunnel-related configuration to IPsec VPN accordingly to avoid remote access issues in FortiOS 7.6.3 or later.

- SSL VPN settings: The commands under `config vpn ssl settings` related to tunnel mode.

```
config vpn ssl settings
    set dtls-hello-timeout
    set dtls-heartbeat-idle-timeout
    set dtls-heartbeat-interval
    set dtls-heartbeat-fail-count
    set tunnel-ip-pools
    set tunnel-ipv6-pools
    set dns-server1
    set dns-server2
    set wins-server1
    set wins-server2
    set ipv6-dns-server1
    set ipv6-dns-server2
    set ipv6-wins-server1
    set ipv6-wins-server2
    set dtls-tunnel
    set dtls-max-proto-ver
    set dtls-min-proto-ver
    set tunnel-connect-without-reauth
    set tunnel-user-session-timeout
    set tunnel-addr-assigned-method
    set ztna-trusted-client
end
```

- SSL VPN web portal: The following commands under `config vpn ssl web portal` are no longer available:

```
config vpn ssl web portal
    set tunnel-mode
    set ip-mode
    set auto-connect
    set keep-alive
    set save-password
    set ip-pools
    set split-tunneling
    set split-tunneling-routing-negate
    set split-tunneling-routing-address
    set dns-server1
    set dns-server2
    set wins-server1
    set wins-server2
    set ipv6-tunnel-mode
    set ipv6-pools
    set ipv6-split-tunneling
    set ipv6-split-tunneling-routing-negate
    set ipv6-split-tunneling-routing-address
    set ipv6-dns-server1
    set ipv6-dns-server2
    set ipv6-wins-server1
    set ipv6-wins-server2
    set client-src-range
    set host-check
    set mac-addr-check
    set os-check
end
```

<!-- page 2971 -->
- Host check software configuration:

```
config vpn ssl web host-check-software
end
```

- Host check software configuration: The system-wide option to enable or disable SN checks for SSL VPN tunnel connections is no longer configurable:

```
config system global
    set vpn-ems-sn-check
end
```

After upgrade to FortiOS 7.6.3, the following configuration commands for SSL VPN Client are no longer supported or configurable. These configurations will be lost once upgraded to FortiOS 7.6.3. Administrators should migrate their SSL VPN client-related configuration to IPsec VPN accordingly to avoid remote access issues in FortiOS 7.6.3 or later.

- SSL VPN Client configuration

```
config vpn ssl client
end
```

All references to interfaces configured under `config system interface` with their type set as SSL (that is,

-  `set type ssl`), including:

- Interface definitions under `config system interface`

- Link monitors referencing SSL interfaces

- Zone configurations containing SSL interfaces

- Firewall policies involving SSL interfaces

<!-- page 2972 -->

### FortiClient XML

To understand the various XML settings available in FortiClient EMS for SSL VPN and IPsec configuration, refer to the XML Reference Guide version that matches your FortiClient EMS version. For example, for FortiClient EMS 7.4.2, refer the FortiClient 7.4.2 XML Reference Guide.

### XML configuration for SSL VPN

The following XML configuration on FortiClient EMS demonstrates the SSL VPN settings used for Example 1 on page 2960 and Example 2 on page 2964:

The Network ID setting cannot be configured on unmanaged or standalone FortiClient. For managed FortiClient, configuration of the Network ID is supported through FortiClient EMS starting with versions 7.2.6 and later or 7.4.1 and later. Only FortiClient version 7.4.1 or later can be configured to use TCP as transport. See IPsec VPN over TCP. Ensure that both the EMS server and FortiClient endpoints are running compatible versions to apply and enforce this setting, see EMS compatibility chart.

```
<forticlient_configuration>
       <vpn>
               <options>
                       <on_os_start_connect_has_priority>0</on_os_start_connect_has_priority>
                       <allow_personal_vpns>0</allow_personal_vpns>
                       <on_os_start_connect/>
                       <disable_connect_disconnect>0</disable_connect_disconnect>
                       <keep_running_max_tries>0</keep_running_max_tries>
                       <show_negotiation_wnd>0</show_negotiation_wnd>
                       <autoconnect_only_when_offnet>0</autoconnect_only_when_offnet>
                       <autoconnect_on_install>0</autoconnect_on_install>
                       <minimize_window_on_connect>1</minimize_window_on_connect>
                       <secure_remote_access>0</secure_remote_access>
                       <certs_require_keyspec>0</certs_require_keyspec>
                       <autoconnect_tunnel>sslvpn</autoconnect_tunnel>
                       <current_connection_type>ssl</current_connection_type>
                       <use_windows_credentials>0</use_windows_credentials>
                       <suppress_vpn_notification>0</suppress_vpn_notification>
                       <show_vpn_before_logon>0</show_vpn_before_logon>
                       <use_legacy_vpn_before_logon>0</use_legacy_vpn_before_logon>
                       <current_connection_name>sslvpn</current_connection_name>
                       <disable_internet_check>1</disable_internet_check>
               </options>
               <lockdown>
                       <max_attempts>3</max_attempts>
                       <grace_period>120</grace_period>
                       <exceptions>
                               <apps/>
                               <ips/>
                               <domains/>
                               <icdb_domains/>
                       </exceptions>
                       <enabled>0</enabled>
               </lockdown>
               <ipsecvpn>
                       <connections/>
                       <options>
                               <check_for_cert_private_key>0</check_for_cert_private_key>
                               <usesmcardcert>1</usesmcardcert>
                               <uselocalcert>0</uselocalcert>
                               <no_dns_registration>0</no_dns_registration>
                               <usewincert>1</usewincert>
                               <use_win_current_user_cert>1</use_win_current_user_cert>
                               <enable_udp_checksum>0</enable_udp_checksum>
                               <disallow_invalid_server_certificate>0</disallow_invalid_server_certificate>
                               <disable_default_route>0</disable_default_route>
                               <block_ipv6>1</block_ipv6>
                               <beep_if_error>0</beep_if_error>
                               <enhanced_key_usage_mandatory>0</enhanced_key_usage_mandatory>
                               <use_win_local_computer_cert>1</use_win_local_computer_cert>
                               <show_auth_cert_only>0</show_auth_cert_only>
                               <enabled>0</enabled>
                       </options>
               </ipsecvpn>
               <enabled>1</enabled>
               <sslvpn>
                       <connections>
                               <connection>
                                       <name>sslvpn</name>
                                       <uid>434A9FE6-7CC5-48C2-83E9-F264B15F076C</uid>
                                       <machine>0</machine>
                                       <keep_running>0</keep_running>
                                       <username/>
                                       <password/>
                                       <certificate/>
                                       <pkcs11_lib/>
                                       <prompt_certificate>0</prompt_certificate>
                                       <prompt_username>1</prompt_username>
                                       <fgt>1</fgt>
                                       <disclaimer_msg/>
                                       <sso_enabled>0</sso_enabled>
                                       <keep_fqdn_resolution_consistency>0</keep_fqdn_resolution_consistency>
                                       <use_external_browser>0</use_external_browser>
                                       <azure_auto_login>
                                               <enabled>0</enabled>
                                               <azure_app>
                                                      <tenant_name/>
                                                      <client_id/>
                                               </azure_app>
                                       </azure_auto_login>
                                       <single_user_mode>0</single_user_mode>
                                       <ui>
                                               <show_remember_password>1</show_remember_password>
                                               <show_alwaysup>1</show_alwaysup>
                                               <show_autoconnect>1</show_autoconnect>
                                               <save_username>1</save_username>
                                       </ui>
                                       <warn_invalid_server_certificate>1</warn_invalid_server_certificate>
                                       <allow_standard_user_use_system_cert>0</allow_standard_user_use_system_c
                                       <redundant_sort_method>0</redundant_sort_method>
                                       <RedundantSortMethod>0</RedundantSortMethod>
                                       <tags>
                                               <allowed/>
                                               <prohibited/>
                                       </tags>
                                       <host_check_fail_warning/>
                                       <android_cert_path/>
                                       <android_cert_source>filesystem</android_cert_source>
                                       <no_vnic_dns_server>0</no_vnic_dns_server>
                                       <dual_stack>0</dual_stack>
                                       <server>192.0.2.1:443</server>
                                       <on_connect>
                                               <script>
                                                      <os>windows</os>
                                                      <script/>
                                               </script>
                                               <script>
                                                      <os>MacOSX</os>
                                                      <script/>
                                               </script>
                                               <script>
                                                      <os>linux</os>
                                                      <script/>
                                               </script>
                                       </on_connect>
                                       <on_disconnect>
                                               <script>
                                                      <os>windows</os>
                                                      <script/>
                                               </script>
                                               <script>
                                                      <os>MacOSX</os>
                                                      <script/>
                                               </script>
                                               <script>
                                                      <os>linux</os>
                                                      <script/>
                                               </script>
                                       </on_disconnect>
                                       <traffic_control>
                                               <enabled>0</enabled>
                                               <mode>1</mode>
                                       </traffic_control>
                               </connection>
                       </connections>
                       <options>
                               <preferred_dtls_tunnel>0</preferred_dtls_tunnel>
                               <prefer_sslvpn_dns>1</prefer_sslvpn_dns>
                               <negative_split_tunnel_metric/>
                               <no_dns_registration>0</no_dns_registration>
                               <disallow_invalid_server_certificate>0</disallow_invalid_server_certificate>
                               <dnscache_service_control>0</dnscache_service_control>
                               <block_ipv6>1</block_ipv6>
                               <use_gui_saml_auth>0</use_gui_saml_auth>
                               <warn_invalid_server_certificate>1</warn_invalid_server_certificate>
                               <show_auth_cert_only>0</show_auth_cert_only>
                               <enabled>1</enabled>
                       </options>
               </sslvpn>
       </vpn>
       <endpoint_control>
               <ui>
                       <display_vpn>1</display_vpn>
               </ui>
       </endpoint_control>
</forticlient_configuration>
```

<!-- page 2975 -->
### XML configuration for IPsec VPN

The following XML configuration on FortiClient EMS demonstrates the VPN settings for Example 1 and Example 2. However, the value for the `<networkid>` XML tag will vary based on the network ID specified in the corresponding IPsec configuration.

```
<forticlient_configuration>
       <vpn>
               <options>
                       <on_os_start_connect_has_priority>0</on_os_start_connect_has_priority>
                       <allow_personal_vpns>0</allow_personal_vpns>
                       <on_os_start_connect/>
                       <disable_connect_disconnect>0</disable_connect_disconnect>
                       <keep_running_max_tries>0</keep_running_max_tries>
                       <show_negotiation_wnd>0</show_negotiation_wnd>
                       <autoconnect_only_when_offnet>0</autoconnect_only_when_offnet>
                       <autoconnect_on_install>0</autoconnect_on_install>
                       <minimize_window_on_connect>1</minimize_window_on_connect>
                       <secure_remote_access>0</secure_remote_access>
                       <certs_require_keyspec>0</certs_require_keyspec>
                       <autoconnect_tunnel>ipsec</autoconnect_tunnel>
                       <current_connection_type>ipsec</current_connection_type>
                       <use_windows_credentials>0</use_windows_credentials>
                       <suppress_vpn_notification>0</suppress_vpn_notification>
                       <show_vpn_before_logon>0</show_vpn_before_logon>
                       <use_legacy_vpn_before_logon>0</use_legacy_vpn_before_logon>
                       <current_connection_name>ipsec</current_connection_name>
                       <disable_internet_check>1</disable_internet_check>
               </options>
               <lockdown>
                       <max_attempts>3</max_attempts>
                       <grace_period>120</grace_period>
                       <exceptions>
                               <apps/>
                               <ips/>
                               <domains/>
                               <icdb_domains/>
                       </exceptions>
                       <enabled>0</enabled>
               </lockdown>
               <ipsecvpn>
                       <connections>
                               <connection>
                                       <name>ipsec</name>
                                       <uid>A47A1B4A-01C4-4E19-9A21-3981067058B5</uid>
                                       <machine>0</machine>
                                       <keep_running>0</keep_running>
                                       <disclaimer_msg/>
                                       <single_user_mode>0</single_user_mode>
                                       <type>manual</type>
                                       <ui>
                                               <show_remember_password>1</show_remember_password>
                                               <show_alwaysup>1</show_alwaysup>
                                               <show_autoconnect>1</show_autoconnect>
                                               <show_passcode>0</show_passcode>
                                               <save_username>0</save_username>
                                       </ui>
                                       <redundant_sort_method>0</redundant_sort_method>
                                       <tags>
                                               <allowed/>
                                               <prohibited/>
                                       </tags>
                                       <host_check_fail_warning/>
                                       <ike_settings>
                                               <server>192.0.2.1</server>
                                               <authentication_method>Preshared Key</authentication_method>
                                               <transport_mode>1</transport_mode>
                                               <tcp_port>443</tcp_port>
                                               <udp_port>500</udp_port>
                                               <fgt>1</fgt>
                                               <prompt_certificate>1</prompt_certificate>
                                               <xauth>
                                                      <use_otp>0</use_otp>
                                                      <enabled>1</enabled>
                                                      <prompt_username>1</prompt_username>
                                               </xauth>
                                               <version>2</version>
                                               <mode>aggressive</mode>
                                               <key_life>86400</key_life>
                                               <localid/>
                                               <implied_SPDO>0</implied_SPDO>
                                               <implied_SPDO_timeout>0</implied_SPDO_timeout>
                                               <nat_traversal>1</nat_traversal>
                                               <nat_alive_freq>5</nat_alive_freq>
                                               <enable_local_lan>0</enable_local_lan>
                                               <enable_ike_fragmentation>0</enable_ike_fragmentation>
                                               <mode_config>1</mode_config>
                                               <dpd>1</dpd>
                                               <run_fcauth_system>0</run_fcauth_system>
                                               <sso_enabled>0</sso_enabled>
                                               <ike_saml_port>443</ike_saml_port>
                                               <dpd_retry_count>3</dpd_retry_count>
                                               <dpd_retry_interval>5</dpd_retry_interval>
                                               <networkid>0</networkid>
                                               <auth_data>
                                                      <preshared_key>Enc
4beb1e1c4306fadaaf3409c77e27861e20b21eb51dc331d082bf4c6c272404f0</preshared_key>
                                               </auth_data>
                                               <xauth_timeout>120</xauth_timeout>
                                               <dhgroup>5;15</dhgroup>
                                               <proposals>
                                                      <proposal>AES128|SHA256</proposal>
                                                      <proposal>AES256|SHA256</proposal>
                                               </proposals>
                                       </ike_settings>
                                       <ipsec_settings>
                                               <remote_networks>
                                                      <network>
                                                              <addr>0.0.0.0</addr>
                                                              <mask>0.0.0.0</mask>
                                                      </network>
                                                      <network>
                                                              <addr>::/0</addr>
                                                              <mask>::/0</mask>
                                                      </network>
                                               </remote_networks>
                                               <dhgroup>14</dhgroup>
                                               <key_life_type>seconds</key_life_type>
                                               <key_life_seconds>43200</key_life_seconds>
                                               <key_life_Kbytes>5200</key_life_Kbytes>
                                               <replay_detection>1</replay_detection>
                                               <pfs>1</pfs>
                                               <use_vip>1</use_vip>
                                               <virtualip>
                                                      <type>modeconfig</type>
                                                      <ip>0.0.0.0</ip>
                                                      <mask>0.0.0.0</mask>
                                                      <dnsserver>0.0.0.0</dnsserver>
                                                      <winserver>0.0.0.0</winserver>
                                               </virtualip>
                                               <proposals>
                                                      <proposal>AES128|SHA1</proposal>
                                                      <proposal>AES256|SHA256</proposal>
                                               </proposals>
                                       </ipsec_settings>
                                       <android_cert_path/>
                                       <warn_invalid_server_certificate>1</warn_invalid_server_certificate>
                                       <on_connect>
                                               <script>
                                                      <os>windows</os>
                                                      <script/>
                                               </script>
                                               <script>
                                                      <os>MacOSX</os>
                                                      <script/>
                                               </script>
                                               <script>
                                                      <os>linux</os>
                                                      <script/>
                                               </script>
                                       </on_connect>
                                       <on_disconnect>
                                               <script>
                                                      <os>windows</os>
                                                      <script/>
                                               </script>
                                               <script>
                                                      <os>MacOSX</os>
                                                      <script/>
                                               </script>
                                               <script>
                                                      <os>linux</os>
                                                      <script/>
                                               </script>
                                       </on_disconnect>
                                       <traffic_control>
                                               <enabled>0</enabled>
                                               <mode>1</mode>
                                       </traffic_control>
                               </connection>
                       </connections>
                       <options>
                               <check_for_cert_private_key>0</check_for_cert_private_key>
                               <usesmcardcert>0</usesmcardcert>
                               <uselocalcert>0</uselocalcert>
                               <no_dns_registration>0</no_dns_registration>
                               <usewincert>0</usewincert>
                               <use_win_current_user_cert>1</use_win_current_user_cert>
                               <enable_udp_checksum>0</enable_udp_checksum>
                               <disallow_invalid_server_certificate>0</disallow_invalid_server_certificate>
                               <disable_default_route>0</disable_default_route>
                               <block_ipv6>1</block_ipv6>
                               <beep_if_error>0</beep_if_error>
                               <enhanced_key_usage_mandatory>0</enhanced_key_usage_mandatory>
                               <use_win_local_computer_cert>1</use_win_local_computer_cert>
                               <show_auth_cert_only>0</show_auth_cert_only>
                               <enabled>1</enabled>
                       </options>
               </ipsecvpn>
               <enabled>1</enabled>
               <sslvpn>
                       <connections/>
                       <options>
                               <preferred_dtls_tunnel>0</preferred_dtls_tunnel>
                               <prefer_sslvpn_dns>1</prefer_sslvpn_dns>
                               <negative_split_tunnel_metric/>
                               <no_dns_registration>0</no_dns_registration>
                               <disallow_invalid_server_certificate>0</disallow_invalid_server_certificate>
                               <dnscache_service_control>0</dnscache_service_control>
                               <block_ipv6>1</block_ipv6>
                               <use_gui_saml_auth>0</use_gui_saml_auth>
                               <warn_invalid_server_certificate>1</warn_invalid_server_certificate>
                               <show_auth_cert_only>0</show_auth_cert_only>
                               <enabled>0</enabled>
                       </options>
               </sslvpn>
       </vpn>
       <endpoint_control>
               <ui>
                       <display_vpn>1</display_vpn>
               </ui>
       </endpoint_control>
</forticlient_configuration>
```

<!-- page 2979 -->
## LDAP authentication with IKEv2 using UDP or TCP as transport

### EAP-TTLS for LDAP based user authentication in IKEv2

When configuring IPsec VPNs, the user authentication mechanism used depends on the IKE version in use:

- IKE version 1 uses XAUTH (Extended Authentication) for user authentication.

- IKE version 2 uses EAP (Extensible Authentication Protocol) for user authentication.

XAUTH in IKEv1 natively supports LDAP based user authentication. In IKEv2, LDAP based user authentication is not directly supported through all EAP methods. To authenticate users against an LDAP server in IKEv2, you must use EAP-TTLS (Tunneled Transport Layer Security). EAP-TTLS allows credentials to be securely transmitted between FortiClient and FortiGate over a TLS tunnel, ensuring secure user authentication.

EAP-TTLS configuration is supported on FortiClient EMS and FortiClient version 7.4.3 and later, see EAP-TTLS support for IPsec VPN.

Both FortiClient and FortiClient EMS must be running compatible versions to enable this functionality, see EMS Compatibility chart.

<!-- page 2980 -->

### Transport options: UDP, TCP or Auto mode

Different options can be selected between transport methods such as UDP, TCP, or Auto mode for IKE negotiation and encapsulation of ESP packets.

Traditionally, dial-up IPsec VPNs have used UDP as the transport protocol for IKE negotiations and encrypted traffic. With recent enhancements, IPsec VPNs can now operate over TCP, providing greater flexibility and compatibility in restrictive network environments. Using TCP as transport is beneficial in scenarios where ISPs, firewalls, or proxy servers only allow inbound and outbound TCP traffic and block UDP traffic. You can also specify a custom TCP port for IPsec communication for both FortiGate and FortiClient. For details on configuring a custom TCP port on FortiClient, see IPsec VPN over TCP. For details on configuring a custom TCP port on FortiGate, see Dialup IPsec VPN using custom TCP port on page 2942.

Requirements for using TCP as transport:

- IKE version 2

- FortiClient version 7.4.1 or later, that supports TCP as transport

In Auto mode, IKE initially uses UDP encapsulation. If the UDP connection fails to establish within the defined time threshold, it uses TCP encapsulation as fallback.

**To configure the transport mode:**

```
config vpn ipsec phase1-interface
    edit <name>
        set ike-version 2
        set transport {auto | udp | tcp}
        set auto-transport-threshold <integer>
    next
end
```

| **Command** | **Description** |
|---|---|
| `transport {auto \| udp \| tcp}` | Set the IKE transport protocol: • `auto`: use UDP transport for IKE, with fallback to TCP transport. • `udp`: use UDP transport for IKE. • `tcp`: use TCP transport for IKE. This command is available when `ike-version` is set to `2`. |
| `auto-transport-threshold` `<integer>` | How long to wait for the UDP connection to establish before falling back IKE/IPsec traffic to TCP, in seconds (1 - 300, default = 15). |

On FortiClient EMS, you can configure the transport method using the FortiClient EMS GUI (see Example) or the XML tag `<transport_mode>`.

The available values for this XML tag element include:

| **Value** | **Description** |
|---|---|
| `0` | UDP transport mode. This is the default and used for most VPN connections. |
| **Value** | **Description** |
| `1` | TCP transport mode. This is recommended for use in restrictive networks. |
| `2` | Auto mode. FortiOS dynamically selects the transport mode. |

<!-- page 2981 -->

Here is an example of the `<transport_mode>` element. It does not include all elements required for a functioning VPN connection:

```
<forticlient_configuration>
    <vpn>
        <ipsecvpn>
            <connections>
                <connection>
                        <transport_mode>1</transport_mode>
                </connection>
            </connections>
    </vpn>
</forticlient_configuration>
```

Ensure that the transport settings selected on FortiGate match the settings specified on FortiClient.

### Example

This example demonstrates how to configure an IPsec VPN tunnel using IKEv2 with TCP as the transport protocol and LDAP for user authentication. It also discusses using UDP or Auto mode as transport as an optional step.

On FortiGate, an LDAP server named *LDAP-Server* is pre-configured to connect to LDAP directory server and is referenced in user group named *LDAP-Group*. For configuration steps, see Configuring an LDAP server on page 3367 and User groups on page 3345.

The *Group Name* option is configured to match users who belong to the *Domain Users* group on the LDAP server. As a result, only members of the *Domain Users* group are permitted to connect to the IPsec VPN. For more information on group-based user matching, see Tracking users in each Active Directory LDAP group on page 3376.

FortiClient is managed by FortiClient EMS. To enable support for both TCP transport and EAP-TTLS (required for secure LDAP authentication with IKEv2), ensure that both FortiClient and FortiClient EMS are running version 7.4.3 or later.

**To configure dialup IPsec VPN using IKE version 2 and TCP as transport using GUI:**

**1.** Go to *VPN > VPN Wizard*. **2.** Enter a name for the VPN in the *Tunnel name* field. In this example, it is *dialup_vpn*. **3.** Set *Select a template* to *Remote Access*. **4.** Click *Begin*.

<!-- page 2982 -->

**5.** Configure the *VPN tunnel* settings:

| **Field** | **Value** |
|---|---|
| **VPN client type** | *FortiClient* |
| **Authentication method** | *Pre-shared key* |
| **Pre-shared key** | Enter a suitable key. The same pre-shared key is configured on FortiClient EMS to connect to this IPsec tunnel. |
| **IKE** | *Version 2* |
| **Transport** | *TCP encapsulation* (Optional) Select UDP for UDP as transport. Ensure that UDP is also configured as desired transport when configuring FortiClient EMS. (Optional) Select Auto for Auto as transport. Ensure that Auto mode is also configured as desired transport when configuring FortiClient EMS. |
| **Use Fortinet encapsulation** | *Disable* The Fortinet Inc. encapsulation is RFC 8229 compliant alternative to TCP encapsulation. However, it is not supported by FortiClient. |
| **NAT traversal** | *Enable* |
| **Keepalive frequency** | *10* |
| **EAP peer identification** | *EAP identity request* |
| **User authentication method** | *Phase 1 interface* Select *LDAP-Group* from the dropdown list. Optionally, if you have multiple user groups configured, select *Inherit* *from policy* and then specify the groups. See Using single or multiple user groups for user authentication on page 2992 for details. |
| **DNS Server** | *Use System DNS* |

**6.** Click *Next*. **7.** Configure the *Remote Endpoint* settings:

| **Field** | **Value** |
|---|---|
| **Addresses to assign to** **connected endpoints** | *10.10.2.1-10.10.2.200* |
| **Subnet for connected** **endpoints** | *255.255.255.255* |
| **Security posture gateway** **matching** | *Disable* |
| **EMS SN verification** | *Disable* |
| **Save password** | *Enable* |
| **Field** | **Value** |
| **Auto Connect** | *Disable* |
| **Always up (keep alive)** | *Disable* |

<!-- page 2983 -->

**8.** Click *Next*. **9.** Configure the *Local FortiGate* settings:

| **Field** | **Value** |
|---|---|
| **Incoming interface that** **binds to tunnel** | *wan1(port1)* |
| **Create and add interface to** **zone** | *Disable* |
| **Local interface** | *lan(port2)* |
| **Local Address** | *local_network* Click *+* to create a new address object with *Type* set to *Subnet* and *IP/Netmask* set to *10.10.111.0/24*, if not already configured. |

**10.** Click *Next*. **11.** Review the configuration and click *Submit*.

**To configure dialup IPsec VPN using IKE version 2 and TCP as transport using CLI:**

**1.** Configure a LDAP server on FortiGate:

```
config user ldap
    edit "LDAP-Server"
        set server "203.0.113.1"
        set cnid "sAMAccountName"
        set dn "dc=financial,dc=local"
        set type regular
        set username "financial\\administrator"
        set password *****
        set port 389
    next
end
```

**2.** Configure a user group that uses the LDAP server along with group matching (`group-name`):

```
config user group
    edit "LDAP-Group"
        set member "LDAP-Server"
        config match
            edit 1
                set server-name "LDAP-Server"
                set group-name "CN=Domain Users,CN=Users,DC=financial,DC=local"
            next
        end
    next
end
```

<!-- page 2984 -->
**3.** Configure the internal interface:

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

**4.** Configure the WAN interface. The WAN interface is the interface connected to the ISP. It can be configured in static mode (as shown here), DHCP, or PPPoE mode. It is recommended to configure it with a static IP address to ensure that the IPsec VPN configuration on the FortiClient stays unchanged if the WAN IP changes on the FortiGate. The IPsec tunnel is established over the WAN interface.

```
config system interface
    edit "wan1"
        set vdom "root"
        set ip 203.0.113.123 255.255.255.0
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

**6.** Configure the IPsec phase 1 interface:

```
config vpn ipsec phase1-interface
    edit "dialup_vpn"
        set type dynamic
        set interface "wan1"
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
        set transport tcp
        set assign-ip-from name
        set ipv4-name "client range"
        set dns-mode auto
        set ipv4-split-include "local_network"
        set save-password enable
        set psksecret ******
    next
end
```

<!-- page 2985 -->
To use UDP as transport method:

```
config vpn ipsec phase1-interface
    edit "dialup_vpn"
        set transport udp
    next
end
```

Ensure that UDP is also configured as desired transport when configuring FortiClient EMS. To use UDP as transport method and TCP as fallback if UDP is blocked:

```
config vpn ipsec phase1-interface
    edit "dialup_vpn"
        set transport udp-fallback-tcp
    next
end
```

Ensure that Auto mode is also configured as desired transport when configuring FortiClient EMS. **7.** Configure the IPsec phase 2 interface:

```
config vpn ipsec phase2-interface
    edit "dialup_vpn"
        set phase1name "dialup_vpn"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm
chacha20poly1305
    next
end
```

**8.** Configure a firewall policy to allow client traffic flow over the IPsec VPN tunnel to the FortiGate’s LAN interface:

<!-- page 2986 -->

```
config firewall policy
    edit 1
        set name "inbound"
        set srcintf "for_client"
        set dstintf "lan"
        set srcaddr "client_range"
        set dstaddr "local_network"
        set action accept
        set schedule "always"
        set service "ALL"
    next
end
```

One or more user groups for user authentication can be configured under a single IPsec VPN tunnel. See Using single or multiple user groups for user authentication on page 2992 for details.

**To configure TCP port for dialup IPsec VPN when IKE version 2 is used with TCP as transport:**

```
config system settings
    set ike-tcp-port 443
end
```

| **Command** | **Description** |
|---|---|
| `ike-tcp-port <port>` | Set the TCP port for IKE/IPsec traffic (1 - 65535, default = 443). |

When using TCP port 443 for IKE/IPsec traffic, GUI access can be affected for interfaces that are bound to an IPsec tunnel when the GUI admin port is also using port 443. To ensure continued functionality, change either the IKE/IPsec port or the administrative access port.

**To change the administrative access port:**

```
config system global
    set admin-sport <port>
end
```

| **Command** | **Description** |
|---|---|
| `admin-sport <port>` | Set the administrative access port for HTTPS (1 - 65535, default = 443). |

For port conflicts with ZTNA and SSL VPN, ZTNA and SSL VPN will take precedence. To avoid any port conflicts with other services, review the FortiOS Ports guide for other incoming ports used on the FortiGate.

<!-- page 2987 -->

**To configure the Remote Access profile to use EAP-TTLS with IKEv2 on FortiClient EMS:**

**1.** On FortiClient EMS, navigate to *Endpoint Profiles > Remote Access* and click *Edit* on the *Default* endpoint profile. **2.** Under *VPN Tunnels*, click *Add Tunnel*. **3.** Set *VPN type* as *Manual*. **4.** Click *Next*. **5.** Under *Basic Settings*, enter the following:

| **Field** | **Value** |
|---|---|
| **Name** | *IPsec-IKEv2* |
| **Remote Gateway** | *203.0.113.123* |
| **Authentication Method** | *Pre-shared Key* |
| **Pre-Shared Key** | Enter pre-shared key that was configured on FortiGate’s dialup VPN configuration. |
| **Prompt for Username** | *Enabled* |

**6.** Click *VPN Settings*, enter the following:

| **Field** | **Value** |
|---|---|
| **IKE** | *Version 2* |
| **Address Assignment** | *Mode Config* |
| **Encapsulation** | *IPsec over TCP* (Optional) To use UDP encapsulation, use *IKE UDP Port* and use the required UDP port. Ensure that FortiGate is also configured to use UDP as transport. (Optional) To use Auto mode, use *Auto* and set appropriate *IKE TCP Port* and *IKE UDP Port*. Ensure that FortiGate is also configured to use Auto mode as transport. |
| **IKE TCP Port** | *443* |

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
| **Field** | **Value** |
| **EAP Authentication Method** | *EAP-TTLS/PAP* This setting is available in the GUI of FortiClient 7.4.4 and later. Previously, it could only be set using FortiClient 7.4.3 XML. |
| **Dead Peer Detection** | *Enable* |
| **NAT Traversal** | *Enable* |

<!-- page 2988 -->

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

**9.** Click *Save* to save the VPN Tunnel configuration. **10.** Click *Save* to save *Remote Access* endpoint profile. **11.** If using FortiClient 7.4.3, set the EAP Authentication Method using the XML: **a.** Select the same endpoint profile in the *Endpoint Profiles > Remote Access* tab and click *Edit*. **b.** Select the XML tab to view XML configuration for the *Remote Access* profile. **c.** Click *Edit*. **d.** Edit the XML configuration to include the following:

```
  <forticlient_configuration>
     <vpn>
         <ipsecvpn>
             <connections>
                 <connection>
                     <name>IKEV2-PSK - EAP_TTLS</name>
                     <ike_settings>
                         <authentication_method>Preshared Key</authentication_method>
                         <eap_method>2</eap_method>
                     </ike_settings>
                 </connection>
             </connections>
         </ipsecvpn>
    </vpn>
</forticlient_configuration>
```

<!-- page 2989 -->
**e.** Click *Save*. **12.** On FortiClient endpoint that received the configuration, in the *Remote Access* tab, connect to the applicable IPsec VPN tunnel using LDAP credentials.

**To verify VPN tunnel status using FortiGate GUI:**

**1.** On the FortiGate, go to *Dashboard > Network* and expand the *IPsec* widget. **2.** Find the new tunnel, *dialup_vpn_0* in this example, and check the statuses of the *Phase 1* and *Phase 2* selectors.

Successfully established dialup IPsec VPN tunnels are displayed using a parent name followed by an index, creating a structured and organized association with the parent tunnel. For example, the parent name *for_client* results in tunnel names such as *for_client_0*, *for_client_1*, and so on.

**3.** Hover the cursor over the tunnel name to see additional details.

**To verify VPN tunnel status using FortiGate CLI:**

**1.** Verify the IPsec Phase 1 tunnel status on the FortiGate:

```
# diagnose vpn ike gateway list name dialup_vpn_0
vd: root/0
name: dialup_vpn_0
version: 2
interface: wan1 3
addr: 203.0.113.123:443 -> 198.51.100.254:64007
tun_id: 10.10.2.1/::10.0.0.5
remote_location: 0.0.0.0
network-id: 0
transport: TCP
created: 9s ago
eap-user: johnlocus
2FA: no
peer-id: 198.51.100.254
peer-id-auth: no
assigned IPv4 address: 10.10.2.1/255.255.255.255
nat: me peer
pending-queue: 0
PPK: no
IKE SA: created 1/1
                     established 1/1
                                      time 230/230/230 ms
IPsec SA: created 1/1
                       established 1/1
                                        time 0/0/0 ms
  id/spi: 3 b5472a576bc86fea/7ecec65178be8b3b
  direction: responder
  status: established 9-9s ago = 230ms
  proposal: aes128-sha256
  child: no
  SK_ei: 62a33d927768ab2a-a442c4ed38ce0e40
  SK_er: 224fa89374f4acbd-b14a17f3bc4991eb
  SK_ai: 6d17a5c8e686c9be-b1348327cc844262-86fb3cee982580bb-b554ab3dcd0d84bf
  SK_ar: b152e2366a159f9f-f371e77f020910d4-f166fd50d0ec2a48-7ea85d1b9f80bfb4
  PPK: no
  message-id sent/recv: 0/13
  QKD: no
  PQC-KEM (IKE): no
  PQC-KEM (all IPsec): no
  lifetime/rekey: 86400/86120
  DPD sent/recv: 00000000/00000000
  peer-id: 198.51.100.254
```

<!-- page 2990 -->
Note that FortiGate acts as the responder, establishes the IPsec tunnel with remote FortiClient user with IP 198.51.100.254 over TCP port 443 on its wan1 interface, and dynamically assigns a VPN IP of 10.10.2.1 to FortiClient endpoint. The authenticated username is also displayed in `eap-user` field. **2.** Verify the IPsec Phase 2 tunnel status on the FortiGate:

```
# diagnose vpn tunnel list name dialup_vpn_0
list ipsec tunnel by names in vd 0
------------------------------------------------------
name=dialup_vpn_0 ver=2 serial=5 203.0.113.123:443->198.51.100.254:64007
nexthop=::f07b:1205:c9:ffff:0:0 tun_id=198.51.100.254 tun_id6=::10.0.0.5 status=up dst_mtu=0
weight=1
bound_if=3 real_if=0 lgwy=static/1 tun=intf mode=dial_inst/3 encap=none/74664 options
[123a8]=npu rgwy-chg rport-chg frag-rfc
                                         run_state=0 role=primary accept_traffic=1 overlay_
id=0
parent=dialup_vpn index=0
proxyid_num=1 child_num=0 refcnt=7 ilast=297 olast=42968325 ad=/0
stat: rxp=40 txp=0 rxb=2397 txb=0
dpd: mode=on-demand on=1 status=ok idle=20000ms retry=3 count=0 seqno=0
natt: mode=none draft=0 interval=0 remote_port=0
proxyid=dialup_vpn proto=0 sa=1 ref=2 serial=1 add-route
  src: 0:0.0.0.0-255.255.255.255:0
  dst: 0:10.10.2.1-10.10.2.1:0
  SA:
       ref=3 options=20682 type=00 soft=0 mtu=1280 expire=42891/0B replaywin=2048
       seqno=1 esn=0 replaywin_lastseq=00000028 qat=0 rekey=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=43190/43200
  dec: spi=cec9531d esp=aes key=16 2d5aad4d9e1485cb6581a22dbb0adc83
       ah=sha256 key=32 0ae8d0f3756defc0388d0637481f17da996aa21c146a0cfdf98ff791eae19fd8
  enc: spi=594455d1 esp=aes key=16 dc407cae5fb744f6cb6bf12fd4354aa3
       ah=sha256 key=32 61dcb6744b2bd68a9b27b2249eebac9e9739c07081bff8e906d595399a51189a
  dec:pkts/bytes=40/2397, enc:pkts/bytes=0/0
  npu_flag=00 npu_rgwy=0.0.0.0 npu_lgwy=0.0.0.0 npu_selid=0
  dec_npuid=0 enc_npuid=0 dec_engid=-1 enc_engid=-1 dec_saidx=-1 enc_saidx=-1
```

Note the decryption, encryption, and authentication keys negotiated in Phase 2 to protect subnets under the `src` and `dst` fields. FortiOS also automatically adds the dynamically assigned VPN IP of 10.10.2.1 to its traffic selectors for dialup tunnel dialup_vpn_0.

<!-- page 2991 -->

**To verify traffic through the IPsec tunnel:**

**1.** On the remote FortiClient user with IP address 198.51.100.254, initiate ICMP traffic to a machine in the 10.10.111.0/24 network and verify that traffic goes through:

```
# ping 10.10.111.3
PING 10.10.111.3 (10.10.111.3) 56(84) bytes of data.
64 bytes from 10.10.111.3: icmp_seq=1 ttl=62 time=9.84 ms
64 bytes from 10.10.111.3: icmp_seq=2 ttl=62 time=0.808 ms
```

**2.** On FortiGate, run a sniffer trace for ICMP packets destined to 10.10.111.3:

```
# diagnose sniffer packet any 'host 10.10.111.3’ 4 0 l
Using Original Sniffing Mode
interfaces=[any]
filters=[host 10.10.111.3]
2024-11-05 12:06:05.509711 dialup_vpn_0 in 10.10.2.1 -> 10.10.111.3: icmp: echo request
2024-11-05 12:06:05.509791 lan out 10.10.2.1 -> 10.10.111.3: icmp: echo request
2024-11-05 12:06:05.518809 lan in 10.10.111.3 -> 10.10.2.1: icmp: echo reply
2024-11-05 12:06:05.518899 dialup_vpn_0 out 10.10.111.3 -> 10.10.2.1: icmp: echo reply
```

The ICMP request packets are received on dialup_vpn_0 tunnel interface and routed to the LAN interface. ICMP reply packets are received on the LAN interface and routed back out on dialup_vpn_0 tunnel interface. For more information, see Performing a sniffer trace or packet capture on page 4808. **3.** Optionally, run real time IKE debug using appropriate filters for troubleshooting if the IPsec tunnel does not come up:

```
# diagnose vpn ike log filter rem-addr4 198.51.100.254
# diagnose debug application ike -1
# diagnose debug enable
```

For more information, see VPN IPsec troubleshooting on page 3193.

**To verify LDAP authentication using EAP-TTLS on FortiClient:**

**1.** Ensure that the logging level is set to *Debug* on FortiClient. **2.** After the VPN tunnel establishes on FortiClient, go to the folder located under *C:\%ProgramFiles%\Fortinet\FortiClient\logs\trace\* and open the file *FortiIKE_1.log*. The following shows expected log output for this feature:

```
[7868:11132] [FortiIKE
                        524
                               info] IPsec daemon start ipsec.exe -s FC_{73EFB30F-1CAD-4a7a-
AE2E-150282B6CE25}_000002 -i 2 -g 198.51.100.254 IPsec-IKEv2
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

<!-- page 2992 -->
## Using single or multiple user groups for user authentication

User groups enable remote users to authenticate themselves before establishing a connection to the IPsec VPN tunnel. One or more user groups for user authentication can be configured under a single IPsec VPN tunnel. For information about configuring user groups, see User groups on page 3345.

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

<!-- page 2993 -->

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

Starting with FortiClient 7.4.4, IKEv1 is no longer supported on the client. Therefore, plan accordingly when choosing your IKE version. Use IKEv2 if you plan on deploying FortiClient 7.4.4 and later. Also, FortiClient 7.4.4 does not support IPv6. Use FortiClient 7.4.6 or later.

<!-- page 2994 -->

## Enforcing security posture tag match before dial-up IPsec VPN connection

IPsec dial-up VPN configurations can enforce a ZTNA security posture tag match before clients can establish a VPN tunnel. When a tag is defined on an IKEv2 IPsec tunnel, only the client IP addresses resolved by the tag can establish connection to the tunnel. When multiple tags are used, tags are checked sequentially until a match is made. If no tags match, then the client cannot establish a VPN connection.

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

### Example

A PC (172.16.200.242) makes a connection to the dial-up VPN gateway (172.16.200.4). The following example configuration and outputs show a successful connection with a matching ZTNA security posture tag (`EMS1_` `ZTNA_all_registered_clients`) and an unsuccessful connection when a ZTNA security posture tag cannot be matched.

It is assumed that the following mandatory pre-configurations are complete before configuring VPN:

- FortiGate has established a connection with FortiClient EMS and has synchronized the ZTNA security posture tags, including the `EMS1_ZTNA_all_registered_clients` tag.

- FortiClient is registered to EMS and has the ZTNA security posture tag (`EMS1_ZTNA_all_registered_` `clients`).

In this example, the VPN Wizard is used in the GUI to configure the IPsec tunnel and use the ZTNA tag EMS1_ ZTNA_all_registered_clients. This requires that IKEv2 is enabled. The example mostly uses the default settings in the wizard, but these can be modified as required by your use case.

**To configure the VPN gateway with the GUI:**

**1.** Go to *VPN > VPN Wizard*. **2.** Enter the *Tunnel name*, such as *dialup*. **3.** Set *Select a Template* to *Remote Access* then click *Begin*. **4.** Configure the *VPN tunnel*:

<!-- page 2995 -->

| **VPN client type** | FortiClient |
|---|---|
| **Authentication method** | Pre-shared key |
| **Pre-shared key** | Enter the pre-shared key. |
| **IKE** | Version 2 |
| **Transport** | Auto |
| **NAT traversal** | Enable |
| **EAP peer identification** | EAP identity request |
| **User authentication method** | Phase1 interface Select a user group for user authentication from the drop-down list. |
| **DNS Server** | Use System DNS |
| **Enable IPv4 Split Tunnel** | Enable |

**5.** Click *Next*. **6.** Configure the *Remote endpoint*:

<!-- page 2996 -->

| **Addresses to assign to** **connected endpoints** | Enter the VPN IP address range that needs to be assigned to VPN endpoints: 10.212.134.200-10.212.134.254 |
|---|---|
| **Subnet for connected** **endpoints** | 255.255.255.255 |
| **Security posture gateway** **matching** | Enable |
| **Security posture tags** | Add one or more ZTNA Tags, for example: IP TAG all_registered_clients |
| **EMS SN verification** | Enable |
| **Save password** | Enable |
| **Auto Connect** | Disable |
| **Always up (keep alive)** | Disable |

**7.** Click *Next*. **8.** Configure the *Local FortiGate*:

<!-- page 2997 -->

| **Incoming interface that** **binds to tunnel** | Select the WAN Interface. In this example, that is the interface with IP address 172.16.200.4. |
|---|---|
| **Create and add interface to** **zone** | Enable |
| **Local interface** | Select the LAN interface. In this example, that is the interface that is connected to PC4. |
| **Local Address** | Select a local address to allow access from the VPN. In this example, that is the IP address of PC4. |

**9.** Click *Next*. **10.** Review the configuration. If everything looks correct, click *Submit*.

**To configure the VPN gateway with the CLI:**

```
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
        set transport auto
        set remote-gw-match ztna
        set ipv4-start-ip 10.1.1.1
        set ipv4-end-ip 10.1.1.254
        set dns-mode auto
        set ipv4-split-include "dialup_split"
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

<!-- page 2998 -->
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

<!-- page 2999 -->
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

<!-- page 3000 -->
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

<!-- page 3001 -->
## IPsec IKEv2 VPN 2FA with EAP and certificate authentication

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

| **Setting** | **Description** |
|---|---|
| `eap enable` | Enable EAP to perform user authentication. |
| `eap-cert-auth {*disable \|` `enable}` | Controls whether a client certificate is required (enable) or optional (disable) when EAP is in use (default = disable). When enabled, only clients that present a valid certificate are allowed to connect; FNBAM validates the certificate and matches the peer ID to the phase1 gateway. When disabled, certificate authentication is optional: third-party clients that use EAP-only authentication can connect without a certificate (gateway is matched by IKE using the ID payload), but FortiClient connections that include a certificate are still validated by FNBAM. |
| `peer <user peer>` | Specifies the peer object used to validate the client certificate. When FortiClient presents a certificate, the peer object is evaluated by FNBAM regardless of the `eap-cert-auth` setting. |

### Example

In this example, FortiClient is configured to use an X.509 certificate and EAP to perform certificate and user authentication. The certificate is issued by a CA that is trusted by the FortiGate.

<!-- page 3002 -->

**To configure FortiClient:**

**1.** Go to *Remote Access*, click the sandwich menu, and select *Add a new connection*. **2.** Configure the new VPN connection.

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

<!-- page 3003 -->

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

<!-- page 3004 -->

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

<!-- page 3005 -->
The result shows that the tunnel is established.

### Scenario 2: eap-cert-auth is enabled and FortiGate receives an invalid certificate

In this example, a user peer object is used that does not trust the issuer Eternity-CA.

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
ike V=root:0:fct-eapcert:3: responder preparing EAP identity request
ike V=root:0:fct-eapcert:3: local cert, subject='test1', issuer='Eternity-CA'
ike 0:fct-eapcert:3: enc
…
ike V=root:0:fct-eapcert:3: responder received EAP msg
ike V=root:0:fct-eapcert:3: send EAP message to FNBAM
ike V=root:0:fct-eapcert:3: initiating EAP authentication
ike V=root:0:fct-eapcert: EAP user "bi_local"
ike V=root:0:fct-eapcert: auth group local-group
ike V=root:0:fct-eapcert: EAP 1600011502 pending
ike V=root:0:fct-eapcert:3 EAP 1600011502 result FNBAM_CHALLENGED
ike V=root:0:fct-eapcert: EAP challenged for user "bi_local"
ike V=root:0:fct-eapcert:3: responder preparing EAP pass through message
```

<!-- page 3006 -->
The result shows that the tunnel is not established.

For third-party clients that connect using EAP only (without presenting a certificate), gateway matching continues to be performed by IKE using the ID payload.
