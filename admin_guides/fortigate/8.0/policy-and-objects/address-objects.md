---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Policy and Objects"
title: "Address objects"
pages: [2312, 2370]
---

# Address objects

<!-- page 2312 -->

Addresses define sources and destinations of network traffic and can be used in many functions such as firewall policies, ZTNA, etc.

**To view the possible uses list of address object usage:**

**1.** Go to *Policy & Objects > Addresses*. **2.** Click the number under *Ref*. The *Usage of Address:<Predefined address>* pane opens, where *<Predefined* *address>* is one of the predefined addresses, such as SSLVPN_TUNNEL_ADDR1. **3.** In the *Usage of Address:<Predefined address>* pane, click *Possible Uses* to view the list.

<!-- page 2313 -->

When properly set up, these address objects can be used with great flexibility to make the configuration of different functions simpler and more intuitive. When used in a firewall policy, the FortiGate compares the IP addresses contained in packet headers with a policy’s source and destination addresses to determine if the policy matches the traffic. The matching of IP addresses in packet headers is also performed for other FortiGate functions configured with address objects.

## Address types

When creating an IPv4 address, there are several different types of addresses that can be specified. Which one is chosen will depend on which method most easily yet accurately describes the addresses that you are trying to include with as few entries as possible based on the information that you have. For instance, if you are trying to describe the addresses of a specific company’s web server but do not know how extensive their web server farm is, you would be more likely to use a Fully Qualified Domain Name (FQDN) rather than a specific IP address. On the other hand, some computers do not have FQDNs and a specific IP address must be used.

The following table provides a short description of the different types of addresses:

| **Address type** | **Description** |
|---|---|
| Subnet | The subnet type of address is expressed using a host address and a subnet mask. This is the most flexible of the address types because the address can refer to as little as one individual address (x.x.x.x/32) or as many as all of the available addresses (0.0.0.0/0). See Subnet on page 2315 and Dynamic policy — Fabric devices on page 2316 for more information. |
| IP range | The IP range type can be used to define a continuous set of IP addresses between one specific IP address and another (inclusive). It is a flexible way to describe a continuous set of addresses while being specific and granular, without needing to fall within the boundaries of standard subnets. See IP range on page 2319 for more information. |
| FQDN | The Fully Qualified Domain Name (FQDN) address type accepts an address string and resolves it to one or more IP addresses. It relies on DNS to keep up with address changes without having to manually change the IP addresses on the FortiGate. See FQDN addresses on page 2319 for more information. FQDN can also be specified as wildcard addresses such as *.example.com. See Using wildcard FQDN addresses in firewall policies on page 2321 for more information. |
| Geography | Geography addresses are those determined by the country/region of origin. The IPs for the country/region is automatically determined from the Geography IP database. See Geography based addresses on page 2323 and IPv6 geography-based addresses on page 2327 for more information. |
| Wildcard | Wildcard addresses are addresses that identify ranges of IP addresses, reducing the amount of firewall addresses and security policies required to match some of the traffic on your network. |
| **Address type** | **Description** |
|  | See Wildcard addressing on page 2329 for more information. |
| Dynamic | Dynamic address objects are collections of addresses that are integrated from different external sources or other modules within the FortiGate. They can be used in policies that support the dynamic address type and come in different subtypes. • ClearPass: IP addresses gathered from the ClearPass Policy Manager. See ClearPass integration for dynamic address objects on page 2346 for more information. • Device & OS Identification: MAC addresses gathered from device detection that can be filtered by hardware vendor, model, OS, and OS version. See MAC address-based policies on page 2353 for more information. • Fabric Connector Address: IP addresses retrieved from SDN connectors, such as public and private cloud connectors. See Getting started with public and private SDN connectors on page 5194 for more information. • FortiNAC Tag: IP addresses collected from FortiNAC. See FortiNAC tag dynamic address on page 2349 for more information. • FortiVoice Tag: IP and MAC addresses collected from FortiVoice. See FortiVoice tag dynamic address on page 2349 for more information. • Fortinet Single Sign-On (FSSO): IP addresses of authenticated users from a FSSO collector agent, CPPM by FortiManager, or FortiNAC. See FSSO dynamic address subtype on page 2342 for more information. • RADIUS Single Sign-On (RSSO): IP address of the RADIUS single sign- on user matching the group value. See RSSO dynamic address subtype on page 2359 for more information. • Switch Controller NAC Policy Tag: MAC addresses collected from NAC policies. |
| IPAM | IPAM type firewall addresses can be configured on VPN gateways for automatic IP range allocation to VPN clients, allowing centralized IP management and traffic control across distributed subnets. See IPAM firewall address on page 2332 for more information. |
| Device (Mac address) | A MAC address is a link layer-based address type and it cannot be forwarded across different IP segments. In FortiOS, you can configure a firewall address object with a singular MAC, wildcard MAC, multiple MACs, or a MAC range. See MAC address-based policies on page 2353, Adding MAC-based addresses to devices on page 158, ISDB well-known MAC address list on page 2355, and IPv6 MAC addresses and usage in firewall policies on page 2357 for more information. |
| **Address type** | **Description** |
| Interface subnet (CLI only) | For all interfaces set to a LAN or DMZ role, an option is available and enabled by default to automatically create an address object for the connected network. If the interface’s subnet changes, the address object subnet changes too. See Interface subnet on page 2331 for more information. |

<!-- page 2314 -->

<!-- page 2315 -->

## Address group

Address groups are designed for ease of use in the administration of the device. If you have several addresses or address ranges that will commonly be treated the same or require the same security policies, you can put them into address groups, rather than entering multiple individual addresses in each policy that refers to them.

There are two different types of address groups and the following table provides a short description of each type:

| **Address group type** | **Description** |
|---|---|
| Group | Members of an address group type group can belong to multiple address groups. See Address group on page 2338, Allow empty address groups on page 2340, and Address group exclusions on page 2341 for more information. |
| Folder | Members or an address group type folder can only belong to a single address folder. See Address folders on page 2338 for more information. |

When an address group with no members is configured in a firewall policy, the policy will not match any traffic and will just match the implicit deny policy. See Allow empty address groups on page 2340 for more information.

## Subnet

A subnet address object is usually used to refer internal networks or addresses which are defined by the network administrator.

A subnet address usually consists of a network address and a netmask, for example, 192.168.1.0 255.255.255.0. In this example, the network address is 192.168.1.0 and the netmask is 255.255.255.0. The network address defines the network to match and the netmask specify the IP address to match on the network.

In the above example, the subnet address 192.168.1.0 255.255.255.0 would match the following IP addresses:

```
  192.168.1.1
  192.168.1.2
  192.168.1.3
...
192.168.1.255
```

<!-- page 2316 -->
For defining a subnet address object the valid format of IP address and netmask could be either:

`x.x.x.x/x.x.x.x`, such as 192.168.1.0/255.255.255.0

or

`x.x.x.x/x`, such as 192.168.1.0/24

To define a single address using subnet, use the netmask 255.255.255.255 or /32. A warning message will be shown if any other netmask is used and will not let the user save the address object.

**To create a subnet address:**

**1.** Go to *Policy & Objects > Addresses* and select *Address*. **2.** Select *Create new*. **3.** Enter a *Name* for the address object. **4.** In the *Type* field, select *Subnet* from the dropdown menu. **5.** In the *IP/Netmask* field, enter the address and subnet mask according to the format x.x.x.x/x.x.x.x or the short hand format of x.x.x.x/x **6.** In the *Interface* field, leave as the default *any* or select a specific interface from the dropdown menu. **7.** Enable/disable *Static route configuration*. **8.** Enter any additional information in the *Comments* field. **9.** Click *OK*.

## Dynamic policy — Fabric devices

The dynamic address group represents the configured IP addresses of all Fortinet devices connected to the Security Fabric. It currently includes FortiManager, FortiAnalyzer, FortiClient EMS, FortiMail, FortiAP(s), and FortiSwitch(es). Like other dynamic address groups for fabric connectors, it can be used as an IPv4 address in firewall policies and objects.

The list of firewall addresses includes a default address object called `FABRIC_DEVICE`. You can apply the `FABRIC_DEVICE` object to the following types of policies:

- Firewall policy, including virtual wire pairs, NAT 46, and NAT 64 (IPv4 only)

- IPv4 shaping policy

- IPv4 ACL policy

- Security policy (NGFW mode)

You cannot apply the `FABRIC_DEVICE` object to the following types of policies:

- IPv4 explicit proxy policy

You also cannot use the `FABRIC_DEVICE` object with the following settings:

- Custom extension on `internet-service`

- Exclusion of `addrgrp`

<!-- page 2317 -->

Initially the `FABRIC_DEVICE` object does not have an address value. The address value is populated dynamically as things change. As a result, you cannot edit the `FABRIC_DEVICE` object, add any addresses to the object, or remove any addresses from the object. The *Edit Address* pane in the GUI only has a *Return* button because the object is read-only:

The `FABRIC_DEVICE` object address values are populated based on:

- FortiAnalyzer IP (from the *Fabric Settings* pane)

- FortiManager IP (from the *Fabric Settings* pane)

- FortiMail IP (from the *Fabric Settings* pane)

- FortiClient EMS IP (from the *Fabric Settings* pane)

- FortiAP IPs (from the *FortiAP Setup* pane or DHCP)

- FortiSwitch IPs (from the *FortiSwitch Setup* page or DHCP)

**To apply the FABRIC_DEVICE object to a firewall policy using the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy*. **2.** Create a new policy or edit an existing policy. **3.** For the *Destination* field, select *FABRIC_DEVICE* from the list of address entries. **4.** Configure the rest of the policy as needed. **5.** Click *OK*.

**To apply the FABRIC_DEVICE object to a firewall policy using the CLI:**

```
config firewall address
    edit "FABRIC_DEVICE"
        set type ipmask
        set comment "IPv4 addresses of Fabric Devices."
        set visibility enable
        set associated-interface ''
        set color 0
        set allow-routing disable
        set subnet 0.0.0.0 0.0.0.0
    next
end
config firewall policy
    edit 1
        set srcintf "port2"
        set dstintf "port1"
        set srcaddr "all"
        set dstaddr "FABRIC_DEVICE"
        set action accept
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set fsso disable
        set nat enable
    next
end
```

<!-- page 2318 -->
### Diagnose commands

You can run diagnose commands to list IP addresses of Fortinet devices that are configured in the Security Fabric or used in a security policy.

**To view the IP addresses of Fabric devices:**

```
(root) # diagnose firewall sf-addresses list
FabricDevices: 172.18.64.48
FortiAnalyzer: 172.18.60.25
FortiSandbox: 172.18.52.154
FortiManager: 172.18.28.31
FortiClientEMS: 172.18.62.6
FortiAP:
FortiSwitch:
FortiAP/SW-DHCP:
```

**To view which IP addresses are used in a security policy:**

```
(root) # diagnose ips pme fabric-address list
VDOM 0:
- builtin [mask=0x1e]:
  - type=4: 172.18.62.213
  - type=4: 172.18.62.219
  - type=2: 172.18.70.82
- query:
  - 168.254.1.2
  - 0.0.0.0
  - 168.254.1.2
```

<!-- page 2319 -->
## IP range

The IP range type of address can describe a group of addresses while being specific and granular. It does this by specifying a continuous set of IP addresses between one specific IP address and another.

The format would be:

`x.x.x.x-x.x.x.x`, such as 192.168.110.100-192.168.110.120

**To create an IP range address:**

**1.** Go to *Policy & Objects > Addresses* and select *Address*. **2.** Select *Create new*. **3.** Enter a *Name* for the address object. **4.** In the *Type* field, select *IP Range* from the dropdown menu. **5.** In the *IP Range* field, enter the range of addresses in the following format: x.x.x.x-x.x.x.x (no spaces) **6.** In the *Interface* field, leave as the default any or select a specific interface from the drop down menu. **7.** Enter any additional information in the *Comments* field. **8.** Click *OK*.

## FQDN addresses

By using Fully Qualified Domain Name (FQDN) addressing you can take advantage of the dynamic ability of DNS to keep up with address changes without having to manually change the addresses on the FortiGate. FQDN addresses are most often used with external web sites but they can be used for internal web sites as well if there is a trusted DNS server that can be accessed. FQDN addressing also comes in handy for large web sites that may use multiple addresses and load balancers for their web sites. The FortiGate firewall automatically maintains a cached record of all the addresses resolved by the DNS for the FQDN addresses used.

For example, if you were doing this manually and you wanted to have a security policy that involved Google, you could track down all of the IP addresses that they use across multiple countries. Using the FQDN address is simpler and more convenient.

When representing hosts by an FQDN, the domain name can also be a subdomain, such as mail.example.com.

Valid FQDN formats include:

- <host_name>.<top_level_domain_name>, such as example.com

- <host_name>.<second_level_domain_name>.<top_level_domain_name>, such as mail.example.com.

The FortiGate firewall keeps track of the DNS TTLs so as the entries change on the DNS servers the IP address will effectively be updated for the FortiGate. As long as the FQDN address is used in a security policy, it stores the address in the DNS cache.

**To create a Fully Qualified Domain Name address:**

**1.** Go to *Policy & Objects > Addresses* and select *Address*. **2.** Select *Create new*. **3.** Enter a *Name* for the address object.

<!-- page 2320 -->

**4.** In the *Type* field, select *FQDN* from the dropdown menu. **5.** Enter the domain name in the *FQDN* field. **6.** In the *Interface* field, leave as the default *any* or select a specific interface from the dropdown menu. **7.** Enable/disable *Static route configuration*. **8.** Enter any additional information in the *Comments* field. **9.** Click *OK*.

### Address learning

FQDN addresses are learned in one of two ways:

**1.** FortiGate periodically queries its DNS server to resolve the FQDNs. **2.** FortiGate passively learns the IP addresses by sniffing DNS traffic from the clients.

Using the second method, there is a possible security downside to using FQDN addresses. Using a fully qualified domain name in a security policy means that your policies are relying on the DNS server of the client to be accurate and correct. Should the DNS server be compromised, security policies requiring domain name resolution may no longer function properly.

You can manually override and disable passive learning of FQDN addresses by disabling the following command on the firewall address object:

```
config firewall address
    edit <address>
        set passive-fqdn-learning {disable | enable}
    next
end
```

| **Option** | **Description** |
|---|---|
| `disable` | Disable passive learning of FQDNs. |
| `enable` | Enable passive learning of FQDNs (default). |

### Troubleshooting and diagnosis

**To view the address objects and IPs resolved:**

```
# diagnose firewall fqdn list-ip
# diagnose firewall fqdn get-ip <fqdn address>
```

**To dump the DNS FQDN and DNS cache:**

```
# diagnose test application dnsproxy 6
# diagnose test application dnsproxy 7
```

<!-- page 2321 -->
## Using wildcard FQDN addresses in firewall policies

You can use wildcard FQDN addresses in firewall policies. IPv4, IPv6, ACL, local, shaping, NAT64, NAT46, and NGFW policy types support wildcard FQDN addresses. Wildcard FQDN addresses can also be used in Web and FTP proxy policies for FortiGate firewalls.

For wildcard FQDN addresses to work, the FortiGate should allow DNS traffic to pass through.

Initially, the wildcard FQDN object is empty and contains no addresses. When the client tries to resolve a FQDN address, the FortiGate will analyze the DNS response. The IP address(es) contained in the answer section of the DNS response will be added to the corresponding wildcard FQDN object. It is therefore necessary to have the DNS session-helpers defined in the `config system session-helper` setting.

Since FortiGate must analyze the DNS response, it does not work with DNS over HTTPS.

In FortiOS 7.0 and later, FortiGate supports DNS over TLS. It is possible to analyze DNS responses sent over DoT, as long as there is a firewall policy that allows the DNS traffic from the client and is configured with a DNS filter that supports DoT. For information on configuring this, see DNS inspection with DoT and DoH on page 2733.

When the wildcard FQDN gets the resolved IP addresses, FortiOS loads the addresses into the firewall policy for traffic matching.

The FortiGate will keep the IP addresses in the FQDN object table as long as the DNS entry itself has not expired. Once it expires, the IP address is removed from the wildcard FQDN object until another query is made. At any given time, a single wildcard FQDN object may have up to 1000 IP addresses.

The DNS expiry TTL value is set by the authoritative name server for that DNS record. If the TTL for a specific DNS record is very short and you would like to cache the IP address longer, then you can extend it with the CLI. See To extend the TTL for a DNS record in the CLI: on page 2323

Wildcard FQDN IPs are synchronized to other autoscale members whenever a peer learns of a wildcard FQDN address.

**To create a wildcard FQDN using the GUI:**

**1.** Go to *Policy & Objects > Addresses* and select *Address*. **2.** Click *Create new*. **3.** Specify a *Name*. **4.** For *Type*, select *FQDN*. **5.** For *FQDN*, enter a wildcard FQDN address, for example, `*.fortinet.com`.

<!-- page 2322 -->

**6.** Click *OK*.

**To use a wildcard FQDN in a firewall policy using the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **2.** For *Destination*, select the wildcard FQDN. **3.** Configure the rest of the policy as needed. **4.** Click *OK*.

**To create a wildcard FQDN using the CLI:**

```
config firewall address
    edit "test-wildcardfqdn-1"
        set type fqdn
        set fqdn "*.fortinet.com"
    next
end
```

**To use wildcard FQDN in a firewall policy using the CLI:**

```
config firewall policy
    edit 2
        set srcintf "port3"
        set dstintf "port1"
        set srcaddr "all"
        set dstaddr "test-wildcardfqdn-1"
        set action accept
        set schedule "always"
        set service "ALL"
        set auto-asic-offload disable
        set nat enable
    next
end
```

<!-- page 2323 -->
**To use the diagnose command to list resolved IP addresses of wildcard FQDN objects:**

```
# diagnose firewall fqdn list
List all FQDN:
*.fortinet.com: ID(48) ADDR(96.45.36.159) ADDR(192.168.100.161) ADDR(65.39.139.161)
```

Alternatively:

```
# diagnose test application dnsproxy 6
worker idx: 0
vfid=0 name=*.fortinet.com ver=IPv4
                                     min_ttl=3266:0, cache_ttl=0 , slot=-1, num=3, wildcard=1
      96.45.36.159 (ttl=68862:68311:68311) 192.168.100.161 (ttl=3600:3146:3146) 65.39.139.161
(ttl=3600:3481:3481)
```

**To use the diagnose command for firewall policies which use wildcard FQDN:**

```
# diagnose firewall iprope list 100004
...
destination fqdn or dynamic address (1):*.fortinet.com ID(48) uuid_idx=57 ADDR(208.91.114.104)
ADDR(208.91.114.142) ADDR(173.243.137.143) ADDR(65.104.9.196) ADDR(96.45.36.210)
...
```

**To extend the TTL for a DNS record in the CLI:**

The TTL for DNS records can be configured globally, or for a specific FQDN address. If it is configured for an FQDN address, that setting will supersede the global setting for that address. See Important DNS CLI commands on page 405 for information about configuring a global TTL.

In this the example the `set cache-ttl` value has been extended to 3600 seconds.

```
config firewall address
    edit "fortinet.com"
        set type fqdn
        set fqdn "www.fortinet.com"
        set cache-ttl 3600
    next
end
```

## Geography based addresses

Geography addresses are those determined by country of origin. The IP for the country or region is automatically determined from the Geography IP database. The `geoip-full-db` option controls whether the full geographic database is loaded into the kernel.

**To view IP Geography database:**

```
# diagnose autoupdate versions | grep -A 6 "IP Geography DB"
IP Geography DB
---------
Version: 3.00152
Contract Expiry Date: n/a
Last Updated using manual update on Thu Nov 17 17:52:00 2022
Last Update Attempt: Wed Nov 23 10:56:46 2022
Result: No Updates
```

<!-- page 2324 -->
Without a valid license, local IP geography database will continue to work. However the FortiGate will stop receiving geography IP updates from the FortiGuard servers and the geography IP database will no longer be updated. IP geolocation service is part of base services included with all FortiCare support contracts. See FortiGuard Security Services for more information.

**To control if the full database is loaded:**

```
config sys global
    set geoip-full-db {enable | disable}
end
```

| **Option** | **Description** |
|---|---|
| `enable` | The full Geography IP database is downloaded and loaded into the kernel, making geographic information available in traffic logs. The FortiView Countries/Regions widget and monitor are available. |
| `disable` | The full Geography IP database is downloaded, but only the configured geo-IPs are loaded into the kernel, conserving memory. The FortiView Countries/Regions widget and monitor are unavailable. |

By default, after upgrading to FortiOS 7.6.5:

- On devices with 4GB RAM or more, `geoip-full-db` is enabled.

- On devices with 2GB RAM, `geoip-full-db` is disabled. If required, it must be enabled manually after upgrading, but note that doing so will increase memory usage and may affect device performance.

**To create a geography address:**

**1.** Go to *Policy & Objects > Addresses* and select *Address*. **2.** Select *Create new*. **3.** Enter a *Name* for the address object. **4.** In the *Type* field, select *Geography* from the dropdown menu. **5.** In the *Country/Region* field, select a single country from the dropdown menu. **6.** In the *Interface* field, leave as the default *any* or select a specific interface from the dropdown menu. **7.** Enter any additional information in the *Comments* field. **8.** Click *OK*.

<!-- page 2325 -->

### Overrides

It is possible to assign a specific IP address range to a customized country ID. Generally, geographic addressing is done at the VDOM level; it could be considered global if you are using the root VDOM, but the `geoip-override` `setting` is a global setting.

**To configure a geography IP override:**

**1.** Assign a specific IP address range to a customized country ID:

```
config system geoip-override
    edit "MyCustomCountry"
        config ip-range
            edit 1
                set start-ip 1.1.1.1
                set end-ip 1.1.1.2
            next
        end
    next
end
```

**2.** Use get sys geoip-country XX to determine the name corresponding to the custom 2-digit country code A0:

```
# get sys geoip-country A0
id
                    : A0
name
                    : MyCustomCountry
```

**3.** Show the full configuration of the geography IP override just created to show that it corresponds to country code A0:

```
# show full sys geoip-override
config system geoip-override
    edit "MyCustomCountry"
        set description ''
        set country-id "A0"
        config ip-range
            edit 1
                set start-ip 1.1.1.1
                set end-ip 1.1.1.2
            next
        end
    next
end
```

**To configure a geography address:**

**1.** Enable debug to display the CLI commands running on the backend in response to certain GUI configuration:

<!-- page 2326 -->

```
# diagnose debug enable
# diagnose debug cli 7
Debug messages will be on for 30 minutes.
```

**2.** Go to *Policy & Objects > Addresses* and create a geography address using the previously created custom country code:

**3.** Observe the corresponding CLI commands run on the backend:

```
FGT # 0: config firewall address
0: edit "TestGeoAddress"
0: set type geography
0: set country "A0"
0: end
```

### Diagnose commands

There are a few diagnose commands used with geographic addresses:

```
diagnose firewall ipgeo [country-list | ip-list | ip2country | override | copyright-notice]
```

| **Diagnose command** | **Description** |
|---|---|
| country-list | List of all countries. |
| ip-list | List of the IP addresses associated with the country. |
| ip2country | Used to determine the physical and registered locations of the IP address as well and if the type is anycast. |
| override | List of user defined geography data; items configured with the `config` `system geoip-override` command. |
| copyright-notice | Shows the copyright notice. |

```
diagnose geoip [geoip-query | ip2country | iprange]
```

<!-- page 2327 -->
| **Diagnose command** | **Description** |
|---|---|
| geoip-query | Used to determine the complete geolocation of a specific IP address from the FortiGuard IP Geography DB. |
| ip2country | Used to determine which country a specific IP address is assigned to. |
| Iprange | List the IP addresses or IP ranges associated with the country. |

For more details and examples using these diagnose commands, see the Fortinet Community article Technical Tip: Commands to verify GeoIP information and troubleshoot GeoIP database.

## IPv6 geography-based addresses

Geography-based IPv6 addresses can be created and applied to IPv6 firewall policies.

IPv6 geography-based addresses do not support `geoip-override` or `geoip-anycast`.

**To create an IPv6 geography-based address in the GUI:**

**1.** Go to *Policy and Objects > Addresses* and select *IPv6 Address*. **2.** Click *Create new*. **3.** Enter a name for the address. **4.** Set *Type* to *IPv6 Geography*. **5.** Select the *Country/Region* from the list. **6.** Optionally, enter comments.

**7.** Click *OK*.

**To use the IPv6 geography address in a policy:**

**1.** Go to *Policy & Objects > Firewall Policy*. **2.** Edit an existing policy, or create a new one, using the IPv6 geography address as the *Source* or *Destination* *Address*.

<!-- page 2328 -->

**3.** In the policy list, hover over the address to view details.

**To configure an IPv6 geography-based address in the CLI:**

**1.** Create an IPv6 geography-based address:

```
config firewall address6
    edit "test-ipv6-geoip"
        set type geography
        set color 6
        set comment "IPv6 Geography address"
        set country "CA"
    next
end
```

**2.** Use the IPv6 geography-based address in a policy:

```
config firewall policy
    edit 1
        set name "test-policy6-1"
        set srcintf "port6"
        set dstintf "port5"
        set srcaddr6 "all"
        set dstaddr6 "test-ipv6-geoip"
        set action accept
        set schedule "always"
        set service "ALL"
        set nat enable
    next
end
```

<!-- page 2329 -->
## Wildcard addressing

Wildcard addresses are addresses that identify ranges of IP addresses, reducing the amount of firewall addresses and security policies required to match some of the traffic on your network. Wildcard addresses are an advanced feature, usually required only for complex networks with complex firewall filtering requirements. By using these wildcard addresses in the firewall configuration, administrators can eliminate creating multiple, separate IP-based address objects and then grouping them to then apply to multiple security policies.

A wildcard address consists of an IP address and a wildcard netmask, for example, 192.168.0.56 255.255.0.255 or 2000:172:16:200::55 ffff:ffff:ffff:ffff::ffff. The IP address defines the networks to match and the wildcard netmask defines the specific addresses to match on these networks.

In a wildcard netmask, zero denotes ignoring the value of the octet in the IP address. This means that the wildcard firewall address matches any number in this address octet. This also means that the number included in this octet of IP address is ignored and can be any number. Usually, if the octet in the wildcard netmask is zero, the corresponding octet in the IP address is also zero.

In a wildcard netmask, a number denotes matching addresses according to how the numbers translate into binary addresses. For example, the wildcard netmask is 255; the wildcard address will only match addresses with the value for this octet that is in the IP address part of the wildcard address. So, if the first octet of the IP address is 192 and the first octet of the wildcard netmask is 255, the wildcard address will only match addresses with 192 in the first octet.

For example, if the IP address is 192.168.0.56 and the wildcard netmask is 255.255.0.255, then the wildcard address would match the following IP addresses:

```
192.168.0.56
192.168.1.56
192.168.2.56
...
192.168.255.56
```

The wildcard addresses 192.168.0.56 255.255.0.255 and 192.168.1.56 255.255.0.255 define the same thing since the 0 in the wildcard mask means to match any address in the third octet.

**To configure an IPv4 wildcard address in the GUI:**

**1.** Go to *Policy & Objects > Addresses* and, on the *Address* tab, click *Create New*. **2.** Enter a name for the address. **3.** Set *Type* to *Wildcard*.

<!-- page 2330 -->

**4.** Set *IP/Wildcard Mask* to the IPv4 address and wildcard netmask.

**5.** Click *OK*.

**To configure an IPv4 wildcard address in the CLI:**

```
config firewall address
    edit "test-wildcard4-1"
        set type wildcard
        set wildcard 192.168.0.56 255.255.0.255
    next
end
```

**To configure an IPv6 wildcard address in the GUI:**

**1.** Go to *Policy & Objects > Addresses* and, on the *IPv6 Address* tab, click *Create New*. **2.** Enter a name for the address. **3.** Set *Type* to *IPv6 Wildcard*. **4.** Set *IPv6 address/mask* to the IPv6 address and wildcard netmask.

**5.** Click *OK*.

**To configure an IPv6 wildcard address in the CLI:**

```
config firewall address6
    edit "test-wildcard6-1"
        set type wildcard
        set wildcard 2000:172:16:200::55 ffff:ffff:ffff:ffff::ffff
    next
end
```

<!-- page 2331 -->
## Interface subnet

Interface subnet address type enables an address object to be created automatically for the interface with which it is associated. Once created, the address object is updated when the interface IP/netmask changes on the associated interface.

To create the interface subnet address type object, create or edit an interface under *Network > Interfaces*, and enable the *Create address object matching subnet* option.

The *Create address object matching subnet* option is automatically enabled and displayed in the GUI when *Role* is set to *LAN* or *DMZ*. When you disable the *Create address object matching subnet* option, the feature is disabled, and the associated firewall address is deleted.

**To create an interface subnet:**

**1.** Go to *Network > Interfaces*. **2.** Select *Create New > Interface* or select existing interface and *Edit*. **3.** Set *Role* to either *LAN* or *DMZ*. **4.** Verify that *Create address object matching subnet* is available and automatically enabled.

**5.** Click *OK*.

The following is an example of how to configure an interface subnet firewall address on the CLI:

```
  config firewall address
     edit "port1 address"
         set type interface-subnet
         set interface "port1"
    next
end
```

<!-- page 2332 -->
Interface subnet addresses are automatically created when *Role* is set to *LAN* or *DMZ* in the *Interface* page, or you can manually configure interface subnet addresses in the CLI. You cannot choose *Interface Subnet* in the GUI when creating the address, but after the address is created, *Interface Subnet* displays in the GUI. However, all the settings are grayed out, except *Name* and *Comments*, which can be edited.

When *Role* is set to *LAN* or *DMZ* in the *Interface* page, the new address object displays on the *Policy & Objects >* *Address* page.

After the address is created, the subnet is dynamically assigned to the address object, which can be seen in both GUI and CLI. If the interface address changes, the subnet will update dynamically.

```
config firewall address
    edit "port1 address"
        set type interface-subnet
        set subnet 172.16.200.0 255.255.255.0
        set interface "port1"
    next
end
```

## IPAM firewall address

IPAM traditionally manages IP assignments directly on FortiGate interfaces by automatically configuring its IP, subnet, and DHCP based on network sizes. With this feature, IPAM can manage IP pools for a Firewall Address object. IPAM type firewall addresses in turn can be configured on VPN gateways for automatic IP range

<!-- page 2333 -->

allocation to VPN clients. This allows centralized IP management and traffic control across distributed subnets, improving scalability and operational efficiency.

FortiGate also supports per-device subnet allocation for Fabric object firewall addresses that use IPAM. The `ipam-allocate-unique` option can be enabled for firewall address objects configured with type `ipam` and `fabric-object enable`. When enabled, each FortiGate in the Security Fabric receives a unique subnet allocation from IPAM instead of inheriting the same subnet through CSF synchronization.

This feature allows greater flexibility in multi-device deployments where shared IPAM addresses across all FortiGates are not desirable.

```
config firewall address
    edit "ipam"
        set type ipam
        set fabric-object enable
        set subnet 192.168.0.0 255.255.255.0
        set ipam-allocate-unique enable
    next
end
```

### Example

In this example, we have 2 IP range allocation on IPAM. One range will be dedicated to address objects with a name starting with VPN. The other range will be assigned to other address objects.

**To configure an IPAM firewall address in the GUI:**

**1.** Enable IPAM and create 2 IPAM subnets: **a.** Go to *Network > IPAM > IPAM Settings*. **b.** Set *Status* to *Enable* then click *OK*. **c.** Go to *Network > IPAM > IPAM Subnets*. **d.** Create 2 subnets *10.1.0.0 255.255.0.0* and *10.2.0.0 255.255.0.0*. **e.** Click *OK*.

<!-- page 2334 -->

**2.** Create an IPAM rule for VPN firewall addresses: **a.** Go to *Network > IPAM > IPAM Rules* and click *Create new*. **b.** Enter a name for the rule. **c.** Set *Apply rule to* to *Addresses*. **d.** Set *Address Name* to the wildcard VPN*. **e.** For the *Pool*, select the first subnet pool.

<!-- page 2335 -->

**f.** Click *OK*. **3.** Create another IPAM rule for other firewall addresses, when *Address name* matches *, and assign the second address pool, *10.2.0.0/255.255.0.0*.

**4.** Create a firewall address with the IPAM type that starts with *VPN*: **a.** Go to *Policy & Objects > Addresses* and click *Create new*. **b.** Enter a name for the address, such as *VPN-pool1*. **c.** Set *Type* to *IPAM*.

<!-- page 2336 -->

**d.** Choose a *Network size*. **e.** Configure the remaining settings as needed.

**f.** Click *OK*. IPAM will start to allocate an address in the range 10.1.0.0/16. **5.** Create a firewall address with the IPAM type that starts with another prefix.

**6.** Go to *Network > IPAM > IPAM Entries*. As the address is managed by IPAM, it is listed on the *IPAM Entries* tab.

**7.** Check the IPAM assignments from the CLI as well.

<!-- page 2337 -->

**To configure an IPAM firewall address in the CLI:**

**1.** Create an IPAM rule for firewall addresses:

```
config system ipam
    set status enable
    set manage-lan-addresses disable
    set manage-lan-extension-addresses disable
    set manage-ssid-addresses disable
    config pools
        edit "1"
            set subnet 10.1.0.0 255.255.0.0
        next
        edit "2"
            set subnet 10.2.0.0 255.255.0.0
        next
    end
    config rules
        edit "VPN-GW"
            set item-type address
            set item-name "VPN*"
            set device "FGVM02TM25XXXXXX"
            set vdom "*"
            set pool "1"
        next
        edit "Other-pool"
            set item-type address
            set item-name "*"
            set device "FGVM02TM25XXXXXX"
            set vdom "*"
            set pool "2"
        next
    end
end
```

**2.** Create a firewall address with the IPAM type:

```
config firewall address
    edit "VPN-pool1"
        set type ipam
        set color 17
        set managed-subnetwork-size 128
    next
    edit "Other-pool1"
        set type ipam
        set managed-subnetwork-size 128
    next
end
```

**3.** Check that the IPAM type firewall address is managed by the IPAM sever:

```
# diagnose sys ipam list entries
Entries: (sn, vdom, item-type, item, subnet/mask, conflict)
  IPAM Entries:
  FGVM02TM25011171 root firewall.address Other-pool1 10.2.0.0/25
  FGVM02TM25011171 root firewall.address VPN-pool1 10.1.0.0/25
```

<!-- page 2338 -->
## Address group

The use of groups is not mandatory. However, adding individual addresses to a policy sometimes becomes tedious. If you use several different addresses with a given policy, these address objects can be grouped into an address group as it is much easier to add or subtract addresses from the group.

Security policies require addresses with homogenous network interfaces. Therefore, address groups should contain only addresses bound to the same network interface or Any.

For example, if address 1.1.1.1 is associated with port1, and address 2.2.2.2 is associated with port2, they cannot be in the same group. However, if 1.1.1.1 and 2.2.2.2 are configured with an interface of Any, they can be grouped, even if the addresses involve different networks.

**To create an address group:**

**1.** Go to *Policy & Objects > Addresses* and select *Address Group*. **2.** Go to *Create new*. **3.** Enter a *Name* for the address object. **4.** In the *Type* field, select *Group*. **5.** Select the *+* in the *Members* field. The *Select Entries* pane opens. **6.** Select members of the group. It is possible to select more than one entry. Select the *x* icon in the field to remove an entry. **7.** Enable/disable *Static route configuration*. **8.** Enter any additional information in the *Comments* field. **9.** Click *OK*.

## Address folders

Some address objects logically belong to the same device, such as two IPs from the same computer. These address objects can be grouped into an address folder, which is an exclusive list of address objects that do not appear in other address groups or folders.

In the CLI, the folder type can be set after the member list is already populated. If the member list contains an incompatible entry, then the setting will be discarded when the `next`/`end` command is issued. If the folder type is set before the member list is populated, then the possible member entry list will be filtered according to the selected type.

**To create an address folder in the GUI:**

**1.** Go to *Policy & Objects > Addresses* and select *Address Group*. **2.** Click *Create new* and enter a name.

<!-- page 2339 -->

**3.** For *Type*, select *Folder*. **4.** For *Members*, click the *+* to add the addresses. Address folders and groups are exclusive, so the *Select* *Entries* window filters out address objects that are a member of an existing group or folder.

**5.** Click *OK*. **6.** In the address group table, the folders' members are shown in the *Members* column:

**To configure an address folder in the CLI:**

```
config firewall addrgrp
    edit "dev1-addr-comb"
        set type folder
        set member "dev1-IP-nic1" "dev1-IP-nic2" "dev1-mac"
        set comment ''
        set exclude disable
        set color 18
    next
end
config firewall addrgrp
    edit "dev2-addr-comb"
        set type folder
        set member "dev2-IP-nic1" "dev2-IP-nic2" "dev2-IP-nic3" "dev2-mac"
        set comment ''
        set exclude disable
        set color 5
    next
end
config firewall addrgrp
    edit "safe-network1-devices"
        set type folder
        set member "dev1-addr-comb" "dev2-addr-comb"
        set comment ''
        set exclude disable
        set color 13
    next
end
```

<!-- page 2340 -->
## Allow empty address groups

Address groups with no members can be configured in the GUI, CLI, and through the API. In previous versions of FortiOS, error messages appear for empty address groups and they cannot be configured.

When an address group with no members is configured in a firewall policy, the policy will not match any traffic. In this case, policy matching logic will proceed down the list of firewall policies until matching the implicit deny policy.

**To create an empty address group in the GUI:**

**1.** Go to *Policy & Objects > Addresses* and select *Address Group*. **2.** Click *Create new* . **3.** Enter a name. **4.** Click *OK*. The *This field is required* error is not displayed under the *Members* field, and the group is listed in the *Address Group* list with no members:

<!-- page 2341 -->

**To create an empty address group in the CLI:**

```
config firewall addrgrp
    edit "test-empty-addrgrp4-1"
    next
end
```

No error message is returned in the console.

## Address group exclusions

Specific IP addresses or ranges can be subtracted from the address group with the *Exclude Members* setting in IPv4 address groups.

This feature is only supported for IPv4 address groups, and only for addresses with a *Type* of *IP* *Range* or *Subnet*.

**To exclude addresses from an address group using the GUI:**

**1.** Go to *Policy & Objects > Addresses* and select *Address Group*. **2.** Create a new address group, or edit an existing address group. **3.** Enable *Exclude Members* and click the *+* to add entries. **4.** Configure the other settings as needed. **5.** Click *OK*.

The excluded members are listed in the *Exclude Members* column. Note that the *Exclude Members* column is not shown by default, see Column settings on page 60.

<!-- page 2342 -->

**To exclude addresses from an address group using the CLI:**

```
config firewall addrgrp
    edit <address group>
        set exclude enable
        set exclude-member <address> <address> ... <address>
    next
end
```

## FSSO dynamic address subtype

The Fortinet Single Sign-ON (FSSO) dynamic firewall address subtype can be used in policies that support dynamic address types. The FortiGate will update the dynamic address used in firewall policies based on the source IP information for the authenticated FSSO users.

It can also be used with FSSO group information that is forwarded by ClearPass Policy Manager (CPPM) via FortiManager, and other FSSO groups provided by the FSSO collector agent or FortiNAC. A very large number of dynamic FSSO IP addresses are supported per dynamic FSSO group, provided that all of these IP addresses belong to no more than 3,000 distinct /16 subnets.

**To configure FSSO dynamic addresses with CPPM and FortiManager in the GUI:**

**1.** Create the dynamic address object: **a.** Go to *Policy & Objects > Addresses* and select *Address*. **b.** Click *Create new*. **c.** For *Type*, select *Dynamic*. **d.** For *Sub Type*, select *Fortinet Single Sign-On (FSSO)*. **e.** Select one or more groups. **f.** Click *OK* to save the configuration.

<!-- page 2343 -->

In the address table, there will be an error message for the address you just created (*Unresolved* *dynamic address: fsso*). This is expected because there are currently no authenticated FSSO users (based on source IP) in the local FSSO user list. **2.** Add the dynamic address object to a firewall policy: **a.** Go to *Policy & Objects > Firewall Policy*. **b.** Create a new policy or edit an existing policy. **c.** For *Source*, select Address from the dropdown list and add the dynamic FSSO address object you just created. **d.** Configure the rest of the policy as needed. **e.** Click *OK* to save your changes. **3.** Test the authentication to add a source IP address to the FSSO user list: **a.** Log in as user and use CPPM for user authentication to connect to an external web server. After successful authentication, CPPM forwards the user name, source IP address, and group membership to the FortiGate via FortiManager. **b.** Go to *Monitor > Firewall User Monitor* to view the user name (*fsso1*) and IP address.

**c.** Go to *Policy & Objects > Addresses* to view the updated address table. The error message no longer appears. **d.** Hover over the dynamic FSSO address to view the IP address (*fsso resolves to: 10.1.100.185*).

**To verify user traffic in the GUI:**

**1.** Go to *Log & Report > Forward Traffic*. Details for the user *fsso1* are visible in the traffic log:

<!-- page 2344 -->

- If another user is authenticated by CPPM, then the dynamic address *fsso* entry in the address table will be updated. The IP address for user *fsso2* (*10.1.100.188*) is now visible:

**2.** Go to *FortiView > Sources* to verify that the users were able to successfully pass the firewall policy.

If a user logs off and CPPM receives log off confirmation, then CPPS updates the FortiGate FSSO user list via FortiManager. The user IP address is deleted from the dynamic FSSO address, and the user is no longer be able to pass the firewall policy.

**To configure FSSO dynamic addresses with CPPM and FortiManager in the CLI:**

**1.** Create the dynamic address object:

```
config firewall address
    edit "fsso"
        set type dynamic
        set sub-type fsso
        set fsso-group "cp_test_FSSOROLE"
    next
end
```

**2.** Add the dynamic address object to a policy:

<!-- page 2345 -->

```
config firewall policy
    edit 1
        set name "pol1"
        set srcintf "port2"
        set dstintf "port3"
        set srcaddr "fsso"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set fsso disable
        set nat enable
    next
end
```

**To verify user traffic in the CLI:**

**1.** Check the FSSO user list:

```
diagnose debug authd fsso list
----FSSO logons----
IP: 10.1.100.185
                  User: fsso1
                               Groups: cp_test_FSSOROLE
                                                        Workstation:
                                                                      MemberOf: FSSO-CPPM cp_
test_FSSOROLE
Total number of logons listed: 1, filtered: 0
----end of FSSO logons----
```

**2.** Check the authenticated firewall users list:

```
diagnose firewall auth list
10.1.100.185, fsso1
type: fsso, id: 0, duration: 2928, idled: 2928
server: FortiManager
packets: in 0 out 0, bytes: in 0 out 0
group_id: 2 33554433
group_name: FSSO-CPPM cp_test_FSSOROLE
----- 1 listed, 0 filtered ------
```

After user traffic passes through the firewall, the nu

```
diagnose firewall auth list
10.1.100.185, fsso1
type: fsso, id: 0, duration: 3802, idled: 143
server: FortiManager
packets: in 1629 out 1817, bytes: in 2203319 out 133312
group_id: 2 33554433
group_name: FSSO-CPPM cp_test_FSSOROLE
----- 1 listed, 0 filtered ------
```

<!-- page 2346 -->
## ClearPass integration for dynamic address objects

ClearPass Policy Manager (CPPM) can gather information about the statuses of network hosts, for example, the latest patches or virus infections. Based on this information, CPPM send the IP addresses and current states, such as Healthy or Infected, to the FortiGate.

On the FortiGate, the IP addresses received from CPPM are added to a dynamic firewall address with the *clearpass-spt* subtype. This address can be used in any policy that supports dynamic addresses, such as Firewall.

In this example, you create two dynamic IP addresses that are used in two firewall policies (deny and allow). One policy allows traffic (host state = Healthy), and the other denies traffic (host state = Infected). When CPPM sends the information, the IP addresses are assigned according to their host state: Healthy or Infected.

You can then verify that traffic from the Infected host is denied access by the deny policy, and traffic from the Healthy host is allowed access by the allow policy.

### Create a REST API administrator

A REST API administrator is required to generate an authorization token for REST API messages, and to limit hosts that can send REST API messages to the FortiGate.

**To create a REST API administrator in the GUI:**

**1.** Go to *System > Administrators*. **2.** Click *Create New > REST API Admin*. **3.** Configure the *Username* and other information as needed. **4.** Disable *PKI Group*. **5.** In the *Trusted Hosts* field, enter *10.1.100.0/24*.

For this example, an administrator profile called *clearpass* was created with full read/write access. See Administrator profiles on page 4199 for details. **6.** Click *OK*. The *New API key* pane opens.

<!-- page 2347 -->

The API key is the REST API authorization token that is used in REST API messages sent by CPPM to the FortiGate. **7.** Copy the API key to a secure location. A new key can be generated if this one is lost or compromised. **8.** Click *Close*.

**To create a REST API administrator in the CLI:**

```
config system api-user
    edit "cpi-back"
        set accprofile "clearpass"
        config trusthost
            edit 1
                set ipv4-trusthost 10.1.100.0 255.255.255.0
            next
        end
    next
end
execute api-user generate-key cp-api
    New API key: 0f1HxGHh9r9p74k7qgfHNH40p51bjs
    NOTE: The bearer of this API key will be granted all access privileges assigned to the api-
user cp-api.
```

### Create dynamic IP addresses with the clearpass subtype

Two dynamic IP addresses are required, one for the allow policy, and the other for the deny policy.

**To create the dynamic IP addresses:**

```
config firewall address
    edit "cppm"
        set type dynamic
        set sub-type clearpass-spt
        set clearpass-spt healthy
        set comment ''
        set visibility enable
        set associated-interface ''
        set color 0
    next
    edit "cppm-deny"
        set type dynamic
        set sub-type clearpass-spt
        set clearpass-spt infected
        set comment ''
        set visibility enable
        set associated-interface ''
        set color 0
    next
end
```

<!-- page 2348 -->
### Create firewall policies

Two firewall policies are required, one to accept traffic (*cppm-allow*), and the other to deny traffic (*cppm-deny*).

**To create the firewall policies in the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy*. **2.** Configure the allow policy: **a.** Click *Create New*. **b.** Enter a name for the policy. **c.** Set *Source* set to *cppm*. **d.** Set *Action* to *ACCEPT*. **e.** Configure the remaining settings as needed. **f.** Click *OK*. **3.** Configure the deny policy: **a.** Click *Create New*. **b.** Enter a name for the policy. **c.** Set *Source* set to *cppm-deny*. **d.** Set *Action* to *DENY*. **e.** Configure the remaining settings as needed. **f.** Click *OK*.

**To create the firewall policies in the CLI:**

```
config firewall address
    edit "cppm"
        set type dynamic
        set sub-type clearpass-spt
        set clearpass-spt healthy
        set comment ''
        set visibility enable
        set associated-interface ''
        set color 0
    next
    edit "cppm-deny"
        set type dynamic
        set sub-type clearpass-spt
        set clearpass-spt infected
        set comment ''
        set visibility enable
        set associated-interface ''
        set color 0
    next
end
```

<!-- page 2349 -->
### Verification

Go to *Log & Report > Forward Traffic* to review traffic logs and ensure that traffic is allowed or denied as expected.

To verify that FortiGate addresses are assigned correctly, enter the following:

```
# diagnose firewall dynamic list
List all dynamic addresses:
cppm-deny: ID(141)
        ADDR(10.1.100.188)
cppm: ID(176)
        ADDR(10.1.100.185)
        ADDR(10.1.100.186)
```

## FortiNAC tag dynamic address

The FortiNAC tag dynamic firewall address type is used to store the device IP, FortiNAC firewall tags, and FortiNAC group information sent from FortiNAC by the REST API when user logon and logoff events are registered.

For more information see Dynamic Address Tag in the FortiNAC-F Security Fabric SSO guide.

## FortiVoice tag dynamic address

When a FortiVoice-supplied MAC or IP address is used in a firewall policy, a FortiVoice tag (MAC/IP) dynamic address is automatically created on the FortiGate that contains all the provisioned FortiFones registered with FortiVoice. The dynamic address can be used in firewall policies to restrict rules to authorized FortiFones only. This is useful for large voice deployments that require security and efficiency. See Example of a firewall policy on page 2350.

FortiVoice tag dynamic addresses can also be applied to a NAC policy. See Example of a NAC policy on page 2351.

<!-- page 2350 -->

### Example of a firewall policy

In this example, two FortiFones are registered to FortiVoice and are assigned names and extension numbers. A FortiVoice Fabric connector has been authorized to join the Security Fabric. The dynamic FortiVoice tags are applied to a firewall policy.

**To use a FortiVoice tag dynamic firewall address in a policy:**

**1.** Configure and authorize the FortiVoice Fabric connector (see Configuring FortiVoice on page 4962 for more information). **2.** Go to *Policy & Objects > Addresses* to view the newly created dynamic firewall address objects: **a.** Expand the *FortiVoice Tag (IP Address)* section.

There is one entry, *FOV-500000002732_Registered_Phones*, which matches 192.168.12.10 to 192.168.12.11. **b.** Expand the *FortiVoice Tag (MAC Address)* section. There is one entry, *MAC_FOV-500000002732_* *Registered_Phones*, which matches two devices. Hover over the device serial number to view the tooltip that contains the MAC address and additional information.

**3.** Go to *Policy & Objects > Firewall Policy* and click *Create new* or edit an existing policy. **4.** In the *Source* field, click the *+* and add the *FOV-500000002732_Registered_Phones* and *MAC_FOV-* *500000002732_Registered_Phones* addresses. **5.** In the *Destination* field, click the *+* and add the *FOV-500000002732_Registered_Phones* address. **6.** Configure the other settings as needed. **7.** Click *OK*.

<!-- page 2351 -->

### Example of a NAC policy

In this example, a dynamic FortiVoice tag MAC address (MAC_FOV-500000003139_Registered_Phones) is applied to a NAC policy on the FortiGate. Subsequently, the connected FortiSwitch port is moved to vlan12, where traffic can be controlled for registered FortiFones. For more information about NAC policies, see Defining a FortiSwitch NAC policy in the FortiLink Administration Guide. This example assumes that the FortiVoice Fabric connector is authorized to join the Security Fabric and vlan12 is already configured. See Configuring FortiVoice on page 4962 for more information.

**To configure FortiVoice Tag MAC address on NAC policies:**

**1.** Configure the NAC policy: **a.** Go to *WiFi & Switch Controller > NAC Policies* and click *Create New*, or edit an existing policy. **b.** In the *Device Patterns* section:

- Set *Category* to *FortiVoice tag*.

- Set *FortiVoice tag* to *MAC_FOV-500000003139_Registered_Phones*. **c.** In the *Switch Controller Action* section, enable *Assign VLAN* and select *vlan12*. **d.** Configure the other settings as needed. **e.** Click *OK*. **2.** Enable NAC mode on the desired FortiSwitch ports (port6 in this example): **a.** Go to *WiFi & Switch Controller > FortiSwitch Ports*. **b.** Select *port6*, then right-click and set the *Mode* to *NAC*. **3.** Configure firewall policy that is used to control outbound internet access for FortiFones (vlan12 to wan1): **a.** Go to *Policy & Objects > Firewall Policy*. **b.** Click *Create New*. **c.** Name the policy and configure the following parameters:

| **Incoming Interface** | vlan12 |
|---|---|
| **Outgoing Interface** | wan1 |
| **Source** | all |
| **Destination** | all |
| **Schedule** | always |
| **Service** | ALL |
| **Action** | ACCEPT |

**d.** Configure the other settings as needed. **e.** Click *OK*. **4.** Generate traffic from the FortiFone.

<!-- page 2352 -->

**5.** Once the NAC policy is matched, go to *WiFi & Switch Controller > NAC Policies* to view the device matched to the policy.

FortiFone is also shown on *Dashboards > Assets & Identities* in the *Matched NAC Devices* widget.

**6.** Go to *WiFi & Switch Controller > FortiSwitch Ports* and locate the port that the FortiFone is connected to. The port has been dynamically assigned vlan12.

**To configure FortiVoice Tag MAC address on NAC policies in the CLI:**

**1.** Configure the NAC policy:

```
config user nac-policy
    edit "nac-policy-1"
        set category fortivoice-tag
        set fortivoice-tag "MAC_FOV-500000003139_Registered_Phones"
        set switch-fortilink "fortilink"
        set switch-mac-policy "mac-policy-
    next
end
```

**2.** Configure the VLAN in the MAC policy:

```
config switch-controller mac-policy
    edit "mac-policy-1"
        set fortilink "fortilink"
        set vlan "vlan12"
    next
end
```

**3.** Enable NAC mode on the desired FortiSwitch ports:

```
config switch-controller managed-switch
    edit "Access-FSW-C”
        config ports
            edit "port6"
                set access-mode nac
            next
        end
    next
end
```

<!-- page 2353 -->
**4.** Configure the firewall policy:

```
config firewall policy
    edit 1
        set name "c_fov_fon"
        set srcintf "vlan12"
        set dstintf "wan1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set nat enable
    next
end
```

## MAC address-based policies

MAC addresses can be added to the following IPv4 policies:

- Firewall

- Virtual wire pair

- ACL

- Central SNAT

- DoS

A MAC address is a link layer-based address type and it cannot be forwarded across different IP segments. In FortiOS, you can configure a firewall address object with a singular MAC, wildcard MAC, multiple MACs, or a MAC range.

FortiOS only supports the MAC address type as source address for policies in NAT mode VDOM. When you use the MAC address type in a policy as source address in NAT mode VDOM, IP address translation (NAT) is still performed according to the rules defined in the policy. The MAC address type only works for source address matching. It does not have any association with NAT actions.

For policies in transparent mode or the virtual wire pair interface, you can use the MAC address type as source or destination address.

**To configure a MAC address using the GUI:**

**1.** Go to *Policy & Objects > Addresses* and select *Address*. **2.** Click *Create new*. **3.** Enter a name. **4.** For *Category*, select *Address*. **5.** For *Type*, select *Device (MAC Address)*.

<!-- page 2354 -->

**6.** Enter the MAC address.

**7.** Click *OK*. **8.** Go to *Policy & Objects > Firewall Policy* to apply the address type to a policy in NAT mode VDOM: **a.** For *Source*, select the MAC address you just configured. **b.** For *Destination*, select an address.

In NAT mode VDOM, this address type cannot be used as destination address.

**c.** Configure the other settings as needed. **d.** Click *OK*.

**To configure a MAC address using the CLI:**

**1.** Create a new MAC address:

```
config firewall address
    edit "test-mac-addr-1"
        set type mac
        set macaddr 00:0c:29:41:98:88
    next
end
```

**2.** Apply the address type to a policy. In transparent mode or the virtual wire pair interface, this address type can be mixed with other address types in the policy:

```
  config firewall policy
     edit 1
         set srcintf "port2"
         set dstintf "port1"
         set srcaddr "test-mac-addr-1" "10-1-100-42"
         set dstaddr "all"
         set action accept
         set schedule "always"
         set service "ALL"
         set logtraffic all
         set nat enable
    next
end
```

<!-- page 2355 -->
### Device & OS Identification dynamic address subtype

Another type of MAC address object is the dynamic *Device & OS identification* subtype. This firewall address subtype is an advanced feature that can be used in policies that support dynamic address subtypes, and it relies on device detection configured on the interface connected to user devices to determine device information.

The FortiGate will update the dynamic address used in firewall policies based on the MAC address and other device and OS information for devices matching configured criteria. The criteria could be hardware vendor, hardware model, software OS, software version, or a combination of these parameters.

Only existing devices whose device information has already been detected by the FortiGate and is known can be added to this dynamic address subtype.

Similar to MAC address-based objects, the dynamic address subtype can be used as a source address for firewall policies, proxy policies, and ZTNA rules. The dynamic address subtype can be used as a source or destination address for transparent mode policies or a virtual wire pair policy.

To use the dynamic *Device & OS Identification* subtype, go to *System > Feature Visibility*. Search for and enable *Dynamic Device & OS Identification*. Once enabled, the dynamic address subtype can be configured on the *Policy & Objects > Addresses* page.

## ISDB well-known MAC address list

The Internet Service Database (ISDB) includes well-known vendor MAC address range lists. The lists can only be used for source MAC addresses in IPv4 policies, and include the vendor name and the MAC address ranges that the vendor belongs to.

**To view the vendor list:**

```
# diagnose vendor-mac id
Please input Vendor MAC ID.
ID: 1 name: "Asus"
ID: 2 name: "Acer"
ID: 3 name: "Amazon"
ID: 4 name: "Apple"
ID: 5 name: "Xiaomi"
ID: 6 name: "BlackBerry"
ID: 7 name: "Canon"
ID: 8 name: "Cisco"
ID: 9 name: "Linksys"
ID: 10 name: "D-Link"
ID: 11 name: "Dell"
ID: 12 name: "Ericsson"
ID: 13 name: "LG"
ID: 14 name: "Fujitsu"
ID: 15 name: "Fitbit"
ID: 16 name: "Fortinet"
ID: 17 name: "OPPO"
ID: 18 name: "Hitachi"
ID: 19 name: "HTC"
ID: 20 name: "Huawei"
ID: 21 name: "HP"
ID: 22 name: "IBM"
ID: 23 name: "Juniper"
ID: 24 name: "Lenovo"
ID: 25 name: "Microsoft"
ID: 26 name: "Motorola"
ID: 27 name: "Netgear"
ID: 28 name: "Nokia"
ID: 29 name: "Nintendo"
ID: 30 name: "PaloAltoNetworks"
ID: 31 name: "Polycom"
ID: 32 name: "Samsung"
ID: 33 name: "Sharp"
ID: 34 name: "Sony"
ID: 35 name: "Toshiba"
ID: 36 name: "VMware"
ID: 37 name: "Vivo"
ID: 38 name: "Zyxel"
ID: 39 name: "ZTE"
```

<!-- page 2356 -->
**To view the MAC address ranges for a vendor:**

```
# diagnose vendor-mac id 16
Vendor MAC: 16(Fortinet)
Version: 0000700021
Timestamp: 201908081432
Number of MAC ranges: 6
00:09:0f:00:00:00 - 00:09:0f:ff:ff:ff
04:d5:90:00:00:00 - 04:d5:90:ff:ff:ff
08:5b:0e:00:00:00 - 08:5b:0e:ff:ff:ff
70:4c:a5:00:00:00 - 70:4c:a5:ff:ff:ff
90:6c:ac:00:00:00 - 90:6c:ac:ff:ff:ff
e8:1c:ba:00:00:00 - e8:1c:ba:ff:ff:ff
```

**To query the vendor of a specific MAC address or range:**

```
# diagnose vendor-mac match 00:09:0f:ff:ff:ff 48
Vendor MAC: 16(Fortinet), matched num: 1
```

<!-- page 2357 -->
**To use the vendor ID in a firewall policy:**

```
config firewall policy
    edit 9
        set name "policy_id_9"
        set uuid 6150cf30-308d-51e9-a7a3-bcbd05d61f93
        set srcintf "wan2"
        set dstintf "wan1"
        set srcaddr "all"
        set dstaddr "all"
        set vendor-mac 36 16
        set action accept
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set auto-asic-offload disable
        set nat enable
    next
end
```

Only packets whose source MAC address belong to Fortinet or VMware are passed by the policy.

## IPv6 MAC addresses and usage in firewall policies

Users can define IPv6 MAC addresses that can be applied to the following policies:

- Firewall

- Virtual wire pair

- ACL/DoS

- Central NAT

- NAT64

- Local-in

In FortiOS, you can configure a firewall address object with a singular MAC, wildcard MAC, multiple MACs, or a MAC range. In this example, a firewall policy is configured in a NAT mode VDOM with the IPv6 MAC address as a source address.

IPv6 MAC addresses cannot be used as destination addresses in VDOMs when in NAT operation mode.

**To configure IPv6 MAC addresses in a policy in the GUI:**

**1.** Create the MAC address: **a.** Go to *Policy & Objects > Addresses* and select *IPv6 Address*. **b.** Click *Create New*. **c.** Enter an address name. **d.** For *Type*, select *Device (MAC Address)*.

<!-- page 2358 -->

**e.** Enter the the MAC address.

**f.** Click *OK*. **2.** Configure the policy: **a.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **b.** For *Source*, select the IPv6 MAC address object. **c.** Configure the other settings as needed. **d.** Click *OK*.

**To configure IPv6 MAC addresses in a policy in the CLI:**

**1.** Create the MAC address:

```
config firewall address6
    edit "test-ipv6-mac-addr-1"
        set type mac
        set macaddr 00:0c:29:b5:92:8d
    next
end
```

**2.** Configure the policy:

```
config firewall policy
    edit 2
        set srcintf "wan2"
        set dstintf "wan1"
        set srcaddr "all"
        set dstaddr "all"
        set srcaddr6 "test-ipv6-mac-addr-1" "2000-10-1-100-0"
        set dstaddr6 "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set auto-asic-offload disable
        set nat enable
    next
end
```

<!-- page 2359 -->
## RSSO dynamic address subtype

The RSSO dynamic address object subtype can be used in a firewall policy's source and destination fields. It allows for more granular and precise policies based on RSSO group membership, enhancing security and flexibility when managing network traffic and enforcing policies.

When the sub-type is `rsso`, the `sso-attribute-value` must be set. The IP address of the RADIUS single sign-on user matching the group value will be loaded to the address object.

**To configure the RSSO dynamic address subtype:**

```
config firewall address
    edit "test-rsso-addr-1"
        set type dynamic
        set sub-type rsso
        set sso-attribute-value <name(s)>
    next
end
```

| **Variable** | **Description** |
|---|---|
| `sub-type rsso` | RSSO address sub-type. |
| `sso-attribute-value <name` `(s)>` | RADIUS attributes value. |

**To check the RADIUS dynamic address database information :**

```
# diagnose test application radiusd {6 | 66}
```

| **Test level** | **Description** |
|---|---|
| `6` | Show RADIUS dynamic address database summary information. |
| `66` | Show RADIUS dynamic address database information. |

### Example

**To configure and use an RSSO dynamic address object:**

**1.** Enable RADIUS account access on port 1. When the RADIUS server sends an RSSO message to the FortiGate on port 1, which includes an IP address, the FortiGate will add it to the RSSO dynamic address list.

<!-- page 2360 -->

```
config system interface
    edit port1
        append allowaccess radius-acct
    next
end
```

**2.** Configure the RADIUS user and user group for the RSSO address:

```
config user radius
    edit "rsso_server"
        set rsso enable
        set rsso-radius-response enable
        set rsso-secret **************
        set rsso-flush-ip-session enable
    next
end
config user group
    edit "rsso_g1"
        set group-type rsso
        set sso-attribute-value "rsso_group_1"
    next
end
```

**3.** Configure a dynamic address with RSSO subtype:

```
config firewall address
    edit "test-rsso-addr-1"
        set type dynamic
        set sub-type rsso
        set sso-attribute-value "rsso_group_1"
    next
end
```

**4.** Apply the RSSO dynamic address as a destination in the firewall policy:

```
config firewall policy
    edit 44
        set name "nat44_policy"
        set srcintf "port2"
        set dstintf "port1"
        set action accept
        set srcaddr "10-1-100-0"
        set dstaddr "test-rsso-addr-1"
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set auto-asic-offload disable
        set nat enable
    next
end
```

**5.** Check the RSSO dynamic address. In this case, 172.16.200.155 is loaded into the RSSO dynamic address:

<!-- page 2361 -->

```
# diagnose test application radiusd 6
dynamic addresses total[vd:root]:0.
dynamic addresses total[vd:vdom1]:1.
  name, ip_db-total
  test-rsso-addr-1, 1
# diagnose test application radiusd 66
dynamic addresses total[vd:root]:0.
dynamic addresses total[vd:vdom1]:1.
  name:test-rsso-addr-1, ip_db total:1.
        ip,
                installed
        172.16.200.155, 1.
# diagnose firewall dynamic list test-rsso-addr-1
CMDB name: test-rsso-addr-1
test-rsso-addr-1: ID(90)
        ADDR(172.16.200.155)
Total IP dynamic range blocks: 0.
Total IP dynamic addresses: 1.
```

**6.** Send a packet that hits the policy, then check the session to see that the RSSO dynamic address works as a destination in the firewall policy:

```
# diagnose sys session list
session info: proto=6 proto_state=07 duration=6 expire=115 timeout=3600 refresh_dir=both
flags=00000000 socktype=0 sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255
dst_user=dynamic_user_1 dst_authsvr=vdom1 state=log may_dirty f00
statistic(bytes/packets/allow_err): org=269/5/1 reply=715/4/1 tuples=2
tx speed(Bps/kbps): 42/0 rx speed(Bps/kbps): 112/0
orgin->sink: org pre->post, reply pre->post dev=10->9/9->10 gwy=172.16.200.155/10.1.100.42
hook=post dir=org act=snat 10.1.100.42:20042->172.16.200.155:80(172.16.200.6:20042)
hook=pre dir=reply act=dnat 172.16.200.155:80->172.16.200.6:20042(10.1.100.42:20042)
pos/(before,after) 0/(0,0), 0/(0,0)
misc=0 policy_id=44 pol_uuid_idx=2522 auth_info=0 chk_client_info=0 vd=1
serial=0000254c tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
npu_state=0x000001 no_offload
no_ofld_reason:
                 disabled-by-policy
total session: 1
```

## ISDB record for SOCaaS

The *Fortinet-FortiGuard.SOCaaS* Internet service database (ISDB) entry for Fortinet SOCaaS enables policies to be configured for devices to forward data to SOCaaS collectors without relying on DNS. Eliminating the dependency on DNS reduces the risk of DNS mapping failures and helps ensure a more reliable and seamless data forwarding processing.

<!-- page 2362 -->

**To check that the new entry is added to the ISDB:**

**1.** Update the object versions:

```
# diagnose autoupdate versions
Internet-service Full Database
---------
Version: 7.03917 signed
Contract Expiry Date: n/a
Last Updated using manual update on Wed Oct 30 10:33:22 2024
Last Update Attempt: Wed Oct 30 10:33:22 2024
Result: Updates Installed
```

**2.** Check the Internet service database for the entry:

```
# diagnose internet-service id 1245514
Internet Service: 1245514(Fortinet-FortiGuard.SOCaaS)
Version: 00007.03917
Timestamp: 202410291605
Number of Entries: 14
66.35.19.120-66.35.19.120 country(840) region(283) city(23352) blocklist(0x0) reputation(5),
popularity(5) domain(5225) botnet(0) proto(6) port(514)
149.5.234.172-149.5.234.172 country(250) region(1509) city(24955) blocklist(0x0) reputation
(5), popularity(5) domain(0) botnet(0) proto(6) port(514)
154.52.2.164-154.52.2.164 country(276) region(697) city(7844) blocklist(0x0) reputation(5),
popularity(5) domain(0) botnet(0) proto(6) port(514)
154.52.2.169-154.52.2.169 country(276) region(697) city(7844) blocklist(0x0) reputation(5),
popularity(5) domain(0) botnet(0) proto(6) port(514)
154.52.2.182-154.52.2.182 country(276) region(697) city(7844) blocklist(0x0) reputation(5),
popularity(5) domain(0) botnet(0) proto(6) port(514)
154.52.4.160-154.52.4.160 country(840) region(283) city(21092) blocklist(0x0) reputation(5),
popularity(5) domain(0) botnet(0) proto(6) port(514)
154.52.4.192-154.52.4.192 country(840) region(283) city(21092) blocklist(0x0) reputation(5),
popularity(5) domain(0) botnet(0) proto(6) port(514)
154.52.4.195-154.52.4.195 country(840) region(283) city(21092) blocklist(0x0) reputation(5),
popularity(5) domain(0) botnet(0) proto(6) port(514)
154.52.4.197-154.52.4.197 country(840) region(283) city(21092) blocklist(0x0) reputation(5),
popularity(5) domain(0) botnet(0) proto(6) port(514)
154.52.4.204-154.52.4.204 country(840) region(283) city(21092) blocklist(0x0) reputation(5),
popularity(5) domain(0) botnet(0) proto(6) port(514)
154.52.4.224-154.52.4.224 country(840) region(283) city(21092) blocklist(0x0) reputation(5),
popularity(5) domain(5225) botnet(0) proto(6) port(514)
154.52.6.181-154.52.6.181 country(840) region(2039) city(1106) blocklist(0x0) reputation(5),
popularity(5) domain(0) botnet(0) proto(6) port(514)
154.52.22.161-154.52.22.161 country(36) region(1287) city(23487) blocklist(0x0) reputation(5),
popularity(5) domain(0) botnet(0) proto(6) port(514)
154.52.29.66-154.52.29.66 country(840) region(482) city(25915) blocklist(0x0) reputation(5),
popularity(5) domain(0) botnet(0) proto(6) port(514)
```

**3.** Check the entry in the GUI:

<!-- page 2363 -->

**a.** Go to *Policy & Objects > Internet Service Database* and select the *Internet Service* tab. **b.** Search for *Fortinet-FortiGuard.SOCaaS*. **c.** Hover over the result, and click *View/Edit Entries*.

**To use the new entry in a firewall policy:**

**1.** Configure a firewall policy:

```
config firewall policy
    edit 99
        set name "ISDB_Policy"
        set srcintf "wan2"
        set dstintf "wan1"
        set action accept
        set srcaddr "all"
        set internet-service enable
        set internet-service-name "Fortinet-FortiGuard.SOCaaS"
        set schedule "always"
        set logtraffic all
        set auto-asic-offload disable
        set nat enable
    next
end
```

**2.** Generate and then check a log generated by traffic hitting the policy:

```
1: date=2024-10-29 time=17:52:49 eventtime=1730249569310005321 tz="-0700" logid="0000000013"
type="traffic" subtype="forward" level="notice" vd="root" srcip=10.1.100.42 srcport=38380
srcintf="wan2" srcintfrole="lan" dstip=66.35.19.120 dstport=514 dstintf="wan1"
dstintfrole="undefined" srcuuid="70a3388c-dfec-51ea-f8dd-88267a721f36" srccountry="Reserved"
dstinetsvc="Fortinet-FortiGuard.SOCaaS" dstcountry="United States" dstregion="California"
dstcity="Sunnyvale" dstreputation=5 sessionid=474401 proto=6 action="close" policyid=99
policytype="policy" poluuid="ac8e35a2-dffd-51ea-9df6-e3860c663d3b" policyname="ISDB_Policy"
service="Fortinet-FortiGuard.SOCaaS" trandisp="snat" transip=172.16.200.10 transport=38380
appcat="unscanned" duration=2 sentbyte=300 rcvdbyte=172 sentpkt=5 rcvdpkt=4
mastersrcmac="00:0c:29:6e:3a:47" srcmac="00:0c:29:6e:3a:47" srcserver=0
```

<!-- page 2364 -->
## Telemetry addresses and address groups

This topic applies only to a FortiGate acting as a FortiTelemetry Controller with *FortiTelemetry* enabled on the *System > Feature Visibility* page. For a summary of FortiTelemetry-related tasks that you can do in FortiOS, see FortiTelemetry on page 143. See also *FortiTelemetry Administration Guide*.

After a FortiTelemetry agent is authorized in FortiOS, a dynamic telemetry address is automatically created. The name of the telemetry address is the serial number of the FortiTelemetry agent. See Connecting to FortiTelemetry agents on page 4930 for more information.

A static telemetry address group named TELEMETRY is also available. The telemetry address from each approved FortiTelemetry agent is automatically added to the TELEMETRY group.

You can view telemetry addresses and address groups in the GUI or CLI.

In the GUI, go to the *Policy & Objects > Addresses* pane, and click the *Telemetry* tab to view telemetry addresses and telemetry address groups.

In the CLI, use the `config firewall address` command for telemetry addresses:

```
config firewall address
    edit <FortiTelemetry agent serial number>
        set type dynamic
        set sub-type {telemetry}
        set agent-id <FortiTelemetry agent serial number>
    next
end
```

| **Option** | **Description** |
|---|---|
| `sub-type {telemetry}` | Dynamic telemetry address. |
| `agent-id <FortiTelemetry` `agent serial number>` | Serial number of the FortiTelemetry agent, for example, FT100GTK24000001. |

Use the `config firewall addrgrp` command for telemetry address groups:

```
config firewall addrgrp
    edit "telemetry-group"
        set category telemetry
        set member FT100GTK24000001
    next
end
```

| **Option** | **Description** |
|---|---|
| `category {telemetry}` | Members must be telemetry groups or telemetry addresses. Can be used to determine telemetry policy. |

Use the `config telemetry-controller global` command to control whether telemetry addresses are automatically added to the TELEMETRY address group:

<!-- page 2365 -->

```
config telemetry-controller global
    set auto-group-telemetry-addr {enable | disable}
end
```

| **Option** | **Description** |
|---|---|
| `auto-group-telemetry-addr` `{enable \| disable}` | Enable/disable automatically adding the telemetry address to the default address group named TELEMETRY (default = enable). • `enable`: Automatically add telemetry address to the default addrgrp TELEMETRY. • `disable`: Do not automatically add telemetry address to the default addrgrp TELEMETRY. |

In FortiOS 7.6.3, FortiTelemetry agents were represented as firewall addresses of type `ipmask`. The firewall address name started with the reserved prefixes "FT100G" or "FTLWIN" and included the agent's serial number. The telemetry address could not be renamed, and the firewall addresses were dynamically updated by telemetryd. When upgrading from FortiOS 7.6.3 to 7.6.4 or later:

- The `ipmask` firewall address is automatically migrated to the new address type. Starting in FortiOS 7.6.4, telemetry firewall objects no longer require the "FT100G" or "FTLWIN" prefixes. Although the telemetry firewall objects can be renamed in the CLI, it is not recommended to rename the objects.

- All existing telemetry addresses are added to the TELEMETRY address group.

This topic includes the following examples:

- Viewing telemetry addresses on page 2365

- Adding telemetry addresses to TELEMETRY address group on page 2367

- Creating telemetry address groups on page 2368

- Viewing telemetry addresses before and after upgrade on page 2369

### Viewing telemetry addresses

**To view telemetry addresses in the GUI:**

**1.** Go to *Policy & Objects > Addresses > Telemetry*. The *Telemetry Address* pane is displayed. This example lists three telemetry addresses.

<!-- page 2366 -->

| **Name** | Name of the address is the serial number of the FortiTelemetry agent. Hover over the name to display a tooltip of additional information and buttons, such as *Edit*, *Show in list*, and *View Matched Addresses*. |
|---|---|
| **Type** | Displays *Dynamic-Telemetry* to indicate a dynamic type of address with sub-type telemetry. |
| **Ref.** | Displays the number of references to the address. Click the number to view current usage details and possible uses. |

**2.** Click a telemetry address to display a tooltip of additional information and more buttons.

| **Edit** | Click to display the Edit Address pane and edit the address object. |
|---|---|
| **More** | Click to select *>_Edit in the CLI*. |
| **View Matched Addresses** | Click to view the resolved IP address for the FortiTelemetry agent. |

**3.** Click the *View Matched Addresses* button to view the resolved IP address.

<!-- page 2367 -->

The *Resolved Addresses* pane is displayed and shows the IP address (*10.1.100.106*) of the FortiTelemetry agent.

**To view a telemetry address in the CLI:**

**1.** View the telemetry address. The `type` is `dynamic`, the `sub-type` is `telemetry`, and the `agent-id` is the serial number of the FortiTelemetry agent:

```
show full firewall address FTLWIN5798911362
config firewall address
    edit "FTLWIN5798911362"
        set uuid 8e6e691a-4ba6-51f0-5a93-9e03e58c5a19
        set type dynamic
        set sub-type telemetry
        set comment ''
        set associated-interface ''
        set color 0
        set fabric-object disable
        set agent-id "FTLWIN5798911362"
    next
end
```

**2.** View the IP address (`10.1.100.106`) of the FortiTelemetry agent.

```
# diagnose firewall dynamic address FTLWIN5798911362
CMDB name: FTLWIN5798911362
FTLWIN5798911362: ID(250)
        ADDR(10.1.100.106)
Total IP dynamic range blocks: 0.
Total IP dynamic addresses: 1.
```

### Adding telemetry addresses to TELEMETRY address group

By default, FortiOS automatically adds the telemetry address from each approved FortiTelemetry agent to the default, static TELEMETRY group. Then you can select the TELEMETRY address group in a firewall policy to use all approved agents.

<!-- page 2368 -->

**To automatically add telemetry addresses to the TELEMETRY address group:**

```
config telemetry-controller global
    set auto-group-telemetry-addr enable
end
```

### Creating telemetry address groups

You can create telemetry address groups in the GUI or CLI.

**To create a telemetry address group in the GUI:**

**1.** Go to *Policy & Objects > Addresses > Telemetry > Telemetry Address Group*.

| **Create new** | Click to create a new telemetry address group. |
|---|---|
| **Name** | Name of the telemetry address group. A default TELEMETRY address group is provided. Hover over the name to display a tooltip of additional information and buttons, such as *Edit* and *Show in list*. By default, FortiOS adds the telemetry address for each approved FortiTelemetry agent to the TELEMETRY address group. |
| **Type** | Displays *Group* to indicate a group of telemetry addresses. |
| **Members** | Lists the members of the group. Members must be telemetry addresses or telemetry address groups. |
| **Ref.** | Displays the number of references to the address group. Click the number to view current usage details and possible uses. |

**2.** Click the *Create new* button. The *New Address Group* pane is displayed. **3.** Set the following options and click *OK*.

- Set *Name* to a unique name.

- Set *Type* to *Group*.

- Click *Members*, select *Telemetry Address*, and select one or more telemetry addresses or telemetry address groups. Click *Close* when done.

The telemetry group contains the selected telemetry addresses.

<!-- page 2369 -->

**4.** Click *OK* to save the new address group.

**To create a telemetry address group in the CLI:**

**1.** Create a telemetry address group. The example `Telemetry-group-1` is for a hardware agent. The `type` can be `default` or `folder`, and the `category` is `telemetry`. The member is the `FT100GTK24000007` telemetry address:

```
config firewall addrgrp
    edit "Telemetry-group-1"
        set type default
        set category telemetry
        set member "FT100GTK24000007"
        set comment ''
        set uuid 4f197cee-4d65-51f0-2942-8214af708a17
        set exclude disable
        set color 0
        set fabric-object disable
    next
end
```

**2.** Create a new telemetry address group. The example `Telemetry-group-2` is for a software agent. The `category` is `telemetry`, and the member is the `FTLWIN5798911362` telemetry address:

```
config firewall addrgrp
    edit Telemetry-group-2
        set category
telemetry
        set member FTLWIN5798911362
    next
end
```

### Viewing telemetry addresses before and after upgrade

During upgrade from FortiOS 7.6.3 to 7.6.4 or later, the `ipmask` telemetry address is migrated to the new telemetry type.

**To view the telemetry address:**

**1.** In FortiOS 7.6.3, view the configuration before upgrading to 7.6.4:

```
show firewall
address
config firewall address
    edit "FTLWIN5798911362"
        set uuid adfe7cd2-4d6f-51f0-5f30-08450239a4e7
        set subnet 10.1.100.106 255.255.255.255
    next
    edit "FTLWIN8662451639"
        set uuid ae9083b6-4d6f-51f0-b13d-a61ffcd634e9
        set subnet 10.1.100.108 255.255.255.255
    next
    edit "FT100GTK24000007"
        set uuid cd9c80f2-4d6f-51f0-4d5a-b160e44881d1
        set subnet 192.168.14.8 255.255.255.255
    next
end
```

<!-- page 2370 -->
**2.** Upgrade FortiOS to 7.6.4 or later. **3.** In FortiOS 7.6.4, view the configuration. For each address, the `type` is `dynamic`, the `sub-type` is `telemetry`, and the `agent-id` is the serial number for the FortiTelemetry agent.

```
show firewall
address
config firewall address
    edit "FTLWIN5798911362"
        set uuid 8489a542-4d70-51f0-327e-e91bd439cf25
        set type dynamic
        set sub-type telemetry
        set agent-id "FTLWIN5798911362"
    next
    edit "FTLWIN8662451639"
        set uuid 8489a9d4-4d70-51f0-153f-e36cde5329d0
        set type dynamic
        set sub-type telemetry
        set agent-id "FTLWIN8662451639"
    next
    edit "FT100GTK24000007"
        set uuid 8489ae5c-4d70-51f0-1617-716c6bd9df2a
        set type dynamic
        set sub-type telemetry
        set agent-id "FT100GTK24000007"
    next
end
```
