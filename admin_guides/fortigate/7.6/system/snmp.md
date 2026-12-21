---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "System"
title: "SNMP"
pages: [3941, 3970]
---

# SNMP

<!-- page 3941 -->

SNMP enables you to monitor hardware on your network. You can configure the hardware, such as the FortiGate SNMP agent, to report system information and send traps (alarms or event messages) to SNMP managers. SNMP traps alert you to events that happen, such as when a log disk is full or a virus is detected.

The FortiGate SNMP implementation is read-only. SNMP v1/v2c and v3 compliant SNMP managers have read-only access to FortiGate system information through queries, and can receive trap messages from the FortiGate unit. See SNMP Overview for more information.

- Basic configuration on page 3942

- MIB files on page 3945

- Access control for SNMP on page 3946

<!-- page 3942 -->

- Important SNMP traps on page 3948

- SNMP traps and automation-stitch notifications for DIO module on page 3951

- SNMP monitoring for IPsec tunnel egress shaping statistics on page 3954

- SNMP examples on page 3961

## Basic configuration

SNMP configuration has four steps that should be configured in order:

**1.** Configure interface access Before a remote SNMP manager can connect to the FortiGate SNMP agent, you must configure one or more FortiGate interfaces to accept SNMP connections. **2.** Configure the SNMP agent The SNMP agent sends SNMP traps originating on the FortiGate to an external monitoring SNMP manager defined in an SNMP community. The SNMP manager can monitor the FortiGate system to determine if it is operating properly or if any critical events are occurring. The description, location, and contact information for this FortiGate system will be part of the information that the SNMP manager receives. This information is useful if the SNMP manager is monitoring many devices, and enables faster responses when the FortiGate system requires attention. **3.** Configure SNMP v1/v2c communities An SNMP community is a grouping of equipment for network administration purposes. A single device can belong to multiple communities. It is not mandatory if SNMP v3 is configured. You must add an SNMP community to the FortiGate so that the SNMP manager can receive traps and system information. Up to three communities can be added. **4.** Configure SNMP v3 users Authentication is used to ensure the identity of users. Privacy allows for the encryption of SNMP v3 messages to ensure the confidentiality of data. These protocols provide a higher level of security than is available in SNMP v1/v2c, which use community strings for security. Both authentication and privacy are optional.

**To configure SNMP in the GUI:**

**1.** Configure interface access: **a.** Go to *Network > Interfaces* and edit an interface. **b.** In the *Administrative Access* options, enable *SNMP*. **c.** Click *OK*. **2.** Configure the SNMP agent: **a.** Go to *System > SNMP*. **b.** Enable *SNMP Agent* and configure the following:

| **Description** | A description of the agent. |
|---|---|
| **Location** | The location of the FortiGate. |
| **Contact Info** | A contact or administrator for the SNMP agent or FortiGate. |

**c.** Click *Apply*.

<!-- page 3943 -->

**3.** Configure an SNMP v1/v2c community: **a.** Go to *System > SNMP*. **b.** In the *SNMP v1/v2c* table, click *Create New*. **c.** Configure the following:

| **Community Name** | The name of the community. |
|---|---|
| **Hosts** | Enter the *IP Address* and select the *Host Type* for each SNMP manager. |
| **Queries** | Enable or disable v1 and v2c queries, then enter the port numbers that the SNMP managers in this community use for them. |
| **Traps** | Enable or disable v1 and v2c traps, then enter the local and remote port numbers that the SNMP managers in this community use for them. |
| **SNMP Events** | Enable or disable the events that activate traps in this community. |

**d.** Click *OK*. **4.** Configure an SNMP v3 user: **a.** Go to *System > SNMP*. **b.** In the *SNMP v3* table, click *Create New*. **c.** Configure the following:

| **User Name** | The name of the user. |
|---|---|
| **Security Level** | Configure the security level: • *No Authentication*: No authentication or encryption. • *Authentication*: Select the authentication algorithm and password. • *Authentication and Private*: Select both the authentication and encryption algorithms and password. |
| **Hosts** | The *IP Address* for each SNMP manager. |
| **Queries** | Enable or disable queries, then enter the port number that the SNMP managers use for them. |
| **Traps** | Enable or disable traps, then enter the local and remote port numbers that the SNMP managers use for them |
| **SNMP Events** | Enable or disable the events that activate traps. |

**d.** Click *OK*.

**To configure SNMP in the CLI:**

**1.** Configure the Interface access:

```
config system interface
    edit <interface>
        append allowaccess snmp
        config ipv6
            append ip6-allowaccess snmp
        end
    next
end
```

<!-- page 3944 -->
**2.** Configure the SNMP agent:

```
config system snmp sysinfo
    set status enable
    set description <string>
    set contact-info <string>
    set location <string>
end
```

**3.** Configure an SNMP v1/v2c community:

```
config system snmp community
    edit <id>
        set name <string>
        set status {enable | disable}
        config hosts
            edit <host_id>
                set interface-select-method {auto | sdwan | specify}
                set ip <ip/mask>
                set source-ip <class_ip>
                set ha-direct {enable | disable}
                set host-type {any | query | trap}
            next
        end
        set query-v1-port <port_number>
        set query-v1-status {enable | disable}
        set query-v2c-port <port_number>
        set query-v2c-status {enable | disable}
        set trap-v1-lport <port_number>
        set trap-v1-rport <port_number>
        set trap-v1-status {enable | disable}
        set trap-v2c-lport <port_number>
        set trap-v2c-rport <port_number>
        set trap-v2c-status {enable | disable}
        set events <events>
    next
end
```

**4.** Configure an SNMP v3 user:

```
config system snmp user
    edit <user>
        set status {enable | disable}
        set trap-status {enable | disable}
        set trap-lport <port_number>
        set trap-rport <port_number>
        set queries {enable | disable}
        set query-port <port_number>
        set notify-hosts <class_ip> ... <class_ip>
        set source-ip <class_ip>
        set ha-direct {enable | disable}
        set interface-select-method {auto | sdwan | specify}
        set events <events>
        set security-level {no-auth-no-priv | auth-no-priv | auth-priv}
        set auth-proto {md5 | sha | sha224 | sha256 | sha384 | sha512}
        set auth-pwd <password>
        set priv-proto {aes | des | aes256 | aes256cisco}
        set priv-pwd <password>
    next
end
```

<!-- page 3945 -->
See SNMP examples on page 3961 for sample configurations.

## MIB files

The FortiGate SNMP agent supports Fortinet proprietary MIBs, as well as the parts of RFC 2665 and RFC 1213 that apply to FortiGate unit configuration.

Your SNMP manager may already include standard and private MIBs in a compiled database that is ready to use. You must add the Fortinet proprietary MIBs to this database to have access to Fortinet specific information.

| **MIB file or RFC** | **Description** |
|---|---|
| FORTINET-CORE-MIB.mib | The Fortinet core MIB includes all system configuration and trap information that is common to all Fortinet products. Your SNMP manager requires this information to monitor Fortinet device settings and receive traps from the FortiGate SNMP agent. |
| FORTINET-FORTIGATE- MIB.mib | The FortiGate MIB includes all system configuration information and trap information that is specific to FortiGate units. Your SNMP manager requires this information to monitor FortiGate settings and receive traps from the FortiGate SNMP agent. |
| RFC-1213 (MIB II) | The FortiGate SNMP agent supports MIB II groups with the following exceptions: • No support for the EGP group from MIB II (RFC 1213, section 3.11 and 6.10). • Protocol statistics returned for MIB II groups (IP/ICMP/TCP/UDP/etc.) do not accurately capture all Fortinet traffic activity. More accurate information can be obtained from the information reported by the Fortinet MIB. |
| RFC-2665 (Ethernet-like MIB) | The FortiGate SNMP agent supports Ethernet-like MIB information. FortiGate SNMP does not support for the dot3Tests and dot3Errors groups. |

<!-- page 3946 -->

**To download the MIB files:**

**1.** Go to *System > SNMP*. **2.** Click *Download FortiGate MIB File* and save the file to the management computer. **3.** Click *Download Fortinet Core MIB File* and save the file to the management computer.

## Access control for SNMP

Administrators can provide access control to SNMP users and communities based on restricting a MIB view to specific OID subtrees. They can also define access based on the VDOM. This allows multi-tenant FortiGate deployments to provide restricted access per VDOM.

- MIB view access control allows the SNMP clients to query specific OIDs that are filtered by the MIB view settings.

- VDOM access control allows the SNMP clients to query data from specific VDOMs that are filtered by the VDOM settings.

When access control is enabled, the users can only access the information that is allowed by the access control, and all other information is inaccessible. Administrators have granular control, and can easily restrict specific information based on access control.

**To configure MIB views:**

```
config system snmp mib-view
    edit <name>
        set include <OIDs>
        set exclude <OIDs>
    next
end
```

| **Command** | **Description** |
|---|---|
| `include <OIDs>` | Enter the OID subtrees to be included in the view. A maximum of 16 subtrees can be added. |
| `exclude <OIDs>` | Enter the OID subtrees to be excluded in the view. A maximum of 64 subtrees can be added. |

**To configure access control based on MIB views and VDOMs for SNMP users and communities:**

```
config system snmp user
    edit <user>
        set mib-view <view>
        set vdoms <vdoms>
    next
end
config system snmp community
    edit <community>
        set mib-view <view>
        set vdoms <vdoms>
    next
end
```

<!-- page 3947 -->
| **Command** | **Description** |
|---|---|
| `mib-view <view>` | Set the SNMP access control MIB view. |
| `vdoms <vdoms>` | Set the SNMP access control VDOMs. |

### Example

In this example, two MIB views are created and, with VDOMs, used to control access for SNMP users and communities.

**To configure access control for SNMP users and communities:**

**1.** Configure two MIB views:

```
config system snmp mib-view
    edit "view1"
        set include "1.3.6.1.2"
    next
    edit "view2"
        set include "1.3.6.1.2.1"
        set exclude "1.3.6.1.2.1.2.1" "1.3.6.1.2.1.4.31" "1.3.6.1.2.1.1.9.1"
    next
end
```

**2.** Add the MIB view and VDOM restrictions to SNMP users:

```
config system snmp user
    edit "v3user"
        set mib-view "view1"
    next
    edit "v3user1"
        set vdom "vdom1"
    next
    edit "v3user2"
        set mib-view "view1"
        set vdoms "root" "vdom1"
    next
end
```

**3.** Add the MIB view and VDOM restrictions to SNMP communities:

```
config system snmp community
    edit 1
        set name "REGR-SYS"
        set vdoms "vdom1"
    next
    edit 2
        set name "REGR-SYS1"
        set mib-view "view2"
    next
    edit 3
       set name "REGR-SYS2"
       set mib-view "view1"
       set vdoms "root" "vdom1"
    next
end
```

<!-- page 3948 -->
## Important SNMP traps

### Link Down and Link Up traps

This trap is sent when a FortiGate port either goes down or is brought up.

For example, the following traps are generated when the state of port34 is set to down using `set status down`, and then brought up using `set status up`:

```
NET-SNMP version 5.7.3 2019-01-31 14:11:48 10.1.100.1(via UDP: [10.1.100.1]:162->
[10.1.100.11]:162) TRAP, SNMP v1, community REGR-SYS SNMPv2-MIB::snmpTraps Link Down Trap (0)
Uptime: 0:14:44.95 IF-MIB::ifIndex.42 = INTEGER: 42 IF-MIB::ifAdminStatus.42 = INTEGER: down(2)
IF-MIB::ifOperStatus.42 = INTEGER: down(2) FORTINET-CORE-MIB::fnSysSerial.0 = STRING:
FG140P3G15800330 SNMPv2-MIB::sysName.0 = STRING: FortiGate-140D-POE
2019-01-31 14:11:48 <UNKNOWN> [UDP: [10.1.100.1]:162->[10.1.100.11]:162]: DISMAN-EVENT-
MIB::sysUpTimeInstance = Timeticks: (88495) 0:14:44.95 SNMPv2-MIB::snmpTrapOID.0 = OID: IF-
MIB::linkDown IF-MIB::ifIndex.42 = INTEGER: 42 IF-MIB::ifAdminStatus.42 = INTEGER: down(2) IF-
MIB::ifOperStatus.42 = INTEGER: down(2) FORTINET-CORE-MIB::fnSysSerial.0 = STRING:
FG140P3G15800330 SNMPv2-MIB::sysName.0 = STRING: FortiGate-140D-POE 2019-01-31 14:12:01 10.1.100.1
(via UDP: [10.1.100.1]:162->[10.1.100.11]:162) TRAP, SNMP v1, community REGR-SYS SNMPv2-
MIB::snmpTraps Link Up Trap (0) Uptime: 0:14:57.98 IF-MIB::ifIndex.42 = INTEGER: 42 IF-
MIB::ifAdminStatus.42 = INTEGER: up(1) IF-MIB::ifOperStatus.42 = INTEGER: up(1) FORTINET-CORE-
MIB::fnSysSerial.0 = STRING: FG140P3G15800330 SNMPv2-MIB::sysName.0 = STRING: FortiGate-140D-POE
2019-01-31 14:12:01 <UNKNOWN> [UDP: [10.1.100.1]:162->[10.1.100.11]:162]: DISMAN-EVENT-
MIB::sysUpTimeInstance = Timeticks: (89798) 0:14:57.98 SNMPv2-MIB::snmpTrapOID.0 = OID: IF-
MIB::linkUp IF-MIB::ifIndex.42 = INTEGER: 42 IF-MIB::ifAdminStatus.42 = INTEGER: up(1) IF-
MIB::ifOperStatus.42 = INTEGER: up(1) FORTINET-CORE-MIB::fnSysSerial.0 = STRING: FG140P3G15800330
SNMPv2-MIB::sysName.0 = STRING: FortiGate-140D-POE
```

### fgFmTrapIfChange trap

This trap is sent when any changes are detected on the interface. The change can be very simple, such as giving an IPV4 address.

<!-- page 3949 -->

For example, the user has given the IP address of 1.2.3.4/24 to port 1 and the EMS Manager has detected the following trap:

```
DISMAN-EXPRESSION-MIB::sysUpTimeInstance = Timeticks: (7975058) 22:09:10.58 SNMPv2-
MIB::snmpTrapOID.0 = OID: FORTINET-FORTIGATE-MIB::fgFmTrapIfChange FORTINET-CORE-
MIB::fnSysSerial.0 = STRING: FG140P3G15800330 IF-MIB::ifName.45 = STRING: port1 FORTINET-
FORTIGATE-MIB::fgManIfIp.0 = IpAddress: 1.2.3.4 FORTINET-FORTIGATE-MIB::fgManIfMask.0 = IpAddress:
255.255.255.0 FORTINET-FORTIGATE-MIB::fgManIfIp6.0 = STRING: 0:0:0:0:0:0:0:0
```

### entConfigChange trap

The change to the interface in the previous example has also triggered the *ConfChange Trap* which is sent along with the *fgFmTrapIfChange* trap:

```
2018-11-15 09:30:23 FGT_A [UDP: [172.16.200.1]:162->[172.16.200.55]:162]: DISMAN-EXPRESSION-
MIB::sysUpTimeInstance = Timeticks: (8035097) 22:19:10.97 SNMPv2-MIB::snmpTrapOID.0 = OID: ENTITY-
MIB::entConfigChange
```

### fgTrapDeviceNew trap

This trap is triggered when a new device, like a FortiSwitch, is connected to the FortiGate.

For example, the following scenario has given the device a new trap for adding FortiAP on a PoE interface a FortiGate 140D-POE. The trap has important information about the device name, device MAC address, and when it was last seen.

```
2018-11-15 11:17:43 UDP/IPv6: [2000:172:16:200::1]:162 [UDP/IPv6: [2000:172:16:200::1]:162]:
DISMAN-EXPRESSION-MIB::sysUpTimeInstance = Timeticks: (520817) 1:26:48.17 SNMPv2-
MIB::snmpTrapOID.0 = OID: FORTINET-FORTIGATE-MIB::fgTrapDeviceNew FORTINET-CORE-MIB::fnSysSerial.0
= STRING: FG140P3G15800330 SNMPv2-MIB::sysName.0 = STRING: FGT_A IF-MIB::ifIndex.0 = INTEGER: 0
FORTINET-FORTIGATE-MIB::fgVdEntIndex.0 = INTEGER: 0 FORTINET-FORTIGATE-MIB::fgDeviceCreated.0 =
Gauge32: 5 FORTINET-FORTIGATE-MIB::fgDeviceLastSeen.0 = Gauge32: 5 FORTINET-FORTIGATE-
MIB::fgDeviceMacAddress.0 = STRING: 90:6c:ac:f9:97:a0
2018-11-15 11:17:43 FGT_A [UDP: [172.16.200.1]:162->[172.16.200.55]:162]: DISMAN-EXPRESSION-
MIB::sysUpTimeInstance = Timeticks: (520817) 1:26:48.17 SNMPv2-MIB::snmpTrapOID.0 = OID: FORTINET-
FORTIGATE-MIB::fgTrapDeviceNew FORTINET-CORE-MIB::fnSysSerial.0 = STRING: FG140P3G15800330 SNMPv2-
MIB::sysName.0 = STRING: FGT_A IF-MIB::ifIndex.0 = INTEGER: 0 FORTINET-FORTIGATE-
MIB::fgVdEntIndex.0 = INTEGER: 0 FORTINET-FORTIGATE-MIB::fgDeviceCreated.0 = Gauge32: 5 FORTINET-
FORTIGATE-MIB::fgDeviceLastSeen.0 = Gauge32: 5 FORTINET-FORTIGATE-MIB::fgDeviceMacAddress.0 =
STRING: 90:6c:ac:f9:97:a0
```

### fgTrapAvOversize trap

The `fgTrapAvOversize` trap is generated when the antivirus scanner detects an oversized file:

```
019-01-31 13:22:04 10.1.100.1(via UDP: [10.1.100.1]:162->[10.1.100.11]:162) TRAP, SNMP v1,
community REGR-SYS FORTINET-FORTIGATE-MIB::fgt140P Enterprise Specific Trap (602) Uptime: 1 day,
3:41:10.31 FORTINET-CORE-MIB::fnSysSerial.0 = STRING: FG140P3G15800330 SNMPv2-MIB::sysName.0 =
STRING: FortiGate-140D-POE 2019-01-31 13:22:29 <UNKNOWN> [UDP: [10.1.100.1]:162->
[10.1.100.11]:162]: DISMAN-EVENT-MIB::sysUpTimeInstance = Timeticks: (9967031) 1 day, 3:41:10.31
SNMPv2-MIB::snmpTrapOID.0 = OID: FORTINET-FORTIGATE-MIB::fgTrapAvOversize FORTINET-CORE-
MIB::fnSysSerial.0 = STRING: FG140P3G15800330 SNMPv2-MIB::sysName.0 = STRING: FortiGate-140D-POE
```

<!-- page 3950 -->
### BIOS security level trap

SNMP clients can query the BIOS security level of a FortiGate using the OID 1.3.6.1.4.1.12356.101.4.1.38.

### Memory usage traps

Both free memory usage and freeable memory of FortiGate devices can be monitored through the Simple Network Management Protocol (SNMP). SNMP object identifier (OID) entries are available in Fortinet MIB files to show the percentage of free memory usage and freeable memory in an SNMP manager:

- `1.3.6.1.4.1.12356.101.4.1.36 .fgSysFreeMemUsage`

- `1.3.6.1.4.1.12356.101.4.1.37 .fgSysFreeableMemUsage`

The following commands are available to configure memory thresholds to trigger SNMP traps:

```
config system snmp sysinfo
    set trap-free-memory-threshold <integer>
    set trap-freeable-memory-threshold <integer>
end
```

| **Command** | **Description** |
|---|---|
| `trap-free-memory-threshold` `<integer>` | Use an integer from 1 to 100 (default 5) to identify what percentage of free memory usage will trigger an SNMP trap. SNMP traps are sent when the free memory is *lower* than the specified threshold. For example, the free memory threshold is set to 5, and SNMP traps are sent when free memory is lower than 5%. |
| `trap-freeable-memory-` `threshold <integer>` | Use an integer from 1 to 100 (default 60) to identify what percentage of freeable memory will trigger an SNMP trap. SNMP traps are sent when the freeable memory is *higher* than the specified threshold. For example, the freeable memory threshold is set to 60, and SNMP traps are sent when freeable memory is higher than 60%. |

### Example

In this example, the SNMP agent is configured to monitor FortiGate memory and send traps. The `trap-free-memory-threshold` is set to `10`, and the `trap-freeable-memory-threshold` is set to `50`. SNMP traps are triggered for both thresholds because:

The free memory on the FortiGate is 9%, which is lower than the threshold of 10.

- 

- The freeable memory on the FortiGate is 56%, which is higher than the threshold of 50.

<!-- page 3951 -->

**To configure SNMP for monitoring memory usage on FortiGates:**

**1.** Configure the SNMP agent to monitor FortiGate memory usage and freeable memory. In this example, the `trap-free-memory-threshold` is set to `10`, and the `trap-freeable-memory-threshold` is set to `50`.

```
config system snmp sysinfo
    set status enable
    set engine-id <string for local SNMP engine ID>
    set description <string>
    set contact-info <string>
    set location <string>
    set trap-high-cpu-threshold 60
    set trap-free-memory-threshold 10
    set trap-freeable-memory-threshold 50
end
```

**2.** Verify that the SNMP manager can successfully query and receive a response on the current memory status of the FortiGate. In the following example, the free memory on the FortiGate is reported as 9%, and the freeable memory on the FortiGate is reported as 56%.

```
# snmpwalk -v2c -c REGR-SYS 172.16.200.1 1.3.6.1.4.1.12356.101.4.1.36
FORTINET-FORTIGATE-MIB::fgSystemInfo.36.0 = Gauge32: 9
fosqa@pc05:~$ snmpwalk -v2c -c REGR-SYS 172.16.200.1 1.3.6.1.4.1.12356.101.4.1.37
FORTINET-FORTIGATE-MIB::fgSystemInfo.37.0 = Gauge32: 56
```

**3.** Use the SNMP manager to monitor memory usage on the FortiGate. Following is an example of the SNMP trap messages sent when thresholds are surpassed for freeable memory and free memory usage on FortiGates:

```
2023-12-08 19:53:14 172.16.200.1(via UDP: [172.16.200.1]:162->[172.16.200.55]:162) TRAP, SNMP
v1, community REGR-SYS
        FORTINET-FORTIGATE-MIB::fgModel.1001 Enterprise Specific Trap (102) Uptime: 1 day,
9:49:42.35
        FORTINET-CORE-MIB::fnSysSerial.0 = STRING: FG101FTK20006858
                                                                       SNMPv2-MIB::sysName.0
= STRING: FGT_A
                  FORTINET-CORE-MIB::fnGenTrapMsg = STRING: freeable memory percentage is too
high
2023-12-08 19:56:33 <UNKNOWN> [UDP: [172.16.200.1]:162->[172.16.200.55]:162]:
DISMAN-EVENT-MIB::sysUpTimeInstance = Timeticks: (12198187) 1 day, 9:53:01.87
                                                                               SNMPv2-
MIB::snmpTrapOID.0 = OID: FORTINET-CORE-MIB::fnTrapMemThreshold
                                                                     FORTINET-CORE-
MIB::fnSysSerial.0 = STRING: FG101FTK20006858
                                                 SNMPv2-MIB::sysName.0 = STRING: FGT_A
 FORTINET-CORE-MIB::fnGenTrapMsg = STRING: free memory percentage is too low
```

## SNMP traps and automation-stitch notifications for DIO module

FortiGate Rugged 70F and FortiGate Rugged 70F-3G4G include a general purpose input output (GPIO) module, also known as a digital I/O (DIO) module. The module supports SNMP traps and automation-stitch notifications

<!-- page 3952 -->

when DIO module alarm functionality is activated. The DIO module triggers an alarm when it detects a change in any digital input, and the digital output is activated. Notification support depends on previously configured `config system digital-io` and `execute digital-io set-output` settings prior to event notification. See FGR-70G/70F/70F-3G4G GPIO/DIO module on page 117 for more information.

CLI for configuring SNMP traps and automation-stitch notifications is available only on FortiGate Rugged 70G, 70F, and 70F-3G4G devices.

The `config system automation-condition` command includes the following relevant options:

```
config system automation-condition
    edit <name>
        set condition-type input
        set input-state {open|close}
    next
end
```

| **Command** | **Description** |
|---|---|
| `condition-type input` | Configure the type of condition to `input` for the DIO module on the FortiGate 70F series. |
| `input-state {open\|close}` | Configure the input state: • `open`: Input switch is open. • `close`: Input switch is closed. |

The `config system snmp community` command includes the following relevant option:

```
config system snmp community
    edit <id>
        set events dio
    next
end
```

| **Command** | **Description** |
|---|---|
| `events dio` | Configure the SNMP trap event for the DIO module of the FortiGate Rugged 70F series. When enabled, system events are also logged. |

For more information about the DIO module, see the the FortiGate Rugged 70G Series QuickStart Guide, the FortiGate Rugged 70F Series QuickStart Guide, and the Technical Tip: Overview of the Digital Input/Output (DIO) Module in FortiGate Rugged 70F Series community article.

### Example

In this example, a FortiGate Rugged 70F is configured to monitor the open/close status of a cabinet door, and the output is connected to a buzzer. An automation stitch and SNMP trap are also configured.

When the status of the cabinet door changes from open to closed or closed to open, FortiGate triggers the buzzer, automation stitch, and SNMP trap. A system event is also logged when SNMP traps are sent.

<!-- page 3953 -->

Before you configure automation stitches and SNMP traps for DIO module alarms, you must configure the alarms using the `config system digital-io` and `execute digital-io set-output` settings. See FGR-70G/70F/70F-3G4G GPIO/DIO module on page 117 for more information.

**To configure an automation stitch for DIO module alarms:**

**1.** Configure an automation-stitch condition for when the DIO module detects an input state of open: In this example, the condition type is set to `input`, and the input state is set to `open`.

```
config system automation-condition
    edit "Cabinet-Open"
        set description "Cabinet open"
        set condition-type input
        set input-state open
    next
end
```

**2.** Configure an automation-stitch trigger:

```
config system automation-trigger
    edit "DIO-trigger"
        set description "DIO-trigger"
    next
end
```

**3.** Configure a stitch to use the condition to trigger an action, such as an email notification: In this example, the automation stitch uses the previously configured trigger (DIO-trigger) and condition (Cabinet-Open) to trigger an email notification.

```
  config system automation-stitch
     edit "dio"
         set description "DIO-stitch"
         set trigger "DIO-trigger"
         set condition "Cabinet-Open"
         config actions
             edit 1
                 set action "Email Notification"
                 set required enable
             next
         end
    next
end
```

<!-- page 3954 -->
**To configure an SNMP trap for DIO module alarms:**

**1.** Configure a DIO module event in an SNMP community: With `set events dio` configured, SNMP traps are triggered for DIO module alarms.

```
config system snmp community
    edit 1
        set name "DIO_TEST"
        config hosts
            edit 1
                set ip 172.16.200.55 255.255.255.255
            next
        end
        set events dio
    next
end
```

**Results:**

When the cabinet door being monitored by the DIO module opens unexpectedly, it triggers an SNMP event:

It also triggers a system log:

```
9: date=2024-11-18 time=17:26:13 eventtime=1731979573581176380 tz="-0800" logid="0100022907"
type="event" subtype="system" level="notice" vd="root" logdesc="Digital-IO input state change"
connector="input_IN1_REF" mode="default" state="open" msg="The state of IN1_REF terminals has
changed from closed to open"
```

When the cabinet door is opened, it also triggers an email notification as configured by the automation stitch.

## SNMP monitoring for IPsec tunnel egress shaping statistics

The FortiGate now exposes per-tunnel, per-traffic-class egress shaping statistics for IPsec VPN tunnels through SNMP. Administrators can poll the new `fgVpn2TunShapingTable` MIB table to monitor the guaranteed,

<!-- page 3955 -->

maximum, and current bandwidth, transmitted bytes, dropped packets and dropped bytes for each traffic class on each IPsec tunnel.

This is useful in hub-and-spoke deployments where the hub learns the egress shaping bandwidth of each spoke over IKE (`peer-egress-shaping`), and each tunnel can have different bandwidth and shaping requirements. Previously, this information was only available in the CLI using the `diagnose vpn tunnel list` command, so SNMP monitoring software could not collect it. For more information about this mechanism, see Hub learns egress shaping value from spoke over IKE on page 1217.

The new MIB objects are added under `fgVpn.fgVpn2Tables`. No CLI or GUI configuration changes are required.

### MIB objects

The `fgVpn2TunShapingTable` table is indexed by `fgVpn2TunShapingSerial` and `fgVpn2TunShapingClassId`.

| **Object** | **Type** | **Description** |
|---|---|---|
| `fgVpn2TunShapingSerial` | FnIndex | IPsec tunnel serial number (index). |
| `fgVpn2TunShapingClassId` | FnIndex | Traffic class ID (index). |
| `fgVpn2TunShapingProfileName` | DisplayString | Name of the egress shaping profile. |
| `fgVpn2TunShapingClassName` | DisplayString | Name of the traffic class. |
| `fgVpn2TunShapingGuarBw` | Gauge32 | Guaranteed bandwidth of the traffic class (kbps). |
| `fgVpn2TunShapingMaxBw` | Gauge32 | Maximum bandwidth of the traffic class (kbps). |
| `fgVpn2TunShapingCurBw` | Gauge32 | Current bandwidth of the traffic class (kbps). |
| `fgVpn2TunShapingTxBytes` | Counter64 | Bytes forwarded for the traffic class. |
| `fgVpn2TunShapingDropPackets` | Counter64 | Packets dropped for the traffic class. |
| `fgVpn2TunShapingDropBytes` | Counter64 | Bytes dropped for the traffic class. |
| `fgVpn2TunShapingVdom` | DisplayString | VDOM that the tunnel belongs to. |
| `fgVpn2TunShapingTunName` | DisplayString | IPsec tunnel name. |
| `fgVpn2TunShapingTunType` | INTEGER | IPsec tunnel type, for example `dialup(2)`. |
| `fgVpn2TunShapingRemGwyType` | InetAddressType | Address type of the remote gateway, for example `ipv4(1)`. |
| `fgVpn2TunShapingRemGwy` | InetAddress | Remote gateway address. |

This feature adds new OIDs. Make sure that you use the FortiGate SNMP MIB file that matches the FortiOS build.

<!-- page 3956 -->

### Example: Monitoring egress shaping statistics on an IPsec hub

In this example, a hub FortiGate has two dialup spokes. Each spoke sends its egress bandwidth to the hub using `peer-egress-shaping`. The hub applies an egress shaping profile to the tunnel interface, and an SNMP manager retrieves the per-tunnel, per-class statistics.

### Topology

### Configuration steps (CLI)

**To configure the hub:**

**1.** Configure the IPsec phase 1 and phase 2 interfaces, and enable `peer-egress-shaping`:

```
config vpn ipsec phase1-interface
    edit "hub"
        set type dynamic
        set interface "port1"
        set ike-version 2
        set local-gw 172.16.200.4
        set peertype any
        set net-device disable
        set peer-egress-shaping enable
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set dpd on-idle
        set npu-offload disable
        set dhgrp 20 21
        set psksecret <password>
        set dpd-retryinterval 60
    next
end
config vpn ipsec phase2-interface
    edit "hub"
        set phase1name "hub"
        set proposal aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305
        set dhgrp 20 21
    next
end
```

<!-- page 3957 -->
**2.** Configure the traffic classes, shaping policies, and shaping profile:

```
config firewall traffic-class
    edit 2
        set class-name "spoke-1-traffic"
    next
    edit 3
        set class-name "spoke-2-traffic"
    next
end
config firewall shaping-policy
    edit 2
        set service "ALL"
        set schedule "always"
        set srcintf "any"
        set dstintf "any"
        set class-id 2
        set srcaddr "pc4"
        set dstaddr "pc1"
    next
    edit 3
        set service "ALL"
        set schedule "always"
        set srcintf "any"
        set dstintf "any"
        set class-id 3
        set srcaddr "pc4"
        set dstaddr "pc2"
    next
end
config firewall shaping-profile
    edit "VPN-Traffic-Shaping-Profile"
        set npu-offloading disable
        set default-class-id 2
        config shaping-entries
            edit 2
                set class-id 2
                set guaranteed-bandwidth-percentage 20
                set maximum-bandwidth-percentage 20
            next
            edit 3
                set class-id 3
                set guaranteed-bandwidth-percentage 30
                set maximum-bandwidth-percentage 30
            next
        end
    next
end
```

<!-- page 3958 -->
**3.** Apply the shaping profile to the IPsec tunnel interface:

```
config system interface
    edit "hub"
        set vdom "root"
        set type tunnel
        set egress-shaping-profile "VPN-Traffic-Shaping-Profile"
        set snmp-index 38
        set interface "port1"
    next
end
```

Do not configure `set outbound` on the IPsec tunnel interface. Otherwise, the `peer-egress-shaping` value sent by the spoke does not take effect.

**To configure a spoke:**

**1.** Configure the IPsec phase 1 and phase 2 interfaces. Set `peer-egress-shaping-value` to the bandwidth in kbps to send to the hub:

```
config vpn ipsec phase1-interface
    edit "spoke"
        set interface "port3"
        set ike-version 2
        set peertype any
        set net-device disable
        set peer-egress-shaping enable
        set peer-egress-shaping-value 100000
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set dpd disable
        set npu-offload disable
        set dhgrp 20 21
        set remote-gw 173.1.1.1
        set psksecret <password>
    next
end
config vpn ipsec phase2-interface
    edit "spoke"
        set phase1name "spoke"
        set proposal aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305
        set dhgrp 20 21
    next
end
```

**2.** Repeat the configuration on each additional spoke.

<!-- page 3959 -->

With a spoke bandwidth of 100 Mbps, traffic that matches class 2 is limited to about 20 Mbps (100 Mbps x 20%) from the hub to the spoke.

### Results

**To generate test traffic and confirm the egress rate:**

**1.** On PC4, send UDP traffic to PC1 at 200 Mbps:

```
$ iperf -u -c 10.1.100.11 -t 3000 -i 3 -l 1200 -b 200M
------------------------------------------------------------
Client connecting to 192.168.5.44, UDP port 5001
Sending 1200 byte datagrams, IPG target: 45.78 us (kalman adjust)
UDP buffer size:
                  208 KByte (default)
------------------------------------------------------------
[  3] local 10.1.100.11 port 34332 connected with 192.168.5.44 port 5001
[ ID] Interval
                     Transfer
                                  Bandwidth
[  3]
       0.0- 3.0 sec
                     75.0 MBytes
                                   210 Mbits/sec
[  3]
       3.0- 6.0 sec
                     75.0 MBytes
                                   210 Mbits/sec
...
```

**2.** On PC1, check the received rate:

```
$ iperf -u -s -i 3
------------------------------------------------------------
Server listening on UDP port 5001
Receiving 1470 byte datagrams
UDP buffer size:
                  208 KByte (default)
------------------------------------------------------------
[  3] local 192.168.5.44 port 5001 connected with 10.1.100.11 port 34332
[ ID] Interval
                     Transfer
                                  Bandwidth
                                                  Jitter
                                                           Lost/Total Datagrams
[  3]
       0.0- 3.0 sec
                     9.21 MBytes
                                  25.8 Mbits/sec
                                                  0.039 ms 57565/65615 (88%)
[  3]
       3.0- 6.0 sec
                     6.99 MBytes
                                  19.5 Mbits/sec
                                                  0.037 ms 59427/65536 (91%)
[  3]
       6.0- 9.0 sec
                     6.99 MBytes
                                  19.5 Mbits/sec
                                                  0.038 ms 59427/65536 (91%)
...
[  3]
       0.0-29.0 sec
                     69.2 MBytes
                                  20.0 Mbits/sec
                                                 15.677 ms 567657/628144 (90%)
```

PC1 receives traffic at about 20 Mbits/sec, which matches the 20% guaranteed and maximum bandwidth configured for class 2.

**To verify the shaping statistics on the hub in the CLI:**

```
# diagnose vpn tunnel list
...
egress traffic control:
        bandwidth=100000(kbps) lock_hit=0 default_class=2 n_active_class=2
        class-id=2
                        allocated-bandwidth=20000(kbps)
                                                               guaranteed-bandwidth=20000(kbps)
                        max-bandwidth=20000(kbps)
                                                       current-bandwidth=20008(kbps)
                        priority=high
                                        forwarded_bytes=94111K
                        dropped_packets=724K
                                                  dropped_bytes=890077K
        class-id=3
                        allocated-bandwidth=30000(kbps)
                                                               guaranteed-bandwidth=30000(kbps)
                        max-bandwidth=30000(kbps)
                                                       current-bandwidth=0(kbps)
                        priority=high
                                        forwarded_bytes=0
                        dropped_packets=0
                                                dropped_bytes=0
...
```

<!-- page 3960 -->
**To retrieve the new MIB objects using snmpwalk:**

```
$ snmpwalk -v2c -c <community> 192.168.5.4 fgVpn2TunShapingTable
FORTINET-FORTIGATE-MIB::fgVpn2TunShapingProfileName.3147.2 = STRING: VPN-Traffic-Shaping-Profile
FORTINET-FORTIGATE-MIB::fgVpn2TunShapingProfileName.3147.3 = STRING: VPN-Traffic-Shaping-Profile
FORTINET-FORTIGATE-MIB::fgVpn2TunShapingClassName.3147.2 = STRING: spoke-1-traffic
FORTINET-FORTIGATE-MIB::fgVpn2TunShapingClassName.3147.3 = STRING: spoke-2-traffic
FORTINET-FORTIGATE-MIB::fgVpn2TunShapingGuarBw.3147.2 = Gauge32: 20000
FORTINET-FORTIGATE-MIB::fgVpn2TunShapingGuarBw.3147.3 = Gauge32: 30000
FORTINET-FORTIGATE-MIB::fgVpn2TunShapingMaxBw.3147.2 = Gauge32: 20000
FORTINET-FORTIGATE-MIB::fgVpn2TunShapingMaxBw.3147.3 = Gauge32: 30000
FORTINET-FORTIGATE-MIB::fgVpn2TunShapingCurBw.3147.2 = Gauge32: 0
FORTINET-FORTIGATE-MIB::fgVpn2TunShapingTxBytes.3147.2 = Counter64: 1092
FORTINET-FORTIGATE-MIB::fgVpn2TunShapingDropPackets.3147.2 = Counter64: 0
FORTINET-FORTIGATE-MIB::fgVpn2TunShapingDropBytes.3147.2 = Counter64: 0
FORTINET-FORTIGATE-MIB::fgVpn2TunShapingVdom.3147.2 = STRING: root
FORTINET-FORTIGATE-MIB::fgVpn2TunShapingTunName.3147.2 = STRING: hub_0
FORTINET-FORTIGATE-MIB::fgVpn2TunShapingTunType.3147.2 = INTEGER: dialup(2)
FORTINET-FORTIGATE-MIB::fgVpn2TunShapingRemGwyType.3147.2 = INTEGER: ipv4(1)
FORTINET-FORTIGATE-MIB::fgVpn2TunShapingRemGwy.3147.2 = Hex-STRING: AC 10 C8 01
...
```

The output is organized by tunnel and traffic class. In each OID, the first number after the object name is the tunnel serial index and the second is the class ID. The remote gateway `AC 10 C8 01` is 172.16.200.1.

### Troubleshooting and debugging

Use the following commands to isolate SNMP, traffic-shaping, and IPsec tunnel issues with this feature.

### Verify SNMP communication

Confirm that the SNMP community string and access settings on the FortiGate are correct, then enable SNMP daemon debugging to confirm that the request for `fgVpn2TunShapingTable` reaches the cache:

```
  # diagnose debug application snmpd -1
  # diagnose debug enable
  snmpd: checking if community "<community>" is valid
  snmpd: checking against community "<community>"
  snmpd: matched community "<community>"
  snmpd: get-next: fgVpn2TunShapingTable -> () -> 3
  snmpd: get-next: fgVpn2TunShapingEntry -> (
  snmpd: vpntun_shaping_cache: try to find key(serial=0, class_id=0) next=1
  snmpd: updating cache: vpntun_shaping_cache (:)
  snmpd: vpntun_shaping_cache: key(serial=0, class_id=0) next=1 found: entry(serial=4, class_id=2)
snmpd: vpntun_shaping_cache: returning => index(serial=4, class_id=2)
) -> 0
```

<!-- page 3961 -->
### Verify the traffic-shaping class match

Check the session table to confirm that the VPN traffic matches the expected `class_id` and `shaping_policy_` `id`:

```
# diagnose sys session list
...
class_id=2 shaping_policy_id=2
...
```

If the class ID is not what you expect, check the `firewall shaping-policy` and `firewall shaping-profile` configuration.

### Verify the IPsec tunnel and the peer-egress-shaping negotiation

Confirm that the IPsec tunnel is up:

```
# diagnose vpn tunnel list name <tunnel-name>
...
status=up
...
```

Check the phase1-interface and phase2-interface configuration on both the hub and the spoke, then enable IKE debugging to confirm that the hub received the spoke's `peer-egress-shaping-value`:

```
# diagnose debug application ike -1
...
ike V=root:0:tospoke:21: received peer egress shaping
ike V=root:0:tospoke:21: peer is FGT
...
ike V=root:0:tospoke:21: processing notify type PEER_EGRESS_SHAPING_VALUE
ike V=root:0:tospoke:21: received peer egress shaping value=100000
...
```

## SNMP examples

This topic includes examples that incorporate several SNMP settings:

- Example 1: SNMP traps for monitoring interface status using SNMP v3 user on page 3962

- Example 2: SNMP traps and query for monitoring DHCP pool using SNMP v3 user on page 3964

- Example 3: Enabling the INDEX extension on page 3966

- Example 4: Ethernet Statistics Group on page 3968

- Example 5: Enabling non-management VDOMs to send queries using SNMP v3 on page 3969

<!-- page 3962 -->

### Example 1: SNMP traps for monitoring interface status using SNMP v3 user

This configuration enables the SNMP manager (172.16.200.55) to receive notifications when a FortiGate port either goes down or is brought up. The SNMP manager can also query the current status of the FortiGate port.

**To configure SNMP for monitoring interface status in the GUI:**

**1.** Configure interface access: **a.** Go to *Network > Interfaces* and edit *port1*. **b.** In the *Administrative Access* options, enable *SNMP*. **c.** Click *OK*. **2.** Configure the SNMP agent: **a.** Go to *System > SNMP*. **b.** Enable *SNMP Agent* and enter the following:

| **Description** | Branch |
|---|---|
| **Location** | Burnaby |
| **Contact Info** | Jane Doe |

**c.** Click *Apply*. **3.** Configure an SNMP v3 user: **a.** Go to *System > SNMP*. **b.** In the *SNMP v3* table, click *Create New*. **c.** Configure the following:

| **User Name** | Interface_Status |
|---|---|
| **Security Level** | Authentication |
| **Authentication Algorithm** | SHA1 |
| **Password** | ******* |
| **Hosts IP Address** | 172.16.200.55 |

**d.** Click *OK*.

**To configure SNMP for monitoring interface status in the CLI:**

**1.** Configure interface access:

```
config system interface
    edit port1
        append allowaccess snmp
    next
end
```

**2.** Configure the SNMP agent:

<!-- page 3963 -->

```
config system snmp sysinfo
    set status enable
    set description Branch
    set contact-info Jane Doe
    set location Burnaby
end
```

**3.** Configure an SNMP v3 user:

```
config system snmp user
    edit "Interface_Status"
        set notify-hosts 172.16.200.55
        set security-level auth-no-priv
        set auth-proto sha
        set auth-pwd ********************
    next
end
```

**Verification**

**1.** Start the packet capture on interface port1 with the filter set to port 162. See Using the packet capture tool on page 970 for more information. **2.** Turn off one of the FortiGate interface statuses to down, in this case, port2. **3.** Save the packet capture.

The SNMP v3 trap is transmitted from port1 to the SNMP manager. Note that `msgAuthenticationParameters` is configured, indicating that authentication is active. The absence of `msgPrivacyParameters` suggests that encryption is not configured. This is further confirmed by `plaintext` in `msgData`. **4.** Verify that the SNMP manager has received the trap. See Important SNMP traps on page 3948 for an example of a trap. **5.** Verify that the SNMP manager can successfully query and receive receive a response on the current status of the FortiGate ports:

<!-- page 3964 -->

```
# snmpwalk -v3 -u Interface_Status
                                    -l authNoPriv -a SHA -A xxxxxxxx 172.16.200.1
1.3.6.1.2.1.2.2.1.8
iso.3.6.1.2.1.2.2.1.8.1 = INTEGER: 1
iso.3.6.1.2.1.2.2.1.8.2 = INTEGER: 2
iso.3.6.1.2.1.2.2.1.8.3 = INTEGER: 1
iso.3.6.1.2.1.2.2.1.8.4 = INTEGER: 1
iso.3.6.1.2.1.2.2.1.8.5 = INTEGER: 1
iso.3.6.1.2.1.2.2.1.8.6 = INTEGER: 1
iso.3.6.1.2.1.2.2.1.8.7 = INTEGER: 1
iso.3.6.1.2.1.2.2.1.8.8 = INTEGER: 1
iso.3.6.1.2.1.2.2.1.8.9 = INTEGER: 1
iso.3.6.1.2.1.2.2.1.8.10 = INTEGER: 1
```

### Example 2: SNMP traps and query for monitoring DHCP pool using SNMP v3 user

This configuration enables the SNMP manager (172.16.200.55) to receive DHCP-related notifications from FortiGate.

The SNMP DHCP event contains three traps and one query.

Traps are sent when:

- DHCP server IP pool usage reaches 90%

- DHCP server detect an IP address that is already in use

- DHCP client receives DHCP NAK

SNMP queries are accepted for DHCP lease usage information (OID = 1.3.6.1.4.1.12356.101.23). The query result is based on the leased out percentage.

**To configure SNMP for monitoring DHCP pool in the GUI:**

**1.** Configure interface access: **a.** Go to *Network > Interfaces* and edit *port1*. **b.** In the *Administrative Access* options, enable *SNMP*. **c.** Click *OK*. **2.** Configure the SNMP agent: **a.** Go to *System > SNMP*. **b.** Enable *SNMP Agent* and enter the following:

| **Description** | Branch |
|---|---|
| **Location** | Burnaby |
| **Contact Info** | Jane Doe |

**c.** Click *Apply*. **3.** Configure an SNMP v3 user: **a.** Go to *System > SNMP*. **b.** In the *SNMP v3* table, click *Create New*.

<!-- page 3965 -->

**c.** Configure the following:

| **User Name** | DHCP_Status |
|---|---|
| **Security Level** | Authentication |
| **Authentication Algorithm** | SHA384 |
| **Password** | ******* |
| **Private** | Enabled |
| **Encryption Algorithm** | AES256 |
| **Password** | ******* |
| **Hosts IP Address** | 172.16.200.55 |

**d.** Click *OK*.

**To configure SNMP for monitoring the DHCP pool in the CLI:**

**1.** Configure interface access:

```
config system interface
    edit port1
        append allowaccess snmp
    next
end
```

**2.** Configure the SNMP agent:

```
config system snmp sysinfo
    set status enable
    set description Branch
    set contact-info Jane Doe
    set location Burnaby
end
```

**3.** Configure an SNMP v3 user:

```
config system snmp user
    edit "DHCP_Status"
        set notify-hosts 172.16.200.55
        set security-level auth-priv
        set auth-proto sha384
        set auth-pwd ********************
        set priv-proto aes256
        set priv-pwd *********************
    next
end
```

<!-- page 3966 -->
**Verification**

**1.** Start the packet capture on interface port1 with the filter set to port 162. See Using the packet capture tool on page 970 for more information. **2.** Overload the DHCP server IP pool. **3.** Save the packet capture.

The SNMP v3 trap is transmitted from port1 to the SNMP manager. Note that both `msgAuthenticationParameters` and `msgPrivacyParameters` are set up, indicating that authentication and encryption are active. This is further confirmed by `encryptedPDU` in `msgData`. **4.** Verify that the SNMP manager has received the trap. See Important SNMP traps on page 3948 for an example of a trap. **5.** Verify that the SNMP manager can successfully query and receive DHCP lease usage information for FortiGate:

```
# snmpwalk -v3 -u DHCP_Status
                               -l authPriv -a SHA384 -A xxxxxxxx -x AES256 -X xxxxxxxx
172.16.200.1 1.3.6.1.4.1.12356.101.23
iso.3.6.1.4.1.12356.101.23.1.1.0 = INTEGER: 6
iso.3.6.1.4.1.12356.101.23.2.1.1.2.1.1 = INTEGER: 0
iso.3.6.1.4.1.12356.101.23.2.1.1.2.1.2 = INTEGER: 0
iso.3.6.1.4.1.12356.101.23.2.1.1.2.1.3 = INTEGER: 0
iso.3.6.1.4.1.12356.101.23.2.1.1.2.1.4 = INTEGER: 0
iso.3.6.1.4.1.12356.101.23.2.1.1.2.1.5 = INTEGER: 0
iso.3.6.1.4.1.12356.101.23.2.1.1.2.1.6 = INTEGER: 100
```

### Example 3: Enabling the INDEX extension

In the following example, the same IP address will be set on different ports in two VDOMs. The ipAddrTable SNMP Tree output will then be reviewed before and after enabling the *append-index* command.

When the `append-index` command is enabled:

- VDOM and interface indexes are appended as the INDEX extension in RFC tables.

- In multi-VDOM mode, duplicated IP addresses in different VDOMs will result in multiple entries in the RFC table. When the `append-index` command is disabled:

- VDOM and interface indexes are not appended in RFC tables.

- In multi-VDOM mode, duplicated IP addresses in different VDOMs will only be presented once in the RFC table.

<!-- page 3967 -->

**To enable the INDEX extension:**

**1.** In two different VDOMs, set the same address on two different ports.

```
config system interface
    edit "port3"
        set vdom "vdom1"
        set ip 10.1.1.1 255.255.255.0
        set type physical
        set snmp-index 5
    next
end
config system interface
    edit "port4"
        set vdom "root"
        set ip 10.1.1.1 255.255.255.0
        set type physical
        set snmp-index 6
    next
end
```

**2.** Configure the SNMP information but do not enable the INDEX extension.

```
config system snmp sysinfo
    set status enable
    set description "REGR-SYS"
end
```

**3.** On your PC, review the ipAddrTable SNMP Tree (OID 1.3.6.1.2.1.4.20). The IP address 10.1.1.1 is only displayed once.

```
snmpwalk -v2c -c REGR-SYS 172.16.200.1 1.3.6.1.2.1.4.20
IP-MIB::ipAdEntAddr.10.1.1.1 = IpAddress: 10.1.1.1
IP-MIB::ipAdEntAddr.10.255.1.1 = IpAddress: 10.255.1.1
IP-MIB::ipAdEntAddr.172.16.200.1 = IpAddress: 172.16.200.1
IP-MIB::ipAdEntAddr.192.168.1.99 = IpAddress: 192.168.1.99
IP-MIB::ipAdEntIfIndex.10.1.1.1 = INTEGER: 5
IP-MIB::ipAdEntIfIndex.10.255.1.1 = INTEGER: 39
IP-MIB::ipAdEntIfIndex.172.16.200.1 = INTEGER: 3
IP-MIB::ipAdEntIfIndex.192.168.1.99 = INTEGER: 2
IP-MIB::ipAdEntNetMask.10.1.1.1 = IpAddress: 255.255.255.0
IP-MIB::ipAdEntNetMask.10.255.1.1 = IpAddress: 255.255.255.0
IP-MIB::ipAdEntNetMask.172.16.200.1 = IpAddress: 255.255.255.0
IP-MIB::ipAdEntNetMask.192.168.1.99 = IpAddress: 255.255.255.0
IP-MIB::ipAdEntBcastAddr.10.1.1.1 = INTEGER: 1
IP-MIB::ipAdEntBcastAddr.10.255.1.1 = INTEGER: 1
IP-MIB::ipAdEntBcastAddr.172.16.200.1 = INTEGER: 1
IP-MIB::ipAdEntBcastAddr.192.168.1.99 = INTEGER: 1
IP-MIB::ipAdEntReasmMaxSize.10.1.1.1 = INTEGER: 65535
IP-MIB::ipAdEntReasmMaxSize.10.255.1.1 = INTEGER: 65535
IP-MIB::ipAdEntReasmMaxSize.172.16.200.1 = INTEGER: 65535
IP-MIB::ipAdEntReasmMaxSize.192.168.1.99 = INTEGER: 65535
```

<!-- page 3968 -->
**4.** Enable the INDEX extension.

```
config system snmp sysinfo
    set status enable
    set description "REGR-SYS"
    set append-index enable
end
```

**5.** Review the ipAddrTable SNMP Tree (OID 1.3.6.1.2.1.4.20) again. The IP address 10.1.1.1 is now displayed twice.

```
snmpwalk -v2c -c REGR-SYS 172.16.200.1 1.3.6.1.2.1.4.20
IP-MIB::ipAdEntAddr.10.1.1.1.1 = IpAddress: 10.1.1.1
IP-MIB::ipAdEntAddr.10.1.1.1.2 = IpAddress: 10.1.1.1
IP-MIB::ipAdEntAddr.10.255.1.1.1 = IpAddress: 10.255.1.1
IP-MIB::ipAdEntAddr.172.16.200.1.2 = IpAddress: 172.16.200.1
IP-MIB::ipAdEntAddr.192.168.1.99.1 = IpAddress: 192.168.1.99
IP-MIB::ipAdEntIfIndex.10.1.1.1.1 = INTEGER: 6
IP-MIB::ipAdEntIfIndex.10.1.1.1.2 = INTEGER: 5
IP-MIB::ipAdEntIfIndex.10.255.1.1.1 = INTEGER: 39
IP-MIB::ipAdEntIfIndex.172.16.200.1.2 = INTEGER: 3
IP-MIB::ipAdEntIfIndex.192.168.1.99.1 = INTEGER: 2
IP-MIB::ipAdEntNetMask.10.1.1.1.1 = IpAddress: 255.255.255.0
IP-MIB::ipAdEntNetMask.10.1.1.1.2 = IpAddress: 255.255.255.0
IP-MIB::ipAdEntNetMask.10.255.1.1.1 = IpAddress: 255.255.255.0
IP-MIB::ipAdEntNetMask.172.16.200.1.2 = IpAddress: 255.255.255.0
IP-MIB::ipAdEntNetMask.192.168.1.99.1 = IpAddress: 255.255.255.0
IP-MIB::ipAdEntBcastAddr.10.1.1.1.1 = INTEGER: 1
IP-MIB::ipAdEntBcastAddr.10.1.1.1.2 = INTEGER: 1
IP-MIB::ipAdEntBcastAddr.10.255.1.1.1 = INTEGER: 1
IP-MIB::ipAdEntBcastAddr.172.16.200.1.2 = INTEGER: 1
IP-MIB::ipAdEntBcastAddr.192.168.1.99.1 = INTEGER: 1
IP-MIB::ipAdEntReasmMaxSize.10.1.1.1.1 = INTEGER: 65535
IP-MIB::ipAdEntReasmMaxSize.10.1.1.1.2 = INTEGER: 65535
IP-MIB::ipAdEntReasmMaxSize.10.255.1.1.1 = INTEGER: 65535
IP-MIB::ipAdEntReasmMaxSize.172.16.200.1.2 = INTEGER: 65535
IP-MIB::ipAdEntReasmMaxSize.192.168.1.99.1 = INTEGER: 65535
```

### Example 4: Ethernet Statistics Group

FortiOS supports the Ethernet Statistics Group for Remote Network Monitoring (RMON), which provides detailed statistics about the traffic that passes through the Ethernet interface, such as drop events and collisions. This enhancement enables comprehensive monitoring and management of network performance, helping to ensure optimal operation and quickly identify any potential issues.

The Ethernet Statistics Group consists of the etherStatsTable .1.3.6.1.2.1.16.1.1 and can be leveraged using the following:

```
config system snmp rmon-stat
    edit 1
        set source <data source of the Ethernet statistics entry>
        set owner <owner of the Ethernet statistics entry>
    next
end
```

<!-- page 3969 -->
**To enable entries to the Ethernet Statistics Group:**

**1.** Configure the RMON group on the FortiGate:

```
config system snmp rmon-stat
    edit 1
        set source "port2"
        set owner "test"
    next
end
```

An etherStatsEntry is created in the rmon-statistics table. **2.** Query the etherStatsTable .1.3.6.1.2.1.16.1.1 on the SNMP server:

```
# snmpwalk -v2c -c REGR-SYS 172.16.200.1 etherStatsTable
RMON-MIB::etherStatsIndex.1 = INTEGER: 1
RMON-MIB::etherStatsDataSource.1 = OID: IF-MIB::ifIndex.8
RMON-MIB::etherStatsDropEvents.1 = Counter32: 0
RMON-MIB::etherStatsOctets.1 = Counter32: 39388877 Octets
RMON-MIB::etherStatsPkts.1 = Counter32: 125770 Packets
RMON-MIB::etherStatsBroadcastPkts.1 = Counter32: 0 Packets
RMON-MIB::etherStatsMulticastPkts.1 = Counter32: 84212 Packets
RMON-MIB::etherStatsCRCAlignErrors.1 = Counter32: 0 Packets
RMON-MIB::etherStatsUndersizePkts.1 = Counter32: 0 Packets
RMON-MIB::etherStatsOversizePkts.1 = Counter32: 0 Packets
RMON-MIB::etherStatsFragments.1 = Counter32: 0 Packets
RMON-MIB::etherStatsJabbers.1 = Counter32: 0 Packets
RMON-MIB::etherStatsCollisions.1 = Counter32: 0 Collisions
RMON-MIB::etherStatsPkts64Octets.1 = Counter32: 0 Packets
RMON-MIB::etherStatsPkts65to127Octets.1 = Counter32: 0 Packets
RMON-MIB::etherStatsPkts128to255Octets.1 = Counter32: 0 Packets
RMON-MIB::etherStatsPkts256to511Octets.1 = Counter32: 0 Packets
RMON-MIB::etherStatsPkts512to1023Octets.1 = Counter32: 0 Packets
RMON-MIB::etherStatsPkts1024to1518Octets.1 = Counter32: 0 Packets
RMON-MIB::etherStatsOwner.1 = STRING: "test"
RMON-MIB::etherStatsStatus.1 = INTEGER: valid(1)
```

### Example 5: Enabling non-management VDOMs to send queries using SNMP v3

Although non-management and management VDOMs can perform queries using SNMP v3, this example shows how to enable non-management VDOMs to send queries.

<!-- page 3970 -->

PC1 connects to the port on FortiGate for the non-management VDOM, and SNMP v3 queries from non-management VDOMs are enabled. PC5 connects to the port on FortiGate for the management VDOM. With this configuration, SNMP queries are performed by both the non-management and the management VDOMs

**To enable non-management VDOM SNMPv3 queries:**

**1.** On FortiGate, enable non-management VDOM queries:

`config system snmp sysinfo` `set status enable` `set engine-id-type text` `set engine-id ''` `set description ''` `set contact-info ''` `set location ''` `set trap-high-cpu-threshold 80` `set trap-low-memory-threshold 80` `set trap-log-full-threshold 90` `set trap-free-memory-threshold 5` `set trap-freeable-memory-threshold 60` `set append-index disable` `set non-mgmt-vdom-query enable` `end`

**2.** Check the SNMP information: This example uses the SNMP walk application to confirm that both management and non-management VDOMs are performing SNMP queries to PC1 and PC5.

```
pc01:~$ snmpwalk -v3 -u v3user 10.1.100.1 1.3.6.1.4.1.12356.101.5.1.2.1.1.1
FORTINET-FORTIGATE-MIB::fgFwPolID.1.0 = INTEGER: 0
FORTINET-FORTIGATE-MIB::fgFwPolID.1.1 = INTEGER: 1
FORTINET-FORTIGATE-MIB::fgFwPolID.2.0 = INTEGER: 0
pc05~$ snmpwalk -v3 -u v3user 172.16.200.1 1.3.6.1.4.1.12356.101.5.1.2.1.1.1
FORTINET-FORTIGATE-MIB::fgFwPolID.1.0 = INTEGER: 0
FORTINET-FORTIGATE-MIB::fgFwPolID.1.1 = INTEGER: 1
FORTINET-FORTIGATE-MIB::fgFwPolID.2.0 = INTEGER: 0
```
