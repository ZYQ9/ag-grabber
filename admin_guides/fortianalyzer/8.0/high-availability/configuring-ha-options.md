---
product: "FortiAnalyzer"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/96349350-e847-11f1-831c-8acd96f18539/FortiAnalyzer-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/8.0.3/administration-guide"
chapter: "High Availability"
title: "Configuring HA options"
pages: [670, 678]
---

# Configuring HA options

<!-- page 670 -->

To configure HA options go to *System Settings > HA* and configure FortiAnalyzer units to create an HA cluster or change cluster configuration.

In *System Settings > HA*, use the *Cluster Settings* pane to create or change HA configuration, and use the *Cluster Status* pane to monitor HA status.

To configure a cluster, set the *Operation Mode* of the primary unit to *Active-Passive* or *Active-Active*. Then add the IP addresses and serial numbers of each secondary unit to the primary unit peer list. The IP address and serial number of the primary unit and all secondary units must be added to each secondary unit's HA configuration. The primary unit and all secondary units must have the same *Group Name*, *Group ID* and *Password*.

You can connect to the primary unit GUI to work with FortiAnalyzer. Using configuration synchronization, you can configure and work with the cluster in the same way as you work with a standalone FortiAnalyzer unit.

Configure the following settings:

> **Cluster Settings**

| **Operation Mode** | Select *Active-Passive* or *Active-Active* to configure the FortiAnalyzer unit for HA. You can use *Active-Active* mode to create a geo-redundant solution. For more information, see Geo-redundant HA on page 674. Select *Standalone* to stop operating in HA mode. |
|---|---|
| **Preferred Role** | Select the preferred role when this unit first joins the HA cluster. If the preferred role is *Primary*, then this unit becomes the primary unit if it is configured first in a new HA cluster. If there is an existing primary unit, then this unit becomes a secondary unit. |

<!-- page 671 -->

|  | The default is *Secondary* so that the unit can synchronize with the primary unit. A secondary unit cannot become a primary unit until it is synchronized with the current primary unit. |
|---|---|
| **Initial Sync** | Initial data sync from the primary node is required before the node is fully functional as an HA member. During initial setup, at least one node must have *Initial Sync* disabled. If all nodes have *Initial Sync* enabled during initial setup, the cluster will get stuck trying to synchronize. During initial setup, any node with *Initial Sync* enabled will pull the initial data sync from the primary node. The primary node itself is elected from among the nodes that have *Initial Sync* disabled. Once the initial setup is complete, nodes added later can have *Initial Sync* enabled (default) without issue. They will sync to the current primary node. |

> During initial setup, at least one node must have *Initial Sync* disabled. If all nodes have *Initial Sync* enabled during initial setup, the cluster will get stuck trying to synchronize. During initial setup, any node with *Initial Sync* enabled will pull the initial data sync from the primary node. The primary node itself is elected from among the nodes that have *Initial Sync* disabled. Once the initial setup is complete, nodes added later can have *Initial Sync* enabled (default) without issue. They will sync to the current primary node.

> **Cluster Virtual IP**

| **IP Address** | The IP address for which the FortiAnalyzer HA unit is to provide redundancy. |
|---|---|
| **Interface** | The interface the FortiAnalyzer HA unit uses to provide redundancy. |
| **Action** | Click the plus (+) to add another virtual IP. Click the x to remove a virtual IP from the list. |

> **Cluster Settings**

| **Peer IP** | Type the IP address of another FortiAnalyzer unit in the cluster. |
|---|---|
| **Peer SN** | Type the serial number of the FortiAnalyzer unit corresponding to the entered IP address. |
| **Action** | Click the plus (+) to add another FortiAnalyzer unit in the cluster. Click the x to remove a FortiAnalyzer unit from the cluster. |
| **Group Name** | Type a group name that uniquely identifies the FortiAnalyzer HA cluster. All units in a cluster must have the same *Group Name*, *Group ID* and *Password*. |
| **Group ID** | Type a group ID from 1 to 255 that uniquely identifies the FortiAnalyzer HA cluster. |
| **Password** | A password for the HA cluster. All members of the HA cluster must have the same password. |
| **Heart Beat Interval** | The time the primary unit waits between sending heartbeat packets, in seconds. The heartbeat interval is also the amount of time that secondary units waits before expecting to receive a heartbeat packet from the primary unit. By default, the *Heart Beat Interval* is set to 4. |
| **Heart Beat** **Interface** | Select the interface used to send heartbeat packets. |
| **Failover Threshold** | The number of seconds that one of the cluster units waits to receive HA heartbeat packets from other cluster units before assuming that the other cluster units have failed. This value corresponds to *Heart Beat Interval* x 3 and it is automatically updated based on the configured *Heart Beat Interval*. For example, the failure is detected after 12 seconds with the default settings: • *Heart Beat Interval*: 4 • *Failover Threshold*: 12 The *Heart Beat Interval* can be increased or decreased to adapt to latency conditions of your network and to detect legitimate failures. |
| **Priority** | The priority or seniority of the secondary unit in the cluster. |
| **Log Data Sync** | This option is on by default. It provides real-time log synchronization among cluster members. |

<!-- page 672 -->

## Log synchronization

To ensure logs are synchronized among all HA units, FortiAnalyzer HA synchronizes logs in two states: initial logs synchronization and real-time log synchronization.

### Initial Logs Sync

When you add a unit to an HA cluster, the primary unit synchronizes its logs with the new unit. After initial sync is complete, the secondary unit automatically reboots. After the reboot, the secondary unit rebuilds its log database with the synchronized logs.

You can see the status in the *Cluster Status* pane *Initial Logs Sync* column.

During initial setup, at least one node must have *Initial Sync* disabled. If all nodes have *Initial Sync* enabled during initial setup, the cluster will get stuck trying to synchronize. During initial setup, any node with *Initial Sync* enabled will pull the initial data sync from the primary node. The primary node itself is elected from among the nodes that have *Initial Sync* disabled. Once the initial setup is complete, nodes added later can have *Initial Sync* enabled (default) without issue. They will sync to the current primary node.

### Log Data Sync

After the initial log synchronization, the HA cluster goes into real-time log synchronization state.

*Log Data Sync* is turned on by default for all units in the HA cluster.

<!-- page 673 -->

When *Log Data Sync* is turned on in the primary unit, the primary unit forwards logs in real-time to all secondary units. This ensures that the logs in the primary and secondary units are synchronized.

*Log Data Sync* is turned on by default in secondary units so that if the primary unit fails, the secondary unit selected to be the new primary unit will continue to synchronize logs with secondary units.

If you want to use a FortiAnalyzer unit as a standby unit (not as a secondary unit), then you don't need real-time log synchronization so you can turn off *Log Data Sync*.

## Configuration synchronization

Configuration synchronization provides redundancy and load balancing among the cluster units. A FortiAnalyzer HA cluster synchronizes the configuration of the following modules to all cluster units:

- Device Manager

- Incidents & Alerts

- Reports

- Most System Settings

FortiAnalyzer HA synchronizes most *System Settings* in the HA cluster. The following table shows which *System* *Setting* configurations are synchronized:

| **System Setting** | **Configuration synchronized** |
|---|---|
| **Dashboards > Status > System** **Information** | Only *Administrative Domain* is synchronized. All other settings in the System Information widget are not synchronized. |
| **ADOMs, including Storage Info** | Yes |
| **Administrators** | Yes |
| **Admin Profiles** | Yes |
| **Remote Authentication Server** | Yes |
| **Fabric Management** | No |
| **SAML SSO** | Yes |
| **Admin Settings** | Yes |
| **HA** | No |
| **Network > Interface** | No |
| **Network > DNS** | No |
| **Network > Routing Table** | No |
| **Network > Packet Capture** | No |
| **Network > SNMP** | Yes |
| **SIEM Collector** | Yes, except for the *Collector Name*. |
| **System Setting** | **Configuration synchronized** |
|  | The primary and secondary FortiAnalyzer nodes operate as independent SIEM Collectors, and each node must be registered with the FortiSIEM Supervisor. For more information, see SIEM Collector in HA mode on page 542 |
| **Event Logs** | No |
| **Certificates > Local Certificate** | No |
| **Certificates > CA Certificate** | Yes |
| **Certificates > CRL** | Yes |
| **Certificates > Remote CA Certificate** | Yes |
| **Advanced > Log Forwarding** | Yes |
| **Advanced > Logging Topology** | Yes |
| **Advanced > Device Log Settings** | Yes |
| **Advanced > Mail Server** | Yes |
| **Advanced > Syslog Server** | Yes |
| **Advanced > Meta Fields** | Yes |
| **Advanced > Log Fetch** | Yes |
| **Advanced > Task Monitor** | Yes |
| **Advanced > Miscellaneous Settings** | Yes |

<!-- page 674 -->

## Geo-redundant HA

The active-active mode for FortiAnalyzer HA helps to create a geo-redundant solution.

In FortiAnalyzer HA active-passive mode, a layer 2 connection is required between HA members in order to set up the HA cluster virtual IP. In active-active mode, however, a layer 2 connection is not required between data centers at different locations.

Below is a brief comparison between FortiAnalyzer HA in active-passive and active-active mode.

| **active-passive** | **active-active** |
|---|---|
| Only the HA primary can receive logs and archive files from its directly connected device and forward them to HA secondary. | All HA members can receive logs and archive files from its directly connected device and forward logs and archive files to its HA peer. |
| Only the HA primary can forward data to the remote server. | All HA members can forward its directly received logs and archive file to the remote server. |

<!-- page 675 -->

In the examples below, the goal is to build an active-active geo-redundant layer 3 FortiAnalyzer HA cluster between two data centers. The FortiAnalyzer HA members are located in different places. They are communicating with each other via routers. There is no layer 2 connection.

Unicast must be enabled for the HA heartbeat in order for the cluster to operate in this mode. This setting can only be configured from the CLI. For more information on enabling the unicast heartbeat setting, see the FortiAnalyzer CLI Reference. VRRP (IP protocol 112) must be allowed through any connecting firewalls between the cluster members.

**To build a geo-redundant FortiAnalyzer HA via the GUI:**

**1.** In the first FortiAnalyzer, configure the primary in *System Settings > HA*.

- For *Operation Mode*, select *Active-Active*.

- For *Preferred Role*, select *Primary*.

- For *Initial Sync*, toggle to *Disabled*.

During initial setup, at least one node must have *Initial Sync* disabled. If all nodes have *Initial* *Sync* enabled during initial setup, the cluster will get stuck trying to synchronize. During initial setup, any node with *Initial Sync* enabled will pull the initial data sync from the primary node. The primary node itself is elected from among the nodes that have *Initial Sync* disabled. Once the initial setup is complete, nodes added later can have *Initial Sync* enabled (default) without issue. They will sync to the current primary node.

- Complete the other fields, including *Peer IP* and *Peer SN*.

- Cluster Virtual IP (VIP) is optional. It requires a layer 2 connection between HA members. If VIP is not configured, select the interface which is used to communicate with the peer as *Heart Beat Interface*. You can click the *X* icon next to the VIP entry to remove it.

**2.** In the second FortiAnalyzer, configure the primary in *System Settings > HA*.

<!-- page 676 -->

- For *Operation Mode*, select *Active-Active*.

- For *Preferred Role*, select *Secondary*.

- For *Initial Sync*, you can leave it *Enabled*.

- Complete the other fields, including *Peer IP* and *Peer SN*.

- Cluster VIP is optional. It requires a layer 2 connection between HA members. If VIP is not configured, select the interface which is used to communicate with the peer as *Heart Beat Interface*. You can click the *X* icon next to the VIP entry to remove it.

**To build a geo-redundant FortiAnalyzer HA via the CLI:**

For more information about the FortiAnalyzer CLI commands, see the FortiAnalyzer CLI Reference.

**1.** Configure the FortiAnalyzer HA. When configuring the FortiAnalyzer `system ha`, set `mode` to `a-a`. The `vip` is optional; if there is no layer 2 connection between HA members, `vip` will not work. In this case, set `hb-interface` as the interface which is used to communicate with the peer. **a.** Configure the first FortiAnalyzer. In the CLI, enter the following commands:

```
config system ha
    set mode a-a
    set group-id 100
    set group-name "FAZVM64-HA"
    set hb-interface "port1"
    set initial-sync disable
    set unicast enable
    set password xxxxxx
        config peer
            edit 1
                set ip "192.168.1.101"
                set serial-number "FAZ-VMTM-----6"
            next
        end
    set preferred-role primary
    set priority 120
end
```

<!-- page 677 -->
**b.** Configure the second FortiAnalyzer. In the CLI, enter the following commands:

```
config system ha
    set mode a-a
    set group-id 100
    set group-name "FAZVM64-HA"
    set hb-interface "port1"
    set unicast enable
    set password xxxxxx
        config peer
            edit 1
                set ip "192.168.2.102"
                set serial-number "FAZ-VMTM-----7"
            next
        end
end
```

**2.** If the alternate FortiAnalyzer can be configured on FortiGate, `set server` to the HA primary and `set alt-server` to the HA secondary. In the FortiGate CLI, enter:

```
FGT# config log fortianalyzer setting
FGT (setting) # set status enable
set ?
...
*server
                                 The main remote FortiAnalyzer.
alt-server
                                The alternate remote FortiAnalyzer.
...
set server 192.168.2.102
set alt-server 192.168.1.101
...
end
```

The FortiGate CLI also includes a setting for automatic failover to the other active FortiAnalyzer. This setting is enabled by default:

```
config log fortianalyzer setting
    set fallback-to-primary enable
end
```

For more information, see the FortiGate / FortiOS Administration Guide. **3.** If the alternate FortiAnalyzer cannot be configured on FortiGate, `set server` to a HA member which is reachable from the FortiGate or to the VIP address of the FortiAnalyzer HA, if any. In the FortiGate CLI, enter:

```
FGT# config log fortianalyzer setting
FGT (setting) # set status enable
...
set server 192.168.2.102(or 10.2.60.93)
...
end
```

<!-- page 678 -->
