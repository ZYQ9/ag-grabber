---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "System Settings"
title: "Network"
pages: [1166, 1183]
---

# Network

<!-- page 1166 -->

The network settings are used to configure ports for the FortiManager unit. You should also specify what port and methods that an administrators can use to access the FortiManager unit. If required, static routes can be configured.

The default port for FortiManager units is port 1. It can be used to configure one IP address for the FortiManager unit, or multiple ports can be configured with multiple IP addresses for improved security.

You can configure administrative access in IPv4 or IPv6 and include settings for HTTPS, HTTP, PING, SSH, SNMP, and Web Service.

FortiManager supports SSHv2.

You can prevent unauthorized access to the GUI by creating administrator accounts with trusted hosts. With trusted hosts configured, the administrator can only log in to the GUI when working on a computer with the trusted host as defined in the administrator account. For more information, see Trusted hosts on page 1253 and Managing administrator accounts on page 1254.

<!-- page 1167 -->

## Configuring network interfaces

Fortinet devices can be connected to any of the FortiManager unit's interfaces. The DNS servers must be on the networks to which the FortiManager unit connects, and should have two different IP addresses.

If the FortiManager unit is operating as part of an HA cluster, it is recommended to configure interfaces dedicated for the HA connection / synchronization. However, it is possible to use the same interfaces for both HA and device management. The HA interface will have */HA* appended to its name.

The following port configuration is recommended:

- Use port 1 for device log traffic, and disable unneeded services on it, such as SSH.

- Use a second port for administrator access, and enable HTTPS and SSH for this port. Leave other services disabled.

**To configure port 1:**

**1.** Go to *System Settings > Network*. The *Interface* pane displays at the top of the page. **2.** In the *Interface* pane, double-click *Port1*. The *Edit System Interface* pane displays. **3.** Configure the following settings for *port1*, then click *OK* to apply your changes.

| **Option** | **Description** |
|---|---|
| **Name** | Displays the name of the interface. |
| **IP Address/Netmask** | The IP address and netmask associated with this interface. |
| **IPv6 Address** | The IPv6 address associated with this interface. |
| **Administrative Access** | Select the allowed administrative service protocols from: HTTPS, HTTP, PING, SSH, SNMP, and FortiManager Fabric. For information on *FortiManager Fabric*, see Fabric Management on page 1228. |
| **IPv6 Administrative Access** | Select the allowed IPv6 administrative service protocols from: HTTPS, HTTP, PING, SSH, SNMP, and FortiManager Fabric. |
| **Service Access** | Select the Fortinet services that are allowed access on this interface. These include *FortiGate Updates* and *Web Filtering*. Service access is not enabled on any port by default. Specify the *Bind to IP Address:* • The IP address specified in *Bind to IP Address* should be a unique address on the same subnet as the IP address of the interface. This IP address is used for update and rating requests to FortiManager over TCP/443. • FortiManager can only configure one interface with update and rating service using port 443. |
| **Option** | **Description** |
|  | When configuring FortiManager as a local FortiGuard server for FortiGate, you must use the *Bind to IP* addresses for the update and rating services over TCP/443. The *Bind to IP address* does not need to be configured for update services if the default port was not changed to TCP/443. See the FortiGate Admin Guide for more information. When FortiManager is operating in an HA cluster, you can enable service access settings on both the Primary and Secondary FortiManager. The unique *Bind to IP* addresses of both the Primary and Secondary can be configured on managed FortiGate units so that update and/or rating services can continue in the event of HA failover. See the FortiGate Admin Guide for more information. For additional information on using FortiManager as the FortiGuard Distribution Server (FDS), see Configuring devices to use the built-in FDS on page 1080 and Settings on page 1062. |

> When configuring FortiManager as a local FortiGuard server for FortiGate, you must use the *Bind to IP* addresses for the update and rating services over TCP/443. The *Bind to IP address* does not need to be configured for update services if the default port was not changed to TCP/443. See the FortiGate Admin Guide for more information.

> When FortiManager is operating in an HA cluster, you can enable service access settings on both the Primary and Secondary FortiManager. The unique *Bind to IP* addresses of both the Primary and Secondary can be configured on managed FortiGate units so that update and/or rating services can continue in the event of HA failover. See the FortiGate Admin Guide for more information.

| **Status** | Select *Enable* or *Disable*. |
|---|---|

<!-- page 1168 -->

**4.** Configure the DNS settings, and click *Apply*.

| **Option** | **Description** |
|---|---|
| **Primary DNS Server** | The primary DNS server IP address. |
| **Secondary DNS Server** | The secondary DNS server IP address. |

**To configure additional ports:**

**1.** Go to *System Settings > Network*. The *Interface* pane is displayed at the top of the page. **2.** In the *Interface* pane, double-click on a port, right-click on a port then select *Edit* from the pop-up menu, or select a port then click *Edit* in the toolbar. The *Edit System Interface* pane displays. **3.** Configure the settings as required. **4.** Click *OK* to apply your changes.

The port name, default gateway, and DNS servers cannot be changed from the *Edit System Interface* pane. The port can be given an alias if needed.

<!-- page 1169 -->

## Disabling ports

Ports can be disabled to prevent them from accepting network traffic

**To disable a port:**

**1.** Go to *System Settings > Network*. **2.** Double-click a port, right-click a port then select *Edit* from the pop-up menu, or select a port then click *Edit* in the toolbar. The *Edit System Interface* pane displays. **3.** Toggle *Status* to disable. **4.** Click *OK* to disable the port.

## Changing administrative access

Administrative access defines the protocols that can be used to connect to the FortiManager through an interface. The available options are: HTTPS, HTTP, PING, SSH, SNMP, Web Service, and FortiManager Fabric.

**To change administrative access:**

**1.** Go to *System Settings > Network* and click *All Interfaces*. **2.** Double-click a port, right-click a port then select *Edit* from the pop-up menu, or select a port then click *Edit* in the toolbar. The *Edit System Interface* pane displays. **3.** Select one or more access protocols for the interface for *Administrative Access* and *IPv6 Administrator* *Access*, as required. **4.** Click *OK* to apply your changes.

The following access protocols are available on FortiManager:

| **Protocol** | **Description when access is enabled** |
|---|---|
| **HTTPS** `https` | Allows secure HTTPS connections to the FortiManager GUI through this interface. |
| **HTTP** `http` | Allows HTTP connections to the FortiManager GUI through this interface. |
| **PING** `ping` | The interface responds to pings. Use this setting to verify your installation and for testing. |
| **SSH** `ssh` | Allows SSH access through the interface. |
| **SNMP** `snmp` | Allows a remote SNMP manager to request SNMP information by connecting to this interface. |
| **Protocol** | **Description when access is enabled** |
| **FortiManager Fabric** `fabric` | Allows FortiManager Fabric access through the interface. This access must be enabled in order for the FortiManager to join a Fabric of FortiManager as either a member or supervisor. See Fabric Management on page 1228. |

<!-- page 1170 -->

## Static routes

Static routes can be managed from the routing tables for IPv4 and IPv6 routes. The routing tables can be accessed by going to *System Settings > Network*.

**To add a static route:**

**1.** From the network routing table, click *Create New* in the toolbar. The *Create New Network Route* pane displays. **2.** Select the *IP Type* as either IPv4 or IPv6. **3.** Enter the destination IP address and netmask, or IPv6 prefix, and gateway in the requisite fields. **4.** Select the network interface that connects to the gateway from the dropdown list. Ports, aggregate links, and VLANs are available. **5.** Click *OK* to create the new static route.

**To edit a static route:**

**1.** From the network routing table: double-click on a route, right-click on a route then select *Edit* from the pop-up menu, or select a route then click *Edit* in the toolbar. The *Edit Network Route* pane opens. **2.** Edit the configuration as required. The route ID cannot be changed. **3.** Click *OK* to apply your changes.

**To delete a static route or routes:**

**1.** From the network routing table, right-click on a route then select *Delete* from the pop-up menu, or select a route or routes then click *Delete* in the toolbar. **2.** Click *OK* in the confirmation dialog box to delete the selected route or routes.

## Packet capture

Packets can be captured on configured interfaces by going to *System > Network > Packet Capture*.

The following information is available:

| **Column** | **Description** |
|---|---|
| **Interface** | The name of the configured interface for which packets can be captured. For information on configuring an interface, see Configuring network interfaces on page 1167. |
| **Column** | **Description** |
| **Filter Criteria** | The values used to filter the packet. |
| **# Packets** | The number of packets. |
| **Maximum Packet Count** | The maximum number of packets that can be captured on a sniffer. |
| **Progress** | The status of the packet capture process. |
| **Actions** | Allows you to start and stop the capturing process, and download the most recently captured packets. |

<!-- page 1171 -->

To start capturing packets on an interface, select the *Start capturing* button in the *Actions* column for that interface. The *Progress* column changes to *Running*, and the *Stop capturing* and *Download* buttons become available in the *Actions* column.

**To add a packet sniffer:**

**1.** From the *Packet Capture* table, click *Create New*. The *Create New Sniffer* pane displays. **2.** Configure the following options:

| **Option** | **Description** |
|---|---|
| **Interface** | The interface name (non-changeable). |
| **Max. Packets to Save** | Enter the maximum number of packets to capture, between 1-10000. The default is 4000 packets. |
| **Include IPv6 Packets** | Select to include IPv6 packets when capturing packets. |
| **Include Non-IP Packets** | Select to include non-IP packets when capturing packets. |
| **Enable Filters** | You can filter the packet by *Host(s)*, *Port(s)*, *VLAN(s)*, and *Protocol*. |

**3.** Click *OK*.

**To download captured packets:**

**1.** In the *Actions* column, click *Download* for the interface whose captured packets you want to download. If no packets have been captured for that interface, click *Start capturing*. **2.** When prompted, save the packet file (*sniffer_[interface].pcap*) to your management computer. The file can then be opened using packet analyzer software.

**To edit a packet sniffer:**

**1.** From the *Packet Capture* table, click *Edit*. The *Edit Sniffer* pane displays. **2.** Configure the packet sniffer options **3.** Click *OK*.

<!-- page 1172 -->

## Aggregate links

Link aggregation enables you to bind two or more physical interfaces together to form an aggregated (combined) link. This new link has the bandwidth of all the links combined. If a link in the group fails, traffic is transferred automatically to the remaining interfaces.

**To configure aggregate links:**

**1.** Go to *System Settings > Network*. **2.** In the *Interface* toolbar, click *Create New*. The *Create New Interface* pane displays. **3.** In the *Name* field, enter a name for the interface. **4.** In the *Type* field, select *Aggregate*. **5.** In the *Members* field, select the ports you want to include in the aggregate. **6.** In the *IP Address/Netmask* field, enter the IP address for the aggregate link. **7.** In the *Administrative Access* field, select the access protocol. **8.** In the *IPv6 Administrative Access* area, select the access protocol. **9.** Set the *LACP Speed* to *Slow* or *Fast*. **10.** In the *Minimum Links Up* field, enter the number of aggregated ports that must be up.

You must enter a minimum value of *2* for the aggregate links to work.

**11.** Set *Minimum Links Down* to *Operational* or *Administrative*. **12.** In the *Links up Delay*, set the number of milliseconds to wait before considering the link is up. **13.** Click *OK*.

**To enable the interface with the GUI:**

**1.** Go to *System Settings > Network*. **2.** In the *Interface* pane, double-click the aggregate interface to edit. The *Edit System Interface* pane displays. **3.** Set the *Status* to *Enable*.

**To enable the interface with the CLI:**

```
# config system interface
(interface)# edit Aggregation1
(Aggregation1)# set status up
(Aggregation1)# end
```

## VLAN interfaces

You can configure a VLAN interface in FortiManager by going to *System Settings > Network.*

<!-- page 1173 -->

**To configure a VLAN interface:**

**1.** Go to *System Settings > Network*. **2.** In the *Interface* toolbar, click *Create New*. The *Create New Network Interface* pane displays. **3.** In the *Name* field, enter a name for the VLAN. **4.** In the *Type* field, select *VLAN*. **5.** In the *VLAN ID* field, enter a VLAN ID. You can use a range between 1 and 4094. **6.** In the *Interface* field, select the interface to which the VLAN will be bound. **7.** In the *Protocol* field, select either *IEEE 802.1Q.* or *IEEE 802.1AD.* **8.** In the *IP Address/Netmask* field, enter the IP address for the VLAN. **9.** Optionally, add an *IPv6 Address*. **10.** In the *Administrative Access* field, select the access protocol. **11.** Optionally, configure the *IPv6 Administrative Access*. **12.** In the *Service Access* field, select which services can be accessed in this VLAN. **13.** In the *Status* field, select the VLAN status. **14.** Click *OK*. **15.** If required, you can create a static route with the VLAN interface. See Static routes on page 1170.

## SNMP

Enable the SNMP agent on the FortiManager device so it can send traps to and receive queries from the computer that is designated as its SNMP manager. This allows for monitoring the FortiManager with an SNMP manager.

SNMP has two parts - the SNMP agent that is sending traps, and the SNMP manager that monitors those traps. The SNMP communities on monitored FortiGate devices are hard coded and configured by the FortiManager system - they are not user configurable.

The FortiManager SNMP implementation is read-only — SNMP v1, v2c, and v3 compliant SNMP manager applications, such as those on your local computer, have read-only access to FortiManager system information and can receive FortiManager system traps.

### SNMP agent

The SNMP agent sends SNMP traps originating on the FortiManager system to an external monitoring SNMP manager defined in a SNMP community. Typically an SNMP manager is an application on a local computer that can read the SNMP traps and generate reports or graphs from them.

The SNMP manager can monitor the FortiManager system to determine if it is operating properly, or if there are any critical events occurring. The description, location, and contact information for this FortiManager system will be part of the information an SNMP manager will have — this information is useful if the SNMP manager is monitoring many devices, and it will enable faster responses when the FortiManager system requires attention.

<!-- page 1174 -->

Go to *System Settings > Network* and scroll to the *SNMP* section to configure the SNMP agent.

The following information and options are available:

| **SNMP Agent** | Select to enable the SNMP agent. When this is enabled, it sends FortiManager SNMP traps. |
|---|---|

| **Description** | Optionally, type a description of this FortiManager system to help uniquely identify this unit. |
|---|---|
| **Location** | Optionally, type the location of this FortiManager system to help find it in the event it requires attention. |
| **Contact** | Optionally, type the contact information for the person in charge of this FortiManager system. |

| **SNMP v1/2c** | The list of SNMP v1/v2c communities added to the FortiManager configuration. |
|---|---|

| **Create New** | Select *Create New* to add a new SNMP community. If SNMP agent is not selected, this control will not be visible. For more information, see SNMP v1/v2c communities on page 1175. |
|---|---|
| **Edit** | Edit the selected SNMP community. |
| **Delete** | Delete the selected SNMP community or communities. |
| **Community Name** | The name of the SNMP community. |
| **Queries** | The status of SNMP queries for each SNMP community. The enabled icon indicates that at least one query is enabled. The disabled icon indicates that all queries are disabled. |
| **Traps** | The status of SNMP traps for each SNMP community. The enabled icon indicates that at least one trap is enabled. The disabled icon indicates that all traps are disabled. |
| **Enable** | Enable or disable the SNMP community. |

| **SNMP v3** | The list of SNMPv3 users added to the configuration. |
|---|---|

| **Create New** | Select *Create New* to add a new SNMP user. If SNMP agent is not selected, this control will not be visible. For more information, see SNMP v3 users on page 1177. |
|---|---|
| **Edit** | Edit the selected SNMP user. |
| **Delete** | Delete the selected SNMP user or users. |
| **User Name** | The user name for the SNMPv3 user. |
| **Security Level** | The security level assigned to the SNMPv3 user. |
| **Notification Hosts** | The notification host or hosts assigned to the SNMPv3 user. |
| **Queries** | The status of SNMP queries for each SNMP user. The enabled icon indicates queries are enabled. The disabled icon indicates they are disabled. |

<!-- page 1175 -->

### SNMP v1/v2c communities

An SNMP community is a grouping of equipment for network administration purposes. You must configure your FortiManager to belong to at least one SNMP community so that community’s SNMP managers can query the FortiManager system information and receive SNMP traps from it.

These SNMP communities do not refer to the FortiGate devices the FortiManager system is managing.

Each community can have a different configuration for SNMP traps and can be configured to monitor different events. You can add the IP addresses of up to eight hosts to each community. Hosts can receive SNMP device traps and information.

**To create a new SNMP community:**

**1.** Go to *System Settings > Network*. **2.** In the *SNMP* section, ensure the SNMP agent is enabled. **3.** In the *SNMP v1/v2c* section, click *Create New* in the toolbar. The *New SNMP Community* pane displays. **4.** Configure the following options, then click *OK* to create the community.

<!-- page 1176 -->

| **Name** | Enter a name to identify the SNMP community. This name cannot be edited later. |
|---|---|
| **Hosts** | The list of hosts that can use the settings in this SNMP community to monitor the FortiManager system. When you create a new SNMP community, there are no host entries. Select *Add* to create a new entry that broadcasts the SNMP traps and information to the network connected to the specified interface. |

| **IP** **Address/Netmask** | Enter the IP address and netmask of an SNMP manager. By default, the IP address is 0.0.0.0 so that any SNMP manager can use this SNMP community. Hosts configured with a /31 or larger subnet can poll SNMP but will not be sent any SNMP traps. To ensure traps are sent, configure the host with a /32 subnet (for example, `10.1.1.1/32` or `10.1.1.1/255.255.255.255`) |
|---|---|

> Hosts configured with a /31 or larger subnet can poll SNMP but will not be sent any SNMP traps. To ensure traps are sent, configure the host with a /32 subnet (for example, `10.1.1.1/32` or `10.1.1.1/255.255.255.255`)

| **Interface** | Select the interface that connects to the network where this SNMP manager is located from the dropdown list. This must be done if the SNMP manager is on the Internet or behind a router. |
|---|---|
| **Delete** | Click the delete icon to remove this SNMP manager entry. |
| **Add** | Select to add another entry to the Hosts list. Up to eight SNMP manager entries can be added for a single community. |

| **Queries** | Enter the port number (161 by default) the FortiManager system uses to send v1 and v2c queries to the FortiManager in this community. Enable queries for each SNMP version that the FortiManager system uses. |
|---|---|
| **Traps** | Enter the remote port number (162 by default) the FortiManager system uses to send v1 and v2c traps to the FortiManager in this community. Enable traps for each SNMP version that the FortiManager system uses. |
| **SNMP Event** | Enable the events that will cause SNMP traps to be sent to the community. • *Interface IP changed* • *Log disk space low* • *CPU Overuse* • *Memory Low* • *System Restart* • *CPU usage exclude NICE threshold* • *HA Failover* • *RAID Event* (only available for devices that support RAID) • *Power Supply Failed* (only available on supported hardware devices) • *Fan Speed Out of Range* |

<!-- page 1177 -->

> • *Temperature Out of Range* • *Voltage Out of Range* FortiAnalyzer feature set SNMP events: • *High licensed device quota* • *High Licensed Log GB/day* • *Log Alert* • *Log Rate* • *Log Data Rate*

**To edit an SNMP community:**

**1.** Go to *System Settings > Network*. **2.** In the *SNMP v1/v2c* section, double-click a community, right-click a community then select *Edit*, or select a community then click *Edit* in the toolbar. The *Edit SNMP Community* pane displays. **3.** Edit the settings as required, then click *OK* to apply your changes.

**To delete an SNMP community or communities:**

**1.** Go to *System Settings > Network*. **2.** In the *SNMP v1/v2c* section, select the community or communities you need to delete. **3.** Click *Delete* in the toolbar, or right-click and select *Delete*. **4.** Click *OK* in the confirmation dialog box to delete the selected community or communities.

### SNMP v3 users

The FortiManager SNMP v3 implementation includes support for queries, traps, authentication, and privacy. SNMP v3 users can be created, edited, and deleted as required.

**To create a new SNMP user:**

**1.** Go to *System Settings > Network*. **2.** In the *SNMP* section, ensure the SNMP agent is enabled. **3.** In the *SNMP v3* section, click *Create New* in the toolbar. The *New SNMP User* pane displays. **4.** Configure the following options, then click *OK* to create the community.

| **User Name** | The name of the SNMP v3 user. |
|---|---|

<!-- page 1178 -->

| **Security Level** | The security level of the user. Select one of the following: • *No Authentication, No Privacy* • *Authentication, No Privacy*: Select the *Authentication Algorithm* (MD5, SHA, SHA224, SHA256, SHA384, SHA512) and enter the password. • *Authentication, Privacy*: Select the *Authentication Algorithm* (MD5, SHA, SHA224, SHA256, SHA384, SHA512), the *Private Algorithm* (AES, AES256, AES256CISCO, DES), and enter the passwords. |
|---|---|
| **Queries** | Select to enable queries then enter the port number. The default port is 161. |
| **Traps** | Configure the SNMPv3 trap remote port. The default port is 162. |
| **Notification Hosts** | The IP address or addresses of the host. Click the add icon to add multiple IP addresses. |
| **SNMP Event** | Enable the events that will cause SNMP traps to be sent to the SNMP manager. • *Interface IP changed* • *Log disk space low* • *CPU Overuse* • *Memory Low* • *System Restart* • *CPU usage exclude NICE threshold* • *HA Failover* • *RAID Event* (only available for devices that support RAID) • *Power Supply Failed* (only available on supported hardware devices) • *Fan Speed Out of Range* • *Temperature Out of Range* • *Voltage Out of Range* FortiAnalyzer feature set SNMP events: • *High licensed device quota* • *High licensed log GB/day* • *Log Alert* • *Log Rate* • *Log Data Rate* |

**To edit an SNMP user:**

**1.** Go to *System Settings > Network*. **2.** In the *SNMP v3* section, double-click on a user, right-click on a user then select *Edit*, or select a user then click *Edit* in the toolbar. The *Edit SNMP User* pane opens. **3.** Edit the settings as required, then click *OK* to apply your changes.

<!-- page 1179 -->

**To delete an SNMP user or users:**

**1.** Go to *System Settings > Network*. **2.** In the *SNMP v3* section, select the user or users you need to delete. **3.** Click *Delete* in the toolbar, or right-click and select *Delete*. **4.** Click *OK* in the confirmation dialog box to delete the selected user or users.

### SNMP MIBs

The Fortinet and FortiManager MIBs, along with the two RFC MIBs, can be obtained from Customer Service & Support (https://support.fortinet.com). You can download the *FORTINET-FORTIMANAGER-FORTIANALYZER-* *MIB.mib* MIB file in the firmware image file folder. The *FORTINET-CORE-MIB.mib* file is located in the main FortiManager 5.00 file folder.

RFC support for SNMP v3 includes Architecture for SNMP Frameworks (RFC 3411), and partial support of User-based Security Model (RFC 3414).

To be able to communicate with the SNMP agent, you must include all of these MIBs into your SNMP manager. Generally your SNMP manager will be an application on your local computer. Your SNMP manager might already include standard and private MIBs in a compiled database that is ready to use. You must add the Fortinet and FortiManager proprietary MIBs to this database.

| **MIB file name or RFC** | **Description** |
|---|---|
| **FORTINET-CORE-MIB.mib** | The proprietary Fortinet MIB includes all system configuration information and trap information that is common to all Fortinet products. Your SNMP manager requires this information to monitor Fortinet unit configuration settings and receive traps from the Fortinet SNMP agent. |
| **FORTINET-FORTIMANAGER-** **MIB.mib** | The proprietary FortiManager MIB includes system information and trap information for FortiManager units. |
| **RFC-1213 (MIB II)** | The Fortinet SNMP agent supports MIB II groups with the following exceptions. • No support for the EGP group from MIB II (RFC 1213, section 3.11 and 6.10). • Protocol statistics returned for MIB II groups (IP/ICMP/TCP/UDP/etc.) do not accurately capture all Fortinet traffic activity. More accurate information can be obtained from the information reported by the Fortinet MIB. |
| **RFC-2665 (Ethernet-like** **MIB)** | The Fortinet SNMP agent supports Ethernet-like MIB information with the following exception. No support for the dot3Tests and dot3Errors groups. |

### SNMP traps

Fortinet devices share SNMP traps, but each type of device also has traps specific to that device type. For example FortiManager units have FortiManager specific SNMP traps. To receive Fortinet device SNMP traps,

<!-- page 1180 -->

you must load and compile the FORTINET-CORE-MIB into your SNMP manager.

Traps sent include the trap message as well as the unit serial number (fnSysSerial) and host name (sysName). The Trap Message column includes the message that is included with the trap, as well as the SNMP MIB field name to help locate the information about the trap.

| **Event** | **Trap Name** | **Description** |
|---|---|---|
| HA Failover `ha_switch` | fmTrapHASwitch | FortiManager HA cluster has been re-arranged. A new master has been selected and asserted. |
| High Licensed Log GB/day `lic-gbday` | fmTrapLicGbDayThreshold | Indicates that the used log has exceeded the licensed GB/Day. |
| Log Alert `log-alert` | fmTrapLogAlert | Trap is sent when a log based alert has been triggered. Alert description included in trap. |
| CPU usage exclude NICE threshold `cpu-high-` `exclude-nice` | fmTrapCpuThresholdExcludeNice | Indicates that the CPU usage excluding nice processes has exceeded the threshold. This threshold can be set in the CLI using the following commands: `config system snmp sysinfo` `set trap-cpu-high-exclude-nice-` `threshold <percentage value>` `end` |
| High licensed device quota `lic-dev-quota` | fmTrapLicDevQuotaThreshold | Indicates that the used device quota has exceeded the licensed device quota. |
| Log Data Rate `log-data-rate` | fmTrapLogDataRateThreshold | Indicates that the incoming log data rate has exceeded the threshold. The peak data rate is calculated using the peak log rate x 512 bytes (average log size). |
| Log Rate `log-rate` | fmTrapLogRateThreshold | Indicates that the incoming log rate has exceeded the threshold. To determine the peak log rate, use the following CLI command: `get system loglimits` |
| System Restart `sys_reboot` | fmTrapPowerStateChange | Trap is sent when there is a change in the status of the power supply, if present. |
| CPU Overuse `cpu_high` | fnTrapCpuThreshold | Indicates that the CPU usage has exceeded the configured threshold. This threshold can be set in the CLI using the following commands: `config system snmp sysinfo` `set trap-high-cpu-threshold <percentage` `value>` `end` |
| **Event** | **Trap Name** | **Description** |
| Memory Low `mem_low` | fnTrapMemThreshold | Indicates memory usage has exceeded the configured threshold. This threshold can be set in the CLI using the following commands: `config system snmp sysinfo` `set trap-low-memory-threshold` `<percentage value>` `end` |
| Log Disk Space Low `disk_low` | fnTrapLogDiskThreshold | Log disk usage has exceeded the configured threshold. Only available on devices with log disks. |
| Interface IP changed `intf_ip_chg` | fnTrapIpChange | Indicates that the IP address of the specified interface has been changed. The trap message includes the name of the interface, the new IP address and the serial number of the Fortinet unit. You can use this trap to track interface IP address changes for interfaces with dynamic IP addresses set using DHCP or PPPoE. |

<!-- page 1181 -->

### Fortinet & FortiManager MIB fields

The Fortinet MIB contains fields reporting current Fortinet unit status information. The below tables list the names of the MIB fields and describe the status information available for each one. You can view more details about the information available from all Fortinet MIB fields by compiling the `fortinet.3.00.mib` file into your SNMP manager and browsing the Fortinet MIB fields.

**System MIB fields:**

| **MIB field** | **Description** |
|---|---|
| **fnSysSerial** | Fortinet unit serial number. |

**Administrator accounts:**

| **MIB field** | **Description** |
|---|---|
| **fnAdminNumber** | The number of administrators on the Fortinet unit. |
| **MIB field** | **Description** |
| **fnAdminTable** | Table of administrators. |

| fnAdminIndex | Administrator account index number. |
|---|---|
| fnAdminName | The user name of the administrator account. |
| fnAdminAddr | An address of a trusted host or subnet from which this administrator account can be used. |
| fnAdminMask | The netmask for fnAdminAddr. |

<!-- page 1182 -->

**Custom messages:**

| **MIB field** | **Description** |
|---|---|
| **fnMessages** | The number of custom messages on the Fortinet unit. |

**MIB fields and traps**

| **MIB field** | **Description** |
|---|---|
| **fmModel** | A table of all FortiManager models. |
| **fmTrapHASwitch** | The FortiManager HA cluster has been re-arranged. A new primary has been selected and asserted. |

## LLDP transmission and reception

FortiManager supports LLDP transmission and reception.

You can configure LLDP transmission and reception settings for a port using the FortiManager CLI.

**To configure LLDP reception per interface:**

```
config system interface
    edit <port>
        set lldp-reception {enable | disable}
    next
end
```

**To configure LLDP transmission per interface:**

```
  config system interface
     edit <port>
         set lldp-transmission {enable | disable}
    next
end
```

<!-- page 1183 -->
**To view information about LLDP neighbors:**

```
diagnose lldp rx neighbor
```

Print the results in detail or as a summary.

```
diagnose lldp rx neighbor {details | summary}
```

Filter results by ports. For example, show only neighbors of port1 and port2:

```
diagnose lldp rx neighbor {details | summary} port1 port2
```

**To view information about each port with LLDP reception enabled:**

```
diagnose lldp rx port
```

Print the results in detail or as a summary.

```
diagnose lldp rx port {details | summary}
```

Filter results by ports. For example, show only port information for port1 and port2:

```
diagnose lldp rx port {details | summary} port1 port2
```

**To restart the LLDP daemon:**

```
diagnose lldp rx restart
```
