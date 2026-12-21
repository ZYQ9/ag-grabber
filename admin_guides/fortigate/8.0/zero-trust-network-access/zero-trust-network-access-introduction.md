---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Zero Trust Network Access"
title: "Zero Trust Network Access introduction"
pages: [1848, 1893]
---

# Zero Trust Network Access introduction

<!-- page 1848 -->

Zero Trust Network Access (ZTNA) is an access control method that uses client device identification, authentication, and security posture tags (formerly ZTNA tags) to provide role-based application access. It gives administrators the flexibility to manage network access for On-net local users and Off-net remote users. Access to applications is granted only after device verification, authenticating the user’s identity, authorizing the user, and then performing context based posture checks using security posture tags.

Traditionally, a user and a device have different sets of rules for on-net access and off-net VPN access to company resources. With a distributed workforce and access that spans company networks, data centers, and cloud, managing the rules can become complex. User experience is also affected when multiple VPNs are needed to get to various resources. ZTNA can improve this experience.

## ZTNA application gateway and IP/MAC based access control

- ZTNA application gateway allows users to securely access resources through an SSL encrypted access proxy. This simplifies remote access by eliminating the use of VPNs.

<!-- page 1849 -->

- IP/MAC based access control combines IP/MAC with security posture tags for identification and security posture check to implement role-based zero trust access inline with regular firewall policies.

## ZTNA telemetry, tags, and policy enforcement

When On-net and Off-net FortiClient endpoints register to FortiClient EMS, device information, log on user information, and security posture are all shared over ZTNA telemetry with the EMS server. Clients also make a certificate signing request to obtain a client certificate from the EMS that is acting as the ZTNA Certificate Authority (CA).

Based on the client information, EMS applies matching Zero Trust tagging rules to tag the clients. These tags, and the client certificate information, are synchronized with the FortiGate in real-time. This allows the FortiGate to verify the client's identity using the client certificate, and grant access based on the security posture tags applied in the ZTNA policy.

For more information, see Establish device identity and trust context with FortiClient EMS on page 1866.

## Application gateway

<!-- page 1850 -->

The FortiGate application gateway can proxy HTTP, SSH, RDP, SMB, FTP, and other TCP traffic as well as UDP traffic over secure connections with the client. This enables seamless access from the client to the protected servers, without needing to form IPsec tunnels.

### ZTNA web proxy

The FortiGate ZTNA web proxy works as a reverse proxy for the HTTP server. When a client connects to a webpage hosted by the protected server, the address resolves to the FortiGate’s access proxy VIP. The FortiGate proxies the connection and takes steps to authenticate the user. It prompts the user for their certificate on the browser, and verifies this against the ZTNA endpoint record that is synchronized from the EMS. If an authentication scheme, such as SAML authentication, is configured, the client is redirected to a captive portal for sign-on. If this passes, traffic is allowed based on ZTNA policies, and the FortiGate returns the webpage to the client.

For example configurations, see ZTNA web proxy example on page 1938, ZTNA web proxy with basic authentication example on page 1957, and ZTNA application gateway with SAML authentication example on page 1996.

### ZTNA traffic forwarding proxy

The ZTNA traffic forwarding proxy (formerly TCP forwarding access proxy or TFAP) works as a special type of HTTPS reverse proxy. Instead of proxying traffic to a web server, TCP and UDP traffic is tunneled between the client and the access proxy over HTTPS, and forwarded to the protected resource. The FortiClient on the remote endpoint intercepts traffic destined for the protected resources and routes them to the FortiGate proxy gateway. An HTTPS connection is made to the FortiGate’s access proxy VIP, where the client certificate is verified and access is granted based on the ZTNA policies. Traffic is forwarded from the FortiGate to the protected resource, and an end to end connection is established. To reduce overhead, you can disable access proxy encryption on the client, as some TCP protocols, like RDP, are already secure. The traffic forwarding proxy supports UTM scanning and deep inspection for HTTP, HTTPS, SMTP, SMTPS, IMAP, IMAPS, POP3, POP3S, SMB, and CIFS.

For an example configuration, see ZTNA traffic forwarding proxy example on page 1969.

### SSH access proxy

The SSH access proxy provides some benefits to proxying SSH connections over traffic forwarding proxy, including allowing SSH deep inspection, performing optional SSH host-key validation, and allowing one-time user authentication to authenticate the ZTNA SSH access proxy connection and SSH server connection.

For an example configuration, see ZTNA SSH traffic forwarding proxy example on page 1987.

## Basic ZTNA configuration components

The basic components required to configure ZTNA application gateway on the FortiGate are:

**1.** FortiClient EMS fabric connector and security posture tags. **2.** FortiClient EMS running version 7.0.0 or later or FortiClient EMS Cloud.

<!-- page 1851 -->

**3.** FortiClient running 7.0.0 or later. **4.** ZTNA port **5.** ZTNA server (web server or traffic forwarding server) **6.** ZTNA policy **7.** (Optional) User authentication **8.** (Optional) HA configurations

For configuration details, see Basic ZTNA configuration on page 1851.

This feature is not supported on FortiGate models with 2 GB RAM or less. See Proxy-related features not supported on FortiGate 2 GB RAM models on page 133 for more information.

## ZTNA service connector

In certain environments, we may want to prevent users from accessing the FortiGate ZTNA application gateway directly or expose ports and services on the FortiGate to the public. In these scenarios, another layer of ZTNA proxy may be required to serve as the ZTNA Edge.

The FortiGate can act as a ZTNA service connector to reverse proxy service connections upstream to the ZTNA Edge. The ZTNA Edge may be a FortiPAM, FortiProxy, or even a FortiGate that acts as the ZTNA application gateway to the end users. The FortiGate, as the ZTNA service connector, forms a persistent control connection with ZTNA Edge. The ZTNA Edge forwards connection requests through the control tunnel to the FortiGate ZTNA service connector, which proxies the request to the protected server.

## Basic ZTNA configuration

To deploy a ZTNA application gateway, configure the following components on the FortiGate:

**1.** Configure a FortiClient EMS connector on page 1852 **2.** Configure a ZTNA port on page 1854 **3.** Configure a ZTNA server on page 1855 **4.** Configure a ZTNA policy on page 1860 **5.** Optional authentication on page 1863 **6.** Optional HA configurations on page 1866

This feature is not supported on FortiGate models with 2 GB RAM or less. See Proxy-related features not supported on FortiGate 2 GB RAM models on page 133 for more information.

To configure ZTNA in the GUI, go to *System > Feature Visibility*. Search for and enable *Zero Trust* *Network Access*.

<!-- page 1852 -->

### Configure a FortiClient EMS connector

**To add an on-premise FortiClient EMS server in the GUI:**

**1.** Go to *Security Fabric > Fabric Connectors* and double-click the *FortiClient EMS* card. **2.** Set the *Status* to *Enabled* for one of the EMS servers. **3.** Enter a name for the connector and the IP address or FQDN of the EMS. **4.** Click *OK*. **5.** A window appears to verify the EMS server certificate. Click *Accept*. See FortiClient EMS for more information.

**To add an on-premise FortiClient EMS server in the CLI:**

```
config endpoint-control fctems
    edit <ems-id>
        set status enable
        set name <name>
        set server <server IP or domain>
        set verifying-ca <certificate>
    next
end
```

**To add FortiClient EMS Cloud in the GUI:**

**1.** Go to *Security Fabric > Fabric Connectors* and double-click the *FortiClient EMS* card. **2.** Set the *Status* to *Enabled* for one of the EMS servers. **3.** Set the *Type* to *FortiClient EMS Cloud*. **4.** Enter a name for the connector. **5.** Click *OK*. A window appears to verify the EMS server certificate. **6.** Click *Accept*. See FortiClient EMS for more information.

**To add FortiClient EMS Cloud in the CLI:**

```
config endpoint-control fctems
    edit <ems-id>
        set status enable
        set name <name>
        set fortinetone-cloud-authentication enable
        set certificate <string>
    next
end
```

### Security posture tags

After the FortiGate connects to the FortiClient EMS, it automatically synchronizes security posture tags. Security posture tags are generated from tagging rules configured on the FortiClient EMS. These tagging rules

<!-- page 1853 -->

are based on various posture checks that can be applied on the endpoints. See Endpoint Posture Check Reference.

**To view the synchronized security posture tags in the GUI:**

**1.** Go to *Policy & Objects > ZTNA* and select the *Security Posture Tag* tab. **2.** Hover the cursor over a tag name to view more information about the tag, such as its resolved addresses.

**To create a security posture tag group in the GUI:**

**1.** Go to *Policy & Objects > ZTNA > Security Posture Tags* and select the *Tag Group* sub-menu. **2.** Click *Create New*. **3.** Enter a name for the group and select the group members.

**4.** Click *OK*.

**To view the synchronized security posture tags in the CLI:**

```
# diagnose firewall dynamic address
# diagnose firewall dynamic list
```

<!-- page 1854 -->
**To create a security posture tag group in the CLI:**

```
config firewall addrgrp
    edit <group name>
        set category ztna-ems-tag
        set member <members>
    next
end
```

### Configure a ZTNA port

The ZTNA port (formerly access proxy VIP) is the FortiGate ZTNA gateway that clients make HTTPS connections to. Starting in 8.0, the ZTNA port can be configured separately before being mapped to a server. This allows the ZTNA port to be decoupled from the ZTNA real-server(s) and be referenced by more than one set of servers.

**To create a ZTNA port in the GUI:**

**1.** Go to *ZTNA > Ports*, and select *IPv4 Ports* or *IPv6 Ports* (visible when IPv6 is enabled in feature visibility). **2.** Click *Create New*. **3.** Enter a name for the ZTNA port. **4.** Select an *Interface*. **5.** Enter an IP address. **6.** Enter the port to connect to.

Verify that the IP address and port do not conflict with management access to the interface. Otherwise, change the IP address to another address on that subnet. You may specify the IP address as 0.0.0.0 if an interface other than Any is selected. The ZTNA Application Gateway IP address will dynamically use the primary and secondary IPv4 address of the interface as its external IP address.

**7.** Select the *Default certificate*. Clients will be presented with this certificate when they connect to the access proxy VIP.

<!-- page 1855 -->

**8.** Click *OK*.

**To create a ZTNA port in the CLI:**

```
config firewall vip
    edit <name>
        set type access-proxy
        set server-type https
        set extip <external IP>
        set extintf <external interface>
        set extport <external port>
        set empty-cert-action {accept | block | accept-unmanageable}
        set user-agent-detect {enable | disable}
        set client-cert {enable | disable}
        set ssl-certificate <certificate>
        set log-blocked-traffic {enable | disable}
    next
end
```

### Configure a ZTNA server

To configure a ZTNA server, map a ZTNA port to the real servers that clients will connect to. If a ZTNA port is not defined, you can also create a new one directly on the ZTNA server definition page.

A ZTNA server can be either a Web server or a traffic forwarding server. In the following example, we will create a ZTNA web server.

In the GUI, the web proxy server can be configured using basic or advanced configuration mode:

- **Basic mode (default)**: use this mode when you need to configure a single destination that is tied to this Web server object and virtual host.

- **Advanced mode**: use this mode when you need to configure multiple destinations tied to this Web server object and virtual host. For example, you plan to specify different paths for various destinations. You will

<!-- page 1856 -->

also be able to customize the port for the server, which by default is 443.

**To create a ZTNA web server for using the basic method in the GUI:**

**1.** Go to *Policy & Objects > ZTNA > Servers & Portals*. **2.** Go to *Web Server* sub-menu and click *Create New*. **3.** Configure the following:

| **Setting** | **Description** |
|---|---|
| Name | Name of the web server object. |
| IP version | Select IPv4 or IPv6. This option only appears if IPv6 is enabled on Feature Select. |
| Host* | Name of the virtual host that your end users are accessing. |
| ZTNA port | • *Use existing*: Select a previously configured ZTNA port. • *Create new*: Input settings for a new ZTNA port. |
| Internal server IP | • *DNS default*: Automatically resolves the virtual host and configure the real server to be the IP of the resolved host. • *Specify*: Configure the real server manually. Select Service (HTTP/HTTPS) and IP. By default, the port will be 443. To change the port, use Advanced mode. |

* Host (aka Virtual Host) fields are mandatory, since multiple entries can be paired with the same ZTNA port. To differentiate between different servers, the virtual host field is used for matching. When a host is not specified, any request that resolves to the ZTNA port will be mapped to this ZTNA server. For instance, if both www.example1.com and www.example2.com resolve to the ZTNA port, then both requests are mapped to your real servers of this ZTNA server. Note that only one ZTNA server entry can have an empty host, and it can only be configured from CLI. On the other hand, when you enter a name or IP address in the host field, then the request must match this host. For example, if www.example1.com is entered as the host, then only requests to www.example1.com will match this ZTNA server. As a best practice, an external DNS should be used by remote clients to resolve the virtual-host to the ZTNA port. Example using DNS default for Internal server IP

<!-- page 1857 -->

Manually specify Internal server IP

**4.** Click *OK* to save.

This method automatically configures a virtual host object in the CLI and references it in the ZTNA web-proxy object.

```
config firewall access-proxy-virtual-host
    edit "web-proxy_vh_mggshssu"
        set ssl-certificate "ztna-wildcard"
        set host "z1-server1.ztnademo.com"
    next
end
config ztna web-proxy
    edit "New_ZTNA_01"
        set vip "ztna_s7"
        set host "web-proxy_vh_mggshssu"
        config api-gateway
            edit 1
                config realservers
                    edit 1
                        set ip 10.88.0.3
                    next
                end
            next
        end
    next
end
```

For other advanced virtual host settings, use the CLI:

```
config firewall access-proxy-virtual-host
    edit <host>
        set host-type { substring | fqdn* | wildcard }
        set empty-cert-action { accept | block* | accept-unmanageable }
        set client-cert { enable* | disable }
    next
end
```

<!-- page 1858 -->
When using host-type fqdn, the host will only match when the subdomain matches the host. For example, the host test.com will match vhost1.test.com, but will not match test.com.vhost. On the other hand, host-type substring will match both.

**To create a ZTNA web server using the advanced method in the GUI:**

**1.** Go to *Policy & Objects > ZTNA > Servers & Portals*. **2.** Go to the *Web Server* sub-menu and click *Create New*. **3.** Enable *Advanced configuration mode*. **4.** Enter the *Name*, *IP version*, *Host*, and *ZTNA port* settings as in the Basic method. **5.** In the *Server* table, click *Create new* to add a new real server.

| **Setting** | **Description** |
|---|---|
| Service | HTTP or HTTPS |
| Path* | Optional. Specify a specific path for matching. When creating more than one real server, the paths must be distinct. |
| Address Type | • *IP*: Input the IP and port of the real server. • *FQDN*: The address of the real server can be chosen from pre- configured FQDN addresses. |

*The path can be matched by substring, wildcard, or regular expression when configured from the CLI. In the GUI, the default is substring. For example, if the virtual host is specified as www.example1.com, and the path substring is map1, then www.example1.com/map1 will be matched to this real server.

**6.** Click *OK* to save.

This method also automatically configures a virtual host object in the CLI and references it in the ZTNA web-proxy object:

<!-- page 1859 -->

```
config firewall access-proxy-virtual-host
        edit "web-proxy_vh_mggsn6e5"
        set ssl-certificate "ztna-wildcard"
        set host "z1-server.ztnademo.com"
    next
end
config ztna web-proxy
    edit "New_ZTNA_02"
        set vip "ztna_s7"
        set host "web-proxy_vh_mggsn6e5"
        config api-gateway
            edit 1
                config realservers
                    edit 1
                        set addr-type fqdn
                        set address "z1-server1"
                    next
                end
            next
            edit 2
                set url-map "/product"
                config realservers
                    edit 1
                        set addr-type fqdn
                        set address "z1-server1"
                    next
                end
            next
        end
    next
end
```

Starting in FortiOS 7.6.4, certificate verification of the real server is enabled by default. See Certificate verification for real servers on page 1887 for more details. You can manually adjust the setting using the following CLI command:

```
config ztna web-proxy
    edit <server>
        config api-gateway
            edit 1
                config realservers
                    edit 0
                        set ip <real server 2 address>
                        set port <real server 2 port>
                        set verify-cert {enable | disable}
                    next
                end
            next
        end
    next
end
```

<!-- page 1860 -->
### Configure a ZTNA policy

A ZTNA policy is used to enforce zero trust role based access control by using security posture tags or tag groups to verify a device’s security posture. A ZTNA policy can also utilize security profiles to protect this traffic.

There are two ways to configure ZTNA rules in the GUI by using a full or simple ZTNA policy:

- Full ZTNA policy: The method uses ZTNA type proxy policies. You can granularly define destination addresses beyond the ZTNA server and destination you are allowing.

- Simple ZTNA policy: A simplified method for configuring a ZTNA policy using firewall policies. This method covers most functionality of a Full ZTNA policy, except it cannot control access based on destination interface or real server’s destination address.

**To configure a simple ZTNA policy in the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy*. **2.** Click *Create New*. **3.** Enter a name for the ZTNA policy. **4.** Select the *Schedule*. **5.** Select the *Action*. **6.** Set *Type* to *ZTNA*. **7.** Select an *Incoming Interface*. **8.** Set the *Source*. **9.** Add the security posture tags or tag groups that are allowed access. If multiple tags are included, the matching method is set to *Any* by default. **10.** Select the *ZTNA port*. By selecting the ZTNA port, all ZTNA servers associated with it become accessible.

<!-- page 1861 -->

**11.** 10.11. If traffic forwarding destinations are configured, select the destinations. **12.** Configure the remaining options as needed. **13.** Click OK.

**To configure a simple ZTNA policy in the CLI:**

```
cconfig firewall policy
    edit 1
        set name <ZTNA policy name>
        set srcintf <interface>
        set dstintf "any"
        set action accept
        set srcaddr "all"
        set dstaddr "ZTNA port"
        set ztna-ems-tag <security posture tags>
        set ztna-destination <destination 1> <destination 2> …
        set schedule "always"
        set nat enable
    next
end
```

<!-- page 1862 -->
The `dstintf` command cannot be modified.

**To configure a full ZTNA policy in the GUI:**

**1.** Go to *System > Feature Visibility*. **2.** Search for and enable *Explicit Proxy*. **3.** Click *Apply*. **4.** Go to *Policy & Objects > Proxy Policy*. **5.** Click *Create New*. **6.** Enter a name for the rule. **7.** Change *Type* to *ZTNA*. **8.** Select an *Incoming Interface* and *Source*. **9.** Add the security posture tags or tag groups that are allowed access. If multiple tags are included, the matching method is set to *Any* by default. **10.** Select the *Destination*. **11.** Select the *ZTNA Server*. **12.** If a *Traffic Forwarding Server* is selected, then select a *ZTNA Destination* as well. **13.** Select the *Action*.

**14.** Configure the remaining options as needed. **15.** Click *OK*.

<!-- page 1863 -->

**To configure a full ZTNA policy in the CLI:**

```
config firewall proxy-policy
    edit 1
        set name <ZTNA policy name>
        set proxy ztna-proxy
        set ztna-proxy <proxy server 1> <proxy server 2> …
        set ztna-destination <destination 1> <destination 2> …
        set srcintf <interface>
        set srcaddr "all"
        set dstaddr "all"
        set ztna-ems-tag <security posture tag(s)>
        set action accept
        set schedule "always"
        set logtraffic all
    next
end
```

### Optional authentication

To configure authentication to the ZTNA application gateway, you must configure an authentication scheme and authentication rule in the GUI or CLI. They are used to authenticate proxy-based policies, similar to configuring authentication for explicit and transparent proxy.

The authentication scheme defines the method of authentication that is applied. For ZTNA, basic HTTP and SAML methods are supported. Each method has additional settings to define the data source to check against. For example, with basic HTTP authentication, a user database can reference an LDAP server, RADIUS server, local database, or other supported authentication servers that the user is authenticated against.

The authentication rule defines the proxy sources and destinations that require authentication, and which authentication scheme to apply. For ZTNA, active authentication method is supported. The active authentication method references a scheme where users are actively prompted for authentication, like with basic authentication.

After the authentication rule triggers the method to authenticate the user, a successful authentication returns the groups that the user belongs to. In the ZTNA policy you can define a user or user group as the allowed source. Only users that match that user or group are allowed through the proxy policy.

**To configure a basic authentication scheme in the GUI:**

**1.** Go to *Policy & Objects > Authentication*. **2.** Go to the *Authentication Schemes* tab. **3.** Click *Create New*. **4.** Enter a name for the scheme. **5.** Set the *Method* as *Basic*. **6.** Select the *User database* as required.

<!-- page 1864 -->

**7.** Click *OK*.

**To configure a basic authentication scheme in the CLI:**

```
config authentication scheme
    edit <name>
        set method basic
        set user-database <auth server>
    next
end
```

**To configure an authentication rule in the GUI:**

**1.** Go to *Policy & Objects > Authentication*. **2.** Click *Create New*. **3.** Enter a name for the rule. **4.** Select the *Source Address*. **5.** Select the *Incoming interface*. **6.** Select the *Authentication Scheme*.

**7.** Click *OK*.

<!-- page 1865 -->

**To configure an authentication rule in the CLI:**

```
config authentication rule
    edit <name>
        set status enable
        set protocol http
        set srcintf <interface>
        set srcaddr <address>
        set dstaddr <address>
        set ip-based enable
        set active-auth-method <active auth scheme>
    next
end
```

**To apply a user group to a full ZTNA policy in the GUI:**

**1.** Go to *Policy & Objects > Proxy Policy*. **2.** Edit an existing rule, or click *Create New* to create a new rule. **3.** Click in the *Source* field, select the *User* tab, and select the users and user groups that will be allowed access. **4.** Configure the remaining settings as required. **5.** Click *OK*.

**To apply a user group to a full ZTNA policy in the CLI:**

```
config firewall proxy-policy
    edit 1
        set name <ZTNA policy name>
        set proxy ztna-proxy
        set ztna-proxy <proxy server 1> <proxy server 2> …
        set ztna-destination <destination 1> <destination 2> …
        set srcintf <interface>
        set srcaddr "all"
        set dstaddr "all"
        set ztna-ems-tag <security posture tag(s)>
        set action accept
        set schedule "always"
        set logtraffic all
        set groups <user group(s)>
    next
end
```

The authentication rule and scheme defines the method used to authenticate users. With basic HTTP authentication, a sign in prompt is shown after the client certificate prompt. After the authentication passes, the returned groups that the user is a member of are checked against the user groups that are defined in the ZTNA policy. If a group matches, then the user is allowed access after passing a posture check.

For basic setup information, see ZTNA web proxy with basic authentication example on page 1957.

For advanced setup information, see ZTNA application gateway with SAML authentication example on page 1996 and ZTNA application gateway with SAML and MFA using FortiAuthenticator example on page 2011.

<!-- page 1866 -->

### Optional HA configurations

User information and TLS sessions are synchronized between HA members for ZTNA proxy sessions. When a failover occurs, the new primary unit will continue allowing sessions from the logged in users without asking for the client certificate and re-authentication again.

There are no special configurations for HA. Refer to HA active-passive cluster setup on page 4596 and HA active-active cluster setup on page 4598 to configure your HA cluster.

### ZTNA web proxy vs traffic forwarding access proxy

In a ZTNA web proxy connection, there is no configurations needed on the client endpoint. Users can simply access the HTTP website on a browser by entering its URL. For traffic forwarding proxy (TFP), a ZTNA rule must be configured on the FortiClient endpoint. This rule instructs FortiClient to listen to traffic to the destination address and port and redirects the traffic to the FortiGate ZTNA application gateway over HTTPS.

When deciding between using ZTNA web proxy or TFP for accessing web applications, consider the following.

- Use ZTNA web proxy when the protected web application address can be resolved by the remote users publicly.

- Use TFP when the protected application address can only be resolved on the internal network. TCP forwarding rules allow the FortiClient to intercept the request to the destination address and forward them to the application gateway.

For more information, see ZTNA traffic forwarding proxy example on page 1969.

## Establish device identity and trust context with FortiClient EMS

How device identity is established through client certificates, and how device trust context is established between FortiClient, FortiClient EMS, and the FortiGate, are integral to ZTNA.

<!-- page 1867 -->

### Device roles

### FortiClient

FortiClient endpoints provide the following information to FortiClient EMS when they register to the EMS:

- Device information (network details, operating system, model, and others)

- Logged on user information

- Security posture (On-net/Off-net, antivirus software, vulnerability status, and others)

It also requests and obtains a client device certificate from the EMS ZTNA Certificate Authority (CA) when it registers to FortiClient EMS. The client uses this certificate to identify itself to the FortiGate.

### FortiClient EMS

FortiClient EMS issues and signs the client certificate with the FortiClient UID, certificate serial number, and EMS serial number. The certificate is then synchronized to the FortiGate. EMS also shares its EMS ZTNA CA certificate with the FortiGate, so that the FortiGate can use it to authenticate the clients.

FortiClient EMS uses zero trust tagging rules to tag endpoints based on the information that it has on each endpoint. The tags are also shared with the FortiGate. See Endpoint Posture Check Reference for a list of the endpoint posture checks that EMS can perform.

Each security posture tag creates two firewall addresses in all VDOMs on a FortiGate. One firewall address is the IP address, and the other firewall address is the MAC address. Because each FortiGate model has a global limit and a per-VDOM limit for the maximum number of supported firewall addresses, the FortiGate model determines the maximum number of security posture tags allowable by that unit, which is the maximum number of firewall address divided by two. For each FortiGate model's limit, see the Maximum Values table.

### FortiGate

The FortiGate maintains a continuous connection to the EMS server to synchronize endpoint device information, including primarily:

- FortiClient UID

- Client certificate SN

- EMS SN

- Device credentials (user/domain)

- Network details (IP and MAC address and routing to the FortiGate)

When a device's information changes, such as when a client moves from on-net to off-net, or their security posture changes, EMS is updated with the new device information and then updates the FortiGate. The FortiGate's WAD daemon can use this information when processing ZTNA traffic. If an endpoint's security posture change causes it to no longer match the ZTNA policy criteria on an existing session, then the session is terminated.

<!-- page 1868 -->

### Certificate management on FortiClient EMS

FortiClient EMS has a *default_ZTNARootCA* certificate generated by default that the ZTNA CA uses to sign CSRs from the FortiClient endpoints. Clicking the refresh button revokes and updates the root CA, forcing updates to the FortiGate and FortiClient endpoints by generating new certificates for each client. Starting with FortiClient EMS 7.4.3, a custom root certificate and key can be uploaded to replace the default certificate.

Do not confuse the EMS CA certificate (ZTNA) with the SSL certificate. The latter is the server certificate that is used by EMS for HTTPS access and fabric connectivity to the EMS server.

EMS can also manage individual client certificates. To revoke the current client certificate that is used by the endpoint: go to *Endpoint > All Endpoints*, select the client, and click *Action > Revoke Client Certificate*.

<!-- page 1869 -->

### Locating and viewing the client certificate on an endpoint

In Windows, FortiClient automatically installs certificates into the certificate store. The certificate information in the store, such as certificate UID and SN, should match the information on EMS and the FortiGate.

To locate certificates on other operating systems, consult the vendor documentation.

**To locate the client certificate and EMS ZTNA CA certificate on a Windows PC:**

**1.** In the Windows search box, enter *user certificate* and click *Manage user certificates* from the results.

**2.** In the certificate manager, go to *Certificates - Current User > Personal > Certificates* and find the certificate that is issued by the FortiClient EMS.

**3.** Right-click on it and select Properties. **4.** The *General* tab shows the client certificate UID and the issue and expiry dates. The *Details* tab show the certificate SN.

<!-- page 1870 -->

**5.** Go to the *Certificate Path* tab to see the full certificate chain. **6.** Select the root CA and click *View Certificate* to view the details about the EMS ZTNA CA certificate.

### Verifying that the client information is synchronized to the FortiGate

The following diagnose commands help to verify the presence of matching endpoint record, and information such as the client UID, client certificate SN, and EMS certificate SN on the FortiGate. If any of the information is missing or incomplete, client certificate authentication might fail because the corresponding endpoint entry is not found. More in-depth diagnosis would be needed to determine the reason for the missing records.

| **Command** | **Description** |
|---|---|
| `# diagnose endpoint ec-shm` `list <ip> <mac> <EMS_` `serial_number> <EMS_` `tenant_id>` | Show the endpoint record list. Optionally, add filters. |
| `# diagnose wad dev query-by` `uid <uid> <ems sn>` `<ems tenant id>` | Query from WAD diagnose command by UID. |
| `# diagnose wad dev query-by` `ipv4 <ip>` | Query from WAD diagnose command by IP address. |
| `# diagnose test application` `fcnacd 7` | Check the FortiClient NAC daemon ZTNA and route cache. |
| **Command** | **Description** |
| `# diagnose test application` `fcnacd 8` |  |
| `# diagnose test application` `fcnacd 5` | Force a sync with the FortiClient EMS server. |

<!-- page 1871 -->

**To check the endpoint record list for IP address 10.0.3.2:**

```
# diagnose endpoint ec-shm list
Record #0:
                IP Address = 10.0.3.2
                MAC Address = 02:09:0f:00:03:03
                MAC list =
                VDOM =
                        (-1)
                EMS serial number: FCTEMS8825007166
                EMS tenant id: 00000000000000000000000000000000
                Client cert SN: 5341B8C01A11C7AB130A07718F1CBD20947E7253
                Public IP address: 148.230.50.179
                Quarantined: no
                Online status: online
                Registration status: registered
                On-net status: on-net
                Gateway Interface:
                FortiClient version: 7.4.3
                AVDB version: 1.0
                FortiClient app signature version: 35.152
                FortiClient vulnerability scan engine version: 3.8
                FortiClient UID: 9A016B5A6E914B42AD4168C066EB04CA
                Host Name: WIN10-01
                OS Type: WIN64
                OS Version: Microsoft Windows 10 Professional Edition, 64-bit (build 19045)
                Domain: fortiad.info
                Last Login User: tsmith
                …
                Number of Routes: (0)
```

**To check the tags that are processed by the WAD daemon for a particular device:**

```
# diagnose wad dev query-by uid 9A016B5A6E914B42AD4168C066EB04CA FCTEMS8825007166
000000000000000000000000000
00000
Attr of type=0, length=83, value(ascii)=9A016B5A6E914B42AD4168C066EB04CA
Attr of type=7, length=8, value(ascii)=yii
Attr of type=4, length=13, value(ascii)=@fortiad.info
Attr of type=6, length=1, value(ascii)=true
Attr of type=9, length=1, value(ascii)=1
Attr of type=5, length=40, value(ascii)=5341B8C01A11C7AB130A07718F1CBD20947E7253
Attr of type=3, length=76, value(ascii)=ZTNA_all_registered_clients_
FCTEMS882500716600000000000000000000000000000000
Attr of type=3, length=66, value(ascii)=ZTNA_Domain-Users_
FCTEMS882500716600000000000000000000000000000000
Response termination due to no more data
```

<!-- page 1872 -->
**To check the FortiClient NAC daemon cache:**

```
# diagnose test application fcnacd 7
#ID:0
UID:
         9A016B5A6E914B42AD4168C066EB04CA
EMS:
         FCTEMS8825007166 00000000000000000000000000000000
State:
         sysinfo:1, tag:1, tagsz:1, out-of-sync:0, ref:1
Owner:
         @fortiad.info
Cert SN: 5341B8C01A11C7AB130A07718F1CBD20947E7253
online:
         Yes
Sub TS:
         1768534647
idx:0, ttdl:1
                name:all_registered_clients
idx:1, ttdl:1
                name:Domain-Users
```

## SSL certificate based authentication

A client certificate is obtained when an endpoint registers to EMS. FortiClient automatically submits a CSR request and the FortiClient EMS signs and returns the client certificate. This certificate is stored in the operating system's certificate store for subsequent connections. The endpoint information is synchronized between the FortiGate and FortiClient EMS. When an endpoint disconnects or is unregistered from EMS, its certificate is removed from the certificate store and revoked on EMS. The endpoint obtains a certificate again when it reconnects to EMS.

By default, client certificate authentication is enabled on the access proxy, so when the HTTPS request is received the FortiGate's WAD process challenges the client to identify itself with its certificate. The FortiGate makes a decision based on the following possibilities:

**1.** If the client responds with the correct certificate that the client UID and certificate SN can be extracted from:

- If the client UID and certificate SN match the record on the FortiGate, the client is allowed to continue with the ZTNA proxy rule processing.

- If the client UID and certificate SN do not match the record on the FortiGate, the client is blocked from further ZTNA proxy rule processing. **2.** If the client cancels and responds with an empty client certificate:

- If `empty-cert-action` is set to `accept`, the client is allowed to continue with ZTNA proxy rule processing.

- If `empty-cert-action` is set to `block`, the client is blocked from further ZTNA proxy rule processing.

**To configure the client certificate actions:**

```
  config firewall vip
     edit <name>
         set client-cert {enable | disable}
         set empty-cert-action {accept | block | accept-unmanageable}
    next
end
```

<!-- page 1873 -->
**To override these settings on a virtual host:**

```
config firewall access-proy-virtual-host
    edit <host>
        set empty-cert-action {accept | block | accept-unmanageable}
        set client-cert {enable | disable}
    next
end
```

### Example

In this example, a client connects to *qa.fortinet.com* and is prompted for a client certificate.

- `client-cert` is set to `enable`, and `empty-cert-action` is set to `block`.

- The ZTNA server is configured, and a ZTNA policy is set to allow this client.

- The domain resolves to the FortiGate access proxy VIP.

### Scenario 1:

When prompted for the client certificate, the client clicks *OK* and provides a valid certificate that is verified by the FortiGate.

**Result:**

The client passes SSL certificate authentication and is allowed to access the website.

### Scenario 2:

When prompted for the client certificate, the client clicks *Cancel*, resulting in an empty certificate response to the access proxy.

<!-- page 1874 -->

**Result:**

Because the certificate response is empty and `empty-cert-action` is set to `block`, the WAD daemon blocks the connection.

Currently, the Microsoft Edge, Google Chrome, and Safari browsers are supported by ZTNA.

## Full versus simple ZTNA policies

There are two ways to configure ZTNA rules in the GUI by using a full or simple ZTNA policy.

### Full ZTNA policy

Administrators can configure ZTNA policies from the *Policy & Objects > Proxy Policy* page, and by setting the *Type* to *ZTNA*.

<!-- page 1875 -->

### Simple ZTNA policy

In a simple ZTNA policy, a regular firewall policy is used for policy management. When creating a new firewall policy, administrators can configure a ZTNA policy by setting the *Type* to *ZTNA*.

<!-- page 1876 -->

A simple ZTNA policy cannot control access based on the destination interface or the real server’s destination address. You can select a ZTNA TFS destination though. See the Examples on page 1877 section for detailed configurations.

### Authentication for ZTNA policies

Authentication remains largely the same between both ZTNA policy configuration modes. You can specify user groups under *Source* to define the groups in which the access control applies to. However, the underlying authentication schemes and rules must still be in place to direct the traffic to the ZTNA application gateway.

### Authentication for regular firewall policies

Authentication for regular firewall policies is traditionally handled by authd, which does not require an authentication scheme and rules to be configured in order to function. On a ZTNA policy, authentication is handled by WAD so that the authentication scheme and rules are used to determine the type of authentication and the traffic that requires authentication.

<!-- page 1877 -->

### Redirecting a simple ZTNA policy to a full ZTNA policy

An option is available so that after matching a simple ZTNA policy, the traffic can be redirected for a full ZTNA policy match. This setting can only be configured from the CLI, and it is disabled by default.

```
config firewall policy
    edit <id>
        set ztna-policy-redirect {enable | disable}
    next
end
```

For example, a client has both tag A and tag B. In the simple ZTNA policy, the client matches a policy that requires tag A for a posture check. If they are using the `ztna-policy-redirect` option, then it will also require a full ZTNA policy match.

If a full ZTNA policy allows either tag A or tag B or all traffic in general, then the traffic is allowed. Otherwise, if a full ZTNA policy explicitly denies one of the tags, the traffic will be denied.

If no full ZTNA policy is matched, then the traffic is implicitly denied.

### Examples

The following examples demonstrate how to configure a ZTNA policy using the full and simple ZTNA policy modes.

It is assumed that the following settings are already configured:

- EMS connection and EMS tags (Malicious-File-Detected and FortiAD.Info)

- ZTNA server configuration (ZTNA-webserver)

- Authentication scheme and rule

### Configuring a full ZTNA policy

**To configure a full ZTNA policy in the GUI:**

**1.** Go to *Policy & Objects > Proxy Policy* and click *Create New*. **2.** Configure the following settings:

| **Name** | *ZTNA-webserver* |
|---|---|
| **Type** | *ZTNA* |
| **Incoming Interface** | *port3* |
| **Source** | *all* |
| **Destinations** | *Webserver1 (10.88.0.3/32)* |
| **ZTNA Server** | *ZTNA-webserver* |
| **Schedule** | *always* |
| **Action** | *ACCEPT* |

<!-- page 1878 -->

**3.** Click *OK*.

**To configure a full ZTNA policy in the CLI:**

```
config firewall proxy-policy
    edit 1
        set name "ZTNA-webserver"
        set proxy ztna-proxy
        set ztna-proxy "ZTNA_S1"
        set srcintf "port3"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
    next
end
```

When traffic is allowed, the ZTNA logs show traffic passing through policy 1 on a policy called `ZTNA-webserver`, which is a proxy policy.

**To verify the traffic logs:**

```
# execute log filter category traffic
# execute log filter field subtype ztna
# execute log display
3: date=2026-02-11 time=17:33:27 eventtime=1770860006215822330 tz="-0800" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=28239
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.88.0.3
dstport=9043 dstintf="port2" dstintfrole="dmz" sessionid=9954 srcuuid="b458a65a-f759-51ea-d7df-
ef2e750026d1" dstuuid="b458a65a-f759-51ea-d7df-ef2e750026d1" service="tcp/9043"
proxyapptype="ztna-proxy" proto=6 action="accept" policyid=1 policytype="proxy-policy"
poluuid="bd19e37c-07b0-51f1-8a80-f206d714dad9" policyname="ZTNA-webserver" appcat="unscanned"
duration=126 gatewayid=1 realserverid=1 vip="ZTNA_P1" vipincomingip=10.0.3.10 accessproxy="ZTNA_
S1" clientdevicemanageable="manageable" clientcert="yes" wanin=302884 rcvdbyte=302884 wanout=4424
lanin=4155 sentbyte=4155 lanout=305667
```

<!-- page 1879 -->
### Configuring a simple ZTNA policy

**To configure a simple ZTNA policy in the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **2.** Configure the following settings:

| **Name** | *ZTNA-webserver-fp* |
|---|---|
| **Schedule** | *always* |
| **Action** | *ACCEPT* |
| **Type** | *ZTNA* |
| **Incoming Interface** | *port3* |
| **Source** | *all* |
| **ZTNA server** | *ZTNA-P1* |

**3.** Click *OK*.

**To configure a simple ZTNA policy in the CLI:**

```
config firewall policy
    edit 17
        set name "ZTNA-webserver-fp"
        set srcintf "port3"
        set dstintf "any"
        set action accept
        set srcaddr "all"
        set dstaddr "ZTNA_P1"
        set schedule "always"
        set logtraffic all
        set nat enable
    next
end
```

When traffic is allowed, the ZTNA logs show traffic passing through policy 9 on a policy called `ZTNA-webserver-fp`, which is a firewall policy.

**To verify the traffic logs:**

```
# execute log filter category traffic
# execute log filter field subtype ztna
# execute log display
14 logs found.
10 logs returned.
1: date=2026-02-11 time=17:47:54 eventtime=1770860873837986548 tz="-0800" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=28375
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.88.0.3
dstport=9043 dstintf="port2" dstintfrole="dmz" sessionid=10345 srcuuid="b458a65a-f759-51ea-d7df-
ef2e750026d1" service="tcp/9043" proxyapptype="ztna-proxy" proto=6 action="accept" policyid=17
policytype="policy" poluuid="8d902222-ecf0-51f0-8a9d-8b226df29093" policyname="ZTNA-webserver-fp"
appcat="unscanned" duration=128 gatewayid=1 realserverid=1 vip="ZTNA_P1" vipincomingip=10.0.3.10
accessproxy="ZTNA_S1" clientdevicemanageable="manageable" clientcert="yes" wanin=303036
rcvdbyte=303036 wanout=4424 lanin=4187 sentbyte=4187 lanout=305778
```

<!-- page 1880 -->
### Configuring a ZTNA simple policy with security posture tags and authentication

In this example, a simple ZTNA policy uses the FortiAD.Info tag for a posture check and authentication against a pre-configured Active Directory server where the user tsmith resides. The authentication scheme and rule have already been configured as follows:

```
config authentication scheme
    edit "ZTNA-Auth-scheme"
        set method basic
        set user-database "LDAP-fortiad"
    next
end
config authentication rule
    edit "ZTNA-Auth-rule"
        set srcintf "port3"
        set srcaddr "all"
        set active-auth-method "ZTNA-Auth-scheme"
    next
end
```

**To append security posture tag and authentication settings to the simple ZTNA policy:**

**1.** Go to *Policy & Objects > Firewall Policy* and edit the *ZTNA-webserver-fp* policy. **2.** For the *Source* field, click the *+* and add the user group named *LDAP-Remote-Allowed-Group*. **3.** For the *Security Posture Tag* field, click the *+* and add the *Domain-Users tag*. **4.** Click *OK*.

**To verify the configuration:**

**1.** Connect to the web server from a client. **2.** After selecting the client certificate, the browser will prompt for a username and password. Enter the username (tsmith) and their password. Upon a successful authentication, the user can access the web server. **3.** On the FortiGate, verify that the logs for the allowed traffic show the user tsmith and the tag Domain-Users:

```
# execute log filter field subtype ztna
# execute log display
18 logs found.
10 logs returned.
1: date=2026-02-11 time=18:06:50 eventtime=1770862009275387788 tz="-0800" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=28457
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.88.0.3
dstport=9043 dstintf="port2" dstintfrole="dmz" sessionid=10791 srcuuid="b458a65a-f759-51ea-
d7df-ef2e750026d1" dstuuid="06408606-ec26-51f0-9989-f2b848c420fd" service="tcp/9043"
proxyapptype="ztna-proxy" proto=6 action="accept" policyid=17 policytype="policy"
poluuid="8d902222-ecf0-51f0-8a9d-8b226df29093" policyname="ZTNA-webserver-fp"
appcat="unscanned" duration=126 user="tsmith" group="LDAP-Remote-Allowed-Group"
authserver="LDAP-fortiad" gatewayid=1 realserverid=1 vip="ZTNA_P1" vipincomingip=10.0.3.10
accessproxy="ZTNA_S1" clientdeviceid="9A016B5A6E914B42AD4168C066EB04CA"
clientdevicemanageable="manageable" clientdeviceems="FCTEMS8825007166"
clientdevicetags="Domain-Users/all_registered_clients" clientcert="yes" emsconnection="online"
wanin=302884 rcvdbyte=302884 wanout=4424 lanin=4187 sentbyte=4187 lanout=305743
fctuid="9A016B5A6E914B42AD4168C066EB04CA"
```

<!-- page 1881 -->
## Types of security posture tags

Security posture tags are tags retrieved from FortiClient EMS once a FortiGate is connected to an EMS through the security fabric connector. FortiGate can retrieve different categories of tags from EMS:

| **Category** | **Description** |
|---|---|
| Security posture tags (Zero trust tags in earlier EMS versions) | Generated from tagging rules configured on FortiClient EMS. Tags are based on various posture checks that can be applied to the endpoints. Tags are synchronized from EMS to FortiGate by default. |
| Classification tags | Custom tags manually assigned by the EMS administrator to endpoints. |
| FortiGuard outbreak alert tags | Outbreak alerts inform EMS about vulnerabilities on an application or endpoint that is part of a recent outbreak. See FortiGuard Outbreak Alerts. |
| Fabric tags | Fabric tags are retrieved from FortiAnalyzer to EMS when endpoint logs trigger indicators of compromise (IOC) on a specific endpoint. |

For more information about each type of tag on FortiClient EMS, see Fabric Devices.

By default, only security posture tags/zero trust tags are synchronized from EMS to FortiGate. On EMS, you can enable other tags to be synchronized.

**To synchronize classification tags from EMS:**

**1.** From FortiClient EMS, go to *Endpoints > All Endpoints*. **2.** Select an endpoint to view its summary. **3.** Under *Classification Tags*, click *Add* to add a new custom tag.

<!-- page 1882 -->

**4.** From *Fabric & Connectors > Fabric Devices*, find the FortiGate that requires the use of these tags. **5.** Click *Edit* to update its synchronization settings. **6.** Under *Tag Types Being Shared*, select all types that apply. In this example, *Classification Tags* is selected in addition to the default *Zero Trust Tags*.

**7.** Click *Update* to save. **8.** On the FortiGate, go to *Policy & Objects > ZTNA*. Switch to the *Security Posture Tags* tab. Aside from the Security Posture type tags generated from tagging rules, Classification type tags are also retrieved.

<!-- page 1883 -->

### IP versus MAC security posture tags

FortiOS utilizes security posture tags in ZTNA policies and standard firewall policies, however each policy type uses different information from within the tag.

**ZTNA policy**

ZTNA policies allow users to securely access resources through an encrypted access proxy. This simplifies remote access by reducing the need for remote access VPN and allowing only specific application access. ZTNA policies do not rely on the IP address or MAC address of the connecting clients. Instead, the aim of ZTNA is to provide device identification, user authentication, and role-based application access. This means that using an IP or MAC security posture tag will yield the same result.

**Firewall policy**

Firewall policies use ZTNA security posture tags in the source and destination fields to provide an additional factor for identification when implementing role-based zero trust access. This means that the tag address type (IP or MAC) is considered by the FortiGate and must be selected appropriately. These policies typically apply to local on-net users, and may also be used for remote users when paired with VPNs.

FortiGate will only learn the IP/MAC address information of directly connected FortiClient endpoints (for example, the gateway of the FortiClient). FortiGates may also learn the IP and MAC address for FortiClient endpoints that are directly connected to another FortiGate when EMS has been configured to share this tagging information with other FortiGates in a Security Fabric. See Configuring EMS to share tagging information with multiple FortiGates for more details.

### Using any versus all tags inside a ZTNA policy

When configuring the ZTNA policy to control access, the *Security posture tags* option can be set to *Any* or *All*:

<!-- page 1884 -->

- When set to *Any*, an endpoint must satisfy only one of the defined security posture tags to pass this check. When set to *All*, an endpoint must satisfy all of the defined security posture tags to pass this check.

- 

### Example 1: Using the Any of tag

**1.** A simple ZTNA policy is configured where the *Security posture tag* is set to *Any of*, with the tags *FortiAD* and *Low-Risk*.

**2.** An endpoint with only the FortiAD tag connects. **3.** The endpoint can connect to the server. **4.** From the CLI, ZTNA logs indicate that the traffic was allowed.

```
# execute log filter field subtype ztna
# execute log display
…
2: date=2025-01-07 time=10:57:00 eventtime=1736276220378088305 tz="-0800" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=17322
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.0.3.10
dstport=9043 dstintf="root" dstintfrole="undefined" sessionid=8876 srcuuid="b458a65a-f759-
51ea-d7df-ef2e750026d1" service="tcp/9043" proxyapptype="http" proto=6 action="accept"
policyid=17 policytype="policy" poluuid="8065fc36-cd28-51ef-cd5a-84f5ae253c13"
policyname="ZTNA-webserver-allow" appcat="unscanned" duration=0 vip="ZTNA-webserver"
accessproxy="ZTNA-webserver" clientdevicemanageable="unknown" clientcert="no" wanin=0
rcvdbyte=0 wanout=0 lanin=1764 sentbyte=1764 lanout=3049
```

### Example 2: Using the All of tag

**1.** A simple ZTNA policy is configured where the *Security posture tag* is set to *All of*, with the tags *FortiAD* and *Low-Risk*.

**2.** An endpoint with the following tags connects:

- Low (this is a different tag than Low-Risk, the tag configured in the policy)

- Windows-Endpoint

- FortiAD

- Windows10

- all_registered_clients **3.** It is unable to connect to the server, and a denied message appears.

<!-- page 1885 -->

**4.** From the CLI, ZTNA logs indicate that the implicit policy denied traffic. Tags are logged under `clientdevicetags`, and it indicates the tags registered to the endpoint. *Low-Risk* is not associated with this endpoint.

```
# execute log filter field subtype ztna
# execute log display
5 logs found.
5 logs returned.
7: date=2025-03-25 time=14:17:42 eventtime=1742937461544682088 tz="-0700" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=192.168.34.43 srcport=56662
srcintf="port1" srcintfrole="undefined" dstcountry="Reserved" srccountry="Reserved"
dstip=192.168.34.181 dstport=443 dstintf="root" dstintfrole="undefined" sessionid=2811
service="HTTPS" proxyapptype="http" proto=6 action="deny" policyid=0 policytype="policy"
trandisp="dnat" tranip=192.168.34.181 tranport=443 appcat="unscanned" duration=0 vip="ZTNA-
server" accessproxy="ZTNA-server" clientdeviceid="4197282468E54B0080CA170C8536A596"
clientdevicemanageable="manageable" clientdeviceems="FCTEMS8824093638"
clientdevicetags="CLASS_Windows-Endpoint/FortiAD/Windows10/all_registered_clients/CLASS_Low"
clientcert="yes" emsconnection="online" msg="Traffic denied because failed to match a policy
or proxy-policy" wanin=0 rcvdbyte=0 wanout=0 lanin=3710 sentbyte=3710 lanout=7061
fctuid="4197282468E54B0080CA170C8536A596" crscore=30 craction=13107 crlevel="high"
```

<!-- page 1886 -->
## ZTNA tag caching and direct tag synchronization

FortiOS supports resilient ZTNA enforcement by allowing tag evaluation to continue using cached endpoint information when communication with FortiClient EMS is temporarily unavailable. This improves reliability by preventing unnecessary access disruptions caused by EMS connectivity issues. The cache duration is configurable and has a default of 345600 seconds.

In addition, an optimized tag synchronization model reduces dependency on EMS for real-time tag resolution by enabling direct tag sharing between FortiClient and FortiGate. This streamlined approach minimizes latency, reduces complexity, and enhances overall system stability, while providing uninterrupted ZTNA service in the event of an EMS outage.

**To configure the tag cache duration:**

```
config endpoint-control fctems
    edit 0
        set out-of-sync-threshold <int>
    next
end
```

**To see a listing of the ZTNA cache:**

```
# diagnose test app fc 7
(...)
#ID:1
UID: 0D48C06390CA42D78158BE90C480A3F0
EMS: FCTEMS1234567890 00000000000000000000000000000000
State: sysinfo:1, tag:1, tagsz:1, out-of-sync:0, ref:0
Owner: (...)
Cert SN: EA997DBF4(...)184C608C62E2A40B
online: Yes
Sub TS: 0
Route IP:10.6.30.214, vdom:vdom1(1)
Route IP:10.1.100.214, vdom:vdom1(1)
Route IP:255.255.255.255, vdom:vdom1(1)
idx:0, ttdl:1 name:all_registered_clients
idx:4, ttdl:1 name:ZT_EMS_MGMT
idx:5, ttdl:1 name:Group-Membership-Domain-Use
idx:7, ttdl:1 name:ZT_AD_MGMT
idx:8, ttdl:1 name:ZT_OS_WIN
idx:9, ttdl:1 name:ZT_PO_AV_ENABLED
idx:10, ttdl:1 name:ZT_PO_VUL_CRITICAL
idx:11, ttdl:1 name:Group-Membership-Domain-U
idx:12, ttdl:1 name:Group-Membership-Domain-Users
idx:13, ttdl:1 name:ZT_FILE_TESTFILE
```

<!-- page 1887 -->
**To see a listing of the gateway VPN cache:**

```
# diagnose test app fc 33
Gateway VPN Cache:
0:
  uid: 0D48C06390CA42D78158BE90C480A3F0
    route#0:
    vdom: vdom1
    intf: ipsecvpn_0
    sn: FG181FTK12345678
    IP: 3.1.1.1
Gateway IPv4 Cache:
0: vdom1_3.1.1.1: 0D48C06390CA42D78158BE90C480A3F0
Gateway IPv6 Cache:
```

## Certificate verification for real servers

When certificate verification (`verify-cert`) is enabled, FortiGate validates the backend server (real server) certificate against the trust anchors available on the FortiGate (CA certificates). Depending on how the real server is addressed and whether a virtual host (vhost) is defined, FortiGate may also validate that the certificate identity matches the expected server name.

The verification behavior depends on two inputs:

**1. vhost**: If you explicitly define the expected host name for the backend connection, often used for strict matching and for environments where multiple services share the same IP via SNI/virtual hosting. **2. Real server address type**: If the backend is specified as an IP address or an FQDN.

**Scenario 1: ZTNA access proxy with a virtual host using IP address for the real server access**

```
config firewall access-proxy
    edit "ZTNA-Server"
        config api-gateway
            edit 1
                set virtual-host VH_ztna
                config realservers
                    edit 1
                        set ip 10.88.0.3
                        set verify-cert enable
                    next
                end
            next
        end
    next
end
config firewall access-proxy-virtual-host
    edit VH_ztna
        set ssl-certificate acme_wildcard
        set host webserver.ztnademo.com
    next
end
```

<!-- page 1888 -->
When a client makes a request to the ZTNA resource, FortiGate will use the vhost to match the request to this access proxy. Once matched, the hostname used in the request (webserver.ztnademo.com) will be checked against the certificate provided by the server. If the server does not contain the hostname (or a wildcard match, such as *.ztnademo.com), the connection will be refused. FortiGate will also verify that the real server certificate is signed by a trusted CA in the FortiGate certificate store.

**Scenario 2: ZTNA access proxy with a virtual host using FQDN for real server**

```
config firewall access-proxy
    edit "ZTNA-Server"
        config api-gateway
            edit 1
                set virtual-host VH_ztna
                config realservers
                    edit 1
                        set addr-type fqdn
                        set address "abc.example2.com"
                        set verify-cert enable
                    next
                end
            next
        end
    next
end
config firewall access-proxy-virtual-host
    edit VH_ztna
        set ssl-certificate acme_wildcard
        set host webserver.ztnademo.com
    next
end
```

When using a FQDN for the real server, ZTNA client will connect on webserver.ztnademo.com. FortiGate will then check the certificate provided by the real server for the configured real server FQDN. In this case `abc.example2.com`. FortiGate will also verify that the real server certificate is signed by a trusted CA in the FortiGate certificate store.

**Scenario 3: No virtual host using IP address for real server**

```
config firewall access-proxy
    edit "ZTNA-Server"
        config api-gateway
            edit 1
                config realservers
                    edit 1
                        set ip 10.1.1.1
                        set verify-cert enable
                    next
                end
            next
        end
    next
end
```

<!-- page 1889 -->
FortiGate will not verify that the IP address `10.1.1.1` is contained in the certificate of the ZTNA resource. FortiGate will only check that the certificate provided is signed by a trusted CA in the FortiGate certificate store.

**Scenario 4: No virtual host using FQDN for real server**

```
config firewall access-proxy
    edit "ZTNA-Server"
        config api-gateway
            edit 1
                config realservers
                    edit 1
                        set addr-type fqdn
                        set address "webserver.ztnademo.com"
                        set verify-cert enable
                    next
                end
            next
        end
    next
end
```

FortiGate will verify that the hostname `webserver.ztnademo.com` is contained in the certificate of the ZTNA resource. FortiGate will check that the certificate provided is signed by a trusted CA in the FortiGate certificate store.

### Certificate verification failure

In the following example, a ZTNA server was created to provide access to a server hosted at 10.88.0.3:9043. This server uses a wildcard certificate: `*.ztnademo.com`. A virtual host is defined to match connections on `badexample.fortidemo.fortinet.com`, and is applied to the access proxy.

```
config firewall access-proxy
    edit "ZTNA-Server"
        set vip "webserver"
        config api-gateway
            edit 1
                set virtual-host VH_ztna
                config realservers
                    edit 1
                        set ip 10.88.0.3
                        set verify-cert enable
                    next
                end
            next
        end
    next
end
config firewall access-proxy-virtual-host
    edit VH_ztna
        set ssl-certificate acme_wildcard
        set host badexample.fortidemo.fortinet.com
    next
end
config firewall vip
    edit "webserver"
        set type access-proxy
        set server-type https
        set extip 10.0.3.10
        set extintf "port3"
        set extport 9043
        set ssl-certificate "ztna-wildcard"
    next
end
```

<!-- page 1890 -->
This configuration will result in a failure to connect when `verify-cert` is enabled, since the vhost does not match the provided certificate. The following ZTNA Connection Error page is displayed after the client attempts to access the ZTNA server by entering `https://badexample.fortidemo.fortinet.com:9043` in their browser. Note that this address resolves to 10.0.3.10.

<!-- page 1891 -->

Output from debug showing the vhost matching the request:

```
  [I][p:2233][s:11337]
                           wad_vs_ssl_port_caps_c2p_on_client_hello:11466 5:webserver: wsp
  (0x7fa802b53048) handshake recv ClientHello record 3.1 client 3.3 supported 3.4
  [V][p:2233][s:11337]
                           wad_vs_ssl_c2p_check_alpn
                                                             :24818 wsp=0x7fa802b53048, alpn=h2
  [V][p:2233][s:11337]
                           wad_vs_ssl_c2p_check_alpn
                                                             :24827 wsp=0x7fa802b53048, vs server
  set alpn http2
  [V][p:2233][s:11337]
                           wad_vs_proxy_match_vhost
                                                             :4715
                                                                    5:webserver: matching vhost by:
  badexample.fortidemo.fortinet.com
  [V][p:2233][s:11337]
                           wad_pattern_matcher_search
                                                             :1226
                                                                    pattern-match
  succ:badexample.fortidemo.fortinet.com
  [I][p:2233][s:11337]
                           wad_vs_proxy_match_vhost
                                                             :4723
                                                                    5:webserver: matched vhost
(auto-ztna-vhmp46fwrz 0x7fa80108dd68)
[I][p:2233][s:11337]
                          wad_vs_ssl_port_client_hello_validate_psk:10051 vsp(0x7fa802b53048)
```

<!-- page 1892 -->
Output from debug showing the client providing a valid certificate that it received from EMS:

```
[V][p:2233][s:11339]
                          wad_vs_ssl_port_caps_on_handshake_recv:11679 sp=0x7fa802b53048/10 recv
type=11 len=1062
[I][p:2233][s:11339]
                          wad_vs_ssl_access_proxy_on_clt_certs:13721 5:webserver: received certs
from the client.
[I][p:2233][s:11339]
                          wad_ssl_cert_auth_find
                                                           :177
                                                                  Found auth_info (stable)
[V][p:2233][s:11339]
                          wad_vs_ssl_access_proxy_on_clt_certs:13735 5:webserver: vs, Found the
cert, and issued by:ems
[V][p:2233][s:11339]
                          wad_vs_ssl_access_proxy_on_clt_certs:13739 5:webserver: hit the cached
auth_result(7)
[I][p:2233][s:11339]
                          wad_vs_ssl_access_proxy_on_clt_certs:13776 5:webserver: Cert auth
success. issued_by: ems
[V][p:2233][s:11339]
                          wad_vs_ssl_port_caps_c2p_on_cert_verify:12830 wsp 0x7fa802b53048
CertificateVerify signature_scheme 0804[V][p:2233][s:11339]
```

Output from debug showing the FortiGate connecting to the server using its internal interface IP (10.88.0.254) as NAT is enabled in the firewall policy:

```
[V][p:2233][s:11339][r:84] wad_http_connect_srv
                                                            :894
                                                                   [0x7fa802b43048] Connect to
server: 10.88.0.3:9043/10.88.0.3:9043
[I][p:2233][s:11339][r:84] wad_http_ses_ctx_find_conn_port
                                                            :668
                                                                   ssi: 0x7fa80292f9c8 is looking
for conn_port by vf:0 from:any to:10.88.0.3:9043 outif:-1
[I][p:2233][s:11339][r:84] wad_tcp_port_alloc
                                                            :1488
                                                                   alloc tcp_port=0x7fa802b802d8
[V][p:2233][s:11339][r:84] wad_tcp_port_connect_with_fd
                                                            :2253
                                                                   oif =4, fwd_oif=0 src_addr_
unknown=1
[I][p:2233][s:11339][r:84] wad_tcp_port_connect_with_fd
                                                            :2300
                                                                   TCP port=0x7fa802b802d8
sock=126 vrf=0 connecting 10.88.0.254:21228->10.88.0.3:9043
```

Output from debug showing the FortiGate connecting to the server using its internal interface IP (10.88.0.254) as NAT is enabled in the firewall policy:

```
[I][p:2233][s:11339]
                          wad_ssl_cert_auth_find
                                                           :177
                                                                  Found auth_info (stable)
[I][p:2233][s:11339]
                          wad_ssl_cert_host_verify
                                                           :98
                                                                  cert '' not-match
'badexample.fortidemo.fortinet.com'
[I][p:2233][s:11339]
                          wad_ssl_port_caps_1way_clt_on_srv_certs:15093 cert '' does not match
hostname 'badexample.fortidemo.fortinet.com'
[I][p:2233][s:11339]
                          wad_vs_ssl_port_caps_on_p2s_alert_sent:13344 fts send alert level=2
desc=certificate unknown
```

Compare this to accessing the server via a virtual host configured as follows:

```
config firewall access-proxy-virtual-host
    edit "auto-ztna-vhmp46fwrz"
        set ssl-certificate "ztna-wildcard"
        set host "webserver.ztnademo.com"
    next
end
```

Debug output showing certificate authentication success:

<!-- page 1893 -->

```
[I][p:2233][s:11665]
                          wad_vs_ssl_port_caps_p2s_on_server_hello:11624 wsp 0x7fa802b54420
handshake recv ServerHello 0303
[I][p:2233][s:11665]
                          wad_vs_ssl_p2s_check_alpn
                                                           :24859 wsp 0x7fa802b54420 select http2
[V][p:2233][s:11665]
                          wad_vs_ssl_port_caps_p2s_on_server_hello:11659 wsp 0x7fa802b54420
extended-master-secret
[V][p:2233][s:11665]
                          wad_ssl_port_caps_on_handshake_recv:13066 sp=0x7fa802b54420/11 recv
type=11 len=1407
[I][p:2233][s:11665]
                          wad_ssl_cert_auth_find
                                                   :177
                                                          Found auth_info (stable)
[I][p:2233][s:11665]
                          wad_ssl_cert_host_verify
                                                   :98
                                                          cert '' match
'webserver.ztnademo.com'matched name=*.ztnademo.com
[I][p:2233][s:11665]
                          wad_ssl_cert_get_auth_status
                                                           :2118
                                                                  cert:status=fnbam result=good
stale=0 ocsp:status=good reason=unspecified cfg:expired=2 revoked=2 timeout=2 failure=2
untrusted=2
[I][p:2233][s:11665]
                          wad_ssl_port_caps_1way_clt_on_srv_certs:15153 sp=0x7fa802b54420/11 cert
auth success
```
