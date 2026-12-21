---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "High Availability"
title: "FGCP"
pages: [4586, 4746]
---

# FGCP

<!-- page 4586 -->

High availability (HA) is usually required in a system where there is high demand for little downtime. There are usually hot-swaps, backup routes, or standby backup units and as soon as the active entity fails, backup entities will start functioning. This results in minimal interruption for the users.

The FortiGate Clustering Protocol (FGCP) is a proprietary HA solution whereby FortiGates can find other member FortiGates to negotiate and create a cluster. A FortiGate HA cluster consists of at least two FortiGates (members) configured for HA operation. All FortiGates in the cluster must be the same model and have the same firmware installed. Cluster members must also have the same hardware configuration (such as the same number of hard disks). All cluster members share the same configurations except for their host name and priority in the HA settings. The cluster works like a device but always has a hot backup device.

All FortiGates that are in the same HA cluster must be registered under the same FortiCare account. Registering cluster members to different FortiCare accounts will result in licensing issues and potential downtime.

## Critical cluster components

The following are critical components in an HA cluster:

- Identical heartbeat connections and interfaces: members will use this to communicate with each other. In general, a two-member cluster is most common. We recommend double back-to-back heartbeat connections (as demonstrated in the topology).

<!-- page 4587 -->

- Identical connections for internal and external interfaces: we recommend similar connections from each member to the switches for the cluster to function properly (as demonstrated in the topology).

The HA heartbeat interface communicates with each unit in the cluster using the same heartbeat interface for each member. For example, if port1 and port2 are the heartbeat interfaces for the HA cluster, then in a cluster consisting of two members:

- port1 of the primary FortiGate should be connected to port1 of the secondary FortiGate.

- port2 of the primary FortiGate should be connected to port2 of the secondary FortiGate.

## General operation

The following are best practices for general cluster operation:

- Ensure that heartbeat communication is present (see HA heartbeat interface on page 4616).

- Enable the session synchronization option in daily operation (see FGSP basic peer setup on page 4749).

- Monitor traffic flowing in and out of the interfaces.

## Failover

FGCP provides failover protection in the following scenarios:

- The active device loses power.

- A monitored interface loses a connection.

After failover occurs, the user will not notice any difference, except that the active device has changed. See Failover protection on page 4628 for more information.

## Synchronizing the configuration

FGCP uses a combination of incremental and periodic synchronization to make sure that the configuration of all cluster units is synchronized to that of the primary unit.

The following settings are not synchronized between cluster units:

- The FortiGate host name

- GUI Dashboard widgets

- HA override

- HA device priority

- The virtual cluster priority

- The system interface settings of the HA reserved management interface

- The HA default route for the reserved management interface, set using the `ha-mgmt-interface-gateway` option of the `config system ha` command

<!-- page 4588 -->

Most subscriptions and licenses are not synchronized, as each FortiGate must be licensed individually. FortiToken Mobile is an exception; they are registered to the primary unit and synchronized to the secondary units.

The primary unit synchronizes all other configuration settings, including the other HA configuration settings.

All synchronization activity takes place over the HA heartbeat link using TCP/703 and UDP/703 packets.

## Topics

The following topics provide more information about FGCP:

| **Topic** | **Summary** |
|---|---|
| Cluster operation | Defines how multiple units function as a single system using the FGCP protocol to negotiate roles and manage traffic. It includes the election logic for selecting a primary unit and configuring Active-Passive or Active-Active modes. |
| HA heartbeat | Explains the communication mechanism used to synchronize configurations and monitor peer health via "hello" packets. It details interface configuration, timing intervals, and how lost packets trigger a failover. |
| Session synchronization and failover | Describes the automatic transfer of traffic to a standby unit if the primary device fails. It focuses on session synchronization and pickup to preserve active user connections with minimal interruption. |
| Management access | Details how to establish reliable administrative connections to all cluster members using In-band or Out-of-band methods. It explains reserving dedicated interfaces to isolate management traffic from production data. |
| Maintenance | Covers procedures for upgrading firmware securely while minimizing downtime. It outlines standard upgrade paths as well as multi-version clusters for testing new firmware in a mixed environment. |
| Advanced operations | Explores complex scenarios like geographically distributed HA and clustering over managed switches. It addresses specialized needs such as Virtual MAC assignment and handling asymmetric routing or mixed power supplies. |
| Troubleshooting | Provides diagnostic steps and CLI commands to identify formation errors and synchronization discrepancies. It includes procedures for manually forcing failovers to test redundancy and verifying cluster health. |
| Best practices | Lists architectural standards to eliminate single points of failure, such as using redundant, isolated heartbeat links. It recommends performance optimizations like filtering session synchronization and ensuring hardware consistency. |

<!-- page 4589 -->

## Cluster operation

Cluster operation defines how multiple FortiGate units function together as a cohesive High Availability (HA) system using the FortiGate Clustering Protocol (FGCP). This operational framework governs how cluster members communicate, negotiate roles (Primary versus Secondary), and manage network traffic.

Key aspects of cluster operation include:

- **Operating Modes**: Defining whether standby units are passive or actively processing traffic.

- **Traffic Management**: utilizing load balancing schedules to distribute specific security tasks.

- **Virtualization**: Segmentation of the cluster into virtual clusters for granular VDOM control.

- **Election Logic**: The deterministic criteria used to select the primary unit during startup or failover events.

The following sections provide detailed configuration guidelines and behavioral insights for these components:

| **Topic** | **Summary** |
|---|---|
| HA primary unit selection criteria | The strict logic and hierarchy the FortiGate uses to deterministically elect a Primary unit during startup or recovery. |
| HA active-passive cluster setup | The standard redundancy model where one unit handles all traffic while the other remains in standby, ready to take over instantly if the primary fails |
| HA active-active cluster setup | A performance-oriented configuration where both units actively process traffic, allowing you to leverage the resources of the secondary unit for specific security tasks. |
| Single FortiGuard license for FortiGate A-P HA cluster | Specific configuration details for sharing a single service license across cluster units using a Virtual Serial Number (vSN) on supported models. |
| HA virtual cluster setup | An advanced strategy using Virtual Domains (VDOMs) that allows different units to act as the Primary for different logical network segments, maximizing hardware utilization without the complexity of full Active-Active mode. |

### HA primary unit selection criteria

In a FGCP HA setup, cluster members must negotiate to determine who will become the primary unit upon connecting to the HA cluster. Once a primary unit is identified, all other members become subordinate (or secondary) members.

### When does primary unit selection occur?

Primary unit selection occurs whenever a new unit joins the HA cluster or the primary unit leaves the HA cluster. It also occurs whenever a monitored interface status changes.

This can occur when:

- Two or more units initially form a new HA cluster.

- A new unit joins an existing HA cluster.

- A device failover takes place, where the primary unit fails due to a device failure.

<!-- page 4590 -->

- A link failover takes place, where a monitored interface on any unit either fails or is restored.

### Relevant configurations

Configurations that can impact the HA primary unit section are listed below:

| Priority | A value between 0-255 assigned to this unit. A higher number indicates higher priority. By default, priority is 128. Priority value does not get synchronized to other HA members. |
|---|---|
| Monitor | Interface(s) to check for a physical link failure. The following interface types are supported: • Physical interfaces • Aggregate interfaces • Redundant interfaces • Software-switch members |
| Override | Enable to prioritize priority value over uptime in HA primary unit selection. Disable to prioritize uptime over priority value. This setting is disabled by default. To ensure optimal performance and consistent behavior in your FortiGate HA cluster, it is strongly recommended that you standardize the override configuration across all cluster members. Specifically, override should be either uniformly enabled or disabled on all cluster units. Mixed configurations can lead to conflicts and unpredictable primary unit elections, which may impact cluster stability and manageability. |

**From CLI:**

```
config system ha
    set priority <integer>
    set monitor <interface list>
    set override {enable | disable}
end
```

**From GUI:**

On the *System > HA* page:

<!-- page 4591 -->

### Primary unit selection criteria

If the HA override setting is *disabled* on all cluster members, the primary unit will be selected based on the following order:

If the HA override setting is *enabled* on all cluster members, the primary unit will be selected based on the following order:

<!-- page 4592 -->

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

The wait time range is 0 to 3600 seconds (default = 0, meaning no delay). The `override-wait-time` setting can only be configured when `override` is enabled. When `override` is disabled, the command is hidden and has no effect.

<!-- page 4593 -->

The `override-wait-time` setting is not synchronized among HA cluster members. You must configure it manually on each cluster unit individually.

**When the wait time is active**

The override wait time is only activated after a unit boots up (reboots). It is not activated after a failover triggered by a monitored interface failure or when HA mode is changed from standalone to A-P or A-A mode.

Prior to FortiOS 8.0.1, primary selection during the override wait time used a reverse-priority method where the booted unit was temporarily treated as having the lowest priority. Starting in FortiOS 8.0.1, primary selection during the wait time is based on HA uptime instead.

**Primary selection during override wait time**

In FortiOS 8.0.1 and later, primary unit selection during the override wait time uses HA uptime rather than reverse priority. The cluster member with the longest HA uptime remains primary until the wait time expires.

This behavior is particularly useful in Zero Touch Provisioning (ZTP) deployments, where the primary unit is typically powered on first and requires uninterrupted access to FortiManager or FortiCloud during initial provisioning. Because the unit that boots first has the longest HA uptime, it remains primary during the wait period, allowing provisioning to complete successfully.

The `ha-uptime-diff-margin` setting is not applied during the override wait time. Primary selection is based solely on HA uptime.

**Behavior during the wait time**

When `override-wait-time` is active, the primary unit is selected based on HA uptime rather than reverse priority. The cluster member with the longest HA uptime remains the primary unit during the wait period, regardless of its configured HA priority.

This behavior prevents unnecessary failovers when a higher-priority unit joins the cluster shortly after booting, giving it time to synchronize sessions and prepare to process traffic before taking over.

After the wait time expires, the cluster renegotiates and the unit with the highest configured HA priority becomes the primary unit. The new primary unit sends gratuitous ARP packets, and traffic is directed to the new primary unit.

**Emergency failover is not delayed**

The override wait time does not delay emergency failovers. If a monitored interface fails or another critical condition occurs, the unit can become the primary unit immediately, regardless of the remaining wait time.

**Simultaneous boot behavior**

When both units boot at approximately the same time with `override-wait-time` set to a non-zero value, the cluster selects the primary unit based on HA uptime during the wait period. If one unit boots slightly earlier, it typically remains primary because it has the longer uptime.

<!-- page 4594 -->

After the wait time expires, the cluster renegotiates and the unit with the highest configured HA priority becomes the primary unit.

To avoid unnecessary failovers during scenarios where cluster members are expected to boot simultaneously, such as disaster recovery testing or recovery from a power outage, consider setting `override-wait-time` to `0`.

When the override wait time is active, the `diagnose sys ha history read` command may show that a unit was selected as primary because the `OVERRIDE_WAIT` flag is set on the peer member. Once the wait time expires, the output shows the higher-priority unit selected based on its override priority.

### Viewing the role of the unit

After HA primary unit selection has completed, you can view the HA role of each unit in various ways.

- In the GUI, go to *System > HA* to view the members in the cluster and the role for each member.

- In the CLI, the prompt displays the current HA role of the device. The display will automatically update after failover.

```
FGT_A(Primary) login: admin
Password:
Verifying password...
Welcome!
FGT_A(Primary) #
FGT_B(Secondary) login: admin
Password:
Verifying password...
Welcome!
FGT_B(Secondary) #
```

- In the CLI, run `get system ha status`. The role of each unit is displayed:

```
# get system ha status
…
Primary: FG101FTK19xxxxx7, HA operating index = 0
Secondary: FG101FTK19xxxxx8, HA operating index = 1
```

- In the CLI, run `diagnose sys ha status`. The role of each unit is displayed.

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

<!-- page 4595 -->
When `override-wait-time` is active, the `Primary selected using` history may indicate that the `OVERRIDE_WAIT` flag was used during primary selection. In FortiOS 8.0.1 and later, this selection is based on HA uptime during the wait period. After the wait time expires, the output shows the higher-priority unit selected based on its override priority.

```
...
Primary selected using:
    <2026/09/24 14:31:28> vcluster-1: FG101FTK19003737 is selected as the primary because
OVERRIDE_WAIT flag is set on peer member FG101FTK19002788.
    <2026/09/24 14:29:48> vcluster-1: FG101FTK19003737 is selected as the primary because it's the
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

The last two lines of the output display status information about each cluster unit including the `uptime`. The `uptime` is the age difference in seconds between the two units in the cluster.

<!-- page 4596 -->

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

### HA active-passive cluster setup

An HA Active-Passive (A-P) cluster can be set up using the GUI or CLI.

FortiGate A-P HA cluster supports sharing a single FortiGuard service license for both cluster units. See Single FortiGuard license for FortiGate A-P HA cluster on page 4600.

This example uses the following network topology:

**To set up an HA A-P cluster using the GUI:**

**1.** Make all the necessary connections as shown in the topology diagram. **2.** Log into one of the FortiGates.

<!-- page 4597 -->

**3.** Go to *System > HA* and set the following options:

| **Option** | **Value** |
|---|---|
| Mode | Active-Passive |
| Device priority | 128 or higher |
| Group ID | 1 The group ID must be the same in all HA members in order to form a cluster. The group ID can impact the definition of the virtual MAC addresses of interfaces. See Determining VMAC addresses for more details. |

> The group ID must be the same in all HA members in order to form a cluster. The group ID can impact the definition of the virtual MAC addresses of interfaces. See Determining VMAC addresses for more details.

| Group name | Example_cluster |
|---|---|
| Password | ******** |
| Heartbeat interfaces | ha1 and ha2 |

Except for the device priority, these settings must be the same on all FortiGates in the cluster.

**4.** Leave the remaining settings as their default values. They can be changed after the cluster is in operation. **5.** Click *OK*. The FortiGate negotiates to establish an HA cluster. Connectivity with the FortiGate may be temporarily lost as the HA cluster negotiates and the FGCP changes the MAC addresses of the FortiGate's interfaces. **6.** Factory reset the other FortiGate that will be in the cluster, configure GUI access, then repeat steps 1 to 5, omitting setting the device priority, to join the cluster.

<!-- page 4598 -->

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

**5.** Leave the remaining settings as their default values. They can be changed after the cluster is in operation. **6.** Repeat steps 1 to 5 on the other FortiGate devices to join the cluster, giving each device a unique hostname.

### HA active-active cluster setup

An HA Active-Active (A-A) cluster can be set up using the GUI or CLI.

An A-A cluster supports interfaces in DHCP mode, but not interfaces in PPPoE mode. If an interface is in PPPoE mode, then the Active-Active option will not appear in the *Mode* selection. FGCP in A-A mode cannot load balance any sessions that traverse NPU VDOM links or regular VDOM links. If Active-Active session load balancing between VDOMs is required, use an external router to handle the inter-VDOM routing.

This example uses the following network topology:

**To set up an HA A-A cluster using the GUI:**

**1.** Make all the necessary connections as shown in the topology diagram. **2.** Log into one of the FortiGates.

<!-- page 4599 -->

**3.** Go to *System > HA* and set the following options:

| Mode | Active-Active |
|---|---|
| Device priority | 128 or higher |
| Group ID | 1 The group ID must be the same in all HA members in order to form a cluster. The group ID can impact the definition of the virtual MAC addresses of interfaces. See Determining VMAC addresses for more details. |

> The group ID must be the same in all HA members in order to form a cluster. The group ID can impact the definition of the virtual MAC addresses of interfaces. See Determining VMAC addresses for more details.

| Group name | Example_cluster |
|---|---|
| Password | ******** |
| Heartbeat interfaces | ha1 and ha2 |

Except for the device priority, these settings must be the same on all FortiGates in the cluster.

**4.** Leave the remaining settings as their default values. They can be changed after the cluster is in operation. **5.** Click *OK*. The FortiGate negotiates to establish an HA cluster. Connectivity with the FortiGate may be temporarily lost as the HA cluster negotiates and the FGCP changes the MAC addresses of the FortiGate's interfaces. **6.** Factory reset the other FortiGate that will be in the cluster, configure GUI access, then repeat steps 1 to 5, omitting setting the device priority, to join the cluster.

<!-- page 4600 -->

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

**5.** Leave the remaining settings as their default values. They can be changed after the cluster is in operation. **6.** Repeat steps 1 to 5 on the other FortiGate devices to join the cluster.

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

For information about RMAing the HA cluster, see Replacing a failed cluster unit on page 4743.

<!-- page 4601 -->

**To register the FortiGates and associated contract:**

**1.** Log in to the FortiCloud support portal. **2.** In the *Dashboard*, click *Register Now* to register a device and contract. **3.** In the *Registration* field, enter the one of the FortiGate's serial numbers. Do not enter the service contract registration code, license certificate number, or asset transfer token. **4.** Set the end user type, then click *Next*. **5.** Enter the FortiCloud key from the FortiGate in the *FortiCloud Key* field, and the Registration Code from the service entitlement document in the *Contract* field.

**6.** Configure the remaining settings as needed then click *Next*.

**7.** Check the HA vSN and the serial number of the second device, then click *Next*. **8.** Review the configuration, then click *Done* to complete the registration.

<!-- page 4602 -->

The vSN is registered in *Asset Management* with service entitlement. The individual FortiGates cannot be managed.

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

<!-- page 4603 -->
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

<!-- page 4604 -->
**3.** Furthermore, the service contract will be associated with the vSN and can be viewed on the *System >* *FortiGuard* page.

Do not change the HA mode from A-P to A-A when `logical-sn` is enabled. This will result in the FortiGate losing its vSN. Disabling `logical-sn` will also result in losing the vSN. As a result, service entitlements will no longer be registered to the HA cluster.

### HA virtual cluster setup

Virtual clustering is an extension of FGCP HA to allow multiple clusters to be formed between your HA members. In effect, each cluster consists of the same HA members, with the option to prioritize different members as the primary unit. Each cluster operates as its on active-passive FGCP HA cluster, with different virtual domains residing in the virtual cluster. The following custom settings can be configured per cluster:

```
config system ha
    config link-group
        edit <name>
            set *member <string>
            set min-members <integer>
        next
    end
    set link-group-monitor <string>
end
```

<!-- page 4605 -->
| **Option** | **Description** |
|---|---|
| `config link-group` | Configure link group table. |
| `edit <name>` | Name of the link group. |
| `*member <string>` | Member interfaces in this link group. |
| `min-members <integer>` | Minimum number of members that must be up before this link group is considered up. Enter an integer value from 1 to 64 (default = 1). |
| `link-group-monitor` `<string>` | Link groups to check for port monitoring. |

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
            set link-group-monitor <group_1>, ... [group_n]
        next
    end
end
```

| **Option** | **Description** |
|---|---|
| `override {enable \| disable}` | Enable/disable override and increase the priority of the unit that should always be the primary. |
| `priority <integer>` | Increase the priority to select the primary unit (0 - 255, default = 128). |
| `vdom <vdom_1>, ... [vdom_n]` | Set the virtual domains in the virtual cluster. |
| `monitor <interface_1>, ...` `[interface_n]` | Set the interfaces to check for port monitoring (or link failure). |
| `pingserver-monitor-interface` `<interface_1>, ...` `[interface_n]` | Set the interfaces to check for remote IP monitoring. |
| `link-group-monitor <group_` `1>, ... [group_n]` | Enter the name of the link groups to check for port monitoring. |

Active-passive virtual clustering uses VDOM partitioning to send traffic for some VDOMs to the primary FortiGate and traffic for other VDOMs to the secondary FortiGates. Traffic distribution between FortiGates can potentially improve throughput. If a failure occurs and only one FortiGate continues to operate, all traffic fails over to that FortiGate, similar to normal HA. If the failed FortiGates rejoin the cluster, the configured traffic distribution is restored.

<!-- page 4606 -->

In an active-passive virtual cluster of two FortiGates, the first and second FortiGates share traffic processing according to the VDOM partitioning configuration. The following is an example of two virtual clusters, with each member acting as primary for different vclusters.

If you add a third or fourth FortiGate, the first and second FortiGates process all traffic and the other one or two FortiGates operate in standby mode. If the first or second FortiGate fails, one of the other FortiGates becomes the new primary or secondary FortiGate and begins processing traffic.

For better load balancing, it is recommended to have as many vclusters as there are HA members. This way, each HA member can be a primary unit for each cluster, thereby processing traffic while standing by for the other vcluster as secondary. The following is an example of four FortiGates in an FGCP cluster, with four vclusters and four VDOMs. Each FortiGate is the primary unit for a vcluster and actively processes traffic as the primary member.

The VLANs shown in this diagram (vl1-vl8) each belong to a single VDOM and are associated with parent interfaces in the same virtual cluster. This diagram does not depict interfaces or VLANs spanning multiple virtual clusters, as that configuration is not supported. See Limitations on page 4607.

### Virtual clustering and heartbeat interfaces

The HA heartbeat provides the same HA services in a virtual clustering configuration as in a standard HA configuration. One set of HA heartbeat interfaces provides HA heartbeat services for all of the VDOMs in the

<!-- page 4607 -->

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

<!-- page 4608 -->

The root VDOM can only be associated with virtual cluster 1. The VDOM that is assigned as the management VDOM can also only be associated with virtual cluster 1.

**To set up an HA virtual cluster using the GUI:**

**1.** Make all the necessary connections as shown in the topology diagram. **2.** Configure a regular A-P cluster: **a.** Log in to one of the FortiGates. **b.** Go to *System > HA* and set the following options:

| Mode | Active-Passive |
|---|---|
| Device priority | 128 or higher |
| Group name | Example_cluster |
| Heartbeat interfaces | ha1 and ha2 |

Except for the device priority, these settings must be the same on all FortiGates in the cluster. **c.** Leave the remaining settings as their default values. They can be changed after the cluster is in operation. **d.** Click *OK*. The FortiGate negotiates to establish an HA cluster. Connectivity with the FortiGate may be temporarily lost as the HA cluster negotiates and the FGCP changes the MAC addresses of the FortiGate's interfaces. **e.** Factory reset the other FortiGate that will be in the cluster, configure GUI access, then repeat step 2 (omitting setting the device priority) to join the cluster. **3.** On the primary FortiGate, go to *System > Settings > General* and enable *Virtual domains*.

<!-- page 4609 -->

**4.** Click *Apply*. You will be logged out of the FortiGate. **5.** Log back in to the FortiGate, and ensure that you are in the global VDOM. **6.** Create the eng_vdm VDOM: **a.** Go to *System > VDOM* and click *Create New*. The *New Virtual Domain* pane opens. **b.** Enter the name in the *Virtual Domain* field, then click *OK*. **7.** Implement a virtual cluster by moving the new VDOM to virtual cluster 2: **a.** Go to *System > HA* and enable *VDOM Partitioning*. **b.** In the table, click *Create New*. The *New Virtual Cluster* pane opens. **c.** Click the *+* and add the *eng_vdm* VDOM. **d.** Click *OK* to save the virtual cluster.

**e.** Click *OK* to save the HA configuration.

**To set up an HA virtual cluster using the CLI:**

**1.** Make all the necessary connections as shown in the topology diagram. **2.** Configure a regular A-P cluster. See HA active-passive cluster setup on page 4596. **3.** Enable VDOMs:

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

<!-- page 4610 -->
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

This example assumes an A-P cluster and VDOMs have already been configured. See HA active-passive cluster setup on page 4596 and Virtual Domains on page 4307 for more information.

For each virtual cluster, this example assumes that unit 1 has an HA priority of 200, while unit 2 has an HA priority of 100. By default, unit 1 will be the primary cluster member of all the virtual clusters.

**To configure multiple virtual clusters in the GUI:**

**1.** Go to *System > HA* and enable *VDOM Partitioning*. **2.** Create a virtual cluster: **a.** In the table, click *Create New*. The *New Virtual Cluster* pane opens. **b.** Set the *Device priority* to *200*. **c.** Click the *+* and add the *Virtual domains*. **d.** Optionally, click the *+* and add the *Monitor interfaces*. **e.** Click *OK*. **3.** Repeat step 2 to create the remaining virtual clusters. **4.** Click *OK* to save the HA configuration. The *HA* page summary displays the multiple virtual clusters, each with a *Primary* and *Secondary* HA member. **5.** Edit the priority settings for the secondary members to be 100: **a.** Select the *Secondary* member in the table, and click *Edit*. **b.** Set the *Priority* to *100*. **c.** Click *OK*.

<!-- page 4611 -->

**6.** Repeat step 5 for the remaining secondary members.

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

<!-- page 4612 -->
### HA and load balancing

FGCP active-active HA uses a technique similar to unicast load balancing where the primary unit is associated with the cluster HA virtual MAC addresses and cluster IP addresses. The primary unit is the only cluster unit that receives packets sent to the cluster. The primary unit uses a load balancing schedule to distribute sessions to all cluster units (including the primary unit). Subordinate unit interfaces retain their actual MAC addresses, and the primary unit communicates with the subordinate units using these MAC addresses. Packets exiting the subordinate units proceed directly to their destination and do not pass through the primary unit.

By default, active-active HA load balancing distributes proxy-based security profile processing to all cluster units. Proxy-based security profile processing is CPU and memory-intensive, so FGCP load balancing may result in higher throughput because resource-intensive processing is distributed among all cluster units.

The following proxy-based security profile processing is load balanced:

- Virus scanning

- Web filtering Email filtering

- 

- Data Loss prevention (DLP) of HTTP, FTP, IMAP, IMAPS, POP3, POP3S, SMTP, SMTPS, IM, and NNTP sessions accepted by firewall policies

Other features enabled in firewall policies such as endpoint security, traffic shaping, and authentication have no effect on active-active load balancing.

Active-active HA load balancing does not support software switches. See Software switch on page 306.

The `load-balance-all` option can be enabled to have the primary unit load balance all TCP sessions. Load balancing TCP sessions increases overhead and may actually reduce performance. This setting is disabled by default.

**To configure TCP session load balancing:**

```
config system ha
    set load-balance-all {enable | disable}
end
```

NP6 and NP7 processors can offload and accelerate load balancing. See NP session offloading in HA active-active configuration for more information.

During active-active HA load balancing, the primary unit uses the configured load balancing schedule to determine which cluster unit will process a session. The primary unit stores the load balancing information for each load balanced session in the cluster load balancing session table. Using the information in this table, the primary unit can then forward all of the remaining packets in each session to the appropriate cluster unit. The load balancing session table is synchronized among all cluster units.

ICMP, multicast, and broadcast sessions are never load balanced and are always processed by the primary unit. The following sessions are only processed by the primary unit:

<!-- page 4613 -->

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
| None | Use no load balancing. Select this option when the cluster interfaces are connected to load balancing switches. The primary unit does not load balance traffic, and the subordinate units process incoming traffic that does not come from the primary unit. For all other load balancing schedules, all traffic is received first by the primary unit and then forwarded to the subordinate units. The subordinate units only receive and process packets sent from the primary unit. |
| **Schedule** | **Description** |
| Least connection | Distribute network traffic to the cluster unit currently processing the fewest connections. |
| Round robin | Distribute network traffic to the next available cluster unit. |
| Weighted round robin | This is similar to round robin, but weighted values are assigned to each cluster unit based on their capacity and how many connections they are currently processing. For example, the primary unit should have a lower weighted value because it handles scheduling and forwards traffic. Weighted round robin distributes traffic more evenly because units that are not processing traffic will be more likely to receive new connections than units that are very busy. |
| Random | Randomly distribute traffic to cluster units. |
| IP | Distribute traffic to cluster units based on the source and destination IP of the packet. |
| IP port | Distribute traffic to cluster units based on based on the source IP, source port, destination IP, and destination port of the packet. |

<!-- page 4614 -->

Once a packet has been propagated to a subordinate unit, all packets are part of that same communication session are propagated to that same subordinate unit. Traffic is distributed according to the communication session, not just an individual packet.

Any subordinate unit that receives a forwarded packet processes it without applying load balancing. Note that subordinate units are still considered to be active because they perform routing, virus scanning, and other tasks on their share of the traffic. Active subordinate units share their session and link status information with all cluster units. Active subordinate units do not make load balancing decisions.

The primary unit is responsible for the load balancing process, and still performs other FortiGate tasks. Depending on the load balancing schedule used, the primary unit may assign itself a smaller share of the total load.

### Active-active failover

If a subordinate unit fails, the primary unit redistributes the sessions that the subordinate was processing among the remaining active cluster members. If the primary unit fails, the subordinate units negotiate to select a new primary unit. The new primary unit continues to distribute packets among the remaining active cluster units.

Failover works in a similar way if the cluster consists of only two units. If the primary unit fails, the subordinate unit negotiates and becomes the new primary unit. If the subordinate unit fails, the primary unit processes all traffic. In both cases, the single remaining unit continues to function as a primary unit, maintaining the HA virtual MAC address for all of its interfaces.

### HTTPS sessions and active-active load balancing

In proxy inspection mode, active-active HA does not load balance HTTPS sessions that have SSL deep packet scanning or certificate inspection enabled. For example, when proxy inspection is triggered for HTTPS traffic in web or AV filtering, the traffic must be processed by the primary HA unit in proxy inspection mode.

<!-- page 4615 -->

FortiGate identifies HTTPS sessions as all sessions received on the HTTPS TCP port. The default HTTPS port is 443. If the HTTPS port is changed in the SSL/SSH inspection profile applied in the firewall policy, FGCP stops load balancing all sessions that use the custom HTTPS port.

HTTPS traffic passing through a firewall policy that does not meet the proxy inspection mode criteria can still be load balanced when `load-balance-all` is enabled. HTTPS traffic passing through flow-based inspection does not have this limitation.

## HA heartbeat

The HA heartbeat allows cluster units to communicate with each other. The heartbeat consists of hello packets that are sent at regular intervals by the heartbeat interface of all cluster units. The hello packets describe the state of the cluster unit (including communication sessions) and are used by other cluster units to keep the cluster synchronized. While the cluster is operating, the HA heartbeat confirms that all cluster units are functioning normally.

Key aspects of the HA Heartbeat include:

- **Synchronization**: The heartbeat link transports session information, configuration changes, kernel routing tables, and IPsec keys to ensure all units are aligned.

- **Communication Protocols**: Standard heartbeats utilize specific Layer 2 Ethernet frames (EtherTypes 0x8890, 0x8891, and 0x8893) to identify different types of synchronization traffic.

- **Addressing**: The cluster automatically creates virtual interfaces in a hidden VDOM (vsys_ha) and assigns them link-local IPv4 addresses (169.254.0.x) to facilitate communication.

- **Failover Detection**: The system monitors the heartbeat interval and lost threshold; if a peer stops sending packets for a specified duration, it is declared dead, triggering a failover.

The following sections provide detailed configuration guidelines and behavioral insights for HA heartbeat:

| **Topic** | **Summary** |
|---|---|
| HA heartbeat interface | The standard configuration for physical appliances where Layer 2 Ethernet frames are used on dedicated interfaces to broadcast heartbeat and synchronization data. |
| HA for cloud and virtual environments | An alternative configuration for cloud and virtual environments that do not support Layer 2 broadcasts, instead utilizing Layer 3 IP packets to maintain the cluster connection. Once Unicast communication is established, the focus shifts to synchronization; because cluster members often reside in different physical locations or availability zones, they require unique settings that must be excluded from synchronization. |
| Advanced HA heartbeat settings | Tailors cluster behavior to specific network environments by adjusting interval thresholds for precise failover control, modifying startup wait times for stability in high-latency sites, and applying encryption to prevent injection attacks |
| Heartbeat bandwidth requirements | The throughput capacity needed for the heartbeat link, which is primarily driven by session synchronization traffic and can surge significantly during failover events or when a new unit joins the cluster. |
| **Topic** | **Summary** |
| Heartbeat packet EtherTypes | The use of specific, non-standard Layer 2 protocol identifiers (such as 0x8890 through 0x8893) to distinguish between different HA functions like hello packets, session sync, and configuration management. |
| FGCP internal communication and IP assignment | The automatic assignment of virtual Link-Local IPv4 addresses (169.254.0.x) to hidden internal interfaces, allowing cluster members to route management traffic and logs between units despite using Layer 2 transport. |
| Troubleshooting heartbeat packets | The diagnostic process of verifying cluster communication, often involving packet sniffing for specific EtherTypes to ensure that intermediate switches are not blocking the Layer 2 frames required for HA. |

<!-- page 4616 -->

### HA heartbeat interface

HA heartbeat packets are Layer 2 Ethernet frames that use EtherType values of 0x8890 and 0x8891 rather than 0x0800 for normal 802.3 IP packets. The default time interval between HA heartbeats is 200 ms.

As a best practice, it is recommended to isolate the heartbeat devices from the user networks by connecting the heartbeat devices to a dedicated switch that is not connected to any network. The heartbeat packets contain sensitive information about the cluster configuration and may use a considerable amount of network bandwidth. If the cluster consists of two FortiGates, connect the heartbeat device interfaces back-to back using a crossover cable. If there are more than two FortiGates, each heartbeat interface should be connected to a dedicated switch. For example, in a four-member HA cluster with two heartbeat interfaces, there would be two switches (one switch dedicated to each interface).

Upon starting up, a FortiGate configured for HA broadcasts HA heartbeat hello packets from its HA heartbeat interface to find other FortiGates configured to operate in HA mode. If two or more FortiGates operating in HA mode connect with each other, they compare HA configurations (mode, password, and group ID). If the HA configurations match, then the units negotiate to form a cluster.

The HA heartbeat interface communicates with each unit in the cluster using the same heartbeat interface for each member. For example, if port1 and port2 are the heartbeat interfaces for the HA cluster, then in a cluster consisting of two members:

- port1 of the primary FortiGate should be connected to port1 of the secondary FortiGate.

- port2 of the primary FortiGate should be connected to port2 of the secondary FortiGate.

### Configuring an HA heartbeat interface

A heartbeat interface is an Ethernet network interface in a cluster that is used by the FGCP for HA heartbeat communications between cluster units.

By default, two interfaces are configured to be heartbeat interfaces on most FortiGate models. The heartbeat interface configuration can be changed to select an additional or different heartbeat interface. It is possible to select only one heartbeat interface; however, this is not a recommended configuration (see Split brain scenario on page 4731).

<!-- page 4617 -->

Another important setting in the HA configuration is the heartbeat interface priority. In all cases, the heartbeat interface with the highest priority is used for all HA heartbeat communication. If the interface fails or becomes disconnected, then the selected heartbeat interface with the next highest priority handles all HA heartbeat communication.

If more than one heartbeat interface has the same priority, the heartbeat interface with the highest priority that is also highest in the heartbeat interface list is used for all HA heartbeat communication. If this interface fails or becomes disconnected, then the selected heartbeat interface with the highest priority that is next highest in the list handles all heartbeat communication (see Selecting heartbeat packets and interfaces on page 4617).

The default heartbeat interface configuration sets the priority of both heartbeat interfaces to 50, and the range is 0 to 512. When selecting a new heartbeat interface, the default priority is 0. The higher the number, the higher the priority.

In most cases, the default heartbeat interface configuration can be maintained as long the heartbeat interfaces are connected. Configuring HA heartbeat interfaces is the same for virtual clustering and for standard HA clustering. Up to eight heartbeat interface can be selected. This limit only applies to FortiGates with more than eight physical interfaces.

Heartbeat communications can be enabled on physical interfaces, but not on switch ports, VLAN subinterfaces, IPsec VPN interfaces, redundant interfaces, or 802.3ad aggregate interfaces.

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

### Selecting heartbeat packets and interfaces

HA heartbeat hello packets are sent constantly by all of the enabled heartbeat interfaces. Using these hello packets, each cluster unit confirms that the other cluster units are still operating. The FGCP selects one of the

<!-- page 4618 -->

heartbeat interfaces to be used for communication between the cluster units. This interface is used for heartbeat communication and is based on the linkfail states of the heartbeat interfaces, the heartbeat interface priority, and the interface index. The connected heartbeat interface with the highest priority is selected for heartbeat communication.

If more than one connected heartbeat interface has the highest priority, then the FGCP selects the heartbeat interface with the lowest interface index. The interface index order is visible in the CLI by running the `diagnose` `netlink interface list` command.

If the interface that is processing heartbeat traffic fails or becomes disconnected, the FGCP uses the same criteria to select another heartbeat interface for heartbeat communication. If the original heartbeat interface is fixed or reconnected, the FGCP selects this interface again for heartbeat communication.

The HA heartbeat interface communicates cluster session information, synchronizes the cluster configuration, synchronizes the cluster kernel routing table, and reports individual cluster member statuses. The HA heartbeat constantly communicates HA status information to make sure that the cluster is operating properly.

### Separating heartbeat interfaces from traffic ports

As a best practice, it is recommended to isolate the heartbeat devices from the user networks by connecting the heartbeat devices to a dedicated switch that is not connected to any network. The heartbeat packets contain sensitive information about the cluster configuration and may use a considerable amount of network bandwidth. If the cluster consists of two FortiGates, connect the heartbeat device interfaces back-to back using a crossover cable. If there are more than two FortiGates, each heartbeat interface should be connected to a dedicated switch. For example, in a four-member HA cluster with two heartbeat interfaces, there would be two switches (one switch dedicated to each interface).

HA heartbeat and data traffic is supported on the same cluster interface. While these configurations are allowable, they are not recommended.

- **NAT mode**: if the heartbeat interfaces are used for processing network traffic, then the interface can be assigned any IP address. The IP address does not affect HA heartbeat traffic.

- **Transparent mode**: the heartbeat interface can be connected to the network with management access enabled on the same interface. A management connection would then be established to the interface using the transparent mode management IP address. This configuration does not affect HA heartbeat traffic.

### Adding a backup heartbeat interface

At least one heartbeat interface must be selected for the HA cluster to function correctly. This interface must be connected to all the units in the cluster. If heartbeat communication is interrupted and cannot fail over to a second heartbeat interface, then the cluster units will not be able to communicate with each other and more than one cluster unit may become a primary unit. As a result, the cluster stops functioning normally because multiple devices on the network may be operating as primary units with the same IP and MAC addresses creating a split brain scenario. See Split brain scenario on page 4731 for more information.

A backup heartbeat interface is available to help prevent split-brain scenarios.

The backup heartbeat can be configured in the GUI on the *System > HA* page, or in the CLI:

```
config system ha
    set backup-hbdev <interface(s)>
end
```

<!-- page 4619 -->
The backup heartbeat is a dedicated interface that is automatically used when a secondary unit detects no heartbeats from the primary unit through the heartbeat interface(s). The backup heartbeat interface is no longer used when the secondary unit detects a heartbeat again.

Consider the following when using a backup heartbeat interface:

- A split-brain happens specifically when the secondary unit cannot detect heartbeats from the primary unit, and it promotes itself to primary. Therefore, the `backup-hbdev` is used only when the secondary unit cannot detect heartbeats. When the `backup-hbdev` is in use, the setting cannot be changed.

- The backup heartbeat interface does not bind to the virtual `port_ha` interface. Its main purpose is to operate efficiently to maintain the HA cluster and continue the flow of traffic. Therefore, some functions are not available by design.

- Configuration changes are not synchronized to the secondary member in the HA cluster while the backup heartbeat interface is in use.

- Without using `session-sync-dev`, the `session-sync` and `session-pickup` events will not occur.

### HA for cloud and virtual environments

In virtual machine (VM) and cloud environments that do not support heartbeat communication with Layer 2 Ethernet frames (see HA heartbeat interface on page 4616), you can set up a Layer 3 unicast HA heartbeat when configuring HA and VDOM Exceptions to manage necessary configuration differences between the cluster members.

### Unicast HA heartbeat

This method allows the HA cluster to form by sending heartbeat packets directly to a specified Peer IP address. This requires enabling the feature and adding a peer IP address. The peer IP address is the IP address of the HA heartbeat interface of the other FortiGate VM in the HA cluster.

**Prerequisites and constraints:**

- Unicast HA is only supported between two FortiGate VMs in active-passive (A-P) mode.

- The heartbeat interfaces must be connected to the same network, and the IP addresses must be added to these interfaces.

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

<!-- page 4620 -->
### VDOM exceptions

VDOM exceptions are settings that can be selected for specific VDOMs or all VDOMs that are not synchronized to other HA members. This can be required when cluster members are not in the same physical location, subnets, or availability zones in a cloud environment.

Some examples of possible use cases include:

- You use different source IP addresses for FortiAnalyzer logging from each cluster member. See Override FortiAnalyzer and syslog server settings on page 4698 for more information.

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

| **Option** | **Description** |
|---|---|
| `object` | The name of the configuration object that can be configured independently for some or all of the VDOMs. See Objects on page 4621 for a list of available settings and resources. |
| `scope` | Determine if the specified object is configured independently for all VDOMs or a subset of VDOMs. • `all`: Configure the object independently on all VDOMs. • `inclusive`: Configure the object independently only on the specified |
| **Option** | **Description** |
|  | VDOMs. • `exclusive`: Configure the object independently on all of the VDOMs that are not specified. |
| `vdom` | The names of the VDOMs that are included or excluded. |

<!-- page 4621 -->

### Objects

The following settings and resources can be exempt from synchronization in an HA cluster:

| log.fortianalyzer.setting log.fortianalyzer.override-setting log.fortianalyzer2.setting log.fortianalyzer2.override-setting log.fortianalyzer3.setting log.fortianalyzer3.override-setting log.fortianalyzer-cloud.setting log.fortianalyzer-cloud.override-setting log.syslogd.setting log.syslogd.override-setting log.syslogd2.setting log.syslogd2.override-setting log.syslogd3.setting log.syslogd3.override-setting log.syslogd4.setting log.syslogd4.override-setting system.central-management system.csf system.snmp.sysinfo | user.radius system.interface* vpn.ipsec.phase1-interface* vpn.ipsec.phase2-interface* router.bgp* router.route-map* router.prefix-list* firewall.ippool* firewall.ippool6* router.static* router.static6* firewall.vip* firewall.vip6* system.sdwan* system.saml* router.policy* router.policy6* |
|---|---|

* This setting can only be configured on cloud VMs.

### Advanced HA heartbeat settings

Administrators can use advanced heartbeat settings to fine-tune cluster performance.

Configure the following settings for your environment as needed:

| **Topic** | **Summary** |
|---|---|
| Modifying heartbeat timing | The customization of interval settings and loss thresholds to control how fast the cluster detects a peer failure allowing administrators to balance between sub-second failover speeds and tolerance for network latency. |
| **Topic** | **Summary** |
| Changing the time to wait in the hello state | A configuration setting that adjusts how long a unit searches for peers during startup or recovery before initializing ensuring stability in environments with communication delays between sites. |
| Configuring HA heartbeat encryption and authentication | A security feature that applies AES-128 encryption and SHA1 authentication to heartbeat packets protecting cluster credentials and preventing the injection of false status messages on shared networks. |

<!-- page 4622 -->

### Modifying heartbeat timing

The heartbeat interval and heartbeat lost threshold are two variables that dictate the length of time one cluster unit will wait before determining a peer is dead.

```
config system ha
    set hb-interval <integer>
    set hb-interval-in-milliseconds {100 | 10}
    set hb-lost-threshold <integer>
end
```

| **Option** | **Description** |
|---|---|
| `hb-interval <integer>` | Set the time between sending heartbeat packets; increase to reduce false positives (1 - 20, default = 2). |
| `hb-interval-in-milliseconds` `{100 \| 10}` | Set the number of milliseconds for each heartbeat interval (100 or 10, default = 100). |
| `hb-lost-threshold <integer>` | Set the number of lost heartbeats to signal a failure; increase to reduce false positives (1 - 60). The default value is typically 6 for hardware models and 20 for VM models, though actual defaults may vary between models. Use the command `get` `system ha \| grep hb-lost-threshold` to check the threshold for your specific model. |

Heartbeats are sent out every 2 × 100 ms, and it takes 20 consecutive lost heartbeats for a cluster member to be detected as dead. Therefore, it takes by default 2 × 100 ms × 20 = 4000 ms, or 4 seconds, for a failure to be detected.

Sub-second heartbeat failure detection can be achieved by lowering the interval and threshold or lowering the heartbeat interval unit of measurement from 100 ms to 10 ms.

If the primary unit does not receive a heartbeat packet from a subordinate unit before the heartbeat threshold expires, the primary unit assumes that the subordinate unit has failed.

If a subordinate unit does not receive a heartbeat packet from the primary unit before the heartbeat threshold expires, the subordinate unit assumes that the primary unit has failed. The subordinate unit then begins negotiating to become the new primary unit.

The HA heartbeat packets consume more bandwidth if the heartbeat interval is short. But if the heartbeat interval is very long, the cluster is not as sensitive to topology and other network changes. Therefore, gauge your settings based on the amount of traffic and CPU usage sustainable by the cluster units versus the

<!-- page 4623 -->

tolerance for an outage when the primary unit fails. Avoid using the heartbeat interfaces as traffic ports to prevent congesting the interfaces.

### Changing the time to wait in the hello state

The hello state hold down time is the number of seconds that a cluster unit waits before changing from hello state to work state. After a failure or when starting up, cluster units operate in the hello state to send and receive heartbeat packets so that all the cluster units can find each other and form a cluster. A cluster unit should change from the hello state to work state after it finds all the other FortiGates to form a cluster with.

If all cluster units cannot find each other during the hello state, then some cluster units may join the cluster after it has formed. This can cause disruptions to the cluster and affect how it operates. A delay could occur if the cluster units are located at different sites or if communication is delayed between the heartbeat interfaces. If delays occur, increase the cluster units wait time in the hello state.

```
config system ha
    set hello-holddown <integer>
end
```

| **Option** | **Description** |
|---|---|
| `hello-holddown <integer>` | Set the time to wait before changing from hello to work state, in seconds (5 - 300, default = 20). |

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

The heartbeat interface by default carries heartbeat packets and session synchronization packets. When session pickup is enabled, session synchronization traffic will consume a lot of bandwidth on the heartbeat

<!-- page 4624 -->

interface. Other heartbeat interface traffic required to synchronize IPsec states, IPsec keys, routing tables, configuration changes, and so on is usually negligible.

The amount of traffic required for session synchronization depends on the connections per second (CPS) that the cluster is processing, since only new sessions (and session table updates) need to be synchronized.

Another factor to consider is that if session pickup is enabled, the traffic on the heartbeat interface surges during a failover or when a unit joins or re-joins the cluster. When one of these events occurs, the entire session table needs to be synchronized. Lower throughput HA heartbeat interfaces may increase failover time if they cannot handle the higher demand during these events.

The amount of heartbeat traffic can also be reduced by:

- Turning off session pickup if it is not needed

- Enabling `session-pickup-delay` to reduce the number of sessions that are synchronized

- Using the `session-sync-dev` option to move session synchronization traffic off of the heartbeat link

See Improving session sync performance for more information

### Heartbeat packet EtherTypes

Normal 802.3 IP packets have an EtherType field value of 0x0800. EtherType values other than 0x0800 are understood as Layer 2 frames rather than IP packets.

HA heartbeat packets use the following EtherTypes:

| **Field value** | **Function** | **Description** |
|---|---|---|
| 0x8890 | Heartbeat | Heartbeat packets are used by cluster units to find other cluster units, and to verify the status of other cluster units while the cluster is operating. Use the `ha-eth-type` option to change the EtherType. |
| 0x8891 | Traffic redistribution from primary to subordinate | These are used when the HA primary needs to redistribute traffic packets and the corresponding session information to the subordinate units in A-A mode. Use the `hc-eth-type` option to change the EtherType. |
| 0x8892 | Session synchronization | Session synchronization uses the heartbeat interfaces for communication, unless session synchronization devices are specified. |
| **Field value** | **Function** | **Description** |
| 0x8893 | HA Telnet sessions (configuration synchronization) | The Telnet sessions are used to synchronize the cluster configurations, and to connect from one cluster unit's CLI to another when an administrator uses the `execute ha manage` command. Use the `l2ep-eth-type` option to change the EtherType. |

<!-- page 4625 -->

### FGCP internal communication and IP assignment

An FGCP cluster communicates heartbeat packets using Layer 2 frames over the physical heartbeat interface, but it also communicates other synchronization traffic, logs, and locally generated traffic from subordinate devices over Layer 3 IP packets. Additional virtual interfaces are created in the hidden vsys_ha VDOM, which need to be addressed with IPv4 addresses.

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

<!-- page 4626 -->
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

### Troubleshooting heartbeat packets

Understanding the different types of heartbeat packets will ease troubleshooting. Heartbeat packets are recognized as Layer 2 frames. The switches and routers on the heartbeat network that connect to heartbeat interfaces must be configured to allow them to pass through. If Layer 2 frames are dropped by these network devices, then the heartbeat traffic will not be allowed between the cluster units.

For example, some third-party network equipment may not allow EtherType 0x8893. The unit can still be found in the HA cluster, but you would be unable to run `execute ha manage` to manage the other unit. Use the following settings to change the EtherTypes of the HA heartbeat packets, if they require changing them for the traffic to be forwarded on the connected switch.

<!-- page 4627 -->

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
                                                       ...
```

## Session synchronization and failover

The FortiGate Clustering Protocol (FGCP) provides failover protection, meaning that a cluster can continue to provide FortiGate services even when one of the devices in the cluster encounters a problem that would result in the complete loss of connectivity for a stand-alone FortiGate unit. See Failover protection on page 4628 for more information.

To ensure this continuity extends to active user data and to enable Session Failover, the cluster relies on the session synchronization. It achieves this by synchronizing the session table from the primary to the secondary device. Session failover (also called session-pickup) is not enabled by default for FortiGate. See Session pickup on page 4630 for more information.

Session failover means that after a primary unit fails, communications sessions resume on the new primary unit with minimal or no interruption. Because the sessions were synchronized, the new primary unit recognizes the open sessions that were being handled by the cluster and continues to process them according to their last known state. See Session handling on page 4632 for more information.

<!-- page 4628 -->

Session-pickup has some limitations. For example, session failover is not supported for sessions being scanned by proxy-based security profiles. Session failover is supported for sessions being scanned by flow-based security profiles; however, flow-based sessions that fail over are not inspected after they fail over. For more limitations, see Pass-through sessions on page 4632.

Additionally, using the `session-sync-dev` option, you can select one or more FortiGate interfaces to use for synchronizing sessions as required for session pickup. See Improving session sync performance on page 4636 for more information.

To understand the depth of session failover, consider these specific examples of what is preserved during a failover:

| **Topic** | **Summary** |
|---|---|
| Resume IPS scanning of ICCP traffic after HA failover | Security does not stop during a failover. The new primary is able to pick up the traffic and immediately resume IPS scanning on ICCP streams ensuring no malicious data slips through during the transition. |
| Session synchronization during HA failover for ZTNA proxy sessions | For ZTNA, the cluster synchronizes the proxy sessions. This means that users connected using ZTNA do not lose their verified trust status or connection when the primary device fails. |

### Failover protection

The FortiGate Clustering Protocol (FGCP) provides failover protection, meaning that a cluster can provide FortiGate services even when one of the devices in the cluster encounters a problem that would result in the complete loss of connectivity for a stand-alone FortiGate unit. Failover protection provides a backup mechanism that can be used to reduce the risk of unexpected downtime, especially in mission-critical environments.

FGCP supports failover protection in four ways:

**1.** If a link fails. **2.** If a device loses power. **3.** If an SSD fails. **4.** If memory utilization exceeds the threshold for a specified amount of time.

When session-pickup is enabled in the HA settings, existing TCP session are kept, and users on the network are not impacted by downtime as the traffic can be passed without reestablishing the sessions.

### When and how the failover happens

**1. Link fails** Before triggering a failover when a link fails, the administrator must ensure that monitor interfaces are configured. Normally, the internal interface that connects to the internal network, and an outgoing interface for traffic to the internet or outside the network, should be monitored. Any of those links going down will trigger a failover. **2. Loss of power for active unit**

<!-- page 4629 -->

When an active (primary) unit loses power, a backup (secondary) unit automatically becomes the active, and the impact on traffic is minimal. There are no settings for this kind of fail over. **3. SSD failure** An HA failover can be triggered by an SSD failure.

**To enable an SSD failure triggering HA fail over:**

```
config system ha
    set ssd-failover enable
end
```

**4. Memory utilization** An HA failover can be triggered when memory utilization exceeds the threshold for a specific amount of time. Memory utilization is checked at the configured sample rate (`memory-failover-sample-rate`). If the utilization is above the threshold (`memory-failover-threshold`) every time that it is sampled for the entire monitor period (`memory-failover-monitor-period`), then a failover is triggered. If the FortiGate meets the memory utilization conditions to cause failover, but the last memory triggered failover happened within the timeout period (`memory-failover-flip-timeout`), then the failover does not occur. Other HA cluster members can still trigger memory based failovers if they meet the criteria and have not already failed within the timeout period. After a memory based failover from FortiGate A to FortiGate B, if the memory usage on FortiGate A goes down below the threshold but the memory usage on FortiGate B is still below the threshold, then a failover is triggered, and FortiGate A becomes the primary device. When you disable memory based failover, a new HA primary selection occurs to determine the primary device.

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
| `memory-failover-sample-` `rate <integer>` | The rate at which memory usage is sampled in order to measure memory usage, in seconds (1 - 60, default = 1). |
| `memory-failover-flip-` `timeout <integer>` | The time to wait between subsequent memory based failovers, in minutes (6 - 2147483647, default = 6). |

<!-- page 4630 -->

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

### Session pickup

When session-pickup is enabled, the FGCP synchronizes the primary unit's TCP session table to all cluster units. As soon as a new TCP session is added to the primary unit’s session table, that session is synchronized to all cluster units. This synchronization happens as quickly as possible to ensure the session tables remain synchronized.

If the primary unit fails, the new primary unit uses its synchronized session table to resume all TCP sessions that were being processed by the former primary unit, resulting in only minimal interruption. Under ideal conditions, all TCP sessions should be resumed. However, this is not guaranteed, and under less than ideal conditions, some TCP sessions may need to be restarted.

<!-- page 4631 -->

Session-pickup has some limitations. For example, session failover is not supported for sessions being scanned by proxy-based security profiles. Session failover is supported for sessions being scanned by flow-based security profiles; however, flow-based sessions that fail over are not inspected after they fail over. For more limitations, see Pass-through sessions on page 4632.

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

### Enabling multicast route and session failover

HA supports IPv4 and IPv6 multicast route and session failover to ensure minimal interruption to multicast traffic. To adjust how often to synchronize the multicast routes to the secondary unit, use the following command to change the multicast TTL timer. The recommended setting to support multicast session failover is 120 seconds (2 minutes). The default setting is 600 seconds (10 minutes).

```
config system ha
    set multicast-ttl 120
end
```

<!-- page 4632 -->
The multicast TTL timer controls how long to keep synchronized multicast routes on the backup unit, ensuring they are present on the backup unit when it becomes the new primary unit after a failover. If you set the multicast TTL lower, the multicast routes on the backup unit are refreshed more often, and are therefore more likely to be accurate. However reducing this time causes route synchronization to happen more often, which could affect performance.

Multicast route and session failover can be supported in multicast-forwarding mode or multicast-routing mode.

### Disabling session pickup

If you leave session pickup disabled, the cluster doesn’t track sessions, and active sessions must be restarted or resumed after a failover. This is usually handled by TCP/IP communications.

The `session-pickup` setting does not affect session failover for sessions terminated by the cluster.

Disabling session pickup can reduce CPU and network bandwidth usage, especially if your cluster is mainly used for unsynchronized traffic. However, if session pickup is not enabled, sessions won’t resume after a failover, causing a brief interruption. Most protocols can restart sessions with minimal data loss. For instance, web users can refresh their browsers to resume browsing, but large file downloads may need to be restarted. Some protocols may require manual session restarts, like FTP file downloads.

### Session handling

FGCP handles session synchronization differently depending on whether the traffic is traversing the network or connecting directly to the cluster itself. This section outlines which protocols maintain state and which require re-establishment after an HA failover for two primary traffic categories:

| **Topic** | **Summary** |
|---|---|
| Pass-through sessions | Sessions passing through the cluster |
| Terminated sessions | Sessions terminated by the cluster |

### Pass-through sessions

This section contains information about session failover for communication sessions passing through the cluster. In general, if session pickup is enabled, session failover is supported for most TCP traffic.

| **Protocol** | **Session failover** |
|---|---|
| **Most TCP sessions** | Supported if session-pickup is enabled. See TCP session failover on page 4633 for more information. |
| **Multicast sessions** | Supported if multicast session-pickup is enabled. See Enabling multicast route and session failover on page 4631 for more information. |
| **IPv6, NAT64, and NAT66** | Supported if session-pickup is enabled. |
| **Proxy-based security profile** **sessions** | Not Supported; sessions have to be restarted. |
| **Protocol** | **Session failover** |
|  | Proxy-based features require the FortiGate to maintain very large amounts of internal state information for each session. The FGCP does not synchronize this internal state information. As a result, proxy-based sessions are not failed over. Active-active clusters can resume some of these sessions after a failover. See Resume active-active HA subordinate units sessions after failover on page 4634 for more information. |
| **Flow-based security profile** **sessions** | Supported if session-pickup is enabled; however, internal state information is not synchronized so flow-based sessions that fail over are not inspected after they fail over. If both flow-based and proxy-based security profile features are applied to a TCP session, that session will not resume after a failover. |
| **UDP, ICMP, or broadcast** **sessions** | Supported if connectionless session-pickup is enabled. See Enabling UDP, ICMP and broadcast packet session failover on page 4631 for more information. This setting must be enabled to ensure QUIC (HTTP/3) session continuity during failover, as QUIC relies on UDP for transport despite being connection-oriented. |

> This setting must be enabled to ensure QUIC (HTTP/3) session continuity during failover, as QUIC relies on UDP for transport despite being connection-oriented.

| **GPRS Tunneling Protocol** **(GTP)** | Supported with limitations. See FortiOS Carrier GTP session failover on page 4634 for more information. |
|---|---|
| **SIP** | Supported for active-passive HA only. See SIP session failover on page 4634 for more information. |
| **SIMPLE or SCCP signal** **session** | Not supported; sessions have to be restarted. |
| **SSL offloading and HTTP** **multiplexing** | Not supported; sessions have to be restarted. See SSL offloading and HTTP multiplexing session failover on page 4634 for more information. |

<!-- page 4633 -->

**TCP session failover**

TCP sessions that are not being processed by security profile features resume after a failover even if these sessions are accepted by security policies with security profiles. Only TCP sessions that are actually being processed by these security profile features do not resume after a failover.

- TCP sessions that are not virus scanned, web filtered, spam filtered, content archived, or are not SIP, SIMPLE, or SCCP signal traffic resume after a failover, even if they are accepted by a security policy with security profile options enabled. For example, SNMP TCP sessions through the FortiGate resume after a failover because FortiOS does not apply any security profile options to SNMP sessions.

- TCP sessions for a protocol for which security profile features have not been enabled resume after a failover even if they are accepted by a security policy with security profile features enabled. For example, if you have not enabled any antivirus or content archiving settings for FTP, FTP sessions resume after a failover.

<!-- page 4634 -->

**SIP session failover**

If session pickup is enabled, the FGCP supports SIP session failover (also called stateful failover) for active passive HA.

SIP session failover replicates SIP states to all cluster units. If an HA failover occurs, all in-progress SIP calls (setup complete) and their RTP flows are maintained and the calls will continue after the failover with minimal or no interruption.

SIP calls being set up at the time of a failover may lose signaling messages. In most cases the SIP clients and servers should use message retransmission to complete the call setup after the failover has completed. As a result, SIP users may experience a delay if their calls are being set up when an HA a failover occurs. But in most cases the call setup should be able to continue after the failover.

**FortiOS Carrier GTP session failover**

FortiOS Carrier HA supports GTP session failover. Once the GTP tunnel setup is completed, the primary unit synchronizes the GTP tunnel state across all cluster units. Although HA does not synchronize UDP sessions used by GTP, the new primary unit retains the GTP tunnel state information after a failover. This allows GTP UDP sessions using the same tunnel to continue to flow, albeit with certain limitations.

The limitation on packets continuing to flow is that there has to be a security policy to accept the packets. For example, if the FortiOS Carrier unit has an internal to external security policy, GTP UDP sessions using an established tunnel that are received by the internal interface are accepted by the security policy and can continue to flow. However, GTP UDP packets for an established tunnel that are received at the external interface cannot flow until packets from the same tunnel are received at the internal interface.

If you have bi-directional policies that accept GTP UDP sessions then traffic in either direction that uses an established tunnel can continue to flow after a failover without interruption.

**SSL offloading and HTTP multiplexing session failover**

SSL offloading and HTTP multiplexing requires the FortiGate to maintain very large amounts of internal state information for each session. Sessions accepted by security policies containing virtual IPs or virtual servers with SSL offloading or HTTP multiplexing enabled do not resume after a failover.

**Resume active-active HA subordinate units sessions after failover**

In an active-active cluster, subordinate units process sessions. After a failover, all cluster units that are still operating may be able to continue processing the sessions that they were processing before the failover. These sessions are maintained because after the failover the new primary unit uses the HA session table to continue to send session packets to the cluster units that were processing the sessions before the failover. Cluster units maintain their own information about the sessions that they are processing and this information is not affected by the failover. In this way, the cluster units that are still operating can continue processing their own sessions without loss of data.

The cluster keeps processing as many sessions as it can. But some sessions can be lost. Depending on what caused the failover, sessions can be lost in the following ways:

- A cluster unit (subordinate unit) fails. All sessions that were being processed by that cluster unit are lost.

- A link failure occurs. All sessions that were being processed through the network interface that failed are lost.

<!-- page 4635 -->

### Terminated sessions

This section contains information about session failover for communication sessions terminated by the cluster. Sessions terminated by the cluster include management sessions as well as IPsec and Agentless VPN, WAN Optimization and so on between the cluster and a client.

In general, most sessions terminated by the cluster have to be restarted after a failover. There are some exceptions though. For example, the FGCP provides failover for IPsec and Agentless VPN sessions terminated by the cluster.

The session pickup setting does not affect session failover for sessions terminated by the cluster. Also other cluster settings such as active-active or active-passive mode do not affect session failover for sessions terminated by the cluster.

| **Protocol** | **Session failover** |
|---|---|
| **Administrative or** **management connections** **such as connecting to the** **GUI or CLI, SNMP, syslog,** **communication with** **FortiManager, FortiAnalyzer** **and so on** | Not supported, sessions have to be restarted. |
| **Explicit web proxy, WCCP,** **WAN Optimization and Web** **Caching** | Not supported, sessions have to be restarted. See Explicit web proxy, explicit FTP proxy, WCCP, WAN optimization and Web Caching session failover on page 4635 for more information. |
| **IPsec VPN tunnels** **terminating at the FortiGate** | Supported. Security associations (SAs) and related IPsec VPN tunnel data is synchronized to cluster members. See IPsec VPN SA sync on page 4636 for more information. |
| **Agentless VPN tunnels** **terminating at the FortiGate** | Partially supported. Sessions are not synchronized and have to be restarted. Authentication failover and cookie failover are supported for Agentless VPN sessions. See Agentless VPN authentication failover on page 4636 for more information. |
| **PPTP and L2TP VPN** **terminating at the FortiGate** | Not supported; sessions have to be restarted. See PPTP and L2TP VPN sessions on page 4636 for more information. |

**Explicit web proxy, explicit FTP proxy, WCCP, WAN optimization and Web Caching session failover**

Explicit web proxy, explicit FTP proxy, WCCP, WAN optimization and web caching sessions all require the FortiGate to maintain very large amounts of internal state information for each session. This information is not maintained and these sessions do not resume after a failover.

The active-passive HA clustering is recommended for WAN optimization. All WAN optimization sessions are processed by the primary unit only. Even if the cluster is operating in active-active mode, HA does not load-balance WAN optimization sessions.

<!-- page 4636 -->

Web cache and byte cache databases are only stored on the primary unit. These databases are not synchronized to the cluster. So, after a failover, the new primary unit must rebuild its web and byte caches. The new primary unit cannot connect to a SAS partition that the failed primary unit used.

Rebuilding the byte caches can happen relatively quickly because the new primary unit gets byte cache data from the other FortiGates that it is participating with in WAN optimization tunnels.

**IPsec VPN SA sync**

The FGCP synchronizes IPsec SAs between cluster members so that if a failover occurs, the cluster can resume IPsec sessions without having to establish new SAs. The result is improved failover performance because IPsec sessions are not interrupted to establish new SAs. Also, establishing a large number of SAs can reduce cluster performance.

**Agentless VPN authentication failover**

Authentication failover is supported for Agentless VPN sessions. This means that after a failover, Agentless VPN sessions can re-establish the Agentless VPN session between the Agentless VPN client and the FortiGate without having to authenticate again.

All sessions inside the Agentless VPN tunnel that were running before the failover are stopped and have to be restarted. For example, file transfers that were in progress would have to be restarted. As well, any communication sessions with resources behind the FortiGate that are started by an Agentless VPN session have to be restarted.

To support Agentless VPN cookie failover, when an Agentless VPN session starts, the FGCP distributes the cookie created to identify the Agentless VPN session to all cluster units.

**PPTP and L2TP VPN sessions**

PPTP and L2TP VPNs are supported in HA mode. For a cluster you can configure PPTP and L2TP settings and you can also add security policies to allow PPTP and L2TP pass through. However, the FGCP does not provide session failover for PPTP or L2TP. After a failover, all active PPTP and L2TP sessions are lost and must be restarted.

### Improving session sync performance

Two HA configuration options are available to reduce the performance impact of enabling session-pickup:

- Reducing the number of sessions that are synchronized.

- Using more FortiGate interfaces for session synchronization.

### Reducing the number of sessions that are synchronized

When session pickup is enabled, new sessions are synced across cluster units. To reduce the number of synced sessions, enable the `session-pickup-delay` option, which only syncs sessions active for more than 30 seconds. This can reduce syncs for clusters with many short sessions, like HTTP traffic.

Use the following commands to enable a 30-second delay:

<!-- page 4637 -->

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

### Resume IPS scanning of ICCP traffic after HA failover

After HA failover occurs, the IPS engine will resume processing ICCP sessions and keep the traffic going on the new primary unit. `session-pickup` must be enabled in an active-passive cluster to pick up the ICCP sessions.

The following example uses an active-passive cluster. See HA active-passive cluster setup on page 4596 for more information.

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

<!-- page 4638 -->
### Session states before failover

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

<!-- page 4639 -->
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

### Session states after failover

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

<!-- page 4640 -->
The server and client IPs, ports, and NPU state remain the same.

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

### Session synchronization during HA failover for ZTNA proxy sessions

User information and TLS sessions are synchronized between HA members for ZTNA proxy sessions. When a failover occurs, the new primary unit will continue allowing sessions from the logged in users without asking for the client certificate and re-authentication again.

In this example, a FortiGate HA pair is acting as a ZTNA access proxy. Clients that are trying to access the web server on qa.test.com are proxied by the ZTNA access proxy. Remote clients must be registered to the EMS server, and pass a client certificate check and user authentication in order to connect. Upon HA member failure, a failover occurs and the new primary unit will continue to allow connections without requesting client certificate check and user authentication for existing users and devices.

<!-- page 4641 -->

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

<!-- page 4642 -->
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

<!-- page 4643 -->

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

### FGCP and FGSP synchronizes full-cone expectation sessions when session-pickup-expectation enabled

FGCP or FGSP HA configured to synchronize expectation sessions, now also synchronizes full cone NAT UDP expectation sessions. For information about full cone NAT, see Full cone NAT for fixed port range IP pools on page 2295.

HA configuration to synchronize UDP and expectation sessions:

```
config system ha
    set session-pickup enable
    set session-pickup-connectionless enable
    set session-pickup-expectation enable
end
```

<!-- page 4644 -->
### Example configuration

Example HA configuration with `session-pickup`, `session-pickup-connectionless`, and `session-pickup-expectation` enabled.

```
config system ha
    set group-id 240
    set group-name FG_HA
    set mode a-p
    set password <password>
    set hbdev ha1 50 ha2 100
    set session-pickup enable
    set session-pickup-connectionless enable
    set session-pickup-expectation enable
    set override enable
    set priority 255
end
```

Example Full cone NAT IP pool:

```
config firewall ippool
    edit full_cone_nat
        set type fixed-port-range
        set startip 172.16.200.155
        set endip 172.16.200.165
        set startport 5000
        set endport 5087
        set source-startip 10.1.100.10
        set source-endip 10.1.100.23
        set port-per-user 32
        set permit-any-host enable
    end
```

Example full cone NAT Firewall policy:

```
config firewall policy
    edit 10
        set name FW
        set uuid a2efc630-015a-51f1-a27b-aa72f6406517
        set srcintf port1
        set dstintf wan1
        set action accept
        set srcaddr all
        set dstaddr all
        set schedule always
        set service ALL
        set auto-asic-offload disable
        set nat enable
        set ippool enable
        set poolname full_cone_nat
    end
```

<!-- page 4645 -->
In the example, the server connects to Client2 and this opens up full cone NAT ports on the FortiGate cluster wan1 interface that allow CLient1 and Client2 to connect through the FortiGate to the server.

When the server connects to Client2, the following session is created on the primary FortiGate in the HA cluster:

```
diagnose sys session list
session info: proto=17 proto_state=00 duration=218 expire=179 timeout=0 refresh_dir=both
flags=00000000 socktype=0 sockport=0 av_idx=0 use=5
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255
state=may_dirty synced f16
statistic(bytes/packets/allow_err): org=29145088/19456/1 reply=0/0/0 tuples=2
tx speed(Bps/kbps): 133569/1068 rx speed(Bps/kbps): 0/0
orgin->sink: org pre->post, reply pre->post dev=11->7/7->11 gwy=172.16.200.55/0.0.0.0
hook=post dir=org act=snat 10.1.100.11:5050->172.16.200.55:5001(172.16.200.155:5050)
hook=pre dir=reply act=dnat 172.16.200.55:5001->172.16.200.155:5050(10.1.100.11:5050)
misc=0 policy_id=10 pol_uuid_idx=667 auth_info=0 chk_client_info=0 vd=0
serial=000018fd tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfw_id=n/a duplicaton_id=0
npu_state=0x000001 no_offload
no_ofld_reason:
                 disabled-by-policy
hrx info: valid=1/0, qid=7/0, npuid=1/0, sublink=0/0
```

Because of full cone NAT, the following expectation sessions are also created on the primary FortiGate:

```
diagnose sys session list expectation
session info: proto=17 proto_state=00 duration=251 expire=-221 timeout=0 refresh_dir=both
flags=00000000 socktype=0 sockport=0 av_idx=0 use=2
origin-shaper=
reply-shaper=
per_ip_shaper=
master session: proto=17 10.1.100.11:5050->172.16.200.55:5001
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=255/255
state=new f31
statistic(bytes/packets/allow_err): org=0/0/0 reply=0/0/0 tuples=2
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0
orgin->sink: org pre->post, reply pre->post dev=11->7/7->11 gwy=0.0.0.0/0.0.0.0
hook=pre dir=org act=dnat 10.1.100.11:0->172.16.200.155:5050(10.1.100.11:0)
hook=pre dir=org act=noop 0.0.0.0:0->0.0.0.0:0(0.0.0.0:0)
misc=0 policy_id=10 pol_uuid_idx=0 auth_info=0 chk_client_info=0 vd=0
serial=000018fd tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfw_id=n/a duplicaton_id=0
npu_state=0x4000000
no_ofld_reason:
                 new
hrx info: valid=0/0, qid=0/0, npuid=0/0, sublink=0/0
session info: proto=17 proto_state=00 duration=251 expire=-221 timeout=0 refresh_dir=both
flags=00000000 socktype=0 sockport=0 av_idx=0 use=2
origin-shaper=
reply-shaper=
per_ip_shaper=
master session: proto=17 10.1.100.11:5050->172.16.200.55:5001
class_id=0 ha_id=0 policy_dir=1 tunnel=/ vlan_cos=255/255
state=new f31
statistic(bytes/packets/allow_err): org=0/0/0 reply=0/0/0 tuples=2
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0
orgin->sink: org pre->post, reply pre->post dev=0->11/11->0 gwy=0.0.0.0/0.0.0.0
hook=pre dir=org act=dnat 0.0.0.0:0->172.16.200.155:5050(10.1.100.11:5050)
hook=pre dir=org act=noop 0.0.0.0:0->0.0.0.0:0(0.0.0.0:0)
misc=0 policy_id=10 pol_uuid_idx=0 auth_info=0 chk_client_info=0 vd=0
serial=000018fd tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfw_id=n/a duplicaton_id=0
npu_state=0x4000000
no_ofld_reason:
                 new
hrx info: valid=0/0, qid=0/0, npuid=0/0, sublink=0/0
```

<!-- page 4646 -->
HA synchronizes the following session to the backup or secondary FortiGate:

```
diagnose sys session list
session info: proto=17 proto_state=00 duration=338 expire=111 timeout=0 refresh_dir=both
flags=00000000 socktype=0 sockport=0 av_idx=0 use=5
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255
state=dirty may_dirty syn_ses
statistic(bytes/packets/allow_err): org=0/0/0 reply=0/0/0 tuples=2
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0
orgin->sink: org pre->post, reply pre->post dev=11->7/7->11 gwy=0.0.0.0/0.0.0.0
hook=post dir=org act=snat 10.1.100.11:5050->172.16.200.55:5001(172.16.200.155:5050)
hook=pre dir=reply act=dnat 172.16.200.55:5001->172.16.200.155:5050(10.1.100.11:5050)
misc=0 policy_id=10 pol_uuid_idx=0 auth_info=0 chk_client_info=0 vd=0
serial=000018fd tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfw_id=n/a duplicaton_id=0
npu_state=0x4000000
no_ofld_reason:
                 npu-flag-off
hrx info: valid=0/0, qid=0/0, npuid=0/0, sublink=0/0
```

As well, HA synchronizes the following expectation sessions to the backup or secondary FortiGate:

```
diagnose sys session list expectation
session info: proto=17 proto_state=00 duration=107 expire=-77 timeout=0 refresh_dir=both
flags=00000000 socktype=0 sockport=0 av_idx=0 use=2
origin-shaper=
reply-shaper=
per_ip_shaper=
master session: proto=17 10.1.100.11:5050->172.16.200.55:5001
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=255/255
state=new synced f31
statistic(bytes/packets/allow_err): org=0/0/0 reply=0/0/0 tuples=2
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0
orgin->sink: org pre->post, reply pre->post dev=11->7/7->11 gwy=0.0.0.0/0.0.0.0
hook=pre dir=org act=dnat 10.1.100.11:0->172.16.200.155:5050(10.1.100.11:0)
hook=pre dir=org act=noop 0.0.0.0:0->0.0.0.0:0(0.0.0.0:0)
misc=0 policy_id=10 pol_uuid_idx=665 auth_info=0 chk_client_info=0 vd=0
serial=000018fd tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfw_id=n/a duplicaton_id=0
npu_state=0x000001 no_offload
no_ofld_reason:
                 new disabled-by-policy
hrx info: valid=0/0, qid=0/0, npuid=0/0, sublink=0/0
session info: proto=17 proto_state=00 duration=107 expire=-77 timeout=0 refresh_dir=both
flags=00000000 socktype=0 sockport=0 av_idx=0 use=2
origin-shaper=
reply-shaper=
per_ip_shaper=
master session: proto=17 10.1.100.11:5050->172.16.200.55:5001
class_id=0 ha_id=0 policy_dir=1 tunnel=/ vlan_cos=255/255
state=new synced f31
statistic(bytes/packets/allow_err): org=0/0/0 reply=0/0/0 tuples=2
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0
orgin->sink: org pre->post, reply pre->post dev=0->11/11->0 gwy=0.0.0.0/0.0.0.0
hook=pre dir=org act=dnat 0.0.0.0:0->172.16.200.155:5050(10.1.100.11:5050)
hook=pre dir=org act=noop 0.0.0.0:0->0.0.0.0:0(0.0.0.0:0)
misc=0 policy_id=10 pol_uuid_idx=665 auth_info=0 chk_client_info=0 vd=0
serial=000018fd tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfw_id=n/a duplicaton_id=0
npu_state=0x000001 no_offload
no_ofld_reason:
                 new disabled-by-policy
hrx info: valid=0/0, qid=0/0, npuid=0/0, sublink=0/0
```

<!-- page 4647 -->
Full cone NAT also allows Client1 to connect to the server through the FortiGate cluster. After Client1 connects, the primary FortiGate includes the following sessions:

```
diagnose sys session list
session info: proto=17 proto_state=00 duration=454 expire=1724 timeout=0 refresh_dir=both
flags=00000000 socktype=0 sockport=0 av_idx=0 use=4
origin-shaper=
reply-shaper=
per_ip_shaper=
master session: proto=17 10.1.100.11:5050->172.16.200.55:5001
class_id=0 ha_id=0 policy_dir=1 tunnel=/ vlan_cos=255/255
state=synced intree
statistic(bytes/packets/allow_err): org=22717170/15165/1 reply=0/0/0 tuples=2
tx speed(Bps/kbps): 55604/444 rx speed(Bps/kbps): 0/0
orgin->sink: org pre->post, reply pre->post dev=7->11/11->7 gwy=10.1.100.11/172.16.200.44
hook=pre dir=org act=dnat 172.16.200.44:5020->172.16.200.155:5050(10.1.100.11:5050)
hook=post dir=reply act=snat 10.1.100.11:5050->172.16.200.44:5020(172.16.200.155:5050)
misc=0 policy_id=10 pol_uuid_idx=665 auth_info=0 chk_client_info=0 vd=0
serial=000018fd tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfw_id=n/a duplicaton_id=0
npu_state=0x000001 no_offload
no_ofld_reason:
                 disabled-by-policy
hrx info: valid=1/1, qid=4/6, npuid=1/1, sublink=0/0
session info: proto=17 proto_state=00 duration=454 expire=104 timeout=0 refresh_dir=both
flags=00000000 socktype=0 sockport=0 av_idx=0 use=6
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255
state=dirty may_dirty synced f16
statistic(bytes/packets/allow_err): org=263648/176/1 reply=0/0/0 tuples=2
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0
orgin->sink: org pre->post, reply pre->post dev=11->7/7->11 gwy=172.16.200.55/0.0.0.0
hook=post dir=org act=snat 10.1.100.11:5050->172.16.200.55:5001(172.16.200.155:5050)
hook=pre dir=reply act=dnat 172.16.200.55:5001->172.16.200.155:5050(10.1.100.11:5050)
misc=0 policy_id=10 pol_uuid_idx=665 auth_info=0 chk_client_info=0 vd=0
serial=000018fd tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfw_id=n/a duplicaton_id=0
npu_state=0x000001 no_offload
no_ofld_reason:
                 disabled-by-policy
hrx info: valid=1/0, qid=7/0, npuid=1/0, sublink=0/0
total session: 2
```

<!-- page 4648 -->
And these sessions are synchronized to the backup or secondary FortiGate:

```
diag sys session list
session info: proto=17 proto_state=00 duration=443 expire=1463 timeout=0 refresh_dir=both
flags=00000000 socktype=0 sockport=0 av_idx=0 use=4
origin-shaper=
reply-shaper=
per_ip_shaper=
master session: proto=17 10.1.100.11:5050->172.16.200.55:5001
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=255/255
state=syn_ses intree
statistic(bytes/packets/allow_err): org=0/0/0 reply=0/0/0 tuples=2
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0
orgin->sink: org pre->post, reply pre->post dev=7->11/11->7 gwy=0.0.0.0/0.0.0.0
hook=pre dir=org act=dnat 172.16.200.44:5020->172.16.200.155:5050(10.1.100.11:5050)
hook=post dir=reply act=snat 10.1.100.11:5050->172.16.200.44:5020(172.16.200.155:5050)
misc=0 policy_id=10 pol_uuid_idx=0 auth_info=0 chk_client_info=0 vd=0
serial=000018fd tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfw_id=n/a duplicaton_id=0
npu_state=0x4000000
no_ofld_reason:
                 npu-flag-off
hrx info: valid=0/0, qid=0/0, npuid=0/0, sublink=0/0
session info: proto=17 proto_state=00 duration=443 expire=6 timeout=0 refresh_dir=both
flags=00000000 socktype=0 sockport=0 av_idx=0 use=5
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255
state=dirty may_dirty syn_ses
statistic(bytes/packets/allow_err): org=0/0/0 reply=0/0/0 tuples=2
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0
orgin->sink: org pre->post, reply pre->post dev=11->7/7->11 gwy=0.0.0.0/0.0.0.0
hook=post dir=org act=snat 10.1.100.11:5050->172.16.200.55:5001(172.16.200.155:5050)
hook=pre dir=reply act=dnat 172.16.200.55:5001->172.16.200.155:5050(10.1.100.11:5050)
misc=0 policy_id=10 pol_uuid_idx=0 auth_info=0 chk_client_info=0 vd=0
serial=000018fd tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfw_id=n/a duplicaton_id=0
npu_state=0x4000000
no_ofld_reason:
                 npu-flag-off
hrx info: valid=0/0, qid=0/0, npuid=0/0, sublink=0/0
total session: 2
```

<!-- page 4649 -->
Because these sessions are synchronized, after an HA failover, Client1 and Client2 can continue communicating with the server.

## Management access

Effective management of an HA cluster requires establishing reliable administrative access to both the primary and secondary units. Depending on your network topology and security requirements, you can configure management access using shared data interfaces or dedicated administrative ports.

This section covers the following methods for configuring and optimizing cluster management:

| **Topic** | **Summary** |
|---|---|
| Out-of-band management with reserved management interfaces | This method involves reserving a dedicated physical interface exclusively for management traffic. This allows for direct access to individual cluster units (including the secondary unit) and segregates administrative traffic, such as SNMP, logging, and remote authentication, from production data traffic. |
| In-band management | This method utilizes existing network interfaces for administrative access. It does not require a dedicated physical port, allowing management traffic to flow through the same subnets as user traffic. This section details how to configure management IPs on cluster interfaces. |
| In-band management through primary | This method utilizes existing network interfaces for administrative access. It does not require a dedicated physical port. Through flows through the primary to reach the secondary HA VLAN interface. Traffic initiated from the secondary also traverse the primary unit. |
| **Topic** | **Summary** |
| Routing NetFlow data over the HA management interface | This advanced configuration utilizes the reserved management interface to offload bandwidth-intensive telemetry data. This ensures that NetFlow traffic does not consume bandwidth on production data ports. |

<!-- page 4650 -->

### Out-of-band management with reserved management interfaces

As part of an HA configuration, you can reserve up to four management interfaces to provide direct management access to all cluster units. For each reserved management interface, you can configure a different IP address, administrative access, and other interface settings, for each cluster unit. By connecting these interfaces to your network, you can separately manage each cluster unit from different IP addresses.

- Reserved management interfaces provide direct management access to each cluster unit, and give each cluster unit a different identity on your network. This simplifies using external services, such as SNMP, to monitor separate cluster units.

- Reserved management interfaces are not assigned HA virtual MAC addresses. They retain the permanent hardware address of the physical interface, unless you manually change it using the `config system` `interface` command.

- Reserved management interfaces and their IP addresses should not be used for managing a cluster using FortiManager. To manage a FortiGate HA cluster with FortiManager, use the IP address of one of the cluster unit interfaces.

- Configuration changes to a reserved management interface are not synchronized to other cluster units. Other configuration changes are automatically synchronized to all cluster units.

- An interface configured with `set dedicated-to management` under `config system interface` cannot be used as an HA reserved management interface. The two roles have incompatible interface ownership and routing requirements. A dedicated management interface is reserved for FortiGate management access, while a reserved management interface is controlled by the HA subsystem and uses member-specific management IPs and routing.

You can configure an in-band management interface for a cluster unit. See In-band management on page 4656 for information. In-band management does not reserve the interface exclusively for HA management.

### Management interface

Enable HTTPS or HTTP administrative access on the reserved management interfaces to connect to the GUI of each cluster unit. On secondary units, the GUI has the same features as the primary unit, except for unit specific information, for example:

- The System Information widget on the Status dashboard shows the secondary unit's serial number.

- In the cluster members list at *System > HA*, you can change the HA configuration of the unit that you are logged into. You can only change the host name and device priority of the primary and other secondary units.

- The system events logs show logs for the device that you are logged into. Use the HA device drop down to view the log messages for other cluster units, including the primary unit.

<!-- page 4651 -->

Enable SSH administrative access on the reserved management interfaces to connect to the CLI of each cluster unit. The CLI prompt includes the host of the cluster unit that you are connected to. Use the `execute ha manage` command to connect to other cluster unit CLIs.

Enable SNMP administrative access on a reserved management interface to use SNMP to monitor each cluster unit using the interface's IP address. Direct management of cluster members must also be enabled, see Configuration examples on page 4652.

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

- NetFlow and sflow, see Routing NetFlow data over the HA management interface on page 4665 for information.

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

<!-- page 4652 -->
You can only select an interface for `ha-mgmt-interfaces` if it has not been used in another configuration and is not configured with `set dedicated-to management` under `config system` `interface`. Interfaces with `dedicated-to management` are not eligible for selection. The interface becomes selectable only after the `dedicated-to` setting is unset. This restriction was introduced in FortiOS 8.0.1. The `ha-direct` option is a pre-requisite for allowing communication on each HA reserved management interface for various management services listed above. Once enabled, all `source-ip` settings will be unset from log related, netflow and sflow management services. SNMP requires `ha-direct` to be configured under SNMP settings only. See below for more configuration options.

### Configuration examples

The configuration examples below will use the following topology:

Two FortiGate units are already operating in a cluster. On each unit, port8 is connected to the internal network through a switch and configured as an out-of-band reserved management interface.

Configuration changes to the reserved management interface are not synchronized to other cluster units.

**Administrative access and default route for HA management interface**

To configure the primary unit's reserved management interface, configure an IP address and management access on port8. Then, configure the necessary HA settings to enable the HA reserved management interface and its route. To configure the secondary unit's reserved management interface, access the unit's CLI through the primary unit, and configure an IP address, management access on port8, and the necessary HA settings. Configuration changes to the reserved management interface are not synchronized to other cluster units.

<!-- page 4653 -->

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

<!-- page 4654 -->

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

<!-- page 4655 -->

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

<!-- page 4656 -->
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

In-band management interfaces support both IPv4 and IPv6 addresses and provide ping, HTTP, HTTPS, SSH, and SNMP administrative access options.

<!-- page 4657 -->

Primary and secondary units can respond on the management IP to traffic from different networks by using the routing table. The secondary unit uses the kernel routing table synchronized from the primary to route the traffic.

In-band management IP address configuration is not synchronized to other cluster units.

**To add an IPv4 in-band management IP address to port23 with HTTPS, SSH, and SNMP access:**

```
config system interface
    edit port23
        set ip 172.25.12.1/24
        set management-ip 172.25.12.5/24
        set allowaccess https ssh snmp
    next
end
```

**To add an IPv6 in-band management IP address (2000:172:16:200::5) to wan1 with ip6-allowaccess, PING, HTTPS, SSH, and SNMP access:**

```
config system interface
    edit "wan1"
        config ipv6
            set ip6-address 2000:172:16:200::1/64
            set ip6-mgmt-address 2000:172:16:200::5/64
            set ip6-allowaccess ping https ssh snmp
        end
    next
end
```

The GUI dashboard can then be accessed at *https://[2000:172:16:200::5]/system/dashboard/21*.

### In-band management through primary

In an Active-Passive (A-P) HA cluster, administrators often need to reach the secondary FortiGate for management purposes using a dedicated management IP for purposes such as direct SNMP polling, SSH, syslog, and authentication (RADIUS, LDAP, TACACS+). While this can be accomplished using a management-ip, in environments with constraints such as the inability to add another physical cable, consume a second address on the same subnet, restrictions on changing the management IP schema or restrictions on using /32 IP addresses, another method must be used.

The HA VLAN interface remote management IP feature fulfills this requirement by letting each HA member host a management IP on a VLAN interface built over the heartbeat link, with a static route automatically created between the two members so that the secondary is reachable through the primary. No new physical cabling is needed. The solution also supports the HA failover process.

<!-- page 4658 -->

### How it works

The feature works by creating a VLAN interface on the HA heartbeat interface. That VLAN interface is assigned a `management-ip` (the local member's own management address) and a new `remote-management-ip` (the peer member's management address). When both addresses are configured, FortiOS automatically installs a static route between the two members over the heartbeat VLAN, establishing point-to-point connectivity that supports /32 subnet masks. Traffic destined for the remote member's management IP is forwarded through the primary, so external management stations can reach both members through the primary's WAN-facing interfaces.

To complete the solution, a new `source-ip-interface` option is added to several services (syslog, RADIUS, TACACS+, LDAP, and SNMP v2/v3) so that those services source their management traffic from the HA VLAN interface's IP.

### CLI syntax

`config system interface`: `remote-management-ip`

A new `remote-management-ip` option is added under `config system interface` for the HA VLAN interface. It defines the in-band remote management IP address of the peer HA member on this interface. When both `management-ip` and `remote-management-ip` are set, FortiOS automatically creates a static route between the two members.

```
config system interface
    edit <name>
        set management-ip <ip> <netmask>
        set remote-management-ip <ip> <netmask>
        set interface <interface>
        set vlanid <vlan id>
    next
end
```

`source-ip-interface`: for management services

A new `source-ip-interface` option is added to several service configurations so that management traffic (administrator authentication, syslog, SNMP traps) can be sourced from the HA VLAN interface's IP rather than a physical interface. The value is the name of a system interface (for example, `"ha_vlan2"` or `"vlan200"`).

| **Configuration scope** | **Command** | **Help text** |
|---|---|---|
| `config user tacacs+` | `set source-ip-interface` `<name>` | Source IP interface for communication with the TACACS+ server. |
| `config user radius` | `set source-ip-interface` `<name>` | Source IP interface for communication with the RADIUS server. |
| `config user ldap` | `set source-ip-interface` `<name>` | Source IP interface for communication with the LDAP server. |
| `config log syslogd setting` | `set source-ip-interface` `<name>` | Source IP interface for syslog traffic. |
| **Configuration scope** | **Command** | **Help text** |
| `config system snmp` `community` →`config hosts` | `set source-ip-interface` `<name>` | Source IP interface for SNMP traps. |
| `config system snmp user` | `set source-ip-interface` `<name>` | Source IP interface for SNMP traps. |

<!-- page 4659 -->

In deployments that use VRF, pair `source-ip-interface` with the corresponding `set vrf-select` `<id>` option so the service selects the correct VRF for its traffic.

### Scope and limitations

This feature is available on all platforms. The following requirements and limitations apply:

**1.** A two-member FortiGate HA cluster must be configured and operating. Only a two-member cluster is supported. **2.** A virtual interface such as a VLAN must be created and must be based on the HA heartbeat interface. The `management-ip` and `remote-management-ip` are configured on this VLAN interface. **3.** The HA heartbeat interfaces on both members must be connected back-to-back directly. This ensures the VLAN interface created on the heartbeat link can reach its peer without any extra switch configuration. **4.** A firewall policy must be added to allow outside traffic to reach both the `management-ip` and the `remote-management-ip`. **5.** The management IPs should be routable from the management network. **6.** For logging, only syslog is supported.

### Example 1: Manage both HA members through the primary

This example demonstrates the core use case: an external management PC reaches both the primary and the secondary FortiGate using dedicated /29 management IPs (2.2.2.1 and 2.2.2.2) carried over the HA heartbeat VLAN. The traffic to the secondary traverses the primary, and management services are reachable on both members. After an HA failover, the management IPs follow the roles so the PC can still reach both units.

**Topology**

A two-member Active-Passive HA cluster (primary `AAAAAAA`, secondary `BBBBBBB`) is connected back-to-back on heartbeat interfaces `ha1` and `ha2`. A VLAN interface (`vlan200`, VLAN ID 200) is created on `ha2`. Each member is configured with its own `management-ip` and the peer's `remote-management-ip` on `vlan200`. The management PC (172.16.200.55) connects to the primary's WAN interface (`wan1`) and has a static route for the 2.2.2.0/24 network pointing at the primary's WAN IP.

**To configure the HA cluster members from CLI:**

<!-- page 4660 -->

**1.** Configure the HA cluster (primary shown; secondary mirrored). Both members are configured for an A-P cluster with `ha1` (priority 100) and `ha2` (priority 3) as heartbeat interfaces.

```
AAAAAAA(Primary) # show system ha
config system ha
    set group-id 240
    set group-name "FG_HA"
    set mode a-a
    set password *
    set hbdev "ha1" 100 "ha2" 3
    set session-pickup enable
    set upgrade-mode secondary-only
    set override enable
    set priority 200
    set override-wait-time 20
end
```

**2.** Create the HA VLAN interface with management IPs. On the primary, the local `management-ip` is 2.2.2.1 and the peer's `remote-management-ip` is 2.2.2.2. On the secondary, these are reversed. Primary:

```
AAAAAAA(Primary) # show system interface vlan200
config system interface
    edit "vlan200"
        set vdom "root"
        set management-ip 2.2.2.1 255.255.255.248
        set remote-management-ip 2.2.2.2 255.255.255.248
        set allowaccess ping https ssh snmp http telnet fgfm radius-acct
        set interface "ha2"
        set vlanid 200
    next
end
```

Secondary:

```
BBBBBBB(Secondary) # show system interface vlan200
config system interface
    edit "vlan200"
        set vdom "root"
        set management-ip 2.2.2.2 255.255.255.248
        set remote-management-ip 2.2.2.1 255.255.255.248
        set allowaccess ping https ssh snmp http telnet fgfm radius-acct
        set interface "ha2"
        set vlanid 200
    next
end
```

**3.** Add a firewall policy to allow outside traffic to reach both management IPs on the VLAN interface.

```
config firewall policy
    edit 3
        set name "allow management traffic"
        set srcintf "any"
        set dstintf "vlan200"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set auto-asic-offload disable
    next
end
```

<!-- page 4661 -->
**4.** Add a static route on the **management PC** so traffic for the 2.2.2.0/24 management subnet is sent to the primary's WAN IP.

```
fosqa@ControlPC:~$ route -n
Kernel IP routing table
Destination
                Gateway
                                Genmask
                                                Flags Metric Ref
                                                                   Use Iface
0.0.0.0
                10.1.100.254
                                0.0.0.0
                                                UG
                                                     0
                                                            0
                                                                     0 eth1
2.2.2.0
                172.16.200.1
                                255.255.255.0
                                                UG
                                                     0
                                                            0
                                                                     0 eth2
172.16.200.0
                0.0.0.0
                                255.255.255.0
                                                U
                                                     0
                                                            0
                                                                     0 eth2
fosqa@ControlPC:~$
```

**Results**

SSH to both management IPs from the PC. The PC first reaches the primary at 2.2.2.1, then reaches the secondary at 2.2.2.2, in both cases through the primary's WAN interface.

```
fosqa@ControlPC:~$ ssh admin@2.2.2.1
AAAAAAA(Primary) # exit
Connection to 2.2.2.1 closed.
fosqa@ControlPC:~$ ssh admin@2.2.2.2
BBBBBBB(Secondary) #
```

Packet sniffer on the primary confirms that traffic destined for the secondary (2.2.2.2) arrives on `wan1`, is forwarded out `vlan200`, and is then carried over the heartbeat interface `ha2` to the secondary. Return traffic from the secondary comes back in on `vlan200` and is sent out `wan1` to the PC.

```
AAAAAAA(Primary) # diagnose sniffer packet any 'host 2.2.2.2' 4
interfaces=[any]
filters=[host 2.2.2.2]
6.327260 wan1
                in
                    172.16.200.55.36604 -> 2.2.2.2.22: syn 4013001556
6.327393 vlan200 out 172.16.200.55.36604 -> 2.2.2.2.22: syn 4013001556
6.327399 ha2
                out 172.16.200.55.36604 -> 2.2.2.2.22: syn 4013001556
6.327650 vlan200 in
                     2.2.2.2.22 -> 172.16.200.55.36604: syn 295514406 ack 4013001557
6.327691 wan1
                out 2.2.2.2.22 -> 172.16.200.55.36604: syn 295514406 ack 4013001557
```

When both `management-ip` and `remote-management-ip` are configured, FortiOS installs a kernel route for the remote management IP over the HA VLAN interface. On the primary:

<!-- page 4662 -->

```
AAAAAAA(Primary) # diagnose ip route list | grep 2.2.2
tab=65535 vf=0 vrf=0 scope=253 type=3(broadcast) proto=2(kernel) prio=0 0.0.0.0/0.0.0.0/0-
>2.2.2.0/32 pref=2.2.2.1 gwy=0.0.0.0 dev=42(vlan200)
tab=65535 vf=0 vrf=0 scope=254 type=2(local)
                                                proto=2(kernel) prio=0 0.0.0.0/0.0.0.0/0-
>2.2.2.1/32 pref=2.2.2.1 gwy=0.0.0.0 dev=42(vlan200)
tab=65535 vf=0 vrf=0 scope=253 type=3(broadcast) proto=2(kernel) prio=0 0.0.0.0/0.0.0.0/0-
>2.2.2.7/32 pref=2.2.2.1 gwy=0.0.0.0 dev=42(vlan200)
```

**Failover behavior**

After an HA failover, the roles swap: the former secondary (`BBBBBBB`) becomes primary and is reachable at 2.2.2.2, while the former primary (`AAAAAAA`) becomes secondary and is reachable at 2.2.2.1. Management access from the PC to both IPs continues to work after failover.

```
fosqa@ControlPC:~$ ssh admin@2.2.2.2
BBBBBBB(Primary) # exit
Connection to 2.2.2.2 closed.
fosqa@ControlPC:~$ ssh admin@2.2.2.1
AAAAAAA(Secondary) #
```

### Example 2: Remote authentication, syslog, and SNMP over the HA VLAN interface

To complete the management solution, the services that the standby unit needs to use for administrator authentication, logging, and SNMP are configured with the new `source-ip-interface` option so their traffic originates from the HA VLAN interface's IP. This lets each HA member source its management-plane traffic consistently from the HA VLAN interface rather than a physical interface, even when the unit is in the standby role. The example below uses `vlan200` as the HA VLAN interface and an authentication/syslog/SNMP server at 172.16.200.55.

**RADIUS**

```
config user radius
    edit "RAD1"
        set server "172.16.200.55"
        set secret *
        set source-ip-interface "vlan200"
    next
end
```

**LDAP**

```
config user ldap
    edit "abb"
        set server "172.16.200.55"
        set source-ip-interface "vlan200"
        set cnid "cn"
        set dn "fortinet"
    next
end
```

<!-- page 4663 -->
**TACACS+**

```
config user tacacs+
    edit "ccc"
        set server "172.16.200.55"
        set key *
        set source-ip-interface "vlan200"
    next
end
```

**Syslog**

```
config log syslogd setting
    set status enable
    set server "172.16.200.55"
    set source-ip-interface "vlan200"
end
```

**SNMP v2c community**

```
config system snmp community
    edit 1
        set name "REGR-HA"
        config hosts
            edit 1
                set source-ip-interface "vlan200"
                set ip 172.16.200.55 255.255.255.255
            next
        end
        set events cpu-high mem-low log-full intf-ip vpn-tun-up vpn-tun-down
    next
end
```

**SNMP v3 user**

```
config system snmp user
    edit "pub"
        set notify-hosts 172.23.2.10 172.23.1.43
        set source-ip-interface "ha_vlan2"
        set vrf-select 2
    next
end
```

After configuration, SNMP polling, SNMP traps, remote administrator authentication (RADIUS, LDAP, TACACS+), and syslog all operate over the HA VLAN interface's management IP and remote-management IP on both members.

<!-- page 4664 -->

### Troubleshooting and debugging

Use the following commands to verify that the HA VLAN remote management IP feature is working and to isolate problems.

**Verify the automatic static route**

When both `management-ip` and `remote-management-ip` are configured, FortiOS installs kernel routes for the management subnet over the HA VLAN interface. Check the route table on each member. The interface device index (`dev=42` in the example) maps to the HA VLAN interface (`vlan200`).

On the primary:

```
AAAAAAA(Primary) # diagnose ip route list | grep 2.2.2
tab=65535 vf=0 vrf=0 scope=253 type=3(broadcast) proto=2(kernel) prio=0 0.0.0.0/0.0.0.0/0-
>2.2.2.0/32 pref=2.2.2.1 gwy=0.0.0.0 dev=42(vlan200)
tab=65535 vf=0 vrf=0 scope=254 type=2(local)
                                                proto=2(kernel) prio=0 0.0.0.0/0.0.0.0/0-
>2.2.2.1/32 pref=2.2.2.1 gwy=0.0.0.0 dev=42(vlan200)
tab=65535 vf=0 vrf=0 scope=253 type=3(broadcast) proto=2(kernel) prio=0 0.0.0.0/0.0.0.0/0-
>2.2.2.7/32 pref=2.2.2.1 gwy=0.0.0.0 dev=42(vlan200)
```

On the secondary, note the additional FortiOS route entry that points to the primary as gateway — this is the route that lets the secondary reach the outside network through the primary:

```
BBBBBBB(Secondary) # diagnose ip route list | grep 2.2.2
tab=65535 vf=0 vrf=0 scope=253 type=3(broadcast) proto=2(kernel) prio=0 0.0.0.0/0.0.0.0/0-
>2.2.2.0/32 pref=2.2.2.2 gwy=0.0.0.0 dev=42(vlan200)
tab=65535 vf=0 vrf=0 scope=254 type=2(local)
                                                proto=2(kernel) prio=0 0.0.0.0/0.0.0.0/0-
>2.2.2.2/32 pref=2.2.2.2 gwy=0.0.0.0 dev=42(vlan200)
tab=65534 vf=0 vrf=0 scope=0
                               type=1(unicast) proto=17(fortios) prio=4294967295
0.0.0.0/0.0.0.0/0->0.0.0.0/0 pref=0.0.0.0 gwy=2.2.2.1 dev=42(vlan200)
```

If the kernel route for the remote management IP is missing, confirm that both `management-ip` and `remote-management-ip` are set on the HA VLAN interface, and that the HA VLAN interface is based on the heartbeat interface.

**Confirm the forwarding path with a packet sniffer**

Use the sniffer on the primary to confirm that traffic destined for the secondary's management IP arrives on the WAN interface, is forwarded out the HA VLAN interface, and is carried over the heartbeat interface to the secondary.

```
AAAAAAA(Primary) # diagnose sniffer packet any 'host 2.2.2.2' 4
interfaces=[any]
filters=[host 2.2.2.2]
6.327260 wan1
                in
                    172.16.200.55.36604 -> 2.2.2.2.22: syn 4013001556
6.327393 vlan200 out 172.16.200.55.36604 -> 2.2.2.2.22: syn 4013001556
6.327399 ha2
                out 172.16.200.55.36604 -> 2.2.2.2.22: syn 4013001556
```

The expected path is: `wan1` (in) →`vlan200` (out) →`ha2` (out to secondary). If traffic does not appear on `ha2`, check the HA heartbeat link and the VLAN configuration.

<!-- page 4665 -->

**Verify management service reachability**

Confirm that the management services configured with `source-ip-interface` are sourcing traffic from the HA VLAN interface IP. Ping the server from each member to confirm connectivity:

```
AAAAAAA(Primary) # execute ping 172.16.200.55
PING 172.16.200.55 (172.16.200.55): 56 data bytes
64 bytes from 172.16.200.55: icmp_seq=0 ttl=64 time=1.2 ms
...
```

If a service is unreachable from the secondary, verify that:

- The `source-ip-interface` on the service points to the HA VLAN interface (for example, `vlan200` or `ha_` `vlan2`).

- In VRF deployments, the corresponding `set vrf-select` value matches the VRF assigned to the HA VLAN interface.

- A firewall policy allows traffic between the HA VLAN interface and the service server.

### Routing NetFlow data over the HA management interface

In an HA environment, the `ha-direct` option allows data from services such as syslog, FortiAnalyzer, SNMP, and NetFlow to be routed over the outgoing interface.

The following example shows how NetFlow data can be routed over the HA management interface mgmt1.

An interface configured with `set dedicated-to management` under `config system interface` cannot be selected as an HA reserved management interface. The two roles have different interface ownership and routing requirements, so reserve the interface for HA management only (do not set `dedicated-to management` on it). See Out-of-band management with reserved management interfaces on page 4650.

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

<!-- page 4666 -->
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

<!-- page 4667 -->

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

## Maintenance

Maintaining firmware levels in a High Availability (HA) cluster is critical for security and stability. FortiOS provides flexible options for upgrading clusters, ranging from fully automated, zero-downtime procedures to manual, staged upgrades that allow for granular verification.

This section covers the two primary methods for HA firmware maintenance:

| **Topic** | **Summary** |
|---|---|
| Upgrading FortiGates in an HA cluster | The standard approach using default or simultaneous upgrade modes. |
| FGCP multi-version cluster upgrade | An advanced method that places the cluster into a temporary mixed-version state for testing and verification. |

<!-- page 4668 -->

### Upgrading FortiGates in an HA cluster

You can upgrade the firmware on an HA cluster in the same way as on a standalone FortiGate. During a firmware upgrade, the cluster upgrades the primary unit and all of the subordinate units to the new firmware image.

Before upgrading a cluster, back up your configuration (Configuration backup and restore on page 4555), schedule a maintenance window, and make sure that you are using a supported upgrade path (https://docs.fortinet.com/upgrade-tool).

### Uninterrupted upgrade

An uninterrupted upgrade occurs without interrupting communication in the physical or virtual cluster.

To upgrade the cluster firmware without interrupting communication, use the following steps. These steps are transparent to the user and the network, and might result in the cluster selecting a new primary unit.

**1.** The administrator uploads a new firmware image using the GUI or CLI. See Upgrading individual devices on page 4212 for details. **2.** The firmware is upgraded on all of the subordinate units. **3.** A new primary unit is selected from the upgraded subordinates. **4.** The firmware is upgraded on the former primary unit. **5.** Primary unit selection occurs, according to the standard primary unit selection process.

If all of the subordinate units crash or otherwise stop responding during the upgrade process, the primary unit will continue to operate normally, and will not be upgraded until at least one subordinate rejoins the cluster.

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

<!-- page 4669 -->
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

<!-- page 4670 -->

> **secondary-only**

| **Upgrade method** | **Outcome** | **Recommendation** |
|---|---|---|
| Initiate the upload or upgrade on the primary. | All non-primary members are upgraded. | Recommended for scenarios where there is more than one secondary HA member. |
| Initiate the upload or upgrade on the secondary member. | The secondary member where the image is uploaded is upgraded. | Same result as initiating an upgrade on a secondary member in `local-only` mode. |

This can apply to any HA clusters with two or more members. Administrators can initiate an upgrade on a secondary member by using its CLI console or accessing the device's GUI from its HA management interface.

Initially, when you prepare an HA cluster in A-P mode for upgrade, traffic passes through the primary unit (Node-A) as the secondary unit (Node-B) sits on standby.

After the upgrade is completed on a secondary unit, states and sessions are synchronized. The members are now operating in MVC mode; however, traffic continues to pass through Node-A.

Administrators can manually trigger failover to make Node-B the new primary when ready. This can be done by resetting the HA uptime or changing device priorities, whichever method is desired. Traffic now passes through Node-B.

<!-- page 4671 -->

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

<!-- page 4672 -->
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

<!-- page 4673 -->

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

<!-- page 4674 -->
## Advanced operations

This section details complex deployment scenarios and specialized configurations for HA clusters. These advanced operations extend beyond standard setups, allowing for geographically distributed redundancy, customized synchronization behaviors, and integration with specific network infrastructures.

This section covers the following advanced topics and configurations:

| **Topic** | **Summary** |
|---|---|
| Distributed HA clusters | Deploying cluster units across different physical locations to achieve geo- redundancy. |
| HA between remote sites over managed FortiSwitches | Utilizing the switch layer (MCLAG) to carry heartbeat signals between sites instead of dedicated fiber connections. |
| Cluster virtual MAC addresses | Managing how virtual MAC addresses are assigned to prevent conflicts and ensure reliable failover. |
| Disabling stateful SCTP inspection | Preventing packet drops in asymmetric routing scenarios within multi- homing topologies. |
| Manual failover of FortiGates deployed in an A-P architecture with VWP and using wildcard VLAN | Ensuring that non-native VLANs correctly update their paths during a failover in Virtual Wire Pair setups. |
| HA using a hardware switch to replace a physical switch | Deploying clusters without external switches by utilizing internal hardware switch configurations. |
| Override FortiAnalyzer and syslog server settings | Configuring secondary units to send logs to different destinations or use different source IPs than the primary unit. |
| **Topic** | **Summary** |
| FGCP HA between FortiGates of the same model with different AC and DC PSUs | Establishing redundancy across different power grids by clustering units with mixed power supply types. |
| Querying autoscale clusters for FortiGate VM | Verifying the status and synchronization of autoscale environments from secondary VM members. |
| Abbreviated TLS handshake after HA failover | Enabling faster session resumption for TLS traffic after a failover event. |
| HA with 802.3ad aggregate interfaces | Combine multiple physical links into a single logical interface. |
| HA with redundant interfaces | Combining two or more physical interfaces into a single redundant interface. |
| DHCP and PPPoE behavior in FortiGate HA clusters on page 4721 | How FortiGate HA clusters handle scenarios where units obtain their own IP addresses using DHCP or PPPoE, and how they operate when functioning as a DHCP server or DHCP relay. |
| Monitoring VLAN interfaces on page 4723 | Using VLAN heartbeat monitoring for HA clusters with VLAN interfaces. |
| HA monitoring support for software switch member interfaces on page 4724 | Software switch member interfaces can be used as HA monitor interfaces. |
| FGCP monitoring with interface group awareness on page 4727 | HA monitoring allows interfaces to be grouped and monitored collectively. |

<!-- page 4675 -->

### Distributed HA clusters

FGCP HA supports cluster units installed in different physical locations to achieve geo-redundancy. This may be desirable in large enterprises that deploy multiple data centers and network infrastructure to prevent interruptions caused by downtime in one location or region. Distributed clusters (or geographically distributed clusters) can have cluster units in different rooms in the same building, different buildings in the same location, or different geographical regions (cities, countries, or continents). When disruption is detected in one location, traffic can be routed to another location and failed over to the HA unit in the same cluster to prevent major downtime.

Just like any FGCP HA cluster, distributed clusters require heartbeat communication between cluster units over a Layer 2 network. In a distributed cluster, this heartbeat communication can take place over a dedicated lease-line, MPLS, or other L2 WAN solutions. Most Data Center Interconnect (DCI) or MPLS-based solutions that support Layer 2 extensions between the remote data centers should also support HA heartbeat communication between the FortiGates in the distributed locations.

For more information about FGCP HA heartbeats, see HA heartbeat interface on page 4616.

<!-- page 4676 -->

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

<!-- page 4677 -->

connections for the FortiSwitches). The FortiSwitches can be different models, but must all support MCLAG and be running version 6.4.2 or later.

This example shows how to configure heartbeat VLANs to assign to the access ports that the heartbeat interfaces connect to, passing over the trunk between the FortiSwitches on the two sites.

FortiGate HA is with two FortiGates in separate locations and the switch layer connection between the FortiSwitches is used for the heartbeat signal.

**To configure the example:**

**1.** Disconnect the physical connections between Site 1 and Site 2:

- Disconnect the cable on Site 1 FSW-1 port 12.

- Disconnect the cable on Site 1 FSW-2 port 10. **2.** Configure Site 1:

<!-- page 4678 -->

**a.** On the FortiGate, go to *WiFi & Switch Controller > FortiLink Interface* and configure FortiLink:

**b.** Go to *System > HA* and configure HA: **i.** Set the heartbeat ports to the ports that are connected to FortiSwitch. **ii.** Adjust the priority and enable override so that this FortiGate becomes the primary.

**c.** Go to *WiFi & Switch Controller > FortiSwitch VLANs* and create switch VLANs that are dedicated to each FortiGate HA heartbeat interface between the two FortiGates: Heartbeat VLAN 1000 and Heartbeat VLAN 1100.

<!-- page 4679 -->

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

<!-- page 4680 -->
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

<!-- page 4681 -->

**To test the configuration to confirm what happens when there is a failover:**

**1.** On both PC-1 and PC-2, access the internet and monitor traffic. The traffic should be going through the primary FortiGate. **2.** Perform a continuous ping to an outside IP address, then reboot any one of the FortiSwitches. Traffic from both Site 1 and Site 2 to the internet should be recovered in approximately five seconds. **3.** Perform a continuous ping to an outside IP address, then force an HA failover (see Force HA failover for testing and demonstrations on page 4732). Traffic from both Site 1 and Site 2 to the internet should be recovered in approximately five seconds. **4.** After an HA failover, on the new primary FortiGate, go to *WiFi & Switch Controller > Managed FortiSwitch*. The switch layer tiering will be changed so that the directly connected FortiSwitches are at the top of the topology.

### Cluster virtual MAC addresses

In a cluster, each primary device interface requires a virtual MAC (VMAC) address. HA uses VMAC addresses during failover. If a failover occurs, the new primary device interfaces will have the same VMAC addresses and IP addresses as the failed primary device. As a result, most network equipment will identify the new primary device as the same device as the failed primary device and continue to communicate with the cluster.

The following methods are available to assign VMAC addresses to interfaces:

- Manual assignment

- Automatic assignment based on MAC address

- Automatic assignment based on vcluster ID, group ID, and physical index

See Determining VMAC addresses on page 4683 for more information.

<!-- page 4682 -->

If a cluster is operating in NAT mode with an automatic VMAC assignment method, FGCP assigns a different VMAC address to each primary device interface. VLAN subinterfaces are assigned the same VMAC address as the physical interface that the VLAN subinterface is added to. Redundant or 802.3ad aggregate interfaces are assigned the VMAC address of the first interface in the redundant or aggregate list.

If a cluster is operating in transparent mode with an automatic VMAC assignment method, FGCP assigns a VMAC address to the primary device's management IP address. Since you can connect to the management IP address from any interface, all FortiGate interfaces appear to have the same VMAC address.

The MAC address of a reserved management interface does not change to a VMAC address; it keeps its original MAC address.

Subordinate device MAC addresses do not change. Use `diagnose hardware deviceinfo nic` `<interface>` on the subordinate device to display the MAC addresses of each interface.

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

| **Parameter** | **Description** |
|---|---|
| `arps <integer>` | Set the number of gratuitous ARPs; lower the value to reduce traffic, and increase the value to reduce failover time (1 - 60, default = 5). |
| `arps-interval <integer>` | Set the time between gratuitous ARPs; lower the value to reduce failover time, and increase the value to reduce traffic, in seconds (1 - 20, default = 8). |
| **Parameter** | **Description** |
| `gratuitous-arps {enable \|` `disable}` | Enable/disable gratuitous ARPs (default = enable). |
| `link-failed-signal {enable \|` `disable}` | Enable/disable shutting down all interfaces for one second after a failover. Use if gratuitous ARPs do not update the network (default = disable). |

<!-- page 4683 -->

If you disable sending gratuitous ARP packets, it is recommended to enable the `link-failed-signal` setting. The `linked-fail-signal` alerts the connected switches of a failed link, which triggers them to react immediately to the changes.

For more information about gratuitous ARP packets see RFC 826 and RFC 3927.

### Determining VMAC addresses

The following methods are available to assign virtual MAC addresses to interfaces, and they are listed in order of highest to lowest priority:

- Manual VMAC assignment on page 4683

- Automatic VMAC assignment based on hardware MAC address on page 4684

- Automatic VMAC assignment based on vcluster ID, group ID, and physical index on page 4684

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

<!-- page 4684 -->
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

- **Virtual cluster (vcluster) ID**: What is the vcluster ID that the interface belongs to?

The vcluster ID used in the following logic is the number configured in the FortiGate minus 1. In this example the cluster ID is 0:

```
config vcluster
    edit 1
```

- **Group ID**: What is the group ID that the interface belongs to?

<!-- page 4685 -->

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

- 010 = 02

- Vcluster ID = 0

- Physical index

- port7 physical index = 10

- 1010 = 00010102

- port8 physical index = 12

- 1210 = 00011002

- port9 physical index = 14

- 1410 = 00011102 Resulting in these VMAC addresses:

<!-- page 4686 -->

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

| **Interface** | **VMAC binary (last 16 bits)** | **VMAC hex (full)** |
|---|---|---|

|  | **Group ID** | **Vcluster** **ID** | **Physical index** |  |
|---|---|---|---|---|
| port1 | 1 1 0 0 1 0 0 0 | 1 | 1 1 0 0 1 0 0 | 00:09:0f:09:c8:e4 |
| port2 | 1 1 0 0 1 0 0 0 | 1 | 1 1 1 1 0 0 0 | 00:09:0f:09:c8:f8 |
| port3 | 1 1 0 0 1 0 0 0 | 1 | 1 1 1 1 1 1 1 | 00:09:0f:09:c8:ff |

**Logic 3: vcluster ID 0 & 1, group ID < 256, and physical index > 127**

The start of the VMAC address is always `70:4c:a5:--:--:--` with the last 24 bits defined as follows:

<!-- page 4687 -->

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

<!-- page 4688 -->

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

In an operating cluster, the current hardware address of each cluster device interface is changed to the HA virtual MAC address by the FGCP. The `macaddr` option is not available for a functioning cluster.

**To display MAC addresses on a FortiGate operating in HA:**

```
# diagnose hardware deviceinfo nic port1
...
Current_HWaddr 00:09:0f:09:ff:02
Permanent_HWaddr 08:5b:0e:72:3b:b2
```

<!-- page 4689 -->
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

### Disabling stateful SCTP inspection

There is an option in FortiOS to disable stateful SCTP inspection. This option is useful when FortiGates are deployed in a high availability (HA) cluster that uses the FortiGate Clustering Protocol (FGCP) and virtual clustering in a multihoming topology. In this configuration, the primary stream control transmission protocol (SCTP) path traverses the primary FortiGate node by using its active VDOM (for example, VDOM1), and the backup SCTP path traverses the other passive FortiGate node by using its active VDOM (for example, VDOM2).

When stateful SCTP inspection is enabled, SCTP heartbeat traffic fails by means of the backup path because the primary path goes through a different platform and VDOM. Since there is no state sharing between VDOMs, the passive FortiGate is unaware of the original SCTP session and drops the heartbeats because of no associated sessions. When stateful SCTP inspection is disabled, the passive node permits the SCTP heartbeats to pass.

When set to `enable`, SCTP session creation without SCTP INIT is enabled. When set to `disable`, SCTP session creation without SCTP INIT is disabled (this is the default setting):

<!-- page 4690 -->

```
config system settings
    set sctp-session-without-init {enable | disable}
end
```

The following is an example topology and scenario:

In this example, FGT_A and FGT_B are in HA a-p mode with two virtual clusters. Two primaries exist on different FortiGate units. PC1 eth1 can access PC5 eth1 through VDOM1, and PC1 eth2 can access PC5 eth2 through VDOM2.

On PC5, to listen for an SCTP connection:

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

### Manual failover of FortiGates deployed in an A-P architecture with VWP and using wildcard VLAN

When the `bounce-intf-upon-failover` command is enabled, all monitored interfaces, includes aggregate interface members, are explicitly brought down during failover on the secondary device. This enhancement addresses a previous limitation where only the native VLAN received Gratuitous ARPs, leaving non-native VLANs unaware of the failover event.

<!-- page 4691 -->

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

**4.** Initiate a ping from PC1 to PC5 which go through the Virtual-Wire-Pair

<!-- page 4692 -->

**5.** Check the FDB table on the primary device:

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

<!-- page 4693 -->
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

<!-- page 4694 -->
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

<!-- page 4695 -->
### HA using a hardware switch to replace a physical switch

An HA cluster can be deployed without physical switches connecting the traffic interfaces on the primary and secondary members. This setup may be desirable in certain environments where the network infrastructure must be kept to a bare minimum.

Generally, using a hardware switch to replace a physical switch is not recommended, as it offers no redundancy or interface monitoring. If one FortiGate loses power, all of the clients connected to that FortiGate device cannot go to another device until that FortiGate recovers. A hardware switch cannot be used as a monitor interface in HA. Any incoming or outgoing link failures on hardware member interfaces will not trigger failover; this can affect traffic. Therefore, assess your environment thoroughly before applying this solution.

<!-- page 4696 -->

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

<!-- page 4697 -->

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

<!-- page 4698 -->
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

### Override FortiAnalyzer and syslog server settings

In an HA cluster, secondary devices can be configured to use different FortiAnalyzer devices and syslog servers than the primary device. VDOMs can also override global syslog server settings.

### Configure a different syslog server on a secondary HA device

<!-- page 4699 -->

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

<!-- page 4700 -->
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

<!-- page 4701 -->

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

<!-- page 4702 -->
### FGCP HA between FortiGates of the same model with different AC and DC PSUs

To improve power redundancy, FGCP HA clusters can support forming HA between units of the same model but with different AC PSU and DC PSU power supplies. This enables redundancy in a situation where power is completely lost on the AC grid, but traffic can fail over to a cluster member running on an independent DC grid.

FGCP HA is not supported for HA between an AC powered and a DC powered FortiGate 6000F or 7000F chassis.

The cluster members must be the same model with the same firmware installed, and must have the same hardware configuration other than the PSU.

In the following examples, there is an FGCP cluster with AC and DC PSU members: a FortiGate 1800F-DC (primary) and FortiGate 1800F (secondary).

<!-- page 4703 -->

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

<!-- page 4704 -->

**6.** Click *OK*. **7.** Verify that the cluster status is *Synchronized*.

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

<!-- page 4705 -->
**4.** Verify the cluster status on the secondary FortiGate:

<!-- page 4706 -->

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

<!-- page 4707 -->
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

<!-- page 4708 -->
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

<!-- page 4709 -->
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

<!-- page 4710 -->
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

<!-- page 4711 -->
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

<!-- page 4712 -->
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
(Secondary) # diagnose sys ha checksum autoscale-cluster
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

<!-- page 4713 -->
**To get ha sync information from the secondary device:**

```
(Secondary) # get test hasync 50
autoscale_count=69. current_jiffies=41235125
    10.0.0.6, timeo=31430, serial_no=FGVM04TM19001766
    10.0.0.7, timeo=31430, serial_no=FGVM04TM19008156
    10.0.0.5, timeo=31430, serial_no=FGTAZR7UZRKKNR3D
```

### Abbreviated TLS handshake after HA failover

TLS sessions that pass through an HA A-A or A-P cluster can use an abbreviated TLS handshake instead of a full TLS handshake upon failover from a primary HA unit to a secondary HA unit. This reduces session pickup delays by reducing the time needed to renegotiate the TLS session, given that the TLS session ticket can be re-used.

To accomplish this, FortiOS uses the web proxy global `ssl-ca-cert` to generate the key used in the TLS session ticket:

```
config web-proxy global
    set ssl-ca-cert "Fortinet_CA_SSL"
end
```

<!-- page 4714 -->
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

<!-- page 4715 -->

### HA with 802.3ad aggregate interfaces

You can use 802.3ad Link Aggregation and Link Aggregation Control Protocol (LACP) to combine multiple physical links into a single logical interface. This increases throughput and provides network resiliency.

In an HA cluster, HA monitoring treats the aggregate link as a single interface. A failure is only registered if all physical members in the aggregate link fail. The aggregate interface uses a virtual MAC address derived from the first physical port in the bundle.

For optimal LACP and HA failover performance in Active-Passive or Active-Active modes, the connected switches should support multiple Link Aggregation Groups (LAGs). This allows the subordinate unit to participate in LACP negotiation during normal operation, reducing failover delay.

If the switch does not support multiple LAGs for the same MAC address (the virtual MAC shared by the cluster), you must prevent the subordinate unit from participating in LACP negotiation using the `set lacp-ha-slave` `disable` command to avoid cluster disruption. If the link-level redundancy is the primary requirement and load-balancing is not needed see HA with redundant interfaces on page 4718.

Disabling LACP on the subordinate unit prevents the use of Active-Active mode and may increase failover time. Additionally, using Static LACP may further reduce delay but risks failing to detect non-physical link issues due to the lack of LAC Protocol Data Unit (LACPDU) heartbeats.

In this example, two FortiGate units are configured in a HA cluster to ensure continuous network uptime. The units utilize Port 5 and Port 6 as dedicated heartbeat links to synchronize sessions and monitor device health. To prevent bottlenecks and provide redundancy, physical ports are combined into 802.3ad Link Aggregates, connecting the internal network and the internet router through redundant switches. If the primary FortiGate fails, the secondary unit instantly takes over the traffic, maintaining seamless connectivity for all users.

<!-- page 4716 -->

**To configure the FortiGates for HA operation in the GUI:**

**1.** On both FortiGates, go to *System > HA* and configure the following:

| **Option** | **Value** |
|---|---|
| *Mode* | Active-Passive |
| *Group Name* | Pochiya |
| *Password* | *********** |
| *Heartbeat interfaces* | port5 port6 |
| *Heartbeat Interface Priority* | port5: 50 port6: 50 |

**2.** Click *OK*.

**To configure the aggregate interfaces in the GUI:**

**1.** Go to *Network > Static Routes* and temporarily delete any routes using member ports (port1 to port4). **2.** Go to *Network > Interfaces* and click *Create new > Interface*. **3.** Configure the WAN aggregate interface:

| **Option** | **Value** |
|---|---|
| *Name* | WAN_Aggregate |
| *Type* | 802.3ad Aggregate |
| *Interface Members* | port1 port2 |
| *IP/Netmask* | 172.20.120.141/24 |

**4.** Click *OK*. **5.** Click *Create new > Interface* again to create the internal aggregate interface:

| **Option** | **Value** |
|---|---|
| *Name* | Internal_Aggregate |
| *Type* | 802.3ad Aggregate |
| *Interface Members* | port3 port4 |
| *IP/Netmask* | 10.11.101.100/24 |

**6.** Click *OK*.

**To disable LACP on the subordinate unit (CLI only):**

You must use the CLI to prevent the subordinate unit from sending LACP packets.

<!-- page 4717 -->

```
config system interface
    edit "WAN_Aggregate"
        set lacp-ha-slave disable
    next
    edit "Internal_Aggregate"
        set lacp-ha-slave disable
    next
end
```

**To configure static routing in the GUI:**

**1.** Go to *Network > Static Routes* and click *Create new*. **2.** Configure the following:

| **Option** | **Value** |
|---|---|
| *Destination* | 0.0.0.0/0.0.0.0 |
| *Gateway Address* | 172.20.120.2 |
| *Interface* | WAN_Aggregate |

**3.** Click *OK*.

**To configure HA port monitoring in the GUI:**

**1.** Go to *System > HA*. **2.** Edit the primary unit in the *Cluster Members* list. **3.** Set *Monitor Interfaces* to WAN_Aggregate and Internal_Aggregate . **4.** Click *OK*.

**To configure HA with aggregate interfaces in the CLI:**

**1.** Configure HA on both units:

```
config system ha
    set mode a-p
    set group-name Pochiya
    set password *********
    set hbdev port5 50 port6 50
end
```

**2.** Create aggregate interfaces with LACP slave participation disabled:

```
config system interface
    edit "WAN_Aggregate"
        set type aggregate
        set member port1 port2
        set lacp-ha-slave disable
        set ip 172.20.120.141 255.255.255.0
    next
    edit "Internal_Aggregate"
        set type aggregate
        set member port3 port4
        set lacp-ha-slave disable
        set ip 10.11.101.100 255.255.255.0
    next
end
```

<!-- page 4718 -->
**3.** Configure static routing:

```
config router static
    edit 1
        set gateway 172.20.120.2
        set device "WAN_Aggregate"
    next
end
```

**4.** Configure HA monitoring:

```
config system ha
    set monitor "WAN_Aggregate" "Internal_Aggregate"
end
```

### HA with redundant interfaces

You can combine two or more physical interfaces into a single redundant interface. Unlike aggregate interfaces (LACP), redundant interfaces do not increase throughput; instead, they provide a pure active-backup failover mechanism. Traffic is processed by a single port at a time, failing over to the next available member only if the active link goes down.

In an HA cluster, HA monitoring treats the redundant interface as a single logical entity. A cluster failover is triggered only if all physical ports within the redundant interface fail. The redundant interface uses a virtual MAC address derived from the first physical port added to its configuration.

While redundant interfaces provide physical link failover, they do not offer the load-balancing benefits of 802.3ad aggregation. See HA with 802.3ad aggregate interfaces on page 4715 for more information. Redundant interfaces are best suited for environments where switches do not support LACP or when simple link-level redundancy is the primary requirement.

In this example, two FortiGate units are configured in an HA cluster. Port 5 and Port 6 are used as heartbeat links. Redundant interfaces are used to connect to the internet (Port 1 and Port 2) and the internal network (Port 3 and Port 4). This ensures that if a cable or switch port fails on either unit, the redundant link takes over immediately without requiring a full cluster failover.

<!-- page 4719 -->

**To configure the FortiGates for HA operation in the GUI:**

**1.** On both FortiGates, go to *System > HA* and configure the following:

| **Option** | **Value** |
|---|---|
| *Mode* | Active-Passive |
| *Group Name* | Pochiya |
| *Password* | *********** |
| *Heartbeat interfaces* | port5 port6 |
| *Heartbeat Interface Priority* | port5: 50 port6: 50 |

**2.** Click *OK*.

**To configure the redundant interfaces in the GUI:**

**1.** Go to *Network > Static Routes* and temporarily delete any routes using member ports (port1 to port4). **2.** Go to *Network > Interfaces* and click *Create new > Interface*. **3.** Configure the WAN redundant interface:

| **Option** | **Value** |
|---|---|
| *Name* | WAN_Redundant |
| *Type* | Redundant Interface |
| *Interface Members* | port1 port2 |
| *IP/Netmask* | 172.20.120.141/24 |

**4.** Click *OK*. **5.** Click *Create new > Interface* again to create the internal redundant interface:

<!-- page 4720 -->

| **Option** | **Value** |
|---|---|
| *Name* | Internal_Redundant |
| *Type* | Redundant Interface |
| *Interface Members* | port3 port4 |
| *IP/Netmask* | 10.11.101.100/24 |

**6.** Click *OK*.

**To configure static routing in the GUI:**

**1.** Go to *Network > Static Routes* and click *Create new*. **2.** Configure the following:

| **Option** | **Value** |
|---|---|
| *Destination* | 0.0.0.0/0.0.0.0 |
| *Gateway Address* | 172.20.120.2 |
| *Interface* | WAN_Redundant |

**3.** Click *OK*.

**To configure HA port monitoring in the GUI:**

**1.** Go to *System > HA*. **2.** Edit the primary unit in the *Cluster Members* list. **3.** Set *Monitor Interfaces* to WAN_Redundant and Internal_Redundant. **4.** Click *OK*.

**To configure HA with redundant interfaces in the CLI:**

**1.** Configure HA on both units:

```
config system ha
    set mode a-p
    set group-name Pochiya
    set password *********
    set hbdev port5 50 port6 50
end
```

**2.** Create redundant interfaces:

```
config system interface
    edit "WAN_Redundant"
        set type redundant
        set member port1 port2
        set ip 172.20.120.141 255.255.255.0
    next
    edit "Internal_Redundant"
        set type redundant
        set member port3 port4
        set ip 10.11.101.100 255.255.255.0
    next
end
```

<!-- page 4721 -->
**3.** Configure static routing:

```
config router static
    edit 1
        set gateway 172.20.120.2
        set device "WAN_Redundant"
    next
end
```

**4.** Configure HA monitoring:

```
config system ha
    set monitor "WAN_Redundant" "Internal_Redundant"
end
```

### DHCP and PPPoE behavior in FortiGate HA clusters

This topic outlines how FortiGate HA clusters handle scenarios where units obtain their own IP addresses using DHCP or PPPoE, and how they operate when functioning as a DHCP server or DHCP relay.

It includes the following operational modes:

- FortiGate as a DHCP or PPPoE client on page 4721

- DHCP relay operation in a FortiGate HA cluster on page 4722

- DHCP server operation in a FortiGate HA cluster on page 4722

Each subsection explains the expected behaviors, HA-specific requirements, and operational impacts to ensure consistency, reliability, and seamless failover across the cluster.

### FortiGate as a DHCP or PPPoE client

A FortiGate interface can use DHCP or PPPoE to obtain its own IP address. These dynamic addressing methods are supported in HA deployments, but require specific configuration sequencing to ensure stable cluster operation.

**HA support for DHCP and PPPoE**

- FortiGate fully supports using DHCP or PPPoE on HA cluster interfaces.

- However, these features must be enabled after the HA cluster is formed.

- This ensures that the primary unit negotiates and maintains the correct dynamic IP address on behalf of the cluster.

<!-- page 4722 -->

**Risks when enabled before HA formation**

If an interface is already using DHCP or PPPoE before HA is enabled, the following issues may occur:

- Incorrect or inconsistent IP assignments across units.

- Failure to reach the DHCP or PPPoE server during HA negotiation.

- Possible disruption in WAN connectivity while the cluster becomes operational.

### DHCP relay operation in a FortiGate HA cluster

A FortiGate HA cluster can function as a DHCP relay agent, forwarding DHCP client messages to an external DHCP server. In an HA environment, the relay process is tightly controlled to ensure consistent behavior across the cluster.

**Primary unit responsibilities**

In both active-passive and active-active HA modes, all DHCP relay sessions are handled exclusively by the primary unit. This ensures deterministic forwarding and prevents duplication of relay traffic.

**Failover behavior**

If an HA failover occurs:

- Active DHCP relay sessions are not resumed by the new primary. As a result, DHCP clients may need to retransmit their DHCP requests.

- The external DHCP server continues to manage all lease allocations, ensuring no lease conflicts occur.

### DHCP server operation in a FortiGate HA cluster

A FortiGate HA cluster can function as a fully integrated DHCP server. In an HA setup, the primary unit is responsible for all DHCP related operations, ensuring consistent lease assignment and preventing conflicts.

**Primary unit responsibilities**

- Respond to all DHCP requests.

- Maintain the complete DHCP lease database.

- Automatically synchronize the lease database to all subordinate units.

**Failover behavior**

If an HA failover occurs:

The newly elected primary unit already holds the most up to date DHCP lease database. This prevents issues such as:

- Incorrect IP address assignments

- Duplicate lease allocations

- Lost or stale lease information

<!-- page 4723 -->

**Cluster formation and lease database merging**

When an HA cluster is first formed:

- Any unit joining as a subordinate might already contain an existing DHCP lease database from prior standalone operation.

- To ensure consistency across the cluster, all DHCP lease databases from all units are merged into a single unified database. This consolidated database is then synchronized to every cluster unit.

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

With a `vlan-hb-interval` of 5 seconds and a `vlan-hb-lost-threshold` of 3, the system detects a VLAN failure after 5 × 3 = 15 seconds.

**To check VLAN heartbeat monitor status:**

Run the following command to view the HA VLAN heartbeat monitor status:

```
# diagnose sys ha vlan-hb-monitor
```

Example output:

<!-- page 4724 -->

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

### HA monitoring support for software switch member interfaces

Software switch member interfaces can be used as HA monitor interfaces. Previously, these interfaces could not be monitored. This enhancement improves configuration flexibility and enables more reliable failover using existing interface layouts.

### Example

**To check that the software switch member interfaces are used as HA monitor interfaces:**

**1.** Configure a software switch interface:

```
config system switch-interface
    edit "sw1"
        set vdom "root"
        set member "port1" "port2"
    next
end
```

**2.** Configure HA to monitor the software switch member interfaces:

```
config system ha
    set group-id 240
    set group-name "FG_HA"
    set mode a-p
    set password ENC 5BgrSGI4E
    set hbdev "ha1" 50 "ha2" 100
    set session-pickup enable
    set override enable
    set priority 200
    set monitor "port1" "port2" "wan1" "wan2"
end
```

<!-- page 4725 -->
**3.** Check the interface status:

```
FGT_A # get system ha status
HA Health Status: OK
Model: FortiGate-101F
Mode: HA A-P
Group Name: FG_HA
Group ID: 240
Debug: 0
Cluster Uptime: 0 days 0h:1m:19s
Cluster state change time: 2026-02-03 11:05:52
Primary selected using:
    <2026/02/03 11:05:52> vcluster-1: FG101FTK19003737 is selected as the primary because its
override priority is larger than peer member FG101FTK19002788.
ses_pickup: enable, ses_pickup_delay=disable
override: enable
Configuration Status:
    FG101FTK19003737(updated 3 seconds ago): in-sync
    FG101FTK19003737 chksum dump: 75 36 6e e1 b5 e5 d4 c9 9f 06 04 ff e4 d1 5c c9
    FG101FTK19002788(updated 4 seconds ago): in-sync
    FG101FTK19002788 chksum dump: 75 36 6e e1 b5 e5 d4 c9 9f 06 04 ff e4 d1 5c c9
System Usage stats:
    FG101FTK19003737(updated 3 seconds ago):
        sessions=5, average-cpu-user/nice/system/idle=0%/0%/0%/99%, memory=35%
    FG101FTK19002788(updated 4 seconds ago):
        sessions=3, average-cpu-user/nice/system/idle=0%/0%/0%/99%, memory=34%
HBDEV stats:
    FG101FTK19003737(updated 3 seconds ago):
        ha1: physical/1000auto, up, rx-bytes/packets/dropped/errors=207719/438/0/0,
tx=173193/337/0/0
        ha2: physical/1000auto, up, rx-bytes/packets/dropped/errors=762549/2018/0/0,
tx=365824/982/0/0
    FG101FTK19002788(updated 4 seconds ago):
        ha1: physical/1000auto, up, rx-bytes/packets/dropped/errors=177032/379/0/0,
tx=199336/391/0/0
        ha2: physical/1000auto, up, rx-bytes/packets/dropped/errors=857970/1991/0/0,
tx=318297/1107/0/0
MONDEV stats:
    FG101FTK19003737(updated 3 seconds ago):
        port1: physical/1000auto, up, rx-bytes/packets/dropped/errors=9714/136/0/0,
tx=1795/13/0/0
        port2: physical/1000auto, up, rx-bytes/packets/dropped/errors=4374/47/0/0,
tx=5777/81/0/0
        wan1: physical/1000auto, up, rx-bytes/packets/dropped/errors=135184/614/0/0,
tx=191326/490/0/0
        wan2: physical/1000auto, up, rx-bytes/packets/dropped/errors=2368/14/0/0,
tx=1770/3/0/0
    FG101FTK19002788(updated 4 seconds ago):
        port1: physical/1000auto, up, rx-bytes/packets/dropped/errors=11196/157/0/0,
tx=1337/7/0/0
        port2: physical/1000auto, up, rx-bytes/packets/dropped/errors=5016/54/0/0,
tx=1337/7/0/0
        wan1: physical/1000auto, up, rx-bytes/packets/dropped/errors=12847/156/0/0, tx=0/0/0/0
        wan2: physical/1000auto, up, rx-bytes/packets/dropped/errors=1838/11/0/0, tx=0/0/0/0
number of member: 2
FGT_A
                , FG101FTK19003737, HA cluster index = 0
FGT_B
                , FG101FTK19002788, HA cluster index = 1
number of vcluster: 1
vcluster 1: work 169.254.0.1
Primary: FG101FTK19003737, HA operating index = 0
Secondary: FG101FTK19002788, HA operating index = 1
```

<!-- page 4726 -->
**4.** Shutdown the port2 connection on the switch side and confirm that the link is down:

```
FGT_A # diagnose hardware deviceinfo nic port2
Description
                    :FortiASIC NP6XLITE Adapter
Driver Name
                    :FortiASIC NP6XLITE Driver
Current_HWaddr
                     04:d5:90:04:f8:a1
Permanent_HWaddr
                     04:d5:90:04:f8:a1
========== Link Status ==========
Speed
                    :N/A
Duplex
                    :N/A
link_status
                    :Down
============ Counters ===========
Rx Pkts
                    :212
Rx Bytes
                    :16716
```

**5.** Check that failover occurred and FGT_A became the secondary after the failover:

```
FGT_A # get system ha status
HA Health Status:
    WARNING: FG101FTK19003737 has mondev down;
Model: FortiGate-101F
Mode: HA A-P
Group Name: FG_HA
Group ID: 240
Debug: 0
Cluster Uptime: 0 days 0h:9m:41s
Cluster state change time: 2026-02-03 11:12:21
Primary selected using:
    <2026/02/03 11:12:21> vcluster-1: FG101FTK19002788 is selected as the primary because the
value of link-failure + pingsvr-failure is less than peer member FG101FTK19003737.
    <2026/02/03 11:05:52> vcluster-1: FG101FTK19003737 is selected as the primary because its
override priority is larger than peer member FG101FTK19002788.
ses_pickup: enable, ses_pickup_delay=disable
override: enable
MONDEV stats:
    FG101FTK19003737(updated 4 seconds ago):
        port1: physical/1000auto, up, rx-bytes/packets/dropped/errors=61541/932/0/0,
tx=5960/34/0/0
        port2: physical/00, down, rx-bytes/packets/dropped/errors=16716/212/0/0,
tx=28485/435/0/0
        wan1: physical/1000auto, up, rx-bytes/packets/dropped/errors=686500/3018/0/0,
tx=1007397/2263/0/0
        wan2: physical/1000auto, up, rx-bytes/packets/dropped/errors=9146/47/0/0,
tx=7080/12/0/0
    FG101FTK19002788(updated 5 seconds ago):
        port1: physical/1000auto, up, rx-bytes/packets/dropped/errors=62501/948/0/0,
tx=5597/32/0/0
        port2: physical/1000auto, up, rx-bytes/packets/dropped/errors=23868/309/0/0,
tx=17183/223/0/0
        wan1: physical/1000auto, up, rx-bytes/packets/dropped/errors=330856/1711/0/0,
tx=433062/950/0/0
        wan2: physical/1000auto, up, rx-bytes/packets/dropped/errors=8616/44/0/0,
tx=4720/8/0/0
number of member: 2
FGT_A
                , FG101FTK19003737, HA cluster index = 0
FGT_B
                , FG101FTK19002788, HA cluster index = 1
number of vcluster: 1
vcluster 1: standby 169.254.0.2
Secondary: FG101FTK19003737, HA operating index = 1
Primary: FG101FTK19002788, HA operating index = 0
```

<!-- page 4727 -->
### FGCP monitoring with interface group awareness

HA monitoring allows interfaces to be grouped and monitored collectively. Administrators can define failover behavior based on group status instead of individual interfaces, improving stability in complex topologies and reducing unnecessary failover events.

<!-- page 4728 -->

In this HA example, two link monitor groups are created with multiple group members:

- The internal group contains the following members: port1, port2, port3, and a minimum of one member must be up by default for the group to be up.

- The outgoing group contains the following members:  wan1, wan2 and dmz, and a minimum of two members must be up for the group to be up.

The groups are monitored. When one member of each group goes down, no failover occurs because enough group members are up for the groups to be up. However, when two members of the outgoing group go down, the minimum number of up members is not met, and FortiGate fails over to the secondary unit in the cluster.

**To configure link group monitoring:**

**1.** On the primary FortiGate in the HA cluster, configure link groups, and enable link group monitoring: Two link monitor groups are created: internal and outgoing. The internal group is up when at least one group member is up, which is the default setting. The outgoing group is up when at least two group members are up (`set min-members 2`).

```
config system ha
    config link-group
        edit "internal"
            set member "port1" "port2"
"port3"
        next
        edit "outgoing"
            set member "wan1" "wan2"
"dmz"
            set min-members 2
        next
    end
    set override enable
    set priority 200
    set link-group-monitor "internal" "outgoing"
end
```

<!-- page 4729 -->
**2.** On the primary FortiGate, view the vcluster information:

```
(Primary)# diagnose sys ha dump-by vcluster
            HA information.
vcluster_nr=1
vcluster-1: state/o/chg_time=2(work)/1(helo)/1774297178(2026-03-23 13:19:38)
        pingsvr_flip_timeout/expire=3600s/0s
        link group:
        internal(prio=50,status=up), member status: port1(up) port2(up) port3(down)
        outgoing(prio=50,status=up), member status: wan1(up) wan2(up) dmz(down)
        'FG101FTK19003069': ha_prio/o=1/1, link_failure=0, pingsvr_failure=0, flag=0x00000000,
mem_failover=0, uptime/reset_cnt=7/1
        'FG101FTK19003370': ha_prio/o=0/0, link_failure=0, pingsvr_failure=0, flag=0x00000001,
mem_failover=0, uptime/reset_cnt=0/1
```

In the `internal` group, two of the three ports are up (port1 and port2), and port3 is down. The link group is up because it meets the requirements of at least one up group member. In the `outgoing` group, two of the three ports are up (wan1 and wan2), and dmz is down. The link group is up because it meets the requirements of at least two up group members. **3.** On the secondary FortiGate, view the vcluster information after wan2 and port2 go down:

```
(Secondary)# diagnose sys ha dump-by vcluster
            HA information.
vcluster_nr=1
vcluster-1: state/o/chg_time=3(standby)/2(work)/1774308016(2026-03-23 16:20:16)
        pingsvr_flip_timeout/expire=3600s/3561s
        link group:
        internal(prio=50,status=up), member status: port1(up) port2(down) port3(down)
        outgoing(prio=50,status=down), member status: wan1(up) wan2(down) dmz(down)
        'FG101FTK19003069': ha_prio/o=0/0, link_failure=0, pingsvr_failure=0, flag=0x00000001,
mem_failover=0, uptime/reset_cnt=10845/1
        'FG101FTK19003370': ha_prio/o=1/1, link_failure=50, pingsvr_failure=0,
flag=0x00000000, mem_failover=0, uptime/reset_cnt=0/2
```

In the `internal` link monitor group, two of the three ports are down (port2 and port3), and port1 is up. The link group is up because it meets the requirements of at least one up group member. In the `outgoing` link monitor group, two of the three ports are down (wan2 and dmz), and wan1 is up. The link group is down because only one group member is up, which fails to meet the minimum requirement of at least two up group members. The HA cluster fails over to the secondary unit. **4.** On the secondary FortiGate, view the HA status:

```
(Secondary)# get sys ha status
HA Health Status: OK
Model: FortiGate-101F
Mode: HA A-P
Group Name: mmmlll
Group ID: 300
Debug: 0
Cluster Uptime: 0 days 3h:4m:16s
Cluster state change time: 2026-03-23 16:20:16
Primary selected using:
    <2026/03/23 16:20:16> vcluster-1: FG101FTK19003069 is selected as the primary because the
value of link-failure + pingsvr-failure is less than peer member FG101FTK19003370.
    <2026/03/23 13:19:38> vcluster-1: FG101FTK19003370 is selected as the primary because its
override priority is larger than peer member FG101FTK19003069.
ses_pickup: enable, ses_pickup_delay=disable
override: enable
Configuration Status:
    FG101FTK19003370(updated 0 seconds ago): in-sync
    FG101FTK19003370 chksum dump: 89 0f 35 97 80 c3 b0 74 62 eb 25 ab 43 25 eb dd
    FG101FTK19003069(updated 2 seconds ago): in-sync
    FG101FTK19003069 chksum dump: 89 0f 35 97 80 c3 b0 74 62 eb 25 ab 43 25 eb dd
System Usage stats:
    FG101FTK19003370(updated 0 seconds ago):
        sessions=0, average-cpu-user/nice/system/idle=4%/0%/0%/95%, memory=34%
    FG101FTK19003069(updated 2 seconds ago):
        sessions=6, average-cpu-user/nice/system/idle=5%/0%/7%/87%, memory=36%
HBDEV stats:
    FG101FTK19003370(updated 0 seconds ago):
        ha1: physical/1000auto, up, rx-bytes/packets/dropped/errors=705942/5298/0/0,
tx=28233056/55261/0/0
        ha2: physical/1000auto, up, rx-bytes/packets/dropped/errors=88653370/195779/0/0,
tx=40464030/84449/0/0
    FG101FTK19003069(updated 2 seconds ago):
        ha1: physical/1000auto, up, rx-bytes/packets/dropped/errors=465634559/867811/0/0,
tx=28092032/55289/0/0
        ha2: physical/1000auto, up, rx-bytes/packets/dropped/errors=97389244/200257/0/0,
tx=31745955/80008/0/0
number of member: 2
EEEEEEEEEEEEEEEEEEE, FG101FTK19003370, HA cluster index = 0
FFFFF
                , FG101FTK19003069, HA cluster index = 1
number of vcluster: 1
vcluster 1: standby 169.254.0.2
Secondary: FG101FTK19003370, HA operating index = 1
Primary: FG101FTK19003069, HA operating index = 0
2
```

<!-- page 4730 -->
## Troubleshooting

Ensuring the health and consistency of an HA cluster is essential for maintaining network uptime. When issues arise, prompt identification of formation errors, synchronization discrepancies, or failover behaviors is required to restore redundancy.

This section covers the necessary steps and commands for diagnosing and resolving common HA issues:

<!-- page 4731 -->

| **Topic** | **Summary** |
|---|---|
| Troubleshoot an HA formation | Identifies the strict hardware and firmware prerequisites required for a cluster to form. This section also details how to diagnose and resolve critical situations. |
| Force HA failover for testing and demonstrations | Explains how to use the execute ha failover command to manually trigger a failover. This is useful for validating redundancy during maintenance windows or demonstrating failover capabilities to auditors without physically disconnecting cables. |
| Check HA synchronization status | Describes methods to verify that the configuration is identical across all cluster members. It covers how to interpret checksum mismatches in the GUI and CLI to identify specific configuration tables that are out of sync. |
| Replacing a failed cluster unit | Provide instructions for completing an RMA transfer in the FortiCloud portal. |

### Troubleshoot an HA formation

The following are requirements for setting up an HA cluster or FGSP peers.

Cluster members must have:

- The same model.

- The same hardware configuration.

- The same connections.

- The same generation.

The requirement to have the same generation is done as a best practice as it avoids issues that can occur later on. If you are unsure if the FortiGates are from the same generation, please contact customer service.

### Troubleshooting common HA formation errors

**One member keeps shutting down during HA setup (hard drive failure)**

If one member has a hard drive failure but the other does not, the one with the hard drive failure will be shut down during HA setup. In this case, RMA the member to resolve the issue.

**Split brain scenario**

A split brain scenario occurs when two or more members of a cluster cannot communicate with each other on the heartbeat interface, causing each member to think it is the primary. As a result, each member assumes the primary HA role and applies the same IP and virtual MAC addresses on its interfaces. This causes IP and MAC conflicts on the network, and causes flapping on L2 devices when they learn the same MAC address on ports connected to different FortiGates.

A split brain scenario is usually caused by a complete lost of the heartbeat link or links. This can be a physical connectivity issue, or less commonly, something blocking the heartbeat packets between the HA members.

<!-- page 4732 -->

Another cause is congestion and latency in the heartbeat links that exceeds the heartbeat lost intervals and thresholds.

The following are common symptoms of a split brain scenario:

- The connections to the FortiGates in the cluster work intermittently when trying to connect with administrative access.

- Sessions cannot be established through the FortiGate, and the traffic drops.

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

### Force HA failover for testing and demonstrations

This command should only be used for testing, troubleshooting, maintenance, and demonstrations. Do not use it in a live production environment outside of an active maintenance window.

HA failover can be forced on an HA primary device. The device will stay in a failover state (secondary) regardless of the conditions. The only way to remove the failover status is by manually turning it off.

### Syntax

```
execute ha failover set <cluster_id>
execute ha failover unset <cluster_id>
```

| **Variable** | **Description** |
|---|---|
| `<cluster_id>` | The cluster ID is `1` for any cluster that is not in virtual cluster mode, and can be `1` or `2` if virtual cluster mode is enabled. |

<!-- page 4733 -->

### Example

**To manually force an HA failover in the GUI:**

**1.** On the primary FortiGate, go to the *System > HA* pane, and select a member. The *Diagnostics and Tools* button is displayed. **2.** Click *Diagnostics and Tools* to display a slide-in pane.

**3.** Click *Actions* and select *Force HA failover*. A confirmation dialog displays. **4.** Click *OK* to confirm. The cluster fails over to the secondary unit. **5.** On the secondary unit (the new primary unit): **a.** Log in to FortiOS. **b.** Go to *System > HA*, and select a member. **c.** Click the *Diagnostics and Tools* button to display the slide-in pane. **d.** Click *Actions* and select *Undo HA Failover*.

**To manually force an HA failover in the CLI:**

```
# execute ha failover set 1
Caution: This command will trigger an HA failover.
It is intended for testing purposes.
Do you want to continue? (y/n)y
```

<!-- page 4734 -->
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

<!-- page 4735 -->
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

<!-- page 4736 -->
### Check HA synchronization status

The HA synchronization status can be viewed in the GUI through either a widget on the *Dashboard* or on the *System > HA* page. It can also be confirmed through the CLI.

When a cluster is out of synchronization, configuration changes may not propagate, leading to potential management and failover inconsistencies that affect configuration integrity.

When units are out of synchronization in an HA cluster, the GUI will compare the HA checksums and display the tables that caused HA to be out of synchronization. This can be visualized on the HA monitor page and in the HA status widget.

### Initial verification

Before performing advanced troubleshooting, ensure that both cluster members are running the identical firmware version using the following command on both units:

```
get system status
```

To access the secondary unit's CLI for verification, use the `execute ha manage <id> <username>` command from the primary unit.

### HA synchronization status in the GUI

Following HA setup, the *HA Status* widget can be added to the *Dashboard*. It shows the HA synchronization statuses of the members.

A green checkmark is shown next to each member that is in synchronization.

A member that is out of synchronization is highlighted in red. Hover the cursor over the *Not Synchronized* status to see a pop-up information panel showing the HA checksums and specific tables and objects that caused the cluster to the be out of synchronization.

You can also go to *System > HA* to see the synchronization statuses of the members. A member that is out of synchronization will have a red icon next to its name. Hover the cursor over the not synchronized device to see the tables that are out of synchronization and the checksum values.

<!-- page 4737 -->

- Synchronized:

- Unsynchronized:

Click *Force resync* in the pop-up to force the not synchronized unit to try to synchronize with the Primary unit.

To view additional diagnostic information, select a cluster member and click *Diagnostics and Tools*.

The slide-in pane displays device details, including the serial number, role, model, HA mode, and firmware version.

- The *HA status* tab displays information such as disk status, storage usage, session usage, memory usage, and heartbeat status.

<!-- page 4738 -->

- The *Config diff* tab displays configuration differences between the primary and secondary units.

Click *Force resync* to force the not synchronized unit to try to synchronize with the Primary unit. The *Force* *resync* button is grayed out when the cluster is synchronized. Under *Actions*, use the *Force HA failover* button to force a failover. See Manually force an HA failover in the GUI on page 1 for details about this process.

### HA synchronization status in the CLI

In the CLI, run the `get system ha status` command to see if the cluster is in synchronization . The synchronization status is reported under `Configuration Status`.

Key output sections to monitor:

- `Primary selected using`: Indicates why the current primary was elected (such as uptime or priority).

- `Configuration Status`: Shows whether each serial number is in-sync or out-of-sync. It also displays the checksum dump; if these strings do not match between members, they are out of synchronization.

- `HBDEV / MONDEV stats`: Verifies that heartbeat and monitoring interfaces are up and passing traffic.

When both members are in synchronization:

```
# get system ha status
HA Health Status: OK
Model: FortiGate-VM64-HV
Mode: HA A-P
Group Name: docs
Group ID: 7
Debug: 0
Cluster Uptime: 0 days 16h:42m:32s
Cluster state change time: 2026-04-10 07:19:26
Primary selected using:
    <2026/04/10 07:19:26> vcluster-1: FGVMXXXX00000007 is selected as the primary because its
override priority is larger than peer member FGVMXXXX00000008.
    <2026/04/09 08:10:09> vcluster-1: FGVMXXXX00000007 is selected as the primary because it's the
only member in the cluster.
    <2026/04/08 12:21:00> vcluster-1: FGVMXXXX00000008 is selected as the primary because its
override priority is larger than peer member FGVMXXXX00000007.
    <2026/04/08 12:21:00> vcluster-1: FGVMXXXX00000007 is selected as the primary because it's the
only member in the cluster.
ses_pickup: disable
override: disable
unicast_hb: peerip=172.24.168.8, myip=172.24.168.8, hasync_port='port4'
Configuration Status:
    FGVMXXXX00000007(updated 5 seconds ago): in-sync
    FGVMXXXX00000007 chksum dump: 93 e1 51 4f f4 05 09 d6 ff 31 41 26 66 55 57 74
    FGVMXXXX00000008(updated 90237 seconds ago): out-of-sync
    FGVMXXXX00000008 chksum dump: 82 9b 70 77 88 01 e7 0a 21 ba c5 72 fc 9f 6d da
System Usage stats:
    FGVMXXXX00000007(updated 5 seconds ago):
        sessions=10, average-cpu-user/nice/system/idle=1%/0%/2%/96%, memory=70%
    FGVMXXXX00000008(updated 90237 seconds ago):
        sessions=13, average-cpu-user/nice/system/idle=1%/0%/0%/97%, memory=76%
HBDEV stats:
    FGVMXXXX00000007(updated 5 seconds ago):
        port4: physical/10000full, up, rx-bytes/packets/dropped/errors=105722696/253867/0/0,
tx=94453091/232594/0/0
    FGVMXXXX00000008(updated 90237 seconds ago):
        port4: physical/10000full, up, rx-bytes/packets/dropped/errors=56255256/179632/0/0,
tx=88333718/182761/0/0
number of member: 2
FGT_B
                , FGVMXXXX00000007, HA cluster index = 0
FGT_A
                , FGVMXXXX00000008, HA cluster index = 1
number of vcluster: 1
vcluster 1: work 172.24.168.8
Primary: FGVMXXXX00000007, HA operating index = 0
Secondary: FGVMXXXX00000008, HA operating index = 1
```

<!-- page 4739 -->
When one of the members is out of synchronization:

```
# get system ha status
HA Health Status: OK
Model: FortiGate-VM64-HV
Mode: HA A-P
Group Name: docs
Group ID: 7
Debug: 0
Cluster Uptime: 0 days 16h:30m:41s
Cluster state change time: 2026-04-10 07:19:26
Primary selected using:
    <2026/04/10 07:19:26> vcluster-1: FGVMXXXX00000007 is selected as the primary because its
override priority is larger than peer member FGVMXXXX00000008.
    <2026/04/09 08:10:09> vcluster-1: FGVMXXXX00000007 is selected as the primary because it's the
only member in the cluster.
    <2026/04/08 12:21:00> vcluster-1: FGVMXXXX00000008 is selected as the primary because its
override priority is larger than peer member FGVMXXXX00000007.
    <2026/04/08 12:21:00> vcluster-1: FGVMXXXX00000007 is selected as the primary because it's the
only member in the cluster.
ses_pickup: disable
override: disable
unicast_hb: peerip=172.24.168.8, myip=172.24.168.8, hasync_port='port4'
Configuration Status:
    FGVMXXXX00000007(updated 4 seconds ago): in-sync
    FGVMXXXX00000007 chksum dump: 93 e1 51 4f f4 05 09 d6 ff 31 41 26 66 55 57 74
    FGVMXXXX00000008(updated 89526 seconds ago): out-of-sync
    FGVMXXXX00000008 chksum dump: 82 9b 70 77 88 01 e7 0a 21 ba c5 72 fc 9f 6d da
System Usage stats:
    FGVMXXXX00000007(updated 4 seconds ago):
        sessions=10, average-cpu-user/nice/system/idle=0%/0%/0%/100%, memory=70%
    FGVMXXXX00000008(updated 89526 seconds ago):
        sessions=13, average-cpu-user/nice/system/idle=1%/0%/0%/97%, memory=76%
HBDEV stats:
    FGVMXXXX00000007(updated 4 seconds ago):
        port4: physical/10000full, up, rx-bytes/packets/dropped/errors=103951517/248888/0/0,
tx=92482453/228316/0/0
    FGVMXXXX00000008(updated 89526 seconds ago):
        port4: physical/10000full, up, rx-bytes/packets/dropped/errors=56255256/179632/0/0,
tx=88333718/182761/0/0
number of member: 2
FGT_B
                , FGVMXXXX00000007, HA cluster index = 0
FGT_A
                , FGVMXXXX00000008, HA cluster index = 1
number of vcluster: 1
vcluster 1: work 172.24.168.8
Primary: FGVMXXXX00000007, HA operating index = 0
Secondary: FGVMXXXX00000008, HA operating index = 1
```

<!-- page 4740 -->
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

<!-- page 4742 -->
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

<!-- page 4743 -->
### Advanced troubleshooting and hardware checks

In some cases, synchronization fails due to environmental factors or local database mismatches.

- ISDB Versions: Ensure the Internet Service Database (ISDB) versions match. Update the unit that has the lower version if they are different.

- Disk Matching: Use the `diagnose hardware device disk` command to verify that disk sizes and statuses match. If a disk shows `Need format` the unit must be removed from the cluster and the disk formatted.

- Config Error Log: Run the `diagnose debug config-error-log read` command to see if specific commands were rejected by the secondary unit during the synchronization process.

- Certificate Bundles: Always verify the Certificate Bundle versions using the `diagnose autoupdate` `versions | grep Certificate -A6` command. Mismatched CA bundles are a common cause of invisible synchronization failures.

### Hard reset of secondary unit

If software troubleshooting fails, re-imaging the secondary unit with a primary unit backup is the most reliable recovery method:

**1.** Backup: Take a global configuration backup from the primary unit. **2.** Isolate: Disconnect all data and heartbeat cables from the secondary unit. **3.** Restore: Upload the primary unit's backup to the secondary unit using a console connection. **4.** Modify: Change the hostname and lower the HA priority on the secondary unit to ensure that it does not trigger a failover upon reconnection. If a Reserved Management Interface is used, you must also update its unique IP address (and gateway if on a different subnet) to avoid conflicts and maintain out-of-band management. **5.** Reconnect: Connect heartbeat cables first, verify synchronization with the `get system ha status` command, and then reconnect data cables.

### Replacing a failed cluster unit

This procedure describes how to safely remove a failed unit from a FortiGate HA cluster and integrate a replacement (or a repaired) unit. These steps ensure the cluster remains stable and the new unit does not inadvertently take over as the primary unit before it is ready. This process does not interrupt cluster operations unless network cabling changes are required to accommodate the new hardware.

### Prerequisites for the replacement unit

The replacement or repaired unit must meet these strict criteria to successfully join the cluster:

- Hardware consistency: You must maintain identical hardware configurations across all cluster members, including the same model, generation, RAM, and number of hard disks/SSDs.

- Firmware build: The replacement must run the exact same firmware build as the active cluster.

- Licensing: All units must have the same level of licensing.

<!-- page 4744 -->

- Operating mode: The unit must be in the same mode (NAT or Transparent) as the cluster.

- VDOM mode: The unit must be in single VDOM mode initially.

- Certificates: You may install third-party certificates on the primary unit before forming the cluster; these will synchronize to the replacement unit once it joins.

### Step 1: Prepare for removal (failover check)

Before physically disconnecting the failed unit, you must confirm the status of the cluster:

- Check cluster health: Ensure the remaining unit is healthy and has taken over all traffic.

- Manual failover: If the "failed" unit is still partially responsive or acting as the primary unit, manually trigger a failover (by adjusting HA priority or disconnecting its heartbeat interface) to ensure the healthy unit is the primary before you remove the hardware. This prevents traffic drops during the physical swap.

- Physical disconnection: Once the healthy unit is confirmed as primary, disconnect the failed unit from both the cluster heartbeat and the network.

### Step 2: RMA transfer and registration

If you are replacing a unit through RMA, you must transfer the registration and services so the new unit can access the correct licenses.

**1.** Log in to the FortiCloud Support portal. **2.** Go to *Products > Product List* and select the *Serial Number* (or HA vSN) of the failed unit. **3.** In the *Registration* widget, click *RMA Transfer*. **4.** Enter the serial number of the new replacement unit and complete the wizard. **5.** Register and apply any specific license keys to the replacement unit to match the cluster's licensing level.

### Step 3: Configure the replacement unit (ensure secondary status)

To prevent the new unit from accidentally becoming the primary unit and over-writing your production config with a blank one, follow this safety-first configuration:

**1.** Isolate the unit: Perform the initial configuration using the Console or Management port while the unit is not connected to the network. **2.** Set low priority: Set the HA priority of the replacement unit to a value significantly lower than the existing primary. (For example, set the primary to 200 and the replacement to 100.) **3.** Match HA Settings: Configure the HA group ID, group name, and password to match the existing cluster. **4.** Override disabled: Ensure `set override disable` is configured in the HA settings. This ensures the unit with the longest uptime (the existing primary) remains the leader. **5.** Mode sync: If the cluster is in transparent mode, you must switch the replacement unit to transparent mode using the CLI/GUI before connecting it to the cluster to avoid broadcast loops or traffic interruptions.

### Step 4: Connect the replacement

**1.** Cabling: Connect the heartbeat (HA) interfaces first. **2.** Power on: Turn on the replacement unit. **3.** Monitor synchronization: Use the command `get system ha status` on the primary to see the new unit join.

<!-- page 4745 -->

**4.** Data cables: Once the units are in sync (the *Configuration Status* shows as *in-sync*), connect the remaining data/network cables. The cluster will automatically synchronize the configuration from the primary to the replacement unit.

## Best practices

FortiGate HA is designed to eliminate single points of failure in your network security infrastructure. By clustering devices using the FGCP, you ensure enhanced reliability through seamless failover and can achieve increased performance.

The following best practices focus on architectural design and operational standards to maximize cluster stability and uptime:

**Architecture and topology**

- **Redundant Heartbeat Design**: Design the cluster with at least two heartbeat connections to prevent "split-brain" scenarios where communication is lost and both units attempt to become the Primary.

- **Heartbeat Isolation**: Physically isolate heartbeat traffic. Ideally, connect the heartbeat interfaces directly back-to-back. If switches are required (for clusters with more than two units), use dedicated switches or VLANs strictly for heartbeat traffic to avoid network congestion affecting cluster stability.

- **Symmetrical Network Connectivity**: Ensure both cluster members have identical physical connections to the internal and external networks. This guarantees that if a failover occurs, the secondary unit has the exact same network access as the failed unit.

- **Full Mesh**: To ensure there is no single source of failure, use a full mesh design to connect your cluster members. This involves using 2 ingress and 2 egress interfaces, preferably in an aggregate or redundant interface configuration. Connect these interfaces to redundant switches.

**Hardware and licensing alignment**

- **Hardware Consistency**: Maintain identical hardware configurations across all cluster members, including the same model, generation, RAM, and number of hard disks/SSDs. Mismatched hardware can prevent the cluster from forming or functioning correctly.

- **Firmware Uniformity**: Ensure all units are running the exact same firmware version and build number.

- **Unified Licensing**: Register all cluster members under the same FortiCare account. This prevents potential licensing conflicts and downtime, especially regarding FortiGuard services. Also maintain the same subscriptions and expiration dates

**Failover logic and monitoring**

- **Strategic Interface Monitoring**: Configure the cluster to monitor only the most critical network paths (typically the internal LAN and external WAN interfaces). A failover should only be triggered if a link essential to traffic flow goes down.

- **Avoid Monitoring Heartbeats**: Do not configure the cluster to "monitor" the heartbeat interfaces themselves, as their status is handled separately by the HA protocol.

- **Consistent Override Policy**: Standardize the "Override" setting across all members. It should be either uniformly enabled (to prioritize a specific device) or disabled (to prioritize uptime) on all units to ensure predictable primary unit selection.

<!-- page 4746 -->

- **Heartbeat optimization**: Fine tune your heartbeat frequencies and intervals to failover within the timeframe that is within your expectations. If sub-second failover is required, change the heartbeat interval metric from 100ms to 10ms

**Performance optimization**

- **Session Synchronization Efficiency**: Use the session-pickup-delay feature to filter out short-lived sessions (like DNS or quick HTTP lookups) from being synchronized. This reduces CPU and bandwidth overhead on the heartbeat links.

- **Dedicated Session Sync Interface**: For high-traffic environments, offload session synchronization traffic from the heartbeat interface to a dedicated data interface (using session-sync-dev). This prevents heartbeat congestion during traffic spikes.

- **Heartbeat Bandwidth Management**: Avoid using heartbeat interfaces for regular traffic processing. Keeping these interfaces dedicated prevents user traffic from congesting the link and causing false failovers.

**Management and operations**

- **Out-of-Band Management**: Utilize reserved management interfaces for cluster administration. This assigns a unique IP to each member, allowing for direct monitoring (via SNMP) and management of the secondary unit without affecting the primary's operation.

- **Synchronized Upgrades**: Plan for "Uninterrupted Upgrades" where the cluster manages the firmware update sequence (Secondary -> Primary) to minimize traffic disruption during maintenance windows.

**Security**

- **Heartbeat Encryption**: Enable authentication and encryption for heartbeat packets, especially if the heartbeat links pass through shared switches. This prevents unauthorized devices from joining the cluster or spoofing heartbeat signals.
