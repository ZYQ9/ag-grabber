---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Network"
title: "DNS"
pages: [405, 453]
---

# DNS

<!-- page 405 -->

Domain name system (DNS) is used by devices to locate websites by mapping a domain name to a website’s IP address.

A FortiGate can serve different roles based on user requirements:

- A FortiGate can control what DNS server a network uses.

- A FortiGate can function as a DNS server.

FortiGuard Dynamic DNS (DDNS) allows a remote administrator to access a FortiGate's Internet-facing interface using a domain name that remains constant even when its IP address changes.

FortiOS supports DNS configuration for both IPv4 and IPv6 addressing. When a user requests a website, the FortiGate looks to the configured DNS servers to provide the IP address of the website in order to know which server to contact to complete the transaction.

The FortiGate queries the DNS servers whenever it needs to resolve a domain name into an IP address, such as for NTP or web servers defined by their domain names.

The following topics provide information about DNS:

- Important DNS CLI commands on page 405

- DNS domain list on page 410

- FortiGate DNS server on page 412

- DDNS on page 433

- DNS latency information on page 437

- DNS over TLS and HTTPS on page 439

- Transparent conditional DNS forwarder on page 443

- Interfaces in non-management VDOMs as the source IP address of the DNS conditional forwarding server on page 448

- DNS session helpers on page 450

- DNS troubleshooting on page 451

## Important DNS CLI commands

DNS settings can be configured with the following CLI command:

```
config system dns
    set primary <ip_address>
    set secondary <ip_address>
    set protocol {cleartext dot doh}
    set ssl-certificate <string>
    set server-hostname <hostname>
    set cert-verify {enable | disable}
    set domain <domains>
    set ip6-primary <ip6_address>
    set ip6-secondary <ip6_address>
    set timeout <integer>
    set retry <integer>
    set dns-cache-limit <integer>
    set dns-cache-ttl <integer>
    set cache-notfound-responses {enable | disable}
    set interface-select-method {auto | sdwan | specify}
    set interface <interface>
    set source-ip <class_ip>
    set source-ip-interface <string>
    set root-servers <DNS root name server IP address>
    set server-select-method {least-rtt | failover}
    set alt-primary <ip_address>
    set alt-secondary <ip_address>
    set log {disable |error | all}
    set fqdn-cache-ttl <integer>
    set fqdn-min-refresh <integer>
    set fqdn-max-refresh <integer>
end
```

<!-- page 406 -->
For a FortiGate with multiple logical CPUs, you can set the DNS process number from 1 to the number of logical CPUs. The default DNS process number is 1.

```
config system global
    set dnsproxy-worker-count <integer>
end
```

### DNS protocols

The following DNS protocols can be enabled:

- `cleartext`: Enable clear text DNS over port 53 (default).

- `dot`: Enable DNS over TLS.

- `doh`: Enable DNS over HTTPS.

For more information, see DNS over TLS and HTTPS on page 439.

### cert-verify

Verify the server certificate when using DNS over TLS or DNS over HTTPS (`protocol dot` or `doh`). This option is enabled by default (`enable`) to preserve existing behavior. It is only applicable when the DNS protocol is set to `dot` or `doh`; it has no effect with `cleartext`. Disable it only in environments where the certificate cannot be validated, for example a server using a self-signed certificate. Disabling certificate verification exposes DNS traffic to man-in-the-middle attacks.

<!-- page 407 -->

### cache-notfound-responses

When enabled, any DNS requests that are returned with `NOT FOUND` can be stored in the cache. The DNS server is not asked to resolve the host name for `NOT FOUND` entries. By default, this option is disabled.

### dns-cache-limit

Set the number of DNS entries that are stored in the cache (0 to 4294967295, default = 5000). Entries that remain in the cache provide a quicker response to requests than going out to the Internet to get the same information.

### dns-cache-ttl

The duration that the DNS cache retains information, in seconds (60 to 86400 (1 day), default = 1800).

### fqdn-cache-ttl

FQDN cache time to live (TTL), in seconds (0 - 86400, default = 0).

This is the amount of time an FQDN's address record can live if not refreshed. This setting applies globally, across all VDOMs, to FQDNs that have unspecified firewall address `cache-ttl` settings. If the `cache-ttl` value is configured for an FQDN address, it will supersede the `fqdn-cache-ttl` setting for that address.

For example, configure the FQDN cache TTL on the global VDOM:

```
config system dns
    set fqdn-cache-ttl 2000
end
# diagnose test application dnsproxy 6
...
vfid=0 name=test.bb.com ver=IPv4 wait_list=0 timer=985 min_ttl=1000 cache_ttl=2000 slot=-1 num=1
wildcard=0
         1.1.1.1 (ttl=1000:991:1991)
vfid=0 name=*.google.com ver=IPv4 wait_list=0 timer=0 min_ttl=0 cache_ttl=2000 slot=-1 num=0
wildcard=
...
```

Change the cache TTL in a VDOM for a specific address:

```
config firewall address
    edit "test.bb.com"
        set cache-ttl 1000
    next
end
# sudo global diagnose test application dnsproxy 6
...
vfid=0 name=test.bb.com ver=IPv4 wait_list=0 timer=864 min_ttl=1000 cache_ttl=1000 slot=-1 num=1
wildcard=0
1.1.1.1 (ttl=1000:870:1870)
vfid=0 name=*.google.com ver=IPv4 wait_list=0 timer=0 min_ttl=0 cache_ttl=2000 slot=-1 num=0
wildcard=1
...
```

<!-- page 408 -->
### fqdn-min-refresh

FQDN cache minimum refresh time, in seconds (10 - 3600, default = 60).

An FQDN normally requeries for updates according to the lowest TTL interval returned from all the DNS records in a DNS response. The FortiGate has a default minimum refresh interval of 60 seconds; if a TTL interval is shorter than 60 seconds, it still requires a minimum of 60 seconds for the FortiGate to requery for new addresses. The `fqdn-min-refresh` setting changes the interval. The settings could be shortened if there are FQDNs that require fast resolutions based on a short TTL interval.

For example, if `fqdn_min_refresh` is unspecified:

```
# diagnose test application dnsproxy 3
worker idx: 0
...
FQDN: min_refresh=60 max_refresh=3600
...
# diagnose test application dnsproxy 6
worker idx: 0
vfid=0 name=aa.com ver=IPv4 wait_list=0 timer=28 min_ttl=20 cache_ttl=0 slot=-1 num=1 wildcard=0
         23.202.195.114 (ttl=20:0:0)
```

The `min_refresh` is the default value of 60 seconds. Although the `min_ttl` (TTL returned) value is shorter, the FortiGate only requeries for updates based on the `min_refresh` value. the `timer` value is the countdown until the next refresh is triggered. The FortiGate triggers a refresh slightly earlier than the larger of the `min_refresh` or `min_ttl` value.

If `fqdn_min_refresh` is configured:

```
config system dns
    set fqdn-min-refresh 20
end
# diagnose test application dnsproxy 3
worker idx: 0
...
FQDN: min_refresh=20 max_refresh=3600
...
# diagnose test application dnsproxy 6
worker idx: 0
vfid=0 name=aa.com ver=IPv4 wait_list=0 timer=8 min_ttl=20 cache_ttl=0 slot=-1 num=1 wildcard=0
         23.202.195.114 (ttl=20:14:14)
```

<!-- page 409 -->
This setting can be used in combination with `fqdn-cache-ttl` and `cache-ttl` to send more frequent queries and store more resolved addresses in cache. This is useful in scenarios where the FQDN has many resolutions and changes very frequently.

### fqdn-max-refresh

FQDN cache maximum refresh time, in seconds (3600 - 86400, default = 3600).

The `fqdn-max-refresh` setting is used to control the global upper limit of the FQDN refresh timer. FQDN entries with a TTL interval that is longer than the `fqdn-max-refresh` value will have their refresh timer reduced to this upper limit. This allows the FortiGate to dictate the upper limit in querying for DNS updates for its FQDN addresses.

### VDOM DNS

When the FortiGate is in multi-vdom mode, DNS is handled by the management VDOM. However in some cases, administrators may want to configure custom DNS settings on a non-management VDOM. For example, in a multi-tenant scenario, each VDOM might be occupied by a different tenant, and each tenant might require its own DNS server. For more information on VDOM DNS, see Interfaces in non-management VDOMs as the source IP address of the DNS conditional forwarding server on page 448.

**To configure a custom VDOM within a non-management VDOM:**

```
config vdom
    edit <vdom>
        config system vdom-dns
            set vdom-dns enable
            set primary <primary_DNS>
            set secondary <secondary_DNS>
            set protocol {cleartext dot doh}
            set cert-verify {enable | disable}
            set ip6-primary <primary_IPv6_DNS>
            set ip6-secondary <secondary_IPv6_DNS>
            set source-ip <IP_address>
            set interface-select-method {auto | sdwan | specify}
        end
    next
end
```

### Source IP interface

Use the `source-ip-interface` option to synchronize the DNS setting across a cluster.

In this example, a private DNS is used. Port2 is configured with an IP address, and the private DNS is configured to use the IP address for port2 as its source IP address.

<!-- page 410 -->

**To set the source IP interface for a private DNS:**

**1.** Configure port2 with an IP address. You can either specify an IP address or configure the interface to receive an IP address from a DHCP server. Example fixed IP address configuration:

```
config system interface
    edit "port2"
        set vdom "vdom1"
        set ip 10.1.100.1 255.255.255.0
        set allowaccess ping https ssh snmp http telnet
        set type physical
        set snmp-index 4
        set secondary-IP enable
    next
end
```

Example DHCP configuration:

```
config system interface
     edit "port2"
         set mode dhcp
     next
end
```

**2.** Configure port2 as the source IP interface for DNS:

```
config system dns
    set primary 172.17.254.148
    set secondary 172.17.254.151
    set source-ip-interface "port2"
end
```

**3.** Sniff port2:

```
# diagnose sniffer packet port2 ""
....
3.336987 10.1.100.1.2264 -> 172.17.254.148.53: udp 43
```

## DNS domain list

You can configure up to eight domains in the DNS settings using the GUI or the CLI.

When a FortiGate requests a URL that does not include an FQDN, FortiOS resolves the URL by traversing through the DNS domain list and performing a query for each domain until the first match is found.

By default, FortiGates use FortiGuard's DNS servers:

- Primary: 96.45.45.45

- Secondary: 96.45.46.46

You can also customize the DNS timeout time and the number of retry attempts.

<!-- page 411 -->

**To configure a DNS domain list in the GUI:**

**1.** Go to *Network > DNS*. **2.** Set *DNS Servers* to *Specify*. **3.** Configure the primary and secondary DNS servers as needed. **4.** In the *Local Domain Name* field, enter the first domain (`sample.com` in this example). **5.** Click the *+* to add more domains (`example.com` and `domainname.com` in this example). You can enter up to eight domains. **6.** Configure additional DNS protocol and IPv6 settings as needed.

**7.** Click *Apply*.

**To configure a DNS domain list in the CLI:**

```
config system dns
    set primary 96.45.45.45
    set secondary 96.45.46.46
    set domain "sample.com" "example.com" "domainname.com"
end
```

### Verify the DNS configuration

In the following example, the local DNS server has the entry for *host1* mapped to the FQDN of *host1.sample.com*, and the entry for *host2* is mapped to the FQDN of *host2.example.com*.

**To verify that the DNS domain list is configured:**

**1.** Open the FortiGate CLI. **2.** Enter `execute ping host1`. The system returns the following response:

```
PING host1.sample.com (1.1.1.1): 56 data bytes
```

<!-- page 412 -->
As the request does not include an FQDN, FortiOS traverses the configured DNS domain list to find a match. Because *host1* is mapped to the *host1.sample.com*, FortiOS resolves *host1* to *sample.com*, the first entry in the domain list. **3.** Enter `execute ping host2`. The system returns the following response:

```
PING host2.example.com (2.2.2.2): 56 data bytes
```

FortiOS traverses the domain list to find a match. It first queries sample.com, the first entry in the domain list, but does not find a match. It then queries the second entry in the domain list, example.com. Because *host2* is mapped to the FQDN of *host2.example.com*, FortiOS resolves *host2* to *example.com*.

### DNS timeout and retry settings

The DNS timeout and retry settings can be customized using the CLI.

```
config system dns
    set timeout <integer>
    set retry <integer>
end
```

| `timeout <integer>` | The DNS query timeout interval, in seconds (1 - 10, default = 5). |
|---|---|
| `retry <integer>` | The number of times to retry the DNS query (0 - 5, default - 2). |

## FortiGate DNS server

You can create local DNS servers for your network. Depending on your requirements, you can either manually maintain your entries (primary DNS server), or use it to refer to an outside source (secondary DNS server).

A local, primary DNS server requires that you to manually add all URL and IP address combinations. Using a primary DNS server for local services can minimize inbound and outbound traffic, and access time. Making it authoritative is not recommended, because IP addresses can change, and maintaining the list can become labor intensive.

A secondary DNS server refers to an alternate source to obtain URL and IP address combinations. This is useful when there is a primary DNS server where the entry list is maintained.

FortiGate as a DNS server also supports TLS and HTTPS connections to a DNS client. See DNS over TLS and HTTPS on page 439 for details.

DNS over QUIC (DoQ) and DNS over HTTP3 (DoH3) are supported in proxy mode inspection for transparent and local-in explicit modes. See DNS over QUIC and DNS over HTTP3 for transparent and local-in DNS modes on page 2737 for details.

See Basic DNS server configuration example on page 417 for a sample configuration.

By default, DNS server options are not available in the FortiGate GUI.

<!-- page 413 -->

**To enable DNS server options in the GUI:**

**1.** Go to *System > Feature Visibility*. **2.** Enable *DNS Database* in the *Additional Features* section. **3.** Click *Apply*.

**To configure the FortiGate as a DNS server in the GUI:**

**1.** Go to *Network > DNS Servers*. **2.** Enable DNS services on an interface: **a.** In the *DNS Service on Interface* table, click *Create New*. **b.** Configure the following:

| **Field** | **Description** |
|---|---|
| Interface | Select the interface to enable DNS service on. |
| Mode | Set the DNS server mode: • *Recursive*: The system first checks for the requested record in the shadow DNS database. If the record is not found locally, the query is then forwarded to the system’s DNS server for further lookup. This mode ensures a comprehensive search for the requested record, utilizing both local and system DNS resources. • *Non-Recursive*: Search is restricted to the Public DNS database only. If the requested record is not found, the query will not be forwarded to the system’s DNS server. This mode is useful when you need to limit queries strictly to local resources. • *Forward to System DNS*: The local DNS database is bypassed and all queries are forwarded directly to the system’s DNS server. This is beneficial when you need to rely solely on system-level DNS resources for resolving queries. • *Resolver*: As a resolver, the FortiGate can directly interact with root name servers, TLD name servers, and finally authoritative name servers to resolve DNS queries. The FortiGate will iterate through these DNS servers to get the final IP address for the FQDN, as opposed to forwarding the request to external resolvers in forwarder mode for example. Clients can then use the FortiGate as their DNS server to perform DNS resolution. See FortiGate as a recursive DNS resolver on page 420 for more information. |
| DNS Filter | Apply a DNS filter profile to DNS server. This option is not available when *Mode* is *Non-Recursive*. See Applying DNS filter to FortiGate DNS server on page 2732 for more information. |
| DNS over HTTPS | Enable DNS over HTTPS (DoH). DoH is a method of performing DNS resolution over a secure HTTPS connection. See DNS over TLS and HTTPS on page 439 for more information |
| **Field** | **Description** |
| DNS over HTTP3 | Enable DNS over HTTP3 (DoH3). DoH3 is a method of performing DNS resolution over an HTTP3 connection. See DNS over QUIC and DNS over HTTP3 for transparent and local-in DNS modes on page 2737 for more information |
| DNS over QUIC | Enable DNS over QUIC (DoQ). DoQ is a method of performing DNS resolution over a QUICK UDP Internet Connection (QUIC) connection. See DNS over QUIC and DNS over HTTP3 for transparent and local-in DNS modes on page 2737 for more information |

<!-- page 414 -->

In 8.0.0 and later, the TLS certificate used by FortiGate for encrypted DNS services is taken from the `ssl-cert` setting in the `config system dns-server` command. If no certificate is configured in `system dns-server` then the FortiGate automatically falls back to the `ssl-cert` setting in the `config web-proxy global` command.

**c.** Click *OK*. **3.** Build the DNS database: **a.** In the *DNS Database* table, click *Create New*. **b.** Configure the following:

| **Field** | **Description** |
|---|---|
| Type | Select the zone type: • *Primary*: The primary DNS zone, to manage entries directly. • *Secondary*: The secondary DNS zone, to import entries from other DNS zones. The purpose of a secondary DNS zone is to provide redundancy and load balancing. If the primary DNS server fails, the secondary DNS server can continue to resolve queries for the domain. |
| View | Select the zone view: • *Shadow*: This type of DNS zone is designed for both internal and external clients, allowing them to resolve DNS queries with the recursive DNS server on FortiGate. It creates a shadow of your public DNS records within your private network. • *Public*: This type of DNS zone is intended to serve external clients only, allowing them to resolve DNS queries with the non- recursive DNS server on FortiGate. It contains records that map the domain names of your publicly accessible services to their respective IP addresses. These records are propagated across the internet, allowing anyone in the world to find and connect to your services. • *Proxy*: This special type of shadow DNS zone is specifically designed for explicit proxy. It allows the explicit proxy to perform DNS lookups using a local database, providing faster and more efficient resolution of domain names. Internal users can |
| **Field** | **Description** |
|  | experience improved performance and reduced latency when accessing websites and online services through the explicit proxy. |
| DNS Zone | The name of the DNS zone. |
| Domain Name | The domain name. |
| Hostname of Primary DNS | The domain name of the default DNS server for this zone. This option is only available when *Type* is *Primary*. |
| IP of Primary | The IP address of the primary DNS server. This option is only available when *Type* is *Secondary*. |
| Contact Email Address | The email address of the administrator for this zone. You can specify only the username, such as admin, or the full email address, such as admin@test.com. When using only a username, the domain of the email is the zone. This option is only available when *Type* is *Primary*. |
| TTL | The default time-to-live value for the entries of this DNS zone. This option is only available when *Type* is *Primary*. |
| Authoritative | Enabling *Authoritative* makes this server is the primary and sole source of information for this specific DNS zone. It prevents the FortiGate from seeking DNS records further upstream. Enabling authoritative is not recommended. |
| DNS Forwarder | A DNS forwarder routes DNS queries to specific servers based on the domain name. Specify one or two DNS zone forwarder IP addresses. Use the CLI to add more than two DNS forwarder addresses. |

<!-- page 415 -->

**c.** Add DNS entries: **i.** In the *DNS Entries* table, click *Create New*. **ii.** Configure the following:

| **Field** | **Description** |
|---|---|
| Type | The resource record type. The availability of the subsequent settings vary depending on the selected type. • *Address (A)*: This is the host type. It maps a hostname to an IPv4 address in the DNS system, allowing a browser or other client to access a server using its domain name. • *Name Server (NS)*: This is the name server type. It indicates which DNS server is authoritative for that domain • *Canonical Name (CNAME)*: This is the canonical name type. It’s used to alias one name to another. • *Mail Exchange (MX)*: This is the mail exchange type. It routes email to a specified mail server based on the information in the record. |
| **Field** | **Description** |
|  | • *IPv6 Address (AAAA)*: This is the IPv6 host type. Similar to the *A* record, but it maps a hostname to an IPv6 address. • *IPv4 Pointer (PTR)*: This is the pointer type for IPv4. It provides a mapping of the IP address to a hostname, essentially the reverse of what an *A* record does. • *IPv6 Pointer (PTR)*: This is the pointer type for IPv6. It functions similarly to the IPv4 PTR record, but for IPv6 addresses. |
| Hostname | The name of the host. |
| TTL | The time-to-live for this entry. |
| Status | Enable or disable the entry. |

<!-- page 416 -->

**iii.** Click *OK*. **d.** Click *OK*.

**To configure the FortiGate as a DNS server in the CLI:**

**1.** Configure DNS servers:

```
config system dns-server
    edit <name>
        set dnsfilter-profile {string}
        set doh {enable | disable}
        set doh3 {enable | disable}
        set doq {enable | disable}
        set mode {recursive | non-recursive | forward-only | resolver}
        set ssl-cert <certificate_name>
    next
end
```

See config system dns-server in the CLI reference for a comprehensive list of commands. **2.** Configure DNS database:

```
config system dns-database
    edit <name>
        set authoritative {enable | disable}
        set contact {string}
        set domain {string}
        set forwarder {user}
        set primary-name {string}
        set ttl {integer}
        set type {primary | secondary}
        set view {shadow | public | shadow-ztna | proxy}
        config dns-entry
            edit <id>
                set status {enable | disable}
                set type {A | NS | CNAME | MX | AAAA | PTR | PTR_V6}
                set ttl {integer}
                set ip {ipv4-address-any}
                set ipv6 {ipv6-address}
                set hostname {string}
                set canonical-name {string}
            next
        end
    next
end
```

<!-- page 417 -->
See config system dns-database in the CLI reference for a comprehensive list of commands.

### Basic DNS server configuration example

This section describes how to create a non-authoritative primary DNS server. The interface mode is recursive so that, if the request cannot be fulfilled, the external DNS servers will be queried.

In this example, the Local site is configured as a non-authoritative primary DNS server.

**To configure FortiGate as a primary DNS server in the GUI:**

**1.** Go to *Network > DNS Servers*. **2.** In the *DNS Database* table, click *Create New*. **3.** Set *Type* to *Primary*. **4.** Set *View* to *Shadow*. The *View* setting controls the accessibility of the DNS server. If you select *Public*, external users can access or use the DNS server. If you select *Shadow*, only internal users can use it. **5.** Enter a *DNS Zone*, for example, *WebServer*. **6.** Enter the *Domain Name* of the zone, for example, *example.com*. **7.** Enter the *Hostname* of the DNS server, for example, *corporate*. **8.** Enter the *Contact Email Address* for the administrator, for example, *admin@example.com*. **9.** Disable *Authoritative*.

<!-- page 418 -->

**10.** Add DNS entries: **a.** In the *DNS Entries* table, click *Create New*. **b.** Select a *Type*, for example *Address (A)*. **c.** Set the *Hostname*, for example *web*.

**d.** Configure the remaining settings as needed. The options might vary depending on the selected *Type*. **e.** Click *OK*. **11.** Add more DNS entries as needed. **12.** Click *OK*. **13.** Enable DNS services on an interface: **a.** Go to *Network > DNS Servers*. **b.** In the *DNS Service on Interface* table, click *Create New*. **c.** Select the *Interface* for the DNS server, such as *port1*. **d.** Set the *Mode* to *Recursive*.

<!-- page 419 -->

**e.** Click *OK*.

**To configure FortiGate as a primary DNS server in the CLI:**

```
config system dns-database
    edit WebServer
        set domain example.com
        set type primary
        set view shadow
        set ttl 86400
        set primary-name corporate
        set contact admin@example.com
        set authoritative disable
        config dns-entry
            edit 1
                set status enable
                set hostname web
                set type A
                set ip 172.16.200.254
            next
        end
    next
end
config system dns-server
    edit port1
        set mode recursive
    next
end
```

**To verify the configuration:**

**1.** Send a DNS query for a DNS entry configured locally on the Local site FortiGate:

```
C:\Users\demo>nslookup office.microsoft.com
Server:
         Unknown
Address:
          172.16.200.1
Non-authoritative answer:
Name:
          web.example.com
Address:
          172.16.200.254
```

The query is resolved to the IP address configured in the shadow DNS database on the Local site FortiGate.

<!-- page 420 -->

**2.** Send a DNS query for a domain that is not configured on the Local site FortiGate:

```
C:\Users\demo>nslookup facebook.com
Server:
         Unknown
Address:
          172.16.200.1
Non-authoritative answer:
Name:
         facebook.com
Addresses:
            157.240.22.35
```

The query is resolved by the central DNS server.

### FortiGate as a recursive DNS resolver

FortiOS supports being configured as a recursive DNS resolver. As a resolver, the FortiGate can directly interact with root name servers, Top-Level Domain (TLD) name servers, and finally authoritative name servers to resolve DNS queries. The FortiGate will iterate through these DNS servers to get the final IP address for the FQDN, as opposed to forwarding the request to external resolvers in forwarder mode for example. This can avoid hitting limitations from external resolvers which may limit the number of queries per second. Finally, clients can then use the FortiGate as their DNS server to perform DNS resolution.

**To configure the recursive resolver mode in the CLI:**

```
config system dns-server
    edit <DNS server name>
        set mode resolver
    next
end
```

**To configure recursive resolver mode in the GUI:**

**1.** Go to *Network > DNS Servers*. **2.** Under *DNS Service on Interface*, click *Create New*. **3.** Select the *Interface* to listen to DNS queries. **4.** Set the *Mode* to *Resolver*. **5.** Click *OK*.

Furthermore, FortiOS also adds support for prioritizing root name servers. By default, a list of 13 public root name servers are known to the FortiGate. These DNS servers can be viewed with `diagnose test application` `dnsproxy 19`.

Prioritized root name servers will be highlighted among the total list of root servers. Prioritized (highlighted) root servers will be queried in round robin fashion. Default (non-highlighted) root servers will only be queried if there are no prioritized root servers.

You may configure root servers from the list of 13 default servers, or you can configure your own custom root name server. Any custom root name servers you configure will be defined with an auto-generated name.

The root name servers can be prioritized and configured with the following:

```
config system dns
    set primary <class IP address>
    set root-servers <DNS root name server IP address>
end
```

<!-- page 421 -->
At most, two root-servers can be configured.

### Example 1

In the following example, we will configure the FortiGate’s WAN interface (port3) in resolver mode and configure 1 DNS entry to return results for override.fortinet.com in the fortinet.com domain.

**To configure the FortiGate as DNS resolver in the GUI:**

**1.** Go to *Network > DNS Servers*. **2.** Under *DNS Service on Interface*, click *Create New*. **3.** For *Interface*, select *WAN (port3)*. **4.** For *Mode*, select *Resolver*. **5.** Click *OK*. **6.** Under *DNS Database*, click *Create New* and configure the following:

| **Type** | Primary |
|---|---|
| **View** | Shadow |
| **DNS Zone** | fortinet |
| **Domain Name** | fortinet.com |
| **Authoritative** | Disable |

**a.** Under *DNS Entries*, click *Create New* and configure the following:

| **Type** | Address (A) |
|---|---|
| **Hostname** | override |
| **IP Address** | 10.88.0.30 |

**b.** Click *OK*. **7.** Click *OK*.

**To configure the FortiGate as DNS resolver in the CLI:**

```
config system dns-server
    edit "port3"
        set mode resolver
    next
end
config system dns-database
    edit "fortinet"
        set domain "fortinet.com"
        set authoritative disable
        config dns-entry
            edit 1
                set hostname "override"
                set ip 10.88.0.30
            next
        end
    next
end
```

<!-- page 422 -->
**To verify:**

**1.** On the FortiGate, enable dnsproxy debugs:

```
# diagnose debug application dnsproxy -1
# diagnose debug enable
```

**2.** From a client, use dig to issue a lookup for override.fortinet.com.

```
>dig @10.0.3.254 override.fortinet.com
; <<>> DiG 9.16.23 <<>> @10.0.3.254 override.fortinet.com
; (1 server found)
;; global options: +cmd
;; Got answer:
;; ->>HEADER<<- opcode: QUERY, status: NOERROR, id: 53910
;; flags: qr rd ra ad; QUERY: 1, ANSWER: 1, AUTHORITY: 0, ADDITIONAL: 0
;; QUESTION SECTION:
;override.fortinet.com.
                                IN
                                        A
;; ANSWER SECTION:
override.fortinet.com.
                        86400
                                IN
                                        A
                                                10.88.0.30
;; Query time: 73 msec
;; SERVER: 10.0.3.254#53(10.0.3.254)
;; WHEN: Tue Jul 23 17:19:47 Pacific Daylight Time 2024
;; MSG SIZE
             rcvd: 55
```

**3.** From the FortiGate debugs, observe the results are found locally.

```
FortiGate-VM64-KVM # [worker 0] batch_on_read()-3563
[worker 0] udp_receive_request()-3219: vfid=0, vrf=0, intf=5, len=62, alen=16,
10.0.3.2:51485=>10.0.3.254:53
[worker 0] handle_dns_request()-2497: vfid=0 real_vfid=0 id=0xd296 req_type=3
name=override.fortinet.com qtype=1
[worker 0] dns_nat64_ptr_lookup()-272
[worker 0] dns_nat64_update_request()-305
[worker 0] dns_local_lookup_common()-2578: vfid=0, real_vfid=0, view=2,
qname=override.fortinet.com, qtype=1, qclass=1, offset=39, map#=3 max_sz=512
[worker 0] dns_lookup_aa_zone()-627: vfid=0, fqdn=override.fortinet.com
[worker 0] dns_local_lookup_common()-2630: found zone=fortinet domain=fortinet.com
[worker 0] dnsentry_search()-507: domain=fortinet.com, name=override.fortinet.com, type=1
[worker 0] dnsentry_lookup()-431: domain=fortinet.com, name=override.fortinet.com, type=1
[worker 0] dnsentry_lookup()-441: found entry=override.fortinet.com
…
[worker 0] dns_send_response()-1626: domain=override.fortinet.com reslen=55
```

<!-- page 423 -->
**4.** From the client, use dig to issue a lookup for www.fortinet.com.

```
C:\Users\tsmith.FORTIAD>dig @10.0.3.254 www.fortinet.com
; <<>> DiG 9.16.23 <<>> @10.0.3.254 www.fortinet.com
; (1 server found)
;; global options: +cmd
;; Got answer:
;; ->>HEADER<<- opcode: QUERY, status: NOERROR, id: 24497
;; flags: qr rd ra ad; QUERY: 1, ANSWER: 3, AUTHORITY: 0, ADDITIONAL: 0
;; QUESTION SECTION:
;www.fortinet.com.
                                IN
                                        A
;; ANSWER SECTION:
www.fortinet.com.
                        60
                                IN
                                        CNAME
                                                fortinet.96983.fortiwebcloud.net.
fortinet.96983.fortiwebcloud.net. 60 IN CNAME
                                                ipv6.lb-2.us-west-1.aws.waas-online.net.
ipv6.lb-2.us-west-1.aws.waas-online.net. 60 IN A 54.177.212.176
;; Query time: 226 msec
;; SERVER: 10.0.3.254#53(10.0.3.254)
;; WHEN: Tue Jul 23 17:11:04 Pacific Daylight Time 2024
;; MSG SIZE
             rcvd: 146
```

**5.** From the FortiGate debugs, observe the FortiGate makes the resolver query to each DNS name server directly to resolve the address.

```
FortiGate-VM64-KVM # [worker 0] dns_query_check_timeout()-623: jiffies=60824828
[worker 0] batch_on_read()-3563
[worker 0] udp_receive_request()-3219: vfid=0, vrf=0, intf=5, len=57, alen=16,
10.0.3.2:52979=>10.0.3.254:53
[worker 0] handle_dns_request()-2497: vfid=0 real_vfid=0 id=0x5fb1 req_type=3
name=www.fortinet.com qtype=1
[worker 0] dns_nat64_ptr_lookup()-272
[worker 0] dns_nat64_update_request()-305
[worker 0] dns_local_lookup_common()-2578: vfid=0, real_vfid=0, view=2,
qname=www.fortinet.com, qtype=1, qclass=1, offset=34, map#=3
 max_sz=512
[worker 0] dns_lookup_aa_zone()-627: vfid=0, fqdn=www.fortinet.com
[worker 0] dns_local_lookup_common()-2630: found zone=fortinet domain=fortinet.com
[worker 0] dnsentry_search()-507: domain=fortinet.com, name=www.fortinet.com, type=1
[worker 0] dnsentry_lookup()-431: domain=fortinet.com, name=www.fortinet.com, type=1
[worker 0] dnsentry_lookup()-431: domain=fortinet.com, name=www.fortinet.com, type=5
[worker 0] dns_send_resol_request()-1322: orig id: 0x5fb1 local id: 0x5fb1
domain=www.fortinet.com
[worker 0] resolver_check_slist()-392: id=0x5fb1 domain=www.fortinet.com zone=fortinet.com
ns=ns3.fortinet.com:208.91.113.63
…
[worker 0] dns_send_resol_request()-1322: orig id: 0xa2d9 local id: 0xa2d9
domain=fortinet.96983.fortiwebcloud.net
[worker 0] resolver_check_slist()-392: id=0xa2d9 domain=fortinet.96983.fortiwebcloud.net
zone=fortiwebcloud.net ns=ns-111.awsdns-13.
com:205.251.192.111
…
[worker 0] dns_send_resol_request()-1322: orig id: 0x8850 local id: 0x8850 domain=ipv6.lb-
2.us-west-1.aws.waas-online.net
[worker 0] resolver_check_slist()-392: id=0x8850 domain=ipv6.lb-2.us-west-1.aws.waas-
online.net zone=waas-online.net ns=ns-131.awsdn
s-16.com:205.251.192.131
…
[worker 0] __udp_receive_response()-3419: vd-0: len=210, addr=205.251.192.131:53, rating=0
[worker 0] dns_query_handle_response()-2762: vfid=0 real_vfid=0 vrf=0 id=0x8850
domain=ipv6.lb-2.us-west-1.aws.waas-online.net pktle
n=210
…
[worker 0] dns_send_response()-1626: domain=www.fortinet.com reslen=146
```

<!-- page 424 -->
**6.** From the FortiGate, change the DNS server setting for WAN (port3) to recursive mode. **7.** Restart the dnsproxy:

```
# diagnose test application dnsproxy 99
```

**8.** From the client, use dig to issue a lookup for www.fortinet.com again **9.** From the FortiGate debugs, observe the FortiGate now forwards the query to a resolver instead of resolving the query itself.

```
  FortiGate-VM64-KVM # [worker 0] batch_on_read()-3563
  [worker 0] udp_receive_request()-3219: vfid=0, vrf=0, intf=5, len=57, alen=16,
  10.0.3.2:64510=>10.0.3.254:53
  [worker 0] handle_dns_request()-2497: vfid=0 real_vfid=0 id=0x1acc req_type=3
  name=www.fortinet.com qtype=1
  [worker 0] dns_nat64_ptr_lookup()-272
  [worker 0] dns_nat64_update_request()-305
  [worker 0] dns_local_lookup_common()-2578: vfid=0, real_vfid=0, view=2,
  qname=www.fortinet.com, qtype=1, qclass=1, offset=34, map#=3 max_sz=512
  [worker 0] dns_lookup_aa_zone()-627: vfid=0, fqdn=www.fortinet.com
  [worker 0] dns_local_lookup_common()-2630: found zone=fortinet domain=fortinet.com
  [worker 0] dnsentry_search()-507: domain=fortinet.com, name=www.fortinet.com, type=1
  [worker 0] dnsentry_lookup()-431: domain=fortinet.com, name=www.fortinet.com, type=1
  [worker 0] dnsentry_lookup()-431: domain=fortinet.com, name=www.fortinet.com, type=5
  [worker 0] dns_send_resol_request()-1322: orig id: 0x1acc local id: 0x1acc
  domain=www.fortinet.com
  [worker 0] dns_find_best_server()-653: found server: 208.91.112.52 (vfid=0 vrf=0)
  [worker 0] dns_udp_forward_request()-1064: vdom=root req_type=3 domain=www.fortinet.com oif=0
  [worker 0] dns_udp_forward_request()-1185: Send 57B to [208.91.112.52]:53 via fd=18 request:1
  [worker 0] batch_on_read()-3563
  [worker 0] __udp_receive_response()-3419: vd-0: len=157, addr=208.91.112.52:53, rating=0
  [worker 0] dns_query_handle_response()-2762: vfid=0 real_vfid=0 vrf=0 id=0x1acc
  domain=www.fortinet.com pktlen=157
  [worker 0] dns_query_save_response()-2734: domain=www.fortinet.com pktlen=157
…
[worker 0] dns_send_response()-1626: domain=www.fortinet.com reslen=157
```

<!-- page 425 -->
### Example 2

In the following example, the root name servers that should be prioritized will be defined, and the DNS server will be highlighted from the list root name servers.

**To define the root name servers:**

**1.** Define the root name servers to prioritize:

```
config system dns
    set primary 8.8.8.8
    set root-servers "199.7.83.42" "192.33.4.12"
end
```

**2.** Display the DNS server for the root name servers:

```
# diagnose test application dnsproxy 19
worker idx: 0
name=. label_count=0 ns_count=13
    ns=a.root-servers.net A=198.41.0.4 use=1
    ns=b.root-servers.net A=199.9.14.201 use=1
    *ns=c.root-servers.net A=192.33.4.12 use=1
    ns=d.root-servers.net A=199.7.91.13 use=1
    ns=e.root-servers.net A=192.203.230.10 use=1
    ns=f.root-servers.net A=192.5.5.241 use=1
    ns=g.root-servers.net A=192.112.36.4 use=1
    ns=h.root-servers.net A=198.97.190.53 use=1
    ns=i.root-servers.net A=192.36.148.17 use=1
    ns=j.root-servers.net A=192.58.128.30 use=1
    ns=k.root-servers.net A=193.0.14.129 use=1
    *ns=l.root-servers.net A=199.7.83.42 use=1
    ns=m.root-servers.net A=202.12.27.33 use=1
```

### Example 3

In the following example, the user configures a custom root server which will be added to the root zone cache. The name of the new user-defined root server will be auto-generated.

**To configure a specific root name server:**

**1.** Configure the user-defined root name server:

```
config system dns
    set primary 8.8.8.8
    set root-servers "172.16.200.55"
end
```

**2.** Display the DNS server for the user-defined root name server:

<!-- page 426 -->

```
# diagnose test application dnsproxy 19
worker idx: 0
name=. label_count=0 ns_count=14
    ns=a.root-servers.net A=198.41.0.4 use=1
    ns=b.root-servers.net A=199.9.14.201 use=1
    ns=c.root-servers.net A=192.33.4.12 use=1
    ns=d.root-servers.net A=199.7.91.13 use=1
    ns=e.root-servers.net A=192.203.230.10 use=1
    ns=f.root-servers.net A=192.5.5.241 use=1
    ns=g.root-servers.net A=192.112.36.4 use=1
    ns=h.root-servers.net A=198.97.190.53 use=1
    ns=i.root-servers.net A=192.36.148.17 use=1
    ns=j.root-servers.net A=192.58.128.30 use=1
    ns=k.root-servers.net A=193.0.14.129 use=1
    ns=l.root-servers.net A=199.7.83.42 use=1
    ns=m.root-servers.net A=202.12.27.33 use=1
    *ns=a.user-root-servers.fgt A=172.16.200.55 use=1
```

### Implement the interface name as the source IP address in RADIUS, LDAP, and DNS configurations

To account for dynamic IP address changes, such as those governed by SD-WAN rules, interface names can be used to define the source IP addresses in RADIUS, LDAP, and DNS configurations using the `source-ip-interface` command. The interface's current IP address will be used as the source IP address in the configuration; enhancing network flexibility and resolving potential connectivity issues. See RADIUS servers on page 3967and LDAP servers on page 3949 for more information.

The following examples demonstrate configuring the interface name as the source IP address in RADIUS and LDAP servers, and local DNS databases, respectively. The server configuration on the FortiGate will need to have a source IP address included. This source IP address can be any interface, including the IP address of a loopback interface.

### Example 1: RADIUS server

In this example, the loopback interface is used as the source IP address and the interface method is set to `specify`.

**To configure the interface name as the source IP address in a RADIUS server:**

**1.** Configure the loopback interface:

```
config system interface
    edit "loop1"
        set vdom "vdom1"
        set ip 10.1.10.9 255.255.255.0
        set allowaccess ping
        set type loopback
    next
end
```

<!-- page 427 -->
**2.** Configure the RADIUS user object:

```
config user radius
    edit "radius-142"
        set server "10.1.100.142"
        set secret XXXXXX
        set source-ip-interface "loop1"
        set interface-select-method specify
        set interface "testvlink1"
    next
end
```

**3.** Test the basic communication: **a.** Perform a local credential check with a known user and password:

```
# diagnose test authserver radius radius-142 pap test1 test1
authenticate 'test1' against 'pap' succeeded, server=primary assigned_rad_session_
id=105510201667592 session_timeout=3600 secs idle_timeout=300 secs!
Group membership(s) - group1
```

**b.** Perform a sniffer check in a separate SSH session to verify that the source IP address contains the expected IP address of the loop interface:

```
# diagnose sniffer packet any 'host 10.1.100.142 and port 1812' 4
interfaces=[any]
filters=[host 10.1.100.142 and port 1812]
5.144791 testvlink1 out 10.1.10.9.17437 -> 10.1.100.142.1812: udp 110
5.144794 testvlink0 in 10.1.10.9.17437 -> 10.1.100.142.1812: udp 110
5.144812 port2 out 10.1.10.9.17437 -> 10.1.100.142.1812: udp 110
5.149570 port2 in 10.1.100.142.1812 -> 10.1.10.9.17437: udp 169
5.149581 testvlink0 out 10.1.100.142.1812 -> 10.1.10.9.17437: udp 169
5.149583 testvlink1 in 10.1.100.142.1812 -> 10.1.10.9.17437: udp 169
```

### Example 2: LDAP server

In this example, a VDOM link is used as the source IP address and the interface method is set to `sdwan`.

**To configure the interface name as the source IP address in an LDAP server:**

**1.** Configure the VDOM link:

```
config system interface
    edit "testvlink1"
        set vdom "vdom1"
        set ip 10.12.1.10 255.255.255.0
        set allowaccess ping
        set type vdom-link
    next
end
```

**2.** Configure the LDAP user object:

<!-- page 428 -->

```
config user ldap
    edit "ldap-2"
        set server "172.18.60.214"
        set source-ip-interface "testvlink1"
        set cnid "cn"
        set dn "dc=qafsso,dc=com"
        set type regular
        set username "cn=Manager,dc=qafsso,dc=com"
        set password ENC XXXXXXXXXXXXXXXXXXX
        set interface-select-method sdwan
    next
end
```

**3.** Confirm in a packet capture that the correct IP address is used in the outgoing and incoming packets:

```
# diagnose sniffer packet any
                               'port 389' 4
interfaces=[any]
filters=[port 389]
11.356977 testvlink1 out 10.12.1.10.11742 -> 172.18.60.214.389: syn 1099805903
11.356979 testvlink0 in 10.12.1.10.11742 -> 172.18.60.214.389: syn 1099805903
11.357001 port1 out 172.16.200.9.11742 -> 172.18.60.214.389: syn 1099805903
11.357548 port1 in 172.18.60.214.389 -> 172.16.200.9.11742: syn 2083328609 ack 1099805904
11.357556 testvlink0 out 172.18.60.214.389 -> 10.12.1.10.11742: syn 2083328609 ack 1099805904
11.357558 testvlink1 in 172.18.60.214.389 -> 10.12.1.10.11742: syn 2083328609 ack 1099805904
11.357566 testvlink1 out 10.12.1.10.11742 -> 172.18.60.214.389: ack 2083328610
11.357564 testvlink0 in 10.12.1.10.11742 -> 172.18.60.214.389: ack 2083328610
11.357571 port1 out 172.16.200.9.11742 -> 172.18.60.214.389: ack 2083328610
```

### Example 3: DNS database

In this example, the system DNS database uses a customized DNS server and a loopback interface as the source IP address.

**To configure the interface name as the source IP address in a DNS database:**

**1.** Configure the loopback interface:

```
config system interface
    edit "loop"
        set vdom "root"
        set ip 10.3.10.9 255.255.255.0
        set allowaccess ping
        set type loopback
        set role lan
        set snmp-index 28
    next
end
```

**2.** Configure the DNS database:

<!-- page 429 -->

```
config system dns-database
    edit "1"
        set domain "fortinet-fsso.com"
        set authoritative disable
        set forwarder "10.1.100.150"
        set source-ip-interface "loop"
    next
end
```

**3.** Clear the DNS host cache and ping any FQDN in the DNS domain:

```
# execute ping login.fortinet-fsso.com
PING login.fortinet-fsso.com (10.1.100.5): 56 data bytes
64 bytes from 10.1.100.5: icmp_seq=0 ttl=255 time=0.1 ms
64 bytes from 10.1.100.5: icmp_seq=1 ttl=255 time=0.0 ms
64 bytes from 10.1.100.5: icmp_seq=2 ttl=255 time=0.0 ms
64 bytes from 10.1.100.5: icmp_seq=3 ttl=255 time=0.0 ms
64 bytes from 10.1.100.5: icmp_seq=4 ttl=255 time=0.0 ms
--- login.fortinet-fsso.com ping statistics ---
5 packets transmitted, 5 packets received, 0% packet loss
round-trip min/avg/max = 0.0/0.0/0.1 ms
```

**4.** Perform a sniffer check on the FortiGate to confirm that the loopback interface was used as the source IP address in a DNS query:

```
# diagnose sniffer packet any 'host 10.1.100.150 and port 53' 4
interfaces=[any]
filters=[host 10.1.100.150 and port 53]
91.180362 port2 out 10.3.10.9.1328 -> 10.1.100.150.53: udp 41
91.180733 port2 in 10.1.100.150.53 -> 10.3.10.9.1328: udp 57
468.753163 port2 out 10.3.10.9.3990 -> 10.1.100.150.53: udp 41
468.753533 port2 in 10.1.100.150.53 -> 10.3.10.9.3990: udp 57
523.470007 port2 out 10.3.10.9.3990 -> 10.1.100.150.53: udp 44
523.470017 port2 out 10.3.10.9.3990 -> 10.1.100.150.53: udp 45
523.470025 port2 out 10.3.10.9.3990 -> 10.1.100.150.53: udp 47
523.470350 port2 in 10.1.100.150.53 -> 10.3.10.9.3990: udp 60
523.470380 port2 in 10.1.100.150.53 -> 10.3.10.9.3990: udp 85
523.470396 port2 in 10.1.100.150.53 -> 10.3.10.9.3990: udp 95
^C
10 packets received by filter
0 packets dropped by kernel
```

### Optimizing hostname resolution in non-AD environments

In a non-Active Directory (AD) environment utilizing FortiGate as both the DNS and DHCP server, several key configurations are required for ensuring effective hostname resolution:

**1.** PTR records: These records are essential for reverse hostname resolution and enable IP addresses to be mapped back to their corresponding hostnames. For instance, if a device has the IP address 10.10.10.13 and the hostname

<!-- page 430 -->

pc1, a PTR record ensures that querying this IP returns pc1.pochiya.net. Without PTR records, reverse lookups would fail, potentially disrupting network services or applications that rely on this functionality. **2.** Search domain configuration: In an AD environment, domain-joined devices automatically recognize the domain context, allowing hostname resolution without the need for the full FQDN. However, in a non-AD setup with FortiGate, explicit configuration of the search domain is necessary. This configuration informs client devices about the domain suffix to append when resolving hostnames, facilitating access using just the hostname. **3.** DHCP integration: FortiGate can automate the distribution of DNS settings through DHCP options, reducing manual configuration. Devices receive the required configurations automatically when joining the network, streamlining administration and ensuring consistency across devices. **4.** Manual configuration for static IPs: For devices with static IP assignments not managed by DHCP, manually adding the search domain to each device's DNS settings is required for hostname resolution. **5.** Monitoring and maintenance: Regularly updating PTR records and verifying search domain configurations are critical to prevent DNS resolution issues.

Configuring PTR records and setting up proper search domains in a non-AD environment with FortiGate is crucial for reliable network services and seamless device communication. These configurations make sure that hostname resolution works efficiently, enhancing user convenience and overall network reliability.

### Example

In this example, a small corporate network is connected to a FortiGate firewall that also serves as the DNS server for the internal domain pochiya.net and the DHCP server. To ensure accurate hostname resolution, the FortiGate is configured with reverse (PTR) records and proper search domain settings.

**To configuring DNS server and DNS entries for a PTR and address record in the GUI:**

**1.** Go to *Network > DNS Servers* and in the *DNS Database table*, click *Create New*. **2.** Configure the following:

| **Field** | **Value** |
|---|---|
| Type | Primary |
| View | Setting |
| DNS Zone | internal |
| Domain Name | pochiya.net |
| Hostname of Primary DNS | corporate |
| Contact Email Address | admin@pochiya.net |
| Authoritative | Disable |

<!-- page 431 -->

**3.** In the *DNS Entries* table, click *Create New* and configure the following to add a PTR record:

| **Field** | **Value** |
|---|---|
| Type | IPv4 Pointer (PTR) |
| Hostname | pc1 |
| IP Address | 10.10.10.13 |
| Status | Enable |

**4.** Click *OK*. **5.** In the *DNS Entries* table, click *Create New* again and configure the following to add an address record:

| **Field** | **Value** |
|---|---|
| Type | Address (A) |
| Hostname | pc1 |
| IP Address | 10.10.10.13 |
| Status | Enable |

**6.** Click *OK*. **7.** Click *OK*. **8.** In the *DNS Service on Interface* table, click *Create New*. **9.** Set *Interface* to *port2* and *Mode* to *Recursive* to enable DNS services on that interface. **10.** Click *OK*. **11.** In the CLI, configure a domain to push the DNS suffix automatically.

**To configuring DNS server and DNS entries for a PTR and address record in the CLI:**

```
config system dns-database
    edit "internal"
        set domain "pochiya.net"
        set authoritative disable
        config dns-entry
            edit 1
                set type PTR
                set hostname "pc1"
                set ip 10.10.10.13
            next
            edit 2
                set hostname "pc1"
                set ip 10.10.10.13
            next
        end
        set primary-name "corporate"
        set contact "admin@pochiya.net"
    next
end
config system dns-server
    edit "port2"
        set mode recursive
    next
end
```

<!-- page 432 -->
**To configure a domain to push the DNS suffix automatically:**

Modify the existing DHCP server configuration that is responsible for distributing IP addresses to the corporate network:

```
config system dhcp server
    edit 2
        set domain "pochiya.net"
    next
end
```

The full DHCP configuration should look like:

```
config system dhcp server
    edit 2
        set dns-service default
        set domain "pochiya.net"
        set default-gateway 10.10.10.1
        set netmask 255.255.255.0
        set interface "port2"
        config ip-range
            edit 1
                set start-ip 10.10.10.10
                set end-ip 10.10.10.200
            next
        end
    next
end
```

**To verify the configuration:**

**1.** Check the PTR record function using nslookup on a client device:

```
#nslookup 10.10.10.13
Server:
         UnKnown
Address:
          10.10.10.1
Name:
         pc1.pochiya.net
Address:
          10.10.10.13
```

The response should indicate that the IP address 10.10.10.13 is mapped to pc1.pochiya.net. **2.** Test hostname resolution without specifying the FQDN using nslookup on a client device:

```
#nslookup pc1
Server:
         UnKnown
Address:
          10.10.10.1
Name:
         pc1.pochiya.net
Address:
          10.10.10.13
```

<!-- page 433 -->
The response should indicate that hostname resolution works without requiring users to enter the full FQDN. Client machines will automatically append the search domain (pochiya.net) when resolving hostnames.

## DDNS

If your external IP address changes regularly and you want a static domain name, you can configure the external interface to use a dynamic DNS (DDNS) service. This ensures that external users and customers can always connect to your company firewall. You can configure FortiGuard as the DDNS server using the GUI or CLI.

Multiple DDNS interfaces can be configured in the GUI. The number of DDNS entries that can be configured is restricted by table size, with limits of 16, 32, and 64 entries for entry-level, mid-range, and high-end FortiGates respectively.

A license or subscription is not required to use the DDNS service.

DDNS is not supported in transparent mode.

### Sample topology

In this example, FortiGuard DDNS is enabled and the DDNS server is set to *float-zone.com*. Other DDNS server options include *fortiddns.com* and *fortidyndns.com*.

**To configure multiple DDNS entries in the GUI:**

**1.** Go to *Network > DNS*. **2.** In the *Dynamic DNS* table, click *Create new*.

<!-- page 434 -->

The *New DDNS Entry* pane opens. **3.** Configure the DDNS entry settings: **a.** Select the *Interface* with the dynamic connection. **b.** Select the *Server* that you have an account with. **c.** Enter the *Unique Location*.

**d.** Click *OK*.

<!-- page 435 -->

**4.** Click *Create new* and repeat step 3 to add more entries. **5.** Click *Apply*.

**To configure the FortiGuard DDNS service as an IPv4 DDNS server in the CLI:**

```
config system ddns
    edit 1
        set ddns-server FortiGuardDDNS
        set server-type ipv4
        set ddns-domain "branch.float-zone.com"
        set addr-type ipv4
        set use-public-ip enable
        set monitor-interface "wan1"
    next
end
```

**To configure the FortiGuard DDNS service as an IPv6 DDNS server in the CLI:**

```
config system ddns
    edit 1
        set ddns-server FortiGuardDDNS
        set server-type ipv6
        set ddns-domain "fgtatest001.float-zone.com"
        set addr-type ipv6
        set monitor-interface "wan1"
    next
end
```

### DDNS servers other than FortiGuard

If you do not have a FortiGuard subscription, or want to use a different DDNS server, you can configure a DDNS server for each interface. Only the first configure port appears in the GUI.

The available commands vary depending on the selected DDNS server.

**To configure DDNS servers other than FortiGuard in the CLI:**

```
config system ddns
    edit <DDNS_ID>
        set monitor-interface <external_interface>
        set ddns-server <ddns_server_selection>
        set server-type {ipv4 | ipv6}
        set ddns-server-addr <address>
        set addr-type ipv6 {ipv4 | ipv6}
    next
end
```

<!-- page 436 -->
**To configure an IPv6 DDNS client with generic DDNS on port 3 in the CLI:**

```
config system ddns
    edit 1
        set ddns-server genericDDNS
        set server-type ipv6
        set ddns-server-addr "2004:16:16:16::2" "16.16.16.2" "ddns.genericddns.com"
        set ddns-domain "test.com"
        set addr-type ipv6
        set monitor-interface "port3"
    next
end
```

### Refresh DDNS IP addresses

When using a public IP that is not assigned to the FortiGate, the FortiGate cannot trigger an update when the IP address changes. The FortiGate can be configured to refresh DDNS IP addresses by periodically checking the DDNS server at an update interval.

**To configure FortiGate to refresh DDNS IP addresses in the CLI:**

```
config system ddns
    edit 1
        set use-public-ip enable
        set update-interval <seconds>
    next
end
```

When `update-interval` is set to `0`:

- For FortiGuard DDNS, the interval is 300 seconds.

- For third part DDNS servers, the interval is assigned by the DDNS server.

### Disable cleartext

When `clear-text` is disabled, FortiGate uses the SSL connection to send and receive DDNS updates.

**To disable cleartext and set the SSL certificate in the CLI:**

```
config system ddns
    edit 2
        set clear-text disable
        set ssl-certificate <cert_name>
    next
end
```

<!-- page 437 -->
### DDNS update override

A DHCP server has an override command option that allows DHCP server communications to go through DDNS to perform updates for the DHCP client. This enforces a DDNS update of the A field every time even if the DHCP client does not request it. This allows support for the `allow`, `ignore`, and `deny client-updates` options.

**To enable DDNS update override in the CLI:**

```
config system dhcp server
    edit 1
        set ddns-update enable
        set ddns-update-override enable
        set ddns-server-ip <ddns_server_ip>
        set ddns-zone <ddns_zone>
    next
end
```

### Troubleshooting

**To debug DDNS:**

```
# diagnose debug application ddnscd -1
# diagnose debug enable
```

**To check if a DDNS server is available:**

```
# diagnose test application ddnscd 3
```

Not available:

```
FortiDDNS status:
ddns_ip=0.0.0.0, ddns_ip6=::, ddns_port=443 svr_num=0 domain_num=0
```

Available:

```
FortiDDNS status:
ddns_ip=208.91.113.230, ddns_ip6=::, ddns_port=443 svr_num=1 domain_num=3
svr[0]= 208.91.113.230
domain[0]= fortiddns.com
domain[1]= fortidyndns.com
domain[2]= float-zone.com
```

## DNS latency information

High latency in DNS traffic can result in an overall sluggish experience for end-users. In the *DNS Settings* pane, you can quickly identify DNS latency issues in your configuration.

<!-- page 438 -->

Go to *Network > DNS* to view DNS latency information in the right side bar. If you use FortiGuard DNS, latency information for DNS, DNS filter, web filter, and outbreak prevention servers is also visible. Hover your pointer over a latency value to see when it was last updated.

**To view DNS latency information using the CLI:**

```
# diagnose test application dnsproxy 2
worker idx: 0
worker: count=1 idx=0
retry_interval=500 query_timeout=1495
DNS latency info:
vfid=0 server=2001::1 latency=1494 updated=73311
vfid=0 server=96.45.46.46 latency=1405 updated=2547
vfid=0 server=8.8.8.8 latency=19 updated=91
SDNS latency info:
vfid=0 server=173.243.140.53 latency=1 updated=707681
DNS_CACHE: alloc=35, hit=26
RATING_CACHE: alloc=1, hit=49
DNS UDP: req=66769 res=63438 fwd=83526 alloc=0 cmp=0 retrans=16855 to=3233
          cur=111 switched=8823467 num_switched=294 v6_cur=80 v6_switched=7689041 num_v6_
switched=6
         ftg_res=8 ftg_fwd=8 ftg_retrans=0
DNS TCP: req=0, res=0, fwd=0, retrans=0 alloc=0, to=0
FQDN: alloc=45 nl_write_cnt=9498 nl_send_cnt=21606 nl_cur_cnt=0
Botnet: searched=57 hit=0 filtered=57 false_positive=0
```

**To view the latency from web filter and outbreak protection servers using the CLI:**

```
# diagnose debug rating
Locale
         : english
Service
         : Web-filter
Status
         : Enable
License
         : Contract
Service
         : Antispam
Status
         : Disable
Service
         : Virus Outbreak Prevention
Status
         : Disable
-=- Server List (Tue Jan 22 08:03:14 2019) -=-
IP
                 Weight RTT Flags
                                   TZ
                                       Packets
                                                Curr Lost Total Lost
                                                                     Updated Time
173.243.138.194
                 10
                        0 DI
                                   -8
                                       700
                                                0
                                                         2
                                                                     Tue Jan 22 08:02:44 2019
173.243.138.195
                 10
                        0
                                   -8
                                       698
                                                0
                                                         4
                                                                     Tue Jan 22 08:02:44 2019
173.243.138.198
                 10
                        0
                                   -8
                                       698
                                                0
                                                         4
                                                                     Tue Jan 22 08:02:44 2019
173.243.138.196
                 10
                        0
                                   -8
                                       697
                                                0
                                                         3
                                                                     Tue Jan 22 08:02:44 2019
173.243.138.197
                 10
                        1
                                   -8
                                       694
                                                0
                                                         0
                                                                     Tue Jan 22 08:02:44 2019
96.45.33.64
                 10
                        22 D
                                   -8
                                       701
                                                0
                                                         6
                                                                     Tue Jan 22 08:02:44 2019
64.26.151.36
                 40
                        62
                                   -5
                                       704
                                                0
                                                         10
                                                                     Tue Jan 22 08:02:44 2019
64.26.151.35
                 40
                        62
                                   -5
                                       703
                                                0
                                                         9
                                                                     Tue Jan 22 08:02:44 2019
209.222.147.43
                 40
                        70 D
                                   -5
                                       696
                                                0
                                                         1
                                                                     Tue Jan 22 08:02:44 2019
66.117.56.42
                 40
                        70
                                   -5
                                       697
                                                0
                                                         3
                                                                     Tue Jan 22 08:02:44 2019
66.117.56.37
                 40
                        71
                                   -5
                                       702
                                                0
                                                         9
                                                                     Tue Jan 22 08:02:44 2019
65.210.95.239
                 40
                        74
                                   -5
                                       695
                                                0
                                                         1
                                                                     Tue Jan 22 08:02:44 2019
65.210.95.240
                 40
                        74
                                   -5
                                       695
                                                0
                                                         1
                                                                     Tue Jan 22 08:02:44 2019
45.75.200.88
                 90
                        142
                                   0
                                       706
                                                0
                                                         12
                                                                     Tue Jan 22 08:02:44 2019
45.75.200.87
                 90
                        155
                                   0
                                       714
                                                0
                                                         20
                                                                     Tue Jan 22 08:02:44 2019
45.75.200.85
                 90
                        156
                                   0
                                       711
                                                0
                                                         17
                                                                     Tue Jan 22 08:02:44 2019
45.75.200.86
                 90
                        159
                                   0
                                       704
                                                0
                                                         10
                                                                     Tue Jan 22 08:02:44 2019
62.209.40.72
                 100
                        157
                                   1
                                       701
                                                0
                                                         7
                                                                     Tue Jan 22 08:02:44 2019
62.209.40.74
                 100
                        173
                                   1
                                       705
                                                0
                                                         11
                                                                     Tue Jan 22 08:02:44 2019
62.209.40.73
                 100
                        173
                                   1
                                       699
                                                0
                                                         5
                                                                     Tue Jan 22 08:02:44 2019
121.111.236.179
                 180
                        138
                                   9
                                       706
                                                0
                                                         12
                                                                     Tue Jan 22 08:02:44 2019
121.111.236.180
                 180
                        138
                                   9
                                       704
                                                0
                                                         10
                                                                     Tue Jan 22 08:02:44 2019
```

<!-- page 439 -->
## DNS over TLS and HTTPS

DNS over TLS (DoT) is a security protocol for encrypting and encapsulating DNS queries and responses over the TLS protocol. DoT increases user privacy and security by preventing eavesdropping and manipulation of DNS data via man-in-the-middle attacks. Similarly, DNS over HTTPS (DoH) provides a method of performing DNS resolution over a secure HTTPS connection. DoT and DoH are supported in explicit mode where the FortiGate acts as an explicit DNS server that listens for DoT and DoH requests. Local-out DNS traffic over TLS and HTTPS is also supported.

### Basic configurations for enabling DoT and DoH for local-out DNS queries

Before enabling DoT or DoH, ensure that they are supported by the DNS servers. The legacy FortiGuard DNS servers (208.91.112.53 and 208.91.112.52) do not support DoT or DoH queries, and will drop these packets. At times, the latency status of the DNS servers might also appear high or unreachable.

Disabling DoT and DoH is recommended when they are not supported by the DNS servers.

<!-- page 440 -->

**To enable DoT and DoH DNS in the GUI:**

**1.** Go to *Network > DNS*. **2.** Enter the primary and secondary DNS server addresses. **3.** In the *DNS Protocols* section, enable *TLS (TCP/853)* and *HTTPS (TCP/443)*.

**4.** Configure the other settings as needed. **5.** Click *Apply*.

**To enable DoT and DoH DNS in the CLI:**

```
config system dns
    set primary 1.1.1.1
    set secondary 1.0.0.1
    set protocol {cleartext dot doh}
end
```

**To enable DoH on the DNS server in the GUI:**

**1.** Go to *Network > DNS Servers*. **2.** In the *DNS Service on Interface* section, edit an existing interface, or create a new one. **3.** Select a *Mode*, and *DNS Filter* profile. **4.** Enable *DNS over HTTPS*.

**5.** Click *OK*.

<!-- page 441 -->

**To enable DoH on the DNS server in the CLI:**

```
config system dns-server
    edit "port1"
        set dnsfilter-profile "dnsfilter"
        set doh enable
    next
end
```

### Examples

The following examples demonstrate how configure DNS settings to support DoT and DoH queries made to the FortiGate.

### DoT

The following example uses a DNS filter profile where the education category is blocked.

**To enable scanning DoT traffic in explicit mode with a DNS filter:**

**1.** Configure the DNS settings:

```
config system dns
    set primary 1.1.1.1
    set secondary 1.0.0.1
    set protocol dot
end
```

**2.** Configure the DNS filter profile:

```
  config dnsfilter profile
     edit "dnsfilter"
         config ftgd-dns
             config filters
                 edit 1
                     set category 30
                     set action block
                 next
             end
         end
    next
end
```

<!-- page 442 -->
**3.** Configure the DNS server settings:

```
config system dns-server
    edit "port1"
        set dnsfilter-profile "dnsfilter"
    next
end
```

**4.** Send a DNS query over TLS (this example uses kdig on an Ubuntu client) using the FortiGate as the DNS server. The www.ubc.ca domain belongs to the education category:

```
root@client:/tmp# kdig -d @10.1.100.173 +tls +header +all www.ubc.ca
;; DEBUG: Querying for owner(www.ubc.ca.), class(1), type(1), server(10.1.100.173), port(853),
protocol(TCP)
;; DEBUG: TLS, received certificate hierarchy:
;; DEBUG:
           #1,
C=US,ST=California,L=Sunnyvale,O=Fortinet,OU=FortiGate,CN=FG3H1E5818903681,EMAIL=support@forti
net.com
;; DEBUG:
               SHA-256 PIN: Xhkpv9ABEhxDLtWG+lGEndNrBR7B1xjRYlGn2ltlkb8=
;; DEBUG:
           #2, C=US,ST=California,L=Sunnyvale,O=Fortinet,OU=Certificate Authority,CN=fortinet-
subca2001,EMAIL=support@fortinet.com
;; DEBUG:
               SHA-256 PIN: 3T8EqFBjpRSkxQNPFagjUNeEUghXOEYp904ROlJM8yo=
;; DEBUG:
           #3, C=US,ST=California,L=Sunnyvale,O=Fortinet,OU=Certificate Authority,CN=fortinet-
ca2,EMAIL=support@fortinet.com
;; DEBUG:
               SHA-256 PIN: /QfV4N3k5oxQR5RHtW/rbn/HrHgKpMLN0DEaeXY5yPg=
;; DEBUG: TLS, skipping certificate PIN check
;; DEBUG: TLS, skipping certificate verification
;; TLS session (TLS1.2)-(ECDHE-RSA-SECP256R1)-(AES-256-GCM)
;; ->>HEADER<<- opcode: QUERY; status: NOERROR; id: 56719
;; Flags: qr rd; QUERY: 1; ANSWER: 1; AUTHORITY: 0; ADDITIONAL: 0
;; QUESTION SECTION:
;; www.ubc.ca.
                                IN
                                        A
;; ANSWER SECTION:
www.ubc.ca.
                        60
                                IN
                                        A
                                                208.91.112.55
;; Received 44 B
;; Time 2021-03-12 23:11:27 PST
;; From 10.1.100.173@853(TCP) in 0.2 ms
root@client:/tmp#
```

The IP returned by the FortiGate for ubc.ca belongs to the FortiGuard block page, so the query was blocked successfully.

### DoH

The following example uses a DNS filter profile where the education category is blocked.

<!-- page 443 -->

**To configure scanning DoH traffic in explicit mode with a DNS filter:**

**1.** Configure the DNS settings:

```
config system dns
    set primary 1.1.1.1
    set secondary 1.0.0.1
    set protocol doh
end
```

**2.** Configure the DNS filter profile:

```
config dnsfilter profile
    edit "dnsfilter"
        config ftgd-dns
            config filters
                edit 1
                    set category 30
                    set action block
                next
            end
        end
    next
end
```

**3.** Configure the DNS server settings:

```
config system dns-server
    edit "port1"
        set dnsfilter-profile "dnsfilter"
        set doh enable
    next
end
```

**4.** In your browser, enable DNS over HTTPS. **5.** On your computer, edit the TCP/IP settings to use the FortiGate interface address as the DNS server. **6.** In your browser, go to a website in the education category (www.ubc.ca). The website is redirected to the block page.

## Transparent conditional DNS forwarder

The transparent conditional DNS forwarder allows the FortiGate to intercept and reroute DNS queries for specific domains to a specific DNS server. For example, when a client’s DNS is located in a distant location, in order to resolve destination addresses (such as SaaS applications) to the closest application server, the FortiGate can intercept and reroute the requests to a local DNS to resolve.

<!-- page 444 -->

This is done by parsing entries and creating a list of filters based on the domain names of zones. When a DNS request matches one of these filters, the DNS proxy will retrieve the zone's data. The DNS request will then be handled based on the zone's forwarder settings and whether a local answer is available. It may be forwarded to the original destination address, the forwarder address, or not forwarded at all if a local answer is available.

This provides greater control over DNS requests, especially when the administrator is not managing the DNS server configuration of the client devices. This can improve network efficiency and performance by resolving IPs local to the client's PCs rather than IPs local to the central DNS server.

This feature is not supported on FortiGate models with 2 GB RAM or less. See Proxy-related features not supported on FortiGate 2 GB RAM models on page 133 for more information.

### Example

In this example, FortiGates at various locations are connected to a central site by VPN tunnels where the corporate DNS server is located. Typically, DNS queries from different sites are sent to the central DNS server and resolved to an IP local to the central site, which might cause latency and performance issues for certain destinations, such as SaaS applications.

The Local Site FortiGate is configured with the Microsoft domain and a local DNS entry. Traffic matching the Microsoft domain is either forwarded to the local DNS server or resolved by the FortiGate, which resolves it to an IP local to the Local Site, thus improving performance.

This example assumes the following have been configured:

- A successfully operational site-to-site VPN between the Local Site and the Central Site FortiGates (see Site-to-site VPN on page 3263 for more information).

- Appropriate routing and network interfaces.

- The client PCs are configured to use the Central DNS Server.

<!-- page 445 -->

The transparent conditional DNS forwarder feature only works with a proxy-based firewall policy.

By default, DNS server options are not available in the GUI.

**To enable DNS server options in the GUI:**

**1.** Go to *System > Feature Visibility*. **2.** In the *Additional Features* section, enable *DNS Database*. **3.** Click *Apply*.

**To configure the DNS zone and local DNS entries on the Local Site FortiGate in the GUI:**

**1.** Go to *Network > DNS Servers*. **2.** In the *DNS Database* table, click *Create New*. **3.** Enter a *DNS Zone* name (*SaaS_applications*). **4.** Enter a *Domain Name* (*microsoft.com*). **5.** Disable the *Authoritative* setting. **6.** In the *DNS Forwarder* field, click the *+* and enter the DNS Forwarder address (*172.16.200.3*). **7.** Configure the DNS entry: **a.** In the *DNS Entries* table, click *Create New*. **b.** Set the *Type* to *Address (A)*. **c.** Enter a *Hostname* (*office*). **d.** Configure the remaining settings as needed. The options vary depending on the selected *Type*. **e.** Click *OK*. **f.** Optionally, add more DNS entries if needed. **8.** In the CLI, configure the source IP:

```
config system dns-database
    edit "SaaS_applications"
        set source-ip 13.13.13.2
    next
end
```

If the DNS server is accessed over a VPN, it may be necessary to specify a source IP for the FortiGate to reach the DNS server. See How to let the FortiGate access internal DNS through site-to-site IPsec VPN for more information. Site-to-site VPN is not a mandatory requirement for this feature to work and is only applicable to this example.

**To configure the DNS zone and local DNS entries on the Local Site FortiGate in the CLI:**

```
config system dns-database
    edit "SaaS_applications"
        set domain "microsoft.com"
        set authoritative disable
        set forwarder "172.16.200.3"
        set source-ip 13.13.13.2
        config dns-entry
            edit 1
                set hostname "office"
                set ip 172.16.200.55
            next
        end
    next
end
```

<!-- page 446 -->
**To add the DNS database to a DNS filter profile:**

```
config dnsfilter profile
    edit "SaaS"
        set transparent-dns-database "SaaS_applications"
    next
end
```

Multiple DNS databases can be selected for `transparent-dns-database`. After selecting a DNS database, users are not permitted to modify the domain name of the zone. Before making any changes to the domain name, remove the reference from the `dnsfilter profile`.

**To apply the DNS filter profile in a firewall policy in the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy* and edit the outbound policy towards the IPsec VPN tunnel. **2.** Set the *Inspection Mode* to *Proxy-based*. **3.** In the *Security Profiles* section, enable *DNS filter* and select the profile created in the previous procedure (*SaaS*). **4.** In the *Logging Options* section, enable *Log allowed traffic*. **5.** Configure the remaining settings as needed. **6.** Click *OK*.

**To apply the DNS filter profile to the outbound policy towards the IPsec VPN tunnel in the CLI:**

```
config firewall policy
    edit 1
        set name "outbound_VPN"
        ...
        set inspection-mode proxy
        set dnsfilter-profile "SaaS"
        set logtraffic enable
        ...
    next
end
```

<!-- page 447 -->
**To verify the configuration:**

From one of the Windows client desktops, use the `nslookup` command to send various DNS queries.

**1.** Send a DNS query for a DNS entry configured locally on the Local Site FortiGate:

```
C:\Users\demo>nslookup office.microsoft.com
Server:
         Unknown
Address:
          192.168.16.254
Non-authoritative answer:
Name:
          osiprod-wus-pineapple-100.westus.cloudapp.azure.com
Address:
          172.16.200.55
```

The query is resolved to the IP address configured on the Local Site FortiGate. **2.** Send a DNS query for the domain configured on the Local Site FortiGate:

```
C:\Users\demo>nslookup teams.microsoft.com
Server:
         Unknown
Address:
          192.168.16.254
Non-authoritative answer:
Name:
          s-0005.s-msedge.net
Address:
          172.16.200.254
```

The query is resolved by the local DNS server. **3.** Send a DNS query for a domain that is not configured on the Local Site FortiGate:

```
C:\Users\demo>nslookup facebook.com
Server:
         Unknown
Address:
          192.168.16.254
Non-authoritative answer:
Name:
         facebook.com
Addresses:
            157.240.249.35
```

The query is resolved by the central DNS server.

### IPv6 support for conditional DNS forwarder

The configuration for IPv6 is similar to an IPv4 conditional DNS forwarder. When configuring the DNS forwarder address, the IPv6 address must be specified.

**To configure a DNS forwarder:**

```
config system dns-database
    edit <name>
        set source-ip6 <IPv6_address>
        set forwarder6 <IPv6_address>
    next
end
```

<!-- page 448 -->
If the DNS server is accessed over a VPN, it may be necessary to specify a source IP for the FortiGate to reach the DNS server. See How to let the FortiGate access internal DNS through site-to-site IPsec VPN for more information.

## Interfaces in non-management VDOMs as the source IP address of the DNS condit...

Interfaces that are in non-management VDOMs can be the source IP address of the DNS conditional forwarding server.

- When `vdom-dns` is enabled in a VDOM, only the IP addresses of interfaces in that VDOM can be configured as the `source-ip`.

- When `vdom-dns` is disabled (default), only the IP address of interfaces in the management VDOM can be configured as the `source-ip`.

For more information on VDOM DNS, see Important DNS CLI commands on page 405.

In this example:

- `vdom1` is a non-management VDOM

- `port8` is assigned to `vdom1` and has IP address 13.13.13.13

- `port1` is assigned to the management VDOM (root) and has IP address 172.16.200.1

**To configure the interfaces:**

```
config global
    config system interface
        edit "port8"
            set vdom "vdom1"
            set ip 13.13.13.13 255.255.255.0
        next
        edit "port1"
            set vdom "root"
            set ip 172.16.200.1 255.255.255.0
        next
    end
end
```

**To test configuring a source IP address when** `vdom-dns` **is disabled:**

```
config vdom
    edit vdom1
        config system vdom-dns
            set vdom-dns disable
        end
    next
end
```

<!-- page 449 -->
- `port8` cannot be used as the source IP address in a DNS database because it is assigned to `vdom1`, and not to a management VDOM:

```
config vdom
    edit vdom1
        config system dns-database
            edit "1"
                set source-ip 13.13.13.13
13.13.13.13 does not match any interface ip in vdom root.
node_check_object fail! for source-ip 13.13.13.13
```

- `port1` can be used as the source IP address in a DNS database because it is assigned to the management VDOM:

```
config vdom
    edit vdom1
        config system dns-database
            edit "1"
                set source-ip 172.16.200.1
            next
        end
    next
end
```

**To test configuring a source IP address when** `vdom-dns` **is enabled:**

```
config vdom
    edit vdom1
        config system vdom-dns
            set vdom-dns enable
        end
    next
end
```

- `port8` can be used as the source IP address in a DNS database because it is assigned to the `vdom1`:

```
config vdom
    edit vdom1
        config system dns-database
            edit "1"
                set source-ip 13.13.13.13
            next
        end
    next
end
```

- `port1` cannot be used as the source IP address in a DNS database because it is assigned to the management VDOM, and not to `vdom1`:

```
config vdom
    edit vdom1
        config system dns-database
            edit "1"
                set source-ip 172.16.200.1
172.16.200.1 does not match any interface ip in vdom vdom1.
node_check_object fail! for source-ip 172.16.200.1
```

<!-- page 450 -->
## DNS session helpers

DNS session helpers work in the background, passively learning hostnames and A/AAAA records from the DNS traffic that is being forwarded through the FortiGate. The learned address records are then stored as a hostname cache and FQDN addresses. These stored address records are subsequently utilized by the DNS proxy. This passive learning approach enables FortiOS to correspond with DNS traffic and acquire address records when possible, eliminating the need for active FQDN queries or reverse DNS lookups. This reduces the necessity to connect to the actual server, effectively diminishing the overall FortiGate traffic to the DNS server.

FortiOS incorporates two types of DNS session helpers: `dns-udp` and `dns-tcp`.

By default, FortiOS enables the `dns-udp` session helper and disables the `dns-tcp` session helper. This default configuration is based on the fact that the majority of DNS traffic occurs over UDP due to its lower overhead and faster response times. However, FortiOS provides the flexibility to enable `dns-tcp` if required.

**To enable the DNS session helper from listening on TCP port 53:**

```
config system session-helper
    edit 0
        set name dns-tcp
        set port 53
        set protocol 6
    next
end
```

Use the `show system session-helper` command to view the current session helper configuration.

To accept DNS sessions you must add a security policy with service set to *ALL* or to the DNS predefined service (which listens on TCP and UDP ports 53).

### Disabling DNS session helper

In certain scenarios, you might consider disabling the DNS session helper. This action essentially removes it from the session-helper list, preventing the session helper from listening on port 53. Once the DNS session helper is disabled, the hostname cache and FQDN addresses will no longer be curated from the DNS traffic. Consequently, the DNS proxy will need to dispatch requests to servers to retrieve the necessary information, which could potentially increase the load on the DNS proxy.

DNS session helper is required for wildcard FQDN addresses, as they are initially empty. The FortiGate analyzes client DNS responses, adding any IP addresses found to the relevant wildcard FQDN object. See Using wildcard FQDN addresses in firewall policies on page 2321.

<!-- page 451 -->

**To disable the DNS session helper from listening on UDP port 53:**

**1.** Enter the following command to find the DNS session helper entry that listens on UDP port 53:

```
#show system session-helper
…
    edit 14
        set name dns-udp
        set protocol 17
        set port 53
    next
…
```

**2.** Enter the following command to delete DNS session helper:

```
config system session-helper
    delete 14
end
```

Similarly, the DNS session helper can be disabled from listening on TCP port 53.

## DNS troubleshooting

The following diagnose command can be used to collect DNS debug information. If you do not specify worker ID, the default worker ID is `0`.

```
# diagnose test application dnsproxy
worker idx: 0
1. Clear DNS cache
2. Show stats
3. Dump DNS setting
4. Reload FQDN
5. Requery FQDN
6. Dump FQDN
7. Dump DNS cache
8. Dump DNS DB
9. Reload DNS DB
10. Dump secure DNS policy/profile
11. Dump Botnet domain
12. Reload Secure DNS setting
13. Show Hostname cache
14. Clear Hostname cache
15. Show SDNS rating cache
16. Clear SDNS rating cache
17. DNS debug bit mask
18. DNS debug obj mem
99. Restart dnsproxy worker
```

<!-- page 452 -->
**To view useful information about the ongoing DNS connection:**

```
# diagnose test application dnsproxy 3
worker idx: 0
vdom: root, index=0, is primary, vdom dns is disabled, mip-169.254.0.1 dns_log=1 tls=0 cert=
dns64 is disabled
vdom: vdom1, index=1, is primary, vdom dns is enabled, mip-169.254.0.1 dns_log=1 tls=0 cert=
dns64 is disabled
dns-server:96.45.45.220:45 tz=-480 tls=0 req=0 to=0 res=0 rt=0 rating=1 ready=0 timer=37 probe=9
failure=0 last_failed=0
dns-server:8.8.8.8:53 tz=0 tls=0 req=73 to=0 res=73 rt=5 rating=0 ready=1 timer=0 probe=0
failure=0 last_failed=0
dns-server:65.39.139.63:53 tz=0 tls=0 req=39 to=0 res=39 rt=1 rating=0 ready=1 timer=0 probe=0
failure=0 last_failed=0
dns-server:62.209.40.75:53 tz=60 tls=0 req=0 to=0 res=0 rt=0 rating=1 ready=0 timer=37 probe=9
failure=0 last_failed=0
dns-server:209.222.147.38:53 tz=-300 tls=0 req=0 to=0 res=0 rt=0 rating=1 ready=0 timer=37 probe=9
failure=0 last_failed=0
dns-server:173.243.138.221:53 tz=-480 tls=0 req=0 to=0 res=0 rt=0 rating=1 ready=0 timer=37
probe=9 failure=0 last_failed=0
dns-server:45.75.200.89:53 tz=0 tls=0 req=0 to=0 res=0 rt=0 rating=1 ready=0 timer=37 probe=9
failure=0 last_failed=0
DNS_CACHE: hash-size=2048, ttl=1800, min-ttl=60, max-num=-1
DNS FD: udp_s=12 udp_c=17:18 ha_c=22 unix_s=23, unix_nb_s=24, unix_nc_s=25
        v6_udp_s=11, v6_udp_c=20:21, snmp=26, redir=13, v6_redir=14
DNS FD: tcp_s=29, tcp_s6=27, redir=31 v6_redir=32
FQDN: hash_size=1024, current_query=1024
DNS_DB: response_buf_sz=131072
LICENSE: expiry=2015-04-08, expired=1, type=2
FDG_SERVER:96.45.45.220:45
FGD_CATEGORY_VERSION:8
SERVER_LDB: gid=eb19, tz=-480, error_allow=0
FGD_REDIR_V4:208.91.112.55 FGD_REDIR_V6:
```

Important fields include:

| `tls` | 1 if the connection is TLS, 0 if the connection is not TLS. |
|---|---|
| `rt` | The round trip time of the DNS latency. |
| `probe` | The number of probes sent. |

**To dump the second DNS worker's cache:**

```
# diagnose test application dnsproxy 7 1
```

**To enable debug on the second worker:**

```
# diagnose debug application dnsproxy -1 1
```

<!-- page 453 -->
**To enable debug on all workers by specifying -1 as worker ID:**

```
# diagnose debug application dnsproxy -1 -1
```
