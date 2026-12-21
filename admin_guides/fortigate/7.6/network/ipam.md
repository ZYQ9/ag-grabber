---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "Network"
title: "IPAM"
pages: [491, 509]
---

# IPAM

<!-- page 491 -->

IP address management (IPAM) provides centralized control over IP address allocation within the network. It streamlines administration by automatically assigning IP addresses to interfaces, detecting and resolving conflicts, and maintaining an organized address structure. This enables easier administration for widely used interfaces in the network and reduces complexity, which usually arises when there are a large number of interfaces to be managed in the network. By using IPAM, network administrators can easily keep track of the various interfaces in their network and ensure that they are properly configured and functioning as intended. This can save time and effort, and helps prevent issues that may arise from misconfigured or improperly managed interfaces.

This section includes information about IPAM configurations and examples:

- IPAM introduction on page 491

- Advanced configurations on page 496

- Configuration examples on page 499

- Diagnostics on page 508

## IPAM introduction

IPAM is available locally on the FortiGate and is disabled by default. When enabled, FortiGate manages IP pools, assign addresses to interfaces, and configure DHCP settings automatically. This reduces manual configuration and ensures efficient use of IP resources. A standalone FortiGate, or a Fabric root in the Security Fabric, can act as the IPAM server.

This section includes information about configuring and using IPAM:

<!-- page 492 -->

- Configuring IPAM on page 492

- Default IPAM configuration after a factory reset on page 495

- Using IPAM on page 496

### Configuring IPAM

IPAM can be configured on the *Network > IPAM* page using the *IPAM Settings*, *IPAM Rules*, *IPAM Interfaces*, and *IPAM Subnets* tabs.

*IPAM Interfaces*, *IPAM Rules*, and *IPAM Subnets* can only be viewed or configured from the root FortiGate in a Security Fabric or from a standalone FortiGate. Additionally, *IPAM* *Settings* can only be enabled or disabled from the root FortiGate in a Security Fabric or from a standalone FortiGate.

**To configure IPAM settings in the GUI:**

**1.** Go to *Network > IPAM* and select the *IPAM Settings* tab. **2.** Enable or disable the following settings:

- *Status*

- *Auto-resolve conflicts*

- *Require subnet size match*

- *Interfaces with LAN role*

- *FortiAP SSIDs*

- *FortiExtender LAN extensions* **3.** Click *OK*.

<!-- page 493 -->

Once IPAM is enabled, users should be able to configure additional IPAM settings, such as subnets and rules.

**To configure IPAM subnets in the GUI:**

**1.** Go to *Network > IPAM* and select the *IPAM Subnets* tab. **2.** Set *Subnets* to the subnet IP address and netmask. Click the plus field to add more subnets.

For the IPAM pool subnet, only class A or class B subnet can be configured.

**3.** Set *Excluded subnets* to the IP address and netmask of subnets that will be excluded. These subnets will not be assigned by private IP assignment. Click the plus field to add more. **4.** Click *OK*. A chart is displayed showing free space and IP address overlap between *IPAM-Managed and* *unallocated*, *Allocated by IPAM*, *Manually Configured*, *DHCP Clients*, and *Reserved* IP addresses. Once subnets are added, they are automatically included in the implicit IPAM rule called *Implicit Rule*. This rule encompasses all subnets with the role set to *ANY* and DHCP disabled. The *Implicit Rule* cannot be edited or deleted.

**To configure IPAM rules in the GUI:**

**1.** Go to *Network > IPAM* and select the *IPAM Rules* tab. **2.** Click *Create New* and configure the settings:

| **Option** | **Description** |
|---|---|
| *Name* | Set a name. |
| *Description* | Set a description. |
| *FortiGates* | Set the serial number or wildcard of a FortiGate to match. Click the plus field to add more FortiGates. |
| *Role* | Set the role of the interface to match. |
| *Interfaces* | Set the name or wildcard of an interface to match. Click the plus field to add more interfaces. |
| *DHCP* | Enabling this option will enable DHCP server on the matching interfaces. Disabling this option will ignore the current DHCP server settings for the interfaces. |
| *Pools* | Click the plus field to add one or more subnets. |

<!-- page 494 -->

**3.** Click *OK*.

**To configure IPAM settings in the CLI:**

```
config system ipam
    set status {enable | disable}
    set automatic-conflict-resolution {enable | disable}
    set manage-lan-addresses {enable | disable}
    set manage-lan-extension-addresses {enable | disable}
    set manage-ssid-addresses {enable | disable}
    set require-subnet-match {enable | disable}
    config pools
        edit <pool_name>
            set subnet <IP address/netmask>
            config exclude
                edit <ID>
                    set exclude-subnet <IP address/netmask>
                next
            end
        next
    end
    config rules
        edit <rule_name>
            set device <name1> <name2> ...
            set interface <name1> <name2> ...
            set role {any | lan | wan | dmz | undefined}
            set dhcp {enable | disable}
            set pool <pool_name>
        next
    end
end
```

| **Command** | **Description** |
|---|---|
| `status {enable \| disable}` | Enable/disable IP address management services. |
| `automatic-conflict-` `resolution {enable \|` `disable}` | Enable/disable automatic conflict resolution. When `automatic-conflict-resolution` is enabled, IPAM will periodically check and validate the addresses of all interfaces. In case of any conflicts, IPAM will automatically attempt to obtain a new address for the affected interface managed by IPAM, ensuring no address duplication. |
| `manage-lan-addresses {enable` `\| disable}*` | Enable/disable default management of LAN interface addresses. |
| `manage-lan-extension-` `addresses {enable \|` `disable}*` | Enable/disable default management of FortiExtender LAN extension interface addresses. |
| `manage-ssid-addresses` `{enable \| disable}*` | Enable/disable default management of FortiAP SSID addresses. |
| `require-subnet-match {enable` `\| disable}` | Enable/disable reassignment of subnets to make requested and actual sizes match. |
| **Command** | **Description** |
| `config pools` | Set the subnet for the IP pool. Optionally, set the exclude-subnet for the exclude IP pool. |
| `config rules` | Set the device, interface, role, dhcp, and IP pool for IPAM rules. |

<!-- page 495 -->

* See IPAM manage options on page 497 for more information about the `manage` options.

### Default IPAM configuration after a factory reset

After performing a factory reset, enabled IPAM status will auto-generate two subnets. These subnets can be modified and deleted.

Additionally, two IPAM Rules will be automatically generated: one named *role-lan* for the subnet 192.168.0.0/255.255.0.0 with the role set to LAN and DHCP enabled, and another called *Implicit Rule* that includes both subnets with the role set to ANY and DHCP disabled. The *Implicit Rule* cannot be modified or deleted.

<!-- page 496 -->

### Using IPAM

Interfaces configured for IPAM receive an address from the IPAM server's address/subnet pool. DHCP Server can be enabled using IPAM Rules, and the address range is populated by IPAM. Users can customize the address pool subnet and the size of a subnet that an interface can request.

Interfaces with a LAN role, wireless network interfaces (vap-switch type), and FortiExtender LAN extension interfaces (lan-extension type) can receive an IP address from an IPAM server without any additional configuration at the interface level. See IPAM manage options on page 497 for more information

IPAM detects and resolves any IP conflicts that may occur on the interfaces that it manages. Users have the option to manually edit the interface or reallocate the IP. See IPAM automatic conflict resolution on page 498 for more information.

**To configure an interface to receive an IP address through IPAM in the GUI:**

**1.** On the FortiGate, go to *Network > Interfaces* and edit the required port. **2.** Set *Role* to match the *Role* option set in the *IPAM Rules*. **3.** For *Addressing Mode*, select *IPAM*.

When the *Addressing mode* for an interface with a *LAN* role is set to *IPAM*, an additional option appears: *When to use IPAM*. This option is set to *Always* if the *Interfaces with LAN role* option under *IPAM Settings* is disabled, or to *Inherit IPAM* *auto-manage settings* option if *Interfaces with LAN role* is enabled. See IPAM manage options on page 497 for more information.

**4.** For *Network size*, select the subnet as per your network requirements. **5.** Click *OK* to save the settings.

**To configure an interface to receive an IP address through IPAM in the CLI:**

```
config system interface
    edit <interface>
        set ip-managed-by-fortiipam
        set managed-subnetwork-size {4 | 8 | 16 | 32 | 64 | 128 | 256 | 512 | 1024 | 2048 | 4096 |
8192 | 16384 | 32768 | 65536}
    next
end
```

## Advanced configurations

This section includes the following:

- IPAM manage options on page 497

- IPAM automatic conflict resolution on page 498

- IPAM conflict markers on page 499

<!-- page 497 -->

### IPAM manage options

Interfaces with a LAN role, wireless network interfaces (vap-switch type), and FortiExtender LAN extension interfaces (lan-extension type) can also receive an IP address from an IPAM server without any additional configuration at the interface level.

See Interfaces on page 202 for more information.

When a manage option is enabled, any interface that meets the specified criteria will automatically receive an IP address from IPAM. However, if this option is disabled, interfaces that meet the criteria will not be configured by IPAM. All manage options are disabled by default. The central FortiIPAM configuration can be overridden at the interface level.

**To configure IPAM manage options in the GUI:**

**1.** Go to *Network > IPAM* and select the *IPAM Settings* tab. **2.** Configure the following settings:

| **Option** | **Description** |
|---|---|
| Interfaces with LAN role | Enable/disable LAN interface address management by default. |
| FortiAP SSIDs | Enable/disable FortiAP SSID address management by default. |
| FortiExtender LAN extensions | Enable/disable FortiExtender LAN extension interface address management by default. |

**3.** Click *OK*.

**To configure IPAM manage options in the CLI:**

```
config system ipam
    set manage-lan-addresses {enable | disable}
    set manage-lan-extension-addresses {enable | disable}
    set manage-ssid-addresses {enable | disable}
end
```

**To override the central FortiIPAM configuration at the interface level:**

```
config system interface
    edit <name>
        set ip-managed-by-fortiipam {enable | disable | inherit-global}
    next
end
```

The default setting is to inherit from the global configuration (`inherit-global`) through the relevant `manage` option under `config system ipam`.

See Example 2: IPAM with automatically managed interfaces on page 505.

<!-- page 498 -->

### IPAM automatic conflict resolution

IPAM can detect and resolve any IP conflicts that may occur on the interfaces that it manages.

When `automatic-conflict-resolution` is enabled, IPAM will periodically check and validate the addresses of all interfaces. In case of any conflicts, IPAM will automatically attempt to obtain a new address for the affected interface managed by IPAM, ensuring no address duplication. Additionally, it also prevent conflicts when new FortiGates join the Security Fabric.

**To configure automatic conflict resolution in the GUI:**

**1.** Go to *Network > IPAM* and select the *IPAM Settings* tab. **2.** Enable *Auto-resolve conflicts*. **3.** Click *OK*.

**To configure automatic conflict resolution in the CLI:**

```
config system ipam
    set automatic-conflict-resolution enable
end
```

When `automatic-conflict-resolution` is disabled, the conflicts do no resolve automatically.

**To resolve conflicts in the GUI for IP addresses allocated by IPAM:**

**1.** Go to *Network > IPAM* and select the *IPAM Interfaces* tab. **2.** Hover your mouse over the conflict marker and select *Reallocate IP* to manually reallocate the IP address.

See Example 3: IPAM with auto-resolve conflicts on page 506.

<!-- page 499 -->

### IPAM conflict markers

The *IPAM Interfaces* tab displays conflict markers when there are IP pool IP address conflicts with manually configured IP addresses. Administrators can use the *Edit Interface* dialog to manually resolve the conflict.

**To resolve conflicts in the GUI:**

**1.** Go to *Network > IPAM* and select the *IPAM Interfaces* tab. **2.** Hover your mouse over the conflict marker. The conflict marker information is displayed.

**3.** Click *Edit Interface*. The *Edit Interface* pane opens. **4.** Enter a new IP address and netmask in the *IP/Netmask* field. **5.** Click *OK*.

## Configuration examples

This section includes the following examples:

- Example 1: IPAM in a Security Fabric setup on page 499

- Example 2: IPAM with automatically managed interfaces on page 505

- Example 3: IPAM with auto-resolve conflicts on page 506

### Example 1: IPAM in a Security Fabric setup

In this example, FGT_A is the Security Fabric root with IPAM enabled. FGT_B and FGT_C are downstream Fabric devices and retrieve IPAM information from FGT_A.

The Fabric interface on all FortiGates is port2. FGT_A acts as the DHCP server, and FGT_B acts as the DHCP client.

<!-- page 500 -->

### General configuration steps

This section breaks down the configuration for this example into smaller procedures:

**1.** Configure the root FortiGate unit: **a.** Configure the IPAM Settings. **b.** Configure the IPAM Subnets. **c.** Configure the IPAM Rules. **d.** Assign an IP address using the IPAM. **2.** Configure the downstream FortiGate units: **a.** Configure FGT_B and FGT_C to receive an IP address using the IPAM. **b.** Configure FGT_B to receive an IP address using the DHCP. **3.** Verify IPAM allocations and DHCP clients.

### Configuring IPAM in the GUI

Use the following steps to configure the example configuration in the GUI.

**To configure the root FortiGate (FGT_A):**

**1.** Configure the IPAM settings: **a.** Go to *Network > IPAM* and select the *IPAM Settings* tab. **b.** Set *Status* to *Enabled*.

**c.** Click *OK*. **2.** Configure the IPAM subnets:

<!-- page 501 -->

**a.** Go to *Network > IPAM* and select the *IPAM Subnets* tab. **b.** Configure subnet 172.31.0.0/16

**c.** Click *OK*. **3.** Configure the IPAM rules: **a.** Go to *Network > IPAM* and select the *IPAM Rules* tab. **b.** Click *Create New* and configure the settings:

| **Option** | **Value** |
|---|---|
| *Name* | IPAM |
| *Description* | Optional |
| *FortiGates* | * |
| *Role* | Any |
| *Interfaces* | * |
| *DHCP* | Enabled |
| *Pools* | 172.31.0.0/255.255.0.0 |

<!-- page 502 -->

**c.** Click *OK*. **4.** Assign an IP address using the IPAM: **a.** Go to *Network > Interfaces* and edit port3. **b.** Set *Addressing Mode* to *IPAM* **c.** Leave *Network size* as the default subnet.

**d.** Click *OK*. Since IPAM is managing a 172.31.0.0/16 network, the *IP/Netmask* field in the *Address* section is automatically assigned a class C IP by IPAM. The *Address range* and *Netmask* fields in the DHCP Server section have also been automatically configured by IPAM.

<!-- page 503 -->

**To configure the downstream FortiGate units:**

**1.** Configure FGT_B and FGT_C to receive an IP address using the IPAM: **a.** Log in to FGT_B and set the *Addressing Mode* of port4 to *IPAM*. The subnet assigned from the pool on the root is 172.31.1.254/24. **b.** Log in to FG_C and set the *Addressing Mode* of port4 to *IPAM*. The subnet assigned from the pool on the root is 172.31.2.254/24.

Any interface on a downstream FortiGate can be managed by the IPAM server. The interface does not have to be directly connected to the Fabric root FortiGate.

**2.** Configure FGT_B to receive an IP address using the DHCP: **a.** Log in to FGT_B and set the *Addressing Mode* of port3 to *DHCP*. **b.** Click *OK*. The IP assigned from the DHCP pool on the root is 172.31.0.1/24.

**To verify IPAM allocations and DHCP clients:**

Log in to FGT_A, go to *Network > IPAM* and select the *IPAM Interfaces* tab to view the IP addresses allocated by IPAM (port3, port4, and port4)

FGT_B, port3 is a DHCP client and the DHCP server interface (FGT_A port3) is managed by IPAM, so it is displayed in the *DHCP Clients* section:

<!-- page 504 -->

### Configuring IPAM in the CLI

Use the following steps to configure the example configuration in the CLI.

**To configure the root FortiGate (FGT_A):**

Enable IPAM and configure IPAM subnets and rules:

```
config system ipam
    set status enable
    config pools
        edit "1"
            set subnet 172.31.0.0 255.255.0.0
        next
    end
    config rules
        edit "IPAM"
            set device "*"
            set interface "*"
            set pool "1"
            set dhcp enable
        next
    end
end
```

**To configure the downstream FortiGate units:**

**1.** On both the FGT_B and FGT_C, receive an IP address using the IPAM:

```
config system interface
    edit "port4"
        set ip-managed-by-fortiipam enable
    next
end
```

**2.** On FGT_B, receive an IP address using the DHCP:

```
config system interface
    edit "port3"
        set mode dhcp
    next
end
```

<!-- page 505 -->
**To verify IPAM allocations and DHCP clients:**

```
# diagnose sys ipam list entries
Entries: (sn, vdom, interface, subnet/mask, conflict)
  IPAM Entries:
  FGVMSLTM25016113 root port3 172.31.0.254/24
  FGVMSLTM25016114 root port4 172.31.1.254/24
  FGVMSLTM25016115 root port4 172.31.2.254/24
  Static Entries:
  FGVMSLTM25016113 root fortilink 10.255.1.1/24 C
  FGVMSLTM25016113 root port1 172.16.200.1/24 C
…
  DHCP Entries:
  FGVMSLTM25016114 root port3 172.31.0.1/24
```

### Example 2: IPAM with automatically managed interfaces

In this example, the FortiGate serves as the Security Fabric root and has two interfaces: test-ssid (vap-switch type) and FG019TM22004646 (lan-extension type). Currently, neither interface has an IP address assigned to it.

**To configure IPAM on the root FortiGate:**

**1.** Go to *Network > IPAM* and select the *IPAM Settings* tab. **2.** Enable the *Status*, *Interfaces with LAN role*, *FortiAP SSIDs*, and *FortiExtender LAN extensions* settings.

IPAM is disabled by default, so all these options are disabled by default. Each option must be activated individually to function, and they do not depend on one another.

**3.** Click *OK*. After enabling IPAM on the root FortiGate with the specified settings, FortiGates that are part of the Security Fabric and have an interface set to either the LAN role, `vap-switch` type, or `lan-extension` type will automatically receive an IP assignment from the IPAM server without requiring any additional configuration at the interface level. **4.** Verify the list of IPAM entries:

```
# diagnose sys ipam list entries
Entries: (sn, vdom, interface, subnet/mask, conflict)
IPAM Entries:
  FGVM08TM22004645 root FG019TM22004646 192.168.4.254/24
  FGVM08TM22004645 root test-ssid 192.168.2.254/24
```

<!-- page 506 -->
When a downstream FortiGate joins the Security Fabric, port8 is set to a LAN role with no IP address assigned. The IPAM server assigns an IP to port8 of the downstream FortiGate since its role was set to LAN.

**5.** Verify the list of IPAM entries in the CLI:

```
# diagnose sys ipam list entries
Entries: (sn, vdom, interface, subnet/mask, conflict)
  IPAM Entries:
  FGVM08TM22004645 root FG019TM22004646 192.168.4.254/24
  FGVM08TM22004645 root test-ssid 192.168.2.254/24
  FGVM08TM22004647 root port8 192.168.3.254/24
```

### Example 3: IPAM with auto-resolve conflicts

In this example, the FortiGate serves as the Security Fabric root with IPAM and Auto-resolve conflicts enabled and has two interfaces: test-ssid (vap-switch type) and FG019TM22004646 (lan-extension type) managed by IPAM. When a downstream FortiGate joins the Security Fabric, the port7 interface is configured with a static IP (192.168.4.254/24). It is observed that the FG019TM22004646 interface of the root FortiGate conflicts with port7 of the downstream FortiGate.

**To configure Auto-resolve conflicts on the root FortiGate:**

**1.** Go to *Network > IPAM* and select the *IPAM Settings* tab. **2.** Enable *Auto-resolve conflicts*. **3.** Click *OK*.

<!-- page 507 -->

**To verify the IP address conflict resolution:**

**1.** On the root FortiGate, go to *Network > IPAM* and select the *IPAM Interfaces* tab.

There is a conflict marker (warning icon) beside the IP address of *FG019TM22004646* due to a conflict between the IPAM-assigned interface FG019TM22004646 of the root FortiGate and the manually configured interface of the downstream FortiGate. **2.** Verify the list of IPAM entries in the CLI:

```
# diagnose sys ipam list entries
Entries: (sn, vdom, interface, subnet/mask, conflict)
  IPAM Entries:
  FGVM08TM22004645 root test-ssid 192.168.2.254/24
  FGVM08TM22004647 root port8 192.168.3.254/24
  FGVM08TM22004645 root FG019TM22004646 192.168.4.254/24 C
```

**3.** After some time, since *Auto-resolve conflicts* is enabled in the IPAM settings, the conflict is resolved automatically. FG019TM22004646 has been assigned a new IP address of 192.168.1.254/24.

**4.** Verify the list of IPAM entries in the CLI:

```
# diagnose sys ipam list entries
Entries: (sn, vdom, interface, subnet/mask, conflict)
  IPAM Entries:
  FGVM08TM22004645 root FG019TM22004646 192.168.1.254/24
  FGVM08TM22004645 root test-ssid 192.168.2.254/24
  FGVM08TM22004647 root port8 192.168.3.254/24
```

<!-- page 508 -->
## Diagnostics

Use the following commands to view IPAM related diagnostics.

**To view the largest available subnet size:**

```
# diagnose sys ipam largest-available-subnet
Largest available subnet is a /17.
```

**To verify IPAM allocation information:**

```
# diagnose sys ipam list entries
IPAM Entries: (sn, vdom, interface, subnet/mask, flag)
  F140EP4Q17000000 root port4 172.31.2.1/24 0
  FG5H1E5818900001 root port3 172.31.0.1/24 0
  FG5H1E5818900002 root port4 172.31.1.1/24 0
  FG5H1E5818900003 root port3 172.31.0.2/24 1
```

**To verify the available subnets:**

```
# diagnose sys ipam list free-subnets
IPAM free subnets: (subnet/mask)
  172.31.3.0/24
  172.31.4.0/22
  172.31.8.0/21
  172.31.16.0/20
  172.31.32.0/19
  172.31.64.0/18
  172.31.128.0/17
```

**To remove a device from IPAM in the Security Fabric:**

```
# diagnose sys ipam delete device F140EP4Q17000000
Successfully removed device F140EP4Q17000000 from ipam
```

**To review IPAM statistics with SNMP:**

Use the `snmpwalk` command to retrieve diagnostic statistics for IP pools, including allocated addresses, total available addresses, and usage percentages, using the IPAM OID branch (1.3.6.1.4.1.12356.101.32).

```
# snmpwalk -v2c -c <community_string> <IP_address> 1.3.6.1.4.1.12356.101.32
FORTINET-FORTIGATE-MIB::fnFortiGateMib.32.1.1.0 = INTEGER: 17
FORTINET-FORTIGATE-MIB::fnFortiGateMib.32.1.2.0 = INTEGER: 6336
FORTINET-FORTIGATE-MIB::fnFortiGateMib.32.1.3.0 = INTEGER: 1536
FORTINET-FORTIGATE-MIB::fnFortiGateMib.32.1.4.0 = INTEGER: 7872
FORTINET-FORTIGATE-MIB::fnFortiGateMib.32.1.5.0 = INTEGER: 262144
FORTINET-FORTIGATE-MIB::fnFortiGateMib.32.1.6.0 = INTEGER: 3
```

<!-- page 509 -->
| **OID Suffix** | **Description** |
|---|---|
| .32.1.1 | Largest Subnet Available. |
| .32.1.2 | Number of IPAM allocated IP addresses. |
| .32.1.3 | Number of manually allocated IP addresses. |
| .32.1.4 | Sum of IPAM and manually allocated IP addresses. |
| .32.1.5 | Total number of IP addresses in IPAM pools. |
| .32.1.6 | Percentage of IP addresses used from IPAM pools. |
