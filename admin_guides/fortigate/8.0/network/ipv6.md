---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Network"
title: "IPv6"
pages: [994, 1108]
---

# IPv6

<!-- page 994 -->

From an administrative point of view IPv6 works almost the same as IPv4 in FortiOS. The primary difference is the use of IPv6 format for addresses. See IPv6 overview on page 995 for more information.

By default, the IPv6 settings are not displayed in the GUI.

**To enable IPv6 in the GUI:**

**1.** Go to *System > Feature Visibility*. **2.** Search for and enable *IPv6*. **3.** Click *Apply*.

Once enabled, you will be able to use IPv6 addresses as well as the IPv4 addressing for the following FortiGate firewall features which are not limited to:

- Interfaces

- DHCP Server

- DHCP Relay

- DNS

- Static Routes

- Firewall Policy

- NAT

- Addresses

- Virtual IPs

- IP Pools

- IPsec VPN

- GRE over IPsec

This section also contains the following topics:

- IPv6 overview on page 995

- IPv6 quick start on page 996

- Neighbor discovery proxy on page 1000

- IPv6 address assignment on page 1001

- NAT66, NAT46, NAT64, and DNS64 on page 1017

<!-- page 995 -->

- DHCPv6 relay on page 1036

- IPv6 tunneling on page 1037

- IPv6 Simple Network Management Protocol on page 1048

- Dynamic routing in IPv6 on page 1051

- IPv6 configuration examples on page 1053

## IPv6 overview

Internet Protocol version 6 (IPv6) is the latest version of the Internet Protocol (IP) and was developed to address the limitations of its predecessor, IPv4. The primary issue with IPv4 is its limited number of addresses, which are based on a 32-bit scheme and have a theoretical limit of 2 to the power of 32. In contrast, IPv6 uses a 128-bit address scheme, allowing for a much larger theoretical limit of 2 to the power of 128 addresses.

In simpler terms:

- IPv4 can support 4 294 967 296 addresses.

- IPv6 can support 340 282 366 920 938 463 463 374 607 431 768 211 456 addresses.

In addition to the expanded number of addresses, some of the other benefits of IPv6 include:

- More efficient routing due to reduction in the size of routing tables. This is achieved through hierarchical address allocation, which allows for more efficient routing of data packets.

- Reduced management requirements by supporting stateless auto-reconfiguration of hosts. This means that devices can automatically configure their network settings without the need for manual intervention.

- Improved methods to change Internet Service Providers. With IPv6, it is easier for users to switch between different ISPs without experiencing any service disruption.

- Better mobility support by providing seamless connection. This means that devices can move between different networks without losing their connection.

- Multi-homing. This allows a device to have multiple network connections, providing increased reliability and redundancy.

- Improved security with built-in support for IPsec. IPsec is a security protocol that provides authentication and encryption for data transmitted over a network.

- IPv6 offers scoped addresses with link-local, unique local, and global address spaces. This allows for more flexible addressing and improved network organization.

| **Address Type** | **Notation** | **Description** | **Example** |
|---|---|---|---|
| Link-local Unicast* | FE80::/10 | Designed for use on a local link and are automatically configured on all interfaces. These addresses are not routable. | FE80::1 |
| Unique Local Unicast | FC00::/7 | Similar to IPv4 private addresses and can be used on your own network. They are not routable globally. | FC00::1 FD00::1 |
| Global Unicast | 2001::/3 | Similar to IPv4 public addresses and can be used on the Internet. They are routable globally. | 2001::1 3000::1 |

* Link-local Unicast can be manually configured in an interface's IPv6 setting using `ip6-link-local`.

<!-- page 996 -->

When a manual link-local address is applied, the system automatically removes the default auto-generated IPv6 link-local address, preventing multiple link-local addresses from co-existing.

**To manually configure:**

**1.** Set the IPv6 link-local address of port1, and then check the address list:

```
config system interface
    edit port1
        config ipv6
            set ip6-address 2000:172:16:200::1/64
            set ip6-allowaccess ping
            set ip6-link-local fe80::1111/64
        end
    next
end
# diagnose ipv6 address list | grep port1
dev=7 devname=port1 flag=P scope=0 prefix=64 addr=2000:172:16:200::1 preferred=4294967295
valid=4294967295 cstamp=10042 tstamp=10042
dev=7 devname=port1 flag=P scope=253 prefix=64 addr=fe80::1111 preferred=4294967295
valid=4294967295 cstamp=260034 tstamp=260034
```

See Internet Protocol Version 6 Address Space for more information.

## IPv6 quick start

This section provides an introduction to setting up a few basic IPv6 settings on the FortiGate. See Summary of steps on page 33 for more information about basic FortiGate administration.

This chapter provides instructions for basic IPv6 configuration that should work in most cases, regardless of whether the device has an existing IPv4 configuration or is a new FortiGate device.

The topics covered in this section include:

- Configuring an interface on page 997

- Configuring the default route on page 997

- Configuring the DNS on page 998

- Configuring the address object on page 998

- Configuring the address group on page 998

- Configuring the firewall policy on page 999

Before starting, make sure to enable the IPv6 feature.

**To enable IPv6 in the GUI:**

**1.** Go to *System > Feature Visibility*. **2.** Search for and enable *IPv6*. **3.** Click *Apply*. See IPv6 quick start example on page 1054 for a sample configuration.

<!-- page 997 -->

### Configuring an interface

**To configure an interface in the GUI:**

**1.** Go to *Network > Interfaces*. **2.** Select an interface and click *Edit*. **3.** In the *Address* section, enter the *IPv6 Address/Prefix*. **4.** In the *Administrative Access* section, select the IPv6 access options as needed (such as *PING*, *HTTPS*, and *SSH*). **5.** Click *OK*.

**To configure an interface in the CLI:**

```
config system interface
    edit <interface name>
        config ipv6
            set ip6-address <IPv6 prefix>
            set ip6-allowaccess {ping | https | ssh | snmp | http | telnet | fgfm | fabric | scim
| probe-response}
        end
    next
end
```

### Configuring the default route

Setting the default route enables basic routing to allow the FortiGate to return traffic to sources that are not directly connected. The gateway address should be your existing router or L3 switch that the FortiGate is connected to. Set the interface to be the interface the gateway is connected to.

**To configure the default route in the GUI:**

**1.** Go to *Network > Static Routes*. **2.** Click *Create New > IPv6 Static Route*. **3.** Leave the *Destination* prefix as ::/0. This is known as a default route, since it would match any IPv6 address. **4.** Enter the *Gateway Address*. **5.** Select an *Interface*. **6.** Click *OK*.

**To configure the default route in the CLI:**

```
config router static6
    edit 0
        set gateway <IPv6 address>
        set device <interface name>
    next
end
```

<!-- page 998 -->
### Configuring the DNS

**To configure a DNS domain list in the GUI:**

**1.** Go to *Network > DNS*. **2.** Under *IPv6 DNS Settings*, configure the primary and secondary DNS servers as needed. **3.** Click *Apply*.

**To configure a DNS domain list in the CLI:**

```
config system dns
    set ip6-primary <IPv6 address>
    set ip6-secondary <IPv6 address>
end
```

### Configuring the address object

Addresses define sources and destinations of network traffic and can be used in many functions such as firewall policies, ZTNA, and so on. When creating an IPv6 address object, several different types of addresses can be specified similar to IPv4 addresses. See Address types on page 2313 for more information.

**To configure an IPv6 address in the GUI:**

**1.** Go to *Policy & Objects > Addresses* and select *IPv6 Address*. **2.** Select *Create new*. **3.** Enter a *Name* for the address object. **4.** In the *Type* field, select one of the types from the dropdown menu. **5.** Configure the rest of the settings as required. **6.** Click *OK*.

**To configure an IPv6 address in the CLI:**

```
config firewall address6
    edit <name>
        set type {ipprefix | iprange | fqdn | geography | dynamic | template | mac | route-tag}
    next
end
```

### Configuring the address group

Address groups are designed for ease of use in the administration of the device. See Address group on page 2338 for more information.

<!-- page 999 -->

**To create an address group:**

**1.** Go to *Policy & Objects > Addresses* and select *IPv6 Address Group*. **2.** Go to *Create new*. **3.** Enter a *Name* for the address object. **4.** Select the *+* in the *Members* field. The *Select Entries* pane opens. **5.** Select members of the group. It is possible to select more than one entry. Select the *x* icon in the field to remove an entry. **6.** Enter any additional information in the *Comments* field. **7.** Click *OK*.

**To configure an address group in the CLI:**

```
config firewall addrgrp6
    edit <name>
        set member <name>
    next
end
```

### Configuring the firewall policy

A firewall policy must be in place for any traffic that passes through a FortiGate. See Firewall policy on page 2109 for more information.

**To create a firewall policy in the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy*. **2.** Enter a *Name* and configure the following necessary settings:

| **Incoming Interface** | Incoming (ingress) interface |
|---|---|
| **Outgoing Interface** | Outgoing (egress) interface |
| **Source** | Source IPv6 address name and address group names |
| **Destination** | Destination IPv6 address name and address group names |
| **Schedule** | Schedule name |
| **Service** | Service and service group names |
| **Action** | Policy action |

**To configure a firewall policy in the CLI:**

```
config firewall policy
    edit <policyid>
        set srcintf <name>
        set dstintf <name>
        set action {accept | deny}
        set srcaddr6 <name>
        set dstaddr6 <name>
        set schedule <name>
        set service <name>
    next
end
```

<!-- page 1000 -->
See IPv6 quick start example on page 1054 for a sample configuration.

## Neighbor discovery proxy

This feature provides support for proxying the IPv6 Neighbor Discovery Protocol (NDP) to allow the following ICMP messages to be forwarded between upstream and downstream interfaces.

| **Message type** | **Function** |
|---|---|
| Router Solicitation (RS) | Used by hosts to find any routers in a local segment and to request that they advertise their presence on the network. |
| Router Advertisement (RA) | Used by an IPv6 router to advertise its presence on the network. |
| Neighbor Solicitation (NS) | Sent by a host to determine a remote host’s link layer IPv6 address. Verifies the reachability of the neighbor or remote host in the Neighbor Discovery (ND) table |
| Neighbor Advertisement (NA) | Message used by the host to respond to an NS message. If an NS message is received by a remote host, it reciprocates with an NA message to the originating host. Additionally, this message is used by a host to announce a link layer address change. |
| Network Redirect | Message used by IPv6 routers to notify an originating host of a more optimal next-hop address for a specific destination. Only routers can send redirect messages. Redirect messages are exclusively processed by hosts. |

Typically only one interface receives RA traffic, and the interface is automatically considered the upstream interface.

The Neighbor Discovery Protocol (NDP) is a layer 2 protocol that performs several tasks to improve the efficiency and consistency of data transmission across multiple networks and processes. NDP uses ICMPv6 messages to perform the following tasks:

- Stateless auto-configuration: This enables the auto-configuration of IPv6 addresses without the need for a DHCP server. This means that each host on the network can automatically configure its unique IPv6 link-local address and global unicast address.

- Address Resolution: NDP performs a function similar to IPv4's Address Resolution Protocol (ARP), but instead of using ARP, it uses NDP to dynamically resolve IPv6 addresses to their corresponding MAC addresses. Neighbor Unreachability Detection (NUD): This function detects when a host is no longer reachable,

-  allowing for more efficient routing and data transmission.

<!-- page 1001 -->

Duplicate Address Detection (DAD): This function verifies that there is no duplication of unicast IPv6

-  addresses in the network, ensuring that each host has a unique address.

Configure ND proxy in the CLI using the following syntax:

```
config system nd-proxy
    set status {enable|disable}
    set member <interface> <interface> [<interface>...]
end
```

| **Option** | **Description** |
|---|---|
| status | Enable/disable the use of neighbor discovery proxy. |
| member | List of interfaces using the neighbor discovery proxy. |

In this example, the client is connected to a FortiGate device that is configured as an ND (Neighbor Discovery) proxy. Port1 is the upstream interface that receives Router Advertisement (RA) traffic, and port5 is the downstream interface that connects to the client. This setup allows the FortiGate device to facilitate communication between the client and the IPv6 router.

**To configure ND Proxy on FortiGate:**

**1.** Enable address auto-configuration on the upstream interface:

```
config system interface
    edit "port1"
        config ipv6
            set autoconf enable
        end
    next
end
```

**2.** Enable ND proxy on the interfaces:

```
config system nd-proxy
   set status enable
   set member "port1" "port5"
end
```

See RFC 4389 for more information on Neighbor Discovery Proxies (ND Proxy).

## IPv6 address assignment

On the FortiGate, an interface can use the following methods to obtain an IPv6 address:

<!-- page 1002 -->

| **Method** | **Overview** |
|---|---|
| IPv6 stateless address auto- configuration (SLAAC) on page 1002 | • Enables each network host to auto-configure a unique IPv6 address. • The lack of a state eliminates the need for a centralized server, thereby simplifying network management. • SLAAC does not provide DNS server addresses to hosts. |
| DHCPv6 stateful server on page 1004 | • Provides IPv6 addresses and additional information to hosts, such as a DNS server list and a domain name. • Offers more control to the administrator in assigning addresses, but requires extra configuration. |
| SLAAC with DHCPv6 stateless server on page 1008 | • Combines the benefits of SLAAC and DHCPv6. • Enables each host on the network to auto-configure a unique IPv6 address and allows them to obtain additional information, such as a DNS server list and a domain name. |
| IPv6 prefix delegation on page 1011 | • Enables internet service providers (ISPs) to provide organizations with a block of addresses that can be distributed throughout their network. |

Deciding which method to employ should be based on the requirements of your system and your overall IT practice.

You can configure IPv6 using the CLI. To configure IPv6 using the GUI, ensure IPv6 is enabled in the GUI. Go to *System > Feature Visibility*. Search for and enable *IPv6*.

### IPv6 stateless address auto-configuration (SLAAC)

FortiGate can easily obtain an IPv6 address on any given interface using SLAAC (stateless address auto-configuration). SLAAC is designed only for IP assignments and does not provide DNS server addresses to hosts. See RFC 4862 for more information.

Use one of the following options to obtain a DNS server address:

- DHCPv6 stateful server on page 1004

- SLAAC with DHCPv6 stateless server on page 1008

In this example, the Enterprise Core FortiGate is connected to the First Floor FortiGate. The Enterprise Core FortiGate has SLAAC enabled, which allows the First Floor FortiGate to automatically obtain an IPv6 address using the auto-configuration IPv6 address option.

**To enable IPv6 auto-configuration in the GUI:**

**1.** Configure SLAAC on the Enterprise Core FortiGate: **a.** Go to *Network > Interfaces* and edit port5. **b.** Configure the following settings:

<!-- page 1003 -->

| **IPv6 addressing mode** | Manual |
|---|---|
| **IPv6 Address/Prefix** | 2001:db8:d0c:1::1/64 |
| **Stateless Address Auto-** **configuration (SLAAC)** | Enable |
| **IPv6 prefix list** | Enable |
| **IPv6 prefix** | 2001:db8:d0c:1::/64 |

**c.** Click *OK*. **2.** Configure the First Floor FortiGate to automatically obtain an IPv6 address: **a.** Go to *Network > Interfaces* and edit port5. **b.** Enable *Auto configure IPv6 address*. The First Floor FortiGate uses the prefix that it obtains from the Enterprise Core FortiGate interface, and automatically generates an IPv6 address. **3.** Verify that the First Floor FortiGate automatically generated an IPv6 address: **a.** Go to *Network > Interfaces* and edit port5. The *IPv6 Address/Prefix* field is prepopulated with an IPv6 address.

**To enable IPv6 auto-configuration in the CLI:**

**1.** Configure SLAAC on the Enterprise Core FortiGate:

```
config system interface
    edit "port5"
        config ipv6
            set ip6-address 2001:db8:d0c:1::1/64
            set ip6-send-adv enable
            config ip6-prefix-list
                edit 2001:db8:d0c:1::/64
                next
            end
        end
    next
end
```

**2.** Configure the First Floor FortiGate to automatically obtain an IPv6 address:

```
config system interface
    edit "port5"
        config ipv6
            set autoconf enable
        end
    next
end
```

**3.** Verify that the First Floor FortiGate automatically generated an IPv6 address:

```
# diagnose ipv6 address list | grep port5
dev=4 devname=port5 flag= scope=0 prefix=64 addr=2001:db8:d0c:1:20c:29ff:fe4d:f83d
preferred=604419 valid=2591619 cstamp=976270 tstamp=979470
```

<!-- page 1004 -->
### DHCPv6 stateful server

Similar to a DHCPv4 server, a DHCPv6 server is stateful. It can track client/server states, assign IP addresses to clients, and maintain full control over the process. In addition to assigning IP addresses, a DHCP server can also provide DNS server addresses. However, this IP address assignment method does not support failover protection. If the DHCPv6 server fails, hosts are unable to obtain an IPv6 address, and the network ceases to function. Furthermore, DHCPv6 does not provide gateway information. See RFC 3315 for more information.

DHCPv6 server/client can accommodate multiple DHCP options, including fqdn, hex (default), ip6, and string. Option 16 or Vendor Class Option is also supported, which allows IP pools and options to be assigned based on VCI matching for DHCPv6 server and client.

### Example: basic configuration

In this example, the Enterprise Core FortiGate is connected to the First Floor FortiGate. The Enterprise Core FortiGate has a stateful DHCPv6 server configured that allows the First Floor FortiGate to automatically obtain an IPv6 address and DNS server address using the DHCP option.

**To configure a DHCPv6 stateful server in the GUI:**

**1.** Configure the Enterprise Core FortiGate with DHCPv6 stateful server: **a.** Go to *Network > Interfaces* and edit port5. **b.** Configure the following settings:

| **DHCPv6 Server** | Enable |
|---|---|
| **IPv6 subnet** | 2001:db8:d0c:1::/64 |
| **DNS service** | Same as System DNS |
| **Stateful server.** | Enable |
| **IP mode** | IP range |
| **Address range** | 2001:db8:d0c:1::a to 2001:db8:d0c:1::f |

**c.** Click *OK*. **2.** Configure the First Floor FortiGate to obtain an IPv6 address using DHCP: **a.** Go to *Network > Interfaces* and edit port5. **b.** Set *IPv6 addressing mode* to *DHCP*. **c.** Click *OK*. **3.** Verify that the First Floor FortiGate obtained an IPv6 address and DNS server address from the DHCPv6 server: **a.** Go to *Network > Interfaces* and edit port5. The *Obtained IP/Netmask* and *Acquired DNS* fields are populated with an IPv6 address.

<!-- page 1005 -->

**To configure a DHCPv6 stateful server in the CLI:**

**1.** Configure the Enterprise Core FortiGate with DHCPv6 stateful server:

```
config system dhcp6 server
    edit 1
        set dns-service default
        set subnet 2001:db8:d0c:1::/64
        set interface "port5"
        config ip-range
            edit 1
                set start-ip 2001:db8:d0c:1::a
                set end-ip 2001:db8:d0c:1::f
            next
        end
    next
end
```

**2.** Configure the First Floor FortiGate to obtain an IPv6 address using DHCP:

```
config system interface
    edit "port5"
        config ipv6
            set ip6-mode dhcp
        end
    next
end
```

**3.** Verify that the First Floor FortiGate obtained an IPv6 address and DNS server address from the DHCPv6 server:

```
# diagnose ipv6 address list | grep port5
dev=4 devname=port5 flag=P scope=0 prefix=128 addr=2001:db8:d0c:1::a preferred=4294967295
valid=4294967295 cstamp=1298969 tstamp=1298969ip6-address
# dia test application dnsproxy 3
worker idx: 0
VDOM: root, index=0, is primary, vdom dns is enabled, pip-0.0.0.0 dns_log=1
dns64 is disabled
DNS servers:
2001:db8:d0c:1::ff:53 vrf=0 tz=0 encrypt=none req=1 to=1 res=0 rt=0 ready=1 timer=0 probe=0
failure=1 last_failed=19812
```

### Example: multiple DHCP options

The DHCPv6 server/client can accommodate multiple (more than three) DHCP options: fqdn, hex (default), ip6, and string.

**To configure the options and IP range when the FortiGate is the DHCPv6 server:**

```
config system dhcp6 server
    edit 1
        set dns-service default
        set subnet 2000:11:1:1::/64
        set interface "port3"
        config options
            edit 1
                set code 16
                set type string
                set value "vendor class option"
            next
            edit 2
                set code 15
                set type string
                set value "user class option"
            next
            edit 3
                set code 72
                set type fqdn
                set value "www.test.com"
            next
            edit 4
                set code 70
                set type ip6
                set ip6 2000:8:8:8::8
            next
            edit 5
                set code 96
                set type hex
                set value "0000013700084d53465420352e30"
            next
        end
        config ip-range
            edit 1
                set start-ip 2000:11:1:1::2
                set end-ip 2000:11:1:1::10
            next
        end
    next
    edit 2
        set subnet 2000:10:1:100::/64
        set interface "port2"
        config ip-range
            edit 1
                set start-ip 2000:10:1:100::11
                set end-ip 2000:10:1:100::11
            next
        end
    next
end
```

<!-- page 1006 -->
**To configure the options and IP range when the FortiGate is a DHCPv6 client:**

```
config system interface
    edit "port3"
        set vdom "vdom1"
        set allowaccess ping https ssh snmp http telnet
        set type physical
        set snmp-index 5
        config ipv6
            set ip6-mode dhcp
            config client-options
                edit 1
                    set code 16
                    set type hex
                    set value "0000013700084d53465420352e30"
                next
            end
            set ip6-allowaccess ping https ssh http telnet
        end
        set macaddr 00:09:0f:09:00:00
    next
end
```

<!-- page 1007 -->
### Example: VCI matching in IP ranges

DHCPv6 supports option 16, also known as the Vendor Class Option. This allows IP pools and options assignment based on VCI matching for DHCPv6 server and client.

**VCI matching in IP ranges**

There are three cases:

**1.** If VCI matching is disabled in the IP range, then the DHCP client can get an IP address. This is the default. **2.** If VCI matching is enabled and the VCI value matches the DHCP client, then the DHCP client can get an IP address. **3.** If VCI matching is enabled and the VCI value does not match the DHCP client, then the DHCP client cannot get an IP address.

**To enable VCI matching in an IP range:**

```
config system dhcp6 server
    edit 2
        set subnet 2000:10:1:100::/64
        set interface "port2"
        config ip-range
            edit 1
                set start-ip 2000:10:1:100::11
                set end-ip 2000:10:1:100::11
                set vci-match enable
                set vci-string "PC1"
            next
        end
    next
end
```

<!-- page 1008 -->
**VCI matching in DHCPv6 options**

There are three cases:

**1.** If VCI matching is disabled in the option, then all options are sent back to the client. This is the default. **2.** If VCI matching is enabled and the VCI value matches the DHCP client, then all options are sent back to the client. **3.** If VCI matching is enabled and the VCI value does not matches the DHCP client, then the unmatched options cannot be sent back to the client.

**To enable VCI matching in an option:**

```
config system dhcp6 server
    edit 2
        set subnet 2000:10:1:100::/64
        set interface "port2"
        config options
            edit 1
                set code 16
                set type string
                set value "vendor class option"
                set vci-match enable
                set vci-string "PC1"
            next
        end
        config ip-range
            edit 1
                set start-ip 2000:10:1:100::11
                set end-ip 2000:10:1:100::11
            next
        end
    next
end
```

### SLAAC with DHCPv6 stateless server

Using Stateless Address Auto Configuration (SLAAC) with a stateless DHCPv6 server provides a solution for obtaining other host configurations, such as DNS server addresses, while retaining the auto-configuration aspect of SLAAC. This approach also provides failover protection in the event that the DHCPv6 server fails. In addition to obtaining host configurations through the stateless DHCPv6 server, interfaces can also obtain gateway information through Router Advertisements (RAs). This allows for a robust and flexible IPv6 network configuration.

In this example, the Enterprise Core FortiGate is connected to the First Floor FortiGate. The Enterprise Core FortiGate has both SLAAC and stateless DHCPv6 server enabled. This allows the First Floor FortiGate to automatically obtain an IPv6 address using the *Auto configure IPv6 address* option and to acquire a DNS server address using the `dhcp6-information-request` option.

<!-- page 1009 -->

**To enable IPv6 auto-configuration with DHCPv6 stateless server in the GUI:**

**1.** Configure SLAAC on the Enterprise Core FortiGate: **a.** Go to *Network > Interfaces* and edit port5. **b.** Configure the following settings:

| **IPv6 addressing mode** | Manual |
|---|---|
| **IPv6 Address/Prefix** | 2001:db8:d0c:1::1/64 |
| **Stateless Address Auto-** **configuration (SLAAC)** | Enable |
| **IPv6 prefix list** | Enable |
| **IPv6 prefix** | 2001:db8:d0c:1::/64 |

**c.** Click *OK*. **d.** Input the following commands from the CLI:

```
config system interface
    edit "port5"
        config ipv6
            set ip6-other-flag enable
        end
    next
end
```

**2.** Configure DHCPv6 stateless server on the Enterprise Core FortiGate: **a.** Go to *Network > Interfaces* and edit port5. **b.** Configure the following settings:

| **DHCPv6 Server** | Enable |
|---|---|
| **DNS service** | Same as System DNS |
| **Stateful server** | Disable |

**c.** Click *OK*. **3.** Configure the First Floor FortiGate to automatically obtain an IPv6 address and DNS server address from the DHCPv6 server: **a.** Go to *Network > Interfaces* and edit port5. **b.** Enable *Auto configure IPv6 address*. The First Floor FortiGate uses the prefix obtained from the Enterprise Core FortiGate interface to automatically generate an IPv6 address. **c.** Input the following commands from the CLI:

```
config system interface
    edit "port5"
        config ipv6
            set dhcp6-information-request enable
        end
    next
end
```

<!-- page 1010 -->
**d.** Click *OK*. **4.** Verify that the First Floor FortiGate automatically generated an IPv6 address and obtained the DNS server address from the DHCPv6 server: **a.** Go to *Network > Interfaces* and edit port5. The IPv6 Address/Prefix field is populated with an IPv6 address **b.** Use the below CLI command to verify the DNS server address:

```
#dia test application dnsproxy 3
worker idx: 0
VDOM: root, index=0, is primary, vdom dns is enabled, pip-0.0.0.0 dns_log=1
dns64 is disabled
DNS servers:
2001:db8:d0c:1::1:53 vrf=0 tz=0 encrypt=none req=1 to=1 res=0 rt=0 ready=1 timer=0 probe=0
failure=1 last_failed=46738
...
```

**To enable IPv6 auto-configuration with DHCPv6 stateless server in the CLI:**

**1.** Configure SLAAC on the Enterprise Core FortiGate:

```
config system interface
    edit "port5"
        config ipv6
            set ip6-address 2001:db8:d0c:1::1/64
            set ip6-send-adv enable
            set ip6-other-flag enable
            config ip6-prefix-list
                edit 2001:db8:d0c:1::/64
            next
        end
    next
end
```

**2.** Configure DHCPv6 stateless server on the Enterprise Core FortiGate:

```
config system dhcp6 server
    edit 1
        set dns-service default
        set interface "port5"
    next
end
```

**3.** Configure the First Floor FortiGate to obtain an IPv6 address automatically:

```
config system interface
    edit "port5"
        config ipv6
            set autoconf enable
            set dhcp6-information-request enable
        end
    next
end
```

<!-- page 1011 -->
**4.** Verify that the First Floor FortiGate automatically generated an IPv6 address and obtained the DNS server address from the DHCPv6 server:

```
# diagnose ipv6 address list | grep port5
dev=4 devname=port5 flag= scope=0 prefix=64 addr=2001:db8:d0c:1:20c:29ff:fe4d:f83d
preferred=604681 valid=2591881 cstamp=1675487 tstamp=1772919
# dia test application dnsproxy 3
worker idx: 0
VDOM: root, index=0, is primary, vdom dns is enabled, pip-0.0.0.0 dns_log=1
dns64 is disabled
DNS servers:
2001:db8:d0c:1::1:53 vrf=0 tz=0 encrypt=none req=1 to=1 res=0 rt=0 ready=1 timer=0 probe=0
failure=1 last_failed=46738
…
```

### IPv6 prefix delegation

IPv6 prefix delegation allows the dynamic assignment of an address prefix and DNS server address to an upstream interface. An upstream interface is typically the interface that is connected to an Internet Service Provider (ISP). This process also automates the assignment of prefixes to downstream interfaces. A downstream interface is any interface that is not an upstream interface and uses delegated addressing mode. Downstream interfaces can be configured to request specific IPv6 subnets from the upstream interface. Once a downstream interface receives the IPv6 address, other devices connected to the downstream interface can obtain an IPv6 address by using DHCPv6 or by configuring their own IP address using auto-configuration.

In this example, the Enterprise Core FortiGate is connected to a DHCPv6 server provided by the ISP through an upstream interface (port1). The Enterprise Core FortiGate is configured with a delegate interface (port5) to receive the IPv6 prefix and DNS server address from the upstream interface.

A downstream interface (port5) connects the First Floor FortiGate to the Enterprise Core FortiGate. The First Floor FortiGate interface (port5) is configured to receive the IPv6 address and DNS server address from the Enterprise Core FortiGate using DHCP addressing mode or auto-configuration.

Using the GUI or CLI to configure a downstream FortiGate to obtain the IPv6 and DNS server address from delegated interface using DHCP mode requires the following steps:

**1.** Configure the following items on the Enterprise Core FortiGate:

- Upstream interface

- Downstream interface

- DHCPv6 server on the downstream interface. **2.** Configure First Floor FortiGate to receive IPv6 prefix and DNS from the delegated interface.

Instead of configuring a DHCPv6 server on the downstream interface of the Enterprise Core FortiGate, you can configure SLAAC. See IPv6 prefix delegation with SLAAC on page 1015.

<!-- page 1012 -->

### GUI configuration

**To configure the Enterprise Core FortiGate:**

**1.** Configure the upstream interface on Enterprise Core FortiGate: **a.** Go to *Network > Interfaces* and edit port1. **b.** Enable *DHCPv6 prefix delegation*. **c.** Select the *+* in the IAPD prefix hint to open the ID and prefix field. **d.** Enter *1* for *ID* and *::/48* for *prefix* field. You can add two or more entries. Select the *x* icon in the field to remove an entry.

**e.** Click *OK*. **2.** Verify that the upstream interface obtained the prefix delegation, see Verify upstream interface obtained prefix delegation and DNS server address. **3.** Configure the downstream interface on Enterprise Core FortiGate: **a.** Go to *Network > Interfaces* and edit port5. **b.** Set *IPv6 addressing mode* to *Delegated*. **c.** Enter *1* for *Identity association identifier* field. **d.** Set *IPv6 upstream* interface to *port1*. **e.** Click *OK*. **4.** Verify that the downstream interface obtained an IPv6 address/prefix: **a.** Go to *Network > Interfaces* and edit port5. The *IPv6 Address/Prefix* field is prepopulated. **5.** Configure the DHCPv6 server on the downstream interface: **a.** Go to *Network > Interfaces* and edit port5 **b.** Enable *DHCPv6 Server*. **c.** Set *DNS service* to *Delegated*. **d.** From the *Upstream interface* dropdown list, select *port1*. **e.** Input the following commands from the CLI:

```
config system dhcp6 server
    edit 1
        set delegated-prefix-iaid 1
    next
end
```

**f.** Enable *Stateful server*. **g.** Set *IP mode* to *Delegated*. **h.** Click *OK*.

<!-- page 1013 -->

**To configure the First Floor FortiGate:**

**1.** Configure the First Floor FortiGate interface using DHCP mode: **a.** Go to *Network > Interfaces* and edit the port5. **b.** Set *IPv6 addressing mode* to *DHCP*. This allows the First Floor FortiGate to obtain the IPv6 prefix and DNS from the delegated interface. **c.** Click *OK*. **2.** Verify that the First Floor FortiGate obtained an IPv6 address and the DNS server address from the delegated interface: **a.** Go to *Network > Interfaces* and edit port5. The *Obtained IP/Netmask* and *Acquired DNS* fields are prepopulated with an IPv6 address.

### CLI configuration

Using the CLI to configure a downstream FortiGate to obtain the IPv6 and DNS server address from delegated interface using DHCP mode requires the following steps:

**To configure the Enterprise Core FortiGate:**

**1.** Configure the upstream interface on the Enterprise Core FortiGate:

```
config system interface
    edit "port1"
        config ipv6
            set dhcp6-prefix-delegation enable
            config dhcp6-iapd-list
                edit 1
                    set prefix-hint ::/48
                next
            end
        end
    next
end
```

**2.** Verify that the upstream interface obtained a prefix delegation and DNS server address:

```
config system interface
     edit port1
        config ipv6
Enterprise Core FortiGate # get
ip6-mode
                    : static
…
dhcp6-prefix-delegation: enable
delegated-prefix iaid 1
                            : 2001:db8:d0c::/48
preferred-life-time
                            : 4294967295
valid-life-time
                    : 4294967295
delegated-DNS1
                    : 2001:db8::35
delegated-DNS2
                    : ::
…
dhcp6-iapd-list:
    == [ 1 ]
    iaid:
              1
                      prefix-hint: ::/48
                                                  prefix-hint-plt: 604800
                                                                                    prefix-
hint-vlt: 2592001
```

<!-- page 1014 -->
**3.** Configure the downstream interface on the Enterprise Core FortiGate:

```
config system interface
    edit "port5"
        config ipv6
            set ip6-mode delegated
            set ip6-delegated-prefix-iaid 1
            set ip6-upstream-interface "port1"
        end
    next
end
```

**4.** Verify that the downstream interface obtained an IPv6 address/prefix:

```
config system interface
    edit "port5"
        config ipv6
Enterprise Core FortiGate # get
ip6-mode
                    : delegated
nd-mode
                    : basic
ip6-address
                    : 2001:db8:d0c::/48
…
ip6-delegated-prefix-iaid: 1
ip6-upstream-interface: port1
ip6-subnet
                    : ::/0
```

**5.** Configure the DHCPv6 server on the downstream interface:

```
config system dhcp6 server
    edit 1
        set dns-service delegated
        set interface "port5"
        set upstream-interface "port1"
        set delegated-prefix-iaid 1
        set ip-mode delegated
    next
end
```

**To configure the First Floor FortiGate:**

**1.** Configure the First Floor FortiGate interface to use DHCP mode:

```
  config system interface
     edit "port5"
         config ipv6
             set ip6-mode dhcp
         end
    next
end
```

<!-- page 1015 -->
**2.** Verify that the First Floor FortiGate obtained an IPv6 address and DNS server address from the delegated interface:

```
# diagnose ipv6 address list | grep port5
dev=7 devname=port5 flag=P scope=0 prefix=128 addr=2001:db8:d0c::1 preferred=4294967295
valid=4294967295 cstamp=43208325 tstamp=43208325
# dia test application dnsproxy 3
worker idx: 0
VDOM: root, index=0, is primary, vdom dns is enabled, pip-0.0.0.0 dns_log=1
dns64 is disabled
DNS servers:
2001:db8::35:53 vrf=0 tz=0 encrypt=none req=3 to=2 res=0 rt=1046 ready=1 timer=0 probe=0
failure=2 last_failed=65131
```

### IPv6 prefix delegation with SLAAC

A downstream FortiGate can be configured to obtain the IPv6 address and DNS server address from a delegated interface using SLAAC instead of DHCPv6. Following is a summary of the configuration steps:

**1.** Configure the following items on the Enterprise Core FortiGate:

- Upstream interface

- Downstream interface

- SLAAC on the downstream interface **2.** Configure the First Floor FortiGate to receive an IPv6 prefix and DNS server address from the delegated interface.

**To configure the Enterprise Core FortiGate:**

**1.** Configure the upstream interface on Enterprise Core FortiGate: **a.** Go to *Network > Interfaces* and edit port1. **b.** Enable *DHCPv6 prefix delegation*. **c.** Select the *+* in the IAPD prefix hint to open the ID and prefix field. **d.** Enter *1* for *ID* and *::/48* for *prefix* field. You can add two or more entries. Select the *x* icon in the field to remove an entry.

**e.** Click *OK*. **2.** Verify that the upstream interface obtained the prefix delegation, see Verify upstream interface obtained prefix delegation and DNS server address. **3.** Configure the downstream interface on Enterprise Core FortiGate: **a.** Go to *Network > Interfaces* and edit port5. **b.** Set *IPv6 addressing mode* to *Delegated*.

<!-- page 1016 -->

**c.** Enter *1* for *Identity association identifier* field. **d.** Set *IPv6 upstream* interface to *port1*. **e.** Click *OK*. **4.** Verify that the downstream interface obtained an IPv6 address/prefix: **a.** Go to *Network > Interfaces* and edit port5. The *IPv6 Address/Prefix* field is prepopulated. **5.** Configure SLAAC on the downstream interface:

```
config system interface
    edit "port5"
        config ipv6
            set ip6-mode delegated
            set ip6-send-adv enable
            set ip6-delegated-prefix-iaid 1
            set ip6-upstream-interface "port1"
            config ip6-delegated-prefix-list
                edit 1
                    set upstream-interface "port1"
                    set delegated-prefix-iaid 1
                    set subnet 0:0:0:1::/64
                    set rdnss-service delegated
                next
            end
        end
    next
end
```

**To configure the First Floor FortiGate:**

**1.** Configure the First Floor FortiGate interface using auto-configure:

```
config system interface
    edit "port5"
        config ipv6
            set autoconf enable
        end
    next
end
```

**2.** Verify that the First Floor FortiGate automatically generated an IPv6 address and obtained the DNS server address from the delegated interface:

```
# diagnose ipv6 address list | grep port5
dev=4 devname=port5 flag= scope=0 prefix=64 addr=2000:db8:d0c:1:20c:29ff:fe4d:f847
preferred=4294967295 valid=4294967295 cstamp=17203697 tstamp=17225377
```

<!-- page 1017 -->
FortiGate can send DNS server addresses using Router Advertisement (RA), which allows any device that is capable of receiving DNS server addresses by using RA to obtain DNS server addresses. Additionally, FortiGate can receive DNS server addresses through the use of SLAAC with a DHCPv6 stateless server, even though it is currently unable to receive DNS server addresses using RA due to RFC 4862 implementation. See SLAAC with DHCPv6 stateless server on page 1008 for more information.

## NAT66, NAT46, NAT64, and DNS64

NAT66, NAT46, NAT64, and DNS64 each offer their own distinct strategies and solutions to tackle the obstacles encountered during the transition from IPv4 to IPv6. This section provides a concise overview of these methods.

| **Method** | **Overview** |
|---|---|
| NAT66 | • NAT66 is used for translating an IPv6 source or destination address to a different IPv6 source or destination address. • Not a common method, since most IPv6 networks do not require NAT66. |
| NAT46 | • NAT46 is used to translate IPv4 addresses to IPv6 addresses. • Enable a client on an IPv4 network to communicate transparently with a server on an IPv6 network. |
| NAT64 and DNS64 | • NAT64 is used to translate IPv6 addresses to IPv4 addresses. • Enable a client on an IPv6 network to communicate transparently with a server on an IPv4 network. • Typically used when networks are being transitioned from IPv4 to IPv6. • NAT64 is typically employed in tandem with DNS64. DNS64 is responsible for synthesizing AAAA records from A records. • See also Port block allocation with NAT64 on page 1028. |
| NAT64 with central SNAT | • A NAT64 configuration where source translation is handled by central SNAT policies instead of the NAT settings on individual firewall policies. • Uses an IPv6 VIP for the destination translation, an IPv4 IP pool for the source, a central SNAT policy referencing the pool, and a firewall policy to allow the traffic. |

Note that these are broad use cases and the specific use of each type of NAT can vary depending on the network configuration and requirement.

### NAT66 policy

NAT66 is used for translating an IPv6 source or destination address to a different IPv6 source or destination address. NAT66 is not as common or as important as IPv4 NAT, as many IPv6 addresses do not need NAT66 as much as IPv4 NAT. However, NAT66 can be useful for a number of reasons. For example, you may have

<!-- page 1018 -->

changed the IP addresses of some devices on your network but want traffic to still appear to be coming from their old addresses. You can use NAT66 to translate the source addresses of packets from the devices to their old source addresses.

In FortiOS, NAT66 options can be added to an IPv6 security policy. Configuring NAT66 is very similar to configuring NAT in an IPv4 security policy.

**To configure NAT66:**

**1.** Go to *Policy & Objects > Firewall Policy*. **2.** Click *Create New*. **3.** Configure the required policy parameters. **4.** Enable *NAT* and select *Use Outgoing Interface Address*. For packets that match this policy, its source IP address is translated to the IP address of the outgoing interface. **5.** Click *OK*.

Nat66 can also translate one IPv6 source address to another address that is not the same as the address of the existing interface. You can do this using IP pools.

**To configure the IPv6 pool:**

**1.** Go to *Policy & Objects > IP Pools* and navigate to the *IPv6 IP Pool* tab. **2.** Click *Create new*. **3.** Enter the following:

| **Name** | test-ippool6-1 |
|---|---|
| **External IP Range** | 2000:172:16:101::1-2000:172:16:101::1 |

**4.** Click *OK*.

**To use the IPv6 pool in the firewall policy:**

**1.** Go to *Policy & Objects > Firewall Policy*. **2.** Click *Create New* or edit an existing policy. **3.** Configure the required policy parameters. **4.** Enable *NAT* and select *Use Dynamic IP Pool*. **5.** Click *OK*.

### NAT66 destination address translation

NAT66 can also be used to translate destination addresses. This is done in an IPv6 policy by using IPv6 virtual IPs. For example, the destination address 2001:db8::dd can be mapped to 2001:db8::ee.

**To configure the IPv6 VIP:**

**1.** Go to *Policy & Objects > Virtual IPs* and navigate to the *Virtual IP* tab. **2.** Click *Create new*. **3.** Enter the following:

<!-- page 1019 -->

| **VIP type** | IPv6 |
|---|---|
| **Name** | example-vip6 |
| **External IP address/range** | 2001:db8::dd |
| **Map to IPv6 address/range** | 2001:db8::ee |

**4.** Click *OK*.

**To use the IPv6 VIP in the firewall policy:**

**1.** Go to *Policy & Objects > Firewall Policy*. **2.** Click *Create New* or edit an existing policy. **3.** Configure the required policy parameters. **4.** In the *Destination* field, select *example-vip6* from the dropdown menu. **5.** Click *OK*.

### NAT46 policy

NAT46 refers to the mechanism that allows IPv4 addressed hosts to communicate with IPv6 hosts. Without such a mechanism, IPv4 environments cannot connect to IPv6 networks.

When NAT46 is used with central NAT, firewall policy evaluation occurs in two stages: an IPv4 policy from `srcintf` to naf (NAT64 driver), followed by an IPv6 policy after translation from naf (NAT64 driver) to `dstintf`. Because there is no enforcement that both stages match the same policy, administrators must explicitly configure `srcaddr6` and/or `dstaddr6` to ensure correct traffic matching and avoid unintended policy hits. These fields are not available in the GUI and must be configured using the CLI. This behavior also applies to NAT64 policies, where IPv4 address fields must be explicitly configured for precise matching.

### Sample topology

In this example, an IPv4 client tries to connect to an IPv6 server. A VIP is configured on FortiGate to map the server IPv6 IP address `2000:172:16:200:55` to an IPv4 address `10.1.100.55`. On the other side, an IPv6 IP pool is configured and the source address of packets from client are changed to the defined IPv6 address. In this setup, the client PC can access the server by using IP address `10.1.100.55`.

<!-- page 1020 -->

### Sample configuration

**To configure NAT46 in the GUI:**

**1.** Enable IPv6: **a.** Go to *System > Feature Visibility*. **b.** Search for and enable *IPv6*. **c.** Click *Apply*. **2.** Configure the VIP: **a.** Go to *Policy & Objects > Virtual IPs* and navigate to the *Virtual IP* tab. **b.** Click *Create new*. **c.** Enter the following:

| **Name** | vip46_server |
|---|---|
| **Interface** | port2 |
| **Type** | Static NAT |
| **External IP address/range** | 10.1.100.55 |
| **Map to IPv6 address/range** | 2000:172:16:200::55 |

**d.** Click *OK*. **3.** Configure the IPv6 IP pool: **a.** Go to *Policy & Objects > IP Pools* and navigate to the *IPv6 IP Pool* tab. **b.** Click *Create new*. **c.** Enter the following:

| **Name** | client_external |
|---|---|
| **External IP address/range** | 2000:172:16:201::-2000:172:16:201::7 |
| **NAT46** | Enable |

**d.** Click *OK*. **4.** Configure the firewall policy: **a.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **b.** Enter the following:

| **Name** | policy46-1 |
|---|---|
| **Incoming Interface** | port10 |
| **Outgoing Interface** | port9 |
| **Source** | all |
| **Destination** | vip46_server |
| **Schedule** | always |
| **Service** | ALL |
| **Action** | ACCEPT |
| **NAT** | NAT46 |
| **IP Pool Configuration** | client_external |

<!-- page 1021 -->

**c.** Configure the other settings as needed. **d.** Click *OK*.

**To configure NAT46 in the CLI:**

**1.** Enable IPv6:

```
config system global
    set gui-ipv6 enable
end
```

**2.** Configure the VIP:

```
config firewall vip
    edit "vip46_server"
        set extip 10.1.100.55
        set nat44 disable
        set nat46 enable
        set extintf "port2"
        set ipv6-mappedip 2000:172:16:200::55
    next
end
```

**3.** Configure the IPv6 IP pool:

```
config firewall ippool6
    edit "client_external"
        set startip 2000:172:16:201::
        set endip 2000:172:16:201::7
        set nat46 enable
    next
end
```

**4.** Configure the firewall policy:

```
config firewall policy
    edit 2
        set name "policy46-1"
        set srcintf "port10"
        set dstintf "port9"
        set action accept
        set nat46 enable
        set srcaddr "all"
        set dstaddr "vip46_server"
        set srcaddr6 "all"
        set dstaddr6 "all"
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set auto-asic-offload disable
        set ippool enable
        set poolname6 "client_external"
    next
end
```

<!-- page 1022 -->
### Sample troubleshooting

**To trace the flow and troubleshoot:**

```
  # diagnose debug flow filter saddr 10.1.100.11
  # diagnose debug flow show function-name enable
  show function name
  # diagnose debug flow show iprope enable
  show trace messages about iprope
  # diagnose debug flow trace start 5
  id=20085 trace_id=1 func=print_pkt_detail line=5401 msg="vd-root:0 received a packet(proto=1,
  10.1.100.11:27592->10.1.100.55:2048) from port10. type=8, code=0, id=27592, seq=1."
  id=20085 trace_id=1 func=init_ip_session_common line=5561 msg="allocate a new session-000003b9"
  id=20085 trace_id=1 func=iprope_dnat_check line=4948 msg="in-[port10], out-[]"
  id=20085 trace_id=1 func=iprope_dnat_tree_check line=822 msg="len=1"
  id=20085 trace_id=1 func=__iprope_check_one_dnat_policy line=4822 msg="checking gnum-100000
  policy-1"
  id=20085 trace_id=1 func=get_vip46_addr line=998 msg="find DNAT46: IP-2000:172:16:200::55, port-
  27592"
  id=20085 trace_id=1 func=__iprope_check_one_dnat_policy line=4904 msg="matched policy-1,
  act=accept, vip=1, flag=100, sflag=2000000"
  id=20085 trace_id=1 func=iprope_dnat_check line=4961 msg="result: skb_flags-02000000, vid-1, ret-
  matched, act-accept, flag-00000100"
  id=20085 trace_id=1 func=fw_pre_route_handler line=183 msg="VIP-10.1.100.55:27592, outdev-unkown"
  id=20085 trace_id=1 func=__ip_session_run_tuple line=3220 msg="DNAT 10.1.100.55:8-
  >10.1.100.55:27592"
  id=20085 trace_id=1 func=vf_ip_route_input_common line=2594 msg="find a route: flag=80000000 gw-
  10.1.100.55 via root"
  id=20085 trace_id=1 func=ip4_nat_af_input line=601 msg="nat64 ipv4 received a packet proto=1"
  id=20085 trace_id=1 func=__iprope_check line=2112 msg="gnum-100012, check-ffffffffa0024ebe"
  id=20085 trace_id=1 func=__iprope_check_one_policy line=1873 msg="checked gnum-100012 policy-1,
  ret-matched, act-accept"
  id=20085 trace_id=1 func=__iprope_user_identity_check line=1677 msg="ret-matched"
  id=20085 trace_id=1 func=get_new_addr46 line=1047 msg="find SNAT46: IP-2000:172:16:201::13(from
  IPPOOL), port-27592"
  id=20085 trace_id=1 func=__iprope_check_one_policy line=2083 msg="policy-1 is matched, act-accept"
  id=20085 trace_id=1 func=__iprope_check line=2131 msg="gnum-100012 check result: ret-matched, act-
  accept, flag-08050500, flag2-00200000"
  id=20085 trace_id=1 func=iprope_policy_group_check line=4358 msg="after check: ret-matched, act-
accept, flag-08050500, flag2-00200000"
id=20085 trace_id=1 func=resolve_ip6_tuple line=4389 msg="allocate a new session-00000081"
```

<!-- page 1023 -->
### NAT64 policy and DNS64 (DNS proxy)

NAT64 policy translates IPv6 addresses to IPv4 addresses so that a client on an IPv6 network can communicate transparently with a server on an IPv4 network.

NAT64 policy is usually implemented in combination with the DNS proxy called DNS64. DNS64 synthesizes AAAA records from A records and is used to synthesize IPv6 addresses for hosts that only have IPv4 addresses. DNS proxy and DNS64 are interchangeable terms.

When NAT64 is used with central NAT, firewall policy evaluation occurs in two stages: an IPv6 policy from `srcintf` to naf (NAT64 driver), followed by an IPv4 policy after translation from naf (NAT64 driver) to `dstintf`. Because there is no enforcement that both stages match the same policy, administrators must explicitly configure `srcaddr` and/or `dstaddr` to ensure correct traffic matching and prevent unintended policy hits. These fields are not available in the GUI and must be configured using the CLI. This behavior also applies to NAT46 policies, where IPv6 address fields must be explicitly configured for precise traffic matching.

### Sample topology

In this example, a host on the internal IPv6 network communicates with `ControlPC.qa.fortinet.com` that only has IPv4 address on the Internet. Central NAT is disabled.

**1.** The host on the internal network does a DNS lookup for `ControlPC.qa.fortinet.com` by sending a DNS query for an AAAA record for `ControlPC.qa.fortinet.com`. **2.** The DNS query is intercepted by the FortiGate DNS proxy. The DNS proxy performs an A-record query for `ControlPC.qa.fortinet.com` and gets back an RRSet containing a single A record with the IPv4 address `172.16.200.55`. **3.** The DNS proxy then synthesizes an AAAA record. The IPv6 address in the AAAA record begins with the configured NAT64 prefix in the upper 96 bits and the received IPv4 address in the lower 32 bits. By default, the resulting IPv6 address is `64:ff9b::172.16.200.55`. **4.** The host on the internal network receives the synthetic AAAA record and sends a packet to the destination address `64:ff9b::172.16.200.55`. **5.** The packet is routed to the FortiGate internal interface (port10) where it is accepted by the NAT64 security policy. **6.** The FortiGate translates the destination address of the packets from IPv6 address `64:ff9b::172.16.200.55` to IPv4 address `172.16.200.55` and translates the source address of the packets to `172.16.200.200` (or another address in the IP pool range) and forwards the packets out the port9 interface to the Internet.

<!-- page 1024 -->

### Sample configuration

**To configure a NAT64 policy with DNS64 in the GUI:**

**1.** Enable IPv6 and DNS database: **a.** Go to *System > Feature Visibility*. **b.** Search for and enable *IPv6*. **c.** In the *Additional Features* section, enable *DNS Database*. **d.** Click *Apply*. **2.** Enable DNS proxy on the IPv6 interface: **a.** Go to *Network > DNS Servers*. **b.** In the *DNS Service on Interface* table, click *Create New*. **c.** For *Interface*, select *port10*. **d.** For *Mode*, select *Forward to System DNS*. **e.** Click *OK*. **3.** Configure the IPv6 DHCP server: **a.** Go to *Network > Interfaces* and edit port10. **b.** Enable *DHCPv6 Server* and enter the following:

| **IPv6 subnet** | 2001:db8:1::/64 |
|---|---|
| **DNS service** | Specify |
| **DNS server 1** | 2001:db8:1::10 |

**c.** Click *OK*. **4.** Configure the IPv6 VIP for the destination IPv6 addresses: These are all of the IPv6 addresses that the FortiGate DNS proxy synthesizes when an IPv6 device performs a DNS query that resolves to an IPv4 Address. In this example, the synthesized IPv6 address in the AAAA record begins with the configured NAT64 prefix in the upper 96 bits, so the VIP is for all the IPv6 addresses that begin with 64:ff9b. **a.** Go to *Policy & Objects > Virtual IPs* and navigate to the *IPv6 Virtual IP* tab. **b.** Click *Create new*. **c.** Enter the following:

| **Name** | vip6 |
|---|---|
| **Eternal IP address/range** | 64:ff9b::-64:ff9b::ffff:ffff |
| **Map to IPv4 address/range** | Use Embedded |

**d.** Click *OK*. **5.** Configure the IPv6 firewall address for the internal network: **a.** Click *Create New > Address*. **b.** Enter the following:

| **Category** | IPv6 Address |
|---|---|

<!-- page 1025 -->

| **Name** | internal-net6 |
|---|---|
| **Type** | IPv6 Subnet |
| **IP/Netmask** | 2001:db8:1::/48 |

**c.** Click *OK*. **6.** Configure the IP pool containing the IPv4 address that is used as the source address of the packets exiting port9: **a.** Go to *Policy & Objects > IP Pools* and navigate to the *IP Pool* tab. **b.** Click *Create new*. **c.** Enter the following:

| **Name** | exit-pool4 |
|---|---|
| **Type** | Overload |
| **External IP address/range** | 172.16.200.200-172.16.200.207 |
| **NAT64** | Enable |

*External IP address/range* must start and end on the boundaries of a valid subnet. For example, 172.16.200.0-172.16.200.7 and 172.16.200.16-172.16.200.31 are a valid subnets (/29 and /28 respectively).

**d.** Click *OK*. **7.** Configure the NAT64 policy: **a.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **b.** Enter the following:

| **Name** | policy64-1 |
|---|---|
| **Incoming Interface** | port10 |
| **Outgoing Interface** | port9 |
| **Source** | internal-net6 |
| **Destination** | vip6 |
| **Schedule** | always |
| **Service** | ALL |
| **Action** | ACCEPT |
| **NAT** | NAT64 |
| **IP Pool Configuration** | exit-pool4 |

**c.** Click *OK*.

<!-- page 1026 -->

**To configure a NAT64 policy with DNS64 in the CLI:**

**1.** Enable IPv6 and DNS database:

```
config system global
   set gui-ipv6 enable
end
config system settings
   set gui-dns-database enable
end
```

**2.** Enable DNS proxy on the IPv6 interface:

```
config system dns-server
   edit "port10"
       set mode forward-only
   next
end
```

**3.** Configure the IPv6 DHCP server:

```
config system dhcp6 server
   edit 1
       set subnet 2001:db8:1::/64
       set interface "port10"
       set dns-server1 2001:db8:1::10
   next
end
```

**4.** Configure the IPv6 VIP for the destination IPv6 addresses:

```
config firewall vip6
    edit "vip6"
        set extip 64:ff9b::-64:ff9b::ffff:ffff
        set embedded-ipv4-address enable
    next
end
```

**5.** Configure the IPv6 firewall address for the internal network:

```
config firewall address6
    edit "internal-net6"
        set ip6 2001:db8:1::/48
    next
end
```

**6.** Configure the IP pool containing the IPv4 address that is used as the source address of the packets exiting port9:

```
config firewall ippool
    edit "exit-pool4"
        set startip 172.16.200.200
        set endip 172.16.200.207
        set nat64 enable
    next
end
```

<!-- page 1027 -->
*External IP address/range* must start and end on the boundaries of a valid subnet. For example, 172.16.200.0-172.16.200.7 and 172.16.200.16-172.16.200.31 are a valid subnets (/29 and /28 respectively).

**7.** Configure the NAT64 policy:

```
config firewall policy
    edit 1
        set name "policy64-1"
        set srcintf "port10"
        set dstintf "port9"
        set action accept
        set nat64 enable
        set srcaddr "all"
        set dstaddr "all"
        set srcaddr6 internal-net6
        set dstaddr6 vip6
        set schedule "always"
        set service "ALL"
        set ippool enable
        set poolname "exit-pool4"
    next
end
```

**To enable DNS64 and related settings using the CLI:**

Enabling DNS64 means that all IPv6 traffic received by the current VDOM can be subject to NAT64 if the source and destination address matches an NAT64 security policy.

By default, the setting `always-synthesize-aaaa-record` is enabled. If you disable this setting, the DNS proxy (DNS64) will attempt to find an AAAA records for queries to domain names and therefore resolve the host names to IPv6 addresses. If the DNS proxy cannot find an AAAA record, it synthesizes one by adding the NAT64 prefix to the A record.

```
config system dns64
    set status {enable | disable}
    set dns64-prefix <ipv6-prefix>
    set always-synthesize-aaaa-record {enable | disable}
end
```

By default, the `dns64-prefix` is `64:ff9b::/96`.

<!-- page 1028 -->

### Port block allocation with NAT64

Port block allocation (PBA) support for NAT64 is supported on FortiGates with a hyperscale firewall license. This feature has been added to mainstream FortiOS to make it available to non-hyperscale customers, including customers running a VM version of FortiOS. Hyperscale firewall logging is designed for optimal performance and does not have the same detailed logging features as are available for non-hyperscale traffic.

```
config firewall ippool
    edit <name>
        set type port-block-allocation
        set nat64 enable
    next
end
```

### Example

In this example, a NAT64 virtual IPv6 address and PBA IP pool are configured on FGT-B. IPv6 traffic from the client PC is able to access the IPv4 server.

The IPv6 addresses used in this example are for demonstrative purposes only and should not be used in your environment. The 2001:db8::/32 prefix is a special IPv6 prefix designated for use in documentation examples. See RFC 3849 for more information.

**To configure PBA for NAT64 on FGT-B:**

**1.** Configure the IP pools and enable NAT 64:

```
(vdom1) config firewall ippool
    edit "ippool4-1072390-1"
        set type port-block-allocation
        set startip 172.16.164.164
        set endip 172.16.164.164
        set block-size 64
        set num-blocks-per-user 1
        set pba-timeout 60
        set nat64 enable
    next
    edit "ippool4-1072390-2"
        set type port-block-allocation
        set startip 172.16.164.165
        set endip 172.16.164.165
        set block-size 64
        set num-blocks-per-user 1
        set pba-timeout 60
        set nat64 enable
    next
end
```

<!-- page 1029 -->
**2.** Configure the virtual IP for IPv6:

```
(vdom1) config firewall vip6
    edit "vip64-1072390"
        set extip 64:ff9b::-64:ff9b::ffff:ffff
        set nat66 disable
        set nat64 enable
        set embedded-ipv4-address enable
    next
end
```

**3.** Configure the firewall policy:

```
(vdom1) config firewall policy
    edit 1072390
        set srcintf "port7"
        set dstintf "port1"
        set action accept
        set nat64 enable
        set srcaddr "all"
        set dstaddr "all"
        set srcaddr6 "all"
        set dstaddr6 "vip64-1072390"
        set schedule "always"
        set service "ALL"
        set auto-asic-offload disable
        set ippool enable
        set poolname "ippool4-1072390-1" "ippool4-1072390-2"
    next
end
```

**4.** Send IPv6 packets from the client to access the IPv4 server. **5.** Verify the NAT64 sessions:

```
(vdom1) # diagnose sys session6 stat
misc info:
            session_count=128 setup_rate=0 exp_count=0 reflect_count=0 clash=0
      memory_tension_drop=0 ephemeral=0/0 removeable=0 extreme_low_mem=0
      npu_session_count=0
      nturbo_session_count=0
delete=0, flush=3, dev_down=0/0 ses_walkers=0
```

There are 128 sessions allocated to the two PBA IP pools. **6.** Verify the PBA IP pools status:

```
(vdom1) # diagnose firewall ippool list
list ippool info:(vf=vdom1)
ippool ippool4-1072390-1: id=1, block-sz=64, num-block=1, fixed-port=no, use=5
      nat ip-range=172.16.164.164-172.16.164.164 start-port=5117, num-pba-per-ip=944
      clients=2, inuse-NAT-IPs=1
      total-PBAs=944, inuse-PBAs=1, expiring-PBAs=1, free-PBAs=99.89%
      allocate-PBA-times=2, reuse-PBA-times=0
ippool ippool4-1072390-2: id=2, block-sz=64, num-block=1, fixed-port=no, use=4
      nat ip-range=172.16.164.165-172.16.164.165 start-port=5117, num-pba-per-ip=944
      clients=1, inuse-NAT-IPs=1
      total-PBAs=944, inuse-PBAs=1, expiring-PBAs=0, free-PBAs=99.89%
      allocate-PBA-times=1, reuse-PBA-times=0
```

<!-- page 1030 -->
Each IP pool uses one IPv4 address and one block (64 ports) for SNAT. **7.** Verify the PBAs in the IP pools in the current VDOM:

```
(vdom1) # diagnose firewall ippool list pba
user 2001:db8:d0c:1::1, 172.16.164.164, 5181-5244, idx=1, use=66
user 2001:db8:d0c:1::1, 172.16.164.165, 5117-5180, idx=0, use=66
```

This output includes the client IP, NAT IP, NAT port range, port block index, and a kernel reference counter. **8.** Verify the NAT IPs in use in the current VDOM:

```
(vdom1) # diagnose firewall ippool list nat-ip
NAT-IP 172.16.164.164, pba=1, use=3
NAT-IP 172.16.164.165, pba=1, use=3
```

This output includes the number of PBAs allocated for the NAT IP and the number of PBAs in use. **9.** Verify the number of PBAs assigned to the user IP and the number of PBAs being used:

```
(vdom1) # diagnose firewall ippool list user
User-IP 2001:db8:d0c:1::1, pba=1, use=3
User-IP 2001:db8:d0c:1::1, pba=1, use=3
```

### NAT64 with central SNAT

NAT64 translates IPv6 addresses to IPv4 addresses so that a client on an IPv6 network can communicate with a server on an IPv4-only network. This is useful when part of your network has migrated to IPv6 but must still reach hosts or services that remain reachable only over IPv4.

When central SNAT is enabled, source address translation is handled by central SNAT policies rather than by the NAT settings in individual firewall policies. Configuring NAT64 in this mode uses an IPv6 VIP to translate the destination address, an IPv4 IP pool to translate the source address, a central SNAT policy that references the IP pool, and a firewall policy that allows the traffic.

<!-- page 1031 -->

When NAT64 is used with central NAT, firewall policy evaluation occurs in two stages: an IPv6 policy from srcintf to naf (NAT64 driver), followed by an IPv4 policy after translation from naf (NAT64 driver) to dstintf. Because there is no enforcement that both stages match the same policy, administrators must explicitly configure srcaddr and/or dstaddr to ensure correct traffic matching and prevent unintended policy hits. These fields are not available in the GUI and must be configured using the CLI. This behavior also applies to NAT46 policies, where IPv6 address fields must be explicitly configured for precise traffic matching. Additionally, when central NAT is enabled, a VIP object cannot be added as the destination address in the firewall policy. Use the mapped IPv6 address (in this example, 2abc:abc:a::1a) as the destination address instead.

### Sample topology

In this example, a host on the internal IPv6 network communicates with an IPv4-only server. Central SNAT is enabled.

**1.** The host on the internal network sends a packet to the IPv6 VIP address `2abc:abc:a::1a`. **2.** The packet is routed to the FortiGate internal interface (port4) where it is accepted by the NAT64 firewall policy. **3.** The FortiGate translates the destination address of the packets from IPv6 address `2abc:abc:a::1a` to IPv4 address `10.190.3.21` using the IPv6 VIP. **4.** The FortiGate translates the source address of the packets to `10.190.3.200` from the IP pool range, as directed by the central SNAT policy, and forwards the packets out the port3 interface.

Depending on your topology, the NAT64 policy described here may need to be accompanied by a separate IPv6 firewall policy that provides general IPv6 connectivity (such as IPv6 internet access) for the internal clients. The NAT64 policy matches only traffic destined for the VIP's external IPv6 address and translates it toward the IPv4 network; it is not a substitute for a broader IPv6 connectivity policy. This example demonstrates only the NAT64 policy; the general IPv6 connectivity policy is outside its scope.

### Sample configuration

**To configure NAT64 with central SNAT in the GUI:**

**1.** Enable central SNAT: **a.** Go to *System > Settings*. **b.** In the *System Operation Settings* section, enable *Central SNAT*. **c.** Click *Apply*. **2.** Configure the IPv6 VIP for the destination IPv6 address: The external IPv6 address must be different from the address configured on the interface.

<!-- page 1032 -->

**a.** Go to *Policy & Objects > DNAT & Virtual IPs* and navigate to the *IPv6 Virtual IP* tab. **b.** Click *Create New*. **c.** Enter the following:

| **Option** | **Value** |
|---|---|
| Name | VIP64 |
| External IP address/range | 2abc:abc:a::1a |
| Map to IPv4 address/range | 10.190.3.21 |

**d.** Click *OK*. **3.** Configure the IP pool containing the IPv4 address that is used as the source address of the translated packets: Use an IP address that is not the same as the interface IP and is not used elsewhere on the network. ARP reply must be enabled for this address. **a.** Go to *Policy & Objects > IP Pools* and navigate to the *IP Pool* tab. **b.** Click *Create New*. **c.** Enter the following:

| **Option** | **Value** |
|---|---|
| Name | Test-64 |
| External IP address/range | 10.190.3.200-10.190.3.200 |
| ARP Reply | Enable |
| NAT64 | Enable |

**d.** Click *OK*. **4.** Configure the central SNAT policy to translate the IPv6 source address to the IPv4 address pool: **a.** Go to *Policy & Objects > Central SNAT* and click *Create New*. **b.** Configure the required policy parameters.

| **Option** | **Value** |
|---|---|
| Type | IPv6 |
| Incoming Interface | port4 |
| Source Address | all |
| Destination Address | all |
| NAT | NAT64 |
| IP Pool Configuration | Test-64 |
| Protocol | Any |

**c.** Click *OK*. **5.** Configure the IPv6 firewall address for the server:

<!-- page 1033 -->

**a.** Go to *Policy & Objects > Addresses > IPv6 Address* **b.** Click Create New > Address. **c.** Enter the following:

| **Option** | **Value** |
|---|---|
| Name | IPV6_Server_Address |
| Type | Ipv6 Subnet |
| Ipv6 Address | 2abc:abc:a::1a/128 |

**d.** Click *OK*.

When central NAT is enabled, firewall policies cannot reference a VIP object as the destination address. Instead, use an IPv6 address object that matches the VIP's external address (2abc:abc:a::1a/128). The policy matches traffic against this address, and the VIP performs the destination translation.

**6.** Configure the NAT64 firewall policy: **a.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **b.** Enter the following:

| **Option** | **Value** |
|---|---|
| Name | policy64-1 |
| Incoming Interface | port4 |
| Outgoing Interface | port3 |
| Destination | 2abc:abc:a::1a |
| NAT46 / NAT64 | enable > NAT64 |
| Schedule | always |
| Service | ALL |
| Action | ACCEPT |

**c.** Click *OK*.

**To configure NAT64 with central SNAT in the CLI:**

**1.** Enable central SNAT:

```
config system settings
   set central-nat enable
end
```

**2.** Configure the IPv6 VIP for the destination IPv6 address:

```
config firewall vip6
    edit "VIP64"
        set extip 2abc:abc:a::1a
        set nat66 disable
        set nat64 enable
        set ipv4-mappedip 10.190.3.21
    next
end
```

<!-- page 1034 -->
**3.** Configure the IP pool containing the IPv4 address that is used as the source address of the translated packets:

```
config firewall ippool
    edit "Test-64"
        set startip 10.190.3.200
        set endip 10.190.3.200
        set arp-reply enable
        set nat64 enable
    next
end
```

**4.** Configure the central SNAT policy to translate the IPv6 source address to the IPv4 address pool:

```
config firewall central-snat-map
    edit 1
        set type ipv6
        set srcintf "port4"
        set orig-addr6 "all"
        set dst-addr6 "all"
        set nat-ippool "Test-64"
        set nat64 enable
    next
end
```

**5.** Configure the IPv6 firewall address for the server:

```
config firewall address6
   edit "IPV6_Server_Address"
      set uuid 1f4b1752-8c48-51f1-0b23-248fb04092e6
      set ip6 2abc:abc:a::1a/128
   next
end
```

When central NAT is enabled, firewall policies cannot reference a VIP object as the destination address. Instead, use an IPv6 address object that matches the VIP's external address (2abc:abc:a::1a/128). The policy matches traffic against this address, and the VIP performs the destination translation.

**6.** Configure the NAT64 firewall policy:

```
config firewall policy
    edit 3
        set name "policy64-1"
        set srcintf "port4"
        set dstintf "port3"
        set srcaddr "all"
        set dstaddr "all"
        set srcaddr6 "all"
        set dstaddr6 "IPV6_Server_Address"
        set action accept
        set nat64 enable
        set schedule "always"
        set service "ALL"
    next
end
```

<!-- page 1035 -->
### Verification

After the policies are in place, verify that NAT64 traffic is being translated as expected using the debug flow and session list commands.

**To trace the debug flow:**

**1.** Set the debug flow filter to the VIP address and start the trace:

```
diagnose debug flow filter6 addr 2abc:abc:a::1a
diagnose debug flow show function-name enable
diagnose debug flow trace start6 100
diagnose debug enable
```

**2.** Send traffic from the IPv6 client and review the output. In a successful translation, the flow shows the destination translated by the VIP (DNAT64), the two-stage policy evaluation (IPv6 policy from port4 to the NAT64 driver, then the IPv4 policy after translation), the source translated to the IP pool address (SNAT64), and the traffic allowed by the policy:

```
id=65308 trace_id=184 func=get_vip64_addr line=1296 msg="find DNAT64: IP-10.190.3.21, port-0
(fixed port)"
id=65308 trace_id=184 func=fw6_forward_handler line=577 msg="Check policy between port4 ->
naf.root"
id=65308 trace_id=184 func=get_new_addr64 line=1232 msg="find SNAT64: IP-10.190.3.200(from
IPPOOL), port-52261"
id=65308 trace_id=184 func=fw6_forward_handler line=706 msg="Allowed by Policy-3: SNAT"
id=65308 trace_id=184 func=ip6_nat_af_input line=299 msg="nat64 ipv6 received a packet
proto=6"
id=65308 trace_id=184 func=fw_forward_handler line=1002 msg="Allowed by Policy-3:"
```

**To view the session information:**

**1.** Display the IPv6 session list:

```
diagnose sys session6 list
```

**2.** Review the output. The session shows the IPv6 destination translated by the VIP (DNAT), the IPv6 source translated on the reply (SNAT), and the peer IPv4 session using the IP pool address:

<!-- page 1036 -->

```
session6 info: proto=6 proto_state=01 duration=3 expire=3596 timeout=3600 refresh_dir=both
   hook=pre dir=org act=dnat 2abc:abc:a::ab:60071->2abc:abc:a::1a:80(2abc:abc:a::1a:80)
   hook=post dir=reply act=snat 2abc:abc:a::1a:80->2abc:abc:a::ab:60071(2abc:abc:a::1a:80)
   peer=10.190.3.200:27561->10.190.3.21:80 naf=1
   policy_id=3 pol_uuid_idx=16064
```

## DHCPv6 relay

Similar to DHCPv4, DHCPv6 facilitates communication between networks by relaying queries and responses between a client and a DHCP server on separate networks. The FortiGate device serves as a DHCPv6 relay agent and forwards DHCPv6 messages between clients and servers. The relay agent receives DHCPv6 messages from clients and forwards them to the appropriate DHCPv6 server. In response, the server sends a message containing configuration information for the client, which the relay agent forwards to the client. This enables seamless information exchange between the two networks.

Configure DHCPv6 relay in the CLI using the following syntax:

```
config system interface
    edit <interface>
        config ipv6
            set dhcp6-relay-service {enable|disable}
            set dhcp6-relay-type regular
            set dhcp6-relay-ip <ip6-address>
        end
    next
end
```

In this example, a client connects to a FortiGate device that is configured to function as a DHCPv6 relay. Port1 on the FortiGate device connects to a DHCPv6 server, and port5 is configured as a DHCPv6 relay. The DHCPv6 server has an IP address of 2000:db8:d0c::a. This configuration enables the FortiGate device to facilitate communication between the client and the DHCPv6 server on separate networks.

**To configure DHCPv6 relay on the FortiGate:**

```
config system interface
    edit port5
        config ipv6
            set dhcp6-relay-service enable
            set dhcp6-relay-type regular
            set dhcp6-relay-ip 2000:db8:d0c::a
        end
    next
end
```

<!-- page 1037 -->
## IPv6 tunneling

IPv6 tunneling involves tunneling IPv6 packets from an IPv6 network through an IPv4 network to another IPv6 network. This is different than NAT because once the packet reaches its final destination, the true originating address of the sender is still readable. The IPv6 packets are encapsulated within packets with IPv4 headers that carry their IPv6 payload through the IPv4 network. IPv6 tunneling is suitable in networks that have completely transitioned over to IPv6 but need an internet connection, which is still mostly IPv4 addresses.

Both IPv6 tunneling devices, whether they are a host or a network device, must be dual stack compatible. The tunneling process is as follows:

**1.** The tunnel entry node creates an encapsulating IPv4 header and transmits the encapsulated packet. **2.** The tunnel exit node receives the encapsulated packet. **3.** The IPv4 header is removed. **4.** The IPv6 header is updated and the IPv6 packet is processed.

There are two types of tunnels in IPv6 tunneling, automatic and configured. Automatic tunnels are configured by using IPv4 address information embedded in an IPv6 address. The IPv6 address of the destination host includes information about which IPv4 address the packet should be tunneled to. Configured tunnels are manually configured, and they are used for IPv6 addresses that do not have any embedded IPv4 information. The IPv6 and IPv4 addresses of the tunnel endpoints must be specified.

### Tunnel configurations

There are four tunneling configurations available depending on which segment of the path between the endpoints of the session the encapsulation takes place.

| **Type** | **Description** |
|---|---|
| Network device-to-network device | Dual stack capable devices connected by an IPv4 infrastructure can tunnel IPv6 packets between themselves. The tunnel spans one segment of the path taken by the IPv6 packets. |
| Host-to-network device | Dual stack capable hosts can tunnel IPv6 packets to an intermediary IPv6 or IPv4 network device that is reachable through an IPv4 infrastructure. The tunnel spans the first segment of the path taken by the IPv6 packets. |
| Host-to-host | Dual stack capable hosts that are interconnected by an IPv4 infrastructure can tunnel IPv6 packets between themselves. The tunnel spans the entire path taken by the IPv6 packets. |
| Network device-to-host | Dual stack capable network devices can tunnel IPv6 packets to their final destination IPv6 or IPv4 host. The tunnel spans only the last segment of the path taken by the IPv6 packets. |

Regardless of whether the tunnel starts at a host or a network device, the node that does the encapsulation needs to maintain soft state information, such as the maximum transmission unit (MTU), about each tunnel in order to process the IPv6 packets.

<!-- page 1038 -->

### 6in4 tunnel

The following tunnel configuration tunnels IPv6 traffic over an IPv4 network. An internal IPv6 interface can be configured under `config system interface`.

**To configure an IPv6 tunnel over IPv4:**

```
config system sit-tunnel
    edit <name>
        set source <src_IPv4_address>
        set destination <dst_IPv4_address>
        set interface <src_interface>
        set ip6 <tunnel_IPv6_address>
    next
end
```

### 4in6 tunnel

Conversely, the following tunnel configuration tunnels IPv4 traffic over an IPv6 network.

**To configure an IPv4 tunnel over IPv6:**

```
config system ipv6-tunnel
    edit <name>
        set source <src_IPv6_address>
        set destination <dst_IPv6_address>
        set interface <src_interface>
    next
end
```

The preceding configurations are not available in transparent mode.

This section includes:

- IPv6 IPsec VPN on page 1038

- IPv6 GRE tunnels on page 1040

- IPv6 tunnel inherits MTU based on physical interface on page 1040

- Configuring IPv4 over IPv6 DS-Lite service on page 1043

### IPv6 IPsec VPN

This topic describes how to configure the IPv6 IPsec VPN feature on your FortiGate device.

<!-- page 1039 -->

You can configure IPv6 using the CLI. To configure IPv6 using GUI, ensure IPv6 is enabled. Go to *System > Feature Visibility*. Search for and enable IPv6.

### Overview

FortiOS supports route-based IPv6 IPsec, but not policy-based. This section describes different ways IPv6 IPsec can be used:

| **IPv4 over IPv6** | The VPN gateways have IPv6 addresses. The protected networks have IPv4 addresses. The phase 2 configurations at either end use IPv4 selectors. See Site-to-site IPv4 over IPv6 VPN example on page 1069 for sample configuration. |
|---|---|
| **IPv6 over IPv4** | The VPN gateways have IPv4 addresses. The protected networks use IPv6 addresses. The phase 2 configurations at either end use IPv6 selectors. See Site-to-site IPv6 over IPv4 VPN example on page 1078 for sample configuration. |
| **IPv6 over IPv6** | Both the VPN gateways and the protected networks use IPv6 addresses. The phase 2 configurations at either end use IPv6 selectors. See Site-to- site IPv6 over IPv6 VPN example on page 1060 for sample configuration. |

### Configuring IPv6 IPsec VPNs

Configuration of an IPv6 IPsec VPN follows the same sequence as for an IPv4 route-based VPN:

| **Phase 1 and Phase 2 settings** | The configuration is the same as for an IPv4 route-based VPN, except that `ip-version` is set to `6` and the `remote-gw6` keyword is used to specify an IPv6 remote gateway address. See Phase 1 configuration on page 3145 and Phase 2 configuration on page 3184 for more information. |
|---|---|
| **Security policies** | To complete the VPN configuration, you need a security policy in each direction to permit traffic between the protected network’s port and the IPsec interface. You need IPv6 policies unless the VPN is IPv4 over IPv6. See VPN security policies on page 3246 for more information. |
| **Routing** | Appropriate routing is needed for both the IPsec packets and the encapsulated traffic within them: • You need a route, which could be the default route, to the remote VPN gateway via the appropriate interface. • You need a route to the remote protected network via the IPsec interface. • You need a blackhole route to the remote protected network to ensure that IPsec traffic doesn’t match the default route when the IPsec tunnel is down. Routing is dependent on the method: • **IPv4 over IPv6**: The route to the remote VPN gateway is an IPv6 route. The route to the remote protected network is an IPv4 route. |

<!-- page 1040 -->

> • **IPv6 over IPv4**: The route to the remote VPN gateways is an IPv4 route. The route to the remote protected network is an IPv6 route. • **IPv6 over IPv6**: Routes to both the remote VPN gateway and the remote protected network are IPv6 routes. You can create a new IPv6 static route from *Network > Static* *Routes*.

> You can create a new IPv6 static route from *Network > Static* *Routes*.

You can configure Phase 1 and Phase 2 settings from *VPN > IPsec Wizard*.

**To configure Phase 1 and phase 2 settings:**

**1.** Go to *VPN > IPsec Wizard*. **2.** Enter a name and set *Template type* to *Custom*. **3.** Click *Next*. **4.** Under *Network*, set *IP Version* to *IPv6* . **5.** Configure the rest of phase 1 and phase 2 settings as required and click *OK*.

### IPv6 GRE tunnels

IPv6 addresses can be used at both ends of a GRE tunnel in the same way as with IPv4. See GRE over IPsec on page 3318 for more information.

The configuration is similar to a tunnel for IPv4. However, when you configure the specific tunnel, you need to set the `ip-version` option to `6`. This will enable IPv6-specific options for the tunnel.

**To configure a GRE tunnel:**

```
config system gre-tunnel
    edit <name of tunnel>
        set ip-version 6
        set remote-gw6 <IPv6 address of the remote gateway>
        set local-gw6 <IPv6 address of the local gateway>
    next
end
```

### IPv6 tunnel inherits MTU based on physical interface

The MTU of an IPv6 tunnel interface is calculated from the MTU of its parent interface minus headers.

### Example

<!-- page 1041 -->

In this topology, FortiGate B and FortiGate D are connected over an IPv6 network. An IPv6 tunnel is formed, and IPv4 can be used over the IPv6 tunnel. The tunnel interface MTU is based on the physical interface MTU minus the IP and TCP headers (40 bytes). On FortiGate B's physical interface port5, the MTU is set to 1320. The IPv6 tunnel is based on port5, and its MTU value of 1280 is automatically calculated from the MTU value of its physical interface minus the header. The same is true for port3 on FortiGate D.

**To verify the MTU for the IPv6 tunnel on FortiGate B:**

**1.** Configure port5:

```
config system interface
    edit "port5"
        set vdom "root"
        set type physical
        set snmp-index 7
        config ipv6
            set ip6-address 2000:172:16:202::1/64
            set ip6-allowaccess ping
        end
        set mtu-override enable
        set mtu 1320
    next
end
```

**2.** Configure the IPv6 tunnel:

```
config system ipv6-tunnel
    edit "B_2_D"
        set source 2000:172:16:202::1
        set destination 2000:172:16:202::2
        set interface "port5"
    next
end
```

**3.** Configure the tunnel interface:

```
config system interface
    edit "B_2_D"
        set vdom "root"
        set ip 172.16.210.1 255.255.255.255
        set allowaccess ping https http
        set type tunnel
        set remote-ip 172.16.210.2 255.255.255.255
        set snmp-index 33
        config ipv6
            set ip6-address 2000:172:16:210::1/64
            set ip6-allowaccess ping
            config ip6-extra-addr
                edit fe80::2222/10
                next
            end
        end
        set interface "port5"
    next
end
```

<!-- page 1042 -->
**4.** Verify the interface lists:

```
# diagnose netlink interface list port5
if=port5 family=00 type=1 index=13 mtu=1320 link=0 master=0
ref=68 state=start present fw_flags=0 flags=up broadcast run multicast
Qdisc=mq hw_addr=**:**:**:**:**:** broadcast_addr=**:**:**:**:**:**
stat: rxp=1577 txp=1744 rxb=188890 txb=203948 rxe=0 txe=0 rxd=0 txd=0 mc=825 collision=0 @
time=1631647112
re: rxl=0 rxo=0 rxc=0 rxf=0 rxfi=0 rxm=0
te: txa=0 txc=0 txfi=0 txh=0 txw=0
misc rxc=0 txc=0
input_type=0 state=3 arp_entry=0 refcnt=68
# diagnose netlink interface list B_2_D
if=B_2_D family=00 type=769 index=41 mtu=1280 link=0 master=0
ref=25 state=start present fw_flags=0 flags=up p2p run noarp multicast
Qdisc=noqueue local=0.0.0.0 remote=0.0.0.0
stat: rxp=407 txp=417 rxb=66348 txb=65864 rxe=0 txe=61 rxd=0 txd=0 mc=0 collision=60 @
time=1631647126
re: rxl=0 rxo=0 rxc=0 rxf=0 rxfi=0 rxm=0
te: txa=0 txc=0 txfi=0 txh=0 txw=0
misc rxc=0 txc=0
input_type=0 state=3 arp_entry=0 refcnt=25
```

**To verify the MTU for the IPv6 tunnel on FortiGate D:**

**1.** Configure port3:

```
config system interface
    edit "port3"
        set vdom "root"
        set type physical
        set snmp-index 5
        config ipv6
            set ip6-address 2000:172:16:202::2/64
            set ip6-allowaccess ping
        end
        set mtu-override enable
        set mtu 1320
    next
end
```

**2.** Configure the IPv6 tunnel:

```
config system ipv6-tunnel
    edit "D_2_B"
        set source 2000:172:16:202::2
        set destination 2000:172:16:202::1
        set interface "port3"
    next
end
```

<!-- page 1043 -->
**3.** Configure the tunnel interface:

```
config system interface
    edit "D_2_B"
        set vdom "root"
        set ip 172.16.210.2 255.255.255.255
        set allowaccess ping https http
        set type tunnel
        set remote-ip 172.16.210.1 255.255.255.255
        set snmp-index 36
        config ipv6
            set ip6-address 2000:172:16:210::2/64
            set ip6-allowaccess ping
            config ip6-extra-addr
                edit fe80::4424/10
                next
            end
        end
        set interface "port3"
    next
end
```

**4.** Verify the interface lists:

```
# diagnose netlink interface list port3
# diagnose netlink interface list D_2_B
```

### Configuring IPv4 over IPv6 DS-Lite service

IPv4 over IPv6 DS-Lite service can be configured on a virtual network enabler (VNE) tunnel. In addition, VNE tunnel fixed IP mode supports username and password authentication.

```
config system vne-tunnel
    set status enable
    set mode {map-e | fixed-ip | ds-lite}
    set ipv4-address <IPv4_address>
    set br <IPv6_address or FQDN>
    set http-username <string>
    set http-password <password>
end
```

| `mode {map-e \| fixed-ip \| ds-` `lite}` | Set the VNE tunnel mode: • map-e: MAP-E • fixed-ip: fixed IP • ds-lite: DS-Lite |
|---|---|

<!-- page 1044 -->

| `ipv4-address <IPv4_address>` | Enter the tunnel IPv4 address and netmask. This setting is optional. |
|---|---|
| `br <IPv6_address or FQDN>` | Enter the IPv6 or FQDN of the border relay. |
| `http-username <string>` | Enter the HTTP authentication user name. |
| `http-password <password>` | Enter the HTTP authentication password. |

DS-Lite allows applications using IPv4 to access the internet with IPv6. DS-Lite is supported by internet providers that do not have enough public IPv4 addresses for their customers, so DS-Lite is used for IPv6 internet connections. When a DS-Lite internet connections is used, the FortiGate encapsulates all data from IPv4 applications into IPv6 packets. The packets are then transmitted to the internet service provider using the IPv6 connection. Next, a dedicated server unpacks the IPv6 packets and forwards the IPv4 data to the actual destination on the internet.

### DS-Lite example

In this example, DS-Lite VNE tunnel mode is used between the FortiGate and the BR.

**To configure a DS-Lite tunnel between the FortiGate and the BR:**

**1.** Configure the IPv6 interface:

```
config system interface
    edit "wan1"
        set vdom "root"
        set mode dhcp
        set allowaccess ping fgfm
        set type physical
        set role wan
        set snmp-index 1
        config ipv6
            set ip6-allowaccess ping
            set dhcp6-information-request enable
            set autoconf enable
            set unique-autoconf-addr enable
        end
    next
end
```

<!-- page 1045 -->
**2.** Configure the VNE tunnel:

```
config system vne-tunnel
    set status enable
    set interface "wan1"
    set ssl-certificate "Fortinet_Factory"
    set auto-asic-offload enable
    set ipv4-address 192.168.1.99 255.255.255.255
    set br "dgw.xxxxx.jp"
    set mode ds-lite
end
```

**3.** View the wan1 IPv6 configuration details:

```
config system interface
    edit "wan1"
        config ipv6
            get
                ip6-mode
                                    : static
                nd-mode
                                    : basic
                ip6-address
                                    : 2001:f70:2880:xxxx:xxxx:xxxx:fe39:ccd2/64
                ip6-allowaccess
                                    : ping
                icmp6-send-redirect : enable
                ra-send-mtu
                                    : enable
                ip6-reachable-time
                                    : 0
                ip6-retrans-time
                                    : 0
                ip6-hop-limit
                                    : 0
                dhcp6-information-request: enable
                cli-conn6-status
                                    : 1
                vrrp-virtual-mac6
                                    : disable
                vrip6_link_local
                                    : ::
                ip6-dns-server-override: enable
                Acquired DNS1
                                    : 2001:f70:2880:xxxx:xxxx:xxxx:fe40:9082
                Acquired DNS2
                                    : ::
                ip6-extra-addr:
                ip6-send-adv
                                    : disable
                autoconf
                                    : enable
                prefix
                            : 2001:f70:2880:xxxx::/64
                preferred-life-time
                                            : 942735360
                valid-life-time
                                    : 1077411840
                unique-autoconf-addr: enable
                interface-identifier: ::
                dhcp6-relay-service : disable
        end
    next
end
```

**4.** Verify the IPv6 address list:

```
# diagnose ipv6 address list
dev=5 devname=wan1 flag= scope=0 prefix=64 addr=2001:f70:2880:xxxx:xxxx:xxxx:fe39:ccd2
preferred=11525 valid=13325 cstamp=6520 tstamp=6892
dev=5 devname=wan1 flag=P scope=253 prefix=64 addr=fe80::xxxx:xxxx:fe39:ccd2
preferred=4294967295 valid=4294967295 cstamp=6373 tstamp=6373
dev=18 devname=root flag=P scope=254 prefix=128 addr=::1 preferred=4294967295 valid=4294967295
cstamp=3531 tstamp=3531
dev=25 devname=vsys_ha flag=P scope=254 prefix=128 addr=::1 preferred=4294967295
valid=4294967295 cstamp=5604 tstamp=5604
dev=27 devname=vsys_fgfm flag=P scope=254 prefix=128 addr=::1 preferred=4294967295
valid=4294967295 cstamp=6377 tstamp=6377
```

<!-- page 1046 -->
**5.** Test the tunnel connection by pinging the Google public DNS IPv6 address:

```
# execute ping6 2001:4860:4860::8888
PING 2001:4860:4860::8888(2001:4860:4860::8888) 56 data bytes
64 bytes from 2001:4860:4860::8888: icmp_seq=1 ttl=114 time=6.89 ms
64 bytes from 2001:4860:4860::8888: icmp_seq=2 ttl=114 time=3.39 ms
64 bytes from 2001:4860:4860::8888: icmp_seq=3 ttl=114 time=3.46 ms
64 bytes from 2001:4860:4860::8888: icmp_seq=4 ttl=114 time=3.34 ms
64 bytes from 2001:4860:4860::8888: icmp_seq=5 ttl=114 time=3.39 ms
--- 2001:4860:4860::8888 ping statistics ---
5 packets transmitted, 5 packets received, 0% packet loss, time 4079ms
rtt min/avg/max/mdev = 3.340/4.097/6.895/1.400 ms
```

### Fixed IP mode example

In this example, fixed IP VNE tunnel mode with HTTP authentication is used between the FortiGate and the BR.

**To configure a fixed IP mode with HTTP authentication between the FortiGate and the BR:**

**1.** Configure the IPv6 interface:

```
config system interface
    edit "wan1"
        set vdom "root"
        set mode dhcp
        set allowaccess ping fgfm
        set type physical
        set role wan
        set snmp-index 1
        config ipv6
            set ip6-allowaccess ping
            set dhcp6-information-request enable
            set autoconf enable
        end
    next
end
```

<!-- page 1047 -->
**2.** Configure the VNE tunnel:

```
config system vne-tunnel
    set status enable
    set interface "wan1"
    set ipv4-address 120.51.xxx.xxx1 255.255.255.255
    set br "2001:f60:xxxx:xxxx::1"
    set update-url "https://ddnsweb1.ddns.xxxxxx.jp/cgi-bin/ddns_
api.cgi?d=xxxxxx.v4v6.xxxxx.jp&p=**********&a=[IP6]&u=xxxxxx.v4v6.xxxxx.jp"
    set mode fixed-ip
    set http-username "laptop-1"
    set http-password **********
end
```

**3.** Verify the wan1 IPv6 configuration details:

```
config system interface
    edit "wan1"
        config ipv6
            get
                ....
```

**4.** Verify the VNE daemon:

```
  # diagnose test application vned 1
  ----------------------------------------------------------------------------
  vdom: root/0, is master, devname=wan1 link=0 tun=vne.root mode=fixed-ip ssl_cert=Fortinet_
  Factory
  end user ipv6 perfix: 2001:f70:2880:xxxx::/64
  interface ipv6 addr: 2001:f70:2880:xxxx:xxxx:xxxx:fe39:ccd2
  config ipv4 perfix: 120.51.xxx.xxx1/255.255.255.255
  config br: 2001:f60:xxxx:xxxx::1
  HTTP username: laptop-1
  update url: https://ddnsweb1.ddns.xxxxxx.jp/cgi-bin/ddns_
  api.cgi?d=xxxxxx.v4v6.xxxxx.jp&p=**********&a=[IP6]&u=xxxxxx.v4v6.xxxxx.jp
  host: ddnsweb1.ddns.xxxxxx.jp path: /cgi-bin/ddns_
  api.cgi?d=xxxxxx.v4v6.xxxxx.jp&p=**********&a=[IP6]&u=xxxxxx.v4v6.xxxxx.jp port:443 ssl: 1
  tunnel br: 2001:f60:xxxx:xxxx::1
  tunnel ipv6 addr: 2001:f70:2880:xxxx:xxxx:xxxx:fe39:ccd2
  tunnel ipv4 addr: 120.51.xxx.xxx1/255.255.255.255
  update result: <H1>DDNS API</H1><HR><H2>* Query parameter check :
  OK</H2>FQDN=xxxxxx.v4v6.xxxxx.jp<BR>Password=**********<BR>IPv6=2001:f70:2880:xxxx:xxxx:xxxx:f
  e39:ccd2<BR>UID=xxxxxx.v4v6.xxxxx.jp<BR>Address=2001:f70:2880:xxxx:xxxx:xxxx:fe39:ccd2<BR><H
  2>* routerinfo check : OK</H2><H2>* records check : OK</H2><H2>* routerinfo update :
  OK</H2><H2>* records update : OK</H2><H2>* DDNS API update : Success [2022-01-18 18:37:58
  1642498678]</H2>
  Fixed IP rule client: state=succeed retries=0 interval=0 expiry=0 reply_code=0
  fqdn=2001:f60:xxxx:xxxx::1 num=1 cur=0 ttl=4294967295 expiry=0
  2001:f60:xxxx:xxxx::1
  Fixed IP DDNS client: state=succeed retries=0 interval=10 expiry=0 reply_code=200
fqdn=ddnsweb1.ddns.xxxxxx.jp num=1 cur=0 ttl=6 expiry=0
2001:f61:0:2a::18
```

<!-- page 1048 -->
**5.** Test the tunnel connection by pinging the Google public DNS IPv4 and IPv6 addresses:

```
# execute ping 8.8.8.8
PING 8.8.8.8 (8.8.8.8): 56 data bytes
64 bytes from 8.8.8.8: icmp_seq=0 ttl=119 time=3.7 ms
64 bytes from 8.8.8.8: icmp_seq=1 ttl=119 time=3.6 ms
64 bytes from 8.8.8.8: icmp_seq=2 ttl=119 time=3.6 ms
64 bytes from 8.8.8.8: icmp_seq=3 ttl=119 time=3.6 ms
64 bytes from 8.8.8.8: icmp_seq=4 ttl=119 time=3.5 ms
--- 8.8.8.8 ping statistics ---
5 packets transmitted, 5 packets received, 0% packet loss
round-trip min/avg/max = 3.5/3.6/3.7 ms
# execute ping6 2001:4860:4860::8888
PING 2001:4860:4860::8888(2001:4860:4860::8888) 56 data bytes
64 bytes from 2001:4860:4860::8888: icmp_seq=1 ttl=114 time=6.99 ms
64 bytes from 2001:4860:4860::8888: icmp_seq=2 ttl=114 time=3.61 ms
64 bytes from 2001:4860:4860::8888: icmp_seq=3 ttl=114 time=3.34 ms
64 bytes from 2001:4860:4860::8888: icmp_seq=4 ttl=114 time=3.27 ms
64 bytes from 2001:4860:4860::8888: icmp_seq=5 ttl=114 time=3.75 ms
--- 2001:4860:4860::8888 ping statistics ---
5 packets transmitted, 5 packets received, 0% packet loss, time 4039ms
rtt min/avg/max/mdev = 3.276/4.195/6.992/1.409 ms
```

## IPv6 Simple Network Management Protocol

Simple Network Management Protocol (SNMP) in IPv6 is similar to IPv4, with the main difference being the address format. Despite this, SNMP's principles and functionalities, including network management, device monitoring, and performance information gathering, remain consistent across both versions. See SNMP on page 4349 for more information.

### SNMP for monitoring interface status example

In this example, SNMP manager (2001:db8:d0c:2::1) is configured to receive notifications when a FortiGate port either goes down or is brought up. Additionally, the SNMP manager has the capability to query the current status of the FortiGate port.

Please note that the IPv6 addresses used in this example are for illustrative purposes only and should not be used in your environment. The 2001:db8::/32 prefix is a special IPv6 prefix designated for use in documentation examples. See RFC 3849 for more information.

<!-- page 1049 -->

**To configure SNMP for monitoring interface status in the GUI:**

**1.** Configure the Interface access: **a.** Go to *Network > Interfaces* and edit *port1*. **b.** In the *Administrative Access* options, enable *SNMP* under *IPv6*. **c.** Click *OK*. **2.** Configure the SNMP agent: **a.** Go to *System > SNMP*. **b.** Enable *SNMP Agent*. **c.** Configure the following fields:

| **Description** | Branch |
|---|---|
| **Location** | Burnaby |
| **Contact Info** | Jane Doe |

**d.** Click *Apply*. **3.** Configure an SNMP v3 user: **a.** Go to *System > SNMP*. **b.** In the *SNMP v3* table, click *Create New*. **c.** Configure the following fields:

| **User Name** | Interface_Status |
|---|---|
| **Security Level** | Authentication |
| **Authentication Algorithm** | SHA1 |
| **Password** | ******* |
| **IPv6 Hosts > IP Address** | 2001:db8:d0c:2::1 |

**d.** Click *OK*. **e.** Click *Apply*.

**To configure SNMP for monitoring interface status in the CLI:**

**1.** Configure the Interface access:

```
config system interface
    edit port1
        config ipv6
            append ip6-allowaccess snmp
        end
    next
end
```

**2.** Configure the SNMP agent:

```
config system snmp sysinfo
    set status enable
    set description Branch
    set contact-info "Jane Doe"
    set location Burnaby
end
```

<!-- page 1050 -->
**3.** Configure an SNMP v3 user:

```
config system snmp user
    edit "Interface_Status"
        set notify-hosts6 2001:db8:d0c:2::1
        set security-level auth-no-priv
        set auth-proto sha
        set auth-pwd ********************
    next
end
```

### Verification

**To verify the SNMP configuration:**

**1.** Start the packet capture on interface port1 with the filter set to port 162. See Using the packet capture tool on page 1151 for more information. **2.** Turn off one of the FortiGate interface statuses to down; in this case, port2. **3.** Save the packet capture.

The SNMP v3 trap is observed to be transmitted from port1 to the SNMP manager. It's also noteworthy that the *msgAuthenticationParameters* are configured, signifying that authentication is active. However, the absence of *msgPrivacyParameters* suggests that encryption is not in place, a fact further corroborated by the plaintext nature of the *msgData*.

<!-- page 1051 -->

**4.** Verify that the SNMP manager has received the trap. See Important SNMP traps on page 4356 for an example of a trap. **5.** Verify that the SNMP manager can successfully query and receive a response on the current status of the FortiGate ports.

```
# snmpwalk -v3 -u Interface_Status
                                    -l authNoPriv -a SHA -A xxxxxxxx udp6:2001:db8:d0c:2::f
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

## Dynamic routing in IPv6

The principles that govern dynamic routing in IPv6 are fundamentally the same as those in IPv4. However, it’s crucial to understand that while IPv6 operates similarly to IPv4 in terms of routing, it utilizes a distinct routing table and process.

When a router receives a packet, the routing scheme of the packet determines how the traffic will be routed. If the packet is using the IPv4 scheme, the router will refer to the IPv4 routing table to determine the best path for the packet. This table contains all the necessary information about network paths within the IPv4 framework. See Dynamic routing on page 675 for more information.

Conversely, if the router receives a packet with an IPv6 address, it will consult the IPv6 routing table. This separate table contains all the relevant information for routing within the IPv6 framework.

In essence, while both IPv4 and IPv6 use similar methods for routing packets, they each have their own dedicated processes and tables to ensure efficient and accurate routing.

Go to *System > Feature Visibility*. Search for and enable *Advanced Routing* to configure dynamic routing options in the GUI. See Feature visibility on page 4435 for more information.

This section includes:

- OSPFv3 and IPv6 on page 1052

- BGP and IPv6 on page 1053

To view the routing table and perform route look-ups in the GUI, go to *Dashboard > Network Monitor > Routing*.

<!-- page 1052 -->

**To view the routing table in the CLI:**

```
# get router info6 routing-table
IPv6 Routing Table
Codes: K - kernel route, C - connected, S - static, R - RIP, O - OSPF,
       IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2
       i - IS-IS, B - BGP, V - BGP VPNv6
       * - candidate default
Timers: Uptime
Routing table for VRF=0
B*
        ::/0 [20/0] via fe80::20c:29ff:febc:eec2, port3, 02:45:56, [1024/0]
C
        ::1/128 via ::, root, 03:45:04
B
        64:ff9b::/96 [20/0] via fe80::20c:29ff:febc:eec2, port3, 02:45:56, [1024/0]
C
        2001:db8:d0c:1::/64 via ::, port1, 00:33:21
O
        2001:db8:d0c:2::/64 [110/2] via fe80::20c:29ff:fe4d:f81f, port1, 00:33:04, [1024/0]
                            [110/2] via fe80::20c:29ff:fe6b:b2c9, port2, 00:33:04, [1024/0]
C
        2001:db8:d0c:3::/64 via ::, port2, 03:45:04
O
        2001:db8:d0c:4::/64 [110/2] via fe80::20c:29ff:fe4d:f81f, port1, 00:33:04, [1024/0]
O
        2001:db8:d0c:5::/64 [110/2] via fe80::20c:29ff:fe6b:b2c9, port2, 02:51:32, [1024/0]
C
        2001:db8:d0c:6::/64 via ::, port3, 03:45:04
```

### OSPFv3 and IPv6

OSPF version 3 (OSPFv3) includes support for IPv6 and can only be configured via the CLI. Unlike its predecessor, OSPFv2, which uses IPv4, OSPFv3 utilizes IPv6 addresses. However, the area numbers in OSPFv3

<!-- page 1053 -->

still adhere to the 32-bit numbering system of OSPFv2, as described in RFC 2740. Likewise, the router ID and area ID are in the same format as OSPFv2. See OSPF on page 698 for more information.

For IPv6, the main difference in OSPFv3 is that rather than using a network statement to enable OSPFv3 on an interface, you define OSPF6 (OSPF for IPv6) interfaces, which are bound to the interface and area. This configuration must be done in the CLI, as follows:

```
config router ospf6
    set router-id <id>
    config area
        edit <id>
        next
    end
    config ospf6-interface
        edit <name>
            set interface <string>
            set area-id <id>
        next
    end
end
```

Note that OSPFv3 neighbors use link-local IPv6 addresses, but with broadcast and point-to-point network types, and neighbors are automatically discovered. You only have to manually configure neighbors when using non-broadcast network types.

See Basic OSPFv3 example on page 1087 for a sample configuration.

### BGP and IPv6

Border Gateway Protocol (BGP) is a standardized routing protocol that is used to route traffic across the internet. See BGP on page 716 for more information.

FortiGate units support IPv6 over BGP using the same `config router bgp` command as IPv4, but different subcommands.

The main CLI keywords have IPv6 equivalents that are identified by the “6” on the end of the keyword, such as with `config network6` or `set allowas-in6`.

See config router bgp for a comprehensive list of commands.

See Basic IPv6 BGP example on page 1095 for a sample configuration.

## IPv6 configuration examples

The following topics provide instructions on different IPv6 configuration examples:

- IPv6 quick start example on page 1054

- Site-to-site IPv6 over IPv6 VPN example on page 1060

- Site-to-site IPv4 over IPv6 VPN example on page 1069

- Site-to-site IPv6 over IPv4 VPN example on page 1078

- Basic OSPFv3 example on page 1087

<!-- page 1054 -->

- Basic IPv6 BGP example on page 1095

- NPTv6 protocol for IPv6 address translation example on page 1098

- Enhancing SIP reliability in 464XLAT environments on page 1102

### IPv6 quick start example

In this example, a host belonging to a specific range on the internal IPv6 network can communicate exclusively with the web server and FTP server.

Additionally, all internal clients can access the Internet.

### Prerequisites

Before you begin to configure IPv6, go through the following steps:

**1.** Obtain an IPv6 /48 global routing prefix, commonly known as a site prefix. To procure a 48-bit IPv6 site prefix for your organization simply liaise with your ISP. **2.** Design a subnetting plan for your organization's IPv6 network using a 16-bit subnet ID, allowing for up to 65 535 subnets. The specific scheme will depend on the network's size, structure, and the organization's needs.

At this stage, the following installation and configuration conditions are assumed:

- You have administrative access to the GUI or CLI.

- The FortiGate unit is incorporated into your WAN or other networks, but for simplicity, only the standalone ForiGate configuration is displayed.

### Topology

The following topology is used for this example:

- The company is assigned the site prefix of 2001:db8:d0c::/48 by their ISP.

- The IPv6 address for the Web Server is 2001:db8:d0c:3::1/64.

- The IPv6 address for the FTP Server is 2001:db8:d0c:3::2/64.

- The IPv6 address for the TFTP Server is 2001:db8:d0c:3::3/64.

- The range on the internal IPv6 network that can access both servers is from 2001:db8:d0c:2::1 to 2001:db8:d0c:2::32.

<!-- page 1055 -->

- The IPv6 address of port1 is 2001:db8:d0c:1::1/64.

- The IPv6 address of port2 is 2001:db8:d0c:2::f/64.

- The IPv6 address of port3 is 2001:db8:d0c:3::f/64.

- The IPv6 address of the default gateway is 2001:db8:d0c:1::f/64.

Please note that the IPv6 addresses used in this example are for illustrative purposes only and should not be used in your environment. The 2001:db8::/32 prefix is a special IPv6 prefix designated for use in documentation examples. See RFC 3849 for more information.

**To configure the example in the GUI:**

**1.** Configure the IPv6 address on port1, port2 and port3: **a.** Go to *Network > Interfaces* and edit port1. **b.** For *IPv6 addressing Mode*, select manual and enter the *IPv6 Address/Prefix*.

| **IPv6 Address/Prefix** | 2001:db8:d0c:1::1/64 |
|---|---|

**c.** Click *OK*. **d.** Repeat steps a and b for port2.

| **IPv6 Address/Prefix** | 2001:db8:d0c:2::f/64 |
|---|---|

**e.** Repeat steps a and b for port3.

| **IPv6 Address/Prefix** | 2001:db8:d0c:3::f/64 |
|---|---|

**2.** Configure the default route: **a.** Go to *Network > Static Routes*. **b.** Click *Create New > IPv6 Static Route*. **c.** Configure the following settings:

| **Destination** | ::/0 |
|---|---|
| **Gateway Address** | 2001:db8:d0c:1::f |
| **Interface** | port1 |

**d.** Select *OK*. **3.** Configure the IPv6 firewall address for the Web Server: **a.** Go to *Policy & Objects > Addresses* and select *IPv6 Address*. **b.** Select *Create new*. **c.** Fill out the fields with the following information:

| **Name** | Web_Server |
|---|---|
| **Type** | IPv6 Subnet |
| **IPv6 Address** | 2001:db8:d0c:3::1/128 |

**d.** Select *OK*.

<!-- page 1056 -->

**4.** Configure the IPv6 firewall address for the FTP Server: **a.** Go to *Policy & Objects > Addresses* and select *IPv6 Address*. **b.** Select *Create new*. **c.** Fill out the fields with the following information:

| **Name** | FTP_Server |
|---|---|
| **Type** | IPv6 Subnet |
| **IPv6 Address** | 2001:db8:d0c:3::2/128 |

**d.** Select *OK*. **5.** Configure the IPv6 address group, which includes both the Web and FTP servers: **a.** Go to *Policy & Objects > Addresses* and select *IPv6 Address Group*. **b.** Fill out the fields with the following information:

| **Group name** | Custom_Server |
|---|---|
| **Members** | Web_Server, FTP_Server |

**c.** Select *OK*. **6.** Configure the IPv6 firewall address for the Internal IPv6 network range which can access both the Web and FTP server: **a.** Go to *Policy & Objects > Addresses* and select *IPv6 Address*. **b.** Select *Create new*. **c.** Fill out the fields with the following information:

| **Name** | Internal_Custom_Range |
|---|---|
| **Type** | IPv6 Range |
| **IP Range** | 2001:db8:d0c:2::1 - 2001:db8:d0c:2::32 |

**d.** Select *OK*. **7.** Configure the IPv6 firewall policy to allow IPv6 traffic from *Internal_Custom_Range* to *Custom_Server*: **a.** Go to *Policy & Objects > Firewall Policy*. **b.** Click *Create New*. **c.** Name the policy and configure the following parameters:

| **Incoming Interface** | port2 |
|---|---|
| **Outgoing Interface** | port3 |
| **Source** | Internal_Custom_Range |
| **Destination** | Custom_Server |
| **Schedule** | always |
| **Service** | FTP, HTTPS |
| **Action** | ACCEPT |

**d.** Click *OK*.

<!-- page 1057 -->

**8.** Configure the IPv6 firewall policy to allow IPv6 traffic from internal clients to the Internet: **a.** Go to *Policy & Objects > Firewall Policy*. **b.** Click *Create New*. **c.** Name the policy and configure the following parameters:

| **Incoming Interface** | port2 |
|---|---|
| **Outgoing Interface** | port1 |
| **Source** | all |
| **Destination** | all |
| **Schedule** | always |
| **Service** | ALL |
| **Action** | ACCEPT |

**d.** Click *OK*.

**To configure the example in the CLI:**

**1.** Configure the IPv6 address on port1, port2, and port3:

```
config system interface
    edit "port1"
        config ipv6
            set ip6-address 2001:db8:d0c:1::1/64
        end
    next
    edit "port2"
        config ipv6
            set ip6-address 2001:db8:d0c:2::f/64
        end
    next
    edit "port3"
        config ipv6
            set ip6-address 2001:db8:d0c:3::f/64
        end
    next
end
```

**2.** Configure the default route:

```
config router static6
    edit 0
        set gateway 2001:db8:d0c:1::f
        set device "port1"
    next
end
```

**3.** Configure the IPv6 firewall address for the Web Server:

<!-- page 1058 -->

```
config firewall address6
    edit "Web_Server"
        set ip6 2001:db8:d0c:3::1/128
    next
end
```

**4.** Configure the IPv6 firewall address for the FTP Server:

```
config firewall address6
    edit "FTP_Server"
        set ip6 2001:db8:d0c:3::2/128
    next
end
```

**5.** Configure the IPv6 address group, which includes for the Web and FTP Servers:

```
config firewall addrgrp6
    edit "Custom_Server"
        set member "FTP_Server" "Web_Server"
    next
end
```

**6.** Configure the IPv6 firewall address for the Internal IPv6 network range which can access both the Web and FTP Server:

```
config firewall address6
    edit "Internal_Custom_Range"
        set type iprange
        set start-ip 2001:db8:d0c:2::1
        set end-ip 2001:db8:d0c:2::32
    next
end
```

**7.** Configure the IPv6 firewall policy to allow IPv6 traffic from *Internal_Custom_Range* to *Custom_Server*:

```
config firewall policy
    edit 1
        set name "IPv6_internal_to_server"
        set srcintf "port2"
        set dstintf "port3"
        set action accept
        set srcaddr6 "Internal_Custom_Range"
        set dstaddr6 "Custom_Server"
        set schedule "always"
        set service "FTP" "HTTPS"
        set utm-status enable
        set logtraffic all
    next
end
```

**8.** Configure the IPv6 firewall policy to allow IPv6 traffic from Internal clients to the Internet:

<!-- page 1059 -->

```
config firewall policy
    edit 1
        set name "IPv6_internal_to_internet"
        set srcintf "port2"
        set dstintf "port1"
        set action accept
        set srcaddr6 "all"
        set dstaddr6 "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set logtraffic all
    next
end
```

### Verification

The following commands can be used to verify that IPv6 traffic is entering and leaving the FortiGate as expected. See Debugging the packet flow on page 5607 for more information.

```
diagnose debug enable
diagnose debug flow trace start6 200
```

The output below indicates that hosts belonging to the *Internal_Custom_Range* can successfully reach both the *Web_Server* and *FTP_Server* defined in the *Custom_Server* address group.

However, they are unable to reach the TFTP server, as it is not included in the *Custom_Server* group. Furthermore, hosts with IPv6 addresses that do not belong to the *Internal_Custom_Range* are not able to access *Custom_Server*.

**Host belonging to Internal_Custom_Range accessing Web_Server:**

```
id=65308 trace_id=21 func=resolve_ip6_tuple_fast line=4962 msg="vd-root:0 received a packet
(proto=6, 2001:db8:d0c:2::1:55114->2001:db8:d0c:3::1:443) from port2."
id=65308 trace_id=21 func=resolve_ip6_tuple line=5102 msg="allocate a new session-0000006b"
id=65308 trace_id=21 func=ip6_route_input line=2186 msg="find a route: gw-:: via port3 err 0 flags
40000001"
id=65308 trace_id=21 func=fw6_forward_handler line=501 msg="Check policy between port2 -> port3"
id=65308 trace_id=21 func=fw6_forward_handler line=638 msg="Allowed by Policy-1:"
```

**Host belonging to Internal_Custom_Range accessing FTP_Server:**

```
id=65308 trace_id=6 func=resolve_ip6_tuple_fast line=4962 msg="vd-root:0 received a packet
(proto=6, 2001:db8:d0c:2::32:50982->2001:db8:d0c:3::2:21) from port2."
id=65308 trace_id=6 func=resolve_ip6_tuple line=5102 msg="allocate a new session-00000053"
id=65308 trace_id=6 func=ip6_route_input line=2186 msg="find a route: gw-:: via port3 err 0 flags
40000001"
id=65308 trace_id=6 func=fw6_forward_handler line=501 msg="Check policy between port2 -> port3"
id=65308 trace_id=6 func=fw6_forward_handler line=638 msg="Allowed by Policy-1:"
```

<!-- page 1060 -->
**Host belonging to Internal_Custom_Range accessing TFTP Server:**

```
id=65308 trace_id=17 func=resolve_ip6_tuple_fast line=4962 msg="vd-root:0 received a packet
(proto=17, 2001:db8:d0c:2::32:65316->2001:db8:d0c:3::3:69) from port2."
id=65308 trace_id=17 func=resolve_ip6_tuple line=5102 msg="allocate a new session-00000055"
id=65308 trace_id=17 func=ip6_route_input line=2186 msg="find a route: gw-:: via port3 err 0 flags
40000001"
id=65308 trace_id=17 func=fw6_forward_handler line=501 msg="Check policy between port2 -> port3"
id=65308 trace_id=17 func=fw6_forward_handler line=530 msg="Denied by forward policy check"
```

**Host not belonging to Internal_Custom_Range accessing FTP_Server:**

```
id=65308 trace_id=1 func=resolve_ip6_tuple_fast line=4962 msg="vd-root:0 received a packet
(proto=6, 2001:db8:d0c:2::33:52555->2001:db8:d0c:3::2:21) from port2."
id=65308 trace_id=1 func=resolve_ip6_tuple line=5102 msg="allocate a new session-0000004d"
id=65308 trace_id=1 func=ip6_route_input line=2186 msg="find a route: gw-:: via port3 err 0 flags
40000001"
id=65308 trace_id=1 func=fw6_forward_handler line=501 msg="Check policy between port2 -> port3"
id=65308 trace_id=1 func=fw6_forward_handler line=530 msg="Denied by forward policy check"
```

**Internal clients accessing the Internet:**

The output below indicates that internal clients can successfully reach the internet.

**1.** Go to *Log & Report > Forward Traffic*. **2.** View the log details in the GUI, or download the log file:

```
1: date=2023-05-10 time=13:22:54 eventtime=1683750174692262952 tz="-0700" logid="0000000013"
type="traffic" subtype="forward" level="notice" vd="root" srcip=2001:db8:d0c:2::1
srcport=64780 srcintf="port2" srcintfrole="undefined" dstip=64:ff9b::83fd:21c8 dstport=443
dstintf="port1" dstintfrole="undefined" sessionid=15723 proto=6 action="close" policyid=2
policytype="policy" poluuid="ea8a972e-d7e9-51ed-9b29-757f04e7194c" policyname="IPv6_internal_
to_internet" srccountry="Reserved" service="HTTPS" trandisp="noop" duration=3 sentbyte=47192
rcvdbyte=13199 sentpkt=49 rcvdpkt=48 appcat="unscanned"
2: date=2023-05-10 time=13:19:47 eventtime=1683749987902192921 tz="-0700" logid="0000000013"
type="traffic" subtype="forward" level="notice" vd="root" srcip=2001:db8:d0c:2::33
srcport=51246 srcintf="port2" srcintfrole="undefined" dstip=64:ff9b::349f:31c7 dstport=443
dstintf="port1" dstintfrole="undefined" sessionid=15126 proto=6 action="close" policyid=2
policytype="policy" poluuid="ea8a972e-d7e9-51ed-9b29-757f04e7194c" policyname="IPv6_internal_
to_internet" srccountry="Reserved" service="HTTPS" trandisp="noop" duration=59 sentbyte=5109
rcvdbyte=7726 sentpkt=13 rcvdpkt=11 appcat="unscanned"
```

### Site-to-site IPv6 over IPv6 VPN example

In this example, clients on IPv6-addressed networks communicate securely over public IPv6 infrastructure.

The following topology is used for this example:

<!-- page 1061 -->

- Port2 connects to the public network and port3 connects to the local network.

- The IPv6 address for HQ1 port2 and port3 is 2001:db8:d0c:1::e and 2001:db8:d0c:4::e, respectively.

- The IPv6 address for HQ2 port2 and port3 is 2001:db8:d0c:2::e and 2001:db8:d0c:3::e, respectively.

Please note that the IPv6 addresses used in this example are for illustrative purposes only and should not be used in your environment. The 2001:db8::/32 prefix is a special IPv6 prefix designated for use in documentation examples. See RFC 3849 for more information.

**To configure the example in the GUI:**

**1.** Configure the HQ1 FortiGate. **a.** Configure the IPv6 address on port2 and port3: **i.** Go to *Network > Interfaces* and edit port2. **ii.** Set *IPv6 addressing mode* to *Manual* and enter the *IPv6 Address/Prefix*.

| **IPv6 Address/Prefix** | 2001:db8:d0c:1::e/64 |
|---|---|

**iii.** Click *OK*. **iv.** Repeat these steps for port3.

| **IPv6 Address/Prefix** | 2001:db8:d0c:4::e/64 |
|---|---|

**b.** Configure IPsec settings: **i.** Go to *VPN > IPsec Wizard* and enter a VPN name. **ii.** Set *Template type* to *Custom*. **iii.** Click *Next*. **iv.** Configure the following *Network* settings:

| **IP Version** | IPv6 |
|---|---|
| **Remote Gateway** | Static IP Address |
| **IP Address** | 2001:db8:d0c:2::e |
| **Interface** | port2 |

**v.** Configure the following *Authentication* settings:

| **Method** | Pre-shared Key |
|---|---|

<!-- page 1062 -->

| **Pre-shared Key** | sample |
|---|---|

**vi.** Configure the following *New Phase 2* settings:

| **Local Address** | IPv6 Subnet |
|---|---|
| **Remote Address** | IPv6 Subnet |

**c.** Configure the IPv6 firewall policy to allow IPv6 traffic from port3 to the IPsec interface: **i.** Go to *Policy & Objects > Firewall Policy*. **ii.** Click *Create New*. **iii.** Name the policy and configure the following parameters:

| **Incoming Interface** | port3 |
|---|---|
| **Outgoing Interface** | to_HQ2 |
| **Source** | all |
| **Destination** | all |
| **Schedule** | always |
| **Service** | ALL |
| **Action** | ACCEPT |

**iv.** Click *OK*. **d.** Configure the IPv6 firewall policy to allow IPv6 traffic from the IPsec interface to port3: **i.** Go to *Policy & Objects > Firewall Policy*. **ii.** Click *Create New*. **iii.** Name the policy and configure the following parameters:

| **Incoming Interface** | to_HQ2 |
|---|---|
| **Outgoing Interface** | port3 |
| **Source** | all |
| **Destination** | all |
| **Schedule** | always |
| **Service** | ALL |
| **Action** | ACCEPT |

**iv.** Click *OK*. **e.** Configure the static routes: **i.** Go to *Network > Static Routes*. **ii.** Click *Create New > IPv6 Static Route*. **iii.** Configure the following settings for the default route to the remote VPN gateway:

| **Destination** | ::/0 |
|---|---|

<!-- page 1063 -->

| **Gateway Address** | 2001:db8:d0c:1::f |
|---|---|
| **Interface** | port2 |

**iv.** Select *OK*. **v.** Repeat the first two steps and configure the following settings for the route to the remote protected network:

| **Destination** | 2001:db8:d0c:3::/64 |
|---|---|
| **Interface** | to_HQ2 |

**vi.** Select *OK*. **vii.** Repeat the first two steps and configure the following settings for the blackhole route:

| **Destination** | 2001:db8:d0c:3::/64 |
|---|---|
| **Interface** | Blackhole |
| **Administrative Distance** | 254 |

**viii.** Select *OK*. **2.** Configure the HQ2 FortiGate: **a.** Configure the IPv6 address on port2 and port3: **i.** Go to *Network > Interfaces* and edit port2. **ii.** Set *IPv6 addressing mode* to *Manual* and enter the *IPv6 Address/Prefix*.

| **IPv6 Address/Prefix** | 2001:db8:d0c:2::e/64 |
|---|---|

**iii.** Click *OK*. **iv.** Repeat these steps for port3.

| **IPv6 Address/Prefix** | 2001:db8:d0c:3::e/64 |
|---|---|

**b.** Configure IPsec settings: **i.** Go to *VPN > IPsec Wizard* and enter a VPN name. **ii.** Set *Template type* to *Custom*. **iii.** Click *Next*. **iv.** Configure the following *Network* settings:

| **IP Version** | IPv6 |
|---|---|
| **Remote Gateway** | Static IP Address |
| **IP Address** | 2001:db8:d0c:1::e |
| **Interface** | port2 |

**v.** Configure the following *Authentication* settings:

| **Method** | Pre-shared Key |
|---|---|
| **Pre-shared Key** | sample |

<!-- page 1064 -->

**vi.** Configure the following *New Phase 2* settings:

| **Local Address** | IPv6 Subnet |
|---|---|
| **Remote Address** | IPv6 Subnet |

**c.** Configure the IPv6 firewall policy to allow IPv6 traffic from port3 to the IPsec interface: **i.** Go to *Policy & Objects > Firewall Policy*. **ii.** Click *Create New*. **iii.** Name the policy and configure the following parameters:

| **Incoming Interface** | port3 |
|---|---|
| **Outgoing Interface** | to_HQ1 |
| **Source** | all |
| **Destination** | all |
| **Schedule** | always |
| **Service** | ALL |
| **Action** | ACCEPT |

**iv.** Click *OK*. **d.** Configure the IPv6 firewall policy to allow IPv6 traffic from the IPsec interface to port3: **i.** Go to *Policy & Objects > Firewall Policy*. **ii.** Click *Create New*. **iii.** Name the policy and configure the following parameters:

| **Incoming Interface** | to_HQ1 |
|---|---|
| **Outgoing Interface** | port3 |
| **Source** | all |
| **Destination** | all |
| **Schedule** | always |
| **Service** | ALL |
| **Action** | ACCEPT |

**iv.** Click *OK*. **e.** Configure the static routes: **i.** Go to *Network > Static Routes*. **ii.** Click *Create New > IPv6 Static Route*. **iii.** Configure the following settings for the default route to the remote VPN gateway:

| **Destination** | ::/0 |
|---|---|
| **Gateway Address** | 2001:db8:d0c:2::f |
| **Interface** | port2 |

<!-- page 1065 -->

**iv.** Select *OK*. **v.** Repeat the first two steps and configure the following settings for the route to the remote protected network:

| **Destination** | 2001:db8:d0c:4::/64 |
|---|---|
| **Interface** | to_HQ1 |

**vi.** Select *OK*. **vii.** Repeat the first two steps and configure the following settings for the blackhole route:

| **Destination** | 2001:db8:d0c:4::/64 |
|---|---|
| **Interface** | Blackhole |
| **Administrative Distance** | 254 |

**viii.** Select *OK*.

**To configure the example in the CLI:**

**1.** Configure the HQ1 FortiGate. **a.** Configure the IPv6 address on port2 and port3:

```
config system interface
    edit port2
        config ipv6
            set ip6-address 2001:db8:d0c:1::e/64
        end
    next
    edit port3
        config ipv6
            set ip6-address 2001:db8:d0c:4::e/64
        end
    next
end
```

**b.** Configure IPsec settings:

```
config vpn ipsec phase1-interface
    edit "to_HQ2"
        set interface port2
        set ip-version 6
        set peertype any
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set remote-gw6 2001:db8:d0c:2::e
        set psksecret sample
    next
end
config vpn ipsec phase2-interface
    edit "to_HQ2"
        set phase1name "to_HQ2"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm
aes256gcm chacha20poly1305
        set src-addr-type subnet6
        set dst-addr-type subnet6
    next
end
```

<!-- page 1066 -->
**c.** Configure the IPv6 firewall policy to allow IPv6 traffic between port3 to the IPsec interface:

```
config firewall policy
    edit 1
        set srcintf "port3"
        set dstintf "to_HQ2"
        set srcaddr6 "all"
        set dstaddr6 "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set logtraffic "all"
    next
    edit 2
        set srcintf "to_HQ2"
        set dstintf "port3"
        set srcaddr6 "all"
        set dstaddr6 "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set logtraffic "all"
    next
end
```

**d.** Configure the static routes:

```
config router static6
    edit 1
        set gateway 2001:db8:d0c:1::f
        set device "port2"
    next
    edit 2
        set dst 2001:db8:d0c:3::/64
        set device "to_HQ2"
    next
    edit 3
        set dst 2001:db8:d0c:3::/64
        set blackhole enable
        set distance 254
    next
end
```

**2.** Configure the HQ2 FortiGate.

<!-- page 1067 -->

**a.** Configure the IPv6 address on port2 and port3:

```
config system interface
    edit port2
        config ipv6
            set ip6-address 2001:db8:d0c:2::e/64
        end
    next
    edit port3
        config ipv6
            set ip6-address 2001:db8:d0c:3::e/64
        end
    next
end
```

**b.** Configure IPsec settings:

```
config vpn ipsec phase1-interface
    edit "to_HQ1"
        set interface port2
        set ip-version 6
        set peertype any
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set remote-gw6 2001:db8:d0c:1::e
        set psksecret sample
    next
end
config vpn ipsec phase2-interface
    edit "to_HQ2"
        set phase1name "to_HQ1"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm
aes256gcm chacha20poly1305
        set src-addr-type subnet6
        set dst-addr-type subnet6
    next
end
```

**c.** Configure the IPv6 firewall policy to allow IPv6 traffic between port3 to the IPsec interface:

```
config firewall policy
    edit 1
        set srcintf "port3"
        set dstintf "to_HQ1"
        set srcaddr6 "all"
        set dstaddr6 "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set logtraffic "all"
    next
    edit 2
        set srcintf "to_HQ1"
        set dstintf "port3"
        set srcaddr6 "all"
        set dstaddr6 "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set logtraffic "all"
    next
end
```

<!-- page 1068 -->
**d.** Configure the static routes:

```
config router static6
    edit 1
        set gateway 2001:db8:d0c:2::f
        set device "port2"
    next
    edit 2
        set dst 2001:db8:d0c:4::/64
        set device "to_HQ1"
    next
    edit 3
        set dst 2001:db8:d0c:4::/64
        set blackhole enable
        set distance 254
    next
end
```

### Verification

The following commands are useful to check IPsec phase1/phase2 interface status:

**1.** Run the `diagnose vpn ike gateway list` command on HQ1. The system should return the following:

```
vd: root/0
name: to_HQ2
version: 1
interface: port2 6
addr: 2001:db8:d0c:1::e:500 -> 2001:db8:d0c:2::e:500
tun_id: 10.0.0.1/::10.0.0.1
remote_location: 0.0.0.0
network-id: 0
created: 1537s ago
peer-id: 2001:db8:d0c:2::e
peer-id-auth: no
IKE SA: created 1/1
                     established 1/1
                                      time 0/0/0 ms
IPsec SA: created 1/1
                       established 1/1
                                        time 0/0/0 ms
  id/spi: 160 8d7231820bb5ffd9/6c840a4c11b57927
  direction: initiator
  status: established 1537-1537s ago = 0ms
  proposal: aes128-sha256
  key: 32d8521a77d98529-5fe4b67914d30f87
  lifetime/rekey: 86400/84562
  DPD sent/recv: 00000007/00000003
  peer-id: 2001:db8:d0c:2::e
```

<!-- page 1069 -->
**2.** Run the `diagnose vpn tunnel list` command on HQ1. The system should return the following:

```
list all ipsec tunnel in vd 0
------------------------------------------------------
name=to_HQ2 ver=1 serial=1 2001:db8:d0c:1::e:0->2001:db8:d0c:2::e:0 tun_id=10.0.0.1 tun_
id6=::10.0.0.1 dst_mtu=1500 dpd-link=on weight=1
bound_if=6 lgwy=static/1 tun=intf mode=auto/1 encap=none/552 options[0228]=npu frag-rfc
                                                                                        run_
state=0 role=primary accept_traffic=1 overlay_id=0
proxyid_num=1 child_num=0 refcnt=4 ilast=416 olast=416 ad=/0
stat: rxp=28 txp=51 rxb=76440 txb=274972
dpd: mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=7
natt: mode=none draft=0 interval=0 remote_port=0
fec: egress=0 ingress=0
proxyid=to_HQ2 proto=0 sa=1 ref=2 serial=1
  src: 0:::-ffff:ffff:ffff:ffff:ffff:ffff:ffff:ffff:0
  dst: 0:::-ffff:ffff:ffff:ffff:ffff:ffff:ffff:ffff:0
  SA:
       ref=3 options=10202 type=00 soft=0 mtu=1422 expire=41332/0B replaywin=2048
       seqno=34 esn=0 replaywin_lastseq=0000001d qat=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=42897/43200
  dec: spi=97511f0c esp=aes key=16 3b65a0121f54e07101d7b7a84b0ce243
       ah=sha1 key=20 c64cdcb40949573383c2c9f26d5af5d63776b1ce
  enc: spi=0f65cc64 esp=aes key=16 3de2f282167bac00d0a9dd942359cff3
       ah=sha1 key=20 e80e31d277f045053950e56db9eec5b6e529ea1a
  dec:pkts/bytes=56/152880, enc:pkts/bytes=99/357420
  npu_flag=00 npu_rgwy=2001:db8:d0c:2::e npu_lgwy=2001:db8:d0c:1::e npu_selid=0 dec_npuid=0
enc_npuid=0
run_tally=0
```

### Site-to-site IPv4 over IPv6 VPN example

In this example, two private networks with IPv4 addressing communicate securely over IPv6 infrastructure.

The following topology is used for this example:

- Port2 connects to the IPv6 public network and port3 connects to the IPv4 local network.

- HQ1 port2 IPv6 address is 2001:db8:d0c:1::e and port3 IPv4 address is 192.168.2.1.

- HQ2 port2 IPv6 address is 2001:db8:d0c:2::e and port3 IPv4 address is 192.168.3.1.

<!-- page 1070 -->

Please note that the IPv6 addresses used in this example are for illustrative purposes only and should not be used in your environment. The 2001:db8::/32 prefix is a special IPv6 prefix designated for use in documentation examples. See RFC 3849 for more information.

**To configure the example in the GUI:**

**1.** Configure the HQ1 FortiGate. **a.** Configure the IPv6 address on port2 and IPv4 address on port3: **i.** Go to *Network > Interfaces* and edit port2. **ii.** Set *IPv6 addressing mode* to *Manual* and enter the *IPv6 Address/Prefix*.

| **IPv6 Address/Prefix** | 2001:db8:d0c:1::e/64 |
|---|---|

**iii.** Click *OK*. **iv.** Go to *Network > Interfaces* and edit port3. **v.** Set *Addressing mode* to *Manual* and enter the *IP/Netmask*.

| **IP/Netmask** | 192.168.2.1/24 |
|---|---|

**b.** Configure IPsec settings: **i.** Go to *VPN > IPsec Wizard* and enter a VPN name. **ii.** Set *Template type* to *Custom*. **iii.** Click *Next*. **iv.** Configure the following *Network* settings:

| **IP Version** | IPv6 |
|---|---|
| **Remote Gateway** | Static IP Address |
| **IP Address** | 2001:db8:d0c:2::e |
| **Interface** | port2 |

**v.** Configure the following *Authentication* settings:

| **Method** | Pre-shared Key |
|---|---|
| **Pre-shared Key** | sample |

**vi.** Configure the following *New Phase 2* settings:

| **Local Address** | addr_subnet |
|---|---|
| **Remote Address** | addr_subnet |

**c.** Configure the IPv4 firewall policy to allow IPv4 traffic from port3 to the IPsec interface: **i.** Go to *Policy & Objects > Firewall Policy*. **ii.** Click *Create New*. **iii.** Name the policy and configure the following parameters:

<!-- page 1071 -->

| **Incoming Interface** | port3 |
|---|---|
| **Outgoing Interface** | to_HQ2 |
| **Source** | all |
| **Destination** | all |
| **Schedule** | always |
| **Service** | ALL |
| **Action** | ACCEPT |

**iv.** Click *OK*. **d.** Configure the IPv4 firewall policy to allow IPv4 traffic from the IPsec interface to port3: **i.** Go to *Policy & Objects > Firewall Policy*. **ii.** Click *Create New*. **iii.** Name the policy and configure the following parameters:

| **Incoming Interface** | to_HQ2 |
|---|---|
| **Outgoing Interface** | port3 |
| **Source** | all |
| **Destination** | all |
| **Schedule** | always |
| **Service** | ALL |
| **Action** | ACCEPT |

**iv.** Click *OK*. **e.** Configure the static routes: **i.** Go to *Network > Static Routes*. **ii.** Click *Create New > IPv6 Static Route*. **iii.** Configure the following settings for the default route to the remote VPN gateway:

| **Destination** | 0.0.0.0/0.0.0.0 |
|---|---|
| **Gateway Address** | 2001:db8:d0c:1::f |
| **Interface** | port2 |

**iv.** Select *OK*. **v.** Repeat the first two steps for *IPv4 Static Route* and configure the following settings for the route to the remote protected network:

| **Destination** | 192.168.3.0/24 |
|---|---|
| **Interface** | to_HQ2 |

**vi.** Select *OK*.

<!-- page 1072 -->

**vii.** Repeat the first two steps for *IPv4 Static Route* and configure the following settings for the blackhole route:

| **Destination** | 192.168.3.0/24 |
|---|---|
| **Interface** | Blackhole |
| **Administrative Distance** | 254 |

**viii.** Select *OK*. **2.** Configure the HQ2 FortiGate: **a.** Configure the IPv6 address on port2 and IPv4 address on port3: **i.** Go to *Network > Interfaces* and edit port2. **ii.** Set *IPv6 addressing mode* to *Manual* and enter the *IPv6 Address/Prefix*.

| **IPv6 Address/Prefix** | 2001:db8:d0c:2::e/64 |
|---|---|

**iii.** Click *OK*. **iv.** Go to *Network > Interfaces* and edit port3. **v.** Set *Addressing mode* to *Manual* and enter the *IP/Netmask*.

| **IP/Netmask** | 192.168.3.1/24 |
|---|---|

**b.** Configure IPsec settings: **i.** Go to *VPN > IPsec Wizard* and enter a VPN name. **ii.** Set *Template type* to *Custom*. **iii.** Click *Next*. **iv.** Configure the following *Network* settings:

| **IP Version** | IPv6 |
|---|---|
| **Remote Gateway** | Static IP Address |
| **IP Address** | 2001:db8:d0c:1::e |
| **Interface** | port2 |

**v.** Configure the following *Authentication* settings:

| **Method** | Pre-shared Key |
|---|---|
| **Pre-shared Key** | sample |

**vi.** Configure the following *New Phase 2* settings:

| **Local Address** | addr_subnet |
|---|---|
| **Remote Address** | addr_subnet |

**c.** Configure the IPv4 firewall policy to allow IPv4 traffic from port3 to the IPsec interface: **i.** Go to *Policy & Objects > Firewall Policy*. **ii.** Click *Create New*. **iii.** Name the policy and configure the following parameters:

<!-- page 1073 -->

| **Incoming Interface** | port3 |
|---|---|
| **Outgoing Interface** | to_HQ1 |
| **Source** | all |
| **Destination** | all |
| **Schedule** | always |
| **Service** | ALL |
| **Action** | ACCEPT |

**iv.** Click *OK*. **d.** Configure the IPv4 firewall policy to allow IPv4 traffic from the IPsec interface to port3: **i.** Go to *Policy & Objects > Firewall Policy*. **ii.** Click *Create New*. **iii.** Name the policy and configure the following parameters:

| **Incoming Interface** | to_HQ1 |
|---|---|
| **Outgoing Interface** | port3 |
| **Source** | all |
| **Destination** | all |
| **Schedule** | always |
| **Service** | ALL |
| **Action** | ACCEPT |

**iv.** Click *OK*. **e.** Configure the static routes: **i.** Go to *Network > Static Routes*. **ii.** Click *Create New > IPv6 Static Route*. **iii.** Configure the following settings for the default route to the remote VPN gateway:

| **Destination** | 0.0.0.0/0.0.0.0 |
|---|---|
| **Gateway Address** | 2001:db8:d0c:2::f |
| **Interface** | port2 |

**iv.** Select *OK*. **v.** Repeat the first two steps for *IPv4 Static Route* and configure the following settings for the route to the remote protected network:

| **Destination** | 192.168.2.0/24 |
|---|---|
| **Interface** | to_HQ1 |

**vi.** Select *OK*.

<!-- page 1074 -->

**vii.** Repeat the first two steps for *IPv4 Static Route* and configure the following settings for the blackhole route:

| **Destination** | 192.168.2.0/24 |
|---|---|
| **Interface** | Blackhole |
| **Administrative Distance** | 254 |

**viii.** Select *OK*.

**To configure the example in the CLI:**

**1.** Configure the HQ1 FortiGate. **a.** Configure the IPv6 address on port2 and IPv4 address on port3:

```
config system interface
    edit port2
        config ipv6
            set ip6-address 2001:db8:d0c:1::e/64
        end
    next
    edit port3
        set ip 192.168.2.1/24
    next
end
```

**b.** Configure IPsec settings:

```
config vpn ipsec phase1-interface
    edit "to_HQ2"
        set interface port2
        set ip-version 6
        set peertype any
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set remote-gw6 2001:db8:d0c:2::e
        set psksecret sample
    next
end
config vpn ipsec phase2-interface
    edit "to_HQ2"
        set phase1name "to_HQ2"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm
aes256gcm chacha20poly1305
        set src-addr-type subnet
        set dst-addr-type subnet
    next
end
```

**c.** Configure the IPv4 firewall policy to allow IPv4 traffic between port3 to the IPsec interface:

```
config firewall policy
    edit 1
        set srcintf "port3"
        set dstintf "to_HQ2"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set logtraffic "all"
    next
    edit 2
        set srcintf "to_HQ2"
        set dstintf "port3"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set logtraffic "all"
    next
end
```

<!-- page 1075 -->
**d.** Configure the static routes:

```
config router static6
    edit 1
        set gateway 2001:db8:d0c:1::f
        set device "port2"
    next
end
config router static
    edit 1
        set dst 192.168.3.0 255.255.255.0
        set device "to_HQ2"
    next
    edit 2
        set dst 192.168.3.0 255.255.255.0
        set device blackhole
        set distance 254
    next
end
```

**2.** Configure the HQ2 FortiGate. **a.** Configure the IPv6 address on port2 and IPv4 address on port3:

```
config system interface
    edit port2
        config ipv6
            set ip6-address 2001:db8:d0c:2::e/64
        end
    next
    edit port3
        set ip 192.168.3.1/24
    next
end
```

<!-- page 1076 -->
**b.** Configure IPsec settings:

```
config vpn ipsec phase1-interface
    edit "to_HQ1"
        set interface port2
        set ip-version 6
        set peertype any
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set remote-gw6 2001:db8:d0c:1::e
        set psksecret sample
    next
end
config vpn ipsec phase2-interface
    edit "to_HQ2"
        set phase1name "to_HQ1"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm
aes256gcm chacha20poly1305
        set src-addr-type subnet
        set dst-addr-type subnet
    next
end
```

**c.** Configure the IPv4 firewall policy to allow IPv4 traffic between port3 to the IPsec interface:

```
config firewall policy
    edit 1
        set srcintf "port3"
        set dstintf "to_HQ1"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set logtraffic "all"
    next
    edit 2
        set srcintf "to_HQ1"
        set dstintf "port3"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set logtraffic "all"
    next
end
```

**d.** Configure the static routes:

<!-- page 1077 -->

```
config router static6
    edit 1
        set gateway 2001:db8:d0c:2::f
        set device "port2"
    next
end
config router static
    edit 1
        set dst 192.168.2.0 255.255.255.0
        set device "to_HQ1"
    next
    edit 2
        set dst 192.168.2.0 255.255.255.0
        set device blackhole
        set distance 254
    next
end
```

### Verification

The following commands are useful to check IPsec phase1/phase2 interface status:

**1.** Run the `diagnose vpn ike gateway list` command on HQ1. The system should return the following:

```
vd: root/0
name: to_HQ2
version: 1
interface: port2 6
addr: 2001:db8:d0c:1::e:500 -> 2001:db8:d0c:2::e:500
tun_id: 10.0.0.1/::10.0.0.1
remote_location: 0.0.0.0
network-id: 0
created: 7215s ago
peer-id: 2001:db8:d0c:2::e
peer-id-auth: no
IKE SA: created 1/1
                     established 1/1
                                      time 0/0/0 ms
IPsec SA: created 1/2
                       established 1/2
                                        time 0/5/10 ms
  id/spi: 160 8d7231820bb5ffd9/6c840a4c11b57927
  direction: initiator
  status: established 7215-7215s ago = 0ms
  proposal: aes128-sha256
  key: 32d8521a77d98529-5fe4b67914d30f87
  lifetime/rekey: 86400/78884
  DPD sent/recv: 00000007/00000003
  peer-id: 2001:db8:d0c:2::e
```

**2.** Run the `diagnose vpn tunnel list` command on HQ1. The system should return the following:

```
list all ipsec tunnel in vd 0
------------------------------------------------------
name=to_HQ2 ver=1 serial=1 2001:db8:d0c:1::e:0->2001:db8:d0c:2::e:0 tun_id=10.0.0.1 tun_
id6=::10.0.0.1 dst_mtu=1500 dpd-link=on weight=1
bound_if=6 lgwy=static/1 tun=intf mode=auto/1 encap=none/552 options[0228]=npu frag-rfc
                                                                                        run_
state=0 role=primary accept_traffic=1 overlay_id=0
proxyid_num=1 child_num=0 refcnt=4 ilast=581 olast=581 ad=/0
stat: rxp=4 txp=4 rxb=26312 txb=26312
dpd: mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=7
natt: mode=none draft=0 interval=0 remote_port=0
fec: egress=0 ingress=0
proxyid=to_HQ2 proto=0 sa=1 ref=2 serial=2
  src: 0:0.0.0.0-255.255.255.255:0
  dst: 0:0.0.0.0-255.255.255.255:0
  SA:
       ref=3 options=10202 type=00 soft=0 mtu=1422 expire=42116/0B replaywin=2048
       seqno=5 esn=0 replaywin_lastseq=00000005 qat=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=42902/43200
  dec: spi=97511f0d esp=aes key=16 c7323977434f48604c37d7be423f7519
       ah=sha1 key=20 ee8f9b457cec9b3c2e614db058bb97896d7ef8d9
  enc: spi=0f65cc65 esp=aes key=16 8b78642018b02165d1ef29ad3d8215c8
       ah=sha1 key=20 f2adca47b0b3925a87e329a237f0fd521e0afd19
  dec:pkts/bytes=8/52624, enc:pkts/bytes=8/52984
  npu_flag=00 npu_rgwy=2001:db8:d0c:2::e npu_lgwy=2001:db8:d0c:1::e npu_selid=1 dec_npuid=0
enc_npuid=0
run_tally=0
```

<!-- page 1078 -->
### Site-to-site IPv6 over IPv4 VPN example

In this example, IPv6-addressed networks communicate securely over IPv4 public infrastructure.

The following topology is used for this example:

- Port2 connects to the IPv4 public network and port3 connects to the IPv6 local network.

- HQ1 port2 IPv4 address is 10.0.0.1 and port3 IPv6 address is 2001:db8:d0c:4::e.

- HQ2 port2 IPv4 address is 10.0.1.1 and port3 IPv6 address is 2001:db8:d0c:3::e.

Please note that the IPv6 addresses used in this example are for illustrative purposes only and should not be used in your environment. The 2001:db8::/32 prefix is a special IPv6 prefix designated for use in documentation examples. See RFC 3849 for more information.

<!-- page 1079 -->

**To configure the example in the GUI:**

**1.** Configure the HQ1 FortiGate. **a.** Configure the IPv4 address on port2 and IPv6 address on port3: **i.** Go to *Network > Interfaces* and edit port2. **ii.** Set *Addressing mode* to *Manual* and enter the *IP/Netmask*.

| **IP/Netmask** | 10.0.0.1/24 |
|---|---|

**iii.** Click *OK*. **iv.** Go to *Network > Interfaces* and edit port3. **v.** Set *IPv6 addressing mode* to *Manual* and enter the *IPv6 Address/Prefix*.

| **IPv6 Address/Prefix** | 2001:db8:d0c:4::e/64 |
|---|---|

**b.** Configure IPsec settings: **i.** Go to *VPN > IPsec Wizard* and enter a VPN name. **ii.** Set *Template type* to *Custom*. **iii.** Click *Next*. **iv.** Configure the following *Network* settings:

| **IP Version** | IPv4 |
|---|---|
| **Remote Gateway** | Static IP Address |
| **IP Address** | 10.0.1.1 |
| **Interface** | port2 |

**v.** Configure the following *Authentication* settings:

| **Method** | Pre-shared Key |
|---|---|
| **Pre-shared Key** | sample |

**vi.** Configure the following *New Phase 2* settings:

| **Local Address** | IPv6 Subnet |
|---|---|
| **Remote Address** | IPv6 Subnet |

**c.** Configure the IPv6 firewall policy to allow IPv6 traffic from port3 to the IPsec interface: **i.** Go to *Policy & Objects > Firewall Policy*. **ii.** Click *Create New*. **iii.** Name the policy and configure the following parameters:

| **Incoming Interface** | port3 |
|---|---|
| **Outgoing Interface** | to_HQ2 |
| **Source** | all |
| **Destination** | all |
| **Schedule** | always |
| **Service** | ALL |
| **Action** | ACCEPT |

<!-- page 1080 -->

**iv.** Click *OK*. **d.** Configure the IPv6 firewall policy to allow IPv6 traffic from the IPsec interface to port3: **i.** Go to *Policy & Objects > Firewall Policy*. **ii.** Click *Create New*. **iii.** Name the policy and configure the following parameters:

| **Incoming Interface** | to_HQ2 |
|---|---|
| **Outgoing Interface** | port3 |
| **Source** | all |
| **Destination** | all |
| **Schedule** | always |
| **Service** | ALL |
| **Action** | ACCEPT |

**iv.** Click *OK*. **e.** Configure the static routes: **i.** Go to *Network > Static Routes*. **ii.** Click *Create New > IPv4 Static Route*. **iii.** Configure the following settings for the default route to the remote VPN gateway:

| **Destination** | 0.0.0.0/0.0.0.0 |
|---|---|
| **Gateway Address** | 10.0.0.2 |
| **Interface** | port2 |

**iv.** Select *OK*. **v.** Repeat the first two steps for *IPv6 Static Route* and configure the following settings for the route to the remote protected network:

| **Destination** | 2001:db8:d0c:3::/64 |
|---|---|
| **Interface** | to_HQ2 |

**vi.** Select *OK*. **vii.** Repeat the first two steps for *IPv6 Static Route* and configure the following settings for the blackhole route:

| **Destination** | 2001:db8:d0c:3::/64 |
|---|---|
| **Interface** | Blackhole |
| **Administrative Distance** | 254 |

<!-- page 1081 -->

**viii.** Select *OK*. **2.** Configure the HQ2 FortiGate: **a.** Configure the IPv4 address on port2 and IPv6 address on port3: **i.** Go to *Network > Interfaces* and edit port2. **ii.** Set *Addressing mode* to *Manual* and enter the *IP/Netmask*.

| **IP/Netmask** | 10.0.1.1/24 |
|---|---|

**iii.** Click *OK*. **iv.** Go to *Network > Interfaces* and edit port3. **v.** Set *IPv6 addressing mode* to *Manual* and enter the *IPv6 Address/Prefix*.

| **IPv6 Address/Prefix** | 2001:db8:d0c:3::e/64 |
|---|---|

**b.** Configure IPsec settings: **i.** Go to *VPN > IPsec Wizard* and enter a VPN name. **ii.** Set *Template type* to *Custom*. **iii.** Click *Next*. **iv.** Configure the following *Network* settings:

| **IP Version** | IPv4 |
|---|---|
| **Remote Gateway** | Static IP Address |
| **IP Address** | 10.0.0.1 |
| **Interface** | port2 |

**v.** Configure the following *Authentication* settings:

| **Method** | Pre-shared Key |
|---|---|
| **Pre-shared Key** | sample |

**vi.** Configure the following *New Phase 2* settings:

| **Local Address** | IPv6 Subnet |
|---|---|
| **Remote Address** | IPv6 Subnet |

**c.** Configure the IPv6 firewall policy to allow IPv6 traffic from port3 to the IPsec interface: **i.** Go to *Policy & Objects > Firewall Policy*. **ii.** Click *Create New*. **iii.** Name the policy and configure the following parameters:

| **Incoming Interface** | port3 |
|---|---|
| **Outgoing Interface** | to_HQ1 |
| **Source** | all |
| **Destination** | all |
| **Schedule** | always |
| **Service** | ALL |
| **Action** | ACCEPT |

<!-- page 1082 -->

**iv.** Click *OK*. **d.** Configure the IPv6 firewall policy to allow IPv6 traffic from the IPsec interface to port3: **i.** Go to *Policy & Objects > Firewall Policy*. **ii.** Click *Create New*. **iii.** Name the policy and configure the following parameters:

| **Incoming Interface** | to_HQ1 |
|---|---|
| **Outgoing Interface** | port3 |
| **Source** | all |
| **Destination** | all |
| **Schedule** | always |
| **Service** | ALL |
| **Action** | ACCEPT |

**iv.** Click *OK*. **e.** Configure the static routes: **i.** Go to *Network > Static Routes*. **ii.** Click *Create New > IPv4 Static Route*. **iii.** Configure the following settings for the default route to the remote VPN gateway:

| **Destination** | 0.0.0.0/0.0.0.0 |
|---|---|
| **Gateway Address** | 10.0.1.2 |
| **Interface** | port2 |

**iv.** Select *OK*. **v.** Repeat the first two steps for *IPv6 Static Route* and configure the following settings for the route to the remote protected network:

| **Destination** | 2001:db8:d0c:4::/64 |
|---|---|
| **Interface** | to_HQ1 |

**vi.** Select *OK*. **vii.** Repeat the first two steps for *IPv6 Static Route* and configure the following settings for the blackhole route:

| **Destination** | 2001:db8:d0c:4::/64 |
|---|---|
| **Interface** | Blackhole |
| **Administrative Distance** | 254 |

<!-- page 1083 -->

**viii.** Select *OK*.

**To configure the example in the CLI:**

**1.** Configure the HQ1 FortiGate. **a.** Configure the IPv6 address on port2 and port3:

```
config system interface
    edit port2
        set ip 10.0.0.1/24
    next
    edit port3
        config ipv6
            set ip6-address 2001:db8:d0c:4::e/64
        end
    next
end
```

**b.** Configure IPsec settings:

```
config vpn ipsec phase1-interface
    edit "to_HQ2"
        set interface port2
        set ip-version 4
        set peertype any
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set remote-gw 10.0.1.1
        set psksecret sample
    next
end
config vpn ipsec phase2-interface
    edit "to_HQ2"
        set phase1name "to_HQ2"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm
aes256gcm chacha20poly1305
        set src-addr-type subnet6
        set dst-addr-type subnet6
    next
end
```

**c.** Configure the IPv6 firewall policy to allow IPv6 traffic between port3 to the IPsec interface:

```
config firewall policy
    edit 1
        set srcintf "port3"
        set dstintf "to_HQ2"
        set srcaddr6 "all"
        set dstaddr6 "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set logtraffic "all"
    next
    edit 2
        set srcintf "to_HQ2"
        set dstintf "port3"
        set srcaddr6 "all"
        set dstaddr6 "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set logtraffic "all"
    next
end
```

<!-- page 1084 -->
**d.** Configure the static routes:

```
config router static
    edit 1
        set gateway 10.0.0.2
        set device "port2"
    next
end
config router static6
    edit 1
        set dst 2001:db8:d0c:3::/64
        set device "to_HQ2"
    next
    edit 2
        set dst 2001:db8:d0c:3::/64
        set device blackhole
        set distance 254
    next
end
```

**2.** Configure the HQ2 FortiGate. **a.** Configure the IPv6 address on port2 and port3:

```
config system interface
    edit port2
        set ip 10.0.1.1/24
    next
    edit port3
        config ipv6
            set ip6-address 2001:db8:d0c:3::e/64
        end
    next
end
```

**b.** Configure IPsec settings:

```
config vpn ipsec phase1-interface
    edit "to_HQ1"
        set interface port2
        set ip-version 4
        set peertype any
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set remote-gw 10.0.0.1
        set psksecret sample
    next
end
config vpn ipsec phase2-interface
    edit "to_HQ2"
        set phase1name "to_HQ1"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm
aes256gcm chacha20poly1305
        set src-addr-type subnet6
        set dst-addr-type subnet6
    next
end
```

<!-- page 1085 -->
**c.** Configure the IPv6 firewall policy to allow IPv6 traffic between port3 to the IPsec interface:

```
config firewall policy
    edit 1
        set srcintf "port3"
        set dstintf "to_HQ1"
        set srcaddr6 "all"
        set dstaddr6 "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set logtraffic "all"
    next
    edit 2
        set srcintf "to_HQ1"
        set dstintf "port3"
        set srcaddr6 "all"
        set dstaddr6 "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set logtraffic "all"
    next
end
```

**d.** Configure the static routes:

```
config router static
    edit 1
        set gateway 10.0.1.2
        set device "port2"
    next
end
config router static6
    edit 1
        set dst 2001:db8:d0c:4::/64
        set device "to_HQ1"
    next
    edit 2
        set dst 2001:db8:d0c:4::/64
        set device blackhole
        set distance 254
    next
end
```

<!-- page 1086 -->
### Verification

The following commands are useful to check IPsec phase1/phase2 interface status:

**1.** Run the `diagnose vpn ike gateway list` command on HQ1. The system should return the following:

```
vd: root/0
name: to_HQ2
version: 1
interface: port2 6
addr: 10.0.0.1:500 -> 10.0.0.2:500
tun_id: 10.0.0.2/::10.0.0.2
remote_location: 0.0.0.0
network-id: 0
created: 576319s ago
peer-id: 10.0.0.2
peer-id-auth: no
IKE SA: created 1/8
                     established 1/8
                                      time 0/1127/9000 ms
IPsec SA: created 1/7
                       established 1/7
                                        time 0/5/10 ms
  id/spi: 8 c04ab0ead989f579/267813e164d4ec22
  direction: initiator
  status: established 59710-59710s ago = 0ms
  proposal: aes128-sha256
  key: 034a0c3bf3deb551-8d647af9b6f76578
  lifetime/rekey: 86400/26389
  DPD sent/recv: 00000044/00000047
  peer-id: 10.0.0.2
```

**2.** Run the `diagnose vpn tunnel list` command on HQ1. The system should return the following:

```
list all ipsec tunnel in vd 0
------------------------------------------------------
name=to_HQ2 ver=1 serial=1 10.0.0.1:0->10.0.0.2:0 tun_id=10.0.0.2 tun_id6=::10.0.0.2 dst_
mtu=1500 dpd-link=on weight=1
bound_if=6 lgwy=static/1 tun=intf mode=auto/1 encap=none/552 options[0228]=npu frag-rfc
                                                                                        run_
state=0 role=primary accept_traffic=1 overlay_id=0
proxyid_num=1 child_num=0 refcnt=4 ilast=27652 olast=27652 ad=/0
stat: rxp=198 txp=192 rxb=15840 txb=15360
dpd: mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=68
natt: mode=none draft=0 interval=0 remote_port=0
fec: egress=0 ingress=0
proxyid=to_HQ2 proto=0 sa=1 ref=2 serial=1
  src: 0:::-ffff:ffff:ffff:ffff:ffff:ffff:ffff:ffff:0
  dst: 0:::-ffff:ffff:ffff:ffff:ffff:ffff:ffff:ffff:0
  SA:
       ref=3 options=10202 type=00 soft=0 mtu=1438 expire=2709/0B replaywin=2048
       seqno=d esn=0 replaywin_lastseq=0000000c qat=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=42933/43200
  dec: spi=24fe1f3a esp=aes key=16 de482993279020176bb2709052ef0656
       ah=sha1 key=20 b6fe007aa8e2c587762c4f9808321ae5e015dc0a
  enc: spi=5989a2d9 esp=aes key=16 438c8d60ae9ca8400138965ff90a1384
       ah=sha1 key=20 a931ee4518c365dae630431b25edfe6d930e8075
  dec:pkts/bytes=22/1760, enc:pkts/bytes=24/2784
  npu_flag=00 npu_rgwy=10.0.0.2 npu_lgwy=10.0.0.1 npu_selid=0 dec_npuid=0 enc_npuid=0
```

<!-- page 1087 -->
### Basic OSPFv3 example

In this example, three FortiGate devices are configured in an OSPF network.

- 1st Floor FortiGate is the Designated Router (DR). It has the highest priority and the lowest IP address, to ensure that it becomes the DR.

- 2nd Floor FortiGate is the Backup Designated Router (BDR). It has a high priority to ensure that it becomes the BDR.

- Enterprise Core FortiGate is the Autonomous System Border Router (ASBR). It routes all traffic to the ISP BGP router for internet access. It redistributes routes from BGP and advertises a default route to its neighbors. It can allow different types of routes, learned outside of OSPF, to be used in OSPF. Different metrics can be assigned to these routes to make them more or less preferred than regular OSPF routes. Route maps could be used to further control what prefixes are advertised or received from the ISP.

<!-- page 1088 -->

Please note that the IPv6 addresses used in this example are for illustrative purposes only and should not be used in your environment. The 2001:db8::/32 prefix is a special IPv6 prefix designated for use in documentation examples. See RFC 3849 for more information.

| **FortiGate** | **Interface** | **IP address** |
|---|---|---|
| 1st Floor FortiGate (DR) | loopback | 1.1.1.1 |

| port1 | 2001:db8:d0c:2::1/64 |
|---|---|
| port2 | 2001:db8:d0c:1::2/64 |
| port3 | 2001:db8:d0c:4::1/64 |

| 2nd Floor FortiGate (BDR) | loopback | 2.2.2.2 |
|---|---|---|

| port1 | 2001:db8:d0c:2::2/64 |
|---|---|
| port2 | 2001:db8:d0c:3::2/64 |
| port3 | 2001:db8:d0c:5::1/64 |

| Enterprise Core FortiGate (ASBR) | loopback | 13.13.13.13 |
|---|---|---|

| port1 | 2001:db8:d0c:1::1/64 |
|---|---|
| port2 | 2001:db8:d0c:3::1/64 |
| port3 | 2001:db8:d0c:6::1/64 |

- Firewall policies are already configured to allow unfiltered traffic in both directions between all of the connected interfaces.

- The interfaces are already configured. The cost for all of the interfaces is left at 0.

- The OSPF network belongs to Area 0, and is not connected to any other OSPF networks. All of the routers are part of the backbone 0.0.0.0 area, so no inter-area communications are needed.

- Enterprise Core FortiGate redistributes BGP routes into the OSPF AS and peers with the ISP BGP Router over eBGP. For information about configuring BGP, see Basic IPv6 BGP example on page 1095.

- The ISP IPv6 address is 2001:db8:d0c:6::2/64.

### 1st Floor FortiGate

**To configure 1st Floor FortiGate in the CLI:**

```
config router ospf6
    set router-id 1.1.1.1
    config area
        edit 0.0.0.0
        next
    end
    config ospf6-interface
        edit "1st-Floor-FortiGate-Internal-DR"
            set interface "port1"
            set priority 255
            set dead-interval 40
            set hello-interval 10
        next
        edit "1st-Floor-FortiGate-External"
            set interface "port2"
            set dead-interval 40
            set hello-interval 10
        next
    end
    edit "1st-Floor-FortiGate-Internal"
        set interface "port3"
        set dead-interval 40
        set hello-interval 10
    next
end
```

<!-- page 1089 -->
### 2nd Floor FortiGate

**To configure 2nd Floor FortiGate in the CLI:**

```
config router ospf6
    set router-id 2.2.2.2
    config area
        edit 0.0.0.0
        next
    end
    config ospf6-interface
        edit "2nd-Floor-FortiGate-Internal"
            set interface "port1"
            set priority 250
            set dead-interval 40
            set hello-interval 10
        next
        edit "2nd-Floor-FortiGate-External"
            set interface "port2"
            set dead-interval 40
            set hello-interval 10
        next
    end
    edit "2nd-Floor-FortiGate-Internal1"
        set interface "port3"
        set dead-interval 40
        set hello-interval 10
    next
end
```

<!-- page 1090 -->
### Enterprise Core FortiGate

**To configure Enterprise Core FortiGate in the CLI:**

```
config router ospf6
    set default-information-originate enable
    set router-id 13.13.13.13
    config area
        edit 0.0.0.0
        next
    end
    config ospf6-interface
        edit "Enterprise-Core-FortiGate-Internal"
            set interface "port1"
            set dead-interval 40
            set hello-interval 10
        next
        edit "Enterprise-Core-FortiGate-Internal2"
            set interface "port2"
            set dead-interval 40
            set hello-interval 10
        next
    end
    config redistribute "bgp"
        set status enable
    end
end
```

### Testing and configuration

Both the network connectivity and OSPF routing are tested. When a link goes down, routes should converge as expected.

**1.** Working state

- Enterprise Core FortiGate:

```
# get router info6 ospf neighbor
OSPFv3 Process (root)
Neighbor ID
                Pri
                      State
                                      Dead Time
                                                 Interface
1.1.1.1
                  1
                      Full/Backup
                                      00:00:38
                                                 port1
2.2.2.2
                  1
                      Full/Backup
                                      00:00:32
                                                 port2
# get router info6 ospf status
 Routing Process "OSPFv3 (root)" with ID 13.13.13.13
 Process uptime is 28 minutes
 Do not support Restarting
 This router is an ASBR (injecting external routing information)
 SPF schedule delay 5 secs, Hold time between SPFs 10 secs
 Minimum LSA interval 5 secs, Minimum LSA arrival 1 secs
 Number of incomming current DD exchange neighbors 0/5
 Number of outgoing current DD exchange neighbors 0/5
 Number of external LSA 0. Checksum Sum 0x0000
 Number of AS-Scoped Unknown LSA 0
 Number of LSA originated 14
 Number of LSA received 187
 Number of areas in this router is 1
    Area BACKBONE(0)
        Number of interfaces in this area is 2(2)
        SPF algorithm executed 36 times
        Number of LSA 9.
                          Checksum Sum 0x2DB91
        Number of Unknown LSA
# get router info6 routing-table
IPv6 Routing Table
Codes: K - kernel route, C - connected, S - static, R - RIP, O - OSPF,
       IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2
       i - IS-IS, B - BGP, V - BGP VPNv6
       * - candidate default
Timers: Uptime
Routing table for VRF=0
B*
        ::/0 [20/0] via fe80::20c:29ff:febc:eec2, port3, 00:02:56, [1024/0]
C
        ::1/128 via ::, root, 00:17:23
B
        64:ff9b::/96 [20/0] via fe80::20c:29ff:febc:eec2, port3, 00:02:56, [1024/0]
C
        2001:db8:d0c:1::/64 via ::, port1, 00:17:23
O
        2001:db8:d0c:2::/64 [110/2] via fe80::20c:29ff:fe4d:f81f, port1, 00:16:36,
[1024/0]
                            [110/2] via fe80::20c:29ff:fe6b:b2c9, port2, 00:16:36,
[1024/0]
C
        2001:db8:d0c:3::/64 via ::, port2, 00:17:23
O
        2001:db8:d0c:4::/64 [110/2] via fe80::20c:29ff:fe4d:f81f, port1, 00:16:36,
[1024/0]
O
        2001:db8:d0c:5::/64 [110/2] via fe80::20c:29ff:fe6b:b2c9, port2, 00:16:52,
[1024/0]
C
        2001:db8:d0c:6::/64 via ::, port3, 00:17:23
```

<!-- page 1091 -->
- 2nd Floor FortiGate:

```
# get router info6 ospf neighbor
OSPFv3 Process (root)
Neighbor ID
                Pri
                      State
                                      Dead Time
                                                 Interface
1.1.1.1
                255
                      Full/DR
                                      00:00:35
                                                 port1
13.13.13.13
                  1
                      Full/DR
                                      00:00:31
                                                 port2
# get router info6 ospf status
 Routing Process "OSPFv3 (root)" with ID 2.2.2.2
 Process is not up
 SPF schedule delay 5 secs, Hold time between SPFs 10 secs
 Minimum LSA interval 5 secs, Minimum LSA arrival 1 secs
 Number of incomming current DD exchange neighbors 0/5
 Number of outgoing current DD exchange neighbors 0/5
 Number of external LSA 0. Checksum Sum 0x0000
 Number of AS-Scoped Unknown LSA 0
 Number of LSA originated 19
 Number of LSA received 157
 Number of areas in this router is 1
    Area BACKBONE(0)
        Number of interfaces in this area is 2(2)
        SPF algorithm executed 32 times
        Number of LSA 9.
                          Checksum Sum 0x2D793
        Number of Unknown LSA
# get router info6 routing-table
IPv6 Routing Table
Codes: K - kernel route, C - connected, S - static, R - RIP, O - OSPF,
       IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2
       i - IS-IS, B - BGP
       * - candidate default
Timers: Uptime
O*E2
        ::/0 [110/10] via fe80::20c:29ff:fefc:185e, port2, 00:00:37
C
        ::1/128 via ::, root, 00:15:47
O E2
        64:ff9b::/96 [110/10] via fe80::20c:29ff:fefc:185e, port2, 00:00:37
O
        2001:db8:d0c:1::/64 [110/2] via fe80::20c:29ff:fe4d:f815, port1, 00:14:10
                            [110/2] via fe80::20c:29ff:fefc:185e, port2, 00:14:10
C
        2001:db8:d0c:2::/64 via ::, port1, 00:15:47
C
        2001:db8:d0c:3::/64 via ::, port2, 00:15:47
O
        2001:db8:d0c:4::/64 [110/2] via fe80::20c:29ff:fe4d:f815, port1, 00:14:36
C
        2001:db8:d0c:5::/64 via ::, port3, 00:15:47
C
        fe80::/64 via ::, port8, 00:15:47
```

<!-- page 1092 -->
The default route advertised by Enterprise Core FortiGate using `default-information-originate` is considered an OSPF E2 route. Other routes redistributed from BGP are also E2 routes.

- 1st Floor FortiGate:

```
# get router info6 ospf neighbor
OSPFv3 Process (root)
Neighbor ID
                Pri
                      State
                                      Dead Time
                                                 Interface
2.2.2.2
                250
                      Full/Backup
                                      00:00:33
                                                 port1
13.13.13.13
                  1
                      Full/DR
                                      00:00:31
                                                 port2
# get router info6 ospf status
 Routing Process "OSPFv3 (root)" with ID 1.1.1.1
 Process uptime is 38 minutes
 SPF schedule delay 5 secs, Hold time between SPFs 10 secs
 Minimum LSA interval 5 secs, Minimum LSA arrival 1 secs
 Number of incomming current DD exchange neighbors 0/5
 Number of outgoing current DD exchange neighbors 0/5
 Number of external LSA 0. Checksum Sum 0x0000
 Number of AS-Scoped Unknown LSA 0
 Number of LSA originated 21
 Number of LSA received 95
 Number of areas in this router is 1
    Area BACKBONE(0)
        Number of interfaces in this area is 2(2)
        SPF algorithm executed 30 times
        Number of LSA 9.
                          Checksum Sum 0x2D793
        Number of Unknown LSA 0
# get router info6 routing-table
IPv6 Routing Table
Codes: K - kernel route, C - connected, S - static, R - RIP, O - OSPF,
       IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2
       i - IS-IS, B - BGP
       * - candidate default
Timers: Uptime
Routing table for VRF=0
O*E2
        ::/0 [110/10] via fe80::20c:29ff:fefc:1854, port2, 00:00:12
C
        ::1/128 via ::, root, 00:15:10
O E2
        64:ff9b::/96 [110/10] via fe80::20c:29ff:fefc:1854, port2, 00:00:12
C
        2001:db8:d0c:1::/64 via ::, port2, 00:15:10
C
        2001:db8:d0c:2::/64 via ::, port1, 00:15:10
O
        2001:db8:d0c:3::/64 [110/2] via fe80::20c:29ff:fe6b:b2bf, port1, 00:13:45
                            [110/2] via fe80::20c:29ff:fefc:1854, port2, 00:13:45
C
        2001:db8:d0c:4::/64 via ::, port3, 00:15:10
O
        2001:db8:d0c:5::/64 [110/2] via fe80::20c:29ff:fe6b:b2bf, port1, 00:14:20
C
        fe80::/64 via ::, port3, 00:15:10
```

<!-- page 1093 -->
**2.** Link down state If port1 is disconnected on Enterprise Core FortiGate:

- Enterprise Core FortiGate:

```
# get router info6 routing-table
IPv6 Routing Table
Codes: K - kernel route, C - connected, S - static, R - RIP, O - OSPF,
       IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2
       i - IS-IS, B - BGP, V - BGP VPNv6
       * - candidate default
Timers: Uptime
Routing table for VRF=0
B*
        ::/0 [20/0] via fe80::20c:29ff:febc:eec2, port3, 00:30:38, [1024/0]
C
        ::1/128 via ::, root, 01:29:46
B
        64:ff9b::/96 [20/0] via fe80::20c:29ff:febc:eec2, port3, 00:30:38, [1024/0]
O
        2001:db8:d0c:1::/ 64 [110/3] via fe80::20c:29ff:fe6b:b2c9, port2, 00:00:01,
[1024/0]
O
        2001:db8:d0c:2::/64 [110/2] via fe80::20c:29ff:fe6b:b2c9, port2, 00:02:57,
[1024/0]
C
        2001:db8:d0c:3::/64 via ::, port2, 01:29:46
O
        2001:db8:d0c:4::/64 [110/3] via fe80::20c:29ff:fe6b:b2c9, port2, 00:02:24,
[1024/0]
O
        2001:db8:d0c:5::/64 [110/2] via fe80::20c:29ff:fe6b:b2c9, port2, 00:36:14,
[1024/0]
C
        2001:db8:d0c:6::/64 via ::, port3, 01:29:46
```

<!-- page 1094 -->
- 2nd Floor FortiGate:

```
# get router info6 routing-table
IPv6 Routing Table
Codes: K - kernel route, C - connected, S - static, R - RIP, O - OSPF,
       IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2
       i - IS-IS, B - BGP
       * - candidate default
Timers: Uptime
O*E2
        ::/0 [110/10] via fe80::20c:29ff:fefc:185e, port2, 00:28:38
C
        ::1/128 via ::, root, 01:28:29
O E2
        64:ff9b::/96 [110/10] via fe80::20c:29ff:fefc:185e, port2, 00:28:38F
O
        2001:db8:d0c:1::/64 [110/2] via fe80::20c:29ff:fe4d:f815, port1, 00:00:27
C
        2001:db8:d0c:2::/64 via ::, port1, 01:28:29
C
        2001:db8:d0c:3::/64 via ::, port2, 01:28:29
O
        2001:db8:d0c:4::/64 [110/2] via fe80::20c:29ff:fe4d:f815, port1, 00:34:12
C
        2001:db8:d0c:5::/64 via ::, port3, 01:28:29
C
        fe80::/64 via ::, port8, 01:28:29
```

- 1st Floor FortiGate:

```
# get router info6 routing-table
IPv6 Routing Table
Codes: K - kernel route, C - connected, S - static, R - RIP, O - OSPF,
       IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2
       i - IS-IS, B - BGP
       * - candidate default
Timers: Uptime
Routing table for VRF=0
O*E2
        ::/0 [110/10] via fe80::20c:29ff:fe6b:b2bf, port1, 00:00:55
C
        ::1/128 via ::, root, 01:28:14
O E2
        64:ff9b::/96 [110/10] via fe80::20c:29ff:fe6b:b2bf, port1, 00:00:55
C
        2001:db8:d0c:1::/64 via ::, port2, 01:28:14
C
        2001:db8:d0c:2::/64 via ::, port1, 01:28:14
O
        2001:db8:d0c:3::/64 [110/2] via fe80::20c:29ff:fe6b:b2bf, port1, 00:00:56
C
        2001:db8:d0c:4::/64 via ::, port3, 01:28:14
O
        2001:db8:d0c:5::/64 [110/2] via fe80::20c:29ff:fe6b:b2bf, port1, 00:33:59
C
        fe80::/64 via ::, port3, 01:28:14
```

<!-- page 1095 -->
### Basic IPv6 BGP example

In this example, Enterprise Core FortiGate peers with the ISP BGP Router over eBGP to receive a default route.

### Topology

The following topology is used for this example:

Please note that the IPv6 addresses used in this example are for illustrative purposes only and should not be used in your environment. The 2001:db8::/32 prefix is a special IPv6 prefix designated for use in documentation examples. See RFC 3849 for more information.

Please note that the Autonomous System Numbers (ASN) used in this example are reserved for documentation use only and should not be used in your environment. See RFC 5398 for more information.

**To configure BGP on the Enterprise Core FortiGate in the GUI:**

**1.** Go to *Network > BGP*. **2.** Set *Local AS* to *64511*. **3.** Set *Router ID* to *13.13.13.13*. **4.** In the *Neighbors* table, click *Create New* and set the following:

| **IP** | 2001:db8:d0c:6::2 |
|---|---|
| **Remote AS** | 64510 |

<!-- page 1096 -->

**5.** Click *OK*. **6.** Under *IPv6 Networks*, set *IP/Netmask* to *2001:db8:d0c:6::/64*. **7.** Click *Apply*.

**To configure BGP on the Enterprise Core FortiGate in the CLI:**

```
config router bgp
    set as 64511
    set router-id 13.13.13.13
    config neighbor
        edit "2001:db8:d0c:6::2"
            set remote-as 64510
        next
    end
    config network6
        edit 1
            set prefix6 2001:db8:d0c:6::/64
        next
    end
end
```

### Testing the configuration

**To verify the status of the neighbors:**

```
# get router info6 bgp neighbors
VRF 0 neighbor table:
BGP neighbor is 2001:db8:d0c:6::2, remote AS 64510, local AS 64511, external link
  BGP version 4, remote router ID 1.1.1.2
  BGP state = Established, up for 02:43:35
  Last read 00:00:14, hold time is 180, keepalive interval is 60 seconds
  Configured hold time is 180, keepalive interval is 60 seconds
  Neighbor capabilities:
    Route refresh: advertised and received (old and new)
    Address family IPv4 Unicast: advertised and received
    Address family VPNv4 Unicast: advertised and received
    Address family IPv6 Unicast: advertised and received
    Address family L2VPN EVPN: advertised and received
  Received 263 messages, 0 notifications, 0 in queue
  Sent 260 messages, 1 notifications, 0 in queue
  Route refresh request: received 0, sent 0
  NLRI treated as withdraw: 0
  Minimum time between advertisement runs is 30 seconds
 For address family: IPv4 Unicast
  BGP table version 1, neighbor version 0
  Index 1, Offset 0, Mask 0x2
  Community attribute sent to this neighbor (both)
  0 accepted prefixes, 0 prefixes in rib
  0 announced prefixes
 For address family: VPNv4 Unicast
  BGP table version 1, neighbor version 0
  Index 1, Offset 0, Mask 0x2
  Community attribute sent to this neighbor (both)
  0 accepted prefixes, 0 prefixes in rib
  0 announced prefixes
 For address family: IPv6 Unicast
  BGP table version 3, neighbor version 2
  Index 1, Offset 0, Mask 0x2
  Community attribute sent to this neighbor (both)
  3 accepted prefixes, 3 prefixes in rib
  1 announced prefixes
 For address family: L2VPN EVPN
  BGP table version 1, neighbor version 1
  Index 1, Offset 0, Mask 0x2
  Community attribute sent to this neighbor (both)
  0 accepted prefixes, 0 prefixes in rib
  0 announced prefixes
 Connections established 2; dropped 1
Local host: 2001:db8:d0c:6::1, Local port: 179
Foreign host: 2001:db8:d0c:6::2, Foreign port: 16500
Egress interface: 9
Nexthop: 13.13.13.13
Nexthop interface: port3
Nexthop global: 2001:db8:d0c:6::1
Nexthop local: fe80::20c:29ff:fefc:1868
BGP connection: shared network
Last Reset: 02:43:42, due to BGP Notification sent
Notification Error Message: (CeaseUnspecified Error Subcode)
```

<!-- page 1097 -->
**To verify the networks learned from neighbors or a specific network:**

```
  # get router info6 bgp network
  VRF 0 BGP table version is 3, local router ID is 13.13.13.13
  Status codes: s suppressed, d damped, h history, * valid, > best, i - internal,
               S Stale
  Origin codes: i - IGP, e - EGP, ? - incomplete
    Network
                     Next Hop
                                         Metric
                                                    LocPrf Weight RouteTag Path
  *> ::/0
                     2001:db8:d0c:6::2(fe80::20c:29ff:febc:eec2)
                                         0
                                                                0
                                                                         0 64510 ? <-/1>
  *> 64:ff9b::/96
                     2001:db8:d0c:6::2(fe80::20c:29ff:febc:eec2)
                                         0
                                                                0
                                                                         0 64510 ? <-/1>
  *
    2001:db8:d0c:6::/64
                     2001:db8:d0c:6::2(fe80::20c:29ff:febc:eec2)
                                         0
                                                                0
                                                                         0 64510 i <-/->
  *>
                                                       100
                                                            32768
                                                                         0 i <-/1>
Total number of prefixes 3
```

<!-- page 1098 -->
**To verify the routing table:**

```
# get router info6 routing-table
IPv6 Routing Table
Codes: K - kernel route, C - connected, S - static, R - RIP, O - OSPF,
       IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2
       i - IS-IS, B - BGP, V - BGP VPNv6
       * - candidate default
Timers: Uptime
Routing table for VRF=0
B*
        ::/0 [20/0] via fe80::20c:29ff:febc:eec2, port3, 02:45:56, [1024/0]
C
        ::1/128 via ::, root, 03:45:04
B
        64:ff9b::/96 [20/0] via fe80::20c:29ff:febc:eec2, port3, 02:45:56, [1024/0]
C
        2001:db8:d0c:1::/64 via ::, port1, 00:33:21
O
        2001:db8:d0c:2::/64 [110/2] via fe80::20c:29ff:fe4d:f81f, port1, 00:33:04, [1024/0]
                            [110/2] via fe80::20c:29ff:fe6b:b2c9, port2, 00:33:04, [1024/0]
C
        2001:db8:d0c:3::/64 via ::, port2, 03:45:04
O
        2001:db8:d0c:4::/64 [110/2] via fe80::20c:29ff:fe4d:f81f, port1, 00:33:04, [1024/0]
O
        2001:db8:d0c:5::/64 [110/2] via fe80::20c:29ff:fe6b:b2c9, port2, 02:51:32, [1024/0]
C
        2001:db8:d0c:6::/64 via ::, port3, 03:45:04
```

### NPTv6 protocol for IPv6 address translation example

FortiOS adds partial support of the Network Prefix Translation (NPTv6) protocol in RFC6296 for IPv6 address translation, ensuring end-to-end connectivity, address independence, and 1:1 address mapping. It allows the use of private IPv6 addresses internally while translating them to globally routable IPv6 addresses when communicating with external networks. It operates at the prefix level by translating the network, prefix portion of an IPv6 address while leaving the host information unchanged. This enhances network scalability and facilitates efficient IPv6 network management.

A new NPTv6 type IP pool is introduced which allows an internal prefix of an IPv6 address to be translated to an external prefix. This enables administrators the freedom to use any internal prefix, but efficiently translate these to the prefix provided by their provider that can be routed globally.

**To configure NPTv6 in the CLI:**

```
config firewall ippool6
    edit <IPv6 IP pool name>
        set type nptv6
        set internal-prefix <internal NPTv6 prefix length>
        set external-prefix <external NPTv6 prefix length>
    next
end
```

<!-- page 1099 -->
**To configure NPTv6 in the GUI:**

**1.** Go to *Policy & Objects > IP Pools*. **2.** Go to the *IPv6 IP Pool* tab. **3.** Click *Create new*. **4.** Configure the IP pool: **a.** Enter a *Name*. **b.** Set the *Type* to *NPTv6*. **c.** Enter the *Internal prefix* and *External prefix*. **d.** Click *OK*.

### How NPTv6 works

NPTv6 works on the principle that network translation is accomplished using a stateless approach, and that it is checksum-neutral at the transport layer. For instance, at the TCP layer, TCP checksums should remain unchanged even after the IP address has been translated.

In brief, TCP checksum is calculated based on a pseudo-header that includes the source and destination IP address. When the source address is translated, it needs to be done in a way that offsets the change to keep the checksum unchanged. This can be accomplished with the following rules:

- For an IPv6 with prefix length of 48-bit or shorter, a 16-bit adjustment can be made on the 4th word (4th hextat) of the IPv6 address which is the subnet field.

- For an IPv6 with prefix length greater than 48-bit, a 16-bit adjustment can be made on the 5th, 6th, 7th or 8th word of the IPv6 address.

For example, to translate from an internal prefix of fc00:1::/48 to an external prefix of 2003:db8:1::/48, an “adjustment” of 0xce45 has to be made in the 5th word, by adding 0xce45 to the 16-bit subnet field.

Therefore, the internal address fc00:1::1/48 becomes 2003:db8:1:**ce45**::1/48.

For more information, see section RFC6296 Section 3 – NPTv6 Algorithmic Specification.

### Example

In the following example, an NPTv6 pool will be created and applied to the firewall policy. The packet IPv6 address translation will then be verifeid.

<!-- page 1100 -->

**To configure the NPTv6 IP pool:**

**1.** Configure the NPTv6 IP pool and prefix length:

The internal and external prefix must be the same length.

```
config firewall ippool6
    edit "NPTv6-ippool6-1"
        set type nptv6
        set internal-prefix 2000:10:1:100::/64
        set external-prefix 2000:172:16:200::/64
    next
end
```

**2.** Apply the IP pool in the firewall policy:

```
config firewall policy
    edit 2
        set name "NPTv6_policy6-1"
        set srcintf "port2"
        set dstintf "port1"
        set action accept
        set srcaddr6 "all"
        set dstaddr6 "all"
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set nat enable
        set ippool enable
        set poolname6 "NPTv6-ippool6-1"
    next
end
```

**To verify the address translation:**

**1.** Start an ICMP ping from 2000:10:1:100::41 to 2000:172:16:200::155. **2.** Identify the 16-bit subnet field adjustment that is calculated according to the algorithm specified by RFC6296:

```
# diagnose firewall iprope6 list 100004
policy id: 2, group: 00100004, uuid_idx=8162
  action: accept, schedule: always
  cos_fwd=255 cos_rev=255
  flag (08050109): log redir nat master use_src pol_stats
  flag2(00004000): resolve_sso
  flag3(00000080): best-route
  shapers: / per_ip=
  sub_groups: av 00004e20 auth 00000000 split 00000000 misc 00000000
  app_list: 0 ips_view: 0
  vdom_id: 0
  zone_from(1): 8
  zone_to(1): 7
  address_src(1):
      all uuid_idx=8045
  address_dst(1):
      all uuid_idx=8045
  service(1):
      [0:0x0:0/(0,65535)->(0,65535)] helper:auto
  nat(0):
  nat_64(0):
  nptv6(1):
      2000:10:1:100::/64->2000:172:16:200::/64 adjust=FD88
```

<!-- page 1101 -->
**3.** Verify the session table. The translated IP address shows 2000:172:16:200:**fd88**::41 after applying the external prefix and the adjustment.

```
# diagnose sys session6 list
session6 info: proto=58 proto_state=00 duration=15 expire=45 timeout=0 refresh_dir=both
flags=00000000 sockport=0 socktype=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/0
state=log may_dirty npu
statistic(bytes/packets/allow_err): org=1096/2/0 reply=1096/2/0 tuples=2
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0
orgin->sink: org pre->post, reply pre->post dev=8->7/7->8
hook=post dir=org act=snat 2000:10:1:100::41:15308->2000:172:16:200::155:128
(2000:172:16:200:fd88::41:15308)
hook=pre dir=reply act=dnat 2000:172:16:200::155:15308->2000:172:16:200:fd88::41:129
(2000:10:1:100::41:15308)
misc=0 policy_id=2 pol_uuid_idx=8162 auth_info=0 chk_client_info=0 vd=0
serial=00000b86 tos=ff/ff ips_view=0 app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
npu_state=0x000c00 ofld-O ofld-R
npu info: flag=0x81/0x81, offload=9/9, ips_offload=0/0, epid=128/129, ipid=129/128,
vlan=0x0000/0x0000
vlifid=129/128, vtag_in=0x0000/0x0000 in_npu=1/1, out_npu=1/1, fwd_en=0/0, qid=4/7, ha_
divert=0/0
total session6: 1
```

**4.** Take a sniffer trace. The IP address also shows 2000:172:16:200:**fd88**::41.

```
# diagnose sniffer packet any icmp6 4
interfaces=[any]
filters=[icmp6]
6.712522 port2 in 2000:10:1:100::41 -> 2000:172:16:200::155: icmp6: echo request seq 1
[flowlabel 0xc6f01]
6.712555 port1 out 2000:172:16:200:fd88::41 -> 2000:172:16:200::155: icmp6: echo request seq 1
[flowlabel 0xc6f01]
6.712706 port1 in 2000:172:16:200::155 -> 2000:172:16:200:fd88::41: icmp6: echo reply seq 1
[flowlabel 0xa0b59]
6.712718 port2 out 2000:172:16:200::155 -> 2000:10:1:100::41: icmp6: echo reply seq 1
[flowlabel 0xa0b59]
7.721168 port2 in 2000:10:1:100::41 -> 2000:172:16:200::155: icmp6: echo request seq 2
[flowlabel 0xc6f01]
7.721181 port1 out 2000:172:16:200:fd88::41 -> 2000:172:16:200::155: icmp6: echo request seq 2
[flowlabel 0xc6f01]
7.721347 port1 in 2000:172:16:200::155 -> 2000:172:16:200:fd88::41: icmp6: echo reply seq 2
[flowlabel 0xa0b59]
7.721355 port2 out 2000:172:16:200::155 -> 2000:10:1:100::41: icmp6: echo reply seq 2
[flowlabel 0xa0b59]
^C
8 packets received by filter
0 packets dropped by kernel
```

<!-- page 1102 -->
The IPv6 prefix and subnet fields have been translated but the host field remains unchanged.

### Enhancing SIP reliability in 464XLAT environments

FortiGate can now disable IP address translation within the SIP payload in 464XLAT environments as needed. This ensures SIP packets with IPv4 information reach user equipment without translation, which addresses an issue where the customer-side translator (CLAT) component does not revert the IPv6 address to IPv4 within the SIP header and body, which leads to RTP connection issues in 464XLAT environments. By preventing unnecessary translation, FortiGate ensures seamless communication and robust connectivity to improve the reliability of SIP-based services in complex network scenarios.

FortiGate only uses this feature as needed. A flag is added to each `voip_session_stream`, and FortiGate uses the flag and other information to identify 464XLAT environments. When a client initiates SIP traffic to a server, such as a `REGISTER` request to a server, and if the VOIP daemon detects an IPv6 layer address, but the SIP payload header contains an IPv4 address, the payload is identified as for a 464XLAT environment, and FortiGate stops NAT46 on the SIP payload.

### Scope and limitations

Only one TCP connection is used between each SIP client and the SIP server, and the TCP connection remains up (in other words, doesn't tear down).

All SIP traffic between each SIP client and the SIP server must use the same TCP connection.

Because of the above requirements, SIP pinhole is not created.

The SIP server must offer its own IP address. The twin case for hnt_464xlat is not supported.

Only SIP/TCP-5060 is supported, and `session-helper` must be configured:

```
config system session-helper
    edit 13
        set name sip
        set protocol 6
        set port 5060
    next
end
```

<!-- page 1103 -->
### Example

The example uses the following topology:

**1.** The CLAT component run insides the user equipment (UE) and performs a one-to-one (IPv4 to IPv6) stateless translation. The CLAT component translates traffic with an IPv4 destination to IPv6. While the IPv4 address is converted to IPv6 in the IP header, the IP information within the payload, including the SIP header and body, remains unchanged (IPv4). **2.** FortiGate as PLAT performs many-to-one (IPv6 to IPv4) stateful translation to translate the IP address within the IP header from IPv6 to IPv4. Furthermore, SIP-ALG modifies the IP address within the payload in the SIP header and body by substituting the IPv4 address with a publicly NATed IP address. **3.** For traffic returning from SIP server, FortiGate stops NAT46 on the SIP payload and only translates the IPv4 addresses in the IP header into an IPv6 address. Thus, the IP address contained within the SIP header and body remains IPv4, which the user equipment can recognize, and RTP connections can be successfully established. **4.** The packet reaches UE, and the CLAT component translates the IP address of the IP header from IPv6 to IPv4. The CLAT component does not function as an ALG and does not modify the IP address within the SIP header and body. **5.** The UE receives the packet but cannot establish RTP connection with the IPv6 destination.

<!-- page 1104 -->

**To check the SIP calls when phone A (10.1.100.11) and phone B (172.16.200.33) are registering to the SIP server (172.16.200.44):**

**1.** View the SIP proxy SIP calls:

```
# diagnose sys sip-proxy calls
sip calls
  vdom 1 (vdom1) vrf 0 call 7fc9eb265000
    call-id: QFwxzc1FTIYZQJsQZW3-kKofMxJUcxaB
    txn 7fc9eb250e00 (REGISTER)
      cseq 49308 dir 0 state 5 status 200 expiry 903 HA 0
      i_session: 7fc9eb250000  r_session: 7fc9eb250000
      register: present
      from: sip:1001@172.16.200.44
      to: sip:1001@172.16.200.44
      src: [2000:1:1:1::1:6e0c]:49555
      dst: 172.16.200.44:5060
  vdom 1 (vdom1) vrf 0 call 7fc9eb265000
    call-id: QFwxzc1FTIYZQJsQZW3-kKofMxJUcxaB
    txn 7fc9eb250700 (REGISTER)
      cseq 49307 dir 0 state 7 status 401 expiry 23 HA 0
      i_session: 7fc9eb250000  r_session: 7fc9eb250000
      register: present
      from: sip:1001@172.16.200.44
      to: sip:1001@172.16.200.44
      src: [2000:1:1:1::1:6e0c]:49555
      dst: 172.16.200.44:5060
```

**To check the SIP calls and session lists when phone A (10.1.100.1) is calling phone B (172.16.200.33):**

**1.** View the SIP proxy SIP calls:

```
# diagnose sys sip-proxy calls
sip calls
  vdom 1 (vdom1) vrf 0 call 7fc9eb265100
    call-id: mNcOPU8ul76A1ihupFMNU78kePJYEfr3
    txn 7fc9eb251c00 (INVITE)
      cseq 102 dir 1 state 11 status 200 expiry 297 HA 0
      i_session: 7fc9eb250000  r_session: 7fc9eb250000
      register: not-present
      from: sip:1003@172.16.200.44
      to: sip:1001@172.16.200.44
      src: 172.16.200.44:5060
      dst: [2000:1:1:1::1:6e0c]:49555
  vdom 1 (vdom1) vrf 0 call 7fc9eb265100
    call-id: mNcOPU8ul76A1ihupFMNU78kePJYEfr3
    txn 7fc9eb250700 (INVITE)
      cseq 22155 dir 0 state 11 status 200 expiry 296 HA 0
      i_session: 7fc9eb250000  r_session: 7fc9eb250000
      register: not-present
      from: sip:1001@172.16.200.44
      to: sip:1003@172.16.200.44
      src: [2000:1:1:1::1:6e0c]:49555
      dst: 172.16.200.44:5060
  vdom 1 (vdom1) vrf 0 call 7fc9eb265100
    call-id: mNcOPU8ul76A1ihupFMNU78kePJYEfr3
    txn 7fc9eb251500 (INVITE)
      cseq 22154 dir 0 state 11 status 200 expiry 296 HA 0
      i_session: 7fc9eb250000  r_session: 7fc9eb250000
      register: not-present
      from: sip:1001@172.16.200.44
      to: sip:1003@172.16.200.44
      src: [2000:1:1:1::1:6e0c]:49555
      dst: 172.16.200.44:5060
  vdom 1 (vdom1) vrf 0 call 7fc9eb265000
    call-id: QFwxzc1FTIYZQJsQZW3-kKofMxJUcxaB
    txn 7fc9eb250e00 (REGISTER)
      cseq 49308 dir 0 state 5 status 200 expiry 871 HA 0
      i_session: 7fc9eb250000  r_session: 7fc9eb250000
      register: present
      from: sip:1001@172.16.200.44
      to: sip:1001@172.16.200.44
      src: [2000:1:1:1::1:6e0c]:49555
      dst: 172.16.200.44:5060
```

<!-- page 1105 -->
**2.** View the IPv6 session list:

```
# diagnose sys session6 list
...
orgin->sink: org pre->post, reply pre->post dev=34->43/43->34
hook=pre dir=org act=dnat 2000:1:1:1::1:6e0c:34143->2000:172:16:200::44:5060
(2000:172:16:200::44:5060)
hook=post dir=reply act=snat 2000:172:16:200::44:5060->2000:1:1:1::1:6e0c:34143
(2000:172:16:200::44:5060)
peer=172.16.200.6:34143->172.16.200.44:5060 naf=1
hook=pre dir=org act=noop 172.16.200.6:34143->172.16.200.44:5060(0.0.0.0:0)
hook=post dir=reply act=noop 172.16.200.44:5060->172.16.200.6:34143(0.0.0.0:0)
...
orgin->sink: org pre->post, reply pre->post dev=34->43/43->0
hook=post dir=org act=noop 2000:1:1:1::1:6e0c:9117->2000:172:16:200::44:64446(:::0)
hook=pre dir=reply act=noop 2000:172:16:200::44:64446->2000:1:1:1::1:6e0c:9117(:::0)
peer=172.16.200.6:64444->172.16.200.44:18764 naf=1
hook=pre dir=org act=noop 172.16.200.6:64444->172.16.200.44:18764(0.0.0.0:0)
hook=post dir=reply act=noop 172.16.200.44:18764->172.16.200.6:64444(0.0.0.0:0)
...
orgin->sink: org pre->post, reply pre->post dev=34->43/43->34
hook=pre dir=org act=dnat 2000:1:1:1::1:6e0c:9117->2000:172:16:200::33:64448
(2000:172:16:200::33:64448)
hook=post dir=reply act=snat 2000:172:16:200::33:64448->2000:1:1:1::1:6e0c:9117
(2000:172:16:200::33:64448)
peer=172.16.200.6:9117->172.16.200.33:64448 naf=1
hook=pre dir=org act=noop 172.16.200.6:9117->172.16.200.33:64448(0.0.0.0:0)
hook=post dir=reply act=noop 172.16.200.33:64448->172.16.200.6:9117(0.0.0.0:0)
...
orgin->sink: org pre->post, reply pre->post dev=34->43/43->34
hook=post dir=org act=noop 2000:1:1:1::1:6e0c:9118->2000:172:16:200::44:64447(:::0)
hook=pre dir=reply act=noop 2000:172:16:200::44:64447->2000:1:1:1::1:6e0c:9118(:::0)
peer=172.16.200.6:64445->172.16.200.44:18765 naf=1
hook=pre dir=org act=noop 172.16.200.6:64445->172.16.200.44:18765(0.0.0.0:0)
hook=post dir=reply act=noop 172.16.200.44:18765->172.16.200.6:64445(0.0.0.0:0)
...
orgin->sink: org pre->post, reply pre->post dev=34->43/43->34
hook=pre dir=org act=dnat 2000:1:1:1::1:6e0c:9118->2000:172:16:200::33:64449
(2000:172:16:200::33:64449)
hook=post dir=reply act=snat 2000:172:16:200::33:64449->2000:1:1:1::1:6e0c:9118
(2000:172:16:200::33:64449)
peer=172.16.200.6:9118->172.16.200.33:64449 naf=1
hook=pre dir=org act=noop 172.16.200.6:9118->172.16.200.33:64449(0.0.0.0:0)
hook=post dir=reply act=noop 172.16.200.33:64449->172.16.200.6:9118(0.0.0.0:0)
...
```

<!-- page 1106 -->
**3.** View the IPv6 expectation session list:

```
# diagnose sys session6 list expectation
...
orgin->sink: org pre->post, reply pre->post dev=34->0/43->0
hook=post dir=org act=noop 2000:1:1:1::1:6e0c:0->2000:172:16:200::44:64448(:::0)
peer=172.16.200.6:64444->172.16.200.33:4000 naf=1
...
orgin->sink: org pre->post, reply pre->post dev=34->0/43->0
hook=post dir=org act=noop 2000:1:1:1::1:6e0c:0->2000:172:16:200::44:64448(:::0)
peer=172.16.200.6:64444->172.16.200.33:4000 naf=1
...
orgin->sink: org pre->post, reply pre->post dev=34->0/43->0
hook=post dir=org act=noop 2000:1:1:1::1:6e0c:0->2000:172:16:200::44:64449(:::0)
peer=172.16.200.6:64445->172.16.200.33:4001 naf=1
...
orgin->sink: org pre->post, reply pre->post dev=34->0/43->0
hook=post dir=org act=noop 2000:1:1:1::1:6e0c:0->2000:172:16:200::44:64449(:::0)
peer=172.16.200.6:64445->172.16.200.33:4001 naf=1
...
```

**4.** View the IPv4 session list:

```
# diagnose sys session list
...
orgin->sink: org pre->post, reply pre->post dev=43->23/23->43 gwy=172.16.200.33/172.16.200.6
hook=pre dir=org act=noop 172.16.200.6:9117->172.16.200.33:64448(0.0.0.0:0)
hook=post dir=reply act=noop 172.16.200.33:64448->172.16.200.6:9117(0.0.0.0:0)
peer=2000:172:16:200::33:64448->2000:1:1:1::1:6e0c:9117 naf=2
hook=pre dir=org act=dnat 2000:1:1:1::1:6e0c:9117->2000:172:16:200::33:64448
(2000:172:16:200::33:64448)
hook=post dir=reply act=snat 2000:172:16:200::33:64448->2000:1:1:1::1:6e0c:9117
(2000:172:16:200::33:64448)
...
orgin->sink: org pre->post, reply pre->post dev=43->23/23->43 gwy=172.16.200.33/172.16.200.6
hook=pre dir=org act=noop 172.16.200.6:9118->172.16.200.33:64449(0.0.0.0:0)
hook=post dir=reply act=noop 172.16.200.33:64449->172.16.200.6:9118(0.0.0.0:0)
peer=2000:172:16:200::33:64449->2000:1:1:1::1:6e0c:9118 naf=2
hook=pre dir=org act=dnat 2000:1:1:1::1:6e0c:9118->2000:172:16:200::33:64449
(2000:172:16:200::33:64449)
hook=post dir=reply act=snat 2000:172:16:200::33:64449->2000:1:1:1::1:6e0c:9118
(2000:172:16:200::33:64449)
...
orgin->sink: org pre->post, reply pre->post dev=43->23/23->43 gwy=172.16.200.44/172.16.200.6
hook=pre dir=org act=noop 172.16.200.6:34143->172.16.200.44:5060(0.0.0.0:0)
hook=post dir=reply act=noop 172.16.200.44:5060->172.16.200.6:34143(0.0.0.0:0)
peer=2000:172:16:200::44:5060->2000:1:1:1::1:6e0c:34143 naf=2
hook=pre dir=org act=dnat 2000:1:1:1::1:6e0c:34143->2000:172:16:200::44:5060
(2000:172:16:200::44:5060)
hook=post dir=reply act=snat 2000:172:16:200::44:5060->2000:1:1:1::1:6e0c:34143
(2000:172:16:200::44:5060)
...
orgin->sink: org pre->post, reply pre->post dev=43->23/23->0 gwy=172.16.200.44/0.0.0.0
hook=pre dir=org act=noop 172.16.200.6:64444->172.16.200.44:18764(0.0.0.0:0)
hook=post dir=reply act=noop 172.16.200.44:18764->172.16.200.6:64444(0.0.0.0:0)
peer=2000:172:16:200::44:64446->2000:1:1:1::1:6e0c:9117 naf=2
hook=post dir=org act=noop 2000:1:1:1::1:6e0c:9117->2000:172:16:200::44:64446(:::0)
hook=pre dir=reply act=noop 2000:172:16:200::44:64446->2000:1:1:1::1:6e0c:9117(:::0)
...
orgin->sink: org pre->post, reply pre->post dev=43->23/23->43 gwy=172.16.200.44/172.16.200.6
hook=pre dir=org act=noop 172.16.200.6:64445->172.16.200.44:18765(0.0.0.0:0)
hook=post dir=reply act=noop 172.16.200.44:18765->172.16.200.6:64445(0.0.0.0:0)
peer=2000:172:16:200::44:64447->2000:1:1:1::1:6e0c:9118 naf=2
hook=post dir=org act=noop 2000:1:1:1::1:6e0c:9118->2000:172:16:200::44:64447(:::0)
hook=pre dir=reply act=noop 2000:172:16:200::44:64447->2000:1:1:1::1:6e0c:9118(:::0)
...
```

<!-- page 1107 -->
**5.** View the IPv4 expectation session list:

```
# diagnose sys session list expectation
...
orgin->sink: org pre->post, reply pre->post dev=43->0/23->0 gwy=0.0.0.0/0.0.0.0
hook=pre dir=org act=noop 172.16.200.6:0->172.16.200.33:4001(0.0.0.0:0)
peer=:::0->:::0 naf=2
...
orgin->sink: org pre->post, reply pre->post dev=43->0/23->0 gwy=0.0.0.0/0.0.0.0
hook=pre dir=org act=noop 172.16.200.6:0->172.16.200.33:4001(0.0.0.0:0)
peer=:::0->:::0 naf=2
...
orgin->sink: org pre->post, reply pre->post dev=43->0/23->0 gwy=0.0.0.0/0.0.0.0
hook=pre dir=org act=noop 172.16.200.6:0->172.16.200.33:4000(0.0.0.0:0)
peer=:::0->:::0 naf=2
...
orgin->sink: org pre->post, reply pre->post dev=43->0/23->0 gwy=0.0.0.0/0.0.0.0
hook=pre dir=org act=noop 172.16.200.6:0->172.16.200.33:4000(0.0.0.0:0)
peer=:::0->:::0 naf=2
...
```

<!-- page 1108 -->
