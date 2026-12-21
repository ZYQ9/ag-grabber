---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Network"
title: "Dynamic routing"
pages: [675, 838]
---

# Dynamic routing

<!-- page 675 -->

Dynamic routing protocols attempt to build a map of the network topology to identify the best routes to reach different destinations. Instead of manually defining static routes, which is not scalable, dynamic routing typically involves defining neighbors and peer routers that share their network topology and routing updates with each other. Protocols like distance vector, link state, and path vector are used by popular routing protocols. FortiGate supports RIP, OSPF, BGP, and IS-IS, which are interoperable with other vendors. When different dynamic routing protocols are used, the administrative distance of each protocol helps the FortiGate decide which route to pick.

Go to *System > Feature Visibility*. Search for and enable *Advanced Routing* to configure dynamic routing options in the GUI. See Feature visibility on page 4435 for more information.

Starting in 7.6.5, FortiGate models with 2 GB or 4 GB of RAM have optimized memory, and routing daemons are started only when routing configurations are detected. Routing daemons can be identified by following names:

- nsm

- bgpd

- pdmd

- pimd

- ospfd

- ospf6d

- isisd

- ripd

- ripngd

<!-- page 676 -->

- pim6d

When the routing daemons are running, you can list the processes with commands such as `diagnose sys top` and `diagnose sys top-mem`.

This section includes:

- RIP on page 677

- OSPF on page 698

- BGP on page 716

- BFD on page 813

- Routing objects on page 823

To view the routing table and perform route look-ups in the GUI, go to *Dashboard > Network Monitor > Routing*.

**To view the routing table in the CLI:**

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
     0.0.0.0/0 [5/0] via 192.168.0.1, wan1
C
     10.10.10.0/24 is directly connected, internal
C
     169.254.2.1/32 is directly connected, Dialup-test
C
     172.31.0.0/30 is directly connected, toKVM-MPLS
C
     172.31.0.1/32 is directly connected, toKVM-MPLS
C
     192.168.0.0/24 is directly connected, wan1
O
     192.168.2.0/24 [110/101] via 10.10.10.11, internal, 00:00:26
S
     192.168.20.0/24 [10/0] via 172.31.0.2, toKVM-MPLS
      [10/0] via 10.10.10.11, internal
```

<!-- page 677 -->
## RIP

Routing Information Protocol (RIP) is a distance-vector routing protocol that is intended for small and relatively homogeneous networks. It works well when there are minimal redundant paths and limited hop counts. FortiGate supports RIP version 1 (RFC 1058), RIP version 2 (RFC 2453), and RIPng (RFC 2080).

### Basic configuration

**To configure the FortiGate to participate in RIP using the most basic configurations in the GUI:**

**1.** Go to *Network > RIP*. **2.** Set the *Version*. **3.** Add the networks that the FortiGate will advertise in and that will participate in RIP. **4.** If the interface settings, such as passive interface, authentication, or enabling send/receive updates, must be edited, add the interfaces to the *Interface* table. **5.** Click *Apply*.

**To configure the FortiGate to participate in RIP using the most basic configurations in the CLI:**

```
config router rip
    config network
        edit 1
            set prefix <subnet> <netmask>
        next
    end
    config interface
        edit <interface>
            set receive-version 2
            set send-version 2
        next
    end
end
```

### Default route injection

Enabling *Inject default route* (`default-information-originate`) advertises a default route into the FortiGate's RIP network.

**To enable/disable default route injection in the GUI:**

**1.** Go to *Network > RIP*. **2.** Expand the *Advanced Options*. **3.** Enable/disable *Inject Default Route*. **4.** Click *OK*.

<!-- page 678 -->

**To enable/disable default route injection in the CLI:**

```
config router rip
    set default-information-originate {enable | disable}
end
```

### Default metric

The default metric setting sets the default metric for all redistributed routes. If the default metric is set to five, and static routes are redistributed, then static routes have a metric of five. This value can be overridden by setting a specific metric value for a protocol. For example, the static route metric can be set to two, overriding the default metric.

```
config router rip
    set default-metric 5
    config redistribute "static"
        set status enable
        set metric 2
    end
end
```

The default metric is five, but redistributed static routes have a metric of two. So, the default metric is overridden and the metric for redistributed static routes is two.

### Timers

RIP uses the update, timeout, and garbage timers to regulate its performance. The default timer settings are effective in most configurations. When customizing the settings, you must ensure that the new settings are compatible with your local routers and access servers.

Go to *Network > RIP* and expand the *Advanced Options* to configure the timers in the GUI, or use the CLI:

```
config router rip
    set timeout-timer <seconds>
    set update-timer <seconds>
    set garbage-timer <seconds>
end
```

### Update timer

The update timer sets the interval between routing updates. The default value is 30 seconds. Randomness is added to help prevent network congestion due to multiple routers trying to update their neighbors simultaneously. The update timer must be at least three times shorter than the timeout timer.

If there is significant RIP traffic on the network, you can increase the update timer to send fewer updates. You must apply the same increase to all routers on the network to avoid timeouts that degrade your network speed.

<!-- page 679 -->

### Timeout timer

The timeout timer is the maximum amount of time that a reachable route is kept in the routing table since its last update. The default value is 180 seconds. If an update for the route is received before the timeout period elapses, then the timer is reset. The timeout timer should be at least three times longer than the update timer.

If routers are not responding to updates in time, increasing the timeout timer can help. A longer timeout timer results in longer update periods, and the FortiGate could wait a considerable amount of time for all of the timers to expire on an unresponsive route.

### Garbage timer

The garbage timer is the amount of time that the FortiGate advertises a route as unreachable before deleting the route from the routing table. The default value is 120 seconds.

If the timer is short, older routes are removed from the routing table more quickly, resulting in a smaller routing table. This can be useful for large networks, or if the network changes frequently.

### Authentication and key chain

RIP version 1 (RIPv1) has no authentication. RIP version 2 (RIPv2) uses text passwords or authentication keys to ensure that the routing information exchanged between routers is reliable. For authentication to work, both the sending and receiving routers must be set to use authentication and must be configured with the same password or keys. An authentication key that uses authentication key chains is more secure than a text password because the intervals when the key is valid can be configured.

A key chain is a list of one or more authentication keys that each have send and receive lifetimes. Keys are used to authenticate routing packets only during the keys specified lifetimes. The FortiGate migrates from one key to the next according to the scheduled lifetimes. The sending and receiving routers should have synchronized system dates and times to ensure that both ends are using the same keys at the same times. You can overlap the key lifetimes to make sure that a key is always available, even if there is some difference in the system times.

**To configure a text password in the GUI:**

**1.** Go to *Network > RIP*. **2.** In the *Interfaces* table, click *Create New*, or edit an existing interface. **3.** Enable *Authentication* and select *Text* or *MD5*. **4.** Click *Change*, and enter the password. **5.** Configure the remaining settings as needed. **6.** Click *OK*. **7.** Click *Apply*.

**To configure a text password in the CLI:**

```
config router rip
    config interface
        edit <interface>
            set auth-mode {text | md5}
            set auth-string **********
        next
    end
end
```

<!-- page 680 -->
**To configure a key chain with two sequentially valid keys and use it in a RIP interface:**

```
config router key-chain
    edit rip_key
        config key
            edit 1
                set accept-lifetime 09:00:00 23 02 2020 09:00:00 17 03 2020
                set send-lifetime 09:00:00 23 02 2020 09:00:00 17 03 2020
                set key-string **********
            next
            edit 2
                set accept-lifetime 09:01:00 17 03 2020 09:00:00 1 04 2020
                set send-lifetime 09:01:00 17 03 2020 09:00:00 1 04 2020
                set key-string **********
            next
        end
    next
end
config router rip
    config interface
        edit port1
            set auth-keychain "rip_key"
        next
    end
end
```

### Passive RIP interfaces

By default, an active RIP interface keeps the FortiGate routing table current by periodically asking neighbors for routes and sending out route updates. This can generate a significant amount of extra traffic in a large network.

A passive RIP interface listens to updates from other routers, but does not send out route updates. This can reduce network traffic when there are redundant routers in the network that would always send out essentially the same updates.

This example shows how to configure a passive RIPv2 interface on port1 using MD5 authentication.

**To configure a passive RIP interface in the GUI:**

**1.** Go to *Network > RIP*. **2.** In the *Interfaces* table, click *Create New*. **3.** Set *Interface* to the required interface. **4.** Enable *Passive*. **5.** Enable *Authentication* and set it to *MD5*.

<!-- page 681 -->

**6.** Click *Change* and enter a password. **7.** Set *Receive Version* to *2*. **8.** Click *OK*.

**To configure a passive RIP interface in the CLI:**

```
config router rip
    set passive-interface "port1"
    config interface
        edit "port1"
            set auth-mode md5
            set auth-string **********
            set receive-version 2
            set send-version 2
        next
    end
end
```

### RIP and IPv6

RIP next generation (RIPng) is an extension of RIPv2 that includes support for IPv6. See Basic RIPng example on page 695 and IPv6 tunneling on page 1037 for more information.

### Basic RIP example

In this example, a medium-sized network is configured using RIPv2.

- Two core routers, RIP Router2 and RIP Router3, connect to the ISP router for two redundant paths to the internet.

- Two other routers, RIP Router1 and RIP Router4, connect to the two core routers and to different local networks.

- The ISP router is using RIP for its connections to the core routers, and redistributes its default route to the network - that is, default route injection is enabled.

- The ISP router uses NAT and has a static route to the internet. None of the other routers use NAT or static routes.

<!-- page 682 -->

All of the FortiGate routers are configured as shown, using netmask 255.255.255.0. Firewall policies have been configured to allow the required traffic to flow across the interfaces.

| **Router** | **Interface** | **Interface name** | **IP address** |
|---|---|---|---|
| Router1 | port1 | LoSales | 10.11.101.101 |

| port2 | vd12link0 | 10.11.201.101 |
|---|---|---|
| port3 | vd13link0 | 10.11.202.101 |

| Router2 | port1 | vd23link0 | 10.12.101.102 |
|---|---|---|---|

| port2 | vd12link1 | 10.11.201.102 |
|---|---|---|
| port3 | vd42link1 | 10.14.201.102 |
| port4 | vdr2link1 | 172.20.120.102 |

| Router3 | port1 | vd23link1 | 10.12.101.103 |
|---|---|---|---|

| port2 | vd13link1 | 10.11.202.103 |
|---|---|---|
| port3 | vd43link1 | 10.14.202.103 |
| port4 | vdr3link1 | 172.20.121.103 |

| Router4 | port1 | LoAccounting | 10.14.101.104 |
|---|---|---|---|

| port2 | vd42link0 | 10.14.201.104 |
|---|---|---|
| port3 | vd43link0 | 10.14.202.104 |

| ISP Router | port1 | port1 | To internet |
|---|---|---|---|

| port2 | vdr2link0 | 172.20.120.5 |
|---|---|---|
| port3 | vdr3link0 | 172.20.121.5 |

<!-- page 683 -->

After configuring each router, you can check the status of the connections by viewing the RIP database, RIP interfaces, and routing table. See Verifying the configuration on page 688.

After the network is configured, you can test it to ensure that when network events occur, such as a downed link, routing updates are triggered and converge as expected. See Testing the configuration and routing changes on page 692.

### ISP router

**To configure the ISP Router in the GUI:**

**1.** Go to *Network > RIP*. **2.** Set the *Version* to *2*. **3.** Under *Networks*, add two networks:

- *172.20.120.0/255.255.255.0*

- *172.20.121.0/255.255.255.0* **4.** Add the interfaces: **a.** In the *Interfaces* table, click *Create New*. **b.** Set *Interface* to *port2*. **c.** Leave the remaining settings as their default values. **d.** Click *OK*. **e.** Repeat these steps for *port3*. **5.** Under *Advanced Options*, enable *Inject Default Route*. This setting allows the ISP router to share its default 0.0.0.0 routes with other routers in the RIP network. **6.** Click *Apply*.

**To configure the ISP Router in the CLI:**

```
  config router rip
     set default-information-originate enable
     config network
         edit 1
             set prefix 172.20.121.0 255.255.255.0
         next
         edit 2
             set prefix 172.20.120.0 255.255.255.0
         next
     end
     config interface
         edit "port2"
             set receive-version 2
             set send-version 2
         next
         edit "port3"
             set receive-version 2
             set send-version 2
         next
    end
end
```

<!-- page 684 -->
### Router2 and Router3

Router2 and Router3 RIP configurations have different IP addresses, but are otherwise the same.

**To configure Router2 and Router3 in the GUI:**

**1.** Go to *Network > RIP*. **2.** Set the *Version* to *2*. **3.** Under *Networks*, add the IP addresses for each port:

| Router2 | 10.12.101.0/255.255.255.0 |
|---|---|

> 10.11.201.0/255.255.255.0
>
> 10.14.201.0/255.255.255.0
>
> 172.20.120.0/255.255.255.0

| Router3 | 10.12.101.0/255.255.255.0 |
|---|---|

> 10.11.202.0/255.255.255.0
>
> 10.14.202.0/255.255.255.0
>
> 172.20.121.0/255.255.255.0

**4.** Add the interfaces: **a.** In the *Interfaces* table, click *Create New*. **b.** Set *Interface* to *port1*. **c.** Leave the remaining settings as their default values. **d.** Click *OK*. **e.** Repeat these steps for *port2*, *port3*, and *port4*. **5.** Click *Apply*.

**To configure Router2 in the CLI:**

```
config router rip
    config network
        edit 1
            set prefix 10.12.101.0 255.255.255.0
        next
        edit 2
            set prefix 10.11.201.0 255.255.255.0
        next
        edit 3
            set prefix 10.14.201.0 255.255.255.0
        next
        edit 4
            set prefix 172.20.120.0 255.255.255.0
        next
    end
    config interface
        edit "port1"
            set receive-version 2
            set send-version 2
        next
        edit "port2"
            set receive-version 2
            set send-version 2
        next
        edit "port3"
            set receive-version 2
            set send-version 2
        next
        edit "port4"
            set receive-version 2
            set send-version 2
        next
    end
end
```

<!-- page 685 -->
**To configure Router3 in the CLI:**

```
config router rip
    config network
        edit 1
            set prefix 10.12.101.0 255.255.255.0
        next
        edit 2
            set prefix 10.11.202.0 255.255.255.0
        next
        edit 3
            set prefix 10.14.202.0 255.255.255.0
        next
        edit 4
            set prefix 172.20.121.0 255.255.255.0
        next
    end
    config interface
        edit "port1"
            set receive-version 2
            set send-version 2
        next
        edit "port2"
            set receive-version 2
            set send-version 2
        next
        edit "port3"
            set receive-version 2
            set send-version 2
        next
        edit "port4"
            set receive-version 2
            set send-version 2
        next
    end
end
```

<!-- page 686 -->
### Router1 and Router4

Router1 and Router4 RIP configurations have different IP addresses, but are otherwise the same.

**To configure Router1 and Router4 in the GUI:**

**1.** Go to *Network > RIP*. **2.** Set the *Version* to *2*. **3.** Under *Networks*, add the IP addresses for each port:

| Router1 | 10.11.101.0/255.255.255.0 |
|---|---|

> 10.11.201.0/255.255.255.0
>
> 10.11.202.0/255.255.255.0

| Router4 | 10.14.101.0/255.255.255.0 |
|---|---|

> 10.14.201.0/255.255.255.0
>
> 10.14.202.0/255.255.255.0

**4.** Add the interfaces: **a.** In the *Interfaces* table, click *Create New*. **b.** Set *Interface* to *port1*. **c.** For port1 only, enable *Passive*. **d.** Leave the remaining settings as their default values. **e.** Click *OK*. **f.** Repeat these steps for *port2* and *port3*, making sure that *Passive* is disabled. **5.** Click *Apply*.

**To configure Router1 in the CLI:**

```
config router rip
    config network
        edit 1
            set prefix 10.11.101.0 255.255.255.0
        next
        edit 2
            set prefix 10.11.201.0 255.255.255.0
        next
        edit 3
            set prefix 10.11.202.0 255.255.255.0
        next
    end
    set passive-interface "port1"
    config interface
        edit "port1"
            set receive-version 2
            set send-version 2
        next
        edit "port2"
            set receive-version 2
            set send-version 2
        next
        edit "port3"
            set receive-version 2
            set send-version 2
        next
    end
end
```

<!-- page 687 -->
**To configure Router4 in the CLI:**

```
config router rip
    config network
        edit 1
            set prefix 10.14.101.0 255.255.255.0
        next
        edit 2
            set prefix 10.14.201.0 255.255.255.0
        next
        edit 3
            set prefix 10.14.202.0 255.255.255.0
        next
    end
    set passive-interface "port1"
    config interface
        edit "port1"
            set receive-version 2
            set send-version 2
        next
        edit "port2"
            set receive-version 2
            set send-version 2
        next
        edit "port3"
            set receive-version 2
            set send-version 2
        next
    end
end
```

<!-- page 688 -->
### Verifying the configuration

The interface's names are shown in the debugs. The same commands should also be run on the other routers.

**To verify the configuration after the ISP router, Router2, and Route3 have been configured:**

This verification can be done after the ISP router, Router2, and Router3 have been configured. Only Router2's debugs are shown.

**1.** Check the RIP interface information:

```
# get router info rip interface
Router2 is up, line protocol is up
  RIP is not enabled on this interface
ssl.Router2 is up, line protocol is up
  RIP is not enabled on this interface
vdr2link1 is up, line protocol is up
  Routing Protocol: RIP
    Receive RIPv2 packets only
    Send RIPv2 packets only
    Passive interface: Disabled
    Split horizon: Enabled with Poisoned Reversed
    IP interface address:
      172.20.120.102/24
vd12link1 is up, line protocol is up
  Routing Protocol: RIP
    Receive RIPv2 packets only
    Send RIPv2 packets only
    Passive interface: Disabled
    Split horizon: Enabled with Poisoned Reversed
    IP interface address:
      10.11.201.102/24
vd42link1 is up, line protocol is up
  Routing Protocol: RIP
    Receive RIPv2 packets only
    Send RIPv2 packets only
    Passive interface: Disabled
    Split horizon: Enabled with Poisoned Reversed
    IP interface address:
      10.14.201.102/24
vd23link0 is up, line protocol is up
  Routing Protocol: RIP
    Receive RIPv2 packets only
    Send RIPv2 packets only
    Passive interface: Disabled
    Split horizon: Enabled with Poisoned Reversed
    IP interface address:
      10.12.101.102/24
```

RIP starts exchanging routes as soon as the networks are added to the Router2 and Router3 configurations because the RIP interfaces are active by default, and start sending and receiving RIP updates when a matching interface on the subnet is found. The interface configuration allows the interface settings to be fine tuned, in this case to specify only RIPv2 support.

<!-- page 689 -->

**2.** Check the RIP database:

```
# get router info rip database
Codes: R - RIP, Rc - RIP connected, Rs - RIP static, K - Kernel,
       C - Connected, S - Static, O - OSPF, I - IS-IS, B - BGP
   Network
                      Next Hop
                                       Metric From
                                                             If
                                                                    Time
R
   0.0.0.0/0
                      172.20.120.5
                                            2 172.20.120.5
                                                             vdr2link1 02:55
Rc 10.11.201.0/24
                                            1
                                                             vd12link1
R
   10.11.202.0/24
                      10.12.101.103
                                            2 10.12.101.103
                                                             vd23link0 02:33
Rc 10.12.101.0/24
                                            1
                                                             vd23link0
Rc 10.14.201.0/24
                                            1
                                                             vd42link1
R
   10.14.202.0/24
                      10.12.101.103
                                            2 10.12.101.103
                                                             vd23link0 02:33
Rc 172.20.120.0/24
                                            1
                                                             vdr2link1
R
   172.20.121.0/24
                      10.12.101.103
                                            2 10.12.101.103
                                                             vd23link0 02:33
```

**3.** Check the routing table:

```
# get router info routing-table all
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP
       O - OSPF, IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2
       i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area
       * - candidate default
Routing table for VRF=0
R*
        0.0.0.0/0 [120/2] via 172.20.120.5, vdr2link1, 13:37:23
C
        10.11.201.0/24 is directly connected, vd12link1
R
        10.11.202.0/24 [120/2] via 10.12.101.103, vd23link0, 14:10:01
C
        10.12.101.0/24 is directly connected, vd23link0
C
        10.14.201.0/24 is directly connected, vd42link1
R
        10.14.202.0/24 [120/2] via 10.12.101.103, vd23link0, 14:10:01
C
        172.20.120.0/24 is directly connected, vdr2link1
R
        172.20.121.0/24 [120/2] via 10.12.101.103, vd23link0, 13:20:36
```

Router2 has learned the default gateway from the ISP router, and has learned of other networks from Router3. **4.** If firewall policies are correctly configured, the outside network can be reached:

```
# execute ping-options source 10.11.201.102
# execute ping 8.8.8.8
PING 8.8.8.8 (8.8.8.8): 56 data bytes
64 bytes from 8.8.8.8: icmp_seq=0 ttl=115 time=4.5 ms
64 bytes from 8.8.8.8: icmp_seq=1 ttl=115 time=4.2 ms
64 bytes from 8.8.8.8: icmp_seq=2 ttl=115 time=4.2 ms
64 bytes from 8.8.8.8: icmp_seq=3 ttl=115 time=4.2 ms
64 bytes from 8.8.8.8: icmp_seq=4 ttl=115 time=4.1 ms
--- 8.8.8.8 ping statistics ---
5 packets transmitted, 5 packets received, 0% packet loss
round-trip min/avg/max = 4.1/4.2/4.5 ms
# execute traceroute 8.8.8.8
traceroute to 8.8.8.8 (8.8.8.8), 32 hops max, 3 probe packets per hop, 84 byte packets
 1
    172.20.120.5
                  0.101 ms
                            0.030 ms
                                      0.014 ms
 2
    172.16.151.1
                  0.169 ms
                            0.144 ms
                                      0.131 ms
 3
    * * *
```

<!-- page 690 -->
**To verify the configuration after Router1 and Router4 have also been configured:**

This verification can be done after Router1 and Router4 have been configured. Only Router1's debugs are shown.

**1.** Check the RIP interface information:

```
# get router info rip interface
Router1 is up, line protocol is up
  RIP is not enabled on this interface
ssl.Router1 is up, line protocol is up
  RIP is not enabled on this interface
vd12link0 is up, line protocol is up
  Routing Protocol: RIP
    Receive RIPv2 packets only
    Send RIPv2 packets only
    Passive interface: Disabled
    Split horizon: Enabled with Poisoned Reversed
    IP interface address:
      10.11.201.101/24
vd13link0 is up, line protocol is up
  Routing Protocol: RIP
    Receive RIPv2 packets only
    Send RIPv2 packets only
    Passive interface: Disabled
    Split horizon: Enabled with Poisoned Reversed
    IP interface address:
      10.11.202.101/24
LoSales is up, line protocol is up
  Routing Protocol: RIP
    Receive RIPv2 packets only
    Send RIPv2 packets only
    Passive interface: Enabled
    Split horizon: Enabled with Poisoned Reversed
    IP interface address:
      10.11.101.101/24
      127.0.0.1/8
```

**2.** Check the RIP database:

```
# get router info rip database
Codes: R - RIP, Rc - RIP connected, Rs - RIP static, K - Kernel,
       C - Connected, S - Static, O - OSPF, I - IS-IS, B - BGP
   Network
                      Next Hop
                                       Metric From
                                                             If
                                                                    Time
R
   0.0.0.0/0
                      10.11.202.103
                                            3 10.11.202.103
                                                             vd13link0 02:35
Rc 10.11.101.0/24
                                            1
                                                             LoSales
Rc 10.11.201.0/24
                                            1
                                                             vd12link0
Rc 10.11.202.0/24
                                            1
                                                             vd13link0
R
   10.12.101.0/24
                      10.11.202.103
                                            2 10.11.202.103
                                                             vd13link0 02:35
R
   10.14.101.0/24
                      10.11.202.103
                                            3 10.11.202.103
                                                             vd13link0 02:35
R
   10.14.201.0/24
                      10.11.201.102
                                            2 10.11.201.102
                                                             vd12link0 02:30
R
   10.14.202.0/24
                      10.11.202.103
                                            2 10.11.202.103
                                                             vd13link0 02:35
R
   172.20.120.0/24
                      10.11.201.102
                                            2 10.11.201.102
                                                             vd12link0 02:30
R
   172.20.121.0/24
                      10.11.202.103
                                            2 10.11.202.103
                                                             vd13link0 02:35
```

<!-- page 691 -->
**3.** Check the routing table:

```
# get router info routing-table all
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP
       O - OSPF, IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2
       i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area
       * - candidate default
Routing table for VRF=0
R*
        0.0.0.0/0 [120/3] via 10.11.202.103, vd13link0, 00:09:42
C
        10.11.101.0/24 is directly connected, LoSales
C
        10.11.201.0/24 is directly connected, vd12link0
C
        10.11.202.0/24 is directly connected, vd13link0
R
        10.12.101.0/24 [120/2] via 10.11.202.103, vd13link0, 00:09:42
R
        10.14.101.0/24 [120/3] via 10.11.202.103, vd13link0, 00:09:42
R
        10.14.201.0/24 [120/2] via 10.11.201.102, vd12link0, 00:09:42
R
        10.14.202.0/24 [120/2] via 10.11.202.103, vd13link0, 00:09:42
R
        172.20.120.0/24 [120/2] via 10.11.201.102, vd12link0, 00:09:42
R
        172.20.121.0/24 [120/2] via 10.11.202.103, vd13link0, 00:09:42
```

**4.** If firewall policies are correctly configured, the accounting network and the internet are reachable from the sales network:

```
# execute ping-options source 10.11.101.101
# execute ping 10.14.101.104
PING 10.14.101.104 (10.14.101.104): 56 data bytes
64 bytes from 10.14.101.104: icmp_seq=0 ttl=254 time=0.1 ms
64 bytes from 10.14.101.104: icmp_seq=1 ttl=254 time=0.0 ms
64 bytes from 10.14.101.104: icmp_seq=2 ttl=254 time=0.0 ms
64 bytes from 10.14.101.104: icmp_seq=3 ttl=254 time=0.0 ms
64 bytes from 10.14.101.104: icmp_seq=4 ttl=254 time=0.0 ms
--- 10.14.101.104 ping statistics ---
5 packets transmitted, 5 packets received, 0% packet loss
round-trip min/avg/max = 0.0/0.0/0.1 ms
# execute traceroute 10.14.101.104
traceroute to 10.14.101.104 (10.14.101.104), 32 hops max, 3 probe packets per hop, 84 byte
packets
 1
    10.11.202.103
                   0.079 ms
                             0.029 ms
                                       0.013 ms
 2
    10.14.101.104
                   0.043 ms
                             0.020 ms
                                       0.010 ms
# execute ping 8.8.8.8
PING 8.8.8.8 (8.8.8.8): 56 data bytes
64 bytes from 8.8.8.8: icmp_seq=0 ttl=114 time=4.3 ms
64 bytes from 8.8.8.8: icmp_seq=1 ttl=114 time=4.1 ms
--- 8.8.8.8 ping statistics ---
2 packets transmitted, 2 packets received, 0% packet loss
round-trip min/avg/max = 4.1/4.2/4.3 ms
# execute traceroute 8.8.8.8
traceroute to 8.8.8.8 (8.8.8.8), 32 hops max, 3 probe packets per hop, 84 byte packets
 1
    10.11.202.103
                   0.094 ms
                             0.036 ms
                                       0.030 ms
 2
    172.20.121.5
                  0.216 ms
                            0.045 ms
                                      0.038 ms
```

<!-- page 692 -->
### Testing the configuration and routing changes

After the network is configured, test it to ensure that when network events occur, such as a downed link, routing updates are triggered and converge as expected.

In the following examples, we disable certain links to simulate network outages, then verify that routing and connectivity is restored after the updates have converged.

**Example 1 - ISP router port3 interface goes down**

In this example, a link outage occurs on port3 of the ISP router. Consequently, all routers must use Router2, and not Router3, to reach the internet. Note the RIP database before and after the link failure, and the time taken for the route updates to propagate and return to a functioning state.

Router4's debugs are shown.

Before:

```
# get router info rip database
Codes: R - RIP, Rc - RIP connected, Rs - RIP static, K - Kernel,
       C - Connected, S - Static, O - OSPF, I - IS-IS, B - BGP
   Network
                      Next Hop
                                       Metric From
                                                             If
                                                                    Time
R
   0.0.0.0/0
                      10.14.202.103
                                            3 10.14.202.103
                                                             vd43link0 02:31
R
   10.11.101.0/24
                      10.14.202.103
                                            3 10.14.202.103
                                                             vd43link0 02:31
R
   10.11.201.0/24
                      10.14.201.102
                                            2 10.14.201.102
                                                             vd42link0 02:47
R
   10.11.202.0/24
                      10.14.202.103
                                            2 10.14.202.103
                                                             vd43link0 02:31
R
   10.12.101.0/24
                      10.14.202.103
                                            2 10.14.202.103
                                                             vd43link0 02:31
Rc 10.14.101.0/24
                                            1
                                                             LoAccounting
Rc 10.14.201.0/24
                                            1
                                                             vd42link0
Rc 10.14.202.0/24
                                            1
                                                             vd43link0
R
   172.20.120.0/24
                      10.14.201.102
                                            2 10.14.201.102
                                                             vd42link0 02:47
R
   172.20.121.0/24
                      10.14.202.103
                                            2 10.14.202.103
                                                             vd43link0 02:31
# get router info routing-table all
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP
       O - OSPF, IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2
       i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area
       * - candidate default
Routing table for VRF=0
R*
        0.0.0.0/0 [120/3] via 10.14.202.103, vd43link0, 02:45:15
R
        10.11.101.0/24 [120/3] via 10.14.202.103, vd43link0, 02:44:49
R
        10.11.201.0/24 [120/2] via 10.14.201.102, vd42link0, 02:45:15
R
        10.11.202.0/24 [120/2] via 10.14.202.103, vd43link0, 02:45:15
R
        10.12.101.0/24 [120/2] via 10.14.202.103, vd43link0, 02:45:15
C
        10.14.101.0/24 is directly connected, LoAccounting
C
        10.14.201.0/24 is directly connected, vd42link0
C
        10.14.202.0/24 is directly connected, vd43link0
R
        172.20.120.0/24 [120/2] via 10.14.201.102, vd42link0, 02:45:15
R
        172.20.121.0/24 [120/2] via 10.14.202.103, vd43link0, 02:45:15
# execute traceroute 8.8.8.8
traceroute to 8.8.8.8 (8.8.8.8), 32 hops max, 3 probe packets per hop, 84 byte packets
 1
    10.14.202.103
                   0.187 ms
                             0.054 ms
                                       0.030 ms
 2
    172.20.121.5
                  0.117 ms
                            0.062 ms
                                      0.040 ms
 3
    * * *
```

<!-- page 693 -->
After:

- You might see different routes, and the routes might change, while convergence is occurring. During convergence, the metric for your default route increases to 16.

```
# get router info rip database
Codes: R - RIP, Rc - RIP connected, Rs - RIP static, K - Kernel,
       C - Connected, S - Static, O - OSPF, I - IS-IS, B - BGP
   Network
                      Next Hop
                                       Metric From
                                                             If
                                                                    Time
R
   0.0.0.0/0
                      10.14.202.103
                                           16 10.14.202.103
                                                             vd43link0 01:50
```

After convergence is complete, the RIP database will look similar to the following:

- 

```
# get router info rip database
Codes: R - RIP, Rc - RIP connected, Rs - RIP static, K - Kernel,
       C - Connected, S - Static, O - OSPF, I - IS-IS, B - BGP
   Network
                      Next Hop
                                       Metric From
                                                             If
                                                                    Time
R
   0.0.0.0/0
                      10.14.201.102
                                            3 10.14.201.102
                                                             vd42link0 02:53
R
   10.11.101.0/24
                      10.14.202.103
                                            3 10.14.202.103
                                                             vd43link0 03:00
R
   10.11.201.0/24
                      10.14.201.102
                                            2 10.14.201.102
                                                             vd42link0 02:53
R
   10.11.202.0/24
                      10.14.202.103
                                            2 10.14.202.103
                                                             vd43link0 03:00
R
   10.12.101.0/24
                      10.14.202.103
                                            2 10.14.202.103
                                                             vd43link0 03:00
Rc 10.14.101.0/24
                                            1
                                                             LoAccounting
Rc 10.14.201.0/24
                                            1
                                                             vd42link0
Rc 10.14.202.0/24
                                            1
                                                             vd43link0
R
   172.20.120.0/24
                      10.14.201.102
                                            2 10.14.201.102
                                                             vd42link0 02:53
```

- The default router should point to Router2, with the same number of hops:

```
# get router info routing-table all
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP
       O - OSPF, IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2
       i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area
       * - candidate default
Routing table for VRF=0
R*
        0.0.0.0/0 [120/3] via 10.14.201.102, vd42link0, 00:05:24
R
        10.11.101.0/24 [120/3] via 10.14.202.103, vd43link0, 02:58:13
R
        10.11.201.0/24 [120/2] via 10.14.201.102, vd42link0, 02:58:39
R
        10.11.202.0/24 [120/2] via 10.14.202.103, vd43link0, 02:58:39
R
        10.12.101.0/24 [120/2] via 10.14.202.103, vd43link0, 02:58:39
C
        10.14.101.0/24 is directly connected, LoAccounting
C
        10.14.201.0/24 is directly connected, vd42link0
C
        10.14.202.0/24 is directly connected, vd43link0
R
        172.20.120.0/24 [120/2] via 10.14.201.102, vd42link0, 02:58:39
# execute traceroute 8.8.8.8
traceroute to 8.8.8.8 (8.8.8.8), 32 hops max, 3 probe packets per hop, 84 byte packets
 1
    10.14.201.102
                   0.167 ms
                             0.063 ms
                                       0.029 ms
 2
    172.20.120.5
                  0.117 ms
                            0.073 ms
                                      0.041 ms
 3
    172.16.151.1
                  0.303 ms
                            0.273 ms
                                      0.253 ms
```

<!-- page 694 -->
**Example 2- Additional link failures on Router2**

In addition to the link failure on the ISP router in example, port1 and port3 on Router2 have also failed. This means that Router4 must go through Router3, Router1, Router2, then the ISP router to reach the internet. Note that, for a period of time, some routes' metrics increase to 16. If no better routes are found for these networks, then they eventually disappear.

After the convergence completes, the RIP database and routing table on Router4 should resemble the following:

```
# get router info rip database
Codes: R - RIP, Rc - RIP connected, Rs - RIP static, K - Kernel,
       C - Connected, S - Static, O - OSPF, I - IS-IS, B - BGP
   Network
                      Next Hop
                                       Metric From
                                                             If
                                                                    Time
R
   0.0.0.0/0
                      10.14.202.103
                                            5 10.14.202.103
                                                             vd43link0 02:54
R
   10.11.101.0/24
                      10.14.202.103
                                            3 10.14.202.103
                                                             vd43link0 02:54
R
   10.11.201.0/24
                      10.14.202.103
                                            3 10.14.202.103
                                                             vd43link0 02:54
R
   10.11.202.0/24
                      10.14.202.103
                                            2 10.14.202.103
                                                             vd43link0 02:54
Rc 10.14.101.0/24
                                            1
                                                             LoAccounting
Rc 10.14.202.0/24
                                            1
                                                             vd43link0
R
   172.20.120.0/24
                      10.14.202.103
                                            4 10.14.202.103
                                                             vd43link0 02:54
# get router info routing-table all
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP
       O - OSPF, IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2
       i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area
       * - candidate default
Routing table for VRF=0
R*
        0.0.0.0/0 [120/5] via 10.14.202.103, vd43link0, 00:03:54
R
        10.11.101.0/24 [120/3] via 10.14.202.103, vd43link0, 03:10:12
R
        10.11.201.0/24 [120/3] via 10.14.202.103, vd43link0, 00:03:54
R
        10.11.202.0/24 [120/2] via 10.14.202.103, vd43link0, 03:10:38
C
        10.14.101.0/24 is directly connected, LoAccounting
C
        10.14.202.0/24 is directly connected, vd43link0
R
        172.20.120.0/24 [120/4] via 10.14.202.103, vd43link0, 00:03:54
```

<!-- page 695 -->
Reaching the internet on the default gateway now requires five hops from Router4:

```
# execute traceroute 8.8.8.8
traceroute to 8.8.8.8 (8.8.8.8), 32 hops max, 3 probe packets per hop, 84 byte packets
 1
    10.14.202.103
                   0.087 ms
                             0.026 ms
                                       0.012 ms
 2
    10.11.202.101
                   0.045 ms
                             0.024 ms
                                       0.025 ms
 3
    10.11.201.102
                   0.048 ms
                             0.024 ms
                                       0.015 ms
 4
    172.20.120.5
                  0.050 ms
                            0.028 ms
                                      0.019 ms
 5
    * * *
```

### Basic RIPng example

In this example, a small network is configured with RIP next generation (RIPng). Two FortiGates are connected to the internal network and the ISP, providing some redundancy to help ensure that the internal network can always reach the internet.

The FortiGates are running in NAT mode with VDOMs disabled, and firewall policies have already been configured to allow traffic to flow across the interfaces.

All of the internal computers and other network devices support IPv6 addressing and are running RIPng (where applicable), so no static routing is required. Internal network devices only need to know the FortiGate's internal interface network addresses.

| **Router** | **Interface (alias)** | **IPv6 address** |
|---|---|---|
| Router1 | port1 (internal) | 2002:A0B:6565:0:0:0:0:0 |

| port2 (ISP) | 2002:AC14:7865:0:0:0:0:0 |
|---|---|

| Router2 | port1 (internal) | 2002:A0B:6566:0:0:0:0:0 |
|---|---|---|

| port2 (ISP) | 2002:AC14:7866:0:0:0:0:0 |
|---|---|

On each FortiGate, the interfaces are configured first, and then RIPng. No redistribution or authentication is configured.

In the RIPng configuration, only the interface names are required. The ISP router and the other FortiGate are configured as neighbors. Declaring the neighbors reduces the discovery traffic when the routers start. There is no specific command to include a subnet in the RIP broadcast, and RIPng can only be configured using the CLI.

<!-- page 696 -->

**To configure Router1:**

**1.** Configure the interfaces:

```
config system interface
    edit port1
        set allowaccess ping https ssh
        set type physical
        set description "Internal RnD network"
        set alias "internal"
        config ipv6
            set ip6-address 2002:a0b:6565::/0
        end
    next
    edit port2
        set allowaccess ping https ssh
        set type physical
        set description "ISP and Internet"
        set alias "ISP"
        config ipv6
            set ip6-address 2002:ac14:7865::/0
        end
    next
end
```

**2.** Configure RIPng:

```
config router ripng
    config neighbor
        edit 1
            set ip6 2002:a0b:6566::
            set interface port1
        next
        edit 2
            set ip6 2002:ac14:7805::
            set interface port2
        next
    end
    config interface
        edit port1
        next
        edit port2
        next
    end
end
```

**To configure Router2:**

**1.** Configure the interfaces:

```
config system interface
    edit port1
        set allowaccess ping https ssh
        set type physical
        set description "Internal RnD network"
        set alias "internal"
        config ipv6
            set ip6-address 2002:a0b:6566::/0
        end
    next
    edit port2
        set allowaccess ping https ssh
        set type physical
        set description "ISP and Internet"
        set alias "ISP"
        config ipv6
            set ip6-address 2002:ac14:7866::/0
        end
    next
end
```

<!-- page 697 -->
**2.** Configure RIPng:

```
config router ripng
    config neighbor
        edit 1
            set ip6 2002:a0b:6565::
            set interface port1
        next
        edit 2
            set ip6 2002:ac14:7805::
            set interface port2
        next
    end
    config interface
        edit port1
        next
        edit port2
        next
    end
end
```

### Testing the configuration

The following commands can be used to check the RIPng information on the FortiGates, and can help track down issues:

**To view the local scope IPv6 addresses used as next-hops by RIPng on the FortiGate:**

```
# diagnose ipv6 address list
```

<!-- page 698 -->
**To view IPv6 addresses that are installed in the routing table:**

```
# diagnose ipv6 route list
```

**To view the IPv6 routing table:**

```
# get router info6 routing-table
```

This information is similar to the `diagnose ipv6 route list` command, but it is presented in an easier to read format.

**To view the brief output on the RIP information for the interface listed:**

```
# get router info6 rip interface external
```

This includes information such as, if the interface is up or down, what routing protocol is being used, and whether passive interface or split horizon is enabled.

## OSPF

Open Shortest Path First (OSPF) is a link state routing protocol that is commonly used in large enterprise networks with L3 switches, routers, and firewalls from multiple vendors. It can quickly detect link failures, and converge network traffic without networking loops. It also has features to control which routes are propagated, allowing for smaller routing tables, and provides better load balancing on external links when compared to other routing protocols.

To configure OSPF in the GUI, go to *Network > OSPF*:

| **Option** | **Description** |
|---|---|
| Router ID | A unique ID to identify your router in the network, typically in the format x.x.x.x. |
| Areas | The areas that the router is part of. For each are area, define the *Area ID*, *Type*, and *Authentication* method. |
| Networks | The networks that OSPF is enabled in, and the area that they belong to. |
| Interfaces | OSPF interfaces for transmitting and receiving packets. Configure interface properties, such as *Network Type*, *Cost*, *Hello interval*, and others. |
| Advanced Options | Settings for *Inject Default Route*, *Passive Interfaces*, and *Redistribute*. Redistribution can be enabled by protocol and the metric for each protocol can be configured. |

This section includes the following topics:

- Basic OSPF example on page 699

- OSPFv3 neighbor authentication on page 710

- OSPF graceful restart upon a topology change on page 712

- OSPF link detection customization on page 716

<!-- page 699 -->

### Basic OSPF example

In this example, three FortiGate devices are configured in an OSPF network.

- Router1 is the Designated Router (DR). It has the highest priority and the lowest IP address, to ensure that it becomes the DR.

- Router2 is the Backup Designated Router (BDR). It has a high priority to ensure that it becomes the BDR.

- Router3 is the Autonomous System Border Router (ASBR). It routes all traffic to the ISP BGP router for internet access. It redistributes routes from BGP and advertises a default route to its neighbors. It can allow different types of routes, learned outside of OSPF, to be used in OSPF. Different metrics can be assigned to these routes to make them more or less preferred than regular OSPF routes. Route maps could be used to further control what prefixes are advertised or received from the ISP.

| **FortiGate** | **Interface** | **IP address** |
|---|---|---|
| **Router1 (DR)** | port1 | 10.11.101.1 |

| port2 | 10.11.102.1 |
|---|---|
| port3 | 192.168.102.1 |

| **Router2 (BDR)** | port1 | 10.11.101.2 |
|---|---|---|

| port2 | 10.11.103.2 |
|---|---|
| port3 | 192.168.103.2 |

| **Router3 (ASBR)** | port1 | 10.11.102.3 |
|---|---|---|

| port2 | 10.11.103.3 |
|---|---|
| port3 | 172.20.120.3 |

- Firewall policies are already configured to allow unfiltered traffic in both directions between all of the connected interfaces.

<!-- page 700 -->

- The interfaces are already configured, and NAT is only used for connections to public networks. The costs for all of the interfaces is left at 0.

- The OSPF network belongs to Area 0, and is not connected to any other OSPF networks. All of the routers are part of the backbone 0.0.0.0 area, so no inter-area communications are needed.

- Router3 redistributes BGP routes into the OSPF AS and peers with the ISP BGP Router over eBGP. For information about configuring BGP, see BGP on page 716.

- The advertised networks - 10.11.101.0, 10.11.102.0, and 10.11.103.0 - are summarized by 10.11.0.0/16. Additional networks are advertised individually by the /24 subnet.

### Router1

**To configure Router1 in the GUI:**

**1.** Go to *Network > OSPF*. **2.** Set *Router ID* to *10.11.101.1*. **3.** In the *Areas* table, click *Create New* and set the following:

| Area ID | 0.0.0.0 |
|---|---|
| Type | Regular |
| Authentication | None |

**4.** Click *OK*. **5.** In the *Networks* table, click *Create New* and set the following:

| Area | 0.0.0.0 |
|---|---|
| IP/Netmask | 10.11.0.0 255.255.0.0 |

**6.** Click *OK*. **7.** In the *Networks* table, click *Create New* again and set the following:

| Area | 0.0.0.0 |
|---|---|
| IP/Netmask | 192.168.102.0 255.255.255.0 |

**8.** Click *OK*. **9.** In the *Interfaces* table, click *Create New* and set the following:

| Name | Router1-Internal-DR |
|---|---|
| Interface | port1 |
| Cost | 0 |
| Priority | 255 |
| Authentication | None |
| Timers | • Hello Interval: 10 • Dead Interval: 40 |

**10.** Click *OK*.

<!-- page 701 -->

**11.** In the *Interfaces* table, click *Create New* again and set the following:

| Name | Router1-External |
|---|---|
| Interface | port2 |
| Cost | 0 |
| Authentication | None |
| Timers | • Hello Interval: 10 • Dead Interval: 40 |

**12.** Click *OK*. **13.** Click *Apply*.

**To configure Router1 in the CLI:**

```
config router ospf
    set router-id 10.11.101.1
    config area
        edit 0.0.0.0
        next
    end
    config ospf-interface
        edit "Router1-Internal-DR"
            set interface "port1"
            set priority 255
            set dead-interval 40
            set hello-interval 10
        next
        edit "Router1-External"
            set interface "port2"
            set dead-interval 40
            set hello-interval 10
        next
    end
    config network
        edit 1
            set prefix 10.11.0.0 255.255.0.0
        next
        edit 2
            set prefix 192.168.102.0 255.255.255.0
        next
    end
end
```

### Router2

**To configure Router2 in the GUI:**

**1.** Go to *Network > OSPF*. **2.** Set *Router ID* to *10.11.101.2*.

<!-- page 702 -->

**3.** In the *Areas* table, click *Create New* and set the following:

| Area ID | 0.0.0.0 |
|---|---|
| Type | Regular |
| Authentication | None |

**4.** Click *OK*. **5.** In the *Networks* table, click *Create New* and set the following:

| Area | 0.0.0.0 |
|---|---|
| IP/Netmask | 10.11.0.0 255.255.0.0 |

**6.** Click *OK*. **7.** In the *Networks* table, click *Create New* again and set the following:

| Area | 0.0.0.0 |
|---|---|
| IP/Netmask | 192.168.103.0 255.255.255.0 |

**8.** Click *OK*. **9.** In the *Interfaces* table, click *Create New* and set the following:

| Name | Router2-Internal |
|---|---|
| Interface | port1 |
| Cost | 0 |
| Priority | 250 |
| Authentication | None |
| Timers | • Hello Interval: 10 • Dead Interval: 40 |

**10.** Click *OK*. **11.** In the *Interfaces* table, click *Create New* again and set the following:

| Name | Router2-External |
|---|---|
| Interface | port2 |
| Cost | 0 |
| Authentication | None |
| Timers | • Hello Interval: 10 • Dead Interval: 40 |

**12.** Click *OK*. **13.** Click *Apply*.

<!-- page 703 -->

**To configure Router2 in the CLI:**

```
config router ospf
    set router-id 10.11.101.2
    config area
        edit 0.0.0.0
        next
    end
    config ospf-interface
        edit "Router2-Internal"
            set interface "port1"
            set priority 250
            set dead-interval 40
            set hello-interval 10
        next
        edit "Router2-External"
            set interface "port2"
            set dead-interval 40
            set hello-interval 10
        next
    end
    config network
        edit 1
            set prefix 10.11.0.0 255.255.0.0
        next
        edit 2
            set prefix 192.168.103.0 255.255.255.0
        next
    end
end
```

### Router3

**To configure Router3 in the GUI:**

**1.** Go to *Network > OSPF*. **2.** Set *Router ID* to *10.11.103.3*. **3.** Under *Default Settings*, set *Inject default route* to *Regular Areas*. A default route must be present on Router3 to advertise it to other routers. **4.** Enable *Redistribute BGP* and use the default settings. **5.** In the *Areas* table, click *Create New* and set the following:

| Area ID | 0.0.0.0 |
|---|---|
| Type | Regular |
| Authentication | None |

**6.** Click *OK*. **7.** In the *Networks* table, click *Create New* and set the following:

<!-- page 704 -->

| Area | 0.0.0.0 |
|---|---|
| IP/Netmask | 10.11.0.0 255.255.0.0 |

**8.** Click *OK*. **9.** In the *Interfaces* table, click *Create New* and set the following:

| Name | Router3-Internal |
|---|---|
| Interface | port1 |
| Cost | 0 |
| Authentication | None |
| Timers | • Hello Interval: 10 • Dead Interval: 40 |

**10.** Click *OK*. **11.** In the *Interfaces* table, click *Create New* again and set the following:

| Name | Router3-Internal2 |
|---|---|
| Interface | port2 |
| Cost | 0 |
| Authentication | None |
| Timers | • Hello Interval: 10 • Dead Interval: 40 |

**12.** Click *OK*. **13.** Click *Apply*.

**To configure Router3 in the CLI:**

```
config router ospf
    set default-information-originate enable
    set router-id 10.11.103.3
    config area
        edit 0.0.0.0
        next
    end
    config ospf-interface
        edit "Router3-Internal"
            set interface "port1"
            set dead-interval 40
            set hello-interval 10
        next
        edit "Router3-Internal2"
            set interface "port2"
            set dead-interval 40
            set hello-interval 10
        next
    end
    config network
        edit 1
            set prefix 10.11.0.0 255.255.0.0
        next
    end
    config redistribute "bgp"
        set status enable
    end
end
```

<!-- page 705 -->
**To configure BGP on Router3 in the CLI:**

```
config router bgp
    set as 64511
    set router-id 1.1.1.1
    config neighbor
        edit "172.20.120.5"
            set remote-as 64512
        next
    end
    config network
        edit 1
            set prefix 172.20.120.0 255.255.255.0
        next
    end
end
```

For more information on configuring BGP, see BGP on page 716.

### Testing the configuration

Both the network connectivity and OSPF routing are tested. When a link goes down, routes should converge as expected.

**Working state**

- Router3:

```
Router3 # get router info ospf neighbor
OSPF process 0, VRF 0:
Neighbor ID
                Pri
                      State
                                      Dead Time
                                                 Address
                                                                 Interface
10.11.101.1
                  1
                      Full/Backup
                                      00:00:34
                                                 10.11.102.1
                                                                 port1
10.11.101.2
                  1
                      Full/Backup
                                      00:00:38
                                                 10.11.103.2
                                                                 port2
Router3 # get router info ospf status
 Routing Process "ospf 0" with ID 10.11.103.3
 Process uptime is 18 hours 52 minutes
 Process bound to VRF default
 Conforms to RFC2328, and RFC1583Compatibility flag is disabled
 Supports only single TOS(TOS0) routes
 Supports opaque LSA
 Do not support Restarting
 This router is an ASBR (injecting external routing information)
 SPF schedule delay 5 secs, Hold time between two SPFs 10 secs
 Refresh timer 10 secs
 Number of incomming current DD exchange neighbors 0/5
 Number of outgoing current DD exchange neighbors 0/5
 Number of external LSA 3. Checksum 0x021B78
 Number of opaque AS LSA 0. Checksum 0x000000
 Number of non-default external LSA 2
 External LSA database is unlimited.
 Number of LSA originated 16
 Number of LSA received 100
 Number of areas attached to this router: 1
    Area 0.0.0.0 (BACKBONE)
        Number of interfaces in this area is 2(2)
        Number of fully adjacent neighbors in this area is 2
        Area has no authentication
        SPF algorithm last executed 00:37:36.690 ago
        SPF algorithm executed 13 times
        Number of LSA 6. Checksum 0x03eafa
Router3 # get router info routing-table all
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP
       O - OSPF, IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2
       i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area
       * - candidate default
Routing table for VRF=0
B*
        0.0.0.0/0 [20/0] via 172.20.120.5, port3, 01:10:12
O
        10.11.101.0/24 [110/2] via 10.11.103.2, port2, 00:39:34
                       [110/2] via 10.11.102.1, port1, 00:39:34
C
        10.11.102.0/24 is directly connected, port1
C
        10.11.103.0/24 is directly connected, port2
C
        172.20.120.0/24 is directly connected, port3
O
        192.168.102.0/24 [110/2] via 10.11.102.1, port1, 02:24:59
O
        192.168.103.0/24 [110/2] via 10.11.103.2, port2, 02:14:32
B
        192.168.160.0/24 [20/0] via 172.20.120.5, port3, 19:08:39
B
        192.168.170.0/24 [20/0] via 172.20.120.5, port3, 01:10:12
```

<!-- page 706 -->
- Router2:

```
Router2 # get router info ospf neighbor
OSPF process 0, VRF 0:
Neighbor ID
                Pri
                      State
                                      Dead Time
                                                 Address
                                                                 Interface
10.11.101.1
                255
                      Full/DR
                                      00:00:35
                                                 10.11.101.1
                                                                 port1
10.11.103.3
                  1
                      Full/DR
                                      00:00:38
                                                 10.11.103.3
                                                                 port3
Router2 # get router info ospf status
 Routing Process "ospf 0" with ID 10.11.101.2
 Process uptime is 2 hours 53 minutes
 Process bound to VRF default
 Conforms to RFC2328, and RFC1583Compatibility flag is disabled
 Supports only single TOS(TOS0) routes
 Supports opaque LSA
 Do not support Restarting
 SPF schedule delay 5 secs, Hold time between two SPFs 10 secs
 Refresh timer 10 secs
 Number of incomming current DD exchange neighbors 0/5
 Number of outgoing current DD exchange neighbors 0/5
 Number of external LSA 3. Checksum 0x021979
 Number of opaque AS LSA 0. Checksum 0x000000
 Number of non-default external LSA 2
 External LSA database is unlimited.
 Number of LSA originated 5
 Number of LSA received 128
 Number of areas attached to this router: 1
    Area 0.0.0.0 (BACKBONE)
        Number of interfaces in this area is 3(3)
        Number of fully adjacent neighbors in this area is 2
        Area has no authentication
        SPF algorithm last executed 00:47:49.990 ago
        SPF algorithm executed 15 times
        Number of LSA 6. Checksum 0x03e8fb
Router2 # get router info routing-table all
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP
       O - OSPF, IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2
       i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area
       * - candidate default
Routing table for VRF=0
O*E2
        0.0.0.0/0 [110/10] via 10.11.103.3, port2, 01:03:58
C
        10.11.101.0/24 is directly connected, port1
O
        10.11.102.0/24 [110/2] via 10.11.103.3, port2, 00:49:01
                       [110/2] via 10.11.101.1, port1, 00:49:01
C
        10.11.103.0/24 is directly connected, port2
O
        192.168.102.0/24 [110/2] via 10.11.101.1, port1, 00:49:01
C
        192.168.103.0/24 is directly connected, port3
O E2
        192.168.160.0/24 [110/10] via 10.11.103.3, port2, 01:39:31
O E2
        192.168.170.0/24 [110/10] via 10.11.103.3, port2, 01:19:39
```

<!-- page 707 -->
The default route advertised by Router3 using `default-information-originate` is considered an OSPF E2 route. Other routes redistributed from BGP are also E2 routes.

- Router1:

```
Router1 # get router info ospf neighbor
OSPF process 0, VRF 0:
Neighbor ID
                Pri
                      State
                                      Dead Time
                                                 Address
                                                                 Interface
10.11.101.2
                250
                      Full/Backup
                                      00:00:36
                                                 10.11.101.2
                                                                 port1
10.11.103.3
                  1
                      Full/DR
                                      00:00:37
                                                 10.11.102.3
                                                                 port2
Router1 # get router info ospf status
 Routing Process "ospf 0" with ID 10.11.101.1
 Process uptime is 3 hours 7 minutes
 Process bound to VRF default
 Conforms to RFC2328, and RFC1583Compatibility flag is disabled
 Supports only single TOS(TOS0) routes
 Supports opaque LSA
 Do not support Restarting
 SPF schedule delay 5 secs, Hold time between two SPFs 10 secs
 Refresh timer 10 secs
 Number of incomming current DD exchange neighbors 0/5
 Number of outgoing current DD exchange neighbors 0/5
 Number of external LSA 3. Checksum 0x02157B
 Number of opaque AS LSA 0. Checksum 0x000000
 Number of non-default external LSA 2
 External LSA database is unlimited.
 Number of LSA originated 2
 Number of LSA received 63
 Number of areas attached to this router: 1
    Area 0.0.0.0 (BACKBONE)
        Number of interfaces in this area is 3(3)
        Number of fully adjacent neighbors in this area is 2
        Area has no authentication
        SPF algorithm last executed 00:54:08.160 ago
        SPF algorithm executed 11 times
        Number of LSA 6. Checksum 0x03e6fc
Router1 # get router info routing-table all
Routing table for VRF=0
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP
       O - OSPF, IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2
       i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area
       * - candidate default
O*E2
        0.0.0.0/0 [110/10] via 10.11.102.3, port2, 01:09:48
C
        10.11.101.0/24 is directly connected, port1
C
        10.11.102.0/24 is directly connected, port2
O
        10.11.103.0/24 [110/2] via 10.11.102.3, port2, 00:54:49
                       [110/2] via 10.11.101.2, port1, 00:54:49
C
        192.168.102.0/24 is directly connected, port3
O
        192.168.103.0/24 [110/2] via 10.11.101.2, port1, 00:54:49
O E2
        192.168.160.0/24 [110/10] via 10.11.102.3, port2, 01:45:21
O E2
        192.168.170.0/24 [110/10] via 10.11.102.3, port2, 01:25:29
```

<!-- page 708 -->
**Link down state**

If port1 is disconnected on Router3:

<!-- page 709 -->

- Router3:

```
Router3 # get router info routing-table all
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP
       O - OSPF, IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2
       i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area
       * - candidate default
Routing table for VRF=0
B*
        0.0.0.0/0 [20/0] via 172.20.120.5, VLAN20, 01:29:25
O
        10.11.101.0/24 [110/2] via 10.11.103.2, port2, 00:00:09
C
        10.11.103.0/24 is directly connected, port2
C
        172.20.120.0/24 is directly connected, port3
O
        192.168.102.0/24 [110/3] via 10.11.103.2, port2, 00:00:09
O
        192.168.103.0/24 [110/2] via 10.11.103.2, port2, 02:33:45
B
        192.168.160.0/24 [20/0] via 172.20.120.5, port3, 19:27:52
B
        192.168.170.0/24 [20/0] via 172.20.120.5, port3, 01:29:25
```

- Router2:

```
Router2 # get router info routing-table all
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP
       O - OSPF, IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2
       i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area
       * - candidate default
Routing table for VRF=0
O*E2
        0.0.0.0/0 [110/10] via 10.11.103.3, port2, 01:16:36
C
        10.11.101.0/24 is directly connected, port1
O
        10.11.102.0/24 [110/2] via 10.11.101.1, port1, 00:02:27
C
        10.11.103.0/24 is directly connected, port2
O
        192.168.102.0/24 [110/2] via 10.11.101.1, port1, 01:01:39
C
        192.168.103.0/24 is directly connected, port3
O E2
        192.168.160.0/24 [110/10] via 10.11.103.3, port2, 01:52:09
O E2
        192.168.170.0/24 [110/10] via 10.11.103.3, port2, 01:32:17
```

- Router1:

```
Router1 # get router info routing-table all
Routing table for VRF=0
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP
       O - OSPF, IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2
       i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area
       * - candidate default
O*E2
        0.0.0.0/0 [110/10] via 10.11.101.2, port1, 00:05:14
C
        10.11.101.0/24 is directly connected, port1
C
        10.11.102.0/24 is directly connected, port2
O
        10.11.103.0/24 [110/2] via 10.11.101.2, port1, 00:05:15
C
        192.168.102.0/24 is directly connected, port3
O
        192.168.103.0/24 [110/2] via 10.11.101.2, port1, 01:03:50
O E2
        192.168.160.0/24 [110/10] via 10.11.101.2, port1, 00:05:14
O E2
        192.168.170.0/24 [110/10] via 10.11.101.2, port1, 00:05:14
```

<!-- page 710 -->
### OSPFv3 neighbor authentication

OSPFv3 neighbor authentication is available for enhanced IPv6 security.

**To configure an OSPF6 interface:**

```
config router ospf6
    config ospf6-interface
        edit <name>
            set authentication {none | ah | esp | area}
            set key-rollover-interval <integer>
            set ipsec-auth-alg {md5 | sha1 | sha256 | sha384 | sha512}
            set ipsec-enc-alg {null | des | 3des | aes128 | aes192 | aes256}
            config ipsec-keys
                edit <spi>
                    set auth-key <string>
                    set enc-key <string>
                next
            end
        next
    end
end
```

**To configure an OSPF6 virtual link:**

```
config router ospf6
    config area
        edit <id>
            config virtual-link
                edit <name>
                    set authentication {none | ah | esp | area}
                    set key-rollover-interval <integer>
                    set ipsec-auth-alg {md5 | sha1 | sha256 | sha384 | sha512}
                    set ipsec-enc-alg {null | des | 3des | aes128 | aes192 | aes256}
                    config ipsec-keys
                        edit <spi>
                            set auth-key <string>
                            set enc-key <string>
                        next
                    end
                next
            end
        next
    end
end
```

<!-- page 711 -->
**To configure an OSPF6 area:**

```
config router ospf6
    config area
        edit <id>
            set authentication {none | ah | esp}
            set key-rollover-interval <integer>
            set ipsec-auth-alg {md5 | sha1 | sha256 | sha384 | sha512}
            set ipsec-enc-alg {null | des | 3des | aes128 | aes192 | aes256}
            config ipsec-keys
                edit <spi>
                    set auth-key <string>
                    set enc-key <string>
                next
            end
        next
    end
end
```

**CLI command descriptions**

| **Command** | **Description** |
|---|---|
| <id> | Area entry IP address. |
| authentication {none \| ah \| esp \| area} | Authentication mode: • `none`: Disable authentication • `ah`: Authentication Header • `esp`: Encapsulating Security Payload • `area`: Use the routing area authentication configuration |
| key-rollover-interval <integer> | Enter an integer value (300 - 216000, default = 300). |
| ipsec-auth-alg {md5 \| sha1 \| sha256 \| sha384 \| sha512} | Authentication algorithm. |
| ipsec-enc-alg {null \| des \| 3des \| aes128 \| aes192 \| aes256} | Encryption algorithm. |
| <spi> | Security Parameters Index. |
| auth-key <string> | Authentication key should be hexadecimal numbers. Key length for each algorithm: • MD5: 16 bytes • SHA1: 20 bytes • SHA256: 32 bytes • SHA384:48 bytes • SHA512:84 bytes If the key is shorter than the required length, it will be padded with zeroes. |
| enc-key <string> | Encryption key should be hexadecimal numbers. Key length for each algorithm: |
| **Command** | **Description** |
|  | • DES: 8 bytes • 3DES: 24 bytes • AES128: 16 bytes • AES192: 24 bytes • AES256: 32 bytes If the key is shorter than the required length, it will be padded with zeroes. |

<!-- page 712 -->

### OSPF graceful restart upon a topology change

In OSPF graceful restart mode, the `restart-on-topology-change` option can be used to keep restarting the router in graceful restart mode when a topology change is detected during a restart.

```
config router ospf
    set restart-on-topology-change {enable | disable}
end
```

OSPFv3 graceful restart mode upon a topology change can be used in OSPF6:

```
config router ospf6
    set restart-on-topology-change {enable | disable}
end
```

### Example

In this example, a restarting router (one of the FG-300Es in the HA cluster) informs its neighbors using grace LSAs before restarting its OSPF process. When the helper router (the FG-601E) receives the grace LSAs, it enters helper mode to help with the graceful restart until the graceful period expires. It will act as though there are no changes on the restarting router (FG-300E). A generic router simulates a topology change during the restart event.

If `restart-on-topology-change` is enabled on the restarting router, it will not exit the graceful restart mode even when a topology change is detected.

If `restart-on-topology-change` is disabled on the restarting router, it will exit graceful restart mode when a topology change is detected.

<!-- page 713 -->

**To configure the restarting router:**

```
config router ospf
    set router-id 31.1.1.1
    set restart-mode graceful-restart
    set restart-period 180
    set restart-on-topology-change enable
    config area
        edit 0.0.0.0
        next
    end
    config network
        edit 1
            set prefix 172.16.200.0 255.255.255.0
        next
        edit 2
            set prefix 31.1.1.1 255.255.255.255
        next
    end
end
```

**To configure the restarting helper router:**

```
config router ospf
    set router-id 3.3.3.3
    set restart-mode graceful-restart
    config area
        edit 0.0.0.0
        next
    end
    config network
        edit 1
            set prefix 172.16.200.0 255.255.255.0
        next
        edit 2
            set prefix 3.3.3.3 255.255.255.255
        next
    end
end
```

**Testing the configuration**

**Topology change with continuing graceful restart enabled:**

When `restart-on-topology-change` is enabled and there is a topology change during the HA OSPF graceful restart, the graceful restart will continue. The routes on the helper router (FG-601E) are still there and no traffic will drop.

```
  # get router info ospf neighbor
  OSPF process 0, VRF 0:
Neighbor ID
                Pri
                      State
                                      Dead Time
                                                 Address
                                                                 Interface
31.1.1.1
                  1
                      Full/DR
                                      00:14:47*
                                                 172.16.200.31
                                                                 port1
  # get router info routing-table ospf
  Routing table for VRF=0
  O
         21.21.21.21/32 [110/300] via 172.16.200.31, port1, 00:09:55
  O
         31.1.1.1/32 [110/200] via 172.16.200.31, port1, 00:55:31
  O
         100.21.1.0/24 [110/200] via 172.16.200.31, port1, 00:12:31
  # get router info ospf neighbor
  OSPF process 0, VRF 0:
  Neighbor ID
                 Pri
                       State
                                       Dead Time
                                                   Address
                                                                   Interface
  31.1.1.1
                   1
                       Full/DR
                                       00:14:47*
                                                   172.16.200.31
                                                                   port1
  # get router info routing-table ospf
  Routing table for VRF=0
  O
         21.21.21.21/32 [110/300] via 172.16.200.31, port1, 00:10:07
  O
         31.1.1.1/32 [110/200] via 172.16.200.31, port1, 00:55:43
  O
         100.21.1.0/24 [110/200] via 172.16.200.31, port1, 00:12:43
  # get router info ospf neighbor
  OSPF process 0, VRF 0:
  Neighbor ID
                 Pri
                       State
                                       Dead Time
                                                   Address
                                                                   Interface
  31.1.1.1
                   1
                       Full/DR
                                       00:14:38*
                                                   172.16.200.31
                                                                   port1
  # get router info routing-table ospf
  Routing table for VRF=0
  O
         21.21.21.21/32 [110/300] via 172.16.200.31, port1, 00:10:17
  O
         31.1.1.1/32 [110/200] via 172.16.200.31, port1, 00:55:53
  O
         100.21.1.0/24 [110/200] via 172.16.200.31, port1, 00:12:53
  # get router info ospf neighbor
  OSPF process 0, VRF 0:
  Neighbor ID
                 Pri
                       State
                                       Dead Time
                                                   Address
                                                                   Interface
  31.1.1.1
                   1
                       Full/DR
                                       00:00:38
                                                   172.16.200.31
                                                                   port1
  # get router info routing-table ospf
  Routing table for VRF=0
  O
         21.21.21.21/32 [110/300] via 172.16.200.31, port1, 00:10:37
  O
         31.1.1.1/32 [110/200] via 172.16.200.31, port1, 00:56:13
  O
         100.21.1.0/24 [110/200] via 172.16.200.31, port1, 00:13:13
```

<!-- page 714 -->
**Topology change with continuing graceful restart disabled:**

When `restart-on-topology-change` is disabled and there is a topology change during the HA OSPF graceful restart, the graceful restart will exit. The routes on the helper router (FG-601E) are lost and traffic will drop.

```
# get router info ospf neighbor
OSPF process 0, VRF 0:
Neighbor ID
                Pri
                      State
                                      Dead Time
                                                 Address
                                                                 Interface
31.1.1.1
                  1
                      Full/DR
                                      00:14:57*
                                                 172.16.200.31
                                                                 port1
# get router info routing-table ospf
Routing table for VRF=0
O
        21.21.21.21/32 [110/300] via 172.16.200.31, port1, 00:11:16
O
        31.1.1.1/32 [110/200] via 172.16.200.31, port1, 00:56:52
O
        100.21.1.0/24 [110/200] via 172.16.200.31, port1, 00:13:52
# get router info ospf neighbor
OSPF process 0, VRF 0:
Neighbor ID
                Pri
                      State
                                      Dead Time
                                                 Address
                                                                 Interface
31.1.1.1
                  1
                      Full/DR
                                      00:14:42*
                                                 172.16.200.31
                                                                 port1
# get router info routing-table ospf
Routing table for VRF=0
O
        21.21.21.21/32 [110/300] via 172.16.200.31, port1, 00:11:31
O
        31.1.1.1/32 [110/200] via 172.16.200.31, port1, 00:57:07
O
        100.21.1.0/24 [110/200] via 172.16.200.31, port1, 00:14:07
# get router info ospf neighbor
OSPF process 0, VRF 0:
Neighbor ID
                Pri
                      State
                                      Dead Time
                                                 Address
                                                                 Interface
31.1.1.1
                  1
                      Full/DR
                                      00:14:40*
                                                 172.16.200.31
                                                                 port1
```

<!-- page 715 -->
No routes are lost:

```
# get router info routing-table ospf
Routing table for VRF=0
O
        31.1.1.1/32 [110/200] via 172.16.200.31, port1, 00:57:09
# get router info ospf neighbor
OSPF process 0, VRF 0:
Neighbor ID
                Pri
                      State
                                      Dead Time
                                                 Address
                                                                 Interface
31.1.1.1
                  1
                      Full/DR
                                      00:14:38*
                                                 172.16.200.31
                                                                 port1
```

No routes are lost:

```
# get router info routing-table ospf
Routing table for VRF=0
O
        31.1.1.1/32 [110/200] via 172.16.200.31, port1, 00:57:11
```

No routes are lost:

```
# get router info routing-table ospf
Routing table for VRF=0
O
        21.21.21.21/32 [110/300] via 172.16.200.31, port1, 00:04:42
O
        31.1.1.1/32 [110/200] via 172.16.200.31, port1, 01:01:59
O
        100.21.1.0/24 [110/200] via 172.16.200.31, port1, 00:04:42
```

<!-- page 716 -->
### OSPF link detection customization

OSPF route detection and interface-down detection can be customized by customizing the Link State Advertisement (LSA) refresh intervals and enabling fast-link failover using the `config router ospf` command:

```
config router ospf
    set lsa-refresh-interval <integer>
    config ospf-interface
        edit <name>
            set interface <string>
            set linkdown-fast-failover {enable | disable}
        next
    end
end
```

| **Command** | **Description** |
|---|---|
| `lsa-refresh-interval` `<integer>` | How often LSA refreshes for OSPF, in seconds (0 to 5, default = 5). |
| `linkdown-fast-failover` `{enable \| disable}` | Enable/disable fast link failover. • `enable`: OSPF updates the link status from `up` to `down` and advertises the LSA update as soon as the underlying physical interface goes down. • `disable`: Disable the use of OSPF and use the kernal detection and notification instead. Used when the `ospf-interface` interface attribute is configured, and the type of the underlying interface is VLAN. |

## BGP

Border Gateway Protocol (BGP) is a standardized routing protocol that is used to route traffic across the internet. It exchanges routing information between Autonomous Systems (AS) on the internet and makes routing decisions based on path, network policies, and rule sets. BGP contains two distinct subsets: internal BGP (iBGP) and external BGP (eBGP). iBGP is intended for use within your own networks. eBGP is used to connect different networks together and is the main routing protocol for the internet backbone.

To configure BGP in the GUI, go to *Network > BGP*:

| **Option** | **Description** |
|---|---|
| Local AS | The AS number for the local router. |
| Router ID | A unique ID to identify your router in the network, typically in the format x.x.x.x. |
| Neighbors | The neighbors that the FortiGate will be peering with. Configure the remote router's AS number, any other properties used for peering with the neighbor, and IPv4 and IPv6 filtering. |
| **Option** | **Description** |
| Neighbor Groups | The neighbor groups that share the same outbound policy configurations. |
| Neighbor Ranges | The source address range of BGP neighbors that will be automatically assigned to a neighbor group. |
| Networks | The IPv4 networks to be advertised to other BGP routers. Choose from: • *IP/Netmask*: Specify the IPv4 address and netmask. • *Firewall Address*: Select an existing firewall address or group with `allow-routing` enabled. See Using firewall addresses and groups for BGP network prefixes on page 756. |
| IPv6 Networks | The IPv6 networks to be advertised to other BGP routers. |
| IPv4 & IPv6 Redistribute | Enable redistribution by protocol. Specify either *All* routes, or *Filter* by route map. |
| Dampening | Enable route flap dampening to reduce the propagation of flapping routes. |
| Graceful Restart | Enable BGP graceful restart, which causes the adjacent routers to keep routes active while the BGP peering is restarted on the FortiGate. This is useful in HA instances when failover occurs. |
| Advanced Options | Various advanced settings, such as *Local Preference*, *Distance internal*, *Keepalive*, *Holdtime*, and others |
| Best Path Selection | Configure path selection attributes on this router. |

<!-- page 717 -->

This section includes the following topics:

- Basic BGP example on page 718

- BGP neighbor password on page 727

- BGP neighbor naming support on page 728

- Assigning multiple remote Autonomous Systems to a single BGP neighbor group on page 731

- BGP multi-exit discriminator on page 733

- BGP large communities on page 737

- Defining a preferred source IP for local-out egress interfaces on BGP routes on page 742

- Route filtering with a distribution list on page 745

- BGP route filter hierarchy on page 750

- Using firewall addresses and groups for BGP network prefixes on page 756

- BGP conditional advertisement on page 757

- Next hop self-support for VPNv4 and VPNv6 route reflectors on page 773

- Next hop tag-match mode on page 773

- Next hop recursive resolution using other BGP routes on page 780

- Next hop recursive resolution using ECMP routes on page 781

- Next hop recursive resolution using IPv6 prefix with on-link flag from route aggregation on page 782

- Graceful BGP shutdown on page 785

- BGP error handling per RFC 7606 on page 793

- BGP RPKI route origin validation on page 794

- TCP Authentication Option advanced security measures on page 804

<!-- page 718 -->

- Dynamic BGP learning of ISDB reputation IPs on page 806

- Troubleshooting BGP on page 808

### Basic BGP example

In this example, BGP is configured on two FortiGate devices. The FortiGates are geographically separated, and form iBGP peering over a VPN connection. FGT_A also forms eBGP peering with ISP2.

FGT_A learns routes from ISP2 and redistributes them to FGT_B while preventing any iBGP routes from being advertised.

The internal networks behind the FortiGates can communicate with each other, and the internal networks behind FGT_B can traverse FGT_A to reach networks that are advertised by ISP2.

- FGT_A and FGT_B have static routes to each other through ISP1. ISP1 does not participate in BGP.

- The IPsec VPN tunnel between FGT_A and FGT_B is configured with wildcard 0.0.0.0/0 networks for phase2 local and remote selectors. The VPN interfaces have IP addresses already configured and are used for peering between FGT_A and FGT_B.

- FGT_A is configure to peer with ISP2 on 10.10.102.86.

- The firewall policies between FGT_A and FGT_B are not NATed. The firewall policies egressing on wan2 are NATed.

### Configuring iBGP peering

**To configure FGT_A to establish iBGP peering with FGT_B in the GUI:**

**1.** Go to *Network > BGP*. **2.** Set *Local AS* to *64511* **3.** Set *Router ID* to *1.1.1.1*. **4.** In the *Neighbors* table, click *Create New* and set the following:

| IP | 10.100.201.88 |
|---|---|
| Remote AS | 64511 |

**5.** Click *OK*. **6.** Under *Networks*, set *IP/Netmask* to *192.168.86.0/24*.

<!-- page 719 -->

**7.** Click *Apply*. **8.** In the CLI, set the interface used as the source IP address of the TCP connection (where the BGP session, TCP/179, is connecting from) for the neighbor (`update-source`) to `toFGTB`.

**To configure FGT_A to establish iBGP peering with FGT_B in the CLI:**

```
config router bgp
    set as 64511
    set router-id 1.1.1.1
    config neighbor
        edit "10.100.201.88"
            set remote-as 64511
            set update-source "toFGTB"
        next
    end
    config network
        edit 1
            set prefix 192.168.86.0 255.255.255.0
        next
    end
end
```

**To configure FGT_B to establish iBGP peering with FGT_A in the GUI:**

**1.** Go to *Network > BGP*. **2.** Set *Local AS* to *64511* **3.** Set *Router ID* to *2.2.2.2*. **4.** In the *Neighbors* table, click *Create New* and set the following:

| IP | 10.100.201.86 |
|---|---|
| Remote AS | 64511 |

**5.** Click *OK*. **6.** Under *Networks*, set *IP/Netmask* to *192.168.88.0/24*. **7.** Click *Apply*. **8.** In the CLI, set the interface used as the source IP address of the TCP connection (where the BGP session, TCP/179, is connecting from) for the neighbor (`update-source`) to `toFGTA`.

**To configure FGT_B to establish iBGP peering with FGT_A in the CLI:**

```
config router bgp
    set as 64511
    set router-id 2.2.2.2
    config neighbor
        edit "10.100.201.86"
            set remote-as 64511
            set update-source "toFGTA"
        next
    end
    config network
        edit 1
            set prefix 192.168.88.0 255.255.255.0
        next
    end
end
```

<!-- page 720 -->
**To check the FGT_A and FGT_B peering:**

**1.** Check the BGP neighbors:

```
# get router info bgp neighbors
```

**2.** Check the networks learned from neighbors:

```
# get router info bgp network
```

**3.** Check that the routes are added to the routing table:

```
# get router info routing-table all
```

To see the neighborship status, network, and routing table command outputs for the completed example, see Troubleshooting and debugging on page 722.

### Configuring eBGP peering

By establishing eBGP peering with ISP2, learned routes will have a distance of 20 and will automatically be propagated to iBGP peers. iBGP peers do not change the next hop when they advertise a route. To make FGT_B receive a route with FGT_A as the next hop, and not ISP 2's network, *Next hop self* (`next-hop-self`) is enabled for routes advertised to FGT_B.

Additionally, to peer with another router that is multiple hops away, enable `ebg-enforce-multihop` in the neighbor configuration.

In this example, the iBGP routes are automatically advertised to the eBGP neighbor, so a route map is created to deny iBGP routes from being advertised to ISP 2. Prefixes from ISP 2 are advertised to FGT_A and FGT_B, but no prefixes are advertised from FGT_A to ISP 2.

**To configure FGT_A to establish eBGP peering with ISP 2 in the GUI:**

**1.** Configure a route map to prevent advertisement of iBGP routes to ISP 2: **a.** Go to *Network > Routing Objects* and click *Create New > Route Map*. **b.** Set *Name* to *exclude1*. **c.** In the *Rules* table, click *Create New*. **d.** Set *Action* to *Deny*. **e.** Under *Other Rule Variables*, enable *Match origin* and set it to *IGP*. **f.** Click *OK*. **g.** Click *OK*. **2.** Update the BGP configuration:

<!-- page 721 -->

**a.** Go to *Network > BGP*. **b.** In the *Neighbors* table, click *Create New* and set the following:

| IP | 10.10.102.87 |
|---|---|
| Remote AS | 64512 |
| Route map out | exclude1 |

**c.** Click *OK*. **d.** In the *Neighbors* table, edit the previously created entry, *10.100.201.88*. **e.** Under *IPv4 Filtering*, select *Next hop self*. **f.** Click *OK*. **g.** Click *Apply*.

**To configure FGT_A to establish eBGP peering with ISP 2 in the CLI:**

**1.** Configure a route map to prevent advertisement of iBGP routes to ISP 2:

```
config router route-map
    edit "exclude1"
        config rule
            edit 1
                set action deny
                set match-origin igp
            next
        end
    next
end
```

**2.** Update the BGP configuration:

```
config router bgp
    config neighbor
        edit "10.10.102.87"
            set remote-as 64512
            set route-map-out "exclude1"
        next
        edit "10.100.201.88"
            set next-hop-self enable
        next
    end
end
```

To see the neighborship status, network, and routing table command outputs for the completed example, see Troubleshooting and debugging on page 722.

### Firewall policies

On FGT_A configure the following policies:

- Allow the internal subnet to the VPN interface. Do not enable NAT. Enable security profiles as required.

- Allow the VPN interface to the internal subnet. Do not enable NAT. Enable security profiles as required.

<!-- page 722 -->

- Allow the internal subnet to wan2. Enable NAT and security profiles as required.

- Allow VPN traffic from toFGTA to wan2. Enable NAT and security profiles as required.

On FGT_B configure the following policies:

- Allow the internal subnet to the VPN interface. Do not enable NAT. Enable security profiles as required.

- Allow the VPN interface to the internal subnet. Do not enable NAT. Enable security profiles as required.

**To verify that pinging from FGT_B to FGT_A is successful:**

```
FGT_B # execute ping-options source 192.168.88.88
FGT_B # execute ping 192.168.86.86
PING 192.168.86.86 (192.168.86.86): 56 data bytes
64 bytes from 192.168.86.86: icmp_seq=0 ttl=255 time=0.5 ms
...
--- 192.168.86.86 ping statistics ---
5 packets transmitted, 5 packets received, 0% packet loss
round-trip min/avg/max = 0.3/0.3/0.5 ms
```

**To verify that pinging from FGT_B to a subnet in ISP 2 is successful:**

```
FGT_B # execute ping-options source 192.168.88.88
FGT_B # execute ping 172.16.201.87
PING 172.16.201.87 (172.16.201.87): 56 data bytes
64 bytes from 172.16.201.87: icmp_seq=0 ttl=254 time=0.6 ms
...
--- 172.16.201.87 ping statistics ---
5 packets transmitted, 5 packets received, 0% packet loss
round-trip min/avg/max = 0.4/0.4/0.6 ms
FGT_B # execute traceroute-options source 192.168.88.88
FGT_B # execute traceroute 172.16.201.87
traceroute to 172.16.201.87 (172.16.201.87), 32 hops max, 3 probe packets per hop, 84 byte packets
 1
    10.100.201.86
                   0.315 ms
                             0.143 ms
                                       0.110 ms
 2
    172.16.201.87
                   0.258 ms
                             0.144 ms
                                       0.222 ms
```

### Troubleshooting and debugging

When troubleshooting issues, logically step through the debugs. For example, if peering cannot be established between FGT_A and FGT_B:

**1.** Verify the basic connectivity between the FGT_A wan1 interface and the FGT_B port1 interface. **2.** Verify that the VPN between FGT_A and FGT_B is established. **3.** Verify the connectivity between the VPN interfaces. **4.** Check the neighborship status on each peer. Use the BGP state to help determine the possible issue, for example:

| Idle state | The local FortiGate has not started the BGP process with the neighbor. This could be because the eBGP peer is multiple hops away, but multihop is not enabled. |
|---|---|

<!-- page 723 -->

| Connect | The local FortiGate has started the BGP process, but has not initiated a TCP connection, possibly due to improper routing. |
|---|---|
| Active | The local FortiGate has initiated a TCP connection, but there is no response. This might indicate issues with the delivery or the response from the remote peer. |

**5.** If there are issues establishing the TCP connection, use the command `diagnose sniffer packet any` `'tcp and port 179'` to identify the problem at the packet level.

The following outputs show instances where all of the configurations are completed, peering has formed, and routes have been exchanged. The debug output during each configuration step might differ from these outputs. These debug outputs can be used to help identify what might be missing or misconfigured on your device.

**To verify the status of the neighbors:**

```
FGT_A # get router info bgp neighbors
VRF 0 neighbor table:
BGP neighbor is 10.10.102.87, remote AS 64512, local AS 64511, external link
  BGP version 4, remote router ID 192.168.2.87
  BGP state = Established, up for 01:54:37
  Last read 00:00:29, hold time is 180, keepalive interval is 60 seconds
  Configured hold time is 180, keepalive interval is 60 seconds
  Neighbor capabilities:
    Route refresh: advertised and received (old and new)
    Address family IPv4 Unicast: advertised and received
    Address family IPv6 Unicast: advertised and received
  Received 513 messages, 1 notifications, 0 in queue
  Sent 517 messages, 2 notifications, 0 in queue
  Route refresh request: received 0, sent 0
  Minimum time between advertisement runs is 30 seconds
 For address family: IPv4 Unicast
  BGP table version 5, neighbor version 0
  Index 3, Offset 0, Mask 0x8
  Community attribute sent to this neighbor (both)
  Outbound path policy configured
  Route map for outgoing advertisements is *exclude1root
  4 accepted prefixes, 4 prefixes in rib
  0 announced prefixes
 For address family: IPv6 Unicast
  BGP table version 1, neighbor version 0
  Index 3, Offset 0, Mask 0x8
  Community attribute sent to this neighbor (both)
  0 accepted prefixes, 0 prefixes in rib
  0 announced prefixes
 Connections established 4; dropped 3
Local host: 10.10.102.86, Local port: 20364
Foreign host: 10.10.102.87, Foreign port: 179
Nexthop: 10.10.102.86
Nexthop interface: wan2
Nexthop global: ::
Nexthop local: ::
BGP connection: non shared network
Last Reset: 01:54:42, due to BGP Notification sent
Notification Error Message: (CeaseUnspecified Error Subcode)
BGP neighbor is 10.100.201.88, remote AS 64511, local AS 64511, internal link
  BGP version 4, remote router ID 2.2.2.2
  BGP state = Established, up for 01:54:07
  Last read 00:00:11, hold time is 180, keepalive interval is 60 seconds
  Configured hold time is 180, keepalive interval is 60 seconds
  Neighbor capabilities:
    Route refresh: advertised and received (old and new)
    Address family IPv4 Unicast: advertised and received
    Address family IPv6 Unicast: advertised and received
  Received 527 messages, 3 notifications, 0 in queue
  Sent 543 messages, 8 notifications, 0 in queue
  Route refresh request: received 0, sent 0
  Minimum time between advertisement runs is 30 seconds
  Update source is toFGTB
 For address family: IPv4 Unicast
  BGP table version 5, neighbor version 4
  Index 1, Offset 0, Mask 0x2
  NEXT_HOP is always this router
  Community attribute sent to this neighbor (both)
  1 accepted prefixes, 1 prefixes in rib
  5 announced prefixes
 For address family: IPv6 Unicast
  BGP table version 1, neighbor version 1
  Index 1, Offset 0, Mask 0x2
  Community attribute sent to this neighbor (both)
  0 accepted prefixes, 0 prefixes in rib
  0 announced prefixes
 Connections established 7; dropped 6
Local host: 10.100.201.86, Local port: 179
Foreign host: 10.100.201.88, Foreign port: 6245
Nexthop: 10.100.201.86
Nexthop interface: toFGTB
Nexthop global: ::
Nexthop local: ::
BGP connection: non shared network
Last Reset: 01:54:12, due to BGP Notification received
Notification Error Message: (CeaseUnspecified Error Subcode)
FGT_B # get router info bgp neighbors
VRF 0 neighbor table:
BGP neighbor is 10.100.201.86, remote AS 64511, local AS 64511, internal link
  BGP version 4, remote router ID 1.1.1.1
  BGP state = Established, up for 01:56:04
  Last read 00:00:48, hold time is 180, keepalive interval is 60 seconds
  Configured hold time is 180, keepalive interval is 60 seconds
  Neighbor capabilities:
    Route refresh: advertised and received (old and new)
    Address family IPv4 Unicast: advertised and received
    Address family IPv6 Unicast: advertised and received
  Received 532 messages, 3 notifications, 0 in queue
  Sent 526 messages, 3 notifications, 0 in queue
  Route refresh request: received 0, sent 0
  Minimum time between advertisement runs is 30 seconds
  Update source is toFGTA
 For address family: IPv4 Unicast
  BGP table version 4, neighbor version 3
  Index 1, Offset 0, Mask 0x2
  Community attribute sent to this neighbor (both)
  5 accepted prefixes, 5 prefixes in rib
  1 announced prefixes
 For address family: IPv6 Unicast
  BGP table version 1, neighbor version 1
  Index 1, Offset 0, Mask 0x2
  Community attribute sent to this neighbor (both)
  0 accepted prefixes, 0 prefixes in rib
  0 announced prefixes
 Connections established 7; dropped 6
Local host: 10.100.201.88, Local port: 6245
Foreign host: 10.100.201.86, Foreign port: 179
Nexthop: 10.100.201.88
Nexthop interface: toFGTA
Nexthop global: ::
Nexthop local: ::
BGP connection: non shared network
Last Reset: 01:56:09, due to BGP Notification sent
Notification Error Message: (CeaseUnspecified Error Subcode)
```

<!-- page 725 -->
`# get router info bgp neighbors <neighbor's IP>` can also be used to verify the status of a specific neighbor.

**To verify the networks learned from neighbors or a specific network:**

```
FGT_A # get router info bgp network
VRF 0 BGP table version is 5, local router ID is 1.1.1.1
Status codes: s suppressed, d damped, h history, * valid, > best, i - internal,
              S Stale
Origin codes: i - IGP, e - EGP, ? - incomplete
   Network
                    Next Hop
                                        Metric LocPrf Weight RouteTag Path
*> 172.16.201.0/24
                    10.10.102.87
                                             0
                                                          0
                                                                   0 64512 i <-/1>
*> 172.16.202.0/24
                    10.10.102.87
                                             0
                                                          0
                                                                   0 64512 i <-/1>
*> 172.16.203.0/24
                    10.10.102.87
                                             0
                                                          0
                                                                   0 64512 i <-/1>
*> 172.16.204.0/24
                    10.10.102.87
                                             0
                                                          0
                                                                   0 64512 i <-/1>
*> 192.168.86.0
                    0.0.0.0
                                                 100
                                                      32768
                                                                   0 i <-/1>
*>i192.168.88.0
                    10.100.201.88
                                             0
                                                 100
                                                          0
                                                                   0 i <-/1>
Total number of prefixes 6
FGT_A # get router info bgp network 172.16.201.0
VRF 0 BGP routing table entry for 172.16.201.0/24
Paths: (1 available, best #1, table Default-IP-Routing-Table)
  Advertised to non peer-group peers:
   10.100.201.88
  Original VRF 0
  64512
    10.10.102.87 from 10.10.102.87 (192.168.2.87)
      Origin IGP metric 0, localpref 100, valid, external, best
      Last update: Tue Dec 15 22:52:08 2020
FGT_A # get router info bgp network 192.168.88.0
VRF 0 BGP routing table entry for 192.168.88.0/24
Paths: (1 available, best #1, table Default-IP-Routing-Table)
  Not advertised to any peer
  Original VRF 0
  Local
    10.100.201.88 from 10.100.201.88 (2.2.2.2)
      Origin IGP metric 0, localpref 100, valid, internal, best
      Last update: Tue Dec 15 22:52:39 2020
FGT_B # get router info bgp network
VRF 0 BGP table version is 4, local router ID is 2.2.2.2
Status codes: s suppressed, d damped, h history, * valid, > best, i - internal,
              S Stale
Origin codes: i - IGP, e - EGP, ? - incomplete
   Network
                    Next Hop
                                        Metric LocPrf Weight RouteTag Path
*>i172.16.201.0/24
                    10.100.201.86
                                             0
                                                 100
                                                          0
                                                                   0 64512 i <-/1>
*>i172.16.202.0/24
                    10.100.201.86
                                             0
                                                 100
                                                          0
                                                                   0 64512 i <-/1>
*>i172.16.203.0/24
                    10.100.201.86
                                             0
                                                 100
                                                          0
                                                                   0 64512 i <-/1>
*>i172.16.204.0/24
                    10.100.201.86
                                             0
                                                 100
                                                          0
                                                                   0 64512 i <-/1>
*>i192.168.86.0
                    10.100.201.86
                                             0
                                                 100
                                                          0
                                                                   0 i <-/1>
*> 192.168.88.0
                    0.0.0.0
                                                 100
                                                      32768
                                                                   0 i <-/1>
Total number of prefixes 6
```

<!-- page 726 -->
**To verify the routing tables on FGT_A and FGT_B:**

```
FGT_A # get router info routing-table all
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP
       O - OSPF, IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2
       i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area
       * - candidate default
Routing table for VRF=0
S*
        0.0.0.0/0 [10/0] via 172.16.151.1, port1, [5/0]
                  [10/0] via 192.168.2.1, port2, [10/0]
C
        10.10.101.0/24 is directly connected, wan1
C
        10.10.102.0/24 is directly connected, wan2
S
        10.10.103.0/24 [10/0] via 10.10.101.84, wan1
C
        10.100.201.0/24 is directly connected, toFGTB
C
        10.100.201.86/32 is directly connected, toFGTB
C
        172.16.151.0/24 is directly connected, port1
B
        172.16.201.0/24 [20/0] via 10.10.102.87, wan2, 02:09:50
B
        172.16.202.0/24 [20/0] via 10.10.102.87, wan2, 02:09:50
B
        172.16.203.0/24 [20/0] via 10.10.102.87, wan2, 02:09:50
B
        172.16.204.0/24 [20/0] via 10.10.102.87, wan2, 02:09:50
C
        192.168.2.0/24 is directly connected, port2
C
        192.168.86.0/24 is directly connected, vlan86
B
        192.168.88.0/24 [200/0] via 10.100.201.88, toFGTB, 02:09:19
FGT_B # get router info routing-table all
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP
       O - OSPF, IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2
       i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area
       * - candidate default
Routing table for VRF=0
S*
        0.0.0.0/0 [10/0] via 10.10.103.84, port1
C
        10.10.103.0/24 is directly connected, port1
C
        10.100.201.0/24 is directly connected, toFGTA
C
        10.100.201.88/32 is directly connected, toFGTA
B
        172.16.201.0/24 [200/0] via 10.100.201.86, toFGTA, 02:11:36
B
        172.16.202.0/24 [200/0] via 10.100.201.86, toFGTA, 02:11:36
B
        172.16.203.0/24 [200/0] via 10.100.201.86, toFGTA, 02:11:36
B
        172.16.204.0/24 [200/0] via 10.100.201.86, toFGTA, 02:11:36
B
        192.168.86.0/24 [200/0] via 10.100.201.86, toFGTA, 02:11:36
C
        192.168.88.0/24 is directly connected, vlan88
```

<!-- page 727 -->
### BGP neighbor password

A BGP neighbor password is used for the neighbor range. Once a BGP group is configured, it uses a password to establish the neighborhood.

```
config router bgp
    config neighbor-group
        edit <name>
            set password <password>
        next
    end
end
```

**To configure the BGP group:**

**1.** Configure the R3 FortiGate settings:

```
config router bgp
    config neighbor-group
        edit "FGT"
            set soft-reconfiguration enable
            set remote-as 65050
            set local-as 65518
            set local-as-no-prepend enable
            set local-as-replace-as enable
            set route-map-in "del-comm"
            set keep-alive-timer 30
            set holdtime-timer 90
            set update-source "npu0_vlink0"
            set weight 1000
            set password ENC ********
        next
    end
    config neighbor-range
        edit 1
            set prefix 172.16.201.0 255.255.255.0
            set max-neighbor-num 10
            set neighbor-group "FGT"
        next
    end
end
```

<!-- page 728 -->
**2.** Configure the R4 router settings:

```
config router bgp
    config neighbor
        edit "172.16.201.1"
            set soft-reconfiguration enable
            set remote-as 65518
            set password ********
        next
    end
end
```

### BGP neighbor naming support

BGP neighbors can now be assigned a name that appears alongside their IP address in the GUI and logs. This improves readability and simplifies peer identification in large or multi-tenant environments.

The `config neighbor` command includes a new option:

```
config neighbor
    edit <neighbor ID>
        set name <string>
        ...
    next
end
```

| **Option** | **Description** |
|---|---|
| `name <string>` | Name of BGP neighbor. |

The GUI includes a new *Name* field.

<!-- page 729 -->

**To create a BGP neighbor with a name in the GUI:**

**1.** Go to *Network > BGP*. **2.** Under *Neighbors*, click *Create New*. The new *Name* field is available.

**3.** Enter a name for the BGP neighbor, set the remaining options as desired, and click *OK*. The name of the BGP neighbor (*hub1* and *hub1v6*) and its IP address is displayed in the GUI.

<!-- page 730 -->

**To create a BGP neighbor in the CLI:**

```
config neighbor
    edit "10.200.1.1"
        set name "hub1"
        ...
    next
    edit "2001::10:200:1:1"
        set name "hub1v6"
        ...
    next
end
```

BGP neighbor names are included in some commands, such as:

```
# diagnose ip router command show-vrf vd2 show run | grep "router bgp" -A50
... ...
 bgp ignore-unknown-optional-capability
 neighbor 10.200.1.1 name "hub1"
 neighbor 10.200.1.1 remote-as 65100
 neighbor 10.200.1.1 update-source vd2-lo1
 neighbor 10.200.1.1 advertisement-interval 1
 neighbor 10.200.1.1 timers connect 10
 neighbor 10.200.1.1 capability dynamic
 neighbor 10.200.1.1 soft-reconfiguration inbound
 no neighbor 10.200.1.1 additional-path
 neighbor 10.200.1.1 capability graceful-restart
 neighbor 10.200.1.1 route-map tagvd2 in
 neighbor 2001::10:200:1:1 name "hub1v6"
 neighbor 2001::10:200:1:1 remote-as 65100
 neighbor 2001::10:200:1:1 update-source vd2-lo1
 neighbor 2001::10:200:1:1 advertisement-interval 1
 neighbor 2001::10:200:1:1 timers connect 10
 neighbor 2001::10:200:1:1 capability dynamic
 no neighbor 2001::10:200:1:1 activate
 no neighbor 2001::10:200:1:1 additional-path
```

<!-- page 731 -->
Log files also include the names of BGP neighbors, for example:

```
date=2025-08-14 time=11:20:27 eventtime=1755195627191151900 tz="-0700" logid="0103020300"
type="event" subtype="router" level="warning" vd="vd2" logdesc="BGP neighbor status changed"
msg="BGP: %BGP-5-ADJCHANGE: VRF 0 neighbor 10.200.1.1(\"hub1\") Down BGP Notification FSM-ERR"
date=2025-08-14 time=11:20:27 eventtime=1755195626192462532 tz="-0700" logid="0103020300"
type="event" subtype="router" level="warning" vd="vd2" logdesc="BGP neighbor status changed"
msg="BGP: %BGP-5-ADJCHANGE: VRF 0 neighbor 10.200.1.1(\"hub1\") Up "
date=2025-08-14 time=11:20:22 eventtime=1755195621411138773 tz="-0700" logid="0103020300"
type="event" subtype="router" level="warning" vd="vd2" logdesc="BGP neighbor status changed"
msg="BGP: %BGP-5-ADJCHANGE: VRF 0 neighbor 10.200.1.1(\"hub1\") Down BGP Notification FSM-ERR"
date=2025-08-14 time=11:20:22 eventtime=1755195621411132437 tz="-0700" logid="0103020304"
type="event" subtype="router" level="warning" vd="vd2" logdesc="Routing log warning" msg="BGP:
%BGP-3-NOTIFICATION: received from 10.200.1.1 6/2 (Cease/Administratively Shutdown.) 0 data-bytes
[]"
```

### Assigning multiple remote Autonomous Systems to a single BGP neighbor group

FortiOS allows the assignment of multiple remote Autonomous Systems (AS) to a single BGP neighbor group using the `remote-as-filter` command. This is achieved through the utilization of AS path lists. This enhancement offers increased flexibility and efficiency in managing BGP configurations, especially in intricate network environments.

```
config router bgp
    set as <local AS>
    config neighbor-group
        edit <name>
            set remote-as-filter <BGP filter for remote AS>
        next
    end
end
```

The `remote-as` and `remote-as-filter` commands are mutually exclusive in the BGP neighbor group. Unset the pre-existing value to use the other command. For example, to change from using `remote-as` to `remote-as-filter`, implement `unset remote-as`.

<!-- page 732 -->

### Example

The following example demonstrates assigning the remote AS of two spokes (AS65505 and AS65006) to a single BGP neighbor group of a hub (AS65505).

**To assign multiple remote AS to a single BGP neighbor group in the local hub:**

**1.** Configure the AS path list:

```
config router aspath-list
    edit "aslist1"
        config rule
            edit 1
                set action permit
                set regexp "^6550[1-6]$"
            next
        end
    next
end
```

**2.** Configure the BGP neighbor group of the hub to point to the AS path list:

```
config router bgp
    set as 65505
    config neighbor-group
        edit "gr1"
            set remote-as-filter "aslist1"
        next
    end
end
```

**3.** Configure the BGP neighbor range:

```
config router bgp
    config neighbor-range
        edit 1
            set prefix 10.10.100.0 255.255.255.0
            set neighbor-group "gr1"
        next
    end
end
```

**4.** Verify that multiple remote AS have been assigned to the BGP neighbor group:

<!-- page 733 -->

```
# get router info bgp summary
VRF 0 BGP router identifier 11.11.11.11, local AS number 65505
BGP table version is 4
2 BGP AS-PATH entries
0 BGP community entries
Next peer check timer due in 55 seconds
Neighbor
            V
                      AS MsgRcvd MsgSent
                                           TblVer  InQ OutQ Up/Down  State/PfxRcd
10.10.100.2 4
                   65505
                            8240
                                    8229
                                                4
                                                    0
                                                         0 5d00h03m
                                                                           2
10.10.100.3 4
                   65506
                            8229
                                    8253
                                                4
                                                    0
                                                         0 4d23h59m
                                                                           2
Total number of neighbors 2
```

### BGP multi-exit discriminator

Border Gateway Protocol (BGP) is the routing protocol that governs how internet traffic is efficiently routed between autonomous systems (AS). BGP uses path attributes for its best path calculation to a network.

Multi-Exit Discriminator (MED) is a BGP path attribute that discriminates among multiple exit or entry points to the same neighboring AS. MED is also known as Optional Non-Transitive path attribute. The lower the MED value, the more preferred the path is to the receiving router.

MED is typically utilized when an AS has multiple exit points to another AS. In such cases, the AS may want to influence incoming traffic by advertising different MED values for the same route.

### Common use case

A common use case for MED is in the context of a dual-homed AS. In a dual-homed AS scenario, the FortiGate connects to two different ISPs belonging to the same AS for redundancy and load balancing. By manipulating the MED value, the AS can direct traffic to one ISP over the other. For instance, if one link is congested, the AS can advertise a higher MED value for that link, making the other link more suitable to incoming traffic.

MED is a BGP path attribute that discriminates among multiple exit or entry points to the same neighboring AS. If an administrator has two or more eBGP peering to different AS then the local preference can be used to influence the routing decision.

The following example discusses the use of MED in dual-homed AS network and the configuration of MED Path Attribute on FortiOS.

<!-- page 734 -->

Characteristics of the topology include the following:

- FortiGate-A has two internet service providers: ISP1 and ISP2.

- FortiGate-A belongs to AS 200.

- ISP1 and ISP2 both belong to AS 300.

- FortiGate-A will establish eBGP peering relationships with ISP1 and ISP2.

- Network 11.11.11.0/24 resides on the Internet and is reachable by both ISP1 and ISP2.

- eBGP multipath is enabled on FortiGate-A if FortiGate-A needs to perform equal cost load-balancing of traffic between both ISP1 and ISP2 to reach to 11.11.11.0/24.

- The network 11.11.11.0/24 on the Internet is being advertised by both ISP1 and ISP2 to FortiGate-A through eBGP.

For this example, the traffic originating from behind the FortiGate-A should prefer ISP1 rather than ISP2 to reach 11.11.11.0/24, and needs to use the BGP MED Path Attribute. This is done by configuring `set set-metric` in a route map configuration and ensuring the MED value of ISP1 is less than that of ISP2.

**To configure MED in a dual-homed AS network using the CLI:**

**1.** Configure eBGP peering on FortiGate-A by specifying the BGP neighbors:

```
config router bgp
    set as 200
    set router-id 2.2.2.2
    config neighbor
        edit "13.1.1.1"
            set remote-as 300
        next
        edit "23.1.1.2"
            set remote-as 300
        next
    end
end
```

**2.** Configure eBGP on ISP1 and ISP2, and advertise the 11.11.11.0/24 network:

```
config router bgp
    set as 300
    set router-id 3.3.3.3
    config neighbor
        edit "13.1.1.3"
            set remote-as 200
        next
    end
    config network
        edit 1
            set prefix 11.11.11.0 255.255.255.0
        next
    end
end
```

**3.** Verify the eBGP neighbors on Fortigate-A with ISP1 and ISP2:

<!-- page 735 -->

```
# get router info bgp summary
VRF 0 BGP router identifier 2.2.2.2, local AS number 200
BGP table version is 6
1 BGP AS-PATH entries
0 BGP community entries
Neighbor V
                   AS MsgRcvd MsgSent
                                        TblVer
                                                InQ OutQ Up/Down
                                                                 State/PfxRcd
13.1.1.1 4
                  300
                           48
                                   50
                                             0
                                                 0
                                                      0 00:25:45
                                                                        1
23.1.1.2 4
                  300
                           56
                                   60
                                             6
                                                 0
                                                      0 00:26:30
                                                                        1
```

**4.** Configure the prefix list to filter and select the 11.11.11.0/24 subnet inside the prefix list: **a.** Configure ISP1:

```
config router prefix-list
    edit "ISP1_Prefix_List"
        config rule
            edit 1
                set prefix 11.11.11.0 255.255.255.0
            next
        end
    next
end
```

**b.** Configure ISP2:

```
config router prefix-list
    edit "ISP2_Prefix_List"
        config rule
            edit 1
                set prefix 11.11.11.0 255.255.255.0
            next
        end
    next
end
```

**5.** Configure route maps and configure the MED value: **a.** Configure ISP1:

```
config router route-map
    edit "MED_Route_MAP"
        config rule
            edit 1
                set match-ip-address "ISP1_Prefix_List"
                set set-metric 300
            next
        end
    next
end
```

**b.** Configure ISP2:

<!-- page 736 -->

```
config router route-map
    edit "MED_Route_MAP_2"
        config rule
            edit 1
                set match-ip-address "ISP2_Prefix_List"
                set set-metric 400
            next
        end
    next
end
```

**6.** Apply the route map in the outbound direction:

Applying the configuration in the outbound direction ensures that the MED is changed to the respective value for the route 11.11.11.0/24 specified in the prefix list.

**a.** Configure the ISP1 BGP:

```
config router bgp
    set as 300
    set router-id 3.3.3.3
    config neighbor
        edit "13.1.1.3"
            set remote-as 200
            set route-map-out "MED_Route_MAP"
        next
    end
end
```

**b.** Configure the ISP2 BGP:

```
config router bgp
    set as 300
    set router-id 4.4.4.4
    config neighbor
        edit "23.1.1.3"
            set remote-as 200
            set route-map-out "MED_Route_MAP_2"
        next
    end
end
```

**7.** Verify that ISP1 is selected as the best path to reach the 11.11.11.0/24 network:

The neighbor that is considered the best, valid route is marked with a `*>`.

```
# get router info bgp network
VRF 0 BGP table version is 6, local router ID is 2.2.2.2
Status codes: s suppressed, d damped, h history, * valid, > best, i - internal,
              S Stale
Origin codes: i - IGP, e - EGP, ? - incomplete
   Network
                    Next Hop
                                        Metric LocPrf Weight RouteTag Path
*> 11.11.11.0/24
                    13.1.1.1
                                           300
                                                          0
                                                                   0 300 i <-/1>
*
                    23.1.1.2
                                           400
                                                          0
                                                                   0 300 i <-/->
Total number of prefixes 1
```

<!-- page 737 -->
**8.** Verify the routing table of FortiGate-A:

The routing table only contains the best and valid paths.

```
# get router info routing-table details
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP
       O - OSPF, IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2
       i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area
       * - candidate default
Routing table for VRF=0
B
        11.11.11.0/24 [20/300] via 13.1.1.1, port2, 00:37:47
C
        13.1.1.0/24 is directly connected, port2
C
        23.1.1.0/24 is directly connected, port3
```

### BGP large communities

FortiOS supports BGP large communities (RFC 8092), a 12-byte path attribute that addresses the scaling limitations of legacy community formats in 4-byte Autonomous System Number (ASN) environments and improves policy control and interoperability in modern BGP deployments.

The `largecommunity-list` command is in the CLI:

```
config router largecommunity-list
    edit <name>
        set type {standard | expanded}
        config rule
            edit <id>
                set action {deny | permit}
                set match <string>
                set regexp <string>
            next
        end
    next
end
```

| **Parameter** | **Description** |
|---|---|
| `type {standard \| expanded}` | Large community list type. • `standard`: Standard large community list type. • `expanded`: Expanded large community list type. |
| **Parameter** | **Description** |
| `action {deny \| permit}` | Permit or deny route-based operations, based on the route's large community attribute. • `deny`: Deny route-based operations. • `permit`: Permit or allow route-based operations. |
| `match <string>` | Large community specifications for matching a reserved large community, in aa:bb:cc format. This option is available when the large community list type is standard. |
| `regexp <string>` | Ordered list of large community attributes as a regular expression. This option is available when the large community list type is expanded. |

<!-- page 738 -->

The following parameters have been added to the `route-map` command:

```
config router route-map
    edit <name>
        config rule
            edit <id>
                set set-largecommunity <community>
                set set-largecommunity-delete <string>
                set set-largecommunity-additive {enable | disable}
                set match-largecommunity <string>
                set match-largecommunity-exact {enable | disable}
            next
        end
    next
end
```

| **Parameter** | **Description** |
|---|---|
| `set-largecommunity` `<community>` | Large community. |
| `set-largecommunity-delete` `<string>` | Delete communities matching large community list. |
| `set-largecommunity-additive` `{enable \| disable}` | Enable/disable adding set-largecommunity to existing large community. |
| `match-largecommunity` `<string>` | Match BGP large community list. |
| `match-largecommunity-exact` `{enable \| disable}` | Enable/disable exact matching of large communities. |

The `all` and `large` options have been added for the following parameters in the `router bgp` command:

```
config router bgp
    config neighbor
        edit <IP address>
            set send-community {all | large}
            set send-community6 {all | large}
            set send-community-vpnv4 {all | large}
            set send-community-vpnv6 {all | large}
            set send-community-evpn {all | large}
        next
    end
end
```

<!-- page 739 -->
| **Parameter** | **Description** |
|---|---|
| `all` | Send both regular and large communities. |
| `large` | Send large communities. |

The following `get` commands have been added:

| **Command** | **Description** |
|---|---|
| `get router info bgp` `largecommunity-info` | List all bgp large community information. |
| `get router info bgp` `largecommunity-list` `<string>` | Display routes matching the `largecommunity-list`. |
| `get router info bgp` `largecommunity` `<community>` | Display routes matching the large communities. |

### Example 1: Send a large community

**1.** Configure the BGP neighbor to send large communities:

```
config router bgp
    config neighbor
        edit "2.2.2.2"
            set advertisement-interval 5
            set capability-graceful-restart enable
            set next-hop-self enable
            set soft-reconfiguration enable
            set remote-as 65412
            set route-map-out "222"
            set keep-alive-timer 30
            set holdtime-timer 90
            set update-source "loopback1"
            set send-community large
        next
    end
end
```

**2.** Configure the route-map rule with both a regular and a large community:

```
config router route-map
    edit "222"
        config rule
            edit 1
                set match-ip-address "172.27.5"
                set set-community "5555:6666"
                set set-largecommunity "33333333:22222222:1111111111"
                unset set-ip-prefsrc
            next
            edit 2
                unset set-ip-prefsrc
            next
        end
    next
end
```

<!-- page 740 -->
**3.** Verify the BGP routing table to confirm that only the large community is sent:

```
# get router info bgp network 172.27.5.0/24
VRF default(0) BGP routing table entry for 172.27.5.0/24
Paths: (1 available, best #1, table Default-IP-Routing-Table)
  Advertised to non peer-group peers:
   10.100.1.25
  Original VRF default(0)
  Local
    1.1.1.1 from 1.1.1.1 (1.1.1.1)
      Origin incomplete distance 200 metric 0, localpref 100, valid, internal, best
      Large Community: 33333333:22222222:1111111111
      Advertised Path ID: 1
      Last update: Mon Jun 22 16:03:15 2026
```

### Example 2: Send both a regular and a large community

**1.** Configure example 1. **2.** Edit the BGP neighbor from example 1 to send both regular and large communities:

```
config router bgp
    config neighbor
        edit "2.2.2.2"
            set send-community all
        next
    end
end
```

**3.** Verify the BGP routing table to confirm that both the regular and large communities are sent:

```
# get router info bgp network 172.27.5.0/24
VRF default(0) BGP routing table entry for 172.27.5.0/24
Paths: (1 available, best #1, table Default-IP-Routing-Table)
  Advertised to non peer-group peers:
   10.100.1.25
  Original VRF default(0)
  Local
    1.1.1.1 from 1.1.1.1 (1.1.1.1)
      Origin incomplete distance 200 metric 0, localpref 100, valid, internal, best
      Community: 5555:6666
      Large Community: 33333333:22222222:1111111111
      Advertised Path ID: 1
      Last update: Mon Jun 22 16:03:15 2026
```

<!-- page 741 -->
### Example 3: Match large communities in a route map rule

**1.** Configure a large community list:

```
config router largecommunity-list
    edit "22"
        config rule
            edit 1
                set action permit
                set match "33333333:22222222:1111111111"
            next
        end
    next
end
```

**2.** Configure a BGP neighbor:

```
config router bgp
    config neighbor
        edit "1.1.1.1"
            set advertisement-interval 5
            set capability-graceful-restart enable
            set ebgp-enforce-multihop enable
            set next-hop-self enable
            set soft-reconfiguration enable
            set remote-as 65412
            set route-map-in "2222"
            set route-map-out "as-prepend"
            set keep-alive-timer 30
            set holdtime-timer 90
            set update-source "loopback1"
            set password ************
        next
    end
end
```

**3.** Configure a route-map rule to match the large community list:

```
config router route-map
    edit "2222"
        config rule
            edit 1
                set match-largecommunity "22"
                unset set-ip-prefsrc
                set set-local-preference 3000
            next
            edit 2
                unset set-ip-prefsrc
            next
        end
    next
end
```

<!-- page 742 -->
**4.** Verify the BGP routing tables:

```
# get router info bgp network 172.27.6.0/24
VRF default(0) BGP routing table entry for 172.27.6.0/24
Paths: (1 available, best #1, table Default-IP-Routing-Table)
  Advertised to non peer-group peers:
   10.100.1.25
  Original VRF default(0)
  Local
    1.1.1.1 from 1.1.1.1 (1.1.1.1)
      Origin incomplete distance 200 metric 0, localpref 100, valid, internal, best
      Advertised Path ID: 1
      Last update: Mon Jun 22 16:17:08 2026
# get router info bgp network 172.27.5.0/24
VRF default(0) BGP routing table entry for 172.27.5.0/24
Paths: (1 available, best #1, table Default-IP-Routing-Table)
  Advertised to non peer-group peers:
   10.100.1.25
  Original VRF default(0)
  Local
    1.1.1.1 from 1.1.1.1 (1.1.1.1)
      Origin incomplete distance 200 metric 0, localpref 3000, valid, internal, best
      Community: 5555:6666
      Large Community: 33333333:22222222:1111111111
      Advertised Path ID: 1
      Last update: Mon Jun 22 16:17:08 2026
```

### Defining a preferred source IP for local-out egress interfaces on BGP routes

The preferred source IP can be configured on BGP routes so that local-out traffic is sourced from that IP. In the following example, a route map is configured to set the preferred source IP so that the BGP route can support the preferred source.

<!-- page 743 -->

**To configure preferred source IPs for BGP routing:**

**1.** Configure the route maps:

```
config router route-map
    edit "map1"
        config rule
            edit 1
                set set-ip-prefsrc 1.1.1.1
            next
        end
    next
    edit "map2"
        config rule
            edit 1
                set set-ip-prefsrc 1.1.1.2
            next
        end
    next
end
```

**2.** Configure the BGP settings:

```
config router bgp
    set as 65412
    set router-id 1.1.1.1
    set ibgp-multipath enable
    set cluster-id 1.1.1.1
    set graceful-restart enable
    config aggregate-address
        edit 1
            set prefix 172.28.0.0 255.255.0.0
            set as-set enable
            set summary-only enable
        next
    end
    config neighbor
        edit "3.3.3.3"
            set capability-graceful-restart enable
            set soft-reconfiguration enable
            set prefix-list-out "local-out"
            set remote-as 65412
            set route-map-in "map2"
            set route-map-out "as-prepend"
            set keep-alive-timer 30
            set holdtime-timer 90
            set update-source "loopback1"
            set route-reflector-client enable
        next
        edit "2.2.2.2"
            set advertisement-interval 5
            set activate6 disable
            set capability-graceful-restart enable
            set soft-reconfiguration enable
            set distribute-list-out "local-out-FGTB-deny"
            set remote-as 65412
            set route-map-in "map1"
            set route-map-out "as-rewrite"
            set keep-alive-timer 30
            set holdtime-timer 90
            set update-source "loopback1"
        next
    end
end
```

<!-- page 744 -->
**To verify the configuration:**

**1.** Verify the BGP routing table for 172.25.1.0/24:

```
# get router info bgp network 172.25.1.0/24
VRF 0 BGP routing table entry for 172.25.1.0/24
Paths: (1 available, best #1, table Default-IP-Routing-Table)
  Not advertised to any peer
  Original VRF 0
  Local
    2.2.2.2 (metric 10050) from 2.2.2.2 (2.2.2.2)
      Origin IGP metric 0, localpref 100, valid, internal, best, prefsrc 1.1.1.1
      Last update: Wed Jan 25 15:15:48 2023
```

**2.** Verify the BGP routing table for 172.28.5.0/24:

```
# get router info bgp network 172.28.5.0/24
VRF 0 BGP routing table entry for 172.28.5.0/24
Paths: (1 available, best #1, table Default-IP-Routing-Table, Advertisements suppressed by an
aggregate.)
  Not advertised to any peer
  Original VRF 0
  65050, (Received from a RR-client)
    3.3.3.3 (metric 11000) from 3.3.3.3 (3.3.3.3)
      Origin IGP metric 0, localpref 100, valid, internal, best, prefsrc 1.1.1.2
      Last update: Wed Jan 25 15:15:48 2023
```

**3.** Verify the kernel routing table for 172.28.5.0/24:

```
# get router info kernel | grep -B 2 172.28.5.0/24
tab=254 vf=0 scope=0 type=1 proto=11 prio=1 0.0.0.0/0.0.0.0/0->172.28.1.0/24 pref=1.1.1.2
gwy=172.16.200.4 dev=9(port1)
tab=254 vf=0 scope=0 type=1 proto=11 prio=1 0.0.0.0/0.0.0.0/0->172.28.2.0/24 pref=1.1.1.2
gwy=172.16.200.4 dev=9(port1)
tab=254 vf=0 scope=0 type=1 proto=11 prio=1 0.0.0.0/0.0.0.0/0->172.28.5.0/24 pref=1.1.1.2
gwy=172.16.200.4 dev=9(port1)
```

**4.** Verify the kernel routing table for 172.25.1.0/24:

<!-- page 745 -->

```
# get router info kernel | grep -A 2 172.25.1.0/24
tab=254 vf=0 scope=0 type=1 proto=11 prio=1 0.0.0.0/0.0.0.0/0->172.25.1.0/24 pref=1.1.1.1
gwy=172.16.203.2 dev=33(agg1)
tab=254 vf=0 scope=0 type=1 proto=11 prio=1 0.0.0.0/0.0.0.0/0->172.26.1.0/24 pref=1.1.1.1
gwy=172.16.203.2 dev=33(agg1)
tab=254 vf=0 scope=0 type=1 proto=11 prio=1 0.0.0.0/0.0.0.0/0->172.26.2.0/24 pref=1.1.1.1
gwy=172.16.203.2 dev=33(agg1)
```

The FortiGate learns routes from router 3.3.3.3 and prefers the source IP of 1.1.1.2. It learns routes from router 2.2.2.2 and prefers source IP of 1.1.1.1. **5.** Run a sniffer trace after some traffic passes. **a.** When trying to reach a destination in the 172.25.1.0/0 subnet through router 2.2.2.2:

```
# diagnose sniffer packet any "icmp" 4
interfaces=[any]
filters=[icmp]
9.244334 agg1 out 1.1.1.1 -> 172.25.1.2: icmp: echo request
9.244337 port12 out 1.1.1.1 -> 172.25.1.2: icmp: echo request
10.244355 agg1 out 1.1.1.1 -> 172.25.1.2: icmp: echo request
10.244357 port12 out 1.1.1.1 -> 172.25.1.2: icmp: echo request
```

**b.** When trying to reach a destination in the 172.28.5.0/24 subnet through router 3.3.3.3:

```
# diagnose sniffer packet any "icmp" 4
interfaces=[any]
filters=[icmp]
2.434035 port1 out 1.1.1.2 -> 172.28.5.2: icmp: echo request
3.434059 port1 out 1.1.1.2 -> 172.28.5.2: icmp: echo request
```

Traffic destined for the 172.25.1.0/24 subnet uses 1.1.1.1 as source. Traffic destined for the 172.28.5.0/24 subnet uses 1.1.1.2 as source.

### Route filtering with a distribution list

During BGP operations, routes can be propagated between BGP peers and redistributed from other routing protocols. In some situations, advertising routes from one peer to another might need to be prevented.

The Basic BGP example on page 718 explains using a route map to filter routes that are learned from iBGP to prevent them from propagating to an eBGP peer. In this example, a distribution list is used to prevent certain routes from one peer from being advertised to another peer.

For the order in which distribution lists, prefix lists, route maps, and other BGP filters are evaluated, see BGP route filter hierarchy on page 750.

<!-- page 746 -->

- A company has its own web and email servers in an OSPF area, and needs to advertise routes to these resources to external peers. Users, routers, and other server all reside in the OSPF area.

- The FortiGate acts as the BGP border router, redistributing routes from the company's network to its BGP peers. It is connected to the OSPF area using its DMZ interface.

- Two ISP managed BGP peers in an AS (Peer 1 and Peer 2) are used to access the internet, and routes must not to be advertised from Peer 1 to Peer 2. The manufacturers of these routers, and information about other devices on the external BGP AS, are not known.

- Routes to the BGP peers are redistributed so that external locations can access the web and email servers in the OSPF area. The FortiGate device's external interfaces and the BGP peers are in different ASs, and form eBGP peers.

- Other networking devices must be configured for BGP. The peer routers must be updated with the FortiGate device's BGP information, including IP addresses, AS number, and any specific capabilities that are used, such as IPv6, graceful restart, BFD, and so on.

- It is assumed that security policies have been configured to allow traffic between the networks and NAT is not used. To tighten security, only the required services should be allowed inbound to the various servers.

- In a real life scenario, public IP addresses would be used in place of private IP addresses.

### Configuring BGP

In this example, Peer 1 routes are blocked from being advertised to Peer 2 using an access list. All incoming routes from Peer 1 are blocked when updates are sent to Peer 2.

Routes learned from OSPF are redistributed into BGP. EBGP multi path is enabled to load-balance traffic between the peers using ECMP. See Equal cost multi-path on page 665 for more information.

**To configure BGP in the GUI:**

**1.** Configure an access list to block Peer 1 routes: **a.** Go to *Network > Routing Objects* and click *Create New > Access List*. **b.** Set *Name* to *block_peer1*. **c.** In the *Rules* table, click *Create New*. **d.** Set *Action* to *Deny*. **e.** Enable *Exact Match* and specify the prefix *172.21.111.0 255.255.255.0*.

<!-- page 747 -->

**f.** Click *OK*. **g.** Click *OK*. **2.** Configure BGP: **a.** Go to *Network > BGP*. **b.** Set *Local AS* to *65001* **c.** Set *Router ID* to *10.11.201.110*. **d.** In the *Neighbors* table, click *Create New* and set the following:

| IP | 172.21.111.5 |
|---|---|
| Remote AS | 65001 |

**e.** Click *OK*. **f.** In the *Neighbors* table, click *Create New* again and set the following:

| IP | 172.22.222.5 |
|---|---|
| Remote AS | 65001 |
| Distribute list out | Enable, and select the *block_peer1* access list. |

**g.** Click *OK*. **h.** Under *IPv4 Redistribute*, enable *OSPF* and select *ALL*. **i.** Expand *Best Path Selection* and enable *EBGP multi path*. **j.** Click *Apply*.

**To configure BGP in the CLI:**

**1.** Configure an access list to block Peer 1 routes:

```
config router access-list
    edit "block_peer1"
        config rule
            edit 1
                set action deny
                set prefix 172.21.111.0 255.255.255.0
                set exact-match enable
            next
        end
    next
end
```

**2.** Configure BGP:

```
config router bgp
    set as 65001
    set router-id 10.11.201.110
    set ebgp-multipath enable
    config neighbor
        edit "172.21.111.5"
            set remote-as 65001
        next
        edit "172.22.222.5"
            set distribute-list-out "block_peer1"
            set remote-as 65001
        next
    end
    config redistribute "ospf"
        set status enable
    end
end
```

<!-- page 748 -->
### Configuring OSPF

In this example, all of the traffic is within the one OSPF area, and there are other OSPF routers in the network. When adjacencies are formed, other routers receive the routes advertised from the FortiGate that are redistributed from BGP.

**To configure OSPF in the GUI:**

**1.** Go to *Network > OSPF*. **2.** Set *Router ID* to *10.11.201.110*. **3.** In the *Areas* table, click *Create New* and set the following:

| Area ID | 0.0.0.0 |
|---|---|
| Type | Regular |
| Authentication | None |

**4.** Click *OK*. **5.** In the *Networks* table, click *Create New* and set the following:

| Area | 0.0.0.0 |
|---|---|
| IP/Netmask | 10.11.201.0 255.255.255.0 |

**6.** Click *OK*. **7.** In the *Interfaces* table, click *Create New* and set the following:

| Name | OSPF_dmz_network |
|---|---|
| Interface | dmz |

**8.** Click *OK*. **9.** Enable *Redistribute BGP* and set *Metric value* to *1*. **10.** Click *Apply*.

**To configure OSPF in the CLI:**

```
config router ospf
    set router-id 10.11.201.110
    config area
        edit 0.0.0.0
        next
    end
    config ospf-interface
        edit "OSPF_dmz_network"
            set interface "dmz"
        next
    end
    config network
        edit 1
            set prefix 10.11.201.0 255.255.255.0
        next
    end
    config redistribute "bgp"
        set status enable
        set metric 1
    end
end
```

<!-- page 749 -->
### Testing the configuration

To test this configuration, run the standard connectivity checks, and also make sure that routes are being passed between protocols as expected. Use the following checklist to help verify that the FortiGate is configured successfully:

**1.** Check that the FortiGate has established peering with BGP Peer 1 and Peer 2:

```
# get router info bgp summary
# get router info bgp neighbors
```

**2.** Check that the FortiGate has formed adjacency with OSPF neighbors:

```
# get router info ospf status
# get router info ospf neighbors
```

**3.** Check the routing table on the FortiGate to make sure that routes from both OSPF and BGP are included:

```
# get router info routing-table all
```

**4.** Check devices in the OSPF network for internet connectivity and to confirm that routes redistributed from BGP are in their routing tables. **5.** Check the routing table on Peer 2 to confirm that no routes from Peer 1 are included. **6.** Check that the routes from the internal OSPF network are redistributed to Peer 1 and Peer 2. **7.** Verify connectivity to the HTTP and email servers.

<!-- page 750 -->

### BGP route filter hierarchy

FortiOS BGP configuration provides several independent mechanisms for filtering and modifying routes: `filter-list`, `prefix-list`, `distribute-list`, `route-map`, and the route-map options available under `network` and `redistribute`. When more than one of these mechanisms is configured for the same neighbor and the same direction, all of them are applied. This document describes the order in which they are evaluated, how filtering interacts with route origination and redistribution, and how `neighbor-group` and `neighbor-range` settings are inherited by individual neighbors.

Examples throughout this document use a single eBGP neighbor, 203.0.113.1, and prefixes drawn from 10.10.0.0/16.

### Combining filters on one neighbor

When `filter-list-in`, `prefix-list-in`, `distribute-list-in`, and `route-map-in` are configured together on the same neighbor, each is applied to inbound routes. A route must be permitted by every configured filter to be accepted. If any one filter denies the route, the route is not accepted, regardless of how the remaining filters are configured. The same behavior applies to the outbound filters: `filter-list-out`, `route-map-out`, and `prefix-list-out` / `distribute-list-out`.

The order in which the filters are evaluated determines which filter is responsible for denying a given route, which is relevant for troubleshooting. It does not change the overall result: a route denied by any single filter is not accepted or advertised, independent of evaluation order.

Both prefix-list and route-map rules deny by default. If no rule in a prefix-list or route-map matches a given prefix, that prefix is denied. To permit prefixes that are not explicitly matched by an earlier rule, an explicit catch-all rule is required — a prefix-list rule matching `any`, or a route-map rule with no match conditions (which matches everything). Omitting the catch-all is a common cause of a filter denying more than intended, including denying every route.

### Inbound filter order

Routes received from a BGP neighbor are evaluated against that neighbor's `*-in` filters in the following order. A route must be permitted at one stage to be evaluated against the next.

**1. filter-list-in**: matches the AS_PATH attribute against an AS-path access list (`config router aspath-list`). Permits or denies the route; does not modify attributes. **2. prefix-list-in** or **distribute-list-in**: matches the route's prefix and mask. Both perform the same kind of filtering; normally only one is configured for a given neighbor and direction. **3. route-map-in**:can match on prefix, AS-path, or other route-map criteria, and can both permit or deny the route and set attributes such as local-preference, MED, community, or weight.

This order, prefix-list before route-map, matches the order confirmed for outbound filtering below.

Changes to a `*-in` filter do not apply to routes already stored in Adj-RIB-In. To apply a new or modified `*-in` filter, run `execute router clear bgp all soft`, or clear a specific neighbor. If the neighbor does not support the BGP route-refresh capability, `soft-reconfiguration inbound` must be enabled on that neighbor so FortiOS retains an unfiltered copy of received routes to reapply the filter against; otherwise the BGP session must be reset for the change to take effect.

<!-- page 751 -->

### Outbound filter order

Routes in the local BGP table — whether learned from another peer, redistributed, or originated by `network` — are evaluated against each neighbor's `*-out` filters independently, in the following order:

**1. filter-list-out**: AS_PATH regular expression match. **2. prefix-list-out** or **distribute-list-out**: prefix and mask match. **3. route-map-out**: permits or denies the route, and can rewrite attributes such as MED, community, or next-hop.

When both `prefix-list-out` and `route-map-out` are configured on the same neighbor, `prefix-list-out` is evaluated first. A prefix denied by `prefix-list-out` is not advertised, regardless of how `route-map-out` is configured — `route-map-out` is only evaluated for prefixes `prefix-list-out` has already permitted.

For example, with a prefix-list that denies 10.10.10.0/24 and permits every other prefix, and a route-map that matches all remaining prefixes and sets a BGP community, both applied outbound to neighbor 203.0.113.1:

```
config router prefix-list
    edit "PL-DENY-OUT"
        config rule
            edit 1
                set action deny
                set prefix 10.10.10.0 255.255.255.0
                unset ge
                unset le
            next
            edit 2
                set prefix any
                unset ge
                unset le
            next
        end
    next
end
config router route-map
    edit "RM-COMMUNITY-OUT"
        config rule
            edit 1
                set set-community "65010:100"
            next
        end
    next
end
config router bgp
    config neighbor
        edit "203.0.113.1"
            set prefix-list-out "PL-DENY-OUT"
            set route-map-out "RM-COMMUNITY-OUT"
        next
    end
end
```

<!-- page 752 -->
10.10.10.0/24 is denied by `PL-DENY-OUT` and is never evaluated against `RM-COMMUNITY-OUT`. Every other prefix advertised to 203.0.113.1 passes the prefix-list and has its community set by the route-map.

Two additional fields apply only to outbound filtering:

- `route-map-out-preferable` applies only when the neighbor is the one FortiOS currently prefers for a given prefix, relevant when the same prefix is learned from more than one peer. It is applied in addition to `route-map-out`, not instead of it.

- `unsuppress-map` re-advertises a specific route to one neighbor after it has been suppressed by `aggregate-address summary-only`. See Aggregation and unsuppress-map on page 753.

### neighbor, neighbor-group, and neighbor-range

BGP neighbor settings, including filters, can be configured in three places:

- `config neighbor-range` binds a subnet of dynamically learned peers to a `neighbor-group`. It does not itself set filter values.

- `config neighbor-group` defines default settings applied to a neighbor when that neighbor has no value configured for the same field.

- `config neighbor` sets values for a specific peer. A field configured under `config neighbor` overrides the same field inherited from a `neighbor-group`; it does not merge with it.

For example, a neighbor-group can define a default inbound and outbound policy for a set of eBGP transit peers, with neighbor 203.0.113.1 configured to use a stricter inbound filter than the group default while continuing to inherit the group's outbound policy:

```
# default policy for a group of eBGP transit peers
config router bgp
    config neighbor-group
        edit "TRANSIT-PEERS"
            set remote-as 65000
            set prefix-list-in "PL-TRANSIT-IN"
            set route-map-out "RM-TRANSIT-OUT"
        next
    end
    config neighbor
        edit "203.0.113.1"
            set neighbor-group "TRANSIT-PEERS"
            set prefix-list-in "PL-STRICT-IN"
        next
    end
end
```

In this configuration, 203.0.113.1 advertises routes using `RM-TRANSIT-OUT`, inherited from the neighbor-group, but filters inbound routes using `PL-STRICT-IN` instead of `PL-TRANSIT-IN`.

### network and redistribute

The filters described above apply to routes that are already candidates for advertisement. `network` and `redistribute` determine whether a route becomes a candidate in the first place, and the two commands behave differently from each other.

<!-- page 753 -->

**network <prefix> [route-map <name>]**

The `network` command is not a filter. If the specified prefix has an exact-match entry in the unicast routing table (a static, connected, or IGP-learned route), it is injected into the BGP table as a locally originated route. The optional `route-map` does not control whether this injection occurs; its `set` clauses assign attributes — community, local-preference, MED — to the route as it enters the BGP table. Any `match` clause in the route-map is evaluated only to determine which `set` actions apply.

The exact-match requirement is controlled by `network-import-check`, settable globally under `config router` `bgp` and, since FortiOS 7.0.4, per network entry under `config network edit <id> set network-import-check` `{global | enable | disable}`. With `network-import-check` enabled, a `network` statement has no effect unless a matching route already exists in the routing table. With it disabled, the prefix is originated into BGP even if no matching route exists anywhere on the FortiGate.

A firewall VIP's external IP address is not a route in the unicast routing table and is not picked up by `redistribute "connected"`, even though the VIP is bound to an interface. To advertise a VIP's external address in BGP, it must be added as a `network` statement.

**config redistribute <protocol> ... set route-map <name>**

The route-map applied under `redistribute` is a filter. Each route of the specified protocol is evaluated against it individually: a `deny` match means the route is not redistributed into BGP, and a `permit` match means it is, with any matched `set` clauses applied. If no route-map is configured, all routes of that protocol are redistributed unconditionally.

`network` and `redistribute` are independent origination paths and do not restrict each other. Configuring a single prefix under `config network` does not limit what an unfiltered `config redistribute "connected"` also injects — every connected subnet is originated regardless of what the network table lists, and the two results are combined, not intersected. A `network` statement is not a way to narrow what `redistribute` originates; only a route-map on `redistribute` itself does that.

Origination and redistribution filtering is independent of, and applied before, per-neighbor outbound filtering. A redistributed route that is permitted by its `redistribute` route-map still has to pass `filter-list-out`, `route-map-out`, and `prefix-list-out` for each neighbor it is advertised to. Passing redistribution filtering determines whether a route enters the BGP table; it does not determine whether any specific neighbor receives it.

The two stages can each independently deny a different prefix, and both denials apply. If `redistribute` `"connected"`'s route-map denies 10.10.20.0/24 and neighbor 203.0.113.1's `route-map-out` separately denies 10.10.30.0/24, only the third connected subnet, 10.10.40.0/24, is advertised. Without a catch-all permit rule on either route-map, nothing is advertised at all, since anything unmatched is denied by default.

### Aggregation and unsuppress-map

`config aggregate-address` with `summary-only` enabled is applied before outbound filtering. Any more-specific route covered by the aggregate is marked suppressed and is not evaluated against any neighbor's outbound filters; it is not that `route-map-out` denies the route, but that the route is not offered to outbound filtering at all.

To re-advertise one suppressed route to a specific neighbor, that neighbor requires an `unsuppress-map` that permits the prefix. This is evaluated as part of that neighbor's outbound processing and is the only mechanism

<!-- page 754 -->

that overrides a `summary-only` suppression; a permissive `route-map-out` or `prefix-list-out` on the same neighbor does not.

### Administrative distance

`config router bgp > config admin-distance` (a distance value, with an optional `neighbour-prefix` and `route-list`) determines which source is preferred when the same prefix is learned from more than one routing protocol. It is a tiebreaker for RIB installation, not a permit/deny filter for BGP updates. A route can pass every filter described above, be installed in the BGP table, and still not be installed in the FIB if a route to the same prefix from another protocol has a better administrative distance. A route missing from `get router info` `routing-table bgp` indicates a filtering issue, addressed by the sections above. A route present in that table but not in the main routing table indicates an administrative distance or best-path issue instead.

### BGP best-path selection

When more than one path to the same prefix survives filtering, FortiOS selects the best path using the standard BGP decision process, in order:

**1.** Highest weight (local to the FortiGate). **2.** Highest local preference (applicable within an AS). **3.** Route originated by the local router (next hop 0.0.0.0). **4.** Shortest AS path. **5.** Lowest origin code (IGP, then EGP, then incomplete). **6.** Lowest MED (exchanged between autonomous systems). **7.** EBGP path over IBGP path. **8.** Path through the closest IGP neighbor. **9.** Oldest route, for EBGP paths. **10.** Lowest neighbor BGP router ID. **11.** Lowest neighbor IP address.

This is a separate process from the filtering described in the rest of this document: it selects among paths that have already passed filtering, and it is not itself a filter.

### Example

```
config router bgp
    config neighbor
        edit "203.0.113.1"
            set prefix-list-in "PL-IN"
            set prefix-list-out "PL-OUT"
            set route-map-in "RM-IN"
            set route-map-out "RM-OUT"
        next
    end
    config network
        edit 1
            set prefix 10.10.50.0 255.255.255.0
        next
    end
    config redistribute "static"
        set status enable
        set route-map "RM-STATIC-OUT"
    end
end
```

<!-- page 755 -->
Routes received from 203.0.113.1 are evaluated against **PL-IN** first, then against **RM-IN**. Both must permit the route; if PL-IN denies a prefix, RM-IN is not evaluated for that prefix.

The prefix 10.10.50.0/24, configured under `config network`, is originated into BGP because a matching route exists in the routing table; this cannot be blocked by neighbor-level filtering. Before it is advertised to 203.0.113.1, it is still evaluated against **PL-OUT** and **RM-OUT**, in the same way as any other route in the BGP table.

Static routes redistributed through `config redistribute "static"` are evaluated against **RM-STATIC-OUT** first. A route denied at this stage does not enter the BGP table. A route permitted at this stage is then evaluated against **PL-OUT** and **RM-OUT** before being advertised to 203.0.113.1. RM-STATIC-OUT and PL-OUT are independent filters; passing one does not exempt a route from the other.

### Summary

| **Stage** | **CLI location** | **Function** | **Overridden by** |
|---|---|---|---|
| redistribute route- map | config redistribute <proto> | Filter, set attributes | Nothing upstream; this is the entry point for the protocol's routes. |
| network route-map | config network | Set attributes only | Not applicable; cannot deny the network statement's own prefix. |
| aggregate summary-only | config aggregate- address | Suppress more- specifics | A matching `unsuppress-map` on one specific neighbor, outbound. |
| filter-list-in | neighbor / neighbor- group | Filter (AS-path) | Nothing; a deny here ends inbound evaluation for that route. |
| prefix-list-in / distribute-list-in | neighbor / neighbor- group | Filter (prefix) | Runs after filter-list-in, before route- map-in. |
| route-map-in | neighbor / neighbor- group | Filter, set attributes | Last inbound stage; evaluates only what survived the two above. |
| filter-list-out | neighbor / neighbor- group | Filter (AS-path) | Nothing on the outbound side runs before it. |
| prefix-list-out / distribute-list-out | neighbor / neighbor- group | Filter (prefix) | Runs after filter-list-out, before route- map-out. |
| route-map-out (+ - preferable) | neighbor / neighbor- group | Filter, set attributes | Final outbound stage for that neighbor; only evaluates what prefix-list-out permitted. |
| neighbor-group field value | config neighbor-group | Default | The same field set explicitly on the individual `config neighbor` entry. |
| **Stage** | **CLI location** | **Function** | **Overridden by** |
| admin-distance | config admin-distance | RIB tiebreak | Not a filter; affects RIB installation among protocols, not BGP advertisement. |
| BGP best-path selection | N/A | Path preference among survivors | Not a filter; runs after all filtering, only among paths that passed it. |

<!-- page 756 -->

Read top to bottom for the path a single route follows: origination or redistribution filtering, then per-neighbor inbound filtering if the route was received from a peer, then BGP best-path selection, then per-neighbor outbound filtering, applied independently for each peer the route might be advertised to.

### Using firewall addresses and groups for BGP network prefixes

Firewall addresses (`ipmask` and `interface-subnet` types) and groups can be used for BGP prefixes.

```
config firewall address
    edit <address>
        set allow-routing {enable | disable}
    next
end
config firewall addrgrp
    edit <group>
        set allow-routing {enable | disable}
    next
end
config router bgp
    config network
        edit <id>
            set prefix-name <address or group>
        next
    end
end
```

| **Command** | **Description** |
|---|---|
| allow-routing {enable \| disable} | Enable/disable use of this address/group in routing configurations. |
| prefix-name <address or group> | Name of firewall address or address group. |

**To configure firewall addresses and groups and use them in BGP network prefixes:**

**1.** Configure firewall addresses and groups with allow-routing enabled:

```
config firewall address
    edit "222"
        set allow-routing enable
        set subnet 22.2.3.0 255.255.255.0
    next
    edit "333"
        set allow-routing enable
        set subnet 33.1.1.0 255.255.255.0
    next
    edit "555"
        set type interface-subnet
        set allow-routing enable
        set subnet 66.6.2.0 255.255.255.0
        set interface "port6"
    next
    edit "vlan55 address"
        set type interface-subnet
        set allow-routing enable
        set subnet 55.2.2.0 255.255.255.0
        set interface "vlan55"
    next
end
config firewall addrgrp
    edit "group1"
        set allow-routing enable
        set member "222" "555"
    next
end
```

<!-- page 757 -->
**2.** Configure BGP network prefixes

```
config router bgp
    ...
    config network
        edit 2
            set prefix-name "333"
        next
        edit 20
            set network-import-check disable
            set prefix-name "group1"
        next
        edit 66
            set prefix-name "vlan55 address"
        next
    end
    ...
end
```

### BGP conditional advertisement

BGP conditional advertisement allows the router to advertise a route only when certain conditions are met. Multiple conditions can be used together, with conditional route map entries treated as an AND operator, and IPv6 is supported.

<!-- page 758 -->

### Multiple conditions example

In this example, the FortiGate only advertises routes to its neighbor 2.2.2.2 if it learns multiple BGP routes defined in its conditional route map entry. All conditionals must be met.

**To configure multiple conditions in BGP conditional advertisements:**

**1.** Configure the IPv4 prefix list:

```
config router prefix-list
    edit "281"
        config rule
            edit 1
                set prefix 172.28.1.0 255.255.255.0
                unset ge
                unset le
            next
        end
    next
    edit "282"
        config rule
            edit 1
                set prefix 172.28.2.0 255.255.255.0
                unset ge
                unset le
            next
        end
    next
    edit "222"
        config rule
            edit 1
                set prefix 172.22.2.0 255.255.255.0
                unset ge
                unset le
            next
        end
    next
end
```

**2.** Configure the IPv4 route maps:

```
config router route-map
    edit "2814"
        config rule
            edit 1
                set match-ip-address "281"
            next
        end
    next
    edit "2224"
        config rule
            edit 1
                set match-ip-address "222"
            next
        end
    next
    edit "2824"
        config rule
            edit 1
                set match-ip-address "282"
            next
        end
    next
end
```

<!-- page 759 -->
**3.** Configure the IPv6 prefix list:

```
config router prefix-list6
    edit "adv-2226"
        config rule
            edit 1
                set prefix6 2003:172:22:1::/64
                unset ge
                unset le
            next
        end
    next
    edit "list6-1"
        config rule
            edit 1
                set prefix6 2003:172:28:1::/64
                unset ge
                unset le
            next
        end
    next
    edit "list6-2"
        config rule
            edit 1
                set prefix6 2003:172:28:2::/64
                unset ge
                unset le
            next
        end
    next
end
```

<!-- page 760 -->
**4.** Configure the IPv6 route maps:

```
config router route-map
    edit "map-2226"
        config rule
            edit 1
                set match-ip6-address "adv-2226"
            next
        end
    next
    edit "map-2816"
        config rule
            edit 1
                set match-ip6-address "list6-1"
            next
        end
    next
    edit "map-2826"
        config rule
            edit 1
                set match-ip6-address "list6-2"
            next
        end
    next
end
```

**5.** Configure the BGP settings:

```
config router bgp
    config neighbor
        edit "2.2.2.2"
            config conditional-advertise
                edit "2224"
                    set condition-routemap "2814" "2824"
                    set condition-type non-exist
                next
            end
        next
        edit "2003::2:2:2:2"
            config conditional-advertise6
                edit "map-2226"
                    set condition-routemap "map-2816" "map-2826"
                next
            end
            set route-reflector-client6 enable
        next
    end
end
```

<!-- page 761 -->
**To verify the IPv4 conditional advertisements:**

```
# get router info bgp neighbors 2.2.2.2
...
  Conditional advertise-map:
        Adv-map 2224root 2814root, cond-state 0-1
                         2824root, cond-state 0-1
...
```

In this output, the condition is that the routes in route maps 2814 and 2824 do not exist. However, routes for 2814 and 2224 exist, so the conditions are not met.

**To verify the IPv6 conditional advertisements:**

```
# get router info6 bgp neighbors 2003::2:2:2:2
...
  Conditional advertise-map:
        Adv-map map-2226root map-2816root, cond-state 1-1
                            map-2826root, cond-state 1-0
...
```

In this output, the condition is that the routes in route maps map-2816 and map-2826 exist. However, routes for map-2816 exist, but map-2826 does not, so the conditions are not met.

**To view the conditional route maps:**

```
# diagnose ip router command show-vrf root show running router bgp
...
 neighbor 2.2.2.2 advertise-map 2224root exist-map 2814root
 neighbor 2.2.2.2 advertise-map 2224root exist-map 2824root
... ...
 !
 address-family ipv6
 neighbor 2003::2:2:2:2 advertise-map map-2226root non-exist-map map-2816root
 neighbor 2003::2:2:2:2 advertise-map map-2226root non-exist-map map-2826root
!
```

### IPv6 example 1

In this example, the FortiGate advertises its local network to the secondary router when the primary router is down. The FortiGate detects the primary router is down in the absence of a learned route.

<!-- page 762 -->

- When the FortiGate learns route 2003:172:28:1::/64 from the primary router, it does not advertise its local route (2003:172:22:1::/64) to the secondary router.

- When the FortiGate does not learn route 2003:17:28:1::/64 from the primary router, advertises its local route (2003:172:22:1::/64) to the secondary router.

- The BGP conditional advertisement condition is set to be true if the condition route map (2003:172:28:1::/64) is not matched (`non-exist`).

**To configure BGP conditional advertisement with IPv6:**

**1.** Configure the IPv6 prefix lists:

```
config router prefix-list6
    edit "adv-222"
        config rule
            edit 1
                set prefix6 2003:172:22:1::/64
                unset ge
                unset le
            next
        end
    next
    edit "lrn-281"
        config rule
            edit 1
                set prefix6 2003:172:28:1::/64
                unset ge
                unset le
            next
        end
    next
end
```

**2.** Configure the route maps:

```
config router route-map
    edit "map-221"
        config rule
            edit 1
                set match-ip6-address "adv-222"
            next
        end
    next
    edit "map-281"
        config rule
            edit 1
                set match-ip6-address "lrn-281"
            next
        end
    next
end
```

<!-- page 763 -->
**3.** Configure BGP:

```
config router bgp
    set as 65412
    set router-id 1.1.1.1
    set ibgp-multipath enable
    set network-import-check disable
    set graceful-restart enable
    config neighbor
        edit "2003::2:2:2:2"
            set soft-reconfiguration6 enable
            set remote-as 65412
            set update-source "loopback1"
            config conditional-advertise6
                edit "map-221"
                    set condition-routemap "map-281"
                    set condition-type non-exist
                next
            end
        next
        edit "2003::3:3:3:3"
            set soft-reconfiguration6 enable
            set remote-as 65412
            set update-source "loopback1"
        next
    end
end
```

In this configuration, if route map `map-281` does not exist, then the FortiGate advertises route map `map-221` to neighbor 2003::2:2:2:2. **4.** Verify the routing table:

```
# get router info6 routing-table bgp
B
        2003:172:28:1::/64 [200/0] via 2003::3:3:3:3 (recursive via ****::***:***:****:****,
port9), 01:23:45
B
        2003:172:28:2::/64 [200/0] via 2003::3:3:3:3 (recursive via ****::***:***:****:****,
port9), 23:09:22
```

When the FortiGate learns 2003:172:28:1::/64, it will not advertise its local route 2003:172:22:1::/64 to neighbor 2003::2:2:2:2. If the FortiGate has not learned 2003:172:28:1::/64, it will advertise its local route 2003:172:22:1::/64 to neighbor 2003::2:2:2:2.

### IPv6 example 2

With the same IPv6 prefix lists and route maps, when the FortiGate does learn 2003:172:28:1::/64, it advertises local route 2003:172:22:1::/64 to the secondary router. The BGP conditional advertisement condition is set to be true if the condition route map is matched (`exist`).

<!-- page 764 -->

**To configure BGP conditional advertisement with IPv6:**

**1.** Configure BGP:

```
config router bgp
    config neighbor
        edit "2003::2:2:2:2"
            config conditional-advertise6
                edit "map-221"
                    set condition-routemap "map-281"
                    set condition-type exist
                next
            end
        next
    end
end
```

**2.** Verify the routing table:

```
# get router info6 routing-table bgp
B
        2003:172:28:1::/64 [200/0] via 2003::3:3:3:3 (recursive via ****::***:***:****:****,
port9), 01:23:45
B
        2003:172:28:2::/64 [200/0] via 2003::3:3:3:3 (recursive via ****::***:***:****:****,
port9), 23:09:22
```

When the FortiGate learns 2003:172:28:1::/64, it will advertise its local route 2003:172:22:1::/64 to neighbor 2003::2:2:2:2. If the FortiGate has not learned route 2003:172:28:1::/64, it will not advertise its local route 2003:172:22:1::/64 to neighbor 2003::2:2:2:2.

### BGP conditional advertisements for IPv6 prefix when IPv4 prefix conditions are met and vice-versa

The FortiGate supports conditional advertisement of IPv4 and IPv6 route maps with `edit <advertise-routemap>` under `config conditional-advertise`, and supports configuring IPv4 and IPv6 route maps as conditions with the `condition-routemap` setting.

The FortiGate can cross-check conditions involving IPv4 and IPv6 route maps and perform conditional advertisements accordingly when those conditions are met. The global option, `cross-family-conditional-adv` in the BGP configuration settings allows this cross-checking to occur.

```
config router bgp
    set cross-family-conditional-adv {enable | disable}
    config conditional-advertise
        edit <advertise-routemap>
            set advertise-routemap <string>
            set condition-routemap <name1>, <name2>, ...
            set condition-type {exist | non-exist}
        next
    end
end
```

<!-- page 765 -->
By default, the `cross-family-conditional-adv` setting is disabled. When disabled, the FortiGate will only check conditional route maps against the routing information base (RIB) of the IP address family (IPv4 or IPv6) that corresponds to the IP address family of the route map to be advertised conditionally.

For example, for an IPv6 conditional advertisement, if IPv4 conditional route maps have been configured, then the FortiGate will not meet any of these conditions because IPv4 routes will not exist in the IPv6 RIB. The same behavior applies for an IPv4 conditional advertisement, namely, that the FortiGate will not meet any configured IPv6 conditions since these routes will not exist in the IPv4 RIB. If routes do not match a conditional route map, then the condition is considered non-existent.

IPv4 and IPv6 BGP conditional advertisements using advertising and conditional route maps of the same IP address family are already supported in previous versions of FortiOS.

**NAT64 example**

In this example, the FortiGate uses NAT64 where the LAN via Router1 uses IPv6 and where Router2 is the internet gateway using IPv4.

This example assumes a pure NAT64 design with the following expectations:

- IPv4 IP pools would be announced to Internet gateway when IPv6 client subnets learned from IPv6 route.

- IPv6 virtual IP addresses (VIPs) (default = 64:ff9b::/96) would be announced to Router 1 when IPv4 default route learned from Internet gateway.

The administrator of the FortiGate has the following requirements, which are implemented using IPv4 and IPv6 conditional advertisements:

- The FortiGate needs to announce IPv4 pools for NAT translation towards the internet gateway only if the IPv6 prefix exists in the routing table.

<!-- page 766 -->

- The FortiGate needs to advertise the IPv6 address towards the LAN only if the IPv4 default route exists on the FortiGate.

The below diagram details the flow of routing advertisements:

The prefixes defined in IPv4 route map 2814 and IPv6 route map `map-281` both exist, so the FortiGate advertises the route map prefix in route-map `2224` (172.22.2.0/255.255.255.0) to its BGP neighbor 2.2.2.2.

For IPv6 neighbor 2003::2:2:2:2, the prefixes defined in IPv4 route map 2874 and IPv6 route map `map-38` both do not exist, and the `condition-type` is set to `non-exist`, so the FortiGate advertises the route map prefix in route map `map-222` (2003:172:22:1::/64) to its BGP neighbor 2003::2:2:2:2.

When the global `cross-family-conditional-adv` enabled, this is the only time the FortiGate will cross-check the address family; otherwise, it only checks the corresponding conditional map and treats the cross-family addresses as non-existent.

**To configure the conditional advertisement to BGP neighbor 2.2.2.2 and its conditional route maps:**

**1.** Configure the IPv4 prefix lists:

```
config router prefix-list
    edit "281"
        config rule
            edit 1
                set prefix 172.28.1.0 255.255.255.0
                unset ge
                unset le
            next
        end
    next
    edit "222"
        config rule
            edit 1
                set prefix 172.22.2.0 255.255.255.0
                unset ge
                unset le
            next
        end
    next
end
```

<!-- page 767 -->
**2.** Configure the IPv6 prefix list:

```
config router prefix-list6
    edit "list6-1"
        config rule
            edit 1
                set prefix6 2003:172:28:1::/64
                unset ge
                unset le
            next
        end
    next
end
```

**3.** Configure the route maps:

```
config router route-map
    edit "2814"
        config rule
            edit 1
                set match-ip-address "281"
            next
        end
    next
    edit "map-281"
        config rule
            edit 1
                set match-ip6-address "list6-1"
            next
        end
    next
    edit "2224"
        config rule
            edit 1
                set match-ip-address "222"
            next
        end
    next
end
```

<!-- page 768 -->
**To configure the conditional advertisement to BGP neighbor 2003::2.2.2.2 and its conditional route maps:**

**1.** Configure the IPv4 prefix list:

```
config router prefix-list
    edit "287"
        config rule
            edit 1
                set prefix 172.28.7.0 255.255.255.0
                unset ge
                unset le
            next
        end
    next
end
```

**2.** Configure the IPv6 prefix lists:

```
config router prefix-list6
    edit "list6-38"
        config rule
            edit 1
                set prefix6 2003:172:38:1::/64
                unset ge
                unset le
            next
        end
    next
    edit "adv-222"
        config rule
            edit 1
                set prefix6 2003:172:22:1::/64
                unset ge
                unset le
            next
        end
    next
end
```

**3.** Configure the route maps:

```
config router route-map
    edit "2874"
        config rule
            edit 1
                set match-ip-address “287”
            next
        end
    next
    edit "map-38"
        config rule
            edit 1
                set match-ip6-address "list6-38"
            next
        end
    next
    edit "map-222"
        config rule
            edit 1
                set match-ip6-address "adv-222"
            next
        end
    next
end
```

<!-- page 769 -->
**To configure the BGP settings with address family cross-checking:**

```
config router bgp
    set as 65412
    set router-id 1.1.1.1
    set ibgp-multipath enable
    set network-import-check disable
    set cluster-id 1.1.1.1
    set graceful-restart enable
    set cross-family-conditional-adv enable
    config neighbor
        edit "3.3.3.3"
            set activate6 disable
            set capability-graceful-restart enable
            set soft-reconfiguration enable
            set prefix-list-out "local-out"
            set remote-as 65412
            set route-map-out "as-prepend"
            set keep-alive-timer 30
            set holdtime-timer 90
            set update-source "loopback1"
            set route-reflector-client enable
        next
        edit "2.2.2.2"
            set advertisement-interval 5
            set activate6 disable
            set capability-graceful-restart enable
            set soft-reconfiguration enable
            set remote-as 65412
            set keep-alive-timer 34
            set holdtime-timer 90
            set update-source "loopback1"
            config conditional-advertise
                edit "2224"
                    set condition-routemap "2814" "map-281"
                next
            end
            set route-reflector-client enable
        next
        edit "2003::2:2:2:2"
            set advertisement-interval 5
            set activate disable
            set capability-graceful-restart6 enable
            set soft-reconfiguration enable
            set soft-reconfiguration6 enable
            set remote-as 65412
            set keep-alive-timer 30
            set holdtime-timer 90
            set update-source "loopback1"
            config conditional-advertise6
                edit "map-222"
                    set condition-routemap "map-38" "2874"
                    set condition-type non-exist
                next
            end
            set route-reflector-client6 enable
        next
        edit "2003::3:3:3:3"
            set advertisement-interval 5
            set activate disable
            set capability-graceful-restart6 enable
            set soft-reconfiguration6 enable
            set remote-as 65412
            set route-map-in6 "community-del777"
            set keep-alive-timer 30
            set holdtime-timer 90
            set update-source "loopback1"
        next
    end
    config network
        edit 1
            set prefix 172.27.1.0 255.255.255.0
        next
        edit 2
            set prefix 172.27.2.0 255.255.255.0
        next
        edit 3
            set prefix 172.22.2.0 255.255.255.0
        next
    end
    config network6
        edit 1
            set prefix6 2003:172:22:1::/64
        next
    end
end
```

<!-- page 770 -->
**To verify the BGP status and the BGP routing table for IPv4:**

```
# get router info bgp summary
VRF 0 BGP router identifier 1.1.1.1, local AS number 65412
BGP table version is 2
6 BGP AS-PATH entries
2 BGP community entries
Neighbor
           V
                     AS MsgRcvd MsgSent
                                          TblVer
                                                 InQ OutQ Up/Down
                                                                   State/PfxRcd
2.2.2.2
           4
                  65412
                            100
                                    148
                                               2
                                                   0
                                                        0 00:42:22
                                                                          3
3.3.3.3
           4
                  65412
                             99
                                     99
                                               2
                                                   0
                                                        0 00:42:05
                                                                          6
6.6.6.6
           4
                     20
                              0
                                      0
                                               0
                                                   0
                                                        0
                                                             never Idle (Admin)
10.100.1.1 4
                     20
                            100
                                    107
                                               2
                                                   0
                                                        0 00:43:43
                                                                          2
10.100.1.5 4
                     20
                             53
                                     57
                                               2
                                                   0
                                                        0 00:43:42
                                                                          0
Total number of neighbors 5
Condition route map:
  2814, state 1, use 3
  map-281, state 1, use 3
```

<!-- page 771 -->
**To verify the BGP status and the BGP routing table for IPv6:**

```
# get router info6 bgp summary
VRF 0 BGP router identifier 1.1.1.1, local AS number 65412
BGP table version is 3
6 BGP AS-PATH entries
2 BGP community entries
Neighbor
              V
                        AS MsgRcvd MsgSent
                                             TblVer
                                                    InQ OutQ Up/Down
                                                                      State/PfxRcd
6.6.6.6
              4
                        20
                                 0
                                         0
                                                 0
                                                      0
                                                           0
                                                                never Idle (Admin)
10.100.1.1
              4
                        20
                               100
                                       108
                                                 3
                                                      0
                                                           0 00:43:51
                                                                             0
10.100.1.5
              4
                        20
                                53
                                        57
                                                 3
                                                      0
                                                           0 00:43:50
                                                                             0
2003::2:2:2:2 4
                     65412
                                98
                                       118
                                                 3
                                                      0
                                                           0 00:42:25
                                                                             1
2003::3:3:3:3 4
                     65412
                               102
                                       100
                                                 2
                                                      0
                                                           0 00:42:20
                                                                             3
Total number of neighbors 5
Condition route map:
  map-38, state 0, use 3
  2874, state 0, use 3
```

**To verify the BGP routing table for IPv4 and confirm the conditional advertisement occurred:**

```
# get router info routing-table bgp
Routing table for VRF=0
B
        172.22.2.0/24 [200/0] via 1.1.1.1 (recursive via 172.16.203.1, agg2), 00:00:03, [1/0]
B
        172.27.1.0/24 [200/0] via 1.1.1.1 (recursive via 172.16.203.1, agg2), 00:37:30, [1/0]
B
        172.27.2.0/24 [200/0] via 1.1.1.1 (recursive via 172.16.203.1, agg2), 00:37:30, [1/0]
B
        172.27.5.0/24 [200/0] via 1.1.1.1 (recursive via 172.16.203.1, agg2), 00:37:30, [1/0]
B
        172.27.6.0/24 [200/0] via 1.1.1.1 (recursive via 172.16.203.1, agg2), 00:37:30, [1/0]
B
        172.27.7.0/24 [200/0] via 1.1.1.1 (recursive via 172.16.203.1, agg2), 00:37:30, [1/0]
B
        172.27.8.0/24 [200/0] via 1.1.1.1 (recursive via 172.16.203.1, agg2), 00:37:30, [1/0]
B
        172.29.1.0/24 [200/0] via 1.1.1.1 (recursive via 172.16.203.1, agg2), 00:37:30, [1/0]
B
        172.29.2.0/24 [200/0] via 1.1.1.1 (recursive via 172.16.203.1, agg2), 00:37:30, [1/0]
```

<!-- page 772 -->
**To verify the BGP routing table for IPv6 and confirm the conditional advertisement occurred:**

```
# get router info6 routing-table bgp
Routing table for VRF=0
B
        2003:172:22:1::/64 [200/0] via 2003::1:1:1:1 (recursive via 2003:172:16:203::1, agg2),
00:00:01, [1024/0]
B
        2003:172:28:1::/64 [200/0] via 2003::3:3:3:3 (recursive via fe80::a5b:eff:feeb:ca45,
port1), 00:37:59, [1024/0]
B
        2003:172:28:2::/64 [200/0] via 2003::3:3:3:3 (recursive via fe80::a5b:eff:feeb:ca45,
port1), 00:37:59, [1024/0]
```

**Behavior when address family cross-checking is disabled**

Using a similar BGP configuration with `cross-family-conditional-adv` disabled, note the following behavior based on the condition type.

**When the condition type is set to exist:**

```
config router bgp
       set cross-family-conditional-adv disable
       config neighbor
        edit "2.2.2.2"
            config conditional-advertise
                edit "222v4"
                    set condition-routemap "4-281" "6-281"
                    set condition-type exist
                next
            end
        next
    end
end
```

The FortiGate will only check the IPv4 RIB table to see if there is a matching IP address for each route map. Any IPv6 address under the route map will not get checked in the corresponding IPv6 RIB table, and the condition result will be non-existent. The `222v4` route map will not advertise to its neighbor because the result is non-existent, while the condition type is existent.

**When the condition type is set to non-exist:**

```
  config router bgp
        set cross-family-conditional-adv disable
        config neighbor
         edit "2003::2:2:2:2"
             config conditional-advertise6
                 edit "v6-222"
                     set condition-routemap "v6-238" "v4-287"
                     set condition-type non-exist
                 next
             end
         next
    end
end
```

<!-- page 773 -->
If the `v6-238` IPv6 prefix does not exist in the IPv6 RIB table, then the FortiGate will only check `v4-287` in the IPv6 RIB table. The FortiGate will not find it because it is an IPv4 address. Since the condition type is also `non-exist`, route `v6-222` will be advertised to its neighbor.

### Next hop self-support for VPNv4 and VPNv6 route reflectors

FortiGate now supports setting the BGP next hop attribute for VPNv4 and VPNv6 routes on route reflectors.

The `next-hop-self-rr-vpnv4` and `next-hop-self-rr-vpnv6` commands allow route reflectors to set the NEXT_ HOP attribute to the local interface address when advertising VPNv4 or VPNv6 routes. This enhancement extends the existing `next-hop-self-rr behavior` that previously applied only to IPv4 and IPv6 unicast routes.

The feature can be configured at both the BGP neighbor and neighbor group levels, providing flexibility for large-scale MPLS VPN and route reflector deployments.

```
config router bgp
    config neighbor
        edit <ip>
            set next-hop-self-rr-vpnv4 {enable | disable}
            set next-hop-self-rr-vpnv6 {enable | disable}
        next
    end
    config neighbor-group
        edit <name>
            set next-hop-self-rr-vpnv4 {enable | disable}
            set next-hop-self-rr-vpnv6 {enable | disable}
        next
    end
end
```

| **Command** | **Description** |
|---|---|
| `next-hop-self-rr-vpnv4` `{enable \| disable}` | Enable/disable setting of the next hop's address to interface's address for route-reflector VPNv4 routes. |
| `next-hop-self-rr-vpnv6` `{enable \| disable}` | Enable/disable setting of the next hop's address to interface's address for route-reflector VPNv6 routes. |

### Next hop tag-match mode

Tag-match mode can be configured to increase flexibility when controlling how BGP routes' next hops are resolved:

```
config router bgp
    set tag-resolve-mode {disable | preferred | merge | merge-all}
end
```

<!-- page 774 -->
| **Option** | **Description** |
|---|---|
| Best-match (`disable`) | Resolve the BGP route's next hops with best-matched routes. This is the default setting. |
| Tag-match (`preferred`) | Resolve the BGP route's next hops with routes that have the same tag. If there are no results, resolve the next hops with best-matched routes. |
| Tag-and-best-match (`merge`) | Merge tag-match with best-match if they are using different routes, then let shortcuts hide their parents. The results exclude the next hops of tag- match whose interfaces have appeared in best-match. |
| Tag-and-best-match-all (`merge-all`) | Merge tag-match with best-match if they are using different routes, without letting shortcuts hide their parent tunnels. The results exclude only the next hops of tag-match whose interfaces have appeared in best-match. A shortcut (child interface) appearing in best-match does not exclude its parent tunnel. |

In these examples:

- Each spoke has two IPsec tunnels to each hub, and one BGP peer on loopback interface to each hub (route-reflector).

- The loopbacks are exchanged with IKE between the spokes and hubs. They are installed as static routes that are used to provide reachability for establishing BGP neighbors.

- The summary BGP routes from the loopback IP address ranges that originated on the hubs are advertised to the spokes for resolving the BGP next hop s on the spokes.

- The spokes' PC LAN subnets are reflected by the hubs.

- Spoke_1 receives BGP routes (the LAN subnet and loopback IP summary) from Hub_1 with tag 1 and from Hub_2 with tag 2.

- SD-WAN is enabled on Spoke_1, and all of the tunnels are SD-WAN members.

### Example 1: Connection between Hub and Spoke down

If the connections between Hub_1 and Spoke_2 are down, traffic from PC_3 to PC_4 can still go through Hub_1 because of the best-match resolving on Spoke_1, but packets will be dropped on Hub_1. When tag-match is enabled on Spoke_1, the spoke will resolve the PC_4 LAN route to Hub2, and traffic will be forwarded to Hub_2 and reach its destination.

<!-- page 775 -->

**To test the tag-match mode:**

**1.** View the key routes on Spoke_1:

```
Spoke_1(root) # get router info routing-table all
C
        10.0.3.0/24 is directly connected, port4
B
        10.0.4.0/24 [200/0] via 172.31.0.66 [2] (recursive via H1_T11 tunnel 172.31.1.1),
20:09:52
              (recursive via H1_T22 tunnel 10.0.0.2), 20:09:52
              (recursive via H2_T11 tunnel 172.31.1.101), 20:09:52
              (recursive via H2_T22 tunnel 10.0.0.4), 20:09:52
B
        172.31.0.0/25 [200/0] via 172.31.0.1 (recursive via H1_T11 tunnel 172.31.1.1),
23:25:37
              (recursive via H1_T22 tunnel 10.0.0.2), 23:25:37
            [200/0] via 172.31.0.2 (recursive via H2_T11 tunnel 172.31.1.101), 23:25:37
              (recursive via H2_T22 tunnel 10.0.0.4), 23:25:37
S
        172.31.0.1/32 [15/0] via H1_T11 tunnel 172.31.1.1, [1/0]
            [15/0] via H1_T22 tunnel 10.0.0.2, [1/0]
S
        172.31.0.2/32 [15/0] via H2_T11 tunnel 172.31.1.101, [1/0]
            [15/0] via H2_T22 tunnel 10.0.0.4, [1/0]
C
        172.31.0.65/32 is directly connected, Loopback0
...
```

172.31.0.0/25 is the loopback IP summary originated by both Hub_1 and Hub_2. The next hop of the PC_4 LAN route is resolved to Hub_1 (H1_T11, H1_T22) and Hub_2 (H2_T11, H2_T22) based on the loopback IP summary route. **2.** When connections between Spoke_2 and Hub_1 fails due to the BGP neighbor, tunnels, or physical ports going down, the PC_4 LAN route can be still resolved to Hub_1 and Hub_2 because the loopback IP summary can still be received from both Hub_1 and Hub_2:

```
Spoke_1(root) # get router info routing-table all
C
        10.0.3.0/24 is directly connected, port4
B
        10.0.4.0/24 [200/0] via 172.31.0.66 (recursive via H1_T11 tunnel 172.31.1.1), 00:03:06
              (recursive via H1_T22 tunnel 10.0.0.2), 00:03:06
              (recursive via H2_T11 tunnel 172.31.1.101), 00:03:06
              (recursive via H2_T22 tunnel 10.0.0.4), 00:03:06
B
        172.31.0.0/25 [200/0] via 172.31.0.1 (recursive via H1_T11 tunnel 172.31.1.1),
23:55:34
              (recursive via H1_T22 tunnel 10.0.0.2), 23:55:34
            [200/0] via 172.31.0.2 (recursive via H2_T11 tunnel 172.31.1.101), 23:55:34
              (recursive via H2_T22 tunnel 10.0.0.4), 23:55:34
...
```

**3.** If traffic sent from PC_3 to PC_4 goes through Hub_1, packets are dropped because there is no PC_4 LAN route on Hub_1:

```
Spoke_1 (root) # diagnose sniffer packet any 'host 10.0.4.2' 4
interfaces=[any]
filters=[host 10.0.4.2]
11.261264 port4 in 10.0.3.2 -> 10.0.4.2: icmp: echo request
11.261349 H1_T11 out 10.0.3.2 -> 10.0.4.2: icmp: echo request
12.260268 port4 in 10.0.3.2 -> 10.0.4.2: icmp: echo request
12.260291 H1_T11 out 10.0.3.2 -> 10.0.4.2: icmp: echo request
Hub_1 (root) #
                diagnose sniffer packet any 'host 10.0.4.2' 4
interfaces=[any]
filters=[host 10.0.4.2]
6.966064 EDGE_T1 in 10.0.3.2 -> 10.0.4.2: icmp: echo request
7.965012 EDGE_T1 in 10.0.3.2 -> 10.0.4.2: icmp: echo request
```

<!-- page 776 -->
**4.** If the tag-match mode is set to tag-match (`preferred`) on Spoke_1, then the PC_4 LAN route can only be resolved to Hub_2 because of tag-match checking:

```
Spoke_1(root) # get router info routing-table all
C
        10.0.3.0/24 is directly connected, port4
B
        10.0.4.0/24 [200/0] via 172.31.0.66 tag 2 (recursive via H2_T11 tunnel 172.31.1.101),
00:02:35
              (recursive via H2_T22 tunnel 10.0.0.4), 00:02:35
B
        172.31.0.0/25 [200/0] via 172.31.0.1 tag 1 (recursive via H1_T11 tunnel 172.31.1.1),
03:18:41
              (recursive via H1_T22 tunnel 10.0.0.2), 03:18:41
            [200/0] via 172.31.0.2 tag 2 (recursive via H2_T11 tunnel 172.31.1.101), 03:18:41
              (recursive via H2_T22 tunnel 10.0.0.4), 03:18:41
...
Spoke_1 (root) # get router info routing-table details 10.0.4.0/24
Routing table for VRF=0
Routing entry for 10.0.4.0/24
  Known via "bgp", distance 200, metric 0, best
  Last update 00:01:11 ago
  * 172.31.0.66, tag 2 (recursive via H2_T11 tunnel 172.31.1.101), tag-match
              (recursive via H2_T22 tunnel 10.0.0.4), tag-match
```

**5.** If traffic is again sent from PC_3 to PC_4, it will go through Hub_2 and reach the destination:

```
Spoke_1 (root) # diagnose sniffer packet any 'host 10.0.4.2' 4
interfaces=[any]
filters=[host 10.0.4.2]
7.216948 port4 in 10.0.3.2 -> 10.0.4.2: icmp: echo request
7.217035 H2_T11 out 10.0.3.2 -> 10.0.4.2: icmp: echo request
7.217682 H2_T11 in 10.0.4.2 -> 10.0.3.2: icmp: echo reply
7.217729 port4 out 10.0.4.2 -> 10.0.3.2: icmp: echo reply
```

### Example 2: SD-WAN failover when shortcut down

After the shortcut from Spoke_1 to Spoke_2 is established, Spoke_1 will only resolve the PC_4 LAN route to the shortcut, because of best-match resolving, prohibiting SD-WAN failover. When tag-and-best-match is enabled on Spoke_1, the spoke can resolve the PC_4 LAN route to the shortcut and to other alternative tunnels, allowing SD-WAN failover.

<!-- page 777 -->

**To test the tag-and-best-match mode:**

**1.** Unset `tag-resolve-mode` and resume the connections between Spoke_2 and Hub_1. The routing table on Spoke_1 changes to the initial state:

```
Spoke_1(root) # get router info routing-table all
C
        10.0.3.0/24 is directly connected, port4
B
        10.0.4.0/24 [200/0] via 172.31.0.66 [2] (recursive via H1_T11 tunnel 172.31.1.1),
00:01:54
              (recursive via H1_T22 tunnel 10.0.0.2), 00:01:54
              (recursive via H2_T11 tunnel 172.31.1.101), 00:01:54
              (recursive via H2_T22 tunnel 10.0.0.4), 00:01:54
B
        172.31.0.0/25 [200/0] via 172.31.0.1 (recursive via H1_T11 tunnel 172.31.1.1),
03:30:35
              (recursive via H1_T22 tunnel 10.0.0.2), 03:30:35
            [200/0] via 172.31.0.2 (recursive via H2_T11 tunnel 172.31.1.101), 03:30:35
              (recursive via H2_T22 tunnel 10.0.0.4), 03:30:35
S
        172.31.0.1/32 [15/0] via H1_T11 tunnel 172.31.1.1, [1/0]
            [15/0] via H1_T22 tunnel 10.0.0.2, [1/0]
S
        172.31.0.2/32 [15/0] via H2_T11 tunnel 172.31.1.101, [1/0]
            [15/0] via H2_T22 tunnel 10.0.0.4, [1/0]
C
        172.31.0.65/32 is directly connected, Loopback0
...
```

**2.** Send traffic from PC_3 to PC_4. The shortcut from Spoke_1 o Spoke_2 is established. The PC_4 LAN route is only resolved to the shortcut because of best-match resolving. If the shortcut is out of SLA, then the traffic cannot switch over to another, alternative tunnel.

```
Spoke_1 (root) # get router info routing-table all
C
        10.0.3.0/24 is directly connected, port4
B
        10.0.4.0/24 [200/0] via 172.31.0.66 [2] (recursive via H1_T11_0 tunnel 10.0.0.40),
00:09:22
B
        172.31.0.0/25 [200/0] via 172.31.0.1 (recursive via H1_T11 tunnel 172.31.1.1),
03:40:12
              (recursive via H1_T22 tunnel 10.0.0.2), 03:40:12
            [200/0] via 172.31.0.2 (recursive via H2_T11 tunnel 172.31.1.101), 03:40:12
              (recursive via H2_T22 tunnel 10.0.0.4), 03:40:12
S
        172.31.0.1/32 [15/0] via H1_T11 tunnel 172.31.1.1, [1/0]
            [15/0] via H1_T22 tunnel 10.0.0.2, [1/0]
S
        172.31.0.2/32 [15/0] via H2_T11 tunnel 172.31.1.101, [1/0]
            [15/0] via H2_T22 tunnel 10.0.0.4, [1/0]
C
        172.31.0.65/32 is directly connected, Loopback0
S
        172.31.0.66/32 [15/0] via H1_T11_0 tunnel 10.0.0.40, [1/0]
...
```

**3.** If the tag-match mode is set to tag-and-best-match (`merge`) on Spoke_1, then the PC_4 LAN route is resolved to the `H1_T11_0` shortcut based on best-match resolving, and to `H1_T11, H1_T22, H2_T11, H2_` `T22` based on tag-match resolving. It is then resolved to `H1_T11, H1_T22, H2_T11, H2_T22` after letting the shortcut hide its parent tunnel.

<!-- page 778 -->

```
Spoke_1 (root) # get router info routing-table all
C
        10.0.3.0/24 is directly connected, port4
B
        10.0.4.0/24 [200/0] via 172.31.0.66 tag 1 (recursive via H1_T11_0 tunnel 10.0.0.40),
00:07:36
              (recursive via H1_T22 tunnel 10.0.0.2), 00:07:36
            [200/0] via 172.31.0.66 tag 2 (recursive via H1_T11_0 tunnel 10.0.0.40), 00:07:36
              (recursive via H2_T11 tunnel 172.31.1.101), 00:07:36
              (recursive via H2_T22 tunnel 10.0.0.4), 00:07:36
B
        172.31.0.0/25 [200/0] via 172.31.0.1 tag 1 (recursive via H1_T11 tunnel 172.31.1.1),
03:48:26
              (recursive via H1_T22 tunnel 10.0.0.2), 03:48:26
            [200/0] via 172.31.0.2 tag 2 (recursive via H2_T11 tunnel 172.31.1.101), 03:48:26
              (recursive via H2_T22 tunnel 10.0.0.4), 03:48:26
S
        172.31.0.1/32 [15/0] via H1_T11 tunnel 172.31.1.1, [1/0]
            [15/0] via H1_T22 tunnel 10.0.0.2, [1/0]
S
        172.31.0.2/32 [15/0] via H2_T11 tunnel 172.31.1.101, [1/0]
            [15/0] via H2_T22 tunnel 10.0.0.4, [1/0]
C
        172.31.0.65/32 is directly connected, Loopback0
S
        172.31.0.66/32 [15/0] via H1_T11_0 tunnel 10.0.0.40, [1/0]
...
Spoke_1 (root) # get router info routing-table details 10.0.4.0/24
Routing table for VRF=0
Routing entry for 10.0.4.0/24
  Known via "bgp", distance 200, metric 0, best
  Last update 00:01:02 ago
  * 172.31.0.66, tag 1 (recursive via H1_T11_0 tunnel 10.0.0.42), best-match
              (recursive via H1_T22 tunnel 10.0.0.2), tag-match
  * 172.31.0.66, tag 2 (recursive via H1_T11_0 tunnel 10.0.0.42), best-match
              (recursive via H2_T11 tunnel 172.31.1.101), tag-match
              (recursive via H2_T22 tunnel 10.0.0.4), tag-match
```

**4.** If the `H1_T11_0` shortcut goes out of SLA, traffic will switch to tunnel `H1_T22` and shortcut `H1_T22_0` is triggered. The PC_4 LAN route is resolved to `H1_T11, H1_T22, H2_T11, H2_T22`.

```
Spoke_1 (root) # get router info routing-table all
C
        10.0.3.0/24 is directly connected, port4
B
        10.0.4.0/24 [200/0] via 172.31.0.66 tag 1 (recursive via H1_T11_0 tunnel 10.0.0.40),
00:18:50
              (recursive via H1_T22_0 tunnel 10.0.0.41), 00:18:50
            [200/0] via 172.31.0.66 tag 2 (recursive via H1_T11_0 tunnel 10.0.0.40), 00:18:50
              (recursive via H1_T22_0 tunnel 10.0.0.41), 00:18:50
              (recursive via H2_T11 tunnel 172.31.1.101), 00:18:50
              (recursive via H2_T22 tunnel 10.0.0.4), 00:18:50
B
        172.31.0.0/25 [200/0] via 172.31.0.1 tag 1 (recursive via H1_T11 tunnel 172.31.1.1),
03:59:40
              (recursive via H1_T22 tunnel 10.0.0.2), 03:59:40
            [200/0] via 172.31.0.2 tag 2 (recursive via H2_T11 tunnel 172.31.1.101), 03:59:40
              (recursive via H2_T22 tunnel 10.0.0.4), 03:59:40
S
        172.31.0.1/32 [15/0] via H1_T11 tunnel 172.31.1.1, [1/0]
            [15/0] via H1_T22 tunnel 10.0.0.2, [1/0]
S
        172.31.0.2/32 [15/0] via H2_T11 tunnel 172.31.1.101, [1/0]
            [15/0] via H2_T22 tunnel 10.0.0.4, [1/0]
C
        172.31.0.65/32 is directly connected, Loopback0
S
        172.31.0.66/32 [15/0] via H1_T11_0 tunnel 10.0.0.40, [1/0]
            [15/0] via H1_T22_0 tunnel 10.0.0.41, [1/0]
...
Spoke_1 (root) # get router info routing-table details 10.0.4.0/24
Routing table for VRF=0
Routing entry for 10.0.4.0/24
  Known via "bgp", distance 200, metric 0, best
  Last update 00:06:40 ago
  * 172.31.0.66, tag 1 (recursive via H1_T11_0 tunnel 10.0.0.42), best-match
              (recursive via H1_T22_0 tunnel 10.0.0.43), best-match
  * 172.31.0.66, tag 2 (recursive via H1_T11_0 tunnel 10.0.0.42), best-match
              (recursive via H1_T22_0 tunnel 10.0.0.43), best-match
              (recursive via H2_T11 tunnel 172.31.1.101), tag-match
              (recursive via H2_T22 tunnel 10.0.0.4), tag-match
Spoke_1(root) # diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x200 use-shortcut-sla
  Gen(22), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(sla), sla-compare-order
  Member sub interface(4):
    1: seq_num(1), interface(H1_T11):
       1: H1_T11_0(93)
    3: seq_num(4), interface(H1_T22):
       1: H1_T22_0(94)
  Members(4):
    1: Seq_num(1 H1_T11), alive, sla(0x1), gid(0), cfg_order(0), cost(0), selected
    2: Seq_num(4 H1_T22_0), alive, sla(0x1), gid(0), cfg_order(3), cost(0), selected
    3: Seq_num(4 H1_T22), alive, sla(0x1), gid(0), cfg_order(3), cost(0), selected
    4: Seq_num(1 H1_T11_0), alive, sla(0x0), gid(0), cfg_order(0), cost(0), selected
  Src address(1):
        10.0.0.0-10.255.255.255
  Dst address(1):
        10.0.0.0-10.255.255.255
Service(2): Address Mode(IPV4) flags=0x200 use-shortcut-sla
  Gen(10), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(sla), sla-compare-order
  Members(2):
    1: Seq_num(6 H2_T11), alive, sla(0x1), gid(0), cfg_order(0), cost(0), selected
    2: Seq_num(9 H2_T22), alive, sla(0x1), gid(0), cfg_order(3), cost(0), selected
  Src address(1):
        10.0.0.0-10.255.255.255
  Dst address(1):
        10.0.0.0-10.255.255.255
```

<!-- page 780 -->
### Example 3: Tag-and-best-match-all (merge-all) — keeping the hub path after a shortcut is established

```
Spoke1 ------------- HUB ========= Spoke2
```

- Spoke1 has one underlay (INET) to the hub.

- Spoke2 has two underlays (INET and MPLS) to the hub.

- Once an ADVPN shortcut is established between Spoke1 and Spoke2 over INET, Spoke1's route to Spoke2 uses the shortcut only.

- With `merge`, Spoke2's route back to Spoke1 can still go via MPLS to HUB (because Spoke2 has a second underlay). When that reply arrives at Spoke1, Spoke1 has already excluded its path via HUB (the parent of the INET shortcut) and drops the packet with an RPF failure.

- With `merge-all`, Spoke1 keeps its path via HUB alongside the shortcut, so the reply is accepted. SD-WAN still prefers/uses the shortcut when appropriate.

| **Tunnel** | **Role** | **Tunnel address** |
|---|---|---|
| `vd2-1` | Underlay member interface (parent) | 11.1.1.11 |
| `vd2-1_0` | ADVPN shortcut, child of `vd2-1` | 13.1.1.3 |

The BGP peer advertises `33.1.1.0/24` (tag 100) via next-hop `10.200.1.101`, reachable over `vd2-1`.

For a routing table with `tag-resolve-mode merge`, the shortcut `vd2-1_0` hides its parent `vd2-1`, and only the shortcut remains, for VRF=1:

```
# get router info routing-table bgp
Routing table for VRF=1
B
      33.1.1.0/24 [200/0] via 10.200.1.101 tag 100 (recursive via vd2-1_0 tunnel 13.1.1.3),
00:56:11, [1/0]
```

For a routing table with `tag-resolve-mode merge-all`, the parent tunnel `vd2-1` is no longer hidden by its shortcut, and reappears alongside it:

```
# get router info routing-table bgp
Routing table for VRF=1
B
      33.1.1.0/24 [200/0] via 10.200.1.101 tag 100 (recursive via vd2-1_0 tunnel 13.1.1.3),
00:56:39
                                                  (recursive via vd2-1 tunnel 11.1.1.11),
00:56:39, [1/0]
```

### Next hop recursive resolution using other BGP routes

By default, BGP routes are not considered when a BGP next hop requires recursive resolution. They are considered when `recursive-next-hop` is enabled. Recursive resolution will resolve to one level.

**To consider BGP routes for recursive resolution of next hops:**

```
config router bgp
    set recursive-next-hop enable
end
```

<!-- page 781 -->
### Example

**To see the change in the routing table when the option is enabled:**

**1.** Check the BGP routing table:

```
# get router info routing-table bgp
Routing table for VRF=0
B
        10.100.1.4/30 [200/0] via 10.100.1.14 (recursive is directly connected, R560),
00:02:06
```

**2.** Enable BGP routes for recursive resolution of next hops:

```
config router bgp
    set recursive-next-hop enable
end
```

**3.** Check the BGP routing table again:

```
# get router info routing-table bgp
Routing table for VRF=0
B
        10.100.1.4/30 [200/0] via 10.100.1.14 (recursive is directly connected, R560),
00:02:15
B
        172.16.203.0/24 [200/0] via 10.100.1.6 (recursive via 10.100.1.14, R560), 00:00:06
```

The second BGP route's next hop is now recursively resolved by another BGP route.

### Next hop recursive resolution using ECMP routes

When there are multiple ECMP routes to a BGP next hop, all of them are considered for the next hop recursive resolution. This ensures that the outgoing traffic can be load balanced.

To support multipath, either EGBP or IGBP multipath must be enabled:

```
config router bgp
    set ebgp-multipath enable
    set ibgp-multipath enable
end
```

<!-- page 782 -->
In this example, there are two static routes. The FortiGate has learned two BGP routes from Router 1 that have the same next hop at 10.100.100.1. The next hop is resolved by the two static routes.

**To verify that the routes are added to the BGP routing table:**

**1.** Check the two static routes:

```
# get router info routing-table static
Routing table for VRF=0
S
        10.100.100.0/24 [10/0] via 172.16.200.55, port9
                        [10/0] via 172.16.203.2, agg1
```

**2.** Confirm that both routes are in the BGP routing table:

```
# get router info routing-table bgp
Routing table for VRF=0
B
        10.100.10.0/24 [20/200] via 10.100.100.1 (recursive via 172.16.200.55, port9),
00:00:07
                                                (recursive via 172.16.203.2, agg1), 00:00:07
B
        10.100.11.0/24 [20/200] via 10.100.100.1 (recursive via 172.16.200.55, port9),
00:00:07
                                                (recursive via 172.16.203.2, agg1), 00:00:07
```

### Next hop recursive resolution using IPv6 prefix with on-link flag from route aggregation

When a FortiGate is acting as an IPv4 BGP neighbor and using stateful DHCPv6, it learns BGP routes with the IPv6 next hop belonging to an on-link prefix that is advertised through route aggregation (RA).

By default, the administrative distance for routes learned from the kernel is 255, and the routes do not interfere with the current route selection. To make the RA route usable by BGP, the distance must be set to less than 255 using the new `kernel-route-distance` command.

```
config router setting
    set kernel-route-distance <0-255>
end
```

If there are other user space routes with the same prefix, the best route is selected based on the distance.

<!-- page 783 -->

**To check the effect of changing the administrative distance:**

**1.** Configure FGT_A:

```
config system interface
    edit "agg1"
        set vdom "root"
        set ip 172.16.203.1 255.255.255.0
        set allowaccess ping https http
        set type aggregate
        set member "port4"
        set alias "To_FGT_B_agg1"
        set lldp-transmission enable
        set snmp-index 40
        config ipv6
            set ip6-mode dhcp
            set ip6-allowaccess ping
        end
    next
end
```

**2.** Configure FGT_B (RA):

```
config system interface
    edit "agg2"
        set vdom "root"
        set ip 172.16.203.2 255.255.255.0
        set allowaccess ping https http
        set bfd disable
        set type aggregate
        set member "port4"
        set alias "To_FGT_A_agg1"
        set lldp-transmission enable
        set snmp-index 28
        config ipv6
            set ip6-address 2001:4::133/64
            set ip6-allowaccess ping
            set ip6-send-adv enable
            set ip6-manage-flag enable
            set ip6-other-flag enable
            set ip6-max-interval 10
            set ip6-min-interval 5
            config ip6-prefix-list
                edit 2001:4::/64
                next
            end
        end
    next
end
config system dhcp6 server
    edit 1
        set subnet 2001:4::/64
        set interface "agg2"
        config ip-range
            edit 1
                set start-ip 2001:4::11
                set end-ip 2001:4::20
            next
        end
    next
end
```

<!-- page 784 -->
**3.** By default, the learned kernel route has a distance of 255 and does not interfere with the current route selection:

```
FGT_A (root)# get router info6 routing-table database
IPv6 Routing Table
Codes: K - kernel route, C - connected, S - static, R - RIP, O - OSPF,
       IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2
       i - IS-IS, B - BGP, V - BGP VPNv6
       > - selected route, * - FIB route, p - stale info
Timers: Uptime
Routing table for VRF=0
K
     *
        ::/0 via fe80::96f3:92ff:fe15:f7b, agg1, 00:00:20
C
     *> ::1/128 via ::, root, 00:03:33
O
        2000::1:1:1:1/128 [110/0] via ::, loopback1 inactive, 00:03:32, [1024/0]
C
     *> 2000::1:1:1:1/128 via ::, loopback1, 00:03:33
O
     *> 2000::2:2:2:2/128 [110/100] via fe80::96f3:92ff:fe15:f7b, agg1, 00:02:16, [1024/0]
O
     *> 2000::3:3:3:3/128 [110/100] via fe80::6d5:90ff:fedb:e538, port1, 00:02:35, [1024/0]
O IA *> 2000::4:4:4:4/128 [110/1100] via fe80::96f3:92ff:fe15:f7b, agg1, 00:02:16, [1024/0]
C
     *> 2000:10:100:1::/126 via ::, R150, 00:03:33
O
        2000:10:100:1::4/126 [110/10000] via ::, R160, 00:03:32, [1024/0]
C
     *> 2000:10:100:1::4/126 via ::, R160, 00:03:33
R
     *> 2000:10:101:1::/64 [120/2] via fe80::3cd3:7cff:fed5:39, R150, 00:03:31, [1024/0]
S
     *> 2000:10:101:2::/64 [10/0] via ::, Null, 00:03:33, [1024/0]
S
     *> 2000:10:101:3::/64 [10/0] via ::, Null, 00:03:33, [1024/0]
S
     *> 2000:10:102:1::/64 [10/0] via ::, Null, 00:03:33, [1024/0]
S
     *> 2000:10:103:1::/64 [10/0] via ::, Null, 00:03:33, [1024/0]
S
     *> 2000:10:104:1::/64 [10/0] via ::, Null, 00:03:33, [1024/0]
O
     *> 2000:172:16::/48 [110/0] via ::, Null, 00:03:31, [1024/0]
O
        2000:172:16:200::/64 [110/100] via ::, port1, 00:03:32, [1024/0]
C
     *> 2000:172:16:200::/64 via ::, port1, 00:03:33
O E2 *> 2000:172:16:201::/64 [110/10] via fe80::96f3:92ff:fe15:f7b, agg1, 00:02:16, [1024/0]
O E2
        2000:172:16:204::/64 [110/10] via fe80::96f3:92ff:fe15:f7b, agg1, 00:02:16, [1024/0]
S
     *> 2000:172:16:204::/64 [10/0] via 2000:172:16:200::4, port1, 00:03:33, [1024/0]
      >
                             [10/0] via 2000:172:16:203::2, agg1 inactive, 00:03:33, [1024/0]
     *>
                             [10/0] via 2000:172:16:206::2, vlan100, 00:03:33, [1024/0]
C
     *> 2000:172:16:206::/64 via ::, vlan100, 00:03:33
O
        2000:172:16:207::/64 [110/10000] via ::, GRE_1, 00:03:32, [1024/0]
C
     *> 2000:172:16:207::/64 via ::, GRE_1, 00:03:33
S
     *> 2000:172:16:209::/64 [5/0] via to_FG_B_root tunnel ::172.16.206.2, 00:03:33, [1/0]
C
     *> 2000:172:16:209::1/128 via ::, to_FG_B_root, 00:03:33
R
     *> 2000:172:16:209::2/128 [120/2] via fe80::96f3:92ff:fe15:f7b, vlan100, 00:03:10,
[1024/0]
R
     *> 2000:172:16:210::/64 [120/2] via fe80::96f3:92ff:fe15:f7b, vlan100, 00:03:10, [1024/0]
C
     *> 2000:172:16:211::/64 via ::, sit_A_D, 00:03:33
B
     *> 2000:172:27:1::/64 [200/0] via 2000::2:2:2:2 (recursive via fe80::96f3:92ff:fe15:f7b,
agg1), 00:01:25, [1024/0]
K
     *
        2001:4::/64 via ::, agg1, 00:00:20
O
     *> 2001:4::/64 [110/100] via ::, agg1, 00:00:24, [1024/0]
FGT_A (root)# get router info6 routing-table kernel
No route available
```

<!-- page 785 -->
**4.** Change the distance to 254:

```
FGT_A (root)# config router setting
    set kernel-route-distance 254
end
```

**5.** Now there is a kernel route:

```
FGT_A (root)# get router info6 routing-table kernel
Routing table for VRF=0
K*
        ::/0 [254/1024] via fe80::96f3:92ff:fe15:f7b, agg1, 00:01:04
...
```

### Graceful BGP shutdown

In this enhancement, FortiGate adds support for graceful BGP shutdown (RFC 8326) to allow controlled and orderly shutdown of BGP sessions. This ensures peers have time to adjust to the change and lower the local preferences of the routes associated with the graceful shutdown community and prefix.

### CLI syntax

The following commands can be used to configure graceful BGP shutdown for the initiator and receiver. These settings will persist after a reboot.

```
config router bgp
    config neighbor
        edit <IP address>
            set shutdown {enable | disable | graceful | graceful-soft}
            set graceful-shutdown-community <community>
            set graceful-shutdown-local-preference <local preference>
            set graceful-shutdown-delay <delay>
        next
    end
end
```

<!-- page 786 -->
| **Command** | **Description** |
|---|---|
| `shutdown {enable \| disable \|` `graceful \| graceful-` `soft}` | • `graceful`: on the graceful BGP shutdown initiator, put the device into graceful shutdown mode. BGP sessions with peers will be closed once delay is reached. • `graceful-soft`: on the graceful BGP shutdown initiator, put the device into graceful-soft shutdown mode. BGP sessions will not be closed. Instead, after the delay is reached, the local-preference in peers will be reverted to original values. This setting should only be applied to the initiator. |
| `graceful-shutdown-community` `<community>` | As the initiator, specify the community in which to advertise the graceful shutdown. As the receiver, apply the `graceful-shutdown-community` to the graceful shutdown initiator’s routes and perform action on the local preference of those routes. This setting is required for both the initiator and receiver. |
| `graceful-shutdown-local-` `preference <local` `preference>` | The receiver lowers the local preference of routes tagged by the `graceful-` `shutdown-community` to the defined <local preference>. |
| `graceful-shutdown-delay` `<delay>` | After the <delay> period in seconds, initiator performs the actions for either `graceful` shutdown or `graceful-soft` shutdown. If set to `0`, then FortiGate will stay in shutdown mode until manually canceled or stopped. |

If administrators want to apply a one-time graceful BGP shutdown that does not persist through a reboot, use the following commands:

| **Command** | **Description** |
|---|---|
| `execute router clear bgp all gshut [soft \|` `cancel] [delay <60-36000>]` | On the initiator, initiate graceful shutdown on all routes. • `soft`: optionally perform a graceful-soft shutdown. • `cancel`: cancel a previously initiated shutdown. • `delay`: specify the delay timer in seconds for the shutdown. If no delay is specified, the timer is indefinite and shutdown does not occur. |
| `execute router clear bgp ip <IP/IPv6 address>` `gshut [soft \| cancel] [delay <60-36000>]` | On the initiator, initiate graceful shutdown on specific routes based on the IP <IP/IPv6 address>. |
| `execute router clear bgp as <AS number> gshut` `[soft \| cancel] [delay <60-36000>]` | On the initiator, initiate graceful shutdown on specific routes based on the AS <AS number>. |
| `execute router clear bgp group <group name>` `gshut [soft \| cancel] [delay <60-36000>]` | On the initiator, initiate graceful shutdown on specific routes based on the group <group name>. |

In addition, the default community `gshut` is added to:

<!-- page 787 -->

- router.community-list.rule.match

- router.route-map.rule.set-community

### Examples

In the following examples, two FortiGates have established BGP adjacencies.

FGTA needs to be shut down for maintenance. To pre-emptively inform its peer (FGTB), FGTA uses graceful BGP shutdown to announce the shutdown and apply the gshut community to its routes. This allows FGTB to set all routes learned from FGTA to community gshut and lower the local-preference for those routes.

**Example 1: Apply graceful BGP shutdown using persistent configs**

On FGTB, the graceful BGP shutdown receiver, apply the following BGP configuration:

```
config router bgp
    set as 65412
    set router-id 2.2.2.2
    set network-import-check disable
    config neighbor
        edit "1.1.1.1"
            set advertisement-interval 5
            set activate6 disable
            set capability-graceful-restart enable
            set ebgp-enforce-multihop enable
            set next-hop-self enable
            set soft-reconfiguration enable
            set remote-as 65412
            set keep-alive-timer 30
            set holdtime-timer 90
            set update-source "loopback1"
            set graceful-shutdown-community "gshut"
            set graceful-shutdown-local-preference 27
        next
    end
end
```

On FGTA, the graceful BGP shutdown initiator, apply the following BGP configuration:

```
config router bgp
    set as 65412
    set router-id 1.1.1.1
    set graceful-restart enable
    config neighbor
        edit "2.2.2.2"
            set advertisement-interval 5
            set activate6 disable
            set capability-graceful-restart enable
            set ebgp-enforce-multihop enable
            set next-hop-self enable
            set shutdown graceful
            set soft-reconfiguration enable
            set remote-as 65412
            set keep-alive-timer 30
            set holdtime-timer 90
            set update-source "loopback1"
            set graceful-shutdown-community "gshut"
            set graceful-shutdown-local-preference 221
            set graceful-shutdown-delay 60
        next
    end
end
```

<!-- page 788 -->
Once graceful shutdown mode is enabled on FGTA, it will notify FGTB of the shutdown by advertising the gshut community.

On FGTA:

```
# get router info bgp summary
VRF 0 BGP router identifier 1.1.1.1, local AS number 65412
BGP table version is 5
1 BGP AS-PATH entries
1 BGP community entries
Neighbor V
                   AS MsgRcvd MsgSent
                                        TblVer
                                                InQ OutQ Up/Down
                                                                 State/PfxRcd
2.2.2.2
         4
                65412
                          444
                                  464
                                             5
                                                 0
                                                      0 00:00:54
                                                                        3 (In gshut)
Total number of neighbors 1
```

FGTB’s learned routes will change community and apply the configured local-preference of 27:

```
# get router info bgp network 172.16.207.2/32
VRF 0 BGP routing table entry for 172.16.207.2/32
Paths: (1 available, best #1, table Default-IP-Routing-Table, graceful shutdown)
  Not advertised to any peer
  Original VRF 0
  Local
    1.1.1.1 from 1.1.1.1 (1.1.1.1)
      Origin incomplete distance 200 metric 0, localpref 27, valid, internal, best
      Community: gshut
      Advertised Path ID: 1
      Last update: Fri Sep 26 15:20:23 2025
```

After the configured `graceful-shutdown-delay` expires, FGTA will close the BGP session with FGTB.

On FGTA:

```
# get router info bgp summary
VRF 0 BGP router identifier 1.1.1.1, local AS number 65412
BGP table version is 6
1 BGP AS-PATH entries
1 BGP community entries
Neighbor V
                   AS MsgRcvd MsgSent
                                        TblVer
                                                InQ OutQ Up/Down
                                                                 State/PfxRcd
2.2.2.2
         4
                65412
                          445
                                  467
                                             0
                                                 0
                                                      0
                                                           never Idle
                                                                             (In gshut)
```

<!-- page 789 -->
As FGTB in this example does not have any other paths, all learned routes to 172.16.207.2/32 from FGTA have disappeared.

On FGTB:

```
# get router info bgp network 172.16.207.2/32
% Network not in table
```

**Example 2: Apply one-time graceful BGP shutdown using execute commands**

On FGTA, use similar BGP settings as in Example 1:

```
config router bgp
    set as 65412
    set router-id 1.1.1.1
    set graceful-restart enable
    config neighbor
        edit "2.2.2.2"
            set graceful-shutdown-community "gshut"
            set graceful-shutdown-local-preference 221
            set graceful-shutdown-delay 0
        next
    end
end
```

`graceful-shutdown-delay` does not need to be configured.

On FGTB, use the same BGP settings as in Example 1:

```
config router bgp
    set as 65412
    set router-id 2.2.2.2
    set network-import-check disable
    config neighbor
        edit "1.1.1.1"
            set graceful-shutdown-community "gshut"
            set graceful-shutdown-local-preference 27
        next
    end
end
```

Initiate the one-time graceful shutdown from FGTA with a delay of 60 seconds:

```
# execute router clear bgp ip 2.2.2.2 gshut delay 60
```

Once graceful shutdown mode is enabled on FGTA, it will notify FGTB of the shutdown by advertising the gshut community.

On FGTA:

<!-- page 790 -->

```
# get router info bgp summary
VRF 0 BGP router identifier 1.1.1.1, local AS number 65412
BGP table version is 5
1 BGP AS-PATH entries
1 BGP community entries
Neighbor V
                   AS MsgRcvd MsgSent
                                        TblVer
                                                InQ OutQ Up/Down
                                                                 State/PfxRcd
2.2.2.2
         4
                65412
                          444
                                  464
                                             5
                                                 0
                                                      0 00:00:52
                                                                        3 (In gshut)
Total number of neighbors 1
```

FGTB’s learned routes will change community and apply the configured local-preference of 27 as in Example 1. After 60 seconds, BGP session will be terminated and routes from FGTA will be removed from FGTB.

**Example 3: Apply graceful-soft BGP shutdown using persistent configs**

Instead of completely shutting down BGP on the initiator, apply graceful-soft so that after the delay timeout, BGP reverts to normal behavior. BGP graceful shutdown receiver reverts the local-preferences of its routes.

On FGTB, the graceful BGP shutdown receiver, apply the same BGP configurations as Example 1.

On FGTA, the graceful-soft BGP shutdown initiator, apply the following BGP configurations:

```
config router bgp
    set as 65412
    set router-id 1.1.1.1
    set bestpath-cmp-routerid enable
    set ibgp-multipath enable
    set cluster-id 1.1.1.1
    set graceful-restart enable
    config neighbor
        edit "2.2.2.2"
            set advertisement-interval 5
            set activate6 disable
            set capability-graceful-restart enable
            set ebgp-enforce-multihop enable
            set next-hop-self enable
            set shutdown graceful-soft
            set soft-reconfiguration enable
            set remote-as 65412
            set keep-alive-timer 30
            set holdtime-timer 90
            set update-source "loopback1"
            set graceful-shutdown-community "gshut"
            set graceful-shutdown-local-preference 221
            set graceful-shutdown-delay 300
        next
    end
end
```

Once graceful shutdown mode is enabled on FGTA, it will notify FGTB of the shutdown by advertising the gshut community:

<!-- page 791 -->

```
# get router info bgp summary
VRF 0 BGP router identifier 1.1.1.1, local AS number 65412
BGP table version is 12
1 BGP AS-PATH entries
1 BGP community entries
Neighbor V
                   AS MsgRcvd MsgSent
                                        TblVer
                                                InQ OutQ Up/Down
                                                                 State/PfxRcd
2.2.2.2
         4
                65412
                          599
                                  643
                                            12
                                                 0
                                                      0 00:00:58
                                                                        3 (In gshut)
Total number of neighbors 1
# get router info bgp neighbors | grep shut
 In graceful shut down , will go back to normal in 221 seconds
```

FGTB’s learned routes will change community and apply the configured local-preference of 27:

```
# get router info bgp network 172.16.207.2/32
VRF 0 BGP routing table entry for 172.16.207.2/32
Paths: (1 available, best #1, table Default-IP-Routing-Table, graceful shutdown)
  Not advertised to any peer
  Original VRF 0
  Local
    1.1.1.1 from 1.1.1.1 (1.1.1.1)
      Origin incomplete distance 200 metric 0, localpref 27, valid, internal, best
      Community: gshut
      Advertised Path ID: 1
      Last update: Fri Sep 27 08:15:23 2025
```

After the delay time, both FortiGates will go back to normal mode:

On FGTA:

```
# get router info bgp summary
VRF 0 BGP router identifier 1.1.1.1, local AS number 65412
BGP table version is 12
1 BGP AS-PATH entries
1 BGP community entries
Neighbor V
                   AS MsgRcvd MsgSent
                                        TblVer
                                                InQ OutQ Up/Down
                                                                 State/PfxRcd
2.2.2.2
         4
                65412
                          612
                                  657
                                            12
                                                 0
                                                      0 00:06:24
                                                                        3
Total number of neighbors 1
# get router info bgp neighbors | grep shut
```

On FGTB:

```
# get router info bgp network 172.16.207.2/32
VRF 0 BGP routing table entry for 172.16.207.2/32
Paths: (1 available, best #1, table Default-IP-Routing-Table)
  Not advertised to any peer
  Original VRF 0
  Local
    1.1.1.1 from 1.1.1.1 (1.1.1.1)
      Origin incomplete distance 200 metric 0, localpref 100, valid, internal, best
    Advertised Path ID: 1
    Last update: Sat Sep 27 08:17:37 2025
```

<!-- page 792 -->
**Example 4: Apply one-time graceful-soft BGP shutdown using execute command**

Instead of using persistent configs like in Example 3, use the following execute command to perform a one-tine graceful-soft BGP shutdown:

```
# execute router clear bgp ip 2.2.2.2 gshut soft delay 100
```

After run this command on FGTA, FGTA will go into graceful shutdown mode, and FGTB will set `community` and `local_pref` value for all routes learned from FGTA.

After the delay time of 100 seconds, FGTA will go back to normal mode, and peer will restore the `community` and `local_pref` value for all routes learned from FGTA.

**Example 5: Apply graceful BGP shutdown with indefinite delay using persistent configs on IPv6 routes**

In this example, we apply graceful BGP shutdown mode indefinitely. IPv6 routes on the graceful BGP shutdown receiver will keep routes in the `graceful-shutdown-local-preference` indefinitely while in this mode.

On FGTB, apply the following configuration:

```
config router bgp
    set as 65412
    set router-id 2.2.2.2
    set network-import-check disable
    config neighbor
        edit "2000::1:1:1:1"
            set activate disable
            set soft-reconfiguration6 enable
            set remote-as 65412
            set keep-alive-timer 30
            set holdtime-timer 90
            set update-source "loopback1"
            set graceful-shutdown-community "gshut"
            set graceful-shutdown-local-preference 276
        next
    end
end
```

On FGTA, apply the following BGP configurations:

```
config router bgp
    set as 65412
    set router-id 1.1.1.1
    set bestpath-cmp-routerid enable
    set ibgp-multipath enable
    set cluster-id 1.1.1.1
    set graceful-restart enable
    config neighbor
        edit "2000::2:2:2:2"
            set advertisement-interval 5
            set activate disable
            set capability-graceful-restart6 enable
            set shutdown graceful
            set soft-reconfiguration6 enable
            set remote-as 65412
            set keep-alive-timer 30
            set holdtime-timer 90
            set update-source "loopback1"
            set graceful-shutdown-community "gshut"
            set graceful-shutdown-local-preference 2216
            set graceful-shutdown-delay 0
        next
    end
end
```

<!-- page 793 -->
When `set shutdown graceful` is configured, FGTA is in graceful shutdown mode indefinitely:

On FGTA:

```
# get router info6 bgp summary
VRF 0 BGP router identifier 1.1.1.1, local AS number 65412
BGP table version is 10
1 BGP AS-PATH entries
1 BGP community entries
Neighbor
              V
                        AS MsgRcvd MsgSent
                                             TblVer
                                                    InQ OutQ Up/Down
                                                                      State/PfxRcd
2000::2:2:2:2 4
                     65412
                              3235
                                      3243
                                                10
                                                      0
                                                           0 17:00:28
                                                                             1 (In gshut)
Total number of neighbors 1
```

On FGTB:

```
# get router info6 bgp network 2000:172:16:211::/64
VRF 0 BGP routing table entry for 2000:172:16:211::/64
Paths: (1 available, best #1, table Default-IP-Routing-Table, graceful shutdown)
  Not advertised to any peer
  Original VRF 0
  Local
    2000::1:1:1:1 (metric 1000) from 2000::1:1:1:1 (1.1.1.1)
      Origin incomplete distance 200 metric 0, localpref 276, valid, internal, best
      Community: gshut
      Advertised Path ID: 1
      Last update: Fri Sep 26 15:41:04 2025
```

### BGP error handling per RFC 7606

The FortiGate uses one of the three approaches to handle malformed attributes in BGP UPDATE messages, in order of decreasing severity:

**1.** Notification and Session reset **2.** Treat-as-withdraw **3.** Attribute discard

<!-- page 794 -->

When a BGP UPDATE message contains multiple malformed attributes, the most severe approach that is triggered by one of the attributes is followed. See RFC 7606 for more information.

The following table lists the BGP attributes, and how FortiGate handles a malformed attribute in the UPDATE message:

| **BGP attribute** | **Handling** |
|---|---|
| origin | Handled by the treat-as-withdraw approach. |
| AS path | Handled by the treat-as-withdraw approach. |
| AS 4 path | Handled by the attribute discard approach. |
| aggregator | Handled by the attribute discard approach. |
| aggregator 4 | Handled by the attribute discard approach. |
| next-hop | Handled by the treat-as-withdraw approach. |
| multiple exit discriminator | Handled by the treat-as-withdraw approach. |
| local preference | Handled by the treat-as-withdraw approach. |
| atomic aggregate | Handled by the attribute discard approach. |
| community | Handled by the treat-as-withdraw approach. |
| extended community | Handled by the treat-as-withdraw approach. |
| originator | Handled by the treat-as-withdraw approach. |
| cluster | Handled by the treat-as-withdraw approach. |
| PMSI | Handled by the treat-as-withdraw approach. |
| MP reach | Handled by the notification message approach. |
| MP unreach | Handled by the notification message approach. |
| attribute set | Handled by the treat-as-withdraw approach. |
| AIGP | Handled by the treat-as-withdraw approach. |
| Unknown | If the BGP flag does not indicate that this is an optional attribute, this malformed attribute is handled by the notification message approach. |

### BGP RPKI route origin validation

BGP has no built-in mechanism to confirm that the AS originating a route announcement is actually authorized to do so. A malicious or simply misconfigured peer can announce a prefix it does not own, also known as a route hijack, and that route will be accepted as legitimate and installed into the routing table, potentially black-holing or intercepting traffic. This feature closes that gap using Resource Public Key Infrastructure (RPKI), a cryptographic method of signing records that associate a BGP route announcement with the correct originating AS number, as defined in RFC 6480 (An Infrastructure to Support Secure Internet Routing).

<!-- page 795 -->

Before this feature, the FortiGate had no way to validate whether a BGP route came from a valid source. With this feature, the FortiGate can use one or more RPKI cache servers to validate BGP routes and prevent malicious or accidental BGP route hijacks.

The implementation introduces a daemon, `rpkid`, that the BGP daemon interacts with to validate BGP routes. The RPKI daemon connects from the FortiGate out to one or more cache servers, downloads the Route Origin Authorization (ROA) data, keeps a local copy in sync, and makes it available to BGP. BGP then classifies each route's origin as:

- **Valid**: a ROA authorizes this prefix from this origin AS.

- **Invalid**: a ROA covers this prefix but does not authorize this origin AS (or the prefix is more specific than the ROA allows). These routes are typically rejected or de-preferred by routing policy.

- **NotFound**: no ROA covers this prefix; validation is inconclusive.

The RPKI-to-Router protocol (RTR) is implemented per RFC 6810 and RFC 8210, supporting protocol versions 0 and 1. The daemon negotiates the version with the cache. The only transport offered in this release is plain TCP to the cache server; the SSH and TLS transports defined by the RFCs are not offered.

### CLI syntax

RPKI is configured per VDOM under config router bgp. There are two parts: turn origin validation on, and define one or more cache servers.

**Enable origin validation**

```
config router bgp
    set route-origin-as-validation enable
end
```

| **Parameter** | **Description** | **Values/Default** |
|---|---|---|
| route-origin-as- validation | Enable/disable route origin AS validation. This is the main switch for the feature. With it disabled, therpkiddaemon still interacts with cache servers, but the downloaded ROA data is not used by BGP to validate route origins. | enable\|disable; defaultdisable |

**Configure cache servers**

Cache servers are defined under `config rpki-server`, one entry per cache:

```
config router bgp
    config rpki-server
        edit <name>
            set addr <string>
            set port <1-65535>
            set refresh-interval <1-86400>
            set retry-interval <1-7200>
            set expire-interval <600-172800>
            set preference <1-100>
            set connect-timer <1-7200>
            set shutdown [enable | disable]
        next
    end
end
```

<!-- page 796 -->
| **Parameter** | **Description** | **Values/Default** |
|---|---|---|
| addr | IPv4 address or FQDN of the RPKI cache server. Required. | string |
| port | RPKI server port. Required. | 1–65535 |
| refresh-interval | RPKI refresh interval in seconds. This is the initial default; once the router completes a sync it uses the authoritative interval the cache reports per RFC 8210. | 1–86400; default 3600 |
| retry-interval | RPKI retry interval in seconds. | 1–7200; default 600 |
| expire-interval | RPKI expire interval in seconds. If data is not refreshed within this interval it is aged out so stale authorizations are not used. | 600–172800; default 7200 |
| preference | RPKI cache server preference. Lower is preferred. | 1–100; default 50 |
| connect-timer | RPKI connect timer interval in seconds. | 1–7200; default 5 |
| shutdown | Enable/disable shut down of this server.enableleaves the entry administratively down; set todisable(or omit) to bring the cache into service. | enable\|disable; defaultdisable |

Configuration changes take effect automatically: the daemon picks them up and reconciles its connections. No restart is required.

**Operational commands**

The ROA data downloaded from a cache is also called the VRP (Validated ROA Payload) table. All inspection commands are under `get router info bgp rpki`:

```
get router info bgp rpki server-summary
get router info bgp rpki server-detail <name>
get router info bgp rpki table-ipv4
get router info bgp rpki table-ipv6
get router info bgp rpki validate <A.B.C.D/E> <0-4294967295>
```

| **Command** | **Description** |
|---|---|
| server-summary | Summary of all configured cache servers (which one is active, connection state). |
| server-detail <name> | Details of a selected BGP RPKI cache server. |
| table-ipv4 | Show the downloaded ROA (VRP) IPv4 table. |
| table-ipv6 | Show the downloaded ROA (VRP) IPv6 table. |
| validate <prefix> <AS> | Check the validity (Valid / Invalid / NotFound) of a given network prefix against the ROA data.<A.B.C.D/E>is the network prefix;<0-4294967295>is the BGP AS number. |

<!-- page 797 -->

To confirm the data has reached BGP, use `get router info bgp summary` and look at the RPKI table version line. To see per-prefix validation results, use `get router info bgp network`, which lists the BGP table with the origin validation result shown per route.

**Diagnose commands**

```
diagnose ip router rpki show
diagnose ip router rpki flush
diagnose ip router rpki bump-table-ver
diagnose ip router rpki all {enable | disable}
diagnose ip router rpki events {enable | disable}
diagnose ip router rpki packet {enable | disable}
diagnose ip router rpki fsm {enable | disable}
diagnose ip router rpki cmdb {enable | disable}
diagnose ip router rpki internal {enable | disable}
```

| **Command** | **Description** |
|---|---|
| show | Show status of RPKI debug. |
| flush | Flush (clear) the downloaded RPKI ROA table. Use it to force a clean re- download. |
| bump-table-ver | Bump the RPKI ROA table version. |
| all | Enable/disable all debugging. |
| events | Enable/disable RPKI events debug. |
| packet | Enable/disable RPKI packets debug. |
| fsm | Enable/disable RPKI finite state machine debug. |
| cmdb | Enable/disable RPKI CMDB debug. |
| internal | Enable/disable RPKI internal debug. |

### Scope and limitations

- **No GUI support**: This feature is CLI-only. There are no GUI changes for configuration.

- **Transport is plain TCP only**: SSH and TLS transports defined by RFC 6810/8210 are not offered in this release.

- **One active cache at a time per VDOM**: The daemon keeps at most one active cache connection within each VDOM; additional configured caches serve as failover candidates.

- **Per-VDOM isolation**: Each VDOM has its own independent set of cache servers, its own connection, and its own ROA data. RPKI configuration and validation in one VDOM do not affect another.

### How the daemon behaves

**One active cache at a time, with failover**

Within each VDOM the daemon keeps at most one active cache connection:

<!-- page 798 -->

**1.** It tries the most-preferred (lowest preference value) configured cache first. **2.** If that cache cannot be reached or the session fails, it moves on to the next cache by preference and keeps the data flowing. **3.** Caches that are administratively shutdown are skipped. **4.** To avoid getting stuck on a repeatedly-failing high-preference cache, the daemon rotates through the remaining eligible caches when retrying.

**Staying in sync**

- After a successful download, the daemon refreshes on the refresh interval.

- If the cache sends a notification that new data is available, the daemon fetches it immediately rather than waiting for the next refresh.

- On a transport failure it retries on the retry interval; on certain cache signals it re-downloads the full data set.

- If data is not refreshed within the expire interval, it is aged out so stale authorizations are not used.

**How BGP uses the ROA data**

The RPKI daemon owns the ROA (VRP) table; BGP does not hold its own copy. Instead, BGP asks the daemon to classify a route's origin on demand: it sends the daemon a validation request (prefix + origin AS) and the daemon replies with the result (Valid, Invalid, or NotFound) together with its current ROA table version.

BGP sends a validation request to the daemon in three situations:

**1. On a BGP update**: when it receives a route from a peer, it validates that route's origin right away. **2. On the periodic RIB scan**: when the BGP RIB scan timer fires (and `route-origin-as-validation` is enabled under `config router bgp`), BGP re-validates routes, but only if the daemon's remote RPKI table version is newer than this route's RPKI table version, i.e. only when the ROA data has actually changed since the last scan. If the two versions already match, the scan sends no requests and does no work. This is the path that catches routes up to the latest ROA data after the daemon downloads changes. **3. When validation is first enabled**: the moment that `route-origin-as-validation` is turned on, BGP validates the routes already in its table so existing routes are classified immediately rather than waiting for the next update or scan.

To keep BGP current, the daemon also notifies BGP whenever its ROA table changes by advertising a new table version (this is the remote RPKI table version seen in `get router info bgp summary`). BGP then re-validates on its next RIB scan so its results reflect the newest data. If `route-origin-as-validation` is disabled, no validation requests are sent and routes show the D (disabled) code.

### Example 1: Validating received BGP routes against a single active cache

This example enables RPKI origin validation on a FortiGate, connects to a public RPKI cache server, and shows how received BGP routes are classified as Valid, Invalid, or NotFound, and how only Valid and NotFound routes are installed into the routing table.

<!-- page 799 -->

**Topology**

**Pre-requisites**

- FortiGate running FortiOS 8.0.1

- A BGP neighbor (AS 8100 in this example) advertising routes to the FortiGate.

- Reachability to an RPKI cache server. This example uses the public Cloudflare RPKI cache `rtr.rpki.cloudflare.com` on TCP port 8282.

**Configuration**

```
config router bgp
    set as 8000
    set router-id 3.3.3.3
    set network-import-check disable
    set route-origin-as-validation enable
    config neighbor
        edit "172.16.201.2"
            set soft-reconfiguration enable
            set remote-as 8100
        next
    end
    config network
        edit 1
            set prefix 172.26.1.0 255.255.255.0
        next
        edit 2
            set prefix 172.26.2.0 255.255.255.0
        next
    end
    config rpki-server
        edit "test2"
            set addr "172.65.0.2"
            set port 8282
            set shutdown enable
        next
        edit "test1"
            set addr "rtr.rpki.cloudflare.com"
            set port 8282
        next
    end
end
```

<!-- page 800 -->
Two cache servers are defined. `test2` is left administratively down (`shutdown enable`), so the daemon skips it. `test1` is in service and becomes the active cache.

**Results / output**

Confirm the BGP session and that the ROA data has reached BGP. The remote RPKI table version line indicates the daemon has downloaded data:

```
# get router info bgp summary
VRF default(0) BGP router identifier 3.3.3.3, local AS number 8000
BGP table version is 3
Remote RPKI table version is 34
Neighbor
                V
                         AS MsgRcvd MsgSent
                                              TblVer
                                                     InQ OutQ Up/Down
                                                                        State/PfxRcd
172.16.201.2 4
                      8100
                              1664
                                      1678
                                                 2
                                                      0
                                                           0 00:00:21
                                                                          9
Total number of neighbors 1
```

View the BGP table with per-route origin validation results. The status codes `V`, `I`, `N`, `D` indicate Valid, Invalid, NotFound, and Disabled respectively:

```
# get router info bgp network
Status codes: s suppressed, d damped, h history, * valid, > best, i - internal,
              S Stale
Origin codes: i - IGP, e - EGP, ? - incomplete
Origin-AS validation codes: V valid, I invalid, N not-found, D disabled, P pending
VRF default(0) BGP table version is 3, local router ID is 3.3.3.3
   Network
                    Next Hop
                                        Metric
                                                    LocPrf Weight RouteTag Path
N*> 10.1.1.0/24
                    172.16.201.2
                                        0
                                                          0
                                                                   0 8100 i <0/1>
I*
    42.230.26.0/24
                    172.16.201.2
                                        0
                                                          0
                                                                   0 8100 i <0/0>
V*> 66.232.102.0/24 172.16.201.2
                                        0
                                                          0
                                                                   0 8100 i <0/1>
I*
    103.10.39.0/24
                    172.16.201.2
                                        0
                                                          0
                                                                   0 8100 i <0/0>
D*> 172.26.1.0/24
                    0.0.0.0
                                                100
                                                      32768
                                                                   0 i <0/1>
D*> 172.26.2.0/24
                    0.0.0.0
                                                100
                                                      32768
                                                                   0 i <0/1>
N*> 172.28.1.0/24
                    172.16.201.2
                                        0
                                                          0
                                                                   0 8100 i <0/1>
N*> 172.28.2.0/24
                    172.16.201.2
                                        0
                                                          0
                                                                   0 8100 i <0/1>
N*> 172.28.5.0/24
                    172.16.201.2
                                        0
                                                          0
                                                                   0 8100 i <0/1>
N*> 172.28.6.0/24
                    172.16.201.2
                                        0
                                                          0
                                                                   0 8100 i <0/1>
I*
    223.119.128.0/18 172.16.201.2
                                        0
                                                          0
                                                                   0 8100 i <0/0>
Total number of prefixes 11
```

Only the Valid (`V`) and NotFound (`N`) BGP routes are installed into the routing table; Invalid (`I`) routes are rejected:

```
# get router info routing-table bgp
Routing table for VRF=default(0)
B
        10.1.1.0/24 [20/0] via 172.16.201.2 (recursive is directly connected, npu0_vlink0),
00:00:21, [1/0]
B
        66.232.102.0/24 [20/0] via 172.16.201.2 (recursive is directly connected, npu0_vlink0),
00:00:21, [1/0]
B
        172.28.1.0/24 [20/0] via 172.16.201.2 (recursive is directly connected, npu0_vlink0),
00:00:21, [1/0]
B
        172.28.2.0/24 [20/0] via 172.16.201.2 (recursive is directly connected, npu0_vlink0),
00:00:21, [1/0]
B
        172.28.5.0/24 [20/0] via 172.16.201.2 (recursive is directly connected, npu0_vlink0),
00:00:21, [1/0]
B
        172.28.6.0/24 [20/0] via 172.16.201.2 (recursive is directly connected, npu0_vlink0),
00:00:21, [1/0]
```

<!-- page 801 -->
Confirm the cache server state and ROA counts:

```
# get router info bgp rpki server-summary
Name
           FQDN/IP
                                     Transport
                                                  State
                                                               ROAs (IPv4/IPv6)
test2
           172.65.0.2
                                     TCP:8282
                                                  IDLE
                                                               0/0
test1
           rtr.rpki.cloudflare.com
                                     TCP:8282
                                                  ESTABLISHED
                                                               748796/229259
```

Show the details of the active cache:

```
# get router info bgp rpki server-detail test1
RPKI Server rtr.rpki.cloudflare.com:8282 (test1)
  Transport
                         : TCP port 8282
  State
                         : ESTABLISHED
  Session-ID
                         : 25889
  Serial Number
                         : 1
  Protocol Version
                         : 1 (locked)
  ROAs (IPv4 / IPv6)
                         : 748796 / 229259
  First Established
                         : 967 seconds ago
  RX IPv4 PDU Announcement : 748796
  RX IPv4 PDU Withdrawal
                           : 0
  RX IPv6 PDU Announcement : 229260
  RX IPv6 PDU Withdrawal
                           : 1
  RX Serial Notify PDU
                           : 1
  RX Error Report PDU
                           : 0
  RX Router Key PDU
                           : 2
  TX Serial Query PDU
                           : 1
  TX Reset Query PDU
                           : 1
  TX Error Report PDU
                           : 0
  RX Bytes
                           : 22312594
  TX Bytes
                           : 20
  Connect Attempts
                           : 1
```

For the full per-VDOM daemon context, every VDOM's caches, active selection, session counters, and PDU exchange counts in one place, use `diagnose test application rpki 1` from the global context:

```
# diagnose test application rpki 1
ZebOS connection status: 2
RPKI Debug information:
 vfid=3: dbg_ref=1
 dbg_flag=event cmdb packet fsm ha internal
RPKI Ctx information:
 vd=R3333 vfid=3 table-ver:35 server-count=2 active-server-count=1
 is-ha-master=1 harelay-id: vdom=<unset> server-addr=<unset>
  server name=test2 addr=172.65.0.2 port=8282 pref=50 shutdown=1 flags=NONE
  refresh=3600 retry=600 expire=7200
  server name=test1 addr=rtr.rpki.cloudflare.com port=8282 pref=50 shutdown=0 flags=ACTIVE
  refresh=3600 retry=600 expire=7200
  session sid=25889 ver=1(locked=yes) sn=1 notified_sn=1
  IPv4-ROAs=748796, IPv6-ROAs=229259
  last reset-query sent 1150 seconds ago
  fd=11, state=ESTABLISHED, last_update=752 (secs ago)
  refresh=3600, retry=600, expire=7200, connect=5
  next refresh in 2847 seconds
  next expire in 6447 seconds
  rx_pdu_ipv4_announce=748796, rx_pdu_ipv4_withdraw=0
  rx_pdu_ipv6_announce=229260, rx_pdu_ipv6_withdraw=1
  rx_pdu_serial_notify=1, rx_pdu_error_report=0, rx_pdu_router_key=2
  tx_pdu_serial_query=1, tx_pdu_reset_query=1, tx_pdu_error_report=0
  rx_bytes=22312594, tx_bytes=20
  connect_attempts=1
```

<!-- page 802 -->
Manually validate individual prefixes to see the ROA records that determine the result. An Invalid prefix is one where a ROA covers the prefix but does not authorize the origin AS:

```
# get router info bgp rpki validate 42.230.26.0/24 8100
Validation result for prefix 42.230.26.0/24: Invalid.
Network
                    Maxlen
                             Origin-AS
                                           Server
42.224.0.0/12
                    12
                             4837
                                           rtr.rpki.cloudflare.com:8282
```

A Valid prefix matches a ROA that authorizes the origin AS:

```
# get router info bgp rpki validate 66.232.102.0/24 8100
Validation result for prefix 66.232.102.0/24: Valid.
Network
                    Maxlen
                             Origin-AS
                                           Server
66.232.102.0/24
                    24
                             8100
                                           rtr.rpki.cloudflare.com:8282
```

### Troubleshooting and debugging

If the daemon cannot reach a cache, ROA data is not downloaded, or validation results do not appear as expected, use the diagnose commands to inspect daemon state and enable detailed logging.

**Check daemon status**

`diagnose test application rpki <n>` dumps the daemon's live internal state to the console. It is the quickest way to see, in one place, every VDOM's caches and the state of the active session. Run it from the global context (`config global`):

- **Level 1**: show RPKI VDOM context information (caches, active selection, session state, counters).

- **Level 2**: show RPKI memory information (per-object allocation counts; useful for spotting leaks).

<!-- page 803 -->

```
# diagnose test application rpki 2
Memory statistics:
TEMP: 0
CTX: 1
DBG: 1
SERVER: 2
SESSION: 1
RINGBUFFER: 2
CONN: 1
ROUTE_TBL: 2
ROUTE_NODE: 1577403
NODE_INFO: 855077
ROA_ELEM: 855077
PENDING_OP: 0
BUF: 1
```

The output shows per-object allocation counts. The `ROUTE_NODE`, `NODE_INFO`, and `ROA_ELEM` counts reflect the size of the downloaded ROA (VRP) table and grow as more data is received.

**Enable debug logging**

Debug categories can be turned on individually or all at once. They write to the `rpki` daemon log:

```
diagnose ip router rpki all enable
diagnose ip router rpki events enable
diagnose ip router rpki packet enable
diagnose ip router rpki fsm enable
diagnose ip router rpki cmdb enable
diagnose ip router rpki internal enable
```

The help text for each category:

- **all**: Enable/disable all debugging.

- **events**: Enable/disable RPKI events debug.

- **packet**: Enable/disable RPKI packets debug.

- **fsm**: Enable/disable RPKI finite state machine debug.

- **cmdb**: Enable/disable RPKI CMDB debug.

- **internal**: Enable/disable RPKI internal debug.

Check which categories are currently on:

```
diagnose ip router rpki show
```

**Common checks**

- **Cache shows IDLE indefinitely**: verify `addr` and `port`, that the FortiGate has a route to the cache, and that the cache is not administratively `shutdown`. Use `diagnose ip router rpki packet enable` to confirm TCP connection attempts.

- **ROA table empty (ROAs 0/0)**: if the session is `ESTABLISHED` but no ROAs appear, force a clean re-download:

<!-- page 804 -->

```
diagnose ip router rpki flush
```

- **Validation results stale or not changing**: bump the table version to force BGP to re-validate routes against the current ROA data:

```
diagnose ip router rpki bump-table-ver
```

- **Routes all show D (disabled)**: `route-origin-as-validation` is not enabled under `config router bgp`. Enable it and confirm with `get router info bgp summary`.

**Validation result codes reference**

| **Code** | **Meaning** | **What BGP does with the route** |
|---|---|---|
| V | Valid | Route installed (subject to normal BGP best-path selection). |
| N | NotFound | No ROA covers the prefix; validation inconclusive. Route installed (subject to normal BGP best-path selection). |
| I | Invalid | A ROA covers the prefix but does not authorize this origin AS. Route rejected, not installed into the routing table. |
| D | Disabled | `route-origin-as-validation` is off. Route installed without RPKI validation. |
| P | Pending | Validation request sent to the daemon; result not yet received. |

### TCP Authentication Option advanced security measures

BGP incorporates TCP Authentication Option (TCP-AO) advanced security measures, which supports stronger algorithms, such as AES-128 CMAC and HMAC-SHA1. This integration bolsters the security of and enhances the reliability of BGP connections and contributes to the overall security of the internet.

**To set the algorithm to AES-128 CMAC:**

```
config router key-chain
    edit <name>
        config key
            edit <id>
                set algorithm cmac-aes128
            next
        end
    next
end
```

**To select the key-chain with the TCP-AO in a neighbor or neighbor group:**

```
config router bgp
    config {neighbor | neighbor-group}
        edit <ip>
            set auth-options <key-chain>
        end
    next
end
```

<!-- page 805 -->
**To debug the TCP authentication options:**

```
diagnose sys tcp-auth-options
```

### Example

In this example, the router BGP neighbor is configured to use the AES-128 CMAC algorithm.

**To configure the router BGP to use the AES-128 CMAC algorithm:**

**1.** Configure the router key-chain to use the AES-128 CMAC algorithm:

```
config router key-chain
    edit "11"
        config key
            edit "1"
                set accept-lifetime 01:01:01 01 01 2021 2147483646
                set send-lifetime 01:01:01 01 01 2021 2147483646
                set key-string **********
                set algorithm cmac-aes128
            next
        end
    next
end
```

**2.** Apply the key-chain to the BGP neighbor or neighbor group: The key-chain is applied to the BGP neighbor with IP address 2.2.2.2.

```
config router bgp
    set as 65412
    config neighbor
        edit "2.2.2.2"
            set auth-options "11"
        next
    end
end
```

**3.** Verify that the router BGP is using the algorithm. The command output shows that BGP neighbor 2.2.2.2 is using the AES-128 CMAC algorithm.

```
# diagnose sys tcp-auth-options
VFID=0 send-id=1 recv-id=1 flags=0x784 keylen=6
alg=2(aes128) addr=2.2.2.2
send-begin: Fri Jan
                     1 01:01:01 2021
send-end: Wed Jan 19 04:15:07 2089
recv-begin: Fri Jan
                     1 01:01:01 2021
recv-end: Wed Jan 19 04:15:07 2089
```

<!-- page 806 -->
### Dynamic BGP learning of ISDB reputation IPs

Dynamic BGP-based learning for Botnet and Spam ISDB categories allows FortiGate to automatically receive and advertise these IPs for more responsive, threat-aware routing.

```
config router bgp
    config network
        edit <id>
            set internet-service-name {Botnet-C&C.Server | Spam-Spamming.Server}
        next
    end
end
```

**To test using the Botnet-C&C.Server internet service:**

**1.** Configure BGP:

```
config router bgp
    set as 65412
    set router-id 2.2.2.2
    set network-import-check disable
    config neighbor
        edit "3.3.3.3"
            set advertisement-interval 5
            set capability-graceful-restart enable
            set ebgp-enforce-multihop enable
            set next-hop-self enable
            set soft-reconfiguration enable
            set remote-as 65412
            set route-map-out "as-prepend"
            set keep-alive-timer 30
            set holdtime-timer 90
            set update-source "loopback1"
        next
    end
    config network
        edit 1
            set prefix 172.28.1.0 255.255.255.0
        next
        edit 2
            set prefix 172.28.2.0 255.255.255.0
        next
        edit 3
            set prefix 172.25.1.0 255.255.255.0
        next
        edit 4
            set internet-service-name "Botnet-C&C.Server"
        next
    end
    config network6
        edit 1
            set prefix6 2000:172:27:1::/64
        next
    end
end
```

<!-- page 807 -->
**2.** Check the internet service ID:

```
# diagnose internet-service id 3080383
...
222.158.197.138-222.158.197.138 country(392) region(65535) city(65535) blocklist(0x1)
reputation(1), popularity(1) domain(0) botnet(7630624) proto(6) port(80)
222.165.194.68-222.165.194.68 country(360) region(65535) city(65535) blocklist(0x1) reputation
(1), popularity(1) domain(0) botnet(7630624) proto(6) port(50486)
222.165.205.154-222.165.205.154 country(360) region(65535) city(65535) blocklist(0x1)
reputation(1), popularity(1) domain(0) botnet(7630624) proto(6) port(8089)
222.173.92.154-222.173.92.154 country(156) region(65535) city(65535) blocklist(0x1) reputation
(1), popularity(1) domain(0) botnet(7630624) proto(6) port(32075)
222.191.243.187-222.191.243.187 country(156) region(65535) city(65535) blocklist(0x1)
reputation(1), popularity(1) domain(0) botnet(7630624) proto(6) port(45730)
222.211.72.29-222.211.72.29 country(156) region(65535) city(65535) blocklist(0x1) reputation
(1), popularity(1) domain(0) botnet(7630020) proto(6) port(80)
222.217.68.17-222.217.68.17 country(156) region(65535) city(65535) blocklist(0x1) reputation
(1), popularity(1) domain(0) botnet(7630624) proto(6) port(35165)
222.252.23.5-222.252.23.5 country(704) region(65535) city(65535) blocklist(0x1) reputation(1),
popularity(1) domain(0) botnet(7630624) proto(6) port(8080)
223.100.166.3-223.100.166.3 country(156) region(65535) city(65535) blocklist(0x1) reputation
(1), popularity(1) domain(0) botnet(7630624) proto(6) port(49247)
223.165.243.209-223.165.243.209 country(410) region(65535) city(65535) blocklist(0x1)
reputation(1), popularity(1) domain(0) botnet(7630624) proto(6) port(47205)
```

**3.** On the BGP peer, check the networks/subnets of this internet service:

```
# get router info routing-table bgp
...
B
        221.194.47.218/32 [200/0] via 2.2.2.2 (recursive via 172.16.200.2, port1), 00:00:15,
[1/0]
B
        221.229.204.124/32 [200/0] via 2.2.2.2 (recursive via 172.16.200.2, port1), 00:00:15,
[1/0]
B
        222.129.33.141/32 [200/0] via 2.2.2.2 (recursive via 172.16.200.2, port1), 00:00:15,
[1/0]
B
        222.129.35.9/32 [200/0] via 2.2.2.2 (recursive via 172.16.200.2, port1), 00:00:15,
[1/0]
B
        222.158.197.138/32 [200/0] via 2.2.2.2 (recursive via 172.16.200.2, port1), 00:00:15,
[1/0]
B
        222.165.194.68/32 [200/0] via 2.2.2.2 (recursive via 172.16.200.2, port1), 00:00:15,
[1/0]
B
        222.165.205.154/32 [200/0] via 2.2.2.2 (recursive via 172.16.200.2, port1), 00:00:15,
[1/0]
B
        222.173.92.154/32 [200/0] via 2.2.2.2 (recursive via 172.16.200.2, port1), 00:00:15,
[1/0]
B
        222.191.243.187/32 [200/0] via 2.2.2.2 (recursive via 172.16.200.2, port1), 00:00:15,
[1/0]
B
        222.211.72.29/32 [200/0] via 2.2.2.2 (recursive via 172.16.200.2, port1), 00:00:15,
[1/0]
B
        222.217.68.17/32 [200/0] via 2.2.2.2 (recursive via 172.16.200.2, port1), 00:00:15,
[1/0]
B
        222.252.23.5/32 [200/0] via 2.2.2.2 (recursive via 172.16.200.2, port1), 00:00:15,
[1/0]
B
        223.100.166.3/32 [200/0] via 2.2.2.2 (recursive via 172.16.200.2, port1), 00:00:15,
[1/0]
B
        223.165.243.209/32 [200/0] via 2.2.2.2 (recursive via 172.16.200.2, port1), 00:00:14,
[1/0]
```

<!-- page 808 -->
### Troubleshooting BGP

There are some features in BGP that are used to deal with problems that may arise. Typically, the problems with a BGP network that has been configured involve routes going offline frequently. This is called route flap and causes problems for the routers using that route.

### Clearing routing table entries

To see if a new route is being properly added to the routing table, you can clear all or some BGP neighbor connections (sessions) using the `execute router clear bgp` command.

For example, if you have 10 routes in the BGP routing table and you want to clear the specific route to IP address 10.10.10.1, enter the following CLI command:

```
# execute router clear bgp ip 10.10.10.1
```

To remove all routes for AS number 650001, enter the following CLI command:

```
# execute router clear bgp as 650001
```

### Route flap

When routers or hardware along a route go offline and back online that is called a route flap. Flapping is the term that is used if these outages continue, especially if they occur frequently.

Route flap is a problem in BGP because each time a peer or a route goes down, all the peer routers that are connected to that out-of-service router advertise the change in their routing tables. This creates a lot of administration traffic on the network and the same traffic re-occurs when that router comes back online. If the problem is something like a faulty network cable that alternates online and offline every 10 seconds, there could easily be an overwhelming amount of routing updates sent out unnecessarily.

Another possible reason for route flap occurs with multiple FortiGate devices in HA mode. When an HA cluster fails over to the secondary unit, other routers on the network may see the HA cluster as being offline, resulting in route flap. While this doesn't occur often, or more than once at a time, it can still result in an interruption in traffic which is disruptive for network users. The easy solution for this problem is to increase the timers on the

<!-- page 809 -->

HA cluster, such as TTL timers, so they don't expire during the failover process. Also, configuring graceful restart on the HA cluster helps with a smooth failover.

The first method of dealing with route flap is to check your hardware. If a cable is loose or bad, it can easily be replaced and eliminate the problem. If an interface on the router is bad, either avoid using that interface or swap in a functioning router. If the power source is bad on a router, either replace the power supply or use a power conditioning backup power supply. These quick and easy fixes can save you from configuring more complex BGP options. However, if the route flap is from another source, configuring BGP to deal with the outages will ensure your network users uninterrupted service.

Some methods of dealing with route flap in BGP include:

- Holdtime timer on page 809

- Dampening on page 810

- Graceful restart on page 811

- BFD on page 812

### Holdtime timer

The first step to troubleshooting a flapping route is the holdtime timer. This timer reduces how frequently a route going down will cause a routing update to be broadcast.

Once activated, the holdtime timer won't allow the FortiGate to accept any changes to that route for the duration of the timer. If the route flaps five times during the timer period, only the first outage will be recognized by the FortiGate. For the duration of the other outages, there won't be changes because the Fortigate is essentially treating this router as down. If the route is still flapping after the timer expires, it will start again.

If the route isn't flapping (for example, if it goes down, comes up, and stays back up) the timer will still count down and the route is ignored for the duration of the timer. In this situation, the route is seen as down longer than it really is but there will be only the one set of route updates. This isn't a problem in normal operation because updates are not frequent.

The potential for a route to be treated as down when it's really up can be viewed as a robustness feature. Typically, you don't want most of your traffic being routed over an unreliable route. So if there's route flap going on, it's best to avoid that route if you can. This is enforced by the holdtime timer.

**How to configure the holdtime timer**

There are three different route flapping situations that can occur: the route goes up and down frequently, the route goes down and back up once over a long period of time, or the route goes down and stays down for a long period of time. These can all be handled using the holdtime timer.

For example, your network has two routes that you want to set the timer for. One is your main route (to 10.12.101.4) that all of your Internet traffic goes through, and it can't be down for long if it's down. The second is a low speed connection to a custom network that's used infrequently (to 10.13.101.4). The timer for the main route should be fairly short (for example, 60 seconds). The second route timer can be left at the default, since it's rarely used.

**To configure the BGP holdtime timer:**

```
config router bgp
    config neighbor
        edit 10.12.101.4
            set holdtime-timer 60
            set keepalive-timer 60
        next
        edit 10.13.101.4
            set holdtime-timer 180
            set keepalive-timer 60
        next
    end
end
```

<!-- page 810 -->
### Dampening

Dampening is a method that's used to limit the amount of network problems due to flapping routes. With dampening, the flapping still occurs but the peer routers pay less and less attention to that route as it flaps more often. One flap doesn't start dampening, but the second flap starts a timer where the router won't use that route because it is considered unstable. If the route flaps again before the timer expires, the timer continues to increase. There's a period of time called the reachability half-life, after which a route flap will be suppressed for only half the time. This half-life comes into effect when a route has been stable for a while but not long enough to clear all the dampening completely. For the flapping route to be included in the routing table again, the suppression time must expire.

If the route flapping was temporary, you can clear the flapping or dampening from the FortiGate device's cache by using one of the `execute router clear bgp` CLI commands:

```
# execute router clear bgp dampening {<ip_address> | <ip_address/netmask>}
```

or

```
# execute router clear bgp flap-statistics {<ip_address> | <ip_address/netmask>}
```

For example, to remove route flap dampening information for the 10.10.0.0/16 subnet, enter the following CLI command:

```
# execute router clear bgp dampening 10.10.0.0/16
```

**To configure BGP route dampening:**

```
config router bgp
    set dampening {enable | disable}
    set dampening6 {enable | disable}
    set dampening-max-suppress-time <minutes_integer>
    set dampening6-max-suppress-time <integer>
    set dampening-reachability-half-life <minutes_integer>
    set dampening6-reachability-half-life <integer>
    set dampening-reuse <reuse_integer>
    set dampening6-reuse <integer>
    set dampening-route-map <routemap-name_str>
    set dampening6-route-map <string>
    set dampening-suppress <limit_integer>
    set dampening6-suppress <integer>
    set dampening-unreachability-half-life <minutes_integer>
    set dampening6-unreachability-half-life <integer>
end
```

<!-- page 811 -->
### Graceful restart

BGP4 has the capability to gracefully restart.

In some situations, route flap is caused by routers that appear to be offline but the hardware portion of the router (control plane) can continue to function normally. One example of this is when some software is restarting or being upgraded but the hardware can still function normally.

Graceful restart is best used for these situations where routing won't be interrupted, but the router is unresponsive to routing update advertisements. Graceful restart doesn't have to be supported by all routers in a network, but the network will benefit when more routers support it.

FortiGate HA clusters can benefit from graceful restart. When a failover takes place, the HA cluster advertises that it is going offline, and will not appear as a route flap. It will also enable the new HA main unit to come online with an updated and usable routing table. If there is a flap, the HA cluster routing table will be out-of-date.

For example, the FortiGate is one of four BGP routers that send updates to each other. Any of those routers may support graceful starting. When a router plans to go offline, it sends a message to its neighbors stating how long it expects to be offline. This way, its neighboring routers don't remove it from their routing tables. However, if that router isn't back online when expected, the routers will mark it offline. This prevents routing flap and its associated problems.

FortiGate devices support both graceful restart of their own BGP routing software and neighboring BGP routers.

**To configure BGP graceful restart:**

```
config router bgp
    set graceful-restart {disable | enable}
    set graceful-restart-time <seconds_integer>
    set graceful-stalepath-time <seconds_integer>
    set graceful-update-delay <seconds_integer>
    config neighbor
        edit 10.12.101.4
            set capability-graceful-restart {enable | disable}
        next
    end
end
```

Before the restart, the router sends its peers a message to say it's restarting. The peers mark all the restarting router's routes as stale, but they continue to use the routes. The peers assume the router will restart, check its routes, and take care of them, if needed, after the restart is complete. The peers also know what services the restarting router can maintain during its restart. After the router completes the restart, the router sends its peers a message to say it's done restarting.

**To restart the router:**

```
# execute router restart
```

<!-- page 812 -->
**Scheduled time offline**

Graceful restart is a means for a router to advertise that it is going to have a scheduled shutdown for a very short period of time. When neighboring routers receive this notice, they will not remove that router from their routing table until after a set time elapses. During that time, if the router comes back online, everything continues to function as normal. If that router remains offline longer than expected, then the neighboring routers will update their routing tables as they assume that the router will be offline for a long time.

The following example demonstrates if you want to configure graceful restart on the FortiGate where you expect the FortiGate to be offline for no more than two minutes, and after three minutes the BGP network should consider the FortiGate to be offline.

**To configure graceful restart time settings:**

```
config router bgp
    set graceful-restart enable
    set graceful-restart-time 120
    set graceful-stalepath-time 180
end
```

### BFD

Bidirectional Forwarding Detection (BFD) is a protocol that you can use to quickly locate hardware failures in the network. Routers running BFD communicate with each other and if a timer runs out on a connection then that router is declared down. BFD then communicates this information to the routing protocol and the routing information is updated.

For more information about BFD, see BFD on page 813.

### BGP path selection process

Sometimes the FortiGate may receive multiple BGP paths from neighbors and must decide which is the best path to take. The following criteria are used to determine the best path.

Consider only routes with no AS loops and a valid next hop, and then:

**1.** Prefer the highest weight (this attribute is local to the FortiGate). **2.** Prefer the highest local preference (applicable within AS). **3.** Prefer the route originated by the local router (next hop = 0.0.0.0). **4.** Prefer the shortest AS path. **5.** Prefer the lowest origin code (IGP > EGP > incomplete). **6.** Prefer the lowest MED (exchanged between autonomous systems). **7.** Prefer the EBGP path over IBGP path. **8.** Prefer the path through the closest IGP neighbor. **9.** Prefer the oldest route for EBGP paths. **10.** Prefer the path with the lowest neighbor BGP router ID. **11.** Prefer the path with the lowest neighbor IP address.

<!-- page 813 -->

## BFD

Bidirectional Forwarding Detection (BFD) is a protocol that you can use to quickly locate hardware failures in the network. Routers running BFD send packets to each other at a negotiated rate. If packets from a BFD-enabled router fail to arrive, that router is declared to be down. BFD communicates this information to the associated routing protocols and the routing information is updated. It helps detect one way device failure and is used for fast convergence of routing protocols.

BFD can run on an entire FortiGate, selected interfaces, or on a protocol, such as BGP, for all configured interfaces. The configuration hierarchy allows each lower level to override the BFD setting of the upper level. For example, if you enable BFD for an entire FortiGate, you can disable BFD for an interface or for BGP.

Echo mode and authentication are not supported for BFD on the FortiGate.

BFD can be enabled per device, VDOM, or interface. Once enabled, a BFD neighbor should be defined. Finally, enable BFD on a route or routing protocol.

**To configure BFD for an entire FortiGate:**

```
config system settings
    set bfd {enable | disable}
    set bfd-desired-min-tx <ms>
    set bfd-required-min-rx <ms>
    set bfd-detect-mult <multiplier>
    set bfd-dont-enforce-src-port {enable | disable}
end
```

**To configure BFD for an interface:**

```
config system interface
    edit <interface-name>
        set bfd {global | enable | disable}
        set bfd-desired-min-tx <ms>
        set bfd-required-min-rx <ms>
        set bfd-detect-mult <multiplier>
    next
end
```

**To configure static BFD neighbors:**

```
config router {bfd | bfd6}
    config neighbor
        edit <IP-address>
            set interface <interface-name>
        next
    end
end
```

See BFD on page 813.

<!-- page 814 -->

**To show BFD neighbors:**

```
# get router {info | info6} bfd neighbor
```

**To show BFD requests:**

```
# get router {info | info6} bfd requests
```

### BFD and static routes

BFD for static routes allows you to configure routing failover based on remote path failure detection. BFD removes a static route from the routing table if the FortiGate can't reach the route's destination and returns the route to the routing table if the route's destination is restored.

For example, you can add two static routes with BFD enabled. If one of the routes has a higher priority, all matching traffic uses that route. If BFD determines that the link to the gateway of the route with the higher priority is down, the higher priority route is removed from the routing table and all matching traffic uses the lower priority route. If the link to the gateway for the higher priority route comes back up, BFD adds the route back into the routing table and all matching traffic switches to use the higher priority route.

You can configure BFD for IPv4 and IPv6 static routes.

**To configure BFD for static routes:**

```
config router {static | static6}
    edit <sequence-number>
        set bfd {enable | disable}
        set device <gateway-out-interface>
    next
end
```

### Example

The following example demonstrates the configuration of static routes between two FortiGates. There is a host behind FortiGate 2 with an IP address of 1.1.1.1. FortiGate 1 has multiple paths to reach the host.

<!-- page 815 -->

**To configure static routes:**

**1.** Configure FortiGate 1:

```
config system interface
    edit "port1"
        set vdom "root"
        set ip 10.180.6.237 255.255.240.0
        set allowaccess ping
        set bfd enable
    next
end
config router bfd
    config neighbor
        edit 10.180.4.136
            set interface "port1"
        next
    end
end
```

**2.** Configure FortiGate 2:

```
config system interface
    edit "port1"
        set vdom "root"
        set ip 10.180.4.136 255.255.240.0
        set allowaccess ping
        set bfd enable
    next
end
config router bfd
    config neighbor
        edit 10.180.6.237
            set interface "port1"
        next
    end
end
```

`config router bfd` is not strictly required. BFD will work without statically defining the neighbor.

**3.** Configure two static routes:

```
config router static
    edit 2
        set dst 1.1.1.1 255.255.255.255
        set gateway 10.180.4.136
        set device "port1"
        set bfd enable
    next
    edit 3
        set dst 1.1.1.1 255.255.255.255
        set gateway 10.180.2.44
        set distance 20
        set device "port1"
    next
end
```

<!-- page 816 -->
**4.** Confirm that BFD neighborship is established:

```
# get router info bfd neighbor
OurAddress
                NeighAddress
                                State
                                            Interface
                                                           LDesc/RDesc
10.180.6.237
                10.180.4.136
                                UP
                                            port1
                                                           1/1
```

**5.** Review the active route in the routing table:

```
# get router info routing-table all
S
        1.1.1.1/32 [10/0] via 10.180.4.136, port1
C
        10.180.0.0/20 is directly connected, port1
```

The route with the lower distance is preferred in the routing table.

If port1 on FortiGate 2 goes down or FortiGate 1 is unable to reach 10.180.4.126, the BFD neighborship will go down.

```
# get router info bfd neighbor
OurAddress
                NeighAddress
                                State
                                            Interface
                                                           LDesc/RDesc
10.180.6.237
                10.180.4.136
                                DOWN
                                            port1
                                                           1/1
```

With BFD neighborship down, the FortiGate is unable to reach 1.1.1.1/32 through gateway 10.180.4.136. The routing table will be updated so that the route through gateway 10.180.2.44 is active in the routing table.

```
# get router info routing-table all
S
        1.1.1.1/32 [20/0] via 10.180.2.44, port1
C
        10.180.0.0/20 is directly connected, port1
```

BFD removes a static route from the routing table if the FortiGate cannot reach the route's destination. The static route will be returned to the routing table is the route's destination is restored.

### BFD and OSPF

You can configure BFD for Open Shortest Path First (OSPF) on a FortiGate. FortiGate supports BFD for OSPF for both IPv4 and IPv6. BFD must be configured globally and per interface.

**To configure BFD for OSPF:**

```
config router {ospf | ospf6}
    set bfd {enable | disable}
end
```

<!-- page 817 -->
**To enable BFD on a specific OSPF interface:**

```
config router {ospf | ospf6}
    set bfd enable
    config {ospf-interface | ospf6-interface}
        edit <ID>
            set bfd {global | enable | disable}
            set area-id <IP address>
        next
    end
end
```

If BFD is configured when OSPF is not, no BFD packets will be sent. When both BFD and OSFP are configured, the neighbors for both will be the same. Use the following commands to confirm that the neighbor IP addresses match:

```
# get router info ospf neighbor
# get router info bfd neighbor
```

### BFD and BGP

While BGP can detect route failures, BFD can be configured to detect these failures more quickly, which allows for faster responses and improved convergence. This can be balanced with the bandwidth BFD uses in its frequent route checking.

The `config router bgp` commands allow you to set the addresses of the neighbor units that are also running BFD. Both units must be configured with BFD in order to use it.

**To configure BFD for BGP:**

```
config router bgp
    config neighbor
        edit <neighbor-IP-address>
            set bfd {enable | disable}
        next
    end
end
```

### BFD for Multihop paths

FortiGate BFD can support neighbors connected over multiple hops. When BFD is down, BGP sessions will be reset and will try to re-establish neighbor connection immediately. See BFD for multihop path for BGP on page 819 for more information.

**To configure BFD for multihop paths:**

```
config router {bfd | bfd6}
    config multihop-template
        edit <ID>
            set src <IP address/netmask>
            set dst <IP address/netmask>
            set bfd-desired-min-tx <integer>
            set bfd-required-min-rx <integer>
            set bfd-detect-mult <integer>
            set auth-mode {none | md5}
            set md5-key <password>
        next
    end
end
```

<!-- page 818 -->
### BFD enabled BGP graceful restart

You can add a BFD enabled BGP neighbor as a static BFD neighbor using the following command. This example shows how to add a BFD neighbor with IP address 172.20.121.23 that is on the network connected to port4:

```
config router bfd
    config neighbor
        edit 172.20.121.23
            set port4
        next
    end
end
```

The FGCP supports graceful restart of BFD enabled BGP neighbors. The `config router bfd` command is needed as the BGP auto-start timer is 5 seconds. After HA failover, BGP on the new primary unit has to wait for 5 seconds to connect to its neighbors, and then register BFD requests after establishing the connections. With static BFD neighbors, BFD requests and sessions can be created as soon as possible after the failover. The `get` `router info bfd requests` command shows the BFD peer requests.

A BFD session created for a static BFD neighbor/peer request will initialize its state as `INIT` instead of `DOWN` and its detection time as `bfd-required-min-rx * bfd-detect-mult milliseconds`.

When a BFD control packet with nonzero `your_discr` is received, if no session can be found to match the `your_` `discr`, instead of discarding the packet, other fields in the packet, such as addressing information, are used to choose one session that was just initialized, with zero as its remote discriminator.

When a BFD session in the up state receives a control packet with zero as `your_discr` and down as the state, the session will change its state to down, but will not notify this down event to BGP and/or other registered clients.

### Troubleshooting BFD

You can troubleshoot BFD using the following commands:

```
# get router {info | info6} bfd neighbor
# get router {info | info6} bfd neighbor detail
# get router {info | info6} bfd requests
# diagnose sniffer packet any <filter> <sniffer count>
# diagnose debug application bfdd <debug level>
# diagnose debug enable
```

<!-- page 819 -->
For example:

```
# get router info bfd neighbor detail
OurAddress NeighAddress State Interface LDesc/RDesc
10.56.242.195 10.56.242.129 UP port1 1/1
...
Registered protocols: OSPF BGP
```

The possible `Registered protocols` are:

| **Option** | **Description** |
|---|---|
| static | static BFD |
| external | from routes other than existing routing protocol |
| BGP | from BGP protocol |
| OSPF | from OSPF protocol |
| pim-sm | from PIM sparse-mode protocol |

### BFD for multihop path for BGP

In BFD, a FortiGate can support neighbors connected over multiple hops. When BFD is down, BGP sessions are reset and will try to immediately re-establish neighbor connections. Previously, BFD was only supported when two routers or FortiGates were directly connected on the same network.

```
config router {bfd | bfd6}
    config multihop-template
        edit <ID>
            set src <class_IP/netmask>
            set dst <class_IP/netmask>
            set bfd-desired-min-tx <integer>
            set bfd-required-min-rx <integer>
            set bfd-detect-mult <integer>
            set auth-mode {none | md5}
            set md5-key <password>
        next
    end
end
```

| `src <class_IP/netmask>` | Enter the source prefix. |
|---|---|
| `dst <class_IP/netmask>` | Enter the destination prefix. |
| `bfd-desired-min-tx <integer>` | Set the BFD desired minimal transmit interval, in milliseconds (100 - 30000, default = 250). |
| `bfd-required-min-rx` `<integer>` | Set the BFD required minimal transmit interval, in milliseconds (100 - 30000, default = 250). |
| `bfd-detect-mult <integer>` | Set the BFD detection multiplier (3 - 50, default = 3). |
| `auth-mode {none \| md5}` | Set the authentication mode (none or meticulous MD5). |
| `md5-key <password>` | Enter the password. |

<!-- page 820 -->

### Example

This example includes IPv4 and IPv6 BFD neighbor configurations. The BFD neighbor is also a BGP neighbor that is in a different AS.

**To configure BFD with multihop BGP paths:**

**1.** Enable BFD on all interfaces:

```
config system settings
    set bfd enable
end
```

**2.** Enable BFD on port1 and ignore the global configuration:

```
config system interface
    edit "port1"
        set bfd enable
    next
end
```

**3.** Configure the BGP neighbors:

```
config router bgp
    set as 65412
    set router-id 1.1.1.1
    config neighbor
        edit "172.16.201.2"
            set bfd enable
            set ebgp-enforce-multihop enable
            set soft-reconfiguration enable
            set remote-as 65050
        next
        edit "2000:172:16:201::2"
            set bfd enable
            set ebgp-enforce-multihop enable
            set soft-reconfiguration enable
            set remote-as 65050
        next
    end
end
```

<!-- page 821 -->
**4.** Configure the IPv4 BFD:

```
config router bfd
    config multihop-template
        edit 1
            set src 172.16.200.0 255.255.255.0
            set dst 172.16.201.0 255.255.255.0
            set auth-mode md5
            set md5-key **********
        next
    end
end
```

**5.** Configure the IPv6 BFD:

```
config router bfd6
    config multihop-template
        edit 1
            set src 2000:172:16:200::/64
            set dst 2000:172:16:201::/64
        next
    end
end
```

**Testing the connection**

**1.** Verify the BFD status for IPv4 and IPv6:

```
# get router info bfd requests
BFD Peer Requests:
    client types(ct in 0x): 01=external 02=static
        04=ospf 08=bgp 10=pim-sm
src=172.16.200.1
                     dst=172.16.201.2
                                          ct=08 ifi=9 type=SM
# get router info bfd neighbor
OurAddress
                NeighAddress
                                State
                                            Interface
                                                           LDesc/RDesc
172.16.200.1
                172.16.201.2
                                UP
                                            port1
                                                           5/3/M
# get router info6 bfd requests
BFD Peer Requests:
    client types(ct in 0x): 01=external 02=static
        04=ospf 08=bgp 10=pim-sm
src=2000:172:16:200::1
dst=2000:172:16:201::2
ct=08 ifi=9 type=SM
# get router info6 bfd neighbor
OurAddress: 2000:172:16:200::1
NeighAddress: 2000:172:16:201::2
State: UP Interface: port1 Desc: 6/4 Multi-hop
```

<!-- page 822 -->
**2.** Verify the BGP status and the BGP routing table:

```
# get router info bgp summary
VRF 0 BGP router identifier 1.1.1.1, local AS number 65412
BGP table version is 11
3 BGP AS-PATH entries
0 BGP community entries
Neighbor
                   V
                             AS MsgRcvd MsgSent
                                                 TblVer
                                                         InQ OutQ Up/Down
                                                                           State/PfxRcd
172.16.201.2
                   4
                          65050
                                    185
                                            187
                                                     10
                                                           0
                                                                0 00:54:20
                                                                                  4
2000:172:16:201::2 4
                          65050
                                    159
                                            160
                                                     10
                                                           0
                                                                0 00:54:24
                                                                                  4
Total number of neighbors 2
# get router info routing-table bgp
Routing table for VRF=0
B
        172.28.1.0/24 [20/0] via 172.16.201.2 (recursive via 172.16.200.4, port1), 00:54:32
B
        172.28.2.0/24 [20/0] via 172.16.201.2 (recursive via 172.16.200.4, port1), 00:54:32
B
        172.28.5.0/24 [20/0] via 172.16.201.2 (recursive via 172.16.200.4, port1), 00:54:32
B
        172.28.6.0/24 [20/0] via 172.16.201.2 (recursive via 172.16.200.4, port1), 00:54:32
# get router info6 bgp summary
VRF 0 BGP router identifier 1.1.1.1, local AS number 65412
BGP table version is 8
3 BGP AS-PATH entries
0 BGP community entries
Neighbor
                   V
                             AS MsgRcvd MsgSent
                                                 TblVer
                                                         InQ OutQ Up/Down
                                                                           State/PfxRcd
172.16.201.2
                   4
                          65050
                                    185
                                            187
                                                      7
                                                           0
                                                                0 00:54:24
                                                                                  3
2000:172:16:201::2 4
                          65050
                                    159
                                            160
                                                      7
                                                           0
                                                                0 00:54:28
                                                                                  3
Total number of neighbors 2
# get router info6 routing-table bgp
Routing table for VRF=0
B
        2000:172:28:1::/64 [20/0] via 2000:172:16:201::2 (recursive via 2000:172:16:200::4,
port1), 00:54:40
B
        2000:172:28:2::/64 [20/0] via 2000:172:16:201::2 (recursive via 2000:172:16:200::4,
port1), 00:54:40
B
        2000:172:28:3::/64 [20/0] via 2000:172:16:201::2 (recursive via 2000:172:16:200::4,
port1), 00:54:40
```

**3.** Simulate a disruption to the BFD connection. The BFD neighbor is lost:

```
# get router info bfd neighbor
OurAddress
                NeighAddress
                                State
                                            Interface
                                                           LDesc/RDesc
# get router info6 bfd neighbor
```

<!-- page 823 -->
**4.** The BGP neighbor is reset, and the FortiGate attempts to re-establish a connection with the neighbor. The timers are reset once the neighbor connection is re-established:

```
# get router info bgp summary
VRF 0 BGP router identifier 1.1.1.1, local AS number 65412
BGP table version is 12
4 BGP AS-PATH entries
0 BGP community entries
Neighbor
                   V
                             AS MsgRcvd MsgSent
                                                 TblVer
                                                         InQ OutQ Up/Down
                                                                           State/PfxRcd
172.16.201.2
                   4
                          65050
                                    189
                                            192
                                                     11
                                                           0
                                                                0 00:00:11
                                                                                  4
2000:172:16:201::2 4
                          65050
                                    165
                                            167
                                                     12
                                                           0
                                                                0 00:00:08
                                                                                  4
Total number of neighbors 2
# get router info6 bgp summary
VRF 0 BGP router identifier 1.1.1.1, local AS number 65412
BGP table version is 10
4 BGP AS-PATH entries
0 BGP community entries
Neighbor
                   V
                             AS MsgRcvd MsgSent
                                                 TblVer
                                                         InQ OutQ Up/Down
                                                                           State/PfxRcd
172.16.201.2
                   4
                          65050
                                    189
                                            192
                                                      8
                                                           0
                                                                0 00:00:15
                                                                                  3
2000:172:16:201::2 4
                          65050
                                    165
                                            167
                                                      9
                                                           0
                                                                0 00:00:12
                                                                                  3
Total number of neighbors 2
```

**5.** The BGP routes are learned again, and there are new timers in the route tables:

```
# get router info routing-table bgp
Routing table for VRF=0
B
        172.28.1.0/24 [20/0] via 172.16.201.2 (recursive via 172.16.200.4, port1), 00:00:15
B
        172.28.2.0/24 [20/0] via 172.16.201.2 (recursive via 172.16.200.4, port1), 00:00:15
B
        172.28.5.0/24 [20/0] via 172.16.201.2 (recursive via 172.16.200.4, port1), 00:00:15
B
        172.28.6.0/24 [20/0] via 172.16.201.2 (recursive via 172.16.200.4, port1), 00:00:15
# get router info6 routing-table bgp
Routing table for VRF=0
B
        2000:172:28:1::/64 [20/0] via 2000:172:16:201::2 (recursive via 2000:172:16:200::4,
port1), 00:00:13
B
        2000:172:28:2::/64 [20/0] via 2000:172:16:201::2 (recursive via 2000:172:16:200::4,
port1), 00:00:13
B
        2000:172:28:3::/64 [20/0] via 2000:172:16:201::2 (recursive via 2000:172:16:200::4,
port1), 00:00:13
```

## Routing objects

The following objects can be configured from the *Network > Routing Objects* page:

- Route maps on page 824

- Access lists on page 828

<!-- page 824 -->

- Prefix lists on page 831

- AS path lists on page 834

- AS path prepending on page 835

- Community lists on page 837

### Route maps

Route maps are a powerful tool to apply custom actions to dynamic routing protocols based on specific conditions. They are used primarily in BGP to manipulate routes advertised by the FortiGate (`route-map-out`) or received routes from other BGP routers (`route-map-in`).

For the order in which route maps are evaluated relative to other BGP filters, see BGP route filter hierarchy on page 750.

Route maps can be used in OSPF for conditional `default-information-originate`, filtering external routes, or matching specific routes for redistribution. Similarly, route maps can be used by RIP to match routes for redistribution.

A route map may have multiple rules that are processed in the ascending order of their rule ID numbers. The rule ID number determines the order of evaluation, where each rule has an action to permit or deny. If the action is not set, the default action is to permit.

When new are added to an existing route map, they may be shown at the end of the configuration list, regardless of their assigned rule ID. This visual arrangement does not impact functionality; FortiOS processes the rules according to their numerical IDs, and not their position in the route map configuration. For example, if a new rule with ID 15 is added to a route map that already contains rules with IDs 10, 20, 30, and 40, the new rule might appear at the bottom of the list in the configuration. Despite this placement, FortiOS will process the rules in the ascending order of Rule ID number: 10, 15, 20, 30, then 40.

To enhance readability and maintain an organized configuration, it is recommended to arrange the rules sequentially by their IDs. This can be achieved by deleting and re-adding the rules in the desired order during a maintenance window to avoid traffic disruption. Alternatively, using a text editor to reorder the rules before applying them to the FortiOS configuration can streamline this process.

The rules have criteria for matching a route based on various attributes, or setting attributes based on a matched route. For example, a route map can be used to match BGP routes with a certain community string, and then set an AS path to the matching route. This can be applied to a BGP neighbor by configuring the route map in the settings for that neighbor.

**To configure a route map that matches criteria based on other routing objects:**

```
config router route-map
    edit <name>
        config rule
            edit <id>
                set action {permit | deny}
                set match-as-path <string>
                set match-community <string>
                set match-ip-address <string>
                set match-ip6-address <string>
                set match-ip-nexthop <string>
                set match-ip6-nexthop <string>
            next
        end
    next
end
```

<!-- page 825 -->
| **Option** | **Description** |
|---|---|
| `match-as-path <string>` | Match a BGP AS path list. |
| `match-community <string>` | Match a BGP community list. |
| `match-ip-address <string>` | Match an IPv4 address permitted by `access-list` or `prefix-list`. |
| `match-ip6-address <string>` | Match an IPv6 address permitted by `access-list6` or `prefix-list6`. |
| `match-ip-nexthop <string>` | Match a next hop IPv4 address passed by `access-list` or `prefix-list`. |
| `match-ip6-nexthop <string>` | Match a next hop IPv6 address passed by `access-list6` or `prefix-list6`. |

Route maps can be used by various routing protocols, such as RIP, OSPF, and BGP.

**To use a route map with RIP:**

```
config router rip
    config redistribute
        edit <name>
            set routemap <string>
        next
    end
end
```

**To use a route map with OSPF:**

```
config router ospf
    set default-information-route-map <string>
    set distribute-route-map-in <string>
    config redistribute <string>
        set routemap <string>
    end
end
```

| **Option** | **Description** |
|---|---|
| `default-information-route-` `map <string>` | Enter the default information route map. |
| `distribute-route-map-in` `<string>` | Enter the route map to filter incoming external routes. |
| `redistribute <string>` | Configure the redistribute protocol. |

<!-- page 826 -->

**To use a route map with BGP:**

```
config router bgp
    config neighbor
        edit <ip>
            set route-map-in <string>
            set route-map-in6 <string>
            set route-map-in-vpnv4 <string>
            set route-map-out <string>
            set route-map-out-preferable <string>
            set route-map-out6 <string>
            set route-map-out6-preferable <string>
            set route-map-out-vpnv4 <string>
            set route-map-out-vpnv4-preferable <string>
        next
    end
    config network
        edit <id>
            set prefix <IP/netmask>
            set route-map <string>
        next
    end
    config redistribute <string>
        set route-map <string>
    end
end
```

| **Option** | **Description** |
|---|---|
| `route-map-in <string>` | Enter the IPv4 inbound route map filter. |
| `route-map-in6 <string>` | Enter the IPv6 inbound route map filter. |
| `route-map-in-vpnv4 <string>` | Enter the VPNv4 inbound route map filter. |
| `route-map-out <string>` | Enter the IPv4 outbound route map filter. |
| `route-map-out-preferable` `<string>` | Enter the IPv4 outbound route map filter if the peer is preferred. |
| `route-map-out6 <string>` | Enter the IPv6 outbound route map filter. |
| `route-map-out6-preferable` `<string>` | Enter the IPv6 outbound route map filter if the peer is preferred. |
| `route-map-out-vpnv4 <string>` | Enter the VPNv4 outbound route map filter. |
| `route-map-out-vpnv4-` `preferable <string>` | Enter the VPNv4 outbound route map filter if the peer is preferred. |
| `route-map <string>` | Enter the route map to modify the generated route. |
| `redistribute <string>` | Configure the redistribute protocol. |

<!-- page 827 -->

**To use a route map with BGP conditional advertisement:**

```
config router bgp
    set as <AS_number>
    config neighbor
        edit <ip>
            set remote-as <AS_number>
            config conditional-advertise
                edit <advertise-routemap>
                    set condition-routemap <name1>, <name2>, ...
                    set condition-type {exist | non-exist}
                next
            end
        next
    end
end
```

| **Option** | **Description** |
|---|---|
| `<advertise-routemap>` | Edit the advertising route map. |
| `condition-routemap <name1>,` `<name2>, ...` | Enter the list of conditional route maps. |

**To configure a preferred outbound route in the GUI:**

**1.** Configure a route map. **2.** Go to *Network > BGP* and click *Create New* in the *Neighbors* or *Neighbor Groups* tables. **3.** Enable *Active IPv4* to configure *IPv4 Filtering*. **4.** Enable *Preferred outbound route map*, then select a route map from the drop-down list. IPv4 neighbor:

IPv4 neighbor group:

<!-- page 828 -->

**5.** Enable *Active IPv6* to configure *IPv6 Filtering*. **6.** Enable *Preferred outbound route map*, then select a route map from the drop-down list. IPv6 neighbor:

IPv6 neighbor group:

**7.** Configure the remaining settings as needed, then click *OK*.

### Access lists

Access lists are simple lists used for filtering routes based on a prefix consisting of an IPv4 or IPv6 address and netmask.

For the order in which access lists used as distribute lists are evaluated relative to other BGP filters, see BGP route filter hierarchy on page 750.

<!-- page 829 -->

**To configure an IPv4 access list:**

```
config router access-list
    edit <name>
        config rule
            edit <id>
                set action {permit | deny}
                set prefix <IPv4_address>
                set wildcard <wildcard_filter>
                set exact-match {enable | disable}
            next
        end
    next
end
```

**To configure an IPv6 access list:**

```
config router access-list6
    edit <name>
        config rule
            edit <id>
                set action {permit | deny}
                set prefix <IPv6_address>
                set exact-match {enable | disable}
            next
        end
    next
end
```

In RIP, an access list can be used in the `distribute-list` setting to filter received or advertised routes, or in an `offset-list` to offset the hop count metric for a specific prefix.

**To use an access list in RIP:**

```
config router rip
    config distribute-list
        edit <id>
            set direction {in | out}
            set listname <string>
        next
    end
    config offset-list
        edit <id>
            set direction {in | out}
            set access-list <string>
            set offset <integer>
        next
    end
end
```

<!-- page 830 -->
| **Option** | **Description** |
|---|---|
| `listname <string>` | Enter the distribute access or prefix list name. |
| `access-list <string>` | Enter the access list name. |

In OSPF, an access list can be used in the `distribute-list-in` setting to act as a filter to prevent a certain route from being inserted into the routing table. An access list can also be used in the `distribute-list` to filter the routes that can be distributed from other protocols.

**To use an access list in OSPF:**

```
config router ospf
    set distribute-list-in <string>
    config distribute-list
        edit <id>
            set access-list <string>
            set protocol {connected | static | rip}
        next
    end
end
```

| **Option** | **Description** |
|---|---|
| `distribute-list-in <string>` | Enter the filter for incoming routes. |
| `access-list <string>` | Enter the access list name. |

In BGP, an access list can be used to filter updates from a neighbor or to a neighbor.

**To use an access list in BGP:**

```
config router bgp
    config neighbor
        edit <ip>
            set distribute-list-in <string>
            set distribute-list-in6 <string>
            set distribute-list-in-vpnv4 <string>
            set distribute-list-out <string>
            set distribute-list-out6 <string>
            set distribute-list-out-vpnv4 <string>
        next
    end
end
```

| **Option** | **Description** |
|---|---|
| `distribute-list-in <string>` | Enter the filter for IPv4 updates from this neighbor. |
| `distribute-list-in6 <string>` | Enter the filter for IPv6 updates from this neighbor. |
| **Option** | **Description** |
| `distribute-list-in-vpnv4` `<string>` | Enter the filter for VPNv4 updates from this neighbor. |
| `distribute-list-out <string>` | Enter the filter for IPv4 updates to this neighbor. |
| `distribute-list-out6` `<string>` | Enter the filter for IPv6 updates to this neighbor. |
| `distribute-list-out-vpnv4` `<string>` | Enter the filter for VPNv4 updates to this neighbor. |

<!-- page 831 -->

In a route map, an access list can be used to match IP addresses and next hops.

**To use an access list in a route map:**

```
config router route-map
    edit <name>
        config rule
            edit <id>
                set match-ip-address <string>
                set match-ip6-address <string>
                set match-ip-nexthop <string>
                set match-ip6-nexthop <string>
            next
        end
    next
end
```

| **Option** | **Description** |
|---|---|
| `match-ip-address <string>` | Match an IPv4 address permitted by `access-list` or `prefix-list`. |
| `match-ip6-address <string>` | Match an IPv6 address permitted by `access-list6` or `prefix-list6`. |
| `match-ip-nexthop <string>` | Match a next hop IPv4 address passed by `access-list` or `prefix-list`. |
| `match-ip6-nexthop <string>` | Match a next hop IPv6 address passed by `access-list6` or `prefix-list6`. |

### Prefix lists

Similar to access lists, prefix lists are simple lists used for filtering routes based on a prefix consisting of an IPv4 or IPv6 address and netmask, but they use settings to specify the minimum (`ge`, greater than or equal) and maximum (`le`, less than or equal) prefix length to be matched. For example, a prefix of 10.0.0.0/8 with a `ge` of 16 will match anything in the 10.0.0.0/8 network with /16 or above; 10.10.0.0/16 will match, and 10.10.0.0/12 will not match.

For the order in which prefix lists are evaluated relative to other BGP filters, see BGP route filter hierarchy on page 750.

<!-- page 832 -->

**To configure an IPv4 prefix list:**

```
config router prefix-list
    edit "prefix-list1"
        config rule
            edit 1
                set action {permit | deny}
                set prefix <IPv4_address>
                set ge <integer>
                set le <integer>
            next
        end
    next
end
```

**To configure an IPv6 prefix list:**

```
config router prefix-list6
    edit "prefix-list-IPv6"
        config rule
            edit 1
                set action {permit | deny}
                set prefix6 <IPv6_address>
                set ge <integer>
                set le <integer>
            next
        end
    next
end
```

In RIP, an prefix list can be used in the `distribute-list` setting to filter received or advertised routes.

**To use a prefix list in RIP:**

```
config router rip
    config distribute-list
        edit <id>
            set listname <string>
        next
    end
end
```

| **Option** | **Description** |
|---|---|
| `listname <string>` | Enter the distribute access or prefix list name. |

In OSPF, a prefix list can be used in the `distribute-list-in` setting to act as a filter to prevent a certain route from being inserted into the routing table.

<!-- page 833 -->

**To use a prefix list in OSPF:**

```
config router ospf
    set distribute-list-in <string>
end
```

| **Option** | **Description** |
|---|---|
| `distribute-list-in <string>` | Enter the filter for incoming routes. |

In BGP, a prefix list can be used to filter updates from a neighbor or to a neighbor.

**To use a prefix list in BGP:**

```
config router bgp
    config neighbor
        edit <ip>
            set prefix-list-in <string>
            set prefix-list-in6 <string>
            set prefix-list-in-vpnv4 <string>
            set prefix-list-out <string>
            set prefix-list-out6 <string>
            set prefix-list-out-vpnv4 <string>
        next
    end
end
```

| **Option** | **Description** |
|---|---|
| `prefix-list-in <string>` | Enter the IPv4 inbound filter for updates from this neighbor. |
| `prefix-list-in6 <string>` | Enter the IPv6 inbound filter for updates from this neighbor. |
| `prefix-list-in-vpnv4` `<string>` | Enter the inbound filter for VPNv4 updates from this neighbor. |
| `prefix-list-out <string>` | Enter the IPv4 outbound filter for updates to this neighbor. |
| `prefix-list-out6 <string>` | Enter the IPv6 outbound filter for updates to this neighbor. |
| `prefix-list-out-vpnv4` `<string>` | Enter the outbound filter for VPNv4 updates to this neighbor. |

In a route map, a prefix list can be used to match IP addresses and next hops.

**To use a prefix list in a route map:**

```
config router route-map
    edit <name>
        config rule
            edit <id>
                set match-ip-address <string>
                set match-ip6-address <string>
                set match-ip-nexthop <string>
                set match-ip6-nexthop <string>
            next
        end
    next
end
```

<!-- page 834 -->
| **Option** | **Description** |
|---|---|
| `match-ip-address <string>` | Match an IPv4 address permitted by `access-list` or `prefix-list`. |
| `match-ip6-address <string>` | Match an IPv6 address permitted by `access-list6` or `prefix-list6`. |
| `match-ip-nexthop <string>` | Match a next hop IPv4 address passed by `access-list` or `prefix-list`. |
| `match-ip6-nexthop <string>` | Match a next hop IPv6 address passed by `access-list6` or `prefix-list6`. |

### AS path lists

AS path lists use regular expressions to compare and match the AS_PATH attribute for a BGP route. They can be used to filter inbound or outbound routes from a BGP neighbor, or as matching criteria in a route map to match an AS_PATH in a BGP route.

For the order in which AS path lists (filter lists) are evaluated relative to other BGP filters, see BGP route filter hierarchy on page 750.

**To configure an AS path list:**

```
config router aspath-list
    edit <name>
        config rule
            edit <id>
                set action {deny | permit}
                set regexp <string>
            next
        end
    next
end
```

**To use an AS path list in BGP:**

```
config router bgp
    config neighbor
        edit <ip>
            set filter-list-in <string>
            set filter-list-in6 <string>
            set filter-list-out <string>
            set filter-list-out6 <string>
        next
    end
end
```

<!-- page 835 -->
| **Option** | **Description** |
|---|---|
| `filter-list-in <string>` | Enter the BGP filter for IPv4 inbound routes. |
| `filter-list-in6 <string>` | Enter the BGP filter for IPv6 inbound routes. |
| `filter-list-out <string>` | Enter the BGP filter for IPv4 outbound routes. |
| `filter-list-out6 <string>` | Enter the BGP filter for IPv6 outbound routes. |

**To use an AS path list in a route map:**

```
config router route-map
    edit <name>
        config rule
            edit <id>
                set match-as-path <string>
            next
        end
    next
end
```

| **Option** | **Description** |
|---|---|
| `match-as-path <string>` | Match a BGP AS path list. |

### AS path prepending

AS path prepending is a BGP traffic-engineering technique that makes a route less preferred by artificially lengthening the route's AS_PATH attribute. Because BGP prefers the shortest AS path to a destination, repeating (prepending) one or more AS numbers in the path causes peers to treat that route as a less desirable path.

AS path prepending is commonly used when the same network is advertised from two or more sites, and one site should be preferred as primary, with the other used only as a backup for redundancy.

Prepending is configured using the `set-aspath` field of a route map rule and applied outbound to a BGP neighbor with `route-map-out`.

### eBGP only

AS path prepending only affects eBGP (BGP between different autonomous systems). The AS_PATH attribute is not modified for routes exchanged over iBGP (BGP within the same AS), so prepending has no effect on iBGP route selection. To influence route preference within an AS, use other BGP attributes instead, such as weight, local preference, or IGP metrics.

### Configuring AS path prepending

The following example prepends the local AS three times to routes advertised to a specific eBGP neighbor, making the path less preferred than an alternate, unprepended advertisement of the same prefix from another site.

<!-- page 836 -->

```
config router route-map
    edit "to_MPLS_NETWORK"
        config rule
            edit 1
                set match-ip-address "to_MPLS_NETWORK"
                set set-aspath "65002" "65002" "65002"
            next
        end
    next
end
config router bgp
    set as 65003
    set router-id 10.5.20.173
    config neighbor
        edit "10.5.18.68"
            set remote-as 65001
            set route-map-out "to_MPLS_NETWORK"
        next
    end
end
```

The prefix to which the route map applies is typically scoped with a `match-ip-address` reference to a prefix list. See Prefix lists on page 831 and Route maps on page 824.

Verify the prepended path on the receiving router:

```
# get router info bgp network
   Network
                         Next Hop
                                             Metric LocPrf Weight RouteTag Path
*> 10.190.0.0/20
                    10.5.22.4
                                             0
                                                          0
                                                                   0 65002 ? <-/1>
*
                    10.5.20.173
                                             0
                                                          0
                                                                   0 65003 65002 65002 65002 ? <-
/-> <<<<
```

The AS path column shows the local AS repeated the configured number of times, for example `65003 65002` `65002 65002`, alongside the shorter, more-preferred path from the primary site.

### Repeating an AS number in set-aspath

`set-aspath` is a table of strings, not a single string, so each repetition of an AS number must be supplied as its own quoted entry:

```
set set-aspath "65002" "65002" "65002"
```

Supplying the same AS number as a single quoted string (`set set-aspath "65002 65002 65002"`) does not repeat it. FortiOS accepts the command but stores only one occurrence. Always split repeated AS numbers into separate quoted entries so each is applied.

### Maximum set-aspath length

`set-aspath` has a maximum length in characters, which limits the number and size of the AS numbers that can be prepended in a single rule.

<!-- page 837 -->

- In FortiOS releases before 8.0.0, this limit is 79 characters. With 4-byte AS numbers (up to 10 digits each, for example `4259970537`), this allows prepending roughly 7 repetitions before the command is rejected.

- FortiOS 8.0.0 increases the `set-aspath` limit from 79 to 255 characters, allowing longer AS paths to be prepended in a single route map rule. This is useful with 4-byte AS numbers, where each repetition can consume up to 10 characters, and with large-scale networks that use longer prepended paths as part of self-healing or multi-path traffic-engineering designs.

If a prepended AS path still exceeds the configured limit, split it across multiple route map rules, or reconsider whether such a long prepend is necessary. In most designs, 3–5 repetitions is enough to make a path clearly less preferred without exhausting the field limit.

### Community lists

Community lists provide a means to filter BGP routes using a community string. They can be applied in a route map to match routes that have the community string defined in the community list.

**To configure a community list:**

```
config router community-list
    edit <name>
        set type {standard | expanded}
        config rule
            edit <id>
                set action {deny | permit}
                set regexp <string>
                set match <string>
            next
        end
    next
end
```

**To use a community list in a route map to match a BGP community:**

```
config router route-map
    edit <name>
        config rule
            edit <id>
                set match-community <string>
            next
        end
    next
end
```

| **Option** | **Description** |
|---|---|
| `match-community <string>` | Match a BGP community list. |

<!-- page 838 -->

In an SD-WAN deployment, a remote BGP router or spoke may communicate a preferred interface or path to route traffic using a community string. See Using BGP tags with SD-WAN rules on page 1657 and Controlling traffic with BGP route mapping and service rules on page 1663 for examples.
