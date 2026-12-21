---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Network"
title: "DHCP servers and relays"
pages: [607, 644]
---

# DHCP servers and relays

<!-- page 607 -->

A DHCP server dynamically assigns IP addresses to hosts on the network connected to the interface. The host computers must be configured to obtain their IP addresses using DHCP. You can configure one or more DHCP servers on any FortiGate interface.

A DHCP server can be in server or relay mode. In server mode, you can define up to ten address ranges to assign addresses from, and options such as the default gateway, DNS server, lease time, and other advanced settings. In relay mode, the interface forwards DHCP requests from DHCP clients to an external DHCP server

<!-- page 608 -->

and returns the responses to the DHCP clients. The DHCP server must have appropriate routing so that its response packets to the DHCP clients arrive at the unit.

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

- Basic configuration on page 608

- DHCP options on page 612

- DHCP client addressing mode on page 620

- VCI pattern matching for DHCP assignment on page 625

- OUI pattern matching for DHCP assignment on page 626

- DHCP shared subnet on page 628

- Multiple DHCP relay servers on page 630

- DHCP smart relay on interfaces with a secondary IP on page 632

- FortiGate DHCP works with DDNS to allow FQDN connectivity to leased IP addresses on page 634

- Source MAC address retrieval via DHCP Lease Query on page 634

## Basic configuration

The following contains information on basic configurations.

### Configure a DHCP server on an interface

A DHCP server can be configured on an interface in the GUI from *Network > Interfaces*.

<!-- page 609 -->

**To configure a DHCP server in the GUI:**

**1.** Go to *Network > Interfaces*. **2.** Edit an interface. **3.** Enable the *DHCP Server* option and configure the settings. **4.** Click *OK*.

| **Field** | **Description** |
|---|---|
| **Address Range** | By default, the FortiGate unit assigns an address range based on the address of the interface for the complete scope of the address. For example, if the interface address is 172.20.120.230, the default range created is 172.20.120.231 to 172.20.120.254. Select the range and select *Edit* to adjust the range or select *Create New* to add a different range. |
| **Netmask** | Enter the netmask of the addresses that the DHCP server assigns. |
| **Default Gateway** | Select this to use either *Same as Interface IP* or select *Specify* and enter the IP address of the default gateway that the DHCP server assigns to DHCP clients. |
| **DNS Server** | Select this to use *Same as system DNS*, *Same as Interface IP* or select *Specify* and enter the IP address of the DNS server. |
| **Mode** | Select the type of DHCP server FortiGate will be. By default, it is a *Server*. Select *Relay* if needed. When *Relay* is selected, the above configuration is replaced by a field to enter the *DHCP Server IP* address. |
| **DHCP Server IP** | This appears only when *Mode* is *Relay*. Enter the IP address of the DHCP server where FortiGate obtains the requested IP address. |
| **Type** | Select this to use the DHCP in *Regular* or *IPsec* mode. |
| **Additional DHCP Options** | Use this to create new DHCP options. |
| **Add from DHCP Client List** | If the client is currently connected and using an IP address from the DHCP server, you can select this option to select the client from the list. |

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

<!-- page 610 -->
### Configure a DHCP relay on an interface

**To configure a DHCP relay in the GUI:**

**1.** Go to *Network > Interfaces*. **2.** Edit an interface. **3.** Expand the *Advanced* section and set *Mode* to *Relay*. **4.** Enter the *DHCP Server IP*. **5.** Click *OK*.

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

<!-- page 611 -->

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

<!-- page 612 -->
### Viewing information about DHCP server connections

To view information about DHCP server connections, go to *Dashboard > Asset and Identities > DHCP*. On this page you can also add IP addresses to the reserved IP address list.

## DHCP options

When adding a DHCP server, you can include DHCP options. The DHCP options are BOOTP vendor information fields that provide additional vendor-independent configuration parameters to manage the DHCP server. For example, you might need to configure a FortiGate DHCP server that gives out a separate option as well as an IP address, such as an environment that needs to support PXE boot with Windows images. The *Option code* is specific to the application. The documentation for the application indicates the values to use. The *Option code* is a value between 1 and 255.

For detailed information about DHCP options, see RFC 2132, DHCP Options and BOOTP Vendor Extensions.

The FortiOS DHCP server supports up to a maximum of 30 options per DHCP server. These optional fields can be set in either the GUI or CLI.

DHCP server options are not available in transparent mode.

The DHCP options include:

- Common DHCP options on page 612

- Additional DHCP options on page 615

- IP address assignment with relay agent information option on page 618

### Common DHCP options

All FortiGate models come with predefined DHCP options. These DHCP options are widely used and required in most scenarios. The following DHCP options can be set straight from the *DHCP server* section of the *Edit* *Interface* dialog:

| **Option Code** | **Option Name** | **Purpose** |
|---|---|---|
| ***1** | *Netmask* | Assign subnet mask to the DHCP client. |
| ***3** | *Default Gateway* | Assign default gateway to the DHCP client. |
| **6** | *DNS server* | Assign DNS server to the DHCP client. |
| **Option Code** | **Option Name** | **Purpose** |
| **42** | *NTP server* | Assign NTP server to the DHCP client. |
| ***51** | *Lease time* | Lease time for the DHCP client. |
| **138** | *Wireless controllers* | Assign CAPWAP Access Controller addresses to the DHCP client. |
| **150** | *TFTP server(s)* | Assign TFTP server to the DHCP client. |

<!-- page 613 -->

The parameter marked with an asterisk (*) are mandatory and must be filled in.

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

<!-- page 614 -->

### Customizing DHCP lease backup during power cycles

FortiOS allows customization of the backup interval of DHCP leases during power cycles using the `dhcp-lease-backup-interval` command. This provides enhanced control and flexibility, ensuring lease preservation during events like outages or reboots. After a power cycle, expired IP addresses are released from the lease list and unexpired IP addresses are retained.

The backup interval can be set between 10 and 3600 seconds, with the default value being 60.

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

| `ntp-service {local \|` `default \| specify}` | Set the option for assigning NTP servers to DHCP clients: • `local`: the IP address of the interface that the DHCP server is added to |
|---|---|
> becomes the client's NTP server IP address. • `default`: clients are assigned the FortiGate's configured NTP servers. • `specify`: specify up to three NTP servers in the DHCP server configuration.

<!-- page 615 -->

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

- Option 82 on page 617

- Option 77 on page 617

**To configure the DHCP options in the GUI:**

**1.** Go to *Network > Interfaces*, click *Create New* or *Edit* the existing interface. **2.** Enable *DHCP Server*. **3.** Expand the *Advanced* section and select *Create New* under *Additional DHCP options*. **4.** Select a predefined *Option code* from the list or select *Specify* to enter a custom *Option code*. **5.** Configure the rest of the parameters as required and click *OK* to save the options. **6.** Click *OK* to save the setting.

<!-- page 616 -->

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

<!-- page 617 -->

### Option 82

The DHCP relay agent information option (option 82 in RFC 3046) helps protect the FortiGate against attacks such as spoofing (forging) of IP addresses and MAC addresses, and DHCP IP address starvation.

This option is disabled by default. However, when `dhcp-relay-service` is enabled, `dhcp-relay-agent-option` becomes enabled.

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

See IP address assignment with relay agent information option on page 618 for an example.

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

<!-- page 618 -->

### IP address assignment with relay agent information option

Option 82 (DHCP relay information option) helps protect the FortiGate against attacks such as spoofing (or forging) of IP and MAC addresses, and DHCP IP address starvation.

The following CLI commands are included in the `config system dhcp server` > `config reserved-address` command:

| **Command** | **Description** |
|---|---|
| `circuit-id-type {hex \|` `string}` | DHCP option type; hex or string (default). |
| `circuit-id <value>` | Option 82 circuit ID of the client that will get the reserved IP address. Format: *vlan-mod-port* • vlan: VLAN ID (2 bytes) • mod: 1 = snoop, 0 = relay (1 byte) • port: port number (1 byte) |
| `remote-id-type {hex \|` `string}` | DHCP option type; hex or string (default). |
| `remote-id <value>` | Option 82 remote ID of the client that will get the reserved IP address. Format: the MAC address of the client. |
| `type {mac \| option82}` | The DHCP reserved address type; mac (default) or option82. |

**To create an IP address assignment rule using option 82 in the GUI:**

**1.** Go to *Network > Interfaces*. **2.** Edit an existing port, or create a new one.

The port *Role* must be *LAN* or *Undefined*.

**3.** Enable *DHCP Server*. **4.** Configure the address ranges and other settings as needed. **5.** Click *+* to expand the *Advanced* options.

<!-- page 619 -->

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

<!-- page 620 -->
## DHCP client addressing mode

Any FortiGate interface can be configured to obtain an IP address dynamically using DHCP. If you configure DHCP on an interface on the FortiGate, the FortiGate automatically broadcasts a DHCP request from the interface. The interface is configured with the IP address, any DNS server addresses, and the default gateway address that the DHCP server provides.

### Configuring an interface as a DHCP Client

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

<!-- page 621 -->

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

<!-- page 622 -->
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

<!-- page 623 -->

### CoS marking for DHCP client requests

FortiOS supports Class of Service (CoS) marking on locally generated DHCPv4 and DHCPv6 client packets. This can be used when a service provider requires DHCP requests to be transmitted with a specific IEEE 802.1Q priority value.

CoS marking is supported only on VLAN interfaces operating in DHCP or DHCPv6 addressing mode.

**To configure CoS marking for DHCP client requests:**

```
config system interface
    edit <name>
        ...
        set mode dhcp
        set dhcp-egress-cos [cos0 | cos1 | cos2 | cos3 | cos4 | cos5 | cos6 | cos7]
        set role lan
        config ipv6
            set ip6-mode dhcp
            set dhcp6-egress-cos [cos0 | cos1 | cos2 | cos3 | cos4 | cos5 | cos6 | cos7]
        end
        set interface "port2"
        set vlanid 3825
        ...
    next
end
```

| **Option** | **Description** |
|---|---|
| `dhcp-egress-cos [cos0 \|` `cos1 \| cos2 \| cos3 \| cos4` `\| cos5 \| cos6 \| cos7]` | CoS in VLAN tag for outgoing DHCP packets (default = cos0). Available only for VLAN interface in DHCP mode. |
| `dhcp6-egress-cos [cos0 \|` `cos1 \| cos2 \| cos3 \| cos4` `\| cos5 \| cos6 \| cos7]` | CoS in VLAN tag for outgoing DHCPv6 packets (default = cos0). Available only for VLAN interface in DHCPv6 mode. |

### Example

This example shows how to enable CoS marking in VLAN tags for outgoing DHCPv4 or DHCPv6 packets.

<!-- page 624 -->

**To enable CoS marking on a VLAN interface:**

**1.** For a VLAN interface in DHCP mode, enable CoS markings for DHCPv4 and DHCPv6: This example enables `cos6` markings.

```
config system interface
    edit "p2v3825"
        set vdom "root"
        set mode dhcp
        set allowaccess ping
        set dhcp-egress-cos cos6
        set device-identification enable
        set role lan
        set snmp-index 16
        config ipv6
            set ip6-mode dhcp
            set ip6-allowaccess ping
            set dhcp6-egress-cos cos6
        end
        set interface "port2"
        set vlanid 3825
    next
end
```

**2.** Run the sniffer to capture DHCPv4 and DHCPv6 frames and check the CoS field in 802.1Q header:

- DHCPv4:

```
Frame 12: 594 bytes on wire (4752 bits), 594 bytes captured (4752 bits)
Ethernet II, Src: RealtekU_0f:81:e8 (52:54:00:0f:81:e8), Dst: Broadcast
(ff:ff:ff:ff:ff:ff)
802.1Q Virtual LAN, PRI: 6, DEI: 0, ID: 3825
    110. .... .... .... = Priority: Internetwork Control (6)
    ...0 .... .... .... = DEI: Ineligible
    .... 1110 1111 0001 = ID: 3825
    Type: IPv4 (0x0800)
Internet Protocol Version 4, Src: 0.0.0.0, Dst: 255.255.255.255
User Datagram Protocol, Src Port: 68, Dst Port: 67
Dynamic Host Configuration Protocol (Request)
```

- DHCPv6:

```
Frame 616: 160 bytes on wire (1280 bits), 160 bytes captured (1280 bits)
Ethernet II, Src: Fortinet_25:23:ec (e0:23:ff:25:23:ec), Dst: IPv6mcast_01:00:02
(33:33:00:01:00:02)
802.1Q Virtual LAN, PRI: 6, DEI: 0, ID: 3825
    110. .... .... .... = Priority: Internetwork Control (6)
    ...0 .... .... .... = DEI: Ineligible
    .... 1110 1111 0001 = ID: 3825
    Type: IPv6 (0x86dd)
Internet Protocol Version 6, Src: fe80::e223:ffff:fe25:23ec, Dst: ff02::1:2
User Datagram Protocol, Src Port: 546, Dst Port: 547
```

<!-- page 625 -->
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

<!-- page 626 -->
## OUI pattern matching for DHCP assignment

IP addresses can be assigned based on the DHCP client's MAC vendor Organizationally Unique Identifier (OUI), enabling administrators to control IP or IP-range allocation for each device vendor for improved identification and segmentation.

Applicable CLI:

```
config system dhcp server
    edit <id>
        config ip-range
            edit <id>
                ...
                set oui-match [disable | enable]
                set oui-string <oui-string1>, <oui-string2>, ...
                ...
                set vendor {string}
            next
        end
    next
end
```

<!-- page 627 -->
| **Option** | **Description** |
|---|---|
| `oui-match [disable \|` `enable]` | Enable/disable organizationally unique identifier (OUI) matching (default = disabled). When enabled, only DHCP requests with a matching OUI are served with this range. |
| `oui-string <oui-string1>,` `<oui-string2>, ...` | One or more OUI strings in quotes separated by spaces (in format of xx:xx:xx). MAC OUI strings. |
| `vendor {string}` | Vendor this ip-range will be assigned to. |

### Example

In this example, a DHCP server with OUI matching is configured on FortiGate interface port3. The DHCP server will assign IP addresses to clients when the first three bytes of their MAC address match `"00:09:0f"`.

**To configure:**

**1.** On FortiGate, configure a DHCP server:

```
config system dhcp server
    edit 1
        set dns-service default
        set default-gateway 10.2.2.1
        set netmask 255.255.255.0
        set interface "port3"
        config ip-range
            edit 1
                set start-ip 10.2.2.10
                set end-ip 10.2.2.10
                set oui-match enable
                set oui-string "00:09:0f"
                set vendor "FGT-B-test"
            next
        end
        set timezone-option default
    next
end
```

<!-- page 628 -->
**2.** On the client, enable DHCP mode to receive an IP address. **3.** On FortiGate, view the assigned IP addresses: In this example, a client with MAC address `00:09:0f:09:00:00` received an IP address from the defined range for the vendor because the first three bytes of the client MAC address match the OUI string.

```
# execute dhcp lease-list
port3
  IP
                MAC-Address
                                        Hostname
                                                           VCI
                                                                               SSID
     AP
                         SERVER-ID
                                             Expiry
  10.2.2.10
                00:09:0f:09:00:00
                                        FGT_B
                                                           FortiGate-201F
                         1
                                             Mon Apr 27 11:02:15 2026
```

**4.** View events logs to find OUI-based IP assignments in the DHCP lease logs:

```
6: date=2026-04-20 time=11:02:16 eventtime=1776708135186349222 tz="-0700" logid="0100026001"
type="event" subtype="system" level="information" vd="vdom1" logdesc="DHCP Ack log"
interface="port3" dhcp_msg="Ack" mac="00:09:0F:09:00:00" ip=10.2.2.10 lease=604800
hostname="FGT_B" vendor="FGT-B-test" msg="DHCP server sends a DHCPACK"
7: date=2026-04-20 time=11:02:11 eventtime=1776708130178098624 tz="-0700" logid="0100026001"
type="event" subtype="system" level="information" vd="vdom1" logdesc="DHCP Ack log"
interface="port3" dhcp_msg="Ack" mac="00:09:0F:09:00:00" ip=10.2.2.10 lease=604800
hostname="FGT_B" vendor="FGT-B-test" msg="DHCP server sends a DHCPACK"
8: date=2026-04-20 time=11:01:45 eventtime=1776708104950754436 tz="-0700" logid="0100026002"
type="event" subtype="system" level="information" vd="vdom1" logdesc="DHCP Release log"
interface="port3" dhcp_msg="Release" mac="00:09:0F:09:00:00" ip=10.2.2.10 hostname="FGT_B"
msg="DHCP server receives a DHCPRELEASE"
```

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

In this example, there are two DHCP servers configured on the FortiGate. The first two clients (1 and 2) get their IP from the DHCP server 1. Once the DHCP server 1's IP pool is exhausted, subsequent clients (3 and 4) get their

<!-- page 629 -->

IP from DHCP server 2.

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

**2.** Verify the DHCP lease list:

<!-- page 630 -->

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

<!-- page 631 -->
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

<!-- page 632 -->
The debug output shows the following information:

| `got a DHCPDISCOVER` `forwarding dhcp request from 10.10.10.12:67 to` `10.1.1.1:67` `forwarding dhcp request from 10.10.10.12:67 to` `10.2.2.1:67` | FortiGate received a DHCPDISCOVER message from the DHCP client and forwarded it to both DHCP servers. |
|---|---|
| `got a DHCPOFFER` `from server 10.1.1.1` | FortiGate received a DHCPOFFER message from server 10.1.1.1. |
| `got a DHCPREQUEST` `forwarding dhcp request from 10.10.10.12:67 to` `10.1.1.1:67` `forwarding dhcp request from 10.10.10.12:67 to` `10.2.2.1:67` | FortiGate received a DHCPREQUEST message from the client and forwarded it to both servers again. |
| `got a DHCPOFFER` `from server 10.2.2.1` | FortiGate received another DHCPOFFER message from server 10.2.2.1. |
| `got a DHCPACK` `from server 10.1.1.1` | FortiGate received a DHCPACK message from server 10.1.1.1. Because the DHCP server 10.1.1.1 was the first to send response, the client accepts the DHCP configuration from this server. |

## DHCP smart relay on interfaces with a secondary IP

DHCP relays can be configured on interfaces with secondary IP addresses. The FortiGate will track the number of unanswered DHCP requests for a client on the interface's primary IP. After three unanswered DHCP requests, the FortiGate will forward DHCP requests to DHCP relays configured under the secondary IP using the secondary IP address as the source. After three unanswered DHCP requests, the FortiGate will return to using the primary IP and restart the process.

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

<!-- page 633 -->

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

<!-- page 634 -->
## FortiGate DHCP works with DDNS to allow FQDN connectivity to leased IP addresses

As clients are assigned IP addresses, they send back information that would be found in an A record to the FortiGate DHCP server, which can take this information and pass it back to a corporate DNS server so that even devices using leased IP address can be reached using FQDNs. You can configure the settings for this feature using the `ddns-update` CLI command and some other DDNS related options. Please refer to *DDNS update* *override* in the DDNS on page 433 topic for further details.

## Source MAC address retrieval via DHCP Lease Query

FortiGate can retrieve a client's MAC address from its IP address even when the client sits on a different Layer 2 network. When the client sits on a different Layer 2 network, FortiGate uses DHCP Lease Query (RFC 4388) to retrieve the MAC address associated with a client IP and then performs MAB as normal. The lease query can be sent to an external (remote) DHCP server through DHCP proxy, or answered internally when the FortiGate itself is the DHCP server holding the client's lease.

<!-- page 635 -->

### How it works

DHCP Lease Query (RFC 4388) is a networking mechanism used to retrieve the MAC address associated with a known IP address by querying the DHCP server's lease database. It is useful when the client's Layer 2 information is unavailable, for example when the ARP table does not contain the required MAC address, allowing the system to correlate an IP address with the corresponding DHCP client.

### CLI syntax

```
config user setting
    set auth-src-mac-dhcp-leasequery {disable | internal | external}
end
```

| **Parameter** | **Description** | **Values / Default** |
|---|---|---|
| `auth-src-mac-dhcp-` `leasequery` | Enable/disable source MAC retrieval through DHCP lease query, which works together with DHCP proxy/server. | `disable` \| `internal` \| `external` Default: `disable` |

| `disable` | Disable source MAC retrieval through DHCP lease query when MAC is not available. | — |
|---|---|---|
| `internal` | Enable internal source MAC retrieval through DHCP lease query when MAC is not available (queries the internal `dhcps` server). | — |
| `external` | Enable external source MAC retrieval through DHCP lease query when MAC is not available (queries the external server via `dhcprelay`). | — |

**Supporting settings used by this feature**

```
config system settings
    set dhcp-proxy enable
    set dhcp-server-ip <remote DHCP server IP>
end
config system interface
    edit <name>
        set security-mode captive-portal
        set security-mac-auth-bypass enable
        set security-groups <group>
    next
end
```

| **Parameter** | **Description** | **Values / Default** |
|---|---|---|
| `dhcp-proxy` | Enable DHCP proxy so FortiGate relays DHCP toward the remote server. Required for `external` lease query. | `enable` \| `disable` Default: `disable` |
| **Parameter** | **Description** | **Values / Default** |
| `dhcp-server-ip` | IP address of the external/remote DHCP server that will be queried. | `<IPv4 address>` |
| `security-mode` | Interface security mode; set to `captive-portal` for this use case. | `captive-portal` |
| `security-mac-` `auth-bypass` | Enable MAC Authentication Bypass on the captive portal interface. | `enable` \| `disable` Default: `disable` |
| `security-groups` | User group(s) authorized through the captive portal / MAB. | `<group name>` |

<!-- page 636 -->

When the FortiGate itself serves the client's lease, `dhcp-proxy` and `dhcp-server-ip` are not required; instead, a local DHCP server is configured on the captive portal interface and `auth-src-mac-dhcp-leasequery` is set to `internal`.

```
config system dhcp server
    edit <id>
        set default-gateway <gateway IP>
        set netmask <mask>
        set interface <name>
        config ip-range
            edit 1
                set start-ip <first IP>
                set end-ip <last IP>
            next
        end
    next
end
```

### Example 1: MAB for a captive portal client on a remote subnet with an external DHCP server

A corporate client PC sits behind a corporate switch and router, on a different Layer 2 network than the FortiGate. It obtains its IP address from a remote DHCP server. The FortiGate `port3` interface runs a captive portal with MAC Authentication Bypass against a RADIUS server. Because the client is off-subnet, its MAC address is absent from the FortiGate neighbor table, so the FortiGate issues a DHCP lease query to the remote DHCP server to learn the MAC address and complete MAB.

### Topology

<!-- page 637 -->

### Pre-requisites

- A RADIUS server reachable by the FortiGate (`172.16.200.55` in this example).

- A remote DHCP server that supports DHCP Lease Query (RFC 4388) and holds the client's lease (`10.1.100.92` in this example).

- The client is on a subnet other than the captive portal interface subnet.

### Configuration Steps

**1. Confirm the client obtains its address from the remote DHCP server.** On the client, check the network connection details — note the physical (MAC) address, the IPv4 address, and the IPv4 DHCP server.

**2. Configure the RADIUS server, user group, captive portal interface, DHCP proxy, and lease query.** Set up the RADIUS server and user group as usual. On the interface where the captive portal is required, enable MAC authentication bypass and assign the security group. Under `config system settings`, enable DHCP proxy and set the DHCP server IP to the external DHCP server. Under `config user setting`, set DHCP lease query to `external`.

<!-- page 638 -->

**3. Connect the client through the captive portal.** The FortiGate first checks the neighbor table for the client's MAC address. If it is not found, a DHCP lease query is sent to the DHCP server to retrieve the client's MAC address for MAB authentication. Once the FortiGate obtains the MAC address, it uses it for MAC authentication bypass, allowing the client's traffic to pass through the firewall and reach the Internet.

### Configuration

```
config user radius
    edit "RadiusServer"
        set uuid a123d68e-a178-51f1-e555-bc5615c9e5e1
        set server "172.16.200.55"
        set secret *************
    next
end
config user group
    edit "SSO_Guest_Users"
        set uuid aa21cc5e-a174-51f1-9d8e-595a20f0bc98
    next
    edit "EmployeeGroup"
        set uuid b077e2ba-a178-51f1-0597-2803c8d07245
        set member "RadiusServer"
    next
end
config system interface
    edit "port3"
        set vdom "vdom1"
        set ip 10.2.2.2 255.255.255.0
        set allowaccess ping https ssh snmp http telnet fgfm radius-acct probe-response fabric ftm
speed-test scim
        set type physical
        set security-mode captive-portal
        set security-mac-auth-bypass enable
        set security-groups "EmployeeGroup"
        set snmp-index 5
    next
end
config system settings
    set dhcp-proxy enable
    set dhcp-server-ip 10.1.100.92
    set ike-tcp-service disable
end
config user setting
    set auth-type http https ftp telnet
    set auth-cert "Fortinet_Factory"
    set auth-src-mac disable
    set auth-src-mac-dhcp-leasequery external
    set auth-timeout 10
end
```

<!-- page 639 -->
### Results / output

After the client connects, the FortiGate authenticates it by MAC address. In *Dashboard > Network Monitor >* *Firewall Users*, the client appears as an authenticated firewall user whose user name is the MAC address learned through the DHCP lease query (`00-0c-29-99-9f-db`), with IP address `10.1.100.210` and user group `EmployeeGroup`:

| **Field** | **Value** |
|---|---|
| User Name | `00-0c-29-99-9f-db` (MAC address retrieved by DHCP lease query) |
| IP Address | `10.1.100.210` |
| User Group | `EmployeeGroup` |
| Duration | 47s |
| Traffic Volume | 79.22 KiB |
| Method | Firewall |

<!-- page 640 -->

### Example 2: MAB for a captive portal client on a remote subnet using the local FortiGate DHCP server

The same corporate client PC sits behind a corporate switch and router, on a different Layer 2 network than the FortiGate. In this case there is no external DHCP server — the FortiGate itself acts as the DHCP server and serves addresses in the client's remote subnet, with the corporate router relaying DHCP toward it. The FortiGate `port3` interface runs a captive portal with MAC Authentication Bypass against a RADIUS server. Because the client is off-subnet, its MAC address is absent from the FortiGate neighbor table, so the FortiGate performs an internal DHCP lease query against its own lease database to learn the MAC address and complete MAB.

### Topology

### Pre-requisites

- A RADIUS server reachable by the FortiGate (`172.16.200.55` in this example).

- A DHCP server configured on the FortiGate that holds the client's lease (range `10.1.100.131`–`10.1.100.133` in this example).

- The client is on a subnet other than the captive portal interface subnet, with the intermediate router relaying DHCP to the FortiGate.

### Configuration

**1. Confirm the client obtains its address from the FortiGate DHCP server.** On the client, check the network connection details: the physical (MAC) address is `00-0C-29-99-9F-DB`, the IPv4 address is `10.1.100.132`, and the IPv4 DHCP server is the FortiGate at `10.2.2.2`.

<!-- page 641 -->

The corresponding lease is visible on the FortiGate in *Dashboard > Network Monitor > DHCP*, showing device `Tom-Desktop` at `10.1.100.132` on `port3` with MAC `00:0c:29:99:9f:db`:

**2. Configure the RADIUS server, user group, captive portal interface, local DHCP server, and lease** **query.** Set up the RADIUS server and user group as usual. On the interface where the captive portal is required, enable MAC authentication bypass and assign the security group. Configure the DHCP server under `config system dhcp server` for the client subnet. Under `config user setting`, set DHCP lease query to `internal`.

<!-- page 642 -->

**3. Connect the client through the captive portal.** The FortiGate first checks the neighbor table for the client's MAC address. If it is not found, it queries its own local DHCP server lease database to retrieve the client's MAC address for MAB authentication. Once the MAC address passes MAB authentication, the client's traffic is allowed through the firewall to reach the Internet.

### Configuration

```
config user radius
    edit "RadiusServer"
        set uuid a123d68e-a178-51f1-e555-bc5615c9e5e1
        set server "172.16.200.55"
        set secret *************
    next
end
config user group
    edit "SSO_Guest_Users"
        set uuid aa21cc5e-a174-51f1-9d8e-595a20f0bc98
    next
    edit "EmployeeGroup"
        set uuid b077e2ba-a178-51f1-0597-2803c8d07245
        set member "RadiusServer"
    next
end
config system interface
    edit "port3"
        set vdom "vdom1"
        set ip 10.2.2.2 255.255.255.0
        set allowaccess ping https ssh snmp http telnet fgfm radius-acct probe-response fabric ftm
speed-test scim
        set type physical
        set security-mode captive-portal
        set security-mac-auth-bypass enable
        set security-groups "EmployeeGroup"
        set snmp-index 5
    next
end
config user setting
    set auth-type http https ftp telnet
    set auth-cert "Fortinet_Factory"
    set auth-src-mac disable
    set auth-src-mac-dhcp-leasequery internal
    set auth-timeout 10
end
config system dhcp server
    edit 1
        set forticlient-on-net-status disable
        set dns-service default
        set default-gateway 10.1.100.1
        set netmask 255.255.255.0
        set interface "port3"
        config ip-range
            edit 1
                set start-ip 10.1.100.131
                set end-ip 10.1.100.133
            next
        end
    next
end
```

<!-- page 643 -->
### Results / output

After the client connects, the FortiGate authenticates it by MAC address. In *Dashboard > Network Monitor >* *Firewall Users*, the client appears as an authenticated firewall user whose user name is the MAC address learned through the internal DHCP lease query (`00-0c-29-99-9f-db`), with IP address `10.1.100.132` and user group `EmployeeGroup`:

| **Field** | **Value** |
|---|---|
| User Name | `00-0c-29-99-9f-db` (MAC address retrieved by internal DHCP lease query) |
| IP Address | `10.1.100.132` |
| User Group | `EmployeeGroup` |
| **Field** | **Value** |
| Duration | 4m 28s |
| Traffic Volume | 114.15 KiB |
| Method | Firewall |

<!-- page 644 -->
