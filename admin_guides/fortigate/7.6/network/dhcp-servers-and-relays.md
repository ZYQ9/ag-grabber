---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "Network"
title: "DHCP servers and relays"
pages: [509, 533]
---

# DHCP servers and relays

<!-- page 509 -->

A DHCP server dynamically assigns IP addresses to hosts on the network connected to the interface. The host computers must be configured to obtain their IP addresses using DHCP. You can configure one or more DHCP servers on any FortiGate interface.

A DHCP server can be in server or relay mode. In server mode, you can define up to ten address ranges to assign addresses from, and options such as the default gateway, DNS server, lease time, and other advanced settings. In relay mode, the interface forwards DHCP requests from DHCP clients to an external DHCP server and returns the responses to the DHCP clients. The DHCP server must have appropriate routing so that its response packets to the DHCP clients arrive at the unit.

If an interface is connected to multiple networks through routers, you can add a DHCP server for each network. The IP range of each DHCP server must match the network address range. The routers must be configured for DHCP relay.

## Default DHCP server for entry-level FortiGates

On entry-level FortiGates, a DHCP server is configured on the internal interface, by default, with the following values:

| **Field** | **Value** |
|---|---|
| Address Range | 192.168.1.110 to 192.168.1.210 |
| Netmask | 255.255.255.0 |
| Default Gateway | 192.168.1.99 |
| Lease Time | 7 days |
| DNS Server 1 | 192.168.1.99 |

These settings are appropriate for the default internal interface IP address of 192.168.1.99. If you change this address to a different network, you need to change the DHCP server settings to match.

<!-- page 510 -->

- Basic configuration on page 510

- DHCP options on page 514

- DHCP addressing mode on an interface on page 522

- VCI pattern matching for DHCP assignment on page 525

- DHCP shared subnet on page 527

- Multiple DHCP relay servers on page 529

- DHCP smart relay on interfaces with a secondary IP on page 530

- FortiGate DHCP works with DDNS to allow FQDN connectivity to leased IP addresses on page 533

## Basic configuration

The following contains information on basic configurations.

### Configure a DHCP server on an interface

A DHCP server can be configured on an interface in the GUI from *Network > Interfaces*.

**To configure a DHCP server in the GUI:**

**1.** Go to *Network > Interfaces*. **2.** Edit an interface. **3.** Enable the *DHCP Server* option and configure the settings. **4.** Click *OK*.

| **Field** | **Description** |
|---|---|
| **Address Range** | By default, the FortiGate unit assigns an address range based on the address of the interface for the complete scope of the address. For example, if the interface address is 172.20.120.230, the default range created is 172.20.120.231 to 172.20.120.254. Select the range and select *Edit* to adjust the range or select *Create New* to add a different range. |
| **Netmask** | Enter the netmask of the addresses that the DHCP server assigns. |
| **Default Gateway** | Select this to use either *Same as Interface IP* or select *Specify* and enter the IP address of the default gateway that the DHCP server assigns to DHCP clients. |
| **DNS Server** | Select this to use *Same as system DNS*, *Same as Interface IP* or select *Specify* and enter the IP address of the DNS server. |
| **Mode** | Select the type of DHCP server FortiGate will be. By default, it is a *Server*. Select *Relay* if needed. When *Relay* is selected, the above configuration is replaced by a field to enter the *DHCP Server IP* address. |
| **Field** | **Description** |
| **DHCP Server IP** | This appears only when *Mode* is *Relay*. Enter the IP address of the DHCP server where FortiGate obtains the requested IP address. |
| **Type** | Select this to use the DHCP in *Regular* or *IPsec* mode. |
| **Additional DHCP Options** | Use this to create new DHCP options. |
| **Add from DHCP Client List** | If the client is currently connected and using an IP address from the DHCP server, you can select this option to select the client from the list. |

<!-- page 511 -->

**To configure a DHCP server in the CLI:**

```
config system dhcp server
    edit 1
        set dns-service default
        set default-gateway 192.168.1.2
        set netmask 255.255.255.0
        set interface "port1"
        config ip-range
            edit 1
                set start-ip 192.168.1.1
                set end-ip 192.168.1.1
            next
            edit 2
                set start-ip 192.168.1.3
                set end-ip 192.168.1.254
            next
        end
        set timezone-option default
        set tftp-server "172.16.1.2"
    next
end
```

### Configure a DHCP relay on an interface

**To configure a DHCP relay in the GUI:**

**1.** Go to *Network > Interfaces*. **2.** Edit an interface. **3.** Expand the *Advanced* section and set *Mode* to *Relay*. **4.** Enter the *DHCP Server IP*. **5.** Click *OK*.

<!-- page 512 -->

**To configure a DHCP relay in the CLI:**

**1.** Configure the interface, making sure to configure set `dhcp-relay-ip`:

```
config system interface
    edit "port2"
        set vdom "root"
        set dhcp-relay-service enable
        set ip 10.1.1.5 255.255.255.0
        set allowaccess ping https ssh fabric
        set type physical
        set snmp-index 4
        set dhcp-relay-ip "192.168.20.10"
    next
end
```

### Configure a DHCP server and relay on an interface

A FortiGate interface can be configured to work in DHCP server mode to lease out addresses, and at the same time relay the DHCP packets to another device, such as a FortiNAC to perform device profiling.

The DHCP message to be forwarded to the relay server under the following conditions:

- `dhcp-relay-request-all-server` is enabled

- Message type is either DHCPDISCOVER or DHCPINFORM

- Client IP address in client message is 0

- Server ID is NULL in the client message

- Server address is a broadcast address (255.255.255.255)

- Server address is 0

Configuring a DHCP server and relay on the same interface is currently only supported in the CLI.

**To configure a DHCP server and relay in the CLI:**

**1.** Configure the interface:

```
  config system interface
     edit "port2"
         set vdom "root"
         set dhcp-relay-service enable
         set ip 10.1.1.5 255.255.255.0
         set allowaccess ping https ssh fabric
         set type physical
         set snmp-index 4
         set dhcp-relay-ip "192.168.20.10"
         set dhcp-relay-request-all-server enable
    next
end
```

<!-- page 513 -->
**2.** Configure the DHCP server settings:

```
config system dhcp server
    edit 17
        set status enable
        set dns-service default
        set default-gateway 10.1.1.5
        set netmask 255.255.255.0
        set interface "port2"
        config ip-range
            edit 1
                set start-ip 10.1.1.6
                set end-ip 10.1.1.254
            next
        end
    next
end
```

### Excluding addresses in DHCP

If you have a large address range for the DHCP server, you can block a range of addresses that will not be included in the available addresses for the connecting users using the `config exclude-range` subcommand.

**To exclude addresses in DHCP:**

```
config system dhcp server
    edit <id>
        config exclude-range
            edit <sequence_number>
                set start-ip <address>
                set end-ip <address>
            next
        end
    next
end
```

### Viewing information about DHCP server connections

To view information about DHCP server connections, go to *Dashboard > Network* and expand the *DHCP* monitor widget. On this page, you can also add IP addresses to the reserved IP address list.

<!-- page 514 -->

## DHCP options

When adding a DHCP server, you can include DHCP options. The DHCP options are BOOTP vendor information fields that provide additional vendor-independent configuration parameters to manage the DHCP server. For example, you might need to configure a FortiGate DHCP server that gives out a separate option as well as an IP address, such as an environment that needs to support PXE boot with Windows images. The *Option code* is specific to the application. The documentation for the application indicates the values to use. The *Option code* is a value between 1 and 255.

For detailed information about DHCP options, see RFC 2132, DHCP Options and BOOTP Vendor Extensions.

The FortiOS DHCP server supports up to a maximum of 30 options per DHCP server. These optional fields can be set in either the GUI or CLI.

DHCP server options are not available in transparent mode.

The DHCP options include:

- Common DHCP options on page 514

- Additional DHCP options on page 517

- IP address assignment with relay agent information option on page 519

### Common DHCP options

All FortiGate models come with predefined DHCP options. These DHCP options are widely used and required in most scenarios. The following DHCP options can be set straight from the *DHCP server* section of the *Edit* *Interface* dialog:

| **Option Code** | **Option Name** | **Purpose** |
|---|---|---|
| ***1** | *Netmask* | Assign subnet mask to the DHCP client. |
| ***3** | *Default Gateway* | Assign default gateway to the DHCP client. |
| **6** | *DNS server* | Assign DNS server to the DHCP client. |
| **42** | *NTP server* | Assign NTP server to the DHCP client. |
| ***51** | *Lease time* | Lease time for the DHCP client. |
| **138** | *Wireless controllers* | Assign CAPWAP Access Controller addresses to the DHCP client. |
| **150** | *TFTP server(s)* | Assign TFTP server to the DHCP client. |

The parameter marked with an asterisk (*) are mandatory and must be filled in.

<!-- page 515 -->

### Configuring the lease time

This configuration implements DHCP option code 51. The global lease time (measured in seconds, 300 -864000) determines the length of time an IP address remains assigned to a client. Once the lease expires, the address is released for allocation to the next client that requests an IP address.

**To configure the global lease time:**

```
config system dhcp server
    edit <id>
        set interface <interface>
        set netmask <netmask>
        set lease-time <integer>
    next
end
```

The default lease time is seven days (604800 seconds). To have an unlimited lease time, set the value to zero.

The lease time can also be configured in the GUI in the *Lease time* field within the *DHCP server* section of the *Edit Interface* dialog.

### Configuring the lease time for IP ranges

The lease time can be also be configured for an IP range. Measured in seconds, the range is similar to the global lease time (300 - 864000), but the default value is zero (0). If the default (0) is used for an IP range, it applies the global DHCP server lease time value.

**To configure the lease time for an IP range:**

```
config system dhcp server
    edit <id>
        config ip-range
            edit <id>
                set lease-time <integer>
            next
        end
    next
end
```

This setting can only be configured in the CLI.

### Customizing DHCP lease backup during power cycles

FortiOS allows customization of the backup interval of DHCP leases during power cycles using the `dhcp-lease-backup-interval` command. This provides enhanced control and flexibility, ensuring lease preservation during events like outages or reboots. After a power cycle, expired IP addresses are released from the lease list and unexpired IP addresses are retained.

The backup interval can be set between 10 and 3600 seconds, with the default value being 60.

<!-- page 516 -->

```
config system global
    set dhcp-lease-backup-interval <integer>
end
```

### Breaking an address lease

If you need to end an IP address lease, you can break the lease. This is useful if you have limited addresses and longer lease times when some leases are no longer necessary, for example, with corporate visitors.

**To break a lease:**

```
# execute dhcp lease-clear <ip_address>
```

**To break a lease for all IP addresses for the DHCP servers in the current VDOM:**

```
# execute dhcp lease-clear all
```

### Configuring NTP servers

This configuration implements DHCP option code 42. NTP server can be used by the client to synchronize their time which is very important as for many features to work, including scheduling, logging, and SSL-dependent features, the FortiOS system time must be accurate. This option specifies a list of the NTP servers available to the client by IP address.

**To configure NTP servers:**

```
config system dhcp server
    edit 2
        set ntp-service {local | default | specify}
        set ntp-server1 <class_ip>
        set ntp-server2 <class_ip>
        set ntp-server3 <class_ip>
    next
end
```

NTP servers can also be configured in the GUI in the *NTP server* field within the *DHCP server > Advanced* section of the *Edit Interface* dialog.

| `ntp-service {local \|` `default \| specify}` | Set the option for assigning NTP servers to DHCP clients: • `local`: the IP address of the interface that the DHCP server is added to becomes the client's NTP server IP address. • `default`: clients are assigned the FortiGate's configured NTP servers. • `specify`: specify up to three NTP servers in the DHCP server configuration. |
|---|---|

<!-- page 517 -->

### Configuring TFTP servers

This configuration implements DHCP option code 150. TFTP server are used by VoIP phones to obtain the VoIP Configuration. You can configure multiple TFTP servers for a DHCP server. For example, you may want to configure a main TFTP server and a backup TFTP server.

The `tftp-server` command allows you to configure the TFTP servers, using either their hostnames or IP addresses. Separate multiple server entries with spaces.

**To configure TFTP servers:**

```
config system dhcp server
    edit <id>
        set interface <interface>
        set netmask <netmask>
        set tftp-server <hostname/IP address> <hostname/IP address>
    next
end
```

TFTP servers can also be configured in the GUI in the *TFTP server(s)* field within the *DHCP server > Advanced* section of the *Edit Interface* dialog.

### Additional DHCP options

The FortiGate can be used to provide additional DHCP options that can be useful for different scenarios.

A few of the options are explained below:

- Option 82 on page 518

- Option 77 on page 519

**To configure the DHCP options in the GUI:**

**1.** Go to *Network > Interfaces*, click *Create New* or *Edit* the existing interface. **2.** Enable *DHCP Server*. **3.** Expand the *Advanced* section and select *Create New* under *Additional DHCP options*. **4.** Select a predefined *Option code* from the list or select *Specify* to enter a custom *Option code*. **5.** Configure the rest of the parameters as required and click *OK* to save the options. **6.** Click *OK* to save the setting.

**To configure the DHCP options in the CLI:**

```
config system dhcp server
    edit <id>
        config options
            edit <integer>
                set code <integer>
                set type {hex | string | ip | fqdn}
                set value <string>
            next
        end
    next
end
```

<!-- page 518 -->
| **Variable** | **Description** |
|---|---|
| `code <integer>` | DHCP client option code (0 - 255, default = 0). See Dynamic Host Configuration Protocol (DHCP) and Bootstrap Protocol (BOOTP) Parameters for a list of possible options. |
| `type {hex \| string \| ip \|` `fqdn}` | DHCP server option type (default = hex). |
| `value <string>` | DHCP server option value. |
| `ip <ip address>` | DHCP server option IP address. This option is only available when `type` is `ip`. |

### Example

**To configure option 252 with value http://192.168.1.1/wpad.dat:**

```
config system dhcp server
    edit <id>
        config options
            edit <id>
                set code 252
                set type hex
                set value 687474703a2f2f3139322e3136382e312e312f777061642e646174
            next
        end
    next
end
```

In the example above, `687474703a2f2f3139322e3136382e312e312f777061642e646174` is the hexadecimal equivalent of the ASCII text `http://192.168.1.1/wpad.dat`.

### Option 82

The DHCP relay agent information option (option 82 in RFC 3046) helps protect the FortiGate against attacks such as spoofing (forging) of IP addresses and MAC addresses, and DHCP IP address starvation.

This option is disabled by default. However, when `dhcp-relay-service` is enabled, `dhcp-relay-agent-option` becomes enabled.

<!-- page 519 -->

**To configure the DHCP relay agent option:**

```
config system interface
    edit <interface>
        set vdom root
        set dhcp-relay-service enable
        set dhcp-relay-ip <ip>
        set dhcp-relay-agent-option enable
        set vlanid <id>
    next
end
```

See IP address assignment with relay agent information option on page 519 for an example.

### Option 77

This option can be used for User Class information (UCI) matching. When enabled, only DHCP requests with a matching UCI are served with the specified range.

**To configure UCI matching:**

```
config system dhcp server
    edit <id>
        config ip-range
            edit <id>
                set uci-match {enable | disable}
                set uci-string <string>
            next
        end
        config options
            edit <id>
                set uci-match {enable | disable}
                set uci-string <string>
            next
        end
    next
end
```

| `uci-match {enable \| disable}` | Enable/disable User Class information (UCI) matching for option 77. |
|---|---|
| `uci-string <string>` | Enter one or more UCI strings in quotation marks separated by spaces. |

### IP address assignment with relay agent information option

Option 82 (DHCP relay information option) helps protect the FortiGate against attacks such as spoofing (or forging) of IP and MAC addresses, and DHCP IP address starvation.

<!-- page 520 -->

The following CLI variables are included in the `config system dhcp server` > `config reserved-address` command:

| `circuit-id-type {hex \|` `string}` | DHCP option type; hex or string (default). |
|---|---|
| `circuit-id <value>` | Option 82 circuit ID of the client that will get the reserved IP address. Format: *vlan-mod-port* • vlan: VLAN ID (2 bytes) • mod: 1 = snoop, 0 = relay (1 byte) • port: port number (1 byte) |
| `remote-id-type {hex \|` `string}` | DHCP option type; hex or string (default). |
| `remote-id <value>` | Option 82 remote ID of the client that will get the reserved IP address. Format: the MAC address of the client. |
| `type {mac \| option82}` | The DHCP reserved address type; mac (default) or option82. |

**To create an IP address assignment rule using option 82 in the GUI:**

**1.** Go to *Network > Interfaces*. **2.** Edit an existing port, or create a new one.

The port *Role* must be *LAN* or *Undefined*.

**3.** Enable *DHCP Server*. **4.** Configure the address ranges and other settings as needed. **5.** Click *+* to expand the *Advanced* options.

<!-- page 521 -->

**6.** In the *IP Address Assignment Rules* table, click *Create New*. The *Create New IP Address Assignment Rule* pane opens. **7.** Configure the new rule: **a.** For the *Type*, select *DHCP Relay Agent*. **b.** Enter the *Circuit ID* and *Remote ID*. **c.** Enter the *IP* address that will be reserved.

**8.** Click *OK*.

**To create an IP address assignment rule using option 82 with the CLI:**

```
config system dhcp server
    edit 1
        set netmask 255.255.255.0
        set interface "port4"
        config ip-range
            edit 1
                set start-ip 192.168.2.100
                set end-ip 192.168.2.254
            next
        end
        config reserved-address
            edit 1
                set type option82
                set ip 192.168.2.100
                set circuit-id-type hex
                set circuit-id "00010102"
                set remote-id-type hex
                set remote-id "704ca5e477d6"
            next
        end
    next
end
```

<!-- page 522 -->
## DHCP addressing mode on an interface

Any FortiGate interface can be configured to obtain an IP address dynamically using DHCP. If you configure DHCP on an interface on the FortiGate, the FortiGate automatically broadcasts a DHCP request from the interface. The interface is configured with the IP address, any DNS server addresses, and the default gateway address that the DHCP server provides.

### Configuring an Interface as a DHCP Client

You can configure interface as a DHCP client.

**To configure an interface as a DHCP client in the GUI:**

**1.** Go to *Network > Interfaces*. **2.** Edit an interface. **3.** Select the *DHCP* option in the *Addressing mode*. **4.** Configure the rest of the setting as required. **5.** Click *OK*.

The following table describes the DHCP status information when DHCP is configured for an interface.

| **Field** | **Description** |
|---|---|
| **Status** | Displays DHCP status messages as the interface connects to the DHCP server and gets addressing information. Status can be one of the following values: • *Initializing*: No activity. • *Connecting*: Interface attempts to connect to the DHCP server. • *Connected*: Interface retrieves an IP address, netmask, and other |
| **Field** | **Description** |
|  | settings from the DHCP server. • *Failed*: Interface was unable to retrieve an IP address and other settings from the DHCP server. |
| **Obtained IP/Netmask** | The IP address and netmask leased from the DHCP server. This is only displayed if the *Status* is *Connected*. |
| **Renew** | Select this to renew the DHCP license for this interface. This is only displayed if the *Status* is *Connected*. |
| **Expiry Date** | The time and date when the leased IP address and netmask is no longer valid for the interface. The IP address is returned to the pool to be allocated to the next user request for an IP address. This is only displayed if the *Status* is *Connected*. |
| **Default Gateway** | The IP address of the gateway defined by the DHCP server. This is displayed only if the *Status* is *Connected*, and if *Retrieve default gateway* *from server* is enabled. |
| **Acquired DNS** | The DNS server IP defined by the DHCP server. This is displayed only if the *Status* is *Connected*. |
| **Retrieve default gateway** **from server** | Enable this to retrieve a default gateway IP address from the DHCP server. The default gateway is added to the static routing table. |
| **Distance** | Enter the administrative distance for the default gateway retrieved from the DHCP server. The administrative distance is an integer from 1 to 255 that specifies the relative priority of a route when there are multiple routes to the same destination. A lower administrative distance indicates a more preferred route. |
| **Override internal DNS** | Enable this to use the DNS addresses retrieved from the DHCP server instead of the DNS server IP addresses on the DNS page. When VDOMs are enabled, you can override the internal DNS only on the management VDOM. |

<!-- page 523 -->

**To configure an interface as a DHCP client in the CLI:**

```
config system interface
    edit <name>
        set mode dhcp
        set defaultgw {enable | disable}
        set distance <integer>
        set dns-server-override {enable | disable}
    next
end
```

<!-- page 524 -->
### Configuring the DHCP renew time

You can set a minimum DHCP renew time for an interface acting as a DHCP client. This option is available only when mode is set to DHCP.

**To set the DHCP renew time:**

```
config system interface
    edit <name>
        set vdom <vdom>
        set interface <interface>
        set mode dhcp
        set dhcp-renew-time <integer>
    next
end
```

The possible values for `dhcp-renew-time` are 300 to 605800 seconds (five minutes to seven days). To use the renew time that the server provides, set this entry to 0.

### DHCP client options

When an interface is in DHCP addressing mode, DHCP client options can be configured in the CLI. For example, a vendor class identifier (usually DCHP client option 60) can be specified so that a request can be matched by a specific DHCP offer.

Multiple options can be configured, but any options not recognized by the DHCP server are discarded.

**To configure client option 60 - vendor class identifier:**

```
config system interface
    edit port1
        set vdom vdom1
        set mode dhcp
        config client-options
            edit 1
                set code 60
                set type hex
                set value aabbccdd
            next
        end
        set type physical
        set snmp-index 4
    next
end
```

| **Variable** | **Description** |
|---|---|
| `code <integer>` | DHCP client option code (0 - 255, default = 0). |
| **Variable** | **Description** |
|  | See Dynamic Host Configuration Protocol (DHCP) and Bootstrap Protocol (BOOTP) Parameters for a list of possible options. |
| `type {hex \| string \| ip \|` `fqdn}` | DHCP client option type (default = hex). |
| `value <string>` | DHCP client option value. |
| `ip <ip>` | DHCP client option IP address. This option is only available when `type` is `ip`. |

<!-- page 525 -->

## VCI pattern matching for DHCP assignment

VCIs (vendor class identifiers) are supported in DHCP to allow VCI pattern matching as a condition for IP or DHCP option assignment. A single IP address, IP ranges of a pool, and dedicated DHCP options can be mapped to a specific VCI string.

```
config system dhcp server
    edit <id>
        config ip-range
            edit <id>
                set vci-match {enable | disable}
                set vci-string <string>
            next
        end
        config options
            edit <id>
                set vci-match {enable | disable}
                set vci-string <string>
            next
        end
    next
end
```

| `vci-match {enable \| disable}` | Enable/disable VCI matching. When enabled, only DHCP requests with a matching VCI are served with this range. |
|---|---|
| `vci-string <string>` | Set the VCI string. Enter one or more VCI strings in quotation marks separated by spaces. |

### Example

In this example, any DHCP client that matches the FortiGate-201F VCI will get their IP from the pool of 10.2.2.133-10.2.2.133, and options 42 (NTP servers) and 150 (TFTP server address). Any DHCP client that matches the FortiGate-101F VCI will get their IP from the default pool (10.2.2.132-10.2.2.132/10.2.2.134-10.2.2.254) and only get the 150 option.

<!-- page 526 -->

**To configure VCI pattern matching on FortiGate A:**

```
config system dhcp server
    edit 1
        set dns-service default
        set default-gateway 10.2.2.131
        set netmask 255.255.255.0
        set interface "port3"
        config ip-range
            edit 1
                set start-ip 10.2.2.132
                set end-ip 10.2.2.132
            next
            edit 2
                set start-ip 10.2.2.133
                set end-ip 10.2.2.133
                set vci-match enable
                set vci-string "FortiGate-201F"
            next
            edit 3
                set start-ip 10.2.2.134
                set end-ip 10.2.2.254
            next
        end
        config options
            edit 1
                set code 42
                set type ip
                set vci-match enable
                set vci-string "FortiGate-201F"
                set ip
"8.8.8.8"
            next
            edit 2
                set code 150
                set type ip
                set ip
"172.16.200.55"
            next
        end
        set vci-match enable
        set vci-string "FortiGate-201F" "FortiGate-101F"
    next
end
```

<!-- page 527 -->
## DHCP shared subnet

A FortiGate can act as a DHCP server and assign IP addresses from different subnets to clients on the same interface or VLAN based on the requests coming from the same DHCP relay agent. A FortiGate may have more than one server and pool associated with the relay agent, and it can assign IP addresses from the next server when the current one is exhausted. This way, the FortiGate can allocate IP addresses more efficiently and avoid wasting unused addresses in each subnet.

```
config system dhcp server
    edit <id>
        set shared-subnet {enable | disable}
        set relay-agent <ip_address>
    next
end
```

### Example

In this example, there are two DHCP servers configured on the FortiGate. The first two clients (1 and 2) get their IP from the DHCP server 1. Once the DHCP server 1's IP pool is exhausted, subsequent clients (3 and 4) get their IP from DHCP server 2.

**To configure a DHCP shared subnet:**

**1.** Configure the DHCP servers:

```
config system dhcp server
    edit 1
        set default-gateway 10.18.0.10
        set netmask 255.255.255.0
        set interface "p2_vl3819"
        config ip-range
            edit 1
                set start-ip 10.18.0.110
                set end-ip 10.18.0.111
            next
        end
        set shared-subnet enable
        set relay-agent 10.18.0.10
        set dns-server1 8.8.8.8
    next
    edit 2
        set default-gateway 10.18.1.130
        set netmask 255.255.255.128
        set interface "p2_vl3819"
        config ip-range
            edit 1
                set start-ip 10.18.1.200
                set end-ip 10.18.1.201
            next
        end
        set shared-subnet enable
        set relay-agent 10.18.0.10
        set dns-server1 8.8.8.8
    next
end
```

<!-- page 528 -->
**2.** Verify the DHCP lease list:

```
# execute dhcp lease-list
port6
  IP
               MAC-Address
                                Hostname
                                            VCI
                                                  SSID
                                                          AP
                                                                SERVER-ID
                                                                             Expiry
  10.18.0.110
               00:50:56:02:92:11
                                                                1
                                                                             Fri Jan 13 15:37:35
2023
  10.18.0.111
               00:50:56:02:92:12
                                                                1
                                                                             Fri Jan 13 15:37:38
2023
Result: PASS
```

Clients 1 and 2 get their IP from the DHCP server 1. When the IP pool is exhausted, the DHCP daemon assigns the IP from other pools that have the same relay agent. **3.** Verify the DHCP lease list:

```
# execute dhcp lease-list
port6
  IP
               MAC-Address
                                Hostname
                                            VCI
                                                  SSID
                                                          AP
                                                                SERVER-ID
                                                                             Expiry
  10.18.0.110
               00:50:56:02:92:11
                                                                1
                                                                             Fri Jan 13 15:37:35
2023
  10.18.0.111
               00:50:56:02:92:12
                                                                1
                                                                             Fri Jan 13 15:37:38
2023
  10.18.1.200
               00:50:56:02:92:13
                                                                2
                                                                             Fri Jan 13 15:38:05
2023
  10.18.1.201
               00:50:56:02:92:14
                                                                2
                                                                             Fri Jan 13 15:38:06
2023
```

Clients 3 and 4 get their IP from DHCP server 2, since the server 1 IP pool is exhausted.

<!-- page 529 -->

## Multiple DHCP relay servers

Multiple DHCP relays can be configured on an interface. After receiving a DHCP request from a client, the FortiGate forwards it to all configured servers simultaneously without waiting for any response. Each server sends back an IP address for the client, but the client usually uses the IP address from the first response that is receives.

This allows the FortiGate to forward DHCP requests to all configured servers simultaneously, reducing wait times and potential bottlenecks.

```
config system interface
    edit <name>
        set dhcp-relay-service {enable | disable}
        set dhcp-relay-ip <ip-address>
    next
end
```

### Example

In this example, two DHCP relay servers are configured on port2, with DHCP relay IP addresses 10.1.1.1 and 10.2.2.1.

**To configure the DHCP relay servers:**

```
config system interface
    edit "port2"
        set dhcp-relay-service enable
        set dhcp-relay-ip 10.1.1.1 10.2.2.1
    next
end
```

**To check the debug messages to verify that the DHCP relay is working:**

```
# diagnose debug application dhcprelay -1
Debug messages will be on for 30 minutes.
# (xid:d7d00b58) L2 socket: received request message from 0.0.0.0:68 to 255.255.255.255 at port2
(xid:d7d00b58) got a DHCPDISCOVER
(xid:d7d00b58) Warning! can't get server id from client message
Insert option(82), len(7)
found route to 10.1.1.1 via 10.1.1.254 iif=6 oif=9/port3, mode=auto, ifname=
(xid:d7d00b58) forwarding dhcp request from 10.10.10.12:67 to 10.1.1.1:67
found route to 10.2.2.1 via 10.2.2.254 iif=6 oif=11/port4, mode=auto, ifname=
(xid:d7d00b58) forwarding dhcp request from 10.10.10.12:67 to 10.2.2.1:67
(xid:d7d00b58) got a DHCPOFFER
(xid:d7d00b58) from server 10.1.1.1
(xid:d7d00b58) sending dhcp reply from 10.10.10.12:67 to 255.255.255.255:68
(xid:d7d00b58) L2 socket: received request message from 0.0.0.0:68 to 255.255.255.255 at port2
(xid:d7d00b58) got a DHCPREQUEST
Insert option(82), len(7)
found route to 10.1.1.1 via 10.1.1.254 iif=6 oif=9/port3, mode=auto, ifname=
(xid:d7d00b58) forwarding dhcp request from 10.10.10.12:67 to 10.1.1.1:67
found route to 10.2.2.1 via 10.2.2.254 iif=6 oif=11/port4, mode=auto, ifname=
(xid:d7d00b58) forwarding dhcp request from 10.10.10.12:67 to 10.2.2.1:67
(xid:d7d00b58) got a DHCPOFFER
(xid:d7d00b58) from server 10.2.2.1
(xid:d7d00b58) sending dhcp reply from 10.10.10.12:67 to 255.255.255.255:68
(xid:d7d00b58) got a DHCPACK
(xid:d7d00b58) from server 10.1.1.1
(xid:d7d00b58) sending dhcp reply from 10.10.10.12:67 to 255.255.255.255:68
```

<!-- page 530 -->
The debug output shows the following information:

| `got a DHCPDISCOVER` `forwarding dhcp request from 10.10.10.12:67 to` `10.1.1.1:67` `forwarding dhcp request from 10.10.10.12:67 to` `10.2.2.1:67` | FortiGate received a DHCPDISCOVER message from the DHCP client and forwarded it to both DHCP servers. |
|---|---|
| `got a DHCPOFFER` `from server 10.1.1.1` | FortiGate received a DHCPOFFER message from server 10.1.1.1. |
| `got a DHCPREQUEST` `forwarding dhcp request from 10.10.10.12:67 to` `10.1.1.1:67` `forwarding dhcp request from 10.10.10.12:67 to` `10.2.2.1:67` | FortiGate received a DHCPREQUEST message from the client and forwarded it to both servers again. |
| `got a DHCPOFFER` `from server 10.2.2.1` | FortiGate received another DHCPOFFER message from server 10.2.2.1. |
| `got a DHCPACK` `from server 10.1.1.1` | FortiGate received a DHCPACK message from server 10.1.1.1. Because the DHCP server 10.1.1.1 was the first to send response, the client accepts the DHCP configuration from this server. |

## DHCP smart relay on interfaces with a secondary IP

DHCP relays can be configured on interfaces with secondary IP addresses. The FortiGate will track the number of unanswered DHCP requests for a client on the interface's primary IP. After three unanswered DHCP requests,

<!-- page 531 -->

the FortiGate will forward DHCP requests to DHCP relays configured under the secondary IP using the secondary IP address as the source. After three unanswered DHCP requests, the FortiGate will return to using the primary IP and restart the process.

```
config system interface
    edit <name>
        set dhcp-smart-relay {enable | disable}
        config secondaryip
            edit <id>
                set secip-relay-ip <secondary_dhcp_relay_IP_1> <secondary_dhcp_relay_IP_2>
            next
        end
    next
end
```

DHCP relay targets under both the primary and secondary IP may be the same or unique. If smart relay is not configured, all requests are forwarded using the primary IP address on the interface.

### Example

In this example, DHCP smart relay is configured on port5 with a DHCP relay IP address of 10.2.2.1.

**To configure DHCP smart relay on interfaces with a secondary IP:**

**1.** Configure DHCP relay on the interfaces:

```
config system interface
    edit "port3"
        set vdom "vdom1"
        set ip 10.2.2.2 255.255.255.0
        set allowaccess ping https ssh snmp http telnet
        set type physical
        set snmp-index 5
    next
    edit "port5"
        set vdom "vdom1"
        set dhcp-relay-service enable
        set dhcp-smart-relay enable
        set ip 5.2.2.1 255.255.255.0
        set allowaccess ping https ssh snmp http
        set type physical
        set snmp-index 7
        set secondary-IP enable
        set dhcp-relay-ip
"10.2.2.1"
        config secondaryip
            edit 1
                set ip 11.2.2.1 255.255.255.0
                set secip-relay-ip "10.2.2.1"
                set allowaccess ping https ssh snmp http
            next
        end
    next
end
```

<!-- page 532 -->
**2.** Verify the debug messages to check that the DHCP relay is working. After three unanswered DHCP requests, the request is forwarded to the secondary IP DHCP relay target:

```
# diagnose debug application dhcprelay -1
Debug messages will be on for 30 minutes.
(xid:7ea80e4b) received request message from 0.0.0.0:68 to 255.255.255.255 at port5
(xid:7ea80e4b) got a DHCPDISCOVER
(xid:7ea80e4b) Warning! can't get server id from client message
Insert option(82), len(7)
found route to 10.2.2.1 via 10.2.2.2 iif=11 oif=9/port3, mode=auto, ifname=
(xid:7ea80e4b) forwarding dhcp request from 5.2.2.1:67 to 10.2.2.1:67
(xid:7ea80e4b) received request message from 0.0.0.0:68 to 255.255.255.255 at port5
(xid:7ea80e4b) got a DHCPDISCOVER
(xid:7ea80e4b) Warning! can't get server id from client message
Insert option(82), len(7)
found route to 10.2.2.1 via 10.2.2.2 iif=11 oif=9/port3, mode=auto, ifname=
(xid:7ea80e4b) forwarding dhcp request from 5.2.2.1:67 to 10.2.2.1:67
(xid:7ea80e4b) received request message from 0.0.0.0:68 to 255.255.255.255 at port5
(xid:7ea80e4b) got a DHCPDISCOVER
(xid:7ea80e4b) Warning! can't get server id from client message
Insert option(82), len(7)
found route to 10.2.2.1 via 10.2.2.2 iif=11 oif=9/port3, mode=auto, ifname=
(xid:7ea80e4b) forwarding dhcp request from 11.2.2.1:67 to 10.2.2.1:67
(xid:7ea80e4b) received request message from 10.2.2.1:67 to 11.2.2.1 at port3
(xid:7ea80e4b) got a DHCPOFFER
(xid:7ea80e4b) from server 10.2.2.1
(xid:7ea80e4b) sending dhcp reply from 11.2.2.1:67 to 255.255.255.255:68
(xid:7ea80e4b) received request message from 0.0.0.0:68 to 255.255.255.255 at port5
(xid:7ea80e4b) got a DHCPREQUEST
Insert option(82), len(7)
found route to 10.2.2.1 via 10.2.2.2 iif=11 oif=9/port3, mode=auto, ifname=
(xid:7ea80e4b) forwarding dhcp request from 11.2.2.1:67 to 10.2.2.1:67
(xid:7ea80e4b) received request message from 10.2.2.1:67 to 11.2.2.1 at port3
(xid:7ea80e4b) got a DHCPACK
(xid:7ea80e4b) from server 10.2.2.1
(xid:7ea80e4b) sending dhcp reply from 11.2.2.1:67 to 255.255.255.255:68
```

<!-- page 533 -->
## FortiGate DHCP works with DDNS to allow FQDN connectivity to leased IP addresses

As clients are assigned IP addresses, they send back information that would be found in an A record to the FortiGate DHCP server, which can take this information and pass it back to a corporate DNS server so that even devices using leased IP address can be reached using FQDNs. You can configure the settings for this feature using the `ddns-update` CLI command and some other DDNS related options. Please refer to *DDNS update* *override* in the DDNS on page 347 topic for further details.
