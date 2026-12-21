---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Network"
title: "Multicast"
pages: [838, 862]
---

# Multicast

<!-- page 838 -->

The following topics include information about multicast:

- Multicast routing and PIM support on page 838

- Configuring multicast forwarding on page 844

- Using IPS inspection for multicast UDP traffic on page 850

- Including denied multicast sessions in the session table on page 853

- IPv6 multicast routing BSR support on page 855

## Multicast routing and PIM support

Multicasting (also called IP multicasting) consists of using a single multicast source to send data to many receivers. Multicasting can be used to send data to many receivers simultaneously while conserving bandwidth and reducing network traffic. Multicasting can be used for one-way delivery of media streams to multiple receivers and for one-way data transmission for news feeds, financial information, and so on. Many dynamic routing protocols such as RIPv2, OSPF, and EIGRP use multicasting to share hello packets and routing information.

A FortiGate can operate as a Protocol Independent Multicast (PIM) version 2 router. FortiGates support PIM sparse mode (RFC 4601) and PIM dense mode (RFC 3973), and can service multicast servers or receivers on the network segment to which a FortiGate interface is connected. Groups are supported in the PIM join/prune messages. Multicast routing is not supported in transparent mode.

To support PIM communications, the sending and receiving applications, and all connecting PIM routers in between, must be enabled with PIM version 2. PIM can use static routes, RIP, OSPF, or BGP to forward multicast packets to their destinations. To enable source-to-destination packet delivery, sparse mode or dense mode must be enabled on the PIM router interfaces. Sparse mode routers cannot send multicast messages to dense mode routers. If the FortiGate is located between a source and a PIM router, between two PIM routers, or is connected directly to a receiver, you must manually create a multicast policy to pass encapsulated (multicast) packets or decapsulated data (IP traffic) between the source and destination.

### PIM domains

A PIM domain is a logical area comprising a number of contiguous networks. The domain contains at least one bootstrap router (BSR), and if sparse mode is enabled, a number of rendezvous points (RPs) and designated routers (DRs). When PIM is enabled, the FortiGate can perform any of these functions at any time as configured.

<!-- page 839 -->

A PIM domain can be configured in the GUI by going to *Network > Multicast*, or in the CLI using `config router` `multicast`. Note that PIM version 2 must be enabled on all participating routers between the source and receivers. Use `config router multicast` to set the global operating parameters.

When PIM is enabled, the FortiGate allocates memory to manage mapping information. The FortiGate communicates with neighboring PIM routers to acquire mapping information and, if required, processes the multicast traffic associated with specific multicast groups.

Instead of sending multiple copies of generated IP traffic to more than one specific IP destination address, PIM-enabled routers encapsulate the data and use a Class D multicast group address (224.0.0.0 to 239.255.255.255) to forward multicast packets to multiple destinations. A single stream of data can be sent because one destination address is used. Client applications receive multicast data by requesting that the traffic destined for a certain multicast group address be delivered to them.

### PIM support for virtual routing and forwarding (VRF)

PIM supports all VRFs (up to 511) and is aware of IPv4 and IPv6 multicast routing and forwarding over a single overlay, enhancing network scalability and flexibility compared to the previous VRF 0-only support. See Virtual routing and forwarding on page 889 for more information.

Per-VRF commands are included for multicast routing or it can be configured in *Network > Multicast*.

**To configure VRF settings for multicast routing in the CLI:**

```
config router {multicast | multicast6}
    config pim-sm-global-vrf
        edit <id>
            set bsr-candidate {enable | disable}
            set bsr-interface <string>
            set bsr-priority <integer>
            set bsr-hash <integer>
            set bsr-allow-quick-refresh {enable | disable}
            set cisco-crp-prefix {enable | disable}
            config rp-address
                edit <id>
                    set *ip6-address <IPv6 addr>
                    set group <string>
                next
            end
        next
    end
end
```

| **Command or option** | **Description** |
|---|---|
| `config pim-sm-global-vrf` | Per-VRF PIM sparse-mode global settings. |
| `bsr-candidate {enable \|` `disable}` | Enable/disable allowing this router to become a bootstrap router (BSR). |
| `bsr-interface <string>` | Interface to advertise as candidate BSR. |
| **Command or option** | **Description** |
| `bsr-priority <integer>` | BSR priority (0 - 255, default = 0). |
| `bsr-hash <integer>` | BSR hash length (0 - 32, default = 10). |
| `bsr-allow-quick-refresh` `{enable \| disable}` | Enable/disable accept BSR quick refresh packets from neighbors. |
| `cisco-crp-prefix {enable \|` `disable}` | Enable/disable making candidate RP compatible with old Cisco IOS: • `enable`: Do not allow sending group prefix of zero. • `disable`: Allow sending group prefix of zero. |
| `config rp-address` | Statically configure RP addresses. |
| `*ip6-address <IPv6 addr>` | RP router IPv6 address. |
| `group <string>` | Groups to use this RP. |

<!-- page 840 -->

VRF support is also included in the following `diagnose`, `get`, and `execute` commands:

```
diagnose ip multicast mfc-add
diagnose ip multicast mfc-del
diagnose vpn {mr | mr6} add
diagnose vpn {mr | mr6} del
get router info multicast igmp groups
get router info multicast igmp groups-detail
get router info multicast pim sparse-mode bsr-info
get router info multicast pim sparse-mode next-hop
get router info multicast pim sparse-mode rp-mapping
get router info multicast pim sparse-mode table
get router info multicast table
get router info multicast table-count
get router info6 multicast mld groups
get router info6 multicast mld groups-detail
get router info6 multicast pim sparse-mode bsr-router
get router info6 multicast pim sparse-mode mroute
get router info6 multicast pim sparse-mode nexthop
get router info6 multicast pim sparse-mode rp mapping
get router info6 multicast pim sparse-mode rp-hash
execute mrouter clear multicast-routes
execute mrouter clear sparse-mode-bsr
execute mrouter clear sparse-routes
execute mrouter clear statistics
execute mrouter6 clear mld group
execute mrouter6 clear sparse-routes
```

NPU offloading of VRF multicast traffic on a dynamic IPsec tunnel is not supported.

**To configure VRF settings for multicast routing in the GUI:**

**1.** Go to *Network > Multicast*. **2.** Enable *Multicast routing* if you are configuring multicast for the first time in the GUI.

<!-- page 841 -->

**3.** Under *VRF multicast routing*, click *Create new*.

**4.** Configure the settings as needed.

**5.** Click *OK*. **6.** Click *Apply*.

### IPv4 example

This example uses the following topology:

In this example, the multicast server:

- Sends out multicast traffic 225.1.1.1 from 22.1.1.22 in VRF1.

- Sends out multicast traffic 225.1.1.2 from 22.1.1.55 in VRF2.

<!-- page 842 -->

**To verify VRF in IPv4 multicast routing:**

**1.** Review the sniffer information:

- The VRF1 client can receive 225.1.1.1 and cannot receive 225.1.1.2:

```
24.872130 vd33-vlan33 in 22.1.1.22 -> 225.1.1.1: icmp: echo request
25.872117 vd3-vlan33 out 22.1.1.22 -> 225.1.1.1: icmp: echo request
25.872123 vd33-vlan33 in 22.1.1.22 -> 225.1.1.1: icmp: echo request
26.872131 vd3-vlan33 out 22.1.1.22 -> 225.1.1.1: icmp: echo request
26.872137 vd33-vlan33 in 22.1.1.22 -> 225.1.1.1: icmp: echo request
```

- The VRF2 client can receive 225.1.1.2 and cannot receive 225.1.1.1:

```
4.320988 vd3-vlan331 out 22.1.1.55 -> 225.1.1.2: icmp: echo request
4.320996 vd4-vlan331 in 22.1.1.55 -> 225.1.1.2: icmp: echo request
5.320703 vd3-vlan331 out 22.1.1.55 -> 225.1.1.2: icmp: echo request
5.320717 vd4-vlan331 in 22.1.1.55 -> 225.1.1.2: icmp: echo request
6.320671 vd3-vlan331 out 22.1.1.55 -> 225.1.1.2: icmp: echo request
6.320678 vd4-vlan331 in 22.1.1.55 -> 225.1.1.2: icmp: echo request
```

**2.** Review the group information:

```
# get router info multicast igmp groups
IGMP Connected Group Membership
VRF Group Address
                     Interface
                                          Uptime
                                                  Expires
                                                                   Last Reporter
1
    225.1.1.1
                     vd3-vlan33
                                          00:15:16 stopped(static)  0.0.0.0
2
    225.1.1.2
                     vd3-vlan331
                                          00:14:49 stopped(static)  0.0.0.0
```

### IPv6 example

This example uses the following topology:

In this example, the multicast server:

- Sends out multicast traffic ff0e::10 from 2000:172:16:205::11 in VRF1.

- Sends out multicast traffic ff0e::20 from 2000:172:16:205::22 in VRF2.

**To configure IPv6 multicast-flow:**

```
config router multicast6-flow
    edit "flow6a"
        config flows
            edit 1
                set group-addr ff0e::10
            next
        end
    next
    edit "flow6b"
        config flows
            edit 1
                set group-addr ff0e::20
            next
        end
    next
end
```

<!-- page 843 -->
**To configure PIM-SM global settings for each VRF:**

```
config router multicast6
    set multicast-routing enable
    config interface
        edit "vd3-1"
        next
        edit "vd3-vlan33"
        next
        edit "vd3-vlan331"
        next
    end
    config pim-sm-global-vrf
        edit 2
            config rp-address
                edit 1
                    set ip6-address 2011::12
                next
            end
        next
        edit 1
            config rp-address
                edit 1
                    set ip6-address 2011::11
                next
            end
        next
    end
end
```

For brevity, only the commands relevant to this feature are included.

<!-- page 844 -->

**To verify VRF in IPv6 multicast routing:**

**1.** Review the sniffer information:

- The VRF1 client can receive ff0e::10 and cannot receive ff0e::20:

```
0.800190 npu0_vlink0 out 2000:172:16:205::11.33372 -> ff0e::10.5001: udp 46 [flowlabel
0xa620f]
0.800197 vd33-vlan33 in 2000:172:16:205::11.33372 -> ff0e::10.5001: udp 46 [flowlabel
0xa620f]
```

- The VRF2 client can receive ff0e::20 and cannot receive ff0e::10:

```
0.666623 vd3-vlan331 out 2000:172:16:205::22.33372 -> ff0e::20.5001: udp 46 [flowlabel
0xa620f
0.666630 vd3-vlan331 out 2000:172:16:205::22.33372 -> ff0e::20.5001: udp 46 [flowlabel
0xa620f
```

**2.** Review the group information:

```
# get router info6 multicast mld groups
MLD Connected Group Membership
VRF Group Address
                                            Interface
                                                                Uptime
                                                                         Expires
                                                                                  Last
Reporter
1
    ff0e::10
                                            vd3-vlan33
                                                                00:21:05 now(static) ::
2
    ff0e::20
                                            vd3-vlan331
                                                                00:21:05 now(static) ::
```

## Configuring multicast forwarding

There is sometimes confusion between the terms forwarding and routing. These two functions should not take place at the same time. Multicast forwarding should be enabled when the FortiGate is in NAT mode and you want to forward multicast packets between multicast routers and receivers. However, this function should not be enabled when the FortiGate itself is operating as a multicast router, or has an applicable routing protocol that uses multicast.

Multicast forwarding is not supported on enhanced MAC VLAN interfaces. To use multicast with enhanced MAC VLAN interfaces, use PIM (Multicast routing and PIM support on page 838).

There are two steps to configure multicast forwarding:

**1.** Enabling multicast forwarding on page 844 **2.** Configuring multicast policies on page 845

### Enabling multicast forwarding

Multicast forwarding is enabled by default. If a FortiGate is operating in transparent mode, adding a multicast policy enables multicast forwarding. In NAT mode you must use the `multicast-forward` setting to enable or disable multicast forwarding.

<!-- page 845 -->

### Multicast forwarding in NAT mode

When `multicast-forward` is enabled, the FortiGate forwards any multicast IP packets in which the TTL is 2 or higher to all interfaces and VLAN interfaces, except the receiving interface. The TTL in the IP header will be reduced by 1. Even though the multicast packets are forwarded to all interfaces, you must add multicast policies to allow multicast packets through the FortiGate.

**To enable multicast forwarding in NAT mode:**

```
config system settings
    set multicast-forward enable
end
```

### Prevent the TTL for forwarded packets from being changed

You can use the `multicast-ttl-notchange` option so that the FortiGate does not increase the TTL value for forwarded multicast packets. Use this option only if packets are expiring before reaching the multicast router.

**To prevent the TTL for forwarded packets from being changed:**

```
config system settings
    set multicast-ttl-notchange enable
end
```

### Disable multicast traffic from passing through the FortiGate without a policy check in transparent mode

In transparent mode, the FortiGate does not forward frames with multicast destination addresses. The FortiGate should not interfere with the multicast traffic used by routing protocols, streaming media, or other multicast communication. To avoid any issues during transmission, you can disable `multicast-skip-policy` and configure multicast security policies.

**To disable multicast traffic from passing through the FortiGate without a policy check in transparent mode:**

```
config system settings
    set multicast-skip-policy disable
end
```

### Configuring multicast policies

Multicast packets require multicast policies to allow packets to pass from one interface to another. Similar to firewall policies, in a multicast policy you specify the source and destination interfaces, and the allowed address ranges for the source and destination addresses of the packets. You can also use multicast policies to configure source NAT and destination NAT for multicast packets.

Keep the following in mind when configuring multicast policies:

<!-- page 846 -->

- The matched forwarded (outgoing) IP multicast source IP address is changed to the configured IP address.

- The `snat` setting is optional. Use it when SNAT is needed.

IPv4 and IPv6 multicast policies can be configured in the GUI. Go to *System > Feature Visibility*. Search for and enable *Multicast Policy* and *IPv6*.

### Sample basic policy

In this basic policy, multicast packets received on an interface are flooded unconditionally to all interfaces on the forwarding domain, except the incoming interface.

The destination address (`dstaddr`) is a multicast address object. The `all` option corresponds to all multicast addresses in the range 224.0.0.0-239.255.255.255.

**To configure the multicast policy in the CLI:**

```
config firewall multicast-policy
    edit 1
        set name "basic"
        set srcintf "any"
        set dstintf "any"
        set srcaddr "all"
        set dstaddr "all"
    next
end
```

**To configure the multicast policy in the GUI:**

**1.** Go to *Policy & Objects > Multicast Policy* an click *Create New*. **2.** Enter the required information:

| **Name** | basic |
|---|---|
| **Incoming Interface** | any |
| **Outgoing Interface** | any |
| **Source Address** | all |
| **Destination Address** | all |

<!-- page 847 -->

**3.** Click *OK*.

### Sample policy with specific source and destination interfaces

This multicast policy only applies to the source port `wan1` and the destination port `internal`.

**To configure the multicast policy in the CLI:**

```
config firewall multicast-policy
    edit 1
        set name "SrcDst"
        set srcintf "wan1"
        set dstintf "internal"
        set srcaddr "all"
        set dstaddr "all"
    next
end
```

**To configure the multicast policy in the GUI:**

**1.** Go to *Policy & Objects > Multicast Policy* an click *Create New*. **2.** Enter the required information:

| **Name** | SrcDst |
|---|---|
| **Incoming Interface** | wan1 |
| **Outgoing Interface** | internal |
| **Source Address** | all |
| **Destination Address** | all |

**3.** Click *OK*.

<!-- page 848 -->

### Sample policy with specific source address object

In this policy, packets are allowed to flow from `wan1` to `internal`, and sourced by the address 172.20.120.129, which is represented by the `example_addr-1` address object.

**To configure the multicast policy in the CLI:**

```
config firewall multicast-policy
    edit 1
        set name "SrcAdd"
        set srcintf "wan1"
        set dstintf "internal"
        set srcaddr "example_addr-1"
        set dstaddr "all"
    next
end
```

**To configure the multicast policy in the GUI:**

**1.** Go to *Policy & Objects > Multicast Policy* an click *Create New*. **2.** Enter the required information:

| **Name** | SrcAdd |
|---|---|
| **Incoming Interface** | wan1 |
| **Outgoing Interface** | internal |
| **Source Address** | example_addr-1 |
| **Destination Address** | all |

**3.** Click *OK*.

### Sample detailed policy

This policy accepts multicast packets that are sent from a PC with IP address 192.168.5.18 to destination address range 239.168.4.0-255. The policy allows the multicast packets to enter the `internal` interface and

<!-- page 849 -->

then exit the `external` interface. When the packets leave the external interface, their source address is translated to 192.168.18.10.

```
config firewall address
    edit "192.168.5.18"
        set subnet 192.168.5.18 255.255.255.255
    next
end
config firewall multicast-address
    edit "239.168.4.0"
        set start-ip 239.168.4.0
        set end-ip 239.168.4.255
    next
end
config firewall multicast-policy
    edit 1
        set srcintf "internal"
        set dstintf "external"
        set srcaddr "192.168.5.18"
        set dstaddr "239.168.4.0"
        set snat enable
        set snat-ip 192.168.18.10
    next
end
```

To configure multicast policies in the GUI, go to *System > Feature Visibility*. Search for and enable *Multicast Policy*.

### Using multi-VDOM mode

When using multi-VDOM mode, it is important to avoid causing a multicast network loop by creating an all-to-all multicast policy. By default, on models that support NPU virtual links, changing the `vdom-mode` to `multi-vdom` will create a pair of npu0_vlink0 and npu0_vlink1 interfaces in the same root VDOM. By virtue of the all-to-all multicast policy and the fact the npu0_vlink interfaces are virtually connected, it forms a multicast network loop.

Therefore, when using multi-VDOM mode:

**1.** Ensure there is no existing all-to-all multicast policy before changing to multi-VDOM mode. **2.** If an all-to-all multicast policy must be defined, ensure that no two connected interfaces (such as npu0_ vlink0 and npu0_vlink1) belong in the same VDOM.

**This configuration will result in a multicast loop:**

```
config system global
    set vdom-mode multi-vdom
end
config firewall multicast-policy
    edit 1
        set logtraffic enable
        set srcintf "any"
        set dstintf "any"
        set srcaddr "all"
        set dstaddr "all"
    next
end
show system interface
config system interface
    edit "npu0_vlink0"
        set vdom "root"
        set type physical
    next
    edit "npu0_vlink1"
        set vdom "root"
        set type physical
    next
end
```

<!-- page 850 -->
## Using IPS inspection for multicast UDP traffic

IPS inspection can be applied for multicast UDP traffic in multicast firewall policies.

```
config firewall {multicast-policy | multicast-policy6}
    edit <id>
        set utm-status {enable | disable}
        set ips-sensor <name>
        set logtraffic {all | utm | disable}
    next
end
```

IPv4 and IPv6 multicast policies can be configured in the GUI. Go to *System > Feature Visibility*. Search for and enable *Multicast Policy* and *IPv6*.

The multicast policy dialog page (*Policy & Objects > Multicast Policy*) includes a *Security Profiles* section where you can enable *IPS* and apply an IPS profile.

<!-- page 851 -->

### Example

In this example, an IPv4 multicast policy is configured with IPS inspection enabled. Multicast UDP traffic that contains IPS attacks is detected and blocked. A custom IPS signature is created with an infected EICAR pattern for the UDP protocol.

**To use IPS inspection for multicast UDP traffic:**

**1.** Configure the IPS custom signature:

```
config ips custom
    edit "meicar"
        set signature "F-SBID( --name \"meicar\"; --attack_id 9999; --protocol udp; --severity
medium; --default_action clear_session; --pattern \"$EICAR-STANDARD-ANTIVIRUS-TEST-FILE\";)"
        set protocol
UDP
        set log disable
        set action block
    next
end
```

**2.** Configure the IPS sensor:

```
config ips sensor
    edit "test-meicar-1"
        config entries
            edit 1
                set rule 9999
                set status enable
                set action block
            next
        end
    next
end
```

<!-- page 852 -->
**3.** Configure the multicast policy:

```
config firewall multicast-policy
    edit 1
        set srcintf "port38"
        set dstintf "port37"
        set srcaddr "all"
        set dstaddr "all"
        set utm-status enable
        set ips-sensor "test-meicar-1"
    next
end
```

**4.** Add the server to the multicast group 239.1.1.10 and join it using a terminal:

```
fosqa@ips_pc5:~$ iperf -s -u -B 239.1.1.10 -i 1
------------------------------------------------------------
Server listening on UDP port 5001
Binding to local address 239.1.1.10
Joining multicast group
                         239.1.1.10
Receiving 1470 byte datagrams
UDP buffer size:
                  208 KByte (default)
------------------------------------------------------------
[  3] local 239.1.1.10 port 5001 connected with 10.1.100.11 port 52972
```

**5.** From a terminal on the client, send multicast UDP traffic with the EICAR file:

```
root@PC01:~# iperf -c 239.1.1.10 -u -T 3 -t 20 -i 1 -F eicar
------------------------------------------------------------
Client connecting to 239.1.1.10, UDP port 5001
Sending 1470 byte datagrams, IPG target: 11215.21 us (kalman adjust)
Setting multicast TTL to 3
UDP buffer size:
                  208 KByte (default)
------------------------------------------------------------
[  4] local 10.1.100.11 port 33383 connected with 239.1.1.10 port 5001
[ ID] Interval
                     Transfer
                                  Bandwidth
[  4]
       0.0- 0.0 sec
                     1.44 KBytes
                                  1.03 Mbits/sec
[  4] Sent 1 datagrams
```

The traffic will be blocked, and the server will not be able to receive the packets. **6.** Verify that the traffic is blocked. **a.** Verify the IPS event log:

```
# execute log filter category 4
# execute log display
1 logs found.
1 logs returned.
1: date=2023-11-01 time=17:01:43 eventtime=1698883303178500916 tz="-0700"
logid="0419016384" type="utm" subtype="ips" eventtype="signature" level="alert" vd="vd1"
severity="medium" srcip=10.1.100.11 srccountry="Reserved" dstip=239.1.1.10
dstcountry="Reserved" srcintf="port38" srcintfrole="undefined" dstintf="port37"
dstintfrole="undefined" sessionid=18 action="dropped" proto=17 service="udp/5001"
policyid=1 poluuid="09bdd086-78e2-51ee-1d61-0955f9046b53" policytype="multicast-policy"
attack="meicar" srcport=52673 dstport=5001 direction="outgoing" attackid=9999
profile="test-meicar-1" incidentserialno=245366798 msg="custom: meicar" crscore=10
craction=16384 crlevel="medium"
```

<!-- page 853 -->
**b.** Verify the IPS traffic log:

```
# execute log filter category 0
# execute log display
1 logs found.
1 logs returned.
1: date=2023-11-01 time=17:04:39 eventtime=1698883474200006380 tz="-0700"
logid="0002000012" type="traffic" subtype="multicast" level="notice" vd="vd1"
srcip=10.1.100.11 srcport=52673 srcintf="port38" srcintfrole="undefined" dstip=239.1.1.10
dstport=5001 dstintf="port37" dstintfrole="undefined" srccountry="Reserved"
dstcountry="Reserved" sessionid=18 proto=17 action="accept" policyid=1
policytype="multicast-policy" poluuid="09bdd086-78e2-51ee-1d61-0955f9046b53"
policyname="mcast-ips" service="udp/5001" trandisp="noop" duration=180 sentbyte=2996
rcvdbyte=0 sentpkt=2 rcvdpkt=0 appcat="unscanned" utmref=0-266
```

**c.** Verify the multicast session list:

```
# diagnose sys mcast-session list
session info: id=19 vf=1 proto=17 10.1.100.11.56538->239.1.1.10.5001
used=2 path=1 duration=2 expire=177 indev=10
state=00000000:
session-npu-info: ipid/vlifid=0/0 vlanid/vtag_in=0/0 in_npuid=0 tae_index=0 qid=0 fwd_
map=0x00000000
path: log ndr policy=1, outdev=9, tos=0xff
Total 1 sessions
```

## Including denied multicast sessions in the session table

Sessions can be created for denied multicast traffic, enabling subsequent packets to be directly matched and dropped, reducing CPU usage and improving performance.

**To configure denied multicast session inclusion:**

```
config system setting
    set ses-denied-multicast-traffic {disable | enable}
end
```

<!-- page 854 -->
| **Value** | **Description** |
|---|---|
| `disable` | Do not add denied multicast sessions to the session table (default). |
| `enable` | Include denied multicast sessions in the session table. |

### Example

In this example, denied multicast sessions are included in the session table of the VDOM. A deny multicast policy is created and a packet is then sent that hits the policy. Checking the multicast session list shows that a denied multicast session is created.

**To configure and test including denied multicast sessions:**

**1.** Enable including denied multicast sessions:

```
config system setting
    set ses-denied-multicast-traffic enable
end
```

**2.** Create a deny multicast policy in the multicast policy table:

```
config firewall multicast-policy
    edit 1
        set name "Deny_Multicast_Policy"
        set srcintf "port1"
        set dstintf "port3"
        set srcaddr "172-16-200-0"
        set dstaddr "230-0-0-1"
        set action deny
        set logtraffic all
        set auto-asic-offload disable
    next
end
```

**3.** Send packets to hit the deny multicast policy then check the multicast session list. The second session shown is the denied multicast session:

```
# diagnose sys mcast-session list
session info: id=259 vf=1 proto=17 172.16.200.55.34896->230.0.0.10.7878
used=2 path=1 duration=8 expire=174 indev=9 pkts=4 bytes=2160
state=00000000:
session-npu-info: ipid/vlifid=0/0 vlanid/vtag_in=0/0 in_npuid=0 tae_index=0 qid=0 fwd_
map=0x00000000
path: log npu-deny policy=2, outdev=11, tos=0xff
session info: id=260 vf=1 proto=17 172.16.200.55.33488->230.0.0.1.7878
used=2 path=0 duration=6 expire=177 indev=9 pkts=5 bytes=2700
state=00000200: deny
session-npu-info: ipid/vlifid=0/0 vlanid/vtag_in=0/0 in_npuid=0 tae_index=0 qid=0 fwd_
map=0x00000000
Total 2 sessions
```

<!-- page 855 -->
## IPv6 multicast routing BSR support

FortiGate supports BSR (Bootstrap Router) for IPv6 multicast, enabling dynamic RP discovery and aligning IPv6 multicast capabilities with existing IPv4 PIM-SM deployments. BSR is a mechanism in PIM-SM that automates the discovery and advertisement of Rendezvous Points (RPs), simplifying configuration and improving scalability for large-scale multicast environments.

Commands to support multicast flows for IPv6 to be used for static-group in PIM6 interface:

```
config router multicast6-flow
    edit <name>
        config flows
            edit <id>
                set *group-addr <IPv6 addr>
            next
        end
    next
end
```

| **Command or option** | **Description** |
|---|---|
| `config router multicast6-` `flow` | Configure IPv6 multicast-flow. |
| `config flows` | IPv6 multicast-flow entries. |
| `id` | Flow ID. |
| `*group-addr <IPv6 addr>` | Multicast group IP address. |

Commands to support PIM6 RP configurations for PIM6 interface:

```
config router multicast6
    config interface
        edit <name>
            set rp-candidate {enable | disable}
            set static-group <string>
            set rp-candidate-group <string>
            set rp-candidate-priority <value>
            set rp-candidate-interval <integer>
        next
    end
end
```

| **Command or option** | **Description** |
|---|---|
| `config interface` | Protocol Independent Multicast (PIM) interfaces. |
| **Command or option** | **Description** |
| `rp-candidate {enable \|` `disable}` | Enable/disable compete to become RP in elections: • `enable`: Compete for RP elections. • `disable`: Do not compete for RP elections. |
| `static-group <string>` | Statically set IPv6 multicast groups to forward out. |
| `rp-candidate-group <string>` | Multicast groups managed by this RP. |
| `rp-candidate-priority` `<value>` | Router's priority as RP (0 - 255, default = 192). |
| `rp-candidate-interval` `<integer>` | RP candidate advertisement interval (1 - 16383 sec, default = 60). |

<!-- page 856 -->

Commands to support PIM6 BSR configurations without VRF:

```
config router multicast6
    config pim-sm-global
        set bsr-candidate {enable | disable}
        set bsr-interface <string>
        set bsr-priority <integer>
        set bsr-hash <integer>
        set bsr-allow-quick-refresh {enable | disable}
        set cisco-crp-prefix {enable | disable}
        set cisco-ignore-rp-set-priority {enable | disable}
        set spt-threshold {enable | disable}
        set spt-threshould-group <string>
        config rp-address
            edit <id>
                set *ip6-address <IPv6 addr>
                set group <string>
            next
        end
    end
end
```

| **Command or option** | **Description** |
|---|---|
| `config pim-sm-global` | PIM sparse-mode global settings. |
| `bsr-candidate {enable \|` `disable}` | Enable/disable allowing this router to become a bootstrap router (BSR). |
| `bsr-interface <string>` | Interface to advertise as candidate BSR. |
| `bsr-priority <integer>` | BSR priority (0 - 255, default = 0). |
| `bsr-hash <integer>` | BSR hash length (0 - 32, default = 10). |
| `bsr-allow-quick-refresh` `{enable \| disable}` | Enable/disable accept BSR quick refresh packets from neighbors. |
| `cisco-crp-prefix {enable \|` `disable}` | Enable/disable making candidate RP compatible with old Cisco IOS: • `enable`: Do not allow sending group prefix of zero. |
| **Command or option** | **Description** |
|  | • `disable`: Allow sending group prefix of zero. |
| `cisco-ignore-rp-set-priority` `{enable \| disable}` | Use only hash for RP selection (compatibility with old Cisco IOS): • `enable`: Ignore RP-SET priority value. • `disable`: Do not ignore RP-SET priority value. |
| `spt-threshold {enable \|` `disable}` | Enable/disable switching to source specific tree: • `enable`:Switch to Source tree when available. • `disable`: Do not switch to Source tree when available. |
| `spt-threshould-group` `<string>` | Groups allowed to switch to source tree. |
| `config rp-address` | Statically configure RP addresses. |
| `*ip6-address <IPv6 addr>` | RP router IPv6 address. |
| `group <string>` | Groups to use this RP. |

<!-- page 857 -->

Commands to support PIM6 BSR configurations per VRF:

```
config router multicast6
    config pim-sm-global-vrf
        edit <id>
            set bsr-candidate {enable | disable}
            set bsr-interface <string>
            set bsr-priority <integer>
            set bsr-hash <integer>
            set bsr-allow-quick-refresh {enable | disable}
            set cisco-crp-prefix {enable | disable}
            config rp-address
                edit <id>
                    set *ip6-address <IPv6 addr>
                    set group <string>
                next
            end
        next
    end
end
```

| **Command or option** | **Description** |
|---|---|
| `config pim-sm-global-vrf` | Per-VRF PIM sparse-mode global settings. |
| `bsr-candidate {enable \|` `disable}` | Enable/disable allowing this router to become a bootstrap router (BSR). |
| `bsr-interface <string>` | Interface to advertise as candidate BSR. |
| `bsr-priority <integer>` | BSR priority (0 - 255, default = 0). |
| `bsr-hash <integer>` | BSR hash length (0 - 32, default = 10). |
| `bsr-allow-quick-refresh` `{enable \| disable}` | Enable/disable accept BSR quick refresh packets |
| **Command or option** | **Description** |
|  | from neighbors. |
| `cisco-crp-prefix {enable \|` `disable}` | Enable/disable making candidate RP compatible with old Cisco IOS: • `enable`: Do not allow sending group prefix of zero. • `disable`: Allow sending group prefix of zero. |
| `config rp-address` | Statically configure RP addresses. |
| `*ip6-address <IPv6 addr>` | RP router IPv6 address. |
| `group <string>` | Groups to use this RP. |

<!-- page 858 -->

### Example

This example about large-scale deployments shows how BSR (Bootstrap Router) can be used to dynamically learn the RP info and avoid mis-configurations.

In this example, three FortiGates are configured to support IPv6 multicast routing using PIM-SM. FGT1 and FGT2 are configured as RP and BSR candidates for IPv6 multicast groups, while port4 on FGT3 is connected to a multicast receiver:

- FGT1:

```
config router access-list6
    edit "list6"
        config rule
            edit 1
                set prefix6 ff05::10/128
            next
        end
    next
    edit "list11"
        config rule
            edit 1
                set prefix6 ff05::11/128
            next
        end
    next
end
config router multicast6
    set multicast-routing enable
    config interface
        edit "port1"
            set rp-candidate enable
            set rp-candidate-group "list11"
        next
        edit "port2"
            set rp-candidate enable
            set rp-candidate-group "list6"
            set rp-candidate-priority 200
        next
        edit "fortilink"
        next
    end
    config pim-sm-global
        set bsr-candidate enable
        set bsr-interface "port1"
    end
end
```

<!-- page 859 -->
- FGT2

```
config router access-list6
    edit "list6"
        config rule
            edit 1
                set prefix6 ff05::10/128
            next
        end
    next
end
config router multicast6
    set multicast-routing enable
    config interface
        edit "port1"
            set rp-candidate enable
            set rp-candidate-group "list6"
        next
        edit "npu0_vlink0"
        next
    end
    config pim-sm-global
        set bsr-candidate enable
        set bsr-interface "port1"
    end
end
```

- FGT3

```
config router multicast6
    set multicast-routing enable
    config interface
        edit "npu0_vlink1"
        next
        edit "port4"
        next
    end
end
```

<!-- page 860 -->
Verification of BSR Election and RP Mapping in IPv6 PIM Sparse Mode Across FortiGates:

- FGT1:

```
# get router info6 multicast pim sparse-mode bsr-router
PIMv2 Bootstrap information for VRF 0
  BSR address: 2000:172:16:200::4
  Uptime:
               02:02:12, BSR Priority: 0, Hash mask length: 126
  Expires:
               00:01:12
  Role: Candidate BSR
  State: Candidate BSR
  Candidate RP: 2000:172:16:205::1(port2)
    Advertisement interval 60 seconds
    Next Cand_RP_advertisement in 00:00:15
  Candidate RP: 2000:172:16:200::1(port1)
    Advertisement interval 60 seconds
    Next Cand_RP_advertisement in 00:00:02
# get router info6 multicast pim sparse-mode rp mapping
PIM Group-to-RP Mappings for VRF 0
Group(s): ff05::10/128
  RP: 2000:172:16:200::4
    Info source: 2000:172:16:200::4, via bootstrap, priority 192
         Uptime: 00:54:11, expires: 00:02:19
  RP: 2000:172:16:205::1
    Info source: 2000:172:16:200::4, via bootstrap, priority 200
         Uptime: 00:55:18, expires: 00:02:19
Group(s): ff05::11/128
  RP: 2000:172:16:200::1
    Info source: 2000:172:16:200::4, via bootstrap, priority 192
         Uptime: 00:55:18, expires: 00:02:19
# get router info6 multicast pim sparse-mode rp-hash ff05::11
    VRF 0 RP: 2000:172:16:200::1
    Info source: 2000:172:16:200::4, via bootstrap
# get router info6 multicast pim sparse-mode rp-hash ff05::10
    VRF 0 RP: 2000:172:16:200::4
    Info source: 2000:172:16:200::4, via bootstrap
# get router info6 multicast pim sparse-mode nexthop
Flags: N = New, R = RP, S = Source, U = Unreachable
VRF Destination
                         Type
                               Nexthop
                                         Nexthop
                                                             Nexthop
                                                                      Nexthop Metric Pref
Refcnt
                                 Num
                                         Addr
                                                             Ifindex
                                                                      Name
______________________________________________________________________________________________
  0 2000:172:16:200::1
                         .R..
                               1
                                         2000:172:16:200::1
                                                             7
                                                                              0
                                                                                     0
                                                                                           1
  0 2000:172:16:200::4
                         .RS.
                               1
                                         2000:172:16:200::4
                                                             7
                                                                              0
                                                                                     0
                                                                                           3
  0 2000:172:16:205::11
                         ..S.
                               1
                                         2000:172:16:205::11
                                                             8
                                                                              0
                                                                                     0
                                                                                           1
# get router info6 multicast pim sparse-mode mroute
IP Multicast Routing Table
(*,*,RP) Entries: 0
(*,G) Entries: 1
(S,G) Entries: 1
(S,G,rpt) Entries: 0
FCR Entries: 0
VRF 0 (2000:172:16:205::11, ff05::10)
RPF nbr: ::
RPF idx: None
SPT bit: 1
Upstream State: JOINED
 Local:
 Joined:
     port1
 Asserted:
 Outgoing:
     port1
VRF 0 (*, ff05::11)
RP: 2000:172:16:200::1
RPF nbr: ::
RPF idx: None
Upstream State: JOINED
 Local:
 Joined:
     port1
 Asserted:
FCR:
```

<!-- page 861 -->
- FGT2

```
# get router info6 multicast pim sparse-mode bsr-router
PIMv2 Bootstrap information for VRF 0
This system is the Bootstrap Router (BSR)
  BSR address: 2000:172:16:200::4
  Uptime:
               00:55:37, BSR Priority: 0, Hash mask length: 126
  Next bootstrap message in 00:00:28
  Role: Candidate BSR
  State: Elected BSR
  Candidate RP: 2000:172:16:200::4(port1)
    Advertisement interval 60 seconds
    Next Cand_RP_advertisement in 00:00:25
# get router info6 multicast pim sparse-mode rp mapping
PIM Group-to-RP Mappings for VRF 0
This system is the Bootstrap Router (v2)
Group(s): ff05::10/128
  RP: 2000:172:16:200::4
    Info source: 2000:172:16:200::4, via bootstrap, priority 192
         Uptime: 00:55:51, expires: 00:01:39
  RP: 2000:172:16:205::1
    Info source: 2000:172:16:205::1, via bootstrap, priority 200
         Uptime: 00:57:36, expires: 00:01:54
Group(s): ff05::11/128
  RP: 2000:172:16:200::1
    Info source: 2000:172:16:200::1, via bootstrap, priority 192
         Uptime: 00:57:49, expires: 00:01:41
```

<!-- page 862 -->
- FGT3

```
# get router info6 multicast pim sparse-mode bsr-router
PIMv2 Bootstrap information for VRF 0
  BSR address: 2000:172:16:200::4
  Uptime:
               02:04:31, BSR Priority: 0, Hash mask length: 126
  Expires:
               00:01:53
  Role: Non-candidate BSR
  State: Accept Preferred
# get router info6 multicast pim sparse-mode rp mapping
PIM Group-to-RP Mappings for VRF 0
Group(s): ff05::10/128
  RP: 2000:172:16:200::4
    Info source: 2000:172:16:200::4, via bootstrap, priority 192
         Uptime: 00:56:21, expires: 00:02:09
  RP: 2000:172:16:205::1
    Info source: 2000:172:16:200::4, via bootstrap, priority 200
         Uptime: 00:57:28, expires: 00:02:09
Group(s): ff05::11/128
  RP: 2000:172:16:200::1
    Info source: 2000:172:16:200::4, via bootstrap, priority 192
         Uptime: 00:57:28, expires: 00:02:09
```
