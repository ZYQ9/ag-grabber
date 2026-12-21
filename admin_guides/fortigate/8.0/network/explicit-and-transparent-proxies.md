---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Network"
title: "Explicit and transparent proxies"
pages: [453, 580]
---

# Explicit and transparent proxies

<!-- page 453 -->

This section contains instructions for configuring explicit and transparent proxies.

- Explicit web proxy on page 454

- Transparent proxy on page 461

- FTP proxy on page 458

- Proxy policy addresses on page 463

- IPv6 proxy address and address group objects on page 471

- Proxy policy security profiles on page 472

- Explicit proxy authentication on page 477

- Explicit proxy authentication with FSSO on page 483

- Transparent web proxy forwarding on page 491

- Transparent web proxy forwarding over IPv6 on page 495

- Upstream proxy authentication in transparent proxy mode on page 499

- Multiple dynamic header count on page 500

- Restricted SaaS access on page 503

- Explicit proxy and FortiGate Cloud Sandbox on page 512

- Proxy chaining on page 515

- WAN optimization SSL proxy chaining on page 520

- Agentless NTLM authentication for web proxy on page 528

- Multiple LDAP servers in Kerberos keytabs and agentless NTLM domain controllers on page 532

- Learn client IP addresses on page 533

- Explicit proxy authentication over HTTPS on page 534

- mTLS client certificate authentication on page 536

- CORS protocol in explicit web proxy when using session-based, cookie-enabled, and captive portal-enabled SAML authentication on page 542

- Display CORS content in an explicit proxy environment on page 545

- HTTP connection coalescing and concurrent multiplexing for explicit proxy on page 547

- Secure explicit proxy on page 549

- Secure explicit proxy with client certificates on page 552

- Explicit proxy logging on page 554

- Configuring fast fallback for explicit proxy on page 564

- Forward HTTPS requests to a web server without the need for an HTTP CONNECT message on page 568

- Specifying outgoing interface and VRF for a web proxy forward server or isolator server on page 570

- Isolator servers in proxy policies on page 572

- Secure explicit proxy with client certificate blocklist enforcement on page 576

<!-- page 454 -->

- Session and user limits on page 579

This feature is not supported on FortiGate models with 2 GB RAM or less. See Proxy-related features not supported on FortiGate 2 GB RAM models on page 133 for more information.

## Explicit web proxy

Explicit web proxy can be configured on FortiGate for proxying HTTP and HTTPS traffic.

To deploy explicit proxy, individual client browsers can be manually configured to send requests directly to the proxy, or they can be configured to download proxy configuration instructions from a Proxy Auto-Configuration (PAC) file.

When explicit proxy is configured on an interface, the interface IP address can be used by client browsers to forward requests directly to the FortiGate. FortiGate also supports PAC file configuration.

Isolator servers can be applied in explicit proxy policies to distinguish isolated traffic from normal traffic in logs. See Isolator servers in proxy policies on page 572.

**To configure explicit web proxy in the GUI:**

**1.** Enable feature visibility in the GUI: **a.** Go to *System > Feature Visibility*. **b.** Under *Security Features*, enable *Explicit Proxy*. **c.** Click *Apply*. **2.** Enable and configure explicit web proxy: **a.** Go to *Network > Explicit Proxy*. **b.** Enable *Explicit Web Proxy*. **c.** Select *port2* as the *Listen on Interfaces* and set the *HTTP Port* to *8080*. **d.** Configure the remaining settings as needed.

<!-- page 455 -->

**e.** Click *Apply*. **3.** Create an explicit web proxy policy: **a.** Go to *Policy & Objects > Proxy Policy*. **b.** Click *Create New*. **c.** Set *Proxy Type* to *Explicit Web* and *Outgoing Interface* to *port1*. **d.** Also set *Source* and *Destination* to *all*, *Schedule* to *always*, *Service* to *webproxy*, and *Action* to *ACCEPT*.

**e.** Click *OK* to create the policy.

This example creates a basic policy. If required, security profiles can be enabled, and deep SSL inspection can be selected to inspect HTTPS traffic.

**4.** Configure a client to use the FortiGate explicit proxy: Set the FortiGate IP address as the proxy IP address in the browser, or use an automatic configuration script for the PAC file.

**To configure explicit web proxy in the CLI:**

**1.** Enable and configure explicit web proxy:

```
config web-proxy explicit
    set status enable
    set ftp-over-http enable
    set socks enable
    set http-incoming-port 8080
    set ipv6-status enable
    set unknown-http-version best-effort
end
config system interface
    edit "port2"
        set vdom "vdom1"
        set ip 10.1.100.1 255.255.255.0
        set allowaccess ping https ssh snmp http telnet
        set type physical
        set explicit-web-proxy enable
        set snmp-index 12
        end
    next
end
```

<!-- page 456 -->
**2.** Create an explicit web proxy policy:

```
config firewall proxy-policy
    edit 1
        set name "proxy-policy-explicit"
        set proxy explicit-web
        set dstintf "port1"
        set srcaddr "all"
        set dstaddr "all"
        set service "webproxy"
        set action accept
        set schedule "always"
        set logtraffic all
    next
end
```

This example creates a basic policy. If required, security profiles can be enabled, and deep SSL inspection can be selected to inspect HTTPS traffic.

**3.** Configure a client to use the FortiGate explicit web proxy: Set the FortiGate IP address as the proxy IP address in the browser, or use an automatic configuration script for the PAC file.

### Downloading a PAC file using HTTPS

PAC files can be downloaded for an explicit proxy through the FortiGate's captive portal using HTTPS to ensure a secure download.

In this example, a Windows PC has an HTTPS URL configured in its proxy settings to download a PAC file from a FortiGate by using a download link, https://cp.myqalab.local:7831/proxy.pac, through a captive portal. Once the PAC file is securely downloaded using HTTPS, browsers installed on the PC can use the proxy in the PAC file to visit a website.

The global web proxy settings must be configured to use a customized SSL certificate because the default Fortinet_Factory certificate will not be accepted by Windows due to security restrictions. The customized SSL certificate is used as the HTTPS server's certificate on the FortiGate. All CA certificates in the server certificate must be installed and trusted on the Windows PC.

<!-- page 457 -->

**To download a PAC file using HTTPS:**

**1.** Configure the explicit web proxy to get a PAC file through HTTPS:

```
config web-proxy explicit
    set pac-file-server-status enable
    unset pac-file-server-port
    set pac-file-name "proxy.pac"
    set pac-file-data "function FindProxyForURL(url, host) {
   // testtest
   return \"PROXY 10.1.100.1:8080\";
}
"
    set pac-file-through-https enable
end
```

**2.** Configure the captive portal to be used as an HTTPS server to provide the service to download the PAC file:

```
config authentication setting
    set captive-portal-type ip
    set captive-portal-ip 10.1.100.1
    set captive-portal-ssl-port 7831
end
```

**3.** Configure the global web proxy settings to use a customized SSL certificate:

```
config web-proxy global
    set ssl-cert "server_cert"
end
```

**4.** On the Windows PC, go to *Settings > Network & Internet > Proxy*.

**5.** In the *Automatic proxy setup* section, click *Save* to trigger the PAC file download from the HTTPS URL.

<!-- page 458 -->

## FTP proxy

FTP proxies can be configured on the FortiGate so that FTP traffic can be proxied. When the FortiGate is configured as an FTP proxy, FTP client applications should be configured to send FTP requests to the FortiGate.

**To configure explicit FTP proxy in the GUI:**

**1.** Enable and configure explicit FTP proxy: **a.** Go to *Network > Explicit Proxy*. **b.** Enable *Explicit FTP Proxy*. **c.** Select *port2* as the *Listen on Interfaces* and set the *HTTP Port* to *21*. **d.** Configure the *Default Firewall Policy Action* as needed.

**e.** Click *Apply*. **2.** Create an explicit FTP proxy policy: **a.** Go to *Policy & Objects > Proxy Policy*. **b.** Click *Create New*. **c.** Set *Proxy Type* to *FTP* and *Outgoing Interface* to *port1*. **d.** Also set *Source* and *Destination* to *all*, *Schedule* to *always*, and *Action* to *ACCEPT*.

**e.** Click *OK* to create the policy.

This example creates a basic policy. If required, security profiles can be enabled.

**3.** Configure the FTP client application to use the FortiGate IP address.

<!-- page 459 -->

**To configure explicit FTP proxy in the CLI:**

**1.** Enable and configure explicit FTP proxy:

```
config ftp-proxy explicit
    set status enable
    set incoming-port 21
end
config system interface
    edit "port2"
        set vdom "vdom1"
        set ip 10.1.100.1 255.255.255.0
        set allowaccess ping https ssh snmp http telnet
        set type physical
        set explicit-ftp-proxy enable
        set snmp-index 12
    next
end
```

**2.** Create an explicit FTP proxy policy:

```
config firewall proxy-policy
    edit 4
        set name "proxy-policy-ftp"
        set proxy ftp
        set dstintf "port1"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
    next
end
```

This example creates a basic policy. If required, security profiles can be enabled.

**3.** Configure the FTP client application to use the FortiGate IP address.

### Changing the FTP mode from active to passive for explicit proxy

An explicit FTP proxy can convert an active FTP connection initiated by an FTP client to a passive FTP connection between the explicit FTP proxy and FTP server.

```
config ftp-proxy explicit
    set server-data-mode {client | passive}
end
```

| `server-data-mode {client \|` `passive}` | Set the data selection mode on the FTP server side: • `client`: use the same transmission mode for client and server data sessions (default). • `passive`: use passive mode for server data sessions. |
|---|---|

<!-- page 460 -->

In this example, a client that only supports active mode FTP connects to a remote FTP server through the explicit FTP proxy to download a text file (test1.txt). The explicit FTP proxy converts the active FTP connection to a passive connection between the explicit FTP proxy and the FTP server.

**To configure passive mode for FTP server data sessions:**

**1.** Configure the web proxy:

```
config ftp-proxy explicit
    set status enable
    set incoming-port 21
    set server-data-mode passive
end
```

**2.** Enable the explicit FTP proxy on port1:

```
config system interface
    edit "port1"
        set ip 10.1.100.2 255.255.255.0
        set explicit-ftp-proxy enable
    next
end
```

**3.** Configure the firewall policy:

```
config firewall proxy-policy
    edit 1
        set proxy ftp
        set dstintf "port3"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
    next
end
```

**4.** Get the client to download the text file from the FTP server (NcFTP is used in this example):

```
ncftpget -E -r 0 -d stdout -u pc4user1@172.16.200.44 -p 123456 10.1.100.2 ./
/home/pc4user1/test1.txt
...
Cmd: PORT 10,1,100,11,151,115
200: PORT command successful. Consider using PASV.
Cmd: RETR /home/pc4user1/test1.txt
```

**5.** In the FTP server logs, verify that the explicit FTP proxy converted the active FTP connection to a passive connection:

<!-- page 461 -->

```
...
2023-01-28 01:56:39,909 webproxy_pc04 proftpd[1104] webproxy_pc04 (172.16.200.2
[172.16.200.2]): dispatching PRE_CMD command 'PASV' to mod_exec
2023-01-28 01:56:39,909 webproxy_pc04 proftpd[1104] webproxy_pc04 (172.16.200.2
[172.16.200.2]): dispatching PRE_CMD command 'PASV' to mod_rewrite
2023-01-28 01:56:39,909 webproxy_pc04 proftpd[1104] webproxy_pc04 (172.16.200.2
[172.16.200.2]): dispatching PRE_CMD command 'PASV' to mod_tls
2023-01-28 01:56:39,909 webproxy_pc04 proftpd[1104] webproxy_pc04 (172.16.200.2
[172.16.200.2]): dispatching PRE_CMD command 'PASV' to mod_core
2023-01-28 01:56:39,909 webproxy_pc04 proftpd[1104] webproxy_pc04 (172.16.200.2
[172.16.200.2]): dispatching PRE_CMD command 'PASV' to mod_core
2023-01-28 01:56:39,909 webproxy_pc04 proftpd[1104] webproxy_pc04 (172.16.200.2
[172.16.200.2]): dispatching CMD command 'PASV' to mod_core
2023-01-28 01:56:39,909 webproxy_pc04 proftpd[1104] webproxy_pc04 (172.16.200.2
[172.16.200.2]): in dir_check_full(): path = '/home/pc4user1', fullpath = '/home/pc4user1'
2023-01-28 01:56:39,909 webproxy_pc04 proftpd[1104] webproxy_pc04 (172.16.200.2
[172.16.200.2]): Entering Passive Mode (172,16,200,44,175,61).
2023-01-28 01:56:39,910 webproxy_pc04 proftpd[1104] webproxy_pc04 (172.16.200.2
[172.16.200.2]): dispatching POST_CMD command 'PASV' to mod_exec
2023-01-28 01:56:39,910 webproxy_pc04 proftpd[1104] webproxy_pc04 (172.16.200.2
[172.16.200.2]): dispatching LOG_CMD command 'PASV' to mod_log
2023-01-28 01:56:39,911 webproxy_pc04 proftpd[1104] webproxy_pc04 (172.16.200.2
[172.16.200.2]): dispatching PRE_CMD command 'RETR /home/pc4user1/test1.txt' to mod_exec
```

## Transparent proxy

In a transparent proxy deployment, the user's client software, such as a browser, is unaware that it is communicating with a proxy.

Users request internet content as usual, without any special client configuration, and the proxy serves their requests. FortiGate also allows users to configure in transparent proxy mode.

To redirect HTTPS traffic, SSL deep inspection is required.

HTTP and HTTPS traffic that is successfully redirected to a proxy policy is subject to security profiles configured on the proxy policy, not the base firewall policy. Security profiles configured on the base firewall policy still apply to other traffic, such as FTP.

Isolator servers can be applied in transparent proxy policies to distinguish isolated traffic from normal traffic in logs. See Isolator servers in proxy policies on page 572.

**To configure transparent proxy in the GUI:**

**1.** Configure a regular firewall policy with HTTP redirect: **a.** Go to *Policy & Objects > Firewall Policy*. **b.** Click *Create New*.

<!-- page 462 -->

**c.** Name the policy appropriately, set the *Incoming interface* to *port2*, and set the *Outgoing interface* to *port1*. **d.** Also set *Source* and *Destination* to *all*, *Schedule* to *always*, *Service* to *ALL*, and *Action* to *ACCEPT*. **e.** Set *Inspection Mode* to *Proxy-based* and *SSL Inspection* to *deep-inspection*. **f.** Configure the remaining settings as needed. **g.** Click *OK*.

By default, HTTP redirect can only be enabled in the CLI. In *Feature Visibility*, search for and enable *Policy Advanced Options* to configure it in the GUI. See Feature visibility on page 4435 on page 1 for more information.

**2.** Configure a transparent proxy policy: **a.** Go to *Policy & Objects > Proxy Policy*. **b.** Click *Create New*. **c.** Set *Proxy Type* to *Transparent Web*, set the *Incoming Interface* to *port2*, and set the *Outgoing Interface* to *port1*. **d.** Also set *Source* and *Destination* to *all*, *Schedule*to *always*, *Service* to *webproxy*, and *Action* to *ACCEPT*.

**e.** Configure the remaining settings as needed. **f.** Click *OK* to create the policy.

This example creates a basic policy. If required, security profiles can be enabled, and deep SSL inspection can be selected to inspect HTTPS traffic.

**3.** No special configuration is required on the client to use FortiGate transparent proxy. As the client is using the FortiGate as its default gateway, requests will first hit the regular firewall policy, and then be redirected to the transparent proxy policy.

<!-- page 463 -->

**To configure transparent proxy in the CLI:**

**1.** Configure a regular firewall policy with HTTP redirect:

```
config firewall policy
    edit 1
        set name "LAN To WAN"
        set srcintf "port2"
        set dstintf "port1"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set inspection-mode proxy
        set http-policy-redirect enable
        set fsso disable
        set ssl-ssh-profile "deep-inspection"
        set nat enable
    next
end
```

**2.** Configure a transparent proxy policy:

```
config firewall proxy-policy
    edit 5
        set name "proxy-policy-transparent"
        set proxy transparent-web
        set srcintf "port2"
        set dstintf "port1"
        set srcaddr "all"
        set dstaddr "all"
        set service "webproxy"
        set action accept
        set schedule "always"
    next
end
```

This example creates a basic policy. If required, security profiles can be enabled, and deep SSL inspection can be selected to inspect HTTPS traffic.

**3.** No special configuration is required on the client to use FortiGate transparent proxy. As the client is using the FortiGate as its default gateway, requests will first hit the regular firewall policy, and then be redirected to the transparent proxy policy.

## Proxy policy addresses

Proxy addresses are designed to be used only by proxy policies. The following address types are available:

<!-- page 464 -->

- Host regex match on page 464

- URL pattern on page 465

- URL category on page 466

- HTTP method on page 467

- HTTP header on page 467

- User agent on page 468

- Advanced (source) on page 469

- Advanced (destination) on page 470

### Fast policy match

The fast policy match function improves the performance of IPv4 explicit and transparent web proxies on FortiGate devices.

When enabled, after the proxy policies are configured, the FortiGate builds a fast searching table based on the different proxy policy matching criteria. When fast policy matching is disabled, web proxy traffic is compared to the policies one at a time from the beginning of the policy list.

Fast policy matching is enabled by default, and can be configured with the following CLI command:

```
config web-proxy global
    set fast-policy-match {enable | disable}
end
```

### Host regex match

In this address type, a user can create a hostname as a regular expression to match the Host field in the Layer 7 header of a packet. Once created, the hostname address can be selected as a destination of a proxy policy. This means that a policy will only allow or block requests that match the regular expression.

This example creates a host regex match address with the pattern *qa.[a-z]*.com*.

**To create a host regex match address in the GUI:**

**1.** Go to *Policy & Objects > Addresses* and select *Proxy > Address*. **2.** Click *Create new*. **3.** Set the following:

- *Name* to *Host Regex*,

- *Type* to *Host Regex Match*, and

- *Host Regex Pattern* to *qa.[a-z]*.com*.

<!-- page 465 -->

**4.** Click *OK*.

**To create a host regex match address in the CLI:**

```
config firewall proxy-address
    edit "Host Regex"
        set type host-regex
        set host-regex "qa.[a-z]*.com"
    next
end
```

### URL pattern

In this address type, a user can create a URL path as a regular expression. Once created, the path address can be selected as a destination of a proxy policy. This means that a policy will only allow or block requests that match the regular expression.

This example creates a URL pattern address with the pattern */filetypes/*.

**To create a URL pattern address in the GUI:**

**1.** Go to *Policy & Objects > Addresses* and select *Proxy > Address*. **2.** Click *Create new*. **3.** Set the following:

- *Name* to *URL Regex*,

- *Type* to *URL Pattern*,

- *Host* to *all*, and

- *URL Path Regex* to */filetypes/*.

**4.** Click *OK*.

<!-- page 466 -->

**To create a URL pattern address in the CLI:**

```
config firewall proxy-address
    edit "URL Regex"
        set type url
        set host "all"
        set path "/filetypes/"
    next
end
```

### URL category

In this address type, a user can create a URL category based on a FortiGuard URL ID. Once created, the address can be selected as a destination of a proxy policy. This means that a policy will only allow or block requests that match the URL category.

The example creates a URL category address for URLs in the *Education* category. For more information about categories, see https://fortiguard.com/webfilter/categories.

For information about creating and using custom local and remote categories, see Web rating override on page 3120, Using local and remote categories on page 3129, and External feeds on page 5299.

**To create a URL category address in the GUI:**

**1.** Go to *Policy & Objects > Addresses* and select *Proxy > Address*. **2.** Click *Create new*. **3.** Set the following:

- *Name* to *url-category*,

- *Type* to *URL Category*,

- *Host* to *all*, and

- *URL Category* to *Education*.

**4.** Click *OK*.

**To create a URL category address in the CLI:**

```
config firewall proxy-address
    edit "url-category"
        set type category
        set host "all"
        set category 30
    next
end
```

<!-- page 467 -->
To see a list of all the categories and their numbers, when editing the address, enter `set category ?`.

### HTTP method

In this address type, a user can create an address based on the HTTP request methods that are used. Multiple method options are supported, including: *CONNECT*, *DELETE*, *GET*, *HEAD*, *OPTIONS*, *OTHER*, *PATCH*, *POST*, *PUT*, *TRACE*, and *UPDATE*. Once created, the address can be selected as a source of a proxy policy. This means that a policy will only allow or block requests that match the selected HTTP method.

The example creates a HTTP method address that uses the GET method.

**To create a HTTP method address in the GUI:**

**1.** Go to *Policy & Objects > Addresses* and select *Proxy > Address*. **2.** Click *Create new*. **3.** Set the following:

- *Name* to *method_get*,

- *Type* to *HTTP Method*,

- *Host* to *all*, and

- *Request Method* to *GET*. **4.** Click *OK*.

**To create a HTTP method address in the CLI:**

```
config firewall proxy-address
    edit "method_get"
        set type method
        set host "all"
        set method get
    next
end
```

### HTTP header

In this address type, a user can create a HTTP header as a regular expression. Once created, the header address can be selected as a source of a proxy policy. This means that a policy will only allow or block requests where the HTTP header matches the regular expression.

This example creates a HTTP header address with the pattern *Q[A-B]*.

<!-- page 468 -->

**To create a HTTP header address in the GUI:**

**1.** Go to *Policy & Objects > Addresses* and select *Proxy > Address*. **2.** Click *Create new*. **3.** Set the following:

- *Name* to *HTTP-header*,

- *Type* to *HTTP Header*,

- *Host* to *all*,

- *Header Name* to *Header_Test*, and

- *Header Regex* to *Q[A-B]*. **4.** Click *OK*.

**To create a HTTP header address in the CLI:**

```
config firewall proxy-address
    edit "method_get"
        set type header
        set host "all"
        set header-name "Header_Test"
        set header "Q[A-B]"
    next
end
```

### User agent

In this address type, a user can create an address based on the names of the browsers that are used as user agents. Multiple browsers are supported, such as Chrome, Firefox, Internet Explorer, and others. Once created, the address can be selected as a source of a proxy policy. This means that a policy will only allow or block requests from the specified user agent.

This example creates a user agent address for Google Chrome.

**To create a user agent address in the GUI:**

**1.** Go to *Policy & Objects > Addresses* and select *Proxy > Address*. **2.** Click *Create new*. **3.** Set the following:

- *Name* to *UA-Chrome*,

- *Type* to *User Agent*,

- *Host* to *all*, and

- *User Agent* to *Google Chrome*. **4.** Click *OK*.

<!-- page 469 -->

**To create a user agent address in the CLI:**

```
config firewall proxy-address
    edit "UA-Chrome"
        set type ua
        set host "all"
        set ua chrome
    next
end
```

### Browser version control

For security reasons, the user can restrict the browser version by specifying a range of the supported versions which can be set from the CLI using `set ua-min-ver` and `set ua-max-ver`. This option is available when the address *Type* is either *User Agent* or *Advanced (Source)*.

**To restrict the browser version:**

```
config firewall proxy-address
    edit "ua-ver"
        set type ua
        set ua firefox
        set ua-min-ver "100.0.1"
        set ua-max-ver "160"
    next
end
```

### Advanced (source)

In this address type, a user can create an address based on multiple parameters, including HTTP method, User Agent, and HTTP header. Once created, the address can be selected as a source of a proxy policy. This means that a policy will only allow or block requests that match the selected address.

This example creates an address that uses the get method, a user agent for Google Chrome, and an HTTP header with the pattern *Q[A-B]*.

**To create an advanced (source) address in the GUI:**

**1.** Go to *Policy & Objects > Addresses* and select *Proxy > Address*. **2.** Click *Create new*. **3.** Set the following:

- *Name* to *advanced_src*,

- *Type* to *Advanced (Source)*,

- *Host* to *all*,

- *Request Method* to *GET*,

- *User Agent* to *Google Chrome*, and

- *HTTP header* to *Header_Test* : *Q[A-B]*. **4.** Click *OK*.

<!-- page 470 -->

**To create an advanced (source) address in the CLI:**

```
config firewall proxy-address
    edit "advance_src"
        set type src-advanced
        set host "all"
        set method get
        set ua chrome
        config header-group
            edit 1
                set header-name "Header_Test"
                set header "Q[A-B]"
            next
        end
    next
end
```

### Advanced (destination)

In this address type, a user can create an address based on URL pattern and URL category parameters. Once created, the address can be selected as a destination of a proxy policy. This means that a policy will only allow or block requests that match the selected address.

This example creates an address with the URL pattern */about* that are in the *Education* category. For more information about categories, see https://fortiguard.com/webfilter/categories.

**To create an advanced (destination) address in the GUI:**

**1.** Go to *Policy & Objects > Addresses* and select *Proxy > Address*. **2.** Click *Create new*. **3.** Set the following:

- *Name* to *Advanced-dst*,

- *Type* to *Advanced (Destination)*,

- *Host* to *all*,

- *URL Path Regex* to */about*, and

- *URL Category* to *Education*.

**4.** Click *OK*.

<!-- page 471 -->

**To create an advanced (destination) address in the CLI:**

```
config firewall proxy-address
    edit "Advanced-dst"
        set type dst-advanced
        set host "ubc"
        set path "/about"
        set category 30
    next
end
```

## IPv6 proxy address and address group objects

FortiGate supports IPv6 proxy address and proxy address group objects, enabling proxy-based policy matching for IPv6 traffic.

IPv6 proxy address and address group objects can be configured using the CLI and used as IPv6 address objects in proxy policies and authentication rules. They provide the same matching capabilities as IPv4 proxy address and address group objects, except that the host definitions use IPv6 firewall address objects.

IPv6 proxy address and address group objects can be applied to both the `srcaddr6` and `dstaddr6` options, allowing granular IPv6 traffic matching based on URL, header, method, user agent, category, SaaS application, and other proxy criteria.

**IPv6 proxy address and address group objects:**

```
config firewall proxy-address6
config firewall proxy-addrgrp6
```

**IPv6 proxy objects in proxy policies:**

```
config firewall proxy-policy
    set srcaddr6 {proxy-address6 | proxy-addrgrp6}
    set dstaddr6 {proxy-address6 | proxy-addrgrp6}
end
```

**IPv6 proxy objects in authentication rules:**

```
config authentication rule
    set srcaddr6 {proxy-address6 | proxy-addrgrp6}
    set dstaddr6 {proxy-address6 | proxy-addrgrp6}
end
```

<!-- page 472 -->
### Example

**To configure an IPv6 proxy address object and use it in a proxy policy:**

**1.** Configure an IPv6 proxy address:

```
config firewall proxy-address6
    edit "ipv6-proxy-url"
        set type url
        set path "/example"
    next
end
```

**2.** Apply the IPv6 proxy address to a proxy policy:

```
config firewall proxy-policy
    edit 1
        set srcaddr6 "ipv6-proxy-url"
        set dstaddr6 "all"
    next
end
```

## Proxy policy security profiles

Web proxy policies support most security profile types.

Security profiles must be created before they can be used in a policy, see Security Profiles on page 2494 for information.

### Explicit web proxy policy

The security profiles supported by explicit web proxy policies are:

- *AntiVirus*

- *Web Filter*

- *Video Filter*

- *DNS Filter*

- *Application Control*

- *IPS*

- *DLP Profile*

- *ICAP*

- *Web Application Firewall*

- *File Filter*

- *SSL Inspection*

<!-- page 473 -->

**To configure security profiles on an explicit web proxy policy in the GUI:**

**1.** Go to *Policy & Objects > Proxy Policy*. **2.** Click *Create New*. **3.** Set the following:

| **Proxy Type** | Explicit Web |
|---|---|
| **Outgoing Interface** | port1 |
| **Source** | all |
| **Destination** | all |
| **Schedule** | always |
| **Service** | webproxy |
| **Action** | ACCEPT |

**4.** In the *Firewall / Network Options* section, set *Protocol Options* to *default*. **5.** In the *Security Profiles* section, make the following selections (for this example, these profiles have all already been created):

| **AntiVirus** | av |
|---|---|
| **Web Filter** | urlfiler |
| **Application Control** | app |
| **IPS** | Sensor-1 |
| **DLP Profile** | dlp |
| **ICAP** | default |
| **Web Application Firewall** | default |
| **SSL Inspection** | deep-inspection |

**6.** Click *OK* to create the policy.

**To configure security profiles on an explicit web proxy policy in the CLI:**

```
config firewall proxy-policy
    edit 1
        set proxy explicit-web
        set dstintf "port1"
        set srcaddr "all"
        set dstaddr "all"
        set service "web"
        set action accept
        set schedule "always"
        set utm-status enable
        set av-profile "av"
        set webfilter-profile "urlfilter"
        set dlp-profile "dlp"
        set ips-sensor "sensor-1"
        set application-list "app"
        set icap-profile "default"
        set waf-profile "default"
        set ssl-ssh-profile "deep-inspection"
    next
end
```

<!-- page 474 -->
### Transparent proxy

The security profiles supported by transparent proxy policies are:

- *AntiVirus*

- *Web Filter*

- *Video Filter*

- *DNS Filter*

- *Application Control*

- *IPS*

- *DLP Profile*

- *ICAP*

- *Web Application Firewall*

- *File Filter*

- *SSL Inspection*

**To configure security profiles on a transparent proxy policy in the GUI:**

**1.** Go to *Policy & Objects > Proxy Policy*. **2.** Click *Create New*. **3.** Set the following:

| **Proxy Type** | Transparent Web |
|---|---|
| **Incoming Interfae** | port2 |
| **Outgoing Interface** | port1 |
| **Source** | all |
| **Destination** | all |
| **Schedule** | always |
| **Service** | webproxy |
| **Action** | ACCEPT |

**4.** In the *Firewall / Network Options* section, set *Protocol Options* to *default*. **5.** In the *Security Profiles* section, make the following selections (for this example, these profiles have all already been created):

<!-- page 475 -->

| **AntiVirus** | av |
|---|---|
| **Web Filter** | urlfiler |
| **Application Control** | app |
| **IPS** | Sensor-1 |
| **DLP Profile** | dlp |
| **ICAP** | default |
| **Web Application Firewall** | default |
| **SSL Inspection** | deep-inspection |

**6.** Click *OK* to create the policy.

**To configure security profiles on a transparent proxy policy in the CLI:**

```
config firewall proxy-policy
    edit 2
        set proxy transparent-web
        set srcintf "port2"
        set dstintf "port1"
        set srcaddr "all"
        set dstaddr "all"
        set service "webproxy"
        set action accept
        set schedule "always"
        set utm-status enable
        set av-profile "av"
        set webfilter-profile "urlfilter"
        set dlp-profile "dlp"
        set ips-sensor "sensor-1"
        set application-list "app"
        set icap-profile "default"
        set waf-profile "default"
        set ssl-ssh-profile "certificate-inspection"
    next
end
```

### FTP proxy

The security profiles supported by FTP proxy policies are:

- *AntiVirus*

- *Application Control*

- *IPS*

- *File Filter*

- *DLP Profile*

<!-- page 476 -->

**To configure security profiles on an FTP proxy policy in the GUI:**

**1.** Go to *Policy & Objects > Proxy Policy*. **2.** Click *Create New*. **3.** Set the following:

| **Proxy Type** | FTP |
|---|---|
| **Outgoing Interface** | port1 |
| **Source** | all |
| **Destination** | all |
| **Schedule** | always |
| **Action** | ACCEPT |

**4.** In the *Firewall / Network Options* section, set *Protocol Options* to *default*. **5.** In the *Security Profiles* section, make the following selections (for this example, these profiles have all already been created):

| **AntiVirus** | av |
|---|---|
| **Application Control** | app |
| **IPS** | Sensor-1 |
| **DLP Profile** | dlp |

**6.** Click *OK* to create the policy.

**To configure security profiles on an FTP proxy policy in the CLI:**

```
config firewall proxy-policy
    edit 3
        set proxy ftp
        set dstintf "port1"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set utm-status enable
        set av-profile "av"
        set dlp-profile "dlp"
        set ips-sensor "sensor-1"
        set application-list "app"
    next
end
```

<!-- page 477 -->
## Explicit proxy authentication

FortiGate supports multiple authentication methods. This topic explains using an external authentication server with Kerberos as the primary and NTLM as the fallback.

**To configure Explicit Proxy with authentication:**

**1.** Enable and configure the explicit proxy on page 477. **2.** Configure the authentication server and create user groups on page 478. **3.** Create an authentication scheme and rules on page 480. **4.** Create an explicit proxy policy and assign a user group to the policy on page 481. **5.** Verify the configuration on page 482.

### Enable and configure the explicit proxy

**To enable and configure explicit web proxy in the GUI:**

**1.** Go to *Network > Explicit Proxy*. **2.** Enable *Explicit Web Proxy*. **3.** Select *port2* as the *Listen on Interfaces* and set the *HTTP Port* to *8080*. **4.** Configure the remaining settings as needed. **5.** Click *Apply*.

**To enable and configure explicit web proxy in the CLI:**

```
config web-proxy explicit
    set status enable
    set ftp-over-http enable
    set socks enable
    set http-incoming-port 8080
    set ipv6-status enable
    set unknown-http-version best-effort
end
config system interface
    edit "port2"
        set vdom "vdom1"
        set ip 10.1.100.1 255.255.255.0
        set allowaccess ping https ssh snmp http telnet
        set type physical
        set explicit-web-proxy enable
        set snmp-index 12
        end
    next
end
```

<!-- page 478 -->
### Configure the authentication server and create user groups

Since we are using an external authentication server with Kerberos authentication as the primary and NTLM as the fallback, Kerberos authentication is configured first and then FSSO NTLM authentication is configured.

For successful authorization, the FortiGate checks if user belongs to one of the groups that is permitted in the security policy.

When configuring an LDAP connection to an Active Directory server, an administrator must provide Active Directory user credentials.

- To secure this connection, use LDAPS on both the Active Directory server and FortiGate. See Configuring an LDAP server on page 3949 and Configuring client certificate authentication on the LDAP server on page 3964.

- Apply the principle of least privilege. For the LDAP regular bind operation, do not use credentials that provide full administrative access to the Windows server when using credentials. See Configuring least privileges for LDAP admin account authentication in Active Directory on page 3957.

**To configure an authentication server and create user groups in the GUI:**

**1.** Configure Kerberos authentication: **a.** Go to *User & Authentication > LDAP Servers*. **b.** Click *Create New*. **c.** Set the following:

| **Name** | ldap-kerberos |
|---|---|
| **Server IP** | 172.18.62.220 |
| **Server Port** | 389 |
| **Common Name Identifier** | cn |
| **Distinguished Name** | dc=fortinetqa,dc=local |

**d.** Click *OK* **2.** Define Kerberos as an authentication service. This option is only available in the CLI. For information on generating a keytab, see Generating a keytab on a Windows server on page 482. **3.** Configure FSSO NTLM authentication: FSSO NTLM authentication is supported in a Windows AD network. FSSO can also provide NTLM authentication service to the FortiGate unit. When a user makes a request that requires authentication, the FortiGate initiates NTLM negotiation with the client browser, but does not process the NTLM packets itself. Instead, it forwards all the NTLM packets to the FSSO service for processing. **a.** Go to *Security Fabric > External Connectors*. **b.** Click *Create New* and select *FSSO Agent on Windows AD* from the *Endpoint/Identity* category. **c.** Set the *Name* to *FSSO*, *Primary FSSO Agent* to *172.16.200.220*, and enter a password. **d.** Click *OK*. **4.** Create a user group for Kerberos authentication:

<!-- page 479 -->

**a.** Go to *User & Authentication > User Groups*. **b.** Click *Create New*. **c.** Set the *Name* to *Ldap-Group*, and *Type* to *Firewall*. **d.** In the *Remote Groups* table, click *Add*, and set the *Remote Server* to the previously created *ldap-* *kerberos* server. **e.** Click *OK*. **5.** Create a user group for NTLM authentication: **a.** Go to *User & Authentication > User Groups*. **b.** Click *Create New*. **c.** Set the *Name* to *NTLM-FSSO-Group*, *Type* to *Fortinet Single Sign-On (FSSO)*, and add *FORTINETQA/FSSO* as a member. **d.** Click *OK*.

**To configure an authentication server and create user groups in the CLI:**

**1.** Configure Kerberos authentication:

```
config user ldap
    edit "ldap-kerberos"
        set server "172.18.62.220"
        set cnid "cn"
        set dn "dc=fortinetqa,dc=local"
        set type regular
        set username "CN=root,CN=Users,DC=fortinetqa,DC=local"
        set password *********
    next
end
```

**2.** Define Kerberos as an authentication service:

```
config user krb-keytab
    edit "http_service"
        set pac-data disable
        set principal "HTTP/FGT.FORTINETQA.LOCAL@FORTINETQA.LOCAL"
        set ldap-server "ldap-kerberos"
        set keytab
"BQIAAABFAAIAEEZPUlRJTkVUUUEuTE9DQUwABEhUVFAAFEZHVC5GT1JUSU5FVFFBLkxPQ0FMAAAAAQAAAAAEAAEACKLCM
onpitnVAAAARQACABBGT1JUSU5FVFFBLkxPQ0FMAARIVFRQABRGR1QuRk9SVElORVRRQS5MT0NBTAAAAAEAAAAABAADAAi
iwjKJ6YrZ1QAAAE0AAgAQRk9SVElORVRRQS5MT0NBTAAESFRUUAAURkdULkZPUlRJTkVUUUEuTE9DQUwAAAABAAAAAAQAF
wAQUHo9uqR9cSkzyxdzKCEXdwAAAF0AAgAQRk9SVElORVRRQS5MT0NBTAAESFRUUAAURkdULkZPUlRJTkVUUUEuTE9DQUw
AAAABAAAAAAQAEgAgzee854Aq1HhQiKJZvV4tL2Poy7hMIARQpK8MCB//BIAAAABNAAIAEEZPUlRJTkVUUUEuTE9DQUwAB
EhUVFAAFEZHVC5GT1JUSU5FVFFBLkxPQ0FMAAAAAQAAAAAEABEAEG49vHEiiBghr63Z/lnwYrU="
    next
end
```

For information on generating a keytab, see Generating a keytab on a Windows server on page 482. **3.** Configure FSSO NTLM authentication:

```
config user fsso
    edit "1"
        set server "172.18.62.220"
        set password *********
    next
end
```

<!-- page 480 -->
**4.** Create a user group for Kerberos authentication:

```
config user group
    edit "Ldap-Group"
        set member "ldap" "ldap-kerberos"
    next
end
```

**5.** Create a user group for NTLM authentication:

```
config user group
    edit "NTLM-FSSO-Group"
        set group-type fsso-service
        set member "FORTINETQA/FSSO"
    next
end
```

### Create an authentication scheme and rules

Explicit proxy authentication is managed by authentication schemes and rules. An authentication scheme must be created first, and then the authentication rule.

**To create an authentication scheme and rules in the GUI:**

**1.** Create an authentication scheme: **a.** Go to *Policy & Objects > Authentication* and select the *Authentication Schemes* tab. **b.** Click *Create New*. **c.** Set the *Name* to *Auth-scheme-Negotiate* and select *Negotiate* as the *Method*. **d.** Click *OK*. **2.** Create an authentication rule: **a.** Go to *Policy & Objects > Authentication* and select the *Authentication Rules* tab. **b.** Click *Create New*. **c.** Set the *Name* to *Auth-Rule*, *Source Address* to *all*, and *Protocol* to *HTTP*. **d.** Enable *Authentication Scheme*, and select the just created *Auth-scheme-Negotiate* scheme. **e.** Click *OK*.

**To create an authentication scheme and rules in the CLI:**

**1.** Create an authentication scheme:

```
config authentication scheme
    edit "Auth-scheme-Negotiate"
        set method negotiate
                                   <<< Accepts both Kerberos and NTLM as fallback
    next
end
```

<!-- page 481 -->
**2.** Create an authentication rule:

```
config authentication rule
    edit "Auth-Rule"
        set status enable
        set protocol http
        set srcaddr "all"
        set ip-based enable
        set active-auth-method "Auth-scheme-Negotiate"
        set comments "Testing"
    next
end
```

### Create an explicit proxy policy and assign a user group to the policy

**To create an explicit proxy policy and assign a user group to it in the GUI:**

**1.** Go to *Policy & Objects > Proxy Policy*. **2.** Click *Create New*. **3.** Set *Proxy Type* to *Explicit Web* and *Outgoing Interface* to *port1*. **4.** Set *Source* to *all*, and the just created user groups *NTLM-FSSO-Group* and *Ldap-Group*. **5.** Also set *Destination* to *all*, *Schedule* to *always*, *Service* to *webproxy*, and *Action* to *ACCEPT*. **6.** Click *OK*.

**To create an explicit proxy policy and assign a user group to it in the CLI:**

```
config firewall proxy-policy
    edit 1
        set proxy explicit-web
        set dstintf "port1"
        set srcaddr "all"
        set dstaddr "all"
        set service "web"
        set action accept
        set schedule "always"
        set logtraffic all
        set groups "NTLM-FSSO-Group" "Ldap-Group"
        set av-profile "av"
        set ssl-ssh-profile "deep-custom"
    next
end
```

<!-- page 482 -->
### Verify the configuration

Log in using a domain and system that would be authenticated using the Kerberos server, then enter the `diagnose wad user list` CLI command to verify:

```
# diagnose wad user list
ID: 8, IP: 10.1.100.71, VDOM: vdom1
  user name
              : test1@FORTINETQA.LOCAL
  duration
              : 389
  auth_type
              : IP
  auth_method : Negotiate
  pol_id
              : 1
  g_id
              : 1
  user_based
              : 0
  expire
              : no
  LAN:
    bytes_in=4862 bytes_out=11893
  WAN:
    bytes_in=7844 bytes_out=1023
```

Log in using a system that is not part of the domain. The NTLM fallback server should be used:

```
# diagnose wad user list
ID: 2, IP: 10.1.100.202, VDOM: vdom1
  user name
              : TEST31@FORTINETQA
  duration
              : 7
  auth_type
              : IP
  auth_method : NTLM
  pol_id
              : 1
  g_id
              : 5
  user_based
              : 0
  expire
              : no
  LAN:
    bytes_in=6156 bytes_out=16149
  WAN:
    bytes_in=7618 bytes_out=1917
```

### Generating a keytab on a Windows server

A keytab is used to allow services that are not running Windows to be configured with service instance accounts in the Active Directory Domain Service (AD DS). This allows Kerberos clients to authenticate to the service through Windows Key Distribution Centers (KDCs).

For an explanation of the process, see https://docs.microsoft.com/en-us/windows-server/administration/windows-commands/ktpass.

<!-- page 483 -->

**To generate a keytab on a Windows server:**

**1.** On the server, create a user for the FortiGate:

- The service name is the FQDN for the explicit proxy interface, such as the hostname in the client browser proxy configuration. In this example, the service name is *FGT*.

- The account only requires *domain users* membership.

- The password must be very strong.

- The password is set to never expire. **2.** Add the FortiGate FQDN in to the Windows DNS domain, as well as in-addr.arpa. **3.** Generate the Kerberos keytab using the `ktpass` command on Windows servers and many domain workstations:

```
# ktpass -princ HTTP/<domain name of test fgt>@realm -mapuser <user> -pass <password> -crypto
all -ptype KRB5_NT_PRINCIPAL -out fgt.keytab
```

For example:

```
ktpass -princ HTTP/FGT.FORTINETQA.LOCAL@FORTINETQA.LOCAL -mapuser FGT -pass *********** -
crypto all -ptype KRB5_NT_PRINCIPAL -out fgt.keytab
```

If the FortiGate is handling multiple keytabs in Kerberos authentication, use different passwords when generating each keytab.

**4.** Encode the keytab to base64 in a text file:

- On Windows: `certutil -encode fgt.keytab tmp.b64 && findstr /v /c:- tmp.b64 > fgt.txt`

- On Linux: `base64 fgt.keytab > fgt.txt`

- On MacOS: `base64 -i fgt.keytab -o fgt.txt` **5.** Use the code in `fgt.txt` as the keytab parameter when configuring the FortiGate.

## Explicit proxy authentication with FSSO

FortiGate can act as an explicit web proxy and use Fortinet Single Sign-On (FSSO) as a passive authentication method to grant or restrict internet access based on Active Directory user identities. Because FSSO is passive, users are authenticated transparently using their Windows domain logon, and no browser credential prompt is issued. Access control is enforced through proxy policies that reference FSSO user groups.

Explicit proxy authentication traditionally required active methods (NTLM, Basic, Kerberos) that prompt users for credentials. FSSO allows the FortiGate to leverage existing AD logon events, collected by the FSSO Collector Agent, and map IP addresses to authenticated users without interrupting the browsing experience. This combination of explicit proxy with FSSO provides identity-based access control at the proxy layer without requiring a separate authentication challenge.

The FSSO Collector Agent monitors Windows Security Event logs on Active Directory domain controllers. When a user logs on, the agent sends the username and IP address to FortiGate, which stores the mapping in its user table. When traffic passes through the explicit web proxy, FortiGate looks up the source IP in the FSSO table to identify the user and evaluate proxy policy group membership. No browser redirect or credential challenge occurs.

<!-- page 484 -->

### CLI syntax

**1.** Enable the explicit proxy GUI feature:

```
config system settings
    set gui-explicit-proxy enable
end
```

| **Parameter** | **Description** | **Values / Default** |
|---|---|---|
| `gui-explicit-` `proxy` | Enables the Explicit Proxy menu items in the GUI | `enable` / `disable` (default: `disable`) |

**2.** Enable the explicit web proxy listener:

```
config web-proxy explicit
    set status enable
    set http-incoming-port 8080
end
```

| **Parameter** | **Description** | **Values / Default** |
|---|---|---|
| `status` | Enables the explicit web proxy service | `enable` / `disable` (default: `disable`) |
| `http-incoming-` `port` | TCP port on which the proxy listens for HTTP requests | Integer (1–65535) (default: `8080`) |

**3.** Create an authentication scheme:

```
config authentication scheme
    edit "NewFSSO"
        set method fsso
    next
end
```

| **Parameter** | **Description** | **Values / Default** |
|---|---|---|
| `method` | Authentication method used by this scheme | `fsso`, `ntlm`, `basic`, `digest`, `negotiate`, `form`, `saml`; no default |

**4.** Create an authentication rule:

```
config authentication rule
    edit "AuthRule"
        set srcaddr "WindowsAD" "WindowsCLIENT"
        set sso-auth-method "NewFSSO"
    next
end
```

<!-- page 485 -->
| **Parameter** | **Description** | **Values / Default** |
|---|---|---|
| `srcaddr` | Source address objects that this rule applies to | One or more address object names |
| `sso-auth-method` | Authentication scheme to use for SSO matching | Name of an existing `authentication scheme` object |

**5.** Create a proxy policy:

```
config firewall proxy-policy
    edit 1
        set proxy explicit-web
        set dstintf "port1"
        set srcaddr "WindowsAD" "WindowsCLIENT"
        set dstaddr "all"
        set service "webproxy"
        set action accept
        set schedule "always"
        set groups "FSSO_Group1"
    next
end
```

| **Parameter** | **Description** | **Values / Default** |
|---|---|---|
| `proxy` | Proxy type this policy applies to | `explicit-web`, `transparent-` `web`, `ftp`, `ssh`, `ssl`, `access-` `proxy` |
| `dstintf` | Destination (outbound) interface | Interface name |
| `srcaddr` | Source address objects | One or more address object names |
| `dstaddr` | Destination address objects | One or more address object names; `all` matches any destination |
| `service` | Proxy service group | `webproxy` or custom service group |
| `action` | Policy action | `accept`, `deny`, `redirect` |
| `schedule` | Time schedule | Schedule object name; `always` for no restriction |
| `groups` | FSSO user groups that must match for the policy to apply | One or more FSSO group names |

<!-- page 486 -->

### GUI configuration

**1.** Configure FSSO: Configure the FSSO Collector Agent connection under *Security Fabric > External Connectors*. Click *FSSO* *Agent on Windows AD* to configure an FSSO Agent.

**2.** Configure User Group: Under *User & Authentication > User Groups*, create a group with type *Fortinet Single Sign-On (FSSO)* and select the member(s).

**3.** Enable Explicit Proxy in Feature Visibility: Go to *System > Feature Visibility*. Search for and enable *Explicit Proxy*. **4.** Enable the explicit web proxy listener: Go to *Network > Explicit Proxy*, enable *Explicit Web Proxy*, and select the interface on which to listen. Set the *HTTP Port*. **5.** Create an authentication scheme: Go to *Policy & Objects > Authentication > Authentication Schemes* and create a new scheme with method set to *FSSO*.

<!-- page 487 -->

**6.** Create an authentication rule: Go to *Policy & Objects > Authentication > Authentication Rules* and create a rule referencing the FSSO scheme.

**7.** Create a proxy policy: Go to *Policy & Objects > Proxy Policy* and create a policy with the FSSO group as the user group.

<!-- page 488 -->

**8.** Configure the client browser or system proxy settings: Set the browser or system proxy to point to the FortiGate IP address and listening port (for example, port 8080).

**9.** Install the certificate: Add the FortiGate certificate and root CA to the host to avoid certificate errors when HTTPS inspection is active.

### Scope and limitations

- FSSO provides passive (transparent) authentication only. If a user's IP address is not in the FSSO logon table, the proxy policy will not match the FSSO group, and access will be denied (or fall through to a less specific policy).

- On FortiGate hardware models with less than 2 GB RAM running FortiOS 7.4.10 or later, Explicit proxy with FSSO cannot be configured. See Proxy-related features not supported on FortiGate 2 GB RAM models on page 133.

- The source addresses in the authentication rule (`srcaddr`) must match the addresses in the proxy policy to ensure correct policy evaluation.

- If clients are behind a remote site and route through SD-WAN, the SD-WAN interface may need to be specified as the incoming interface in the authentication rule.

### Example 1: Granting internet access to AD users through explicit proxy with FSSO

This example shows a FortiGate configured as an explicit web proxy that grants internet access only to users authenticated through FSSO. Users in the `FSSO_Group1` Active Directory group are permitted; all others are denied.

<!-- page 489 -->

### Topology

### Prerequisites

- Supported FortiGate hardware with more than 2 GB RAM

- FSSO Collector Agent installed and configured on the Windows AD domain controller

- FSSO connector configured on FortiGate and receiving logon events

- Client browsers or OS proxy settings pointing to FortiGate IP:8080

- FortiGate certificate installed on client hosts

### Configuration steps (GUI)

**1.** Go to *Security Fabric > External Connectors*, and configure the FSSO Collector Agent connection. **2.** Go to *User & Authentication > User* Groups to create the FSSO group `FSSO_Group1`. **3.** Go to *System > Feature Visibility*. Search for and enable *Explicit Proxy*. **4.** Go to *Network > Explicit Proxy*, enable *Web Proxy*, and select the listening interface. **5.** Go to *Policy & Objects > Authentication > Authentication Schemes*, create scheme `NewFSSO` with method *FSSO*. **6.** Go to *Policy & Objects > Authentication > Authentication Rules*, create rule `AuthRule` with source addresses *WindowsAD* and *WindowsCLIENT*, referencing scheme *NewFSSO*. **7.** Go to *Policy & Objects > Proxy Policy*, create a policy with proxy type *Explicit Web*, destination interface *port1*, source addresses *WindowsAD* and *WindowsCLIENT*, destination *all*, service *webproxy*, action *Accept*, and group *FSSO_Group1*. **8.** Configure client browsers to use the FortiGate IP and port 8080 as the HTTP proxy. **9.** Install the FortiGate CA certificate on client hosts.

### Configuration (CLI)

**1.** Enable explicit proxy GUI visibility:

```
config system settings
    set gui-explicit-proxy enable
end
```

<!-- page 490 -->
**2.** Enable explicit web proxy listener:

```
config web-proxy explicit
    set status enable
    set http-incoming-port 8080
end
```

**3.** Configure FSSO:

```
config user fsso
    edit "WindowsAD"
        set server "10.88.0.1"
        set port 8001
        set password ENC
OFfLWF2gl6JjwBHQlQ8uhhy1wq22mKr46ZgE9ZXmXEDa2+Sx3KBitJgowwaSN2FwU2eSulhhJfvuZkTubDCpkMlPA7QSTt
I5FKxL6qNycVKfhPt1Mo5o2u7mA4abxb/zh9hzP8m1YfrO5M9LXm/uXSyb5H4nQdkzP0JQimfVm3CYa9VqCjQ8CdViFwHw
n6GSNYaZnFlmMjY3dkVA
        set ssl enable
        set ssl-trusted-cert "REMOTE_Cert_1"
    next
end
```

**4.** Configure User Group:

```
config user group
    edit "FSSO_Group1"
        set group-type fsso-service
        set member "DOMAIN/DOMAIN USERS"
    next
end
```

**5.** Create authentication scheme:

```
config authentication scheme
    edit "NewFSSO"
        set method fsso
    next
end
```

**6.** Create authentication rule:

```
config authentication rule
    edit "AuthRule"
        set srcaddr "WindowsAD" "WindowsCLIENT"
        set sso-auth-method "NewFSSO"
    next
end
```

**7.** Create proxy policy:

```
config firewall proxy-policy
    edit 1
        set proxy explicit-web
        set dstintf "port1"
        set srcaddr "WindowsAD" "WindowsCLIENT"
        set dstaddr "all"
        set service "webproxy"
        set action accept
        set schedule "always"
        set groups "FSSO_Group1"
    next
end
```

<!-- page 491 -->
### Results / Output

After configuration, authenticated FSSO users can browse the internet through the proxy. Verify active proxy sessions using `diagnose wad user list` or from *Dashboard > Assets & Identities > Firewall Users* and option changed to *Proxy*.

Verify using CLI diagnostics:

```
diagnose firewall auth list
diagnose wad user list
```

## Transparent web proxy forwarding

In FortiOS, there is an option to enable proxy forwarding for transparent web proxy policies and regular firewall policies for HTTP and HTTPS.

In previous versions of FortiOS, you could forward proxy traffic to another proxy server (proxy chaining) with explicit proxy. Now, you can forward web traffic to the upstream proxy without having to reconfigure your browsers or publish a proxy auto-reconfiguration (PAC) file.

Once configured, the FortiGate forwards traffic generated by a client to the upstream proxy. The upstream proxy then forwards it to the server.

<!-- page 492 -->

**To configure proxy forwarding:**

**1.** Configure the web proxy forwarding server:

```
config web-proxy forward-server
    edit "upStream_proxy_1"
        set ip 172.16.200.20
        set healthcheck enable
        set monitor "http://www.google.ca"
    next
end
```

**2.** Append the web proxy forwarding server to a firewall policy:

```
config firewall policy
    edit 1
        set name "LAN To WAN"
        set srcintf "port10"
        set dstintf "port9"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set logtraffic all
        set webproxy-forward-server "upStream_proxy_1"
        set fsso disable
        set av-profile "av"
        set ssl-ssh-profile "deep-custom"
        set nat enable
    next
end
```

### Selectively forward web requests to a transparent web proxy

Web traffic over HTTP/HTTPS can be forwarded selectively by the FortiGate's transparent web proxy to an upstream web proxy to avoid overwhelming the proxy server. Traffic can be selected by specifying the proxy address, which can be based on a FortiGuard URL category.

The FortiGuard web filter service must be enabled on the downstream FortiGate.

<!-- page 493 -->

### Topology

### Forwarding behavior

The forward server will be ignored if the proxy policy matching for a particular session needs the FortiGate to see authentication information inside the HTTP (plain text) message. For example, assume that user authentication is required and a forward server is configured in the transparent web proxy, and the authentication method is an active method (such as basic). When the user or client sends the HTTP request over SSL with authentication information to the FortiGate, the request cannot be forwarded to the upstream proxy. Instead, it will be forwarded directly to the original web server (assuming deep inspection and `http-policy-redirect` are enabled in the firewall policy).

The FortiGate will close the session before the client request can be forwarded if all of the following conditions are met:

- The certificate inspection is configured in the firewall policy that has the `http-policy-redirect` option enabled.

- A previously authenticated IP-based user record cannot be found by the FortiGate's memory during the SSL handshake.

- Proxy policy matching needs the FortiGate to see the HTTP request authentication information.

This means that in order to enable user authentication and use `webproxy-forward-server` in the transparent web proxy policy at the same time, the following best practices should be followed:

- In the firewall policy that has the `http-policy-redirect` option enabled, set `ssl-ssh-profile` to use the `deep-inspection` profile.

- Use IP-based authentication rules; otherwise, the `webproxy-forward-server` setting in the transparent web proxy policy will be ignored.

- Use a passive authentication method such as FSSO. With FSSO, once the user is authenticated as a domain user by a successful login, the web traffic from the user's client will always be forwarded to the upstream proxy as long as the authenticated user remains unexpired. If the authentication method is an active authentication method (such as basic, digest, NTLM, negotiate, form, and so on), the first session containing authentication information will bypass the forward server, but the following sessions will be connected through the upstream proxy.

<!-- page 494 -->

### Sample configuration

On the downstream FortiGate proxy, there are two category proxy addresses used in two separate transparent web proxy policies as the destination address:

- In the policy with `upstream_proxy_1` as the forward server, the proxy address `category_infotech` is used to match URLs in the information technology category.

- In the policy with `upstream_proxy_2` as the forward server, the proxy address `category_social` is used to match URLs in the social media category.

**To configure forwarding requests to transparent web proxies:**

**1.** Configure the proxy forward servers:

```
config web-proxy forward-server
    edit "upStream_proxy_1"
        set ip 172.16.200.20
    next
    edit "upStream_proxy_2"
        set ip 172.16.200.46
    next
end
```

**2.** Configure the web proxy addresses:

```
config firewall proxy-address
    edit "category_infotech"
        set type category
        set host "all"
        set category 52
    next
    edit "category_social"
        set type category
        set host "all"
        set category 37
    next
end
```

**3.** Configure the firewall policy:

```
config firewall policy
    edit 1
        set srcintf "port10"
        set dstintf "port9"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set http-policy-redirect enable
        set ssl-ssh-profile "deep-inspection"
        set av-profile "av"
        set nat enable
    next
end
```

<!-- page 495 -->
**4.** Configure the proxy policies:

```
config firewall proxy-policy
    edit 1
        set proxy transparent-web
        set srcintf "port10"
        set dstintf "port9"
        set srcaddr "all"
        set dstaddr "category_infotech"
        set service "webproxy"
        set action accept
        set schedule "always"
        set logtraffic all
        set webproxy-forward-server "upStream_proxy_1"
        set utm-status enable
        set ssl-ssh-profile "deep-inspection"
        set av-profile "av"
    next
    edit 2
        set proxy transparent-web
        set srcintf "port10"
        set dstintf "port9"
        set srcaddr "all"
        set dstaddr "category_social"
        set service "webproxy"
        set action accept
        set schedule "always"
        set logtraffic all
        set webproxy-forward-server "upStream_proxy_2"
        set utm-status enable
        set ssl-ssh-profile "deep-inspection"
        set av-profile "av"
    next
end
```

## Transparent web proxy forwarding over IPv6

The IPv6-enabled forward server works the same way as the IPv4 forward server. For example, you can configure an IPv6 address or an FQDN that resolves to an IPv6 address for the forward server, and you can also use the IPv6 forward server in a forward server group.

```
config web-proxy forward-server
    edit <name>
        set addr-type {ip | ipv6 | fqdn}
        set ipv6 <IPv6-address>
    next
end
```

<!-- page 496 -->
| **Command** | **Description** |
|---|---|
| `addr-type` | Specify the type of IP address for the web proxy forward server: • `ip`: use an IPv4 address. • `ipv6`: use an IPv6 address. • `fqdn`: use a fully qualified domain name (FQDN). |
| `ipv6` | Specify the IPv6 address for the web proxy forward server. Available when `addr-type` is set to `ipv6`. |

### Example

In this example, an explicit web proxy with a forward server can be reached by an IPv6 address, and a client PC uses this explicit web proxy forward server to access a website, such as www.google.com.

The IPv6 address is configured for the web proxy forward server, and then the configuration is added to a proxy policy. The web proxy forward server configuration could also be added to a proxy mode policy or a transparent web proxy policy.

**To configure an IPv6 address in the GUI:**

**1.** Go to *Network > Explicit Proxy*. **2.** If disabled, enable *Explicit Web Proxy*. **3.** Under *Web Proxy Forwarding Servers*, click *Create New*.

<!-- page 497 -->

The *New Forwarding Server* pane opens. **4.** Set the following options, and click *OK* to create the forwarding server.

| **Proxy Address Type** | IPv6 |
|---|---|
| **Proxy Address** | 2000:172:16:200::8 |
| **Port** | 8080 |
| **Health Monitor** | Enable |
| **Health Check Monitor Site** | www.google.com |

**5.** Set the remaining options as needed, and click *OK* to save the explicit web proxy.

<!-- page 498 -->

**6.** Add the web proxy forward server to a proxy policy.

**To configure an IPv6 address in the CLI:**

**1.** Configure an IPv6 address for the web proxy forward server. In this example, address type is set to IPv6, and an IPv6 address is specified in a configuration (fgt6) for a web proxy forward server.

```
config web-proxy forward-server
    edit "fgt6"
        set addr-type ipv6
        set ipv6 2000:172:16:200::8
        set port 8080
    next
end
```

**2.** Add the web proxy forward server to a proxy policy. The web proxy forward server configuration (fgt6) is added to the firewall proxy policy.

```
config firewall proxy-policy
    edit 1
        set uuid 560d8520-fa7b-51ed-e06a-df05ec145542
        set proxy explicit-web
        set dstintf "port3"
        set srcaddr "all"
        set dstaddr "all"
        set service "webproxy"
        set action accept
        set schedule "always"
        set logtraffic all
        set srcaddr6 "all"
        set dstaddr6 "all"
        set webproxy-forward-server "fgt6"
        set utm-status enable
        set ssl-ssh-profile "deep-custom"
        set av-profile "av"
    next
end
```

**3.** View the traffic logs. An HTTP request to www.google.com was sent through the web proxy forward server over IPv6.

```
12: date=2023-08-10 time=23:44:43 eventtime=1691736283529768562 tz="-0700" logid="0000000010"
type="traffic" subtype="forward" level="notice" vd="vdom1" srcip=2000:10:1:100::11
srcport=44190 srcintf="port1" srcintfrole="undefined" dstcountry="United States"
srccountry="Reserved" dstip=2607:f8b0:400a:807::2004 dstport=80 dstintf="port3"
dstintfrole="undefined" sessionid=391251274 service="HTTP" proxyapptype="web-proxy" proto=6
action="accept" policyid=1 policytype="proxy-policy" poluuid="560d8520-fa7b-51ed-e06a-
df05ec145542" trandisp="snat+dnat" tranip=2000:172:16:200::8 tranport=8080
transip=2000:172:16:200::2 transport=21344 duration=22 wanin=2385 rcvdbyte=2385 wanout=369
lanin=129 sentbyte=129 lanout=795 appcat="unscanned"
```

<!-- page 499 -->
## Upstream proxy authentication in transparent proxy mode

A downstream proxy FortiGate that needs to be authenticated by the upstream web proxy can use the basic authentication method to send its username and password, in the base64 format, to the upstream web proxy for authentication. If the authentication succeeds, web traffic that is forwarded from the downstream proxy FortiGate to the upstream proxy can be accepted and forwarded to its destinations.

In this example, a school has a FortiGate acting as a downstream proxy that is configured with firewall policies for each user group (students and staff). In each policy, a forwarding server is configured to forward the web traffic to the upstream web proxy.

The username and password that the upstream web proxy uses to authenticate the downstream proxy are configured on the forwarding server, and are sent to the upstream web proxy with the forwarded HTTP requests.

|  | **Username** | **Password** |
|---|---|---|
| student.proxy.local:8080 | students | ABC123 |
| staff.proxy.local:8081 | staff | 123456 |

On the downstream FortiGate, configure forwarding servers with the usernames and passwords for authentication on the upstream web proxy, then apply those servers to firewall policies for transparent proxy. For explicit web proxy, the forwarding servers can be applied to proxy policies.

When the transparent proxy is configured, clients can access websites without configuring a web proxy in their browser. The downstream proxy sends the username and password to the upstream proxy with forwarded HTTP requests to be authenticated.

**To configure the forwarding server on the downstream FortiGate:**

```
config web-proxy forward-server
    edit "Student_Upstream_WebProxy"
        set addr-type fqdn
        set fqdn "student.proxy.local"
        set port 8080
        set username "student"
        set password ABC123
    next
    edit "Staff_Upstream_WebProxy"
        set addr-type fqdn
        set fqdn "staff.proxy.local"
        set port 8081
        set username "staff"
        set password 123456
    next
end
```

<!-- page 500 -->
**To configure firewall policies for transparent proxy:**

```
config firewall policy
    edit 1
        set srcintf "Vlan_Student"
        set dstintf "port9"
        set srcaddr "Student_Subnet"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set ssl-ssh-profile "deep-inspection"
        set av-profile "av"
        set webproxy-forward-server "Student_Upstream_WebProxy"
        set nat enable
    next
    edit 2
        set srcintf "Vlan_Staff"
        set dstintf "port9"
        set srcaddr "Staff_Subnet"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set ssl-ssh-profile "deep-inspection"
        set av-profile "av"
        set webproxy-forward-server "Staff_Upstream_WebProxy"
        set nat enable
    next
end
```

## Multiple dynamic header count

Multiple dynamic headers are supported for web proxy profiles, as well as Base64 encoding and the append/new options.

Administrators only have to select the dynamic header in the profile. The FortiGate will automatically display the corresponding static value. For example, if the administrator selects the `$client-ip` header, the FortiGate will display the actual client IP address.

The supported headers are:

| `$client-ip` | Client IP address |
|---|---|
| `$user` | Authentication user name |
| `$domain` | User domain name |
| `$local_grp` | Firewall group name |
| `$remote_grp` | Group name from authentication server |
| `$proxy_name` | Proxy realm name |

<!-- page 501 -->

**To configure dynamic headers using the CLI:**

Since authentication is required, FSSO NTLM authentication is configured in this example.

**1.** Configure LDAP:

```
config user ldap
    edit "ldap-kerberos"
        set server "172.18.62.220"
        set cnid "cn"a
        set dn "dc=fortinetqa,dc=local"
        set type regular
        set username "CN=root,CN=Users,DC=fortinetqa,DC=local"
        set password *********
    next
end
```

**2.** Configure FSSO:

```
config user fsso
    edit "1"
        set server "172.18.62.220"
        set password *********
    next
end
```

**3.** Configure a user group:

```
config user group
    edit "NTLM-FSSO"
        set group-type fsso-service
        set member "FORTINETQA/FSSO"
    next
end
```

**4.** Configure an authentication scheme:

```
config authentication scheme
    edit "au-sch-ntlm"
        set method ntlm
    next
end
```

**5.** Configure an authentication rule:

```
config authentication rule
    edit "au-rule-fsso"
        set srcaddr "all"
        set active-auth-method "au-sch-ntlm"
    next
end
```

<!-- page 502 -->
**6.** Create a web proxy profile that adds a new dynamic and custom `Via` header:

```
config web-proxy profile
    edit "test"
        set log-header-change enable
        config headers
            edit 1
                set name "client-ip"
                set content "$client-ip"
            next
            edit 2
                set name "Proxy-Name"
                set content "$proxy_name"
            next
            edit 3
                set name "user"
                set content "$user"
            next
            edit 4
                set name "domain"
                set content "$domain"
            next
            edit 5
                set name "local_grp"
                set content "$local_grp"
            next
            edit 6
                set name "remote_grp"
                set content "$remote_grp"
            next
            edit 7
                set name "Via"
                set content "Fortigate-Proxy"
            next
        end
    next
end
```

**7.** In the proxy policy, append the web proxy profile created in the previous step:

```
config firewall proxy-policy
    edit 1
        set proxy explicit-web
        set dstintf "port1"
        set srcaddr "all"
        set dstaddr "all"
        set service "web"
        set action accept
        set schedule "always"
        set logtraffic all
        set groups "NTLM-FSSO"
        set webproxy-profile "test"
        set utm-status enable
        set av-profile "av"
        set webfilter-profile "content"
        set ssl-ssh-profile "deep-custom"
    next
end
```

<!-- page 503 -->
**8.** Once traffic is being generated from the client, look at the web filter logs to verify that it is working. The corresponding values for all the added header fields are shown in the *Web Filter* card at *Log & Report >* *Security Events*, in the *Change headers* section at the bottom of the *Log Details* pane.

```
1: date=2019-02-07 time=13:57:24 logid="0344013632" type="utm" subtype="webfilter"
eventtype="http_header_change" level="notice" vd="vdom1" eventtime=1549576642 policyid=1
transid=50331689 sessionid=1712788383 user="TEST21@FORTINETQA" group="NTLM-FSSO"
profile="test" srcip=10.1.100.116 srcport=53278 dstip=172.16.200.46 dstport=80 srcintf="port2"
srcintfrole="undefined" dstintf="port1" dstintfrole="undefined" proto=6 service="HTTP"
url="http://172.16.200.46/" agent="curl/7.22.0" chgheaders="Added=client-ip:
10.1.100.116|Proxy-Name: 1.1 100D.qa|user: TEST21|domain: FORTINETQA|local_grp: NTLM-
FSSO|remote_grp: FORTINETQA/FSSO|Via: Fortigate-Proxy"
```

## Restricted SaaS access

Large organizations may want to restrict SaaS access to resources like Microsoft Office 365, Google Workspace, and Dropbox by tenant to block non-company login attempts and secure the users from accessing non-approved cloud resources. Many cloud vendors enable this by applying tenant restrictions for access control. For example, users accessing Microsoft 365 applications with tenant restrictions through the corporate proxy will only be allowed to log in as the company’s tenant and access the organization’s applications.

To implement this, access requests from the clients pass through the company’s web proxy, which inserts headers to notify the SaaS service to apply tenant restrictions with the permitted tenant list. Users are redirected the SaaS service login page, and are only allowed to log in if they belong to the permitted tenant list.

For more information, refer to the vendor-specific documentation:

- Office 365: Restrict access to a tenant

- Google Workspace: Block access to consumer accounts

- Dropbox: Network control

### Basic configuration

A web proxy profile can specify access permissions for Microsoft Office 365, Google Workspace, and Dropbox by inserting vendor-defined headers that restrict access to the specific accounts. Custom headers can also be inserted for any destination. The web proxy profile can then be applied to a firewall policy to control the header's insertion.

<!-- page 504 -->

**To implement Office 365 tenant restriction, Google Workspace account access control, and Dropbox network access control:**

**1.** Configure a web proxy profile according to the vendors' specifications: **a.** Set the header name (defined by the service provider). **b.** Set the traffic destination (the service provider). **c.** Set the HTTP header content to be inserted into the traffic (defined by your settings).

```
config web-proxy profile
    edit <name>
        config headers
            edit <id>
                set name <string>
                set dstaddr <address>
                set action add-to-request
                set base64-encoding disable
                set add-option new
                set protocol https http
                set content <string>
            next
        end
    next
end
```

**2.** Apply the web proxy profile to a policy. SSL deep inspection must be used in the firewall policy:

The following table lists the vendor-specific `config headers` settings that must be configured in the web proxy profile (`config web-proxy profile`):

| **Setting** | **Vendor specification** |
|---|---|

| **Microsoft Office 365** | **Google Workspace** | **Dropbox** |
|---|---|---|

| `name <string>` | • `Restrict-Access-` `To-Tenants` • `Restrict-Access-` `Context` | • `X-GoogApps-Allowed-` `Domains` | • `X-Dropbox-allowed-` `Team-Ids` |
|---|---|---|---|
| `dstaddr` `<address>` | • Use the built-in `Microsoft Office` `365` address. | • Use the built-in `G` `Suite` address. | • Use the built-in `wildcard.dropbox.com` address. |
| `content <string>` | • Enter the domain for `Restrict-Access-` `To-Tenants`. • Enter the directory ID for `Restrict-` `Access-Context`. | • Enter the domain. | • Enter the Dropbox team ID. |

Due to vendors' changing requirements, these settings may no longer comply with the vendors' official guidelines. See the vendor documentation for more details.

<!-- page 505 -->

### Microsoft Office 365 example

In this example, a web proxy profile is created to control permissions for Microsoft Office 365 to allow corporate domains and deny personal accounts, such as Hotmail and Outlook that are accessed through login.live.com.

**1.** When a user attempts to access login.microsoftonline.com, login.microsoft.com, or login.windows.net, the traffic will match a proxy inspection mode firewall policy with the assigned web proxy profile. **2.** The web proxy profile adds new headers to the customer tenant, indicating the allowed domain and restricted access for personal accounts. Next, the FortiGate starts a new connection with the Microsoft Office 365 domain controller including the new headers. **3.** The Microsoft Office 365 domain controller assesses this data and will allow or deny this access, then sends a reply to the FortiGate. **4.** The FortiGate sends a reply to the client.

The FortiGate will only indicate the correct domains to be allowed or denied through the headers to Microsoft. The custom sign-in portal in the browser is generated by Microsoft.

### Configuration summary

The following must be configured in FortiOS:

- An FQDN address for login.live.com

- An SSL inspection profile that applies deep inspection for login.live.com

Ensure that the firewall certificate is installed on the client machines. A company certificate signed by an internal CA is recommended.

- A web filter profile in proxy mode with static URL filters for the SNI URLs

- A web proxy profile that adds new headers to the customer tenant

- A firewall policy using proxy mode inspection that applies the configured SSL SSL inspection, web filter, and web proxy profiles

The `Restrict-Access-To-Tenants` and `Restrict-Access-Context` headers are inserted for incoming requests to: login.microsoftonline.com, login.microsoft.com, and login.windows.net, which are part of the `Microsoft` `Office 365` address group.

To restrict access to personal accounts using the login.live.com domain, the `sec-Restrict-Tenant-Access-Policy` header is inserted and uses `restrict-msa` as the header content.

Before configuring the FortiGate, collect the information related to the company domain in the Office 365 contract.

- `Restrict-Access-To-Tenants`: your <domain.com>

- `Restrict-Access-Context`: Directory ID

<!-- page 506 -->

To find the Directory ID related to the domain, locate it in the Azure portal, or use the whatismytenantid.com open tool.

**To configure the FortiGate:**

**1.** Add the FQDN address for login.live.com:

```
config firewall address
    edit "login.live.com"
        set type fqdn
        set fqdn "login.live.com"
    next
end
```

**2.** Configure the SSL inspection profile. In this example, the `deep-inspection` profile is cloned, and the `live.com` FQDN is removed from the exemption list. **a.** Clone the `deep-inspection` profile:

```
config firewall ssl-ssh-profile
    clone "deep-inspection" to "Tenant"
end
```

**b.** Edit the `Tenant` profile and remove `live.com` from the `config ssl-exempt` list. **3.** Configure the URL filter list:

```
config webfilter urlfilter
    edit 1
        set name "Auto-webfilter-urlfilter"
        config entries
            edit 1
                set url "login.microsoftonline.com"
                set action allow
            next
            edit 2
                set url "login.microsoft.com"
                set action allow
            next
            edit 3
                set url "login.windows.net"
                set action allow
            next
            edit 4
                set url "login.live.com"
                set action allow
            next
        end
    next
end
```

**4.** Configure the web filter profile:

<!-- page 507 -->

```
config webfilter profile
    edit "Tenant"
        set comment "Office 365"
        set feature-set proxy
        config web
            set urlfilter-table 1
        end
    next
end
```

**5.** Configure the web proxy profile (enter the header names exactly as shown):

```
config web-proxy profile
    edit "SaaS-Tenant-Restriction"
        set header-client-ip pass
        set header-via-request pass
        set header-via-response pass
        set header-x-forwarded-for pass
        set header-x-forwarded-client-cert pass
        set header-front-end-https pass
        set header-x-authenticated-user pass
        set header-x-authenticated-groups pass
        set strip-encoding disable
        set log-header-change disable
        config headers
            edit 1
                set name "Restrict-Access-To-Tenants"
                set dstaddr "login.microsoft.com" "login.microsoftonline.com"
"login.windows.net"
                set action add-to-request
                set base64-encoding disable
                set add-option new
                set protocol https http
                set content <domain>
            next
            edit 2
                set name "Restrict-Access-Context"
                set dstaddr "login.microsoftonline.com" "login.microsoft.com"
"login.windows.net"
                set action add-to-request
                set base64-encoding disable
                set add-option new
                set protocol https http
                set content <directory_ID>
            next
            edit 3
                set name "sec-Restrict-Tenant-Access-Policy"
                set dstaddr "login.live.com"
                set action add-to-request
                set base64-encoding disable
                set add-option new
                set protocol https http
                set content "restrict-msa"
            next
        end
    next
end
```

<!-- page 508 -->
**6.** Configure the firewall policy:

```
config firewall policy
    edit 10
        set name "Tenant"
        set srcintf "port2"
        set dstintf "port1"
        set action accept
        set srcaddr "users-lan"
        set dstaddr "login.microsoft.com" "login.microsoftonline.com" "login.windows.net"
"login.live.com"
        set schedule "always"
        set service "HTTP" "HTTPS"
        set utm-status enable
        set inspection-mode proxy
        set webproxy-profile "SaaS-Tenant-Restriction"
        set ssl-ssh-profile "Tenant"
        set webfilter-profile "Tenant"
        set logtraffic all
        set nat enable
    next
end
```

<!-- page 509 -->
### Testing the access

**To test the access to corporate domains and personal accounts:**

**1.** Get a client to log in with their corporate email using the login.microsoftonline.com domain.

**2.** The client is able to enter their credentials and log in successfully. **3.** Get a client to log in to their personal Outlook account.

<!-- page 510 -->

**4.** After the client enters their credentials, a message appears that they cannot access this resource because it is restricted by the cross-tenant access policy.

<!-- page 511 -->

### Verifying the header insertion

**To verify the header insertion for corporate domains and personal accounts:**

**1.** On the FortiGate, start running the WAD debugs:

```
# diagnose wad debug enable category http
# diagnose wad debug enable level info
# diagnose debug enable
```

**2.** After a client attempts to access corporate domains, verify that the header information is sent to the Microsoft Active Directory:

```
[I][p:234][s:2481][r:33] wad_dump_fwd_http_req
                                                          :2567
                                                                 hreq=0x7fc75f0cd468 Forward
request to server:
POST /common/GetCredentialType?mkt=en-US HTTP/1.1
Host: login.microsoftonline.com
Connection: keep-alive
Content-Length: 1961
sec-ch-ua: " Not A;Brand";v="99", "Chromium";v="101", "Google Chrome";v="101"
hpgrequestid: d7f706a8-1143-4cdd-ad52-1cc69dc7bb00
sec-ch-ua-mobile: ?0
User-Agent: Mozilla/5.0 (Windows NT 6.3; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko)
Chrome/101.0.4951.54 Safari/537.36
client-request-id: 5c3d196d-5939-45cc-a45b-232b9ed13fce
...
Restrict-Access-To-Tenants: fortinet-us.com
Restrict-Access-Context: ********-****-452f-8535-************
```

**3.** After a client attempts to access a personal account, verify that the header information is sent to the Microsoft Active Directory:

```
[I][p:234][s:2519][r:34] wad_dump_fwd_http_req
                                                          :2567
                                                                 hreq=0x7fc75f0ce6a8 Forward
request to server:
GET /oauth20_authorize.srf?client_id=4765445b-32c6-49b0-83e6-
1d93765276ca&scope=openid+profile+https%3a%2f%2fwww.office.com%2fv2%2fOfficeHome.All&redirect_
uri=https%3a%2f%2fwww.office.com%2flandingv2&response_type=code+id_
token&state=7tAtndYhcA3132S--UOTyLVEtyIZs8FgndTpeYM9mJ1EeA-
X5nfqrSalnnPH41cHxfHGug6N5cbliK676v6xZgszgH_
JARVKrptZwBvjI2cbnZ4mttYNNdK1FTlbEtu5VBjgtBOX2u6v3F_
9g7UikCpGTnBRGhvO2pyTndT3EEIyAHvhg9LsKRtY3kxce8dQkfk1iDjLcc3q-01r4rpxSx2xZSbwg_
KkAN3kCRQ9uLfE0ziHAcpvunuKmzGBWKnBhC4sJJkXrMEfXwCg4nsOjg&response_mode=form_
post&nonce=637877163655610380.MjNjZmM4NzQtOTU5My00OGZlLTk0NTItZTE5NDU2YjVlODdjNjViOTQwYmUtOTZl
MS00M2Y5LTkyN2MtN2QyMjgwNjcxY2Uz&x-client-SKU=ID_NETSTANDARD2_0&x-client-
Ver=6.12.1.0&uaid=5c3d196d593945cca45b232b9ed13fce&msproxy=1&issuer=mso&tenant=common&ui_
locales=en-US&epct=AQABAAAAAAD--DLA3VO7QrddgJg7WevrfA6SLaDsJUcjb1Bg9OKonF3d_
lfNJsdDAIH5hlJdUSGejEBIqsko-A7JX67PzaGdEJgOIGa37VhJzGTYBZ-KgATe9FHssnNmLjM_
dojr0dAT83xDhiqQTN2-UcYdcP2s3vPainF7Nqes5ecXRaEoE9Vw9-
sN7jfASOkPRWW03aI6buz0niABvA860YOWDb98vdJWPGkWE-euDr6n8_
zI5iAA&jshs=0&username=****************%40outlook.com&login_hint=***************%40outlook.com
HTTP/1.1
Host: login.live.com
Connection: keep-alive
...
Referer: https://login.microsoftonline.com/
Accept-Encoding: gzip, deflate, br
Accept-Language: en-US,en;q=0.9
sec-Restrict-Tenant-Access-Policy: restrict-msa
```

<!-- page 512 -->
## Explicit proxy and FortiGate Cloud Sandbox

Explicit proxy connections can leverage FortiGate Cloud Sandbox for advanced threat scanning and updates. This allows FortiGates behind isolated networks to connect to FortiCloud services.

**To configure FortiGuard services to communicate with an explicit proxy server:**

```
config system fortiguard
    set proxy-server-ip 172.16.200.44
    set proxy-server-port 3128
    set proxy-username "test1"
    set proxy-password *********
end
```

**To verify the explicit proxy connection to FortiGate Cloud Sandbox:**

```
# diagnose debug application forticldd -1
Debug messages will be on for 30 minutes.
# diagnose debug enable
[2942] fds_handle_request: Received cmd 23 from pid-2526, len 0
[40] fds_queue_task: req-23 is added to Cloud-sandbox-controller
[178] fds_svr_default_task_xmit: try to get IPs for Cloud-sandbox-controller
[239] fds_resolv_addr: resolve aptctrl1.fortinet.com
[169] fds_get_addr: name=aptctrl1.fortinet.com, id=32, cb=0x2bc089
[101] dns_parse_resp: DNS aptctrl1.fortinet.com -&gt; 172.16.102.21
[227] fds_resolv_cb: IP-1: 172.16.102.21
[665] fds_ctx_set_addr: server: 172.16.102.21:443
[129] fds_svr_default_pickup_server: Cloud-sandbox-controller: 172.16.102.21:443
[587] fds_https_start_server: server: 172.16.102.21:443
[579] ssl_new: SSL object is created
[117] https_create: proxy server 172.16.200.44 port:3128
[519] fds_https_connect: https_connect(172.16.102.21) is established.
[261] fds_svr_default_on_established: Cloud-sandbox-controller has connected to ip=172.16.102.21
[268] fds_svr_default_on_established: server-Cloud-sandbox-controller handles cmd-23
[102] fds_pack_objects: number of objects: 1
[75] fds_print_msg: FCPC: len=109
[81] fds_print_msg: Protocol=2.0
[81] fds_print_msg: Command=RegionList
[81] fds_print_msg: Firmware=FG101E-FW-6.02-0917
[81] fds_print_msg: SerialNumber=FG101E4Q17002429
[81] fds_print_msg: TimeZone=-7
[75] fds_print_msg: http req: len=248
[81] fds_print_msg: POST https://172.16.102.21:443/FCPService HTTP/1.1
[81] fds_print_msg: User-Agent: Mozilla/4.0 (compatible; MSIE 6.0; Windows NT 5.1)
[81] fds_print_msg: Host: 172.16.102.21:443
[81] fds_print_msg: Cache-Control: no-cache
[81] fds_print_msg: Connection: close
[81] fds_print_msg: Content-Type: application/octet-stream
[81] fds_print_msg: Content-Length: 301
[524] fds_https_connect: http request to 172.16.102.21: header=248, ext=301.
[257] fds_https_send: sent 248 bytes: pos=0, len=248
[265] fds_https_send: 172.16.102.21: sent 248 byte header, now send 301-byte body
[257] fds_https_send: sent 301 bytes: pos=0, len=301
[273] fds_https_send: sent the entire request to server: 172.16.102.21:443
[309] fds_https_recv: read 413 bytes: pos=413, buf_len=2048
[332] fds_https_recv: received the header from server: 172.16.102.21:443, [HTTP/1.1 200
Content-Type: application/octet-stream
Content-Length: 279
Date: Thu, 20 Jun 2019 16:41:11 GMT
Connection: close]
[396] fds_https_recv: Do memmove buf_len=279, pos=279
[406] fds_https_recv: server: 172.16.102.21:443, buf_len=279, pos=279
[453] fds_https_recv: received a packet from server-172.16.102.21:443: sz=279, objs=1
[194] __ssl_data_ctx_free: Done
[839] ssl_free: Done
[830] ssl_disconnect: Shutdown
[481] fds_https_recv: obj-0: type=FCPR, len=87
[294] fds_svr_default_on_response: server-Cloud-sandbox-controller handles cmd-23
[75] fds_print_msg: fcpr:
                           len=83
[81] fds_print_msg: Protocol=2.0
[81] fds_print_msg: Response=202
[81] fds_print_msg: ResponseItem=Region:Europe,Global,Japan,US
[81] fds_print_msg: existing:Japan
[3220] aptctrl_region_res: Got rsp: Region:Europe,Global,Japan,US
[3222] aptctrl_region_res: Got rsp: Region existing:Japan
[439] fds_send_reply: Sending 28 bytes data.
[395] fds_free_tsk: cmd=23; req.noreply=1
# [136] fds_on_sys_fds_change: trace
[2942] fds_handle_request: Received cmd 22 from pid-170, len 0
[40] fds_queue_task: req-22 is added to Cloud-sandbox-controller
[587] fds_https_start_server: server: 172.16.102.21:443
[579] ssl_new: SSL object is created
[117] https_create: proxy server 172.16.200.44 port:3128
[519] fds_https_connect: https_connect(172.16.102.21) is established.
[261] fds_svr_default_on_established: Cloud-sandbox-controller has connected to ip=172.16.102.21
[268] fds_svr_default_on_established: server-Cloud-sandbox-controller handles cmd-22
[102] fds_pack_objects: number of objects: 1
[75] fds_print_msg: FCPC: len=146
[81] fds_print_msg: Protocol=2.0
[81] fds_print_msg: Command=UpdateAPT
[81] fds_print_msg: Firmware=FG101E-FW-6.02-0917
[81] fds_print_msg: SerialNumber=FG101E4Q17002429
[81] fds_print_msg: TimeZone=-7
[81] fds_print_msg: TimeZoneInMin=-420
[81] fds_print_msg: DataItem=Region:US
[75] fds_print_msg: http req: len=248
[81] fds_print_msg: POST https://172.16.102.21:443/FCPService HTTP/1.1
[81] fds_print_msg: User-Agent: Mozilla/4.0 (compatible; MSIE 6.0; Windows NT 5.1)
[81] fds_print_msg: Host: 172.16.102.21:443
[81] fds_print_msg: Cache-Control: no-cache
[81] fds_print_msg: Connection: close
[81] fds_print_msg: Content-Type: application/octet-stream
[81] fds_print_msg: Content-Length: 338
[524] fds_https_connect: http request to 172.16.102.21: header=248, ext=338.
[257] fds_https_send: sent 248 bytes: pos=0, len=248
[265] fds_https_send: 172.16.102.21: sent 248 byte header, now send 338-byte body
[257] fds_https_send: sent 338 bytes: pos=0, len=338
[273] fds_https_send: sent the entire request to server: 172.16.102.21:443
[309] fds_https_recv: read 456 bytes: pos=456, buf_len=2048
[332] fds_https_recv: received the header from server: 172.16.102.21:443, [HTTP/1.1 200
Content-Type: application/octet-stream
Content-Length: 322
Date: Thu, 20 Jun 2019 16:41:16 GMT
Connection: close]
[396] fds_https_recv: Do memmove buf_len=322, pos=322
[406] fds_https_recv: server: 172.16.102.21:443, buf_len=322, pos=322
[453] fds_https_recv: received a packet from server-172.16.102.21:443: sz=322, objs=1
[194] __ssl_data_ctx_free: Done
[839] ssl_free: Done
[830] ssl_disconnect: Shutdown
[481] fds_https_recv: obj-0: type=FCPR, len=130
[294] fds_svr_default_on_response: server-Cloud-sandbox-controller handles cmd-22
[75] fds_print_msg: fcpr:
                           len=126
[81] fds_print_msg: Protocol=2.0
[81] fds_print_msg: Response=202
[81] fds_print_msg: ResponseItem=Server1:172.16.102.51:514
[81] fds_print_msg: Server2:172.16.102.52:514
[81] fds_print_msg: Contract:20210215
[81] fds_print_msg: NextRequest:86400
[615] parse_apt_contract_time_str: The APTContract is valid to Mon Feb 15 23:59:59 2021
[616] parse_apt_contract_time_str: FGT current local time is Thu Jun 20 09:41:16 2019
[3289] aptctrl_update_res: Got rsp: APT=172.16.102.51:514 APTAlter=172.16.102.52:514 next-
upd=86400
[395] fds_free_tsk: cmd=22; req.noreply=1
```

<!-- page 515 -->
## Proxy chaining

For the explicit web proxy you can configure web proxy forwarding servers to use proxy chaining to redirect web proxy sessions to other proxy servers. Proxy chaining can be used to forward web proxy sessions from the FortiGate unit to one or more other proxy servers on your network or on a remote network. You can use proxy chaining to integrate the FortiGate explicit web proxy with a web proxy solution that you already have in place.

A FortiGate unit can forward sessions to most web proxy servers including a remote FortiGate unit with the explicit web proxy enabled. No special configuration of the explicit web proxy on the remote FortiGate unit is required.

You can deploy the explicit web proxy with proxy chaining in an enterprise environment consisting of small satellite offices and a main office. If each office has a FortiGate unit, users at each of the satellite offices can use their local FortiGate unit as an explicit web proxy server. The satellite office FortiGate units can forward explicit web proxy sessions to an explicit web proxy server at the central office. From here the sessions can connect to web servers on the Internet.

FortiGate proxy chaining does not support web proxies in the proxy chain authenticating each other.

The following examples assume explicit web proxy has been enabled.

**To enable explicit web proxy in the GUI:**

**1.** Go to *System > Feature Visibility*. **2.** Search for and enable *Explicit Proxy*. **3.** Configure the explicit web proxy settings. See Explicit web proxy on page 454.

**To add a web proxy forwarding server in the GUI:**

**1.** Go to *Network > Explicit Proxy*. The *Explicit Proxy* page opens. **2.** In the *Web Proxy Forwarding Servers* section, click *Create New*. **3.** Configure the server settings:

| **Name** | Enter the name of the forwarding server. |
|---|---|
| **Proxy Address Type** | Select the type of IP address of the forwarding server. A forwarding server can have an *FQDN* or *IP* address. |
| **Proxy Address** | Enter the IP address of the forwarding server. |
| **Port** | Enter the port number on which the proxy receives connections. Traffic leaving the FortiGate explicit web proxy for this server has its destination port number changed to this number. |
| **Server Down Action** | Select the action the explicit web proxy will take if the forwarding server is down. • *Block*: Blocks the traffic if the remote server is down. • *Use Original Server*: Forwards the traffic from the FortiGate to its destination as if no forwarding server is configured. |
| **Health Monitor** | Select to enable health check monitoring. |
| **Health Check Monitor Site** | Enter the address of a remote site. |

<!-- page 516 -->

**4.** Click *OK*.

### Example

The following example adds a web proxy forwarding server named `fwd-srv` at address `proxy.example.com` and port `8080`.

**To add a web proxy forwarding server in the CLI:**

```
config web-proxy forward-server
    edit fwd-srv
        set addr-type fqdn
        set fqdn proxy.example.com
        set port 8080
    next
end
```

### Web proxy forwarding server monitoring and health checking

By default, a FortiGate unit monitors a web proxy forwarding server by forwarding a connection to the remote server every 10 seconds. The remote server is assumed to be down if it does not respond to the connection. FortiGate continues checking the server. The server is assumed to be back up when the server sends a response. If you enable health checking, the FortiGate unit attempts to get a response from a web server every 10 seconds by connecting through the remote forwarding server.

You can configure health checking for each remote server and specify a different website to check for each one.

If the remote server is found to be down you can configure the FortiGate unit to block sessions until the server comes back up or to allow sessions to connect to their destination, bypassing the remote forwarding server. You cannot configure the FortiGate unit to fail over to another remote forwarding server.

**To configure proxy server monitor and health checking in the GUI:**

**1.** Go to *Network > Explicit Proxy*. The *Explicit Proxy* page opens. **2.** In the *Web Proxy Forwarding Servers* section, edit a server. **3.** Configure the *Server Down Action* and *Health Monitor* settings.

| **Server Down Action** | Select the action the explicit web proxy will take if the forwarding server is down. • *Block*: Blocks the traffic if the remote server is down. • *Use Original Server*: Forwards the traffic from the FortiGate to its destination as if no forwarding server configured. |
|---|---|
| **Health Monitor** | Select to enable health check monitoring. |
| **Health Check Monitor Site** | Enter the address of a remote site. |

**4.** Click *OK*.

<!-- page 517 -->

### Example

The following example enables health checking for a web proxy forwarding server and sets the server down option to bypass the forwarding server if it is down.

**To configure proxy server monitor and health checking in the CLI:**

```
config web-proxy forward-server
    edit fwd-srv
        set healthcheck enable
        set monitor http://example.com
        set server-down-option pass
    next
end
```

### Grouping forwarding servers and load balancing traffic to the servers

You can add multiple web proxy forwarding servers to a forwarding server group and then add the server group to an explicit web proxy policy instead of adding a single server. Forwarding server groups are created from the FortiGate CLI but can be added to policies from the web-based manager (or from the CLI).

When you create a forwarding server group you can select a load balancing method to control how sessions are load balanced to the forwarding servers in the server group. Two load balancing methods are available:

- *Weighted* load balancing sends more sessions to the servers with higher weights. You can configure the weight for each server when you add it to the group.

- *Least-session* load balancing sends new sessions to the forwarding server that is processing the fewest sessions.

When you create a forwarding server group you can also enable *affinity*. Enable affinity to have requests from the same client processed by the same server. This can reduce delays caused by using multiple servers for a single multi-step client operation. Affinity takes precedence over load balancing.

You can also configure the behavior of the group if all of the servers in the group are down. You can select to block traffic or you can select to have the traffic pass through the FortiGate explicit proxy directly to its destination instead of being sent to one of the forwarding servers.

### Example

The following example adds a forwarding server group that uses weighted load balancing to load balance traffic to three forwarding servers. Server weights are configured to send most traffic to `server2`. The group has `affinity` enabled and blocks traffic if all of the forward servers are down.

**To configure load balancing in the CLI:**

```
config web-proxy forward-server
    edit server_1
        set ip 172.20.120.12
        set port 8080
    next
    edit server_2
        set ip 172.20.120.13
        set port 8000
    next
    edit server_3
        set ip 172.20.120.14
        set port 8090
    next
end
config web-proxy forward-server-group
    edit New-fwd-group
        set affinity enable
        set ldb-method weighted
        set group-down-option block
        config server-list
            edit server_1
                set weight 10
            next
            edit server_2
                set weight 40
            next
            edit server_3
                set weight 10
            next
        end
    next
end
```

<!-- page 518 -->
### Adding proxy chaining to an explicit web proxy policy

You can enable proxy chaining for web proxy sessions by adding a web proxy forwarding server or server group to an explicit web proxy policy. In a policy you can select one web proxy forwarding server or server group. All explicit web proxy traffic accepted by this security policy is forwarded to the specified web proxy forwarding server or server group.

**To add an explicit web proxy forwarding server in the GUI:**

**1.** Go to *Policy & Objects > Proxy Policy* and click *Create New*. **2.** Configure the policy settings:

| **Proxy Type** | Explicit Web |
|---|---|
| **Outgoing Interface** | wan1 |
| **Source** | Internal_subnet |
| **Destination** | all |
| **Schedule** | always |
| **Service** | webproxy |
| **Action** | Accept |

<!-- page 519 -->

**3.** Enable *Web Proxy Forwarding Server* and select the forwarding server, (for example,*fwd-srv*). **4.** Click *OK*.

### Example

The following example adds a security policy that allows all users on the `10.31.101.0` subnet to use the explicit web proxy for connections through the `wan1` interface to the Internet. The policy forwards web proxy sessions to a remote forwarding server named *fwd-srv*.

**To add an explicit web proxy forwarding server in the CLI:**

```
config firewall proxy-policy
    edit 0
        set proxy explicit-web
        set dstintf "wan1"
        set srcaddr "Internal_subnet"
        set dstaddr "all"
        set service "webproxy"
        set action accept
        set schedule "always"
        set webproxy-forward-server "fwd-srv"
    next
end
```

### Using TLS 1.3 with web proxy forward servers

A FortiGate can handle TLS 1.3 traffic in both deep and certificate inspection modes.

### Example

The following example demonstrates that the Squid server and the FortiGate can handle TLS 1.3 traffic.

The following output from the Squid server demonstrates that the FortiGate supports TLS 1.3 traffic and forwards the hello retry request back to the client PC. The client PC then sends the client hello again, and the connection is successfully established.

<!-- page 520 -->

## WAN optimization SSL proxy chaining

An SSL server does not need to be defined for WAN optimization (WANOpt) SSL traffic offloading (traffic acceleration). The server side FortiGate uses an SSL profile to resign the HTTP server's certificate, both with and without an external proxy, without an SSL server configured. GCM and ChaCha ciphers can also be used in the SSL connection.

### Examples

In these examples, HTTPS traffic is accelerated without configuring an SSL server, including with a proxy in between, and when the GCM or ChaCha ciphers are used.

### Example 1

In this example, the server certificate is resigned by the server side FortiGate, and HTTPS traffic is accelerated without configuring an SSL server.

HTTPS traffic with the GCM or ChaCha cipher can pass though WANOpt tunnel.

<!-- page 521 -->

**To configure FGT_A:**

**1.** Configure the hard disk to perform WANOpt:

```
config system storage
    edit "HDD2"
        set status enable
        set usage wanopt
        set wanopt-mode mix
    next
end
```

**2.** Configure the WANOpt peer and profile:

```
config wanopt peer
    edit "FGT-D"
        set ip 120.120.120.172
    next
end
config wanopt profile
    edit "test"
        config http
            set status enable
            set ssl enable
        end
    next
end
```

**3.** Create an SSL profile with deep inspection on HTTPS port 443:

```
config firewall ssl-ssh-profile
    edit "ssl"
        config https
            set ports 443
            set status deep-inspection
        end
    next
end
```

**4.** Configure a firewall policy in proxy mode with WANOpt enabled and the WANOpt profile selected:

```
config firewall policy
    edit 1
        set name "WANOPT-A"
        set srcintf "port21"
        set dstintf "port27"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set profile-protocol-options "protocol"
        set ssl-ssh-profile "ssl"
        set wanopt enable
        set wanopt-profile "test"
        set nat enable
    next
end
```

<!-- page 522 -->
**To configure FGT_D:**

**1.** Configure the hard disk to perform WANOpt:

```
config system storage
    edit "HDD2"
        set status enable
        set usage wanopt
        set wanopt-mode mix
    next
end
```

**2.** Configure the WANOpt peer:

```
config wanopt peer
    edit "FGT-A"
        set ip 110.110.110.171
    next
end
```

**3.** Create an SSL profile with deep inspection on HTTPS port 443. The default *Fortinet_CA_SSL* certificate is used to resign the server certificate:

```
config firewall ssl-ssh-profile
    edit "ssl"
        config https
            set ports 443
            set status deep-inspection
        end
    next
end
```

**4.** Configure a firewall policy in proxy mode with WANOpt enabled and passive WANOpt detection:

```
config firewall policy
    edit 1
        set name "WANOPT-B"
        set srcintf "port27"
        set dstintf "port23"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set wanopt enable
        set wanopt-detection passive
        set nat enable
    next
end
```

<!-- page 523 -->
**5.** Configure a proxy policy to apply the SSL profile:

```
config firewall proxy-policy
    edit 100
        set proxy wanopt
        set dstintf "port23"
        set srcaddr "all"
        set dstaddr "all"
        set service "ALL"
        set action accept
        set schedule "always"
        set utm-status enable
        set profile-protocol-options "protocol"
        set ssl-ssh-profile "ssl"
    next
end
```

**To confirm that traffic is accelerated:**

**1.** On the client PC, curl a 10MB test sample for the first time:

```
root@client:/tmp# curl -k https://172.16.200.144/test_10M.pdf -O
  % Total
             % Received % Xferd
                                 Average Speed
                                                Time
                                                        Time
                                                                 Time
                                                                       Current
                                 Dload
                                        Upload
                                                Total
                                                        Spent
                                                                 Left
                                                                       Speed
100 9865k
           100 9865k
                        0
                              0
                                  663k
                                            0
                                               0:00:14
                                                       0:00:15 --:--:-- 1526k
```

It takes 15 seconds to finish the download. **2.** On FGT_A, check the WAD statistics:

```
# diagnose wad stats worker.tunnel
comp.n_in_raw_bytes
                                     10155840
comp.n_in_comp_bytes
                                     4548728
comp.n_out_raw_bytes
                                     29624
comp.n_out_comp_bytes
                                     31623
# diagnose wad stats worker.protos.http
wan.bytes_in
                                    0
wan.bytes_out
                                    0
lan.bytes_in
                                    760
lan.bytes_out
                                    10140606
tunnel.bytes_in
                                    4548728
tunnel.bytes_out
                                    31623
```

<!-- page 524 -->
**3.** Curl the same test sample a second time:

```
root@client:/tmp# curl -k https://172.16.200.144/test_10M.pdf -O
  % Total
             % Received % Xferd
                                 Average Speed
                                                Time
                                                        Time
                                                                 Time
                                                                       Current
                                 Dload
                                        Upload
                                                Total
                                                        Spent
                                                                 Left
                                                                       Speed
100 9865k
           100 9865k
                        0
                              0
                                  663k
                                            0
                                               0:00:01
                                                       0:00:01 --:--:-- 1526k
```

It now takes less than one second to finish the download. **4.** On FGT_A, check the WAD statistics again:

```
# diagnose wad stats worker.tunnel
comp.n_in_raw_bytes
                                     10181157
comp.n_in_comp_bytes
                                     4570331
comp.n_out_raw_bytes
                                     31627
comp.n_out_comp_bytes
                                     34702
# diagnose wad stats worker.protos.http
wan.bytes_in
                                    0
wan.bytes_out
                                    0
lan.bytes_in
                                    1607
lan.bytes_out
                                    20286841
tunnel.bytes_in
                                    4570331
tunnel.bytes_out
                                    34702
```

The tunnel bytes are mostly unchanged, but the LAN bytes are doubled. This means that the bytes of the second curl come from the cache, showing that the traffic is accelerated.

**To confirm that a curl using the GCM cipher is accepted and accelerated:**

**1.** On the client PC, curl a 10MB test sample with the GCM cipher:

```
root@client:/tmp# curl -v -k --ciphers DHE-RSA-AES128-GCM-SHA256 https://172.16.200.144/test_
10M.pdf -O
*
    Trying 172.16.200.144...
* TCP_NODELAY set
  % Total
             % Received % Xferd
                                 Average Speed
                                                Time
                                                        Time
                                                                 Time
                                                                       Current
                                 Dload
                                        Upload
                                                Total
                                                        Spent
                                                                 Left
                                                                       Speed
  0
        0
             0
                   0
                        0
                              0
                                     0
                                            0 --:--:-- --:--:-- --:--:--
                                                                            0* Connected to
172.16.200.144 (172.16.200.144) port 443 (#0)
* ALPN, offering h2
* ALPN, offering http/1.1
* Cipher selection: DHE-RSA-AES128-GCM-SHA256
* successfully set certificate verify locations:
*
    CAfile: /etc/ssl/certs/ca-certificates.crt
  CApath: none
} [5 bytes data]
* TLSv1.3 (OUT), TLS handshake, Client hello (1):
} [512 bytes data]
* TLSv1.3 (IN), TLS handshake, Server hello (2):
{ [100 bytes data]
* TLSv1.2 (IN), TLS handshake, Certificate (11):
{ [1920 bytes data]
* TLSv1.2 (IN), TLS handshake, Server key exchange (12):
{ [783 bytes data]
* TLSv1.2 (IN), TLS handshake, Server finished (14):
{ [4 bytes data]
* TLSv1.2 (OUT), TLS handshake, Client key exchange (16):
} [262 bytes data]
* TLSv1.2 (OUT), TLS change cipher, Change cipher spec (1):
} [1 bytes data]
* TLSv1.2 (OUT), TLS handshake, Finished (20):
} [16 bytes data]
* TLSv1.2 (IN), TLS handshake, Finished (20):
{ [16 bytes data]
* SSL connection using TLSv1.2 / DHE-RSA-AES128-GCM-SHA256
* ALPN, server accepted to use http/1.1
* Server certificate:
*
   subject: CN=ubuntu
*
   start date: Sep 20 21:38:01 2018 GMT
*
   expire date: Sep 17 21:38:01 2028 GMT
*
   issuer: C=US; ST=California; L=Sunnyvale; O=Fortinet; OU=Certificate Authority; CN=Fortinet
Untrusted CA; emailAddress=support@fortinet.com
*
   SSL certificate verify result: self signed certificate in certificate chain (19),
continuing anyway.
} [5 bytes data]
> GET /test_10M.pdf HTTP/1.1
> Host: 172.16.200.144
> User-Agent: curl/7.64.1
> Accept: */*
>
{ [5 bytes data]
< HTTP/1.1 200 OK
< Date: Sat, 12 Jun 2021 00:31:08 GMT
< Server: Apache/2.4.37 (Ubuntu)
< Upgrade: h2,h2c
< Connection: Upgrade
< Last-Modified: Fri, 29 Jan 2021 20:10:25 GMT
< ETag: "9a2572-5ba0f98404aa5"
< Accept-Ranges: bytes
< Content-Length: 10102130
< Content-Type: application/pdf
<
{ [5 bytes data]
100 9865k
           100 9865k
                        0
                              0
                                 16.7M
                                            0 --:--:-- --:--:-- --:--:-- 16.8M
* Connection #0 to host 172.16.200.144 left intact
* Closing connection 0
```

<!-- page 525 -->
**To confirm that a curl using the ChaCha cipher is accepted and accelerated:**

**1.** On the client PC, curl a 10MB test sample with the ChaCha cipher:

```
root@client:/tmp# curl -v -k --ciphers ECDHE-RSA-CHACHA20-POLY1305
https://172.16.200.144/test.doc -O
*
    Trying 172.16.200.144...
* TCP_NODELAY set
  % Total
             % Received % Xferd
                                 Average Speed
                                                Time
                                                        Time
                                                                 Time
                                                                       Current
                                 Dload
                                        Upload
                                                Total
                                                        Spent
                                                                 Left
                                                                       Speed
  0
        0
             0
                   0
                        0
                              0
                                     0
                                            0 --:--:-- --:--:-- --:--:--
                                                                            0* Connected to
172.16.200.144 (172.16.200.144) port 443 (#0)
* ALPN, offering h2
* ALPN, offering http/1.1
* Cipher selection: ECDHE-RSA-CHACHA20-POLY1305
* successfully set certificate verify locations:
*
    CAfile: /etc/ssl/certs/ca-certificates.crt
  CApath: none
} [5 bytes data]
* TLSv1.3 (OUT), TLS handshake, Client hello (1):
} [512 bytes data]
* TLSv1.3 (IN), TLS handshake, Server hello (2):
{ [100 bytes data]
* TLSv1.2 (IN), TLS handshake, Certificate (11):
{ [1920 bytes data]
* TLSv1.2 (IN), TLS handshake, Server key exchange (12):
{ [300 bytes data]
* TLSv1.2 (IN), TLS handshake, Server finished (14):
{ [4 bytes data]
* TLSv1.2 (OUT), TLS handshake, Client key exchange (16):
} [37 bytes data]
* TLSv1.2 (OUT), TLS change cipher, Change cipher spec (1):
} [1 bytes data]
* TLSv1.2 (OUT), TLS handshake, Finished (20):
} [16 bytes data]
* TLSv1.2 (IN), TLS handshake, Finished (20):
{ [16 bytes data]
* SSL connection using TLSv1.2 / ECDHE-RSA-CHACHA20-POLY1305
* ALPN, server accepted to use http/1.1
* Server certificate:
*
   subject: CN=ubuntu
*
   start date: Sep 20 21:38:01 2018 GMT
*
   expire date: Sep 17 21:38:01 2028 GMT
*
   issuer: C=US; ST=California; L=Sunnyvale; O=Fortinet; OU=Certificate Authority; CN=Fortinet
Untrusted CA; emailAddress=support@fortinet.com
*
   SSL certificate verify result: self signed certificate in certificate chain (19),
continuing anyway.
} [5 bytes data]
> GET /test.doc HTTP/1.1
> Host: 172.16.200.144
> User-Agent: curl/7.64.1
> Accept: */*
>
{ [5 bytes data]
< HTTP/1.1 200 OK
< Date: Sat, 12 Jun 2021 00:32:11 GMT
< Server: Apache/2.4.37 (Ubuntu)
< Upgrade: h2,h2c
< Connection: Upgrade
< Last-Modified: Wed, 05 May 2021 21:59:49 GMT
< ETag: "4c00-5c19c504b63f4"
< Accept-Ranges: bytes
< Content-Length: 19456
< Content-Type: application/msword
<
{ [5 bytes data]
100 19456
           100 19456
                        0
                              0
                                  137k
                                            0 --:--:-- --:--:-- --:--:--
                                                                         138k
* Connection #0 to host 172.16.200.144 left intact
* Closing connection 0
```

<!-- page 527 -->
### Example 2

In this example, an external proxy is added to the configuration in Example 1.

**To reconfigure FGT_A:**

```
config firewall profile-protocol-options
    edit "protocol"
        config http
            set ports 80 8080
            unset options
            unset post-lang
        end
    next
end
```

**To reconfigure FGT_D:**

**1.** Configure a new firewall policy for traffic passing from port27 to port29:

```
config firewall policy
    edit 1
        set name "WANOPT-B"
        set srcintf "port27"
        set dstintf "port29"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set wanopt enable
        set wanopt-detection passive
        set nat enable
    next
end
```

<!-- page 528 -->
**2.** Configure a proxy policy for traffic on destination interface port29:

```
config firewall proxy-policy
    edit 100
        set proxy wanopt
        set dstintf "port29"
        set srcaddr "all"
        set dstaddr "all"
        set service "ALL"
        set action accept
        set schedule "always"
        set profile-protocol-options "protocol"
        set ssl-ssh-profile "ssl"
    next
end
```

**To confirm that HTTPS traffic is still being accelerated:**

**1.** On the client PC, curl the same 10MB test sample through the explicit proxy:

```
root@client:/tmp# curl -x 100.100.100.174:8080 -v -k https://172.16.200.144/test_10M.pdf -O
  % Total
             % Received % Xferd
                                 Average Speed
                                                Time
                                                        Time
                                                                 Time
                                                                       Current
                                 Dload
                                        Upload
                                                Total
                                                        Spent
                                                                 Left
                                                                       Speed
100 9865k
           100 9865k
                        0
                              0
                                  663k
                                            0
                                               0:00:01
                                                       0:00:01 --:--:-- 1526k
```

It takes less than a second to finish the download.

## Agentless NTLM authentication for web proxy

Agentless Windows NT LAN Manager (NTLM) authentication includes support for the following items:

- Multiple servers

- Individual users

You can use multiple domain controller servers for the agentless NTLM. They can be used for load balancing and high service stability.

You can also use user-based matching in groups for Kerberos and agentless NTLM. In these scenarios, FortiOS matches the user's group information from an LDAP server.

<!-- page 529 -->

**To support multiple domain controllers for agentless NTLM using the CLI:**

**1.** Configure an LDAP server:

```
config user ldap
    edit "ldap-kerberos"
        set server "172.18.62.177"
        set cnid "cn"
        set dn "dc=fortinetqa,dc=local"
        set type regular
        set username "CN=root,CN=Users,DC=fortinetqa,DC=local"
        set password *********
    next
end
```

**2.** Configure multiple domain controllers:

```
config user domain-controller
    edit "dc1"
        set ip-address 172.18.62.177
        config extra-server
            edit 1
                set ip-address 172.18.62.220
            next
        end
        set ldap-server "ldap-kerberos"
    next
end
```

**3.** Create an authentication scheme and rule:

```
config authentication scheme
    edit "au-ntlm"
        set method ntlm
        set domain-controller "dc1"
    next
end
config authentication rule
    edit "ru-ntlm"
        set srcaddr "all"
        set ip-based disable
        set active-auth-method "au-ntlm"
    next
end
```

**4.** In the proxy policy, append the user group for authorization:

```
config firewall proxy-policy
    edit 1
        set proxy explicit-web
        set dstintf "port1"
        set srcaddr "all"
        set dstaddr "all"
        set service "web"
        set action accept
        set schedule "always"
        set groups "ldap-group"
        set utm-status enable
        set av-profile "av"
        set ssl-ssh-profile "deep-custom"
    next
end
```

<!-- page 530 -->
This configuration uses a round-robin method. When the first user logs in, the FortiGate sends the authentication request to the first domain controller. Later when another user logs in, the FortiGate sends the authentication request to another domain controller. **5.** Verify the behavior after the user successfully logs in:

```
# diagnose wad user list
ID: 1825, IP: 10.1.100.71, VDOM: vdom1
    user name
                : test1
    duration
                : 497
    auth_type
                : Session
    auth_method : NTLM
    pol_id
                : 1
                      g_id
                                  : 5
    user_based
                : 0
                      e
    xpire
               : 103
    LAN:
        bytes_in=2167 bytes_out=7657
    WAN:
        bytes_in=3718 bytes_out=270
```

**To support individual users for agentless NTLM using the CLI:**

**1.** Configure an LDAP server:

```
config user ldap
    edit "ldap-kerberos"
        set server "172.18.62.177"
        set cnid "cn"
        set dn "dc=fortinetqa,dc=local"
        set type regular
        set username "CN=root,CN=Users,DC=fortinetqa,DC=local"
        set password *********
    next
end
```

**2.** Configure the user group and allow user-based matching:

```
config user group
    edit "ldap-group"
        set member "ldap" "ldap-kerberos"
        config match
            edit 1
                set server-name "ldap-kerberos"
                set group-name "test1"
            next
        end
    next
end
```

<!-- page 531 -->
**3.** Create an authentication scheme and rule:

```
config authentication scheme
    edit "au-ntlm"
        set method ntlm
        set domain-controller "dc1"
    next
end
config authentication rule
    edit "ru-ntlm"
        set srcaddr "all"
        set ip-based disable
        set active-auth-method "au-ntlm"
    next
end
```

**4.** In the proxy policy, append the user group for authorization:

```
config firewall proxy-policy
    edit 1
        set proxy explicit-web
        set dstintf "port1"
        set srcaddr "all"
        set dstaddr "all"
        set service "web"
        set action accept
        set schedule "always"
        set groups "ldap-group"
        set utm-status enable
        set av-profile "av"
        set ssl-ssh-profile "deep-custom"
    next
end
```

This implementation lets you configure a single user instead of a whole group. The FortiGate will now allow the user named `test1`.

**To verify the configuration using the CLI:**

```
diagnose wad user list
    ID: 1827, IP: 10.1.15.25, VDOM: vdom1
    user name
                : test1
    duration
                : 161
    auth_type
                : Session
    auth_method : NTLM
    pol_id
                : 1
    g_id
                : 5
    user_based
                : 0
    expire
                : 439
    LAN:
            bytes_in=1309 bytes_out=4410
      WAN:
            bytes_in=2145 bytes_out=544
```

<!-- page 532 -->
## Multiple LDAP servers in Kerberos keytabs and agentless NTLM domain controllers

Multiple LDAP servers can be configured in Kerberos keytabs and agentless NTLM domain controllers for multi-forest deployments.

**To use multiple LDAP servers in Kerberos keytabs and agentless NTLM domain controllers:**

**1.** Add multiple LDAP servers:

```
config user ldap
    edit "ldap-kerberos"
        set server "172.16.200.98"
        set cnid "cn"
        set dn "dc=fortinetqa,dc=local"
        set type regular
        set username "CN=root,CN=Users,DC=fortinetqa,DC=local"
        set password xxxxxxxxx
    next
    edit "ldap-two"
        set server "172.16.106.128"
        set cnid "cn"
        set dn "OU=Testing,DC=ad864r2,DC=com"
        set type regular
        set username "cn=Testadmin,cn=users,dc=AD864R2,dc=com"
        set password xxxxxxxxx
    next
end
```

**2.** Configure a Kerberos keytab entry that uses both LDAP servers:

```
  config user krb-keytab
     edit "http_service"
         set pac-data disable
         set principal "HTTP/FGT.FORTINETQA.LOCAL@FORTINETQA.LOCAL"
         set ldap-server "ldap-kerberos" "ldap-two"
         set keytab xxxxxxxxx
    next
end
```

<!-- page 533 -->
**3.** Configure a domain controller that uses both LDAP servers:

```
config user domain-controller
    edit "dc1"
        set ip-address 172.16.200.98
        set ldap-server "ldap-two" "ldap-kerberos"
    next
end
```

## Learn client IP addresses

Learning the actual client IP addresses is imperative for authorization. This function identifies the real client IP address when there is a NATing device between the FortiGate and the client.

```
config web-proxy global
    set learn-client-ip {enable | disable}
    set learn-client-ip-from-header {true-client-ip | x-real-ip | x-forwarded-for}
    set learn-client-ip-srcaddr <address> ... <address>
end
```

| `learn-client-ip {enable \|` `disable}` | Enable/disable learning the client's IP address from headers. |
|---|---|
| `learn-client-ip-from-header` `{true-client-ip \| x-` `real-ip \| x-forwarded-` `for}` | Learn client IP addresses from the specified headers. |
| `learn-client-ip-srcaddr` `<address> ...` `<address>` | The source address names. |

### Example

In this example, the real client IP address is used to match a policy for FSSO authentication.

**To enable learning the client IP address:**

```
config web-proxy global
    set proxy-fqdn "default.fqdn"
    set webproxy-profile "default"
    set learn-client-ip enable
       set learn-client-ip-from-header x-forwarded-for
    set learn-client-ip-srcaddr "all"
end
```

<!-- page 534 -->
**To configure the proxy policy:**

```
config firewall proxy-policy
    edit 1
        set proxy explicit-web
        set dstintf "mgmt1"
        set srcaddr "all"
        set dstaddr "all"
        set service "w"
        set action accept
        set schedule "always"
        set groups "fsso1"
        set utm-status enable
        set av-profile "default"
        set dlp-profile "default"
        set profile-protocol-options "default"
        set ssl-ssh-profile "deep-inspection"
    next
end
```

**To configure the authentication scheme and rule:**

```
config authentication scheme
    edit "scheme1"
        set method fsso
    next
end
config authentication rule
    edit "rule1"
        set srcaddr "all"
        set sso-auth-method "scheme1"
    next
end
```

## Explicit proxy authentication over HTTPS

When a HTTP request requires authentication in an explicit proxy, the authentication can be redirected to a secure HTTPS captive portal. Once authentication is complete, the client can be redirected back to the original destination over HTTP.

### Example

A user visits a website via HTTP through the explicit web proxy on a FortiGate. The user is required to authenticate by either basic or form IP-based authentication for the explicit web proxy service. The user credentials need to be transmitted over the networks in a secured method over HTTPS rather than in plain text. The user credentials are protected by redirecting the client to a captive portal of the FortiGate over HTTPS for authentication where the user credentials are encrypted and transmitted over HTTPS.

<!-- page 535 -->

In this example, explicit proxy authentication over HTTPS is configured with form IP-based authentication. Once configured, you can enable authorization for an explicit web proxy by configuring users or groups in the firewall proxy policy.

**To configure explicit proxy authentication over HTTPS:**

**1.** Configure the authentication settings:

```
config authentication setting
    set captive-portal-type fqdn
    set captive-portal "fgt-cp"
    set auth-https enable
end
```

**2.** Configure the authentication scheme:

```
config authentication scheme
    edit "form"
        set method form
        set user-database "local-user-db"
    next
end
```

**3.** Configure the authentication rule:

```
config authentication rule
    edit "form"
        set srcaddr "all"
        set active-auth-method "form"
    next
end
```

If a session-based basic authentication method is used, enable `web-auth-cookie`.

**4.** Configure the firewall address:

```
config firewall address
    edit "fgt-cp"
        set type fqdn
        set fqdn "fgt.fortinetqa.local"
    next
end
```

**5.** Configure the interface:

<!-- page 536 -->

```
config system interface
    edit "port10"
        set ip 10.1.100.1 255.255.255.0
        set explicit-web-proxy enable
        set proxy-captive-portal enable
    next
end
```

**6.** Configure a firewall proxy policy with users or groups (see Explicit web proxy on page 454).

### Verification

When a client visits a HTTP website, the client will be redirected to the captive portal for authentication by HTTPS. For example, the client could be redirected to a URL by a HTTP 303 message similar to the following:

*HTTP/1.1 303 See Other*

*Connection: close*

*Content-Type: text/html*

*Cache-Control: no-cache*

*Location:* *https://fgt.fortinetqa.local:7831/XX/YY/ZZ/cpauth?scheme=http&4Tmthd=0&host=172.16.200.46&port=80&rul* *e=75&uri=Lw==&*

*Content-Length: 0*

The captive portal URL used for authentication is *https://fgt.fortinetqa.local:7831/...*. Once the authentication is complete with all user credentials protected by HTTPS, the client is redirected to the original HTTP website they intended to visit.

## mTLS client certificate authentication

FortiGate supports client certificate authentication used in mutual Transport Layer Security (mTLS) communication between a client and server. Clients are issued certificates by the CA, and an access proxy configured on the FortiGate uses the new certificate method in the authentication scheme to identify and approve the certificate provided by the client when they try to connect to the access proxy. The FortiGate can also add the HTTP header X-Forwarded-Client-Cert to forward the certificate information to the server.

### Examples

In these examples, the access proxy VIP IP address is 10.1.100.200.

<!-- page 537 -->

### Example 1

In this example, clients are issued unique client certificates from your CA. The FortiGate authenticates the clients by their user certificate before allowing them to connect to the access proxy. The access server acts as a reverse proxy for the web server that is behind the FortiGate.

This example assumes that you have already obtained the public CA certificate from your CA, the root CA of the client certificate has been imported (`CA_Cert_1`), and the client certificate has been distributed to the endpoints.

**To configure the FortiGate:**

**1.** Configure user authentication. Both an authentication scheme and rule must be configured, as the authentication is applied on the access proxy:

```
config authentication scheme
    edit "mtls"
        set method cert
        set user-cert enable
    next
end
config authentication rule
    edit "mtls"
        set srcintf "port2"
        set srcaddr "all"
        set dstaddr "all"
        set active-auth-method "mtls"
    next
end
```

**2.** Select the CA or CAs used to verify the client certificate:

```
config authentication setting
    set user-cert-ca "CA_Cert_1"
end
```

**3.** Configure the users. Users can be matched based on either the common-name on the certificate or the trusted issuer.

- Verify the user based on the common name on the certificate:

```
config user certificate
    edit "single-certificate"
        set type single-certificate
        set common-name "client.fortinet.com"
    next
end
```

- Verify the user based on the CA issuer:

```
config user certificate
    edit "trusted-issuer"
        set type trusted-issuer
        set issuer "CA_Cert_1"
    next
end
```

<!-- page 538 -->
**4.** Configure the access proxy VIP. The SSL certificate is the server certificate that is presented to the user as they connect. To request the client certificate for authentication, `client-cert` is enabled:

```
config firewall vip
    edit "mTLS"
        set type access-proxy
        set extip 10.1.100.200
        set extintf "port2"
        set server-type https
        set empty-cert-action accept
        set client-cert enable
        set extport 443
        set ssl-certificate "Fortinet_SSL"
    next
end
```

**5.** Configure the access proxy policy, including the real server to be mapped:

```
config firewall access-proxy
    edit "mTLS-access-proxy"
        set vip "mTLS"
        config api-gateway
            edit 1
                config realservers
                    edit 1
                        set ip 172.16.200.44
                    next
                end
            next
        end
    next
end
```

**6.** Configure the proxy policy to apply authentication and the security profile, selecting the appropriate user object depending on the user type:

```
config firewall proxy-policy
    edit 3
        set proxy access-proxy
        set access-proxy "mTLS-access-proxy"
        set srcintf "port2"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set users {"single-certificate" | "trusted-issuer"}
        set utm-status enable
        set ssl-ssh-profile "deep-inspection-clone"
        set av-profile "av"
    next
end
```

<!-- page 539 -->
**To verify the results:**

**1.** In a web browser, access the VIP address. This example uses Chrome. **2.** When prompted, select the client certificate, then click *OK*.

**3.** Click *Certificate information* to view details about the certificate.

**4.** On the FortiGate, check the traffic logs.

- If client certificate authentication passes:

```
1: date=2021-06-03 time=15:48:36 eventtime=1622760516866635697 tz="-0700"
logid="0000000010" type="traffic" subtype="forward" level="notice" vd="vdom1"
srcip=10.1.100.11 srcport=45532 srcintf="port2" srcintfrole="undefined"
dstcountry="Reserved" srccountry="Reserved" dstip=172.16.200.44 dstport=443
dstintf="vdom1" dstintfrole="undefined" sessionid=154900 service="HTTPS"
wanoptapptype="web-proxy" proto=6 action="accept" policyid=3 policytype="proxy-policy"
poluuid="af5e2df2-c321-51eb-7d5d-42fa58868dcb" duration=0 user="single-certificate"
wanin=2550 rcvdbyte=2550 wanout=627 lanin=4113 sentbyte=4113 lanout=2310
appcat="unscanned"
```

<!-- page 540 -->
- If the CA issuer is used to verify the client:

```
1: date=2021-06-03 time=15:43:02 eventtime=1622760182384776037 tz="-0700"
logid="0000000010" type="traffic" subtype="forward" level="notice" vd="vdom1"
srcip=10.1.100.11 srcport=45514 srcintf="port2" srcintfrole="undefined"
dstcountry="Reserved" srccountry="Reserved" dstip=10.1.100.200 dstport=443 dstintf="vdom1"
dstintfrole="undefined" sessionid=153884 service="HTTPS" wanoptapptype="web-proxy" proto=6
action="accept" policyid=3 policytype="proxy-policy" poluuid="af5e2df2-c321-51eb-7d5d-
42fa58868dcb" duration=0 user="trusted-issuer" wanin=0 rcvdbyte=0 wanout=0 lanin=4089
sentbyte=4089 lanout=7517 appcat="unscanned" utmaction="block" countweb=1 crscore=30
craction=8 utmref=65535-0
```

- If the client certificate authentication fails, and the traffic is blocked:

```
1: date=2021-06-03 time=15:45:53 eventtime=1622760353789703671 tz="-0700"
logid="0000000013" type="traffic" subtype="forward" level="notice" vd="vdom1"
srcip=10.1.100.11 srcport=45518 srcintf="port2" srcintfrole="undefined"
dstip=172.16.200.44 dstport=443 dstintf="vdom1" dstintfrole="undefined"
srccountry="Reserved" dstcountry="Reserved" sessionid=154431 proto=6 action="deny"
policyid=0 policytype="proxy-policy" user="single-certificate" service="HTTPS"
trandisp="noop" url="https://10.1.100.200/" agent="curl/7.68.0" duration=0 sentbyte=0
rcvdbyte=0 sentpkt=0 rcvdpkt=0 appcat="unscanned" crscore=30 craction=131072
crlevel="high" msg="Traffic denied because of explicit proxy policy"
```

### Example 2

In this example, the same configuration as in Example 1 is used, with a web proxy profile added to enable adding the client certificate to the HTTP header X-Forwarded-Client-Cert. The header is then forwarded to the server.

**To configure the FortiGate:**

**1.** Repeat steps 1 to 6 of Example 1, using the common name on the certificate to verify the user. **2.** Configure a web proxy profile that adds the HTTP x-forwarded-client-cert header in forwarded requests:

```
config web-proxy profile
    edit "mtls"
        set header-x-forwarded-client-cert add
    next
end
```

**3.** Configure the proxy policy to apply authentication, the security profile, and web proxy profile:

```
config firewall proxy-policy
    edit 3
        set uuid af5e2df2-c321-51eb-7d5d-42fa58868dcb
        set proxy access-proxy
        set access-proxy "mTLS-access-proxy"
        set srcintf "port2"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set logtraffic all
        set users "single-certificate"
        set webproxy-profile "mtls"
        set utm-status enable
        set ssl-ssh-profile "deep-inspection-clone"
        set av-profile "av"
    next
end
```

<!-- page 541 -->
**To verify the results:**

The WAD debug shows that the FortiGate adds the client certificate information to the HTTP header. The added header cannot be checked using the sniffer, because the FortiGate encrypts the HTTP header to forward it to the server.

**1.** Enable WAD debug on all categories:

```
# diagnose wad debug enable category all
```

**2.** Set the WAD debug level to verbose:

```
# diagnose wad debug enable level verbose
```

**3.** Enable debug output:

```
# diagnose debug enable
```

**4.** Check the debug output.

- When the FortiGate receives the client HTTP request:

```
[0x7fc8d4bc4910] Received request from client: 10.1.100.11:45544
GET / HTTP/1.1
Host: 10.1.100.200
User-Agent: curl/7.68.0
Accept: */*
```

- When the FortiGate adds the client certificate in to the HTTP header and forwards the client HTTP request:

```
[0x7fc8d4bc4910] Forward request to server:
GET / HTTP/1.1
Host: 172.16.200.44
User-Agent: curl/7.68.0
Accept: */*
X-Forwarded-Client-Cert: -----BEGIN CERTIFICATE-----
MIIFXzCCA0egAwI...aCFHDHlR+wb39s=
-----END CERTIFICATE-----
-----BEGIN CERTIFICATE-----
MIIFpTCCA42gAwI...OtDtetkNoFLbvb
-----END CERTIFICATE-----
```

<!-- page 542 -->
## CORS protocol in explicit web proxy when using session-based, cookie-enabled,...

The FortiGate explicit web proxy supports the Cross-Origin Resource Sharing (CORS) protocol, which allows the FortiGate to process a CORS preflight request and an actual CORS request properly, in addition to a simple CORS request when using session-based, cookie-enabled, and captive portal-enabled SAML authentication. This allows a FortiGate explicit web proxy user with this specific configuration to properly view a web page requiring CORS with domains embedded in it other than its own domain.

**To configure the FortiGate:**

**1.** Configure the authentication rule:

```
config authentication rule
    edit "saml"
        set srcaddr "all"
        set ip-based disable
        set active-auth-method "saml"
        set web-auth-cookie enable
    next
end
```

**2.** Configure the captive portal:

```
config authentication setting
    set captive-portal "fgt9.myqalab.local"
end
```

<!-- page 543 -->
**3.** Configure the proxy policy

```
config firewall proxy-policy
    edit 3
        set proxy explicit-web
        set dstintf "port9"
        set srcaddr "all"
        set dstaddr "all"
        set service "webproxy"
        set action accept
        set schedule "always"
        set logtraffic all
        set groups "ldap-group-saml"
        set utm-status enable
        set profile-protocol-options "protocol"
        set ssl-ssh-profile "deep-custom"
        set av-profile "av"
        set application-list "fff"
    next
end
```

### CORS request scenarios

### Preflight CORS request

The client sends the initial CORS preflight request (`OPTIONS` with the origin header) to the web server through FortiGate's web proxy and receives a CORS `200 OK` response (with headers, such as `Access-Control-Allow-Origin`). The FortiGate will not redirect the client to the captive capital for authentication:

```
> OPTIONS /bidRequest HTTP/1.1
> Host: c2shb.pubgw.yahoo.com
> User-Agent: curl/7.61.1
> Accept: */*
> Access-Control-Request-Method: GET
> Access-Control-Request-Headers: content-type,x-openrtb-version
> Origin: https://www.cnn.com
...
< HTTP/1.1 200 OK
< Date: Thu, 19 May 2022 01:49:17 GMT
< Content-Length: 0
< Server: ATS/9.1.0.46
< Access-Control-Allow-Origin: https://www.cnn.com
< Access-Control-Allow-Methods: GET,POST,OPTIONS
< Access-Control-Allow-Headers: X-Requested-With,Content-Type,X-Openrtb-Version
< Access-Control-Allow-Credentials: true
< Access-Control-Max-Age: 600
< Age: 0
< Connection: keep-alive
< Set-Cookie: A3=d=AQABBB2ihWICEIUyD_Du5ol8tMdKKWxspR8FEgEBAQHzhmKPYgAAAAAA_
eMAAA&S=AQAAAlU0dAheQx6euvcPs8ErK4I; Expires=Fri, 19 May 2023 07:49:17 GMT; Max-Age=31557600;
Domain=.yahoo.com; Path=/; SameSite=None; Secure; HttpOnly
```

<!-- page 544 -->
### Real CORS request

Once the initial preflight request for the client is successful, the client sends the real CORS request (`GET` request with origin header) to the FortiGate, The FortiGate then replies with a 30x response to redirect the client to the captive portal. The 30x response includes CORS headers such as `Access-Control-Allow-Origin`:

```
> GET /bidRequest HTTP/1.1
> Host: c2shb.pubgw.yahoo.com
> User-Agent: curl/7.61.1
> Accept: */*
> Origin: https://www.cnn.com
...
< HTTP/1.1 303 See Other
< Access-Control-Max-Age: 1
< Access-Control-Allow-Origin: https://www.cnn.com
< Access-Control-Allow-Credentials: true
< Set-Cookie: FTNT-EP-
FG900D3915800054=pqWlpdswdcCnpaWli6WlpcjEwszGmJbGksbBwMCVwcPBlpKRnMGTl52QxJeUwYPW18aYlJWLlIuUlZWLl
JalpQ==; Path=/; Domain=.pubgw.yahoo.com; HttpOnly; SameSite=None; Secure
< Connection: close
< Content-Type: text/html
< Cache-Control: no-cache
< Location:
https://fgt9.myqalab.local:7831/test/saml/login/?cptype=ckauth&scheme=https&4Tmthd=0&host=c2shb.pu
bgw.yahoo.com&port=443&rule=98&uri=L2JpZFJlcXVlc3Q=&cdata=pqWlpdswdcCnpaWli6WlpcjEwszGmJbGksbBwMCV
wcPBlpKRnMGTl52QxJeUwYPW18aYlJWLlIuUlZWLlJalpQ==
< Content-Length: 0
```

### Redirection to captive portal

Once the client's real CORS request is redirected to the captive portal, the client senda another preflight to the captive portal. The captive portal then replies with a 20x response, which includes CORS headers such as `Access-Control-Allow-Origin`:

```
> OPTIONS
/test/saml/login/?cptype=ckauth&scheme=https&4Tmthd=1&host=gql.reddit.com&port=443&rule=98&uri=Lw=
=&cdata=pqWlpQM5dcCnpaWliqWlpcjEwszGmJbGksbAk5WTl8aTwJDGnJ2Tl52QxpHDkYPW18aYlJWLlIuUlZWLlJGWpQ==
HTTP/1.1
> Host: fgt9.myqalab.local:7831
> Connection: keep-alive
> Accept: */*
> Access-Control-Request-Method: GET
> Access-Control-Request-Headers: authorization,content-type,x-reddit-compression,x-reddit-loid,x-
reddit-session
> Origin: null
> User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko)
Chrome/100.0.4896.75 Safari/537.36 Edg/100.0.1185.36
> Sec-Fetch-Mode: cors
> Sec-Fetch-Site: cross-site
> Sec-Fetch-Dest: empty
> Referer: https://www.reddit.com/
> Accept-Encoding: gzip, deflate, br
> Accept-Language: en-US,en;q=0.9
...
< HTTP/1.1 204 No Content
< Access-Control-Max-Age: 86400
< Access-Control-Allow-Methods: GET
< Access-Control-Allow-Headers: authorization,content-type,x-reddit-compression,x-reddit-loid,x-
reddit-session
< Access-Control-Allow-Origin: null
< Access-Control-Allow-Credentials: true
```

<!-- page 545 -->
### Simple CORS request

If a simple CORS request (no preflight request sent before it) is used, when the FortiGate receives the simple request, it replies with a 30x response that includes CORS headers, such as `Access-Control-Allow-Origin`:

```
> Host: www.yahoo.com
> User-Agent: curl/7.61.1
> Accept: */*
> Origin: https://www.cnn.com
...
< HTTP/1.1 303 See Other
< Access-Control-Max-Age: 1
< Access-Control-Allow-Origin: https://www.cnn.com
< Access-Control-Allow-Credentials: true
< Set-Cookie: FTNT-EP-
FG900D3915800000=pqWlpaw7dcCnpaWli6WlpcjEwszGmJbGksbAkpOcxMDDlpbGlMSTl52QwcGcl4PW18aYlJWLlIuUlZWLl
JalpQ==; Path=/; Domain=.yahoo.com; HttpOnly; SameSite=None; Secure
< Connection: close
< Content-Type: text/html
< Cache-Control: no-cache
< Location:
https://fgt9.myqalab.local:7831/test/saml/login/?cptype=ckauth&scheme=https&4Tmthd=0&host=www.yaho
o.com&port=443&rule=98&uri=Lw==&cdata=pqWlpaw7dcCnpaWli6WlpcjEwszGmJbGksbAkpOcxMDDlpbGlMSTl52QwcGc
l4PW18aYlJWLlIuUlZWLlJalpQ==
< Content-Length: 0
```

## Display CORS content in an explicit proxy environment

Webpages can display Cross-Origin Resource Sharing (CORS) content in an explicit proxy environment when using session-based, cookie-enabled, and captive portal assisted authentication. This ensures that webpages are displayed correctly and improves the user experience.

```
config authentication rule
    edit <name>
        set web-auth-cookie enable
        set cors-stateful {enable | disable}
        set cors-depth <integer>
    next
end
```

<!-- page 546 -->
| `cors-stateful {enable \|` `disable}` | Enable/disable allowing CORS access (default = disable). This setting is only available when `web-auth-cookie` is enabled. |
|---|---|
| `cors-depth <integer>` | Set the depth to allow CORS access (1 - 8, default = 3). For example, when visiting domain A, the returned web page may refer the browser to a cross-origin domain B (depth of 1). When the browser visits domain B, the returned web content may further refer the browser to another cross-origin domain C (depth of 2). |

### Example

CORS access is enabled in this example. When a user access the Microsoft *Sign in* page using an explicit proxy, the page appears and the user can log in. This example assumes the web proxy and user group have already been configured, and that the proxy captive portal setting has been enabled on the appropriate interface.

**To view CORS content in an explicit proxy environment:**

**1.** Configure the authentication scheme:

```
config authentication scheme
    edit "form"
        set method form
        set user-database "local-user-db"
    next
end
```

**2.** Configure the authentication rule:

```
config authentication rule
    edit "form"
        set srcaddr "all"
        set ip-based disable
        set active-auth-method "form"
        set web-auth-cookie enable
        set cors-stateful enable
        set cors-depth 3
    next
end
```

**3.** Configure the captive portal:

```
config authentication setting
    set captive-portal "fgt9.myqalab.local"
end
```

**4.** Configure the proxy policy:

```
config firewall proxy-policy
    edit 1
        set proxy explicit-web
        set dstintf "port9"
        set srcaddr "all"
        set dstaddr "all"
        set service "webproxy"
        set action accept
        set schedule "always"
        set logtraffic all
        set groups "localgroup"
        set utm-status enable
        set ssl-ssh-profile "deep-custom"
        set av-profile "av"
    next
end
```

<!-- page 547 -->
**5.** Get a user to access login.microsoftonline.com trough the explicit web proxy. The *Sign in* page appears, and the user can log in.

If CORS access (`cors-stateful`) was disabled, the browser would load a blank page.

## HTTP connection coalescing and concurrent multiplexing for explicit proxy

HTTP connection coalescing and concurrent multiplexing allows multiple HTTP requests to share the same TCP three-way handshake when the destination IP is the same.

<!-- page 548 -->

**To configure the explicit web proxy:**

```
config web-proxy explicit
    set http-connection-mode {static | multiplex | serverpool}
end
```

| `http-connection-mode {static` `\| multiplex \|` `serverpool}` | Set the HTTP connection mode: • static: only one server connection exists during the proxy session (default). • multiplex: hold established connections until the proxy session ends. • serverpool: share established connections with other proxy sessions. |
|---|---|

### Example

In this example, multiple clients submit requests in HTTP. The requests hit the VIP address, and then FortiGate opens a session between itself (172.16.200.6) and the server (172.16.200.99). The coalescing occurs in this session as the multiple streams share the same session to connect to the same destination server.

**To configure connection coalescing and concurrent multiplexing with an explicit proxy:**

**1.** Configure the explicit web proxy:

```
config web-proxy explicit
    set status enable
    set http-incoming-port 8080
    set http-connection-mode serverpool
end
```

**2.** Enable explicit web proxy on port2:

```
config system interface
    edit "port2"
        set ip 10.1.100.6 255.255.255.0
        set explicit-web-proxy enable
    next
end
```

**3.** Configure the proxy policy:

<!-- page 549 -->

```
config firewall proxy-policy
    edit 1
        set proxy explicit-web
        set dstintf "port3"
        set srcaddr "all"
        set dstaddr "all"
        set service "web"
        set action accept
        set schedule "always"
        set srcaddr6 "all"
        set dstaddr6 "all"
        set utm-status enable
        set profile-protocol-options "default-clone"
        set ssl-ssh-profile "deep-inspection-clone"
    next
end
```

**4.** Get the clients to access the server through the explicit web proxy (10.1.100.6:8080). The FortiGate shares the first connection TCP three-way handshake with later connections that connect to same destination address. **5.** Verify the sniffer packet capture on the FortiGate server side. There is one TCP three-way handshake, but there are two HTTP connections.

**6.** Change the HTTP connection mode to static:

```
config web-proxy explicit
    set status enable
    set http-incoming-port 8080
    set http-connection-mode static
end
```

**7.** Verify the sniffer packet capture. This time, the FortiGate establishes a TCP connection for each client.

## Secure explicit proxy

Secure explicit web proxy with HTTPS connections is supported between web clients and the FortiGate.

<!-- page 550 -->

```
config web-proxy explicit
    set secure-web-proxy {disable | enable | secure}
    set secure-web-proxy-cert <certificate1> <certificate2> ...
    set ssl-dh-bits {768 | 1024 | 1536 | 2048}
end
```

| `secure-web-proxy {disable \|` `enable \| secure}` | Enable/disable/require the secure web proxy for HTTP and HTTPS session. • `disable`: disable secure web proxy (default) • `enable`: enable secure web proxy access, allowing both HTTPS and HTTP connections to the explicit proxy • `secure`: require secure web proxy access, allowing only HTTPS connections to the explicit proxy |
|---|---|
| `secure-web-proxy-cert` `<certificate1>` `<certificate2> ...` | Enter the names of the server certificates in the local certificate store of the FortiGate used to establish a TLS connection between the user’s browser and the FortiGate. Multiple server certificates can be configured, and different certificate types can be used. The SNI tries to match the right server certificate for the connection. If the SNI cannot not match with the certificates' CN or SAN, the first server certificate will be offered. |
| `ssl-dh-bits {768 \| 1024 \|` `1536 \| 2048}` | Set the bit size of Diffie-Hellman (DH) prime used in the DHE-RSA negotiation. • `768`: use 768-bit Diffie-Hellman prime • `1024`: use 1024-bit Diffie-Hellman prime • `1536`: use 1536-bit Diffie-Hellman prime • `2048`: use 2048-bit Diffie-Hellman prime (default) |

### Example

In this example, a Windows PC user configures an HTTPS URL (https://cp.myqalab.local) as the proxy address for the explicit web proxy. When the user opens a browser (such as Edge or Chrome), the browser will use the HTTPS URL to connect to the explicit web proxy and send any HTTP requests to the proxy over HTTPS. The certificate (server_cert) contains the explicit web proxy's name (cp.myqalab.local) as its CN, so the browser will accept this certificate for the TLS connection.

**To configure the Windows proxy settings:**

**1.** On the Windows PC, go to *Settings > Network & Internet > Proxy*. **2.** In the *Manual proxy setup* section configure the following: **a.** Enable *Use a proxy server*. **b.** Set the *Address* to *https://cp.myqalab.local*. **c.** Set the *Port* to *8080*.

<!-- page 551 -->

**d.** If needed, enter any addresses to exempt in the text box (use a semicolon to separate entries). **e.** Enable *Don't use the proxy server for local (intranet) addresses*.

**3.** Click *Save*.

**To configure the secure explicit web proxy:**

```
config web-proxy explicit
    set status enable
    set secure-web-proxy enable
    set ftp-over-http enable
    set socks enable
    set http-incoming-port 8080
    set secure-web-proxy-cert "server_cert"
    set socks-incoming-port 1080
    set ipv6-status enable
    set unknown-http-version best-effort
    set pac-file-server-status enable
    set pac-file-data "function FindProxyForURL(url, host) {
   // testtest
   return \"PROXY 10.1.100.1:8080\";
}
"
    set pac-file-through-https enable
end
```

**To verify the TLS connection:**

**1.** Perform a packet capture of HTTPS traffic between the web client and the web server. Wireshark is used in this example. **2.** Locate the exchange between the web client (10.1.100.13) and the explicit web proxy (10.1.100.1:8080):

<!-- page 552 -->

After the client initiates the TLS connection to the explicit web proxy with a client hello packet, the web proxy is able to respond appropriately with a server hello packet to establish a TLS connection first before any HTTP messages are exchanged, and all HTTP messages will be protected by the TLS connection.

## Secure explicit proxy with client certificates

The explicit web proxy policy can use client certificates for validation. In this example, a CA signs a client certificate. The client certificate is installed on an endpoint, and the root CA is imported to FortiGate. A web proxy policy is configured to require the client certificate.

When the user accesses a web site, the explicit web proxy policy uses the client certificate from the endpoint device to authenticate the user and grant access to the web site.

**To configure client certificates with explicit proxies:**

**1.** Prepare the certificate: **a.** Use a CA to sign the client certificate. **b.** Import the root CA certificate that signed the client certificate to FortiGate. In this scenario, the certificate is root_ca. **c.** Install the client certificate on an endpoint.

<!-- page 553 -->

**2.** Configure the explicit web-proxy policy to request the client certificate from the endpoint.

```
config web-proxy explicit
    set secure-web-proxy enable
    set secure-web-proxy-cert "proxy"
    set client-cert enable
    set empty-cert-action block
end
```

**3.** Configure verification of the client certificate with the root CA.

```
config authentication setting
    set user-cert-ca "root_ca"
end
```

When the user accesses a web site:

**1.** FortiGate requests client certificate authentication, and the web browser displays the available certificates. The user selects a client certificate (client2.fortinet.com) issued by the reqa.ftnt.com CA, and clicks *OK*.

**2.** Once the client certificate is successfully verified against the root CA certificate imported on the FortiGate, access to the web site is granted.

When the endpoint device fails to present a client certificate, a message is displayed, and access to the web site is blocked.

<!-- page 554 -->

## Explicit proxy logging

Explicit proxy traffic logging can be used to troubleshoot the HTTP proxy status for each HTTP transaction with the following:

- Monitor HTTP header requests and responses in the UTM web filter log. This requires an SSL deep inspection profile to be configured in the corresponding firewall policy.

- Log the explicit web proxy forward server name using `set log-forward-server`, which is disabled by default.

```
config web-proxy global
    set log-forward-server {enable | disable}
end
```

- Log TCP connection failures in the traffic log when a client initiates a TCP connection to a remote host through the FortiGate and the remote host is unreachable.

- Log HTTP transaction details

### Basic configuration

The following FortiGate configuration is used in the three explicit proxy traffic logging use cases in this topic.

**To configure the FortiGate:**

**1.** Configure the web proxy profile:

```
config web-proxy profile
    edit "header"
        config headers
            edit 1
                set name "test_request_header"
                set action monitor-request
            next
            edit 2
                set name "ETag"
                set action monitor-response
            next
        end
    next
end
```

<!-- page 555 -->
**2.** Enable forward server name logging in traffic:

```
config web-proxy global
    set proxy-fqdn "100D.qa"
    set log-forward-server enable
end
```

**3.** Configure the web filter banned word table to block any HTTP response containing the text, `works`:

```
config webfilter content
    edit 1
        set name "default"
        config entries
            edit "works"
                set status enable
                set action block
            next
        end
    next
end
```

**4.** Configure the web filter profile:

```
config webfilter profile
    edit "header"
        set feature-set proxy
        config web
            set bword-table 1
        end
        config ftgd-wf
            unset options
        end
        set log-all-url enable
        set extended-log enable
        set web-extended-all-action-log enable
    next
end
```

**5.** Configure the web proxy forwarding server:

<!-- page 556 -->

```
config web-proxy forward-server
    edit "fgt-b"
        set ip 172.16.200.20
    next
end
```

**6.** Configure the firewall policy:

```
config firewall policy
    edit 1
        set srcintf "port10"
        set dstintf "port9"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set webproxy-profile "header"
        set webproxy-forward-server "fgt-b"
        set ssl-ssh-profile "deep-inspection"
        set webfilter-profile "header"
        set logtraffic all
        set nat enable
    next
end
```

A firewall policy is used in this basic configuration example and the specific examples that follow. This feature also works for the explicit web proxy or transparent web proxy with proxy policies, and the configurations are similar:

- Example 1: apply the `web-proxy profile` and `webfilter profile` to the proxy policy.

- Example 2: apply the `webproxy-forward-server`.

### Example 1: monitoring HTTP header requests

In this example, the user wants to monitor some HTTP headers in HTTP messages forwarded through a FortiGate proxy (either transparent or explicit proxy with a firewall policy in proxy mode or a proxy policy). When the monitored headers are detected, they will be logged in the UTM web filter log.

In the web proxy profile configuration, the following HTTP headers are monitored:

- `test_request_header`: this is a user-customized HTTP header.

- `ETag`: this is a HTTP header returned by the web server's 200 OK response.

<!-- page 557 -->

Based on the web filter profile configuration, the monitored headers in the web proxy profile will only be logged when the HTTP response received by the FortiGate triggers a block action by the banned word table. The `log-all-url`, `extended-log`, and `web-extended-all-action-log` settings in the web filter profile must be enabled.

The following settings are required in the firewall policy:

- `set inspection-mode proxy`

- `set webproxy-profile "header"`

- `set ssl-ssh-profile "deep-inspection"`

- `set webfilter-profile "header"`

- `set logtraffic all`

**To verify the configuration:**

**1.** Send a HTTP request from the client:

```
curl -kv https://172.16.200.33 -H "test_request_header: aaaaa"
```

This command sends a HTTP request with the header `test_request_header: aaaaa` through the FortiGate. Since the response from the web server contains the word `works`, the response will be blocked by the web filter profile (`header`). During this process, two logs will be generated. **2.** On the FortiGate, check the traffic logs:

```
# execute log filter category 3
1: date=2023-04-19 time=19:01:19 eventtime=1681956079146481995 tz="-0700" logid="0314012288"
type="utm" subtype="webfilter" eventtype="content" level="warning" vd="vdom1" policyid=1
poluuid="4d8dc396-46e3-51ea-7f3f-ee328a5bd07b" policytype="policy" sessionid=40980
srcip=10.1.100.13 srcport=54512 srccountry="Reserved" srcintf="port10" srcintfrole="undefined"
srcuuid="6ce0b8ca-30ae-51ea-a388-ceacbb4fb045" dstip=172.16.200.33 dstport=443
dstcountry="Reserved" dstintf="port9" dstintfrole="undefined" dstuuid="6ce0b8ca-30ae-51ea-
a388-ceacbb4fb045" proto=6 httpmethod="GET" service="HTTPS" hostname="172.16.200.33"
agent="curl/7.61.1" profile="header" reqtype="direct" url="https://172.16.200.33/" sentbyte=0
rcvdbyte=0 direction="incoming" action="blocked" banword="works" msg="URL was blocked because
it contained banned word(s)." rawdata="[REQ] test_request_header=aaaaa||[RESP] Content-
Type=text/html|ETag=\"34-5b23b9d3b67f4\""
2: date=2023-04-19 time=19:01:19 eventtime=1681956079144896978 tz="-0700" logid="0319013317"
type="utm" subtype="webfilter" eventtype="urlmonitor" level="notice" vd="vdom1" policyid=1
poluuid="4d8dc396-46e3-51ea-7f3f-ee328a5bd07b" policytype="policy" sessionid=40980
srcip=10.1.100.13 srcport=54512 srccountry="Reserved" srcintf="port10" srcintfrole="undefined"
srcuuid="6ce0b8ca-30ae-51ea-a388-ceacbb4fb045" dstip=172.16.200.33 dstport=443
dstcountry="Reserved" dstintf="port9" dstintfrole="undefined" dstuuid="6ce0b8ca-30ae-51ea-
a388-ceacbb4fb045" proto=6 httpmethod="GET" service="HTTPS" hostname="172.16.200.33"
agent="curl/7.61.1" profile="header" action="passthrough" reqtype="direct"
url="https://172.16.200.33/" sentbyte=724 rcvdbyte=2769 direction="outgoing" msg="URL has been
visited" ratemethod="ip" cat=255 rawdata="[REQ] test_request_header=aaaaa"
```

Log 1 is for the blocked HTTP response that contains both monitored headers, `test_request_header` and `ETag`, and their values, `aaaaa` and `34-5b23b9d3b67f4`, respectively. Log 2 is for the HTTP request passing through the FortiGate proxy that contains `test_request_header` and its `aaaaa` value in the `rawdata` field.

<!-- page 558 -->

### Example 2: logging the explicit web proxy forward server name

In this example, the user wants to see the name of the web proxy forward server in the traffic log when the traffic is forwarded by a web proxy forward server.

In the global web proxy settings, `log-forward-server` must be enabled.

The following settings are required in the firewall policy:

- `set inspection-mode proxy`

- `set webproxy-forward-server "fgt-b"`

- `set logtraffic all`

When a HTTP request is sent through the FortiGate proxy, the request will be forwarded by the FortiGate to the upstream proxy (fgt-b), and the forward server's name will be logged in the traffic log.

**To verify the configuration:**

**1.** Send a HTTP request from the client:

```
curl -kv https://www.google.com
```

**2.** On the FortiGate, check the traffic logs:

```
# execute log filter category 3
1: date=2023-04-19 time=19:51:33 eventtime=1681959093510003961 tz="-0700" logid="0000000013"
type="traffic" subtype="forward" level="notice" vd="vdom1" srcip=10.1.100.13 srcport=49762
srcintf="port10" srcintfrole="undefined" dstip=142.250.217.100 dstport=443 dstintf="port9"
dstintfrole="undefined" srccountry="Reserved" dstcountry="United States" sessionid=43292
proto=6 action="client-rst" policyid=1 policytype="policy" poluuid="4d8dc396-46e3-51ea-7f3f-
ee328a5bd07b" service="HTTPS" trandisp="snat" transip=172.16.200.1 transport=49762
duration=120 sentbyte=0 rcvdbyte=37729 sentpkt=0 rcvdpkt=33 appcat="unscanned" wanin=3779
wanout=682 lanin=879 lanout=36005 fwdsrv="fgt-b" utmaction="block" countssl=1 utmref=65506-14
```

### Example 3: logging TCP connection failures

In this example, a client initiates a TCP connection to a remote network node through the FortiGate. The connection fails because the IP address or port of the remote node is unreachable. A `Connection Failed` message appears in the logs. In the firewall policy configuration, the `inspection-mode` can be set to either `proxy` or `flow` mode.

<!-- page 559 -->

Based on the basic FortiGate configuration used in examples 1 and 2, the forward server may need to be removed from the firewall policy if the forward server's TCP IP port is actually reachable. If the forward server proxy tries to set up back-to-back TCP connections with the downstream FortiGate and the remote server as in the case of deep-inspection, then when the client tries to connect to a remote node (even if the IP address or port is unreachable), the downstream FortiGate is able to establish a TCP connection with the upstream forward server, so there will be no `Connection Failed` message in the downstream FortiGate's log.

Currently, the `Connection Failed` message in the downstream FortiGate's log is visible for the case when there is an unreachable TCP port only when explicit web proxy with a proxy policy is configured. Therefore, the following example that makes use of a firewall policy demonstrates this log message is only supported for the unreachable IP address case.

**To verify the configuration:**

**1.** Send a HTTP request from the client to an unreachable IP:

```
curl -kv https://172.16.200.34
```

**2.** On the FortiGate, check the traffic logs:

```
# execute log filter category 3
1: date=2023-04-19 time=20:25:55 eventtime=1681961155100007061 tz="-0700" logid="0000000013"
type="traffic" subtype="forward" level="notice" vd="vdom1" srcip=10.1.100.13 srcport=52452
srcintf="port10" srcintfrole="undefined" dstip=172.16.200.34 dstport=443 dstintf="port9"
dstintfrole="undefined" srccountry="Reserved" dstcountry="Reserved" sessionid=44903 proto=6
action="server-rst" policyid=1 policytype="policy" poluuid="4d8dc396-46e3-51ea-7f3f-
ee328a5bd07b" service="HTTPS" trandisp="snat" transip=172.16.200.1 transport=52452 duration=20
sentbyte=180 rcvdbyte=164 sentpkt=3 rcvdpkt=3 appcat="unscanned" wanin=0 wanout=0 lanin=0
lanout=0 crscore=5 craction=262144 crlevel="low" msg="Connection Failed"
```

### Example 4: logging HTTP transaction details

HTTP transaction details are logged in a traffic log when HTTP traffic is routed through a proxy. After an HTTP transaction is proxied through the FortiGate, traffic logs of the http-transaction subtype are generated in addition to the forward subtype log. HTTP transaction logs are based on each transaction, such as an HTTP request and response pair. When there are multiple HTTP transactions completed over the TCP connection there will be multiple http-transaction logs and only one forward traffic log.

HTTP transaction logging can be enabled in explicit-web proxy, transparent-web proxy, access-proxy, and proxy-mode firewall policies.

<!-- page 560 -->

```
config firewall proxy-policy
    edit 1
        set proxy {explicit-web | transparent-web | access-proxy}
        logtraffic {utm | all}
        set log-http-transaction {enable | disable}
    next
end
config firewall policy
    edit 1
        set inspection-mode proxy
        logtraffic {utm | all}
        set log-http-transaction {enable | disable}
    next
end
```

One http-transaction log is generated for each HTTP transaction. A TCP connection can have multiple HTTP transactions, so there can be multiple http-transaction logs for one forward traffic log.

- Explicit-web proxy logs: In the http-transaction logs (logs 2 and 3), transaction information such as `httpmethod` and `statuscode` are recorded.

```
  1: date=2024-05-21 time=20:06:17 eventtime=1716347177537010993 tz="-0700" logid="0000000010"
  type="traffic" subtype="forward" level="notice" vd="vdom1" srcip=10.1.100.11 srcport=42694
  srcintf="port1" srcintfrole="undefined" dstcountry="Reserved" srccountry="Reserved"
  dstip=172.16.200.44 dstport=80 dstintf="port3" dstintfrole="undefined" sessionid=316483733
  service="HTTP" proxyapptype="web-proxy" proto=6 action="accept" policyid=1 policytype="proxy-
  policy" poluuid="1e1e0b2e-14c1-51ef-7b4c-6b789be487f2" trandisp="snat" transip=172.16.200.8
  transport=12204 duration=30 wanin=760 rcvdbyte=760 wanout=211 lanin=163 sentbyte=163
  lanout=36194 appcat="unscanned" utmaction="block" countav=1 utmref=65515-14
  2: date=2024-05-21 time=20:06:17 eventtime=1716347177536946272 tz="-0700" logid="0006000026"
  type="traffic" subtype="http-transaction" level="notice" vd="vdom1" srcip=10.1.100.11
  srcport=42694 dstip=172.16.200.44 dstport=80 sessionid=316483733 transid=50331679
  action="accept" policyid=1 policytype="proxy-policy" poluuid="1e1e0b2e-14c1-51ef-7b4c-
  6b789be487f2" url="http://172.16.200.44/eicar.com" agent="curl/7.68.0" duration=0 reqlength=86
  resplength=392 rcvdbyte=760 sentbyte=163 scheme="http" hostname="172.16.200.44"
  resptype="cached" httpmethod="GET"statuscode="403" reqtime=1716347177 resptime=0
  respfinishtime=1716347177 appcat="unscanned" utmaction="block" countav=1 utmref=65515-0
  3: date=2024-05-21 time=20:06:06 eventtime=1716347166400042072 tz="-0700" logid="0006000026"
  type="traffic" subtype="http-transaction" level="notice" vd="vdom1" srcip=10.1.100.11
  srcport=42694 dstip=172.16.200.44 dstport=80 sessionid=316483733 transid=50331678
  action="accept" policyid=1 policytype="proxy-policy" poluuid="1e1e0b2e-14c1-51ef-7b4c-
  6b789be487f2" url="http://172.16.200.44/" agent="curl/7.68.0" duration=0 reqlength=77
  resplength=368 rcvdbyte=368 sentbyte=77 scheme="http" hostname="172.16.200.44"
resptype="normal" httpmethod="GET"statuscode="200" reqtime=1716347166 resptime=1716347166
respfinishtime=1716347166 appcat="unscanned"
```

<!-- page 561 -->
When the EICAR test file in the response is blocked by utm-av, `utmref` information referring to the corresponding utm-av log is included:

```
# execute log detail 2 "65515-0"
1 logs found.
1 logs returned.
1: date=2024-05-21 time=20:06:17 eventtime=1716347177536848145 tz="-0700" logid="0211008192"
type="utm" subtype="virus" eventtype="infected" level="warning" vd="vdom1" policyid=1
poluuid="1e1e0b2e-14c1-51ef-7b4c-6b789be487f2" policytype="proxy-policy" msg="File is
infected." action="blocked" service="HTTP" sessionid=316483733 transid=50331679
srcip=10.1.100.11 dstip=172.16.200.44 srcport=42694 dstport=80 srccountry="Reserved"
dstcountry="Reserved" srcintf="port1" srcintfrole="undefined" dstintf="port3"
dstintfrole="undefined" proto=6 direction="incoming" filename="eicar.com"
quarskip="Quarantine-disabled" virus="EICAR_TEST_FILE" viruscat="Virus" dtype="av-engine"
itype="infected" ref="https://fortiguard.com/encyclopedia/virus/2172" virusid=2172
url="http://172.16.200.44/eicar.com" profile="av" agent="curl/7.68.0" httpmethod="GET"
analyticssubmit="false" crscore=50 craction=2 crlevel="critical"
```

- Forward traffic log and http-transaction logs for transparent-web proxy policy, access-proxy proxy policy, and proxy-mode firewall policy:

- Transparent-web proxy policy:

```
1: date=2024-05-23 time=23:22:36 eventtime=1716531756508124889 tz="-0700"
logid="0000000010" type="traffic" subtype="forward" level="notice" vd="vdom1"
srcip=10.1.100.11 srcport=34326 srcintf="port1" srcintfrole="undefined"
dstcountry="Reserved" srccountry="Reserved" dstip=172.16.200.44 dstport=443
dstintf="port3" dstintfrole="undefined" sessionid=90954 service="HTTPS" proxyapptype="web-
proxy" proto=6 action="accept" policyid=2 policytype="proxy-policy" poluuid="1f986ef4-
14c1-51ef-7d4f-fd482cefde73" trandisp="snat" transip=172.16.200.8 transport=34326
duration=0 wanin=3051 rcvdbyte=3051 wanout=618 lanin=842 sentbyte=842 lanout=4551
appid=40568 app="HTTPS.BROWSER" appcat="Web.Client" apprisk="medium" utmaction="allow"
countssl=2 utmref=65516-0
2: date=2024-05-23 time=23:22:36 eventtime=1716531756507534974 tz="-0700"
logid="0006000026" type="traffic" subtype="http-transaction" level="notice" vd="vdom1"
srcip=10.1.100.11 srcport=34326 dstip=172.16.200.44 dstport=443 sessionid=90954
transid=50331679 srcuuid="bdba900e-14c0-51ef-1328-c1b8329857ef" dstuuid="bdba900e-14c0-
51ef-1328-c1b8329857ef" action="accept" policyid=2 policytype="proxy-policy"
poluuid="1f986ef4-14c1-51ef-7d4f-fd482cefde73" url="https://172.16.200.44/"
agent="curl/7.68.0" duration=0 reqlength=38 resplength=185 rcvdbyte=3051 sentbyte=787
scheme="https" hostname="172.16.200.44" resptype="normal" httpmethod="GET"
statuscode="200" reqtime=1716531756 resptime=1716531756 respfinishtime=1716531756
appcat="unscanned"
```

- Access-proxy proxy policy:

<!-- page 562 -->

```
1: date=2024-05-23 time=23:24:10 eventtime=1716531850437771247 tz="-0700"
logid="0005000024" type="traffic" subtype="ztna" level="notice" vd="vdom1"
srcip=10.1.100.11 srcport=51076 srcintf="port1" srcintfrole="undefined"
dstcountry="Reserved" srccountry="Reserved" dstip=172.16.200.44 dstport=443
dstintf="port3" dstintfrole="undefined" sessionid=91243 service="HTTPS"
proxyapptype="http" proto=6 action="accept" policyid=3 policytype="proxy-policy"
poluuid="2853b1ba-195e-51ef-2e7c-93b136b9505a" duration=0 gatewayid=1 realserverid=1
vip="vip-ztna" accessproxy="ztna" clientdevicemanageable="unknown" clientcert="no"
wanin=2981 rcvdbyte=2981 wanout=712 lanin=824 sentbyte=824 lanout=2000 appcat="unscanned"
2: date=2024-05-23 time=23:24:10 eventtime=1716531850436959338 tz="-0700"
logid="0006000026" type="traffic" subtype="http-transaction" level="notice" vd="vdom1"
srcip=10.1.100.11 srcport=51076 dstip=172.16.200.44 dstport=443 sessionid=91243
transid=50331680 srcuuid="bdba900e-14c0-51ef-1328-c1b8329857ef" action="accept" policyid=3
policytype="proxy-policy" poluuid="2853b1ba-195e-51ef-2e7c-93b136b9505a"
url="https://a.ftnt.com/" agent="curl/7.68.0" duration=0 reqlength=36 resplength=185
rcvdbyte=2981 sentbyte=800 scheme="https" hostname="a.ftnt.com" resptype="normal"
httpmethod="GET" statuscode="200" reqtime=1716531850 resptime=1716531850
respfinishtime=1716531850 appcat="unscanned"
```

- Proxy-mode firewall policy:

```
1: date=2024-05-23 time=23:32:11 eventtime=1716532331148593220 tz="-0700"
logid="0000000013" type="traffic" subtype="forward" level="notice" vd="vdom1"
srcip=10.1.100.11 srcport=49424 srcintf="port1" srcintfrole="undefined"
dstip=172.16.200.44 dstport=443 dstintf="port3" dstintfrole="undefined"
srccountry="Reserved" dstcountry="Reserved" sessionid=92757 proto=6 action="close"
policyid=1 policytype="policy" poluuid="1ab9cbbc-14c1-51ef-55cd-4b90ff9a117a"
service="HTTPS" trandisp="snat" transip=172.16.200.8 transport=49424 duration=1
sentbyte=1406 rcvdbyte=5235 sentpkt=15 rcvdpkt=13 appcat="unscanned" wanin=3051 wanout=618
lanin=842 lanout=4551 utmaction="allow" countssl=2 utmref=65511-0
2: date=2024-05-23 time=23:32:10 eventtime=1716532330081764186 tz="-0700"
logid="0006000026" type="traffic" subtype="http-transaction" level="notice" vd="vdom1"
srcip=10.1.100.11 srcport=49424 dstip=172.16.200.44 dstport=443 sessionid=92757
transid=50331681 srcuuid="bdba900e-14c0-51ef-1328-c1b8329857ef" dstuuid="bdba900e-14c0-
51ef-1328-c1b8329857ef" action="pending" policyid=1 policytype="policy" poluuid="1ab9cbbc-
14c1-51ef-55cd-4b90ff9a117a" url="https://172.16.200.44/" duration=0 reqlength=38
resplength=185 rcvdbyte=3051 sentbyte=787 scheme="https" hostname="172.16.200.44"
resptype="normal" reqtime=1716532330 resptime=1716532330 respfinishtime=1716532330
appcat="unscanned"
```

For HTTPS with explicit-web proxy, there is an additional piece of http-transaction log for each CONNECT request and response:

```
3: date=2024-05-21 time=20:34:44 eventtime=1716348884524284243 tz="-0700" logid="0006000026"
type="traffic" subtype="http-transaction" level="notice" vd="vdom1" srcip=10.1.100.11
srcport=46030 dstip=172.16.200.44 dstport=443 sessionid=316483736 transid=50331683 action="accept"
policyid=1 policytype="proxy-policy" poluuid="1e1e0b2e-14c1-51ef-7b4c-6b789be487f2"
url="https://172.16.200.44/" agent="curl/7.68.0" duration=0 reqlength=118 resplength=0 rcvdbyte=0
sentbyte=118 scheme="https" hostname="172.16.200.44" resptype="generated" httpmethod="CONNECT"
statuscode="200" reqtime=1716348884 resptime=0 respfinishtime=1716348884 appcat="unscanned"
```

<!-- page 563 -->
For HTTPS with certificate-inspection or no inspection, there is only one http-transaction log for each TCP connection because the encrypted HTTP messages are not decrypted:

- Firewall policy:

```
2: date=2024-05-23 time=21:38:56 eventtime=1716525535340969183 tz="-0700" logid="0006000026"
type="traffic" subtype="http-transaction" level="notice" vd="vdom1" srcip=10.1.100.11
srcport=46462 dstip=172.16.200.44 dstport=443 sessionid=70593 transid=1 srcuuid="bdba900e-
14c0-51ef-1328-c1b8329857ef" dstuuid="bdba900e-14c0-51ef-1328-c1b8329857ef" policyid=1
policytype="policy" poluuid="1ab9cbbc-14c1-51ef-55cd-4b90ff9a117a" url="172.16.200.44"
duration=0 reqlength=842 resplength=3100 rcvdbyte=3100 sentbyte=842 scheme="https"
hostname="172.16.200.44" resptype="N/A" reqtime=1716525535 resptime=1716525535
respfinishtime=1716525535 appcat="unscanned"
```

- Explicit-web proxy policy:

```
2: date=2024-05-23 time=21:36:18 eventtime=1716525378802239534 tz="-0700" logid="0006000026"
type="traffic" subtype="http-transaction" level="notice" vd="vdom1" srcip=10.1.100.11
srcport=56986 dstip=172.16.200.44 dstport=443 sessionid=1369348242 transid=50331673
action="accept" policyid=1 policytype="proxy-policy" poluuid="1e1e0b2e-14c1-51ef-7b4c-
6b789be487f2" url="https://172.16.200.44/" agent="curl/7.68.0" duration=0 reqlength=118
resplength=0 rcvdbyte=0 sentbyte=118 scheme="https" hostname="172.16.200.44"
resptype="generated" httpmethod="CONNECT" statuscode="200" reqtime=1716525378 resptime=0
respfinishtime=1716525378 appcat="unscanned"
```

For SOCKS proxy, there is one http-transaction log for each HTTP transaction per TCP connection:

```
1: date=2024-05-23 time=22:50:34 eventtime=1716529833463518327 tz="-0700" logid="0006000026"
type="traffic" subtype="http-transaction" level="notice" vd="vdom1" srcip=10.1.100.143
srcport=63744 dstip=34.107.221.82 dstport=80 sessionid=1369348358 transid=117441403
srcuuid="bdba900e-14c0-51ef-1328-c1b8329857ef" dstuuid="bdba900e-14c0-51ef-1328-c1b8329857ef"
action="pending" policyid=1 policytype="proxy-policy" poluuid="1e1e0b2e-14c1-51ef-7b4c-
6b789be487f2" url="http://detectportal.firefox.com/success.txt?ipv4" agent="Mozilla/5.0 (Windows
NT 10.0; Win64; x64; rv:125.0) Gecko/20100101 Firefox/125.0" duration=0 reqlength=305
resplength=216 rcvdbyte=7128 sentbyte=20143 scheme="http" hostname="detectportal.firefox.com"
resptype="normal" httpmethod="GET" statuscode="200" reqtime=1716529833 resptime=1716529833
respfinishtime=1716529833 appcat="unscanned"
2: date=2024-05-23 time=22:49:40 eventtime=1716529779381260298 tz="-0700" logid="0000000010"
type="traffic" subtype="forward" level="notice" vd="vdom1" srcip=10.1.100.143 srcport=63842
srcintf="port1" srcintfrole="undefined" dstcountry="Reserved" srccountry="Reserved"
dstip=172.16.200.44 dstport=80 dstintf="port3" dstintfrole="undefined" sessionid=1369348430
service="webproxy" proxyapptype="web-proxy" proto=6 action="accept" policyid=1 policytype="proxy-
policy" poluuid="1e1e0b2e-14c1-51ef-7b4c-6b789be487f2" trandisp="snat" transip=172.16.200.8
transport=16135 duration=0 wanin=392 rcvdbyte=392 wanout=356 lanin=725 sentbyte=725 lanout=71832
appcat="unscanned" utmaction="block" countav=1 utmref=65517-14
3: date=2024-05-23 time=22:49:40 eventtime=1716529779381204800 tz="-0700" logid="0006000026"
type="traffic" subtype="http-transaction" level="notice" vd="vdom1" srcip=10.1.100.143
srcport=63842 dstip=172.16.200.44 dstport=80 sessionid=1369348430 transid=117441401
srcuuid="bdba900e-14c0-51ef-1328-c1b8329857ef" dstuuid="bdba900e-14c0-51ef-1328-c1b8329857ef"
action="pending" policyid=1 policytype="proxy-policy" poluuid="1e1e0b2e-14c1-51ef-7b4c-
6b789be487f2" url="http://172.16.200.44/eicar.com" agent="Mozilla/5.0 (Windows NT 10.0; Win64;
x64; rv:125.0) Gecko/20100101 Firefox/125.0" duration=0 reqlength=356 resplength=392 rcvdbyte=392
sentbyte=725 scheme="http" hostname="172.16.200.44" resptype="cached" httpmethod="GET"
statuscode="403" reqtime=1716529779 resptime=0 respfinishtime=1716529779 appcat="unscanned"
utmaction="block" countav=1 utmref=65517-0
```

<!-- page 564 -->
UTM logs that do not belong to an HTTP transaction are only associated with the forward traffic log, and not the http-transaction log:

Only the forward traffic log is associated to the utm-ssl log by the `utmref`.

- forward traffic log:

```
1: date=2024-05-23 time=22:01:43 eventtime=1716526903039789335 tz="-0700" logid="0000000010"
type="traffic" subtype="forward" level="notice" vd="vdom1" srcip=10.1.100.11 srcport=57928
srcintf="port1" srcintfrole="undefined" dstcountry="Reserved" srccountry="Reserved"
dstip=172.16.200.44 dstport=443 dstintf="port3" dstintfrole="undefined" sessionid=1369348243
service="HTTPS" proxyapptype="web-proxy" proto=6 action="accept" policyid=1 policytype="proxy-
policy" poluuid="1e1e0b2e-14c1-51ef-7b4c-6b789be487f2" trandisp="snat" transip=172.16.200.8
transport=1837 duration=0 wanin=3051 rcvdbyte=3051 wanout=618 lanin=960 sentbyte=960
lanout=4623 appcat="unscanned" utmaction="allow" countssl=2 utmref=65523-0
```

- http-transaction logs:

```
2: date=2024-05-23 time=22:01:43 eventtime=1716526903038941661 tz="-0700" logid="0006000026"
type="traffic" subtype="http-transaction" level="notice" vd="vdom1" srcip=10.1.100.11
srcport=57928 dstip=172.16.200.44 dstport=443 sessionid=1369348243 transid=50331675
action="accept" policyid=1 policytype="proxy-policy" poluuid="1e1e0b2e-14c1-51ef-7b4c-
6b789be487f2" url="https://172.16.200.44/" agent="curl/7.68.0" duration=0 reqlength=38
resplength=185 rcvdbyte=3051 sentbyte=936 scheme="https" hostname="172.16.200.44"
resptype="normal" httpmethod="GET" statuscode="200" reqtime=1716526903 resptime=1716526903
respfinishtime=1716526903 appcat="unscanned"
3: date=2024-05-23 time=22:01:43 eventtime=1716526903015933382 tz="-0700" logid="0006000026"
type="traffic" subtype="http-transaction" level="notice" vd="vdom1" srcip=10.1.100.11
srcport=57928 dstip=172.16.200.44 dstport=443 sessionid=1369348243 transid=50331674
action="accept" policyid=1 policytype="proxy-policy" poluuid="1e1e0b2e-14c1-51ef-7b4c-
6b789be487f2" url="https://172.16.200.44/" agent="curl/7.68.0" duration=0 reqlength=118
resplength=0 rcvdbyte=0 sentbyte=118 scheme="https" hostname="172.16.200.44"
resptype="generated" httpmethod="CONNECT" statuscode="200" reqtime=1716526903 resptime=0
respfinishtime=1716526903 appcat="unscanned"
```

## Configuring fast fallback for explicit proxy

The fast fallback (also named "Happy Eyeballs") algorithm, as outlined in RFC 8305, is supported for explicit web proxy. This feature operates by attempting to connect to a web server that is available at multiple IPv4 and IPv6 addresses, either sequentially or simultaneously. As a result, the web server can be connected with reduced user-visible delay, which enhances the overall browsing experience.

```
config web-proxy fast-fallback
    edit <name>
        set status {enable | disable}
        set connection-mode {sequentially | simultaneously}
        set protocol {IPv4-first | IPv6-first | IPv4-only | IPv6-only}
        set connection-timeout <integer>
    next
end
```

<!-- page 565 -->
| `status {enable \| disable}` | Enable/disable the fast fallback entry (default = `enable`). |
|---|---|
| `connection-mode` `{sequentially \|` `simultaneously}` | Set the connection mode for multiple destinations. • `sequentially`: connect the different destinations sequentially (default). • `simultaneously`: connect the different destinations simultaneously. |
| `protocol {IPv4-first \| IPv6-` `first \| IPv4-only \|` `IPv6-only}` | Set the connection protocols for multiple destinations. • `IPv4-first`: connect IPv4 destinations first (default). • `IPv6-first`: connect IPv6 destinations first. • `IPv4-only`: connect IPv4 destinations only. • `IPv6-only`: connect IPv6 destinations only. |
| `connection-timeout <integer>` | Start another connection if a connection takes longer than the timeout value, in milliseconds (200 - 1800000, default = 200). |

Based on the settings for `connection-mode` and `protocol`, the explicit web proxy will try connecting to the web server in different ways:

- If the `connection-mode` is set to `sequential` (default), then the explicit web proxy will try connecting to the web server by IPv4 first, or by IPv6 first depending on the `protocol` setting. If the connection attempt over IPv4 or IPv6 succeeds, then the connection is kept; but if the connection fails, then it falls back to try a connection over IPv6 or IPv4 instead.

- If the `connection-mode` is set to `simultaneously`, then the explicit web proxy will try connecting to the web server by IPv4 and IPv6 at the same time. If the connection over IPv4 is established first, then the connection is kept for the session and the IPv6 connection is discarded and vice-versa.

- If the user only wants to connect by IPv4 but not IPv6, or by IPv6 but not IPv4, then the `protocol` option can be set to `IPv4-only` or `IPv6-only` accordingly. The explicit web proxy will try connecting to the web server only by IPv4 or IPv6, even though both IPv4 and IPv6 may work.

### Example

In this example, a client visits a web server through a FortiGate explicit web proxy that has IPv4 and IPv6 connections to the web server (www.example.com), which can resolve to IPv4 address 93.184.216.34 and IPv6 address 2606:2800:220:1:248:1893:25c8:1946.

The configuration uses sequential connection mode, the IPv4 first protocol, and the default connection timeout (200 ms).

<!-- page 566 -->

**To configure the FortiGate:**

**1.** Configure the IPv4 static route:

```
config router static
    edit 1
        set gateway 172.16.200.251
        set device "port3"
    next
end
```

**2.** Configure the IPv6 static route:

```
config router static6
    edit 1
        set gateway 2000:172:16:200::254
        set device "port3"
    next
end
```

**3.** Configure the proxy destination connection fast fallback:

```
config web-proxy fast-fallback
    edit "ffbk"
        set status enable
        set connection-mode sequentially
        set protocol IPv4-first
        set connection-timeout 200
    next
end
```

**4.** Configure the exempt URL of the web server from web proxy forwarding and caching:

```
config web-proxy url-match
    edit "ffbk"
        set url-pattern "example.com"
        set fast-fallback "ffbk"
    next
end
```

**5.** Configure the proxy policy:

```
config firewall proxy-policy
    edit 1
        set proxy explicit-web
        set dstintf "port3"
        set srcaddr "all"
        set dstaddr "all"
        set service "webproxy"
        set action accept
        set schedule "always"
        set logtraffic all
        set srcaddr6 "all"
        set dstaddr6 "all"
        set utm-status enable
        set ssl-ssh-profile "deep-custom"
        set av-profile "av"
    next
end
```

<!-- page 567 -->
### Verifying the connection

**Scenario 1:**

The TCP connection from the explicit web proxy to the web server is established successfully over IPv4 within 200 ms.

As shown in the forward traffic log, the web session data is transmitted over IPv4 between the explicit web proxy and the web server.

```
2: date=2023-06-26 time=18:46:18 eventtime=1687830378260927765 tz="-0700" logid="0000000010"
type="traffic" subtype="forward" level="notice" vd="vdom1" srcip=10.1.100.11 srcport=33304
srcintf="port1" srcintfrole="undefined" dstcountry="United States" srccountry="Reserved"
dstip=93.184.216.34 dstport=80 dstintf="port3" dstintfrole="undefined" sessionid=1688881487
service="HTTP" proxyapptype="web-proxy" proto=6 action="accept" policyid=1 policytype="proxy-
policy" poluuid="560d8520-fa7b-51ed-e06a-df05ec145542" trandisp="snat" transip=0.0.0.0 transport=0
duration=0 wanin=0 rcvdbyte=0 wanout=0 lanin=131 sentbyte=131 lanout=1591 appcat="unscanned"
```

**Scenario 2:**

The TCP connection from the explicit web proxy to the web server is not established over IPv4 within 200 ms and falls back to IPv6 successfully.

The IPv4 path to the server is interrupted, and the TCP connection between the explicit web proxy and web server cannot be established. The explicit web proxy waits until the 200 ms connection timeout timer expires, then attempts to connect to the server by IPv6, which is successful. The web session data is transmitted over IPv6, as shown in the forward traffic log.

```
2: date=2023-06-26 time=18:47:27 eventtime=1687830447277653089 tz="-0700" logid="0000000010"
type="traffic" subtype="forward" level="notice" vd="vdom1" srcip=10.1.100.11 srcport=36636
srcintf="port1" srcintfrole="undefined" dstcountry="United States" srccountry="Reserved"
dstip=2606:2800:220:1:248:1893:25c8:1946 dstport=80 dstintf="port3" dstintfrole="undefined"
sessionid=1688881488 service="HTTP" proxyapptype="web-proxy" proto=6 action="accept" policyid=1
policytype="proxy-policy" poluuid="560d8520-fa7b-51ed-e06a-df05ec145542" trandisp="snat"
transport=0 duration=1 wanin=0 rcvdbyte=0 wanout=0 lanin=131 sentbyte=131 lanout=1591
appcat="unscanned"
```

<!-- page 568 -->
## Forward HTTPS requests to a web server without the need for an HTTP CONNECT m...

An explicit web proxy can forward HTTPS requests to a web server without the need for an HTTP CONNECT message. The FortiGate explicit web proxy can be configured to detect the HTTPS scheme in the request line of a plain text HTTP request and forward it as an HTTPS request to the web server. This allows applications that cannot use the CONNECT message for sending an HTTPS request to communicate with the web server through an explicit web proxy.

```
config firewall proxy-policy
    edit <id>
        set detect-https-in-http-request {enable | disable}
    next
end
```

### Example

Based on the following topology, an HTTPS request is sent to a web server through an explicit web proxy.

**To enable detection of HTTPS in an HTTP request:**

**1.** Configure the explicit web proxy:

```
config web-proxy explicit
    set status enable
    set ftp-over-http enable
    set socks enable
    set http-incoming-port 8080
    set ipv6-status enable
    set unknown-http-version best-effort
end
```

**2.** Enable the explicit web proxy on port1:

```
config system
interface
    edit "port1"
        set ip 10.1.100.2 255.255.255.0
        set explicit-web-proxy enable
    next
end
```

**3.** Configure the proxy policy:

<!-- page 569 -->

```
config firewall proxy-policy
    edit 1
        set proxy explicit-web
        set dstintf "port3"
        set srcaddr "all"
        set dstaddr "all"
        set service "webproxy"
        set action accept
        set schedule "always"
        set logtraffic all
        set utm-status enable
        set ssl-ssh-profile "deep-inspection"
        set av-profile "av"
        set detect-https-in-http-request enable
    next
end
```

An SSL-SSH profile with deep inspection must be applied in order to decrypt the server response in HTTPS and forward the response to the client by HTTP.

**4.** Using Telnet, send an HTTP request with an HTTPS scheme as follows:

```
telnet 10.1.100.2 8080
Trying 10.1.100.2...
Connected to 10.1.100.2.
Escape character is '^]'.
POST https://172.16.200.33/ HTTP/1.1
Host: 172.16.200.33
User-Agent: curl/7.68.0
Accept: */*
Content-Type: application/x-www-form-urlencoded
Content-Length: 0
HTTP/1.1 200 OK
```

**5.** Verify the traffic log. The HTTP request is forwarded to the server successfully by HTTPS:

```
# execute log filter category 3
...
2: date=2023-07-31 time=16:02:22 eventtime=1690844541296891542 tz="-0700" logid="0000000010"
type="traffic" subtype="forward" level="notice" vd="vdom1" srcip=10.1.100.11 srcport=46074
srcintf="port1" srcintfrole="undefined" dstcountry="Reserved" srccountry="Reserved"
dstip=172.16.200.33 dstport=443 dstintf="port3" dstintfrole="undefined" sessionid=1799884153
service="HTTPS" proxyapptype="web-proxy" proto=6 action="accept" policyid=1 policytype="proxy-
policy" poluuid="73379360-2d21-51ee-77d8-154efc517a6a" trandisp="snat" transip=172.16.200.2
transport=2713 duration=4 wanin=3053 rcvdbyte=3053 wanout=757 lanin=169 sentbyte=169
lanout=279 appcat="unscanned"
```

<!-- page 570 -->
## Specifying outgoing interface and VRF for a web proxy forward server or isola...

You can specify the outgoing interface and VRF for a web proxy forward server or a web proxy isolator server, such as FortiIsolator. See Virtual routing and forwarding on page 889.

The following CLI command options can be configured:

```
config web-proxy {forward-server | isolator-server}
   edit <name>
    set interface-select-method specify
    set interface <port>
    set masquerade {enable | disable}
    set vrf-select <vrf-id>
  next
end
```

### Example

In the following example, a forward server is applied to the FortiGate in an explicit proxy policy. An interface that is not in the policy, such as port3, can be specified to forward traffic.

Without this feature, the FortiGate would have to forward traffic through the management interface which is the destination interface of the policy.

This example uses the following topology:

**To specify an outgoing interface and VRF for a web proxy forward server:**

**1.** Enable and configure the explicit web proxy:

```
config web-proxy explicit
    set status enable
    set ftp-over-http enable
    set http-incoming-port 8080
    set ipv6-status enable
    set unknown-http-version best-effort
end
```

**2.** Configure the web proxy forward server with an interface that is not included in the policy:

<!-- page 571 -->

```
config web-proxy forward-server
    edit "FWD_SVR"
        set ip 172.16.200.7
        set port 8080
        set interface-select-method specify
        set interface "port3"
        set vrf-select 10
    next
end
```

**3.** Specify the destination interface and web proxy forward server in the proxy policy:

```
config firewall proxy-policy
    edit 1
        set proxy explicit-web
        set dstintf "mgmt"
        set srcaddr "all"
        set dstaddr "all"
        set service "webproxy"
        set action accept
        set schedule "always"
        set logtraffic all
        set webproxy-forward-server "FWD_SVR"
    next
end
```

**4.** Access a website in the browser, such as www.fortinet.com.

**5.** Go to *Log & Report > Forward Traffic* and review the traffic log. The *Destination Interface* is *port3* instead of the management interface.

<!-- page 572 -->

## Isolator servers in proxy policies

Web proxy isolator servers, such as FortiIsolator, are supported in proxy policies. Isolators are fundamentally the same as web proxy forward servers because both will redirect HTTP and HTTPS requests to an HTTP or HTTPS proxy server. However, isolators have the specific function of isolating potentially unsafe traffic from a user environment.

The `isolate` action in proxy policies can be used to distinguish isolated traffic from normal traffic in logs. Isolator servers can only be applied in explicit and transparent proxy policies. See Explicit web proxy on page 454 and Transparent proxy on page 461.

**To configure an isolator server in the CLI:**

**1.** Configure the isolator server:

```
config web-proxy isolator-server
    edit <name>
        set addr-type {ip | ipv6 | fqdn}
        set ip <any_ip>
        set ipv6 <IPv6 address>
        set fqdn <string>
        set port <port>
    next
end
```

**2.** Apply the server to a proxy policy:

```
config firewall proxy-policy
    edit <id>
        set action isolate
        set isolator-server <name>
    next
end
```

<!-- page 573 -->
**To configure an isolator server in the GUI:**

**1.** Go to *Network > Explicit Proxy*. **2.** Enable *Explicit Web Proxy* and scroll to *FortiIsolator Servers*.

**3.** Click *Create New*.

**4.** Configure the isolator server. **5.** Click *OK*. **6.** Configure the other explicit proxy fields, as needed, and click *Apply*. **7.** Apply the isolator server to a proxy policy: **a.** Go to *Policy & Objects > Proxy Policy*. **b.** Click *Create New*. **c.** Set the *Type* to *Explicit Web* or *Transparent Web*. **d.** Set *Action* to *Isolate*. **e.** Set *FortiIsolator server* to the new server you configured. **f.** Configure other proxy policy fields, as needed. **g.** Click *OK*.

<!-- page 574 -->

### Example

The following example demonstrates how to apply an isolator server to a proxy policy. Two explicit proxy policies are configured:

- A web proxy forward server is applied to one policy with the action set to accept.

- An isolator server is applied to the other policy with the action set to isolate.

Each proxy policy uses a different destination IP address to separate traffic. Once traffic passes, logs are generated for the specific actions.

**To configure an isolator server in the CLI:**

**1.** Configure the isolator server:

```
config web-proxy isolator-server
    edit "isolator"
        set ip 172.16.200.7
        set port 8080
    next
end
```

**2.** Configure the forward server:

```
config web-proxy forward-server
    edit "fgt-b"
        set ip 172.16.200.7
        set port 8080
    next
end
```

**3.** Apply each server to a proxy policy:

<!-- page 575 -->

```
config firewall proxy-policy
    edit 1
        set proxy explicit-web
        set dstintf "port3"
        set srcaddr "all"
        set dstaddr "IT"
        set service "webproxy"
        set action accept
        set schedule "always"
        set logtraffic all
        set webproxy-forward-server "fgt-b"
        set utm-status enable
        set ssl-ssh-profile "deep-custom"
        set av-profile "av"
    next
    edit 3
        set proxy explicit-web
        set dstintf "port3"
        set srcaddr "all"
        set dstaddr "Finance"
        set service "webproxy"
        set action isolate
        set schedule "always"
        set logtraffic all
        set isolator-server "isolator"
        set utm-status enable
        set ssl-ssh-profile "deep-custom"
        set av-profile "av"
    next
end
```

**4.** Generate traffic for the proxy policies and go to *Log & Report > Forward Traffic* in the GUI to review the logs: **a.** When accessing www.fortinet.com, the traffic hits proxy policy `1` and is accepted. Since the traffic matches the destination address, it goes to the forward server and then to the internet. A traffic log is generated with the action set to *accept*.

<!-- page 576 -->

**b.** When accessing www.cibc.com, the traffic hits proxy policy `3` and is isolated. Since the traffic matches the destination address, it goes to the isolator server and then to the internet. A traffic log is generated with the action set to *isolate*.

## Secure explicit proxy with client certificate blocklist enforcement

This section describes how to configure a secure explicit web proxy that enforces the FortiGate client certificate blocklist during the TLS handshake, ensuring that client certificates listed in the Malicious Certificate Database (MCDB) are denied access.

This behavior is supported in FortiOS 8.0.0 and later.

<!-- page 577 -->

### Overview

Secure explicit proxy with client certificates allows FortiGate to authenticate proxy clients using X.509 certificates. When client certificate blocklist, enforcement is enabled, FortiGate checks the presented client certificate against the MCDB during the TLS handshake.

If the client certificate is listed in the MCDB:

- The TLS handshake is aborted

- The proxy connection is denied

- A log entry is generated

This prevents malicious certificates from accessing web resources through the proxy.

The config web-proxy explicit command includes a new option:

```
config web-proxy explicit
    set client-certificate-blocklist {enable | disable}
end
```

| **Option** | **Description** |
|---|---|
| `client-certificate-` `blocklist {enable \|` `disable}` | Enable/disable blocking client malicious certificates list by FortiGuard during TLS (default = enabled). • `enable`: Enable client certificate blocklist during TLS handshake. • `disable`: Disable client certificate blocklist during TLS handshake. |

### Example

The following example demonstrates client certificate blocklist enforcement using a secure explicit proxy.

**Prerequisite:**

An active FortiGuard subscription is required to use the Malicious Certificate Database (MCDB). The MCDB is used by FortiGate’s SSL/TLS inspection and certificate reputation checks to detect and block SSL/TLS sessions that present malicious certificates.

**To configure client certificate and blocklist enforcement with explicit proxies:**

**1.** Prepare the certificate: **a.** Use a CA to sign the client certificate. **b.** Import the root CA certificate that signed the client certificate to FortiGate. In this scenario, the certificate is `root_ca`. **c.** Install the client certificate on an endpoint.

<!-- page 578 -->

**2.** Configure the explicit web-proxy policy to request the client certificate from the endpoint.

```
config web-proxy explicit
    set status enable
    set secure-web-proxy secure
    set http-incoming-port 8080
    set secure-web-proxy-cert "proxyserver"
    set client-cert enable
    set client-certificate-blocklist enable
end
```

**3.** Configure verification of the client certificate with the root CA.

```
config authentication setting
    set user-cert-ca "root_ca"
end
```

**4.** Configure explicit proxy policy.

```
config firewall proxy-policy
    edit 1
        set proxy explicit-web
        set srcaddr "all"
        set dstaddr "all"
        set service "web"
        set action accept
        set schedule "always"
        set logtraffic all
        set utm-status enable
        set ssl-ssh-profile "deep-custom"
    next
end
```

**Verification**

On Client PC, initiate a connection with blocklisted client certificate:

```
# curl -v -k --proxy-insecure --proxy-cert /root/CA/client_blocklist.p12:123456 --proxy-cert-type
P12 -x https://10.1.100.1:8080 http://172.16.200.99
```

TLS handshake fails, connection is denied, and following log is generated on the FortiGate:

```
1: date=2026-04-02 time=17:33:31 eventtime=1775176410797092890 tz="-0700" logid="0000000013"
type="traffic" subtype="forward" level="notice" vd="vdom1" srcip=10.1.100.13 srcport=53684
srcintf="port2" srcintfrole="undefined" dstip=10.1.100.1 dstport=8080 dstintf="unknown-0"
dstintfrole="undefined" srccountry="Reserved" dstcountry="Reserved" sessionid=268435461 proto=6
action="deny" policyid=0 policytype="policy" service="tcp/8080" trandisp="noop" appcat="unscanned"
duration=0 sentbyte=1965 rcvdbyte=0 sentpkt=0 rcvdpkt=0 crscore=30 craction=131072 crlevel="high"
msg="Traffic denied because of client certificate blocklisted"
```

<!-- page 579 -->
## Session and user limits

Web browsers and web servers open and close multiple sessions with the explicit web proxy. Some sessions are short-lived, while others may persist for longer periods due to HTTP persistent connection behavior. Sessions can remain on the explicit web proxy session list after a user has stopped using the proxy (for example, after closing their browser). If an explicit web proxy session is idle for more than 3600 seconds (one hour) it is torn down by the explicit web proxy. Modern HTTP versions (HTTP/1.1, HTTP/2, HTTP/3) use connection persistence mechanisms to improve performance, but the proxy enforces its own session lifecycle independent of the client

This section describes proxy sessions and user limits for both the explicit web proxy and the explicit FTP proxy. Session and user limits for the two proxies are counted and calculated together. However, in most cases if both proxies are active there will be many more web proxy sessions than FTP proxy sessions.

FortiOS adds two sessions to the session table for every explicit proxy session that is initiated by a client:

- One for the connection from the client to the explicit proxy, typically over a configured proxy port using HTTP or HTTPS.

- The other for the proxied connection from FortiOS to the destination server, which may use HTTP, HTTPS (TLS-encrypted), or other application protocols, depending on the request.

These outbound sessions use the FortiOS interface IP as the source address and connect to the destination service using its negotiated port and protocol, rather than assuming fixed ports.

FortiOS limits the number of explicit proxy users, including both explicit FTP proxy and explicit web proxy users. The number of users varies by FortiGate model from 1000 to 128000 for high end models. This limit cannot be raised.

This feature is not supported on FortiGate models with 2 GB RAM or less. See Proxy-related features not supported on FortiGate 2 GB RAM models on page 133 for more information.

If your FortiGate unit is configured for multiple VDOMs, you can go to *System > Global Resources* to view the maximum number of *Concurrent explicit proxy users* and, optionally, reduce the limit. The following command can also be used:

```
config global
    config system resource-limits
        set proxy 50
    end
end
```

To limit the number of explicit proxy users for a VDOM, in the GUI enable multiple VDOMs then go to *System >* *VDOM* and edit a VDOM, or use the following command to change the number of explicit web proxy users for VDOM_1:

```
config global
    config system vdom-property
        edit VDOM_1
            set proxy 25
        next
    end
end
```

<!-- page 580 -->
Use the `diagnose wad user list` command to view the non-anonymous explicit web proxy users. Users may be displayed with this command even if they are no longer actively using the proxy. All idle sessions timeout after 3600 seconds.

Use the `diagnose wad user clear` command to clear currently authenticated explicit proxy users. You can also use the `diagnose wad user clear <user-name>` command to clear individual users. This deletes information about all users and forces them re-authenticate.

Use the `diagnose wad process worker -1 157` command to view the details of each used concurrent proxy connection for every WAD worker. Alternatively, the first output line from the `diagnose wad process worker -1 118` command shows summarized statistics for each WAD worker.

Users that authenticate with explicit web-proxy or ftp-proxy security policies appears in the *Dashboard > Asset and Identities > Firewall Users list* when you switch the view from the default Firewall view to Proxy view.

Determining the number of concurrent explicit proxy users depends on their authentication method:

- Session-based authenticated users: Each authenticated user is counted as a single user. Because multiple users can have the same user name, the proxy attempts to identify users according to their authentication membership (based upon whether they were authenticated using RADIUS, LDAP, FSAE, local database, or similar). If a user of one session has the same name and membership as a user of another session, the explicit proxy assumes that it is one user.

- IP-based authentication, no authentication, or if no web-proxy security policy has been added: The source IP address is used to determine a user. All sessions from a single source address are assumed to be from the same user.

The explicit proxy does not limit the number of active sessions for each user. As a result, the actual explicit proxy session count is usually much higher than the number of explicit web proxy users. If an excessive number of explicit web proxy sessions is compromising system performance, you can limit the amount of users if the FortiGate unit is operating with multiple VDOMs.
