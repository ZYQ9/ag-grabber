---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "System"
title: "High Availability"
pages: [3738, 3941]
---

# High Availability

<!-- page 3738 -->

Whether your FortiGate is used as a security gateway, an internal segmentation firewall, in the cloud, or in an MSSP environment, as long as there is critical traffic passing through it, there is risk of it being a single point of failure. Physical outages can occur due to power failures, physical link failures, transceiver failures, or power supply failures. Non-physical outages can be caused by routing, resource issues, or kernel panic.

Network outages cause disruptions to business operations, downtime, and frustration for users and in some situations may have financial setbacks. In designing your network and architecture, it is important to weigh the risks and consequences associated with unexpected outages.

There are many ways to build redundancy and resiliency. In a switching network, you can accomplish this by adding redundant links and switches in partial or full mesh topologies. Using redundant and aggregate links, you can avoid a single link failure causing a network to go down. Using SD-WAN, you can build redundant and intelligent WAN load balancing and failover architectures.

FortiGate HA offers several solutions for adding redundancy in the case where a failure occurs on the FortiGate, or is detected by the FortiGate through monitored links, routes, and other health checks. These solutions support fast failover to avoid lengthy network outages and disruptions to your traffic.

## FortiGate Clustering Protocol (FGCP)

FGCP provides a solution for two key requirements of critical enterprise networking components: enhanced reliability and increased performance. Enhanced reliability is achieved through device failover protection, link failover protection, and remote link failover protection. Session failover protection for most IPv4 and IPv6

<!-- page 3739 -->

sessions also contributes to enhanced reliability. Increased performance is achieved though active-active HA load balancing.

## FortiGate Session Life Support Protocol (FGSP)

In a network that already includes load balancing (either with load balancers or routers) for traffic redundancy, two entities (either standalone FortiGates or FGCP clusters) can be integrated into the load balancing configuration using the FortiGate Session Life Support Protocol (FGSP). The external load balancers or routers can distribute sessions among the FortiGates and the FGSP performs session synchronization of IPv4 and IPv6 TCP, SCTP, UDP, ICMP, expectation, and NAT sessions to keep the session tables of both entities synchronized. In the event of a failure, the load balancer can detect the failed unit and failover the sessions to other active members to continue processing the traffic.

## VRRP

FortiGates can function as primary or backup Virtual Router Redundancy Protocol (VRRP) routers. The FortiGates can quickly and easily integrate into a network that has already deployed VRRP. A FortiGate can be integrated into a VRRP group with any third-party VRRP devices, and VRRP can provide redundancy between multiple FortiGates. FortiOS supports VRRP version 2 and 3.

The following topics provide more information about each HA solution and other HA related topics:

- FGCP on page 3739

- FGSP on page 3854

- Standalone configuration synchronization on page 3914

- VRRP on page 3919

- Session failover on page 3934

## FGCP

High availability (HA) is usually required in a system where there is high demand for little downtime. There are usually hot-swaps, backup routes, or standby backup units and as soon as the active entity fails, backup entities will start functioning. This results in minimal interruption for the users.

The FortiGate Clustering Protocol (FGCP) is a proprietary HA solution whereby FortiGates can find other member FortiGates to negotiate and create a cluster. A FortiGate HA cluster consists of at least two FortiGates (members) configured for HA operation. All FortiGates in the cluster must be the same model and have the same firmware installed. Cluster members must also have the same hardware configuration (such as the same number of hard disks). All cluster members share the same configurations except for their host name and priority in the HA settings. The cluster works like a device but always has a hot backup device.

<!-- page 3740 -->

All FortiGates that are in the same HA cluster must be registered under the same FortiCare account. Registering cluster members to different FortiCare accounts will result in licensing issues and potential downtime.

### Critical cluster components

The following are critical components in an HA cluster:

- Identical heartbeat connections and interfaces: members will use this to communicate with each other. In general, a two-member cluster is most common. We recommend double back-to-back heartbeat connections (as demonstrated in the topology).

- Identical connections for internal and external interfaces: we recommend similar connections from each member to the switches for the cluster to function properly (as demonstrated in the topology).

The HA heartbeat interface communicates with each unit in the cluster using the same heartbeat interface for each member. For example, if port1 and port2 are the heartbeat interfaces for the HA cluster, then in a cluster consisting of two members:

- port1 of the primary FortiGate should be connected to port1 of the secondary FortiGate.

- port2 of the primary FortiGate should be connected to port2 of the secondary FortiGate.

### General operation

The following are best practices for general cluster operation:

- Ensure that heartbeat communication is present (see HA heartbeat interface on page 3744).

- Enable the session synchronization option in daily operation (see FGSP basic peer setup on page 3857).

- Monitor traffic flowing in and out of the interfaces.

### Failover

FGCP provides failover protection in the following scenarios:

<!-- page 3741 -->

- The active device loses power.

- A monitored interface loses a connection.

After failover occurs, the user will not notice any difference, except that the active device has changed. See Failover protection on page 3742 for more information.

### Synchronizing the configuration

FGCP uses a combination of incremental and periodic synchronization to make sure that the configuration of all cluster units is synchronized to that of the primary unit.

The following settings are not synchronized between cluster units:

- The FortiGate host name

- GUI Dashboard widgets

- HA override

- HA device priority

- The virtual cluster priority

- The system interface settings of the HA reserved management interface

- The HA default route for the reserved management interface, set using the `ha-mgmt-interface-gateway` option of the `config system ha` command

Most subscriptions and licenses are not synchronized, as each FortiGate must be licensed individually. FortiToken Mobile is an exception; they are registered to the primary unit and synchronized to the secondary units.

The primary unit synchronizes all other configuration settings, including the other HA configuration settings.

All synchronization activity takes place over the HA heartbeat link using TCP/703 and UDP/703 packets.

The following topics provide more information about FGCP:

- Failover protection on page 3742

- HA heartbeat interface on page 3744

- Unicast HA heartbeat on page 3754

- HA active-passive cluster setup on page 3755

- HA active-active cluster setup on page 3762

- HA and load balancing on page 3765

- HA virtual cluster setup on page 3768

- HA primary unit selection criteria on page 3775

- Check HA synchronization status on page 3780

- Out-of-band management with reserved management interfaces on page 3786

- In-band management on page 3792

- Upgrading FortiGates in an HA cluster on page 3793

- Distributed HA clusters on page 3794

- HA between remote sites over managed FortiSwitches on page 3795

- HA using a hardware switch to replace a physical switch on page 3800

- VDOM exceptions on page 3803

- Override FortiAnalyzer and syslog server settings on page 3805

<!-- page 3742 -->

- Routing NetFlow data over the HA management interface on page 3809

- Force HA failover for testing and demonstrations on page 3811

- Disabling stateful SCTP inspection on page 3814

- Resume IPS scanning of ICCP traffic after HA failover on page 3815

- Querying autoscale clusters for FortiGate VM on page 3818

- Cluster virtual MAC addresses on page 3819

- Abbreviated TLS handshake after HA failover on page 3828

- Session synchronization during HA failover for ZTNA proxy sessions on page 3829

- FGCP HA between FortiGates of the same model with different AC and DC PSUs on page 3832

- FGCP multi-version cluster upgrade on page 3842

- Manual failover of FortiGates deployed in an A-P architecture with VWP and using wildcard VLAN on page 3847

- Troubleshoot an HA formation on page 3852

- Monitoring VLAN interfaces on page 3853

### Failover protection

The FortiGate Clustering Protocol (FGCP) provides failover protection, meaning that a cluster can provide FortiGate services even when one of the devices in the cluster encounters a problem that would result in the complete loss of connectivity for a stand-alone FortiGate unit. Failover protection provides a backup mechanism that can be used to reduce the risk of unexpected downtime, especially in mission-critical environments.

FGCP supports failover protection in four ways:

**1.** If a link fails. **2.** If a device loses power. **3.** If an SSD fails. **4.** If memory utilization exceeds the threshold for a specified amount of time.

When session-pickup is enabled in the HA settings, existing TCP session are kept, and users on the network are not impacted by downtime as the traffic can be passed without reestablishing the sessions.

### When and how the failover happens

**1. Link fails**

Before triggering a failover when a link fails, the administrator must ensure that monitor interfaces are configured. Normally, the internal interface that connects to the internal network, and an outgoing interface for traffic to the internet or outside the network, should be monitored. Any of those links going down will trigger a failover.

**2. Loss of power for active unit**

When an active (primary) unit loses power, a backup (secondary) unit automatically becomes the active, and the impact on traffic is minimal. There are no settings for this kind of fail over.

<!-- page 3743 -->

**3. SSD failure**

An HA failover can be triggered by an SSD failure.

**To enable an SSD failure triggering HA fail over:**

```
config system ha
    set ssd-failover enable
end
```

**4. Memory utilization**

An HA failover can be triggered when memory utilization exceeds the threshold for a specific amount of time.

Memory utilization is checked at the configured sample rate (`memory-failover-sample-rate`). If the utilization is above the threshold (`memory-failover-threshold`) every time that it is sampled for the entire monitor period (`memory-failover-monitor-period`), then a failover is triggered.

If the FortiGate meets the memory utilization conditions to cause failover, but the last memory triggered failover happened within the timeout period (`memory-failover-flip-timeout`), then the failover does not occur. Other HA cluster members can still trigger memory based failovers if they meet the criteria and have not already failed within the timeout period.

After a memory based failover from FortiGate A to FortiGate B, if the memory usage on FortiGate A goes down below the threshold but the memory usage on FortiGate B is still below the threshold, then a failover is triggered, and FortiGate A becomes the primary device.

When you disable memory based failover, a new HA primary selection occurs to determine the primary device.

**To configure memory based HA failover:**

```
config system ha
    set memory-based-failover {enable | disable}
    set memory-failover-threshold <integer>
    set memory-failover-monitor-period <integer>
    set memory-failover-sample-rate <integer>
    set memory-failover-flip-timeout <integer>
end
```

| `memory-based-failover` `{enable \| disable}` | Enable/disable memory based failover (default = disable). |
|---|---|
| `memory-failover-threshold` `<integer>` | The memory usage threshold to trigger a memory based failover, in percentage (0 - 95, 0 = use the conserve mode threshold, default = 0). |
| `memory-failover-monitor-` `period <integer>` | The duration of the high memory usage before a memory based failover is triggered, in seconds (1 - 300, default = 60). |
| `memory-failover-sample-rate` `<integer>` | The rate at which memory usage is sampled in order to measure memory usage, in seconds (1 - 60, default = 1). |
| `memory-failover-flip-timeout` `<integer>` | The time to wait between subsequent memory based failovers, in minutes (6 - 2147483647, default = 6). |

<!-- page 3744 -->

### Configuring HA failover time

On supported models, the HA heartbeat interval unit can be changed from the 100ms default to 10ms. This allows for a failover time of less than 50ms, depending on the configuration and the network.

```
config system ha
    set hb-interval-in-milliseconds {100ms | 10ms}
end
```

In this example, the HA heartbeat interval unit is changed from 100ms to 10ms. As the default heartbeat interval is two, this means that a heartbeat is sent every 20ms. The number of lost heartbeats that signal a failure is also changed to two. So, after two consecutive heartbeats are lost, a failover will be detected in 40ms.

**To configure the HA failover time:**

```
config system ha
    set group-id 240
    set group-name "300D"
    set mode a-p
    set password **********
    set hbdev "port3" 50 "port5" 100
    set hb-interval 2
    set hb-interval-in-milliseconds 10ms
    set hb-lost-threshold 2
    set override enable
    set priority 200
end
```

### HA heartbeat interface

The HA heartbeat allows cluster units to communicate with each other. The heartbeat consists of hello packets that are sent at regular intervals by the heartbeat interface of all cluster units. The hello packets describe the state of the cluster unit (including communication sessions) and are used by other cluster units to keep the cluster synchronized. While the cluster is operating, the HA heartbeat confirms that all cluster units are functioning normally.

HA heartbeat packets are Layer 2 Ethernet frames that use EtherType values of 0x8890 and 0x8891 rather than 0x0800 for normal 802.3 IP packets. The default time interval between HA heartbeats is 200 ms.

As a best practice, it is recommended to isolate the heartbeat devices from the user networks by connecting the heartbeat devices to a dedicated switch that is not connected to any network. The heartbeat packets contain sensitive information about the cluster configuration and may use a considerable amount of network

<!-- page 3745 -->

bandwidth. If the cluster consists of two FortiGates, connect the heartbeat device interfaces back-to back using a crossover cable. If there are more than two FortiGates, each heartbeat interface should be connected to a dedicated switch. For example, in a four-member HA cluster with two heartbeat interfaces, there would be two switches (one switch dedicated to each interface).

Upon starting up, a FortiGate configured for HA broadcasts HA heartbeat hello packets from its HA heartbeat interface to find other FortiGates configured to operate in HA mode. If two or more FortiGates operating in HA mode connect with each other, they compare HA configurations (mode, password, and group ID). If the HA configurations match, then the units negotiate to form a cluster.

The HA heartbeat interface communicates with each unit in the cluster using the same heartbeat interface for each member. For example, if port1 and port2 are the heartbeat interfaces for the HA cluster, then in a cluster consisting of two members:

- port1 of the primary FortiGate should be connected to port1 of the secondary FortiGate.

- port2 of the primary FortiGate should be connected to port2 of the secondary FortiGate.

### Configuring an HA heartbeat interface

A heartbeat interface is an Ethernet network interface in a cluster that is used by the FGCP for HA heartbeat communications between cluster units.

By default, two interfaces are configured to be heartbeat interfaces on most FortiGate models. The heartbeat interface configuration can be changed to select an additional or different heartbeat interface. It is possible to select only one heartbeat interface; however, this is not a recommended configuration (see Split brain scenario on page 3746).

Another important setting in the HA configuration is the heartbeat interface priority. In all cases, the heartbeat interface with the highest priority is used for all HA heartbeat communication. If the interface fails or becomes disconnected, then the selected heartbeat interface with the next highest priority handles all HA heartbeat communication.

If more than one heartbeat interface has the same priority, the heartbeat interface with the highest priority that is also highest in the heartbeat interface list is used for all HA heartbeat communication. If this interface fails or becomes disconnected, then the selected heartbeat interface with the highest priority that is next highest in the list handles all heartbeat communication (see Selecting heartbeat packets and interfaces on page 3747).

The default heartbeat interface configuration sets the priority of both heartbeat interfaces to 50, and the range is 0 to 512. When selecting a new heartbeat interface, the default priority is 0. The higher the number, the higher the priority.

In most cases, the default heartbeat interface configuration can be maintained as long the heartbeat interfaces are connected. Configuring HA heartbeat interfaces is the same for virtual clustering and for standard HA clustering. Up to eight heartbeat interface can be selected. This limit only applies to FortiGates with more than eight physical interfaces.

Heartbeat communications can be enabled on physical interfaces, but not on switch ports, VLAN subinterfaces, IPsec VPN interfaces, redundant interfaces, or 802.3ad aggregate interfaces.

<!-- page 3746 -->

**To change the heartbeat interfaces in the GUI:**

**1.** Go to *System > HA* and select a *Mode*. **2.** Click the *+* in the *Heartbeat interfaces* field to select an interface. **3.** Click *OK*.

**To configure two interfaces as heartbeat interfaces with the same priority in the CLI:**

```
config system ha
    set hbdev port4 150 port5 150
end
```

In this example, port4 and port5 are configured as the HA heartbeat interfaces and they both have a priority of 150.

**To configure two interfaces as heartbeat interfaces with different priorities in the CLI:**

```
config system ha
    set hbdev port4 100 port1 50
end
```

In this example, port4 and port1 are configured as the HA heartbeat interfaces. The priority for port4 is higher (100) than port1 (50), so port4 is the preferred HA heartbeat interface.

**Split brain scenario**

At least one heartbeat interface must be selected for the HA cluster to function correctly. This interface must be connected to all the units in the cluster. If heartbeat communication is interrupted and cannot fail over to a second heartbeat interface, then the cluster units will not be able to communicate with each other and more than one cluster unit may become a primary unit. As a result, the cluster stops functioning normally because multiple devices on the network may be operating as primary units with the same IP and MAC addresses creating a split brain scenario. See Split brain scenario: on page 3852 for more information.

A backup heartbeat interface is available to help prevent split-brain scenarios.

The backup heartbeat can be configured in the GUI on the *System > HA* page, or in the CLI:

```
config system ha
    set backup-hbdev <interface(s)>
end
```

The backup heartbeat is a dedicated interface that is automatically used when a secondary unit detects no heartbeats from the primary unit through the heartbeat interface(s). The backup heartbeat interface is no longer used when the secondary unit detects a heartbeat again.

Consider the following when using a backup heartbeat interface:

- A split-brain happens specifically when the secondary unit cannot detect heartbeats from the primary unit, and it promotes itself to primary. Therefore, the `backup-hbdev` is used only when the secondary unit cannot detect heartbeats. When the `backup-hbdev` is in use, the setting cannot be changed.

- The backup heartbeat interface does not bind to the virtual `port_ha` interface. Its main purpose is to operate efficiently to maintain the HA cluster and continue the flow of traffic. Therefore, some functions are

<!-- page 3747 -->

not available by design.

- Configuration changes are not synchronized to the secondary member in the HA cluster while the backup heartbeat interface is in use.

- Without using `session-sync-dev`, the `session-sync` and `session-pickup` events will not occur.

### Sharing heartbeat interfaces with traffic ports

HA heartbeat and data traffic is supported on the same cluster interface. In NAT mode, if the heartbeat interfaces are used for processing network traffic, then the interface can be assigned any IP address. The IP address does not affect HA heartbeat traffic.

In transparent mode, the heartbeat interface can be connected to the network with management access enabled on the same interface. A management connection would then be established to the interface using the transparent mode management IP address. This configuration does not affect HA heartbeat traffic.

While these configurations are allowable, they are not recommended. When possible, use dedicated interfaces for heartbeat traffic.

### Selecting heartbeat packets and interfaces

HA heartbeat hello packets are sent constantly by all of the enabled heartbeat interfaces. Using these hello packets, each cluster unit confirms that the other cluster units are still operating. The FGCP selects one of the heartbeat interfaces to be used for communication between the cluster units. This interface is used for heartbeat communication and is based on the linkfail states of the heartbeat interfaces, the heartbeat interface priority, and the interface index. The connected heartbeat interface with the highest priority is selected for heartbeat communication.

If more than one connected heartbeat interface has the highest priority, then the FGCP selects the heartbeat interface with the lowest interface index. The interface index order is visible in the CLI by running the `diagnose` `netlink interface list` command.

If the interface that is processing heartbeat traffic fails or becomes disconnected, the FGCP uses the same criteria to select another heartbeat interface for heartbeat communication. If the original heartbeat interface is fixed or reconnected, the FGCP selects this interface again for heartbeat communication.

The HA heartbeat interface communicates cluster session information, synchronizes the cluster configuration, synchronizes the cluster kernel routing table, and reports individual cluster member statuses. The HA heartbeat constantly communicates HA status information to make sure that the cluster is operating properly.

### Modifying heartbeat timing

The heartbeat interval and heartbeat lost threshold are two variables that dictate the length of time one cluster unit will wait before determining a peer is dead.

```
config system ha
    set hb-interval <integer>
    set hb-interval-in-milliseconds {100 | 10}
    set hb-lost-threshold <integer>
end
```

<!-- page 3748 -->
| `hb-interval <integer>` | Set the time between sending heartbeat packets; increase to reduce false positives (1 - 20, default = 2). |
|---|---|
| `hb-interval-in-milliseconds` `{100 \| 10}` | Set the number of milliseconds for each heartbeat interval (100 or 10, default = 100). |
| `hb-lost-threshold <integer>` | Set the number of lost heartbeats to signal a failure; increase to reduce false positives (1 - 60). The default value is typically 6 for hardware models and 20 for VM models, though actual defaults may vary between models. Use the command `get` `system ha \| grep hb-lost-threshold` to check the threshold for your specific model. |

Heartbeats are sent out every 2 × 100 ms, and it takes 20 consecutive lost heartbeats for a cluster member to be detected as dead. Therefore, it takes by default 2 × 100 ms × 20 = 4000 ms, or 4 seconds, for a failure to be detected.

Sub-second heartbeat failure detection can be achieved by lowering the interval and threshold or lowering the heartbeat interval unit of measurement from 100 ms to 10 ms.

If the primary unit does not receive a heartbeat packet from a subordinate unit before the heartbeat threshold expires, the primary unit assumes that the subordinate unit has failed.

If a subordinate unit does not receive a heartbeat packet from the primary unit before the heartbeat threshold expires, the subordinate unit assumes that the primary unit has failed. The subordinate unit then begins negotiating to become the new primary unit.

The HA heartbeat packets consume more bandwidth if the heartbeat interval is short. But if the heartbeat interval is very long, the cluster is not as sensitive to topology and other network changes. Therefore, gauge your settings based on the amount of traffic and CPU usage sustainable by the cluster units versus the tolerance for an outage when the primary unit fails. Avoid using the heartbeat interfaces as traffic ports to prevent congesting the interfaces.

### Changing the time to wait in the hello state

The hello state hold down time is the number of seconds that a cluster unit waits before changing from hello state to work state. After a failure or when starting up, cluster units operate in the hello state to send and receive heartbeat packets so that all the cluster units can find each other and form a cluster. A cluster unit should change from the hello state to work state after it finds all the other FortiGates to form a cluster with.

If all cluster units cannot find each other during the hello state, then some cluster units may join the cluster after it has formed. This can cause disruptions to the cluster and affect how it operates. A delay could occur if the cluster units are located at different sites or if communication is delayed between the heartbeat interfaces. If delays occur, increase the cluster units wait time in the hello state.

```
config system ha
    set hello-holddown <integer>
end
```

| `hello-holddown <integer>` | Set the time to wait before changing from hello to work state, in seconds (5 - 300, default = 20). |
|---|---|

<!-- page 3749 -->

### Configuring HA heartbeat encryption and authentication

HA heartbeat encryption and authentication to encrypt and authenticate HA heartbeat packets can be enabled. HA heartbeat packets should be encrypted and authenticated if the cluster interfaces that send HA heartbeat packets are also connected to the networks. HA heartbeat encryption and authentication are disabled by default. Note that enabling these settings could reduce cluster performance.

```
config system ha
    set authentication {enable | disable}
    set encryption {enable | disable}
end
```

If HA heartbeat packets are not encrypted, the cluster password and changes to the cluster configuration could be exposed. An attacker may be able to sniff HA packets to get cluster information. Enabling HA heartbeat message authentication prevents an attacker from creating false HA heartbeat messages. False HA heartbeat messages could affect the stability of the cluster.

HA authentication and encryption uses AES-128 for encryption and SHA1 for authentication. Heartbeat messages are encrypted and encapsulated in ESP packets for transfer in an IPsec tunnel between the cluster members.

### Heartbeat bandwidth requirements

The majority of the traffic processed by the HA heartbeat interface is session synchronization traffic. Other heartbeat interface traffic required to synchronize IPsec states, IPsec keys, routing tables, configuration changes, and so on is usually negligible.

The amount of traffic required for session synchronization depends on the connections per second (CPS) that the cluster is processing, since only new sessions (and session table updates) need to be synchronized.

Another factor to consider is that if session pickup is enabled, the traffic on the heartbeat interface surges during a failover or when a unit joins or re-joins the cluster. When one of these events occurs, the entire session table needs to be synchronized. Lower throughput HA heartbeat interfaces may increase failover time if they cannot handle the higher demand during these events.

The amount of heartbeat traffic can also be reduced by:

- Turning off session pickup if it is not needed

- Enabling `session-pickup-delay` to reduce the number of sessions that are synchronized

- Using the `session-sync-dev` option to move session synchronization traffic off of the heartbeat link

### Heartbeat packet EtherTypes

Normal 802.3 IP packets have an EtherType field value of 0x0800. EtherType values other than 0x0800 are understood as Layer 2 frames rather than IP packets.

HA heartbeat packets use the following EtherTypes:

| **Field value** | **Function** | **Description** |
|---|---|---|
| 0x8890 | Heartbeat | Heartbeat packets are used by cluster units to find other cluster units, and to verify the status of other cluster units while the cluster is operating. |
| **Field value** | **Function** | **Description** |
|  |  | Use the `ha-eth-type` option to change the EtherType. |
| 0x8891 | Traffic redistribution from primary to subordinate | These are used when the HA primary needs to redistribute traffic packets and the corresponding session information to the subordinate units in A-A mode. Use the `hc-eth-type` option to change the EtherType. |
| 0x8892 | Session synchronization | Session synchronization uses the heartbeat interfaces for communication, unless session synchronization devices are specified. See Session synchronization on page 3750 for more information. |
| 0x8893 | HA Telnet sessions (configuration synchronization) | The Telnet sessions are used to synchronize the cluster configurations, and to connect from one cluster unit's CLI to another when an administrator uses the `execute ha manage` command. Use the `l2ep-eth-type` option to change the EtherType. |

<!-- page 3750 -->

**Session synchronization**

Since large amounts of session synchronization traffic can increase network congestion, it is recommended to keep this traffic off of the network and separate from the HA heartbeat interfaces by using dedicated connections for it. The interfaces are configured in the `session-sync-dev` setting.

The session synchronization device interfaces must be connected together by directly using the appropriate cable or using switches. If one of the interfaces becomes disconnected, then the cluster uses the remaining interfaces for session synchronization. If all the session synchronization interfaces become disconnected, then session synchronization reverts to using the HA heartbeat link.

All session synchronization traffic is between the primary unit and each subordinate unit. Session synchronization always uses UDP/708, but this will be encapsulated differently depending on the `session-sync-dev` setting. If `session-sync-dev` is specified, the packets will use 0x8892 and will exit over the mentioned port. If `session-sync-dev` is not specified, the packets will use 0x8893 and will exit the heartbeat port.

Session synchronization packets are typically processed by a single CPU core because all source and destination MAC addresses of the L2 frames are the same. Hashing based on the L2 addresses maps the processing of the frames to the same core. When large amounts of session synchronization traffic must be processed, enable the `sync-packet-balance` setting to distribute the processing to more cores. This effectively uses a larger set of MAC addresses for the hashing to map to multiple cores.

### Troubleshooting heartbeat packets

Understanding the different types of heartbeat packets will ease troubleshooting. Heartbeat packets are recognized as Layer 2 frames. The switches and routers on the heartbeat network that connect to heartbeat interfaces must be configured to allow them to pass through. If Layer 2 frames are dropped by these network devices, then the heartbeat traffic will not be allowed between the cluster units.

<!-- page 3751 -->

For example, some third-party network equipment may not allow EtherType 0x8893. The unit can still be found in the HA cluster, but you would be unable to run `execute ha manage` to manage the other unit. Use the following settings to change the EtherTypes of the HA heartbeat packets, if they require changing them for the traffic to be forwarded on the connected switch.

```
config system ha
    set ha-eth-type <hex_value>
    set hc-eth-type <hex_value>
    set l2ep-eth-type <hex_value>
end
```

**To change the EtherType values of the heartbeat and HA Telnet session packets:**

```
config system ha
    set ha-eth-type 8895
    set l2ep-eth-type 889f
end
```

For troubleshooting issues with packets sent or received on the HA heartbeat ports, use the following diagnostic command to sniff the traffic by EtherType.

```
# diagnose sniffer packet any 'ether proto <EtherType_in_hex>' 6 0 1
```

**To sniff the traffic on EtherType 0x8890:**

```
# diagnose sniffer packet any 'ether proto 0x8890' 6 0 l
Using Original Sniffing Mode
interfaces=[any]
filters=[ether proto 0x8890]
2022-10-19 16:22:26.512813 port5 out Ether type 0x8890 printer hasn't been added to sniffer.
0x0000
         0000 0000 0000 000c 293b e61c 8890 5201
                                                       ........);....R.
0x0010
         020c 6e65 7700 0000 0000 0000 0000 0000
                                                       ..new...........
0x0020
         0000 0000 0000 0000 0000 0000 0000 0000
                                                       ................
0x0030
         0000 0000 0700 0000 0000 0000 0000 8738
                                                       ...............8
0x0040
         0100 706f 7274 3500 0000 0000 0000 0000
                                                       ..port5.........
0x0050
         0000 0300 843d 4647 564d 3034 544d 3232
                                                       .....=FGVM04TM22
0x0060
         3030 3236 3338 0b00 0100 000c 0001 00c8
                                                       002001..........
0x0070
         0d00 0100 000e 0004 0009 0000 000f 0004
                                                       ................
0x0080
         0000 0000 0010 0004 0000 0000 0011 0004
                                                       ................
0x0090
         0000 0000 0012 0004 0001 0000 0028 0000
                                                       .............(..
0x00a0
         002b 0002 000a 002c 0002 000a 0038 0008
                                                       .+.....,.....8..
0x00b0
         00c0 0300 0000 0000 0037 0004 0000 0000
                                                       .........7......
0x00c0
         003c 0030 0030 2704 175f 0858 9d4f 5611
                                                       .<.0.0'.._.X.OV.
0x00d0
         2005 6310 b1b0 be14 e029 1f5b 61fd 5b49
                                                       ..c......).[a.[I
0x00e0
         7cad bed4 ecaf 05bd 70c3 2adc 4fa0 6ab7
                                                       |.......p.*.O.j.
0x00f0
         4d5d 1df7 4f3d 000c 0007 0000 0002 0000
                                                       M]..O=..........
0x0100
         0085 0400 003e 0001 0000 4000 0400 0000
                                                       .....>....@.....
0x0110
         0000 3f00 2400 0000 0000 0000 0000 0000
                                                       ..?.$...........
0x0120
         0000 0000 0000 0000 0000 0000 0000 0000
                                                       ................
0x0130
         0000 0000 0000 0000 0000 3300 0400 0000
                                                       ..........3.....
0x0140
         0000 2a00 7200 0a00 789c edcc 290e c250
                                                       ..*.r...x...)..P
0x0150
         1440 d19f d420 5068 3449 5dcb d009 8b66
                                                       .@....Ph4I]....f
0x0160
         2b34 8435 b302 3401 9e22 6f05 15e7 c82b
                                                       +4.5..4.."o....+
0x0170
         ee7c bb3f daf2 675d 9f9f af6a fee6 7dce
                                                       .|.?..g]...j..}.
0x0180
         efc8 879c 5791 8f39 6f22 9f72 de46 ee72
                                                       ....W..9o".r.F.r
0x0190
         de45 ee73 6eca 2f0f 394f 91c7 9c2f 3169
                                                       .E.sn./.9O.../1i
0x01a0
         9b94 af55 0100 0000 0000 0000 0000 0000
                                                       ...U............
0x01b0
         0058 ac0f 0096 24af 0000 0000
                                                       .X....$.....
2022-10-19 16:22:26.545236 port5 in Ether type 0x8890 printer hasn't been added to sniffer.
0x0000
         ffff ffff ffff 000c 29ca ba5d 8890 5201
                                                       ........)..]..R.
0x0010
         020c 6e65 7700 0000 0000 0000 0000 0000
                                                       ..new...........
0x0020
         0000 0000 0000 0000 0000 0000 0000 0000
                                                       ................
0x0030
         0000 0000 0700 0000 0000 0000 0000 8738
                                                       ...............8
0x0040
         0100 706f 7274 3500 0000 0000 0000 0000
                                                       ..port5.........
0x0050
         0000 0300 d221 4647 564d 3034 544d 3232
                                                       .....!FGVM04TM22
0x0060
         3030 3236 3339 0b00 0100 000c 0001 0080
                                                       002002..........
0x0070
         0d00 0100 000e 0004 0000 0000 000f 0004
                                                       ................
0x0080
         0000 0000 0010 0004 0000 0000 0011 0004
                                                       ................
0x0090
         0000 0000 0012 0004 0000 0000 0028 0000
                                                       .............(..
0x00a0
         002b 0002 000a 002c 0002 000a 0038 0008
                                                       .+.....,.....8..
0x00b0
         00e6 0400 0000 0000 0037 0004 0000 0000
                                                       .........7......
0x00c0
         003c 0030 0029 6d7e 3407 2d31 c00f 42b3
                                                       .<.0.)m~4.-1..B.
0x00d0
         59b6 17cb 4be7 d043 a158 e74c 5841 c821
                                                       Y...K..C.X.LXA.!
0x00e0
         7843 b598 c95d 3dcf 81a9 bc8b b304 53f3
                                                       xC...]=.......S.
0x00f0
         17b6 3cd5 a83d 000c 0007 0000 0002 0000
                                                       ..<..=..........
0x0100
         0085 0400 0040 0004 0000 0000 003f 0024
                                                       .....@.......?.$
0x0110
         0000 0000 0000 0000 0000 0000 0000 0000
                                                       ................
0x0120
         0000 0000 0000 0000 0000 0000 0000 0000
                                                       ................
0x0130
         0000 0000 0033 0004 0000 0000 002a 0073
                                                       .....3.......*.s
0x0140
         000a 0078 9ced cc21 1282 5014 40d1 3f43
                                                       ...x...!..P.@.?C
0x0150
         7523 3651 414c 66b2 994c 1419 9bd9 ec7e
                                                       u#6QALf..L.....~
0x0160
         5c82 ab52 5e72 de0a 0ce7 c41b ee74 996f
                                                       \..R^r.......t.o
0x0170
         75f9 b15a bf5f 4d35 7df3 36e7 53e4 5dce
                                                       u..Z._M5}.6.S.].
0x0180
         7de4 7dce e7c8 4dce 43e4 36e7 31f2 21e7
                                                       }.}...M.C.6.1.!.
0x0190
         6b59 7297 f33d f231 e747 4cea 4dca cfaa
                                                       kYr..=.1.GL.M...
0x01a0
         0000 0000 0000 0000 0000 0000 00fc ad0f
                                                       ................
0x01b0
         c16c 2917 0000 0000
                                                       .l).....
```

<!-- page 3752 -->
### Interface IP addresses

An FGCP cluster communicates heartbeat packets using Layer 2 frames over the physical heartbeat interface, but it also communicates other synchronization traffic, logs, and locally generated traffic from subordinate devices over Layer 3 IP packets. Additional virtual interfaces are created in the hidden vsys_ha VDOM, which need to be addressed with IPv4 addresses.

<!-- page 3753 -->

The FGCP uses link-local IPv4 addresses (see RFC 3927) in the 169.254.0.x range for the virtual HA heartbeat interface (port_ha) and for the inter-VDOM link interfaces between the vsys_ha and management VDOM. When members join an HA cluster, each member's heartbeat interface (port_ha) is assigned an IP address from the range of 169.254.0.1 to 169.254.0.63/26. HA inter-VDOM link interfaces (havdlink0 and havdlink1) are assigned IP address from the range of 169.254.0.65 to 169.254.0.66/26.

The IP address that is assigned to a virtual heartbeat interface depends on the serial number priority of the member. Higher serial numbers have a higher priority, and therefore a lower `serialno_prio` number, for example:

```
# diagnose sys ha status
...
FGVM08TM20002002:
                     Secondary, serialno_prio=0, usr_priority=128, hostname=FGVM08TM20002002
FGVM08TM19003001:
                       Primary, serialno_prio=1, usr_priority=128, hostname=FGVM08TM19003001
```

The member with `serialno_prio=0` is assigned IP address 169.254.0.1, `serialno_prio=1` is assigned 169.254.0.2, and so forth.

**To view the HA heartbeat interface IP address of the primary unit:**

```
# get system ha status
...
vcluster 1: work 169.254.0.2
...
```

**To view all the assigned IP addresses of a device:**

```
# diagnose ip address list
IP=172.16.151.84->172.16.151.84/255.255.255.0 index=3 devname=port1
IP=192.168.2.204->192.168.2.204/255.255.255.0 index=6 devname=port2
IP=10.10.10.1->10.10.10.1/255.255.255.0 index=9 devname=port3
IP=127.0.0.1->127.0.0.1/255.0.0.0 index=13 devname=root
IP=127.0.0.1->127.0.0.1/255.0.0.0 index=16 devname=vsys_ha
IP=169.254.0.2->169.254.0.2/255.255.255.192 index=17 devname=port_ha
IP=127.0.0.1->127.0.0.1/255.0.0.0 index=18 devname=vsys_fgfm
IP=169.254.0.65->169.254.0.65/255.255.255.192 index=19 devname=havdlink0
IP=169.254.0.66->169.254.0.66/255.255.255.192 index=20 devname=havdlink1
```

<!-- page 3754 -->
When generating traffic from a subordinate unit, traffic will be routed to the primary unit’s port_ha virtual heartbeat interface. From there, if traffic is destined to another network, the traffic is routed from the vsys_ha VDOM to the management VDOM by the havdlink interfaces.

Use the `execute traceroute` command on the subordinate unit to display HA heartbeat IP addresses and the HA inter-VDOM link IP addresses.

**To trace the route to an IP address on a subordinate unit:**

```
# execute ha manage 1
# execute traceroute 172.20.20.10
traceroute to 172.20.20.10 (172.20.20.10), 32 hops max, 72 byte packets
1 169.254.0.1 0 ms 0 ms 0 ms
2 169.254.0.66 0 ms 0 ms 0 ms
3 172.20.20.10 0 ms 0 ms 0 ms
```

**To run a sniffer trace on the primary unit to view the traffic flow:**

```
# diagnose sniffer packet any 'net 169.254.0.0/24' 4 0 l
```

### Unicast HA heartbeat

In virtual machine (VM) and cloud environments that do not support heartbeat communication with Layer 2 Ethernet frames (see HA heartbeat interface on page 3744), you can set up a Layer 3 unicast HA heartbeat when configuring HA. This consists of enabling the feature and adding a peer IP address. The peer IP address is the IP address of the HA heartbeat interface of the other FortiGate VM in the HA cluster.

Unicast HA is only supported between two FortiGate VMs in active-passive (A-P) mode. The heartbeat interfaces must be connected to the same network, and the IP addresses must be added to these interfaces.

In the following example, unicast HA heartbeat is enabled over the port3 interface.

**To enable unicast HA heartbeat in the GUI:**

**1.** Go to *System > HA*. **2.** Enable *Unicast Heartbeat* and enter the *Peer IP*, such as *172.30.3.12*. **3.** Click *OK*.

**To enable unicast HA heartbeat in the CLI:**

```
config system ha
    set hbdev port3 50
    set unicast-hb enable
    set unicast-hb-peerip 172.30.3.12
end
```

<!-- page 3755 -->
### HA active-passive cluster setup

An HA Active-Passive (A-P) cluster can be set up using the GUI or CLI.

FortiGate A-P HA cluster supports sharing a single FortiGuard service license for both cluster units. See Single FortiGuard license for FortiGate A-P HA cluster on page 3757.

This example uses the following network topology:

**To set up an HA A-P cluster using the GUI:**

**1.** Make all the necessary connections as shown in the topology diagram. **2.** Log into one of the FortiGates. **3.** Go to *System > HA* and set the following options:

| Mode | Active-Passive |
|---|---|
| Device priority | 128 or higher |
| Group ID | 1 The group ID must be the same in all HA members in order to form a cluster. The group ID can impact the definition of the virtual MAC addresses of interfaces. See Determining VMAC addresses for more details. |
| Group name | Example_cluster |
| Password | ******** |
| Heartbeat interfaces | ha1 and ha2 |

Except for the device priority, these settings must be the same on all FortiGates in the cluster.

<!-- page 3756 -->

**4.** Leave the remaining settings as their default values. They can be changed after the cluster is in operation. **5.** Click *OK*. The FortiGate negotiates to establish an HA cluster. Connectivity with the FortiGate may be temporarily lost as the HA cluster negotiates and the FGCP changes the MAC addresses of the FortiGate's interfaces. **6.** Factory reset the other FortiGate that will be in the cluster, configure GUI access, then repeat steps 1 to 5, omitting setting the device priority, to join the cluster.

**To set up an HA A-P cluster using the CLI:**

**1.** Make all the necessary connections as shown in the topology diagram. **2.** Log into one of the FortiGates. **3.** Change the hostname of the FortiGate:

```
config system global
    set hostname Example1_host
end
```

Changing the host name makes it easier to identify individual cluster units in the cluster operations. **4.** Enable HA:

```
  config system ha
     set mode a-p
     set group-id 1
     set group-name Example_cluster
     set password ********
    set hbdev ha1 10 ha2 20
end
```

<!-- page 3757 -->
**5.** Leave the remaining settings as their default values. They can be changed after the cluster is in operation. **6.** Repeat steps 1 to 5 on the other FortiGate devices to join the cluster, giving each device a unique hostname.

### Single FortiGuard license for FortiGate A-P HA cluster

FortiGate A-P HA cluster supports sharing a single FortiGuard service license for both cluster units for the following models:

- 40F and variants

- 60F and variants

- 70F and variants

- 80F and variants

- 100F and variants

When a customer purchases two units with the HA SKU (such as 2 x FG-40F-HA), they can further purchase a single order of the following subscriptions:

- Enterprise Protection

- Unified Threat Protection (UTP)

- Advanced Threat Protection (ATP)

The two FortiGate serial numbers will be associated together on FortiCare to create one virtual serial number (vSN). If multiple pairs of devices are ordered, each pair will be together in its own box to help identify the associated devices. The aforementioned services will then be registered to the vSN. A la carte SKUs are not supported, and cannot be registered to the vSN.

Deploying the FortiGates in HA to support vSN requires two steps:

**1.** Register the FortiGate and associated service contract **2.** Provision the FortiGate HA configurations either through FortiGate Cloud or manually

For information about RMAing the HA cluster, see Replacing a failed cluster unit on page 3761.

**To register the FortiGates and associated contract:**

**1.** Log in to the FortiCloud support portal. **2.** In the *Dashboard*, click *Register Now* to register a device and contract. **3.** In the *Registration* field, enter the one of the FortiGate's serial numbers. Do not enter the service contract registration code, license certificate number, or asset transfer token. **4.** Set the end user type, then click *Next*. **5.** Enter the FortiCloud key from the FortiGate in the *FortiCloud Key* field, and the Registration Code from the service entitlement document in the *Contract* field.

<!-- page 3758 -->

**6.** Configure the remaining settings as needed then click *Next*.

**7.** Check the HA vSN and the serial number of the second device, then click *Next*. **8.** Review the configuration, then click *Done* to complete the registration.

The vSN is registered in *Asset Management* with service entitlement. The individual FortiGates cannot be managed.

<!-- page 3759 -->

**To configure the FortiGates in HA using FortiGate Cloud:**

**1.** In the FortiGate Cloud portal, provision the FortiGate: **a.** In the FortiCloud support portal, go to *Services > FortiGate Cloud* to open the portal. **b.** Go to *Assets > Asset list* and click *Add FortiGate*. **c.** Select the FortiGate vSN from the inventory table and click *Provision > Provision to FortiGate Cloud*. **2.** Unpack the boxes and connect the HA interfaces back to back using the highest physical port number that is not a fabric port (portA and portB) as indicated:

| **Model** | **HA interface** |
|---|---|
| FortiGate 40F series | port3 |
| FortiGate 60F series | port5 |
| FortiGate 70F series | port4 and/or 5 |
| FortiGate 80F series | port5 and/or 6 |
| FortiGate 100F series | ha1 and/or ha2 |

Some models have 2 HA interfaces. In these cases, both interfaces will be provisioned by FortiGate Cloud as heartbeat interfaces, but one or both of the interfaces can be connected. It is recommended to connect 2 heartbeat interfaces whenever possible for redundancy. **3.** Connect the WAN interface to an upstream gateway that is providing DHCP service. **4.** Connect internal interfaces to an internal switch as required. **5.** Power on both FortiGates. Shortly after, the boxes will receive the vSN and their HA configuration from FortiGate Cloud, as follows:

```
config system ha
    set group-id <id>
    set group-name <group-name>
    set mode a-p
    set password ********
    set hbdev <HA interface 1> <priority 1> [HA interface 2] [priority 2]
    set override disable
    set logical-sn enable
end
```

**To configure the FortiGates in HA manually using the CLI:**

**1.** Unpack the two boxes, and connect to each unit through the CLI or the default management interface. **2.** Configure the following basic HA settings on each unit:

```
config system ha
    set mode a-p
    set group-id <id>
    set group-name <group-name>
    set password ********
    set hbdev <HA interface 1> <priority 1> [HA interface 2] [priority 2]
    set logical-sn enable
end
```

<!-- page 3760 -->
**3.** Connect the HA interfaces back to back using your preferred interfaces. **4.** Power on both FortiGates. Shortly after, the boxes will receive the vSN.

**To verify the HA status and vSN (or Logical Serial) after the HA cluster registration is complete:**

**1.** In the GUI, go to the *System > HA* page. **2.** In the CLI use these commands:

```
# get system ha status
HA Health Status: OK
Model: FortiGate-80F
Mode: HA A-P
Group Name: Branch1-HA
Group ID: 100
Debug: 0
Cluster Uptime: 0 days 2h:33m:2s
Cluster state change time: 2024-11-19 13:57:31
Primary selected using:
    <2024/11/19 13:57:31> vcluster-1: FGT80FTK22023xxx is selected as the primary because its
override priority is larger than peer member FGT80FTK20000xxx.
    <2024/11/19 11:26:06> vcluster-1: FGT80FTK22023xxx is selected as the primary because it's
the only member in the cluster.
ses_pickup: enable, ses_pickup_delay=disable
override: enable
Configuration Status:
    FGT80FTK22023xxx(updated 1 seconds ago): in-sync
    FGT80FTK22023xxx chksum dump: 0e 4c b5 56 80 be bf 20 8e e5 ad d5 59 ea 5d b3
    FGT80FTK20000xxx(updated 0 seconds ago): out-of-sync
    FGT80FTK20000xxx chksum dump: d1 31 59 fc 0b 91 12 ca 92 69 62 d2 9f b7 a3 c3
System Usage stats:
    FGT80FTK22023xxx(updated 1 seconds ago):
        sessions=18, average-cpu-user/nice/system/idle=0%/0%/0%/100%, memory=26%
    FGT80FTK20000xxx(updated 0 seconds ago):
        sessions=4, average-cpu-user/nice/system/idle=6%/0%/6%/87%, memory=24%
HBDEV stats:
    FGT80FTK22023xxx(updated 1 seconds ago):
        internal3: physical/1000auto, up, rx-bytes/packets/dropped/errors=1492065/22100/0/0,
tx=20442845/47022/0/0
    FGT80FTK20000xxx(updated 0 seconds ago):
        internal3: physical/1000auto, up, rx-bytes/packets/dropped/errors=24954361/57802/0/0,
tx=1804396/27277/0/0
number of member: 2
80FASAAA
                , FGT80FTK22023xxx, HA cluster index = 0
FGT-D
                , FGT80FTK20000xxx, HA cluster index = 1
number of vcluster: 1
vcluster 1: work 169.254.0.1
Primary: FGT80FTK22023xxx, HA operating index = 0
Secondary: FGT80FTK20000xxx, HA operating index = 1
Logical Serial Number: FGT80FHA24090xxx
# diagnose system ha dump-by debug-zone
            HA information.
is_manage_primary=1,manage_vd=root,ip=169.254.0.1,num=2,nvcluster=1,jiffies=938038.
logical serial number is FGT80FHA24090xxx,
local serial number is FGT80FTK22023xxx,
member's serial number is FGT80FTK20000xxx
```

<!-- page 3761 -->
**3.** Furthermore, the service contract will be associated with the vSN and can be viewed on the *System >* *FortiGuard* page.

Do not change the HA mode from A-P to A-A when `logical-sn` is enabled. This will result in the FortiGate losing its vSN. Disabling `logical-sn` will also result in losing the vSN. As a result, service entitlements will no longer be registered to the HA cluster.

### Replacing a failed cluster unit

This procedure describes how to safely remove a failed unit from a FortiGate HA cluster and integrate a replacement (or a repaired) unit. These steps ensure the cluster remains stable and the new unit does not inadvertently take over as the primary unit before it is ready. This process does not interrupt cluster operations unless network cabling changes are required to accommodate the new hardware.

### Prerequisites for the replacement unit

The replacement or repaired unit must meet these strict criteria to successfully join the cluster:

- Hardware consistency: You must maintain identical hardware configurations across all cluster members, including the same model, generation, RAM, and number of hard disks/SSDs.

- Firmware build: The replacement must run the exact same firmware build as the active cluster.

- Licensing: All units must have the same level of licensing.

- Operating mode: The unit must be in the same mode (NAT or Transparent) as the cluster.

- VDOM mode: The unit must be in single VDOM mode initially.

- Certificates: You may install third-party certificates on the primary unit before forming the cluster; these will synchronize to the replacement unit once it joins.

### Step 1: Prepare for removal (failover check)

Before physically disconnecting the failed unit, you must confirm the status of the cluster:

- Check cluster health: Ensure the remaining unit is healthy and has taken over all traffic.

- Manual failover: If the "failed" unit is still partially responsive or acting as the primary unit, manually trigger a failover (by adjusting HA priority or disconnecting its heartbeat interface) to ensure the healthy unit is the primary before you remove the hardware. This prevents traffic drops during the physical swap.

- Physical disconnection: Once the healthy unit is confirmed as primary, disconnect the failed unit from both the cluster heartbeat and the network.

<!-- page 3762 -->

### Step 2: RMA transfer and registration

If you are replacing a unit through RMA, you must transfer the registration and services so the new unit can access the correct licenses.

**1.** Log in to the FortiCloud Support portal. **2.** Go to *Products > Product List* and select the *Serial Number* (or HA vSN) of the failed unit. **3.** In the *Registration* widget, click *RMA Transfer*. **4.** Enter the serial number of the new replacement unit and complete the wizard. **5.** Register and apply any specific license keys to the replacement unit to match the cluster's licensing level.

### Step 3: Configure the replacement unit (ensure secondary status)

To prevent the new unit from accidentally becoming the primary unit and over-writing your production config with a blank one, follow this safety-first configuration:

**1.** Isolate the unit: Perform the initial configuration using the Console or Management port while the unit is not connected to the network. **2.** Set low priority: Set the HA priority of the replacement unit to a value significantly lower than the existing primary. (For example, set the primary to 200 and the replacement to 100.) **3.** Match HA Settings: Configure the HA group ID, group name, and password to match the existing cluster. **4.** Override disabled: Ensure `set override disable` is configured in the HA settings. This ensures the unit with the longest uptime (the existing primary) remains the leader. **5.** Mode sync: If the cluster is in transparent mode, you must switch the replacement unit to transparent mode using the CLI/GUI before connecting it to the cluster to avoid broadcast loops or traffic interruptions.

### Step 4: Connect the replacement

**1.** Cabling: Connect the heartbeat (HA) interfaces first. **2.** Power on: Turn on the replacement unit. **3.** Monitor synchronization: Use the command `get system ha status` on the primary to see the new unit join. **4.** Data cables: Once the units are in sync (the *Configuration Status* shows as *in-sync*), connect the remaining data/network cables. The cluster will automatically synchronize the configuration from the primary to the replacement unit.

### HA active-active cluster setup

An HA Active-Active (A-A) cluster can be set up using the GUI or CLI.

An A-A cluster supports interfaces in DHCP mode, but not interfaces in PPPoE mode. If an interface is in PPPoE mode, then the Active-Active option will not appear in the *Mode* selection. FGCP in Active-Active mode cannot load balance any sessions that traverse NPU VDOM links or regular VDOM links. If Active-Active session load balancing between VDOMs is required, use an external router to handle the inter-VDOM routing.

This example uses the following network topology:

<!-- page 3763 -->

**To set up an HA A-A cluster using the GUI:**

**1.** Make all the necessary connections as shown in the topology diagram. **2.** Log into one of the FortiGates. **3.** Go to *System > HA* and set the following options:

| Mode | Active-Active |
|---|---|
| Device priority | 128 or higher |
| Group ID | 1 The group ID must be the same in all HA members in order to form a cluster. The group ID can impact the definition of the virtual MAC addresses of interfaces. See Determining VMAC addresses for more details. |
| Group name | Example_cluster |
| Password | ******** |
| Heartbeat interfaces | ha1 and ha2 |

Except for the device priority, these settings must be the same on all FortiGates in the cluster.

<!-- page 3764 -->

**4.** Leave the remaining settings as their default values. They can be changed after the cluster is in operation. **5.** Click *OK*. The FortiGate negotiates to establish an HA cluster. Connectivity with the FortiGate may be temporarily lost as the HA cluster negotiates and the FGCP changes the MAC addresses of the FortiGate's interfaces. **6.** Factory reset the other FortiGate that will be in the cluster, configure GUI access, then repeat steps 1 to 5, omitting setting the device priority, to join the cluster.

**To set up an HA A-A cluster using the CLI:**

**1.** Make all the necessary connections as shown in the topology diagram. **2.** Log into one of the FortiGates. **3.** Change the hostname of the FortiGate:

```
config system global
    set hostname Example1_host
end
```

Changing the host name makes it easier to identify individual cluster units in the cluster operations. **4.** Enable HA:

```
  config system ha
     set mode a-a
     set group-id 1
     set group-name Example_cluster
     set password ********
    set hbdev ha1 10 ha2 20
end
```

<!-- page 3765 -->
**5.** Leave the remaining settings as their default values. They can be changed after the cluster is in operation. **6.** Repeat steps 1 to 5 on the other FortiGate devices to join the cluster.

### HA and load balancing

FGCP active-active HA uses a technique similar to unicast load balancing where the primary unit is associated with the cluster HA virtual MAC addresses and cluster IP addresses. The primary unit is the only cluster unit that receives packets sent to the cluster. The primary unit uses a load balancing schedule to distribute sessions to all cluster units (including the primary unit). Subordinate unit interfaces retain their actual MAC addresses, and the primary unit communicates with the subordinate units using these MAC addresses. Packets exiting the subordinate units proceed directly to their destination and do not pass through the primary unit.

By default, active-active HA load balancing distributes proxy-based security profile processing to all cluster units. Proxy-based security profile processing is CPU and memory-intensive, so FGCP load balancing may result in higher throughput because resource-intensive processing is distributed among all cluster units.

The following proxy-based security profile processing is load balanced:

- Virus scanning

- Web filtering Email filtering

- 

- Data Loss prevention (DLP) of HTTP, FTP, IMAP, IMAPS, POP3, POP3S, SMTP, SMTPS, IM, and NNTP sessions accepted by firewall policies

Other features enabled in firewall policies such as endpoint security, traffic shaping, and authentication have no effect on active-active load balancing.

Active-active HA load balancing does not support software switches. See Software switch on page 256.

The `load-balance-all` option can be enabled to have the primary unit load balance all TCP sessions. Load balancing TCP sessions increases overhead and may actually reduce performance. This setting is disabled by default.

**To configure TCP session load balancing:**

```
config system ha
    set load-balance-all {enable | disable}
end
```

NP6 and NP7 processors can offload and accelerate load balancing. See NP session offloading in HA active-active configuration for more information.

<!-- page 3766 -->

During active-active HA load balancing, the primary unit uses the configured load balancing schedule to determine which cluster unit will process a session. The primary unit stores the load balancing information for each load balanced session in the cluster load balancing session table. Using the information in this table, the primary unit can then forward all of the remaining packets in each session to the appropriate cluster unit. The load balancing session table is synchronized among all cluster units.

ICMP, multicast, and broadcast sessions are never load balanced and are always processed by the primary unit. The following sessions are only processed by the primary unit:

- IPS

- Application control

- Flow-based virus scanning

- Flow-based web filtering

- Flow-based DLP

- Flow-based email filtering

- VoIP

- IM

- P2P

- IPsec VPN

- Agentless VPN

- HTTP multiplexing

- SSL offloading

- WAN optimization

- Explicit web proxy

- WCCP

In addition to load balancing, active-active HA provides the same session, device, and link failover protection as active-passive HA. If the primary unit fails, a subordinate unit becomes the primary unit and resumes operating the cluster. Active-active HA maintains as many load balanced sessions as possible after a failover by continuing to process the load balanced sessions that were being processed by the cluster units that are still operating.

### Load balancing schedules

The load balancing schedule controls how the primary unit distributes packets to all cluster units.

**To configure the load balancing schedule:**

```
config system ha
    set schedule {none | leastconnection | round-robin | weight-round-robin | random | ip |
ipport}
end
```

The following table outlines the load balancing schedule options.

| **Schedule** | **Description** |
|---|---|
| None | Use no load balancing. Select this option when the cluster interfaces are connected to load balancing switches. |
| **Schedule** | **Description** |
|  | The primary unit does not load balance traffic, and the subordinate units process incoming traffic that does not come from the primary unit. For all other load balancing schedules, all traffic is received first by the primary unit and then forwarded to the subordinate units. The subordinate units only receive and process packets sent from the primary unit. |
| Least connection | Distribute network traffic to the cluster unit currently processing the fewest connections. |
| Round robin | Distribute network traffic to the next available cluster unit. |
| Weighted round robin | This is similar to round robin, but weighted values are assigned to each cluster unit based on their capacity and how many connections they are currently processing. For example, the primary unit should have a lower weighted value because it handles scheduling and forwards traffic. Weighted round robin distributes traffic more evenly because units that are not processing traffic will be more likely to receive new connections than units that are very busy. |
| Random | Randomly distribute traffic to cluster units. |
| IP | Distribute traffic to cluster units based on the source and destination IP of the packet. |
| IP port | Distribute traffic to cluster units based on based on the source IP, source port, destination IP, and destination port of the packet. |

<!-- page 3767 -->

Once a packet has been propagated to a subordinate unit, all packets are part of that same communication session are propagated to that same subordinate unit. Traffic is distributed according to the communication session, not just an individual packet.

Any subordinate unit that receives a forwarded packet processes it without applying load balancing. Note that subordinate units are still considered to be active because they perform routing, virus scanning, and other tasks on their share of the traffic. Active subordinate units share their session and link status information with all cluster units. Active subordinate units do not make load balancing decisions.

The primary unit is responsible for the load balancing process, and still performs other FortiGate tasks. Depending on the load balancing schedule used, the primary unit may assign itself a smaller share of the total load.

### Active-active failover

If a subordinate unit fails, the primary unit redistributes the sessions that the subordinate was processing among the remaining active cluster members. If the primary unit fails, the subordinate units negotiate to select a new primary unit. The new primary unit continues to distribute packets among the remaining active cluster units.

Failover works in a similar way if the cluster consists of only two units. If the primary unit fails, the subordinate unit negotiates and becomes the new primary unit. If the subordinate unit fails, the primary unit processes all traffic. In both cases, the single remaining unit continues to function as a primary unit, maintaining the HA virtual MAC address for all of its interfaces.

<!-- page 3768 -->

### HTTPS sessions and active-active load balancing

In proxy inspection mode, active-active HA does not load balance HTTPS sessions that have SSL deep packet scanning or certificate inspection enabled. For example, when proxy inspection is triggered for HTTPS traffic in web or AV filtering, the traffic must be processed by the primary HA unit in proxy inspection mode.

FortiGate identifies HTTPS sessions as all sessions received on the HTTPS TCP port. The default HTTPS port is 443. If the HTTPS port is changed in the SSL/SSH inspection profile applied in the firewall policy, FGCP stops load balancing all sessions that use the custom HTTPS port.

HTTPS traffic passing through a firewall policy that does not meet the proxy inspection mode criteria can still be load balanced when `load-balance-all` is enabled. HTTPS traffic passing through flow-based inspection does not have this limitation.

### HA virtual cluster setup

Virtual clustering is an extension of FGCP HA to allow multiple clusters to be formed between your HA members. In effect, each cluster consists of the same HA members, with the option to prioritize different members as the primary unit. Each cluster operates as its on active-passive FGCP HA cluster, with different virtual domains residing in the virtual cluster. The following custom settings can be configured per cluster:

```
config system ha
    set vcluster-status enable
    config vcluster
        edit <id>
            set override {enable | disable}
            set priority <integer>
            set vdom <vdom_1>, ... [vdom_n]
            set monitor <interface_1>, ... [interface_n]
            set pingserver-monitor-interface <interface_1>, ... [interface_n]
        next
    end
end
```

| `override {enable \| disable}` | Enable/disable override and increase the priority of the unit that should always be the primary. |
|---|---|
| `priority <integer>` | Increase the priority to select the primary unit (0 - 255, default = 128). |
| `vdom <vdom_1>, ... [vdom_n]` | Set the virtual domains in the virtual cluster. |
| `monitor <interface_1>, ...` `[interface_n]` | Set the interfaces to check for port monitoring (or link failure). |
| `pingserver-monitor-interface` `<interface_1>, ...` `[interface_n]` | Set the interfaces to check for remote IP monitoring. |

Active-passive virtual clustering uses VDOM partitioning to send traffic for some VDOMs to the primary FortiGate and traffic for other VDOMs to the secondary FortiGates. Traffic distribution between FortiGates can potentially improve throughput. If a failure occurs and only one FortiGate continues to operate, all traffic fails over to that FortiGate, similar to normal HA. If the failed FortiGates rejoin the cluster, the configured traffic distribution is restored.

<!-- page 3769 -->

In an active-passive virtual cluster of two FortiGates, the first and second FortiGates share traffic processing according to the VDOM partitioning configuration. The following is an example of two virtual clusters, with each member acting as primary for different vclusters.

If you add a third or fourth FortiGate, the first and second FortiGates process all traffic and the other one or two FortiGates operate in standby mode. If the first or second FortiGate fails, one of the other FortiGates becomes the new primary or secondary FortiGate and begins processing traffic.

For better load balancing, it is recommended to have as many vclusters as there are HA members. This way, each HA member can be a primary unit for each cluster, thereby processing traffic while standing by for the other vcluster as secondary. The following is an example of four FortiGates in an FGCP cluster, with four vclusters and four VDOMs. Each FortiGate is the primary unit for a vcluster and actively processes traffic as the primary member.

The VLANs shown in this diagram (vl1-vl8) each belong to a single VDOM and are associated with parent interfaces in the same virtual cluster. This diagram does not depict interfaces or VLANs spanning multiple virtual clusters, as that configuration is not supported. See Limitations on page 3770.

### Virtual clustering and heartbeat interfaces

The HA heartbeat provides the same HA services in a virtual clustering configuration as in a standard HA configuration. One set of HA heartbeat interfaces provides HA heartbeat services for all of the VDOMs in the

<!-- page 3770 -->

cluster. You do not have to add a heartbeat interface for each VDOM.

### Limitations

The following limitations apply to VDOM links and interface configurations in an HA virtual cluster environment:

- VDOM links are supported only between active VDOMs configured on the same FortiGate unit.

- Every VLAN interface must belong to the same virtual cluster as its parent physical interface, LAG interface, or redundant interface.

### Special considerations for NPU-based VLANs in a virtual cluster

In an FGCP cluster, the primary FortiGate uses virtual MAC addresses when forwarding traffic, and the secondary uses the physical MAC addresses when forwarding traffic. In a virtual cluster, packets are sent with the cluster’s virtual MAC addresses. However, in the case of NPU offloading on a non-root VDOM, traffic that leaves an NPU-based VLAN will use the physical MAC address of its parent interface rather than the virtual MAC address. If this behavior is not desired, disable `auto-asic-offload` in the firewall policy where the VLAN interface is used.

### Support up to 30 virtual clusters

FortiOS supports up to 30 virtual clusters, which allows more VDOMs to be spread across different virtual clusters without overlapping. Each virtual cluster supports its own failover conditions. Prior to 7.2.0, only two virtual clusters were supported.

When configuring virtual clusters, the `group-id` is limited to a value from 0 to 7. If the HA `group-id` is greater than 7, use the command line first to change the `group-id` before enabling virtual clusters.

```
config system ha
    set group-id <integer>
end
```

When upgrading from 7.0 or earlier, old virtual clusters will be lost if the `group-id` is larger than 7.

### Basic configuration

This example shows a virtual cluster configuration consisting of two FortiGates. The virtual cluster has two VDOMs, root and eng_vdm.

<!-- page 3771 -->

The root VDOM can only be associated with virtual cluster 1. The VDOM that is assigned as the management VDOM can also only be associated with virtual cluster 1.

**To set up an HA virtual cluster using the GUI:**

**1.** Make all the necessary connections as shown in the topology diagram. **2.** Configure a regular A-P cluster: **a.** Log in to one of the FortiGates. **b.** Go to *System > HA* and set the following options:

| Mode | Active-Passive |
|---|---|
| Device priority | 128 or higher |
| Group name | Example_cluster |
| Heartbeat interfaces | ha1 and ha2 |

Except for the device priority, these settings must be the same on all FortiGates in the cluster. **c.** Leave the remaining settings as their default values. They can be changed after the cluster is in operation. **d.** Click *OK*. The FortiGate negotiates to establish an HA cluster. Connectivity with the FortiGate may be temporarily lost as the HA cluster negotiates and the FGCP changes the MAC addresses of the FortiGate's interfaces. **e.** Factory reset the other FortiGate that will be in the cluster, configure GUI access, then repeat step 2 (omitting setting the device priority) to join the cluster. **3.** On the primary FortiGate, go to *System > Settings* and enable *Virtual Domains*. **4.** Click *Apply*. You will be logged out of the FortiGate.

<!-- page 3772 -->

**5.** Log back in to the FortiGate, and ensure that you are in the global VDOM. **6.** Create the eng_vdm VDOM: **a.** Go to *System > VDOM* and click *Create New*. The *New Virtual Domain* pane opens. **b.** Enter the name in the *Virtual Domain* field, then click *OK*. **7.** Implement a virtual cluster by moving the new VDOM to virtual cluster 2: **a.** Go to *System > HA* and enable *VDOM Partitioning*. **b.** In the table, click *Create New*. The *New Virtual Cluster* pane opens. **c.** Click the *+* and add the *eng_vdm* VDOM. **d.** Click *OK* to save the virtual cluster.

**e.** Click *OK* to save the HA configuration.

**To set up an HA virtual cluster using the CLI:**

**1.** Make all the necessary connections as shown in the topology diagram. **2.** Configure a regular A-P cluster. See HA active-passive cluster setup on page 3755. **3.** Enable VDOMs:

```
config system global
    set vdom-mode multi-vdom
end
```

You will be logged out of the FortiGate. **4.** Create the eng_vdm VDOM:

```
config vdom
    edit eng_vdm
    next
end
```

<!-- page 3773 -->
**5.** Reconfigure the HA settings to be a virtual cluster:

```
config system ha
    set vcluster-status enable
    config vcluster
        edit 1
            set vdom root
            set override disable
        next
        edit 2
            set vdom eng_vdm
            set override disable
        next
    end
end
```

### Configuration with 30 virtual clusters

In this example, there are 30 customers managed by an MSSP on an HA cluster, and each customer VDOM needs to failover independently of other customer VDOMs. Each customer is assigned to a different virtual cluster with its own virtual cluster configurations. This may include different monitored interfaces, ping servers, and priority for the primary and secondary cluster members. Each virtual cluster will fail over according to their own virtual cluster configurations.

This example assumes an A-P cluster and VDOMs have already been configured. See HA active-passive cluster setup on page 3755 and Virtual Domains on page 3696 for more information.

For each virtual cluster, this example assumes that unit 1 has an HA priority of 200, while unit 2 has an HA priority of 100. By default, unit 1 will be the primary cluster member of all the virtual clusters.

**To configure multiple virtual clusters in the GUI:**

**1.** Go to *System > HA* and enable *VDOM Partitioning*. **2.** Create a virtual cluster: **a.** In the table, click *Create New*. The *New Virtual Cluster* pane opens. **b.** Set the *Device priority* to *200*. **c.** Click the *+* and add the *Virtual domains*. **d.** Optionally, click the *+* and add the *Monitor interfaces*. **e.** Click *OK*. **3.** Repeat step 2 to create the remaining virtual clusters. **4.** Click *OK* to save the HA configuration. The *HA* page summary displays the multiple virtual clusters, each with a *Primary* and *Secondary* HA member. **5.** Edit the priority settings for the secondary members to be 100: **a.** Select the *Secondary* member in the table, and click *Edit*. **b.** Set the *Priority* to *100*. **c.** Click *OK*. **6.** Repeat step 5 for the remaining secondary members.

<!-- page 3774 -->

**To configure multiple virtual clusters in the CLI:**

**1.** Configure the primary FortiGate:

```
config system ha
    set vcluster-status enable
    config vcluster
        edit 1
            set override disable
            set priority 200
            set vdom "vdom1"
        next
        edit 2
            set override disable
            set priority 200
            set vdom "vdom2"
        next
        ...
        edit 30
            set override disable
            set priority 200
            set vdom "vdom30"
        next
    end
end
```

**2.** Configure the secondary FortiGate:

```
config system ha
    set vcluster-status enable
    config vcluster
        edit 1
            set override disable
            set priority 100
            set vdom "vdom1"
        next
        edit 2
            set override disable
            set priority 100
            set vdom "vdom2"
        next
        ...
        edit 30
            set override disable
            set priority 100
            set vdom "vdom30"
        next
    end
end
```

<!-- page 3775 -->
### HA primary unit selection criteria

In a FGCP HA setup, cluster members must negotiate to determine who will become the primary unit upon connecting to the HA cluster. Once a primary unit is identified, all other members become subordinate (or secondary) members.

### When does primary unit selection occur?

Primary unit selection occurs whenever a new unit joins the HA cluster or the primary unit leaves the HA cluster. It also occurs whenever a monitored interface status changes.

This can occur when:

- Two or more units initially form a new HA cluster.

- A new unit joins an existing HA cluster.

- A device failover takes place, where the primary unit fails due to a device failure.

- A link failover takes place, where a monitored interface on any unit either fails or is restored.

### Relevant configurations

Configurations that can impact the HA primary unit section are listed below:

| Priority | A value between 0-255 assigned to this unit. A higher number indicates higher priority. By default, priority is 128. Priority value does not get synchronized to other HA members. |
|---|---|
| Monitor | Interface(s) to check for a physical link failure. The following interface types are supported: • Physical interfaces • Aggregate interfaces • Redundant interfaces |
| Override | Enable to prioritize priority value over uptime in HA primary unit selection. Disable to prioritize uptime over priority value. This setting is disabled by default. To ensure optimal performance and consistent behavior in your FortiGate HA cluster, it is strongly recommended that you standardize the override configuration across all cluster members. Specifically, override should be either uniformly enabled or disabled on all cluster units. Mixed configurations can lead to conflicts and unpredictable primary unit elections, which may impact cluster stability and manageability. |

**From CLI:**

```
config system ha
    set priority <integer>
    set monitor <interface list>
    set override {enable | disable}
end
```

<!-- page 3776 -->
**From GUI:**

On the *System > HA* page:

### Primary unit selection criteria

If the HA override setting is *disabled* on all cluster members, the primary unit will be selected based on the following order:

<!-- page 3777 -->

If the HA override setting is *enabled* on all cluster members, the primary unit will be selected based on the following order:

For each criteria, if the value is the same, then it is considered a tie, and the next criteria is evaluated.

For the HA uptime criteria:

- If the difference between HA uptime is more than five (5) minutes (300 seconds), the cluster unit that is operating longer becomes the primary unit.

- If the difference between HA uptime is less than five (5) minutes (300 seconds), then the criteria is considered a tie.

- If a monitored interface fails on a HA unit, its HA uptime is reset to zero (0).

- If a cluster member restarts, the HA uptime is reset to zero (0).

In some documents, the terms MUPS and MPUS, which are based on the first letters of each criteria, are used to describe the order in which the criteria are considered during the HA primary unit selection process.

### Delaying primary unit takeover with override wait time

When `override` is enabled, a unit with a higher priority normally takes over as the primary unit as soon as it boots up. You can configure `override-wait-time` to delay this takeover, giving the unit time to synchronize sessions, obtain IP addresses from PPPoE or DHCP servers, and prepare to process traffic before becoming the primary unit.

**Configuration**

```
config system ha
    set override enable
    set override-wait-time <seconds>
end
```

<!-- page 3778 -->
The wait time range is 0 to 3600 seconds (default = 0, meaning no delay). The `override-wait-time` setting can only be configured when `override` is enabled. When `override` is disabled, the command is hidden and has no effect.

The `override-wait-time` setting is not synchronized among HA cluster members. You must configure it manually on each cluster unit individually.

**When the wait time is active**

The override wait time is only activated after a unit boots up (reboots). It is not activated after a failover triggered by a monitored interface failure or when HA mode is changed from standalone to A-P or A-A mode.

**Behavior during the wait time**

During the override wait time, the booted unit is treated as having the lowest priority, so it does not become the primary unit. The unit that was already running (and has the lower configured priority) continues as the primary unit during this period. This process is sometimes referred to as reverse priority.

After the wait time expires, the booted unit resumes its configured HA priority. The cluster renegotiates, and the unit with the highest priority becomes the primary unit. The new primary unit sends gratuitous ARP packets, and traffic is directed to the new primary unit.

**Emergency failover is not delayed**

The override wait time does not delay emergency failovers. If a monitored interface fails or another critical condition occurs, the unit can become the primary unit immediately, regardless of the remaining wait time.

**Simultaneous boot behavior**

When both units boot at the same time with `override-wait-time` set to a non-zero value, the lower-priority unit becomes the primary unit during the wait time. When the wait time expires, a failover occurs as the higher-priority unit takes over. This causes gratuitous ARP packets to be sent from both units within a short time, which may cause network instability. The wait time starts when the cluster forms, so both units are in the wait period simultaneously.

To avoid this behavior when both units are expected to boot simultaneously (for example, during disaster recovery tests or after a power outage), set `override-wait-time` to `0`.

When the override wait time is active, the `diagnose sys ha history read` command may show that a unit was selected as primary because the `OVERRIDE_WAIT` flag is set on the peer member. Once the wait time expires, the output shows the higher-priority unit selected based on its override priority.

### Viewing the role of the unit

After HA primary unit selection has completed, you can view the HA role of each unit in various ways.

- In the GUI, go to *System > HA* to view the members in the cluster and the role for each member.

- From the CLI, run `get system ha status`. The role of each unit is displayed:

<!-- page 3779 -->

```
# get system ha status
…
Primary: FG101FTK19xxxxx7, HA operating index = 0
Secondary: FG101FTK19xxxxx8, HA operating index = 1
```

- Similarly, from the CLI, run `diagnose sys ha status`. The role of each unit is displayed.

### Viewing how the primary unit was selected

You can use the `get system ha status` command to see how the primary unit was selected. The output of this command contains a section called `Primary selected using` that shows a history of how the primary unit was selected.

```
# get system ha status
HA Health Status:
    WARNING: FG101FTK19xxxxx7 has hbdev down;
    WARNING: FG101FTK19xxxxx8 has hbdev down;
Model: FortiGate-101F
Mode: HA A-A
Group Name: FGT_HA
Group ID: 0
Debug: 0
Cluster Uptime: 5 days 8h:30m:57s
Cluster state change time: 2024-04-12 02:25:05
Primary selected using:
    <2024/04/12 02:25:05> vcluster-1: FG101FTK19xxxxx7 is selected as the primary because its
override priority is larger than peer member FG101FTK19xxxxx8.
    <2024/04/12 02:25:04> vcluster-1: FG101FTK19xxxxx7 is selected as the primary because it's the
only member in the cluster.
    <2024/04/12 02:13:34> vcluster-1: FG101FTK19xxxxx7 is selected as the primary because its
override priority is larger than peer member FG101FTK19xxxxx8.
    <2024/04/12 02:09:28> vcluster-1: FG101FTK19xxxxx7 is selected as the primary because it's the
only member in the cluster.
```

### Comparing the HA uptime between cluster members

You can use the CLI command `diagnose sys ha dump-by group` to display the age difference of the units in a cluster. This command also displays information about a number of HA related parameters for each cluster unit.

For example, consider a cluster of two FortiGate units. Entering the `diagnose sys ha dump-by group` command from the primary unit CLI displays information similar to the following:

```
# diagnose sys ha dump-by group
...
vcluster_nr=1
vcluster-1: start_time=1712913904(2024-04-12 02:25:04), state/o/chg_time=2(work)/2
(work)/1712913904(2024-04-12 02:25:04)
        pingsvr_flip_timeout/expire=3600s/0s
        'FG101FTK19xxxxx8': ha_prio/o=1/1, link_failure=0, pingsvr_failure=0, flag=0x00000000,
mem_failover=0, uptime/reset_cnt=0/2
        'FG101FTK19xxxxx7': ha_prio/o=0/0, link_failure=0, pingsvr_failure=0, flag=0x00000001,
mem_failover=0, uptime/reset_cnt=189/2
```

<!-- page 3780 -->
The last two lines of the output display status information about each cluster unit including the `uptime`. The `uptime` is the age difference in seconds between the two units in the cluster.

In the example, the age of the subordinate unit is 189 seconds more than the age of the primary unit. The age difference is less than five (5) minutes (less than 300 seconds), so age has no effect on primary unit selection.

### Changing the cluster age difference margin

You can change the cluster age difference margin using the following command:

```
config system ha
    set ha-uptime-diff-margin <margin>
end
```

Where the `<margin>` can be from 1 to 65535 seconds (default = 300).

### Resetting the uptime of a unit

For debugging purpose, you may want to reset the HA member’s uptime without restarting the unit or changing the status of a monitored interface.

**To manually change the uptime:**

```
# diagnose sys ha reset-uptime
```

The command resets the HA age internally and does not affect the up time displayed for cluster units using the `diagnose sys ha dump-by all-vcluster` or `diagnose sys ha dump-by all-vcluster` command. It also does not affect the time displayed on the Dashboard or cluster members list.

### Check HA synchronization status

The HA synchronization status can be viewed in the GUI through either a widget on the *Dashboard* or on the *System > HA* page. It can also be confirmed through the CLI. When a cluster is out of synchronization, administrators should correct the issue as soon as possible as it affects the configuration integrity and can cause issues to occur.

When units are out of synchronization in an HA cluster, the GUI will compare the HA checksums and display the tables that caused HA to be out of synchronization. This can be visualized on the HA monitor page and in the HA status widget.

### HA synchronization status in the GUI

Following HA setup, the *HA Status* widget can be added to the *Dashboard* that shows the HA synchronization statuses of the members.

A green checkmark is shown next to each member that is in synchronization.

<!-- page 3781 -->

A member that is out of synchronization is highlighted in red. Hover the cursor over the unsynchronized device to see the tables that are out of synchronization and the checksum values.

You can also go to *System > HA* to see the synchronization statuses of the members. A member that is out of synchronization will have a red icon next to its name. Hover the cursor over the unsynchronized device to see the tables that are out of synchronization and the checksum values.

Synchronized:

Unsynchronized:

### HA synchronization status in the CLI

In the CLI, run the `get system ha status` command to see if the cluster is in synchronization . The synchronization status is reported under *Configuration Status*.

When both members are in synchronization:

```
# get system ha status
HA Health Status: OK
Model: FortiGate-VM64
Mode: HA A-P
Group Name: docs
Group ID: 0
Debug: 0
Cluster Uptime: 0 days 0:52:39
Cluster state change time: 2021-04-29 13:17:03
Primary selected using:
    <2021/04/29 13:17:03> FGVMEV0000000002 is selected as the primary because its uptime is larger
than peer member FGVMEV7000000005.
    <2021/04/29 12:37:17> FGVMEV0000000002 is selected as the primary because it's the only member
in the cluster.
ses_pickup: disable
override: disable
Configuration Status:
    FGVMEV0000000002(updated 3 seconds ago): in-sync
    FGVMEV7000000005(updated 2 seconds ago): in-sync
System Usage stats:
    FGVMEV0000000002(updated 3 seconds ago):
        sessions=9, average-cpu-user/nice/system/idle=1%/0%/0%/99%, memory=66%
    FGVMEV7000000005(updated 2 seconds ago):
        sessions=0, average-cpu-user/nice/system/idle=0%/0%/0%/100%, memory=65%
HBDEV stats:
    FGVMEV0000000002(updated 3 seconds ago):
        port2: physical/1000auto, up, rx-bytes/packets/dropped/errors=7698164/22719/0/0,
tx=7815947/23756/0/0
        port4: physical/1000auto, up, rx-bytes/packets/dropped/errors=714501/1749/0/0,
tx=724254/1763/0/0
    FGVMEV7000000005(updated 2 seconds ago):
        port2: physical/1000auto, up, rx-bytes/packets/dropped/errors=7819515/23764/0/0,
tx=7697305/22724/0/0
        port4: physical/1000auto, up, rx-bytes/packets/dropped/errors=726500/1766/0/0,
tx=714129/1751/0/0
MONDEV stats:
    FGVMEVYKXTDJN932(updated 3 seconds ago):
        port3: physical/1000auto, up, rx-bytes/packets/dropped/errors=4610/15/0/0, tx=1224/21/0/0
    FGVMEV7000000005(updated 2 seconds ago):
        port3: physical/1000auto, up, rx-bytes/packets/dropped/errors=1200/20/0/0, tx=630/10/0/0
Primary
            : FGDocs-P
                              , FGVMEV0000000002, HA cluster index = 0
Secondary
            : FGDocs-S
                              , FGVMEV7000000005, HA cluster index = 1
number of vcluster: 1
vcluster 1: work 169.254.0.1
Primary: FGVMEV0000000002, HA operating index = 0
Secondary: FGVMEV7000000005, HA operating index = 1
```

<!-- page 3782 -->
When one of the members is out of synchronization:

```
# get system ha status
HA Health Status: OK
Model: FortiGate-VM64
Mode: HA A-P
Group Name: docs
Group ID: 0
Debug: 0
Cluster Uptime: 0 days 2:24:46
Cluster state change time: 2021-04-29 13:17:03
Primary selected using:
    <2021/04/29 13:17:03> FGVMEV0000000002 is selected as the primary because its uptime is larger
than peer member FGVMEV7000000005.
    <2021/04/29 12:37:17> FGVMEV0000000002 is selected as the primary because it's the only member
in the cluster.
ses_pickup: disable
override: disable
Configuration Status:
    FGVMEV0000000002(updated 0 seconds ago): in-sync
    FGVMEV7000000005(updated 3 seconds ago): out-of-sync
System Usage stats:
    FGVMEV0000000002(updated 0 seconds ago):
        sessions=11, average-cpu-user/nice/system/idle=1%/0%/0%/99%, memory=67%
    FGVMEV7000000005(updated 3 seconds ago):
        sessions=0, average-cpu-user/nice/system/idle=0%/0%/0%/100%, memory=65%
HBDEV stats:
    FGVMEV0000000002(updated 0 seconds ago):
        port2: physical/1000auto, up, rx-bytes/packets/dropped/errors=22257271/64684/0/0,
tx=24404848/69893/0/0
        port4: physical/1000auto, up, rx-bytes/packets/dropped/errors=12026623/29407/0/0,
tx=12200664/29417/0/0
    FGVMEV7000000005(updated 3 seconds ago):
        port2: physical/1000auto, up, rx-bytes/packets/dropped/errors=24401109/69877/0/0,
tx=22245634/64666/0/0
        port4: physical/1000auto, up, rx-bytes/packets/dropped/errors=12195025/29401/0/0,
tx=12018480/29390/0/0
MONDEV stats:
    FGVMEV0000000002(updated 0 seconds ago):
        port3: physical/1000auto, up, rx-bytes/packets/dropped/errors=4610/15/0/0, tx=1224/21/0/0
    FGVMEV7000000005(updated 3 seconds ago):
        port3: physical/1000auto, up, rx-bytes/packets/dropped/errors=1200/20/0/0, tx=630/10/0/0
Primary
            : FGDocs-P
                              , FGVMEV0000000002, HA cluster index = 0
Secondary
            : FGDocs-S
                              , FGVMEV7000000005, HA cluster index = 1
number of vcluster: 1
vcluster 1: work 169.254.0.1
Primary: FGVMEV0000000002, HA operating index = 0
Secondary: FGVMEV7000000005, HA operating index = 1
```

<!-- page 3783 -->
### Filtering the synchronization status by virtual cluster ID

The HA status information can be filtered for a specific virtual cluster in the CLI. The following example HA configuration has 10 virtual clusters, and the status information is filtered for virtual cluster 8.

**To view the HA synchronization status of the entire cluster:**

```
# get system ha status
HA Health Status:
    WARNING: FG101FTK19000007 has hbdev down;
    WARNING: FG101FTK19000009 has hbdev down;
Model: FortiGate-101F
Mode: HA A-P
Group Name: FGDocs
Group ID: 5
Debug: 0
Cluster Uptime: 0 days 0:8:29
Cluster state change time: 2023-05-24 15:00:56
Primary selected using:
  virtual cluster 1:
<2023/05/24 14:53:11> vcluster-1: FG101FTK19000007 is selected as the primary because its override
priority is larger than peer member FG101FTK19000009.
  virtual cluster 2:
<2023/05/24 14:58:49> vcluster-2: FG101FTK19000007 is selected as the primary because its override
priority is larger than peer member FG101FTK19000009.
  virtual cluster 3:
<2023/05/24 14:58:49> vcluster-3: FG101FTK19000007 is selected as the primary because its override
priority is larger than peer member FG101FTK19000009.
  ...
  virtual cluster 10:
<2023/05/24 15:00:56> vcluster-10: FG101FTK19000009 is selected as the primary because its
override priority is larger than peer member FG101FTK19000007.
<2023/05/24 15:00:55> vcluster-10: FG101FTK19000007 is selected as the primary because its
override priority is larger than peer member FG101FTK19000009.
ses_pickup: disable
override:
    vcluster_1 disable
    vcluster_2 disable
    vcluster_3 disable
    ...
    vcluster_10 disable
Configuration Status:
    FG101FTK19000007(updated 2 seconds ago): in-sync
    FG101FTK19000007 chksum dump: bb 79 03 7c bf 28 16 dc 14 99 23 9f 53 94 1a f0
    FG101FTK19000009(updated 1 seconds ago): out-of-sync
    FG101FTK19000009 chksum dump: 92 24 8c 43 db ed a3 f2 6f 6c cc 06 56 f5 0f 76
System Usage stats:
    FG101FTK19000007(updated 2 seconds ago):
        sessions=11, average-cpu-user/nice/system/idle=0%/0%/0%/99%, memory=33%
    FG101FTK19000009(updated 1 seconds ago):
        sessions=0, average-cpu-user/nice/system/idle=0%/0%/0%/99%, memory=32%
HBDEV stats:
    FG101FTK19000007(updated 2 seconds ago):
        ha1: physical/1000auto, up, rx-bytes/packets/dropped/errors=8490968/16615/0/0,
tx=3116622/7352/0/0
        ha2: physical/00, down, rx-bytes/packets/dropped/errors=0/0/0/0, tx=0/0/0/0
    FG101FTK19000009(updated 1 seconds ago):
        ha1: physical/1000auto, up, rx-bytes/packets/dropped/errors=7359328/16036/0/0,
tx=4369340/8183/0/0
        ha2: physical/00, down, rx-bytes/packets/dropped/errors=0/0/0/0, tx=0/0/0/0
Primary
            : FortiGate-101F  , FG101FTK19000007, HA cluster index = 0
Secondary
            : FortiGate-101F  , FG101FTK19000009, HA cluster index = 1
number of vcluster: 10
vcluster 1: work 169.254.0.1
Primary: FG101FTK19000007, HA operating index = 0
Secondary: FG101FTK19000009, HA operating index = 1
vcluster 2: work 169.254.0.1
Primary: FG101FTK19000007, HA operating index = 0
Secondary: FG101FTK19000009, HA operating index = 1
vcluster 3: work 169.254.0.1
Primary: FG101FTK19000007, HA operating index = 0
Secondary: FG101FTK19000009, HA operating index = 1
...
vcluster 10: standby 169.254.0.2
Secondary: FG101FTK19000007, HA operating index = 1
Primary: FG101FTK19000009, HA operating index = 0
```

<!-- page 3785 -->
**To view the HA synchronization status of virtual cluster 8:**

```
# get system ha status 8
HA Health Status:
    WARNING: FG101FTK19000007 has hbdev down;
    WARNING: FG101FTK19000009 has hbdev down;
Model: FortiGate-101F
Mode: HA A-P
Group Name: FGDocs
Group ID: 5
Debug: 0
Cluster Uptime: 0 days 0:8:48
Cluster state change time: 2023-05-24 15:00:56
Primary selected using:
  virtual cluster 8:
<2023/05/24 15:00:55> vcluster-8: FG101FTK19000007 is selected as the primary because its override
priority is larger than peer member FG101FTK19000009.
ses_pickup: disable
override:
    vcluster_8 disable
Configuration Status:
    FG101FTK19000007(updated 2 seconds ago): in-sync
    FG101FTK19000007 chksum dump: bb 79 03 7c bf 28 16 dc 14 99 23 9f 53 94 1a f0
    FG101FTK19000009(updated 1 seconds ago): out-of-sync
    FG101FTK19000009 chksum dump: 92 24 8c 43 db ed a3 f2 6f 6c cc 06 56 f5 0f 76
System Usage stats:
    FG101FTK19000007(updated 2 seconds ago):
        sessions=11, average-cpu-user/nice/system/idle=0%/0%/0%/99%, memory=33%
    FG101FTK19000009(updated 1 seconds ago):
        sessions=0, average-cpu-user/nice/system/idle=0%/0%/0%/99%, memory=32%
HBDEV stats:
    FG101FTK19000007(updated 2 seconds ago):
        ha1: physical/1000auto, up, rx-bytes/packets/dropped/errors=8721683/17144/0/0,
tx=3214512/7536/0/0
        ha2: physical/00, down, rx-bytes/packets/dropped/errors=0/0/0/0, tx=0/0/0/0
    FG101FTK19000009(updated 1 seconds ago):
        ha1: physical/1000auto, up, rx-bytes/packets/dropped/errors=7616471/16547/0/0,
tx=4440283/8383/0/0
        ha2: physical/00, down, rx-bytes/packets/dropped/errors=0/0/0/0, tx=0/0/0/0
Primary
            : FortiGate-101F  , FG101FTK19000007, HA cluster index = 0
Secondary
            : FortiGate-101F  , FG101FTK19000009, HA cluster index = 1
number of vcluster: 10
vcluster 8: work 169.254.0.1
Primary: FG101FTK19000007, HA operating index = 0
Secondary: FG101FTK19000009, HA operating index = 1
```

<!-- page 3786 -->
### Out-of-band management with reserved management interfaces

As part of an HA configuration, you can reserve up to four management interfaces to provide direct management access to all cluster units. For each reserved management interface, you can configure a different IP address, administrative access, and other interface settings, for each cluster unit. By connecting these interfaces to your network, you can separately manage each cluster unit from different IP addresses.

- Reserved management interfaces provide direct management access to each cluster unit, and give each cluster unit a different identity on your network. This simplifies using external services, such as SNMP, to monitor separate cluster units.

- Reserved management interfaces are not assigned HA virtual MAC addresses. They retain the permanent hardware address of the physical interface, unless you manually change it using the `config system` `interface` command.

- Reserved management interfaces and their IP addresses should not be used for managing a cluster using FortiManager. To manage a FortiGate HA cluster with FortiManager, use the IP address of one of the cluster unit interfaces.

- Configuration changes to a reserved management interface are not synchronized to other cluster units. Other configuration changes are automatically synchronized to all cluster units.

- An interface configured with `set dedicated-to management` under `config system interface` cannot be used as an HA reserved management interface. The two roles have incompatible interface ownership and routing requirements. A dedicated management interface is reserved for FortiGate management access, while a reserved management interface is controlled by the HA subsystem and uses member-specific management IPs and routing.

You can configure an in-band management interface for a cluster unit. See In-band management on page 3792 for information. In-band management does not reserve the interface exclusively for HA management.

### Management interface

Enable HTTPS or HTTP administrative access on the reserved management interfaces to connect to the GUI of each cluster unit. On secondary units, the GUI has the same features as the primary unit, except for unit specific information, for example:

- The System Information widget on the Status dashboard shows the secondary unit's serial number.

- In the cluster members list at *System > HA*, you can change the HA configuration of the unit that you are logged into. You can only change the host name and device priority of the primary and other secondary units.

- The system events logs show logs for the device that you are logged into. Use the HA device drop down to view the log messages for other cluster units, including the primary unit.

<!-- page 3787 -->

Enable SSH administrative access on the reserved management interfaces to connect to the CLI of each cluster unit. The CLI prompt includes the host of the cluster unit that you are connected to. Use the `execute ha manage` command to connect to other cluster unit CLIs.

Enable SNMP administrative access on a reserved management interface to use SNMP to monitor each cluster unit using the interface's IP address. Direct management of cluster members must also be enabled, see Configuration examples on page 3788.

Reserved management interfaces are available in both NAT and transparent mode, and when the cluster is operating with multiple VDOMs.

### FortiCloud, FortiSandbox, and other management services

By default, management services such as FortiCloud, FortiSandbox, SNMP, remote logging, and remote authentication, use a cluster interface. This means that communication from each cluster unit will come from a cluster interface of the primary unit, and not from the individual cluster unit's interface.

You can configure HA reserved management interfaces to be used for communication with management services by enabling the `ha-direct` option. This separates management traffic for each cluster unit, and allows each unit to be individually managed. This is especially useful when cluster units are in different physical locations.

The following management features will then use the HA reserved management interface:

- SSH, HTTP, HTTPS administration

- Remote logging, including syslog, FortiAnalyzer, and FortiCloud

- SNMP queries and traps

- Remote authentication and certificate verification using LDAP, RADIUS, and TACACS+

Remote authentication and certificate verification using LDAP, RADIUS, and TACACS+ follow specific routing behaviors based on configuration. The `interface-selection` option (specify/sdwan) takes the highest priority and overrides `ha-direct`. Meanwhile, setting a `source-ip` disables `ha-direct`, but `source-ip` and `interface-selection` operate independently without overriding or interacting with each other. On an HA secondary unit, if either `source-ip` or `interface-selection` is configured, traffic is routed through the HA primary unit, and `ha-direct` is ignored.

- Communication with FortiSandbox

- NetFlow and sflow, see Routing NetFlow data over the HA management interface on page 3809 for information.

Any other management function not explicitly listed above is not supported, such as Security Fabric connectivity and new device registration.

Syntax for HA reserved management interfaces is as follows:

```
config system ha
    set ha-mgmt-status enable
    config ha-mgmt-interfaces
        edit 1
            set interface <interface>
            set dst <destination IP>
            set gateway <IPv4 gateway>
            set gateway6 <IPv6 gateway>
        next
    end
    set ha-direct enable
end
```

<!-- page 3788 -->
The `ha-direct` option is a pre-requisite for allowing communication on each HA reserved management interface for various management services listed above. Once enabled, all `source-ip` settings will be unset from log related, netflow and sflow management services. SNMP requires `ha-direct` to be configured under SNMP settings only. See below for more configuration options.

### Configuration examples

The configuration examples below will use the following topology:

Two FortiGate units are already operating in a cluster. On each unit, port8 is connected to the internal network through a switch and configured as an out-of-band reserved management interface.

Configuration changes to the reserved management interface are not synchronized to other cluster units.

**Administrative access and default route for HA management interface**

To configure the primary unit's reserved management interface, configure an IP address and management access on port8. Then, configure the necessary HA settings to enable the HA reserved management interface and its route. To configure the secondary unit's reserved management interface, access the unit's CLI through the primary unit, and configure an IP address, management access on port8, and the necessary HA settings. Configuration changes to the reserved management interface are not synchronized to other cluster units.

<!-- page 3789 -->

**To configure the primary unit reserved management interface to allow HTTPS, SSH, and ICMP access:**

**1.** From a computer on the internal network, connect to the CLI at 10.11.101.100 on port2. **2.** Change the port8 IP address and management access:

```
config system interface
    edit port8
        set ip 10.11.101.101/24
        set allowaccess https ping ssh
    next
end
```

**3.** Configure the HA settings for the HA reserved management interface by defining a default route to route to the gateway 10.11.101.2:

```
config system ha
    set ha-mgmt-status enable
    config ha-mgmt-interfaces
        edit 1
            set interface port8
            set gateway 10.11.101.2
        next
    end
end
```

You can now log into the primary unit's GUI by browsing to https://10.11.101.101. You can also log into the primary unit's CLI by using an SSH client to connect to 10.11.101.101.

**To configure secondary unit reserved management interfaces to allow HTTPS, SSH, and ICMP access:**

**1.** From a computer on the internal network, connect to the primary unit's CLI. **2.** Connect to the secondary unit with the following command:

```
execute ha manage <unit id> <username> <password>
```

**3.** Change the port8 IP address and management access:

```
config system interface
    edit port8
        set ip 10.11.101.102/24
        set allowaccess https ping ssh
    next
end
exit
```

**4.** Configure the HA settings for the HA reserved management interface by defining a default route to route to the gateway 10.11.101.2:

<!-- page 3790 -->

```
config system ha
    set ha-mgmt-status enable
    config ha-mgmt-interfaces
        edit 1
            set interface port8
            set gateway 10.11.101.2
        next
    end
end
```

You can now log into the secondary unit's GUI by browsing to https://10.11.101.102. You can also log into the secondary unit's CLI by using an SSH client to connect to 10.11.101.102.

**SNMP monitoring**

The SNMP server can get status information from the cluster members. To use the reserved management interfaces, you must add at least one HA direct management host to an SNMP community. If the SNMP configuration includes SNMP users with user names and passwords, HA direct management must be enabled for the users.

**To configure the cluster for SNMP management using the reserved management interfaces in the CLI:**

**1.** Allow SNMP on port8 on both primary and secondary units:

```
config system interface
    edit port8
        append allowaccess snmp
    next
end
```

**2.** Add an SNMP community with a host for the reserved management interface of each cluster member. The host includes the IP address of the SNMP server.

```
config system snmp community
    edit 1
        set name "Community"
        config hosts
            edit 1
                set ip 10.11.101.20 255.255.255.255
                set ha-direct enable
            next
        end
    next
end
```

Enabling `ha-direct` in a non-HA environment will make SNMP unusable.

**3.** Add an SNMP user for the reserved management interface:

<!-- page 3791 -->

```
config system snmp user
    edit "1"
        set notify-hosts 10.11.101.20
        set ha-direct enable
    next
end
```

The SNMP configuration is synchronized to all cluster units.

**To get CPU, memory, and network usage information from the SNMP manager for each cluster unit using the reserved management IP addresses:**

**1.** Connect to the SNMP manager CLI. **2.** Get resource usage information for the primary unit using the MIB fields:

```
snmpget -v2c -c Community 10.11.101.101 fgHaStatsCpuUsage
snmpget -v2c -c Community 10.11.101.101 fgHaStatsMemUsage
snmpget -v2c -c Community 10.11.101.101 fgHaStatsNetUsage
```

**3.** Get resource usage information for the primary unit using the OIDs:

```
snmpget -v2c -c Community 10.11.101.101 1.3.6.1.4.1.12356.101.13.2.1.1.3.1
snmpget -v2c -c Community 10.11.101.101 1.3.6.1.4.1.12356.101.13.2.1.1.4.1
snmpget -v2c -c Community 10.11.101.101 1.3.6.1.4.1.12356.101.13.2.1.1.5.1
```

**4.** Get resource usage information for the secondary unit using the MIB fields:

```
snmpget -v2c -c Community 10.11.101.102 fgHaStatsCpuUsage
snmpget -v2c -c Community 10.11.101.102 fgHaStatsMemUsage
snmpget -v2c -c Community 10.11.101.102 fgHaStatsNetUsage
```

**5.** Get resource usage information for the primary unit using the OIDs:

```
snmpget -v2c -c Community 10.11.101.102 1.3.6.1.4.1.12356.101.13.2.1.1.3.1
snmpget -v2c -c Community 10.11.101.102 1.3.6.1.4.1.12356.101.13.2.1.1.4.1
snmpget -v2c -c Community 10.11.101.102 1.3.6.1.4.1.12356.101.13.2.1.1.5.1
```

### Firewall local-in policies for the reserved management interface

Enabling `ha-mgmt-intf-only` applies the local-in policy only to the VDOM that contains the reserved management interface. The incoming interface is set to match any interface in the VDOM.

**To add local-in policies for the reserved management interface:**

```
config firewall local-in-policy
    edit 0
        set ha-mgmt-intf-only enable
        set intf any
        set srcaddr internal-net
        set dstaddr mgmt-int
        set action accept
        set service HTTPS
        set schedule weekdays
    next
end
```

<!-- page 3792 -->
### NTP over reserved management interfaces

When NTP is enabled in an HA cluster, the primary unit will always be the unit to contact the NTP server and synchronize system time to the secondary units over the HA heartbeat interface. However, in the event that the primary should contact the NTP server over the HA reserved management interface, then the `ha-direct` option should be enabled under the `config system ha` settings.

```
config system interface
    edit port5
        set ip 172.16.79.46 255.255.255.0
    next
end
config system ha
    set group-name FGT-HA
    set mode a-p
    set password **********
    set ha-mgmt-status enable
    config ha-mgmt-interfaces
        edit 1
            set interface port5
            set gateway 172.16.79.1
        next
    end
    set ha-direct enable
end
config system ntp
    set ntpsync enable
    set syncinterval 5
end
```

### In-band management

In-band management IP addresses are an alternative to reserved HA management interfaces, and do not require reserving an interface exclusively for management access. They can be added to multiple interfaces on each cluster unit.

The in-band management IP address is accessible from the network that the cluster interface is connected to. It should be in the same subnet as the interface that you are adding it to. It cannot be in the same subnet as other interface IP addresses.

In-band management interfaces support ping, HTTP, HTTPS, and SNMP administrative access options.

<!-- page 3793 -->

Primary and secondary units can respond on the management IP to traffic from different networks by using the routing table. The secondary unit uses the kernel routing table synchronized from the primary to route the traffic.

In-band management IP address configuration is not synchronized to other cluster units.

**To add an in-band management IP address to port23 with HTTPS, SSH, and SNMP access:**

```
config system interface
    edit port23
        set ip 172.25.12.1/24
        set management-ip 172.25.12.5/24
        set allowaccess https ssh snmp
    next
end
```

### Upgrading FortiGates in an HA cluster

You can upgrade the firmware on an HA cluster in the same way as on a standalone FortiGate. During a firmware upgrade, the cluster upgrades the primary unit and all of the subordinate units to the new firmware image.

Before upgrading a cluster, back up your configuration (Configuration backups and reset on page 4129), schedule a maintenance window, and make sure that you are using a supported upgrade path (https://docs.fortinet.com/upgrade-tool).

### Uninterrupted upgrade

An uninterrupted upgrade occurs without interrupting communication in the physical or virtual cluster.

To upgrade the cluster firmware without interrupting communication, use the following steps. These steps are transparent to the user and the network, and might result in the cluster selecting a new primary unit.

**1.** The administrator uploads a new firmware image using the GUI or CLI. See Upgrading individual devices on page 3613 for details. **2.** The firmware is upgraded on all of the subordinate units. **3.** A new primary unit is selected from the upgraded subordinates. **4.** The firmware is upgraded on the former primary unit. **5.** Primary unit selection occurs, according to the standard primary unit selection process.

If all of the subordinate units crash or otherwise stop responding during the upgrade process, the primary unit will continue to operate normally, and will not be upgraded until at least one subordinate rejoins the cluster.

<!-- page 3794 -->

Uninterrupted upgrade does not guarantee that reboots will stagger after changes to CLI settings that require a reboot. Changing settings in the CLI that require a reboot will typically display a warning, such as:

```
The configuration will take effect after system reboot.
Do you want to continue? (y/n)
```

This can result in all of the cluster units rebooting at the same time.

### Interrupted upgrade

An interrupted upgrade upgrades all cluster members at the same time. This takes less time than an uninterrupted upgrade, but it interrupts communication in the cluster. Interrupted upgrade is disabled by default.

**To enable interrupted upgrade:**

```
config system ha
    set upgrade-mode simultaneous
end
```

### Distributed HA clusters

FGCP HA supports cluster units installed in different physical locations to achieve geo-redundancy. This may be desirable in large enterprises that deploy multiple data centers and network infrastructure to prevent interruptions caused by downtime in one location or region. Distributed clusters (or geographically distributed clusters) can have cluster units in different rooms in the same building, different buildings in the same location, or different geographical regions (cities, countries, or continents). When disruption is detected in one location, traffic can be routed to another location and failed over to the HA unit in the same cluster to prevent major downtime.

Just like any FGCP HA cluster, distributed clusters require heartbeat communication between cluster units over a Layer 2 network. In a distributed cluster, this heartbeat communication can take place over a dedicated lease-line, MPLS, or other L2 WAN solutions. Most Data Center Interconnect (DCI) or MPLS-based solutions that support Layer 2 extensions between the remote data centers should also support HA heartbeat communication between the FortiGates in the distributed locations.

For more information about FGCP HA heartbeats, see HA heartbeat interface on page 3744.

<!-- page 3795 -->

Because of the possible distance between the cluster members, it may take longer for heartbeat packets to be transmitted between cluster units. If the time it takes and the possible latency and packet losses cause the configured heartbeat lost threshold to be exceeded, then a split brain scenario can occur (see Split brain scenario).

To avoid this, you can increase the heartbeat interval (the time between the sending of heartbeat packets) so that the cluster expects extra time between heartbeat packets. A general rule is to configure the failover time to be longer than the maximum latency. You could also increase the `hb-lost-threshold`, which is the number of lost heartbeats to signal a failure, in order to tolerate losing more heartbeat packets if the network connection is less reliable.

**To configure the heartbeat interval and lost threshold:**

```
config system ha
    set hb-interval <integer>
    set hb-lost-threshold <integer>
end
```

A longer interval and threshold can lead to slower failover time, and a shorter interval and threshold may lead to false positives. Therefore, these settings should be fine-tuned based on individual network scenarios. Additional options include:

- Using multiple heartbeat interfaces and different link paths for heartbeat packets to optimize HA heartbeat communication.

- Configuring QoS on the links used for HA heartbeat traffic to make sure heartbeat communication has the highest priority.

For information about changing the heartbeat interval and other heartbeat related settings, see Modifying heartbeat timing.

### HA between remote sites over managed FortiSwitches

In a multi-site FortiGate HA topology that uses managed FortiSwitches in a multi-chassis link aggregation group (MCLAG) to connect between sites, HA heartbeat signals can be sent through the switch layer of the FortiSwitches, instead of through back-to-back links between the heartbeat interfaces. This means that two fiber connections can be used, instead of four (two back-to-back heartbeat fiber connections and two

<!-- page 3796 -->

connections for the FortiSwitches). The FortiSwitches can be different models, but must all support MCLAG and be running version 6.4.2 or later.

This example shows how to configure heartbeat VLANs to assign to the access ports that the heartbeat interfaces connect to, passing over the trunk between the FortiSwitches on the two sites.

FortiGate HA is with two FortiGates in separate locations and the switch layer connection between the FortiSwitches is used for the heartbeat signal.

**To configure the example:**

**1.** Disconnect the physical connections between Site 1 and Site 2:

- Disconnect the cable on Site 1 FSW-1 port 12.

- Disconnect the cable on Site 1 FSW-2 port 10. **2.** Configure Site 1:

<!-- page 3797 -->

**a.** On the FortiGate, go to *WiFi & Switch Controller > FortiLink Interface* and configure FortiLink:

**b.** Go to *System > HA* and configure HA: **i.** Set the heartbeat ports to the ports that are connected to FortiSwitch. **ii.** Adjust the priority and enable override so that this FortiGate becomes the primary.

**c.** Go to *WiFi & Switch Controller > FortiSwitch VLANs* and create switch VLANs that are dedicated to each FortiGate HA heartbeat interface between the two FortiGates: Heartbeat VLAN 1000 and Heartbeat VLAN 1100.

<!-- page 3798 -->

**d.** Assign the native VLAN of the switch ports that are connected to the heartbeat ports to the created VLAN. Each HA heartbeat should be in its own VLAN. **i.** Go to *WiFi & Switch Controller > FortiSwitch Ports*. **ii.** In the *Native VLAN* column for the heartbeat port that is connected to FSW-1, click the edit icon and select the *Heartbeat* VLAN.

**iii.** In the *Native VLAN* column for the heartbeat port that is connected to FSW-2, click the edit icon and select the *Heartbeat2* VLAN. **e.** On each FortiSwitch, enable MCLAG-ICL on the trunk port:

```
config switch trunk
    edit D243Z17000032-0
        set mclag-icl enable
    next
end
```

**3.** Configure Site 2 the same as Site 1, except set the HA priority so that the FortiGate becomes the secondary. **4.** Disconnect the physical connections for FortiGate HA and FortiLink interfaces on Site 2:

- Disconnect the cable on Site 2 FSW-1 ports 47 and 48.

- Disconnect the cable on Site 2 FSW-2 ports 47 and 48. **5.** Connect cables between the FortiSwitch MCLAG in Site 1 and Site 2:

- Connect a cable from Site 1 FSW-1 port 12 to Site 2 FSW-1 port 22.

- Connect a cable from Site 1 FSW-2 port 10 to Site 2 FSW-2 port 20. **6.** On all of the FortiSwitches, configure the `auto-isl-port-group`. The group must match on both sides. **a.** Site 1 FSW-1: Set `members` to the port that is connected to Site 2 FSW-1:

```
config switch auto-isl-port-group
    edit 1
        set members port12
    next
end
```

<!-- page 3799 -->
**b.** Site 1 FSW-2: Set `members` to the port that is connected to Site 1 FSW-1:

```
config switch auto-isl-port-group
    edit 1
        set members port22
    next
end
```

**c.** Site 2 FSW-1: Set `members` to the port that is connected to Site 2 FSW-2:

```
config switch auto-isl-port-group
    edit 1
        set members port10
    next
end
```

**d.** Site 2 FSW-2: Set `members` to the port that is connected to Site 1 FSW-2:

```
config switch auto-isl-port-group
    edit 1
        set members port20
    next
end
```

**7.** Connect the FortiGate HA and FortiLink interface connections on Site 2. **8.** Configure a firewall policy and route for traffic so that the client can reach the internet. **9.** Wait for HA to finish synchronizing and for all of the FortiSwitches to come online, then on FortiGate-1, go to *WiFi & Switch Controller > Managed FortiSwitches* and select the Topology view from the drop-down on the right. The page should look similar to the following:

<!-- page 3800 -->

**To test the configuration to confirm what happens when there is a failover:**

**1.** On both PC-1 and PC-2, access the internet and monitor traffic. The traffic should be going through the primary FortiGate. **2.** Perform a continuous ping to an outside IP address, then reboot any one of the FortiSwitches. Traffic from both Site 1 and Site 2 to the internet should be recovered in approximately five seconds. **3.** Perform a continuous ping to an outside IP address, then force an HA failover (see Force HA failover for testing and demonstrations on page 3811). Traffic from both Site 1 and Site 2 to the internet should be recovered in approximately five seconds. **4.** After an HA failover, on the new primary FortiGate, go to *WiFi & Switch Controller > Managed FortiSwitch*. The switch layer tiering will be changed so that the directly connected FortiSwitches are at the top of the topology.

### HA using a hardware switch to replace a physical switch

An HA cluster can be deployed without physical switches connecting the traffic interfaces on the primary and secondary members. This setup may be desirable in certain environments where the network infrastructure must be kept to a bare minimum.

Generally, using a hardware switch to replace a physical switch is not recommended, as it offers no redundancy or interface monitoring. If one FortiGate loses power, all of the clients connected to that FortiGate device cannot go to another device until that FortiGate recovers. A hardware switch cannot be used as a monitor interface in HA. Any incoming or outgoing link failures on hardware member interfaces will not trigger failover; this can affect traffic. Therefore, assess your environment thoroughly before applying this solution.

<!-- page 3801 -->

### Examples

The examples use the following topology:

### Traffic between hardware switches

When using Hardware switch in HA environment, a client device connected to the hardware switch on the primary FortiGate can communicate with client devices connected to the hardware switch on secondary FortiGates as long as there is a direct connection between the two switches.

**To configure the FortiGate devices:**

**1.** Connect the LAN side of the FortiGate cluster as shown in the topology diagram. **2.** On each FortiGate, configure HA:

```
config system ha
    set mode a-a
    set group-name Example_cluster
    set password **********
    set hbdev ha1 10 ha2 20
end
```

**3.** On the primary FortiGate, configure the hardware switch:

```
config system virtual-switch
    edit Hardware-SW
        set physical-switch sw0
        config port
            edit port3
            next
            edit port4
            next
        end
    next
end
```

**4.** On each FortiGate, configure the IP addresses on the hardware switches:

<!-- page 3802 -->

```
config system interface
    edit Hardware-SW
        set ip 192.168.10.1 255.255.255.0
        set allowaccess ping ssh http https
    next
end
```

After configuring the hardware switches, PC1 and PC2 can now communicate with each other.

### Traffic passes through FortiGate

If client device needs to send traffic through the FortiGate, additional firewall configuration on the FortiGate is required.

All traffic from the hardware switches on either the primary or secondary FortiGate reaches the primary FortiGate first. The traffic is then directed according to the HA mode and firewall configuration.

On the WAN side, in order for both HA members to reach the upstream router without connecting to a switch, a hardware switch must be configured with a direct connection between the cluster members.

**To configure the FortiGate devices:**

**1.** Connect the WAN side of the FortiGate cluster as shown in the topology diagram. **2.** On the primary FortiGate, configure another hardware switch for the WAN connection:

```
config system virtual-switch
    edit Hardware-SW2
        set physical-switch sw0
        config port
            edit port1
            next
            edit port2
            next
        end
    next
end
```

**3.** On each FortiGate, configure the IP addresses on the hardware switch:

```
config system interface
    edit Hardware-SW2
        set ip 172.16.200.1 255.255.255.0
        set allowaccess ping ssh http https
    next
end
```

**4.** On each FortiGate, configure a firewall policy:

```
config firewall policy
    edit 1
        set srcintf Hardware-SW
        set dstintf Hardware-SW2
        set srcaddr all
        set dstaddr all
        set service ALL
        set action accept
        set schedule always
        set nat enable
    next
end
```

<!-- page 3803 -->
**5.** On each FortiGate, configure a static route:

```
config router static
    edit 1
        set device Hardware-SW2
        set gateway 172.16.200.254
    next
end
```

Traffic from PC1 and PC2 can now reach destinations outside of the FortiGate cluster.

### VDOM exceptions

VDOM exceptions are settings that can be selected for specific VDOMs or all VDOMs that are not synchronized to other HA members. This can be required when cluster members are not in the same physical location, subnets, or availability zones in a cloud environment.

Some examples of possible use cases include:

- You use different source IP addresses for FortiAnalyzer logging from each cluster member. See Override FortiAnalyzer and syslog server settings on page 3805 for more information.

- You need to keep management interfaces that have specific VIPs or local subnets that cannot transfer from being synchronized.

- In a unicast HA cluster in the cloud, you use NAT with different IP pools in different subnets, so IP pools must be exempt.

- In a unicast HA cluster in the cloud, when HA members have different interface IPs, the local gateway (`local-gw`) used to define the local end of the VPN tunnel may need to be specified individually for IPsec tunnel failover to occur.

When a VDOM exception is configured, the object will not be synchronized between the primary and secondary devices when the HA forms. Different options can be configured for every object.

When VDOM mode is disabled, the configured object is excluded for the entire device. To define a scope, VDOM mode must be enabled and the object must be configurable in a VDOM.

VDOM exceptions are synchronized to other HA cluster members.

**To configure VDOM exceptions:**

```
config global
    config system vdom-exception
        edit 1
            set object <object name>
            set scope {all* | inclusive | exclusive}
            set vdom <vdom name>
        next
    end
end
```

<!-- page 3804 -->
| `object` | The name of the configuration object that can be configured independently for some or all of the VDOMs. See Objects on page 3804 for a list of available settings and resources. |
|---|---|
| `scope` | Determine if the specified object is configured independently for all VDOMs or a subset of VDOMs. • `all`: Configure the object independently on all VDOMs. • `inclusive`: Configure the object independently only on the specified VDOMs. • `exclusive`: Configure the object independently on all of the VDOMs that are not specified. |
| `vdom` | The names of the VDOMs that are included or excluded. |

### Objects

The following settings and resources can be exempt from synchronization in an HA cluster:

| log.fortianalyzer.setting log.fortianalyzer.override-setting log.fortianalyzer2.setting log.fortianalyzer2.override-setting log.fortianalyzer3.setting log.fortianalyzer3.override-setting log.fortianalyzer-cloud.setting log.fortianalyzer-cloud.override-setting log.syslogd.setting log.syslogd.override-setting log.syslogd2.setting log.syslogd2.override-setting log.syslogd3.setting log.syslogd3.override-setting log.syslogd4.setting log.syslogd4.override-setting system.central-management system.csf system.snmp.sysinfo | user.radius system.interface* vpn.ipsec.phase1-interface* vpn.ipsec.phase2-interface* router.bgp* router.route-map* router.prefix-list* firewall.ippool* firewall.ippool6* router.static* router.static6* firewall.vip* firewall.vip6* system.sdwan* system.saml* router.policy* router.policy6* |
|---|---|

* This setting can only be configured on cloud VMs.

<!-- page 3805 -->

### Override FortiAnalyzer and syslog server settings

In an HA cluster, secondary devices can be configured to use different FortiAnalyzer devices and syslog servers than the primary device. VDOMs can also override global syslog server settings.

### Configure a different syslog server on a secondary HA device

**To configure the primary HA device:**

**1.** Configure a global syslog server:

```
config global
    config log syslog setting
        set status enable
        set server 172.16.200.44
        set facility local6
        set format default
    end
end
```

**2.** Set up a VDOM exception to enable setting the global syslog server on the secondary HA device:

```
config global
    config system vdom-exception
        edit 1
            set object log.syslogd.setting
        next
    end
end
```

<!-- page 3806 -->
**To configure the secondary HA device:**

**1.** Configure a global syslog server:

```
config global
    config log syslogd setting
        set status enable
        set server 172.16.200.55
        set facility local5
    end
end
```

**2.** After the primary and secondary device synchronize, generate logs on the secondary device.

**To confirm that logs are been sent to the syslog server configured on the secondary device:**

**1.** On the primary device, retrieve the following packet capture from the secondary device's syslog server:

```
# diagnose sniffer packet any "host 172.16.200.55" 6
interfaces=[any]
filters=[host 172.16.200.55]
​266.859494 port2 out 172.16.200.2.7434 -> 172.16.200.55.514: udp 278
0x0000
         0000 0000 0000 0009 0f09 0004 0800 4500
                                                       ..............E.
0x0010
         0132 f3c7 0000 4011 9d98 ac10 c802 ac10
                                                       .2....@.........
0x0020
         c837 1d0a 0202 011e 4b05 3c31 3734 3e64
                                                       .7......K.<174>d
0x0030
         6174 653d 3230 3230 2d30 332d 3134 2074
                                                       ate=2020-03-14.t
0x0040
         696d 653d 3132 3a30 303a 3035 2064 6576
                                                       ime=12:00:05.dev
0x0050
         6e61 6d65 3d22 466f 7274 6947 6174 652d
                                                       name="FGT-81E-Sl
0x0060
         3831 455f 4122 2064 6576 6964 3d22 4647
                                                       ave-A".devid="FG
0x0070
         5438 3145 3451 3136 3030 3030 3438 2220
                                                       T81E4Q16000048".
0x0080
         6c6f 6769 643d 2230 3130 3030 3230 3032
                                                       logid="010002002
0x0090
         3722 2074 7970 653d 2265 7665 6e74 2220
                                                       7".type="event".
0x00a0
         7375 6274 7970 653d 2273 7973 7465 6d22
                                                       subtype="system"
0x00b0
         206c 6576 656c 3d22 696e 666f 726d 6174
                                                       .level="informat
0x00c0
         696f 6e22 2076 643d 2276 646f 6d31 2220
                                                       ion".vd="vdom1".
0x00d0
         6576 656e 7474 696d 653d 3135 3834 3231
                                                       eventtime=158421
0x00e0
         3234 3035 3835 3938 3335 3639 3120 747a
                                                       2405859835691.tz
0x00f0
         3d22 2d30 3730 3022 206c 6f67 6465 7363
                                                       ="-0700".logdesc
0x0100
         3d22 4f75 7464 6174 6564 2072 6570 6f72
                                                       ="Outdated.repor
0x0110
         7420 6669 6c65 7320 6465 6c65 7465 6422
                                                       t.files.deleted"
0x0120
         206d 7367 3d22 4465 6c65 7465 2031 206f
                                                       .msg="Delete.1.o
0x0130
         6c64 2072 6570 6f72 7420 6669 6c65 7322
                                                       ld.report.files"
```

<!-- page 3807 -->
### Configure a different syslog server in the root VDOM on a secondary HA device

**To configure the primary HA device:**

**1.** Configure a global syslog server:

```
config global
    config log syslog setting
        set status enable
        set server 172.16.200.44
        set facility local6
        set format default
    end
end
```

**2.** Set up a VDOM exception to enable `syslog-override` in the secondary HA device root VDOM:

```
config global
    config system vdom-exception
        edit 1
            set object log.syslogd.override-setting
            set scope inclusive
            set vdom root
        next
    end
end
```

**3.** In the VDOM, enable `syslog-override` in the log settings, and set up the override syslog server:

```
config root
    config log setting
        set syslog-override enable
    end
    config log syslog override-setting
        set status enable
        set server 172.16.200.44
        set facility local6
        set format default
    end
end
```

<!-- page 3808 -->
After `syslog-override` is enabled, an override syslog server must be configured, as logs will not be sent to the global syslog server.

**To configure the secondary HA device:**

**1.** Configure an override syslog server in the root VDOM:

```
config root
    config log syslogd override-setting
        set status enable
        set server 172.16.200.55
        set facility local5
        set format default
    end
end
```

**2.** After the primary and secondary device synchronize, generate logs in the root VDOM on the secondary device.

**To confirm that logs are been sent to the syslog server configured for the root VDOM on the secondary device:**

**1.** On the primary device, retrieve the following packet capture from the syslog server configured in the root VDOM on the secondary device:

```
# diagnose sniffer packet any "host 172.16.200.55" 6
interfaces=[any]
filters=[host 172.16.200.55]
156.759696 port2 out 172.16.200.2.1165 -> 172.16.200.55.514: udp 277
0x0000
         0000 0000 0000 0009 0f09 0004 0800 4500
                                                       ..............E.
0x0010
         0131 f398 0000 4011 9dc8 ac10 c802 ac10
                                                       .1....@.........
0x0020
         c837 048d 0202 011d af5f 3c31 3734 3e64
                                                       .7......._<174>d
0x0030
         6174 653d 3230 3230 2d30 332d 3134 2074
                                                       ate=2020-03-14.t
0x0040
         696d 653d 3131 3a33 353a 3035 2064 6576
                                                       ime=11:35:05.dev
0x0050
         6e61 6d65 3d22 466f 7274 6947 6174 652d
                                                       name="FGT-81E-Sl
0x0060
         3831 455f 4122 2064 6576 6964 3d22 4647
                                                       ave-A".devid="FG
0x0070
         5438 3145 3451 3136 3030 3030 3438 2220
                                                       T81E4Q16000048".
0x0080
         6c6f 6769 643d 2230 3130 3030 3230 3032
                                                       logid="010002002
0x0090
         3722 2074 7970 653d 2265 7665 6e74 2220
                                                       7".type="event".
0x00a0
         7375 6274 7970 653d 2273 7973 7465 6d22
                                                       subtype="system"
0x00b0
         206c 6576 656c 3d22 696e 666f 726d 6174
                                                       .level="informat
0x00c0
         696f 6e22 2076 643d 2272 6f6f 7422 2065
                                                       ion".vd="root".e
0x00d0
         7665 6e74 7469 6d65 3d31 3538 3432 3130
                                                       venttime=1584210
0x00e0
         3930 3537 3539 3334 3132 3632 2074 7a3d
                                                       905759341262.tz=
0x00f0
         222d 3037 3030 2220 6c6f 6764 6573 633d
                                                       "-0700".logdesc=
0x0100
         224f 7574 6461 7465 6420 7265 706f 7274
                                                       "Outdated.report
0x0110
         2066 696c 6573 2064 656c 6574 6564 2220
                                                       .files.deleted".
0x0120
         6d73 673d 2244 656c 6574 6520 3220 6f6c
                                                       msg="Delete.2.ol
0x0130
         6420 7265 706f 7274 2066 696c 6573 22
                                                       d.report.files"
```

<!-- page 3809 -->
### Routing NetFlow data over the HA management interface

In an HA environment, the `ha-direct` option allows data from services such as syslog, FortiAnalyzer, SNMP, and NetFlow to be routed over the outgoing interface.

The following example shows how NetFlow data can be routed over the HA management interface mgmt1.

An interface configured with `set dedicated-to management` under `config system` `interface` cannot be selected as an HA reserved management interface. The two roles have different interface ownership and routing requirements, so reserve the interface for HA management only (do not set `dedicated-to management` on it). See Out-of-band management with reserved management interfaces on page 3786.

**To route NetFlow data over the HA management interface:**

**1.** On the primary unit (FortiGate A), configure the HA and mgmt1 interface settings:

```
(global) # config system ha
    set group-name "test-ha"
    set mode a-p
    set password *********
    set hbdev "port6" 50
    set hb-interval 4
    set hb-lost-threshold 10
    set session-pickup enable
    set ha-mgmt-status enable
    config ha-mgmt-interfaces
        edit 1
            set interface "mgmt1"
        next
    end
    set override enable
    set priority 200
    set ha-direct enable
end
(global) # config system interface
    edit "mgmt1"
        set ip 10.6.30.111 255.255.255.0
        set allowaccess ping https ssh http telnet fgfm
        set type physical
        set role lan
        set snmp-index 1
    next
end
```

<!-- page 3810 -->
**2.** On the secondary unit (FortiGate B), configure the HA and mgmt1 interface settings:

```
(global) # config system ha
    set group-name "test-ha"
    set mode a-p
    set password *********
    set hbdev "port6" 50
    set hb-interval 4
    set hb-lost-threshold 10
    set session-pickup enable
    set ha-mgmt-status enable
    config ha-mgmt-interfaces
        edit 1
            set interface "mgmt1"
        next
    end
    set override enable
    set priority 100
    set ha-direct enable
end
(global) # config system interface
    edit "mgmt1"
        set ip 10.6.30.112 255.255.255.0
        set allowaccess ping https ssh http telnet fgfm
        set type physical
        set role lan
        set snmp-index 1
    next
end
```

**3.** On the primary unit (FortiGate A), configure the NetFlow setting:

```
(global) # config system netflow
    set collector-ip 10.6.30.59
end
```

**4.** Verify that NetFlow uses the mgmt1 IP:

```
(global) # diagnose test application sflowd 3
```

**5.** Verify that the NetFlow packets are being sent by the mgmt1 IP:

```
(vdom1) # diagnose sniffer packet any 'udp and port 2055' 4
interfaces=[any]
filters=[udp and port 2055]
8.397265 mgmt1 out 10.6.30.111.1992 -> 10.6.30.59.2055: udp 60
23.392175 mgmt1 out 10.6.30.111.1992 -> 10.6.30.59.2055: udp 188
23.392189 mgmt1 out 10.6.30.111.1992 -> 10.6.30.59.2055: udp 60
...
3 packets received by filter
0 packets dropped by kernel
```

<!-- page 3811 -->
**6.** On the secondary device (FortiGate B), change the priority so that it becomes the primary:

```
(global) # config system ha
    set priority 250
end
```

**7.** Verify the NetFlow status on FortiGate A, which is using the new primary's mgmt1 IP:

```
(global) # diagnose test application sflowd 3
```

**8.** Verify that the NetFlow packets use the new source IP on FortiGate B:

```
(vdom1) # diagnose sniffer packet any 'udp and port 2055' 4
interfaces=[any]
filters=[udp and port 2055]
7.579574 mgmt1 out 10.6.30.112.3579 -> 10.6.30.59.2055: udp 60
22.581830 mgmt1 out 10.6.30.112.3579 -> 10.6.30.59.2055: udp 60
29.038336 mgmt1 out 10.6.30.112.3579 -> 10.6.30.59.2055: udp 1140
^C
3 packets received by filter
0 packets dropped by kernel
```

### Force HA failover for testing and demonstrations

This command should only be used for testing, troubleshooting, maintenance, and demonstrations. Do not use it in a live production environment outside of an active maintenance window.

HA failover can be forced on an HA primary device. The device will stay in a failover state (secondary) regardless of the conditions. The only way to remove the failover status is by manually turning it off.

**Syntax**

```
execute ha failover set <cluster_id>
execute ha failover unset <cluster_id>
```

| **Variable** | **Description** |
|---|---|
| `<cluster_id>` | The cluster ID is `1` for any cluster that is not in virtual cluster mode, and can be `1` or `2` if virtual cluster mode is enabled. |

<!-- page 3812 -->

**Example**

**To manually force an HA failover:**

```
# execute ha failover set 1
Caution: This command will trigger an HA failover.
It is intended for testing purposes.
Do you want to continue? (y/n)y
```

**To view the failover status:**

```
# execute ha failover status
failover status: set
```

**To view the system status of a device in forced HA failover:**

```
# get system ha status
HA Health Status: OK
Model: FortiGate-300D
Group Name:
Group ID: 240
Debug: 0
Cluster Uptime: 0 days 2:11:46
Cluster state change time: 2020-03-12 17:38:04
Primary selected using:
    <2020/03/12 17:38:04> FGT3HD3914800153 is selected as the primary because EXE_FAIL_OVER flag
is set on peer member FGT3HD3914800069.
    <2020/03/12 15:27:26> FGT3HD3914800069 is selected as the primary because it has the largest
value of override priority.
ses_pickup: disable
override: enable
Configuration Status:
    FGT3HD3914800069(updated 4 seconds ago): in-sync
    FGT3HD3914800153(updated 3 seconds ago): in-sync
System Usage stats:
    FGT3HD3914800069(updated 4 seconds ago):
        sessions=5, average-cpu-user/nice/system/idle=0%/0%/0%/100%, memory=30%
    FGT3HD3914800153(updated 3 seconds ago):
        sessions=41, average-cpu-user/nice/system/idle=0%/0%/0%/99%, memory=30%
HBDEV stats:
    FGT3HD3914800069(updated 4 seconds ago):
        port3: physical/1000auto, up, rx-bytes/packets/dropped/errors=15914162/42929/0/0,
tx=15681840/39505/0/0
        port5: physical/1000auto, up, rx-bytes/packets/dropped/errors=17670346/52854/0/0,
tx=20198409/54692/0/0
    FGT3HD3914800153(updated 3 seconds ago):
        port3: physical/1000auto, up, rx-bytes/packets/dropped/errors=16636700/45544/0/0,
tx=15529791/39512/0/0
        port5: physical/1000auto, up, rx-bytes/packets/dropped/errors=20199928/54699/0/0,
tx=17672146/52862/0/0
Secondary: FortiGate-300D
                           , FGT3HD3914800069, HA cluster index = 1
Primary: FortiGate-300D
                         , FGT3HD3914800153, HA cluster index = 0
number of vcluster: 1
vcluster 1: standby 169.254.0.1
Secondary: FGT3HD3914800069, HA operating index = 1
Primary: FGT3HD3914800153, HA operating index = 0
```

<!-- page 3813 -->
**To stop the failover status:**

```
# execute ha failover unset 1
Caution: This command may trigger an HA failover.
It is intended for testing purposes.
Do you want to continue? (y/n)y
```

**To view the system status of a device after forced HA failover is disabled:**

```
# get system ha status
HA Health Status: OK
Model: FortiGate-300D
Mode: HA A-P
Group Name:
Group ID: 240
Debug: 0
Cluster Uptime: 0 days 2:14:55
Cluster state change time: 2020-03-12 17:42:17
Primary selected using:
    <2020/03/12 17:42:17> FGT3HD3914800069 is selected as the primary because it has the largest
value of override priority.
    <2020/03/12 17:38:04> FGT3HD3914800153 is selected as the primary because EXE_FAIL_OVER flag
is set on peer member FGT3HD3914800069.
    <2020/03/12 15:27:26> FGT3HD3914800069 is selected as the primary because it has the largest
value of override priority.
ses_pickup: disable
override: enable
Configuration Status:
    FGT3HD3914800069(updated 3 seconds ago): in-sync
    FGT3HD3914800153(updated 2 seconds ago): in-sync
System Usage stats:
    FGT3HD3914800069(updated 3 seconds ago):
        sessions=0, average-cpu-user/nice/system/idle=0%/0%/0%/100%, memory=30%
    FGT3HD3914800153(updated 2 seconds ago):
        sessions=38, average-cpu-user/nice/system/idle=0%/0%/0%/100%, memory=30%
HBDEV stats:
    FGT3HD3914800069(updated 3 seconds ago):
        port3: physical/1000auto, up, rx-bytes/packets/dropped/errors=16302442/43964/0/0,
tx=16053848/40454/0/0
        port5: physical/1000auto, up, rx-bytes/packets/dropped/errors=18161941/54088/0/0,
tx=20615650/55877/0/0
    FGT3HD3914800153(updated 2 seconds ago):
        port3: physical/1000auto, up, rx-bytes/packets/dropped/errors=17033009/46641/0/0,
tx=15907891/40462/0/0
        port5: physical/1000auto, up, rx-bytes/packets/dropped/errors=20617180/55881/0/0,
tx=18163135/54091/0/0
Primary: FortiGate-300D
                         , FGT3HD3914800069, HA cluster index = 1
Secondary: FortiGate-300D
                           , FGT3HD3914800153, HA cluster index = 0
number of vcluster: 1
vcluster 1: work 169.254.0.2
Primary: FGT3HD3914800069, HA operating index = 0
Secondary: FGT3HD3914800153, HA operating index = 1
```

<!-- page 3814 -->
### Disabling stateful SCTP inspection

There is an option in FortiOS to disable stateful SCTP inspection. This option is useful when FortiGates are deployed in a high availability (HA) cluster that uses the FortiGate Clustering Protocol (FGCP) and virtual clustering in a multihoming topology. In this configuration, the primary stream control transmission protocol (SCTP) path traverses the primary FortiGate node by using its active VDOM (for example, VDOM1), and the backup SCTP path traverses the other passive FortiGate node by using its active VDOM (for example, VDOM2).

When stateful SCTP inspection is enabled, SCTP heartbeat traffic fails by means of the backup path because the primary path goes through a different platform and VDOM. Since there is no state sharing between VDOMs, the passive FortiGate is unaware of the original SCTP session and drops the heartbeats because of no associated sessions. When stateful SCTP inspection is disabled, the passive node permits the SCTP heartbeats to pass.

When set to `enable`, SCTP session creation without SCTP INIT is enabled. When set to `disable`, SCTP session creation without SCTP INIT is disabled (this is the default setting):

```
config system settings
    set sctp-session-without-init {enable | disable}
end
```

The following is an example topology and scenario:

In this example, FGT_A and FGT_B are in HA a-p mode with two virtual clusters. Two primaries exist on different FortiGate units. PC1 eth1 can access PC5 eth1 through VDOM1, and PC1 eth2 can access PC5 eth2 through VDOM2.

On PC5, to listen for an SCTP connection:

<!-- page 3815 -->

```
sctp_darn -H 172.16.200.55
                            -B 172.17.200.55 -P 2500 -l
```

On PC1, to start an SCTP connection:

```
sctp_darn -H 10.1.100.11 -B 20.1.100.11 -P 2600 -c 172.16.200.55 -c 172.17.200.55 -p 2500 -s
```

An SCTP four-way handshake is on one VDOM, and a session is created on that VDOM. With the default configuration, there is no session on any other VDOM, and the heartbeat on another path (another VDOM) is dropped. After enabling `sctp-session-without-init`, the other VDOM creates the session when it receives the heartbeat, and the heartbeat is forwarded:

```
config system settings
  set sctp-session-without-init enable
end
```

### Resume IPS scanning of ICCP traffic after HA failover

After HA failover occurs, the IPS engine will resume processing ICCP sessions and keep the traffic going on the new primary unit. `session-pickup` must be enabled in an active-passive cluster to pick up the ICCP sessions.

### Example

The following example uses an active-passive cluster. See HA active-passive cluster setup on page 3755 for more information.

**To configure HA:**

```
config system ha
    set group-name "HA-APP"
    set mode a-p
    set password ************
    set hbdev "port3" 100
    set session-pickup enable
    set override enable
end
```

**Session states before failover**

When HA is working, the ICCP session information is stored in the HA session cache on the secondary FortiGate.

**To verify the HA session cache on the secondary FortiGate:**

```
# diagnose ips share list
 HA Session Cache
  client=10.1.100.178:57218 server=172.16.200.177:102
    service=39, ignore_app_after=0, last_app=76919, buffer_len=32
    stock tags: nr=981, hash=e68dc8120970448
    custom tags: nr=0, hash=1a49b996b6a42aa2
    tags [count=2]: s-737, s-828,
```

<!-- page 3816 -->
The ICCP session information can be found in the IPS session list and the session table on the primary FortiGate.

**To verify the IPS session information on the primary FortiGate:**

```
# diagnose ips session list
SESSION id:1 serial:35487 proto:6 group:6 age:134 idle:1 flag:0x800012a6
        feature:0x4 encap:0 ignore:0,0 ignore_after:204800,0
        tunnel:0 children:0 flag:..s.-....-....
  C-10.1.100.178:57218, S-172.16.200.177:102
  state: C-ESTABLISHED/13749/0/0/0/0, S-ESTABLISHED/48951/0/0/0/0 pause:0, paws:0
  expire: 3599
  app: unknown:0 last:44684 unknown-size:0
  cnfm: cotp
  set: cotp
  asm: cotp
```

**To verify the system information on the primary FortiGate:**

```
# diagnose sys session list
session info: proto=6 proto_state=11 duration=209 expire=3585 timeout=3600 flags=00000000
socktype=0 sockport=0 av_idx=0 use=5
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255
state=log may_dirty ndr npu syn_ses app_valid
statistic(bytes/packets/allow_err): org=11980/104/1 reply=57028/164/1 tuples=3
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0
orgin->sink: org pre->post, reply pre->post dev=10->9/9->10 gwy=172.16.200.177/10.1.100.178
hook=post dir=org act=snat 10.1.100.178:57218->172.16.200.177:102(172.16.200.4:57218)
hook=pre dir=reply act=dnat 172.16.200.177:102->172.16.200.4:57218(10.1.100.178:57218)
hook=post dir=reply act=noop 172.16.200.177:102->10.1.100.178:57218(0.0.0.0:0)
pos/(before,after) 0/(0,0), 0/(0,0)
misc=0 policy_id=2 auth_info=0 chk_client_info=0 vd=1
serial=00008a9f tos=ff/ff app_list=2003 app=44684 url_cat=0
sdwan_mbr_seq=0 sdwan_service_id=0
rpdb_link_id=00000000 rpdb_svc_id=0 ngfwid=n/a
npu_state=0x003c94 ips_offload
npu info: flag=0x81/0x81, offload=8/8, ips_offload=1/1, epid=71/71, ipid=134/132,
vlan=0x0000/0x0000
vlifid=134/132, vtag_in=0x0000/0x0000 in_npu=1/1, out_npu=1/1, fwd_en=0/0, qid=10/10
```

**Sample log on current primary FortiGate:**

```
# execute log display
304 logs found.
10 logs returned.
28.8% of logs has been searched.
1: date=2021-06-04 time=16:54:40 eventtime=1622850881110547135 tz="-0700" logid="1059028704"
type="utm" subtype="app-ctrl" eventtype="signature" level="information" vd="vd1" appid=44684
srcip=10.1.100.178 dstip=172.16.200.177 srcport=57218 dstport=102 srcintf="port2"
srcintfrole="undefined" dstintf="port1" dstintfrole="undefined" proto=6 service="tcp/102"
direction="incoming" policyid=2 sessionid=35487 applist="test" action="pass" appcat="Industrial"
app="ICCP_Transfer.Reporting" incidentserialno=61868187 msg="Industrial: ICCP_Transfer.Reporting,"
apprisk="elevated"
```

<!-- page 3817 -->
**Session states after failover**

After HA failover, the IPS engine on the new primary picks up the related ICCP sessions and continues passing the traffic. The HA session cache disappears on the new primary. The ICCP session now appears on the IPS session list and session table on the new primary.

**To verify the IPS session information on the new primary FortiGate:**

```
# diagnose ips session list
SESSION id:1 serial:35487 proto:6 group:6 age:90 idle:2 flag:0x820012a3
        feature:0x4 encap:0 ignore:1,0 ignore_after:204800,0
        tunnel:0 children:0 flag:....-....-..i.
  C-10.1.100.178:57218, S-172.16.200.177:102
  state: C-ESTABLISHED/9114/0/0/0/0, S-ESTABLISHED/0/0/0/0/0 pause:0, paws:0
  expire: 28
  app: unknown:0 last:44684 unknown-size:0
```

The server and client IPs, ports, and protocols remain the same.

**To verify the system information on the primary FortiGate:**

```
# diagnose sys session list
session info: proto=6 proto_state=11 duration=569 expire=3577 timeout=3600 flags=00000000
socktype=0 sockport=0 av_idx=0 use=5
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255
state=log may_dirty ndr npu syn_ses app_valid
statistic(bytes/packets/allow_err): org=38629/308/1 reply=160484/483/1 tuples=3
tx speed(Bps/kbps): 158/1 rx speed(Bps/kbps): 1139/9
orgin->sink: org pre->post, reply pre->post dev=10->9/9->10 gwy=172.16.200.177/10.1.100.178
hook=post dir=org act=snat 10.1.100.178:57218->172.16.200.177:102(172.16.200.4:57218)
hook=pre dir=reply act=dnat 172.16.200.177:102->172.16.200.4:57218(10.1.100.178:57218)
hook=post dir=reply act=noop 172.16.200.177:102->10.1.100.178:57218(0.0.0.0:0)
pos/(before,after) 0/(0,0), 0/(0,0)
misc=0 policy_id=2 auth_info=0 chk_client_info=0 vd=1
serial=00008a9f tos=ff/ff app_list=2003 app=44684 url_cat=0
sdwan_mbr_seq=0 sdwan_service_id=0
rpdb_link_id=00000000 rpdb_svc_id=0 ngfwid=n/a
npu_state=0x003c94 ips_offload
npu info: flag=0x81/0x81, offload=8/8, ips_offload=1/1, epid=71/71, ipid=134/132,
vlan=0x0000/0x0000
vlifid=134/132, vtag_in=0x0000/0x0000 in_npu=1/1, out_npu=1/1, fwd_en=0/0, qid=10/10
```

The server and client IPs, ports, and NPU state remain the same.

<!-- page 3818 -->

**Sample log on new primary FortiGate:**

```
# execute log display
653 logs found.
10 logs returned.
65.8% of logs has been searched.
1: date=2021-06-04 time=17:05:20 eventtime=1622851521364635480 tz="-0700" logid="1059028704"
type="utm" subtype="app-ctrl" eventtype="signature" level="information" vd="vd1" appid=44684
srcip=10.1.100.178 dstip=172.16.200.177 srcport=57218 dstport=102 srcintf="port2"
srcintfrole="undefined" dstintf="port1" dstintfrole="undefined" proto=6 service="tcp/102"
direction="incoming" policyid=2 sessionid=35487 applist="test" action="pass" appcat="Industrial"
app="ICCP_Transfer.Reporting" incidentserialno=198181218 msg="Industrial: ICCP_
Transfer.Reporting," apprisk="elevated"
```

### Querying autoscale clusters for FortiGate VM

When a FortiGate VM secondary device is added to a cluster, the new secondary member can query the cluster about its autoscale environment. FortiManager can then run this query on the new secondary member to update its autoscale record.

**To view cluster information from a secondary member:**

```
# diagnose sys ha checksum autoscale-cluster
```

### Cluster information sample

**Sample cloud topology:**

```
FGT_BYOL; primary; 10.0.0.6; FGVM04TM00000066
FGT_BYOL; secondary; 10.0.0.7; FGVM00000000056
FGT_PAYG; secondary; 10.0.0.4; FGTAZ000000000CD
FGT_PAYG; secondary; 10.0.0.5; FGTAZ0000000003D
```

From the secondary device, you can see cluster checksums and the primary device:

```
  # diagnose sys ha checksum autoscale-cluster
================== FGTAZ000000000CD ==================
is_autoscale_master()=0
debugzone
global: 56 49 b3 02 f2 b7 5b 82 ec 2d c2 1a ff 80 8c 79
root: bf 18 cf 83 1e 04 c3 04 4c e4 66 bc 38 fe 3a dc
all: 77 06 d0 89 6e 06 c0 86 17 98 53 72 33 85 ae ff
checksum
global: 56 49 b3 02 f2 b7 5b 82 ec 2d c2 1a ff 80 8c 79
root: bf 18 cf 83 1e 04 c3 04 4c e4 66 bc 38 fe 3a dc
all: 77 06 d0 89 6e 06 c0 86 17 98 53 72 33 85 ae ff
================== FGVM04TM00000066 ==================
is_autoscale_master()=1
debugzone
global: 56 49 b3 02 f2 b7 5b 82 ec 2d c2 1a ff 80 8c 79
root: bf 18 cf 83 1e 04 c3 04 4c e4 66 bc 38 fe 3a dc
all: 77 06 d0 89 6e 06 c0 86 17 98 53 72 33 85 ae ff
checksum
global: 56 49 b3 02 f2 b7 5b 82 ec 2d c2 1a ff 80 8c 79
root: bf 18 cf 83 1e 04 c3 04 4c e4 66 bc 38 fe 3a dc
all: 77 06 d0 89 6e 06 c0 86 17 98 53 72 33 85 ae ff
================== FGVM00000000056 ==================
is_autoscale_master()=0
debugzone
global: 56 49 b3 02 f2 b7 5b 82 ec 2d c2 1a ff 80 8c 79
root: bf 18 cf 83 1e 04 c3 04 4c e4 66 bc 38 fe 3a dc
all: 77 06 d0 89 6e 06 c0 86 17 98 53 72 33 85 ae ff
checksum
global: 56 49 b3 02 f2 b7 5b 82 ec 2d c2 1a ff 80 8c 79
root: bf 18 cf 83 1e 04 c3 04 4c e4 66 bc 38 fe 3a dc
all: 77 06 d0 89 6e 06 c0 86 17 98 53 72 33 85 ae ff
================== FGTAZ0000000003D ==================
is_autoscale_master()=0
debugzone
global: 56 49 b3 02 f2 b7 5b 82 ec 2d c2 1a ff 80 8c 79
root: bf 18 cf 83 1e 04 c3 04 4c e4 66 bc 38 fe 3a dc
all: 77 06 d0 89 6e 06 c0 86 17 98 53 72 33 85 ae ff
checksum
global: 56 49 b3 02 f2 b7 5b 82 ec 2d c2 1a ff 80 8c 79
root: bf 18 cf 83 1e 04 c3 04 4c e4 66 bc 38 fe 3a dc
all: 77 06 d0 89 6e 06 c0 86 17 98 53 72 33 85 ae ff
```

<!-- page 3819 -->
**To get ha sync information from the secondary device:**

```
# get test hasync 50
autoscale_count=69. current_jiffies=41235125
    10.0.0.6, timeo=31430, serial_no=FGVM04TM19001766
    10.0.0.7, timeo=31430, serial_no=FGVM04TM19008156
    10.0.0.5, timeo=31430, serial_no=FGTAZR7UZRKKNR3D
```

### Cluster virtual MAC addresses

In a cluster, each primary device interface requires a virtual MAC (VMAC) address. HA uses VMAC addresses during failover. If a failover occurs, the new primary device interfaces will have the same VMAC addresses and IP addresses as the failed primary device. As a result, most network equipment will identify the new primary device as the same device as the failed primary device and continue to communicate with the cluster.

The following methods are available to assign VMAC addresses to interfaces:

- Manual assignment

- Automatic assignment based on MAC address

- Automatic assignment based on vcluster ID, group ID, and physical index

See Determining VMAC addresses on page 3821 for more information.

<!-- page 3820 -->

If a cluster is operating in NAT mode with an automatic VMAC assignment method, FGCP assigns a different VMAC address to each primary device interface. VLAN subinterfaces are assigned the same VMAC address as the physical interface that the VLAN subinterface is added to. Redundant or 802.3ad aggregate interfaces are assigned the VMAC address of the first interface in the redundant or aggregate list.

If a cluster is operating in transparent mode with an automatic VMAC assignment method, FGCP assigns a VMAC address to the primary device's management IP address. Since you can connect to the management IP address from any interface, all FortiGate interfaces appear to have the same VMAC address.

The MAC address of a reserved management interface does not change to a VMAC address; it keeps its original MAC address.

Subordinate device MAC addresses do not change. Use `diagnose hardware` `deviceinfo nic <interface>` on the subordinate device to display the MAC addresses of each interface.

A MAC address conflict can occur when two clusters are operating on the same network using the same group ID (see Diagnosing packet loss). It is recommended that each cluster in the same network and broadcast domain uses a unique group

### Failover

When the new primary device is selected after a failover, the primary device sends gratuitous ARP packets to update the devices connected to the cluster interfaces (usually layer 2 switches) with the VMAC addresses. This is sometimes called using gratuitous ARP packets (or GARP packets) to train the network. The gratuitous ARP packets sent from the primary unit are intended to make sure that the layer 2 switch forwarding databases (FDBs) are updated as quickly as possible.

Sending gratuitous ARP packets is not a requirement because connected devices will eventually learn of the new ports to forward the packets to. However, many network switches will update their FDBs more quickly after a failover if the new primary device sends gratuitous ARP packets.

### Configuring ARP packet settings

The following settings can be configured.

```
config system ha
    set arps <integer>
    set arps-interval <integer>
    set gratuitous-arps {enable | disable}
    set link-failed-signal {enable | disable}
end
```

| `arps <integer>` | Set the number of gratuitous ARPs; lower the value to reduce traffic, and increase the value to reduce failover time (1 - 60, default = 5). |
|---|---|
| `arps-interval <integer>` | Set the time between gratuitous ARPs; lower the value to reduce failover time, and increase the value to reduce traffic, in seconds (1 - 20, default = 8). |
| `gratuitous-arps {enable \|` `disable}` | Enable/disable gratuitous ARPs (default = enable). |
| `link-failed-signal {enable \|` `disable}` | Enable/disable shutting down all interfaces for one second after a failover. Use if gratuitous ARPs do not update the network (default = disable). |

<!-- page 3821 -->

If you disable sending gratuitous ARP packets, it is recommended to enable the `link-failed-signal` setting. The `linked-fail-signal` alerts the connected switches of a failed link, which triggers them to react immediately to the changes.

For more information about gratuitous ARP packets see RFC 826 and RFC 3927.

### Determining VMAC addresses

The following methods are available to assign virtual MAC addresses to interfaces, and they are listed in order of highest to lowest priority:

- Manual VMAC assignment on page 3821

- Automatic VMAC assignment based on hardware MAC address on page 3822

- Automatic VMAC assignment based on vcluster ID, group ID, and physical index on page 3822

**Manual VMAC assignment**

You can manually assign virtual MAC addresses to each interface, including physical, EMAC, or FortiExtender interfaces. Manual virtual MAC assignments override other virtual MAC address assignments on the interface.

```
config system interface
    edit <interface>
        set virtual-mac <mac_address>
    next
end
```

**To manually assign a virtual MAC address to an interface:**

```
config system interface
    edit "wan1"
        set ip 172.16.200.1 255.255.255.0
        set allowaccess ping https ssh snmp http telnet
        set virtual-mac 06:d5:90:04:f8:9c
        set type physical
        set snmp-index 3
        config ipv6
            set ip6-address 2000:172:16:200::1/64
            set ip6-allowaccess ping https ssh snmp http telnet
        end
    next
end
```

<!-- page 3822 -->
**Automatic VMAC assignment based on hardware MAC address**

FGCP can automatically assign virtual MAC addresses to physical interfaces based on hardware MAC address of the primary device with the locally administered bit (U/L bit) changed to `1`. For example, `00:xx:xx:xx:xx:xx` becomes `02:xx:xx:xx:xx:xx`. You must use `set auto-virtual-mac-interface` to the interfaces to use this feature.

```
config system ha
    set auto-virtual-mac-interface <interface> [interface(s)]
end
```

In a 48-bit MAC address, the U/L bit refers to the second least significant bit in the first octet of the hexadecimal MAC address. When this bit is 0, it indicates that the MAC address is Universal, meaning that it is assigned by a central authority. When this bit is 1, it indicates that the MAC address is Local, meaning that it is assigned locally. For example, the first octet of 00 represented in binary is 00000000, where the U/L bit is 0. Whereas the first octet of 02 represented in binary is 00000010, where the U/L bit is set to 1.

**To configure automatic virtual MAC address assignment:**

```
config system ha
    set group-id 20
    set group-name "MMMMM"
    set mode a-p
    set password **********
    set hbdev "ha1" 50 "ha2" 100
    set auto-virtual-mac-interface "wan1" "port1" "port2" "ha1" "ha2" "port3" "port4" "port5"
"port6" "port7" "port8" "dmz"
    set upgrade-mode simultaneous
    set override enable
    set priority 200
end
```

**Automatic VMAC assignment based on vcluster ID, group ID, and physical index**

FGCP can automatically assign virtual MAC addresses to each primary device interface based on vcluster ID, group ID, and physical index. This automatic VMAC assignment method is used when the `set auto-virtual-mac-interface` option is disabled.

With this method, specific logic and variables determine VMAC addresses. The variables are:

<!-- page 3823 -->

- **Virtual cluster (vcluster) ID**: What is the vcluster ID that the interface belongs to?

The vcluster ID used in the following logic is the number configured in the FortiGate minus 1. In this example the cluster ID is 0:

```
config vcluster
    edit 1
```

- **Group ID**: What is the group ID that the interface belongs to?

- **Physical index**: What is the value of the physical index receiving the VMAC? The following command can be used to locate the physical index number:

```
# diagnose sys ha dump-by debug-zone
(…)
<hatalk>
                       mgmt
                               ifindex=4
                                               phyindex=0
                                                                      mac=04.d5…
<hatalk>
                       ha
                               ifindex=3
                                               phyindex=1
                                                                      mac=04.d5…
<hatalk>
                       wan1
                               ifindex=17
                                               phyindex=2
                                                                      mac=04.d5…
<hatalk>
                       wan2
                               ifindex=18
                                               phyindex=3
                                                                      mac=04.d5…
```

The physical indexes used in this document are examples and may not match your interface indexes.

The logic uses the vcluster ID, group ID, and physical index variables to determine VMAC addresses as summarized in the following table:

| **Logic** | **Vcluster ID** | **Group ID** | **Physical index** |
|---|---|---|---|
| Logic 1 | 0 or 1 | Greater than 255 | Less than 128 |
| Logic 2 | 0 or 1 | Less than 256 | Less than 128 |
| Logic 3 | 0 or 1 | Less than 256 | Greater than 127 |
| Logic 4 | Greater than 1 | 0-7 | Less than 1024 |

**Logic 1: vcluster ID 0 or 1, group ID > 255, and physical index < 128**

The start of the VMAC address is always `e0:23:ff:--:--:--` with the last 24 bits defined as follows:

| **Preset bits** | **Group ID** | **Vcluster ID** | **Physical index** |
|---|---|---|---|
| `1 1 1 1 1 1` | `- - : - - - - - - - - :` | `-` | `- - - - - - -` |

This example uses group ID = 500 and vcluster ID = 0:

- Group ID

- 500 – 256 = 244

- 24410 = 0111101002

- Group ID = 0011110100

- Vcluster ID

<!-- page 3824 -->

- 010 = 02

- Vcluster ID = 0

- Physical index

- port7 physical index = 10

- 1010 = 00010102

- port8 physical index = 12

- 1210 = 00011002

- port9 physical index = 14

- 1410 = 00011102 Resulting in these VMAC addresses:

| **Interface** | **VMAC binary (last 24 bits)** | **VMAC hex (full)** |
|---|---|---|

|  | **Preset bits** | **Group ID** | **Vcluster** **ID** | **Physical index** |  |
|---|---|---|---|---|---|
| port1 | 1 1 1 1 1 1 | 0 0 1 1 1 1 0 1 0 0 | 0 | 0 0 0 1 0 1 0 | e0:23:ff:fc:f4:0a |
| port2 | 1 1 1 1 1 1 | 0 0 1 1 1 1 0 1 0 0 | 0 | 0 0 0 1 1 0 0 | e0:23:ff:fc:f4:0c |
| port3 | 1 1 1 1 1 1 | 0 0 1 1 1 1 0 1 0 0 | 0 | 0 0 0 1 1 1 0 | e0:23:ff:fc:f4:0e |

**Logic 2: vcluster ID 0 & 1, group ID < 256, and physical index < 128**

The start of the VMAC address is always `00:09:0f:09:--:--` with the last 16 bits defined as follows:

| **Group ID** | **Vcluster ID** | **Physical index** |
|---|---|---|
| `- - - - - - - - : -` | `-` | `- - - - - - -` |

This example uses group ID = 200, vcluster ID = 1, and interfaces with physical indexes less than 128:

- Group ID:

- 20010 = 110010002

- Group ID = 11001000

- Vcluster ID:

- 110 = 12

- Vcluster ID = 1

- Interfaces:

- port25 physical index = 100

- 10010 = 11001002

- port31 physical index = 120

- 12010 = 11110002

- port38 physical index = 127

- 12710 = 11111112 Resulting in these VMAC addresses:

<!-- page 3825 -->

| **Interface** | **VMAC binary (last 16 bits)** | **VMAC hex (full)** |
|---|---|---|

|  | **Group ID** | **Vcluster** **ID** | **Physical index** |  |
|---|---|---|---|---|
| port1 | 1 1 0 0 1 0 0 0 | 1 | 1 1 0 0 1 0 0 | 00:09:0f:09:c8:e4 |
| port2 | 1 1 0 0 1 0 0 0 | 1 | 1 1 1 1 0 0 0 | 00:09:0f:09:c8:f8 |
| port3 | 1 1 0 0 1 0 0 0 | 1 | 1 1 1 1 1 1 1 | 00:09:0f:09:c8:ff |

**Logic 3: vcluster ID 0 & 1, group ID < 256, and physical index > 127**

The start of the VMAC address is always `70:4c:a5:--:--:--` with the last 24 bits defined as follows:

| **Physical index** | **Vcluster ID** | **Group ID** |
|---|---|---|
| `- - - - - - - - : - - - - - - -` | `- :` | `- - - - - - - -` |

This example uses group ID = 25, vcluster ID = 1, and interfaces with physical indexes above 127:

- Group ID:

- 2510 = 110012

- Group ID = 00011001

- Vcluster ID:

- 110 = 12

- Vcluster ID = 1

- Interfaces:

- port40 physical index = 230

- 230 – 128 = 102

- 10210 = 11001102

- port45 physical index = 240

- 240 – 128 = 112

- 11210 = 11100002

- port50 physical index = 250

- 250 – 128 = 122

- 12210 = 11110102 Resulting in these VMAC addresses:

| **Interface** | **VMAC binary (last 24 bits)** | **VMAC hex (full)** |
|---|---|---|

|  | **Physical index** | **Vcluster** **ID** | **Group ID** |  |
|---|---|---|---|---|
| port1 | 0 0 0 0 0 0 0 0 1 1 0 0 1 1 0 | 1 | 0 0 0 1 1 0 0 1 | 70:4c:a5:00:cd:19 |
| port2 | 0 0 0 0 0 0 0 0 1 1 1 0 0 0 0 | 1 | 0 0 0 1 1 0 0 1 | 70:4c:a5:00:e1:19 |
| port3 | 0 0 0 0 0 0 0 0 1 1 1 1 0 1 0 | 1 | 0 0 0 1 1 0 0 1 | 70:4c:a5:00:f5:19 |

<!-- page 3826 -->

**Logic 4: vcluster ID >= 2**

When the vcluster ID is 2 or greater, the group ID must be between 0 and 7.

The start of the VMAC address is always `e0:23:ff:--:--:--` with the last 24 bits defined as follows:

| **Preset bits** | **Physical index** | **Vcluster ID** | **Group ID** |
|---|---|---|---|
| `1 1 1 1 1 1` | `- - : - - - - - - - - :` | `- - - - -` | `- - -` |

This example uses group ID = 6 and vcluster ID = 9:

- Group ID

- 610 = 1102

- Group ID = 110

- Vcluster ID

- 910 = 10012

- Vcluster ID = 01001

- Interfaces

- port1 physical index = 310

- 310 = 00000000112

- port2 physical index = 610

- 610 = 00000001102

- port3 physical index = 910

- 910 = 00000010012 Resulting in these VMAC addresses:

| **Interface** | **VMAC binary (last 24 bits)** | **VMAC hex (full)** |
|---|---|---|

|  | **Preset bits** | **Physical index** | **Vcluster** **ID** | **Group ID** |  |
|---|---|---|---|---|---|
| port1 | 1 1 1 1 1 1 | 0 0 0 0 0 0 0 0 1 1 | 0 1 0 0 1 | 1 1 0 | e0:23:ff:fc:03:4e |
| port2 | 1 1 1 1 1 1 | 0 0 0 0 0 0 0 1 1 0 | 0 1 0 0 1 | 1 1 0 | e0:23:ff:fc:06:4e |
| port3 | 1 1 1 1 1 1 | 0 0 0 0 0 0 1 0 0 1 | 0 1 0 0 1 | 1 1 0 | e0:23:ff:fc:09:4e |

### Displaying VMAC addresses

Each FortiGate physical interface has two MAC addresses: the permanent and current hardware addresses. The permanent hardware address cannot be changed, as it is the actual MAC address of the interface hardware. The current hardware address can be changed, as it is the address seen by the network.

**To change the current hardware address on a FortiGate not operating in HA:**

```
config system interface
    edit <name>
        set macaddr <address>
    next
end
```

<!-- page 3827 -->
In an operating cluster, the current hardware address of each cluster device interface is changed to the HA virtual MAC address by the FGCP. The `macaddr` option is not available for a functioning cluster.

**To display MAC addresses on a FortiGate operating in HA:**

```
# diagnose hardware deviceinfo nic port1
...
Current_HWaddr 00:09:0f:09:ff:02
Permanent_HWaddr 08:5b:0e:72:3b:b2
```

### Diagnosing packet loss

A network can experience packet loss when two FortiGate HA clusters are deployed in the same broadcast domain due to MAC address conflicts. You can resolve the MAC address conflict by changing the HA group ID (or cluster ID) configuration of the two clusters.

You can diagnose packet loss by pinging from one cluster to the other, or by pinging both of the clusters from a device within the broadcast domain.

**To check for a MAC address conflict in a HA cluster:**

**1.** On Cluster_1 and Cluster_2, check the VMAC address (`Current_HWaddr`) used in an interface on the primary device:

```
# diagnose hardware deviceinfo nic <interface>
```

If the group prefix and group hexadecimal ID are identical, there will be MAC address conflicts. **2.** Change one of the clusters to use a different group ID:

```
config system ha
    set group-id <integer>
end
```

<!-- page 3828 -->
### Abbreviated TLS handshake after HA failover

TLS sessions that pass through an HA A-A or A-P cluster can use an abbreviated TLS handshake instead of a full TLS handshake upon failover from a primary HA unit to a secondary HA unit. This reduces session pickup delays by reducing the time needed to renegotiate the TLS session, given that the TLS session ticket can be re-used.

To accomplish this, FortiOS uses the web proxy global `ssl-ca-cert` to generate the key used in the TLS session ticket:

```
config web-proxy global
    set ssl-ca-cert "Fortinet_CA_SSL"
end
```

The certificate can be synchronized to the secondary HA unit, which allows the secondary unit to generate the same session key for a TLS session. When a TLS session reconnects after HA failover using the same session ticket as the first session, the new primary unit is able to generate the same key matching that session ticket and allow an abbreviated handshake.

### Example

In this example, OpenSSL is used to create a TLS session between the client and the server through the primary FortiGate. The session ticket is outputted and saved. Upon failover, the same session ticket is reused to create a TLS session through the new primary unit. Because the new primary unit uses the same certificate to generate the key for the TLS session ticket, it allows the connection to be made using an abbreviated TLS handshake.

This example is for demonstration purposes only. In a normal failover, TLS sessions from clients will automatically be able to re-establish using an abbreviated handshake through the new primary unit.

**To verify if an abbreviated TLS handshake is used after HA failover:**

**1.** On the client using OpenSSL, open a new session to 172.16.200.44:443 and output the session ticket to a file called aaa.txt. This session will pass through the current HA primary unit:

```
# openssl s_client -connect 172.16.200.44:443 -sess_out aaa.txt
```

**2.** Fail over the primary unit to the secondary unit. The HA secondary unit starts handling the traffic. **3.** On the client, try connecting to 172.16.200.44:443 using the same saved session ticket as before (aaa.txt):

```
# openssl s_client -connect 172.16.200.44:443 -sess_in aaa.txt
```

**4.** Verify whether the session succeeds in using the original session ticket:

<!-- page 3829 -->

```
Reused, TLSv1.3, Cipher is TLS_AES_256_GCM_SHA384
Server public key is 4096 bit
Secure Renegotiation IS NOT supported
Compression: NONE
Expansion: NONE
No ALPN negotiated
Early data was not sent
Verify return code: 19 (self signed certificate in certificate chain)
...
```

If the session is established using the same ticket, `Reused, TLSv1.3, Cipher is <name>` is displayed. If session is established using a new ticket, `New, TLSv1.3, Cipher is <name>` is displayed. The new primary is able to use the web proxy global `ssl-ca-cert` to generate the same key as the old primary that was used in the session ticket. So, the second TLS connection that reuses the TLS session ticket from the first session can complete an abbreviated TLS handshake.

### Session synchronization during HA failover for ZTNA proxy sessions

User information and TLS sessions are synchronized between HA members for ZTNA proxy sessions. When a failover occurs, the new primary unit will continue allowing sessions from the logged in users without asking for the client certificate and re-authentication again.

### Example

In this example, a FortiGate HA pair is acting as a ZTNA access proxy. Clients that are trying to access the web server on qa.test.com are proxied by the ZTNA access proxy. Remote clients must be registered to the EMS server, and pass a client certificate check and user authentication in order to connect. Upon HA member failure, a failover occurs and the new primary unit will continue to allow connections without requesting client certificate check and user authentication for existing users and devices.

This example assumes ZTNA and EMS server settings are already configured.

**To configure the HA settings:**

```
config system ha
    set group-name "501E"
    set mode a-p
    set password **********
    set hbdev "ha" 0
    set session-pickup enable
    set override disable
    set monitor "port1" "port2"
end
```

<!-- page 3830 -->
**To verify that the proxy sessions are synchronized between HA members:**

**1.** On the client, access the web server. The ZTNA access proxy challenges the user for a client certificate and user authentication.

**2.** On the primary FortiGate, verify that the user information and TLS sessions are synchronized between HA members. **a.** Verify the list of proxy users:

```
501E-primary # diagnose wad user list
ID: 1, VDOM: root, IPv4: 10.1.100.22
  user name
              : localuser1
  worker
              : 0
  duration
              : 8
  auth_type
              : IP
  auth_method : Basic
  pol_id
              : 1
  g_id
              : 0
  user_based  : 1
  expire
              : 597
  LAN:
    bytes_in=2093 bytes_out=5753
  WAN:
    bytes_in=2024 bytes_out=1235
```

**b.** Apply a filter to WAD debug to diagnose the wad informer process:

```
501E-primary # diagnose test application wad 2400
Set diagnosis process: type=informer index=0 pid=305
```

**c.** Show the user cache from the WAD informer. Verify that the localuser1 entry exists:

```
501E-primary # diagnose test application wad 110
users:
[1]
        localuser1@10.1.100.22:0 upn_domain= from:worker worker:6 vf:0 ref:1 stale=0
ntlm:0, has_fsae:0, guest:0
                user_node:(0x7fe18dcf0048) user:1[max=65536](0x7fe18dd08048) ip:1
(0x7fe18dd00048) scheme:0 outofsync:0(0) id:1
...
```

<!-- page 3831 -->
**d.** Verify using WAD real-time debugs on the secondary FortiGate. The user information is synchronized to the secondary FortiGate:

```
501E-secondary # diagnose wad debug enable category all
501E-secondary # diagnose wad debug enable level verbose
501E-secondary # diagnose debug enable
[I][p:296]
                         wad_proc_informer_ha_dgram_on_read:2811
                                                                 Got HA msg: type=0,
sizeof(msg)=8, dlen=80, sz=88
[I][p:296]
                         wad_proc_informer_on_ha_user_add
                                                          :1493
                                                                 reader:
ip=10.1.100.22:45852 vf=0 seq=0 grp_type=0 scheme=0 is_ntlm=0 has_fsae=0 concur_user=65536
domain=''
[I][p:296]
                         wad_informer_update_user_ext
                                                          :782
                                                                 ip=10.1.100.22:45852
name=localuser1 from=worker
[I][p:296]
                         wad_informer_find_user_ip_entries :621
                                                                 find=false(1) vf=0
ip=10.1.100.22:45852 pr=(nil)
mapping user_node:0x7fc1c84dd048, user_ip:0x7fc1c84ed048(0), user:0x7fc1c84f5048(0).
```

**3.** Verify the user cache from the WAD informer:

```
501E-secondary # diagnose test application wad 110
users:
[1]
        localuser1@10.1.100.22:0 upn_domain= from:worker worker:-126 vf:0 ref:1 stale=0
ntlm:0, has_fsae:0, guest:0
                user_node:(0x7fa3eb07d048) user:1[max=65536](0x7fa3eb095048) ip:1
(0x7fa3eb08d048) scheme:0 outofsync:0(0) id:7
...
```

If the client tries to access the web server again after failover occurs, the client certificate check and authentication prompt does not appear. ZTNA allows the traffic to pass.

The ZTNA logs for both FortiGates contain the same user information.

**Primary FortiGate log:**

```
1: date=2022-03-23 time=11:49:57 eventtime=1648061397548444970 tz="-0700" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.1.100.22 srcname="client"
srcport=45826 srcintf="port2" srcintfrole="lan" dstcountry="Reserved" srccountry="Reserved"
dstip=172.16.200.209 dstport=443 dstintf="port1" dstintfrole="lan" sessionid=4786 service="HTTPS"
proto=6 action="accept" policyid=1 policytype="proxy-policy" poluuid="ea7a8a04-a56e-51ec-9d7b-
90d24b3a28e9" policyname="ztna" duration=5 user="localuser1" gatewayid=1 vip="ztna"
accessproxy="ztna" clientdeviceid="EF73C831C3FE4FF195A5B2030B******"
clientdevicetags="FCTEMS8821000000_all_registered_clients/MAC_FCTEMS8821000000_all_registered_
clients/FCTEMS8821000000_ZT_FILE_CERTFILE" wanin=2024 rcvdbyte=2024 wanout=1325 lanin=1511
sentbyte=1511 lanout=1075 fctuid="EF73C831C3FE4FF195A5B2030B******" unauthuser="fosqa"
unauthusersource="forticlient" appcat="unscanned"
```

<!-- page 3832 -->
**Secondary FortiGate log:**

```
1: date=2022-03-23 time=11:55:01 eventtime=1648061701628425041 tz="-0700" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.1.100.22 srcname="client"
srcport=45830 srcintf="port2" srcintfrole="lan" dstcountry="Reserved" srccountry="Reserved"
dstip=172.16.200.209 dstport=443 dstintf="port1" dstintfrole="lan" sessionid=676 service="HTTPS"
proto=6 action="accept" policyid=1 policytype="proxy-policy" poluuid="ea7a8a04-a56e-51ec-9d7b-
90d24b3a28e9" policyname="ztna" duration=5 user="localuser1" gatewayid=1 vip="ztna"
accessproxy="ztna" clientdeviceid="EF73C831C3FE4FF195A5B2030B******"
clientdevicetags="FCTEMS8821000000_all_registered_clients/MAC_FCTEMS8821000000_all_registered_
clients/FCTEMS8821000000_ZT_FILE_CERTFILE" wanin=2024 rcvdbyte=2024 wanout=1325 lanin=1511
sentbyte=1511 lanout=1075 fctuid="EF73C831C3FE4FF195A5B2030B******" unauthuser="fosqa"
unauthusersource="forticlient" appcat="unscanned"
```

### FGCP HA between FortiGates of the same model with different AC and DC PSUs

To improve power redundancy, FGCP HA clusters can support forming HA between units of the same model but with different AC PSU and DC PSU power supplies. This enables redundancy in a situation where power is completely lost on the AC grid, but traffic can fail over to a cluster member running on an independent DC grid.

FGCP HA is not supported for HA between an AC powered and a DC powered FortiGate 6000F or 7000F chassis.

The cluster members must be the same model with the same firmware installed, and must have the same hardware configuration other than the PSU.

In the following examples, there is an FGCP cluster with AC and DC PSU members: a FortiGate 1800F-DC (primary) and FortiGate 1800F (secondary).

<!-- page 3833 -->

### Basic configuration

**To configure the FGCP cluster in the GUI:**

**1.** On the primary FortiGate (FG-1800F-DC), go to *System > HA*. **2.** Configure the following settings:

| **Mode** | *Active-Passive* |
|---|---|
| **Device priority** | *128* |
| **Group ID** | *0* |
| **Group name** | *Example_cluster* |
| **Password** | Enter a password. |
| **Session pickup** | Enable this setting. |
| **Monitor interfaces** | Click the *+* to add *port5* and *port6*. |
| **Heartbeat interfaces** | Click the *+* to add *ha1* and *ha2*. |

**3.** Click *OK*. **4.** On the secondary FortiGate (FG-1800F), go to *System > HA*. **5.** Configure the following settings:

| **Mode** | *Active-Passive* |
|---|---|
| **Device priority** | *127* |
| **Group ID** | *0* |
| **Group name** | *Example_cluster* |
| **Password** | Enter a password. |
| **Session pickup** | Enable this setting. |
| **Monitor interfaces** | Click the *+* to add *port5* and *port6*. |
| **Heartbeat interfaces** | Click the *+* to add *ha1* and *ha2*. |

**6.** Click *OK*. **7.** Verify that the cluster status is *Synchronized*.

<!-- page 3834 -->

**To configure the FGCP cluster in the CLI:**

**1.** Configure the primary FortiGate (FG-1800F-DC):

```
config system ha
    set group-name "Example_cluster"
    set mode a-p
    set password **********
    set hbdev "ha2" 0 "ha1" 0
    set session-pickup enable
    set override disable
    set monitor "port5" "port6"
end
```

**2.** Configure the secondary FortiGate (FG-1800F):

```
config system ha
    set group-name "Example_cluster"
    set mode a-p
    set password **********
    set hbdev "ha2" 0 "ha1" 0
    set session-pickup enable
    set override disable
    set priority 127
    set monitor "port5" "port6"
end
```

**3.** Verify the cluster status on the primary FortiGate:

```
# get system ha status
HA Health Status: OK
Model: FortiGate-1800F
Mode: HA A-P
Group Name: Example_cluster
Group ID: 0
Debug: 0
Cluster Uptime: 0 days 0:56:11
Cluster state change time: 2023-05-29 19:11:14
Primary selected using:
    <2023/05/29 19:11:14> vcluster-1: FG180FTK*******1 is selected as the primary because its
uptime is larger than peer member FG180FTK*******2.
    <2023/05/29 18:59:45> vcluster-1: FG180FTK*******2 is selected as the primary because its
uptime is larger than peer member FG180FTK*******1.
    <2023/05/29 18:59:45> vcluster-1: FG180FTK*******1 is selected as the primary because its
override priority is larger than peer member FG180FTK*******2.
ses_pickup: enable, ses_pickup_delay=disable
override: disable
Configuration Status:
    FG180FTK*******1(updated 4 seconds ago): in-sync
    FG180FTK*******1 chksum dump: 95 4e 92 c3 39 75 8e 0e db 83 8d b7 b2 b1 9f 04
    FG180FTK*******2(updated 5 seconds ago): in-sync
    FG180FTK*******2 chksum dump: 95 4e 92 c3 39 75 8e 0e db 83 8d b7 b2 b1 9f 04
System Usage stats:
    FG180FTK*******1(updated 4 seconds ago):
        sessions=4, npu-sessions=0, average-cpu-user/nice/system/idle=0%/0%/0%/99%, memory=22%
    FG180FTK*******2(updated 5 seconds ago):
        sessions=0, npu-sessions=0, average-cpu-user/nice/system/idle=0%/0%/0%/99%, memory=22%
HBDEV stats:
    FG180FTK*******1(updated 4 seconds ago):
        ha2: physical/10000full, up, rx-bytes/packets/dropped/errors=18367581/33512/0/0,
tx=9563450/16609/0/0
        ha1: physical/10000full, up, rx-bytes/packets/dropped/errors=11543018/22166/0/0,
tx=12359673/22151/0/0
    FG180FTK*******2(updated 5 seconds ago):
        ha2: physical/10000full, up, rx-bytes/packets/dropped/errors=19133123/35087/0/0,
tx=10685583/18475/0/0
        ha1: physical/10000full, up, rx-bytes/packets/dropped/errors=17011332/25876/0/0,
tx=11919050/24991/0/0
MONDEV stats:
    FG180FTK*******1(updated 4 seconds ago):
        port5: physical/1000full, up, rx-bytes/packets/dropped/errors=988220/13742/0/0,
tx=106998000/73260/0/0
        port6: physical/1000full, up, rx-bytes/packets/dropped/errors=107084264/73624/0/0,
tx=953158/13611/0/0
    FG180FTK*******2(updated 5 seconds ago):
        port5: physical/1000full, up, rx-bytes/packets/dropped/errors=38194/128/0/0,
tx=0/0/0/0
        port6: physical/1000full, up, rx-bytes/packets/dropped/errors=99019/448/0/0,
tx=0/0/0/0
Primary
            : FortiGate-1800F , FG180FTK*******1, HA cluster index = 1
Secondary
            : FortiGate-1800F , FG180FTK*******2, HA cluster index = 0
number of vcluster: 1
vcluster 1: work 169.254.0.2
Primary: FG180FTK*******1, HA operating index = 0
Secondary: FG180FTK*******2, HA operating index = 1
```

<!-- page 3835 -->
**4.** Verify the cluster status on the secondary FortiGate:

```
# get system ha status
HA Health Status: OK
Model: FortiGate-1800F
Mode: HA A-P
Group Name: Example_cluster
Group ID: 0
Debug: 0
Cluster Uptime: 0 days 0:56:53
Cluster state change time: 2023-05-29 19:11:14
Primary selected using:
    <2023/05/29 19:11:14> vcluster-1: FG180FTK*******1 is selected as the primary because its
uptime is larger than peer member FG180FTK*******2.
    <2023/05/29 18:59:45> vcluster-1: FG180FTK*******2 is selected as the primary because its
uptime is larger than peer member FG180FTK*******1.
    <2023/05/29 18:55:03> vcluster-1: FG180FTK*******2 is selected as the primary because it's
the only member in the cluster.
    <2023/05/29 18:54:57> vcluster-1: FG180FTK*******2 is selected as the primary because SET_
AS_SECONDARY flag is set on peer member FG180FTK*******1.
ses_pickup: enable, ses_pickup_delay=disable
override: disable
...
Secondary
            : FortiGate-1800F , FG180FTK*******2, HA cluster index = 0
Primary
            : FortiGate-1800F , FG180FTK*******1, HA cluster index = 1
number of vcluster: 1
vcluster 1: standby 169.254.0.2
Secondary: FG180FTK*******2, HA operating index = 1
Primary: FG180FTK*******1, HA operating index = 0
```

<!-- page 3836 -->
### Testing synchronization in the cluster

Based on the preceding example, the interface and firewall policy configurations are changed on the primary FortiGate. These configuration changes and sessions are synchronized to the secondary FortiGate. If the switch interface connected to the primary's port5 is down (port2), this triggers the monitor interface to be down, and the PC1 traffic will fail over to the secondary FortiGate.

**To test configuration synchronization in the FGCP cluster:**

**1.** Modify configurations on the primary FortiGate (FG-1800F-DC). **a.** Edit the interface settings:

```
config system interface
    edit "port5"
        set ip 10.1.100.1 255.255.255.0
        set allowaccess ping https ssh http telnet
        set alias "To_Client_PC"
        config ipv6
            set ip6-address 2000:10:1:100::1/64
            set ip6-allowaccess ping https ssh http
        end
    next
    edit "port6"
        set ip 172.16.200.1 255.255.255.0
        set allowaccess ping https ssh http fgfm
        set alias "To_Server"
        config ipv6
            set ip6-address 2000:172:16:200::1/64
            set ip6-allowaccess ping https ssh http
        end
    next
end
```

**b.** Edit the firewall policy settings:

```
config firewall policy
    edit 1
        set name "to_server_policy"
        set srcintf "port5"
        set dstintf "port6"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set logtraffic-start enable
    next
end
```

<!-- page 3837 -->
**2.** On the secondary FortiGate (FG-1800F), verify that the settings were synchronized. **a.** Verify the interface settings:

```
show system interface
    config system interface
        ...
        edit "port5"
            set vdom "root"
            set ip 10.1.100.1 255.255.255.0
            set allowaccess ping https ssh http telnet
            set type physical
            set alias "To_Client_PC"
            set snmp-index 9
            config ipv6
                set ip6-address 2000:10:1:100::1/64
                set ip6-allowaccess ping https ssh http
            end
        next
        edit "port6"
            set vdom "root"
            set ip 172.16.200.1 255.255.255.0
            set allowaccess ping https ssh http fgfm
            set type physical
            set alias "To_Server"
            set snmp-index 10
            config ipv6
                set ip6-address 2000:172:16:200::1/64
                set ip6-allowaccess ping https ssh http
            end
        next
    end
```

**b.** Verify the firewall policy settings:

```
show firewall policy
    config firewall policy
            edit 1
            set name "to_server_policy"
            set uuid 82a05e78-fe90-51ed-eb16-ee7bdea60de0
            set srcintf "port5"
            set dstintf "port6"
            set action accept
            set srcaddr "all"
            set dstaddr "all"
            set schedule "always"
            set service "ALL"
            set logtraffic-start enable
        next
    end
```

<!-- page 3838 -->
**c.** Verify the HA checksum:

```
# diagnose sys ha checksum show
is_manage_primary()=0, is_root_primary()=0
debugzone
global: 4e 15 af c3 c6 87 32 f5 69 5c b7 33 b1 8b 27 12
root: 4a 52 e4 f1 6a 2b eb 7d 84 7d f1 48 50 93 fe d9
all: 95 4e 92 c3 39 75 8e 0e db 83 8d b7 b2 b1 9f 04
checksum
global: 4e 15 af c3 c6 87 32 f5 69 5c b7 33 b1 8b 27 12
root: 4a 52 e4 f1 6a 2b eb 7d 84 7d f1 48 50 93 fe d9
all: 95 4e 92 c3 39 75 8e 0e db 83 8d b7 b2 b1 9f 04
```

**To test session synchronization in the FGCP cluster:**

**1.** On PC1, verify the IP address and gateway:

```
root@pc1:~# ifconfig eth1
eth1
          Link encap:Ethernet
                               HWaddr 00:0c:29:a0:60:d6
          inet addr:10.1.100.11
                                 Bcast:10.1.100.255
                                                    Mask:255.255.255.0
          ...
root@pc1:~# route -n
Kernel IP routing table
Destination
                Gateway
                                Genmask
                                                Flags Metric Ref
                                                                   Use Iface
0.0.0.0
                10.1.100.1
                                0.0.0.0
                                                UG
                                                     0
                                                            0
                                                                     0 eth1
10.1.100.0
                0.0.0.0
                                255.255.255.0
                                                U
                                                     0
                                                            0
                                                                     0 eth1
10.6.30.0
                0.0.0.0
                                255.255.255.0
                                                U
                                                     0
                                                            0
                                                                     0 eth0
169.254.0.0
                0.0.0.0
                                255.255.0.0
                                                U
                                                     1000
                                                            0
                                                                     0 eth0
```

**2.** Using Wget, initiate a large file download with HTTP that will maintain a long session:

```
root@pc1:~# wget http://172.16.200.55/big100MB.html
                                                     --keep-session-cookies --limit-rate=128k
--progress=dot -S -r --delete-after
--2023-05-29 14:55:33--
                         http://172.16.200.55/big100MB.html
Connecting to 172.16.200.55:80... connected.
HTTP request sent, awaiting response...
  HTTP/1.1 200 OK
  Date: Mon, 29 May 2023 21:55:41 GMT
  Server: Apache/2.4.18 (Ubuntu)
  Last-Modified: Thu, 01 Dec 2016 00:17:35 GMT
  ETag: "6126784-5428dbf967ad3"
  Accept-Ranges: bytes
  Content-Length: 101869444
  Vary: Accept-Encoding
  Keep-Alive: timeout=5, max=100
  Connection: Keep-Alive
  Content-Type: text/html
Length: 101869444 (97M) [text/html]
Saving to: '172.16.200.55/big100MB.html'
     0K .......... .......... .......... .......... ..........
                                                               0%
                                                                   199K 8m18s
    50K .......... .......... .......... .......... ..........
                                                               0%
                                                                   100K 12m26s
   100K .......... .......... .......... .......... ..........
                                                               0%
                                                                   200K 11m3s
   150K .......... .......... .......... .......... ..........
                                                               0%
                                                                   100K 12m25s
   200K .......... .......... .......... .......... ..........
                                                               0%
                                                                   100K 13m14s
   250K .......... .......... .......... .......... ..........
                                                               0%
                                                                   200K 12m24s
```

<!-- page 3839 -->
**3.** On the primary FortiGate (FG-1800F-DC), check the session information:

```
# diagnose sys session filter
                               dport
                                      80
# diagnose sys session list
session info: proto=6 proto_state=01 duration=5 expire=3594 timeout=3600 flags=00000000
socktype=0 sockport=0 av_idx=0 use=4
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255
state=may_dirty npu synced log-start
statistic(bytes/packets/allow_err): org=112/2/1 reply=60/1/1 tuples=2
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0
orgin->sink: org pre->post, reply pre->post dev=13->14/14->13 gwy=0.0.0.0/0.0.0.0
hook=pre dir=org act=noop 10.1.100.11:54752->172.16.200.55:80(0.0.0.0:0)
hook=post dir=reply act=noop 172.16.200.55:80->10.1.100.11:54752(0.0.0.0:0)
pos/(before,after) 0/(0,0), 0/(0,0)
misc=0 policy_id=1 pol_uuid_idx=15767 auth_info=0 chk_client_info=0 vd=0
serial=00000d80 tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
npu_state=0x4000c00 ofld-O ofld-R
npu info: flag=0x81/0x81, offload=9/9, ips_offload=0/0, epid=133/132, ipid=132/133,
vlan=0x0000/0x0000
vlifid=132/133, vtag_in=0x0000/0x0000 in_npu=1/1, out_npu=1/1, fwd_en=0/0, qid=12/12
total session: 1
```

**4.** On the secondary FortiGate (FG-1800F), check that the session is synchronized:

```
# diagnose sys session filter dport 80
# diagnose sys session list
session info: proto=6 proto_state=01 duration=47 expire=3552 timeout=3600 flags=00000000
socktype=0 sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255
state=dirty may_dirty npu syn_ses
statistic(bytes/packets/allow_err): org=0/0/0 reply=0/0/0 tuples=2
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0
orgin->sink: org pre->post, reply pre->post dev=13->14/14->13 gwy=0.0.0.0/0.0.0.0
hook=pre dir=org act=noop 10.1.100.11:54752->172.16.200.55:80(0.0.0.0:0)
hook=post dir=reply act=noop 172.16.200.55:80->10.1.100.11:54752(0.0.0.0:0)
pos/(before,after) 0/(0,0), 0/(0,0)
misc=0 policy_id=1 pol_uuid_idx=0 auth_info=0 chk_client_info=0 vd=0
serial=00000d80 tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
npu_state=0x4000000
npu info: flag=0x00/0x00, offload=0/0, ips_offload=0/0, epid=0/0, ipid=0/0, vlan=0x0000/0x0000
vlifid=0/0, vtag_in=0x0000/0x0000 in_npu=0/0, out_npu=0/0, fwd_en=0/0, qid=0/0
no_ofld_reason:
total session: 1
```

<!-- page 3840 -->
**To test failover in the FGCP cluster:**

**1.** On the switch connected to port5 of the primary FortiGate, change port2's status to be down:

```
config switch physical-port
    edit port2
        set status down
    next
end
```

**2.** Check the HA status on the primary FortiGate (FG-1800F-DC), which now becomes the secondary device:

```
# get system ha status
HA Health Status:
    WARNING: FG180FTK*******1 has mondev down;
Model: FortiGate-1800F
Mode: HA A-P
Group Name: Example_cluster
Group ID: 0
Debug: 0
Cluster Uptime: 0 days 1:16:13
Cluster state change time: 2023-05-29 20:08:56
Primary selected using:
    <2023/05/29 20:08:56> vcluster-1: FG180FTK*******2 is selected as the primary because the
value 0 of link-failure + pingsvr-failure is less than peer member FG180FTK*******1.
    <2023/05/29 19:11:14> vcluster-1: FG180FTK*******1 is selected as the primary because its
uptime is larger than peer member FG180FTK*******2.
    <2023/05/29 18:59:45> vcluster-1: FG180FTK*******2 is selected as the primary because its
uptime is larger than peer member FG180FTK*******1.
    <2023/05/29 18:59:45> vcluster-1: FG180FTK*******1 is selected as the primary because its
override priority is larger than peer member FG180FTK*******2.
ses_pickup: enable, ses_pickup_delay=disable
override: disable
...
Secondary
            : FortiGate-1800F , FG180FTK*******1, HA cluster index = 1
Primary
            : FortiGate-1800F , FG180FTK*******2, HA cluster index = 0
number of vcluster: 1
vcluster 1: standby 169.254.0.1
Secondary: FG180FTK*******1, HA operating index = 1
Primary: FG180FTK*******2, HA operating index = 0
```

<!-- page 3841 -->
**3.** Check the HA status on the new primary FortiGate (FG-1800F):

```
# get system ha status
HA Health Status:
    WARNING: FG180FTK*******1 has mondev down;
Model: FortiGate-1800F
Mode: HA A-P
Group Name: Example_cluster
Group ID: 0
Debug: 0
Cluster Uptime: 0 days 1:19:9
Cluster state change time: 2023-05-29 20:08:56
Primary selected using:
    <2023/05/29 20:08:56> vcluster-1: FG180FTK*******2 is selected as the primary because the
value 0 of link-failure + pingsvr-failure is less than peer member FG180FTK*******1.
    <2023/05/29 19:11:14> vcluster-1: FG180FTK*******1 is selected as the primary because its
uptime is larger than peer member FG180FTK*******2.
    <2023/05/29 18:59:45> vcluster-1: FG180FTK*******2 is selected as the primary because its
uptime is larger than peer member FG180FTK*******1.
    <2023/05/29 18:55:03> vcluster-1: FG180FTK*******2 is selected as the primary because it's
the only member in the cluster.
ses_pickup: enable, ses_pickup_delay=disable
override: disable
...
Primary
            : FortiGate-1800F , FG180FTK*******2, HA cluster index = 0
Secondary
            : FortiGate-1800F , FG180FTK*******1, HA cluster index = 1
number of vcluster: 1
vcluster 1: work 169.254.0.1
Primary: FG180FTK*******2, HA operating index = 0
Secondary: FG180FTK*******1, HA operating index = 1
```

**4.** On PC1, verify that the HTTP traffic remains uninterrupted:

```
...
74700K .......... .......... .......... .......... .......... 75%
                                                                  100K 3m13s
74750K .......... .......... .......... .......... .......... 75%
                                                                  200K 3m13s
74800K .......... .......... .......... .......... .......... 75%
                                                                  100K 3m12s
74850K .......... .......... .......... .......... .......... 75%
                                                                  200K 3m12s
74900K .......... .......... .......... .......... .......... 75%
                                                                  100K 3m12s
74950K .......... .......... .......... .......... .......... 75%
                                                                  100K 3m11s
75000K .......... .......... .......... .......... .......... 75%
                                                                  200K 3m11s
75050K .......... .......... .......... .......... .......... 75%
                                                                  100K 3m10s
75100K .......... .......... .......... .......... .......... 75%
                                                                  200K 3m10s
75150K .......... .......... .......... .......... .......... 75%
                                                                  100K 3m10s
```

<!-- page 3842 -->
### FGCP multi-version cluster upgrade

The FGCP multi-version cluster (MVC) upgrade mode allows manual control over the cluster member that is being upgraded. HA members can temporarily run in an MVC while administrators perform tests to confirm traffic can pass through the upgraded member smoothly.

The syntax of the existing upgrade mode has been updated starting in 7.4.1:

```
config system ha
    set upgrade-mode {simultaneous | uninterruptible | local-only | secondary-only}
end
```

| `upgrade-mode {simultaneous \|` `uninterruptible \|` `local-only \|` `secondary-only}` | Set the mode to upgrade a cluster. • `simultaneous`: all HA members upgrade at the same time (`set` `uninterruptible-upgrade disable` in 7.4.0 and earlier). • `uninterruptible`: secondary HA members are upgraded first, followed by the primary member (`set uninterruptible-upgrade enable` in 7.4.0 and earlier). • `local-only`: only upgrade the local member in which the firmware is uploaded. • `secondary-only`: only upgrade the secondary members. |
|---|---|

The `local-only` and `secondary-only` upgrade options are advanced configurations that should only be used to temporarily put the HA cluster in MVC operation mode. While in this operation, states and sessions (such as the session table and routing table) are synchronized, but configuration changes are not synchronized between cluster members in different builds. If more than two members are in the cluster, the configurations between members in the same builds will be synchronized. The configurations for the entire cluster will be synchronized once the upgrade process has completed.

### How it works

In `local-only` and `secondary-only` modes, the specific cluster member is upgraded and sessions are synchronized to it. The following tables show which members are upgraded based on the mode and where the upgrade is initiated.

> **local-only**

| **Upgrade method** | **Outcome** | **Recommendation** |
|---|---|---|
| Initiate the upload or upgrade on the primary. | The primary member is upgraded. | Not recommended. |
| Initiate the upload or upgrade on the secondary member. | The secondary member where the image is uploaded is upgraded. | Recommended when selecting a specific HA member to upgrade. |

<!-- page 3843 -->

> **secondary-only**

| **Upgrade method** | **Outcome** | **Recommendation** |
|---|---|---|
| Initiate the upload or upgrade on the primary. | All non-primary members are upgraded. | Recommended for scenarios where there is more than one secondary HA member. |
| Initiate the upload or upgrade on the secondary member. | The secondary member where the image is uploaded is upgraded. | Same result as initiating an upgrade on a secondary member in `local-only` mode. |

This can apply to any HA clusters with two or more members. Administrators can initiate an upgrade on a secondary member by using its CLI console or accessing the device's GUI from its HA management interface.

Initially, when you prepare an HA cluster in A-P mode for upgrade, traffic passes through the primary unit (Node-A) as the secondary unit (Node-B) sits on standby.

After the upgrade is completed on a secondary unit, states and sessions are synchronized. The members are now operating in MVC mode; however, traffic continues to pass through Node-A.

Administrators can manually trigger failover to make Node-B the new primary when ready. This can be done by resetting the HA uptime or changing device priorities, whichever method is desired. Traffic now passes through Node-B.

<!-- page 3844 -->

The upgraded system (Node-B) can be tested to verify that traffic can pass smoothly. If verification fails, administrators can trigger a failover to fail back to Node-A to avoid any downtime.

If verification is successful, administrators can manually trigger an upgrade on Node-A to bring the HA member up to the same version as Node-B to complete the HA upgrade procedure. This can be performed by accessing Node-A’s GUI from its HA management interface or using its CLI console.

### Example 1: upgrade a single secondary member using the local-only upgrade option

In this example, three HA members are running in an FGCP A-P HA cluster.

The member FGVM02TM22027808 is acting as the primary and forwarding traffic. The member FGVM02TM22027810 is chosen for upgrade.

The cluster is originally running build 2456. The secondary unit is upgraded to build 2461. Fictitious build numbers are used in this example to demonstrate functionality of the feature.

**To configure the HA cluster:**

```
config system ha
    set group-id 260
    set group-name "hagroup"
    set mode a-p
    set password **********
    set hbdev "port3" 0
    set session-pickup enable
    set upgrade-mode local-only
end
```

**To perform the upgrade:**

**1.** On the secondary member (FGVM02TM22027810), log in to the CLI console. **2.** Execute a TFTP upgrade:

```
FGVM02TM22027810 # execute restore image tftp /home/Images/FortiOS/v7.00/images/build2461/FGT_
VM64-v7-build2461-FORTINET.out 172.16.100.71
This operation will replace the current firmware version!
Do you want to continue? (y/n)y
Please wait...
Connect to ftp server 172.16.100.71 ...
Get image from ftp server OK.
Verifying the signature of the firmware image.
Please wait for system to restart.
```

<!-- page 3845 -->
**3.** After the upgrade is complete, verify the version running on the secondary member:

```
FGVM02TM22027810 # get system status
Version: FortiGate-VM64 v7.4.1,build2461,230828 (interim)
…
```

**4.** On the primary unit, verify that HA is still formed between the three members:

```
FGVM02TM22027808 # diagnose sys ha dump-by group
<hatalk> vcluster_1: ha_prio=0(primary), state/chg_time/now=2(work)/1692750721/1693262149
            HA information.
group-id=260, group-name='hagroup'
has_no_aes128_gcm_sha256_member=0
gmember_nr=3
'FGVM02TM22027808': ha_ip_idx=2, hb_packet_version=10, last_hb_jiffies=0, linkfails=0,
weight/o=0/0, support_aes128_gcm_sha256=1
'FGVM02TM22027809': ha_ip_idx=1, hb_packet_version=12, last_hb_jiffies=51142842, linkfails=3,
weight/o=0/0, support_aes128_gcm_sha256=1
        hbdev_nr=1: port3(mac=000c..de, last_hb_jiffies=51142842, hb_lost=0),
'FGVM02TM22027810': ha_ip_idx=0, hb_packet_version=4, last_hb_jiffies=51142858, linkfails=3,
weight/o=0/0, support_aes128_gcm_sha256=1
        hbdev_nr=1: port3(mac=000c..1a, last_hb_jiffies=51142858, hb_lost=0),
vcluster_nr=1
vcluster-1: start_time=1692750718(2023-08-22 17:31:58), state/o/chg_time=2(work)/2
(work)/1692750721(2023-08-22 17:32:01)
        pingsvr_flip_timeout/expire=3600s/0s
        mondev: port1(prio=50,is_aggr=0,status=1) port7(prio=50,is_aggr=0,status=1) port8
(prio=50,is_aggr=0,status=1)
        'FGVM02TM22027808': ha_prio/o=0/0, link_failure=0, pingsvr_failure=0, flag=0x00000001,
mem_failover=0, uptime/reset_cnt=510868/0
        'FGVM02TM22027809': ha_prio/o=1/1, link_failure=0, pingsvr_failure=0, flag=0x00000000,
mem_failover=0, uptime/reset_cnt=510857/0
        'FGVM02TM22027810': ha_prio/o=2/2, link_failure=0, pingsvr_failure=0, flag=0x00000000,
mem_failover=0, uptime/reset_cnt=0/0
```

**5.** Fail over the HA cluster so that the secondary member, FGVM02TM22027810, becomes the primary. Since override is not enabled and the HA primary is determined by uptime, you can reset the HA uptime on the units that were not upgraded:

```
# diagnose sys ha reset-uptime
```

**6.** Once verification on the upgraded member is successful, repeat step 2 to perform upgrades on the remaining units.

<!-- page 3846 -->

### Example 2: upgrade multiple secondary members using the secondary-only upgrade option

Using the same topology as example 1, the three HA cluster members are originally running build 2456. Both secondary units are upgraded using the `secondary-only` upgrade option. Fictitious build numbers are used in this example to demonstrate functionality of the feature.

**To configure the HA cluster:**

```
config system ha
    set group-id 260
    set group-name "hagroup"
    set mode a-p
    set password **********
    set hbdev "port3" 0
    set session-pickup enable
    set upgrade-mode secondary-only
end
```

**To perform the upgrade:**

**1.** On the primary unit (FGVM02TM22027808), log in to the CLI console. **2.** Execute a TFTP upgrade:

```
FGVM02TM22027808 # execute restore image tftp /home/Images/FortiOS/v7.00/images/build2461/FGT_
VM64-v7-build2461-FORTINET.out 172.16.100.71
```

**3.** After the upgrade is complete, verify the version running on the secondary members. **a.** Member 1:

```
FGVM02TM22027809 # get system status
Version: FortiGate-VM64 v7.4.1,build2461,230828 (interim)
…
```

**b.** Member 2:

```
FGVM02TM22027810 # get system status
Version: FortiGate-VM64 v7.4.1,build2461,230828 (interim)
…
```

**4.** On the primary unit, verify that HA is still formed between the three members:

```
FGVM02TM22027808 # diagnose sys ha dump-by group
            HA information.
group-id=260, group-name='hagroup'
has_no_aes128_gcm_sha256_member=0
gmember_nr=3
'FGVM02TM22027808': ha_ip_idx=2, hb_packet_version=19, last_hb_jiffies=0, linkfails=0,
weight/o=0/0, support_aes128_gcm_sha256=1
'FGVM02TM22027809': ha_ip_idx=1, hb_packet_version=4, last_hb_jiffies=51358055, linkfails=3,
weight/o=0/0, support_aes128_gcm_sha256=1
        hbdev_nr=1: port3(mac=000c..de, last_hb_jiffies=51358055, hb_lost=0),
'FGVM02TM22027810': ha_ip_idx=0, hb_packet_version=5, last_hb_jiffies=51358057, linkfails=3,
weight/o=0/0, support_aes128_gcm_sha256=1
        hbdev_nr=1: port3(mac=000c..1a, last_hb_jiffies=51358057, hb_lost=0),
vcluster_nr=1
vcluster-1: start_time=1692750718(2023-08-22 17:31:58), state/o/chg_time=2(work)/2
(work)/1692750721(2023-08-22 17:32:01)
        pingsvr_flip_timeout/expire=3600s/0s
        mondev: port1(prio=50,is_aggr=0,status=1) port7(prio=50,is_aggr=0,status=1) port8
(prio=50,is_aggr=0,status=1)
        'FGVM02TM22027808': ha_prio/o=0/0, link_failure=0, pingsvr_failure=0, flag=0x00000001,
mem_failover=0, uptime/reset_cnt=512775/0
        'FGVM02TM22027809': ha_prio/o=2/2, link_failure=0, pingsvr_failure=0, flag=0x00000000,
mem_failover=0, uptime/reset_cnt=0/0
        'FGVM02TM22027810': ha_prio/o=1/1, link_failure=0, pingsvr_failure=0, flag=0x00000000,
mem_failover=0, uptime/reset_cnt=1/0
```

<!-- page 3847 -->
### Manual failover of FortiGates deployed in an A-P architecture with VWP and using wildcard VLAN

When the `bounce-intf-upon-failover` command is enabled, all monitored interfaces, includes aggregate interface members, are explicitly brought down during failover on the secondary device. This enhancement addresses a previous limitation where only the native VLAN received Gratuitous ARPs, leaving non-native VLANs unaware of the failover event.

```
config system ha
    set bounce-intf-upon-failover {enable | disable}
end
```

### Example

**1.** Configure HA with `bounce-intf-upon-failover` enabled:

```
config system ha
    set group-id 222
    set group-name "FG_HA"
    set mode a-p
    set password **********
    set hbdev "ha1" 50 "ha2" 100
    set encryption enable
    set authentication enable
    set session-pickup enable
    set override disable
    set monitor "wan1" "port1"
    set ipsec-phase2-proposal aes256gcm
    set bounce-intf-upon-failover enable
end
```

<!-- page 3848 -->
**2.** Configure vlan20 on port1:

```
config system interface
    edit "vlan20"
        set vdom "root"
        set device-identification enable
        set snmp-index 36
        set interface "port1"
        set vlanid 20
    next
end
```

**3.** Configure VWP with members vlan20 and wan1:

```
config system virtual-wire-pair
    edit "sss"
        set member "vlan20" "wan1"
    next
end
```

**4.** Initiate a ping from PC1 to PC5 which go through the Virtual-Wire-Pair **5.** Check the FDB table on the primary device:

```
diagnose netlink brctl name host sss_v.b
show bridge control interface sss_v.b host.
fdb: hash size=8192, used=10, num=10, depth=1, gc_time=4, ageing_time=300, version_
count=160109
Bridge sss_v.b host table
port no device
                devname mac addr
                                                ttl
                                                       attributes
  2
        7
                wan1
                        e0:23:ff:34:e0:90
                                                1
                                                        Hit(1)
  2
        7
                wan1
                        00:09:0f:09:de:02
                                                0
                                                       Local Static
  1
        41
                vlan20
                        00:0c:29:10:48:dc
                                                93
                                                        Hit(93)
  2
        7
                wan1
                        e0:23:ff:fc:f4:02
                                                2
                                                        Hit(2)
  2
        7
                wan1
                        02:42:ac:10:c8:2c
                                                275
  2
        7
                wan1
                        02:42:ac:10:c8:37
                                                0
                                                        Hit(0)
  1
        41
                vlan20
                        00:00:5e:00:01:01
                                                0
                                                        Hit(0)
  2
        7
                wan1
                        00:0c:29:10:48:e6
                                                93
                                                        Hit(93)
  1
        41
                vlan20
                        02:42:0a:01:64:16
                                                0
                                                        Hit(0)
  1
        41
                vlan20
                        00:09:0f:09:de:06
                                                0
                                                       Local Static
```

**6.** Check the FDB table on the secondary device:

<!-- page 3849 -->

```
diagnose netlink brctl name host sss_v.b
show bridge control interface sss_v.b host.
fdb: hash size=8192, used=10, num=10, depth=1, gc_time=4, ageing_time=300, version_count=0
Bridge sss_v.b host table
port no device
                devname mac addr
                                                ttl
                                                       attributes
  1
        41
                vlan20
                        00:03:e3:89:49:f2
                                                150
  1
        41
                vlan20
                        00:0c:29:10:48:dc
                                                145
  2
        7
                wan1
                        04:d5:90:04:f8:9c
                                                0
                                                       Local Static
  2
        7
                wan1
                        02:42:ac:10:c8:2c
                                                193
  1
        41
                vlan20
                        02:42:0a:01:64:0b
                                                49
  2
        7
                wan1
                        02:42:ac:10:c8:37
                                                189
  1
        41
                vlan20
                        00:00:5e:00:01:01
                                                0
  2
        7
                wan1
                        00:0c:29:10:48:e6
                                                49
  1
        41
                vlan20
                        02:42:0a:01:64:16
                                                189
  1
        41
                vlan20
                        04:d5:90:04:f8:a0
                                                0
                                                       Local Static
```

**7.** Check the MAC address table on the incoming switch:

```
  # diagnose switch
                    mac-address list
  MAC: 04:d5:90:04:f8:a0
                         VLAN: 20 Port: port1(port-id 1)
   Flags: 0x00000041 [ hit dynamic ]
  MAC: e8:1c:ba:f2:a4:d6
                         VLAN: 20 Port: port2(port-id 2)
   Flags: 0x00000041 [ hit dynamic ]
  MAC: 00:00:5e:00:01:01
                         VLAN: 20 Port: port3(port-id 3)
   Flags: 0x00000041 [ hit dynamic ]
  MAC: e0:23:ff:fc:f4:02
                         VLAN: 20 Port: port2(port-id 2)
   Flags: 0x00000041 [ hit dynamic ]
  MAC: 02:42:0a:01:64:16
                         VLAN: 20 Port: port21(port-id 21)
   Flags: 0x00000041 [ hit dynamic ]
  MAC: 02:42:ac:10:c8:37
                         VLAN: 20 Port: port2(port-id 2)
   Flags: 0x00000041 [ hit dynamic ]
  MAC: e0:23:ff:95:70:96
                         VLAN: 1 Port: internal(port-id 29)
   Flags: 0x00000060 [ static ]
  MAC: 00:09:0f:09:6f:09
                         VLAN: 20 Port: port2(port-id 2)
   Flags: 0x00000041 [ hit dynamic ]
  MAC: 00:0c:29:10:48:e6
                         VLAN: 20 Port: port2(port-id 2)
   Flags: 0x00000041 [ hit dynamic ]
  MAC: 00:0c:29:10:48:dc
                         VLAN: 20 Port: port21(port-id 21)
   Flags: 0x00000041 [ hit dynamic ]
  MAC: 00:03:e3:89:49:f2
                         VLAN: 20 Port: port19(port-id 19)
   Flags: 0x00000041 [ hit dynamic ]
Total Displayed: 11
```

<!-- page 3850 -->
**8.** Initiate HA failover:

```
execute ha failover set x
```

**9.** Confirm that the ping traffic is still going. **10.** Recheck the FDB tables and note that the primary and secondary have switched. **11.** Check the MAC address table on the incoming switch:

```
# diagnose switch mac-address list
MAC: 04:d5:90:04:f8:a0
                        VLAN: 20 Port: port1(port-id 1)
  Flags: 0x00000041 [ hit dynamic ]
MAC: e8:1c:ba:f2:a4:d6
                        VLAN: 20 Port: port2(port-id 2)
  Flags: 0x00000041 [ hit dynamic ]
MAC: 00:00:5e:00:01:01
                        VLAN: 20 Port: port3(port-id 3)
  Flags: 0x00000041 [ hit dynamic ]
MAC: e0:23:ff:fc:f4:02
                        VLAN: 20 Port: port1(port-id 1)
  Flags: 0x00000041 [ hit dynamic ]
MAC: 02:42:0a:01:64:16
                        VLAN: 20 Port: port21(port-id 21)
  Flags: 0x00000041 [ hit dynamic ]
MAC: 02:42:ac:10:c8:37
                        VLAN: 20 Port: port1(port-id 1)
  Flags: 0x00000041 [ hit dynamic ]
MAC: e0:23:ff:95:70:96
                        VLAN: 1 Port: internal(port-id 29)
  Flags: 0x00000060 [ static ]
MAC: e0:23:ff:34:e0:90
                        VLAN: 20 Port: port1(port-id 1)
  Flags: 0x00000041 [ hit dynamic ]
MAC: e0:23:ff:34:e0:8f
                        VLAN: 20 Port: port1(port-id 1)
  Flags: 0x00000041 [ hit dynamic ]
MAC: 00:0c:29:18:2d:90
                        VLAN: 20 Port: port1(port-id 1)
  Flags: 0x00000041 [ hit dynamic ]
MAC: 00:0c:29:10:48:e6
                        VLAN: 20 Port: port1(port-id 1)
  Flags: 0x00000041 [ hit dynamic ]
MAC: 00:0c:29:10:48:dc
                        VLAN: 20 Port: port21(port-id 21)
  Flags: 0x00000041 [ hit dynamic ]
MAC: 00:09:0f:09:de:03
                        VLAN: 20 Port: port1(port-id 1)
  Flags: 0x00000041 [ hit dynamic ]
MAC: 00:09:0f:09:de:02
                        VLAN: 20 Port: port1(port-id 1)
  Flags: 0x00000041 [ hit dynamic ]
MAC: 00:03:e3:89:49:f2
                        VLAN: 20 Port: port19(port-id 19)
  Flags: 0x00000041 [ hit dynamic ]
Total Displayed: 15
```

<!-- page 3851 -->
**12.** Check the FortiSwitch logs:

```
# execute log display
420 logs found.
10 logs returned.
1: 2025-07-10 17:35:14 log_id=0105008255 type=event subtype=spanning_tree pri=notice vd=root
user="stp_daemon" action=state-change unit="primary" switch.physical-port="port2"
instanceid="0" event="state migration" oldstate="discarding" newstate="forwarding"
msg="primary port port2 instance 0 changed state from discarding to forwarding"
2: 2025-07-10 17:35:12 log_id=0105008255 type=event subtype=spanning_tree pri=notice vd=root
user="stp_daemon" action=role-change unit="primary" switch.physical-port="port2"
instanceid="0" event="role migration" oldrole="disabled" newrole="designated" msg="primary
port port2 instance 0 changed role from disabled to designated"
3: 2025-07-10 17:35:12 log_id=0100001400 type=event subtype=link pri=information vd=root
unit="primary" switch.physical-port="port2" status="up" msg="primary switch port port2 has
come up"
4: 2025-07-10 17:35:09 log_id=0105008255 type=event subtype=spanning_tree pri=notice vd=root
user="stp_daemon" action=state-change unit="primary" switch.physical-port="port2"
instanceid="0" event="state migration" oldstate="forwarding" newstate="discarding"
msg="primary port port2 instance 0 changed state from forwarding to discarding"
5: 2025-07-10 17:35:09 log_id=0105008255 type=event subtype=spanning_tree pri=notice vd=root
user="stp_daemon" action=role-change unit="primary" switch.physical-port="port2"
instanceid="0" event="role migration" oldrole="designated" newrole="disabled" msg="primary
port port2 instance 0 changed role from designated to disabled"
6: 2025-07-10 17:35:09 log_id=0100001401 type=event subtype=link pri=information vd=root
unit="primary" switch.physical-port="port2" status="down" msg="primary switch port port2 has
gone down"
7: 2025-07-10 17:20:10 log_id=0103032001 type=event subtype=system pri=information vd=root
user="admin" ui=console action=login status=success reason=none profile="super_admin"
msg="Administrator admin logged in successfully from console"
8: 2025-07-10 17:19:30 log_id=0103032002 type=event subtype=system pri=alert vd=root
user="8TZWR/tWanTlR11x9Diizg==" ui=console action=login status=failed reason="name_invalid"
msg="Administrator 8TZWR/tWanTlR11x9Diizg== login failed from console because of invalid user
name"
9: 2025-07-10 11:10:33 log_id=0105008255 type=event subtype=spanning_tree pri=notice vd=root
user="stp_daemon" action=state-change unit="primary" switch.physical-port="port9"
instanceid="0" event="state migration" oldstate="discarding" newstate="forwarding"
msg="primary port port9 instance 0 changed state from discarding to forwarding"
10: 2025-07-10 11:10:32 log_id=0105008255 type=event subtype=spanning_tree pri=notice vd=root
user="stp_daemon" action=state-change unit="primary" switch.physical-port="port3"
instanceid="0" event="state migration" oldstate="discarding" newstate="forwarding"
msg="primary port port3 instance 0 changed state from discarding to forwarding"
```

<!-- page 3852 -->
### Troubleshoot an HA formation

The following are requirements for setting up an HA cluster or FGSP peers.

Cluster members must have:

- The same model.

- The same hardware configuration.

- The same connections.

- The same generation.

The requirement to have the same generation is done as a best practice as it avoids issues that can occur later on. If you are unsure if the FortiGates are from the same generation, please contact customer service.

### Troubleshooting common HA formation errors

**One member keeps shutting down during HA setup (hard drive failure):**

If one member has a hard drive failure but the other does not, the one with the hard drive failure will be shut down during HA setup. In this case, RMA the member to resolve the issue.

**Split brain scenario:**

A split brain scenario occurs when two or more members of a cluster cannot communicate with each other on the heartbeat interface, causing each member to think it is the primary. As a result, each member assumes the primary HA role and applies the same IP and virtual MAC addresses on its interfaces. This causes IP and MAC conflicts on the network, and causes flapping on L2 devices when they learn the same MAC address on ports connected to different FortiGates.

A split brain scenario is usually caused by a complete lost of the heartbeat link or links. This can be a physical connectivity issue, or less commonly, something blocking the heartbeat packets between the HA members. Another cause is congestion and latency in the heartbeat links that exceeds the heartbeat lost intervals and thresholds.

The following are common symptoms of a split brain scenario:

- The connections to the FortiGates in the cluster work intermittently when trying to connect with administrative access.

- Sessions cannot be established through the FortiGate, and the traffic drops.

<!-- page 3853 -->

- When logging in to the FortiGates using the console, `get system ha status` shows each FortiGate as the primary.

To resolve a split brain scenario:

- Be physically on-site with the FortiGates (recommended). If this is not possible, connect to the FortiGates using console access.

- Identify the heartbeat ports, and verify that they are physically connected and up.

- Verify that heartbeat packets are being sent and received on the heartbeat ports.

- Verify that the HA configurations match between the HA members. The HA `mode`, `group-name`, `group-id`, and `password` settings should be the same. Different `group-id` values will result in different virtual MAC addresses, which might not cause a MAC conflict. However, an IP conflict can still occur.

- If everything seems to be in working order, run `get system ha status` to verify that HA has formed successfully.

To avoid a split brain scenario:

- In a two-member HA configuration, use back-to-back links for heartbeat interface instead of connecting through a switch.

- Use redundant HA heartbeat interfaces.

- In a configuration where members are in different locations, ensure the heartbeat lost intervals and thresholds are longer than the possible latency in the links.

### Monitoring VLAN interfaces

FortiGate HA clusters that use VLAN interfaces can take advantage of VLAN heartbeat monitoring to ensure VLAN connectivity is functioning correctly across all units. When this feature is enabled, the primary unit actively verifies communication with each subordinate unit over every configured VLAN interface. This mechanism also confirms that the upstream switch is correctly configured for those VLANs.

If the primary unit cannot reach a subordinate unit on a specific VLAN, the system records a link-monitor event (log ID 20099) indicating that the corresponding VLAN interface has gone down.

Use the following CLI command to enable monitoring VLAN interfaces:

```
config system ha-monitor
    set monitor-vlan {enable | disable}
    set vlan-hb-interval <interval_seconds>
    set vlan-hb-lost-threshold <vlan-lost-heartbeat-threshold>
end
```

| **Command** | **Description** |
|---|---|
| `monitor-vlan {enable \|` `disable}` | Enable/disable monitor VLAN interfaces (default = disable). |
| `vlan-hb-interval` `<interval_seconds>` | The VLAN heartbeat interval defines how often heartbeat packets are sent (1 - 30 seconds, default = 5 seconds). |
| `vlan-hb-lost-threshold` `<vlan-lost-heartbeat-` `threshold>` | The threshold is the number of consecutive VLAN heartbeat packets that must be missed before the VLAN is considered down (1 - 60 packets, default = 3). For example, if 3 heartbeat packets are not received, the VLAN is marked as down. |

<!-- page 3854 -->

With a `vlan-hb-interval` of 5 seconds and a `vlan-hb-lost-threshold` of 3, the system detects a VLAN failure after 5 × 3 = 15 seconds.

**To check VLAN heartbeat monitor status:**

Run the following command to view the HA VLAN heartbeat monitor status:

```
# diagnose sys ha vlan-hb-monitor
```

Example output:

```
2026-03-12 11:03:44 peer #1: serial_no: FGTSERIALNUMBER123, last_hb: 0 sec ago, active
2026-03-12 11:03:44 vlan_intf #2: dmz1
                                            <-- #<VLAN>: interface
2026-03-12 11:03:44 peer #1: serial_no: FGTSERIALNUMBER123, last_hb: 0 sec ago, active
2026-03-12 11:03:44 vlan_intf #3: internal
                                            <-- #<VLAN>: interface
2026-03-12 11:03:44 peer #1: serial_no: FGTSERIALNUMBER123, last_hb: 0 sec ago, active
...
2026-03-12 11:03:44 peer #1: serial_no: FGTSERIALNUMBER123, last_hb: 4219777 sec ago, not active
2026-03-12 11:03:44 vlan_intf #9: servers
                                            <-- #<VLAN>: interface
```

**To monitor VLAN heartbeat messages from the HA monitor daemon in real time:**

```
# diagnose debug application hamonitord -1
```

Example error message:

```
# 2026-03-12 11:11:26 [vlan_hb_timer_func:139] sendto() failed: 100(Network is down)
```

## FGSP

Standalone FortiGates or FGCP clusters can be integrated into the load balancing configuration using the FortiGate Session Life Support Protocol (FGSP) in a network where traffic is load balanced by an upstream load balancer and scanned by downstream FortiGates. FGSP can perform session synchronization of IPv4 and IPv6 TCP, SCTP, UDP, ICMP, expectation, RSSO authenticated user logon information, and NAT sessions to keep the session tables synchronized on all entities. If one of the FortiGates fails, the upstream load balancer should detect the failed member and stop distributing sessions to it. Session failover occurs and active sessions fail over to the peers that are still operating. Traffic continues to flow on the new peer without data loss because the sessions are synchronized.

The FortiGates in FGSP operate as peers that process traffic and synchronize sessions. An FGSP deployment can include two to 16 standalone FortiGates, or two to 16 FortiGate FGCP clusters of two members each. Adding more FortiGates increases the CPU and memory required to keep all of the FortiGates synchronized, and it increases network synchronization traffic. Exceeding the numbers of members is not recommended and may reduce overall performance. By default, FGSP synchronizes all IPv4 and IPv6 TCP sessions, and IPsec tunnels. You can optionally add filters to control which sessions are synchronized, such as synchronizing packets from specific source and destination addresses, source and destination interfaces, or services.

FGSP is also compatible with FortiGate VRRP.

<!-- page 3855 -->

FGSP is primarily used instead of FGCP when external load balancers are part of the topology, and they are responsible for distributing traffic amongst the downstream FortiGates. FGSP provides the means to synchronize sessions between the FortiGate peers without needing a primary member to distribute the sessions like in FGCP active-active mode. If the external load balancers direct all sessions to one peer, the effect is similar to active-passive FGCP HA. If external load balancers balance traffic to both peers, the effect is similar to active-active FGCP HA. The load balancers should be configured so that all packets for any given session are processed by the same peer, including return packets whenever possible.

### Session pickup

Session pickup is an optional setting that can be enabled to synchronize connectionless (UDP and ICMP) sessions, expectation sessions, and NAT sessions. If session pickup is not enabled, the FGSP does not share session tables for the particular session type, and sessions do not resume after a failover. All sessions are interrupted by the failover and must be re-established at the application level. Many protocols can successfully restart sessions with little, or no, loss of data. Others may not recover as easily. Enable session pickup for sessions that may be difficult to reestablish. Since session pickup requires FortiGate memory and CPU resources, only enable this feature for sessions that need to synchronize.

### Session synchronization link

The session synchronization link is an optional configuration that allows peers to synchronize sessions over a dedicated interface instead of the interface in which the peer IP is routed. In this configuration, communications occur over L2 instead of L3. Configuring session synchronization links is recommended when you want to minimize traffic over the peering interface when there are many sessions that need to be synchronized.

### Expectation sessions

FortiOS session helpers keep track of the communication of layer 7 protocols, such as FTP and SIP, that have control sessions and expectation sessions. The control sessions establish the link between the server and client, and negotiate the ports and protocols that will be used for data communications. The session helpers then create expectation sessions through the FortiGate for the ports and protocols negotiated by the control session.

The expectation sessions are the sessions that actually communicate data. For FTP, the expectation sessions transmit files being uploaded or downloaded. For SIP, the expectation sessions transmit voice and video data. Expectation sessions usually have a timeout value of 30 seconds. If the communication from the server is not initiated within 30 seconds, the expectation session times out and traffic will be denied.

<!-- page 3856 -->

By default, FGSP does not synchronize expectation sessions; if a failover occurs, the sessions will have to be restarted.

**To synchronize expectation sessions so they continue after a failover:**

```
config system ha
    set session-pickup enable
    set session-pickup-expectation enable
end
```

### NAT session synchronization

NAT sessions are not synchronized by default. You can enable NAT session synchronization by entering the following command:

```
config system ha
    set session-pickup enable
    set session-pickup-nat enable
end
```

When deploying FGCP over FGSP, the `session-pickup-nat` setting is hidden and enabled by default. It cannot be modified. See FGCP over FGSP per-tunnel failover for IPsec on page 3898 for more information.

After a failover with this configuration, all sessions that include the IP addresses of interfaces on the failed FortiGate unit will have nowhere to go since the IP addresses of the failed FortiGate unit will no longer be on the network. If you want NAT sessions to resume after a failover you should not configure NAT to use the destination interface IP address, since the FGSP FortiGate units have different IP addresses. To avoid this issue, you should use IP pools with the type set to overload (which is the default IP pool type), as shown in this example:

```
config firewall ippool
    edit FGSP-pool
        set type overload
        set startip 172.20.120.10
        set endip 172.20.120.20
    next
end
```

In NAT mode, only sessions for route mode security policies are synchronized. FGSP is also available for FortiGate units or virtual domains operating in transparent mode. Only sessions for normal transparent mode policies are synchronized.

The following topics provide more information about FGSP:

- FGSP basic peer setup on page 3857

- Synchronizing sessions between FGCP clusters on page 3862

- Session synchronization interfaces in FGSP on page 3863

- UTM inspection on asymmetric traffic in FGSP on page 3866

<!-- page 3857 -->

- UTM inspection on asymmetric traffic on L3 on page 3869

- FGSP support for failover with asymmetric traffic and UTM on page 3871

- Monitor routing prefix for FGSP session failover on page 3872

- Encryption for L3 on asymmetric traffic in FGSP on page 3876

- Optimizing FGSP session synchronization and redundancy on page 3876

- Firmware upgrades in FGSP on page 3881

- FGSP session synchronization between different FortiGate models or firmware versions on page 3882

- Applying the session synchronization filter only between FGSP peers in an FGCP over FGSP topology on page 3884

- FGSP static site-to-site IPsec VPN setup on page 3890

- FGSP per-tunnel failover for IPsec on page 3892

- FGCP over FGSP per-tunnel failover for IPsec on page 3898

- Allow IPsec DPD in FGSP members to support failovers on page 3908

### FGSP basic peer setup

The FortiGate Session Life Support Protocol (FGSP) is a proprietary HA solution for only sharing sessions between entities based on peer-to-peer communications. The entities could be standalone FortiGates or an FGCP cluster. Sessions are load balanced by an upstream load balancer. Each peer will synchronize its sessions with the other peers so that if a failure occurs, sessions will continue to flow as the load balancer redirects the traffic to the other peers.

### Basic requirements and limitations

In most production environments, the following requirements should be met:

- The peers are FortiGates of the same model.

- The peers are running the same firmware version.

- There are 2 to 16 standalone FortiGates, or 2 to 16 FortiGate FGCP clusters of two members each.

- The configurations related to session tables should match. For example, the logical names used in firewall policies, IPsec interface names, VDOM names, firewall policy tables, and so on.

Two FortiGates must have similar capabilities so that data structures used in session synchronization will match, and are capable of delivering similar performance. Therefore, the same model and firmware version is highly recommended for most production deployments. The limitation on the number of FortiGates in FGSP also ensures that session synchronization will occur smoothly.

<!-- page 3858 -->

### Example

This example uses two peer FortiGates. The load balancer is configured to send all sessions to Peer_1, and if Peer_1 fails, all traffic is sent to Peer_2.

**To configure a basic FGSP peer setup:**

These instructions assume that all FortiGates have been factory reset.

**1.** Make all the necessary connections as shown in the topology diagram. **2.** On Peer_1, configure the peer IP in which this device will peer with:

```
config system standalone-cluster
    config cluster-peer
        edit 1
            set peerip 10.10.10.2
        next
    end
    set standalone-group-id 1
    set group-member-id 1
end
```

If there are multiple peer IPs from the same peer, enter them as separate entries. If there are multiple peers, enter the IP of each peer in separate entries. See Optimizing FGSP session synchronization and redundancy on page 3876 for an example. Sessions by default will be synchronized over layer 3 on the interface in which the current unit connects to the peer's IP. **3.** On Peer_2, configure session synchronization:

```
config system standalone-cluster
    config cluster-peer
        edit 1
            set peerip 10.10.10.1
        next
    end
    set standalone-group-id 1
    set group-member-id 2
end
```

**4.** Configure identical firewall policies on each peer, such as for traffic going from the same incoming interface (port1) to the outgoing interface (port2).

<!-- page 3859 -->

**To test the FGSP peer setup:**

**1.** Initiate TCP traffic (like HTTP access) to go through Peer_1. **2.** Check the session information:

```
# diagnose sys session filter src <IP_address>
# diagnose sys session list
```

**3.** Enter the same commands on Peer_2 to verify if the same session information appears.

### Optional filters

Filters can be added to synchronize certain types of sessions that meet the filter criteria.

**To add filters for session synchronization:**

```
config system standalone-cluster
    config cluster-peer
        edit <id>
            config session-sync-filter
                set srcintf <interface>
                set dstintf <interface>
                set srcaddr <IPv4_address>
                set dstaddr <IPv4_address>
                set srcaddr6 <IPv6_address>
                set dstaddr6 <IPv6_address>
            end
        next
    end
end
```

**Filter examples**

**To synchronize only sessions with a particular source subnet:**

```
config system standalone-cluster
    config cluster-peer
        edit 1
            config session-sync-filter
                set srcaddr 192.168.20.0/24
            end
        next
    end
end
```

<!-- page 3860 -->
**To synchronize only sessions with a particular source address range:**

```
config system standalone-cluster
    config cluster-peer
        edit 1
            config session-sync-filter
                set srcaddr 192.168.20.10 192.168.20.20
            end
        next
    end
end
```

**To synchronize only sessions with a particular destination address range:**

```
config system standalone-cluster
    config cluster-peer
        edit 1
            config session-sync-filter
                set dstaddr6 2001:db8:0:2::/64
            end
        next
    end
end
```

### Session pickup

You can enable this setting to synchronize connectionless (UDP and ICMP) sessions, expectation sessions, and NAT sessions. If session pickup is not enabled, the FGSP does not share session tables for the particular session type, and sessions do not resume after a failover.

**To enable UDP and ICMP session synchronization:**

```
config system ha
    set session-pickup enable
    set session-pickup-connectionless enable
end
```

### Session synchronization

You can specify interfaces used to synchronize sessions in L2 instead of L3 using the `session-sync-dev` setting. For more information about using session synchronization, see Session synchronization interfaces in FGSP on page 3863.

**To configure session synchronization over redundant L2 connections:**

```
config system standalone-cluster
    set session-sync-dev <interface 1> [<interface 2>] ... [<interface n>]
end
```

<!-- page 3861 -->
### VDOM synchronization

When multi-VDOM mode is enabled, you can specify the peer VDOM and the synchronized VDOMs. The peer VDOM contains the session synchronization link interface on the peer unit. The synchronized VDOMs' sessions are synchronized using this session synchronization configuration.

**To synchronize between VDOMs:**

```
config system standalone-cluster
    config cluster-peer
        edit 1
            set peerip <IP address>
            set peervd <vdom>
            set syncvd <vdom 1> [<vdom 2>] ... [<vdom n>]
        next
    end
end
```

### Configuring unique group and member ID

FGSP can function between standalone FortiGates or between FGCP clusters. In either case, the `standalone-group-id` must match between FGSP members, and the `group-member-id` must be unique for each FGCP cluster. This allows each member to actively process traffic without any conflict.

To configure FGSP peering between standalone FortiGates, follow the steps under To configure a basic FGSP peer setup.

**To configure FGSP peering between different FGCP clusters:**

These instructions assume Peer_1 and Peer_2 are in cluster 1, and Peer_3 and Peer_4 are in cluster 2.

**1.** On Peer_1, configure the first group ID:

```
config system standalone-cluster
    set standalone-group-id 1
    set group-member-id 1
end
```

This configuration will automatically be synchronized to Peer_2 by FGCP (cluster 1). **2.** On Peer_3, configure the second group ID:

```
config system standalone-cluster
    set standalone-group-id 1
    set group-member-id 2
end
```

This configuration will automatically be synchronized to Peer_4 by FGCP (cluster 2).

<!-- page 3862 -->

### Synchronizing sessions between FGCP clusters

Synchronizing sessions between FGCP clusters is useful when data centers in different locations are used for load balancing, and traffic must be shared and flow freely based on demand.

There are some limitations when synchronizing sessions between FGCP clusters:

- All FortiGates must have the same model and generation, hardware configuration, and FortiOS version.

- A total of 16 clusters can share sessions.

- The configurations related to session tables should match. For example, the logical names used in firewall policies, IPsec interface names, VDOM names, firewall policy tables, and so on.

**To configure session synchronization between two clusters:**

**1.** Configure the two clusters (see HA active-passive cluster setup on page 3755 or HA active-active cluster setup on page 3762). **2.** On cluster A, configure the peer IP for the interface:

```
config system interface
    edit "port5"
        set vdom "root"
        set ip 10.10.10.1 255.255.255.0
        set allowaccess ping https ssh snmp http telnet
    next
end
```

In this example, cluster A uses port5 and its IP address, 10.10.10.1, is reachable from another cluster. **3.** On cluster A, configure FGSP, including cluster and session synchronization:

```
config system standalone-cluster
    set standalone-group-id 1
    set group-member-id 0
    set session-sync-dev <interface>
    config cluster-peer
        edit 1
            set peerip 10.10.10.2
        next
    end
end
```

<!-- page 3863 -->
The `standalone-group-id` must match between FGSP members. The `group-member-id` is unique for each FGCP cluster. `session-sync-dev` is an optional command to specify the interfaces to sync sessions. **4.** On cluster B, configure the peer IP for the interface:

```
config system interface
    edit "port5"
        set vdom "root"
        set ip 10.10.10.2 255.255.255.0
        set allowaccess ping https ssh snmp http telnet
    next
end
```

In this example, cluster B uses port5 and its IP address, 10.10.10.2, is reachable from another cluster. **5.** On cluster B, configure FGSP, including cluster and session synchronization:

```
config system standalone-cluster
    set standalone-group-id 1
    set group-member-id 1
    set session-sync-dev <interface>
    config cluster-peer
        edit 1
            set peerip 10.10.10.1
        next
    end
end
```

### Session synchronization interfaces in FGSP

When peering over FGSP, by default, the FortiGates or FGCP clusters share information over L3 between the interfaces that are configured with Peer IP addresses. When a session synchronization interface is configured and FGSP peers are directly connected on this interface, then session synchronization is done over L2, only falling back to L3 if the session synchronization interface becomes unavailable.

When FGSP peers are formed between standalone FortiGates, the session synchronization process is performed by the kernel with UDP encapsulation. When using a FGSP session synchronization interface, the synchronization process is also offloaded to the kernel, albeit more efficiently without the UDP encapsulation. Therefore, a fast, dedicated, and stable L2 connection is recommended for the session synchronization interface between the FGSP peers. For redundancy, multiple synchronization interfaces can be configured. The session synchronization interface or interfaces should always be the same on each FGSP peer.

The configurations related to session tables should match. For example, the logical names used in firewall policies, IPsec interface names, VDOM names, firewall policy tables, and so on.

<!-- page 3864 -->

**To configure session-sync interfaces:**

```
config system standalone-cluster
    set session-sync-dev <interface 1> [<interface 2>] ... [<interface n>]
    set layer2-connection {available | unavailable}
    set encryption {enable | disable}
end
```

The `layer2-connection` setting is for forwarded traffic between FGSP peers. Set it to `available` if the peer interface user for traffic forwarding is directly connected and supports L2 forwarding. See UTM inspection on asymmetric traffic in FGSP on page 3866 for more information.

### Session synchronization in FGCP over FGSP

To provide full redundancy, FGCP clusters can be used in FGSP peering. This is called FGCP over FGSP. In these complex environments, as well as in high performance, low latency data centers, using the FGCP session synchronization interface is recommended, as it offloads the session synchronization process to the kernel. If FGCP uses session synchronization interfaces, FGSP must also be configured to use the same session synchronization interfaces.

**To offload the session synchronization process to the kernel and synchronize sessions using connected interfaces directly:**

```
config system ha
    set session-sync-dev <interface 1> [<interface 2>] ... [<interface n>]
end
```

This is optimal when any of the following conditions apply:

- The session rate is high.

- Low network latency is required.

- There is a complex environment with FGCP clusters synchronizing over FGSP using L3 only in the presence of asymmetric traffic.

Configuring the FGCP `session-sync-dev` effectively offloads the session synchronization from the sessionsync daemon into the kernel and reduces the session synchronization latency.

When configuring both `system.standalone-cluster.session-sync-dev` and `system.ha.session-sync-dev` in FGCP over FGSP mode, the interfaces configured should be the same.

The following topology uses multiple session synchronization interfaces with a full mesh backbone to prevent any single point of failure.

<!-- page 3865 -->

The state diagram summarizes the session synchronization of a TCP session. It assumes that the session is connected over FGCP Cluster 1 and processed entirely by the primary unit, Cluster-1A.

**1.** The session starts with the Client SYN packet. **2.** As the session is established, Cluster-1A synchronizes the session with Cluster-1B over the heartbeat interface, and with Cluster-2A over the session synchronization interface. **3.** Cluster-2A then synchronizes the session with Cluster-2B over its heartbeat interface. **4.** The process then repeats as it transitions to different states.

<!-- page 3866 -->

### Session synchronization if links fail

In the previous topology, if any single session synchronization link fails on the primary member of each cluster, session synchronization will continue on the second link from the pair of session of session synchronization interfaces.

If the second link on the primary member of the same cluster then fails, L2 session synchronization over the session synchronization interface stops, and synchronization fails over to L3 between the peer IP links.

If the Peer IP link then fails, the FGSP peers are effectively disconnected, and no session synchronization will occur.

### Fully synchronized sessions before bringing up interface

When a FGSP peer is brought up, it may be desirable to synchronize the sessions from peers before starting to process and forward traffic on the interfaces. The following command allows the named interfaces to be brought down during boot-up before existing sessions from peers are synchronized. If the sessionsync process does not start within 60 seconds of boot-up, then a timeout occurs and the interfaces are brought up.

```
config system standalone-cluster
    config cluster-peer
        edit <sync-id>
            set down-intfs-before-sess-sync <name1>, <name2>, ...
        next
    end
end
```

FGSP has protocols running between members to make sure that all existing sessions are synchronized at boot up. During the time when the interfaces are brought down, newly created sessions on remote FGSP members will also be synchronized in real-time.

Note that in the situation where FGSP peering is down, FGSP is considered broken. When FGSP peering comes up again, sessions will be automatically synchronized again but the interfaces will not be brought down during synchronization.

### UTM inspection on asymmetric traffic in FGSP

When traffic passes asymmetrically through FGSP peers, UTM inspection can be supported by always forwarding traffic back to the session owner for processing. The session owner is the FortiGate that receives the first packet of the session.

In this example, traffic from the internal network first hits FGT_1, but the return traffic is routed to FGT_2. Consequently, traffic bounces from FGT_2 port1 to FGT_1 port1 using FGT_1’s MAC address. Traffic is then inspected by FGT_1.

This example requires the following settings:

- The internal and outgoing interfaces of both FortiGates in the FGSP pair are in the same subnet.

- Both peers have layer 2 access with each other.

<!-- page 3867 -->

Due to the bouncing of traffic back to the session owner, performance degradation is expected. Starting in FortiOS 7.6.4, administrators can manually disable this behavior using the CLI:

```
config system standalone-cluster
    set helper-traffic-bounce disable
    set utm-traffic-bounce disable
end
```

Note that disabling these options may stop the asymmetric-traffic UTM features from working.

**To configure FGT_1:**

**1.** Configure FGSP cluster attributes, including setting the peer IP to the IP address of FGT_2:

```
config system standalone-cluster
    set standalone-group-id 1
    set group-member-id 0
    set layer2-connection available
    unset session-sync-dev
    config cluster-peer
        edit 1
            set peerip 10.2.2.2
        next
    end
end
```

**2.** Configure the firewall policy:

```
config firewall policy
    edit 1
        set srcintf "port2"
        set dstintf "port1"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set av-profile "default"
        set logtraffic all
        set nat enable
    next
end
```

<!-- page 3868 -->
**To configure FGT_2:**

**1.** Configure FGSP cluster attributes, including setting the peer IP to the IP address of FGT_1:

```
config system standalone-cluster
    set standalone-group-id 1
    set group-member-id 1
    set layer2-connection available
    unset session-sync-dev
    config cluster-peer
        edit 1
            set peerip 10.2.2.1
        next
    end
end
```

**2.** Configure the firewall policy:

```
config firewall policy
    edit 1
        set srcintf "port2"
        set dstintf "port1"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set av-profile "default"
        set logtraffic all
        set nat enable
    next
end
```

**Results**

Capture packets on FGT_2 to see that traffic bounced from FGT_2 to FGT_1 over the traffic interface.

```
FGT_2 # diagnose sniffer packet any 'host 10.1.100.15 and host 172.6.200.55' 4
interfaces=[any]
filters=[host 10.1.100.15 and host 172.16.200.55]
91.803816 port1 in 172.16.200.55.80 -> 10.1.100.15.40008: syn 2572073713 ack 261949279
92.800480 port1 in 172.16.200.55.80 -> 10.1.100.15.40008: syn 2572073713 ack 261949279
92.800486 port1 out 172.16.200.55.80 -> 10.1.100.15.40008: syn 2572073713 ack 261949279
92.800816 port1 in 172.16.200.55.80 -> 10.1.100.15.40008: syn 2572073713 ack 261949279
92.800818 port1 out 172.16.200.55.80 -> 10.1.100.15.40008: syn 2572073713 ack 261949279
```

<!-- page 3869 -->
When defining a logical interface such as a Link Aggregate interface, all FGSP peers must define the interface in the same configuration order. If the configuration order does not match, the `phyindex` used by the HA module may not match, causing asymmetric traffic destined for an interface to be dropped. To view the `phyindex` number for an interface, use the following command:

```
# diagnose system ha standalone-peers
```

FortiGates running FGSP in transparent mode are also able to do UTM inspection on asymmetric TCP traffic. Other protocols such as UDP and ICMP are not supported.

### UTM inspection on asymmetric traffic on L3

When traffic passes asymmetrically through FGSP peers, UTM inspection can be supported by always forwarding traffic back to the session owner for processing. The session owner is the FortiGate that receives the first packet of the session.

For networks where L2 connectivity is not available, such as cloud environments, traffic bound for the session owner are forwarded through the peer interface using a UDP connection.

In this example, traffic from the internal network first hits FGT_1, but the return traffic is routed to FGT_2. Consequently, return traffic is packed and sent from FGT_2 to FGT_1 using UDP encapsulation between two peer interfaces (port 3). Traffic is then inspected by FGT_1.

Both of the FortiGates in this example are peering on interfaces in the same subnet, but the solution does not require the FortiGate peers to be on the same subnet or connected back-to-back.

Due to the bouncing of traffic back to the session owner, performance degradation is expected. Starting in FortiOS 7.6.4, administrators can manually disable this behavior using the CLI:

```
config system standalone-cluster
    set helper-traffic-bounce disable
    set utm-traffic-bounce disable
end
```

Note that disabling these options may stop the asymmetric-traffic UTM features from working.

<!-- page 3870 -->

**To configure FGT_1:**

**1.** Configure FGSP cluster attributes, including setting the peer IP to the IP address of FGT_2:

```
config system standalone-cluster
    set standalone-group-id 1
    set group-member-id 0
    set layer2-connection unavailable
    unset session-sync-dev
    config cluster-peer
        edit 1
            set peerip 10.2.2.2
        next
    end
end
```

**2.** Configure the firewall policy:

```
config firewall policy
    edit 1
        set srcintf "port2"
        set dstintf "port1"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set av-profile "default"
        set logtraffic all
        set nat enable
    next
end
```

**To configure FGT_2:**

**1.** Configure FGSP cluster attributes, including setting the peer IP to the IP address of FGT_1:

```
config system standalone-cluster
    set standalone-group-id 1
    set group-member-id 1
    set layer2-connection unavailable
    unset session-sync-dev
    config cluster-peer
        edit 1
            set peerip 10.2.2.1
        next
    end
end
```

**2.** Configure the firewall policy:

<!-- page 3871 -->

```
config firewall policy
    edit 1
        set srcintf "port2"
        set dstintf "port1"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set av-profile "default"
        set logtraffic all
        set nat enable
    next
end
```

FortiGates running FGSP in transparent mode are also able to do UTM inspection on asymmetric TCP traffic. Other protocols such as UDP and ICMP are not supported.

### FGSP support for failover with asymmetric traffic and UTM

FortiGate can continue sessions on the active FGSP peers if the original FGSP peer, which initially received the session's first packet, becomes unavailable or unhealthy. It may go into this state due to:

- Device shutdown or reboot

- A monitored interface is down

- A ping-server monitor goes down

When the original peer for a session is unavailable or unhealthy and other peers receive the asymmetric traffic, this traffic does not bounce back to the original peer. Instead, it gets handled by the active FGSP peer. In the case of an unhealthy peer due to failed monitored interface or ping-server monitor, it will share its not-ready status over FGSP heartbeats so other peers will know not to bounce traffic back to it.

In the case of an unavailable peer, once the original FGSP peer is back online, it will perform session sync. While it is syncing, it will share a not-ready status over FGSP so peers will not bounce traffic back to it. Once session sync is complete, it will share a ready status and accept sessions to fail back to it.

UTM inspection will not occur during failover since the traffic must be scanned by the original peer only. Furthermore, during failback of the session to the original FGSP peer, the session will only be scanned if the policy is using flow-based inspection.

This ensures continuity and reliability of the network sessions, even if a device does not function as expected.

There are two options available in the `config system standalone-cluster` command on the CLI:

```
  config system standalone-cluster
     set monitor-interface <interface name>
    set pingsvr-monitor-interface <interface name>
end
```

<!-- page 3872 -->
### Example

In the following configurations, two peers are configured in FGSP, and a monitored interface and ping server monitor are configured.

```
config system link-monitor
    edit "1"
        set srcintf "wan1"
        set server "172.16.200.254"
    next
end
config system standalone-cluster
    set standalone-group-id 22
    set group-member-id 2
    config cluster-peer
        edit 1
            set peerip 10.2.2.2
            set hb-interval 20
            set hb-lost-threshold 60
        next
    end
    set monitor-interface "wan2"
    set pingsvr-monitor-interface "wan1"
end
```

Traffic originally passes through UTM inspection over *peer_1*. The return traffic is routed to *peer_2*, where it will bounce to *peer_1*, the original FGSP peer for inspection.

If *peer_1* becomes unavailable or unhealthy, traffic no longer bounces back to *peer_1*. Instead, it is failed over to *peer_2* for processing.

### Monitor routing prefix for FGSP session failover

FGSP now supports another method for determining a FGSP peer as unhealthy, by monitoring the health of a routing prefix from RIP, OSPF or BGP. Using this method, FortiGate can prevent network isolation and blackholing by recognizing a critical data path is down. For instance, when peer 1’s path to a certain network no

<!-- page 3873 -->

longer exists in the routing table, it will share a not-ready status over FGSP heartbeats so other peers will know not to bounce traffic back to it.

Multiple prefixes can be monitored. However, a bad health status on a prefix will trigger the entire peer as not-ready, not only the specific path. Furthermore, if traffic is failed over to the peer that is not the original owner of the session, then UTM inspection will not apply.

Route monitoring to FGSP peers can be configured in the CLI:

```
config system standalone-cluster
    config monitor-prefix
        edit <ID>
            set vdom <VDOM name>
            set vrf <VRF ID>
            set prefix <ip address and netmask>
        next
    end
end
```

### Example

In the following configurations, two peers are configured in FGSP. Two routing prefixes are monitored. In the diagram below, traffic travels asymmetrically, but is eventually bounced back to the peer (FGT_1) where the traffic was initiated. This allows the traffic to continue its UTM inspection through the peer.

In the scenario that one of the peers (FGT_1) no longer sees a route to a prefix, disrupting the flow of traffic, instead of causing network isolation and blackholing by bouncing the traffic back to the peer (FGT_1), traffic instead continues through the healthy peer (FGT_2).

Note that in this case, traffic does not get scanned by UTM on the healthy peer (FGT_2).

**To configure routing prefix monitoring to FGSP:**

**1.** Configure two peers in FGSP:

```
config system standalone-cluster
    set standalone-group-id 1
    config cluster-peer
        edit 1
            set peerip 10.2.2.2
        next
    end
    config monitor-prefix
        edit 1
            set vdom "root"
            set prefix 192.168.2.0 255.255.255.0
        next
        edit 2
            set vdom "root"
            set prefix 20.1.1.0 255.255.255.0
        next
    end
end
```

<!-- page 3874 -->
**2.** Verification: **a.** FGT_1 and FGT_2 both learn the network prefix of 20.1.1.0/24 over RIP from the upstream router.

```
FGT_1 #
         get router info routing-table all
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP
       O - OSPF, IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2
       i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area
       V - BGP VPNv4
       * - candidate default
Routing table for VRF=0
S*
        0.0.0.0/0 [10/0] via 172.16.200.254, wan1, [1/0]
C
        10.1.100.0/24 is directly connected, port1
C
        10.2.2.0/24 is directly connected, ha1
R
        20.1.1.0/24 [120/2] via 172.16.200.3, wan1, 00:01:46, [1/0]
C
        172.16.200.0/24 is directly connected, wan1
C
        192.168.2.0/24 is directly connected, mgmt
```

**b.** As such, the health status on *peer_1* for both prefixes display healthy=1:

```
FGT_1 # diagnose test application sessionsync 1
HA is not enabled
sync context:
        sync-enabled=0, sync-tcp=1, sync-nat=0
        sync-other=1, sync-exp=1, standalone-sync=1, mtu=0
        ipsec-tun-sync=1, encrypt-enabled=0
fgsp-peers-num=1, kernel-filters-num=1
fgsp-peers:
        vdom=0, ip/port=10.2.2.2:708
fgsp_route_health=1
        mon_prefix: vdom=root vrf=0, prefix=192.168.2.0(255.255.255.0) healthy=1
        mon_prefix: vdom=root vrf=0, prefix=20.1.1.0(255.255.255.0) healthy=1
```

**c.** On *peer_2*, it sees the health status of *peer_1* as ready:

<!-- page 3875 -->

```
FGT_2 # diagnose sys ha standalone-peers
Group=1, ID=2
Detected-peers=1
Peer ready bitmap=0000000100000000
Kernel standalone-peers: num=1.
peer0: vfid=0, peerip:port = 10.2.2.1:708, standalone_id=0, ready=1
        session-type: send=0, recv=0
         packet-type: send=0, recv=0
…
```

**d.** Traffic originally passes through UTM inspection over *peer_1*. The return traffic is routed to *peer_2*, where it will bounce to *peer_1*, the original FGSP peer for inspection. **e.** In the event that the network prefix 20.1.1.0/24 becomes unavailable from *peer_1*:

```
FGT_1 # get router info routing-table all
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP
       O - OSPF, IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2
       i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area
       V - BGP VPNv4
       * - candidate default
Routing table for VRF=0
S*
        0.0.0.0/0 [10/0] via 172.16.200.254, wan1, [1/0]
C
        10.1.100.0/24 is directly connected, port1
C
        10.2.2.0/24 is directly connected, ha1
C
        172.16.200.0/24 is directly connected, wan1
C
        192.168.2.0/24 is directly connected, mgmt
```

**f.** Its health status immediately changes to unhealthy (`healthy=0`).

```
# diagnose test application sessionsync 1
HA is not enabled
sync context:
        sync-enabled=0, sync-tcp=1, sync-nat=0
        sync-other=1, sync-exp=1, standalone-sync=1, mtu=0
        ipsec-tun-sync=1, encrypt-enabled=0
fgsp-peers-num=1, kernel-filters-num=1
fgsp-peers:
        vdom=0, ip/port=10.2.2.2:708
fgsp_route_health=0
        mon_prefix: vdom=root vrf=0, prefix=192.168.2.0(255.255.255.0) healthy=1
        mon_prefix: vdom=root vrf=0, prefix=20.1.1.0(255.255.255.0) healthy=0
```

**g.** *peer_2* also detects the not-ready status over the heartbeat packets (`ready=0`):

```
FGT_2 (Interim)# diagnose sys ha standalone-peers
Group=1, ID=2
Detected-peers=1
Peer ready bitmap=0000000000000000
Kernel standalone-peers: num=1.
peer0: vfid=0, peerip:port = 10.2.2.1:708, standalone_id=0, ready=0
        session-type: send=0, recv=0
         packet-type: send=0, recv=0
```

<!-- page 3876 -->
**h.** Upon *peer_1* becoming unavailable or unhealthy, traffic no longer bounces back to *peer_1*. Instead, it is failed over to *peer_2* for processing.

### Encryption for L3 on asymmetric traffic in FGSP

In scenarios where asymmetric routing between FGSP members occurs, the return traffic can be encrypted and routed back to the session owner on Layer 3 (L3).

**To encrypt L3 traffic in FGSP:**

**1.** Run the following on both FortiGates:

```
config system standalone-cluster
    set encryption enable
    set psksecret xxxxxxxxx
end
```

### Optimizing FGSP session synchronization and redundancy

In this example where standalone FortiGates are peered in FGSP, using `session-sync-dev` optimizes session synchronization as it eliminates UDP encapsulation and offloads session synchronization processing to the kernel. FGSP session synchronization can be supported to handle heavy loads.

For more information about session synchronization, see Session synchronization interfaces in FGSP on page 3863.

### Topology

In this topology, there are three FGSP peer groups for each FortiGate. Sessions are synchronized between each FortiGate and its peer groups. Redundancy is achieved by using two dedicated session sync device links for each peer setup. There are a total of six peer IPs for each session synchronization device link in each FGSP peer. When one link is fails, session synchronization is not affected.

For optimization, `sync-packet-balance` is enabled to distribute synchronization packets processing to multiple CPUs. The session synchronization process is offloaded to the kernel, and sessions are synchronized over layer 2 over the connected interfaces (`set session-sync-dev "port5" "port6"`). Jumbo frame MTU 9216 is configured on each session synchronization device link to reduce the number of packets; however, setting MTU to 9216 is entirely optional.

<!-- page 3877 -->

**To configure FGT_A:**

**1.** Configure HA:

```
config system ha
    set sync-packet-balance enable
    set session-pickup enable
    set session-pickup-connectionless enable
    set session-pickup-expectation enable
    set session-pickup-nat enable
end
```

**2.** Configure the layer 2 session synchronization links:

```
config system standalone-cluster
    set session-sync-dev "port5" "port6"
end
```

**3.** Configure the session TTL default timeout:

```
config system session-ttl
    set default 300
end
```

**4.** Configure the interfaces:

```
config system interface
    edit port5
        set ip 10.1.1.1/24
        set mtu-override enable
        set mtu 9216
    next
    edit port6
        set ip 10.2.2.1/24
        set mtu-override enable
        set mtu 9216
    next
end
```

**5.** Configure FGSP session synchronization:

```
config system standalone-cluster
    config cluster-peer
        edit 1
            set peerip 10.1.1.2
        next
        edit 2
            set peerip 10.2.2.2
        next
        edit 3
            set peerip 10.1.1.3
        next
        edit 4
            set peerip 10.2.2.3
        next
        edit 5
            set peerip 10.1.1.4
        next
        edit 6
            set peerip 10.2.2.4
        next
    end
end
```

<!-- page 3878 -->
**To configure FGT_B:**

**1.** Configure HA:

```
config system ha
    set sync-packet-balance enable
    set session-pickup enable
    set session-pickup-connectionless enable
    set session-pickup-expectation enable
    set session-pickup-nat enable
end
```

**2.** Configure the layer 2 session synchronization links:

```
config system standalone-cluster
    set session-sync-dev "port5" "port6"
end
```

**3.** Configure the session TTL default timeout:

```
config system session-ttl
    set default 300
end
```

**4.** Configure the interfaces:

```
config system interface
    edit port5
        set ip 10.1.1.2/24
        set mtu-override enable
        set mtu 9216
    next
    edit port6
        set ip 10.2.2.2/24
        set mtu-override enable
        set mtu 9216
    next
end
```

**5.** Configure FGSP session synchronization:

<!-- page 3879 -->

```
config system standalone-cluster
    config cluster-peer
        edit 1
            set peerip 10.1.1.1
        next
        edit 2
            set peerip 10.2.2.1
        next
        edit 3
            set peerip 10.1.1.3
        next
        edit 4
            set peerip 10.2.2.3
        next
        edit 5
            set peerip 10.1.1.4
        next
        edit 6
            set peerip 10.2.2.4
        next
    end
end
```

**To configure FGT_C:**

**1.** Configure HA:

```
config system ha
    set sync-packet-balance enable
    set session-pickup enable
    set session-pickup-connectionless enable
    set session-pickup-expectation enable
    set session-pickup-nat enable
end
```

**2.** Configure the layer 2 session synchronization links:

```
config system standalone-cluster
    set session-sync-dev "port5" "port6"
end
```

**3.** Configure the session TTL default timeout:

```
config system session-ttl
    set default 300
end
```

**4.** Configure the interfaces:

```
config system interface
    edit port5
        set ip 10.1.1.3/24
        set mtu-override enable
    set mtu 9216
    next
    edit port6
        set ip 10.2.2.3/24
        set mtu-override enable
        set mtu 9216
    next
end
```

<!-- page 3880 -->
**5.** Configure FGSP session synchronization:

```
config system standalone-cluster
    config cluster-peer
        edit 1
            set peerip 10.1.1.1
        next
        edit 2
            set peerip 10.2.2.1
        next
        edit 3
            set peerip 10.1.1.2
        next
        edit 4
            set peerip 10.2.2.2
        next
        edit 5
            set peerip 10.1.1.4
        next
        edit 6
            set peerip 10.2.2.4
        next
    end
end
```

**To configure FGT_D:**

**1.** Configure HA:

```
config system ha
    set sync-packet-balance enable
    set session-pickup enable
    set session-pickup-connectionless enable
    set session-pickup-expectation enable
    set session-pickup-nat enable
end
```

**2.** Configure the layer 2 session synchronization links:

```
config system standalone-cluster
    set session-sync-dev "port5" "port6"
end
```

<!-- page 3881 -->
**3.** Configure the session TTL default timeout:

```
config system session-ttl
    set default 300
end
```

**4.** Configure the interfaces:

```
config system interface
    edit port5
        set ip 10.1.1.4/24
        set mtu-override enable
        set mtu 9216
    next
    edit port6
        set ip 10.2.2.4/24
        set mtu-override enable
        set mtu 9216
    next
end
```

**5.** Configure FGSP session synchronization:

```
config system standalone-cluster
    config cluster-peer
        edit 1
            set peerip 10.1.1.1
        next
        edit 2
            set peerip 10.2.2.1
        next
        edit 3
            set peerip 10.1.1.2
        next
        edit 4
            set peerip 10.2.2.2
        next
        edit 5
            set peerip 10.1.1.3
        next
        edit 6
            set peerip 10.2.2.3
        next
    end
end
```

### Firmware upgrades in FGSP

FGSP supports cluster members using different firmware versions with some limitations. This allows for cluster members to be upgraded without needing to remove them from the cluster or network. You can find details on the requirements to support different firmware versions in the cluster in Different FortiGate models on page 3882.

<!-- page 3882 -->

If your cluster’s current and target firmware are supported, you may upgrade each member one by one without any need to disconnect the member.

Otherwise, the following steps are recommended to upgrade the firmware of FortiGates in an FGSP deployment. Follow these steps whether or not you have enabled standalone configuration synchronization.

This example FGSP deployment has two FortiGates, FGT-1 and FGT-2.

**To upgrade the firmware in an FGSP deployment:**

**1.** Switch all traffic to FGT-1: **a.** Configure the load balancer or router that distributes traffic between the FortiGates to send all traffic to FGT-1. **2.** Disconnect FGT-2 from the network. Make sure to also disconnect the interfaces that allow heartbeat and synchronization communication with FGT-1. This is to prevent FGT-2 from communicating with FGT-1. **3.** Upgrade the firmware on FGT-2. **4.** Reconnect the traffic interfaces on FGT-2, but not the interfaces used for heartbeat and synchronization communication with FGT-1. **5.** Switch all traffic to the newly upgraded FGT-2: **a.** Configure the load balancer or router that distributes traffic between the FortiGates to send all traffic to FGT-2. **6.** Upgrade the firmware on FGT-1 (while heartbeat and synchronization communication with FGT-2 remains disconnected). **7.** Reconnect the FGT-2 interfaces that allow heartbeat and synchronization communication between FGT-1 and FGT-2. **8.** Restore the original traffic distribution between FGT-1 and FGT-2: **a.** Configure the load balancer or router to distribute traffic to both FortiGates in the FGSP deployment.

### FGSP session synchronization between different FortiGate models or firmware versions

FGSP HA deployments are generally meant for interoperating between FortiGates with the same model and firmware version. However, situations may arise where individual members or FGCP clusters running over FGSP use different models or firmware versions. For example, to avoid downtime while upgrading the members, some FGSP members or clusters may be upgraded first and then re-join the FGSP peers after a successful upgrade. Or while performing maintenance, sessions may need to be offloaded to a temporary member or FGCP cluster of a different model.

Being able to perform FGSP session synchronization between members of different models or firmware versions is helpful to transition the traffic smoothly and causes minimal disruptions. This topic outlines requirements to be aware of before assessing whether FGSP session synchronization may work between members with different models or firmware versions.

### Different FortiGate models

The general guideline is to only use FortiGate models in a similar tier and family. Vastly different models have different performance and capabilities, which may not be compatible. The goal is for two models to have similar

<!-- page 3883 -->

capabilities so that data structures used in session synchronization will match, and are capable of delivering similar performance.

When considering FGSP session synchronization between two FortiGates, ensure that:

- The FortiGates use the same 32-bit kernel or 64-bit kernel.

- The FortiGates use the same type of CPU (such as ARM or x86).

- For network interfaces:

- The same type of physical interface should be used on each member.

- The physical interfaces should be capable of the same speeds.

- The device memory should be similar in size. If the FortiGates have vastly different memory sizes, their performance may be different if one device supports more sessions than the other.

- The configurations related to session tables should match. For example, the logical names used in firewall policies, IPsec interface names, VDOM names, firewall policy tables, and so on.

### Different firmware versions

When operating in FGSP, the firmware needs to have compatible data structures and session synchronization packet headers. The firmware is generally able to handle different data structures between old and new FortiOS sessions. Session synchronization packets are typically the same between versions.

Note the following exceptions and guidelines when assessing FGSP session synchronization compatibility between different firmware versions:

- FortiOS 7.0.2 added support for widening the HA virtual MAC address range. This change updated the session synchronization packet header structure.

- FortiGates running 7.0.2 or later, and FortiGates running 7.0.1 or earlier will not accept session synchronization packets from each other.

- If the traffic uses a new feature only available in a newer FortiOS version, it may not work when synchronized to an older FortiOS version.

- For example, PFCP (Packet Forwarding Control Protocol) support was added in 7.0.1, and a PFCP profile name was added to the sessions. When the sessions are synchronized to an older firmware version, the PFCP profile name will be lost and the sessions will not be able to handle the traffic as they would in 7.0.1.

- FortiOS 7.2.1 added `group-id` into the protocol header. This means that FortiGates running 7.2.1 and later cannot perform session synchronization with FortiGates running earlier versions.

### Session synchronization interfaces

Session synchronization between FGSP members uses an L3 connection over the peer IP by default.

Session synchronization between FGSP members uses an L2 connection when a session synchronization interface (`session-sync-dev`) is used. The synchronization process is also offloaded to the kernel.

FGSP is also compatible with FortiGate VRRP.

<!-- page 3884 -->

### Applying the session synchronization filter only between FGSP peers in an FGCP over FGSP topology

When the session synchronization filter is applied on FGSP, the filter will only affect sessions synchronized between the FGSP peers. When virtual clustering is used, sessions synchronized between each virtual cluster can also be synchronized to FGSP peers. All peers' `syncvd` must be in the same HA virtual cluster.

### Example

In this example, there is a simplified configuration where there is no router or load balancer performing balancing between the FGSP peers, but it demonstrates the following:

- When sessions pass through FGCP A-P Cluster 1, all sessions are synchronized between the FGT_A and FGT_B regardless of the session synchronization filter.

- Session synchronization between the FGSP peers (FGCP A-P Cluster 1 and 2) only occurs for the service specified in the filter, which is HTTP/80.

- The preceding behavior is applicable when virtual clustering is configured. This example focuses on vdom2, which belongs to vcluster2. FGT_A is the primary for vcluster2.

Each FGSP A-P cluster is connected on ha as the FGCP cluster heartbeat device. The FGSP peers are connected on mgmt over 10.1.1.1-2/24.

Virtual clustering between FGT_A and FGT_B:

<!-- page 3885 -->

| **Interface** | **FGT_A** | **FGT_B** | **FGT_C** | **FGT_D** |
|---|---|---|---|---|
| wan1 | 172.16.200.1/24 | 172.16.200.1/24 | 172.16.200.3/24 | 172.16.200.3/24 |
| port1 | 10.1.100.1/24 | 10.1.100.1/24 | 10.1.100.2/24 | 10.1.100.2/24 |
| mgmt | 10.1.1.1/24 | 10.1.1.1/24 | 10.1.1.2/24 | 10.1.1.2/24 |

| ha | FGCP cluster heartbeat device | FGCP cluster heartbeat device |
|---|---|---|

**To configure the HA clusters:**

**1.** Configure FGCP A-P Cluster 1 (use the same configuration for FGT_A and FGT_B):

```
config system ha
    set group-id 146
    set group-name "FGT_HA1"
    set mode a-p
    set password **********
    set hbdev "wan2" 100 "ha" 50
    set session-pickup enable
    set session-pickup-nat enable
    set vcluster-status enable
    config vcluster
        edit 1
            set override enable
            set priority 25
            set monitor "wan1" "port1"
            set vdom "root"
        next
        edit 2
            set override disable
            set priority 150
            set monitor "wan1"
            set vdom "vdom2" "vdom1"
        next
    end
end
```

**2.** Configure FGCP A-P Cluster 2 (use the same configuration for FGT_C and FGT_D):

<!-- page 3886 -->

```
config system ha
    set group-id 200
    set group-name "FGT_HA2"
    set mode a-p
    set password **********
    set hbdev "wan2" 100 "ha" 50
    set session-pickup enable
    set session-pickup-nat enable
    set vcluster-status enable
    config vcluster
        edit 1
            set override enable
            set priority 120
            set monitor "wan1" "port1"
            set vdom "root"
        next
        edit 2
            set override disable
            set priority 150
            set monitor "wan1"
            set vdom "vdom2" "vdom1"
        next
    end
end
```

**To configure the FGSP peers:**

**1.** Configure FGT_A:

```
config system standalone-cluster
    set standalone-group-id 1
    set group-member-id 1
    config cluster-peer
        edit 1
            set peervd "vdom2"
            set peerip 10.1.1.2
            set syncvd "vdom2"
            config session-sync-filter
                config custom-service
                    edit 1
                        set dst-port-range 80-80
                    next
                end
            end
        next
    end
end
```

The configuration is automatically synchronized to FGT_B. **2.** Configure FGT_C:

<!-- page 3887 -->

```
config system standalone-cluster
    set standalone-group-id 1
    set group-member-id 2
    config cluster-peer
        edit 1
            set peervd "vdom2"
            set peerip 10.1.1.1
            set syncvd "vdom2"
            config session-sync-filter
                config custom-service
                    edit 1
                        set dst-port-range 80-80
                    next
                end
            end
        next
    end
end
```

The configuration is automatically synchronized to FGT_D.

**To verify the configuration:**

**1.** Verify the FGSP peer information on Cluster 1:

```
FGT_A (global) # diagnose sys ha fgsp-zone
Local standalone-member-id: 1
FGSP peer_num = 1
        peer[1]: standalone-member-id=2, IP=10.1.1.2, vd=vdom2, prio=1
```

**2.** Verify the FGSP peer information on Cluster 2:

```
FGT_C (global) # diagnose sys ha fgsp-zone
Local standalone-member-id: 1
FGSP peer_num = 1
        peer[1]: standalone-member-id=1, IP=10.1.1.1, vd=vdom2, prio=1
```

**3.** Initiate two sessions, HTTP and SSH. **4.** Verify that the HTTP session is synchronized from Cluster 1 to Cluster 2. **a.** Verify the session list of vdom2 on FGT_A:

```
FGT_A (vdom2) # diagnose sys session list
session info: proto=6 proto_state=01 duration=693 expire=3593 timeout=3600 flags=00000000
socktype=0 sockport=0 av_idx=0 use=4
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=1:0 policy_dir=0 tunnel=/ vlan_cos=0/255
state=log may_dirty npu synced f00
statistic(bytes/packets/allow_err): org=87531/1678/1 reply=7413876/6043/1 tuples=2
tx speed(Bps/kbps): 134/1 rx speed(Bps/kbps): 11357/90
orgin->sink: org pre->post, reply pre->post dev=11->7/7->11 gwy=172.16.200.55/10.1.100.22
hook=post dir=org act=snat 10.1.100.22:44260->172.16.200.55:80(172.16.200.1:44260)
hook=pre dir=reply act=dnat 172.16.200.55:80->172.16.200.1:44260(10.1.100.22:44260)
pos/(before,after) 0/(0,0), 0/(0,0)
misc=0 policy_id=7 pol_uuid_idx=579 auth_info=0 chk_client_info=0 vd=2
serial=000a79df tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
npu_state=0x4000c00 ofld-O ofld-R
npu info: flag=0x81/0x81, offload=8/8, ips_offload=0/0, epid=66/70, ipid=70/66,
vlan=0x0000/0x0000
vlifid=70/66, vtag_in=0x0000/0x0000 in_npu=1/1, out_npu=1/1, fwd_en=0/0, qid=1/0
session info: proto=6 proto_state=01 duration=326 expire=3589 timeout=3600 flags=00000000
socktype=0 sockport=0 av_idx=0 use=4
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=1:0 policy_dir=0 tunnel=/ vlan_cos=0/255
state=log may_dirty npu synced f00
statistic(bytes/packets/allow_err): org=4721/41/1 reply=5681/36/1 tuples=2
tx speed(Bps/kbps): 14/0 rx speed(Bps/kbps): 17/0
orgin->sink: org pre->post, reply pre->post dev=11->7/7->11 gwy=172.16.200.55/10.1.100.22
hook=post dir=org act=snat 10.1.100.22:50234->172.16.200.55:22(172.16.200.1:50234)
hook=pre dir=reply act=dnat 172.16.200.55:22->172.16.200.1:50234(10.1.100.22:50234)
pos/(before,after) 0/(0,0), 0/(0,0)
misc=0 policy_id=7 pol_uuid_idx=579 auth_info=0 chk_client_info=0 vd=2
serial=000a7d90 tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
npu_state=0x4000c00 ofld-O ofld-R
npu info: flag=0x81/0x81, offload=8/8, ips_offload=0/0, epid=66/70, ipid=70/66,
vlan=0x0000/0x0000
vlifid=70/66, vtag_in=0x0000/0x0000 in_npu=1/1, out_npu=1/1, fwd_en=0/0, qid=6/6
total session 2
```

<!-- page 3888 -->
**b.** Verify the session list of vdom2 on FGT_B:

```
FGT_B (vdom2) # diagnose sys session list
session info: proto=6 proto_state=01 duration=736 expire=3100 timeout=3600 flags=00000000
socktype=0 sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=1:0 policy_dir=0 tunnel=/ vlan_cos=0/255
state=log dirty may_dirty npu f00 syn_ses
statistic(bytes/packets/allow_err): org=0/0/0 reply=0/0/0 tuples=2
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0
orgin->sink: org pre->post, reply pre->post dev=11->7/7->11 gwy=0.0.0.0/0.0.0.0
hook=post dir=org act=snat 10.1.100.22:44260->172.16.200.55:80(172.16.200.1:44260)
hook=pre dir=reply act=dnat 172.16.200.55:80->172.16.200.1:44260(10.1.100.22:44260)
pos/(before,after) 0/(0,0), 0/(0,0)
misc=0 policy_id=7 pol_uuid_idx=0 auth_info=0 chk_client_info=0 vd=2
serial=000a79df tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
npu_state=0x4000000
npu info: flag=0x00/0x00, offload=0/0, ips_offload=0/0, epid=0/0, ipid=0/0,
vlan=0x0000/0x0000
vlifid=0/0, vtag_in=0x0000/0x0000 in_npu=0/0, out_npu=0/0, fwd_en=0/0, qid=0/0
no_ofld_reason:
session info: proto=6 proto_state=01 duration=369 expire=3230 timeout=3600 flags=00000000
socktype=0 sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=1:0 policy_dir=0 tunnel=/ vlan_cos=0/255
state=log dirty may_dirty npu f00 syn_ses
statistic(bytes/packets/allow_err): org=0/0/0 reply=0/0/0 tuples=2
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0
orgin->sink: org pre->post, reply pre->post dev=11->7/7->11 gwy=0.0.0.0/0.0.0.0
hook=post dir=org act=snat 10.1.100.22:50234->172.16.200.55:22(172.16.200.1:50234)
hook=pre dir=reply act=dnat 172.16.200.55:22->172.16.200.1:50234(10.1.100.22:50234)
pos/(before,after) 0/(0,0), 0/(0,0)
misc=0 policy_id=7 pol_uuid_idx=0 auth_info=0 chk_client_info=0 vd=2
serial=000a7d90 tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
npu_state=0x4000000
npu info: flag=0x00/0x00, offload=0/0, ips_offload=0/0, epid=0/0, ipid=0/0,
vlan=0x0000/0x0000
vlifid=0/0, vtag_in=0x0000/0x0000 in_npu=0/0, out_npu=0/0, fwd_en=0/0, qid=0/0
no_ofld_reason:
total session 2
```

<!-- page 3889 -->
**c.** Verify the session list of vdom2 on FGT_C:

```
FGT_C (vdom2) # diagnose sys session filter dst 172.16.200.55
FGT_C (vdom2) # diagnose sys session filter src 10.1.100.22
FGT_C (vdom2) # diagnose sys session list
session info: proto=6 proto_state=01 duration=837 expire=2762 timeout=3600 flags=00000000
socktype=0 sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=1:0 policy_dir=0 tunnel=/ vlan_cos=0/255
state=log dirty may_dirty npu f00 syn_ses
statistic(bytes/packets/allow_err): org=0/0/0 reply=0/0/0 tuples=2
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0
orgin->sink: org pre->post, reply pre->post dev=11->7/7->11 gwy=0.0.0.0/0.0.0.0
hook=post dir=org act=snat 10.1.100.22:44260->172.16.200.55:80(172.16.200.1:44260)
hook=pre dir=reply act=dnat 172.16.200.55:80->172.16.200.1:44260(10.1.100.22:44260)
pos/(before,after) 0/(0,0), 0/(0,0)
misc=0 policy_id=7 pol_uuid_idx=0 auth_info=0 chk_client_info=0 vd=2
serial=000a79df tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
npu_state=0x4000000
npu info: flag=0x00/0x00, offload=0/0, ips_offload=0/0, epid=0/0, ipid=0/0,
vlan=0x0000/0x0000
vlifid=0/0, vtag_in=0x0000/0x0000 in_npu=0/0, out_npu=0/0, fwd_en=0/0, qid=0/0
no_ofld_reason:
total session 1
```

<!-- page 3890 -->
**d.** Verify the session list of vdom2 on FGT_D:

```
FGT-D (vdom2) # diagnose sys session filter dst 172.16.200.55
FGT-D (vdom2) # diagnose sys session filter src 10.1.100.22
FGT-D (vdom2) # diagnose sys session list
session info: proto=6 proto_state=01 duration=902 expire=2697 timeout=3600 flags=00000000
socktype=0 sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=1:0 policy_dir=0 tunnel=/ vlan_cos=0/255
state=log dirty may_dirty npu f00 syn_ses
statistic(bytes/packets/allow_err): org=0/0/0 reply=0/0/0 tuples=2
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0
orgin->sink: org pre->post, reply pre->post dev=11->7/7->11 gwy=0.0.0.0/0.0.0.0
hook=post dir=org act=snat 10.1.100.22:44260->172.16.200.55:80(172.16.200.1:44260)
hook=pre dir=reply act=dnat 172.16.200.55:80->172.16.200.1:44260(10.1.100.22:44260)
pos/(before,after) 0/(0,0), 0/(0,0)
misc=0 policy_id=7 pol_uuid_idx=0 auth_info=0 chk_client_info=0 vd=2
serial=000a79df tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
npu_state=0x4000000
npu info: flag=0x00/0x00, offload=0/0, ips_offload=0/0, epid=0/0, ipid=0/0,
vlan=0x0000/0x0000
vlifid=0/0, vtag_in=0x0000/0x0000 in_npu=0/0, out_npu=0/0, fwd_en=0/0, qid=0/0
no_ofld_reason:
total session 1
```

Session synchronization filters are designed to be configured symmetrically on all of the FGSP peers. In cases where the filters are configured asymmetrically, note the following differences:

- In an FGCP over FGSP topology, session filtering will be applied on the FGSP peer that has the filtering configured and is receiving the session synchronization.

- In an FGSP topology between standalone peers, the filtering will be applied on the FGSP peer that has the filtering configured and is sending out the session synchronization.

### FGSP static site-to-site IPsec VPN setup

When configuring static site-to-site IPsec VPN between FGSP FortiGates and a remote gateway, the FGSP peers must have the `passive-mode` setting enabled in the `vpn ipsec phase1-interface` configuration to function as an IPsec responder. This is a required configuration in this setup. If the FGSP peers act as initiators for tunnel setup when `passive-mode` is disabled and both FGSP peers initiate the tunnel with the same gateway

<!-- page 3891 -->

IP, the remote IPsec gateway will be unable to process this, and the tunnel negotiation will fail. Likewise, when a failover occurs in FGSP and a new peer begins to initiate tunnel traffic, the remote IPsec gateway will be unable to handle the traffic initiated from the new peer.

Enabling `passive-mode` ensures the FGSP peers only respond to tunnel initiations from the remote IPsec gateway and do not initiate tunnel negotiations. This way, the preceding situations will not occur.

For dynamic tunnel configuration examples on FGSP peers, see the following topics:

- FGSP per-tunnel failover for IPsec on page 3892

- FGCP over FGSP per-tunnel failover for IPsec on page 3898

- Allow IPsec DPD in FGSP members to support failovers on page 3908

### Example

In this example, the FGSP peer has a loopback interface (Lo1) configured with the same IP address (192.168.202.31/32). All other interface IP addresses are different between the peers.

**To configure IPsec on the FGSP peer FortiGates:**

**1.** Configure the phase 1 settings:

```
config vpn ipsec phase1-interface
    edit "IPsec"
        set type static
        set interface "port1"
        set ike-version 2
        set local-gw 192.168.202.31
        set net-device disable
        set proposal aes256-sha256
        set dhgrp 14
        set passive-mode enable
        set remote-gw 10.10.100.100
    next
end
```

**2.** Configure the phase 2 settings:

```
config vpn ipsec phase2-interface
    edit "IPSec"
        set phase1name "IPsec"
        set proposal aes256-sha256
        set dhgrp 14
    next
end
```

<!-- page 3892 -->
**To configure IPsec on the remote FortiGate:**

**1.** Configure the phase 1 settings:

```
config vpn ipsec phase1-interface
    edit "IPsec"
        set type static
        set interface "port1"
        set ike-version 2
        set net-device disable
        set proposal aes256-sha256
        set dhgrp 14
        set remote-gw 192.168.202.31
    next
end
```

**2.** Configure the phase 2 settings:

```
config vpn ipsec phase2-interface
    edit "IPSec"
        set phase1name "IPsec"
        set proposal aes256-sha256
        set dhgrp 14
    next
end
```

### FGSP per-tunnel failover for IPsec

During FGSP per-tunnel failover for IPsec, the same IPsec dialup server configured on each FGSP member may establish tunnels with dialup clients as the primary gateway. The IPsec SAs are synchronized to all other FGSP peers that have FGSP synchronization for IPsec enabled. Other FGSP members may establish a tunnel with other clients on the same dialup server and synchronize their SAs to other peers.

Upon the failure of the FGSP member that is the primary gateway for a tunnel, the upstream router will fail over the tunnel traffic to another FGSP member. The other FGSP member will move from standby to the primary gateway for that tunnel and continue to forward traffic.

```
config vpn ipsec phase1-interface
    edit <name>
        set fgsp-sync {enable | disable}
    next
end
```

<!-- page 3893 -->
### Example

In this example, the FGSP peers are connected on port4 over 172.31.1.1-4/24. Each peer has a loopback interface, lb1, with the same IP address. This loopback interface is used as the local gateway on each of the phase 1 connections to avoid each FGSP member having different IPs on port2. The DC Router uses ECMP to distribute traffic to each FGSP peer. It is assumed that the networking addresses are already configured properly.

| **Interface/setting** | **DC1_VM1** | **DC1_VM2** | **DC1_VM3** | **DC1_VM4** |
|---|---|---|---|---|
| port2 | 192.168.125.254/24 | 192.168.126.254/24 | 192.168.127.254/24 | 192.168.128.254/24 |
| port3 | 172.31.125.254/24 | 172.31.126.254/24 | 172.31.127.254/24 | 172.31.128.254/24 |
| port4 | 172.31.1.1/24 | 172.31.1.2/24 | 172.31.1.3/24 | 172.31.1.4/24 |
| lb1 | 192.168.202.31/32 | 192.168.202.31/32 | 192.168.202.31/32 | 192.168.202.31/32 |
| `fgsp-sync` | Enabled | Enabled | Enabled | Disabled |

Out of the four FGSP peers, DC1_VM1, DC1_VM2, and DC1_VM3 have `fgsp-sync` enabled in their IPsec phase 1 configurations. This allows the three FGSP members to synchronize IPsec SAs as clients establish dialup tunnels to them individually. DC1_VM4, which does not have `fgsp-sync` configured, will not participate in synchronizing IPsec SAs or establishing tunnels. The DC Router uses ECMP to route traffic to the destination 192.168.202.31 through each of the participating FGSP peers.

In a larger scale there may be many more IPsec dialup clients connecting, with each eligible FGSP peer being the primary gateway for a set of dialup tunnels, and is in standby for the rest of the tunnels. If an FGSP peer fails, traffic will fail over to other peers, and these peers will become primary gateways for the respective dialup tunnels.

**To configure the FGSP peers (DC1_VM1):**

The following steps are to configure DC1_VM1. The other peers have similar configurations based on the preceding table. In the `config vpn ipsec phase1-interface` settings, all peers should have the same local gateway external interface (192.168.202.31).

<!-- page 3894 -->

**1.** Configure the FGSP settings:

```
config system standalone-cluster
    set standalone-group-id 1
    set group-member-id 1
    config cluster-peer
        edit 1
            set peerip 172.31.1.2
        next
        edit 2
            set peerip 172.31.1.3
        next
        edit 3
            set peerip 172.31.1.4
        next
    end
end
```

**2.** Configure the VPN tunnel phase 1 settings:

```
config vpn ipsec phase1-interface
    edit "vpn1"
        set type dynamic
        set interface "port2"
        set ike-version 2
        set local-gw 192.168.202.31
        set keylife 90000
        set peertype one
        set net-device disable
        set proposal aes128-sha1
        set dpd on-idle
        set dhgrp 2
        set fgsp-sync enable
        set nattraversal disable
        set peerid "Nokia_Peer"
        set psksecret xxxxx
        set dpd-retryinterval 60
    next
end
```

**3.** Configure the VPN tunnel phase 2 settings:

```
config vpn ipsec phase2-interface
    edit "vpn1"
        set phase1name "vpn1"
        set proposal aes128-sha1
        set keylifeseconds 10800
    next
end
```

<!-- page 3895 -->
**To verify the configuration:**

**1.** Once the FGSP members establish peering with each other, verify the standalone peers on DC1_VM1:

```
DC1_VM1 # diagnose sys ha standalone-peers
Group=1, ID=1
Detected-peers=3
Kernel standalone-peers: num=3.
peer0: vfid=0, peerip:port = 172.31.1.2:708, standalone_id=2
        session-type: send=0, recv=0
         packet-type: send=0, recv=0
peer1: vfid=0, peerip:port = 172.31.1.3:708, standalone_id=3
        session-type: send=0, recv=0
         packet-type: send=0, recv=0
peer2: vfid=0, peerip:port = 172.31.1.4:708, standalone_id=4
        session-type: send=0, recv=0
         packet-type: send=0, recv=0
Kernel standalone dev_base:
        standalone_id=0:
        standalone_id=1:
                phyindex=0: mac=00:0c:29:22:00:6b, linkfail=1
                phyindex=1: mac=00:0c:29:22:00:75, linkfail=1
                phyindex=2: mac=00:0c:29:22:00:7f, linkfail=1
                phyindex=3: mac=00:0c:29:22:00:89, linkfail=1
                phyindex=4: mac=00:0c:29:22:00:93, linkfail=1
                phyindex=5: mac=00:0c:29:22:00:9d, linkfail=1
                phyindex=6: mac=00:0c:29:22:00:a7, linkfail=1
                phyindex=7: mac=00:0c:29:22:00:b1, linkfail=1
                phyindex=8: mac=00:0c:29:22:00:bb, linkfail=1
                phyindex=9: mac=00:0c:29:22:00:c5, linkfail=1
        standalone_id=2:
                phyindex=0: mac=00:0c:29:06:4e:d6, linkfail=1
                phyindex=1: mac=00:0c:29:06:4e:e0, linkfail=1
                phyindex=2: mac=00:0c:29:06:4e:ea, linkfail=1
                phyindex=3: mac=00:0c:29:06:4e:f4, linkfail=1
                phyindex=4: mac=00:0c:29:06:4e:fe, linkfail=1
                phyindex=5: mac=00:0c:29:06:4e:08, linkfail=1
                phyindex=6: mac=00:0c:29:06:4e:12, linkfail=1
                phyindex=7: mac=00:0c:29:06:4e:1c, linkfail=1
                phyindex=8: mac=00:0c:29:06:4e:26, linkfail=1
                phyindex=9: mac=00:0c:29:06:4e:30, linkfail=1
        standalone_id=3:
                phyindex=0: mac=00:0c:29:70:b9:6c, linkfail=1
                phyindex=1: mac=00:0c:29:70:b9:76, linkfail=1
                phyindex=2: mac=00:0c:29:70:b9:80, linkfail=1
                phyindex=3: mac=00:0c:29:70:b9:8a, linkfail=1
                phyindex=4: mac=00:0c:29:70:b9:94, linkfail=1
                phyindex=5: mac=00:0c:29:70:b9:9e, linkfail=1
                phyindex=6: mac=00:0c:29:70:b9:a8, linkfail=1
                phyindex=7: mac=00:0c:29:70:b9:b2, linkfail=1
                phyindex=8: mac=00:0c:29:70:b9:bc, linkfail=1
                phyindex=9: mac=00:0c:29:70:b9:c6, linkfail=1
        standalone_id=4:
                phyindex=0: mac=00:0c:29:5c:d3:23, linkfail=1
                phyindex=1: mac=00:0c:29:5c:d3:2d, linkfail=1
                phyindex=2: mac=00:0c:29:5c:d3:37, linkfail=1
                phyindex=3: mac=00:0c:29:5c:d3:41, linkfail=1
                phyindex=4: mac=00:0c:29:5c:d3:4b, linkfail=1
                phyindex=5: mac=00:0c:29:5c:d3:55, linkfail=1
                phyindex=6: mac=00:0c:29:5c:d3:5f, linkfail=1
                phyindex=7: mac=00:0c:29:5c:d3:69, linkfail=1
                phyindex=8: mac=00:0c:29:5c:d3:73, linkfail=1
                phyindex=9: mac=00:0c:29:5c:d3:7d, linkfail=1
        standalone_id=5:
        ...
        standalone_id=15:
```

<!-- page 3896 -->
**2.** Initiate a dialup tunnel connection from the IPsec Client 2 FortiGate (192.168.1.2). **3.** Verify the tunnel list for vpn1_1 on each peer. The output shows the bi-directional SAs for that particular tunnel are synchronized to all participating FGSP peers. **a.** DC1_VM1:

```
DC1_VM1 # diagnose vpn tunnel list name vpn1_1
list ipsec tunnel by names in vd 0
------------------------------------------------------
name=vpn1_1 ver=2 serial=a4 192.168.202.31:0->192.168.1.2:0 tun_id=192.168.1.2 tun_
id6=::10.0.0.15 dst_mtu=1500 dpd-link=on weight=1
bound_if=6 lgwy=static/1 tun=intf/0 mode=dial_inst/3 encap=none/8840 options[2288]=npu
rgwy-chg frag-rfc
                   run_state=0 role=sync-primary accept_traffic=1 overlay_id=0
parent=vpn1 index=1
proxyid_num=1 child_num=0 refcnt=6 ilast=6 olast=6 ad=/0
stat: rxp=0 txp=0 rxb=0 txb=0
dpd: mode=on-idle on=1 idle=60000ms retry=3 count=0 seqno=20
natt: mode=none draft=0 interval=0 remote_port=0
fec: egress=0 ingress=0
proxyid=vpn1 proto=0 sa=1 ref=2 serial=3 add-route
  src: 0:0.0.0.0-255.255.255.255:0
  dst: 0:10.10.1.0-10.10.1.255:0
  SA:
       ref=3 options=682 type=00 soft=0 mtu=1438 expire=10480/0B replaywin=2048
       seqno=1 esn=0 replaywin_lastseq=00000000 qat=0 rekey=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=10788/10800
  dec: spi=a575b631 esp=aes key=16 5de449f75c7d70258f4972506dd164e2
       ah=sha1 key=20 7e65d641be6bc52655619ff542c67c61713de523
  enc: spi=10aa45b0 esp=aes key=16 65ad3b4849386deb4f3028079a657257
       ah=sha1 key=20 b5f1e1c6786f69482b5d271347a69a0cbb83ed58
  dec:pkts/bytes=0/0, enc:pkts/bytes=0/0
  npu_flag=00 npu_rgwy=192.168.1.2 npu_lgwy=192.168.202.31 npu_selid=b2 dec_npuid=0 enc_
npuid=0
```

**b.** DC1_VM2:

<!-- page 3897 -->

```
DC1_VM2 # diagnose vpn tunnel list name vpn1_1
list ipsec tunnel by names in vd 0
------------------------------------------------------
name=vpn1_1 ver=2 serial=a3 192.168.202.31:0->192.168.1.2:0 tun_id=192.168.1.2 tun_
id6=::10.0.0.15 dst_mtu=0 dpd-link=on weight=1
bound_if=6 lgwy=static/1 tun=intf/0 mode=dial_inst/3 encap=none/8712 options[2208]=npu
frag-rfc
          run_state=0 role=standby accept_traffic=1 overlay_id=0
parent=vpn1 index=1
proxyid_num=1 child_num=0 refcnt=6 ilast=43063501 olast=43063501 ad=/0
stat: rxp=0 txp=0 rxb=0 txb=0
dpd: mode=on-idle on=1 idle=60000ms retry=3 count=0 seqno=0
natt: mode=none draft=0 interval=0 remote_port=0
fec: egress=0 ingress=0
proxyid=vpn1 proto=0 sa=1 ref=2 serial=3 add-route
  src: 0:0.0.0.0-255.255.255.255:0
  dst: 0:10.10.1.0-10.10.1.255:0
  SA:
       ref=3 options=682 type=00 soft=0 mtu=1280 expire=10466/0B replaywin=2048
       seqno=10000001 esn=0 replaywin_lastseq=00000000 qat=0 rekey=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=10788/10800
  dec: spi=a575b631 esp=aes key=16 5de449f75c7d70258f4972506dd164e2
       ah=sha1 key=20 7e65d641be6bc52655619ff542c67c61713de523
  enc: spi=10aa45b0 esp=aes key=16 65ad3b4849386deb4f3028079a657257
       ah=sha1 key=20 b5f1e1c6786f69482b5d271347a69a0cbb83ed58
  dec:pkts/bytes=0/0, enc:pkts/bytes=0/0
  npu_flag=00 npu_rgwy=192.168.1.2 npu_lgwy=192.168.202.31 npu_selid=ab dec_npuid=0 enc_
npuid=0
```

**c.** DC1_VM3:

```
DC1_VM3 # diagnose vpn tunnel list name vpn1_1
list ipsec tunnel by names in vd 0
------------------------------------------------------
name=vpn1_1 ver=2 serial=ac 192.168.202.31:0->192.168.1.2:0 tun_id=192.168.1.2 tun_
id6=::10.0.0.15 dst_mtu=0 dpd-link=on weight=1
bound_if=6 lgwy=static/1 tun=intf/0 mode=dial_inst/3 encap=none/8712 options[2208]=npu
frag-rfc
          run_state=0 role=standby accept_traffic=1 overlay_id=0
parent=vpn1 index=1
proxyid_num=1 child_num=0 refcnt=6 ilast=43063499 olast=43063499 ad=/0
stat: rxp=0 txp=0 rxb=0 txb=0
dpd: mode=on-idle on=1 idle=60000ms retry=3 count=0 seqno=0
natt: mode=none draft=0 interval=0 remote_port=0
fec: egress=0 ingress=0
proxyid=vpn1 proto=0 sa=1 ref=2 serial=2 add-route
  src: 0:0.0.0.0-255.255.255.255:0
  dst: 0:10.10.1.0-10.10.1.255:0
  SA:
       ref=3 options=682 type=00 soft=0 mtu=1280 expire=10462/0B replaywin=2048
       seqno=10000001 esn=0 replaywin_lastseq=00000000 qat=0 rekey=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=10788/10800
  dec: spi=a575b631 esp=aes key=16 5de449f75c7d70258f4972506dd164e2
       ah=sha1 key=20 7e65d641be6bc52655619ff542c67c61713de523
  enc: spi=10aa45b0 esp=aes key=16 65ad3b4849386deb4f3028079a657257
       ah=sha1 key=20 b5f1e1c6786f69482b5d271347a69a0cbb83ed58
  dec:pkts/bytes=0/0, enc:pkts/bytes=0/0
  npu_flag=00 npu_rgwy=192.168.1.2 npu_lgwy=192.168.202.31 npu_selid=b4 dec_npuid=0 enc_
npuid=0
```

<!-- page 3898 -->
**d.** DC1_VM4:

```
DC1_VM4 # diagnose vpn tunnel list name vpn1_1
list ipsec tunnel by names in vd 0
```

The IPsec tunnel `role=sync-primary`on DC1_VM1 indicates that the IPsec tunnel was established on the FortiGate and traffic is being forwarded. On DC1_VM2 and DC1_VM3, the IPsec tunnel `role=standby` indicates that they are synchronized from the FGSP peer and are in standby for traffic forwarding. The IPsec SAs do not synchronize to DC1_VM4 because `fgsp-sync` is disabled. **4.** When a failure occurs on DC1_VM1, the tunnel traffic will fail over to either DC1_VM2 or DC1_VM3. Its tunnel role will become `role=sync-primary`.

### FGCP over FGSP per-tunnel failover for IPsec

For additional redundancy, an FGCP cluster on one site may form FGSP peering with FGCP clusters on other sites. The FGCP over FGSP peers can still synchronize IPsec SAs and act as the primary gateway for individual tunnels for the same dialup servers. When failover happens within an FGCP cluster, tunnel traffic will failover to the other FGCP cluster member. When an FGCP cluster fails, tunnel traffic will failover to the other FGSP peer.

### Example

In this example, each FGCP A-P cluster is connected on port4 as the heartbeat interface. The FGSP peers are connected on port5 over 172.31.2.1-2/24. Each FGSP peer and FGCP cluster has a loopback interface, lb1, with the same IP address. This loopback interface is used as the local gateway on each of the phase 1 connections to avoid each FGSP member having different IPs on port2. The DC Router uses ECMP to distribute traffic to each FGSP peer. It is assumed that the networking addresses are already configured properly.

<!-- page 3899 -->

| **Interface/setting** | **DC2_VM1** | **DC2_VM2** | **DC2_VM3** | **DC2_VM4** |
|---|---|---|---|---|
| port2 | 192.168.129.254/24 | 192.168.129.254/24 | 192.168.130.254/24 | 192.168.130.254/24 |
| port3 | 172.31.129.254/24 | 172.31.129.254/24 | 172.31.130.254/24 | 172.31.130.254/24 |
| port4 | FGCP HA heartbeat interface | FGCP HA heartbeat interface | FGCP HA heartbeat interface | FGCP HA heartbeat interface |
| port5 | 172.31.2.1/24 | 172.31.2.1/24 | 172.31.2.2/24 | 172.31.2.2/24 |
| lb1 | 192.168.202.35/32 | 192.168.202.35/32 | 192.168.202.35/32 | 192.168.205.35/32 |
| `fgsp-sync` | Enabled | Enabled | Enabled | Enabled |

There are two pairs of FGCP A-P HA clusters that form FGSP peering with each other. This is a typical FGCP over FGSP configuration used in large enterprises and service provider environments where high redundancy is needed. Each cluster uses the same loopback address for the local gateway. The DC Router uses ECMP to route traffic to the destination 192.168.202.31 through each of the participating FGSP peers.

In a larger scale there may be many more members in the FGCP clusters, more FGSP peers, and more IPsec dialup clients connecting. Each eligible FGSP peer will be the primary gateway for a set of dialup tunnels, and is in standby for the rest of the tunnels. When the FGCP cluster is configured in A-P mode, the tunnels will be established on the primary unit and synchronized to the standby unit.

The following configurations and example demonstrates PC1 initiating traffic to the Server. First, a dialup tunnel is formed between FortiGate IPsec Client 1 and DC2_VM1, which allows traffic to go through. IPsec SAs are synchronized to the FGCP standby unit, and to the FGSP peer. Upon failure of DC2_VM1, DC2_VM2 takes over as the primary of the HA cluster, and assumes the primary role for the failover tunnels.

If both DC2_VM1 and DC2_VM2 fail, the tunnels that were formed on this FGSP peer will now be re-routed to the other FGSP peer. The primary FGCP cluster member, DC2_VM3, will now pick up the tunnel traffic and assume the primary role for the failover tunnels.

**To configure the HA clusters:**

**1.** Configure FGCP A-P Cluster 1 (use the same configuration for DC2_VM1 and DC2_VM2):

```
config system ha
    set group-id 1
    set group-name "DC2_VM12"
    set mode a-p
    set password ********
    set hbdev "port4" 50
    set session-pickup enable
    set upgrade-mode simultaneous
    set override disable
    set priority 100
end
```

**2.** Configure FGCP A-P Cluster 2 (use the same configuration for DC2_VM3 and DC2_VM4):

```
config system ha
    set group-id 2
    set group-name "DC2_VM34"
    set mode a-p
    set password ********
    set hbdev "port4" 50
    set session-pickup enable
    set upgrade-mode simultaneou
    set override disable
    set priority 100
end
```

<!-- page 3900 -->
**To configure the FGSP peers:**

**1.** Configure DC2_VM1:

```
config system standalone-cluster
    set standalone-group-id 2
    set group-member-id 1
    config cluster-peer
        edit 1
            set peerip 172.31.2.2
        next
    end
end
```

The configuration is automatically synchronized to DC2_VM2. **2.** Configure DC2_VM3:

```
config system standalone-cluster
    set standalone-group-id 2
    set group-member-id 2
    config cluster-peer
        edit 1
            set peerip 172.31.2.1
        next
    end
end
```

The configuration is automatically synchronized to DC2_VM4. **3.** To configure the IPsec VPN settings (use the same configuration for DC2_VM1 and DC2_VM3). **a.** Configure the VPN tunnel phase 1 settings:

```
config vpn ipsec phase1-interface
    edit "vpn1"
        set type dynamic
        set interface "port2"
        set ike-version 2
        set local-gw 192.168.202.35
        set keylife 90000
        set peertype one
        set net-device disable
        set proposal aes128-sha1
        set add-route disable
        set dpd on-idle
        set dhgrp 2
        set fgsp-sync enable
        set nattraversal disable
        set peerid "Nokia_Peer"
        set psksecret ********
        set dpd-retryinterval 60
    next
end
```

<!-- page 3901 -->
**b.** Configure the VPN tunnel phase 2 settings:

```
config vpn ipsec phase2-interface
    edit "vpn1"
        set phase1name "vpn1"
        set proposal aes128-sha1
        set keylifeseconds 10800
    next
end
```

**To verify the configuration:**

**1.** The FGCP HA cluster and the FGSP peering have formed. Verify the respective HA statuses. **a.** Verify the FGCP cluster status on DC2_VM1:

```
DC2_VM1 # diagnose sys ha status
HA information
Statistics
        traffic.local = s:0 p:439253 b:89121494
        traffic.total = s:0 p:440309 b:89242174
        activity.ha_id_changes = 2
        activity.fdb  = c:0 q:0
Model=80006, Mode=2 Group=1 Debug=0
nvcluster=1, ses_pickup=1, delay=0
[Debug_Zone HA information]
HA group member information: is_manage_primary=1.
FGVM02TM22000002:
                       Primary, serialno_prio=0, usr_priority=100, hostname=DC2_VM2
FGVM02TM22000001:
                     Secondary, serialno_prio=1, usr_priority=200, hostname=DC2_VM1
[Kernel HA information]
vcluster 1, state=work, primary_ip=169.254.0.1, primary_id=0
FGVM02TM22000002:
                       Primary, ha_prio/o_ha_prio=0/0
FGVM02TM22000001:
                     Secondary, ha_prio/o_ha_prio=1/1
```

**b.** Verify the FGSP peering status on DC2_VM1:

```
DC2_VM1 # diagnose sys ha standalone-peers
Group=2, ID=1
Detected-peers=1
Kernel standalone-peers: num=1.
peer0: vfid=0, peerip:port = 172.31.2.2:708, standalone_id=2
        session-type: send=3, recv=4
         packet-type: send=0, recv=0
Kernel standalone dev_base:
        standalone_id=0:
        standalone_id=1:
                phyindex=0: mac=00:0c:29:fc:a3:17, linkfail=1
                phyindex=1: mac=00:0c:29:fc:a3:21, linkfail=1
                phyindex=2: mac=00:0c:29:fc:a3:2b, linkfail=1
                phyindex=3: mac=00:0c:29:fc:a3:35, linkfail=1
                phyindex=4: mac=00:0c:29:fc:a3:3f, linkfail=1
                phyindex=5: mac=00:0c:29:fc:a3:49, linkfail=1
                phyindex=6: mac=00:0c:29:fc:a3:53, linkfail=1
                phyindex=7: mac=00:0c:29:fc:a3:5d, linkfail=1
                phyindex=8: mac=00:0c:29:fc:a3:67, linkfail=1
                phyindex=9: mac=00:0c:29:fc:a3:71, linkfail=1
        standalone_id=2:
                phyindex=0: mac=00:09:0f:09:02:00, linkfail=1
                phyindex=1: mac=00:09:0f:09:02:01, linkfail=1
                phyindex=2: mac=00:09:0f:09:02:02, linkfail=1
                phyindex=3: mac=00:09:0f:09:02:03, linkfail=1
                phyindex=4: mac=00:09:0f:09:02:04, linkfail=1
                phyindex=5: mac=00:09:0f:09:02:05, linkfail=1
                phyindex=6: mac=00:09:0f:09:02:06, linkfail=1
                phyindex=7: mac=00:09:0f:09:02:07, linkfail=1
                phyindex=8: mac=00:09:0f:09:02:08, linkfail=1
                phyindex=9: mac=00:09:0f:09:02:09, linkfail=1
        standalone_id=3:
        ...
        standalone_id=15:
```

<!-- page 3902 -->
**c.** Verify the FGCP cluster status on DC2_VM3:

```
  DC2_VM3 # diagnose sys ha status
  HA information
  Statistics
         traffic.local = s:0 p:443999 b:89037989
         traffic.total = s:0 p:445048 b:89157373
         activity.ha_id_changes = 2
         activity.fdb  = c:0 q:0
  Model=80006, Mode=2 Group=2 Debug=0
  nvcluster=1, ses_pickup=1, delay=0
  [Debug_Zone HA information]
  HA group member information: is_manage_primary=1.
  FGVM02TM22000004:
                        Primary, serialno_prio=0, usr_priority=100, hostname=DC2_VM4
  FGVM02TM22000003:
                      Secondary, serialno_prio=1, usr_priority=200, hostname=DC2_VM3
  [Kernel HA information]
  vcluster 1, state=work, primary_ip=169.254.0.1, primary_id=0
FGVM02TM22000004:
                       Primary, ha_prio/o_ha_prio=0/0
FGVM02TM22000003:
                     Secondary, ha_prio/o_ha_prio=1/1
```

<!-- page 3903 -->
**d.** Verify the FGSP peering status on DC2_VM3:

```
DC2_VM3 # diagnose sys ha standalone-peers
Group=2, ID=2
Detected-peers=1
Kernel standalone-peers: num=1.
peer0: vfid=0, peerip:port = 172.31.2.1:708, standalone_id=1
        session-type: send=2, recv=6
         packet-type: send=0, recv=0
Kernel standalone dev_base:
        standalone_id=0:
        standalone_id=1:
                phyindex=0: mac=00:09:0f:09:01:00, linkfail=1
                phyindex=1: mac=00:09:0f:09:01:01, linkfail=1
                phyindex=2: mac=00:09:0f:09:01:02, linkfail=1
                phyindex=3: mac=00:09:0f:09:01:03, linkfail=1
                phyindex=4: mac=00:09:0f:09:01:04, linkfail=1
                phyindex=5: mac=00:09:0f:09:01:05, linkfail=1
                phyindex=6: mac=00:09:0f:09:01:06, linkfail=1
                phyindex=7: mac=00:09:0f:09:01:07, linkfail=1
                phyindex=8: mac=00:09:0f:09:01:08, linkfail=1
                phyindex=9: mac=00:09:0f:09:01:09, linkfail=1
        standalone_id=2:
                phyindex=0: mac=00:0c:29:bb:77:af, linkfail=1
                phyindex=1: mac=00:0c:29:bb:77:b9, linkfail=1
                phyindex=2: mac=00:0c:29:bb:77:c3, linkfail=1
                phyindex=3: mac=00:0c:29:bb:77:cd, linkfail=1
                phyindex=4: mac=00:0c:29:bb:77:d7, linkfail=1
                phyindex=5: mac=00:0c:29:bb:77:e1, linkfail=1
                phyindex=6: mac=00:0c:29:bb:77:eb, linkfail=1
                phyindex=7: mac=00:0c:29:bb:77:f5, linkfail=1
                phyindex=8: mac=00:0c:29:bb:77:ff, linkfail=1
                phyindex=9: mac=00:0c:29:bb:77:09, linkfail=1
        standalone_id=3:
        ...
        standalone_id=15:
```

**2.** Initiate traffic from PC1 to the Server. This initiates a tunnel from the IPsec Client 1 FortiGate to DC2_VM1. **3.** Verify the tunnel list for vpn1_1 on each peer. **a.** DC2_VM1:

```
DC2_VM1 # diagnose vpn tunnel list
list all ipsec tunnel in vd 0
------------------------------------------------------
name=vpn1_1 ver=2 serial=4 192.168.202.35:0->192.168.7.2:0 tun_id=192.168.7.2 tun_
id6=::10.0.0.4 dst_mtu=1500 dpd-link=on weight=1
bound_if=6 lgwy=static/1 tun=intf/0 mode=dial_inst/3 encap=none/8840 options[2288]=npu
rgwy-chg frag-rfc  run_state=0 role=sync-primary accept_traffic=1 overlay_id=0
parent=vpn1 index=1
proxyid_num=1 child_num=0 refcnt=5 ilast=41 olast=41 ad=/0
stat: rxp=0 txp=0 rxb=0 txb=0
dpd: mode=on-idle on=1 idle=60000ms retry=3 count=0 seqno=156
natt: mode=none draft=0 interval=0 remote_port=0
fec: egress=0 ingress=0
proxyid=vpn1 proto=0 sa=1 ref=2 serial=1
  src: 0:0.0.0.0-255.255.255.255:0
  dst: 0:10.10.1.0-10.10.1.255:0
  SA:  ref=3 options=602 type=00 soft=0 mtu=1438 expire=1424/0B replaywin=2048
       seqno=1 esn=0 replaywin_lastseq=00000000 qat=0 rekey=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=10791/10800
  dec: spi=37f426a1 esp=aes key=16 3671c9303b6295fc73b11765811bdf96
       ah=sha1 key=20 41b98cb541dc9c76311ddec4b23584ee35d31915
  enc: spi=10aa4d3a esp=aes key=16 cc8529ee16de6e4ac42b0ce506d7cdd1
       ah=sha1 key=20 0c2d9edd0fdbe45942cf718ac2ebb4d59c2760c6
  dec:pkts/bytes=0/0, enc:pkts/bytes=0/0
  npu_flag=00 npu_rgwy=192.168.7.2 npu_lgwy=192.168.202.35 npu_selid=1c dec_npuid=0 enc_
npuid=0
```

<!-- page 3904 -->
**b.** DC2_VM2:

```
DC2_VM2 # diagnose vpn tunnel list
list all ipsec tunnel in vd 0
------------------------------------------------------
name=vpn1_1 ver=2 serial=4 192.168.202.35:0->192.168.7.2:0 tun_id=192.168.7.2 tun_
id6=::10.0.0.4 dst_mtu=0 dpd-link=on weight=1
bound_if=6 lgwy=static/1 tun=intf/0 mode=dial_inst/3 encap=none/8712 options[2208]=npu
frag-rfc  run_state=0 role=standby accept_traffic=1 overlay_id=0
parent=vpn1 index=1
proxyid_num=1 child_num=0 refcnt=5 ilast=42975898 olast=42975898 ad=/0
stat: rxp=0 txp=0 rxb=0 txb=0
dpd: mode=on-idle on=1 idle=60000ms retry=3 count=0 seqno=0
natt: mode=none draft=0 interval=0 remote_port=0
fec: egress=0 ingress=0
proxyid=vpn1 proto=0 sa=1 ref=2 serial=1
  src: 0:0.0.0.0-255.255.255.255:0
  dst: 0:10.10.1.0-10.10.1.255:0
  SA:  ref=3 options=602 type=00 soft=0 mtu=1280 expire=1325/0B replaywin=2048
       seqno=10000001 esn=0 replaywin_lastseq=00000000 qat=0 rekey=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=10791/10800
  dec: spi=37f426a1 esp=aes key=16 3671c9303b6295fc73b11765811bdf96
       ah=sha1 key=20 41b98cb541dc9c76311ddec4b23584ee35d31915
  enc: spi=10aa4d3a esp=aes key=16 cc8529ee16de6e4ac42b0ce506d7cdd1
       ah=sha1 key=20 0c2d9edd0fdbe45942cf718ac2ebb4d59c2760c6
  dec:pkts/bytes=0/0, enc:pkts/bytes=0/0
  npu_flag=00 npu_rgwy=192.168.7.2 npu_lgwy=192.168.202.35 npu_selid=1c dec_npuid=0 enc_
npuid=0
```

**c.** DC2_VM3:

<!-- page 3905 -->

```
DC2_VM3 # diagnose vpn tunnel list
list all ipsec tunnel in vd 0
------------------------------------------------------
name=vpn1_1 ver=2 serial=4 192.168.202.35:0->192.168.7.2:0 tun_id=192.168.7.2 tun_
id6=::10.0.0.4 dst_mtu=0 dpd-link=on weight=1
bound_if=6 lgwy=static/1 tun=intf/0 mode=dial_inst/3 encap=none/8712 options[2208]=npu
frag-rfc  run_state=0 role=standby accept_traffic=1 overlay_id=0
parent=vpn1 index=1
proxyid_num=1 child_num=0 refcnt=5 ilast=42975982 olast=42975982 ad=/0
stat: rxp=0 txp=0 rxb=0 txb=0
dpd: mode=on-idle on=1 idle=60000ms retry=3 count=0 seqno=0
natt: mode=none draft=0 interval=0 remote_port=0
fec: egress=0 ingress=0
proxyid=vpn1 proto=0 sa=1 ref=2 serial=1
  src: 0:0.0.0.0-255.255.255.255:0
  dst: 0:10.10.1.0-10.10.1.255:0
  SA:  ref=3 options=602 type=00 soft=0 mtu=1280 expire=1215/0B replaywin=2048
       seqno=10000001 esn=0 replaywin_lastseq=00000000 qat=0 rekey=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=10791/10800
  dec: spi=37f426a1 esp=aes key=16 3671c9303b6295fc73b11765811bdf96
       ah=sha1 key=20 41b98cb541dc9c76311ddec4b23584ee35d31915
  enc: spi=10aa4d3a esp=aes key=16 cc8529ee16de6e4ac42b0ce506d7cdd1
       ah=sha1 key=20 0c2d9edd0fdbe45942cf718ac2ebb4d59c2760c6
  dec:pkts/bytes=0/0, enc:pkts/bytes=0/0
  npu_flag=00 npu_rgwy=192.168.7.2 npu_lgwy=192.168.202.35 npu_selid=1c dec_npuid=0 enc_
npuid=0
```

**d.** DC2_VM4:

```
DC2_VM4 # diagnose vpn  tunnel list
list all ipsec tunnel in vd 0
------------------------------------------------------
name=vpn1_1 ver=2 serial=4 192.168.202.35:0->192.168.7.2:0 tun_id=192.168.7.2 tun_
id6=::10.0.0.4 dst_mtu=0 dpd-link=on weight=1
bound_if=6 lgwy=static/1 tun=intf/0 mode=dial_inst/3 encap=none/8712 options[2208]=npu
frag-rfc  run_state=0 role=standby accept_traffic=1 overlay_id=0
parent=vpn1 index=1
proxyid_num=1 child_num=0 refcnt=5 ilast=42975768 olast=42975768 ad=/0
stat: rxp=0 txp=0 rxb=0 txb=0
dpd: mode=on-idle on=1 idle=60000ms retry=3 count=0 seqno=0
natt: mode=none draft=0 interval=0 remote_port=0
fec: egress=0 ingress=0
proxyid=vpn1 proto=0 sa=1 ref=2 serial=1
  src: 0:0.0.0.0-255.255.255.255:0
  dst: 0:10.10.1.0-10.10.1.255:0
  SA:  ref=3 options=602 type=00 soft=0 mtu=1280 expire=1433/0B replaywin=2048
       seqno=10000001 esn=0 replaywin_lastseq=00000000 qat=0 rekey=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=10791/10800
  dec: spi=37f426a1 esp=aes key=16 3671c9303b6295fc73b11765811bdf96
       ah=sha1 key=20 41b98cb541dc9c76311ddec4b23584ee35d31915
  enc: spi=10aa4d3a esp=aes key=16 cc8529ee16de6e4ac42b0ce506d7cdd1
       ah=sha1 key=20 0c2d9edd0fdbe45942cf718ac2ebb4d59c2760c6
  dec:pkts/bytes=0/0, enc:pkts/bytes=0/0
  npu_flag=00 npu_rgwy=192.168.7.2 npu_lgwy=192.168.202.35 npu_selid=1c dec_npuid=0 enc_
npuid=0
```

<!-- page 3906 -->
The IPsec tunnel `role=sync-primary`on DC2_VM1 indicates that it is being used to carry IPsec traffic. On DC2_VM2, DC2_VM3, and DC2_VM4, the IPsec tunnel `role=standby` indicates that they are in standby for traffic forwarding.

**To test failover scenarios:**

**1.** Verify the sniffer trace on DC2_VM1 before FGCP HA failover:

```
DC2_VM1 # diagnose sniffer packet any icmp 4
Using Original Sniffing Mode
interfaces=[any]
filters=[icmp]
0.171753 vpn1 in 10.10.1.2 -> 10.10.101.2: icmp: echo request
0.171763 port3 out 10.10.1.2 -> 10.10.101.2: icmp: echo request
0.171941 port3 in 10.10.101.2 -> 10.10.1.2: icmp: echo reply
0.171947 vpn1 out 10.10.101.2 -> 10.10.1.2: icmp: echo reply
```

Traffic passes through DC2_VM1. **2.** Reboot the primary FortiGate, DC2_VM1. **3.** Verify the sniffer trace on DC2_VM2 after FGCP HA failover:

```
DC2_VM2 # diagnose sniffer packet any icmp 4
Using Original Sniffing Mode
interfaces=[any]
filters=[icmp]
0.111107 vpn1 in 10.10.1.2 -> 10.10.101.2: icmp: echo request
0.111118 port3 out 10.10.1.2 -> 10.10.101.2: icmp: echo request
0.111293 port3 in 10.10.101.2 -> 10.10.1.2: icmp: echo reply
0.111298 vpn1 out 10.10.101.2 -> 10.10.1.2: icmp: echo reply
^C
16 packets received by filter
0 packets dropped by kernel
```

Traffic passes through DC2_VM2. **4.** Verify the tunnel list for vpn1_1 on DC2_VM2:

```
DC2_VM2 # diagnose vpn tunnel list
list all ipsec tunnel in vd 0
------------------------------------------------------
name=vpn1_1 ver=2 serial=4 192.168.202.35:0->192.168.7.2:0 tun_id=192.168.7.2 tun_
id6=::10.0.0.4 dst_mtu=1500 dpd-link=on weight=1
bound_if=6 lgwy=static/1 tun=intf/0 mode=dial_inst/3 encap=none/8840 options[2288]=npu rgwy-
chg frag-rfc  run_state=0 role=sync-primary accept_traffic=1 overlay_id=0
parent=vpn1 index=1
proxyid_num=1 child_num=0 refcnt=5 ilast=0 olast=0 ad=/0
stat: rxp=58 txp=31 rxb=4872 txb=2604
dpd: mode=on-idle on=1 idle=60000ms retry=3 count=0 seqno=169
natt: mode=none draft=0 interval=0 remote_port=0
fec: egress=0 ingress=0
proxyid=vpn1 proto=0 sa=1 ref=3 serial=3
  src: 0:0.0.0.0-255.255.255.255:0
  dst: 0:10.10.1.0-10.10.1.255:0
  SA:  ref=3 options=602 type=00 soft=0 mtu=1438 expire=10730/0B replaywin=2048
       seqno=20 esn=0 replaywin_lastseq=0000003b qat=0 rekey=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=10790/10800
  dec: spi=37f426c1 esp=aes key=16 ef61b49078b6ab3e00a4d3a048d779f5
       ah=sha1 key=20 ee2e8de9c522d89b6481c37faa73a7bb54163645
  enc: spi=10aa4d58 esp=aes key=16 4cb95f12657ca8e269b9f8a25f9b19c1
       ah=sha1 key=20 326744c4e5b4a0758397725464593d94ba9390dc
  dec:pkts/bytes=116/9744, enc:pkts/bytes=62/7316
  npu_flag=00 npu_rgwy=192.168.7.2 npu_lgwy=192.168.202.35 npu_selid=1e dec_npuid=0 enc_
npuid=0
```

<!-- page 3907 -->
The role has changed to `role=sync-primary`. **5.** Shut down DC2_VM1 and the DC2_VM2 IPsec uplink interface. **6.** Verify the sniffer trace on DC2_VM3. As expected, traffic now passes through DC2_VM3:

```
DC2_VM3 # diagnose sniffer packet any icmp 4
Using Original Sniffing Mode
interfaces=[any]
filters=[icmp]
0.165088 vpn1 in 10.10.1.2 -> 10.10.101.2: icmp: echo request
0.165102 port3 out 10.10.1.2 -> 10.10.101.2: icmp: echo request
0.165294 port3 in 10.10.101.2 -> 10.10.1.2: icmp: echo reply
0.165301 vpn1 out 10.10.101.2 -> 10.10.1.2: icmp: echo reply
^C
14 packets received by filter
0 packets dropped by kernel
```

**7.** Verify the tunnel list for vpn1_1 on DC2_VM3:

```
DC2_VM3 # diagnose vpn tunnel list
list all ipsec tunnel in vd 0
------------------------------------------------------
name=vpn1_1 ver=2 serial=4 192.168.202.35:0->192.168.7.2:0 tun_id=192.168.7.2 tun_
id6=::10.0.0.4 dst_mtu=1500 dpd-link=on weight=1
bound_if=6 lgwy=static/1 tun=intf/0 mode=dial_inst/3 encap=none/8712 options[2208]=npu frag-
rfc  run_state=0 role=sync-primary accept_traffic=1 overlay_id=0
parent=vpn1 index=1
proxyid_num=1 child_num=0 refcnt=5 ilast=0 olast=0 ad=/0
stat: rxp=53 txp=53 rxb=4452 txb=4452
dpd: mode=on-idle on=1 idle=60000ms retry=3 count=0 seqno=0
natt: mode=none draft=0 interval=0 remote_port=0
fec: egress=0 ingress=0
proxyid=vpn1 proto=0 sa=1 ref=3 serial=3
  src: 0:0.0.0.0-255.255.255.255:0
  dst: 0:10.10.1.0-10.10.1.255:0
  SA:  ref=3 options=602 type=00 soft=0 mtu=1438 expire=10347/0B replaywin=2048
       seqno=10000155 esn=0 replaywin_lastseq=000001b0 qat=0 rekey=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=10790/10800
  dec: spi=37f426c1 esp=aes key=16 ef61b49078b6ab3e00a4d3a048d779f5
       ah=sha1 key=20 ee2e8de9c522d89b6481c37faa73a7bb54163645
  enc: spi=10aa4d58 esp=aes key=16 4cb95f12657ca8e269b9f8a25f9b19c1
       ah=sha1 key=20 326744c4e5b4a0758397725464593d94ba9390dc
  dec:pkts/bytes=88/7392, enc:pkts/bytes=88/10384
  npu_flag=00 npu_rgwy=192.168.7.2 npu_lgwy=192.168.202.35 npu_selid=1e dec_npuid=0 enc_
npuid=0
```

<!-- page 3908 -->
The role has changed to `role=sync-primary`.

### Allow IPsec DPD in FGSP members to support failovers

In conjunction with support for FGSP per-tunnel failover for IPsec on page 3892, configuring DPD (dead peer detection) on an FGSP member is permitted. This allows a failed FGSP member to send out DPD probes during failover to detect unreachable remote peers and to flush the corresponding tunnels.

### Example

In this example, using the same configuration as in FGSP per-tunnel failover for IPsec on page 3892, a tunnel can be established from one of the remote IPsec clients to one of the FGSP members (DC1_VM1). DPD can be set to `on-idle`, with a configured `dpd-retryinterval` of 60 seconds. When a client disappears, whether it is due to remote client failures or server-side routing failures, the FGSP member or gateway (DC1_VM1) will send out DPD probes for detection. Once the three iterations are complete and no responses are detected, the FGSP member will flush the tunnel and remove any routing to that peer.

| **Interface/setting** | **DC1_VM1** | **DC1_VM2** | **DC1_VM3** | **DC1_VM4** |
|---|---|---|---|---|
| port2 | 192.168.125.254/24 | 192.168.126.254/24 | 192.168.127.254/24 | 192.168.128.254/24 |
| **Interface/setting** | **DC1_VM1** | **DC1_VM2** | **DC1_VM3** | **DC1_VM4** |
| port3 | 172.31.125.254/24 | 172.31.126.254/24 | 172.31.127.254/24 | 172.31.128.254/24 |
| port4 | 172.31.1.1/24 | 172.31.1.2/24 | 172.31.1.3/24 | 172.31.1.4/24 |
| lb1 | 192.168.202.31/32 | 192.168.202.31/32 | 192.168.202.31/32 | 192.168.202.31/32 |
| `fgsp-sync` | Enabled | Enabled | Enabled | Disabled |

<!-- page 3909 -->

**To configure the FGSP peers (DC1_VM1):**

The following steps are to configure DC1_VM1. The other peers have similar configurations based on the preceding table. In the `config vpn ipsec phase1-interface` settings, all peers should have the same local gateway external interface (192.168.202.31). For DC1_VM4, `fgsp-sync` is disabled in the VPN tunnel phase 1 settings.

**1.** Configure the FGSP settings:

```
config system standalone-cluster
    set standalone-group-id 1
    set group-member-id 1
    config cluster-peer
        edit 1
            set peerip 172.31.1.2
        next
        edit 2
            set peerip 172.31.1.3
        next
        edit 3
            set peerip 172.31.1.4
        next
    end
end
```

**2.** Configure the VPN tunnel phase 1 settings:

```
config vpn ipsec phase1-interface
    edit "vpn1"
        set type dynamic
        set interface "port2"
        set ike-version 2
        set local-gw 192.168.202.31
        set keylife 90000
        set peertype one
        set net-device disable
        set proposal aes128-sha1
        set dpd on-idle
        set dhgrp 2
        set fgsp-sync enable
        set nattraversal disable
        set peerid "Nokia_Peer"
        set psksecret xxxxx
        set dpd-retryinterval 60
    next
end
```

<!-- page 3910 -->
**3.** Configure the VPN tunnel phase 2 settings:

```
config vpn ipsec phase2-interface
    edit "vpn1"
        set phase1name "vpn1"
        set proposal aes128-sha1
        set keylifeseconds 10800
    next
end
```

**To verify the configuration:**

**1.** Once the FGSP members establish peering with each other, verify the standalone peers on DC1_VM1:

```
DC1_VM1 # diagnose sys ha standalone-peers
Group=1, ID=1
Detected-peers=3
Kernel standalone-peers: num=3.
peer0: vfid=0, peerip:port = 172.31.1.2:708, standalone_id=2
        session-type: send=0, recv=0
         packet-type: send=0, recv=0
peer1: vfid=0, peerip:port = 172.31.1.3:708, standalone_id=3
        session-type: send=0, recv=0
         packet-type: send=0, recv=0
peer2: vfid=0, peerip:port = 172.31.1.4:708, standalone_id=4
        session-type: send=0, recv=0
         packet-type: send=0, recv=0
Kernel standalone dev_base:
        standalone_id=0:
        standalone_id=1:
                phyindex=0: mac=00:0c:29:22:00:6b, linkfail=1
                phyindex=1: mac=00:0c:29:22:00:75, linkfail=1
                phyindex=2: mac=00:0c:29:22:00:7f, linkfail=1
                phyindex=3: mac=00:0c:29:22:00:89, linkfail=1
                phyindex=4: mac=00:0c:29:22:00:93, linkfail=1
                phyindex=5: mac=00:0c:29:22:00:9d, linkfail=1
                phyindex=6: mac=00:0c:29:22:00:a7, linkfail=1
                phyindex=7: mac=00:0c:29:22:00:b1, linkfail=1
                phyindex=8: mac=00:0c:29:22:00:bb, linkfail=1
                phyindex=9: mac=00:0c:29:22:00:c5, linkfail=1
        standalone_id=2:
                phyindex=0: mac=00:0c:29:06:4e:d6, linkfail=1
                phyindex=1: mac=00:0c:29:06:4e:e0, linkfail=1
                phyindex=2: mac=00:0c:29:06:4e:ea, linkfail=1
                phyindex=3: mac=00:0c:29:06:4e:f4, linkfail=1
                phyindex=4: mac=00:0c:29:06:4e:fe, linkfail=1
                phyindex=5: mac=00:0c:29:06:4e:08, linkfail=1
                phyindex=6: mac=00:0c:29:06:4e:12, linkfail=1
                phyindex=7: mac=00:0c:29:06:4e:1c, linkfail=1
                phyindex=8: mac=00:0c:29:06:4e:26, linkfail=1
                phyindex=9: mac=00:0c:29:06:4e:30, linkfail=1
        standalone_id=3:
                phyindex=0: mac=00:0c:29:70:b9:6c, linkfail=1
                phyindex=1: mac=00:0c:29:70:b9:76, linkfail=1
                phyindex=2: mac=00:0c:29:70:b9:80, linkfail=1
                phyindex=3: mac=00:0c:29:70:b9:8a, linkfail=1
                phyindex=4: mac=00:0c:29:70:b9:94, linkfail=1
                phyindex=5: mac=00:0c:29:70:b9:9e, linkfail=1
                phyindex=6: mac=00:0c:29:70:b9:a8, linkfail=1
                phyindex=7: mac=00:0c:29:70:b9:b2, linkfail=1
                phyindex=8: mac=00:0c:29:70:b9:bc, linkfail=1
                phyindex=9: mac=00:0c:29:70:b9:c6, linkfail=1
        standalone_id=4:
                phyindex=0: mac=00:0c:29:5c:d3:23, linkfail=1
                phyindex=1: mac=00:0c:29:5c:d3:2d, linkfail=1
                phyindex=2: mac=00:0c:29:5c:d3:37, linkfail=1
                phyindex=3: mac=00:0c:29:5c:d3:41, linkfail=1
                phyindex=4: mac=00:0c:29:5c:d3:4b, linkfail=1
                phyindex=5: mac=00:0c:29:5c:d3:55, linkfail=1
                phyindex=6: mac=00:0c:29:5c:d3:5f, linkfail=1
                phyindex=7: mac=00:0c:29:5c:d3:69, linkfail=1
                phyindex=8: mac=00:0c:29:5c:d3:73, linkfail=1
                phyindex=9: mac=00:0c:29:5c:d3:7d, linkfail=1
        standalone_id=5:
        ...
        standalone_id=15:
```

<!-- page 3911 -->
**2.** Initiate a dialup tunnel connection from the IPsec Client 2 FortiGate (192.168.1.2). **3.** Verify the tunnel list for vpn1_1 on each peer. **a.** DC1_VM1:

```
DC1_VM1 # diagnose vpn tunnel list name vpn1_1
list ipsec tunnel by names in vd 0
------------------------------------------------------
name=vpn1_1 ver=2 serial=a4 192.168.202.31:0->192.168.1.2:0 tun_id=192.168.1.2 tun_
id6=::10.0.0.15 dst_mtu=1500 dpd-link=on weight=1
bound_if=6 lgwy=static/1 tun=intf/0 mode=dial_inst/3 encap=none/8840 options[2288]=npu
rgwy-chg frag-rfc
                   run_state=0 role=sync-primary accept_traffic=1 overlay_id=0
parent=vpn1 index=1
proxyid_num=1 child_num=0 refcnt=6 ilast=6 olast=6 ad=/0
stat: rxp=0 txp=0 rxb=0 txb=0
dpd: mode=on-idle on=1 idle=60000ms retry=3 count=0 seqno=20
natt: mode=none draft=0 interval=0 remote_port=0
fec: egress=0 ingress=0
proxyid=vpn1 proto=0 sa=1 ref=2 serial=3 add-route
  src: 0:0.0.0.0-255.255.255.255:0
  dst: 0:10.10.1.0-10.10.1.255:0
  SA:
       ref=3 options=682 type=00 soft=0 mtu=1438 expire=10480/0B replaywin=2048
       seqno=1 esn=0 replaywin_lastseq=00000000 qat=0 rekey=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=10788/10800
  dec: spi=a575b631 esp=aes key=16 5de449f75c7d70258f4972506dd164e2
       ah=sha1 key=20 7e65d641be6bc52655619ff542c67c61713de523
  enc: spi=10aa45b0 esp=aes key=16 65ad3b4849386deb4f3028079a657257
       ah=sha1 key=20 b5f1e1c6786f69482b5d271347a69a0cbb83ed58
  dec:pkts/bytes=0/0, enc:pkts/bytes=0/0
  npu_flag=00 npu_rgwy=192.168.1.2 npu_lgwy=192.168.202.31 npu_selid=b2 dec_npuid=0 enc_
npuid=0
```

<!-- page 3912 -->
**b.** DC1_VM2:

```
DC1_VM2 # diagnose vpn tunnel list name vpn1_1
list ipsec tunnel by names in vd 0
------------------------------------------------------
name=vpn1_1 ver=2 serial=a3 192.168.202.31:0->192.168.1.2:0 tun_id=192.168.1.2 tun_
id6=::10.0.0.15 dst_mtu=0 dpd-link=on weight=1
bound_if=6 lgwy=static/1 tun=intf/0 mode=dial_inst/3 encap=none/8712 options[2208]=npu
frag-rfc
          run_state=0 role=standby accept_traffic=1 overlay_id=0
parent=vpn1 index=1
proxyid_num=1 child_num=0 refcnt=6 ilast=43063501 olast=43063501 ad=/0
stat: rxp=0 txp=0 rxb=0 txb=0
dpd: mode=on-idle on=1 idle=60000ms retry=3 count=0 seqno=0
natt: mode=none draft=0 interval=0 remote_port=0
fec: egress=0 ingress=0
proxyid=vpn1 proto=0 sa=1 ref=2 serial=3 add-route
  src: 0:0.0.0.0-255.255.255.255:0
  dst: 0:10.10.1.0-10.10.1.255:0
  SA:
       ref=3 options=682 type=00 soft=0 mtu=1280 expire=10466/0B replaywin=2048
       seqno=10000001 esn=0 replaywin_lastseq=00000000 qat=0 rekey=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=10788/10800
  dec: spi=a575b631 esp=aes key=16 5de449f75c7d70258f4972506dd164e2
       ah=sha1 key=20 7e65d641be6bc52655619ff542c67c61713de523
  enc: spi=10aa45b0 esp=aes key=16 65ad3b4849386deb4f3028079a657257
       ah=sha1 key=20 b5f1e1c6786f69482b5d271347a69a0cbb83ed58
  dec:pkts/bytes=0/0, enc:pkts/bytes=0/0
  npu_flag=00 npu_rgwy=192.168.1.2 npu_lgwy=192.168.202.31 npu_selid=ab dec_npuid=0 enc_
npuid=0
```

**c.** DC1_VM3:

```
DC1_VM3 # diagnose vpn tunnel list name vpn1_1
list ipsec tunnel by names in vd 0
------------------------------------------------------
name=vpn1_1 ver=2 serial=ac 192.168.202.31:0->192.168.1.2:0 tun_id=192.168.1.2 tun_
id6=::10.0.0.15 dst_mtu=0 dpd-link=on weight=1
bound_if=6 lgwy=static/1 tun=intf/0 mode=dial_inst/3 encap=none/8712 options[2208]=npu
frag-rfc
          run_state=0 role=standby accept_traffic=1 overlay_id=0
parent=vpn1 index=1
proxyid_num=1 child_num=0 refcnt=6 ilast=43063499 olast=43063499 ad=/0
stat: rxp=0 txp=0 rxb=0 txb=0
dpd: mode=on-idle on=1 idle=60000ms retry=3 count=0 seqno=0
natt: mode=none draft=0 interval=0 remote_port=0
fec: egress=0 ingress=0
proxyid=vpn1 proto=0 sa=1 ref=2 serial=2 add-route
  src: 0:0.0.0.0-255.255.255.255:0
  dst: 0:10.10.1.0-10.10.1.255:0
  SA:
       ref=3 options=682 type=00 soft=0 mtu=1280 expire=10462/0B replaywin=2048
       seqno=10000001 esn=0 replaywin_lastseq=00000000 qat=0 rekey=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=10788/10800
  dec: spi=a575b631 esp=aes key=16 5de449f75c7d70258f4972506dd164e2
       ah=sha1 key=20 7e65d641be6bc52655619ff542c67c61713de523
  enc: spi=10aa45b0 esp=aes key=16 65ad3b4849386deb4f3028079a657257
       ah=sha1 key=20 b5f1e1c6786f69482b5d271347a69a0cbb83ed58
  dec:pkts/bytes=0/0, enc:pkts/bytes=0/0
  npu_flag=00 npu_rgwy=192.168.1.2 npu_lgwy=192.168.202.31 npu_selid=b4 dec_npuid=0 enc_
npuid=0
```

<!-- page 3913 -->
**4.** When a shut down occurs on the VPN client to vpn1_2, verify the IKE debug messages on DC1_VM2. There are three iterations of DPD probes:

```
DC1_VM2 # diagnose debug enable
DC1_VM2 # diagnose debug application ike -1
...
ike 0:vpn1_2: link is idle 6 192.168.202.31->192.168.4.2:0 dpd=1 seqno=72 rr=0
ike 0:vpn1_2:171: send IKEv2 DPD probe, seqno 114
ike 0:vpn1_2:158: sending NOTIFY msg
ike 0:vpn1_2:171:158: send informational
ike 0:vpn1_2:171: sent IKE msg (INFORMATIONAL): 192.168.202.31:500->192.168.4.2:500, len=76,
vrf=0, id=87458c81a3be17f9/c8db7d3f2c70e638:00000004
ike 0: comes 192.168.1.2:500->192.168.202.31:500,ifindex=6,vrf=0...
ike 0:vpn1_2: link is idle 6 192.168.202.31->192.168.4.2:0 dpd=1 seqno=72 rr=0
ike 0:vpn1_2:171: send IKEv2 DPD probe, seqno 114
ike 0:vpn1_2:158: sending NOTIFY msg
ike 0:vpn1_2:171:158: send informational
ike 0:vpn1_2:171: sent IKE msg (INFORMATIONAL): 192.168.202.31:500->192.168.4.2:500, len=76,
vrf=0, id=87458c81a3be17f9/c8db7d3f2c70e638:00000004
ike 0: comes 192.168.1.2:500->192.168.202.31:500,ifindex=6,vrf=0....
ike 0:vpn1_2: link is idle 6 192.168.202.31->192.168.4.2:0 dpd=1 seqno=72 rr=0
ike 0:vpn1_2:171: send IKEv2 DPD probe, seqno 114
ike 0: comes 192.168.1.2:500->192.168.202.31:500,ifindex=6,vrf=0....
ike 0:vpn1_2:171: 87458c81a3be17f9/c8db7d3f2c70e638 negotiation of IKE SA failed due to retry
timeout
ike 0:vpn1_2:171: expiring IKE SA 87458c81a3be17f9/c8db7d3f2c70e638
ike 0:vpn1_2: deleting
ike 0:vpn1_2: flushing
ike 0:vpn1_2: deleting IPsec SA with SPI 85700354
ike 0:vpn1_2:vpn1: deleted IPsec SA with SPI 85700354, SA count: 0
ike 0:vpn1_2: sending SNMP tunnel DOWN trap for vpn1
ike 0:vpn1_2: sending tunnel down event for addr 10.10.4.0
ike 0:vpn1_2:vpn1: delete
ike 0:vpn1:152: del route 10.10.4.0/255.255.255.0 tunnel 192.168.4.2 oif vpn1(21) metric 15
priority 1
ike 0:vpn1_2: flushed
ike 0:vpn1_2:171: HA send IKE SA del 87458c81a3be17f9/c8db7d3f2c70e638
ike 0:vpn1_2:171:159: send informational
ike 0:vpn1_2:171: sent IKE msg (INFORMATIONAL): 192.168.202.31:500->192.168.4.2:500, len=76,
vrf=0, id=87458c81a3be17f9/c8db7d3f2c70e638:00000005
ike 0:vpn1_2: delete dynamic
ike 0:vpn1_2: deleted
```

<!-- page 3914 -->
## Standalone configuration synchronization

You can configure synchronization from one standalone FortiGate to another standalone FortiGate (`standalone-config-sync`). With the exception of some configurations that do not sync (settings that identify the FortiGate to the network), the rest of the configurations are synced, such as firewall policies, firewall addresses, and UTM profiles.

This option is useful in situations when you need to set up FGSP peers, or when you want to quickly deploy several FortiGates with the same configurations. You can set up `standalone-config-sync` for multiple members.

`standalone-config-sync` is an independent feature and should be used with caution as there are some limitations. We recommend disabling it once the configurations have been synced over.

### Limitations

When standalone configuration synchronization is enabled, there are some limitations, including but not limited to the following:

- Network interruptions occur during firmware upgrades: when upgrading the firmware, all members in the `standalone-config-sync` group are upgraded simultaneously. This creates downtime if the FortiGates are the only outgoing gateway in the network. We recommend disabling the option before upgrading firmware.

- Some unwanted configurations might be synced: the current design and implementation of `standalone-config-sync` is based on requirements from specific customers. Thus, some users may find that unwanted parts of the configurations are synced. Should this occur, we recommend disabling the option and modifying those configurations manually.

- The wrong primary device might be selected accidentally: `standalone-config-sync` is derived from the HA primary unit selection mechanism. All members in the group will join the selection process in the same way as a the HA cluster selection process. It is important to select the correct device as the primary, otherwise the wrong device could be selected and existing configurations could be overwritten.

### Setting up standalone configuration synchronization

Two or more standalone FortiGates should be connected to each other with one or more heartbeat interfaces, either back-to-back or via a switch. In the following example, the device supplying the configurations is called "conf-prim," and the devices receiving the configurations are called "conf-secos."

<!-- page 3915 -->

**To set up standalone configuration synchronization:**

**1.** Configure the conf-prim device for the group:

```
config system ha
    set password **********
    set hbdev ha1 50 ha2 100
    set priority 255
    set override enable
    set standalone-config-sync enable
end
```

**2.** Configure the conf-prim device as needed to be functional. **3.** Configure the other group members as conf-secos:

```
config system ha
    set password **********
    set standalone-config-sync enable
end
```

**4.** Wait 10–15 minutes for the configurations to sync over. **5.** Verify the synchronization status:

```
# get system ha status
path=system, objname=ha, tablename=(null), size=5912
HA Health Status:
  WARNING: FG201E4Q17900771 has hbdev down;
  WARNING: FG201ETK19900991 has hbdev down;
Model: FortiGate-201E
Mode: ConfigSync
Group Name:
Group ID: 0
Debug: 0
Cluster Uptime: 0 days 0:0:51
Cluster state change time: 2019-09-03 17:46:07
Primary selected using:
  <2019/09/03 17:46:07> FG201ETK19900991 is selected as the primary because it has the largest
value of override priority.
ses_pickup: disable
override: disable
Configuration Status:
  FG201E4Q17900771(updated 3 seconds ago): out-of-sync
  FG201ETK19900991(updated 1 seconds ago): in-sync
System Usage stats:
  FG201E4Q17900771(updated 3 seconds ago):
    sessions=1, average-cpu-user/nice/system/idle=0%/0%/0%/100%, memory=16%
  FG201ETK19900991(updated 1 seconds ago):
    sessions=1, average-cpu-user/nice/system/idle=0%/0%/0%/100%, memory=16%
HBDEV stats:
  FG201E4Q17900771(updated 3 seconds ago):
    wan2: physical/1000auto, up, rx-bytes/packets/dropped/errors=114918/266/0/0,
tx=76752/178/0/0
    ha: physical/00, down, rx-bytes/packets/dropped/errors=0/0/0/0, tx=0/0/0/0
  FG201ETK19900991(updated 1 seconds ago):
    wan2: physical/1000auto, up, rx-bytes/packets/dropped/errors=83024/192/0/0,
tx=120216/278/0/0
    ha: physical/00, down, rx-bytes/packets/dropped/errors=0/0/0/0, tx=0/0/0/0
Secondary: FortiGate-201E, FG201E4Q17900771, HA cluster index = 1
Primary: FortiGate-201E, FG201ETK19900991, HA cluster index = 0
number of vcluster: 1
vcluster 1: work 169.254.0.1
Secondary: FG201E4Q17900771, HA operating index = 1
Primary: FG201ETK19900991, HA operating index = 0
```

<!-- page 3916 -->
If all members are `in-sync`, this means all members share the same configurations, except those that should not be synced. If any members are `out-of-sync`, this means the member failed to sync with the primary device.

Debugging is similar when a cluster is out of sync.

The following topic provides more information about standalone configuration synchronization:

- Layer 3 unicast standalone configuration synchronization on page 3916

### Layer 3 unicast standalone configuration synchronization

Unicast standalone configuration synchronization is supported on layer 3, allowing peers to be synchronized in cloud environments that do not support layer 2 networking. Configuring a unicast gateway allows peers to be in different subnets.

### Example

In this example, two FortiGates in different subnets are connected through a unicast gateway. Both cluster members use the same port for the heartbeat interface.

**To configure unicast synchronization between peers:**

**1.** Configure FortiGate A:

```
config system ha
    set group-name "testcs"
    set password **********
    set hbdev "port3" 50
    set standalone-config-sync enable
    set unicast-status enable
    config unicast-peers
        edit 1
            set peer-ip 10.1.100.72
        next
    end
    set override enable
    set priority 200
    set unicast-gateway 172.16.200.74
end
```

<!-- page 3917 -->
**2.** Configure FortiGate B:

```
config system ha
    set group-name "testcs"
    set password **********
    set hbdev "port3" 50
    set standalone-config-sync enable
    set unicast-status enable
    config unicast-peers
        edit 1
            set peer-ip 172.16.200.71
        next
    end
    set override enable
    set priority 100
    set unicast-gateway 10.1.100.74
end
```

**3.** Check the HA status on FortiGate A:

```
# get system ha status
HA Health Status: OK
Model: FortiGate-VM64
Mode: ConfigSync
Group Name: testcs
Group ID: 0
Debug: 0
Cluster Uptime: 2 days 3:40:25
Cluster state change time: 2021-03-08 12:00:38
Primary selected using:
    <2021/03/08 12:00:38> FGVMSLTM00000001 is selected as the primary because its override
priority is larger than peer member FGVMSLTM00000002.
    <2021/03/06 11:50:35> FGVMSLTM00000001 is selected as the primary because it's the only
member in the cluster.
ses_pickup: disable
override: enable
Configuration Status:
    FGVMSLTM21000151(updated 5 seconds ago): in-sync
    FGVMSLTM21000152(updated 5 seconds ago): in-sync
System Usage stats:
    FGVMSLTM21000151(updated 5 seconds ago):
        sessions=7, average-cpu-user/nice/system/idle=0%/0%/0%/100%, memory=24%
    FGVMSLTM21000152(updated 5 seconds ago):
        sessions=5, average-cpu-user/nice/system/idle=0%/0%/0%/100%, memory=23%
HBDEV stats:
    FGVMSLTM21000151(updated 5 seconds ago):
        port3: physical/1000auto, up, rx-bytes/packets/dropped/errors=466060007/1049137/0/0,
tx=429538329/953028/0/0
    FGVMSLTM21000152(updated 5 seconds ago):
        port3: physical/1000auto, up, rx-bytes/packets/dropped/errors=48805199/85441/0/0,
tx=33470286/81425/0/0
Primary
            : FGT-71
                              , FGVMSLTM00000001, HA cluster index = 1
Secondary
            : FGT-72
                              , FGVMSLTM00000002, HA cluster index = 0
number of vcluster: 1
vcluster 1: work 0.0.0.0
Primary: FGVMSLTM00000001, HA operating index = 0
Secondary: FGVMSLTM00000002, HA operating index = 1
```

<!-- page 3918 -->
**4.** Check the HA checksums on FortiGate A:

```
# diagnose sys ha checksum cluster
================== FGVMSLTM00000001 ==================
is_manage_primary()=1, is_root_primary()=1
debugzone
global: 4f 2c a2 04 07 57 46 c4 47 28 ca d2 5a c5 98 ee
root: 16 af 5d a4 ac cf a5 4b b7 22 93 ce f9 02 68 bc
all: 6e 28 7f 8a 74 f7 37 43 8f 32 73 68 1e d6 ca cd
checksum
global: 4f 2c a2 04 07 57 46 c4 47 28 ca d2 5a c5 98 ee
root: 16 af 5d a4 ac cf a5 4b b7 22 93 ce f9 02 68 bc
all: 6e 28 7f 8a 74 f7 37 43 8f 32 73 68 1e d6 ca cd
================== FGVMSLTM00000002 ==================
is_manage_primary()=0, is_root_primary()=1
debugzone
global: 4f 2c a2 04 07 57 46 c4 47 28 ca d2 5a c5 98 ee
root: 16 af 5d a4 ac cf a5 4b b7 22 93 ce f9 02 68 bc
all: 6e 28 7f 8a 74 f7 37 43 8f 32 73 68 1e d6 ca cd
checksum
global: 4f 2c a2 04 07 57 46 c4 47 28 ca d2 5a c5 98 ee
root: 16 af 5d a4 ac cf a5 4b b7 22 93 ce f9 02 68 bc
all: 6e 28 7f 8a 74 f7 37 43 8f 32 73 68 1e d6 ca cd
```

**5.** Verify that configuration changes on the primary FortiGate are synchronized to the secondary FortiGate:

<!-- page 3919 -->

**a.** Adjust the administrator timeout value on FortiGate A:

```
config system global
    set admintimeout 100
end
```

**b.** Check the debug messages on FortiGate B:

```
# diagnose debug cli 7
Debug messages will be on for 30 minutes.
# diagnose debug enable
create pid=15639, clictxno=0, last=1615246288
0: conf sys global
0: set admintimeout 100
0: end
```

## VRRP

A Virtual Router Redundancy Protocol (VRRP) configuration can be used as a high availability solution to ensure that a network maintains connectivity with the internet (or with other networks) even if the default router for the network fails. If a router or a FortiGate fails, all traffic to this device transparently fails over to another router or FortiGate that takes over the role of the failed device. If the failed device is restored, it will take over processing the network traffic.

FortiOS supports VRRP versions 2 and 3. VRRP domains can be created, which can include multiple FortiGates and other VRRP-compatible routers. Different FortiGate models can be added to the same VRRP domain.

FortiOS supports IPv4 and IPv6 VRRP, so IPv4 and IPv6 VRRP virtual routers can be added to the same interface. FortiGates can quickly and easily integrate into a network that has already deployed VRRP.

### Basic VRRP configuration

The most common VRRP application is to provide redundant default routers between an internal network and the internet. The default routers can be FortiGates or any routers that support VRRP.

Two or more FortiGate interfaces or routers must be configured with the same virtual router ID and IP address so they can automatically join the same VRRP domain. Priorities must be assigned to each FortiGate interface or router in the VRRP domain. All of the routers in the VRRP domain should have different priorities. One FortiGate interface or router must have the highest priority to become the primary router. The other FortiGates or routers in the domain are assigned lower priorities and become backups. If the primary router fails, VRRP automatically fails over to the router in the domain with the next highest priority.

<!-- page 3920 -->

**To configure VRRP:**

**1.** Add a virtual VRRP router to the internal interface of each FortiGate and/or router. This adds the FortiGates and routers to the same VRRP domain. **2.** Set the VRRP IP address of the domain to the internal network default gateway IP address. **3.** Set the priorities.

See Adding IPv4 and IPv6 virtual routers to an interface on page 3920 Single-domain VRRP example on page 3928, and Multi-domain VRRP example on page 3929 for configuration examples.

During normal operations, all traffic from the internal network to the internet passes through the primary VRRP router. The primary router also sends VRRP advertisement messages to the backup routers. A backup router will not attempt to become a primary router while receiving these messages. If the primary router fails, the backup router with the highest priority becomes the new primary router after a short delay. All packets sent to the default route are now sent to the new primary router. If the new primary router is a FortiGate, the network continues to benefit from FortiOS security features. If the new primary router is just a router, traffic continues to flow, but FortiOS security features are unavailable until the FortiGate is back online.

If the backup router is a FortiGate, during a VRRP failover as the FortiGate begins operating as the new primary router, it will not have session information for all of the failed over in-progress sessions. So, it would normally not be able to forward in-progress session traffic.

### Adding IPv4 and IPv6 virtual routers to an interface

This topic describes to how to add IPv4 and IPv6 virtual routers to an interface. VRRP can only be configured on physical or VLAN interfaces. VRRP cannot be configured on hardware switch interfaces where multiple physical interfaces are combined into a hardware switch interface.

The hello timer for the VRRP dictates the rate at which VRRP advertisements are sent. With this enhanced control, you can ensure quick failover and high availability where necessary.

In VRRF v3, when the `adv-interval` is set, the interval will be rounded up to the closest 10ms (or centiseconds). VRRP v3 advertisements will be sent out at that interval and advertised in the advertisement interval (Adver Int) field of the VRRF packet as the rounded up interval.

In VRRF v2, when the `adv-interval` is set, the interval will be rounded up to the closet 10ms (or centiseconds). VRRP v2 advertisements will be sent out at that interval. However, when it advertises, the advertisement interval (Adver Int) field of the VRRF packet is rounded up to the nearest second. Therefore, if the adv-interval is set to 255ms, then the VRRP v2 advertisements will be sent out at an interval of 260ms and advertised within the VRRP v2 packet as 1sec.

<!-- page 3921 -->

### IPv4 virtual router

In this example, an IPv4 VRRP router is added to port10 on the FortiGate. The VRRP virtual router has a virtual router ID of 200, uses IP address 10.31.101.200, and has a priority of 255. Since this is the highest priority in the configuration, this interface is configured to be the primary router of the VRRP domain.

**To configure the interface settings:**

```
config system interface
    edit port10
        config vrrp
            edit 200
                set vrip 10.31.101.200
                set priority 255
                set adv-interval 250
            next
        end
    next
end
```

### IPv6 virtual router

In this example, an IPv6 VRRP router is added to port20 on the FortiGate. The VRRP virtual router has a virtual router ID of 220, uses IP address 2001:db8:1::12, and has a priority of 255. Since this is the highest priority in the configuration, this interface is configured to be the primary router of the VRRP domain.

**To configure the interface settings:**

```
config system interface
    edit port20
        config ipv6
            set vrip6_link_local <IPv6_address>
            config vrrp6
                edit 220
                    set vrip 2001:db8:1::12
                    set priority 255
                    set adv-interval 250
                next
            end
        end
    next
end
```

### VRRP failover

VRRP routers in a VRRP domain periodically send VRRP advertisement messages to all routers in the domain to maintain one router as the primary router and the others as backup routers. The primary router has the highest priority. If the backup routers stop receiving these packets from the primary router, the backup router with the highest priority becomes the new primary router.

<!-- page 3922 -->

The primary router stops sending VRRP advertisement messages if it fails or becomes disconnected. Up to two VRRP destination addresses can be configured to be monitored by the primary router. As a best practice, the destination addresses should be remote addresses. If the primary router is unable to connect to these destination addresses, it stops sending VRRP advertisement messages, and the backup router with the highest priority becomes the primary router.

**To configure IPv4 VRRP with two destination addresses for monitoring:**

```
config system interface
    edit port14
        config vrrp
            edit 12
                set vrdst 10.10.10.20 10.20.20.10
            next
        end
    next
end
```

**To configure IPv6 VRRP with one destination address for monitoring:**

```
config system interface
    edit port23
        config ipv6
            config vrrp6
                edit 223
                    set vrdst 2001:db8:1::12
                next
            end
        end
    next
end
```

### IPv4 VRRP active failover

The `vrdst-priority` option can be used to reduce IPv4 VRRP failover times. This option causes the primary router to actively signal to the backup routers when the primary router cannot reach its configured destination addresses. The primary router sends a lower priority for itself in the VRRP advertisement messages. The backup router with the highest priority becomes the new primary router and takes over traffic processing.

In this example, the primary router is configured to have a priority of 255, so it should always become the primary router. The `vrdst-priority` is set to 10. If the primary router cannot connect to the 10.10.10.1 destination address, then the primary router informs the VRRP group that its priority is now 10.

**To set the priority of the virtual router when the destination address is unreachable:**

```
config system interface
    edit port10
        config vrrp
            edit 12
                set vrip 10.31.101.200
                set priority 255
                set vrdst 10.10.10.1
                set vrdst-priority 10
            next
        end
    next
end
```

<!-- page 3923 -->
### IPv4 VIP and IP pool failover

The `proxy-arp` option can be used to map VIPs and IP pool address ranges to each router's VMAC (virtual MAC). After failover, the IP or ranges configured in the VRRP settings are routed to the new primary router's VMAC. In this example, a single IP and an address range are added for proxy ARP.

**To configure the IP addresses for proxy ARP:**

```
config system interface
    edit port5
        set vrrp-virtual-mac enable
        config vrrp
            edit 1
                config proxy-arp
                    edit 1
                        set ip 192.168.62.100-192.168.62.200
                    next
                    edit 2
                        set ip 192.168.62.225
                    next
                end
            next
        end
    next
end
```

### Changing the advertisement message interval

By default, VRRP advertisement messages are sent once every second. The frequency can be changed with the `adv-interval` option to change the frequency of sending these messages (1 - 255 seconds).

The `adv-interval` also affects the period of time that a backup VRRP router waits before assuming the primary router has failed. The waiting period is three times the `adv-interval`. For example, if the `adv-interval` is set to 5, then the backup router waits for up to 15 seconds to receive a VRRP advertisement from the current primary router before taking over the role as the primary router.

**To configure IPv4 VRRP to send advertisement messages every 10 seconds:**

```
config system interface
    edit port14
        config vrrp
            edit 12
                set adv-interval 10
            next
        end
    next
end
```

<!-- page 3924 -->
**To configure IPv6 VRRP to send advertisement messages every 20 seconds:**

```
config system interface
    edit port23
        config ipv6
            config vrrp6
                edit 223
                set adv-interval 20
            next
        end
    next
end
```

### Changing the VRRP startup time

The VRRP startup time is the time a backup or primary VRRP router waits before sending or receiving VRRP advertisements before potentially changing state (`start-time` in seconds, 1 - 255, default = 3). This timer is mainly visible when VRRP-monitored interfaces become up after previously been down. When this occurs, the device will wait for the time period before considering, and potentially changing its status.

There are some instances when the advertisement messages might be delayed. For example, some switches with spanning tree enabled may delay some of the advertisement message packets. If backup routers are attempting to become primary routers even though the primary router has not failed, extend the start time to ensure that the backup routers wait long enough for the advertisement messages.

**To configure the IPv4 VRRP startup time to 10 seconds:**

```
config system interface
    edit port14
        config vrrp
            edit 12
                set start-time 10
            next
        end
    next
end
```

**To configure the IPv6 VRRP startup time to 15 seconds:**

```
config system interface
    edit port23
        config ipv6
            config vrrp6
                edit 223
                set start-time 15
            next
        end
    next
end
```

<!-- page 3925 -->
### VRRP groups

If VRRP routers are added to multiple interfaces of the same FortiGate, each router will be in a different VRRP domain. If one of the VRRP routers fails, it is useful if all of the VRRP routers added to the FortiGate also fail.

VRRP can only check the routers' status in a single VRRP domain and cannot track the status of routers in other domains. For multiple VRRP domains on a single FortiGate, only one can switch to being a backup, and the others remain operating normally. Using VRRP groups resolves this issue.

All the VRRP virtual routers on the FortiGate can be added to a VRRP group. If one of the virtual routers in a VRRP group switches to the backup, the VRRP group forces all members to switch to backups. All VRRP traffic being processed by the FortiGate fails over to other devices in the network.

The status of the virtual routers in a VRRP group only changes when one or more of the virtual routers in the group changes status. A VRRP group should not be used to manually change the status of the virtual routers in the group.

**To configure two IPv4 VRRP routers in a VRRP group:**

```
config system interface
    edit port10
        config vrrp
            edit 200
                set vrip 10.31.101.200
                set priority 255
                set vrgrp 10
            next
        end
    next
    edit port20
        config vrrp
            edit 100
                set vrip 10.23.1.223
                set priority 20
                set vrgrp 10
            next
        end
    next
end
```

<!-- page 3926 -->
**To configure two IPv6 VRRP routers in a VRRP group:**

```
config system interface
    edit port11
        config ipv6
            set vrip6_link_local <IPv6_address>
            config vrrp6
                edit 220
                    set vrip 2001:db8:1::12
                    set priority 255
                    set vrgrp 90
                next
            end
        end
    next
    edit port12
        config ipv6
            set vrip6_link_local <IPv6_address>
            config vrrp6
                edit 220
                    set vrip 2001:db8:1::14
                    set priority 100
                    set vrgrp 90
                next
            end
        end
    next
end
```

### VRRP virtual MACs

The VRRP virtual MAC address (or virtual router MAC address) is a shared MAC address adopted by the primary router. If the primary router fails, the same virtual MAC address is picked up by the new primary router, allowing all devices on the network to transparently connect to the default route using the same virtual MAC address. This feature must be enabled on all members in a VRRP domain.

Each VRRP router has its own virtual MAC address. The last part octet is based on the VRRP router ID using the following format:

```
00-00-5E-00-01-<VRID_hex>
```

Where `<VRID_hex>` is the VRRP router ID in hexadecimal format in internet standard bit-order. For more information about virtual MAC formatting, see RFC 3768.

For example:

- If the VRRP router ID is 10, then the virtual MAC is `00-00-5E-00-01-0a`.

- If the VRRP router ID is 200, then the virtual MAC is `00-00-5E-00-01-c8`.

If the VRRP virtual MAC address feature is disabled (the default setting), the VRRP domain uses the MAC address of the primary router. On a FortiGate VRRP virtual router, this is the MAC address of the FortiGate interface that the VRRP router is added to. If the primary fails, when the new primary takes over, it sends

<!-- page 3927 -->

gratuitous ARPs to associate the VRRP router IP address with the MAC address of the new primary (or the FortiGate interface that became the new primary).

When a VRRP virtual MAC address is enabled, the new primary uses the same MAC address as the old primary.

Since devices on the LAN do not have to learn a new MAC address for a new VRRP router in the event of a failover, this feature can improve network efficiency, especially in large and complex networks.

**To enable virtual MAC addresses in IPv4 VRRP:**

```
config system interface
    edit <name>
        set vrrp-virtual-mac enable
    next
end
```

**To enable virtual MAC addresses in IPv6 VRRP:**

```
config system interface
    edit <name>
        config ipv6
            set vrrp-virtual-mac6 enable
        end
    next
end
```

### Preempt mode

When preempt mode is enabled (the default setting), a higher priority backup router can preempt a lower priority primary router. This can happen if the primary router fails, the backup router becomes the primary router, and the failed primary router restarts. Since the restarted router has a higher priority, if preempt mode is enabled, the restarted router replaces the current primary router becoming the new primary router. If preempt mode is disabled, a restarted router that has a higher priority would not take over as the primary router.

Based on RFC 3768 Section 5.3.4, "The priority value for the VRRP router that owns the IP address(es) associated with the virtual router MUST be 255 (decimal). VRRP routers backing up a virtual router MUST use priority values between 1-254 (decimal)." Therefore, in cases where preempt mode is disabled, but the priority is set to 255, the restarted unit will take over as the primary router.

**To configure preempt mode in IPv4 VRRP:**

```
config system interface
    edit <name>
        config vrrp
            edit <vrid>
                set preempt {enable | disable}
            next
        end
    next
end
```

<!-- page 3928 -->
**To configure preempt mode in IPv6 VRRP:**

```
config system interface
    edit <name>
        config ipv6
            config vrrp6
                edit <vrid>
                    set preempt {enable | disable}
                next
            end
        end
    next
end
```

### Single-domain VRRP example

This example consists of a VRRP domain with two FortiGates that connect an internal network to the internet. The FortiGate port2 interfaces connect to the internal network, and a VRRP virtual router is added to each port2 interface with VRRP virtual MAC addresses enabled. The internal network default route is 10.31.101.120. Each FortiGate port2 interface has an IP address that is different from the virtual router IP address. Since `vrrp-virtual-mac` is enabled, upon failover, the new primary VRRP router will use the same VMAC as the previous router.

**To configure the primary FortiGate:**

```
config system interface
    edit port2
        set vrrp-virtual-mac enable
        config vrrp
            edit 5
                set vrip 10.31.101.120
                set priority 255
            next
        end
    next
end
```

<!-- page 3929 -->
**To configure the backup FortiGate:**

```
config system interface
    edit port2
        set vrrp-virtual-mac enable
        config vrrp
            edit 5
                set vrip 10.31.101.120
                set priority 50
            next
        end
    next
end
```

### Multi-domain VRRP example

This example consists of two VRRP domains, and both FortiGates participate in the domains that connect an internal network to the internet. One FortiGate is the primary router of one domain and the other FortiGate is the primary router of the other domain. The network distributes traffic between two different default routes (10.31.101.120 and 10.31.101.130). One VRRP domain is configured with one of the default route IP addresses and the other VRRP domain gets the other default route IP address. During normal operation, both FortiGates process traffic, and the VRRP domains are used to load balance the traffic between the two FortiGates.

If one of the FortiGates fails, the remaining FortiGate becomes the primary router of both VRRP domains. The network sends all traffic for both default routes to this FortiGate. The result is a configuration that (under normal operational load) balances traffic between two FortiGates, but if one of the FortiGates fails, all traffic fails over to the FortiGate that is still operating.

VRRP virtual MAC address are enabled on both FortiGates' port2 interfaces so that the VRRP domains use their VRRP virtual MAC addresses.

| **Device** | **VRRP primary** | **VRRP backup** |
|---|---|---|

| **Virtual router IP** | **ID** | **Priority** | **Virtual router IP** | **ID** | **Priority** |
|---|---|---|---|---|---|

| FortiGate A | 10.31.101.120 | 50 | 255 | 10.31.101.130 | 100 | 50 |
|---|---|---|---|---|---|---|
| FortiGate B | 10.31.101.130 | 100 | 255 | 10.31.101.120 | 50 | 50 |

**To configure FortiGate A:**

```
config system interface
    edit port2
        set vrrp-virtual-mac enable
        config vrrp
            edit 50
                set vrip 10.31.101.120
                set priority 255
            next
            edit 100
                set vrip 10.31.101.130
                set priority 50
            next
        end
    next
end
```

<!-- page 3930 -->
**To configure FortiGate B:**

```
config system interface
    edit port2
        set vrrp-virtual-mac enable
        config vrrp
            edit 50
                set vrip 10.31.101.120
                set priority 50
            next
            edit 100
                set vrip 10.31.101.130
                set priority 255
            next
        end
    next
end
```

### VRRP on EMAC-VLAN interfaces

Virtual Router Redundancy Protocol (VRRP) can be configured on EMAC-VLAN interfaces.

**To configure the interfaces:**

**1.** Configure FortiGate A:

```
config system interface
    edit "emac"
        set vdom "root"
        set ip 172.16.209.1 255.255.255.0
        set allowaccess ping https ssh snmp http telnet fgfm
        set type emac-vlan
        set vrrp-virtual-mac enable
        config vrrp
            edit 1
                set vrip 172.16.209.111
                set priority 200
            next
        end
        set snmp-index 61
        set interface "port1"
    next
end
```

<!-- page 3931 -->
**2.** Configure FortiGate B:

```
config system interface
    edit "emac"
        set vdom "root"
        set ip 172.16.209.2 255.255.255.0
        set allowaccess ping https ssh snmp http telnet fgfm
        set type emac-vlan
        set vrrp-virtual-mac enable
        config vrrp
            edit 1
                set vrip 172.16.209.111
                set priority 222
            next
        end
        set snmp-index 32
        set interface "port1"
    next
end
```

**Check the VRRP information on the FortiGates:**

Because FortiGate B has a higher priority, it is the primary device and FortiGate A is the backup.

**1.** FortiGate A:

```
# get router info vrrp
Interface: emac, primary IP address: 172.16.209.1
  UseVMAC: 1, SoftSW: 0, EmacVlan: 1 BrPortIdx: 0, PromiscCount: 0
  HA mode: primary (0:0:1) VRRP master number: 0
  VRID: 1 verion: 2
    vrip: 172.16.209.111, priority: 200 (200,0), state: BACKUP
    adv_interval: 1, preempt: 1, ignore_dft: 0 start_time: 3
    master_adv_interval: 100, accept: 1
    vrmac: 00:00:5e:00:01:01
    vrdst:
    vrgrp: 0
```

<!-- page 3932 -->
**2.** FortiGate B:

```
# get router info vrrp
Interface: emac, primary IP address: 172.16.209.2
  UseVMAC: 1, SoftSW: 0, EmacVlan: 1 BrPortIdx: 0, PromiscCount: 1
  HA mode: primary (0:0:1) VRRP master number: 1
  VRID: 1 verion: 2
    vrip: 172.16.209.111, priority: 222 (222,0), state: PRIMARY
    adv_interval: 1, preempt: 1, ignore_dft: 0 start_time: 3
    master_adv_interval: 100, accept: 1
    vrmac: 00:00:5e:00:01:01
    vrdst:
    vrgrp: 0
```

### Ignore VRRP default route

Administrators can choose to exclude the default route from the calculation of available routes to the IPv6 VRRP destination, to better manage and control the VRRP states. Previously, the VRRP state would be `Primary` as long as any route, including the default route, could reach the IPv6 VRRP destination.

```
config system interface
    edit <name>
        config ipv6
            config vrrp6
                edit <id>
                    set ignore-default-route {enable | disable}
                next
            end
        end
    next
end
```

| **Command** | **Description** |
|---|---|
| `ignore-default-route {enable` `\| disable}` | Set the default route to be ignored: • `enable`: Ignore the default route when checking the VRRP destination. • `disable`: Include the default route when checking the VRRP destination (default). |

### Example

In this example, the IPv6 VRRP destination (`vrdst6`) is set with an IPv6 address of `2000:172:22:20::22`, and `ignore-default-route` is enabled for the destination. As long as non-default routes exist to the VRRP destination, the VRRP state is `Primary`. When only the default route to the VRRP destination exists, the VRRP state changes to `Backup`.

<!-- page 3933 -->

**To ignore the default route when checking the IPv6 VRRP destination:**

**1.** Enable the default route to be ignored for IPv6 VRRP. The IPv6 VRRP destination (`vrdst6`) is set with an IPv6 address of `2000:172:22:20::22`, and `ignore-default-route` is enabled for the destination.

```
config system interface
    edit "port2"
        config ipv6
            set vrrp-virtual-mac6 enable
            set vrip6_link_local fe80::926c:acff:2222:2222
            config vrrp6
                edit 100
                    set vrgrp 100
                    set vrip6 2000:10:1:100::222
                    set priority 200
                    set vrdst6 2000:172:22:20::22
                    set ignore-default-route enable
                next
            end
        end
    next
end
```

**2.** Check the route for IPv6 VRRP destination. The routing table shows an active route through `port1` to the IPv6 VRRP destination of `2000:172:22:20::22`. The active route is not a default route.

```
# get router info6 routing-table 2000:172:22:20::22
Routing entry for 2000:172:22:20::/80
  Known via "static", distance 10, metric 0
  Last update 00:00:15 ago
    via 2000:172:16:200::55, port1
```

**3.** Check VRRP group information for IPv6. The VRRP state is `Primary` because non-default routes to the IPv6 VRRP destination exist as shown in the previous step.

```
# get router info6 vrrp
Interface: port2, primary IPv6 address: 2000:10:1:100::1
link-local IPv6 address: fe80::96f3:92ff:fe15:1ecd
Virtual link-local IPv6 address: fe80::926c:acff:2222:2222
  UseVMAC: 1, SoftSW: 0, EmacVlan: 0 BrPortIdx: 0, PromiscCount: 1
  HA mode: primary (0:0:1)
  VRT primary count: 1
  VRID: 100 version: 3
    vrip: 2000:10:1:100::222, priority: 200, state: PRIMARY
    adv_interval: 1, preempt: 1, ignore_dft: 0, start_time: 3
    primary_adv_interval: 100, accept: 1
    vrmac: 00:00:5e:00:02:64
    vrdst: 2000:172:22:20::22
    vrgrp: 100
```

<!-- page 3934 -->
**4.** Delete the non-default routes to the IPv6 VRRP destination (`vrdst6`), and check the routes again. The routing table shows only the default route (`::/0`) is available to the IPv6 VRRP destination of `2000:172:22:20::22`.

```
# get router info6 routing-table 2000:172:22:20::22
Routing entry for ::/0
  Known via "static", distance 10, metric 0, best
  Last update 02:02:09 ago
  * via 2000:172:16:200::254, port1
```

**5.** Check VRRP group information for IPv6. The VRRP state is `Backup` because only the default route is available to the IPv6 VRRP destination as shown in the previous step.

```
#get router info6 vrrp
Interface: port2, primary IPv6 address: 2000:10:1:100::1
link-local IPv6 address: fe80::96f3:92ff:fe15:1ecd
Virtual link-local IPv6 address: fe80::926c:acff:2222:2222
  UseVMAC: 1, SoftSW: 0, EmacVlan: 0 BrPortIdx: 0, PromiscCount: 0
  HA mode: primary (0:0:1)
  VRT primary count: 0
  VRID: 100 version: 3
    vrip: 2000:10:1:100::222, priority: 0, state: BACKUP
    adv_interval: 1, preempt: 1, ignore_dft: 1, start_time: 3 but
    primary_adv_interval: 100, accept: 1
    vrmac: 00:00:5e:00:02:64
    vrdst: 2000:172:22:20::22
    vrgrp: 100
```

## Session failover

Session failover means that after the primary unit fails, communications sessions resume on the new primary unit with minimal or no interruption. Two categories of sessions need to be resumed after a failover:

- Sessions passing through the cluster

- Sessions terminated by the cluster

Session failover (also called session-pickup) is not enabled by default for FortiGate. See Session pickup on page 3935 for more information

Using the `session-sync-dev` option, you can select one or more FortiGate interfaces to use for synchronizing sessions as required for session pickup. See Improving session sync performance on page 3940 for more information.

After a failover the new primary unit recognizes open sessions that were being handled by the cluster. The sessions continue to be processed by the new primary unit and are handled according to their last known state.

Session-pickup has some limitations. For example, session failover is not supported for sessions being scanned by proxy-based security profiles. Session failover is supported for sessions being scanned by flow-based security profiles; however, flow-based sessions that fail over are not inspected after they fail over. For more limitations, see Pass-through sessions on page 3936.

<!-- page 3935 -->

Sessions terminated by the cluster do not failover and have to be restarted. There are some exceptions though, particularly for IPsec and Agentless VPN. For more information, see Terminated sessions on page 3939.

### Session pickup

When session-pickup is enabled, the FGCP synchronizes the primary unit's TCP session table to all cluster units. As soon as a new TCP session is added to the primary unit’s session table, that session is synchronized to all cluster units. This synchronization happens as quickly as possible to ensure the session tables remain synchronized.

If the primary unit fails, the new primary unit uses its synchronized session table to resume all TCP sessions that were being processed by the former primary unit, resulting in only minimal interruption. Under ideal conditions, all TCP sessions should be resumed. However, this is not guaranteed, and under less than ideal conditions, some TCP sessions may need to be restarted.

**To enable session pickup in the GUI:**

**1.** Go to *System > HA*. **2.** Select the Primary FortiGate and click *Edit*. **3.** Under *Cluster Settings*, enable *Session pickup*. **4.** Click *OK* to save the setting.

**To enable session pickup in the CLI:**

```
config system ha
    set session-pickup enable
end
```

### Enabling UDP, ICMP and broadcast packet session failover

By default, the FGCP does not maintain a session table for UDP, ICMP, or broadcast packets, even when session pickup is enabled. This means that the cluster does not specifically support the failover of these types of packets. However, it is possible to enable session pickup for UDP and ICMP packets. To do this, you must first enable session pickup for TCP sessions. After that, you can enable session pickup for connectionless sessions:

```
config system ha
    set session-pickup enable
    set session-pickup-connectionless enable
end
```

This configuration causes the cluster units to synchronize UDP and ICMP session tables and if a failover occurs UDP and ICMP sessions are maintained.

Although labeled as connectionless, this setting is required for QUIC (HTTP/3) failover. QUIC is a stateful, connection-oriented protocol over UDP. Without `session-pickup-connectionless` enabled, active QUIC/HTTP/3 sessions are dropped during HA failover and must be re-established.

<!-- page 3936 -->

### Enabling multicast route and session failover

HA supports IPv4 and IPv6 multicast route and session failover to ensure minimal interruption to multicast traffic. To adjust how often to synchronize the multicast routes to the secondary unit, use the following command to change the multicast TTL timer. The recommended setting to support multicast session failover is 120 seconds (2 minutes). The default setting is 600 seconds (10 minutes).

```
config system ha
    set multicast-ttl 120
end
```

The multicast TTL timer controls how long to keep synchronized multicast routes on the backup unit, ensuring they are present on the backup unit when it becomes the new primary unit after a failover. If you set the multicast TTL lower, the multicast routes on the backup unit are refreshed more often, and are therefore more likely to be accurate. However reducing this time causes route synchronization to happen more often, which could affect performance.

Multicast route and session failover can be supported in multicast-forwarding mode or multicast-routing mode.

### Disabling session pickup

If you leave session pickup disabled, the cluster doesn’t track sessions, and active sessions must be restarted or resumed after a failover. This is usually handled by TCP/IP communications.

The `session-pickup` setting does not affect session failover for sessions terminated by the cluster.

Disabling session pickup can reduce CPU and network bandwidth usage, especially if your cluster is mainly used for unsynchronized traffic. However, if session pickup is not enabled, sessions won’t resume after a failover, causing a brief interruption. Most protocols can restart sessions with minimal data loss. For instance, web users can refresh their browsers to resume browsing, but large file downloads may need to be restarted. Some protocols may require manual session restarts, like FTP file downloads.

### Pass-through sessions

This section contains information about session failover for communication sessions passing through the cluster. In general, if session pickup is enabled, session failover is supported for most TCP traffic.

| **Protocol** | **Session failover** |
|---|---|
| **Most TCP sessions** | Supported if session-pickup is enabled. See TCP session failover on page 3937 for more information. |
| **Multicast sessions** | Supported if multicast session-pickup is enabled. See Enabling multicast route and session failover on page 3936 for more information. |
| **IPv6, NAT64, and NAT66** | Supported if session-pickup is enabled. |
| **Protocol** | **Session failover** |
| **Proxy-based security profile** **sessions** | Not Supported; sessions have to be restarted. Proxy-based features require the FortiGate to maintain very large amounts of internal state information for each session. The FGCP does not synchronize this internal state information. As a result, proxy-based sessions are not failed over. Active-active clusters can resume some of these sessions after a failover. See Resume active-active HA subordinate units sessions after failover on page 3938 for more information. |
| **Flow-based security profile** **sessions** | Supported if session-pickup is enabled; however, internal state information is not synchronized so flow-based sessions that fail over are not inspected after they fail over. If both flow-based and proxy-based security profile features are applied to a TCP session, that session will not resume after a failover. |
| **UDP, ICMP, or broadcast** **sessions** | Supported if connectionless session-pickup is enabled. See Enabling UDP, ICMP and broadcast packet session failover on page 3935 for more information. This setting must be enabled to ensure QUIC (HTTP/3) session continuity during failover, as QUIC relies on UDP for transport despite being connection-oriented. |
| **GPRS Tunneling Protocol** **(GTP)** | Supported with limitations. See FortiOS Carrier GTP session failover on page 3938 for more information. |
| **SIP** | Supported for active-passive HA only. See SIP session failover on page 3938 for more information. |
| **SIMPLE or SCCP signal** **session** | Not supported; sessions have to be restarted. |
| **SSL offloading and HTTP** **multiplexing** | Not supported; sessions have to be restarted. See SSL offloading and HTTP multiplexing session failover on page 3938 for more information. |

<!-- page 3937 -->

### TCP session failover

TCP sessions that are not being processed by security profile features resume after a failover even if these sessions are accepted by security policies with security profiles. Only TCP sessions that are actually being processed by these security profile features do not resume after a failover.

- TCP sessions that are not virus scanned, web filtered, spam filtered, content archived, or are not SIP, SIMPLE, or SCCP signal traffic resume after a failover, even if they are accepted by a security policy with security profile options enabled. For example, SNMP TCP sessions through the FortiGate resume after a failover because FortiOS does not apply any security profile options to SNMP sessions.

- TCP sessions for a protocol for which security profile features have not been enabled resume after a failover even if they are accepted by a security policy with security profile features enabled. For example, if you have not enabled any antivirus or content archiving settings for FTP, FTP sessions resume after a failover.

<!-- page 3938 -->

### SIP session failover

If session pickup is enabled, the FGCP supports SIP session failover (also called stateful failover) for active passive HA.

SIP session failover replicates SIP states to all cluster units. If an HA failover occurs, all in-progress SIP calls (setup complete) and their RTP flows are maintained and the calls will continue after the failover with minimal or no interruption.

SIP calls being set up at the time of a failover may lose signaling messages. In most cases the SIP clients and servers should use message retransmission to complete the call setup after the failover has completed. As a result, SIP users may experience a delay if their calls are being set up when an HA a failover occurs. But in most cases the call setup should be able to continue after the failover.

### FortiOS Carrier GTP session failover

FortiOS Carrier HA supports GTP session failover. Once the GTP tunnel setup is completed, the primary unit synchronizes the GTP tunnel state across all cluster units. Although HA does not synchronize UDP sessions used by GTP, the new primary unit retains the GTP tunnel state information after a failover. This allows GTP UDP sessions using the same tunnel to continue to flow, albeit with certain limitations.

The limitation on packets continuing to flow is that there has to be a security policy to accept the packets. For example, if the FortiOS Carrier unit has an internal to external security policy, GTP UDP sessions using an established tunnel that are received by the internal interface are accepted by the security policy and can continue to flow. However, GTP UDP packets for an established tunnel that are received at the external interface cannot flow until packets from the same tunnel are received at the internal interface.

If you have bi-directional policies that accept GTP UDP sessions then traffic in either direction that uses an established tunnel can continue to flow after a failover without interruption.

### SSL offloading and HTTP multiplexing session failover

SSL offloading and HTTP multiplexing requires the FortiGate to maintain very large amounts of internal state information for each session. Sessions accepted by security policies containing virtual IPs or virtual servers with SSL offloading or HTTP multiplexing enabled do not resume after a failover.

### Resume active-active HA subordinate units sessions after failover

In an active-active cluster, subordinate units process sessions. After a failover, all cluster units that are still operating may be able to continue processing the sessions that they were processing before the failover. These sessions are maintained because after the failover the new primary unit uses the HA session table to continue to send session packets to the cluster units that were processing the sessions before the failover. Cluster units maintain their own information about the sessions that they are processing and this information is not affected by the failover. In this way, the cluster units that are still operating can continue processing their own sessions without loss of data.

The cluster keeps processing as many sessions as it can. But some sessions can be lost. Depending on what caused the failover, sessions can be lost in the following ways:

- A cluster unit (subordinate unit) fails. All sessions that were being processed by that cluster unit are lost.

- A link failure occurs. All sessions that were being processed through the network interface that failed are lost.

<!-- page 3939 -->

### Terminated sessions

This section contains information about session failover for communication sessions terminated by the cluster. Sessions terminated by the cluster include management sessions as well as IPsec and Agentless VPN, WAN Optimization and so on between the cluster and a client.

In general, most sessions terminated by the cluster have to be restarted after a failover. There are some exceptions though. For example, the FGCP provides failover for IPsec and Agentless VPN sessions terminated by the cluster.

The session pickup setting does not affect session failover for sessions terminated by the cluster. Also other cluster settings such as active-active or active-passive mode do not affect session failover for sessions terminated by the cluster.

| **Protocol** | **Session failover** |
|---|---|
| **Administrative or** **management connections** **such as connecting to the** **GUI or CLI, SNMP, syslog,** **communication with** **FortiManager, FortiAnalyzer** **and so on** | Not supported, sessions have to be restarted. |
| **Explicit web proxy, WCCP,** **WAN Optimization and Web** **Caching** | Not supported, sessions have to be restarted. See Explicit web proxy, explicit FTP proxy, WCCP, WAN optimization and Web Caching session failover on page 3939 for more information. |
| **IPsec VPN tunnels** **terminating at the FortiGate** | Supported. Security associations (SAs) and related IPsec VPN tunnel data is synchronized to cluster members. See IPsec VPN SA sync on page 3940 for more information. |
| **Agentless VPN tunnels** **terminating at the FortiGate** | Partially supported. Sessions are not synchronized and have to be restarted. Authentication failover and cookie failover are supported for Agentless VPN sessions. See Agentless VPN authentication failover on page 3940 for more information. |
| **PPTP and L2TP VPN** **terminating at the FortiGate** | Not supported; sessions have to be restarted. See PPTP and L2TP VPN sessions on page 3940 for more information. |

### Explicit web proxy, explicit FTP proxy, WCCP, WAN optimization and Web Caching session failover

Explicit web proxy, explicit FTP proxy, WCCP, WAN optimization and web caching sessions all require the FortiGate to maintain very large amounts of internal state information for each session. This information is not maintained and these sessions do not resume after a failover.

The active-passive HA clustering is recommended for WAN optimization. All WAN optimization sessions are processed by the primary unit only. Even if the cluster is operating in active-active mode, HA does not load-balance WAN optimization sessions.

<!-- page 3940 -->

Web cache and byte cache databases are only stored on the primary unit. These databases are not synchronized to the cluster. So, after a failover, the new primary unit must rebuild its web and byte caches. The new primary unit cannot connect to a SAS partition that the failed primary unit used.

Rebuilding the byte caches can happen relatively quickly because the new primary unit gets byte cache data from the other FortiGates that it is participating with in WAN optimization tunnels.

### IPsec VPN SA sync

The FGCP synchronizes IPsec SAs between cluster members so that if a failover occurs, the cluster can resume IPsec sessions without having to establish new SAs. The result is improved failover performance because IPsec sessions are not interrupted to establish new SAs. Also, establishing a large number of SAs can reduce cluster performance.

### Agentless VPN authentication failover

Authentication failover is supported for Agentless VPN sessions. This means that after a failover, Agentless VPN sessions can re-establish the Agentless VPN session between the Agentless VPN client and the FortiGate without having to authenticate again.

All sessions inside the Agentless VPN tunnel that were running before the failover are stopped and have to be restarted. For example, file transfers that were in progress would have to be restarted. As well, any communication sessions with resources behind the FortiGate that are started by an Agentless VPN session have to be restarted.

To support Agentless VPN cookie failover, when an Agentless VPN session starts, the FGCP distributes the cookie created to identify the Agentless VPN session to all cluster units.

### PPTP and L2TP VPN sessions

PPTP and L2TP VPNs are supported in HA mode. For a cluster you can configure PPTP and L2TP settings and you can also add security policies to allow PPTP and L2TP pass through. However, the FGCP does not provide session failover for PPTP or L2TP. After a failover, all active PPTP and L2TP sessions are lost and must be restarted.

### Improving session sync performance

Two HA configuration options are available to reduce the performance impact of enabling session-pickup:

- Reducing the number of sessions that are synchronized.

- Using more FortiGate interfaces for session synchronization.

### Reducing the number of sessions that are synchronized

When session pickup is enabled, new sessions are synced across cluster units. To reduce the number of synced sessions, enable the `session-pickup-delay` option, which only syncs sessions active for more than 30 seconds. This can reduce syncs for clusters with many short sessions, like HTTP traffic.

Use the following commands to enable a 30-second delay:

<!-- page 3941 -->

```
config system ha
    set session-pickup-delay enable
end
```

This may result in more sessions not resuming after a failover, but most short sessions can restart with minor interruption.

### Using multiple FortiGate interfaces for session synchronization

The `session-sync-dev` option allows you to choose one or more FortiGate interfaces for session synchronization, which is necessary for session pickup. Typically, session synchronization takes place over the HA heartbeat link. However, with this HA option, only the chosen interfaces are used for session synchronization, not the HA heartbeat link. If multiple interfaces are selected, the session synchronization traffic is load balanced among the selected interfaces.

Shifting session synchronization away from the HA heartbeat interface can reduce the bandwidth needed for HA heartbeat traffic, potentially enhancing the cluster’s efficiency and performance. This is particularly true if the cluster is synchronizing a large volume of sessions. Load balancing session synchronization across multiple interfaces can further boost performance and efficiency when dealing with a large number of sessions.

**To perform cluster session synchronization using the port10 and port12 interfaces:**

```
config system ha
    set session-sync-dev port10 port12
end
```

The interfaces chosen for session synchronization must be interconnected, either directly with the appropriate cable (if the cluster only contains two units) or through switches. If one of the interfaces becomes disconnected the cluster uses the remaining interfaces for session synchronization. If all of the session synchronization interfaces become disconnected, session synchronization reverts back to using the HA heartbeat link. All session synchronization traffic is between the primary unit and each subordinate unit.

Since large amounts of session synchronization traffic can increase network congestion, it is recommended to isolate this traffic from your network by using dedicated connections.
