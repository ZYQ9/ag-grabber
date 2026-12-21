---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "Zero Trust Network Access"
title: "Zero Trust Network Access introduction"
pages: [1586, 1631]
---

# Zero Trust Network Access introduction

<!-- page 1586 -->

Zero Trust Network Access (ZTNA) is an access control method that uses client device identification, authentication, and security posture tags (formerly ZTNA tags) to provide role-based application access. It gives administrators the flexibility to manage network access for On-net local users and Off-net remote users. Access to applications is granted only after device verification, authenticating the user’s identity, authorizing the user, and then performing context based posture checks using security posture tags.

Traditionally, a user and a device have different sets of rules for on-net access and off-net VPN access to company resources. With a distributed workforce and access that spans company networks, data centers, and cloud, managing the rules can become complex. User experience is also affected when multiple VPNs are needed to get to various resources. ZTNA can improve this experience.

## ZTNA application gateway and IP/MAC based access control

- ZTNA application gateway allows users to securely access resources through an SSL encrypted access proxy. This simplifies remote access by eliminating the use of VPNs.

<!-- page 1587 -->

- IP/MAC based access control combines IP/MAC with security posture tags for identification and security posture check to implement role-based zero trust access.

## ZTNA telemetry, tags, and policy enforcement

When On-net and Off-net FortiClient endpoints register to FortiClient EMS, device information, log on user information, and security posture are all shared over ZTNA telemetry with the EMS server. Clients also make a certificate signing request to obtain a client certificate from the EMS that is acting as the ZTNA Certificate Authority (CA).

Based on the client information, EMS applies matching Zero Trust tagging rules to tag the clients. These tags, and the client certificate information, are synchronized with the FortiGate in real-time. This allows the FortiGate to verify the client's identity using the client certificate, and grant access based on the security posture tags applied in the ZTNA policy.

For more information, see Establish device identity and trust context with FortiClient EMS on page 1602.

## Application gateway

<!-- page 1588 -->

The FortiGate application gateway can proxy HTTP, SSH, RDP, SMB, FTP, and other TCP traffic over secure connections with the client. This enables seamless access from the client to the protected servers, without needing to form IPsec tunnels.

### HTTPS access proxy

The FortiGate HTTPS access proxy works as a reverse proxy for the HTTP server. When a client connects to a webpage hosted by the protected server, the address resolves to the FortiGate’s access proxy VIP. The FortiGate proxies the connection and takes steps to authenticate the user. It prompts the user for their certificate on the browser, and verifies this against the ZTNA endpoint record that is synchronized from the EMS. If an authentication scheme, such as SAML authentication, is configured, the client is redirected to a captive portal for sign-on. If this passes, traffic is allowed based on ZTNA policies, and the FortiGate returns the webpage to the client.

For example configurations, see ZTNA HTTPS access proxy example on page 1662, ZTNA HTTPS access proxy with basic authentication example on page 1673, and ZTNA application gateway with SAML authentication example on page 1698.

### TCP forwarding access proxy (TFAP)

The TCP forwarding access proxy works as a special type of HTTPS reverse proxy. Instead of proxying traffic to a web server, TCP traffic is tunneled between the client and the access proxy over HTTPS, and forwarded to the protected resource. The FortiClient on the remote endpoint intercepts traffic destined for the protected resources and routes them to the FortiGate proxy gateway. An HTTPS connection is made to the FortiGate’s access proxy VIP, where the client certificate is verified and access is granted based on the ZTNA policies. TCP traffic is forwarded from the FortiGate to the protected resource, and an end to end connection is established. To reduce overhead, you can disable access proxy encryption on the client, as some TCP protocols, like RDP, are already secure. The TCP forwarding access proxy supports UTM scanning and deep inspection for HTTP, HTTPS, SMTP, SMTPS, IMAP, IMAPS, POP3, POP3S, SMB, and CIFS.

For an example configuration, see ZTNA TCP forwarding access proxy example on page 1681.

### SSH access proxy

The SSH access proxy provides some benefits to proxying SSH connections over TFAP, including allowing SSH deep inspection, performing optional SSH host-key validation, and allowing one-time user authentication to authenticate the ZTNA SSH access proxy connection and SSH server connection.

For an example configuration, see ZTNA SSH access proxy example on page 1691.

## Basic ZTNA configuration components

The basic components required to configure ZTNA application gateway on the FortiGate are:

**1.** FortiClient EMS fabric connector and security posture tags. **2.** FortiClient EMS running version 7.0.0 or later or FortiClient EMS Cloud. **3.** FortiClient running 7.0.0 or later.

<!-- page 1589 -->

**4.** ZTNA server **5.** ZTNA policy **6.** (Optional) User authentication **7.** (Optional) HA configurations

For configuration details, see Basic ZTNA configuration on page 1589.

This feature is not supported on FortiGate models with 2 GB RAM or less. See Proxy-related features not supported on FortiGate 2 GB RAM models on page 114 for more information.

## Basic ZTNA configuration

To deploy a ZTNA application gateway, configure the following components on the FortiGate:

**1.** Configure a FortiClient EMS connector on page 1589 **2.** Configure a ZTNA server on page 1591 **3.** Configure a ZTNA policy on page 1595 **4.** Optional authentication on page 1598 **5.** Optional HA configurations on page 1601 **6.** Virtual host configuration on page 1601

This feature is not supported on FortiGate models with 2 GB RAM or less. See Proxy-related features not supported on FortiGate 2 GB RAM models on page 114 for more information.

To configure ZTNA in the GUI, go to *System > Feature Visibility* and enable *Zero Trust* *Network Access*.

### Configure a FortiClient EMS connector

**To add an on-premise FortiClient EMS server in the GUI:**

**1.** Go to *Security Fabric > Fabric Connectors* and double-click the *FortiClient EMS* card. **2.** Set the *Status* to *Enabled* for one of the EMS servers. **3.** Enter a name for the connector and the IP address or FQDN of the EMS. **4.** Click *OK*. **5.** A window appears to verify the EMS server certificate. Click *Accept*. See FortiClient EMS for more information.

**To add an on-premise FortiClient EMS server in the CLI:**

```
config endpoint-control fctems
    edit <ems-id>
        set server <server IP or domain>
    next
end
```

<!-- page 1590 -->
**To add FortiClient EMS Cloud in the GUI:**

**1.** Go to *Security Fabric > Fabric Connectors* and double-click the *FortiClient EMS* card. **2.** Set the *Status* to *Enabled* for one of the EMS servers. **3.** Set the *Type* to *FortiClient EMS Cloud*. **4.** Enter a name for the connector. **5.** Click *OK*. A window appears to verify the EMS server certificate. **6.** Click *Accept*. See FortiClient EMS for more information.

**To add FortiClient EMS Cloud in the CLI:**

```
config endpoint-control fctems
    edit <ems-id>
        set fortinetone-cloud-authentication enable
        set certificate <string>
    next
end
```

### Security posture tags

After the FortiGate connects to the FortiClient EMS, it automatically synchronizes security posture tags (formerly ZTNA tags). Security posture tags are generated from tagging rules configured on the FortiClient EMS. These tagging rules are based on various posture checks that can be applied on the endpoints. See Endpoint Posture Check Reference.

**To view the synchronized security posture tags in the GUI:**

**1.** Go to *Policy & Objects > ZTNA* and select the *Security Posture Tag* tab. **2.** Hover the cursor over a tag name to view more information about the tag, such as its resolved addresses.

**To create a security posture tag group in the GUI:**

**1.** Go to *Policy & Objects > ZTNA* and select the *Security Posture Tag Group* tab. **2.** Click *Create New*. **3.** Enter a name for the group and select the group members.

<!-- page 1591 -->

**4.** Click *OK*.

**To view the synchronized security posture tags in the CLI:**

```
# diagnose firewall dynamic address
# diagnose firewall dynamic list
```

**To create a security posture tag group in the CLI:**

```
config firewall addrgrp
    edit <group name>
        set category ztna-ems-tag
        set member <members>
    next
end
```

### Configure a ZTNA server

To configure a ZTNA server, define the access proxy VIP and the real servers that clients will connect to. The access proxy VIP is the FortiGate ZTNA gateway that clients make HTTPS connections to. The service/server mappings define the virtual host matching rules and the real server mappings of the HTTPS requests.

**To create a ZTNA server for HTTPS access proxy in the GUI:**

**1.** Go to *Policy & Objects > ZTNA* and select the *ZTNA Server* tab. **2.** Click *Create New*. **3.** Enter a name for the server. **4.** Select an *Interface*. The *IP address* and *Port* fields are automatically filled in based on the interface selection.

Verify that the IP address and port do not conflict with management access to the interface. Otherwise, change the IP address to another address on that subnet. You may specify the IP address as 0.0.0.0 if an interface other than Any is selected. The ZTNA Application Gateway IP address will dynamically use the primary and secondary IPv4 address of the interface as its external IP address.

**5.** Select the *Default certificate*. Clients will be presented with this certificate when they connect to the access proxy VIP.

<!-- page 1592 -->

**6.** Add a server mapping: **a.** In the *Service/server mapping* table, click *Create New*. **b.** Set *Service* to *HTTPS*. **c.** Set *Virtual Host* to *Any Host* or *Specify*.

- *Any Host*: Any request that resolves to the access proxy VIP will be mapped to your real servers. For example, if both www.example1.com and www.example2.com resolve to the VIP, then both requests are mapped to your real servers.

- *Specify*: Enter the name or IP address of the host that the request must match. For example, if www.example1.com is entered as the host, then only requests to www.example1.com will match.

Deployments where the FortiGate providing ZTNA is behind NAT require the use of specific virtual hosts. See ZTNA behind NAT considerations on page 1601 for more details.

**d.** Configure the path as needed. The path can be matched by substring, wildcard, or regular expression. For example, if the virtual host is specified as www.example1.com, and the path substring is map1, then www.example1.com/map1 will be matched.

<!-- page 1593 -->

**e.** In the *Server* section, enter the server IP address and port number. **f.** Click *OK*. **7.** Click *OK*. **8.** Use the CLI to add additional servers and mappings to the ZTNA server. After additional servers and mappings are added, the *Load balancing* option is visible in the GUI and CLI. Starting in FortiOS 7.6.4, certificate verification of the real server is enabled by default. See Certificate verification for real servers on page 1625 for more details. You can manually adjust the setting using the following CLI command:

```
config realservers
    edit <id>
        set verify-cert {enable | disable}
    next
end
config firewall access-proxy
    edit "ZTNA-Server"
        config api-gateway
            edit 1
                config realservers
                    edit 0
                        set ip <real server 2 address>
                        set port <real server 2 port>
                    next
                end
            next
        end
    next
end
```

<!-- page 1594 -->
**To create a ZTNA server and access proxy VIP in the CLI:**

**1.** Configure an access proxy VIP:

```
config firewall vip
    edit <name>
        set type access-proxy
        set extip <external IP>
        set extintf <external interface>
        set server-type {https | ssh}
        set extport <external port>
        set empty-cert-action {accept | block | accept-unmanageable}
        set user-agent-detect {enable | disable}
        set client-cert {enable | disable}
        set ssl-certificate <certificate>
    next
end
```

**2.** If the virtual host is specified, configure the virtual host:

```
config firewall access-proxy-virtual-host
    edit <auto generated when configured from GUI>
        set ssl-certificate <certificate>
        set host <host name or IP>
        set host-type {sub-string | wildcard}
    next
end
```

**3.** Configure the server and path mapping:

```
config firewall access-proxy
    edit <name>
        set vip <vip name>
        set client-cert {enable | disable}
        set log-blocked-traffic {enable | disable}
        config api-gateway
            edit 1
                set url-map <mapped path>
                set service {http | https | tcp-forwarding | samlsp}
                set virtual-host <name of virtual-host if specified>
                set url-map-type {sub-string | wildcard | regex}
                config realservers
                    edit 1
                        set addr-type ip
                        set ip <ip of real server>
                        set port <port>
                        set status {active | standby | disable}
                        set health-check {enable | disable}
                        set translate-host {enable | disable}
                        set verify-cert {enable | disable}
                    next
                end
                set ldb-method static
                set persistence none
                set ssl-dh-bits 2048
                set ssl-algorithm high
                set ssl-min-version tls-1.1
                set ssl-max-version tls-1.3
            next
        end
    next
end
```

<!-- page 1595 -->
### Configure a ZTNA policy

A ZTNA policy is used to enforce zero trust role based access control by using security posture tags or tag groups to verify a device’s security posture. A ZTNA policy can also utilize security profiles to protect this traffic.

In earlier versions, ZTNA rules were special proxy policies that controlled access to the ZTNA servers, and they could be configured from the *Policy & Objects > ZTNA > ZTNA* *Rules* tab. However, on this version and above, these special proxy policies are now configured from *Policy & Objects > Proxy Policy* page.

There are two ways to configure ZTNA rules in the GUI by using a full or simple ZTNA policy:

- Full ZTNA policy: The legacy method for configuring access-proxy policies.

- Simple ZTNA policy: A simplified method for configuring a ZTNA policy using firewall policies. This method covers most functionality of a Full ZTNA policy, except it cannot control access based on destination interface or real server’s destination address.

**To configure a simple ZTNA policy in the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy*. **2.** Click *Create New*. **3.** Enter a name for the ZTNA policy. **4.** Select the *Action*. **5.** Set *Type* to *ZTNA*. **6.** Select an *Incoming Interface* and *Source*. **7.** Add the security posture tags or tag groups that are allowed access. If multiple tags are included, the matching method is set to *Any* by default. **8.** Select the *ZTNA server*.

<!-- page 1596 -->

**9.** Configure the remaining options as needed. **10.** Click OK.

**To configure a simple ZTNA policy in the CLI:**

```
config firewall policy
    edit 1
        set name <ZTNA policy name>
        set srcintf <interface>
        set dstintf "any"
        set action accept
        set srcaddr "all"
        set dstaddr <access proxy vip>
        set ztna-ems-tag <security posture tags>
        set schedule "always"
        set nat enable
    next
end
```

The `dstintf` command cannot be modified.

**To configure a full ZTNA policy in the GUI:**

**1.** Go to *System > Feature Visibility*. **2.** Under *Security Features*, enable *Explicit Proxy*. **3.** Click *Apply*.

<!-- page 1597 -->

**4.** Go to *Policy & Objects > Proxy Policy*. **5.** Click *Create New*. **6.** Enter a name for the rule. **7.** Select an *Incoming Interface* and *Source*. **8.** Add the security posture tags or tag groups that are allowed access. If multiple tags are included, the matching method is set to *Any* by default. **9.** Select the *Destination*. **10.** Select the *ZTNA Server*. **11.** Select the *Action*.

**12.** Configure the remaining options as needed. **13.** Click *OK*.

**To configure a full ZTNA policy in the CLI:**

```
config firewall proxy-policy
    edit 1
        set name <ZTNA policy name>
        set proxy access-proxy
        set access-proxy <access proxy>
        set srcintf <interface>
        set srcaddr "all"
        set transparent {enable | disable}
        set dstaddr "all"
        set ztna-ems-tag <security posture tag(s)>
        set ztna-ems-tag-negate {enable | disable}
        set ztna-tags-match-logic {or | and}
        set action accept
        set schedule "always"
        set logtraffic all
        set poolname <ip_pool>
        set utm-status enable
        set ssl-ssh-profile <inspection profile>
    next
end
```

<!-- page 1598 -->
The `transparent` and `poolname` settings cannot be enabled at the same time. Use one setting at a time when configuring ZTNA policies.

### Optional authentication

To configure authentication to the access proxy, you must configure an authentication scheme and authentication rule in the GUI or CLI. They are used to authenticate proxy-based policies, similar to configuring authentication for explicit and transparent proxy.

The authentication scheme defines the method of authentication that is applied. For ZTNA, basic HTTP and SAML methods are supported. Each method has additional settings to define the data source to check against. For example, with basic HTTP authentication, a user database can reference an LDAP server, RADIUS server, local database, or other supported authentication servers that the user is authenticated against.

The authentication rule defines the proxy sources and destinations that require authentication, and which authentication scheme to apply. For ZTNA, active authentication method is supported. The active authentication method references a scheme where users are actively prompted for authentication, like with basic authentication.

After the authentication rule triggers the method to authenticate the user, a successful authentication returns the groups that the user belongs to. In the ZTNA policy you can define a user or user group as the allowed source. Only users that match that user or group are allowed through the proxy policy.

**To configure a basic authentication scheme in the GUI:**

**1.** Go to *Policy & Objects > Authentication*. **2.** Go to the *Authentication Schemes* tab. **3.** Click *Create New*. **4.** Enter a name for the scheme. **5.** Set the *Method* as *Basic*. **6.** Select the *User database* as required.

<!-- page 1599 -->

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

<!-- page 1600 -->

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
    edit <policy ID>
        set name <ZTNA policy name>
        set proxy access-proxy
        set access-proxy <access proxy>
        set srcintf <interface>
        set srcaddr "all"
        set dstaddr "all"
        set ztna-ems-tag <security posture tags>
        set ztna-ems-tag-negate {enable | disable}
        set ztna-tags-match-logic {or | and}
        set action accept
        set schedule "always"
        set logtraffic all
        set groups <user group>
        set utm-status enable
        set ssl-ssh-profile <inspection profile>
    next
end
```

The authentication rule and scheme defines the method used to authenticate users. With basic HTTP authentication, a sign in prompt is shown after the client certificate prompt. After the authentication passes, the returned groups that the user is a member of are checked against the user groups that are defined in the ZTNA policy. If a group matches, then the user is allowed access after passing a posture check.

For basic setup information, see ZTNA HTTPS access proxy with basic authentication example on page 1673.

<!-- page 1601 -->

For advanced setup information, see ZTNA application gateway with SAML authentication example on page 1698 and ZTNA application gateway with SAML and MFA using FortiAuthenticator example on page 1704.

### Optional HA configurations

User information and TLS sessions are synchronized between HA members for ZTNA proxy sessions. When a failover occurs, the new primary unit will continue allowing sessions from the logged in users without asking for the client certificate and re-authentication again.

There are no special configurations for HA. Refer to HA active-passive cluster setup on page 3755 and HA active-active cluster setup on page 3762 to configure your HA cluster.

### Virtual host configuration

When configuring a ZTNA access proxy, it is recommended to always define a virtual host (vhost) in ZTNA access proxy configurations rather than relying on the *Any Host*setting. While the *Any Host* option allows the FortiGate to accept requests for any destination hostname or IP, it introduces ambiguity in request matching and can lead to unintended or overly permissive behavior.

Defining a specific vhost (typically an FQDN) ensures that the FortiGate performs strict hostname-based matching when evaluating incoming ZTNA requests. This results in more predictable behavior, clearer policy intent, and reduced risk of incorrectly mapping requests to the wrong backend resource.

A defined vhost is particularly important in deployments where the FortiGate must differentiate between multiple ZTNA services or backend servers that share the same external interface or IP address. By enforcing explicit hostname matching, each request can be reliably associated with the correct access proxy configuration.

### ZTNA behind NAT considerations

When the FortiGate that is providing ZTNA services is deployed behind a NAT device, configuring a vhost is mandatory.

In this scenario:

- FortiClient connects using the public IP address or FQDN exposed by the NAT device.

- The FortiGate only has awareness of its internal (private) IP addresses.

Because the public IP address is not locally assigned to the FortiGate, matching incoming ZTNA requests based solely on IP address may fail. By defining a vhost and using an FQDN, the FortiGate can instead evaluate the hostname included in the request (such as the HTTP Host header or TLS SNI) and correctly associate the request with the intended ZTNA configuration.

### HTTP access proxy versus TCP forwarding access proxy

In an HTTP access proxy connection, there is no configurations needed on the client endpoint. Users can simply access the HTTP website on a browser by entering its URL. For TCP forwarding access proxy, a ZTNA rule must be configured on the FortiClient endpoint. This rule instructs FortiClient to listen to traffic to the destination address and port, and redirects the traffic to the FortiGate access proxy over HTTPS.

<!-- page 1602 -->

When deciding between using HTTP access proxy or TFAP for accessing web applications, consider the following.

- Use HTTP access proxy when the protected web application address can be resolved by the remote users publicly.

- Use TFAP when the protected application address can only be resolved on the internal network. TCP forwarding rules allow the FortiClient to intercept the request to the destination address and forward them to the application gateway.

For more information, see ZTNA TCP forwarding access proxy example on page 1681.

## Establish device identity and trust context with FortiClient EMS

How device identity is established through client certificates, and how device trust context is established between FortiClient, FortiClient EMS, and the FortiGate, are integral to ZTNA.

### Device roles

### FortiClient

FortiClient endpoints provide the following information to FortiClient EMS when they register to the EMS:

- Device information (network details, operating system, model, and others)

- Logged on user information

- Security posture (On-net/Off-net, antivirus software, vulnerability status, and others)

It also requests and obtains a client device certificate from the EMS ZTNA Certificate Authority (CA) when it registers to FortiClient EMS. The client uses this certificate to identify itself to the FortiGate.

<!-- page 1603 -->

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

### Certificate management on FortiClient EMS

FortiClient EMS has a *default_ZTNARootCA* certificate generated by default that the ZTNA CA uses to sign CSRs from the FortiClient endpoints. Clicking the refresh button revokes and updates the root CA, forcing updates to the FortiGate and FortiClient endpoints by generating new certificates for each client. Starting with FortiClient EMS 7.4.3, a custom root certificate and key can be uploaded to replace the default certificate.

<!-- page 1604 -->

Do not confuse the EMS CA certificate (ZTNA) with the SSL certificate. The latter is the server certificate that is used by EMS for HTTPS access and fabric connectivity to the EMS server.

EMS can also manage individual client certificates. To revoke the current client certificate that is used by the endpoint: go to *Endpoint > All Endpoints*, select the client, and click *Action > Revoke Client Certificate*.

### Locating and viewing the client certificate on an endpoint

In Windows, FortiClient automatically installs certificates into the certificate store. The certificate information in the store, such as certificate UID and SN, should match the information on EMS and the FortiGate.

To locate certificates on other operating systems, consult the vendor documentation.

<!-- page 1605 -->

**To locate the client certificate and EMS ZTNA CA certificate on a Windows PC:**

**1.** In the Windows search box, enter *user certificate* and click *Manage user certificates* from the results.

**2.** In the certificate manager, go to *Certificates - Current User > Personal > Certificates* and find the certificate that is issued by the FortiClient EMS.

**3.** Right-click on it and select Properties. **4.** The *General* tab shows the client certificate UID and the issue and expiry dates. The *Details* tab show the certificate SN.

**5.** Go to the *Certificate Path* tab to see the full certificate chain. **6.** Select the root CA and click *View Certificate* to view the details about the EMS ZTNA CA certificate.

<!-- page 1606 -->

### Verifying that the client information is synchronized to the FortiGate

The following diagnose commands help to verify the presence of matching endpoint record, and information such as the client UID, client certificate SN, and EMS certificate SN on the FortiGate. If any of the information is missing or incomplete, client certificate authentication might fail because the corresponding endpoint entry is not found. More in-depth diagnosis would be needed to determine the reason for the missing records.

| **Command** | **Description** |
|---|---|
| `# diagnose endpoint ec-shm` `list <ip> <mac> <EMS_` `serial_number> <EMS_` `tenant_id>` | Show the endpoint record list. Optionally, add filters. |
| `# diagnose wad dev query-by` `uid <uid> <ems sn>` `<ems tenant id>` | Query from WAD diagnose command by UID. |
| `# diagnose wad dev query-by` `ipv4 <ip>` | Query from WAD diagnose command by IP address. |
| `# diagnose test application` `fcnacd 7` `# diagnose test application` `fcnacd 8` | Check the FortiClient NAC daemon ZTNA and route cache. |
| `#diagnose test application` `fcnacd 5` | Force a sync with the FortiClient EMS server. |

**To check the endpoint record list for IP address 10.0.3.2:**

```
# diagnose endpoint ec-shm list 10.0.3.2
Record 0:
                IP Address = 10.0.3.2
                MAC Address = 02:09:0f:00:03:03
                MAC list =
                VDOM =
                        (-1)
                EMS serial number: FCTEMS8822001975
                EMS tenant id: 00000000000000000000000000000000
                Client cert SN: 2B8D4FF0E71FE7E064288FE1B4F87E25232092D0
                Public IP address: 34.23.223.220
                Quarantined: no
                Online status: online
                Registration status: registered
                On-net status: on-net
                Gateway Interface:
                FortiClient version: 7.2.0
                AVDB version: 1.0
                FortiClient app signature version: 23.544
                FortiClient vulnerability scan engine version: 2.34
                FortiClient UID: 9A016B5A6E914B42AD4168C066EB04CA
                …
                Number of Routes: (0)
online records: 1; offline records: 0; quarantined records: 0; out-of-sync records: 0
```

<!-- page 1607 -->
**To check the tags that are processed by the WAD daemon for a particular device:**

```
# diagnose wad dev query-by uid 9A016B5A6E914B42AD4168C066EB04CA FCTEMS8822001975
00000000000000000000000000000000
Attr of type=0, length=83, value(ascii)=9A016B5A6E914B42AD4168C066EB04CA
Attr of type=4, length=0, value(ascii)=
Attr of type=6, length=1, value(ascii)=true
Attr of type=5, length=40, value(ascii)=2B8D4FF0E71FE7E064288FE1B4F87E25232092D0
Attr of type=3, length=66, value(ascii)=ZTNA_Domain-Users_
FCTEMS882200197500000000000000000000000000000000
Attr of type=3, length=68, value(ascii)=ZTNA_Remote-Allowed_
FCTEMS882200197500000000000000000000000000000000
Attr of type=3, length=83, value(ascii)=ZTNA_Group-Membership-Domain-Users_
FCTEMS882200197500000000000000000000000000000000
Attr of type=3, length=58, value(ascii)=CLASS_Low_FCTEMS882200197500000000000000000000000000000000
Attr of type=3, length=77, value(ascii)=ZTNA_Malicious-File-Detected_
FCTEMS882200197500000000000000000000000000000000
Attr of type=3, length=61, value(ascii)=CLASS_Remote_
FCTEMS882200197500000000000000000000000000000000
Attr of type=3, length=76, value(ascii)=ZTNA_all_registered_clients_
FCTEMS882200197500000000000000000000000000000000
Response termination due to no more data
```

**To check the FortiNAC daemon cache:**

```
# diagnose test application fcnacd 7
Entry #1:
 - UID: 9A016B5A6E914B42AD4168C066EB04CA
 - EMS Fabric ID: FCTEMS8822001975:00000000000000000000000000000000
 - Sys upd time: 2023-05-03 16:48:15.1107479
 - Tag upd time: 2023-05-03 16:48:15.1107479
lls_idx_mask = 0x00000001
#ID:0
UID:
         9A016B5A6E914B42AD4168C066EB04CA
State:
         sysinfo:1, tag:1, tagsz:1, out-of-sync:0
Owner:
Cert SN: 2B8D4FF0E71FE7E064288FE1B4F87E25232092D0
online:
         Yes
Route IP:0.0.0.0
vfid:
         0
has more:No
Tags:
idx:0, ttdl:1
                name:Domain-Users
idx:1, ttdl:1
                name:Remote-Allowed
idx:2, ttdl:1
                name:Group-Membership-Domain-Users
idx:3, ttdl:2
                name:Low
idx:4, ttdl:1
                name:Malicious-File-Detected
idx:5, ttdl:2
                name:Remote
idx:6, ttdl:1
                name:all_registered_clients
```

<!-- page 1608 -->
### ZTNA scalability support for concurrent endpoints

ZTNA scalability supports up to 50 thousand concurrent endpoints. Communication between FortiOS and FortiClient EMS has efficient queries that request incremental updates. Retrieved device information can be written to the FortiClient NAC daemon cache.

FortiOS can receive tag information from the EMS common tags API. This feature requires FortiClient EMS 7.0.3 or later.

The APIs `api/v1/report/fct/uid_tags` and `api/v1/report/fct/tags` replace the API `api/v1/report/fct/host_tags`.

**To use the common tags API capability:**

**1.** Enable the common tags API when connecting the EMS:

```
config endpoint-control fctems
    edit 1
        set status enable
        set name "local.ems"
        set server "10.6.30.213"
        set capabilities fabric-auth silent-approval websocket websocket-malware push-ca-certs
common-tags-api
    next
end
```

**2.** The FortiGate uses the new APIs to obtain device information from the EMS:

```
[ec_ems_context_submit_work:414] Call submitted successfully.
    obj-id: 11, desc: REST API to get updates of tag endpoints., entry:
api/v1/report/fct/tags.
[ec_ems_context_submit_work:414] Call submitted successfully.
    obj-id: 12, desc: REST API to get updates of tags associated with FCT UID., entry:
api/v1/report/fct/uid_tags.
[ec_ez_worker_process:334] Processing call for obj-id: 11, entry: "api/v1/report/fct/tags"
[dynamic_addr_ha_act:215] called (EMS SN N/A).
[dynamic_addr_ha_act:215] called (EMS SN N/A).
[ec_ez_worker_process:441] Call completed successfully.
    obj-id: 11, desc: "REST API to get updates of tag endpoints.", entry:
"api/v1/report/fct/tags".
[ec_ez_worker_process:334] Processing call for obj-id: 12, entry: "api/v1/report/fct/uid_tags"
[ec_record_sync_tags_info_store:1419] Received 1 tags for 3D86DF70B85E16CBAD67908A897B4494
with sn FCTEMS8888888888
[ec_record_sync_tags_info_store:1419] Received 1 tags for DA12930442F13F84D2441F03FCB6A10E
with sn FCTEMS8888888888
[ec_record_sync_tags_info_store:1419] Received 1 tags for 25C59C275F257F4C5FBC7F6F5F56788E
with sn FCTEMS8888888888
[ec_ez_worker_process:441] Call completed successfully.
    obj-id: 12, desc: "REST API to get updates of tags associated with FCT UID.", entry:
"api/v1/report/fct/uid_tags".
[ec_ems_context_submit_work:414] Call submitted successfully.
    obj-id: 7, desc: REST API to get updates about system info., entry:
api/v1/report/fct/sysinfo.
[ec_ems_context_submit_work:414] Call submitted successfully.
    obj-id: 11, desc: REST API to get updates of tag endpoints., entry:
api/v1/report/fct/tags.
[ec_ez_worker_process:334] Processing call for obj-id: 11, entry: "api/v1/report/fct/tags"
[ec_ez_worker_process:441] Call completed successfully.
    obj-id: 11, desc: "REST API to get updates of tag endpoints.", entry:
"api/v1/report/fct/tags".
(......)
```

<!-- page 1609 -->
**3.** Confirm that the device information from the EMS is written to the FortiClient NAC daemon cache:

```
# diagnose endpoint ec-shm list
    ...
          Avatar source: OS
            Phone number:
            Number of Routes: (1)
                    Gateway Route #0:
                            - IP:10.1.91.6, MAC: 4f:8d:c2:73:dd:fe, Indirect: no
                            - Interface:port2, VFID:1, SN: FG5H1E5999999999
online records: 37174; offline records: 0; quarantined records: 0; out-of-sync records: 0
```

**4.** Use the tags that are pulled from the EMS in a firewall address:

```
config firewall address
    edit "FCTEMS8888888888_ZT_AD_MGMT"
        set type dynamic
        set sub-type ems-tag
        set obj-tag "ZT_AD_MGMT"
        set tag-type "zero_trust"
    next
end
```

**5.** Check the tags' resolved IP and MAC addresses:

<!-- page 1610 -->

```
# diagnose firewall fqdn getinfo-ip FCTEMS8888888888_ZT_AD_MGMT
getinfo FCTEMS8888888888_ZT_AD_MGMT id:114 generation:106 count:187 data_len:6160 flag 0
# diagnose firewall fqdn getinfo-mac MAC_FCTEMS8888888888_ZT_AD_MGMT
getinfo MAC_FCTEMS8888888888_ZT_AD_MGMT id:163 generation:105 count:371 data_len:2226 flag 0
# diagnose firewall dynamic address
                                     FCTEMS8888888888_ZT_AD_MGMT
CMDB name: FCTEMS8888888888_ZT_AD_MGMT
TAG name: ZT_AD_MGMT
FCTEMS8888888888_ZT_AD_MGMT: ID(114)
        ADDR(10.1.10.4)
(......)
        ADDR(10.1.99.195)
Total IP dynamic range blocks: 190.
Total IP dynamic addresses: 281.
# diagnose firewall dynamic address MAC_FCTEMS8888888888_ZT_AD_MGMT
CMDB name: MAC_FCTEMS8888888888_ZT_AD_MGMT
TAG name: ZT_AD_MGMT
MAC_FCTEMS8888888888_ZT_AD_MGMT: ID(163)
        MAC(52:f1:9d:06:1c:db)
        MAC(4b:77:2b:db:82:15)
        MAC(df:6e:9e:d9:04:1e)
Total MAC dynamic addresses: 393.
```

## SSL certificate based authentication

A client certificate is obtained when an endpoint registers to EMS. FortiClient automatically submits a CSR request and the FortiClient EMS signs and returns the client certificate. This certificate is stored in the operating system's certificate store for subsequent connections. The endpoint information is synchronized between the FortiGate and FortiClient EMS. When an endpoint disconnects or is unregistered from EMS, its certificate is removed from the certificate store and revoked on EMS. The endpoint obtains a certificate again when it reconnects to EMS.

By default, client certificate authentication is enabled on the access proxy, so when the HTTPS request is received the FortiGate's WAD process challenges the client to identify itself with its certificate. The FortiGate makes a decision based on the following possibilities:

**1.** If the client responds with the correct certificate that the client UID and certificate SN can be extracted from:

- If the client UID and certificate SN match the record on the FortiGate, the client is allowed to continue with the ZTNA proxy rule processing.

- If the client UID and certificate SN do not match the record on the FortiGate, the client is blocked from further ZTNA proxy rule processing. **2.** If the client cancels and responds with an empty client certificate:

- If `empty-cert-action` is set to `accept`, the client is allowed to continue with ZTNA proxy rule processing.

- If `empty-cert-action` is set to `block`, the client is blocked from further ZTNA proxy rule processing.

<!-- page 1611 -->

**To configure the client certificate actions:**

```
config firewall vip
    edit <name>
        set client-cert {enable | disable}
        set empty-cert-action {accept | block | accept-unmanageable}
    next
end
```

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

<!-- page 1612 -->

### Scenario 2:

When prompted for the client certificate, the client clicks *Cancel*, resulting in an empty certificate response to the access proxy.

**Result:**

Because the certificate response is empty and `empty-cert-action` is set to `block`, the WAD daemon blocks the connection.

Currently, the Microsoft Edge, Google Chrome, and Safari browsers are supported by ZTNA.

## Full versus simple ZTNA policies

There are two ways to configure ZTNA rules in the GUI by using a full or simple ZTNA policy.

### Full ZTNA policy

In a full ZTNA policy, the CLI configuration remains the same as previous versions. Administrators can configure ZTNA policies from the *Policy & Objects > Proxy Policy* page, and by setting the *Type* to *ZTNA*.

<!-- page 1613 -->

### Simple ZTNA policy

In a simple ZTNA policy, a regular firewall policy is used for policy management. When creating a new firewall policy, administrators can configure a ZTNA policy by setting the *Type* to *ZTNA*.

<!-- page 1614 -->

A simple ZTNA policy cannot control access based on the destination interface or the real server’s destination address. See the Examples on page 1615 section for detailed configurations.

### Authentication for ZTNA policies

Authentication remains largely the same between both ZTNA policy configuration modes. You can specify user groups under *Source* to define the groups in which the access control applies to. However, the underlying authentication schemes and rules must still be in place to direct the traffic to the ZTNA application gateway.

### Authentication for regular firewall policies

Authentication for regular firewall policies is traditionally handled by authd, which does not require an authentication scheme and rules to be configured in order to function. This enhancement allows authentication for regular firewall policies to be handled by WAD so that the authentication scheme and rules are used to determine the type of authentication and the traffic that requires authentication. This option is disabled by default, but can be enabled as follows:

<!-- page 1615 -->

```
config firewall auth-portal
    set proxy-auth {enable | disable}
end
```

### Redirecting a simple ZTNA policy to a full ZTNA policy

An option is added so that after matching a simple ZTNA policy, the traffic can be redirected for a full ZTNA policy match. This setting can only be configured from the CLI, and it is disabled by default.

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

<!-- page 1616 -->

| **Name** | *ZTNA-webserver* |
|---|---|
| **Type** | *ZTNA* |
| **Incoming Interface** | *port3* |
| **Source** | *all* |
| **Destination** | *Webserver1* (10.88.0.3/32) |
| **ZTNA Server** | *ZTNA-webserver* |
| **Schedule** | *always* |
| **Action** | *ACCEPT* |

**3.** Click *OK*.

**To configure a full ZTNA policy in the CLI:**

```
config firewall proxy-policy
    edit 1
        set name "ZTNA-webserver"
        set proxy access-proxy
        set access-proxy "ZTNA-webserver"
        set srcintf "port3"
        set srcaddr "all"
        set dstaddr "Webserver1"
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
9 logs found.
9 logs returned.
1: date=2023-03-06 time=20:16:11 eventtime=1678162572109525759 tz="-0800" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=28597
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.88.0.3
dstport=9443 dstintf="port2" dstintfrole="dmz" sessionid=20140 srcuuid="b458a65a-f759-51ea-d7df-
ef2e750026d1" service="tcp/9443" proxyapptype="http" proto=6 action="accept" policyid=1
policytype="proxy-policy" poluuid="1c0a04b8-bc85-51ed-48ba-7d43279fb899" policyname="ZTNA-
webserver" duration=3604 gatewayid=1 vip="ZTNA-webserver" accessproxy="ZTNA-webserver"
clientdevicemanageable="manageable" wanin=303150 rcvdbyte=303150 wanout=3755 lanin=2813
sentbyte=2813 lanout=304697 appcat="unscanned"
```

<!-- page 1617 -->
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
| **ZTNA server** | *ZTNA-webserver* |

**3.** Click *OK*.

**To configure a simple ZTNA policy in the CLI:**

```
config firewall policy
    edit 9
        set name "ZTNA-webserver-fp"
        set srcintf "port3"
        set dstintf "any"
        set action accept
        set srcaddr "all"
        set dstaddr "ZTNA-webserver"
        set schedule "always"
        set service "ALL"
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
1: date=2023-03-06 time=23:01:55 eventtime=1678172515724776640 tz="-0800" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=31687
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.88.0.3
dstport=9443 dstintf="port2" dstintfrole="dmz" sessionid=28076 srcuuid="b458a65a-f759-51ea-d7df-
ef2e750026d1" service="tcp/9443" proxyapptype="http" proto=6 action="accept" policyid=9
policytype="proxy-policy" poluuid="1f1d5036-bcaa-51ed-1d28-687edafe9439" policyname="ZTNA-
webserver-fp" duration=75 gatewayid=1 vip="ZTNA-webserver" accessproxy="ZTNA-webserver"
clientdevicemanageable="manageable" wanin=3445 rcvdbyte=3445 wanout=1189 lanin=2358 sentbyte=2358
lanout=4759 appcat="unscanned"
```

<!-- page 1618 -->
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

**1.** Go to *Policy & Objects > Firewall Policy* and edit the *ZTNA-webserver-fp* policy. **2.** For the *Source* field, click the *+* and add the user group named *LDAP-Remote-Allowed-Group*. **3.** For the *Security Posture Tag* field, click the *+* and add the *FortiAD.Info tag*. **4.** Click *OK*.

**To verify the configuration:**

**1.** Connect to the web server from a client. **2.** After selecting the client certificate, the browser will prompt for a username and password. Enter the username (tsmith) and their password. Upon a successful authentication, the user can access the web server. **3.** On the FortiGate, verify that the logs for the allowed traffic show the user tsmith and the tag EMS1_ZTNA_ FortiAD.Info:

```
# execute log filter field subtype ztna
# execute log display
18 logs found.
10 logs returned.
1: date=2023-03-06 time=23:25:23 eventtime=1678173923745891128 tz="-0800" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=32017
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.88.0.3
dstport=9443 dstintf="port2" dstintfrole="dmz" sessionid=29615 srcuuid="b458a65a-f759-51ea-
d7df-ef2e750026d1" service="tcp/9443" proxyapptype="http" proto=6 action="accept" policyid=9
policytype="proxy-policy" poluuid="1f1d5036-bcaa-51ed-1d28-687edafe9439" policyname="ZTNA-
webserver-fp" duration=106 user="tsmith" group="LDAP-Remote-Allowed-Group" authserver="LDAP-
fortiad" gatewayid=1 vip="ZTNA-webserver" accessproxy="ZTNA-webserver"
clientdeviceid="9A016B5A6E914B42AD4168C066EB04CA" clientdevicemanageable="manageable"
clientdevicetags="MAC_EMS1_ZTNA_all_registered_clients/EMS1_ZTNA_all_registered_clients/MAC_
EMS1_ZTNA_FortiAD.Info/EMS1_ZTNA_FortiAD.Info" emsconnection="online" wanin=301793
rcvdbyte=301793 wanout=3331 lanin=2877 sentbyte=2877 lanout=333000
fctuid="9A016B5A6E914B42AD4168C066EB04CA" appcat="unscanned"
```

<!-- page 1619 -->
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

<!-- page 1620 -->

**4.** From *Fabric & Connectors > Fabric Devices*, find the FortiGate that requires the use of these tags. **5.** Click *Edit* to update its synchronization settings. **6.** Under *Tag Types Being Shared*, select all types that apply. In this example, *Classification Tags* is selected in addition to the default *Zero Trust Tags*.

**7.** Click *Update* to save. **8.** On the FortiGate, go to *Policy & Objects > ZTNA*. Switch to the *Security Posture Tags* tab. Aside from the Security Posture type tags generated from tagging rules, Classification type tags are also retrieved.

<!-- page 1621 -->

### IP versus MAC security posture tags

FortiOS utilizes security posture tags in ZTNA policies and standard firewall policies, however each policy type uses different information from within the tag.

**ZTNA policy**

ZTNA policies allow users to securely access resources through an encrypted access proxy. This simplifies remote access by reducing the need for remote access VPN and allowing only specific application access. ZTNA policies do not rely on the IP address or MAC address of the connecting clients. Instead, the aim of ZTNA is to provide device identification, user authentication, and role-based application access. This means that using an IP or MAC security posture tag will yield the same result.

**Firewall policy**

Firewall policies use ZTNA security posture tags in the source and destination fields to provide an additional factor for identification when implementing role-based zero trust access. This means that the tag address type (IP or MAC) is considered by the FortiGate and must be selected appropriately. These policies typically apply to local on-net users, and may also be used for remote users when paired with VPNs.

FortiGate will only learn the IP/MAC address information of directly connected FortiClient endpoints (for example, the gateway of the FortiClient). FortiGates may also learn the IP and MAC address for FortiClient endpoints that are directly connected to another FortiGate when EMS has been configured to share this tagging information with other FortiGates in a Security Fabric. See Configuring EMS to share tagging information with multiple FortiGates for more details.

<!-- page 1622 -->

### Using any versus all tags inside a ZTNA policy

When configuring the ZTNA policy to control access, the *Security posture tags* option can be set to *Any* or *All*:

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

<!-- page 1623 -->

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

<!-- page 1624 -->
## ZTNA tag caching and direct tag synchronization

FortiOS supports resilient ZTNA enforcement by allowing tag evaluation to continue using cached endpoint information when communication with FortiClient EMS is temporarily unavailable. This improves reliability by preventing unnecessary access disruptions caused by EMS connectivity issues. The cache duration is configurable and has a default of 180s.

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

<!-- page 1625 -->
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

<!-- page 1626 -->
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

<!-- page 1627 -->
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

<!-- page 1628 -->
This configuration will result in a failure to connect when `verify-cert` is enabled, since the vhost does not match the provided certificate. The following ZTNA Connection Error page is displayed after the client attempts to access the ZTNA server by entering `https://badexample.fortidemo.fortinet.com:9043` in their browser. Note that this address resolves to 10.0.3.10.

<!-- page 1629 -->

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

<!-- page 1630 -->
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

<!-- page 1631 -->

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
