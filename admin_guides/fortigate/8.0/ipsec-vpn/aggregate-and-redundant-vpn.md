---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "IPsec VPN"
title: "Aggregate and redundant VPN"
pages: [3593, 3642]
---

# Aggregate and redundant VPN

<!-- page 3593 -->

The following topics provide instructions on configuring aggregate and redundant VPNs:

- Manual redundant VPN configuration on page 3594

- OSPF with IPsec VPN for network redundancy on page 3597

<!-- page 3594 -->

- IPsec VPN in an HA environment on page 3605

- Packet distribution and redundancy for aggregate IPsec tunnels on page 3612

- Packet distribution for aggregate dial-up IPsec tunnels using location ID on page 3624

- Packet distribution for aggregate static IPsec tunnels in SD-WAN on page 3629

- Packet distribution for aggregate IPsec tunnels using weighted round robin on page 3634

- Redundant hub and spoke VPN on page 3635

## Manual redundant VPN configuration

A FortiGate with two interfaces connected to the internet can be configured to support redundant VPNs to the same remote peer. Four distinct paths are possible for VPN traffic from end to end. If the primary connection fails, the FortiGate can establish a VPN using the other connection.

### Topology

The redundant configuration in this example uses route-based VPNs. The FortiGates must operate in NAT mode and use auto-keying.

This example assumes the redundant VPNs are essentially equal in cost and capability. When the original VPN returns to service, traffic continues to use the replacement VPN until the replacement VPN fails. If the redundant VPN uses more expensive facilities, only use it as a backup while the main VPN is down.

A redundant configuration for each VPN peer includes:

- One phase 1 configuration for each path between the two peers with dead peer detection enabled

- One phase 2 definition for each phase 1 configuration

- One static route for each IPsec interface with different distance values to prioritize the routes

- Two firewall policies per IPsec interface, one for each direction of traffic

**To configure the phase 1 and phase 2 VPN settings:**

**1.** Go to *VPN > IPsec Wizard* and select the *Custom* template. **2.** Enter the tunnel name and click *Next*. **3.** Enter the following phase 1 settings for path 1:

| **Remote Gateway** | Static IP Address |
|---|---|
| **IP Address** | Enter the IP address of the primary interface of the remote peer. |
| **Interface** | Select the primary public interface of this peer. |
| **Dead Peer Detection** | On-Demand |

<!-- page 3595 -->

**4.** Configure the remaining phase 1 and phase 2 settings as needed. **5.** Click *OK*. **6.** Repeat these steps for the remaining paths. **a.** Path 2:

| **Remote Gateway** | Static IP Address |
|---|---|
| **IP Address** | Enter the IP address of the secondary interface of the remote peer. |
| **Interface** | Select the primary public interface of this peer. |
| **Dead Peer Detection** | On-Demand |

**b.** Path 3:

| **Remote Gateway** | Static IP Address |
|---|---|
| **IP Address** | Enter the IP address of the primary interface of the remote peer. |
| **Interface** | Select the secondary public interface of this peer. |
| **Dead Peer Detection** | On-Demand |

**c.** Path 4:

| **Remote Gateway** | Static IP Address |
|---|---|
| **IP Address** | Enter the IP address of the secondary interface of the remote peer. |
| **Interface** | Select the secondary public interface of this peer. |
| **Dead Peer Detection** | On-Demand |

**To configure the static routes:**

**1.** Go to *Network > Static Routes* and click *Create New*. **2.** In the *Destination* field, enter the subnet of the private network. **3.** For *Interface*, select one of the IPsec interfaces on the local peer. **4.** Enter a value for *Administrative Distance*. **5.** Click *OK*. **6.** Repeat these steps for the three remaining paths, and enter different values for *Administrative Distance* to prioritize the paths.

<!-- page 3596 -->

**To configure the firewall policies:**

**1.** Create the policies for the local primary interface: **a.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **b.** Enter the following:

| **Name** | Enter a name for the policy. |
|---|---|
| **Incoming Interface** | Select the local interface to the internal (private) network. |
| **Outgoing Interface** | Select one of the virtual IPsec interfaces. |
| **Source** | All |
| **Destination** | All |
| **Schedule** | Always |
| **Service** | All |
| **Action** | ACCEPT |

**c.** Click *OK*. **d.** Click *Create New* and configure the policy for the other direction of traffic:

| **Name** | Enter a name for the policy. |
|---|---|
| **Incoming Interface** | Select one of the virtual IPsec interfaces. |
| **Outgoing Interface** | Select the local interface to the internal (private) network. |
| **Source** | All |
| **Destination** | All |
| **Schedule** | Always |
| **Service** | All |
| **Action** | ACCEPT |

**e.** In the policy list, drag the VPN policies above any other policies with similar source and destination addresses. **2.** Repeat these steps to create the policies for the three remaining paths.

### Creating a backup IPsec interface

A route-based VPN can be configured to act as a backup IPsec interface when the main VPN is out of service. This can only be configured in the CLI.

The backup feature works on interfaces with static addresses that have dead peer detection enabled. The `monitor` option creates a backup VPN for the specified phase 1 configuration.

<!-- page 3597 -->

**To create a backup IPsec interface:**

```
config vpn ipsec phase1-interface
    edit main_vpn
        set dpd on-demand
        set interface port1
        set nattraversal enable
        set psksecret ********
        set remote-gw 192.168.10.8
        set type static
    next
    edit backup_vpn
        set dpd on-demand
        set interface port2
        set monitor main_vpn
        set nattraversal enable
        set psksecret ********
        set remote-gw 192.168.10.8
        set type static
    next
end
```

## OSPF with IPsec VPN for network redundancy

This is a sample configuration of using OSPF with IPsec VPN to set up network redundancy. Route selection is based on OSPF cost calculation. You can configure ECMP or primary/secondary routes by adjusting OSPF path cost.

Because the GUI can only complete part of the configuration, we recommend using the CLI.

**To configure OSPF with IPsec VPN to achieve network redundancy using the CLI:**

**1.** Configure the WAN interface and static route. Each FortiGate has two WAN interfaces connected to different ISPs. The ISP1 link is for the primary FortiGate and the IPS2 link is for the secondary FortiGate. **a.** Configure HQ1:

```
config system interface
    edit "port1"
        set alias to_ISP1
        set ip 172.16.200.1 255.255.255.0
    next
    edit "port2"
        set alias to_ISP2
        set ip 172.17.200.1 255.255.255.0
    next
end
config router static
    edit 1
        set gateway 172.16.200.3
        set device "port1"
    next
    edit 2
        set gateway 172.17.200.3
        set device "port2"
        set priority 100
    next
end
```

<!-- page 3598 -->
**b.** Configure HQ2:

```
config system interface
    edit "port25"
        set alias to_ISP1
        set ip 172.16.202.1 255.255.255.0
    next
    edit "port26"
        set alias to_ISP2
        set ip 172.17.202.1 255.255.255.0
    next
end
config router static
    edit 1
        set gateway 172.16.202.2
        set device "port25"
    next
    edit 2
        set gateway 172.17.202.2
        set device "port26"
        set priority 100
    next
end
```

**2.** Configure the internal (protected subnet) interface: **a.** Configure HQ1:

```
config system interface
    edit "dmz"
        set ip 10.1.100.1 255.255.255.0
    next
end
```

<!-- page 3599 -->
**b.** Configure HQ2:

```
config system interface
    edit "port9"
        set ip 172.16.101.1 255.255.255.0
    next
end
```

**3.** Configure IPsec phase1-interface and phase-2 interface. On each FortiGate, configure two IPsec tunnels: a primary and a secondary: **a.** Configure HQ1:

```
config vpn ipsec phase1-interface
    edit "pri_HQ2"
        set interface "port1"
        set peertype any
        set net-device enable
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set remote-gw 172.16.202.1
        set psksecret sample1
    next
    edit "sec_HQ2"
        set interface "port2"
        set peertype any
        set net-device enable
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set remote-gw 172.17.202.1
        set psksecret sample2
    next
end
config vpn ipsec phase2-interface
    edit "pri_HQ2"
        set phase1name "pri_HQ2"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm
aes256gcm chacha20poly1305
        set auto-negotiate enable
    next
    edit "sec_HQ2"
        set phase1name "sec_HQ2"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm
aes256gcm chacha20poly1305
        set auto-negotiate enable
    next
end
```

**b.** Configure HQ2:

```
config vpn ipsec phase1-interface
    edit "pri_HQ1"
        set interface "port25"
        set peertype any
        set net-device enable
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set remote-gw 172.16.200.1
        set psksecret sample1
    next
    edit "sec_HQ1"
        set interface "port26"
        set peertype any
        set net-device enable
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set remote-gw 172.17.200.1
        set psksecret sample2
    next
end
config vpn ipsec phase2-interface
    edit "pri_HQ1"
        set phase1name "pri_HQ1"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm
aes256gcm chacha20poly1305
        set auto-negotiate enable
    next
    edit "sec_HQ1"
        set phase1name "sec_HQ1"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm
aes256gcm chacha20poly1305
        set auto-negotiate enable
    next
end
```

<!-- page 3600 -->
**4.** Configure an inbound and outbound firewall policy for each IPsec tunnel: **a.** Configure HQ1:

```
config firewall policy
    edit 1
        set name "pri_inbound"
        set srcintf "pri_HQ2"
        set dstintf "dmz"
        set srcaddr "172.16.101.0"
        set dstaddr "10.1.100.0"
        set action accept
        set schedule "always"
        set service "ALL"
    next
    edit 2
        set name "pri_outbound"
        set srcintf "dmz"
        set dstintf "pri_HQ2"
        set srcaddr "10.1.100.0"
        set dstaddr "172.16.101.0"
        set action accept
        set schedule "always"
        set service "ALL"
    next
    edit 3
        set name "sec_inbound"
        set srcintf "sec_HQ2"
        set dstintf "dmz"
        set srcaddr "172.16.101.0"
        set dstaddr "10.1.100.0"
        set action accept
        set schedule "always"
        set service "ALL"
    next
    edit 4
        set name "sec_outbound"
        set srcintf "dmz"
        set dstintf "sec_HQ2"
        set srcaddr "10.1.100.0"
        set dstaddr "172.16.101.0"
        set action accept
        set schedule "always"
        set service "ALL"
    next
end
```

<!-- page 3601 -->
**b.** Configure HQ2:

```
config firewall policy
    edit 1
        set name "pri_inbound"
        set srcintf "pri_HQ1"
        set dstintf "port9"
        set srcaddr "10.1.100.0"
        set dstaddr "172.16.101.0"
        set action accept
        set schedule "always"
        set service "ALL"
    next
    edit 2
        set name "pri_outbound"
        set srcintf "port9"
        set dstintf "pri_HQ1"
        set srcaddr "10.1.100.0"
        set dstaddr "172.16.101.0"
        set action accept
        set schedule "always"
        set service "ALL"
    next
    edit 3
        set name "sec_inbound"
        set srcintf "sec_HQ1"
        set dstintf "port9"
        set srcaddr "10.1.100.0"
        set dstaddr "172.16.101.0"
        set action accept
        set schedule "always"
        set service "ALL"
    next
    edit 4
        set name "sec_outbound"
        set srcintf "port9"
        set dstintf "sec_HQ1"
        set srcaddr "172.16.101.0"
        set dstaddr "10.1.100.0"
        set action accept
        set schedule "always"
        set service "ALL"
    next
end
```

<!-- page 3602 -->
**5.** Assign an IP address to the IPsec tunnel interface: **a.** Configure HQ1:

```
config system interface
    edit "pri_HQ2"
        set ip 10.10.10.1 255.255.255.255
        set remote-ip 10.10.10.2 255.255.255.255
    next
    edit "sec_HQ2"
        set ip 10.10.11.1 255.255.255.255
        set remote-ip 10.10.11.2 255.255.255.255
    next
end
```

**b.** Configure HQ2:

```
config system interface
    edit "pri_HQ1"
        set ip 10.10.10.2 255.255.255.255
        set remote-ip 10.10.10.1 255.255.255.255
    next
    edit "sec_HQ1"
        set ip 10.10.11.2 255.255.255.255
        set remote-ip 10.10.11.1 255.255.255.255
    next
end
```

**6.** Configure OSPF: **a.** Configure HQ1:

```
config router ospf
    set router-id 1.1.1.1
    config area
        edit 0.0.0.0
        next
    end
    config ospf-interface
        edit "pri_HQ2"
            set interface "pri_HQ2"
            set cost 10
            set network-type point-to-point
        next
        edit "sec_HQ2"
            set interface "sec_HQ2"
            set cost 20
            set network-type point-to-point
        next
    end
    config network
        edit 1
            set prefix 10.10.10.0 255.255.255.0
        next
        edit 2
            set prefix 10.10.11.0 255.255.255.0
        next
        edit 3
            set prefix 10.1.100.0 255.255.255.0
        next
    end
end
```

<!-- page 3603 -->
**b.** Configure HQ2:

```
config router ospf
    set router-id 2.2.2.2
    config area
        edit 0.0.0.0
        next
    end
    config ospf-interface
        edit "pri_HQ1"
            set interface "pri_HQ1"
            set cost 10
            set network-type point-to-point
        next
        edit "sec_HQ1"
            set interface "sec_HQ1"
            set cost 20
            set network-type point-to-point
        next
    end
    config network
        edit 1
            set prefix 10.10.10.0 255.255.255.0
        next
        edit 2
            set prefix 10.10.11.0 255.255.255.0
        next
        edit 3
            set prefix 172.16.101.0 255.255.255.0
        next
    end
end
```

<!-- page 3604 -->
**To check VPN and OSPF states using diagnose and get commands:**

**1.** Run the `HQ1 # diagnose vpn ike gateway list` command. The system should return the following:

```
vd: root/0
name: pri_HQ2
version: 1
interface: port1 11
addr: 172.16.200.1:500 -&gt; 172.16.202.1:500
virtual-interface-addr: 10.10.10.1 -&gt; 10.10.10.2
created: 1024s ago
IKE SA: created 1/1 established 1/1 time 0/0/0 ms
IPsec SA: created 1/3 established 1/2 time 0/5/10 ms
    id/spi: 45 d184777257b4e692/e2432f834aaf5658 direction: responder status: established
1024-1024s ago = 0ms proposal: aes128-sha256 key: 9ed41fb06c983344-189538046f5ad204
lifetime/rekey: 86400/85105 DPD sent/recv: 00000003/00000000
vd: root/0
name: sec_HQ2
version: 1
interface: port2 12
addr: 172.17.200.1:500 -&gt; 172.17.202.1:500
virtual-interface-addr: 10.10.11.1 -&gt; 10.10.11.2
created: 346s ago
IKE SA: created 1/1 established 1/1 time 0/0/0 ms
IPsec SA: created 1/1 established 1/1 time 0/10/15 ms
    id/spi: 48 d909ed68636b1ea5/163015e73ea050b8 direction: initiator status: established 0-0s
ago = 0ms proposal: aes128-sha256 key: b9e93c156bdf4562-29db9fbafa256152 lifetime/rekey:
86400/86099 DPD sent/recv: 00000000/00000000
```

**2.** Run the `HQ1 # diagnose vpn tunnel list` command. The system should return the following:

```
list all ipsec tunnel in vd 0
name=pri_HQ2 ver=1 serial=1 172.16.200.1:0-&gt;172.16.202.1:0 tun_id=172.16.202.1
bound_if=11 lgwy=static/1 tun=intf/0 mode=auto/1 encap=none/528 options[0210]=create_dev frag-
rfc accept_traffic=1
proxyid_num=1 child_num=0 refcnt=14 ilast=2 olast=2 ad=/0
stat: rxp=102 txp=105 rxb=14064 txb=7816
dpd: mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=3
natt: mode=none draft=0 interval=0 remote_port=0
proxyid=pri_HQ2 proto=0 sa=1 ref=2 serial=1 auto-negotiate
    src: 0:0.0.0.0/0.0.0.0:0 dst: 0:0.0.0.0/0.0.0.0:0 SA: ref=3 options=18227 type=00 soft=0
mtu=1438 expire=42254/0B replaywin=2048
        seqno=6a esn=0 replaywin_lastseq=00000067 itn=0
    life: type=01 bytes=0/0 timeout=42932/43200 dec: spi=1071b4ee esp=aes key=16
032036b24a4ec88da63896b86f3a01db
        ah=sha1 key=20 3962933e24c8da21c65c13bc2c6345d643199cdf
    enc: spi=ec89b7e3 esp=aes key=16 92b1d85ef91faf695fca05843dd91626
        ah=sha1 key=20 2de99d1376506313d9f32df6873902cf6c08e454
    dec:pkts/bytes=102/7164, enc:pkts/bytes=105/14936
name=sec_HQ2 ver=1 serial=2 172.17.200.1:0-&gt;172.17.202.1:0 tun_id=172.17.202.1
bound_if=12 lgwy=static/1 tun=intf/0 mode=auto/1 encap=none/528 options[0210]=create_dev frag-
rfc accept_traffic=1
proxyid_num=1 child_num=0 refcnt=14 ilast=3 olast=0 ad=/0
stat: rxp=110 txp=114 rxb=15152 txb=8428
dpd: mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=3
natt: mode=none draft=0 interval=0 remote_port=0
proxyid=sec_HQ2 proto=0 sa=1 ref=2 serial=1 auto-negotiate
    src: 0:0.0.0.0/0.0.0.0:0 dst: 0:0.0.0.0/0.0.0.0:0 SA: ref=3 options=18227 type=00 soft=0
mtu=1438 expire=42927/0B replaywin=2048
        seqno=2 esn=0 replaywin_lastseq=00000002 itn=0
    life: type=01 bytes=0/0 timeout=42931/43200 dec: spi=1071b4ef esp=aes key=16
bcdcabdb7d1c7c695d1f2e0f5441700a
        ah=sha1 key=20 e7a0034589f82eb1af41efd59d0b2565fef8d5da
    enc: spi=ec89b7e4 esp=aes key=16 234240b69e61f6bdee2b4cdec0f33bea
        ah=sha1 key=20 f9d4744a84d91e5ce05f5984737c2a691a3627e8
    dec:pkts/bytes=1/68, enc:pkts/bytes=1/136
```

<!-- page 3605 -->
**3.** Run the `HQ1 # get router info ospf neighbor` command. The system should return the following:

```
OSPF process 0, VRF 0:
Neighbor ID Pri State Dead Time Address Interface
2.2.2.2 1. Full/ - 00:00:37 10.10.10.2 pri_HQ2
2.2.2.2 1. Full/ - 00:00:32 10.10.11.2 sec_HQ2
```

**4.** Run the `HQ1 # get router info routing-table ospf` command. The system should return the following:

```
Routing table for VRF=0
O 172.16.101.0/24 [110/20] via 10.10.10.2, pri_HQ2 , 00:03:21
```

In case the primary tunnel is down after route convergence. **5.** Run the `HQ1 # get router info routing-table ospf` command. The system should return the following:

```
Routing table for VRF=0
O 172.16.101.0/24 [110/110] via 10.10.11.2, sec_HQ2 , 00:00:01
```

## IPsec VPN in an HA environment

This is a sample configuration of site-to-site IPsec VPN in an HA environment.

For this example, set up HA as described in the HA topics. When setting up HA, enable the following options to ensure IPsec VPN traffic is not interrupted during an HA failover:

- `session-pickup` under HA settings.

- `ha-sync-esp-seqno` under IPsec phase1-interface settings.

<!-- page 3606 -->

You can configure IPsec VPN in an HA environment using the GUI or CLI.

In this example, the VPN name for HQ1 is "to_HQ2", and the VPN name for HQ2 is "to_HQ1".

**To configure IPsec VPN in an HA environment in the GUI:**

**1.** Set up IPsec VPN on HQ1 (the HA cluster): **a.** Go to *VPN > IPsec Wizard* and configure the following settings for *VPN Setup*: **i.** Enter a VPN name. **ii.** For *Template Type*, select *Site to Site*. **iii.** For *Remote Device Type*, select *FortiGate*. **iv.** For *NAT Configuration*, set *No NAT between sites*. **v.** Click *Next*. **b.** Configure the following settings for *Authentication*: **i.** For *Remote Device*, select *IP Address*. **ii.** In the *IP address* field, enter *172.16.202.1*. **iii.** For *Outgoing Interface*, select port1. **iv.** For *Authentication Method*, select *Pre-shared Key*. **v.** In the *Pre-shared Key* field, enter an example key. **vi.** Click *Next*. **c.** Configure the following settings for *Policy & Routing*: **i.** From the *Local Interface* dropdown menu, select the local interface. **ii.** Configure the *Local Subnets* as *10.1.100.0/24*. **iii.** Configure the *Remote Subnets* as *172.16.101.0/24*. **iv.** Click *Create*. **2.** Set up IPsec VPN on HQ2: **a.** Go to *VPN > IPsec Wizard* and configure the following settings for *VPN Setup*: **i.** Enter a VPN name. **ii.** For *Template Type*, select *Site to Site*. **iii.** For *Remote Device Type*, select *FortiGate*. **iv.** For *NAT Configuration*, set *No NAT between sites*. **v.** Click *Next*. **b.** Configure the following settings for *Authentication*: **i.** For *Remote Device*, select *IP Address*. **ii.** In the *IP address* field, enter 172.16.200.1. **iii.** For *Outgoing Interface*, select port13. **iv.** For *Authentication Method*, select *Pre-shared Key*.

<!-- page 3607 -->

**v.** In the *Pre-shared Key* field, enter an example key. **vi.** Click *Next*. **c.** Configure the following settings for *Policy & Routing*: **i.** From the *Local Interface* dropdown menu, select the desired local interface. In this example, it is port9. **ii.** Configure the *Local Subnets* as 172.16.101.0. **iii.** Configure the *Remote Subnets* as 10.1.100.0 **iv.** Click *Create*.

**To configure IPsec VPN in an HA environment using the CLI:**

**1.** Configure HA. In this example, two FortiGates work in active-passive mode. The HA heartbeat interfaces are WAN1 and WAN2:

```
config system ha
    set group-name "FGT-HA"
    set mode a-p
    set password sample
    set hbdev "wan1" 50 "wan2" 50
    set session-pickup enable
    set priority 200
    set override-wait-time 10
end
```

**2.** Configure the WAN interface and default route. The WAN interface is the interface connected to the ISP. It can work in static mode (as shown in this example), DHCP, or PPPoE mode. The IPsec tunnel is established over the WAN interface. **a.** Configure HQ1:

```
config system interface
    edit "port1"
        set vdom "root"
        set ip 172.16.200.1 255.255.255.0
    next
end
config router static
    edit 1
        set gateway 172.16.200.3
        set device "port1"
    next
end
```

**b.** Configure HQ2:

```
config system interface
    edit "port25"
        set vdom "root"
        set ip 172.16.202.1 255.255.255.0
    next
end
config router static
    edit 1
        set gateway 172.16.202.2
        set device "port25"
    next
end
```

<!-- page 3608 -->
**3.** Configure the internal (protected subnet) interface. The internal interface connects to the corporate internal network. Traffic from this interface routes out the IPsec VPN tunnel. **a.** Configure HQ1:

```
config system interface
    edit "dmz"
        set vdom "root"
        set ip 10.1.100.1 255.255.255.0
    next
end
```

**b.** Configure HQ2:

```
config system interface
    edit "port9"
        set vdom "root"
        set ip 172.16.101.1 255.255.255.0
    next
end
```

**4.** Configure the IPsec phase1-interface. This example uses PSK as the authentication method. You can also use signature authentication. **a.** Configure HQ1:

```
config vpn ipsec phase1-interface
    edit "to_HQ2"
        set interface "port1"
        set peertype any
        set net-device enable
        set ha-sync-esp-seqno
                               enable
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set remote-gw 172.16.202.1
        set psksecret sample
    next
end
```

**b.** Configure HQ2:

```
config vpn ipsec phase1-interface
    edit "to_HQ1"
        set interface "port25"
        set peertype any
        set net-device enable
        set ha-sync-esp-seqno
                               enable
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set remote-gw 172.16.200.1
        set psksecret sample
    next
end
```

<!-- page 3609 -->
**5.** Configure the IPsec phase2-interface: **a.** Configure HQ1:

```
config vpn ipsec phase2-interface
    edit "to_HQ2"
        set phase1name "to_HQ2"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm
aes256gcm chacha20poly1305
        set auto-negotiate enable
    next
end
```

**b.** Configure HQ2:

```
config vpn ipsec phase2-interface
    edit "to_HQ1"
        set phase1name "to_HQ1"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm
aes256gcm chacha20poly1305
        set auto-negotiate enable
    next
end
```

**6.** Configure static routes. Two static routes are added to reach the remote protected subnet. The blackhole route is important to ensure IPsec traffic does not match the default route when the IPsec tunnel is down. **a.** Configure HQ1:

```
config router static
    edit 2
        set dst 172.16.101.0 255.255.255.0
        set device "to_HQ2"
    next
    edit 3
        set dst 172.16.101.0 255.255.255.0
        set blackhole enable
        set distance 254
    next
end
```

**b.** Configure HQ2:

```
config router static
    edit 2
        set dst 10.1.100.0 255.255.255.0
        set device "to_HQ1"
    next
    edit 3
        set dst 10.1.100.0 255.255.255.0
        set blackhole enable
        set distance 254
    next
end
```

<!-- page 3610 -->
**7.** Configure two firewall policies to allow bi-directional IPsec traffic flow over the IPsec tunnel: **a.** Configure HQ1:

```
config firewall policy
    edit 1
        set name "inbound"
        set srcintf "to_HQ2"
        set dstintf "dmz"
        set srcaddr "172.16.101.0"
        set dstaddr "10.1.100.0"
        set action accept
        set schedule "always"
        set service "ALL"
    next
    edit 2
        set name "outbound"
        set srcintf "dmz"
        set dstintf "to_HQ2"
        set srcaddr "10.1.100.0"
        set dstaddr "172.16.101.0"
        set action accept
        set schedule "always"
        set service "ALL"
    next
end
```

**b.** Configure HQ2:

```
config firewall policy
    edit 1
        set name "inbound"
        set srcintf "to_HQ1"
        set dstintf "port9"
        set srcaddr "10.1.100.0"
        set dstaddr "172.16.101.0"
        set action accept
        set schedule "always"
        set service "ALL"
    next
    edit 2
        set name "outbound"
        set srcintf "port9"
        set dstintf "to_HQ1"
        set srcaddr "172.16.101.0"
        set dstaddr "10.1.100.0"
        set action accept
        set schedule "always"
        set service "ALL"
    next
end
```

<!-- page 3611 -->
**8.** Use the following `diagnose` commands to check IPsec phase1/phase2 interface status including the sequence number on the secondary FortiGate. The `diagnose debug application ike -1` command is the key to troubleshoot why the IPsec tunnel failed to establish. **a.** Run the `HQ1 # diagnose vpn ike gateway list` command. The system should return the following:

```
vd: root/0
name: to_HQ2
version: 1
interface: port1 11
addr: 172.16.200.1:500 -> 172.16.202.1:500
created: 5s ago
IKE SA: created 1/1 established 1/1 time 0/0/0 ms
IPsec SA: created 2/2 established 2/2 time 0/0/0 ms
    id/spi: 12 6e8d0532e7fe8d84/3694ac323138a024 direction: responder status: established
5-5s ago = 0ms proposal: aes128-sha256 key: b3efb46d0d385aff-7bb9ee241362ee8d
lifetime/rekey: 86400/86124 DPD sent/recv: 00000000/00000000
```

**b.** Run the `HQ1 # diagnose vpn tunnel list` command. The system should return the following:

```
list all ipsec tunnel in vd 0
name=to_HQ2 ver=1 serial=1 172.16.200.1:0->172.16.202.1:0 tun_id=172.16.202.1
bound_if=11 lgwy=static/1 tun=intf/0 mode=auto/1 encap=none/528 options[0210]=create_dev
frag-rfc accept_traffic=1
proxyid_num=1 child_num=0 refcnt=11 ilast=7 olast=87 ad=/0
stat: rxp=0 txp=0 rxb=0 txb=0
dpd: mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=0
natt: mode=none draft=0 interval=0 remote_port=0
proxyid=to_HQ2 proto=0 sa=1 ref=2 serial=1 auto-negotiate
    src: 0:0.0.0.0/0.0.0.0:0 dst: 0:0.0.0.0/0.0.0.0:0 SA: ref=3 options=18227 type=00
soft=0 mtu=1438 expire=42927/0B replaywin=2048
        seqno=1 esn=0 replaywin_lastseq=00000000 itn=0
    life: type=01 bytes=0/0 timeout=42930/43200 dec: spi=ef9ca700 esp=aes key=16
a2c6584bf654d4f956497b3436f1cfc7
        ah=sha1 key=20 82c5e734bce81e6f18418328e2a11aeb7baa021b
    enc: spi=791e898e esp=aes key=16 0dbb4588ba2665c6962491e85a4a8d5a
        ah=sha1 key=20 2054b318d2568a8b12119120f20ecac97ab730b3
    dec:pkts/bytes=0/0, enc:pkts/bytes=0/0
```

ESP seqno synced to primary FortiGate every five minutes, and big gap between primary and secondary to ensure that no packet is dropped after HA failover caused by tcp-replay. Check ESP sequence number synced on secondary FortiGate. **c.** Run the `HQ1 # execute ha manage 0 admin` command. **d.** Run the `HQ1-Sec # diagnose vpn tunnel list` command. The system should return the following:

<!-- page 3612 -->

```
list all ipsec tunnel in vd 0
name=to_HQ2 ver=1 serial=1 172.16.200.1:0->172.16.202.1:0 tun_id=172.16.202.1
bound_if=11 lgwy=static/1 tun=intf/0 mode=auto/1 encap=none/528 options[0210]=create_dev
frag-rfc accept_traffic=1
proxyid_num=1 child_num=0 refcnt=11 ilast=13 olast=274 ad=/0
stat: rxp=0 txp=0 rxb=0 txb=0
dpd: mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=0
natt: mode=none draft=0 interval=0 remote_port=0
proxyid=to_HQ2 proto=0 sa=1 ref=2 serial=1 auto-negotiate
    src: 0:0.0.0.0/0.0.0.0:0 dst: 0:0.0.0.0/0.0.0.0:0 SA: ref=3 options=27 type=00 soft=0
mtu=1280 expire=42740/0B replaywin=2048
        seqno=47868c01 esn=0 replaywin_lastseq=00000000 itn=0
    life: type=01 bytes=0/0 timeout=42930/43200 dec: spi=ef9ca700 esp=aes key=16
a2c6584bf654d4f956497b3436f1cfc7
        ah=sha1 key=20 82c5e734bce81e6f18418328e2a11aeb7baa021b
    enc: spi=791e898e esp=aes key=16 0dbb4588ba2665c6962491e85a4a8d5a
        ah=sha1 key=20 2054b318d2568a8b12119120f20ecac97ab730b3
    dec:pkts/bytes=0/0, enc:pkts/bytes=0/0
```

## Packet distribution and redundancy for aggregate IPsec tunnels

This is a sample configuration of a multiple site-to-site IPsec VPN that uses an IPsec aggregate interface to set up redundancy and traffic load-balancing. The VPN tunnel interfaces must have `net-device` disabled in order to be members of the IPsec aggregate.

Each FortiGate has two WAN interfaces connected to different ISPs. OSPF runs over the IPsec aggregate in this configuration.

The supported load balancing algorithms are: L3, L4, round-robin (default), weighted round-robin, and redundant. The first four options allow traffic to be load-balanced, while the last option (redundant) uses the first tunnel that is up for all traffic.

Dynamic routing can run on the aggregate interface, and it can be a member interface in SD-WAN (not shown in this configuration).

### Configuring the HQ1 FortiGate in the GUI

There are five steps to configure the FortiGate:

<!-- page 3613 -->

**1.** Create the IPsec tunnels. **2.** Create the IPsec aggregate. **3.** Configure the firewall policies. **4.** Configure the aggregate VPN interface IPs. **5.** Configure OSPF.

**To create the IPsec tunnels:**

**1.** Go to *VPN > IPsec Wizard* and select the *Custom* template. **2.** For *Name*, enter pri_HQ2 and click *Next*. **3.** Enter the following:

> **Phase 1**

| IP Address | 172.16.202.1 |
|---|---|
| Interface | port1 |
| Device creation | Disabled |
| Aggregate member | Enabled |
| Authentication Method | Pre-shared Key |
| Pre-shared Key | Enter the secure key |
| IKE Mode | Aggressive |
| Peer Options Accept Types | Any peer ID |

> **Phase 2**

| Auto-negotiate | Enable |
|---|---|

**4.** Configure the other settings as needed. **5.** Click *OK*. **6.** Create another tunnel named sec_HQ2 with the following settings:

> **Phase 1**

| IP Address | 172.17.202.1 |
|---|---|
| Interface | port2 |
| Device creation | Disabled |
| Aggregate member | Enabled |
| Authentication Method | Pre-shared Key |
| Pre-shared Key | Enter the secure key |
| IKE Mode | Aggressive |
| Peer Options Accept Types | Any peer ID |

> **Phase 2**

| Auto-negotiate | Enable |
|---|---|

<!-- page 3614 -->

**To create the IPsec aggregate:**

**1.** Go to *VPN > IPsec Tunnels* and click *Create New > IPsec Aggregate*. **2.** For *Name*, enter agg_HQ2. **3.** Select a load balancing algorithm. **4.** From the *Tunnel* dropdown, select the tunnels that you created previously (*pri_HQ2* and *sec_HQ2*). If required, enter weights for each tunnel. **5.** Click *OK*.

**To configure the firewall policies:**

**1.** Go to *Policy & Objects > Firewall Policy*. **2.** Create an inbound traffic policy with the following settings:

| Name | inbound |
|---|---|
| Incoming Interface | agg_HQ2 |
| Outgoing Interface | dmz |
| Source | 172.16.101.0 |
| Destination | 10.1.100.0 |
| Schedule | always |
| Action | ACCEPT |
| Service | ALL |

**3.** Click *OK*. **4.** Create an outbound traffic policy with the following settings:

| Name | outbound |
|---|---|
| Incoming Interface | dmz |
| Outgoing Interface | agg_HQ2 |
| Source | 10.1.100.0 |
| Destination | 172.16.101.0 |
| Schedule | always |
| Action | ACCEPT |
| Service | ALL |

**To configure the aggregate VPN interface IPs:**

**1.** Go to *Network > Interfaces* and edit agg_HQ2. **2.** For *IP*, enter 10.10.10.1. **3.** For *Remote IP/Netmask*, enter 10.10.10.2 255.255.255.255. **4.** Click *OK*.

<!-- page 3615 -->

**To configure OSPF:**

**1.** Go to *Network > OSPF*. **2.** For *Router ID*, enter 1.1.1.1. **3.** In the *Areas* table, click *Create New*. **a.** For *Area ID*, enter 0.0.0.0. **b.** Click *OK*. **4.** In the *Networks* table, click *Create New*. **a.** Set the *Area* to *0.0.0.0*. **b.** For *IP/Netmask*, enter 10.1.100.0/24. **c.** Click *OK*. **d.** Click *Create New*. **e.** For *IP/Netmask*, enter 10.10.10.0/24. **f.** Click *OK*. **5.** Click *Apply*.

### Configuring the HQ2 FortiGate in the GUI

There are five steps to configure the FortiGate:

**1.** Create the IPsec tunnels. **2.** Create the IPsec aggregate. **3.** Configure the firewall policies. **4.** Configure the aggregate VPN interface IPs. **5.** Configure OSPF.

**To create the IPsec tunnels:**

**1.** Go to *VPN > IPsec Wizard* and select the *Custom* template. **2.** For *Name*, enter pri_HQ1 and click *Next*. **3.** Enter the following:

> **Phase 1**

| IP Address | 172.16.200.1 |
|---|---|
| Interface | port25 |
| Device creation | Disabled |
| Aggregate member | Enabled |
| Authentication Method | Pre-shared Key |
| Pre-shared Key | Enter the secure key |
| IKE Mode | Aggressive |
| Peer Options Accept Types | Any peer ID |

<!-- page 3616 -->

> **Phase 2**

| Auto-negotiate | Enable |
|---|---|

**4.** Configure the other settings as needed. **5.** Click *OK*. **6.** Create another tunnel named sec_HQ1 with the following settings:

> **Phase 1**

| IP Address | 172.17.200.1 |
|---|---|
| Interface | port26 |
| Device creation | Disabled |
| Aggregate member | Enabled |
| Authentication Method | Pre-shared Key |
| Pre-shared Key | Enter the secure key |
| IKE Mode | Aggressive |
| Peer Options Accept Types | Any peer ID |

> **Phase 2**

| Auto-negotiate | Enable |
|---|---|

**To create the IPsec aggregate:**

**1.** Go to *VPN > IPsec Tunnels* and click *Create New > IPsec Aggregate*. **2.** For *Name*, enter agg_HQ1. **3.** Select a load balancing algorithm. **4.** From the *Tunnel* dropdown, select the tunnels that you created previously (*pri_HQ1* and *sec_HQ1*). If required, enter weights for each tunnel. **5.** Click *OK*.

**To configure the firewall policies:**

**1.** Go to *Policy & Objects > Firewall Policy*. **2.** Create an inbound traffic policy with the following settings:

| Name | inbound |
|---|---|
| Incoming Interface | agg_HQ1 |
| Outgoing Interface | port9 |
| Source | 10.1.100.0 |
| Destination | 172.16.101.0 |
| Schedule | always |
| Action | ACCEPT |
| Service | ALL |

<!-- page 3617 -->

**3.** Click *OK*. **4.** Create an outbound traffic policy with the following settings:

| Name | outbound |
|---|---|
| Incoming Interface | port9 |
| Outgoing Interface | agg_HQ1 |
| Source | 172.16.101.0 |
| Destination | 10.1.100.0 |
| Schedule | always |
| Action | ACCEPT |
| Service | ALL |

**To configure the aggregate VPN interface IPs:**

**1.** Go to *Network > Interfaces* and edit agg_HQ1. **2.** For *IP*, enter 10.10.10.2. **3.** For *Remote IP/Netmask*, enter 10.10.10.1 255.255.255.255. **4.** Click *OK*.

**To configure OSPF:**

**1.** Go to *Network > OSPF*. **2.** For *Router ID*, enter 2.2.2.2. **3.** In the *Areas* table, click *Create New*. **a.** For *Area ID*, enter 0.0.0.0. **b.** Click *OK*. **4.** In the *Networks* table, click *Create New*. **a.** Set the *Area* to *0.0.0.0*. **b.** For *IP/Netmask*, enter 172.16.101.0/24. **c.** Click *OK*. **d.** Click *Create New*. **e.** For *IP/Netmask*, enter 10.10.10.0/24. **f.** Click *OK*. **5.** Click *Apply*.

<!-- page 3618 -->

### Monitoring the traffic in the GUI

**To monitor the traffic:**

**1.** Go to *Dashboard > Network* , hover over the *IPsec* widget, then click *Expand to Full Screen*. **2.** Expand the aggregate tunnel in the table to view statistics for each aggregate member.

### Configuring the HQ1 FortiGate in the CLI

There are six steps to configure the FortiGate:

**1.** Configure the interfaces. **2.** Configure two IPsec phase 1 and phase 2 interfaces. **3.** Configure the IPsec aggregate. **4.** Configure the firewall policies. **5.** Configure the aggregate VPN interface IPs. **6.** Configure OSPF.

**To configure the interfaces:**

**1.** Configure port1, port2, and dmz as shown in the topology diagram.

**To configure two IPsec phase 1 and phase 2 interfaces:**

```
config vpn ipsec phase1-interface
    edit "pri_HQ2"
        set interface "port1"
        set peertype any
        set net-device disable
        set aggregate-member enable
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set remote-gw 172.16.202.1
        set psksecret sample1
    next
    edit "sec_HQ2"
        set interface "port2"
        set peertype any
        set net-device disable
        set aggregate-member enable
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set remote-gw 172.17.202.1
        set psksecret sample2
    next
end
config vpn ipsec phase2-interface
    edit "pri_HQ2"
        set phase1name "pri_HQ2"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm
chacha20poly1305
        set auto-negotiate enable
    next
    edit "sec_HQ2"
        set phase1name "sec_HQ2"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm
chacha20poly1305
        set auto-negotiate enable
    next
end
```

<!-- page 3619 -->
**To configure the IPsec aggregate:**

```
config system ipsec-aggregate
    edit "agg_HQ2"
        set member "pri_HQ2" "sec_HQ2"
    next
end
```

**To configure the firewall policies:**

```
config firewall policy
    edit 1
        set name "inbound"
        set srcintf "agg_HQ2"
        set dstintf "dmz"
        set srcaddr "172.16.101.0"
        set dstaddr "10.1.100.0"
        set action accept
        set schedule "always"
        set service "ALL"
    next
    edit 2
        set name "outbound"
        set srcintf "dmz"
        set dstintf "agg_HQ2"
        set srcaddr "10.1.100.0"
        set dstaddr "172.16.101.0"
        set action accept
        set schedule "always"
        set service "ALL"
    next
end
```

**To configure the aggregate VPN interface IPs:**

```
  config system interface
     edit "agg_HQ2"
         set ip 10.10.10.1 255.255.255.255
         set remote-ip 10.10.10.2 255.255.255.255
    next
end
```

<!-- page 3620 -->
**To configure OSPF:**

```
config router ospf
    set router-id 1.1.1.1
    config area
        edit 0.0.0.0
        next
    end
    config network
        edit 1
            set prefix 10.1.100.0 255.255.255.0
        next
        edit 2
            set prefix 10.10.10.0 255.255.255.0
        next
    end
end
```

### Configuring the HQ2 FortiGate in the CLI

There are six steps to configure the FortiGate:

**1.** Configure the interfaces. **2.** Configure two IPsec phase 1 and phase 2 interfaces. **3.** Configure the IPsec aggregate. **4.** Configure the firewall policies. **5.** Configure the aggregate VPN interface IPs. **6.** Configure OSPF.

**To configure the interfaces:**

**1.** Configure port25, port26, and port9 as shown in the topology diagram.

**To configure two IPsec phase 1 and phase 2 interfaces:**

```
config vpn ipsec phase1-interface
    edit "pri_HQ1"
        set interface "port25"
        set peertype any
        set net-device disable
        set aggregate-member enable
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set remote-gw 172.16.200.1
        set psksecret sample1
    next
    edit "sec_HQ1"
        set interface "port26"
        set peertype any
        set net-device disable
        set aggregate-member enable
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set remote-gw 172.17.200.1
        set psksecret sample2
    next
end
config vpn ipsec phase2-interface
    edit "pri_HQ1"
        set phase1name "pri_HQ1"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm
chacha20poly1305
        set auto-negotiate enable
    next
    edit "sec_HQ1"
        set phase1name "sec_HQ1"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm
chacha20poly1305
        set auto-negotiate enable
    next
end
```

<!-- page 3621 -->
**To configure the IPsec aggregate:**

```
config system ipsec-aggregate
    edit "agg_HQ1"
        set member "pri_HQ1" "sec_HQ1"
    next
end
```

**To configure the firewall policies:**

```
config firewall policy
    edit 1
        set name "inbound"
        set srcintf "agg_HQ1"
        set dstintf "port9"
        set srcaddr "10.1.100.0"
        set dstaddr "172.16.101.0"
        set action accept
        set schedule "always"
        set service "ALL"
    next
    edit 2
        set name "outbound"
        set srcintf "port9"
        set dstintf "agg_HQ1"
        set srcaddr "172.16.101.0"
        set dstaddr "10.1.100.0"
        set action accept
        set schedule "always"
        set service "ALL"
    next
end
```

<!-- page 3622 -->
**To configure the aggregate VPN interface IPs:**

```
config system interface
    edit "agg_HQ1"
        set ip 10.10.10.2 255.255.255.255
        set remote-ip 10.10.10.1 255.255.255.255
    next
end
```

**To configure OSPF:**

```
config router ospf
    set router-id 2.2.2.2
    config area
        edit 0.0.0.0
        next
    end
    config network
        edit 1
            set prefix 172.16.101.0 255.255.255.0
        next
        edit 2
            set prefix 10.10.10.0 255.255.255.0
        next
    end
end
```

### Monitoring the traffic in the CLI

**To view debugging information:**

**1.** Verify the status of the phase 1 IKE SAs:

```
# diagnose vpn ike gateway list
vd: root/0
name: pri_HQ2
version: 1
interface: port1 11
addr: 172.16.200.1:500 -&gt; 172.16.202.1:500
 tun_id: 172.16.202.1
created: 1520s ago
IKE SA: created 1/2 established 1/1 time 10/10/10 ms
IPsec SA: created 2/2 established 1/1 time 0/0/0 ms
    id/spi: 173 dcdede154681579b/e32f4c48c4349fc0 direction: responder status: established
1498-1498s ago = 10ms proposal: aes128-sha256 key: d7230a68d7b83def-588b94495cfa9d38
lifetime/rekey: 86400/84631 DPD sent/recv: 0000000d/00000006
vd: root/0
name: sec_HQ2
version: 1
interface: port2 12
addr: 172.17.200.1:500 -&gt; 172.17.202.1:500
created: 1520s ago
IKE SA: created 1/2 established 1/1 time 10/10/10 ms
IPsec SA: created 2/2 established 1/1 time 0/0/0 ms
    id/spi: 174 a567bd7bf02a04b5/4251b6254660aee2 direction: responder status: established
1498-1498s ago = 10ms proposal: aes128-sha256 key: 9f44f500c28d8de6-febaae9d1e6a164c
lifetime/rekey: 86400/84631 DPD sent/recv: 00000008/0000000c
```

<!-- page 3623 -->
**2.** Verify the phase 2 IPsec tunnel SAs:

```
# diagnose vpn tunnel list
list all ipsec tunnel in vd 0
name=sec_HQ2 ver=1 serial=2 172.17.200.1:0-&gt;172.17.202.1:0 tun_id=172.17.202.1
bound_if=5 lgwy=static/1 tun=intf/0 mode=auto/1 encap=none/512 options[0200]=frag-rfc run_
state=1 accept_traffic=1
proxyid_num=1 child_num=0 refcnt=7 ilast=5 olast=5 ad=/0
stat: rxp=39 txp=40 rxb=5448 txb=2732
dpd: mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=15
natt: mode=none draft=0 interval=0 remote_port=0
proxyid=sec_HQ2 proto=0 sa=1 ref=2 serial=2 auto-negotiate
    src: 0:0.0.0.0/0.0.0.0:0 dst: 0:0.0.0.0/0.0.0.0:0 SA: ref=3 options=18227 type=00 soft=0
mtu=1438 expire=41230/0B replaywin=2048
        seqno=29 esn=0 replaywin_lastseq=00000028 itn=0
    life: type=01 bytes=0/0 timeout=42899/43200 dec: spi=1071b4f9 esp=aes key=16
1f4dbb78bea8e97650b52d8170b5ece7
        ah=sha1 key=20 cd9bf2de0f49296cf489dd915d7baf6d78bc8f12
    enc: spi=ec89b7ee esp=aes key=16 0546efecd0d1b9ba5944f635896e4404
        ah=sha1 key=20 34599bc7dc25e1ce63ac9615bd50928ce0667dc8
    dec:pkts/bytes=39/2796, enc:pkts/bytes=40/5456
name=pri_HQ2 ver=1 serial=1 172.16.200.1:0-&gt;172.16.202.1:0 tun_id=172.16.202.1
bound_if=11 lgwy=static/1 tun=intf/0 mode=auto/1 encap=none/512 options[0200]=frag-rfc run_
state=1 accept_traffic=1
proxyid_num=1 child_num=0 refcnt=5 ilast=15 olast=15 ad=/0
stat: rxp=38 txp=39 rxb=5152 txb=2768
dpd: mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=20
natt: mode=none draft=0 interval=0 remote_port=0
proxyid=pri_HQ2 proto=0 sa=1 ref=2 serial=2 auto-negotiate
    src: 0:0.0.0.0/0.0.0.0:0 dst: 0:0.0.0.0/0.0.0.0:0 SA: ref=3 options=18227 type=00 soft=0
mtu=1438 expire=41231/0B replaywin=2048
        seqno=28 esn=0 replaywin_lastseq=00000027 itn=0
    life: type=01 bytes=0/0 timeout=42900/43200 dec: spi=1071b4f8 esp=aes key=16
142cce377b3432ba41e64128ade6848c
        ah=sha1 key=20 20e64947e2397123f561584321adc0e7aa0c342d
    enc: spi=ec89b7ed esp=aes key=16 2ec13622fd60dacce3d28ebe5fe7ab14
        ah=sha1 key=20 c1787497508a87f40c73c0db0e835c70b3c3f42d
    dec:pkts/bytes=38/2568, enc:pkts/bytes=39/5432
```

<!-- page 3624 -->
**3.** Debug the IPsec aggregation list:

```
# diagnose sys ipsec-aggregate list
agg_HQ2 algo=RR member=2 run_tally=2
members:
    pri_HQ2
    sec_HQ2
```

**4.** Verify the OSPF neighbor information:

```
# get router info ospf neighbor
OSPF process 0, VRF 0:
Neighbor ID Pri State Dead Time Address Interface
2.2.2.2 1. Full/ - 00:00:34 10.10.10.2 agg1_HQ2
```

**5.** Verify the OSPF routing table:

```
# get router info routing-table ospf
Routing table for VRF=0
O 172.16.101.0/24 [110/20] via 10.10.10.2, agg1_HQ2 , 00:18:43
```

## Packet distribution for aggregate dial-up IPsec tunnels using location ID

To support per-packet load balancing on aggregate dial-up IPsec tunnels between sites, each spoke must be configured with a location ID. On the hub, per-packet load balancing is performed on the tunnels in the IPsec aggregate that have the same location ID.

Multiple dial-up VPN tunnels from the same location can be aggregated on the VPN hub and load balanced based on the configured load balance algorithm.

IPsec traffic cannot be offloaded to the NPU.

### Example

In this example, an IPsec aggregate tunnel is formed between two dial-up IPsec tunnels in order to support per-packet load balancing.

<!-- page 3625 -->

**To configure the client FortiGate (FGT-A):**

**1.** Configure the IPsec tunnels:

```
config vpn ipsec phase1-interface
    edit "client1"
        set interface "port1"
        set peertype any
        set net-device disable
        set aggregate-member enable
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set remote-gw 172.16.200.4
        set psksecret **********
    next
    edit "client2"
        set interface "wan1"
        set peertype any
        set net-device disable
        set aggregate-member enable
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set remote-gw 173.1.1.1
        set psksecret **********
    next
end
```

**2.** Configure an aggregate of the IPsec tunnels:

```
config system ipsec-aggregate
    edit "agg1"
        set member "client1" "client2"
    next
end
```

**3.** Configure the location ID:

```
config system settings
    set location-id 1.1.1.1
end
```

**To configure the server FortiGate (FGT-B):**

**1.** Configure the IPsec tunnels:

```
config vpn ipsec phase1-interface
    edit "server1"
        set type dynamic
        set interface "mgmt1"
        set peertype any
        set net-device disable
        set aggregate-member enable
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set dpd on-idle
        set psksecret ***********
        set dpd-retryinterval 60
    next
    edit "server2"
        set type dynamic
        set interface "port27"
        set peertype any
        set net-device disable
        set aggregate-member enable
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set dpd on-idle
        set psksecret **********
        set dpd-retryinterval 60
    next
end
config vpn ipsec phase2-interface
    edit "server1"
        set phase1name "server1"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm
chacha20poly1305
    next
    edit "server2"
        set phase1name "server2"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm
chacha20poly1305
    next
end
```

<!-- page 3626 -->
**2.** Configure an aggregate of the IPsec tunnels:

```
config system ipsec-aggregate
    edit "server"
        set member "server1" "server2"
    next
end
```

**3.** Configure a firewall policy:

```
config firewall policy
    edit 1
        set srcintf "server"
        set dstintf "port9"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
    next
end
```

<!-- page 3627 -->
**To check the IPsec tunnel and aggregate state:**

**1.** List all of the VPN tunnels:

```
FGDocs # diagnose vpn tunnel list
list all ipsec tunnel in vd 0
------------------------------------------------------
name=server1 ver=1 serial=1 172.16.200.4:500->0.0.0.0:500 tun_id=1.0.0.0 dst_mtu=0 dpd-link=on
remote_location=0.0.0.0 weight=1
bound_if=4 lgwy=static/1 tun=tunnel/15 mode=dialup/2 encap=none/4616 options[1208]=npu frag-
rfc
     accept_traffic=1 overlay_id=0
proxyid_num=0 child_num=2 refcnt=4 ilast=14210 olast=14210 ad=/0
stat: rxp=798921 txp=819074 rxb=121435992 txb=68802216
dpd: mode=on-idle on=0 idle=60000ms retry=3 count=0 seqno=0
natt: mode=none draft=0 interval=0 remote_port=0
run_tally=0
------------------------------------------------------
name=server2 ver=1 serial=2 173.1.1.1:500->0.0.0.0:500 tun_id=2.0.0.0 dst_mtu=0 dpd-link=on
remote_location=0.0.0.0 weight=1
bound_if=17 lgwy=static/1 tun=tunnel/15 mode=dialup/2 encap=none/4616 options[1208]=npu frag-
rfc
     accept_traffic=1 overlay_id=0
proxyid_num=0 child_num=1 refcnt=3 ilast=14177 olast=14177 ad=/0
stat: rxp=836484 txp=819111 rxb=137429352 txb=80046050
dpd: mode=on-idle on=0 idle=60000ms retry=3 count=0 seqno=0
natt: mode=none draft=0 interval=0 remote_port=0
run_tally=0
------------------------------------------------------
name=server1_0 ver=1 serial=8 172.16.200.4:500->172.16.200.1:500 tun_id=172.16.200.1 dst_
mtu=1500 dpd-link=on remote_location=1.1.1.1 weight=1
bound_if=4 lgwy=static/1 tun=tunnel/15 mode=dial_inst/3 encap=none/4744 options[1288]=npu
rgwy-chg frag-rfc
                   run_state=0 accept_traffic=1 overlay_id=0
parent=server1 index=0
proxyid_num=1 child_num=0 refcnt=5 ilast=45 olast=45 ad=/0
stat: rxp=17176 txp=17176 rxb=2610752 txb=1442784
dpd: mode=on-idle on=1 idle=60000ms retry=3 count=0 seqno=12
natt: mode=none draft=0 interval=0 remote_port=0
proxyid=server1 proto=0 sa=1 ref=2 serial=1 add-route
  src: 0:0.0.0.0-255.255.255.255:0
  dst: 0:10.1.100.0-10.1.100.255:0
  SA:
       ref=3 options=2a6 type=00 soft=0 mtu=1438 expire=42342/0B replaywin=2048
       seqno=4319 esn=0 replaywin_lastseq=00004319 itn=0 qat=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=43186/43200
  dec: spi=0aef2a07 esp=aes key=16 12738c8a1db02c23bfed73eb3615a5a1
       ah=sha1 key=20 0f3edd28e3165d184292b4cd397a6edeef9d20dc
  enc: spi=2cb75665 esp=aes key=16 982b418e40f0bb18b89916d8c92270c0
       ah=sha1 key=20 08cbf9bf78a968af5cd7647dfa2a0db066389929
  dec:pkts/bytes=17176/1442784, enc:pkts/bytes=17176/2610752
  npu_flag=00 npu_rgwy=172.16.200.1 npu_lgwy=172.16.200.4 npu_selid=6 dec_npuid=0 enc_npuid=0
------------------------------------------------------
name=server1_1 ver=1 serial=a 172.16.200.4:500->172.16.200.3:500 tun_id=172.16.200.3 dst_mtu=0
dpd-link=on remote_location=2.2.2.2 weight=1
bound_if=4 lgwy=static/1 tun=tunnel/15 mode=dial_inst/3 encap=none/4744 options[1288]=npu
rgwy-chg frag-rfc
                   run_state=0 accept_traffic=1 overlay_id=0
parent=server1 index=1
proxyid_num=1 child_num=0 refcnt=5 ilast=27 olast=27 ad=/0
stat: rxp=0 txp=0 rxb=0 txb=0
dpd: mode=on-idle on=1 idle=60000ms retry=3 count=0 seqno=0
natt: mode=none draft=0 interval=0 remote_port=0
proxyid=server1 proto=0 sa=1 ref=2 serial=1 add-route
  src: 0:0.0.0.0-255.255.255.255:0
  dst: 0:0.0.0.0-255.255.255.255:0
  SA:
       ref=3 options=2a6 type=00 soft=0 mtu=1280 expire=43167/0B replaywin=2048
       seqno=1 esn=0 replaywin_lastseq=00000000 itn=0 qat=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=43187/43200
  dec: spi=0aef2a0a esp=aes key=16 4b7a17ba9d239e4ae5fe95ec100fca8b
       ah=sha1 key=20 7d3e058088f21e0c4f1c13c297293f06c8b592e7
  enc: spi=7e961809 esp=aes key=16 ecd1aa8657c5a509662aed45002d3990
       ah=sha1 key=20 d159e06c1cf0ded18a4e4ac86cbe5aa0315c21c9
  dec:pkts/bytes=0/0, enc:pkts/bytes=0/0
  npu_flag=00 npu_rgwy=172.16.200.3 npu_lgwy=172.16.200.4 npu_selid=9 dec_npuid=0 enc_npuid=0
------------------------------------------------------
name=server2_0 ver=1 serial=7 173.1.1.1:500->11.101.1.1:500 tun_id=11.101.1.1 dst_mtu=1500
dpd-link=on remote_location=1.1.1.1 weight=1
bound_if=17 lgwy=static/1 tun=tunnel/15 mode=dial_inst/3 encap=none/4744 options[1288]=npu
rgwy-chg frag-rfc
                   run_state=0 accept_traffic=1 overlay_id=0
parent=server2 index=0
proxyid_num=1 child_num=0 refcnt=5 ilast=45 olast=45 ad=/0
stat: rxp=16001 txp=17179 rxb=2113664 txb=1594824
dpd: mode=on-idle on=1 idle=60000ms retry=3 count=0 seqno=12
natt: mode=none draft=0 interval=0 remote_port=0
proxyid=server2 proto=0 sa=1 ref=2 serial=1 add-route
  src: 0:0.0.0.0-255.255.255.255:0
  dst: 0:10.1.100.0-10.1.100.255:0
  SA:
       ref=6 options=2a6 type=00 soft=0 mtu=1438 expire=42342/0B replaywin=2048
       seqno=431a esn=0 replaywin_lastseq=00003e80 itn=0 qat=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=43185/43200
  dec: spi=0aef2a08 esp=aes key=16 394d4e444e90ccb5184e744d49aabe3c
       ah=sha1 key=20 faabea35c2b9b847461cbd263c4856cfb679f342
  enc: spi=2cb75666 esp=aes key=16 0b3a2fbac4d5610670843fa1925d1207
       ah=sha1 key=20 97e99beff3d8f61a8638f6ef887006a9c323acd4
  dec:pkts/bytes=16001/2113596, enc:pkts/bytes=17179/2762792
  npu_flag=03 npu_rgwy=11.101.1.1 npu_lgwy=173.1.1.1 npu_selid=7 dec_npuid=1 enc_npuid=1
```

<!-- page 3628 -->
**2.** List the IPsec aggregate members:

```
# diagnose sys ipsec-aggregate list
server
members(3):
        server1_1
      server1_0
      server2_0
```

<!-- page 3629 -->
**3.** In the GUI, go to *Dashboard > Network Monitor > VPN* to review the traffic distributed over the aggregate members:

## Packet distribution for aggregate static IPsec tunnels in SD-WAN

This is a sample configuration of aggregating IPsec tunnels by using per-packet load-balancing.

For example, a customer has two ISP connections, wan1 and wan2. On each FortiGate, two IPsec VPN interfaces are created. Next, an `ipsec-aggregate` interface is created and added as an SD-WAN member.

### Configuring FortiGate 1

**To create two IPsec VPN interfaces:**

```
config vpn ipsec phase1-interface
    edit "vd1-p1"
        set interface "wan1"
        set peertype any
        set net-device disable
        set aggregate-member enable
        set proposal aes256-sha256
        set dhgrp 14
        set remote-gw 172.16.201.2
        set psksecret ftnt1234
    next
    edit "vd1-p2"
        set interface "wan2"
        set peertype any
        set net-device disable
        set aggregate-member enable
        set proposal aes256-sha256
        set dhgrp 14
        set remote-gw 172.16.202.2
        set psksecret ftnt1234
    next
end
config vpn ipsec phase2-interface
    edit "vd1-p1"
        set phase1name "vd1-p1"
    next
    edit "vd1-p2"
        set phase1name "vd1-p2"
    next
end
```

<!-- page 3630 -->
**To create an IPsec aggregate interface:**

```
config system ipsec-aggregate
    edit "agg1"
        set member "vd1-p1" "vd1-p2"
        set algorithm L3
    next
end
config system interface
    edit "agg1"
        set vdom "root"
        set ip 172.16.11.1 255.255.255.255
        set allowaccess ping
        set remote-ip 172.16.11.2 255.255.255.255
end
```

**To configure the firewall policy:**

```
  config firewall policy
     edit 1
         set name "1"
         set srcintf "dmz"
         set dstintf ""virtual-wan-link""
         set srcaddr "all"
         set dstaddr "all"
         set action accept
         set schedule "always"
         set service "ALL"
         set nat enable
    next
end
```

<!-- page 3631 -->
**To configure SD-WAN:**

```
config system sdwan
    set status enable
    config members
        edit 1
            set interface "agg1"
            set gateway 172.16.11.2
        next
    end
end
```

### Configuring FortiGate 2

**To create two IPsec VPN interfaces:**

```
config vpn ipsec phase1-interface
    edit "vd2-p1"
        set interface "wan1"
        set peertype any
        set net-device disable
        set proposal aes256-sha256
        set dhgrp 14
        set remote-gw 172.16.200.1
        set psksecret ftnt1234
    next
    edit "vd2-p2"
        set interface "wan2"
        set peertype any
        set net-device disable
        set proposal aes256-sha256
        set dhgrp 14
        set remote-gw 172.16.203.1
        set psksecret ftnt1234
    next
end
config vpn ipsec phase2-interface
    edit "vd2-p1"
        set phase1name "vd2-p1"
    next
    edit "vd2-p2"
        set phase1name "vd2-p2"
    next
end
```

<!-- page 3632 -->
**To create an IPsec aggregate interface:**

```
config system ipsec-aggregate
    edit "agg2"
        set member "vd2-p1" "vd2-p2"
        set algorithm L3
    next
end
config system interface
    edit "agg2"
        set vdom "root"
        set ip 172.16.11.2 255.255.255.255
        set allowaccess ping
        set remote-ip 172.16.11.1 255.255.255.255
    next
end
```

**To configure the firewall policy:**

```
config firewall policy
    edit 1
        set name "1"
        set srcintf "dmz"
        set dstintf ""virtual-wan-link""
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set nat enable
    next
end
```

**To configure SD-WAN:**

```
config system sdwan
    set status enable
    config members
        edit 1
            set interface "agg2"
            set gateway 172.16.11.1
        next
    end
end
```

<!-- page 3633 -->
### Related diagnose commands

**To display aggregate IPsec members:**

```
# diagnose sys ipsec-aggregate list
agg1 algo=L3 member=2 run_tally=2
members:
        vd1-p1
        vd1-p2
```

**To check the VPN status:**

```
# diagnose vpn tunnel list
list all ipsec tunnel in vd 0
------------------------------------------------------
name=vd1-p1 ver=1 serial=2 172.16.200.1:0->172.16.201.2:0 tun_id=172.16.201.2 dst_mtu=0
bound_if=10 lgwy=static/1 tun=intf/0 mode=auto/1 encap=none/520 options[0208]=npu frag-rfc
                                                                                           run_
state=1 accept_traffic=0
proxyid_num=1 child_num=0 refcnt=5 ilast=15 olast=676 ad=/0
stat: rxp=0 txp=0 rxb=0 txb=0
dpd: mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=0
natt: mode=none draft=0 interval=0 remote_port=0
proxyid=vd1-p1 proto=0 sa=0 ref=1 serial=1
  src: 0:0.0.0.0/0.0.0.0:0
  dst: 0:0.0.0.0/0.0.0.0:0
------------------------------------------------------
name=vd1-p2 ver=1 serial=3 172.16.203.1:0->172.16.202.2:0 tun_id=172.16.202.2 dst_mtu=1500
bound_if=28 lgwy=static/1 tun=intf/0 mode=auto/1 encap=none/520 options[0208]=npu frag-rfc
                                                                                           run_
state=1 accept_traffic=1
proxyid_num=1 child_num=0 refcnt=12 ilast=1 olast=1 ad=/0
stat: rxp=1 txp=1686 rxb=16602 txb=111717
dpd: mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=0
natt: mode=none draft=0 interval=0 remote_port=0
proxyid=vd1-p2 proto=0 sa=1 ref=9 serial=1
  src: 0:0.0.0.0/0.0.0.0:0
  dst: 0:0.0.0.0/0.0.0.0:0
  SA:
       ref=4 options=10226 type=00 soft=0 mtu=1438 expire=42164/0B replaywin=2048
       seqno=697 esn=0 replaywin_lastseq=00000002 itn=0 qat=0
  life: type=01 bytes=0/0 timeout=42902/43200
  dec: spi=f6ae9f83 esp=aes key=16 f6855c72295e3c5c49646530e6b96002
       ah=sha1 key=20 f983430d6c161d0a4cd9007c7ae057f1ff011334
  enc: spi=8c72ba1a esp=aes key=16 6330f8c532a6ca5c5765f6a9a6034427
       ah=sha1 key=20 e5fe385ed5f0f6a33f1d507601b15743a8c70187
  dec:pkts/bytes=1/16536, enc:pkts/bytes=1686/223872
  npu_flag=02 npu_rgwy=172.16.202.2 npu_lgwy=172.16.203.1 npu_selid=2 dec_npuid=1 enc_npuid=0
```

<!-- page 3634 -->
## Packet distribution for aggregate IPsec tunnels using weighted round robin

A weighted round robin algorithm can be used for IPsec aggregate tunnels to distribute traffic by the weight of each member tunnel.

In this example, the FortiGate has two IPsec tunnels put into IPsec aggregate. Traffic is distributed among the members, with one third over *tunnel1*, and two thirds over *tunnel2*. To achieve this, the weighted round robin algorithm is selected, *tunnel1* is assigned a weight of 10, and *tunnel2* is assigned a weight of 20.

**To create the IPsec aggregate in the GUI:**

**1.** Go to *VPN > IPsec Tunnels* and click *Create New > IPsec Tunnel*. **2.** Complete the wizard to create the *tunnel1* and *tunnel2* custom IPsec tunnels. Ensure that *Aggregate* *member* is *Enabled* for each tunnel under the *Network > Advanced* section. **3.** Go to *VPN > IPsec Tunnels* and click *Create New > IPsec Aggregate*. **4.** Enter a name for the aggregate, such as *agg1*, and ensure that *Algorithm* is *Weighted Round Robin*. **5.** Add *tunnel1* as an aggregate members, and set *Weight* to *10*. **6.** Add *tunnel2* as a second aggregate members, and set its *Weight* to *20*.

**7.** Click *OK*.

<!-- page 3635 -->

**8.** To view and monitor the aggregate tunnel statistics, go to the *IPsec* widget on the *Network* dashboard.

**To create the IPsec aggregate in the CLI:**

**1.** Create the *tunnel1* and *tunnel2* custom IPsec tunnels with aggregate-member enabled and aggregate-weight set for both tunnels:

```
config vpn ipsec phase1-interface
    edit "tunnel1"
        ...
        set aggregate-member enable
        set aggregate-weight 10
        ...
    next
    edit "tunnel2"
        ...
        set aggregate-member enable
        set aggregate-weight 20
        ...
    next
end
```

**2.** Create the IPsec aggregate:

```
config system ipsec-aggregate
    edit "agg1"
        set member "tunnel1" "tunnel2"
        set algorithm weighted-round-robin
    next
end
```

## Redundant hub and spoke VPN

A redundant hub and spoke configuration allows VPN connections to radiate from a central FortiGate unit (the hub) to multiple remote peers (the spokes). Traffic can pass between private networks behind the hub and private networks behind the remote peers. Traffic can also pass between remote peer private networks through the hub.

This is a sample configuration of hub and spoke IPsec VPN. The following applies for this scenario:

- The spokes have two WAN interfaces and two IPsec VPN tunnels for redundancy.

- The secondary VPN tunnel is up only when the primary tunnel is down by dead peer detection.

<!-- page 3636 -->

Because the GUI can only complete part of the configuration, we recommend using the CLI.

**To configure redundant hub and spoke VPN using the FortiOS CLI:**

**1.** Configure the hub. **a.** Configure the WAN, internal interface, and static route:

```
config system interface
    edit "port13"
        set alias "WAN"
        set ip 172.16.202.1 255.255.255.0
    next
    edit "port9"
        set alias "Internal"
        set ip 172.16.101.1 255.255.255.0
    next
end
config router static
    edit 1
        set gateway 172.16.202.2
        set device "port13"
    next
end
```

**b.** Configure the IPsec phase1-interface and phase2-interface:

```
config vpn ipsec phase1-interface
    edit "hub"
        set type dynamic
        set interface "port13"
        set peertype any
        set net-device enable
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set dpd on-idle
        set psksecret sample
        set dpd-retryinterval 60
    next
end
config vpn ipsec phase2-interface
    edit "hub"
        set phase1name "hub"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm
aes256gcm chacha20poly1305
    next
end
```

<!-- page 3637 -->
**c.** Configure the firewall policy:

```
config firewall policy
    edit 1
        set name "spoke-hub"
        set srcintf "hub"
        set dstintf "port9"
        set srcaddr "all"
        set dstaddr "172.16.101.0"
        set action accept
        set schedule "always"
        set service "ALL"
    next
    edit 2
        set name "spoke-spoke"
        set srcintf "hub"
        set dstintf "hub"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
    next
end
```

**2.** Configure the spokes. **a.** Configure the WAN, internal interface, and static route: **i.** Configure Spoke1:

```
config system interface
    edit "port1"
        set ip 172.16.200.1 255.255.255.0
    next
    edit "wan1"
        set mode dhcp
        set distance 10
        set priority 100
    next
    edit "dmz"
        set ip 10.1.100.1 255.255.255.0
    next
end
config router static
    edit 1
        set gateway 172.16.200.2
        set device "port1"
    next
end
```

<!-- page 3638 -->
**ii.** Configure Spoke2:

```
config system interface
    edit "wan1"
        set ip 172.16.200.3 255.255.255.0
    next
    edit "wan2"
        set mode dhcp
        set distance 10
        set priority 100
    next
    edit "lan1"
        set ip 192.168.4.1 255.255.255.0
    next
end
config router static
    edit 1
        set gateway 172.16.200.2
        set device "wan1"
    next
end
```

**b.** Configure IPsec phase1-interface and phase2-interface: **i.** Configure Spoke1:

```
config vpn ipsec phase1-interface
    edit "primary"
        set interface "port1"
        set peertype any
        set net-device enable
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set remote-gw 172.16.202.1
        set psksecret sample
        next
    edit "secondary"
        set interface "wan1"
        set peertype any
        set net-device enable
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set remote-gw 172.16.202.1
        set monitor "primary"
        set psksecret sample
    next
end
config vpn ipsec phase2-interface
    edit "primary"
        set phase1name "primary"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm
aes256gcm chacha20poly1305
        set auto-negotiate enable
        set src-subnet 10.1.100.0 255.255.255.0
    next
    edit "secondary"
        set phase1name "secondary"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm
aes256gcm chacha20poly1305
        set auto-negotiate enable
        set src-subnet 10.1.100.0 255.255.255.0
    next
end
```

<!-- page 3639 -->
**ii.** Configure Spoke2:

```
config vpn ipsec phase1-interface
    edit "primary"
        set interface "wan1"
        set peertype any
        set net-device enable
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set remote-gw 172.16.202.1
        set psksecret sample
        next
    edit "secondary"
        set interface "wan2"
        set peertype any
        set net-device enable
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set remote-gw 172.16.202.1
        set monitor "primary"
        set psksecret sample
    next
end
config vpn ipsec phase2-interface
    edit "primary"
        set phase1name "primary"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm
aes256gcm chacha20poly1305
        set auto-negotiate enable
        set src-subnet 192.168.4.0 255.255.255.0
    next
    edit "secondary"
        set phase1name "secondary"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm
aes256gcm chacha20poly1305
        set auto-negotiate enable
        set src-subnet 192.168.4.0 255.255.255.0
    next
end
```

<!-- page 3640 -->
**c.** Configure the firewall policy: **i.** Configure Spoke1:

```
config firewall policy
    edit 1
        set srcintf "dmz"
        set dstintf "primary" "secondary"
        set srcaddr "10.1.100.0"
        set dstaddr "172.16.101.0"
        set action accept
        set schedule "always"
        set service "ALL"
    next
end
```

**ii.** Configure Spoke2:

```
config firewall policy
    edit 1
        set srcintf "lan1"
        set dstintf "primary" "secondary"
        set srcaddr "192.168.4.0"
        set dstaddr "172.16.101.0"
        set action accept
        set schedule "always"
        set service "ALL"
    next
end
```

**d.** Configure the static route: **i.** Configure Spoke1:

```
config router static
    edit 3
        set dst 172.16.101.0 255.255.255.0
        set distance 1
        set device "primary"
    next
    edit 4
        set dst 172.16.101.0 255.255.255.0
        set distance 3
        set device "secondary"
    next
end
```

<!-- page 3641 -->
**ii.** Configure Spoke2:

```
config router static
    edit 3
        set dst 172.16.101.0 255.255.255.0
        set distance 1
        set device "primary"
    next
    edit 4
        set dst 172.16.101.0 255.255.255.0
        set distance 3
        set device "secondary"
    next
end
```

**3.** Run `diagnose` and `get` commands. **a.** Run the `Spoke1 # diagnose vpn tunnel list` command. The system should return the following:

```
name=primary ver=1 serial=1 172.16.200.1:0-&gt;172.16.202.1:0 tun_id=172.16.202.1
bound_if=11 lgwy=static/1 tun=intf/0 mode=auto/1 encap=none/528 options[0210]=create_dev
frag-rfc accept_traffic=1
proxyid_num=1 child_num=0 refcnt=15 ilast=0 olast=0 ad=/0
stat: rxp=1879 txp=1881 rxb=225480 txb=112860
dpd: mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=1
natt: mode=none draft=0 interval=0 remote_port=0
proxyid=primary proto=0 sa=1 ref=2 serial=2 auto-negotiate
    src: 0:10.1.100.0/255.255.255.0:0 dst: 0:0.0.0.0/0.0.0.0:0 SA: ref=3 options=18227
type=00 soft=0 mtu=1438 expire=41002/0B replaywin=2048
        seqno=758 esn=0 replaywin_lastseq=00000758 itn=0
    life: type=01 bytes=0/0 timeout=42901/43200 dec: spi=0908732f esp=aes key=16
20770dfe67ea22dd8ec32c44d84ef4d5
        ah=sha1 key=20 edc89fc2ec06309ba13de95e7e486f9b795b8707
    enc: spi=a1d9eed1 esp=aes key=16 8eeea2526fba062e680d941083c8b5d1
        ah=sha1 key=20 f0f5deaf88b2a69046c3154e9f751739b3f411f5
    dec:pkts/bytes=1879/112740, enc:pkts/bytes=1879/225480
name=secondary ver=1 serial=2 172.17.200.1:0-&gt;172.16.202.1:0 tun_id=172.16.202.1
bound_if=5 lgwy=static/1 tun=intf/0 mode=auto/1 encap=none/528 options[0210]=create_dev
frag-rfc accept_traffic=0
proxyid_num=1 child_num=0 refcnt=10 ilast=1892 olast=1892 ad=/0
       stat: rxp=0 txp=0 rxb=0 txb=0
dpd: mode=on-demand on=0 idle=20000ms retry=3 count=0 seqno=0
natt: mode=none draft=0 interval=0 remote_port=0
proxyid=secondary proto=0 sa=0 ref=2 serial=2 auto-negotiate
    src: 0:10.1.100.0/255.255.255.0:0 dst: 0:0.0.0.0/0.0.0.0:0
```

**b.** Run the `Spoke1 # get router info routing-table static` command. The system should return the following:

```
Routing table for VRF=0
................
S 172.16.101.0/24 [1/0] is directly connected, primary
```

<!-- page 3642 -->
