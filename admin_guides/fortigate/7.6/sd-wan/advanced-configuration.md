---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "SD-WAN"
title: "Advanced configuration"
pages: [1442, 1528]
---

# Advanced configuration

<!-- page 1442 -->

The following topics provide instructions on SD-WAN advanced configuration:

- HA on page 1442

- SD-WAN with FGCP HA on page 1442

- Configuring SD-WAN in an HA cluster using virtual VLAN switch on page 1449

- Configuring SD-WAN in an HA cluster using internal hardware switches on page 1453

- SD-WAN configuration portability on page 1456

- SD-WAN segmentation over a single overlay on page 1462

- SD-WAN segmentation over a single overlay using IPv6 on page 1479

- Copying the DSCP value from the session original direction to its reply direction on page 1487

- Matching BGP extended community route targets in route maps on page 1491

- SD-WAN multi-PoP multi-hub large scale design and failover on page 1496

- SD-WAN traffic shaping and QoS on page 1515

See also Packet distribution for aggregate static IPsec tunnels in SD-WAN on page 3041.

## HA

### SD-WAN with FGCP HA

This example shows how to convert a standalone FortiGate SD-WAN solution to a FGCP HA cluster with full-mesh WAN set up. This configuration allows you to load balance your internet traffic between multiple ISP links.

<!-- page 1443 -->

It also provides redundancy for your internet connection if your primary ISP in unavailable, or if one of the FortiGates in the HA cluster fails.

This example assumes that a standalone FortiGate has already been configured for SD-WAN by following the SD-WAN quick start on page 986.

**Standalone FortiGate:**

**FGCP HA cluster:**

The following devices are required to convert the topology to HA:

- A second FortiGate that is the same model running the same firmware version.

- Two switches for connecting each FortiGate's WAN interface to the corresponding ISP modem.

Before you begin:

- Ensure that the licenses and subscriptions on both HA members match.

- Ensure that there are one or more ports reserved for HA heartbeat.

- Ensure you have physical access to both HA members.

Enabling HA and re-cabling the WAN interfaces will cause network interruptions. This procedure should be performed during a maintenance window.

<!-- page 1444 -->

### Configuring the standalone FortiGate for HA

After running the following commands, the FortiGate negotiates to establish an HA cluster. You might temporarily lose connectivity with the FortiGate as FGCP negotiations take place and the MAC addresses of the FortiGate interfaces are changed to HA virtual MAC addresses.

This configurations sets the HA mode to active-passive.

The ha1 and ha2 interfaces are configured as the heartbeat interfaces, with priorities set to 200 and 100 respectively. Setting different priorities for the heartbeat interfaces is a best practice, but is not required.

If you have more than one cluster on the same network, each cluster should have a different group ID. Changing the group ID changes the cluster interface's virtual MAC addresses. If the group IP causes a MAC address conflict on your network, select a different group ID.

Enabling override and increasing the device priority means that this FortiGate always becomes the primary unit.

**To configure the standalone FortiGate for HA in the GUI:**

**1.** Go to *System > Settings* and change the *Host name* so that the FortiGate can be easily identified as the primary unit. **2.** Go to *System > HA* and configure the following options:

| **Mode** | Active-Passive |
|---|---|
| **Device priority** | 250 |
| **Group name** | My-cluster |
| **Password** | <password> |
| **Heartbeat interfaces** | ha1 and ha2 |
| **Heartbeat Interface Priority** | **port2** (ha1): 200 **port3** (ha2): 100 |

Override and the group ID can only be configured from the CLI.

<!-- page 1445 -->

**3.** Click *OK*. Connectivity with the FortiGate will temporarily be lost.

**To configure the standalone FortiGate for HA in the CLI:**

**1.** Change the host name so that the FortiGate can be easily identified:

```
config system global
    set hostname primary_FG
end
```

**2.** Configure HA:

```
config system ha
    set mode a-p
    set group-id 100
    set group-name My-cluster
    set password <password>
    set priority 250
    set override enable
    set hbdev ha1 200 ha2 100
end
```

If HA mode does not start after running the above steps, ensure that none of the FortiGate's interfaces use DHCP or PPPoE addressing.

### Configuring the secondary FortiGate for HA

The secondary FortiGate must be the same model and running the same firmware version as the primary FortiGate. The HA settings are the same as the for the primary unit, except the secondary device has a lower priority and override is not enabled.

<!-- page 1446 -->

It is best practice to reset the FortiGate to factory default settings prior to configuring HA. This reduces the chance of synchronization problems.

```
# execute factoryreset
This operation will reset the system to factory default!
Do you want to continue? (y/n) y
```

This is unnecessary if the device is new from the factory.

**To configure the secondary FortiGate for HA in the GUI:**

**1.** Go to *System > Settings* and change the *Host name* so that the FortiGate can be easily identified as the backup unit. **2.** Go to *System > HA* and configure the options the same as for the primary FortiGate, except with a lower priority:

| **Mode** | Active-Passive |
|---|---|
| **Device priority** | 128 |
| **Group name** | My-cluster |
| **Password** | <password> |
| **Heartbeat interfaces** | ha1 and ha2 |
| **Heartbeat Interface Priority** | **port2** (ha1): 200 **port3** (ha2): 100 |

**3.** Click *OK*.

**To configure the secondary FortiGate for HA in the CLI:**

**1.** Change the host name so that the secondary FortiGate can be easily identified:

```
config system global
    set hostname secondary_FG
end
```

**2.** Configure HA:

```
config system ha
    set mode a-p
    set group-id 100
    set group-name My-cluster
    set password <password>
    set priority 128
    set hbdev ha1 200 ha2 100
end
```

<!-- page 1447 -->
### Connecting the heartbeat interfaces between the FortiGates

**To connect and check the heartbeat interfaces:**

**1.** Connect the heartbeat interfaces ha1 and ha2 between the primary and secondary FortiGate. **a.** An HA primary device is selected. Because the primary FortiGate has a higher priority and override enabled, it assumes the role of HA primary. **b.** The secondary FortiGate synchronizes its configuration from the primary device. **2.** Verify that the checksums match between the primary and secondary FortiGates:

```
# diagnose sys ha checksum cluster
================== FG5H0XXXXXXXXXX0 ==================
is_manage_primary()=1, is_root_primary()=1
debugzone
global: 2b e9 81 38 c2 9d 4f db b7 0e 1f 49 42 c6 1e fb
root: af a6 48 c5 c2 9a 8b 81 a5 53 fb 27 e9 ae 01 6a
all: 89 1f 63 77 48 8a 30 ee 57 06 ca eb 71 e6 8e ad
checksum
global: 2b e9 81 38 c2 9d 4f db b7 0e 1f 49 42 c6 1e fb
root: af a6 48 c5 c2 9a 8b 81 a5 53 fb 27 e9 ae 01 6a
all: 89 1f 63 77 48 8a 30 ee 57 06 ca eb 71 e6 8e ad
================== FG5H0XXXXXXXXXX1 ==================
is_manage_primary()=0, is_root_primary()=0
debugzone
global: 2b e9 81 38 c2 9d 4f db b7 0e 1f 49 42 c6 1e fb
root: af a6 48 c5 c2 9a 8b 81 a5 53 fb 27 e9 ae 01 6a
all: 89 1f 63 77 48 8a 30 ee 57 06 ca eb 71 e6 8e ad
checksum
global: 2b e9 81 38 c2 9d 4f db b7 0e 1f 49 42 c6 1e fb
root: af a6 48 c5 c2 9a 8b 81 a5 53 fb 27 e9 ae 01 6a
all: 89 1f 63 77 48 8a 30 ee 57 06 ca eb 71 e6 8e ad
```

If all of the cluster members have identical checksums, then their configurations are synchronized. If the checksums are not the same, wait for a few minutes, then repeat the command. Some parts of the configuration might take a significant amount of time to synchronize (tens of minutes).

### Connecting other traffic interfaces

After the device configurations are synchronized, you can connect the rest of the traffic interfaces. Making these connections will disrupt traffic as cables are disconnected and reconnected.

Switches must be used between the cluster and the ISPs, and between the cluster and the internal network, as shown in the topology diagram.

<!-- page 1448 -->

### Checking cluster operations

The *HA Status* dashboard widget shows the synchronization status. Hover over the host names of each FortiGate in the widget to verify that they are synchronized and have the same checksum.

To view more information about the cluster status, including the number of sessions passing through the cluster members, go to *System > HA*.

See Check HA synchronization status on page 3780 for more information.

### Results

**1.** Browse the internet on a computer in the internal network. **2.** Go to *Network > SD-WAN* and select the *SD-WAN Zones* tab to see the bandwidth, volume, and sessions for traffic on the SD-WAN interfaces. See Results on page 992 for details. **3.** Go to *Dashboard > Network*, and expand the *SD-WAN* widget to see information about each interface, such as the number of sessions and the bit rate.

### Testing HA failover

All traffic should currently be flowing through the primary FortiGate. If it becomes unavailable, traffic fails over to the secondary FortiGate. When the primary FortiGate rejoins the cluster, the secondary FortiGate continues to operate as the primary FortiGate.

To test this, ping a reliable IP address from a computer in the internal network, and then power off the primary FortiGate.

There will be a momentary pause in the ping results until traffic diverts to the backup FortiGate, allowing the ping traffic to continue:

```
64 bytes from 184.25.76.114: icmp_seq=69 ttl=52 time=8.719 ms\
64 bytes from 184.25.76.114: icmp_seq=70 ttl=52 time=8.822 ms\
64 bytes from 184.25.76.114: icmp_seq=74 ttl=52 time=8.901 ms\
Request timeout for icmp_seq 75\
64 bytes from 184.25.76.114: icmp_seq=76 ttl=52 time=8.860 ms\
64 bytes from 184.25.76.114: icmp_seq=77 ttl=52 time=9.174 ms\
64 bytes from 184.25.76.114: icmp_seq=83 ttl=52 time=8.639 ms}
```

If you are using port monitoring, you can also unplug the primary FortiGate's internet facing interface to test failover.

After the secondary FortiGate becomes the primary, you can log into the cluster using the same IP address as before the fail over. If the primary FortiGate is powered off, you will be logged into the backup FortiGate. Check the host name to verify what device you have logged into. The FortiGate continues to operate in HA mode, and if

<!-- page 1449 -->

you restart the primary FortiGate, it will rejoin the cluster and act as the backup FortiGate. Traffic is not disrupted when the restarted FortiGate rejoins the cluster.

You can also use the CLI to force an HA failover. See Force HA failover for testing and demonstrations on page 3811 for information.

### Testing ISP failover

To test a failover of the redundant internet configuration, you need to simulate a failed internet connection to one of the ports. You can do this by disconnecting power from the wan1 switch, or by disconnecting the wan1 interfaces of both FortiGates from ISP1.

After disconnecting, verify that users still have internet access

- Go to *Dashboard > Network*, and expand the *SD-WAN* widget. The *Upload* and *Download* columns for wan1 show that traffic is not going through that interface.

- Go to *Network > SD-WAN* and select the *SD-WAN Zones* tab. The *Bandwidth*, *Volume*, and *Sessions* tabs show that traffic is entirely diverted to wan2.

Users on the network should not notice the wan1 failure. If you are using the wan1 gateway IP address to connect to the administrator dashboard, it will appear as though you are still connecting through wan1.

After verifying a successful failover, reestablish the connection to ISP1.

### Configuring SD-WAN in an HA cluster using virtual VLAN switch

In this SD-WAN configuration, two FortiGates in an active-passive (A-P) HA pair are used to provide hardware redundancy. Instead of using external switches to provide a mesh network connection to the ISP routers, each FortiGate connects to an ISP and uses a virtual VLAN switch to connect to each other. Virtual VLAN switch mode allows 802.1Q VLANs to be assigned to it, and the configuration of one interface as a trunk port.

Only FortiGate models that support the virtual VLAN switch feature can be used for this solution. See Virtual VLAN switch on page 236 for details.

<!-- page 1450 -->

In this topology:

- An HA cluster of two FortiGate 40Fs is used as an example

- The lan interface is broken up into lan1, lan2 and lan3

- lan1 is connected between FGT_A and FGT_B and designated as a virtual VLAN switch trunk port

- lan2 is used for HA heartbeat, connecting the two FortiGates in HA

- lan3 is connected to the internal network

- wan is connected to ISP1 on FGT_A

- port A is connected to ISP on FGT_B

Two VLANs are created (VLAN 10 and VLAN 20), and assigned to two VLAN switches. Each VLAN switch has the WAN interfaces (wan and port A) as its member.

When FGT_A is the primary device, it reaches ISP1 directly via the local wan interface and reaches ISP2 via the trunk port towards FGT_B. Packets are tagged/untagged as VLAN 10 as it passes through the trunk before egressing on port A on FGT_B.

When FGT_B is the primary device, it reaches ISP2 directly via the local port A interface and reaches ISP1 via the trunk port towards FGT_A. Packets are tagged/untagged as VLAN 20 as it passes through the trunk before egressing on the wan interface on FGT_A.

Using virtual VLAN switches for an SD-WAN HA configuration, as described in this example, requires fewer interfaces than the hardware switch configuration described in Configuring SD-WAN in an HA cluster using internal hardware switches on page 1453 A virtual VLAN switch configuration with 2 WAN connections requires 5 interfaces. With 3 WAN connections, a total of 6 interfaces are required. For the internal hardware switch solution, each WAN connection requires a corresponding hardware switch interface. With 2 WAN connections, a total of 6 interfaces are needed. With 3 WAN connections, a total of 8 interfaces are needed.

### HA failover

This is not a standard HA configuration with external switches. In the case of a device failure, one of the ISPs will no longer be available because the switch that is connected to it will be down.

<!-- page 1451 -->

For example, if FGT_A loses power, HA failover will occur and FGT_B will become the primary unit. Its connection to VLAN 10 over the trunk port will be down, so it will be unable to connect to ISP 1. Its SD-WAN SLAs will be broken, and traffic will only be routed through ISP 2.

SD-WAN SLA health checks should be used to monitor the health of each ISP. HA link monitoring will not be possible, since at least one of the WAN interfaces will be down on each FortiGate at all times.

### Configuration

In the configuration example, it is assumed HA A-P mode is already configured and FGT_A and FGT_B are in sync.

**To configure the virtual VLAN switch, VLANs and interface settings in the GUI:**

**1.** Enable Virtual VLAN switch from the GUI under the *System > Settings* page. In the View Settings section, enable VLAN switch mode. Click *Apply*. **2.** Create a new VLAN switch and assign the wan interface in the GUI. **a.** Go to *Network > Interfaces* and click *Create New > Interface*. **b.** Enter the name *ISP1* **c.** Set the *Type* to *VLAN Switch*. **d.** Enter the *VLAN ID 10*. **e.** Click the + and add the Interface Members. Select the interface *wan*. **f.** Configure the *Address* (192.168.10.99/24) and *Administrative Access* settings as needed. **g.** Click *OK*. **3.** Repeat the same steps for a new VLAN switch and assign the port A interface in the GUI. **a.** Go to *Network > Interfaces* and click *Create New > Interface*. **b.** Enter the name ISP2 **c.** Set the Type to VLAN Switch. **d.** Enter the VLAN ID 20. **e.** Click the + and add the Interface Members. Select the interface ‘a’. **f.** Configure the Address (192.168.20.99/24) and Administrative Access settings as needed. **g.** Click OK **4.** Designate an interface as the trunk port from the CLI:

```
config system interface
    edit lan1
        set trunk enable
    next
end
```

**To configure the virtual VLAN switch, VLANs and interface settings in the CLI:**

```
config system global
    set virtual-switch-vlan enable
end
config system virtual-switch
    edit "ISP1"
        set physical-switch "sw0"
        set vlan 10
        config port
            edit "wan"
            next
        end
    next
    edit "ISP2"
        set physical-switch "sw0"
        set vlan 20
        config port
            edit "a"
            next
        end
    next
end
config system interface
    edit "ISP1"
        set vdom "root"
        set ip 192.168.10.99 255.255.255.0
        set allowaccess ping
        set type hard-switch
    next
    edit "ISP2"
        set vdom "root"
        set ip 192.168.20.99 255.255.255.0
        set allowaccess ping
        set type hard-switch
    next
end
config system interface
    edit lan1
        set trunk enable
    next
end
```

<!-- page 1452 -->
**To configure SD-WAN in the GUI:**

**1.** On the FortiGate, go to *Network > SD-WAN*, select the *SD-WAN Zones* tab, and click *Create New > SD-* *WAN Member*. **2.** In the *Interface* dropdown, select *ISP1*. **3.** Leave *SD-WAN Zone* set to *virtual-wan-link*. **4.** Enter the *Gateway* address *192.168.10.1*. **5.** Click *OK*. **6.** Repeat these steps to add the second interface (*ISP2*) with the gateway *192.168.20.1*. **7.** Click *Apply*. **8.** Create a health check:

<!-- page 1453 -->

**a.** Go to *Network > SD-WAN*, select the *Performance SLA* tab, and click *Create New*. **b.** Set *Name* to *GW_HC*. **c.** Set *Protocol* to *Ping* and *Servers* to *8.8.8.8*. **d.** Set *Participants* to *All SD-WAN Members*. **e.** Enable *SLA Target* and leave the default values. **f.** Click *OK*. **9.** Create SD-WAN rules as needed. The SLA health check can be used to determine when the ISP connections are in or out of SLA, and to failover accordingly. **10.** Configure your firewall policy as needed for the virtual-wan-link SD-WAN zone.

### Configuring SD-WAN in an HA cluster using internal hardware switches

In this SD-WAN configuration, two FortiGates in an active-passive (A-P) HA pair are used to provide hardware redundancy. Instead of using external switches to provide a mesh network connection to the ISP routers, the FortiGates use their built-in hardware switches to connect to the ISP routers.

Only FortiGate models that have hardware switches can be used for this solution. Ports in a software switch are not in a forwarding state when a FortiGate is acting as a secondary device in a A-P cluster.

In this topology:

- Two hardware switches are created, HD_SW1 and HD_SW2.

- HD_SW1 is used to connect to ISP 1 Router and includes the internal1 and internal2 ports.

- HD_SW2 is used to connect to ISP 2 Router and includes the internal3 and internal4 ports.

- Another interface on each device is used as the HA heartbeat interface, connecting the two FortiGates in HA.

The FortiGates create two hardware switches to connect to ISP 1 and ISP2. When FGT_A is the primary device, it reaches ISP 1 on internal1 in HD_SW1 and ISP 2 on internal4 in HD_SW2. When FGT_B is the primary device, it reaches ISP 1 on internal2 in HD_SW1 and ISP 2 on internal3 on HD_SW2.

<!-- page 1454 -->

### HA failover

This is not a standard HA configuration with external switches. In the case of a device failure, one of the ISPs will no longer be available because the switch that is connected to it will be down.

For example, If FGT_A loses power, HA failover will occur and FGT_B will become the primary unit. Its connection to internal2 on HD_SW1 will also be down, so it will be unable to connect to ISP 1. Its SD-WAN SLAs will be broken, and traffic will only be routed through ISP 2.

A link on a hardware switch cannot be monitored in HA monitor, so it is impossible to perform link failure when a port in either of the hardware switches fails. Performing a link failure is unnecessary in this configuration though, because any link failure on the hardware switch will be experienced by both cluster members. SD-WAN SLA health checks should be used to monitor the health of each ISP.

### Failure on a hardware switch or ISP router

If a hardware switch or switch interface is down, or the ISP router is down, the SD-WAN can detect the broken SLA and continue routing to the other ISP.

For example, if FGT_A is the primary unit, and ISP 2 Router becomes unreachable, the SLA health checks on SD-WAN will detect the broken SLA and cause traffic to stop routing to ISP 2.

### Configuration

**To configure the HA A-P cluster with internal hardware switches:**

**1.** Configure two FortiGates with internal switches in an A-P HA cluster (follow the steps in HA active-passive cluster setup on page 3755), starting by connecting the heartbeat interface. **2.** When the HA cluster is up, connect to the primary FortiGate's GUI. **3.** Remove the existing interface members from the default hardware switch: **a.** Go to *Network > Interfaces*. **b.** In the *LAN* section, double-click the *internal* interface to edit it. **c.** In *Interface Members*, remove all of the interfaces

<!-- page 1455 -->

**d.** Click *OK*. **4.** Configure the hardware switch interfaces for the two ISPs: **a.** Go to *Network > Interfaces* and click *Create New > Interface*. **b.** Enter a name (*HD_SW1*). **c.** Set *Type* to *Hardware Switch*. **d.** In *Interface Members*, add two interfaces (*internal1* and *internal2*). **e.** Set *IP/Netmask* to 192.168.1.2/24. **f.** Configure the remaining settings as needed.

**g.** Click *OK*. **h.** Repeat these steps to create a second hardware switch interface (*HD_SW2*) with two interface members (*internal3* and *internal4*) and *IP/Netmask* set to *192.168.3.2/24*.

**To connect the devices as shown in the topology:**

**1.** Connect the incoming interface to the internal switch on both FortiGates. **2.** On FGT_A, connect internal1 of HD_SW1 to ISP 1 Router. **3.** On FGT_B, connect internal3 of HD_SW2 to ISP 2 Router.

<!-- page 1456 -->

**4.** For HD_SW1, connect FGT_A internal2 directly to FGT_B internal2. **5.** For HD_SW2, connect FGT_A internal4 directly to FGT_B internal4.

**To configure SD-WAN:**

The primary FortiGate makes all the SD-WAN decisions.

**1.** On the primary FortiGate, go to *Network > SD-WAN*, select the *SD-WAN Zones* tab, and click *Create New >* *SD-WAN Member*. **2.** In the *Interface* dropdown, select *HD_SW1*. **3.** Leave *SD-WAN Zone* set to *virtual-wan-link*. **4.** Enter the *Gateway* address *192.168.1.1*. **5.** Click *OK*. **6.** Repeat these steps to add the second interface (*HD_SW2*) with the gateway *192.168.3.1*. **7.** Click *Apply*.

**8.** Create a health check: **a.** Go to *Network > SD-WAN*, select the *Performance SLA* tab, and click *Create New*. **b.** Set *Name* to *GW_HC*. **c.** Set *Protocol* to *Ping* and *Servers* to *8.8.8.8*. **d.** Set *Participants* to *All SD-WAN Members*. **e.** Enable *SLA Target* and leave the default values. **f.** Click *OK*. **9.** Create SD-WAN rules as needed. The SLA health check can be used to determine when the ISP connections are in or out of SLA, and to failover accordingly.

## SD-WAN configuration portability

When configuring SD-WAN, adding interfaces to members is optional.

This allows the SD-WAN to be configured without associating any interfaces to SD-WAN members. It also allows a configuration to be copied directly from one device to another, without requiring the devices to have interfaces with the same names.

After the configuration is created, add interfaces to the members make it functional.

<!-- page 1457 -->

### Example 1

In this example, we create a template with two SD-WAN members configured without assigned interfaces that are used in a performance SLA and SD-WAN rule. The template can be used to configure new devices, as in Example 2 on page 1460. Interfaces are then assigned to the members, and the configuration becomes active.

**To create the SD-WAN members in the GUI:**

**1.** Go to *Network > SD-WAN*, select the *SD-WAN Zones* tab, and click *Create New > SD-WAN Member*. **2.** Leave all the settings set to their default values and click *OK*.

**3.** Repeat the above steps to create a second member. The empty members are listed on the *SD-WAN Zones* tab.

The members are disabled until interfaces are configured, but can still be used in performance SLAs and SD-WAN rules.

<!-- page 1458 -->

**To create a performance SLA in the GUI:**

**1.** Go to *Network > SD-WAN* and select the *Performance SLAs* tab. **2.** Click *Create New*. **3.** Configure the performance SLA, specifying the empty members as participants.

**4.** Click *OK*.

**To create an SD-WAN rule in the GUI:**

**1.** Go to *Network > SD-WAN*, select the *SD-WAN Rules* tab, and click *Create New*. **2.** Configure the rule, adding both members to the *Interface preference* field:

**3.** Click *OK*.

<!-- page 1459 -->

**To assign interfaces to the SD-WAN members in the GUI:**

**1.** Go to *Network > SD-WAN* and select the *SD-WAN Zones* tab. **2.** Edit the first member **3.** Set *Interface* to an actual interface.

**4.** Click *OK*. **5.** Repeat the above steps to assign an interface to the second member.

**To configure the SD-WAN in the CLI:**

**1.** Create SD-WAN members:

```
config system sdwan
    set status enable
    config members
        edit 1
        next
        edit 2
        next
    end
end
```

**2.** Create a health check (performance SLA):

```
config system sdwan
    config health-check
        edit "office"
            set server "office365.com"
            set protocol http
            set sla-fail-log-period 300
            set sla-pass-log-period 300
            set members 2 1
            config sla
                edit 1
                    set latency-threshold 300
                    set jitter-threshold 200
                next
                edit 2
                    set link-cost-factor latency
                    set latency-threshold 20
                next
            end
        next
    end
end
```

<!-- page 1460 -->
**3.** Create a service (rule):

```
config system sdwan
    config service
        edit 3
            set name "Office365"
            set mode sla
            set internet-service enable
            set internet-service-app-ctrl 33182
            config sla
                edit "office"
                    set id 2
                next
            end
            set priority-members 1 2
        next
    end
end
```

The SD-WAN configuration can now be used in as a template for new spokes, as in Example 2 on page 1460.

### Example 2

In this example, the configuration from Example 1 is copied onto a new FortiGate.

### Using the CLI console and the GUI

**To copy the SD-WAN configuration from the original FortiGate:**

**1.** Optionally, change the console screen paging setting. See Screen paging on page 82 for details. **2.** Open the CLI console. **3.** If necessary, click *Clear console* to empty the console. **4.** Enter the following command:

```
show system sdwan
```

**5.** Either click *Download* and open the file in a text editor, or click *Copy to clipboard* and paste the content into a text editor.

<!-- page 1461 -->

**6.** Edit the CLI configuration as necessary. For example, the first line that shows the `show` command should be deleted, and the default health checks can be removed. **7.** If required, save the CLI configuration as a text file.

**To paste the SD-WAN configuration onto a new FortiGate:**

**1.** Copy the SD-WAN configuration from the text editor. **2.** On the new FortiGate, open the CLI console. **3.** Press *Ctrl + v* to paste the CLI commands. **4.** In necessary, press *Enter* to apply the last `end` command. The SD-WAN configuration is copied to the new FortiGate. If the interfaces do not exist, the SD-WAN members are created without interfaces, and are disabled until interfaces are configured.

**To assign interfaces to the SD-WAN members:**

**1.** Go to *Network > SD-WAN* and select the *SD-WAN Zones* tab. **2.** Edit the first member **3.** Set *Interface* to an actual interface. **4.** Click *OK*. **5.** Repeat the above steps to assign an interface to the second member.

### Using a terminal emulator

The following instructions use PuTTy. The steps may vary in other terminal emulators.

**To copy the SD-WAN configuration from the original FortiGate:**

**1.** Connect to the FortiGate. See Connecting to the CLI on page 74 for details. **2.** Enter the following command:

```
show system sdwan
```

**3.** Select the output, press *Ctrl + c* to copy it, and then paste it into a text editor.

<!-- page 1462 -->

**4.** Edit the CLI configuration as necessary. For example, the default health checks can be removed. **5.** If required, save the CLI configuration as a text file.

**To paste the SD-WAN configuration onto a new FortiGate:**

**1.** Connect to the new FortiGate. See Connecting to the CLI on page 74 for details. **2.** Copy the SD-WAN configuration from the text editor. **3.** Right-click to paste the SD-WAN configuration. **4.** In necessary, press *Enter* to apply the last `end` command. The SD-WAN configuration is copied to the new FortiGate. If the interfaces do not exist, the SD-WAN members are created without interfaces, and are disabled until interfaces are configured.

## SD-WAN segmentation over a single overlay

SD-WAN, VPN, and BGP configurations support L3 VPN segmentation over a single overlay. In these configurations, a hub and spoke SD-WAN deployment requires that branch sites, or spokes, are able to accommodate multiple companies or departments, and each company's subnet is separated by a different VRF. A subnet on one VRF cannot communicate with a subnet on another VRF between different branches, but can communicate with the same VRF.

### SD-WAN options

### VRF-aware SD-WAN health checks

SD-WAN on the originating spoke can tag the health check probes with the correct VRF when transmitting to a multi-VRF tunnel. The hub can then forward the probes to the correct health check server in the same VRF as the hub. The IP version (`addr-mode`) can be either IPv4 or IPv6.

```
config system sdwan
   config health-check
       edit <name>
           set vrf <vrf id>
           set source <address>
       next
   end
end
```

| **Command** | **Description** |
|---|---|
| `vrf <vrf id>` | Virtual Routing Forwarding ID. |
| `source <address>` | Source IP address used in the health-check packet to the server. |

<!-- page 1463 -->

### Overlay stickiness

When a hub has multiple overlays, traffic received on one overlay should egress on the same overlay when possible. The `service-sla-tie-break` option ensures overlay stickiness. In SD-WAN service rules, options are available to ensure that traffic received in a zone stays in that zone.

```
config system sdwan
    config zone
        edit <name>
            set service-sla-tie-break input-device
        next
    end
    config service
        edit <id>
            set input-zone <zone>
            set tie-break input-device
        next
    end
end
```

| **Command** | **Description** |
|---|---|
| `service-sla-tie-break input-` `device` | Members that meet the SLA are selected by matching the input device. |
| `input-zone <zone>` | Source input-zone name. |
| `tie-break input-device` | Members that meet the SLA are selected by matching the input device. |

### IPsec options

### Configurable rate limit for shortcut offers sent by the hub

By default, the hub sends a shortcut offer to a spoke every five seconds. If the hub continues to send offers that keep failing, and there are a large number of spokes, this can cause a high load on the hub. This setting makes the interval between shortcut offers configurable.

```
config vpn ipsec phase1-interface
    edit <name>
        set auto-discovery-offer-interval <interval>
    next
end
```

| **Command** | **Description** |
|---|---|
| `auto-discovery-offer-` `interval <interval>` | Interval between shortcut offer messages, in seconds (1 - 300, default = 5). |

<!-- page 1464 -->

### Segmentation over a single overlay

Segmentation requires that VRF info is encapsulated within the IPsec VPN tunnel. This setting enables multi-VRF IPSEC tunnels. It is only applicable for forwarding traffic, and cannot be used for local-out traffic.

```
config vpn ipsec phase1-interface
    edit <name>
        set encapsulation vpn-id-ipip
    next
end
```

| **Command** | **Description** |
|---|---|
| `encapsulation vpn-id-ipip` | VPN ID with IPIP encapsulation. |

### VPN configuration for BGP

The role of a VRF can be specified, along with other VRF details. Up to 252 VRFs can be configured per VDOM for any device.

```
config router bgp
    config vrf
        edit <vrf>
            set role {standalone | ce | pe}
            set rd <string>
            set export-rt <route_target>
            set import-rt <route_target>
            set import-route-map <route_map>
            config leak-target
                edit <vrf>
                    set route-map <route-map>
                    set interface <interface>
                next
            end
        next
    end
end
```

| **Command** | **Description** |
|---|---|
| `role {standalone \| ce \| pe}` | VRF role: standalone, customer edge (CE), or provider edge (PE). |
| `rd <string>` | Route Distinguisher: AA\|AA:NN. This option is only available when the role is CE. |
| `export-rt <route_target>` | List of export route target. This option is only available when the role is CE. |
| `import-rt <route_target>` | List of import route target. This option is only available when the role is CE. |
| `import-route-map <route_map>` | Import route map. This option is only available when the role is CE. |
| `route-map <route-map>` | Route map of VRF leaking. |
| **Command** | **Description** |
| `interface <interface>` | Interface that is used to leak routes to the target VRF. |

<!-- page 1465 -->

In FortiOS 7.0, `config vrf` was `config vrf-leak`, and `config leak-target` was `config` `target`.

### Display BGP routes by VRF and neighbor

```
# diagnose ip router bgp set-filter vrf <vrf>
# diagnose ip router bgp set-filter neighbor <neighbor address>
# diagnose ip router bgp set-filter reset
# execute router clear bgp vpnv4 unicast soft {in | out}
# get router info filter show
# get router info filter vrf {vrf | all}
```

### Examples

In example 1, multiple companies (or departments of a company) share the ADVPN. Company A and company B each have two branches in two different locations. Company A's branches (A-1 and A-2) can talk to each other using the VPN shortcut, but not to company B's branches (B-1 and B-2). Likewise, company B's branches can talk to each other using the VPN shortcut, but not to company A's branches. Traffic can share the tunnels and shortcuts, but cannot be mixed up.

Example 2 shows that performance SLA health checks can be sent from a spoke's VRF to the loopback on the hub that is in the same VRF.

Example 3 shows that when traffic is ingress on the hub on one overlay, it will preferably egress on the same overlay.

<!-- page 1466 -->

| **Device** | **Interface** | **IP Address** |
|---|---|---|
| Hub | vd11-1011 | 11.11.11.11 |

| vd11-1022 | 11.11.22.11 |
|---|---|
| vd11-vlan1 tunnel p1 | 11.1.1.1.11/24 10.10.100.254 |
| vd11-vlan2 tunnel p2 | 11.1.2.1.11/24 10.10.200.254 |
| vd11-vlan10 | 100.1.1.1/24 |

| Spoke 1 | vd2-vlan12 tunnel vd2-1 | 12.1.1.2 10.10.100.2 |
|---|---|---|

| vd2-vlan112 tunnel vd2-2 | 112.1.1.2 10.10.200.2 |
|---|---|
| vd2-vlan22 | 22.1.1.2/24 |
| vd2-vlan221 | 22.1.1.2/24 |

| Spoke 2 | vd3-vlan13 tunnel vd3-1 | 13.1.1.3 10.10.100.3 |
|---|---|---|

| vd2-vlan113 tunnel vd3-2 | 113.1.1.3 10.10.200.3 |
|---|---|
| vd3-vlan33 | 33.1.1.3/24 |
| vd3-vlan331 | 33.1.1.3/24 |

### Example 1

In this example, two spokes each have two tunnels to the hub.

- Each spoke has two VRFs behind it that can use the same IP address or subnets.

- The computers in VRF1 behind spoke 1 can talk to the computers in VRF1 behind spoke 2, but not to any of the computers in the VRF2s behind either spoke.

- The computers in VRF2 behind spoke 1 can talk to the computers in VRF2 behind spoke 2, but not to any of the computers in the VRF1s behind either spoke.

**To configure the hub:**

```
config router bgp
    set as 65505
    set router-id 11.11.11.11
    set ibgp-multipath enable
    set additional-path enable
    set additional-path-vpnv4 enable
    set cluster-id 11.12.13.14
    set additional-path-select 3
    config neighbor-group
        edit "gr1"
            set capability-graceful-restart enable
            set capability-default-originate enable
            set next-hop-self-rr enable
            set soft-reconfiguration-vpnv4 enable
            set remote-as 65505
            set additional-path both
            set additional-path-vpnv4 both
            set adv-additional-path 3
            set route-reflector-client enable
            set route-reflector-client-vpnv4 enable
        next
        edit "gr2"
            set capability-graceful-restart enable
            set capability-default-originate enable
            set next-hop-self-rr enable
            set soft-reconfiguration-vpnv4 enable
            set remote-as 65505
            set additional-path both
            set additional-path-vpnv4 both
            set adv-additional-path 3
            set route-reflector-client enable
            set route-reflector-client-vpnv4 enable
        next
    end
    config neighbor-range
        edit 1
            set prefix 10.10.100.0 255.255.255.0
            set neighbor-group "gr1"
        next
        edit 2
            set prefix 10.10.200.0 255.255.255.0
            set neighbor-group "gr2"
        next
    end
    config network
        edit 12
            set prefix 11.11.11.11 255.255.255.255
        next
        edit 22
            set prefix 11.11.22.11 255.255.255.255
        next
        edit 10
            set prefix 100.1.1.0 255.255.255.0
        next
        edit 33
            set prefix 11.1.1.0 255.255.255.0
        next
    end
    config vrf
        edit "0"
            set role pe
        next
        edit "1"
            set role ce
            set rd "1:1"
            set export-rt "1:1"
            set import-rt "1:1"
        next
        edit "2"
            set role ce
            set rd "2:1"
            set export-rt "2:1"
            set import-rt "2:1"
        next
    end
end
config vpn ipsec phase1-interface
    edit "p1"
        set type dynamic
        set interface "vd11-vlan1"
        set peertype any
        set net-device disable
        set proposal aes128-sha1
        set add-route disable
        set dpd on-idle
        set dhgrp 5
        set auto-discovery-sender enable
        set auto-discovery-offer-interval 10
        set encapsulation vpn-id-ipip
        set psksecret **********
        set dpd-retryinterval 60
    next
    edit "p2"
        set type dynamic
        set interface "vd11-vlan2"
        set peertype any
        set net-device disable
        set proposal aes128-sha1
        set add-route disable
        set dpd on-idle
        set dhgrp 5
        set auto-discovery-sender enable
        set auto-discovery-offer-interval 10
        set encapsulation vpn-id-ipip
        set psksecret **********
        set dpd-retryinterval 60
    next
end
config vpn ipsec phase2-interface
    edit "p1"
        set phase1name "p1"
        set proposal aes128-sha1
        set dhgrp 5
    next
    edit "p2"
        set phase1name "p2"
        set proposal aes128-sha1
        set dhgrp 5
    next
end
```

<!-- page 1469 -->
**To configure a spoke:**

```
config router bgp
    set as 65505
    set router-id 2.2.2.2
    set ebgp-multipath enable
    set ibgp-multipath enable
    set network-import-check disable
    set additional-path enable
    set additional-path6 enable
    set additional-path-vpnv4 enable
    set recursive-next-hop enable
    set graceful-restart enable
    set additional-path-select 4
    config neighbor
        edit "10.10.100.254"
            set capability-dynamic enable
            set capability-graceful-restart-vpnv4 enable
            set soft-reconfiguration enable
            set soft-reconfiguration-vpnv4 enable
            set remote-as 65505
            set additional-path both
            set additional-path-vpnv4 both
            set adv-additional-path 3
        next
        edit "10.10.200.254"
            set capability-dynamic enable
            set capability-graceful-restart-vpnv4 enable
            set soft-reconfiguration enable
            set soft-reconfiguration-vpnv4 enable
            set remote-as 65505
            set additional-path both
            set additional-path-vpnv4 both
            set adv-additional-path 3
        next
    end
    config network
        edit 3
            set prefix 22.1.1.0 255.255.255.0
        next
        edit 4
            set prefix 12.12.12.0 255.255.255.0
        next
    end
    config vrf
        edit "0"
            set role pe
        next
        edit "1"
            set role ce
            set rd "1:1"
            set export-rt "1:1"
            set import-rt "1:1"
        next
        edit "2"
            set role ce
            set rd "2:1"
            set export-rt "2:1"
            set import-rt "2:1"
        next
    end
end
config vpn ipsec phase1-interface
    edit "vd2-1"
        set interface "vd2-vlan12"
        set peertype any
        set net-device enable
        set proposal aes128-sha1
        set add-route disable
        set dhgrp 5
        set idle-timeout enable
        set idle-timeoutinterval 5
        set auto-discovery-receiver enable
        set encapsulation vpn-id-ipip
        set remote-gw 11.1.1.11
        set psksecret **********
    next
    edit "vd2-2"
        set interface "vd2-vlan112"
        set peertype any
        set net-device enable
        set proposal aes128-sha1
        set add-route disable
        set dhgrp 5
        set auto-discovery-receiver enable
        set encapsulation vpn-id-ipip
        set remote-gw 11.1.2.11
        set psksecret **********
    next
end
config vpn ipsec phase2-interface
    edit "vd2-1"
        set phase1name "vd2-1"
        set proposal aes128-sha1
        set dhgrp 5
        set auto-negotiate enable
    next
    edit "vd2-2"
        set phase1name "vd2-2"
        set proposal aes128-sha1
        set dhgrp 5
        set auto-negotiate enable
    next
end
config system sdwan
    set status enable
    config zone
        edit "virtual-wan-link"
        next
        edit "SASE"
        next
        edit "zon2"
        next
    end
    config members
        edit 1
            set interface "vd2-1"
            set cost 10
        next
        edit 2
            set interface "vd2-2"
            set cost 20
        next
    end
    config health-check
        edit "ping"
            set server "11.11.11.11"
            set members 1 2
            config sla
                edit 1
                    set latency-threshold 200
                    set jitter-threshold 50
                next
            end
        next
        edit "1"
            set server "22.1.1.2"
            set vrf 1
            set members 1 2
        next
    end
    config service
        edit 2
            set mode sla
            set dst "100-200"
            config sla
                edit "ping"
                    set id 1
                next
            end
            set priority-members 2
            set use-shortcut-sla disable
        next
        edit 1
            set name "test-tag"
            set mode sla
            set dst "001-100"
            config sla
                edit "ping"
                    set id 1
                next
            end
            set priority-members 1 2
        next
    end
end
```

<!-- page 1472 -->
**To check the spoke 1 routes:**

```
# get router info routing-table bgp
Routing table for VRF=0
B*
        0.0.0.0/0 [200/0] via 10.10.100.254 (recursive via vd2-1 tunnel 11.1.1.11 vrf 0),
04:42:57, [1/0]
                  [200/0] via 10.10.200.254 (recursive via vd2-2 tunnel 11.1.2.11 vrf 0),
04:42:57, [1/0]
B
        1.1.1.1/32 [200/0] via 11.1.1.1 [2] (recursive via 12.1.1.1, vd2-vlan12), 04:42:57, [1/0]
B
        1.222.222.222/32 [200/0] via 11.1.1.1 [2] (recursive via 12.1.1.1, vd2-vlan12), 04:42:57,
[1/0]
B
        11.11.11.11/32 [200/0] via 10.10.100.254 (recursive via vd2-1 tunnel 11.1.1.11 vrf 0),
04:42:57, [1/0]
                       [200/0] via 10.10.200.254 (recursive via vd2-2 tunnel 11.1.2.11 vrf 0),
04:42:57, [1/0]
B
        33.1.1.0/24 [200/0] via 10.10.100.254 [2] (recursive via vd2-1 tunnel 11.1.1.11 vrf 0),
04:42:57, [1/0]
                    [200/0] via 10.10.200.254 [2] (recursive via vd2-2 tunnel 11.1.2.11 vrf 0),
04:42:57, [1/0]
B
        100.1.1.0/24 [200/0] via 10.10.100.254 (recursive via vd2-1 tunnel 11.1.1.11 vrf 0),
04:42:57, [1/0]
                     [200/0] via 10.10.200.254 (recursive via vd2-2 tunnel 11.1.2.11 vrf 0),
04:42:57, [1/0]
Routing table for VRF=1
B V
        33.1.1.0/24 [200/0] via 10.10.100.3 [2] (recursive via vd2-1 tunnel 11.1.1.11 vrf 0),
04:42:57, [1/0]
                    [200/0] via 10.10.200.3 [2] (recursive is directly connected, vd2-2_0),
04:42:57, [1/0]
Routing table for VRF=2
B V
        33.1.1.0/24 [200/0] via 10.10.100.3 [2] (recursive via vd2-1 tunnel 11.1.1.11 vrf 0),
04:42:56, [1/0]
                    [200/0] via 10.10.200.3 [2] (recursive is directly connected, vd2-2_0),
04:42:56, [1/0]
```

<!-- page 1473 -->
VRF1 routes:

```
# get router info filter vrf 1
# get router info routing-table bgp
Routing table for VRF=1
B V
        33.1.1.0/24 [200/0] via 10.10.100.3 [2] (recursive via vd2-1 tunnel 11.1.1.11 vrf 0),
04:44:11, [1/0]
                    [200/0] via 10.10.200.3 [2] (recursive is directly connected, vd2-2_0),
04:44:11, [1/0]
```

**To test the configuration on shortcut 1:**

**1.** From VRF1 of spoke 1 ping VRF1 of spoke 2 and from VRF2 of spoke 1 ping VRF2 spoke 2. Both VRF1 and VRF2 source and destination IP addresses are the same, so you can see how the traffic is isolated **2.** Check sessions on spoke 1: The output `vd=<vdom ID>:<VRF ID>` indicates that sessions are created in and stay in the corresponding VRFs.

- User at 22.1.1.22 in VRF1 on spoke 1 pings 33.1.1.33 in VRF1 on spoke2.

```
# diagnose sys session list
session info: proto=1 proto_state=00 duration=21 expire=42 timeout=0 flags=00000000
socktype=0 sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255
state=may_dirty
statistic(bytes/packets/allow_err): org=420/5/1 reply=420/5/1 tuples=2
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0
orgin->sink: org pre->post, reply pre->post dev=89->131/131->89 gwy=10.10.200.3/22.1.1.22
hook=pre dir=org act=noop 22.1.1.22:48417->33.1.1.33:8(0.0.0.0:0)
hook=post dir=reply act=noop 33.1.1.33:48417->22.1.1.22:0(0.0.0.0:0)
src_mac=02:4c:a5:fc:6a:7f
misc=0 policy_id=1 pol_uuid_idx=566 auth_info=0 chk_client_info=0 vd=1:1
serial=00092eee tos=ff/ff app_list=0 app=0 url_cat=0
sdwan_mbr_seq=0 sdwan_service_id=1
rpdb_link_id=ff000001 ngfwid=n/a
npu_state=0x5040001 no_offload
no_ofld_reason:
                 disabled-by-policy non-npu-intf
```

- User at 22.1.1.22 in VRF2 on spoke 1 pings 33.1.1.33 in VRF2 on spoke2:

<!-- page 1474 -->

```
# diagnose sys session list
session info: proto=1 proto_state=00 duration=4 expire=56 timeout=0 flags=00000000
socktype=0 sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255
state=may_dirty
statistic(bytes/packets/allow_err): org=168/2/1 reply=168/2/1 tuples=2
tx speed(Bps/kbps): 39/0 rx speed(Bps/kbps): 39/0
orgin->sink: org pre->post, reply pre->post dev=113->131/131->113
gwy=10.10.200.3/22.1.1.22
hook=pre dir=org act=noop 22.1.1.22:55841->33.1.1.33:8(0.0.0.0:0)
hook=post dir=reply act=noop 33.1.1.33:55841->22.1.1.22:0(0.0.0.0:0)
src_mac=02:4c:a5:fc:6a:7f
misc=0 policy_id=1 pol_uuid_idx=566 auth_info=0 chk_client_info=0 vd=1:2
serial=00092f77 tos=ff/ff app_list=0 app=0 url_cat=0
sdwan_mbr_seq=0 sdwan_service_id=1
rpdb_link_id=ff000001 ngfwid=n/a
npu_state=0x5040001 no_offload
no_ofld_reason:
                 disabled-by-policy non-npu-intf
```

**3.** Check sessions on spoke 2: The output `vd=<vdom ID>:<VRF ID>` indicates that sessions are created in and stay in the corresponding VRFs.

- User at 22.1.1.22 in VRF1 on spoke 1 pings 33.1.1.33 in VRF1 on spoke 2:

```
# diagnose sys session list
session info: proto=1 proto_state=00 duration=11 expire=49 timeout=0 flags=00000000
socktype=0 sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255
state=may_dirty npu
statistic(bytes/packets/allow_err): org=168/2/1 reply=168/2/1 tuples=2
tx speed(Bps/kbps): 14/0 rx speed(Bps/kbps): 14/0
orgin->sink: org pre->post, reply pre->post dev=132->92/92->132 gwy=33.1.1.33/10.10.200.2
hook=pre dir=org act=noop 22.1.1.22:27733->33.1.1.33:8(0.0.0.0:0)
hook=post dir=reply act=noop 33.1.1.33:27733->22.1.1.22:0(0.0.0.0:0)
misc=0 policy_id=1 pol_uuid_idx=630 auth_info=0 chk_client_info=0 vd=6:1
serial=000a29fd tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
npu_state=0x4000001 no_offload
npu info: flag=0x00/0x82, offload=0/0, ips_offload=0/0, epid=0/0, ipid=0/0,
vlan=0x0000/0x0000
vlifid=0/0, vtag_in=0x0000/0x0000 in_npu=0/0, out_npu=0/0, fwd_en=0/0, qid=0/0
no_ofld_reason:
                 disabled-by-policy
```

- User at 22.1.1.22 in VRF2 on spoke 1 pings 33.1.1.33 in VRF2 on spoke 2:

<!-- page 1475 -->

```
# diagnose sys session list
session info: proto=1 proto_state=00 duration=17 expire=43 timeout=0 flags=00000000
socktype=0 sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255
state=may_dirty npu
statistic(bytes/packets/allow_err): org=168/2/1 reply=168/2/1 tuples=2
tx speed(Bps/kbps): 9/0 rx speed(Bps/kbps): 9/0
orgin->sink: org pre->post, reply pre->post dev=132->115/115->132
gwy=33.1.1.33/10.10.200.2
hook=pre dir=org act=noop 22.1.1.22:24917->33.1.1.33:8(0.0.0.0:0)
hook=post dir=reply act=noop 33.1.1.33:24917->22.1.1.22:0(0.0.0.0:0)
dst_mac=02:4c:a5:fc:6a:7f
misc=0 policy_id=1 pol_uuid_idx=630 auth_info=0 chk_client_info=0 vd=6:2
serial=000a29ca tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
npu_state=0x4000001 no_offload
npu info: flag=0x00/0x82, offload=0/0, ips_offload=0/0, epid=0/0, ipid=0/0,
vlan=0x0000/0x0000
vlifid=0/0, vtag_in=0x0000/0x0000 in_npu=0/0, out_npu=0/0, fwd_en=0/0, qid=0/0
no_ofld_reason:
                 disabled-by-policy
```

**To test the configuration on shortcut 2:**

**1.** From VRF1 of spoke 1 ping VRF1 of spoke 2 and from VRF2 of spoke 1 ping VRF2 spoke 2. Both VRF1 and VRF2 source and destination IP addresses are the same, so you can see how the traffic is isolated **2.** Check sessions on spoke 1: The output `vd=<vdom ID>:<VRF ID>` indicates that sessions are created in and stay in the corresponding VRFs.

- User at 22.1.1.22 in VRF1 on spoke 1 pings 33.1.1.133 in VRF1 on spoke 2:

```
  # diagnose sys session listsession info: proto=1 proto_state=00 duration=17 expire=45
  timeout=0 flags=00000000 socktype=0 sockport=0 av_idx=0 use=3
  origin-shaper=
  reply-shaper=
  per_ip_shaper=
  class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255
  state=may_dirty
  statistic(bytes/packets/allow_err): org=336/4/1 reply=336/4/1 tuples=2
  tx speed(Bps/kbps): 19/0 rx speed(Bps/kbps): 19/0
  orgin->sink: org pre->post, reply pre->post dev=89->137/137->89 gwy=10.10.200.3/22.1.1.22
  hook=pre dir=org act=noop 22.1.1.22:25968->33.1.1.133:8(0.0.0.0:0)
  hook=post dir=reply act=noop 33.1.1.133:25968->22.1.1.22:0(0.0.0.0:0)
  src_mac=02:4c:a5:fc:6a:7f
  misc=0 policy_id=1 pol_uuid_idx=566 auth_info=0 chk_client_info=0 vd=1:1
  serial=000aa475 tos=ff/ff app_list=0 app=0 url_cat=0
  sdwan_mbr_seq=0 sdwan_service_id=2
  rpdb_link_id=ff000002 ngfwid=n/a
npu_state=0x5040001 no_offload
no_ofld_reason:
                 disabled-by-policy non-npu-intf
```

<!-- page 1476 -->
- User at 22.1.1.22 in VRF2 on spoke 1 pings 33.1.1.133 in VRF2 on spoke 2:

```
# diagnose sys session listsession info: proto=1 proto_state=00 duration=8 expire=53
timeout=0 flags=00000000 socktype=0 sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255
state=may_dirty
statistic(bytes/packets/allow_err): org=252/3/1 reply=252/3/1 tuples=2
tx speed(Bps/kbps): 30/0 rx speed(Bps/kbps): 30/0
orgin->sink: org pre->post, reply pre->post dev=113->137/137->113
gwy=10.10.200.3/22.1.1.22
hook=pre dir=org act=noop 22.1.1.22:28528->33.1.1.133:8(0.0.0.0:0)
hook=post dir=reply act=noop 33.1.1.133:28528->22.1.1.22:0(0.0.0.0:0)
src_mac=02:4c:a5:fc:6a:7f
misc=0 policy_id=1 pol_uuid_idx=566 auth_info=0 chk_client_info=0 vd=1:2
serial=000aa49f tos=ff/ff app_list=0 app=0 url_cat=0
sdwan_mbr_seq=0 sdwan_service_id=2
rpdb_link_id=ff000002 ngfwid=n/a
npu_state=0x5040001 no_offload
no_ofld_reason:
                 disabled-by-policy non-npu-intf
```

**3.** Check sessions on spoke 2: The output `vd=<vdom ID>:<VRF ID>` indicates that sessions are created in and stay in the corresponding VRFs.

- User at 22.1.1.22 in VRF1 on spoke 1 pings 33.1.1.133 in VRF1 on spoke 2:

```
  # diagnose sys session list
  session info: proto=1 proto_state=00 duration=24 expire=38 timeout=0 flags=00000000
  socktype=0 sockport=0 av_idx=0 use=3
  origin-shaper=
  reply-shaper=
  per_ip_shaper=
  class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255
  state=may_dirty npu
  statistic(bytes/packets/allow_err): org=336/4/1 reply=336/4/1 tuples=2
  tx speed(Bps/kbps): 13/0 rx speed(Bps/kbps): 13/0
  orgin->sink: org pre->post, reply pre->post dev=138->92/92->138 gwy=33.1.1.133/10.10.200.2
  hook=pre dir=org act=noop 22.1.1.22:25968->33.1.1.133:8(0.0.0.0:0)
  hook=post dir=reply act=noop 33.1.1.133:25968->22.1.1.22:0(0.0.0.0:0)
  misc=0 policy_id=1 pol_uuid_idx=630 auth_info=0 chk_client_info=0 vd=6:1
  serial=000aa476 tos=ff/ff app_list=0 app=0 url_cat=0
  rpdb_link_id=00000000 ngfwid=n/a
  npu_state=0x4000001 no_offload
  npu info: flag=0x00/0x82, offload=0/0, ips_offload=0/0, epid=0/0, ipid=0/0,
  vlan=0x0000/0x0000
vlifid=0/0, vtag_in=0x0000/0x0000 in_npu=0/0, out_npu=0/0, fwd_en=0/0, qid=0/0
no_ofld_reason:
                 disabled-by-policy
```

<!-- page 1477 -->
- User at 22.1.1.22 in VRF2 on spoke 1 pings 33.1.1.133 in VRF2 on spoke2:

```
# diagnose sys session list
session info: proto=1 proto_state=00 duration=15 expire=46 timeout=0 flags=00000000
socktype=0 sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255
state=may_dirty npu
statistic(bytes/packets/allow_err): org=252/3/1 reply=252/3/1 tuples=2
tx speed(Bps/kbps): 16/0 rx speed(Bps/kbps): 16/0
orgin->sink: org pre->post, reply pre->post dev=138->115/115->138
gwy=33.1.1.133/10.10.200.2
hook=pre dir=org act=noop 22.1.1.22:28528->33.1.1.133:8(0.0.0.0:0)
hook=post dir=reply act=noop 33.1.1.133:28528->22.1.1.22:0(0.0.0.0:0)
misc=0 policy_id=1 pol_uuid_idx=630 auth_info=0 chk_client_info=0 vd=6:2
serial=000aa4a0 tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
npu_state=0x4000001 no_offload
npu info: flag=0x00/0x82, offload=0/0, ips_offload=0/0, epid=0/0, ipid=0/0,
vlan=0x0000/0x0000
vlifid=0/0, vtag_in=0x0000/0x0000 in_npu=0/0, out_npu=0/0, fwd_en=0/0, qid=0/0
no_ofld_reason:
                 disabled-by-policy
```

### Example 2

In this example, SLA health checks are sent from a spoke's VRF to the loopback on the hub that is in the same VRF.

**To configure the health check:**

```
config system sdwan
    config health-check
        edit "1"
            set server "11.11.22.11"
            set vrf 1
            set source 22.1.1.2
            set members 1 2
            config sla
                edit 1
                    set latency-threshold 200
                    set jitter-threshold 50
                next
            end
        next
    end
end
```

<!-- page 1478 -->
**To check the health check status:**

```
# diagnose sys sdwan health-check status
                                          1
Health Check(1):
Seq(1 vd2-1): state(alive), packet-loss(0.000%) latency(0.023), jitter(0.002), mos(4.404),
bandwidth-up(0), bandwidth-dw(0), bandwidth-bi(0) sla_map=0x1
Seq(2 vd2-2): state(alive), packet-loss(0.000%) latency(0.022), jitter(0.002), mos(4.404),
bandwidth-up(0), bandwidth-dw(0), bandwidth-bi(0) sla_map=0x1
```

### Example 3

In this example, when traffic from spoke 1 arrives at the hub on tunnel 1, it will egress the hub on tunnel 1 to go to other spokes. If traffic arrives on tunnel 2, it will egress on tunnel 2, and not tunnel 1.

**To configure SD-WAN on the hub:**

```
config system sdwan
    set status enable
    config zone
        edit "virtual-wan-link"
            set service-sla-tie-break input-device
        next
    end
    config members
        edit 1
            set interface "p1"
        next
        edit 2
            set interface "p2"
        next
    end
    config health-check
        edit "1"
            set server "22.1.1.2"
            set members 1 2
            config sla
                edit 1
                next
            end
        next
    end
    config service
        edit 1
            set mode sla
            set dst "all"
            config sla
                edit "1"
                    set id 1
                next
            end
            set priority-members 1 2
            set tie-break input-device
        next
    end
end
```

<!-- page 1479 -->
**To verify that traffic stays in the same overlay on ingress and egress on the hub:**

**1.** Confirm that the SD-WAN service rule has `Tie break` set to `input-device` so that, when SLAs are met on all of the members, traffic prefers to egress on the same member as the input device:

```
# diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x200 use-shortcut-sla
 Tie break: input-device
  Gen(1), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(sla), sla-compare-order
  Members(2):
    1: Seq_num(1 p1), alive, sla(0x1), gid(0), cfg_order(0), local cost(0), selected
    2: Seq_num(2 p2), alive, sla(0x1), gid(0), cfg_order(1), local cost(0), selected
  Dst address(1):
        0.0.0.0-255.255.255.255
```

**2.** Use `diagnose sniffer packet` commands to verify that traffic ingress and egress are on the same overlay.

## SD-WAN segmentation over a single overlay using IPv6

IPv6 is supported for SD-WAN segmentation over a single overlay. This allows seamless communication between IPv6 devices within virtual routing and forwarding (VRF) overlay networks, benefiting organizations transitioning to IPv6 or operating in a dual-stack environment.

### Example

In this example, multiple companies (or departments of a company) share the ADVPN. Company A and company B each have two branches in two different locations. Company A's branches (A-1 and A-2) can talk to each other using the VPN shortcut, but not to company B's branches (B-1 and B-2). Likewise, company B's branches can talk to each other using the VPN shortcut, but not to company A's branches. Traffic can share the tunnels and shortcuts, but cannot be mixed up.

<!-- page 1480 -->

In this example, two spokes each have two tunnels to the hub.

- Each spoke has two VRFs behind it that can use the same IP address or subnets.

- The computers in VRF1 behind spoke 1 can talk to the computers in VRF1 behind spoke 2, but not to any of the computers in the VRF2s behind either spoke.

- The computers in VRF2 behind spoke 1 can talk to the computers in VRF2 behind spoke 2, but not to any of the computers in the VRF1s behind either spoke.

- Loopback addresses are used for communication between the spokes and the hub instead of tunnel IP address.

The `exchange-ip-addr6` option allows a loopback IPv6 address to be exchanged between the spokes and the hub in a network. This means that instead of using the tunnel IP address, which is typically used for communication, the loopback IPv6 address is used.

See config router bgp and config router route-map in the CLI Reference for a comprehensive list of commands.

**To configure the hub:**

**1.** Configure the BGP settings:

```
config router bgp
    set as 65100
    set router-id 10.200.1.1
    set keepalive-timer 5
    set holdtime-timer 15
    set ibgp-multipath enable
    set network-import-check disable
    set additional-path6 enable
    set additional-path-vpnv6 enable
    set additional-path-select6 4
    config neighbor-group
        edit "EDGEv6"
            set advertisement-interval 1
            set activate disable
            set activate-vpnv4 disable
            set capability-graceful-restart enable
            set next-hop-self-rr6 enable
            set soft-reconfiguration6 enable
            set remote-as 65100
            set update-source "vd11-lo1"
            set additional-path6 both
            set adv-additional-path6 4
            set route-reflector-client6 enable
            set route-reflector-client-vpnv6 enable
        next
    end
    config neighbor-range6
        edit 2
            set prefix6 2001::10:200:1:0/112
            set neighbor-group "EDGEv6"
        next
    end
    config network6
        edit 1
            set prefix6 2001::10:200:1:0/112
        next
    end
    config vrf6
        edit "0"
            set role pe
        next
        edit "1"
            set role ce
            set rd "1:1"
            set export-rt "1:1"
            set import-rt "1:1"
        next
        edit "2"
            set role ce
            set rd "2:1"
            set export-rt "2:1"
            set import-rt "2:1"
        next
    end
end
```

<!-- page 1481 -->
**2.** Configure the IPsec phase 1 interface settings:

<!-- page 1482 -->

```
config vpn ipsec phase1-interface
    edit "p1"
        set type dynamic
        set interface "vd11-vlan1"
        set ike-version 2
        set peertype any
        set net-device disable
        set exchange-ip-addr6 2001::10:200:1:1
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set add-route disable
        set dpd on-idle
        set npu-offload disable
        set dhgrp 5
        set auto-discovery-sender enable
        set encapsulation vpn-id-ipip
        set psksecret **********
        set dpd-retryinterval 60
    next
    edit "p111"
        set type dynamic
        set interface "vd11-vlan111"
        set ike-version 2
        set peertype any
        set net-device disable
        set exchange-ip-addr6 2001::10:200:1:1
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set add-route disable
        set dpd on-idle
        set npu-offload disable
        set dhgrp 5
        set auto-discovery-sender enable
        set encapsulation vpn-id-ipip
        set psksecret **********
        set dpd-retryinterval 60
    next
end
```

**3.** Configure the IPsec phase 2 interface settings:

```
config vpn ipsec phase2-interface
    edit "p1-v6"
        set phase1name "p1"
        set proposal aes128-sha1
        set replay disable
        set src-addr-type subnet6
        set dst-addr-type subnet6
    next
    edit "p111-v6"
        set phase1name "p111"
        set proposal aes128-sha1
        set replay disable
        set src-addr-type subnet6
        set dst-addr-type subnet6
    next
end
```

<!-- page 1483 -->
**To configure a spoke:**

**1.** Configure the BGP settings:

```
config router bgp
    set as 65100
    set router-id 10.200.1.100
    set keepalive-timer 5
    set holdtime-timer 15
    set ibgp-multipath enable
    set additional-path6 enable
    set additional-path-vpnv6 enable
    set recursive-next-hop enable
    set tag-resolve-mode merge
    set graceful-restart enable
    set additional-path-select6 4
    config neighbor
        edit "2001::10:200:1:1"
            set advertisement-interval 1
            set activate disable
            set activate-vpnv4 disable
            set capability-dynamic enable
            set capability-graceful-restart6 enable
            set capability-graceful-restart-vpnv6 enable
            set soft-reconfiguration6 enable
            set remote-as 65100
            set route-map-in6 "tag"
            set route-map-in-vpnv6 "tag"
            set connect-timer 10
            set update-source "vd2-lo1"
            set additional-path6 both
            set additional-path-vpnv6 both
        next
    end
    config network6
        edit 1
            set prefix6 2001:22::/64
        next
        edit 2
            set prefix6 2001::10:200:1:100/128
        next
    end
    config vrf6
        edit "0"
            set role pe
        next
        edit "1"
            set role ce
            set rd "1:1"
            set export-rt "1:1"
            set import-rt "1:1"
        next
        edit "2"
            set role ce
            set rd "2:1"
            set export-rt "2:1"
            set import-rt "2:1"
        next
    end
end
```

<!-- page 1484 -->
**2.** Configure the IPsec phase 1 interface settings:

```
config vpn ipsec phase1-interface
    edit "vd2-1"
        set interface "vd2-vlan12"
        set ike-version 2
        set peertype any
        set net-device enable
        set exchange-ip-addr6 2001::10:200:1:100
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set add-route disable
        set npu-offload disable
        set dhgrp 5
        set auto-discovery-receiver enable
        set encapsulation vpn-id-ipip
        set remote-gw 11.1.1.11
        set psksecret **********
    next
    edit "vd2-2"
        set interface "vd2-vlan112"
        set ike-version 2
        set peertype any
        set net-device enable
        set exchange-ip-addr6 2001::10:200:1:100
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set add-route disable
        set npu-offload disable
        set dhgrp 5
        set auto-discovery-receiver enable
        set encapsulation vpn-id-ipip
        set remote-gw 111.1.1.11
        set psksecret **********
    next
end
```

**3.** Configure the IPsec phase 2 interface settings:

<!-- page 1485 -->

```
config vpn ipsec phase2-interface
    edit "vd2-1-6"
        set phase1name "vd2-1"
        set proposal aes128-sha1
        set dhgrp 5
        set replay disable
        set auto-negotiate enable
        set src-addr-type subnet6
        set dst-addr-type subnet6
    next
    edit "vd2-2-6"
        set phase1name "vd2-2"
        set proposal aes128-sha1
        set dhgrp 5
        set replay disable
        set auto-negotiate enable
        set src-addr-type subnet6
        set dst-addr-type subnet6
    next
end
```

**4.** Configure the SD-WAN settings:

```
config system sdwan
    set status enable
    config zone
        edit "virtual-wan-link"
        next
    end
    config members
        edit 1
            set interface "vd2-1"
            set cost 10
        next
        edit 2
            set interface "vd2-2"
            set cost 20
        next
    end
    config health-check
        edit "ping6"
            set addr-mode ipv6
            set server "2001::10:200:1:1"
            set source6 2001::10:200:1:100
            set members 1 2
            config sla
                edit 1
                next
            end
        next
    end
    config service
        edit 61
            set addr-mode ipv6
            set priority-members 1
            set dst6 "6001-100"
        next
        edit 62
            set addr-mode ipv6
            set priority-members 2
            set dst6 "6100-200"
        next
    end
end
```

<!-- page 1486 -->
**To check the spoke 1 routes:**

```
# get router info6 routing-table bgp
Routing table for VRF=0
B
        2001::10:200:1:0/112 [200/0] via 2001::10:200:1:1 tag 100 (recursive via vd2-1 tunnel
::11.1.1.11), 1d15h41m
(recursive via vd2-2 tunnel ::111.1.1.11), 1d15h41m, [1024/0]
B
        2001::10:200:1:101/128 [200/0] via 2001::10:200:1:1 tag 100 (recursive via vd2-1 tunnel
::11.1.1.11), 1d15h41m
(recursive via vd2-2 tunnel ::111.1.1.11), 1d15h41m, [1024/0]
Routing table for VRF=1
B V
        2001:33::/64 [200/0] via 2001::10:200:1:101 tag 100 (recursive via vd2-1 tunnel
::11.1.1.11), 1d15h41m
(recursive via vd2-2 tunnel ::111.1.1.11), 1d15h41m, [1024/0]
Routing table for VRF=2
B V
        2001:33::/64 [200/0] via 2001::10:200:1:101 tag 100 (recursive via vd2-1 tunnel
::11.1.1.11), 1d15h41m
(recursive via vd2-2 tunnel ::111.1.1.11), 1d15h41m, [1024/0]
```

**To test the configuration on shortcut 1:**

**1.** From VRF1 of spoke 1, ping VRF1 of spoke 2. **2.** From VRF2 of spoke 1, ping VRF2 spoke 2. Both VRF1 and VRF2 source and destination IP addresses are the same, so you can see how the traffic is isolated. **3.** Verify the session list:

```
# diagnose sys session6 list
session6 info: proto=58 proto_state=00 duration=3 expire=59 timeout=0 refresh_dir=both
flags=00000000 sockport=0 socktype=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/0
state=may_dirty
statistic(bytes/packets/allow_err): org=416/4/0 reply=416/4/0 tuples=2
tx speed(Bps/kbps): 136/1 rx speed(Bps/kbps): 136/1
orgin->sink: org pre->post, reply pre->post dev=100->223/223->100
hook=pre dir=org act=noop 2001:22::55:398->2001:33::44:128(:::0)
hook=post dir=reply act=noop 2001:33::44:398->2001:22::55:129(:::0)
src_mac=02:4c:a5:fc:77:6f
misc=0 policy_id=1 pol_uuid_idx=1070 auth_info=0 chk_client_info=0 vd=3:2
serial=0001104d tos=ff/ff ips_view=0 app_list=0 app=0 url_cat=0
sdwan_mbr_seq=0 sdwan_service_id=61
rpdb_link_id=ff00003d ngfwid=n/a
npu_state=0x1040001 no_offload
no_ofld_reason:
                 disabled-by-policy non-npu-intf
total session6: 1
```

<!-- page 1487 -->
In the output, `vd=<vdom_ID>:<VRF_ID>` indicates that sessions are created in and stay in the corresponding VRFs.

## Copying the DSCP value from the session original direction to its reply direc...

In an SD-WAN scenario when DSCP tags are used to mark traffic from the spoke to the hub, it is sometimes desirable for the hub to mark the reply traffic with the same DSSP tags. The `diffserv-copy` setting in firewall policy configurations allows the DSCP tag to be copied to the reply direction.

```
config firewall policy
    edit <id>
        set diffserv-copy {enable | disable}
    next
end
```

### Example

The use cases in this example are for a hub and spoke SD-WAN deployment. Traffic from the spoke (either real traffic or SLA health check probes) can be marked with a certain DSCP tag when leaving the spoke. QoS may be applied by an upstream device based on the DSCP tag. When the traffic arrives on the hub, the hub may also want to mark the reply traffic to the spoke with the same DSCP tag. This would allow QoS to be applied to the traffic in the reply direction as well, which is traffic in the hub to spoke direction associated with the same session in the spoke to hub direction.

While this topology simplifies the SD-WAN deployment into a single hub and spoke, this feature applies to the following configurations:

<!-- page 1488 -->

- Multiple spokes (branch sites)

- One or more hubs (data center sites)

- Multiple overlays connecting spokes to hubs

- SD-WAN configured on spokes to pick the best overlay

### Use case 1: typical forwarding traffic

Traffic originates from the spoke and is destined for a server behind the hub. The spoke marks the traffic with a DSCP tag of 101010. This is done by enabling `diffserv-foward` on the spoke firewall policy. It can also be accomplished by enabling `dscp-forward` in an SD-WAN rule.

The hub allows the traffic in through a firewall policy. By enabling `diffserv-copy` on the firewall policy, it will mark the reply traffic on the corresponding sessions with the same DSCP tag in which it came.

**To configure the FortiGates:**

**1.** Configure the firewall policy on the spoke (FortiGate A):

```
config firewall policy
    edit 1
        set srcintf "port1"
        set dstintf "virtual-wan-link"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set srcaddr6 "all6"
        set dstaddr6 "all6"
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set nat enable
        set diffserv-forward enable
        set diffservcode-forward 101010
    next
end
```

**2.** Configure the firewall policy on the hub (FortiGate B):

```
config firewall policy
    edit 3
        set srcintf "virtual-wan-link"
        set dstintf "wan1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set srcaddr6 "all"
        set dstaddr6 "all"
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set auto-asic-offload disable
        set nat enable
        set diffserv-copy enable
    next
end
```

<!-- page 1489 -->
**To test the configuration:**

**1.** Generate some forwarding traffic. **2.** Verify that the session’s `tos` value from the original direction is applied to the reply direction:

```
# diagnose sys session filter policy 3
# diagnose sys session filter dst 172.16.200.55
# diagnose sys session list
session info: proto=1 proto_state=00 duration=35 expire=59 timeout=0 flags=00000000 socktype=0
sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255
state=log may_dirty
f00
statistic(bytes/packets/allow_err): org=3024/36/1 reply=3024/36/1 tuples=2
tx speed(Bps/kbps): 82/0 rx speed(Bps/kbps): 82/0
orgin->sink: org pre->post, reply pre->post dev=20->17/17->20 gwy=172.16.200.55/10.2.2.1
hook=post dir=org act=snat 10.2.2.1:25290->172.16.200.55:8(172.16.200.2:25290)
hook=pre dir=reply act=dnat 172.16.200.55:25290->172.16.200.2:0(10.2.2.1:25290)
misc=0 policy_id=3 pol_uuid_idx=1097 auth_info=0 chk_client_info=0 vd=3
serial=0000a018 tos=6a/6a app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
npu_state=0x4000001 no_offload
no_ofld_reason:
                 disabled-by-policy
total session 1
```

### Use case 2: local-in traffic destined to a loopback interface

SLA health checks from the spoke are destined for a loopback interface on the hub. The health check is marked with a DSCP tag of 000001 by the spoke. When the hub receives the probes to its loopback, it will mark the replies with the same DSCP tags in which it came.

**To configure the FortiGates:**

**1.** Configure the health check on the spoke (FortiGate A):

```
config system sdwan
    config health-check
        edit "ping"
            set server "1.1.1.1"
            set diffservcode 000001
        set members 0
    next
end
```

<!-- page 1490 -->
**2.** Configure the loopback interface on the hub (FortiGate B):

```
config system interface
    edit "loopback"
        set vdom "vdom1"
        set ip 1.1.1.1 255.255.255.255
        set allowaccess ping https ssh  http
telnet
        set type loopback
        set role lan
        set snmp-index 35
    next
end
```

**3.** Configure the firewall policy on the hub:

```
config firewall policy
    edit 1
        set srcintf "virtual-wan-link"
        set dstintf "loopback"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set srcaddr6 "all"
        set dstaddr6 "all"
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set auto-asic-offload disable
        set nat enable
        set diffserv-copy enable
    next
end
```

**To test the configuration:**

**1.** Generate some local-in traffic. **2.** Verify that the session’s `tos` value from the original direction is applied to the reply direction:

```
# diagnose sys session list
session info: proto=1 proto_state=00 duration=1 expire=59 timeout=0 flags=00000000 socktype=0
sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/0
state=log local may_
dirty
statistic(bytes/packets/allow_err): org=80/2/1 reply=80/2/1 tuples=2
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0
orgin->sink: org pre->in, reply out->post dev=20->42/42->20 gwy=1.1.1.1/0.0.0.0
hook=pre dir=org act=noop 10.2.2.1:15->1.1.1.1:8(0.0.0.0:0)
hook=post dir=reply act=noop 1.1.1.1:15->10.2.2.1:0(0.0.0.0:0)
misc=0 policy_id=1 pol_uuid_idx=0 auth_info=0 chk_client_info=0 vd=3
serial=0001a846 tos=41/41 app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
npu_state=0x000001 no_offload
no_ofld_reason:
                 local disabled-by-policy
total session 1
```

<!-- page 1491 -->
Capture packets can also be used verify that the DSCP value from the original direction is applied to the reply direction.

## Matching BGP extended community route targets in route maps

BGP extended community route targets can be matched in route maps. This can be applied in a scenario where the BGP route reflector receives routes from many VRFs, and instead of reflecting all routes from all VRFs, users only want to reflect routes based on a specific extended community route target.

**To configure the extended community list:**

```
config router extcommunity-list
    edit <name>
        set type {standard | expanded}
        config rule
            edit <id>
                set action {deny | permit}
                set type {rt | soo}
                set match <extended_community_specifications>
                set regexp <ordered_list_of_attributes>
            next
        end
    next
end
```

| `type {standard \| expanded}` | Set the extended community list type (standard or expanded). |
|---|---|
| `action {deny \| permit}` | Deny or permit route-based operations based on the route's extended community attribute. |
| `type {rt \| soo}` | Set the extended community type: • rt: route target • soo: site of origin |
| `match <extended_community_` `specifications>` | Set the extended community specifications for matching a reserved extended community (community number in AA:NN format; use quotation marks complex expressions, `"123:234 345:456"`). |
| `regexp <ordered_list_of_` `attributes>` | Set the ordered list of extended community attributes as a regular expression. |

<!-- page 1492 -->

**To configure the BGP extended community list in the route map:**

```
config router route-map
    edit <name>
        config rule
            edit <id>
                set match-extcommunity <list>
                set match-extcommunity-exact {enable | disable}
            next
        end
    next
end
```

| `match-extcommunity <list>` | Set the BGP extended community list to match to. |
|---|---|
| `match-extcommunity-exact` `{enable \| disable}` | Enable/disable exact matching of extended communities. |

### Example

In this example, multiple companies (or departments of a company) share the same hub and spoke VPN infrastructure. Company A and company B each have two branches in two different locations. The goal is for company A’s branches (A-1 and A-2) to be able to communicate only with each other over VPN but not with company B’s branches. Likewise, company B’s branches (B-1 and B-2) can only communicate with each other over VPN but not with company A’s. This is accomplished by placing each branch VLAN into their respective VRFs (VRF1 and VRF2), and encapsulating the VRF information within the VPN tunnel. The hub forms BGP peering with its neighbors, spoke 1 and spoke 2, over each IPsec overlay. The hub’s BGP route reflector reflects the routes to the corresponding VRFs, allowing each spoke to form ADVPN shortcuts with the other spoke for each VRF.

However, in this scenario, we want A-1 and A-2 to use an ADVPN shortcut, but we do not want B-1 and B-2 to use ADVPN. A route map is configured on the hub to match the desired extended community route target number where only this route target is permitted, and others are denied. This allows the hub’s BGP route reflector to only reflect routes associated with VRF1, allowing the spokes to form an ADVPN shortcut for VRF1. Routes associated with VRF2 are not reflected, and each spoke must route traffic through the hub to reach VRF2 on the other spoke.

<!-- page 1493 -->

| **Device** | **Interface** | **IP Address** |
|---|---|---|
| Hub | vd11-1011 | 11.11.11.11 |

| vd11-1022 | 11.11.22.11 |
|---|---|
| vd11-vlan1 tunnel p1 | 11.1.1.1.11/24 10.10.100.254 |
| vd11-vlan2 tunnel p2 | 11.1.2.1.11/24 10.10.200.254 |
| vd11-vlan10 | 100.1.1.1/24 |

| Spoke 1 | vd2-vlan12 tunnel vd2-1 | 12.1.1.2 10.10.100.2 |
|---|---|---|

| vd2-vlan112 tunnel vd2-2 | 112.1.1.2 10.10.200.2 |
|---|---|
| vd2-vlan22 | 22.1.1.2/24 |
| vd2-vlan221 | 22.1.1.2/24 |

| Spoke 2 | vd3-vlan13 tunnel vd3-1 | 13.1.1.3 10.10.100.3 |
|---|---|---|

| vd2-vlan113 tunnel vd3-2 | 113.1.1.3 10.10.200.3 |
|---|---|
| vd3-vlan33 | 33.1.1.3/24 |
| vd3-vlan331 | 33.1.1.3/24 |

Configure the topology by following the instructions of Example 1 in SD-WAN segmentation over a single overlay on page 1462. Note that when checking the spoke 1 routes in example 1, there is a VRF2 route:

<!-- page 1494 -->

```
Spoke 1 # get router info routing-table bgp
…
Routing table for VRF=2
B V
        33.1.1.0/24 [200/0] via 10.10.100.3 [2] (recursive via vd2-1 tunnel 11.1.1.11), 00:00:20,
[1/0]
                    [200/0] via 10.10.200.3 [2] (recursive via vd2-2 tunnel 11.1.2.11), 00:00:20,
[1/0]
```

The following procedure applies a route map on the hub’s BGP configurations to limit route reflection to only routes matching the external community target of 1:1. This external community target corresponds to BGP paths for VRF1 learned from spoke 1 and spoke 2. The external community target of 2:1 corresponds to BGP paths for VRF2. By not explicitly permitting this target (2:1) in the community list and denying everything other than the permitted target (1:1) in the route map, the VRF2 BGP paths are essentially omitted from being reflected to the spokes.

**To configure BGP filtering for an extended community route target on the hub:**

**1.** Identify the external community target of VRF1 to be permitted:

```
# get router info bgp network 33.1.1.0/24
VRF 0 BGP routing table entry for 33.1.1.0/24
Paths: (2 available, best #2, table Default-IP-Routing-Table)
  Advertised to non peer-group peers:
   11.1.1.1
  Advertised to peer-groups:
  gr1 gr2
…
VRF 1 BGP routing table entry for 33.1.1.0/24
Paths: (2 available, best #2, table Default-IP-Routing-Table)
  Not advertised to any peer
  Original VRF 0 external duplicated
  Local, (Received from a RR-client)
    0.0.0.0 from 10.10.100.3 (3.3.3.3)
      Origin IGP metric 0, localpref 100, valid, internal, best
      Extended Community: RT:1:1
      Receive Path ID: 1
      Advertised Path ID: 1
       Last update: Wed Aug 17 10:31:02 2022
  Original VRF 0 external duplicated
  Local, (Received from a RR-client)
    0.0.0.0 from 10.10.200.3 (3.3.3.3)
      Origin IGP metric 0, localpref 100, valid, internal, best
      Extended Community: RT:1:1
      Receive Path ID: 1
      Advertised Path ID: 2
       Last update: Wed Aug 17 10:31:02 2022
VRF 2 BGP routing table entry for 33.1.1.0/24
Paths: (2 available, best #2, table Default-IP-Routing-Table)
  Not advertised to any peer
  Original VRF 0 external duplicated
  Local, (Received from a RR-client)
    0.0.0.0 from 10.10.100.3 (3.3.3.3)
      Origin IGP metric 0, localpref 100, valid, internal, best
      Extended Community: RT:2:1
      Receive Path ID: 1
      Advertised Path ID: 1
       Last update: Wed Aug 17 10:31:02 2022
  Original VRF 0 external duplicated
  Local, (Received from a RR-client)
    0.0.0.0 from 10.10.200.3 (3.3.3.3)
      Origin IGP metric 0, localpref 100, valid, internal, best
      Extended Community: RT:2:1
      Receive Path ID: 1
      Advertised Path ID: 2
       Last update: Wed Aug 17 10:31:02 2022
```

<!-- page 1495 -->
**2.** Configure the extended community list:

```
config router extcommunity-list
    edit "extcomm1"
        config rule
            edit 1
                set action permit
                set match "1:1"
                set type rt
            next
        end
    next
end
```

**3.** Apply the extended community list to the route map:

```
config router route-map
    edit "rmp11"
        config rule
            edit 1
                set match-extcommunity "extcomm1"
            next
            edit 2
                set action deny
            next
        end
    next
end
```

**4.** Update the related BGP neighbor group settings:

```
config router bgp
    config neighbor-group
        edit "gr1"
            set route-map-out-vpnv4 "rmp11"
        next
        edit "gr2"
            set route-map-out-vpnv4 "rmp11"
        next
    end
end
```

<!-- page 1496 -->
**5.** Refresh the routes:

```
# execute router clear bgp all vpnv4 unicast out
```

**6.** Check the spoke 1 routes. Since the extended community route target is applied, the VFR2 route does not appear in the BGP routing table:

```
# get router info routing-table bgp
Routing table for VRF=0
B*
        0.0.0.0/0 [200/0] via 10.10.100.254 (recursive via vd2-1 tunnel 11.1.1.11), 03:47:50,
[1/0]
                  [200/0] via 10.10.200.254 (recursive via vd2-2 tunnel 11.1.2.11), 03:47:50,
[1/0]
B
        1.1.1.1/32 [200/0] via 11.1.1.1 [2] (recursive via 12.1.1.1, vd2-vlan12), 03:47:50,
[1/0]
B
        1.222.222.222/32 [200/0] via 11.1.1.1 [2] (recursive via 12.1.1.1, vd2-vlan12),
03:47:50, [1/0]
B
        11.11.11.11/32 [200/0] via 10.10.100.254 (recursive via vd2-1 tunnel 11.1.1.11),
03:47:50, [1/0]
                       [200/0] via 10.10.200.254 (recursive via vd2-2 tunnel 11.1.2.11),
03:47:50, [1/0]
B
        33.1.1.0/24 [200/0] via 10.10.100.254 [2] (recursive via vd2-1 tunnel 11.1.1.11),
03:47:21, [1/0]
                    [200/0] via 10.10.200.254 [2] (recursive via vd2-2 tunnel 11.1.2.11),
03:47:21, [1/0]
Routing table for VRF=1
B V
        11.11.22.11/32 [200/0] via 10.10.100.254 (recursive via vd2-1 tunnel 11.1.1.11),
03:47:50, [1/0]
                       [200/0] via 10.10.200.254 (recursive via vd2-2 tunnel 11.1.2.11),
03:47:50, [1/0]
B V
        33.1.1.0/24 [200/0] via 10.10.100.3 [2] (recursive via vd2-1 tunnel 11.1.1.11),
03:47:21, [1/0]
                    [200/0] via 10.10.200.3 [2] (recursive via vd2-2 tunnel 11.1.2.11),
03:47:21, [1/0]
B V
        100.1.1.0/24 [200/0] via 10.10.100.254 (recursive via vd2-1 tunnel 11.1.1.11),
03:47:50, [1/0]
                     [200/0] via 10.10.200.254 (recursive via vd2-2 tunnel 11.1.2.11),
03:47:50, [1/0]
```

## SD-WAN multi-PoP multi-hub large scale design and failover

FortiOS 7.2.0 introduced a feature to define the minimum number of SD-WAN interface members that must meet SLA in order for the spoke to select a hub to process its SD-WAN traffic. This design is suitable for a

<!-- page 1497 -->

single-PoP multi-hub architecture in order to achieve hub-to-hub failover. See Using multiple members per SD-WAN neighbor configuration on page 1414.

In FortiOS 7.4.1 and later, the design is enhanced to support a multi-PoP multi-hub architecture in which incoming and outgoing traffic failover between PoPs is supported.

Based on the preceding diagram, incoming and outgoing traffic to the spoke is preferred over PoP1. If a single hub within PoP1 goes out of SLA, traffic will continue to flow through the PoP. If the minimum number of members to meet SLA in the PoP cannot be met, then traffic will fail over to PoP2.

The following enhancements have been made to support the multi-PoP failover scenario.

- Add `minimum-sla-meet-members` setting in the SD-WAN zone configurations and `zone-mode` setting in the SD-WAN service configurations:

```
config system sdwan
    config zone
        edit <name>
            set minimum-sla-meet-members <integer>
        next
    end
    config service
        edit <id>
            set mode sla
            set zone-mode {enable | disable}
        next
    end
end
```

<!-- page 1498 -->
When `zone-mode` is enabled on an SD-WAN service rule, the traffic is steered based on the status of the zone. The state of the health check referenced in the SD-WAN service can be defined as follows:

- If the number of in SLA members in a zone is less than the `minimum-sla-meet-members`, then the zone's state is out of SLA; otherwise, it is in SLA.

- If a zone's state is out of SLA, then all members in the zone are out of SLA.

- If a zone's state is in SLA, then the health check's state of individual members in the zone is determined by its own state.

- Add `service-id` setting in the SD-WAN neighbor configurations:

```
config system sdwan
    config neighbor
        edit <bgp_neighbor_ip>
            set member <member_id>
            set service-id <id>
        next
    end
end
```

The SD-WAN neighbor’s behavior can be determined by SD-WAN service and naturally synchronizes with SD-WAN service.

- The SD-WAN service defines priority zones, whose SLA state determines the advertised community preferable string.

- The SD-WAN service defines the `hold-down-time`, which determines how long an advertised community preferable string can be kept when it is expected to be changed.

- Add `sla-stickness` setting in the SD-WAN service configurations:

```
config system sdwan
    config service
        edit <id>
            set mode sla
            set sla-stickiness {enable | disable}
        next
    end
end
```

The switch-over of an existing session is determined as follows:

- If the outgoing interface of the session is in SLA, then the session can keep its outgoing interface.

- Otherwise, the session switches to a preferable path if one exists.

- Allow the neighbor group to be configured in the SD-WAN neighbor configurations:

```
config system sdwan
    config neighbor
        edit <bgp_neighbor_group>
            set member <member_id>
            set health-check <name>
            set sla-id <id>
        next
    end
end
```

<!-- page 1499 -->
### Outgoing path control

The outgoing path from spoke to hub operates as follows:

**1.** Overlays to the primary and secondary PoP are assigned separately into an SD-WAN primary and secondary zone on the spoke. **2.** One SD-WAN service rule is defined to include these zones as SD-WAN members. **3.** When the primary zone is in SLA (`minimum-sla-meet-members` is met), the SD-WAN service rule steers traffic to the in SLA overlay members. **4.** When the primary zone is out of SLA (`minimum-sla-meet-members` is not met), the SD-WAN service rule steers traffic to the in SLA overlay members in the secondary zone. **5.** When the primary zone SLA is recovered: **a.** If `sla-stickness` is disabled on the SD-WAN service rule, then traffic will wait the duration of the `hold-down-time` before switching back to in SLA overlays in the primary zone. **b.** If `sla-stickness` is enabled on the SD-WAN service rule, then existing traffic will be kept on the in SLA overlays on the secondary zone, but new traffic will be steered to in SLA overlays in the primary zone.

### Incoming path control

The incoming traffic from the core/external peers, to PoP, to spoke operates as follows:

**1.** When the primary zone is in SLA, the spoke uses the preferable route map to advertise local routes with the in SLA community to hubs in the primary and secondary PoPs. **a.** Hubs in the primary PoP translate the in SLA community into a short AS path and advertise it to external peers to attract incoming traffic. **b.** Hubs in the secondary PoP translate the in SLA community into a longer AS path and advertise it to external peers to deflect incoming traffic. **2.** If the number of in SLA overlays in the primary zone is less than the `minimum-sla-meet-members`, then the spoke will use the default route map to advertise routes instead of with an out of SLA community to hubs in the primary PoP. **a.** Hubs in the primary PoP translate the out of SLA community into a longest AS path, and advertise it to external peers to deflect incoming traffic. **b.** As a result, inbound traffic is routed to hubs in the secondary PoP. **3.** When the primary zone SLA is recovered: **a.** The spoke will wait the duration of the predefined `hold-down-time` in the SD-WAN service rule to use the preferable route map again to advertise routes with the in SLA community to hubs in the primary PoP. **b.** As a result, inbound traffic will be routed back to hubs in the primary PoP.

<!-- page 1500 -->

### Neighbor group configuration

By configuring the neighbor group for spokes under the hub's SD-WAN neighbor configuration, if all paths from the hub to external peers are detected as out of SLA, then the hub will use the default route map to deny external routes to spokes that belong to this neighbor group defined on the hub. As a result, spokes will skip that specific hub and connect to external peers from other hubs.

This allows spokes to only measure overlay quality to each hub, and hubs to manage health checks to services by external peers. This significantly decreases the number of health check probes directly from the spoke to services and decreases the overall complexity. The complexity is further simplified by using multiple VRFs or segmentation where each spoke needs to send health check probes.

### Example

This example configuration contains the following components:

- Two PoPs:

- The primary PoP has two hubs (Hub-1 and Hub-2).

- The secondary PoP has one hub (Hub-3).

- Spoke-1 has six overlays, with two overlay connections to each hub.

- Spoke-1 has three BGP neighbors, with one BGP neighbor for each hub.

- All BGP neighbors are established on loopback IPs.

- Each hub has two paths to external peers.

<!-- page 1501 -->

Normally, outbound and inbound traffic go through hubs in the primary PoP. If the number of in SLA overlays to the primary PoP is less than the `minimum-sla-meet-members` (set to 2 in this example), bi-directional traffic needs to be switched to hubs in the secondary PoP. But when the primary PoP recovers and the `minimum-sla-meet-members` is met again, bi-directional traffic is forced back to hubs in the primary PoP after the predefined `hold-down-time` duration.

The hubs do not require SD-WAN configurations to the spokes. However, they use SD-WAN for connections to external peer routers.

### Configuring the FortiGates

The following configurations highlight important routing and SD-WAN settings that must be configured on the spoke and the hubs. It is assumed that other configurations such as underlays, IPsec VPN overlays, loopbacks, static routes, and so on are already configured.

**To configure Spoke-1:**

**1.** Create the primary (PoP1) and secondary (PoP2) zones, and set the `minimum-sla-meet-members` to `2` on PoP1:

```
config system sdwan
    set status enable
    config zone
        edit "virtual-wan-link"
        next
        edit "PoP1"
            set minimum-sla-meet-members 2
        next
        edit "PoP2"
        next
    end
end
```

**2.** Add the overlay members to each zone. Four overlays are defined for PoP1, and two overlays are defined for PoP2:

```
config system sdwan
    config members
        edit 1
            set interface "H1_T11"
            set zone "PoP1"
        next
        edit 2
            set interface "H1_T22"
            set zone "PoP1"
        next
        edit 3
            set interface "H2_T11"
            set zone "PoP1"
        next
        edit 4
            set interface "H2_T22"
            set zone "PoP1"
        next
        edit 5
            set interface "H3_T11"
            set zone "PoP2"
        next
        edit 6
            set interface "H3_T22"
            set zone "PoP2"
        next
    end
end
```

<!-- page 1502 -->
**3.** Configure a performance SLA health check to a probe server behind the three hubs:

```
config system sdwan
    config health-check
        edit "Hubs"
            set server "172.31.100.100"
            set source 172.31.0.65
            set members 0
            config sla
                edit 1
                    set link-cost-factor latency
                    set latency-threshold 200
                next
            end
        next
    end
end
```

**4.** Configure the service rule with the following settings: use SLA mode, enable zone mode to steer traffic based on the zone statuses, enable `sla-stickiness`, and use a 30-second hold down so that upon a recovery, existing sessions will remain on the secondary PoP while new sessions will switch back to the primary PoP once the 30-second duration ends:

```
config system sdwan
    config service
        edit 1
            set mode sla
            set zone-mode enable
            set dst "all"
            set src "CORP_LAN"
            set hold-down-time 30
            set sla-stickiness enable
            config sla
                edit "Hubs"
                    set id 1
                next
            end
            set priority-zone "PoP1" "PoP2"
        next
    end
end
```

<!-- page 1503 -->
Since the PoP1 zone is specified before PoP2, PoP1 is regarded as the primary and preferred over the PoP2 zone. **5.** Configure the in_sla and out_sla route maps that define the communities that are advertised to the hub when the zones are in and out of SLA. **a.** Configure the access list:

```
config router access-list
    edit "net10"
        config rule
            edit 1
                set prefix 10.0.3.0 255.255.255.0
            next
        end
    next
end
```

**b.** Configure the route maps:

```
config router route-map
    edit "in_sla"
        config rule
            edit 1
                set match-ip-address "net10"
                set set-community "10:1"
            next
        end
    next
    edit "out_sla"
        config rule
            edit 1
                set match-ip-address "net10"
                set set-community "10:2"
            next
        end
    next
end
```

**6.** Configure the default route map for out of SLA scenarios, preferable route map for in SLA scenarios, and the local network to be advertised:

```
config router bgp
    config neighbor
        edit "172.31.0.1"
            ...
            set route-map-out "out_sla"
            set route-map-out-preferable "in_sla"
            ...
        next
        edit "172.31.0.2"
            ...
            set route-map-out "out_sla"
            set route-map-out-preferable "in_sla"
            ...
        next
        edit "172.31.0.129"
            ...
            set route-map-out "out_sla"
            set route-map-out-preferable "in_sla"
            ...
        next
    end
    config network
        edit 1
            set prefix 10.0.3.0 255.255.255.0
        next
    end
    ...
end
```

<!-- page 1504 -->
**7.** Define SD-WAN neighbors for each hub. The `minimum-sla-meet-members` is configured for the Hub-1 neighbor so that bi-directional traffic goes through Hub-1 as long as the in SLA overlays to Hub-1 are no less than 1. Associate the previously defined service rule to each SD-WAN neighbor:

```
config system sdwan
    config neighbor
        edit "172.31.0.1"
            set member 1 2
            set minimum-sla-meet-members 1
            set service-id 1
        next
        edit "172.31.0.2"
            set member 3 4
            set service-id 1
        next
        edit "172.31.0.129"
            set member 5 6
            set service-id 1
        next
    end
end
```

**To configure the hubs:**

**1.** Configure the SD-WAN zone, members, and health check for the external connections to peer routers. Performance SLA health checks are sent to external servers in order to measure the health of the external connections:

```
config system sdwan
    set status enable
    config zone
        edit "virtual-wan-link"
        next
    end
    config members
        edit 1
            set interface "port4"
        next
        edit 2
            set interface "port5"
        next
    end
    config health-check
        edit "external_peers"
            set server "10.0.1.2"
            set members 1 2
            config sla
                edit 1
                    set link-cost-factor latency
                    set latency-threshold 200
                next
            end
        next
    end
end
```

<!-- page 1505 -->
**2.** Configure the route maps for in and out of SLA scenarios. When out of SLA (one of the external connections is down), external routes are denied to be advertised to the spokes that are part of the neighbor group. **a.** Configure the access list:

```
config router access-list
    edit "net_Lo"
        config rule
            edit 1
                set prefix 172.31.200.200 255.255.255.255
            next
        end
    next
end
```

**b.** Configure the route maps:

```
config router route-map
    edit "in_sla"
        config rule
            edit 1
                set match-ip-address "net_Lo"
            next
        end
    next
    edit "out_sla"
        config rule
            edit 1
                set action deny routes
                set match-ip-address "net_Lo"
            next
        end
    next
end
```

<!-- page 1506 -->
**3.** In the BGP settings, configure the external network prefix to advertise. Then configure the neighbor group and neighbor range for the spokes. Configure the preferable and default route maps to define the behavior when the external connections are in and out of SLA:

```
config router bgp
    ...
    config network
        edit 1
            set prefix 172.31.200.200 255.255.255.255
        next
    end
    config neighbor-group
        edit "EDGE"
            ...
            set route-map-out "out_sla"
            set route-map-out-preferable "in_sla"
            ...
        next
    end
    config neighbor-range
        edit 1
            set prefix 172.31.0.64 255.255.255.192
            set neighbor-group "EDGE"
        next
    end
    ...
end
```

**4.** Configure the SD-WAN neighbor to match the neighbor group that includes spokes as members. Specify that at least one of the external peer connections needs to be up to be considered in SLA:

```
config system sdwan
    config neighbor
        edit "EDGE"
            set member 1 2
            set minimum-sla-meet-members 1
            set health-check "external_peers"
            set sla-id 1
        next
    end
end
```

### Testing and verification

The following tests use diagnostic commands on various FortiGates to verify the connections in the SD-WAN configuration.

<!-- page 1507 -->

**Test case 1: the primary PoP and Hub-1 are in SLA**

**To verify the configuration:**

**1.** Verify the SD-WAN service rules status on Spoke-1. When all six overlays are in SLA on Spoke-1, the primary PoP and primary zone PoP1 are preferred. In particular, the overlay H1_T11 over PoP1 is preferred:

```
Spoke-1 (root) # diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x1c200 use-shortcut-sla use-shortcut sla-stickiness
 Tie break: cfg
  Gen(1), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(sla), sla-compare-order
Hold down time(30) seconds, Hold start at 362646 second, now 362646
  Service role: standalone
  Members(6):
    1: Seq_num(1 H1_T11 PoP1), alive, sla(0x1), gid(0), cfg_order(0), local cost(0), selected
    2: Seq_num(2 H1_T22 PoP1), alive, sla(0x1), gid(0), cfg_order(0), local cost(0), selected
    3: Seq_num(3 H2_T11 PoP1), alive, sla(0x1), gid(0), cfg_order(0), local cost(0), selected
    4: Seq_num(4 H2_T22 PoP1), alive, sla(0x1), gid(0), cfg_order(0), local cost(0), selected
    5: Seq_num(5 H3_T11 PoP2), alive, sla(0x1), gid(0), cfg_order(1), local cost(0), selected
    6: Seq_num(6 H3_T22 PoP2), alive, sla(0x1), gid(0), cfg_order(1), local cost(0), selected
  Src address(1):
        10.0.0.0-10.255.255.255
  Dst address(1):
        0.0.0.0-255.255.255.255
```

**2.** Verify the BGP learned routes on Hub-1. The local route with in SLA community 10:1 is advertised to all hubs. Though, the AS paths on Hub-1 and Hub-2 are shorter than Hub-3:

```
PoP1-Hub1 (root) # get router info bgp network 10.0.3.0/24
VRF 0 BGP routing table entry for 10.0.3.0/24
Paths: (1 available, best #1, table Default-IP-Routing-Table)
  Not advertised to any peer
  Original VRF 0
  Local, (Received from a RR-client)
    172.31.0.65 from 172.31.0.65 (172.31.0.65)
      Origin IGP metric 0, localpref 100, valid, internal, best
      Community: 10:1
      Last update: Mon Jul 17 15:16:57 2023
```

**3.** Send traffic from a host behind Spoke-1 to 172.31.200.200. **4.** Run a sniffer trace on Spoke-1. Traffic leaves and returns on the H1_T11 overlay :

```
Spoke-1 (root) # diagnose sniffer packet any 'host 172.31.200.200' 4
interfaces=[any]
filters=[host 172.31.200.200]
5.098248 port4 in 10.0.3.2 -> 172.31.200.200: icmp: echo request
5.098339 H1_T11 out 10.0.3.2 -> 172.31.200.200: icmp: echo request
5.098618 H1_T11 in 172.31.200.200 -> 10.0.3.2: icmp: echo reply
5.098750 port4 out 172.31.200.200 -> 10.0.3.2: icmp: echo reply
```

**Test case 2: a single SD-WAN member on Hub-1 is out of SLA**

Hub-1 and PoP1 are still preferred in this scenario.

<!-- page 1508 -->

**To verify the configuration:**

**1.** Verify the health check status on Spoke-1. The H1_T11 overlay on Hub-1/PoP1 is out of SLA:

```
Spoke-1 (root) # diagnose sys sdwan health-check
Health Check(Hubs):
Seq(1 H1_T11): state(alive), packet-loss(0.000%) latency(220.214), jitter(0.015), mos(4.104),
bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997) sla_map=0x0
Seq(2 H1_T22): state(alive), packet-loss(0.000%) latency(0.196), jitter(0.014), mos(4.404),
bandwidth-up(999999), bandwidth-dw(999999), bandwidth-bi(1999998) sla_map=0x1
Seq(3 H2_T11): state(alive), packet-loss(0.000%) latency(0.173), jitter(0.008), mos(4.404),
bandwidth-up(999998), bandwidth-dw(999997), bandwidth-bi(1999995) sla_map=0x1
…
```

**2.** Verify the SD-WAN neighbor status. The SD-WAN neighbor still displays Hub-1’s zone status as pass/alive:

```
Spoke-1 (root) # diagnose sys sdwan neighbor
SD-WAN neighbor status: hold-down(disable), hold-down-time(0), hold_boot_time(0)
        Selected role(standalone) last_secondary_select_time/current_time in seconds 0/436439
Neighbor(172.31.0.1): member(1 2)role(standalone)
        Health-check(:0)
                          sla-pass selected alive
Neighbor(172.31.0.2): member(3 4)role(standalone)
        Health-check(:0)
                          sla-pass selected alive
Neighbor(172.31.0.129): member(5 6)role(standalone)
        Health-check(:0)
                          sla-pass selected alive
```

**3.** Verify the SD-WAN service rules status. Spoke-1 steers traffic to the H1_T22 overlay through Hub-1:

```
Spoke-1 (root) # diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x1c200 use-shortcut-sla use-shortcut sla-stickiness
 Tie break: cfg
  Gen(2), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(sla), sla-compare-order
Hold down time(30) seconds, Hold start at 364162 second, now 364162
  Service role: standalone
  Members(6):
    1: Seq_num(2 H1_T22 PoP1), alive, sla(0x1), gid(0), cfg_order(0), local cost(0), selected
    2: Seq_num(3 H2_T11 PoP1), alive, sla(0x1), gid(0), cfg_order(0), local cost(0), selected
    3: Seq_num(4 H2_T22 PoP1), alive, sla(0x1), gid(0), cfg_order(0), local cost(0), selected
    4: Seq_num(5 H3_T11 PoP2), alive, sla(0x1), gid(0), cfg_order(1), local cost(0), selected
    5: Seq_num(6 H3_T22 PoP2), alive, sla(0x1), gid(0), cfg_order(1), local cost(0), selected
    6: Seq_num(1 H1_T11 PoP1), alive, sla(0x0), gid(0), cfg_order(0), local cost(0), selected
  Src address(1):
        10.0.0.0-10.255.255.255
  Dst address(1):
        0.0.0.0-255.255.255.255
```

**4.** Verify the BGP learned routes on Hub-1. The hubs continue to receive community 10:1 from the spoke and continue to route incoming traffic through Hub-1:

```
PoP1-Hub1 (root) # get router info bgp network 10.0.3.0/24
VRF 0 BGP routing table entry for 10.0.3.0/24
Paths: (1 available, best #1, table Default-IP-Routing-Table)
  Not advertised to any peer
  Original VRF 0
  Local, (Received from a RR-client)
    172.31.0.65 from 172.31.0.65 (172.31.0.65)
      Origin IGP metric 0, localpref 100, valid, internal, best
      Community: 10:1
      Last update: Mon Jul 17 15:16:57 2023
```

<!-- page 1509 -->
**5.** Send traffic from a host behind Spoke-1 to 172.31.200.200. **6.** Run a sniffer trace on Spoke-1. Traffic leaves and returns on the H1_T22 overlay:

```
Spoke-1 (root) # diagnose sniffer packet any 'host 172.31.200.200' 4
interfaces=[any]
filters=[host 172.31.200.200]
25.299006 port4 in 10.0.3.2 -> 172.31.200.200: icmp: echo request
25.299080 H1_T22 out 10.0.3.2 -> 172.31.200.200: icmp: echo request
25.299323 H1_T22 in 172.31.200.200 -> 10.0.3.2: icmp: echo reply
25.299349 port4 out 172.31.200.200 -> 10.0.3.2: icmp: echo reply
```

**Test case 3: both SD-WAN members on Hub-1 are out of SLA**

Other in SLA overlays in zone PoP1 though Hub-2 are still preferred over PoP2 in this scenario.

**To verify the configuration:**

**1.** Verify the health check status on Spoke-1. Both H1_T11 and H1_T22 overlays on Hub-1/PoP1 are out of SLA:

```
Spoke-1 (root) # diagnose sys sdwan health-check
Health Check(Hubs):
Seq(1 H1_T11): state(alive), packet-loss(0.000%) latency(220.220), jitter(0.018), mos(4.103),
bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997) sla_map=0x0
Seq(2 H1_T22): state(alive), packet-loss(0.000%) latency(220.174), jitter(0.007), mos(4.104),
bandwidth-up(999999), bandwidth-dw(999999), bandwidth-bi(1999998) sla_map=0x0
Seq(3 H2_T11): state(alive), packet-loss(0.000%) latency(0.184), jitter(0.015), mos(4.404),
bandwidth-up(999998), bandwidth-dw(999997), bandwidth-bi(1999995) sla_map=0x1
Seq(4 H2_T22): state(alive), packet-loss(0.000%) latency(0.171), jitter(0.008), mos(4.404),
bandwidth-up(999999), bandwidth-dw(999999), bandwidth-bi(1999998) sla_map=0x1
Seq(5 H3_T11): state(alive), packet-loss(0.000%) latency(0.173), jitter(0.011), mos(4.404),
bandwidth-up(999999), bandwidth-dw(999999), bandwidth-bi(1999998) sla_map=0x1
Seq(6 H3_T22): state(alive), packet-loss(0.000%) latency(0.179), jitter(0.011), mos(4.404),
bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997) sla_map=0x1
```

**2.** Verify the SD-WAN neighbor status. The SD-WAN neighbor displays Hub-1’s zone status as failed. However, SD-WAN Hub-2 is pass/alive:

```
Spoke-1 (root) # diagnose sys sdwan neighbor
SD-WAN neighbor status: hold-down(disable), hold-down-time(0), hold_boot_time(0)
        Selected role(standalone) last_secondary_select_time/current_time in seconds 0/436535
Neighbor(172.31.0.1): member(1 2)role(standalone)
        Health-check(:0)
                          sla-fail alive
Neighbor(172.31.0.2): member(3 4)role(standalone)
        Health-check(:0)
                          sla-pass selected alive
Neighbor(172.31.0.129): member(5 6)role(standalone)
        Health-check(:0)
                          sla-pass selected alive
```

<!-- page 1510 -->
**3.** Verify the SD-WAN service rules status. Spoke-1 steers traffic to the H2_T11 overlay through Hub-2:

```
Spoke-1 (root) # diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x1c200 use-shortcut-sla use-shortcut sla-stickiness
 Tie break: cfg
  Gen(3), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(sla), sla-compare-order
Hold down time(30) seconds, Hold start at 364489 second, now 364490
  Service role: standalone
  Members(6):
    1: Seq_num(3 H2_T11 PoP1), alive, sla(0x1), gid(0), cfg_order(0), local cost(0), selected
    2: Seq_num(4 H2_T22 PoP1), alive, sla(0x1), gid(0), cfg_order(0), local cost(0), selected
    3: Seq_num(5 H3_T11 PoP2), alive, sla(0x1), gid(0), cfg_order(1), local cost(0), selected
    4: Seq_num(6 H3_T22 PoP2), alive, sla(0x1), gid(0), cfg_order(1), local cost(0), selected
    5: Seq_num(1 H1_T11 PoP1), alive, sla(0x0), gid(0), cfg_order(0), local cost(0), selected
    6: Seq_num(2 H1_T22 PoP1), alive, sla(0x0), gid(0), cfg_order(0), local cost(0), selected
  Src address(1):
        10.0.0.0-10.255.255.255
  Dst address(1):
        0.0.0.0-255.255.255.255
```

**4.** Verify the BGP learned routes on Hub-1 and Hub-2. Hub-2 and Hub-3 continue to receive community 10:1 from Spoke-1, but Hub-1 receives the out of SLA community of 10:2. **a.** On Hub-1:

```
PoP1-Hub1 (root) # get router info bgp network 10.0.3.0/24
VRF 0 BGP routing table entry for 10.0.3.0/24
Paths: (1 available, best #1, table Default-IP-Routing-Table)
  Not advertised to any peer
  Original VRF 0
  Local, (Received from a RR-client)
    172.31.0.65 from 172.31.0.65 (172.31.0.65)
      Origin IGP metric 0, localpref 100, valid, internal, best
      Community: 10:2
      Last update: Mon Jul 17 18:08:58 2023
```

**b.** On Hub-2:

```
PoP1-Hub2 (root) # get router info bgp network 10.0.3.0/24
VRF 0 BGP routing table entry for 10.0.3.0/24
Paths: (1 available, best #1, table Default-IP-Routing-Table)
  Not advertised to any peer
  Original VRF 0
  Local, (Received from a RR-client)
    172.31.0.65 from 172.31.0.65 (172.31.0.65)
      Origin IGP metric 0, localpref 100, valid, internal, best
      Community: 10:1
      Last update: Mon Jul 17 15:31:43 2023
```

**5.** Send traffic from a host behind Spoke-1 to 172.31.200.200. **6.** Run a sniffer trace on Spoke-1. Traffic leaves and returns on the H2_T11 overlay:

<!-- page 1511 -->

```
Spoke-1 (root) # diagnose sniffer packet any 'host 172.31.200.200' 4
interfaces=[any]
filters=[host 172.31.200.200]
13.726009 port4 in 10.0.3.2 -> 172.31.200.200: icmp: echo request
13.726075 H2_T11 out 10.0.3.2 -> 172.31.200.200: icmp: echo request
13.726354 H2_T11 in 172.31.200.200 -> 10.0.3.2: icmp: echo reply
13.726382 port4 out 172.31.200.200 -> 10.0.3.2: icmp: echo reply
```

**Test case 4: three SD-WAN members on PoP1 are out of SLA**

The number of in SLA overlays in zone PoP1 is less than the `minimum-sla-meet-members` in zone PoP1. The SD-WAN service rule for Hub-2 is forcibly marked as `sla(0x0)` or out of SLA.

**To verify the configuration:**

**1.** Verify the health check status on Spoke-1. All three H1_T11, H1_T22, and H2_T11 overlays on PoP1 are out of SLA:

```
Spoke-1 (root) # diagnose sys sdwan health-check
Health Check(Hubs):
Seq(1 H1_T11): state(alive), packet-loss(0.000%) latency(220.219), jitter(0.019), mos(4.103),
bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997) sla_map=0x0
Seq(2 H1_T22): state(alive), packet-loss(0.000%) latency(220.184), jitter(0.008), mos(4.104),
bandwidth-up(999999), bandwidth-dw(999999), bandwidth-bi(1999998) sla_map=0x0
Seq(3 H2_T11): state(alive), packet-loss(0.000%) latency(220.171), jitter(0.009), mos(4.104),
bandwidth-up(999998), bandwidth-dw(999997), bandwidth-bi(1999995) sla_map=0x0
Seq(4 H2_T22): state(alive), packet-loss(0.000%) latency(0.180), jitter(0.013), mos(4.404),
bandwidth-up(999999), bandwidth-dw(999999), bandwidth-bi(1999998) sla_map=0x1
Seq(5 H3_T11): state(alive), packet-loss(0.000%) latency(0.174), jitter(0.014), mos(4.404),
bandwidth-up(999999), bandwidth-dw(999999), bandwidth-bi(1999998) sla_map=0x1
Seq(6 H3_T22): state(alive), packet-loss(0.000%) latency(0.179), jitter(0.015), mos(4.404),
bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997) sla_map=0x1
```

**2.** Verify the SD-WAN neighbor status. The SD-WAN neighbor displays Hub-1 and Hub-2’s zone status as failed:

```
Spoke-1 (root) # diagnose sys sdwan neighbor
SD-WAN neighbor status: hold-down(disable), hold-down-time(0), hold_boot_time(0)
        Selected role(standalone) last_secondary_select_time/current_time in seconds 0/436605
Neighbor(172.31.0.1): member(1 2)role(standalone)
        Health-check(:0)
                          sla-fail alive
Neighbor(172.31.0.2): member(3 4)role(standalone)
        Health-check(:0)
                          sla-fail alive
Neighbor(172.31.0.129): member(5 6)role(standalone)
        Health-check(:0)
                          sla-pass selected alive
```

**3.** Verify the SD-WAN service rules status. Since the minimum SLA members is not met for the primary zone (PoP1), the remaining overlay in PoP1 associated with the SD-WAN service rule is forcibly set to out of SLA. Spoke-1 steers traffic to the H3_T11 overlay through Hub-3:

<!-- page 1512 -->

```
Spoke-1 (root) # diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x1c200 use-shortcut-sla use-shortcut sla-stickiness
 Tie break: cfg
  Gen(6), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(sla), sla-compare-order
Hold down time(30) seconds, Hold start at 365341 second, now 365341
  Service role: standalone
  Members(6):
    1: Seq_num(5 H3_T11 PoP2), alive, sla(0x1), gid(0), cfg_order(1), local cost(0), selected
    2: Seq_num(6 H3_T22 PoP2), alive, sla(0x1), gid(0), cfg_order(1), local cost(0), selected
    3: Seq_num(1 H1_T11 PoP1), alive, sla(0x0), gid(0), cfg_order(0), local cost(0), selected
    4: Seq_num(2 H1_T22 PoP1), alive, sla(0x0), gid(0), cfg_order(0), local cost(0), selected
    5: Seq_num(3 H2_T11 PoP1), alive, sla(0x0), gid(0), cfg_order(0), local cost(0), selected
    6: Seq_num(4 H2_T22 PoP1), alive, sla(0x0), gid(0), cfg_order(0), local cost(0), selected
  Src address(1):
        10.0.0.0-10.255.255.255
  Dst address(1):
        0.0.0.0-255.255.255.255
```

**4.** Verify the BGP learned routes on each hub. Hub-3 continues to receive community 10:1 from Spoke-1, but Hub-1 and Hub-2 receive the out of SLA community of 10:2. **a.** On Hub-1:

```
PoP1-Hub1 (root) # get router info bgp network 10.0.3.0/24
VRF 0 BGP routing table entry for 10.0.3.0/24
Paths: (1 available, best #1, table Default-IP-Routing-Table)
  Not advertised to any peer
  Original VRF 0
  Local, (Received from a RR-client)
    172.31.0.65 from 172.31.0.65 (172.31.0.65)
      Origin IGP metric 0, localpref 100, valid, internal, best
      Community: 10:2
      Last update: Mon Jul 17 18:22:14 2023
```

**b.** On Hub-2:

```
PoP1-Hub2 (root) # get router info bgp network 10.0.3.0/24
VRF 0 BGP routing table entry for 10.0.3.0/24
Paths: (1 available, best #1, table Default-IP-Routing-Table)
  Not advertised to any peer
  Original VRF 0
  Local, (Received from a RR-client)
    172.31.0.65 from 172.31.0.65 (172.31.0.65)
      Origin IGP metric 0, localpref 100, valid, internal, best
      Community: 10:2
      Last update: Mon Jul 17 18:37:53 2023
```

**c.** On Hub-3:

```
PoP2-Hub3 (root) # get router info bgp network 10.0.3.0/24
VRF 0 BGP routing table entry for 10.0.3.0/24
Paths: (1 available, best #1, table Default-IP-Routing-Table)
  Not advertised to any peer
  Original VRF 0
  Local, (Received from a RR-client)
    172.31.0.65 from 172.31.0.65 (172.31.0.65)
      Origin IGP metric 0, localpref 100, valid, internal, best
      Community: 10:1
      Last update: Mon Jul 17 14:39:04 2023
```

<!-- page 1513 -->
**5.** Send traffic from a host behind Spoke-1 to 172.31.200.200. **6.** Run a sniffer trace on Spoke-1. Traffic leaves and returns on the H3_T11 overlay:

```
Spoke-1 (root) # diagnose sniffer packet any 'host 172.31.200.200' 4
interfaces=[any]
filters=[host 172.31.200.200]
38.501449 port4 in 10.0.3.2 -> 172.31.200.200: icmp: echo request
38.501519 H3_T11 out 10.0.3.2 -> 172.31.200.200: icmp: echo request
38.501818 H3_T11 in 172.31.200.200 -> 10.0.3.2: icmp: echo reply
38.501845 port4 out 172.31.200.200 -> 10.0.3.2: icmp: echo reply
```

**Test case 5: an SD-WAN member on PoP1 recovers**

SD-WAN member H2_T11 recovers and brings the number of overlays in SLA back to being above the `minimum-sla-meet-members` threshold in PoP1. After the hold down time duration (30 seconds), in SLA overlays in zone PoP1 are preferred over PoP2 again. With `sla-stickiness` enabled, existing traffic is kept on H3_T11, but new traffic is steered to H2_T11.

**To verify the configuration:**

**1.** Verify the SD-WAN service rules status on Spoke-1. The hold down timer has not yet passed, so H2_T11 is not yet preferred—even though the SLA status is pass/alive:

```
Spoke-1 (root) # diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x1c200 use-shortcut-sla use-shortcut sla-stickiness
 Tie break: cfg
  Gen(16), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(sla), sla-compare-
order
Hold down time(30) seconds, Hold start at 431972 second, now 432000
  Service role: standalone
  Members(6):
    1: Seq_num(5 H3_T11 PoP2), alive, sla(0x1), gid(0), cfg_order(1), local cost(0), selected
    2: Seq_num(6 H3_T22 PoP2), alive, sla(0x1), gid(0), cfg_order(1), local cost(0), selected
    3: Seq_num(1 H1_T11 PoP1), alive, sla(0x0), gid(0), cfg_order(0), local cost(0), selected
    4: Seq_num(2 H1_T22 PoP1), alive, sla(0x0), gid(0), cfg_order(0), local cost(0), selected
    5: Seq_num(3 H2_T11 PoP1), alive, sla(0x1), gid(0), cfg_order(0), local cost(0), selected
    6: Seq_num(4 H2_T22 PoP1), alive, sla(0x1), gid(0), cfg_order(0), local cost(0), selected
```

**2.** Verify the SD-WAN service rules status again after the hold down timer passes. H2_T11 and H2_T22 from PoP1 are now preferred:

<!-- page 1514 -->

```
Spoke-1 (root) # diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x1c200 use-shortcut-sla use-shortcut sla-stickiness
 Tie break: cfg
  Gen(17), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(sla), sla-compare-
order
Hold down time(30) seconds, Hold start at 432003 second, now 432003
  Service role: standalone
  Members(6):
    1: Seq_num(3 H2_T11 PoP1), alive, sla(0x1), gid(0), cfg_order(0), local cost(0), selected
    2: Seq_num(4 H2_T22 PoP1), alive, sla(0x1), gid(0), cfg_order(0), local cost(0), selected
    3: Seq_num(5 H3_T11 PoP2), alive, sla(0x1), gid(0), cfg_order(1), local cost(0), selected
    4: Seq_num(6 H3_T22 PoP2), alive, sla(0x1), gid(0), cfg_order(1), local cost(0), selected
    5: Seq_num(1 H1_T11 PoP1), alive, sla(0x0), gid(0), cfg_order(0), local cost(0), selected
    6: Seq_num(2 H1_T22 PoP1), alive, sla(0x0), gid(0), cfg_order(0), local cost(0), selected
```

**3.** Verify the BGP learned routes on Hub-2, which now receives community 10:1 from Spoke-1:

```
PoP1-Hub2 (root) #
                    get router info bgp network 10.0.3.0/24
VRF 0 BGP routing table entry for 10.0.3.0/24
Paths: (1 available, best #1, table Default-IP-Routing-Table)
  Not advertised to any peer
  Original VRF 0
  Local, (Received from a RR-client)
    172.31.0.65 from 172.31.0.65 (172.31.0.65)
      Origin IGP metric 0, localpref 100, valid, internal, best
      Community: 10:1
      Last update: Tue Jul 18 14:41:32 2023
```

**4.** Send traffic from a host behind Spoke-1 to 172.31.200.200. **5.** Run a sniffer trace on Spoke-1. Because of `sla-stickiness`, the existing traffic is kept on H3_T11:

```
Spoke-1 (root) # diagnose sniffer packet any 'host 172.31.200.200' 4
interfaces=[any]
filters=[host 172.31.200.200]
0.202708 port4 in 10.0.3.2 -> 172.31.200.200: icmp: echo request
0.202724 H3_T11 out 10.0.3.2 -> 172.31.200.200: icmp: echo request
0.202911 H3_T11 in 172.31.200.200 -> 10.0.3.2: icmp: echo reply
0.202934 port4 out 172.31.200.200 -> 10.0.3.2: icmp: echo reply
```

**Test case 6: Hub-1 has an in SLA path to external peers**

Since Hub-1 has an in SLA path to external peers, it will advertise the external route with destination 172.31.200.200/32 to Spoke-1.

**To verify the configuration:**

**1.** Verify the health check status on Hub-1. Note that port4 meets SLA, but port5 does not:

```
PoP1-Hub1 (root) # diagnose sys sdwan health-check
Health Check(external_peers):
Seq(1 port4): state(alive), packet-loss(0.000%) latency(0.161), jitter(0.009), mos(4.404),
bandwidth-up(999999), bandwidth-dw(999999), bandwidth-bi(1999998) sla_map=0x1
Seq(2 port5): state(dead), packet-loss(100.000%) sla_map=0x0
```

<!-- page 1515 -->
**2.** Verify the SD-WAN neighbor status. The `minimum-sla-meet-members` threshold of 1 is still met:

```
PoP1-Hub1 (root) # diagnose sys sdwan neighbor
Neighbor(EDGE): member(1 2)role(standalone)
        Health-check(external_peers:1)
                                        sla-pass selected alive
```

**3.** Verify the BGP learned routes. Hub-1 still advertises the external route to the Spoke-1 BGP neighbor:

```
PoP1-Hub1 (root) # get router info bgp neighbors 172.31.0.65 advertised-routes
VRF 0 BGP table version is 13, local router ID is 172.31.0.1
Status codes: s suppressed, d damped, h history, * valid, > best, i - internal
Origin codes: i - IGP, e - EGP, ? - incomplete
   Network
                           Next Hop
                                         Metric
                                                   LocPrf
                                                           Weight
                                                                   RouteTag Path
*>i172.31.200.200/32
                         172.31.0.1
                                        100
                                                  32768
                                                               0
                                                                          i <-/->
Total number of prefixes 1
```

**Test case 7: all external peers on Hub-1 are out of SLA**

In this case, Hub-1 will now advertise the default route map, which denies the advertisement of the external route. Spoke-1 will now route traffic to the next hub.

**To verify the configuration:**

**1.** Verify the health check status on Hub-1. Note that port4 and port5 do not meet SLA:

```
PoP1-Hub1 (root) # diagnose sys sdwan health-check
Health Check(external_peers):
Seq(1 port4): state(dead), packet-loss(100.000%) sla_map=0x0
Seq(2 port5): state(dead), packet-loss(100.000%) sla_map=0x0
```

**2.** Verify the SD-WAN neighbor status. The `minimum-sla-meet-members` threshold of 1 is not met:

```
PoP1-Hub1 (root) # diagnose sys sdwan neighbor
Neighbor(EDGE): member(1 2)role(standalone)
        Health-check(external_peers:1)
                                        sla-fail dead
```

**3.** Verify the BGP learned routes. Hub-1 does not advertise any external routes to the Spoke-1 BGP neighbor:

```
PoP1-Hub1 (root) # get router info bgp neighbors 172.31.0.65 advertised-routes
% No prefix for neighbor 172.31.0.65
```

## SD-WAN traffic shaping and QoS

Use a traffic shaper in a firewall shaping policy to control traffic flow. You can use it to control maximum and guaranteed bandwidth, or put certain traffic to one of the three different traffic priorities: high, medium, or low.

<!-- page 1516 -->

An advanced shaping policy can classify traffic into 30 groups. Use a shaping profile to define the percentage of the interface bandwidth that is allocated to each group. Each group of traffic is shaped to the assigned speed limit based on the outgoing bandwidth limit configured on the interface.

The shared traffic shapers in this example are applied by the traffic shaping policy, which matches the SD-WAN zone (`virtual-wan-link`) rather than individual members. They therefore apply the same way to overlay members, such as IPsec tunnel interfaces, with no extra interface configuration.

To shape traffic by class on overlay tunnels, or on the underlay interface that carries them, use an egress shaping profile on the interface. See Interface-based traffic shaping on SD-WAN overlays on page 1521.

For more information, see Traffic shaping on page 2047.

### Sample topology

### Sample configuration

This example shows a typical customer usage where the customer's SD-WAN uses the default zone, and has two member: wan1 and wan2, each set to 10Mb/s.

An overview of the procedures to configure SD-WAN traffic shaping and QoS with SD-WAN includes:

**1.** Give HTTP/HTTPS traffic high priority and give FTP low priority so that if there are conflicts, FortiGate will forward HTTP/HTTPS traffic first. **2.** Even though FTP has low priority, configure FortiGate to give it a 1Mb/s guaranteed bandwidth on each SD-WAN member so that if there is no FTP traffic, other traffic can use all the bandwidth. If there is heavy FTP traffic, it can still be guaranteed a 1Mb/s bandwidth. **3.** Traffic going to specific destinations such as a VOIP server uses wan1 to forward, and SD-WAN forwards with an Expedited Forwarding (EF) DSCP tag 101110.

**To configure SD-WAN traffic shaping and QoS with SD-WAN in the GUI:**

**1.** On the FortiGate, add wan1 and wan2 as SD-WAN members, then add a policy and static route. See SD-WAN quick start on page 986. **2.** Add a firewall policy with *Application Control* enabled. See Security on page 989. **3.** Go to *Policy & Objects > Traffic Shaping*, select the *Traffic Shaper* tab, and edit *low-priority*. **a.** Enable *Guaranteed Bandwidth* and set it to *1000* kbps.

<!-- page 1517 -->

**4.** Go to *Policy & Objects > Traffic Shaping*, select the *Traffic Shaping Policy* tab, and click *Create New*. **a.** Name the traffic shaping policy, for example, *HTTP-HTTPS*. **b.** Set the following:

| **Source** | *all* |
|---|---|
| **Destination** | *all* |
| **Service** | *HTTP* and *HTTPS* |
| **Outgoing interface** | *virtual-wan-link* |
| **Shared Shaper** | Enable and set to *high-priority* |
| **Reverse Shaper** | Enable and set to *high-priority* |

**c.** Click *OK*. **5.** Go to *Policy & Objects > Traffic Shaping*, select the *Traffic Shaping Policy* tab, and click *Create New*. **a.** Name the traffic shaping policy, for example, *FTP*. **b.** Set the following:

| **Source** | *all* |
|---|---|
| **Destination** | *all* |
| **Service** | *FTP*, *FTP_GET*, and *FTP_PUT* |
| **Outgoing interface** | *virtual-wan-link* |
| **Shared Shaper** | Enable and set to *low-priority* |
| **Reverse Shaper** | Enable and set to *low-priority* |

**c.** Click *OK* **6.** Go to *Network > SD-WAN*, select the *SD-WAN Rules* tab, and click *Create New*. **a.** Enter a name for the rule, such as *Internet*. **b.** In the *Destination* section, click *Address* and select the VoIP server that you created in the firewall address. **c.** Under *Outgoing Interfaces* select *Manual*. **d.** For *Interface preference* select *wan1*. **e.** Click *OK*. **7.** Use CLI commands to modify DSCP settings. See the DSCP CLI commands below.

**To configure the firewall policy using the CLI:**

```
config firewall policy
    edit 1
        set name "1"
        set srcintf "dmz"
        set dstintf "virtual-wan-link"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set ssl-ssh-profile "certificate-inspection"
        set application-list "default"
        set nat enable
    next
end
```

<!-- page 1518 -->
**To configure the firewall traffic shaper priority using the CLI:**

```
config firewall shaper traffic-shaper
    edit "high-priority"
        set maximum-bandwidth 1048576
        set per-policy enable
    next
    edit "low-priority"
        set guaranteed-bandwidth 1000
        set maximum-bandwidth 1048576
        set priority low
        set per-policy enable
    next
end
```

**To configure the firewall traffic shaping policy using the CLI:**

```
config firewall shaping-policy
    edit 1
        set name "http-https"
        set service "HTTP" "HTTPS"
        set dstintf "virtual-wan-link"
        set traffic-shaper "high-priority"
        set traffic-shaper-reverse "high-priority"
        set srcaddr "all"
        set dstaddr "all"
    next
    edit 2
        set name "FTP"
        set service "FTP" "FTP_GET" "FTP_PUT"
        set dstintf "virtual-wan-link"
        set traffic-shaper "low-priority"
        set traffic-shaper-reverse "low-priority"
        set srcaddr "all"
        set dstaddr "all"
    next
end
```

<!-- page 1519 -->
**To configure SD-WAN members and an SD-WAN rule with DSCP marking using the CLI:**

```
config system sdwan
    set status enable
    config members
        edit 1
            set interface "wan1"
            set gateway 172.16.20.2
        next
        edit 2
            set interface "wan2"
            set gateway 10.100.20.2
        next
    end
    config service
        edit 1
            set name "SIP"
            set priority-members 1
            set dst "voip-server"
            set dscp-forward enable
            set dscp-forward-tag 101110
        next
    end
end
```

If no SD-WAN zone is specified, members are added to the default *virtual-wan-link* zone.

**To use the diagnose command to check if specific traffic is attached to the correct traffic shaper:**

```
# diagnose firewall iprope list 100015
policy index=1 uuid_idx=0 action=accept
flag (0):
shapers: orig=high-priority(2/0/134217728) reply=high-priority(2/0/134217728)
cos_fwd=0
           cos_rev=0
group=00100015 av=00000000 au=00000000 split=00000000
host=0 chk_client_info=0x0 app_list=0 ips_view=0
misc=0 dd_type=0 dd_mode=0
zone(1): 0 -> zone(2): 36 38
source(1): 0.0.0.0-255.255.255.255, uuid_idx=6,
dest(1): 0.0.0.0-255.255.255.255, uuid_idx=6,
service(2):
        [6:0x0:0/(1,65535)->(80,80)] helper:auto
        [6:0x0:0/(1,65535)->(443,443)] helper:auto
policy index=2 uuid_idx=0 action=accept
flag (0):
shapers: orig=low-priority(4/128000/134217728) reply=low-priority(4/128000/134217728)
cos_fwd=0
           cos_rev=0
group=00100015 av=00000000 au=00000000 split=00000000
host=0 chk_client_info=0x0 app_list=0 ips_view=0
misc=0 dd_type=0 dd_mode=0
zone(1): 0 -> zone(2): 36 38
source(1): 0.0.0.0-255.255.255.255, uuid_idx=6,
dest(1): 0.0.0.0-255.255.255.255, uuid_idx=6,
service(3):
        [6:0x0:0/(1,65535)->(21,21)] helper:auto
        [6:0x0:0/(1,65535)->(21,21)] helper:auto
        [6:0x0:0/(1,65535)->(21,21)] helper:auto
```

<!-- page 1520 -->
**To use the diagnose command to check if the correct traffic shaper is applied to the session:**

```
# diagnose sys session list
session info: proto=6 proto_state=01 duration=11 expire=3599 timeout=3600 flags=00000000
sockflag=00000000 sockport=0 av_idx=0 use=5
origin-shaper=low-priority prio=4 guarantee 128000Bps max 1280000Bps traffic 1050Bps drops 0B
reply-shaper=
per_ip_shaper=
class_id=0 shaping_policy_id=2 ha_id=0 policy_dir=0 tunnel=/ helper=ftp vlan_cos=0/255
state=may_dirty npu npd os mif route_preserve
statistic(bytes/packets/allow_err): org=868/15/1 reply=752/10/1 tuples=2
tx speed(Bps/kbps): 76/0 rx speed(Bps/kbps): 66/0
orgin->sink: org pre->post, reply pre->post dev=39->38/38->39 gwy=172.16.200.55/0.0.0.0
hook=post dir=org act=snat 10.1.100.11:58241->172.16.200.55:21(172.16.200.1:58241)
hook=pre dir=reply act=dnat 172.16.200.55:21->172.16.200.1:58241(10.1.100.11:58241)
pos/(before,after) 0/(0,0), 0/(0,0)
misc=0 policy_id=1 auth_info=0 chk_client_info=0 vd=4
serial=0003255f tos=ff/ff app_list=0 app=0 url_cat=0
sdwan_mbr_seq=0 sdwan_service_id=0
rpdb_link_id = 00000000
dd_type=0 dd_mode=0
npu_state=0x100000
npu info: flag=0x00/0x00, offload=0/0, ips_offload=0/0, epid=0/0, ipid=0/0, vlan=0x0000/0x0000
vlifid=0/0, vtag_in=0x0000/0x0000 in_npu=0/0, out_npu=0/0, fwd_en=0/0, qid=0/0
no_ofld_reason:
                 offload-denied helper
total session 1
```

**To use the diagnose command to check the status of a shared traffic shaper:**

```
# diagnose firewall shaper traffic-shaper list
name high-priority
maximum-bandwidth 131072 KB/sec
guaranteed-bandwidth 0 KB/sec
current-bandwidth 0 B/sec
priority 2
tos ff
packets dropped 0
bytes dropped 0
name low-priority
maximum-bandwidth 131072 KB/sec
guaranteed-bandwidth 125 KB/sec
current-bandwidth 0 B/sec
priority 4
tos ff
packets dropped 0
bytes dropped 0
name high-priority
maximum-bandwidth 131072 KB/sec
guaranteed-bandwidth 0 KB/sec
current-bandwidth 0 B/sec
priority 2
policy 1
tos ff
packets dropped 0
bytes dropped 0
name low-priority
maximum-bandwidth 131072 KB/sec
guaranteed-bandwidth 125 KB/sec
current-bandwidth 0 B/sec
priority 4
policy 2
tos ff
packets dropped 0
bytes dropped 0
```

<!-- page 1521 -->
## Interface-based traffic shaping on SD-WAN overlays

Many SD-WAN deployments, especially on branches, send traffic over IPsec overlay tunnels rather than directly over the underlay. Interface-based traffic shaping can guarantee, cap, or prioritize classes of traffic on these overlays. A traffic shaping policy assigns traffic to a class ID. An egress shaping profile then shapes those classes on the interface where it is applied, which can be the overlay tunnel interface, the underlay interface that carries the tunnels, or both.

SD-WAN traffic shaping and QoS on page 1515 shows shared traffic shapers on underlay SD-WAN members. Shared shapers are attached by the shaping policy, so they apply to overlay members without extra configuration. Egress shaping profiles are different: they only shape traffic on the interfaces they are applied to. With overlays, you must choose where to apply them.

### How it works

- The **traffic shaping policy** matches traffic and assigns a class ID. Set its outgoing interface to the SD-WAN zone that contains the overlay members. The policy matches traffic before encryption, so it applies regardless of where the profile is applied.

<!-- page 1522 -->

- The **egress shaping profile** defines the guaranteed and maximum bandwidth of each class, as a percentage of the interface's outbound bandwidth (`outbandwidth`).

- Where you apply the profile determines what is shaped:

| **Applied to** | **Shapes** | **Before or** **after** **encryption** | **Outbound bandwidth means** |
|---|---|---|---|
| Overlay tunnel interface | Traffic in that tunnel only | Before | The tunnel's total bandwidth, not including IPsec overhead |
| Underlay interface (physical, VLAN, or LAG) | All traffic leaving the interface: every tunnel, any direct internet access traffic, and IPsec overhead | After | The bandwidth of the circuit |

The session's class ID sets its traffic class before encryption, so a profile on the underlay shapes the encrypted traffic by class as well.

Profiles can be applied at both levels at the same time. The tunnel profile shapes before encryption and the underlay profile shapes after. This lets you prioritize traffic within each tunnel while also keeping the circuit as a whole within its bandwidth.

### CLI syntax

Define the traffic classes. In the CLI, a class must be defined before it can be used in a shaping profile:

```
config firewall traffic-class
    edit <id>
        set class-name <name>
    next
end
```

| **Parameter** | **Description** | **Values/Default** |
|---|---|---|
| `edit <id>` | Class ID. With NPU offloading enabled on NP7 or NP7Lite (SoC5) models, use 2 to 11. | 2 to 31 |
| `class-name` | Name of the class. | String |

Assign traffic to a class with a traffic shaping policy:

```
  config firewall shaping-policy
     edit <id>
         set srcintf <interface>
         set dstintf <sd-wan_zone>
         set class-id <id>
         set srcaddr <address>
         set dstaddr <address>
         set service <service>
    next
end
```

<!-- page 1523 -->
| **Parameter** | **Description** | **Values/Default** |
|---|---|---|
| `dstintf` | Outgoing interface. Use the SD-WAN zone that contains the overlay members. | Zone or interface name |
| `class-id` | Traffic class assigned to matching traffic. Must exist in the egress shaping profile. | Class ID |

Define the class bandwidths in an egress shaping profile:

```
config firewall shaping-profile
    edit <name>
        set default-class-id <id>
        set npu-offloading {enable | disable}
        config shaping-entries
            edit <id>
                set class-id <id>
                set priority {top | critical | high | medium | low}
                set guaranteed-bandwidth-percentage <percent>
                set maximum-bandwidth-percentage <percent>
            next
        end
    next
end
```

| **Parameter** | **Description** | **Values/Default** |
|---|---|---|
| `default-class-id` | Class used for traffic that no shaping policy assigns to a class. | Class ID |
| `npu-offloading` | Offload shaping to the NP. When disabled, shaping is done by the CPU. See Scope and limitations. | `enable` / `disable`, default `enable` |
| `priority` | Priority of the class when bandwidth is limited. | `top`, `critical`, `high`, `medium`, `low` |
| `guaranteed-` `bandwidth-percentage` | Guaranteed bandwidth for the class, as a percentage of the interface's outbound bandwidth. | 0 to 100 |
| `maximum-bandwidth-` `percentage` | Maximum bandwidth for the class, as a percentage of the interface's outbound bandwidth. | 0 to 100 |

`set intf-shaping-offload enable` under `config system npu` is only required on NP6 platforms. On NP7 and NP7Lite (SoC5) platforms, shaping is done by the NP by default when sessions are offloaded.

Apply the profile to the tunnel interface, the underlay interface, or both:

```
config system interface
    edit <tunnel_or_underlay_interface>
        set outbandwidth <kbps>
        set egress-shaping-profile <name>
    next
end
```

<!-- page 1524 -->
| **Parameter** | **Description** | **Values/Default** |
|---|---|---|
| `outbandwidth` | Outbound bandwidth of the interface, in kbps. On a tunnel interface, this is the bandwidth before encryption. On an underlay interface, this is the bandwidth of the circuit. | kbps, 0 = unlimited |
| `egress-shaping-profile` | Egress shaping profile to apply to traffic leaving this interface. | Profile name |

### Scope and limitations

- **Tunnels are shaped independently.** Each tunnel profile shapes only its own traffic. The FortiGate does not take into account other tunnels, direct internet access traffic, or IPsec overhead on the same underlay. To keep the circuit within its bandwidth, also apply a profile to the underlay interface.

- **One underlay layer.** Only the interface directly beneath the tunnel can shape the tunnel's traffic. For example, with a tunnel over a VLAN over `port1`, apply the profile to the VLAN, not to `port1`.

- **No per-tunnel shaping on the underlay.** A profile on the underlay shapes all tunnels together by class. It can't give different tunnels on the same underlay different treatment. Use tunnel profiles for that.

- **Changes to the underlay don't affect established NP7 tunnels.** On NP7 and NP7Lite (SoC5) models, changing `outbandwidth` or the egress shaping profile on a physical or VLAN interface doesn't affect IPsec tunnels or sessions that are already established and offloaded. Flush or reinstall the affected IPsec SAs and clear the offloaded sessions to apply the change. See Traffic shaping profiles on page 2060.

- **NP6 platforms.** On NP6 platforms, `set intf-shaping-offload enable` under `config system npu` is required for NP-accelerated interface-based traffic shaping. On NP7 and NP7Lite (SoC5) platforms, it is not needed.

- **Class ID range on NP7.** With `npu-offloading enable` on NP7 and NP7Lite (SoC5) models, use class IDs 2 to 11.

- **Peer egress shaping.** You can set `outbandwidth` manually on an IPsec tunnel interface unless `peer-egress-shaping` is enabled in its phase 1. In that case, the bandwidth is learned through IKE and overrides any manual value. See Hub learns egress shaping value from spoke over IKE on page 1217.

- **Dial-up hubs.** For per-child-tunnel shaping on a dial-up hub, see Interface based QoS on individual child tunnels based on speed test results on page 1246.

- **NP7 statistics.** On NP7 models with shaping offloaded (`npu-offloading enable`), shaping works, but `diagnose netlink interface list` does not show per-class statistics for IPsec tunnel interfaces or for the underlay interface carrying them. To see the statistics, set `npu-offloading disable` in the shaping profile. Shaping is then done by the CPU. See Interface-based traffic shaping with NP acceleration on page 2108.

This topic covers IPsec overlay tunnels only. GRE overlays are not covered.

### Example: Shape overlay traffic by class on the underlay VLAN

A branch FortiGate has two IPsec tunnels to the hub, both over VLAN2 on `port1`. Ping, HTTPS, and SSH traffic going to the hub over the overlays is assigned to classes 2, 3, and 4. Other traffic uses default class 5. The

<!-- page 1525 -->

egress shaping profile is applied to VLAN2, so it shapes the encrypted traffic of both tunnels by class.

**Topology**

### Prerequisites

- FortiGate-2601F (NP7) running FortiOS 7.6

- Two IPsec overlay tunnels over VLAN2, members of the SD-WAN zone `SDWAN_HUB1`

- Firewall policy from `port2` to `SDWAN_HUB1`

- Traffic classes 2 to 5 defined (step 1)

### Configuration

**1.** Define the traffic classes. A class must be defined before it can be used in a shaping profile:

```
config firewall traffic-class
    edit 2
        set class-name "PING"
    next
    edit 3
        set class-name "HTTPS"
    next
    edit 4
        set class-name "SSH"
    next
    edit 5
        set class-name "DEFAULT"
    next
end
```

**2.** Configure the egress shaping profile:

```
config firewall shaping-profile
    edit "EGRESS-SHAPER"
        set default-class-id 5
        config shaping-entries
            edit 1
                set class-id 2
                set guaranteed-bandwidth-percentage 10
                set maximum-bandwidth-percentage 100
            next
            edit 2
                set class-id 3
                set guaranteed-bandwidth-percentage 10
                set maximum-bandwidth-percentage 100
            next
            edit 3
                set class-id 4
                set guaranteed-bandwidth-percentage 10
                set maximum-bandwidth-percentage 100
            next
            edit 4
                set class-id 5
                set guaranteed-bandwidth-percentage 5
                set maximum-bandwidth-percentage 100
            next
        end
    next
end
```

<!-- page 1526 -->
`npu-offloading` defaults to `enable`, so no explicit setting is needed. **3.** Configure the traffic shaping policies. The outgoing interface is the overlay zone, not the VLAN:

```
config firewall shaping-policy
    edit 1
        set name "SHAPER-PING"
        set service "PING"
        set srcintf "port2"
        set dstintf "SDWAN_HUB1"
        set class-id 2
        set srcaddr "all"
        set dstaddr "all"
    next
    edit 2
        set name "SHAPER-HTTPS"
        set service "HTTPS"
        set srcintf "port2"
        set dstintf "SDWAN_HUB1"
        set class-id 3
        set srcaddr "all"
        set dstaddr "all"
    next
    edit 3
        set name "SHAPER-SSH"
        set service "SSH"
        set srcintf "port2"
        set dstintf "SDWAN_HUB1"
        set class-id 4
        set srcaddr "all"
        set dstaddr "all"
    next
end
```

**4.** Apply the profile to the underlay VLAN:

```
config system interface
    edit "VLAN2"
        set outbandwidth 1000
        set egress-shaping-profile "EGRESS-SHAPER"
        set interface "port1"
        set vlanid 2
    next
end
```

<!-- page 1527 -->
### Results

Check that the session for ping traffic to the hub is assigned to class 2 by shaping policy 1:

```
# diagnose sys session list
session info: proto=1 proto_state=00 duration=7 expire=56 timeout=0 refresh_dir=both
flags=00000000 socktype=0 sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=2 shaping_policy_id=1 ha_id=0 policy_dir=0 tunnel=/ tun_id=192.0.2.1/0.0.0.0 vlan_
cos=0/255
state=may_dirty npu
...
npu_state=0x000c00 ofld-O ofld-R
npu info: flag=0x82/0x81, offload=9/9, ips_offload=0/0, epid=3891/130, ipid=130/3923,
vlan=0x0000/0x0001
...
```

With `npu-offloading enable` (shown above), the session is offloaded and the NP7 shapes it by class. Per-class statistics are not reported for the VLAN.

To view per-class statistics, set `npu-offloading disable` in the shaping profile, then check the VLAN:

```
  # diagnose netlink interface list VLAN2
  if=VLAN2 family=00 type=1 index=50 mtu=1500 link=0 master=0
  ref=129 state=start present fw_flags=400 flags=up broadcast run multicast
  Qdisc=noqueue hw_addr=00:11:22:33:44:55 broadcast_addr=ff:ff:ff:ff:ff:ff
  egress traffic control:
         bandwidth=1000(kbps) lock_hit=38 default_class=5 n_active_class=4
         class-id=5 allocated-bandwidth=170(kbps) guaranteed-bandwidth=50(kbps)
                         max-bandwidth=1000(kbps) current-bandwidth=43(kbps)
                         priority=high forwarded_bytes=428K
                         dropped_packets=0 dropped_bytes=0
         class-id=3 allocated-bandwidth=100(kbps) guaranteed-bandwidth=100(kbps)
                         max-bandwidth=1000(kbps) current-bandwidth=22(kbps)
                         priority=high forwarded_bytes=168K
                         dropped_packets=0 dropped_bytes=0
         class-id=4 allocated-bandwidth=370(kbps) guaranteed-bandwidth=100(kbps)
                         max-bandwidth=1000(kbps) current-bandwidth=5(kbps)
                         priority=high forwarded_bytes=164K
                         dropped_packets=0 dropped_bytes=0
         class-id=2 allocated-bandwidth=360(kbps) guaranteed-bandwidth=100(kbps)
                         max-bandwidth=1000(kbps) current-bandwidth=7(kbps)
                         priority=high forwarded_bytes=87K
                        dropped_packets=0 dropped_bytes=0
...
```

<!-- page 1528 -->
### Troubleshooting and debugging

- **Check that traffic matches the shaping policy.** In `diagnose sys session list`, the session shows `class_id=<id> shaping_policy_id=<id>`. `diagnose firewall iprope list 100015` lists the shaping policies and their class IDs.

- **Per-class counters stay at zero or don't increase on NP7.** With `npu-offloading enable`, `diagnose` `netlink interface list <interface>` does not update the per-class statistics for IPsec tunnel interfaces or the underlay carrying them. Shaping still works. Set `npu-offloading disable` in the shaping profile to view the statistics, keeping in mind that shaping then uses the CPU.

- **Session not offloaded.** `ofld_fail_reason(kernel, drv): ... shaper_fail(16)` in the session output means the session wasn't offloaded because of the shaper. This is expected with `npu-offloading` `disable`.
