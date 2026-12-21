---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "SD-WAN"
title: "SD-WAN cloud on-ramp"
pages: [1562, 1586]
---

# SD-WAN cloud on-ramp

<!-- page 1562 -->

In this example, you configure a connection to a new cloud deployment that has some remote servers. SD-WAN is used to steer traffic through the required overlay tunnel.

<!-- page 1563 -->

The on-premise FortiGate has two internet connections, each with a single VPN connection. The two VPN gateways are configured on the cloud for redundancy, one terminating at the FortiGate-VM, and the other at the native AWS VPN Gateway.

This example uses AWS as the Infrastructure as a Service (IaaS) provider, but the same configuration can also apply to other services. A full mesh VPN setup is not shown, but can be added later if required.

To connect to the servers that are behind the cloud FortiGate-VM, virtual IP addresses (VIPs) are configured on port2 to map to the servers:

- VPN traffic terminating on port1 is routed to the VIP on port2 to access the web servers.

- VPN traffic terminating on the VPN gateway accesses the VIPs on port2 directly.

There are four major steps to configure this setup:

**1.** Configuring the VPN overlay between the HQ FortiGate and cloud FortiGate-VM on page 1563 **2.** Configuring the VPN overlay between the HQ FortiGate and AWS native VPN gateway on page 1568 **3.** Configuring the VIP to access the remote servers on page 1572 **4.** Configuring the SD-WAN to steer traffic between the overlays on page 1574

After the configuration is complete, verify the traffic to ensure that the configuration is working as expected, see Verifying the traffic on page 1578.

## Configuring the VPN overlay between the HQ FortiGate and cloud FortiGate-VM

### Configure the cloud FortiGate-VM

**To create an address for the VPN gateway:**

**1.** Go to *Policy & Objects > Addresses* and select *Address*. **2.** Click *Create new*.

<!-- page 1564 -->

**3.** Set *Name* to *local_subnet_10_0_2_0*. **4.** Set *IP/Netmask* to *10.0.2.0/24*.

**5.** Click *OK*.

**To configure a custom IPsec VPN:**

**1.** Go to *VPN > IPsec Wizard*. **2.** Set *Name* to *Core_Dialup*. **3.** Set *Template type* to *Custom*.

**4.** Click *Next*. **5.** Configure *Network* settings:

| **Remote Gateway** | Dialup User |
|---|---|
| **Interface** | port1 |
| **NAT Traversal** | Enable |

**6.** Configure *Authentication* settings:

| **Method** | Pre-shared Key |
|---|---|
| **Pre-shared Key** | Enter the pre-shared key. |
| **Version** | 1 |
| **Mode** | Aggressive This setting allows the peer ID to be specified. |
| **Accept Types** | Specific peer ID |
| **Peer ID** | IaaS The other end of the tunnel needs to have its local ID set to IaaS. |

<!-- page 1565 -->

**7.** Leave the default *Phase 1 Proposal* settings and disable *XAUTH*. **8.** Configure the *Phase 2 Selector* settings:

| **Name** | Ent_Core |
|---|---|
| **Local Address** | Named Address - *local_subnet_10_0_2_0* |
| **Remote Address** | Named Address - *all* This setting allows traffic originating from both the remote subnet 10.100.88.0 and the health checks from the VPN interface on the remote FortiGate. For increased security, each subnet can be specified individually. |

**9.** Click *OK*.

**To configure remote and local tunnel IP addresses:**

**1.** Go to *Network > Interfaces* and edit the *Core_Dialup* interface under *port1*. **2.** Set *IP* to *172.16.200.1*. **3.** Set *Remote IP/Netmask* to *172.16.200.2 255.255.255.0*. This is where remote health check traffic will come from. **4.** Enable *Administrative access* for *HTTPS*, *PING*, and *SSH*.

**5.** Click *OK*.

<!-- page 1566 -->

**To configure a route to the remote subnet through the tunnel:**

**1.** Go to *Network > Static Routes* and click *Create New*. **2.** Set *Destination* to *Subnet* and enter the IP address and netmask: *10.100.88.0/255.255.255.0*. **3.** Set *Interface* to *Core_Dialup*.

**4.** Click *OK*.

**To configure a firewall policy to allow traffic from the tunnel to port2:**

**1.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **2.** Configure the following:

| **Name** | Core_Dialup-to-port2 |
|---|---|
| **Incoming Interface** | Core_Dialup |
| **Outgoing Interface** | port2 |
| **Source** | all |
| **Destination** | local_subnet_10_0_2_0 |
| **Schedule** | always |
| **Service** | ALL |
| **Action** | ACCEPT |

**3.** Configure the remaining settings as required. **4.** Click *OK*.

<!-- page 1567 -->

### Configure the HQ FortiGate

**To create an address for the VPN gateway:**

**1.** Go to *Policy & Objects > Addresses* and select *Address*. **2.** Click *Create new*. **3.** Set *Name* to *remote_subnet_10_0_2_0*. **4.** Set *IP/Netmask* to *10.0.2.0/24*. **5.** Click *OK*.

**To configure a custom IPsec VPN:**

**1.** Go to *VPN > IPsec Wizard*. **2.** Set *Name* to *FGT_AWS_Tun*. **3.** Set *Template type* to *Custom*. **4.** Click *Next*. **5.** Configure *Network* settings:

| **Remote Gateway** | Static IP Address |
|---|---|
| **IP Address** | 100.21.29.17 |
| **Interface** | port5 |
| **NAT Traversal** | Enable |

**6.** Configure *Authentication* settings:

| **Method** | Pre-shared Key |
|---|---|
| **Pre-shared Key** | Enter the pre-shared key. |
| **Version** | 1 |
| **Mode** | Aggressive This setting allows the peer ID to be specified. |
| **Accept Types** | Any peer ID |

**7.** Leave the default *Phase 1 Proposal* settings, except set *Local ID* to *IaaS*. **8.** Disable *XAUTH*. **9.** Configure the *Phase 2 Selector* settings:

| **Name** | FGT_AWS_Tun |
|---|---|
| **Local Address** | Named Address - *all* This setting allows traffic originating from both the local subnet 10.100.88.0 and the health checks from the VPN interface. For increased security, each subnet can be specified individually. |
| **Remote Address** | Named Address - *remote_subnet_10_0_2_0* |

**10.** Click *OK*.

<!-- page 1568 -->

**To configure local and remote tunnel IP addresses:**

**1.** Go to *Network > Interfaces* and edit the *FGT_AWS_Tun* interface under *port5*. **2.** Set *IP* to *172.16.200.2*. **3.** Set *Remote IP/Netmask* to *172.16.200.1 255.255.255.0*. **4.** Enable *Administrative access* for *HTTPS*, *PING*, and *SSH*. **5.** Click *OK*.

Routing is defined when creating the SD-WAN interface. The firewall policy is created after the SD-WAN interface is defined.

## Configuring the VPN overlay between the HQ FortiGate and AWS native VPN gateway

This example uses static routing. It is assumed that the AWS VPN Gateway is already configured, and that proper routing is applied on the corresponding subnet.

### Verify the AWS configuration

See Creating routing tables and associate subnets in the AWS Administration Guide for configuration details.

**To check the AWS configuration:**

**1.** Go to *Virtual Private Network (VPN) > Customer Gateways* to confirm that the customer gateway defines the FortiGate IP address as its Gateway IP address, in this case *34.66.121.231*.

**2.** Go to *Virtual Private Network (VPN) > Virtual Private Gateways* to confirm that a virtual private gateway (VPG) has been created. In this case it is attached to the *Cloud_onRamp* VPC that contains the FortiGate and servers.

**3.** Go to *Virtual Private Network (VPN) > Site-to-Site VPN Connections* to confirm that site-to-site VPN connections have been created and attached to the customer gateway and virtual private gateway. If *Routing Options* is *Static*, the IP prefix of the remote subnet on the HQ FortiGate (10.100.88.0) is entered here.

<!-- page 1569 -->

AWS site-to-site VPN always creates two VPN tunnels for redundancy. In this example, only Tunnel 1 is used.

**4.** Click *Download Configuration* to download the FortiGate's tunnel configurations. The configuration can be referred to when configuring the FortiGate VPN. **5.** The new VPG is attached to your VPC, but to successfully route traffic to the VPG, proper routing must be defined. Go to *Virtual Private Cloud > Subnets*, select the *Cloud-OnRamp-VPN*, and select the *Route Table* tab to verify that there are at least two routes to send traffic over the VPG.

- *169.254.0.0/24* defines the tunnel IP address. Health check traffic originating from the FortiGate will come from this IP range.

- *10.100.0.0/16* defines the remote subnet from the HQ FortiGate.

- Both routes point to the just created VPG *vgw-04xxxx*. **6.** On the cloud FortiGate-VM EC2 instances, ensure that port1 and port2 both have *Source/Dest. Check* set to *false*. This allows the FortiGate to accept and route traffic to and from a different network. If you launched the instance from the AWS marketplace, this setting defaults to *true*.

<!-- page 1570 -->

### Configure routing to the VPG on the cloud FortiGate-VM

**To configure routing to the VPG on the cloud FortiGate-VM:**

**1.** Go to *Network > Static Routes* and click *Create New*. **2.** Set *Destination* to *Subnet* and enter the IP address and netmask: *10.100.88.0/255.255.255.0*. **3.** Set *Gateway Address* to *Specify* and enter *10.0.2.1*. **4.** Set *Interface* to *port2*. The new route must have the same *Administrative Distance* as the route that was created for traffic through the *Core_Dialup* tunnel to ensure that both routes are added to the routing table (see To configure a route to the remote subnet through the tunnel). The *Gateway Address* is arbitrarily set to 10.0.2.1. The VPG does not have an IP address, but the address defined here allows the FortiGate to route traffic out of port2, while AWS routes the traffic based on its routing table. **5.** Click *OK*. **6.** Go to *Network > Static Routes* to view the configured static routes:

**7.** If *Optimal* dashboards is selected, go to *Dashboard > Network* and expand the Routing widget to view the routing table. If *Comprehensive* dashboards is selected, go to *Dashboard > Routing Monitor* and select *Static & Dynamic* in the widget toolbar to view the routing table:

<!-- page 1571 -->

### Configure IPsec VPN on the HQ FortiGate

**To configure a custom IPsec VPN:**

**1.** Go to *VPN > IPsec Wizard*. **2.** Set *Name* to *AWS_VPG*. **3.** Set *Template type* to *Custom*. **4.** Click *Next*. **5.** Configure *Network* settings:

| **Remote Gateway** | Static IP Address |
|---|---|
| **IP Address** | 34.210.19.225 This address is taken from the downloaded AWS configuration file. |
| **Interface** | port1 |
| **NAT Traversal** | Enable |

**6.** Configure *Authentication* settings:

| **Method** | Pre-shared Key |
|---|---|
| **Pre-shared Key** | Enter the pre-shared key. |
| **Version** | 1 |
| **Mode** | Main |

**7.** Configure the *Phase 1 Proposal* settings using information from the downloaded AWS configuration file. **8.** Disable *XAUTH*. **9.** Configure the *Phase 2 Selector* settings:

| **Name** | AWS_VPG |
|---|---|
| **Local Address** | Named Address - *all* This setting allows traffic originating from both the local subnet 10.100.88.0 and the health checks from the VPN interface. For increased security, each subnet can be specified individually. |
| **Remote Address** | Named Address - *remote_subnet_10_0_2_0* |

**10.** Click *OK*.

**To configure local and remote tunnel IP addresses:**

**1.** Go to *Network > Interfaces* and edit the *AWS_VPG* interface under *port1*. **2.** Set *IP* to *169.254.55.154*. **3.** Set *Remote IP/Netmask* to *169.254.55.153 255.255.255.0*. **4.** Enable *Administrative access* for *HTTPS* and *PING*. **5.** Click *OK*.

<!-- page 1572 -->

Routing is defined when creating the SD-WAN interface. The firewall policy is created after the SD-WAN interface is defined.

## Configuring the VIP to access the remote servers

VIPs, interface IP addresses, and policies are created on the cloud FortiGate-VM to allow access to the remote servers.

**To configure additional private IPs on AWS for the FortiGate VIP:**

**1.** On the FortiGate EC2 instance, edit the *Elastic Network Interface* that corresponds to *port2*. In this example, Network Interface *eth1*. **2.** Go to *Actions > Manage IP Addresses*. **3.** Add two private IP address in the 10.0.2.0/24 subnet. These address will be used in the VIPs on the FortiGate. This ensures that traffic to these IP addresses is routed to the FortiGate by AWS.

**4.** Click *Yes, Update*.

**To configure VIPs on the cloud FortiGate-VM:**

**1.** Go to *Policy & Objects > Virtual IPs* and select the *Virtual IP* tab. **2.** Click *Create new*. **3.** Configure the following:

| **Name** | VIP-HTTP |
|---|---|
| **Interface** | port2 |
| **External IP address/range** | 10.0.2.20 |
| **Map to IPv4 address/range** | 10.0.3.33 |

<!-- page 1573 -->

**4.** Click *OK*. **5.** Create a second VIP for the FTP server with the following settings:

| **Name** | VIP-FTP |
|---|---|
| **Interface** | port2 |
| **External IP address/range** | 10.0.2.21 |
| **Map to IPv4 address/range** | 10.0.3.44 |

**To configure firewall policies to allow traffic from port2 to port3:**

**1.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **2.** Configure the following:

| **Name** | To-WebServer |
|---|---|

<!-- page 1574 -->

| **Incoming Interface** | port2 |
|---|---|
| **Outgoing Interface** | port3 |
| **Source** | all |
| **Destination** | VIP-HTTP |
| **Schedule** | always |
| **Service** | ALL |
| **Action** | ACCEPT |
| **NAT** | Enabled |

**3.** Configure the remaining settings as required. **4.** Click *OK*. **5.** Create a second policy for the FTP VIP with the following settings:

| **Name** | To-FTP |
|---|---|
| **Incoming Interface** | port2 |
| **Outgoing Interface** | port3 |
| **Source** | all |
| **Destination** | VIP-FTP |
| **Schedule** | always |
| **Service** | ALL |
| **Action** | ACCEPT |
| **NAT** | Enabled |

**6.** Click *OK*.

## Configuring the SD-WAN to steer traffic between the overlays

Configure the HQ FortiGate to use two overlay tunnels for SD-WAN, steering HTTPS and HTTP traffic through the FGT_AWS_Tun tunnel, and SSH and FTP throguh the AWS_VPG tunnel.

<!-- page 1575 -->

**1.** Add SD-WAN member interfaces **2.** Configure a route to the remote network **3.** Configure firewall policies **4.** Configure a health check **5.** Configure SD-WAN rules

**To add SD-WAN member interfaces:**

**1.** Go to *Network > SD-WAN*, select the *SD-WAN Zones* tab, and click *Create New > SD-WAN Member*. **2.** Set *Interface* to *AWS_VPG* then click *OK*.

**3.** Click *Create New > SD-WAN Member* again. **4.** Set *Interface* to *FGT_AWS_Tun*. **5.** Set *Gateway* to *172.16.200.1*. **6.** Click *OK*.

**To configure a route to the remote network 10.0.2.0/24:**

**1.** Go to *Network > Static Routes* and click *Create New*. **2.** Set *Destination* to *Subnet* and enter the IP address and netmask: *10.0.2.0/255.255.255.0*. **3.** Set *Interface* to *virtual-wan-link*.

**4.** Click *OK*. Individual routes to each tunnel are automatically added to the routing table with the same distance:

<!-- page 1576 -->

**To configure firewall policies to allow traffic from the internal subnet to SD-WAN:**

**1.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **2.** Configure the following:

| **Name** | ISFW-to-IaaS |
|---|---|
| **Incoming Interface** | port3 |
| **Outgoing Interface** | virtual-wan-link |
| **Source** | all |
| **Destination** | all |
| **Schedule** | always |
| **Service** | ALL |
| **Action** | ACCEPT |
| **NAT** | Enabled |

**3.** Configure the remaining settings as required. **4.** Click *OK*. Once the firewall policies are configured, the VPN tunnels should come up when there is traffic.

**To configure a health check to monitor the status of the tunnels:**

As you are accessing the servers on the 10.0.2.0/24 subnet, it is preferable to use the FortiGate port2 interface as the ping server for detection. This ensures that, if the gateway is not reachable in either tunnel, its routes are brought down and traffic continues on the other tunnel.

**1.** Go to *Network > SD-WAN*, select the *Performance SLAs* tab, and click *Create New*. **2.** Configure the following:

| **Name** | ping_AWS_Gateway |
|---|---|
| **Protocol** | Ping |
| **Server** | 10.0.2.10 |
| **Participants** | Specify Add AWS_VPG and FGT_AWS_Tun as participants. |

<!-- page 1577 -->

**3.** Click *OK*.

Health check probes originate from the VPN interface's IP address. This is why the phase2 selectors are configured with *Local Address* set to *all*.

**To configure SD-WAN rules to steer traffic:**

HTTPS and HTTP traffic is steered to the FGT_AWS_Tun tunnel, and SSH and FTP traffic is steered to the AWS_ VPG tunnel. The Manual algorithm is used in this example.

**1.** Go to *Network > SD-WAN*, select the *SD-WAN Rules* tab, and click *Create New*. **2.** Configure the following:

| **Name** | http-to-FGT_AWS_Tun |
|---|---|
| **Source Address** | all |
| **Address** | remote_subnet_10_0_2_0 |
| **Protocol** | TCP |
| **Port range** | 80 - 80 |
| **Outgoing Interfaces** | Manual |
| **Interface preference** | FGT_AWS_Tun |

**3.** Click *OK*. **4.** Create other SD-WAN rules as required:

<!-- page 1578 -->

## Verifying the traffic

**To verify that pings are sent across the IPsec VPN tunnels**

- On the HQ FortiGate, run the following CLI command:

```
# diagnose sniffer packet any 'host 10.0.2.10' 4 0 1 interfaces=[any]
Using Original Sniffing Mode
interfaces=[any]
filters=[host 10.0.2.10]
pcap_snapshot: snaplen raised from 0 to 262144
2021-06-05 11:35:14.822600 AWS_VPG out 169.254.55.154 -> 10.0.2.10: icmp: echo request
2021-06-05 11:35:14.822789 FGT_AWS_Tun out 172.16.200.2 -> 10.0.2.10: icmp: echo request
2021-06-05 11:35:14.877862 FGT_AWS_Tun in 10.0.2.10 -> 172.16.200.2: icmp: echo reply
2021-06-05 11:35:14.878887 AWS_VPG in 10.0.2.10 -> 169.254.55.154: icmp: echo reply
```

- On the cloud FortiGate-VM, run the following CLI command:

```
# diagnose sniffer packet any 'host 10.0.2.10' 4 0 1 interfaces=[any]
Using Original Sniffing Mode
interfaces=[any]
filters=[host 10.0.2.10]
pcap_snapshot: snaplen raised from 0 to 262144
2021-06-05 11:37:57.176329 port2 in 169.254.55.154 -> 10.0.2.10: icmp: echo request
2021-06-05 11:37:57.176363 port2 out 10.0.2.10 -> 169.254.55.154: icmp: echo reply
2021-06-05 11:37:57.176505 Core_Dialup in 172.16.200.2 -> 10.0.2.10: icmp: echo request
2021-06-05 11:37:57.176514 Core_Dialup out 10.0.2.10 -> 172.16.200.2: icmp: echo reply
```

**To verify the SLA health checks on the HQ FortiGate:**

**1.** Go to *Network > SD-WAN*, select the *Performance SLAs* tab, select *Packet Loss*, and click the *ping_AWS_* *Gateway* SLA:

<!-- page 1579 -->

**2.** Run the following CLI command:

```
# diagnose sys sdwan health-check
…
Seq(1 AWS_VPG): state(alive), packet-loss(0.000%) latency(56.221), jitter(0.290) sla_map=0x0
Seq(2 FGT_AWS_Tun): state(alive), packet-loss(0.000%) latency(55.039), jitter(0.223) sla_
map=0x0
```

**To verify service rules:**

**1.** Go to *Network > SD-WAN* and select the *SD-WAN Rules* tab:

**2.** Run the following CLI command:

```
# diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x0
  Gen(1), TOS(0x0/0x0), Protocol(6: 80->80), Mode(manual)
  Members:
    1: Seq_num(2 FGT_AWS_Tun), alive, selected
  Src address:
        0.0.0.0-255.255.255.255
  Dst address:
        10.0.2.0-10.0.2.255
Service(2): Address Mode(IPV4) flags=0x0
  Gen(1), TOS(0x0/0x0), Protocol(6: 22->22), Mode(manual)
  Members:
    1: Seq_num(1 AWS_VPG), alive, selected
  Src address:
        0.0.0.0-255.255.255.255
  Dst address:
        10.0.2.0-10.0.2.255
Service(3): Address Mode(IPV4) flags=0x0
  Gen(1), TOS(0x0/0x0), Protocol(6: 443->443), Mode(manual)
  Members:
    1: Seq_num(2 FGT_AWS_Tun), alive, selected
  Src address:
        0.0.0.0-255.255.255.255
  Dst address:
        10.0.2.0-10.0.2.255
Service(4): Address Mode(IPV4) flags=0x0
  Gen(1), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(manual)
  Members:
    1: Seq_num(1 AWS_VPG), alive, selected
  Src address:
        0.0.0.0-255.255.255.255
  Dst address:
        10.0.2.21-10.0.2.21
```

<!-- page 1580 -->
**To verify that sessions are going to the correct tunnel:**

**1.** Run the following CLI command to verify that HTTPS and HTTP traffic destined for the Web server at 10.0.2.20 uses FGT_AWS_Tun:

```
# diagnose sys session filter dst 10.0.2.20
# diagnose sys session list
session info: proto=6 proto_state=11 duration=2 expire=3597 timeout=3600 flags=00000000
socktype=0 sockport=0 av_idx=0 use=4
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=FGT_AWS_Tun/ vlan_cos=0/255
state=log may_dirty npu f00 csf_syncd_log app_valid
statistic(bytes/packets/allow_err): org=593/4/1 reply=3689/5/1 tuples=3
tx speed(Bps/kbps): 264/2 rx speed(Bps/kbps): 1646/13
orgin->sink: org pre->post, reply pre->post dev=0->18/18->0 gwy=172.16.200.1/0.0.0.0
hook=post dir=org act=snat 10.100.88.101:55589->10.0.2.20:80(172.16.200.2:55589)
hook=pre dir=reply act=dnat 10.0.2.20:80->172.16.200.2:55589(10.100.88.101:55589)
hook=post dir=reply act=noop 10.0.2.20:80->10.100.88.101:55589(0.0.0.0:0)
pos/(before,after) 0/(0,0), 0/(0,0)
src_mac=00:09:0f:00:03:01
misc=0 policy_id=32 auth_info=0 chk_client_info=0 vd=0
serial=00b7442c tos=ff/ff app_list=2000 app=34050 url_cat=0
sdwan_mbr_seq=0 sdwan_service_id=0
rpdb_link_id= ff000001 rpdb_svc_id=2154552596 ngfwid=n/a
npu_state=0x3041008
session info: proto=6 proto_state=66 duration=1 expire=3 timeout=3600 flags=00000000
socktype=0 sockport=0 av_idx=0 use=4
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=FGT_AWS_Tun/ vlan_cos=0/255
state=log may_dirty ndr f00 csf_syncd_log
statistic(bytes/packets/allow_err): org=48/1/0 reply=40/1/1 tuples=3
tx speed(Bps/kbps): 26/0 rx speed(Bps/kbps): 22/0
orgin->sink: org pre->post, reply pre->post dev=5->18/18->5 gwy=172.16.200.1/10.100.88.101
hook=post dir=org act=snat 10.100.88.101:55621->10.0.2.20:443(172.16.200.2:55621)
hook=pre dir=reply act=dnat 10.0.2.20:443->172.16.200.2:55621(10.100.88.101:55621)
hook=post dir=reply act=noop 10.0.2.20:443->10.100.88.101:55621(0.0.0.0:0)
pos/(before,after) 0/(0,0), 0/(0,0)
src_mac=00:09:0f:00:03:01
misc=0 policy_id=32 auth_info=0 chk_client_info=0 vd=0
serial=00b74b50 tos=ff/ff app_list=2000 app=0 url_cat=0
sdwan_mbr_seq=0 sdwan_service_id=0
rpdb_link_id= ff000003 rpdb_svc_id=2154552596 ngfwid=n/a
npu_state=0x3041008
```

<!-- page 1581 -->
**2.** Run the following CLI command to verify that SSH and FTP traffic destined for the FTP server at 10.0.2.21 uses AWS_VPG:

```
# diagnose sys session filter dst 10.0.2.20
# diagnose sys session list
session info: proto=6 proto_state=11 duration=197 expire=3403 timeout=3600 flags=00000000
socktype=0 sockport=0 av_idx=0 use=4
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=AWS_VPG/ helper=ftp vlan_cos=0/255
state=log may_dirty ndr npu f00 csf_syncd_log app_valid
statistic(bytes/packets/allow_err): org=580/12/1 reply=863/13/1 tuples=3
tx speed(Bps/kbps): 2/0 rx speed(Bps/kbps): 4/0
orgin->sink: org pre->post, reply pre->post dev=5->17/17->5 gwy=169.254.55.153/10.100.88.101
hook=post dir=org act=snat 10.100.88.101:55528->10.0.2.21:21(169.254.55.154:55528)
hook=pre dir=reply act=dnat 10.0.2.21:21->169.254.55.154:55528(10.100.88.101:55528)
hook=post dir=reply act=noop 10.0.2.21:21->10.100.88.101:55528(0.0.0.0:0)
pos/(before,after) 0/(0,0), 0/(0,0)
src_mac=00:09:0f:00:03:01
misc=0 policy_id=32 auth_info=0 chk_client_info=0 vd=0
serial=00b72a5f tos=ff/ff app_list=2000 app=15896 url_cat=0
sdwan_mbr_seq=0 sdwan_service_id=0
rpdb_link_id= ff000004 rpdb_svc_id=2149689849 ngfwid=n/a
npu_state=0x3041008
session info: proto=6 proto_state=11 duration=3 expire=3596 timeout=3600 flags=00000000
socktype=0 sockport=0 av_idx=0 use=4
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=AWS_VPG/ vlan_cos=0/255
state=log may_dirty ndr npu f00 csf_syncd_log app_valid
statistic(bytes/packets/allow_err): org=1496/6/1 reply=1541/5/1 tuples=3
tx speed(Bps/kbps): 416/3 rx speed(Bps/kbps): 429/3
orgin->sink: org pre->post, reply pre->post dev=5->17/17->5 gwy=169.254.55.153/10.100.88.101
hook=post dir=org act=snat 10.100.88.101:55644->10.0.2.21:22(169.254.55.154:55644)
hook=pre dir=reply act=dnat 10.0.2.21:22->169.254.55.154:55644(10.100.88.101:55644)
hook=post dir=reply act=noop 10.0.2.21:22->10.100.88.101:55644(0.0.0.0:0)
pos/(before,after) 0/(0,0), 0/(0,0)
src_mac=00:09:0f:00:03:01
misc=0 policy_id=32 auth_info=0 chk_client_info=0 vd=0
serial=00b75287 tos=ff/ff app_list=2000 app=16060 url_cat=0
sdwan_mbr_seq=0 sdwan_service_id=0
rpdb_link_id= ff000002 rpdb_svc_id=2149689849 ngfwid=n/a
npu_state=0x3041008
```

<!-- page 1582 -->
**To simulate an issue on an overlay VPN tunnel:**

On the cloud FortiGate-VM, disable the firewall policy allowing Core_Dialup to port2.

**1.** Health-checks through the FGT_AWS_Tun tunnel fail: **a.** Go to *Network > SD-WAN*, select the *Performance SLAs* tab, select *Packet Loss*, and click the *ping_* *AWS_Gateway* SLA:

**b.** Run the following CLI command:

```
# diagnose sys sdwan health-check
…
Seq(1 AWS_VPG): state(alive), packet-loss(0.000%) latency(52.746), jitter(0.713) sla_
map=0x0
Seq(2 FGT_AWS_Tun): state(dead), packet-loss(19.000%) sla_map=0x0
```

**2.** Service rules show that the member is down:

<!-- page 1583 -->

**a.** Go to *Network > SD-WAN* and select the *SD-WAN Rules* tab:

**b.** Run the following CLI command:

```
# diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x0
  Gen(2), TOS(0x0/0x0), Protocol(6: 80->80), Mode(manual)
  Members:
    1: Seq_num(2 FGT_AWS_Tun), dead
  Src address:
        0.0.0.0-255.255.255.255
  Dst address:
        10.0.2.0-10.0.2.255
Service(2): Address Mode(IPV4) flags=0x0
  Gen(1), TOS(0x0/0x0), Protocol(6: 22->22), Mode(manual)
  Members:
    1: Seq_num(1 AWS_VPG), alive, selected
  Src address:
        0.0.0.0-255.255.255.255
  Dst address:
        10.0.2.0-10.0.2.255
Service(3): Address Mode(IPV4) flags=0x0
  Gen(2), TOS(0x0/0x0), Protocol(6: 443->443), Mode(manual)
  Members:
    1: Seq_num(2 FGT_AWS_Tun), dead
  Src address:
        0.0.0.0-255.255.255.255
  Dst address:
        10.0.2.0-10.0.2.255
Service(4): Address Mode(IPV4) flags=0x0
  Gen(1), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(manual)
  Members:
    1: Seq_num(1 AWS_VPG), alive, selected
  Src address:
        0.0.0.0-255.255.255.255
  Dst address:
        10.0.2.21-10.0.2.21
```

**3.** Sessions are redirected to the working tunnel:

<!-- page 1584 -->

**a.** Run the following CLI command:

```
# diagnose sys session list
session info: proto=6 proto_state=11 duration=3 expire=3596 timeout=3600 flags=00000000
socktype=0 sockport=0 av_idx=0 use=4
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=AWS_VPG/ vlan_cos=0/255
state=log may_dirty ndr npu f00 csf_syncd_log app_valid
statistic(bytes/packets/allow_err): org=504/4/1 reply=620/3/1 tuples=3
tx speed(Bps/kbps): 150/1 rx speed(Bps/kbps): 184/1
orgin->sink: org pre->post, reply pre->post dev=0->17/17->0 gwy=169.254.55.153/0.0.0.0
hook=post dir=org act=snat 10.100.88.101:56373->10.0.2.20:80(169.254.55.154:56373)
hook=pre dir=reply act=dnat 10.0.2.20:80->169.254.55.154:56373(10.100.88.101:56373)
hook=post dir=reply act=noop 10.0.2.20:80->10.100.88.101:56373(0.0.0.0:0)
pos/(before,after) 0/(0,0), 0/(0,0)
src_mac=00:09:0f:00:03:01
misc=0 policy_id=32 auth_info=0 chk_client_info=0 vd=0
serial=00b87199 tos=ff/ff app_list=2000 app=34050 url_cat=0
rpdb_link_id= 80000000 rpdb_svc_id=0 ngfwid=n/a
npu_state=0x3041008
session info: proto=6 proto_state=66 duration=3 expire=1 timeout=3600 flags=00000000
socktype=0 sockport=0 av_idx=0 use=4
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=AWS_VPG/ vlan_cos=0/255
state=log may_dirty ndr f00 csf_syncd_log
statistic(bytes/packets/allow_err): org=48/1/0 reply=40/1/1 tuples=3
tx speed(Bps/kbps): 15/0 rx speed(Bps/kbps): 12/0
orgin->sink: org pre->post, reply pre->post dev=5->17/17->5
gwy=169.254.55.153/10.100.88.101
hook=post dir=org act=snat 10.100.88.101:56383->10.0.2.20:443(169.254.55.154:56383)
hook=pre dir=reply act=dnat 10.0.2.20:443->169.254.55.154:56383(10.100.88.101:56383)
hook=post dir=reply act=noop 10.0.2.20:443->10.100.88.101:56383(0.0.0.0:0)
pos/(before,after) 0/(0,0), 0/(0,0)
src_mac=00:09:0f:00:03:01
misc=0 policy_id=32 auth_info=0 chk_client_info=0 vd=0
serial=00b876bb tos=ff/ff app_list=2000 app=0 url_cat=0
rpdb_link_id= 80000000 rpdb_svc_id=0 ngfwid=n/a
npu_state=0x3041008
total session 2
```

**4.** Routes to the *FGT_AWS_Tun* tunnel are removed: **a.** If *Optimal* dashboards is selected, go to *Dashboard > Network* and expand the Routing widget to view the routing table. If *Comprehensive* dashboards is selected, go to *Dashboard > Routing Monitor* and select *Static &* *Dynamic* in the widget toolbar to view the routing table:

<!-- page 1585 -->

**b.** Run the following CLI command:

```
# get router info routing-table all
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP
       O - OSPF, IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2
       i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area
       * - candidate default
Routing table for VRF=0
S*
        0.0.0.0/0 [1/0] via 10.100.64.254, port1
                  [1/0] via 10.100.65.254, port5
S
        10.0.2.0/24 [1/0] via 169.254.55.153, AWS_VPG
C
        10.0.10.0/24 is directly connected, Branch-HQ-A
C
        10.0.10.1/32 is directly connected, Branch-HQ-A
…
```

<!-- page 1586 -->
