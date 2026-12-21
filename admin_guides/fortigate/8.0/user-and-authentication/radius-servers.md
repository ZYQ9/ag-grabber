---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "User & Authentication"
title: "RADIUS servers"
pages: [3967, 4015]
---

# RADIUS servers

<!-- page 3967 -->

Remote Authentication and Dial-In User Service (RADIUS) is a broadly supported client-server protocol that provides centralized authentication, authorization, and accounting functions. RADIUS clients are built into gateways that allow access to networks such a VPN server, network access server (NAS), and a network switch or firewall that uses authentication.

RADIUS servers use UDP packets to communicate with the RADIUS clients on the network to authenticate users before allowing them access to the network, authorize access to resources by appropriate users, and account or bill for those resources that are used. RADIUS servers are currently defined by RFC 2865 (RADIUS) and RFC 2866 (RADIUS Accounting), and listen on either UDP ports 1812 (authentication) and 1813 (accounting), or ports 1645 (authentication) and 1646 (accounting) requests. RADIUS servers exist for all major operating systems.

The RADIUS server must be configured to accept the FortiGate as a client so it can use the authentication and accounting functions of the RADIUS server.

<!-- page 3968 -->

To secure RADIUS connections, consider using RADSEC over TLS. See Configuring a RADSEC client on page 4007.

RADIUS authentication with a FortiGate requires the following:

- Configuring one or more RADIUS server profiles on the FortiGate.

- Assigning the RADIUS server profile to a user or user group.

- Applying the user or user group to a firewall policy.

RADIUS authentication can be applied to many FortiGate functions, such as firewall authentication, SSL and IPsec VPNs, administrator profiles, ZTNA, explicit proxy, wireless, 802.1X, and more.

The RADIUS server uses a shared secret key with MD5 hashing to encrypt information passed between RADIUS servers and clients. Typically, only user credentials are encrypted. Additional security can be configured through IPsec tunnels by placing the RADIUS server behind another VPN gateway.

The following topics provide more information about RADIUS servers:

- Configuring a RADIUS server on page 3968

- Using multiple RADIUS servers on page 3972

- RADIUS AVPs and VSAs on page 3975

- RADIUS VSAs for captive portal redirects on page 3977

- Restricting RADIUS user groups to match selective users on the RADIUS server on page 3979

- Configuring RADIUS SSO authentication on page 3980

- Trigger RADIUS authentication with DNS and ICMP queries on page 3986

- RSA ACE (SecurID) servers on page 3989

- Support for Okta RADIUS attributes filter-Id and class on page 3993

- Sending multiple RADIUS attribute values in a single RADIUS Access-Request on page 3995

- Traffic shaping based on dynamic RADIUS VSAs on page 3996

- RADIUS Termination-Action AVP in wired and wireless scenarios on page 4003

- Configuring a RADSEC client on page 4007

- RADIUS integrated certificate authentication for Agentless VPN on page 4012

## Configuring a RADIUS server

A RADIUS server can be configured in the GUI by going to *User & Authentication > RADIUS Servers*, or in the CLI under `config user radius`.

### Basic configuration

The following table summarizes the common RADIUS settings that can be configured in the GUI and CLI.

| **GUI field** | **CLI setting** | **Description** |
|---|---|---|
| *Name* | `edit <name>` | Define the RADIUS server object within FortiOS. |
| **GUI field** | **CLI setting** | **Description** |
| *Authentication* *method* | `set auth-type {auto \| ms_` `chap_v2 \| ms_chap \|` `chap \| pap}` | Specify the authentication method, or select *Default*/`auto` to negotiate PAP, MSCHAP_v2, and CHAP in that order. |
| *NAS IP* | `set nas-ip <IPv4_address>` | Optional setting, also known as Calling-Station-Id. Specify the IP address the FortiGate uses to communicate with the RADIUS server. If left unconfigured, the FortiGate will use the IP address of the interface that communicates with the RADIUS server. |
| *Include in every* *user group* | `set all-usergroup {enable \|` `disable}` | Optional setting to add the RADIUS server to each user group. This allows each user group to try and authenticate users against the RADIUS server if local authentication fails. |

> *Primary Server*

| *IP/Name* | `set server <string>` | Enter the IP address or resolvable FQDN of the RADIUS server. |
|---|---|---|
| *Secret* | `set secret <password>` | Enter the password used to connect to the RADIUS server. |

<!-- page 3969 -->

There is an option in the GUI to configure a second server, and a third server can be configured in the CLI (see Using multiple RADIUS servers on page 3972).

### Advanced settings

Advanced settings for RADIUS servers can be configured in the CLI. The following are some commonly used settings.

**To edit the port used to connect with the RADIUS server:**

```
config system global
    set radius-port <integer>
end
```

**To edit the default setting for password encoding and username case sensitivity:**

```
config user radius
    edit <name>
        set password-encoding {auto | ISO-8859-1}
        set username-case-sensitive {enable | disable}
    next
end
```

<!-- page 3970 -->
| **Command** | **Description** |
|---|---|
| `password-encoding {auto \|` `ISO-8859-1}` | Set the password encoding to use the original encoding or ISO-8859-1 (default = auto). The `auth-type` must be `auto` or `pap` to change this setting. |
| `username-case-sensitive` `{enable \| disable}` | Enable/disable case sensitive usernames (default = disable). |

**To configure different transport protocols:**

```
config user radius
    edit <name>
        set transport-protocol {udp | tcp | tls}
    next
end
```

| **Command** | **Description** |
|---|---|
| `transport-protocol {udp \|` `tcp \| tls}` | Set the type of transport protocol to use: • `udp`: use UDP (default) • `tcp`: use TCP, but no TLS security • `tls`: use TLS over TCP |

When `transport-protocol` is set to `tls`, `config user radius` also accepts `set pqc-policy {enable |` `disable}`. This setting controls whether post-quantum cryptography is used for the TLS connection. The default is `enable`. The setting is hidden when `transport-protocol` is set to `udp`.

When `pqc-policy` is enabled (the default), the TLS connection offers the hybrid post-quantum key exchange X25519MLKEM768 (X25519 with ML-KEM-768) in the TLS 1.3 Client Hello, alongside classical x25519. If the server supports TLS 1.3 and X25519MLKEM768, that group is negotiated. Some legacy servers fail the handshake when the Client Hello includes post-quantum key shares. Set `pqc-policy disable` to omit post-quantum groups from the Client Hello.

**To configure a RADSEC client with TLS:**

```
config user radius
    edit <name>
        set transport-protocol tls
        set ca-cert <string>
        set client-cert <string>
        set tls-min-proto-version {default | SSLv3 | TLSv1 | TLSv1-1 | TLSv1-2}
        set server-identity-check {enable | disable}
    next
end
```

| **Command** | **Description** |
|---|---|
| `ca-cert <string>` | Set the CA certificate of server to trust under TLS. |
| `client-cert <string>` | Set the client certificate to use under TLS. |
| **Command** | **Description** |
| `tls-min-proto-version` `{default \| SSLv3 \|` `TLSv1 \| TLSv1-1 \|` `TLSv1-2}` | Set the minimum supported protocol version for TLS connections: • `default`: follow the system global setting • `SSLv3`: use SSLv3 • `TLSv1`: use TLSv1 • `TLSv1-1`: use TLSv1.1 • `TLSv1-2`: use TLSv1.2 |
| `server-identity-check` `{enable \| disable}` | Enable/disable RADIUS server identity check, which verifies the server domain name/IP address against the server certificate (default = enable). |

<!-- page 3971 -->

For RADSEC over TLS example configuration, see Configuring a RADSEC client on page 4007.

It is best practice to enable RadSec over TLS whenever the FortiGate and RADIUS connection must pass through unencrypted transport. When using TCP and UDP transport modes, it is recommended to ensure the FortiGate and RADIUS connection passes through a trusted network or the connection passes through an encrypted tunnel over untrusted networks.

To account for dynamic IP address changes, such as those governed by SD-WAN rules, interface names can be used to define the source IP addresses in RADIUS, LDAP, and DNS configurations using the `source-ip-interface` command. See Implement the interface name as the source IP address in RADIUS, LDAP, and DNS configurations on page 426.

### RADIUS Connection

When using TCP or UDP as transport, it is possible for the RADIUS protocol to be compromised by the vulnerability described in CVE-2024-3596. In order to protect against this RADIUS vulnerability, as a RADIUS client, FortiGate will:

**1.** Force the validation of message authenticator. **2.** Reject RADIUS response with unrecognized `proxy-state` attribute.

Message authenticator checking is made mandatory under UDP/TCP. It is not mandatory when using TLS.

Therefore, if FortiGate is using UDP/TCP mode without RADSEC, the RADIUS server should be patched to ensure the message authenticator attribute is used in its RADIUS messages. Check with your RADIUS server vendor for information about support for the message authenticator attribute.

In the case that the RADIUS server cannot be immediately patched, you may optionally disable message authenticator checking from the CLI under your RADIUS server configurations:

```
config user radius
    edit <server>
        set require-message-authenticator disable
    next
end
```

The `require-message-authenticator` setting is enable by default.

<!-- page 3972 -->

It is best practice to enable RadSec over TLS whenever the FortiGate and RADIUS connection must pass through unencrypted transport. When using TCP and UDP transport modes, it is recommended to ensure the FortiGate and RADIUS connection passes through a trusted network or the connection passes through an encrypted tunnel over untrusted networks.

## Using multiple RADIUS servers

There are several ways to implement multiple RADIUS servers, and each has a different effect on user authentication. The three main options available are:

- Add a second (or third) RADIUS server in the same profile.

- Add a second RADIUS server profile, and add both to the same user group.

- Use two RADIUS server profiles for two user groups (one for each).

### Adding a second server in a RADIUS profile

A second RADIUS server can be configured in the same RADIUS profile so in the event the first RADIUS server does not respond, the second server can be checked. If the first RADIUS server responds with an Access-Reject, no further servers are queried.

**To add a second server in a RADIUS profile:**

**1.** Go to *User & Authentication > RADIUS Servers* and click *Create New*. **2.** Enter the following:

| **Name** | *RADIUS_with_2ndary* |
|---|---|
| **Authentication method** | *Default* |

> **Primary Server**

| **IP/Name** | *1.1.1.1* |
|---|---|
| **Secret** | Enter the password used to connect to the RADIUS server. |

> **Secondary Server**

| **IP/Name** | *2.2.2.2* |
|---|---|
| **Secret** | Enter the password used to connect to the RADIUS server. |

<!-- page 3973 -->

**3.** Click *OK*.

### Adding two RADIUS server profiles in the same user group

When two separate RADIUS profiles are added to a user group, the FortiGate sends an Access-Request simultaneously to both RADIUS servers, and authentication succeeds if either server sends back an Access-Accept. This example includes the settings from the previous example where one or more of the RADIUS server profiles has a secondary server configured.In this case, the secondary server in the *RADIUS_with_2ndary* profile, 2.2.2.2, is only checked if the primary server of this profile times out and the *fac_radius_server* profile does not return an Access-Accept.

**To add two RADIUS server profiles in the same user group:**

**1.** Go to *User & Authentication > RADIUS Servers*, click *Create New*, and configure the RADIUS servers as needed (refer to the previous example). **2.** Go to *User & Authentication > User Groups* and click *Create New*. **3.** Enter the following:

| **Name** | *RADIUS_GROUP* |
|---|---|
| **Type** | *Firewall* |

**4.** In the *Remote Groups* table, click *Add*. **5.** Select *RADIUS_with_2ndary* and click *OK*. **6.** Click *Add*, select *fac_radius_server*, then click *OK*.

<!-- page 3974 -->

**7.** Click *OK*.

### Using separate RADIUS server profiles for separate user groups

In this example, the FortiGate first evaluates if the user belongs to the first listed group (*radius_group*) in the policy. If the user fails to authenticate to this group, then the FortiGate checks if the user can successfully authenticate to the second user group (*radius_group_2*). Refer to the first and second examples for detailed instructions.

**To use separate RADIUS server profiles for separate user groups:**

**1.** Configure the RADIUS server profiles: **a.** Go to *User & Authentication > RADIUS Servers* and click *Create New*. **b.** Configure two RADIUS servers, *fac_radius_server* and *RADIUS_with_2ndary*, as needed (refer to the previous example). **2.** Configure the firewall groups: **a.** Go to *User & Authentication > User Groups* and click *Create New*. **b.** Configure two firewall groups, one named *radius_group* with remote server member *fac_radius_server*, and one named *radius_group_2* with remote server member *RADIUS_with_2ndary* (refer to the previous example).

**3.** Configure the firewall policy: **a.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **b.** For *Source*, click *User* then select *radius_group* and *radius_group_2*. Click *Address* and select *LAN* *address*. **c.** Configure the other settings as needed. **d.** Click *OK*.

<!-- page 3975 -->

## RADIUS AVPs and VSAs

This topic describes RADIUS Attribute Value Pairs (AVPs) and Vendor-Specific Attributes (VSAs).

### AVPs

RADIUS packets include a set of AVPs to identify information about the user, their location, and other information. The IETF defined a set of 255 standard attributes, which are well known and come in the form of Type, Length, Value (for more details, refer to RFC 2865). Of the standard 255, the FortiGate sends the following RADIUS attributes:

| **RADIUS** **attribute** **number** | **Name** | **Description** |
|---|---|---|
| 1 | User-Name | Name of the user being authenticated by the RADIUS server. |
| 4 | NAS-IP-Address | IP address of the network access server (NAS) that is requesting authentication. The NAS is the FortiGate. |
| 8 | Framed-IP- Address | IP address to be configured for the user, by sending the IP address of a user to the RADIUS server in the Access-Request packet. |
| 25 | Class | Used in accounting packets and requests for firewall, WiFi, and proxy authentication. The attribute is returned in the Access-Accept message and is added to all accounting packets. |
| 26 | Fortinet-VSA | See VSAs. |
| 32 | NAS-Identifier | Identifier or IP address of the NAS that is requesting authentication. The NAS is the FortiGate. |
| 42 | Acct-Input-Octets | Number of octets received from the port over the course of this service being provided. Used to charge the user for the amount of traffic they used. |
| 43 | Acct-Output- Octets | Number of octets sent to the port while delivering this service. Used to charge the user for the amount of traffic they used. |
| 44 | Acct-Session-Id | Unique number assigned to each start and stop record to make it easy to match them, and to eliminate duplicate records. |
| 55 | Event-Timestamp | Records the time that the event occurred on the NAS. The timestamp is measured in seconds since January 1, 1970 00:00 UTC. Before the Event-Timestamp attribute can be sent in a packet, make sure that the correct time is set on the FortiGate. |

<!-- page 3976 -->

### VSAs

Some vendors want or need to send attributes that do not match any of the defined IETF attributes. This can be accomplished by using RADIUS attribute type 26, which allows a vendor to encapsulate their own specific attributes in this standard AVP.

In order to support VSAs, the RADIUS server requires a dictionary to define the VSAs. This dictionary is typically supplied by the client or server vendor.

The Fortinet RADIUS vendor ID is 12356 and contains the following attributes:

| **Attribute name** | **Attribute number** | **Attribute value format** |
|---|---|---|
| Fortinet-Group-Name | 1 | String |
| Fortinet-Client-IP-Address | 2 | IP address |
| Fortinet-Vdom-Name* | 3 | String |
| Fortinet-Client-IPv6-Address | 4 | Octets |
| Fortinet-Interface-Name | 5 | String |
| Fortinet-Access-Profile | 6 | String |
| Fortinet-SSID | 7 | String |
| Fortinet-AP-Name | 8 | String |
| Fortinet-FAC-Auth-Status | 11 | String |
| Fortinet-FAC-Token-ID | 12 | String |
| Fortinet-FAC-Challenge-Code | 15 | String |
| Fortinet-Webfilter-Category-Allow | 16 | String |
| Fortinet-Webfilter-Category-Block | 17 | Octets |
| Fortinet-Webfilter-Category-Monitor | 18 | Octets |
| Fortinet-AppCtrl-Category-Allow | 19 | Octets |
| Fortinet-AppCtrl-Category-Block | 20 | Octets |
| Fortinet-AppCtrl-Risk-Allow | 21 | Octets |
| Fortinet-AppCtrl-Risk-Block | 22 | Octets |
| Fortinet-WirelessController-Device-MAC | 23 | Ether |
| Fortinet-WirelessController-WTP-ID | 24 | String |
| Fortinet-WirelessController-Assoc-Time | 25 | Date |
| Fortinet-FortiWAN-AVPair | 26 | String |
| Fortinet-Captive-Portal-URL | 27 | String |
| Fortinet-FDD-Access-Profile | 30 | String |
| **Attribute name** | **Attribute number** | **Attribute value format** |
| Fortinet-FDD-Trusted-Hosts | 31 | String |
| Fortinet-FDD-SPP-Name | 32 | String |
| Fortinet-FDD-Is-System-Admin | 33 | String |
| Fortinet-FDD-Is-SPP-Admin | 34 | String |
| Fortinet-FDD-SPP-Policy-Group | 35 | String |
| Fortinet-FDD-Allow-API-Access | 36 | String |
| Fortinet-Fpc-User-Role | 40 | String |
| Fortinet-Tenant-Identification | 41 | String |
| Fortinet-Host-Port-AVPair | 42 | String |
| Fortinet-PreShared-Key-Name | 43 | String |
| Fortinet-AS-Credential-Hash | 44 | String |

<!-- page 3977 -->

* For Fortinet-Vdom-Name, users can be tied to a specific VDOM on the FortiGate. Refer to the documentation provided by your RADIUS server for configuration details.

## RADIUS VSAs for captive portal redirects

RADIUS Vendor-Specific Attributes (VSA) for captive portal redirects provide a smoother user experience during captive portal redirects, especially in environments where vendor-specific attributes are heavily used, such as corporate networks or public Wi-Fi hotspots.

**To configure RADIUS VSA for captive portal redirects:**

**1.** Configure a RADIUS user:

```
config user radius
    edit "pc05"
        set server "172.16.200.55"
        set secret ***************
    next
end
```

**2.** Add the user to a group:

```
config user group
    edit "radius-group"
        set member "pc05"
    next
end
```

**3.** Configure the interface to use captive portal authentication and the group:

<!-- page 3978 -->

```
config system interface
    edit "port2"
        set security-mode captive-portal
        set security-groups "radius-group"
    next
end
```

**4.** Configure the firewall policy:

```
config firewall policy
    edit 1
        set name "1"
        set srcintf "port2"
        set dstintf "mgmt"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set logtraffic all
        set nat enable
    next
end
```

**5.** To check the configuration, on a client PC: **a.** Use a browser to access a web server. **b.** Authenticate using RADIUS. **c.** Browse the redirect to https://www.fortinet.com. **d.** Check the list of authenticated users:

```
# diagnose firewall auth list
10.1.100.11, 962341
        src_mac: 00:0c:29:61:d4:13
        type: fw, id: 0, duration: 752, idled: 2
        expire: 298, allow-idle: 300
        flag(10): radius
        server: pc05
        packets: in 8531 out 7654, bytes: in 7972540 out 1104574
        group_id: 1
        group_name: radius-group
----- 1 listed, 0 filtered ------
```

<!-- page 3979 -->
## Restricting RADIUS user groups to match selective users on the RADIUS server

When a user group is configured in FortiOS to authenticate against a RADIUS server, it will allow any valid user account on the RADIUS server to match that user group. Sometimes you might want to specify which users on the RADIUS server should match a particular user group on the FortiGate. This can be accomplished using the RADIUS attribute value pair (AVP) 26, known as a Vendor-Specific Attribute (VSA). This attribute allows the Fortinet-Group-Name VSA to be included in the RADIUS response. In FortiOS, the user group must be configured to specifically match this group.

In the following example, a RADIUS Network Policy Server (NPS) has been configured to have the Fortinet-Group-Name be *IT*, and assumes that the user group, *RADIUS_IT* has been created, which authenticates to the *RADIUS_NPS* server.

**To configure specific group matching in the GUI:**

**1.** Go to *User & Authentication > User Groups* and edit the *RADIUS_IT* group. **2.** In the *Remote Groups* table, select the *RADIUS_NPS* server and click *Edit*. The *Add Group Match* pane opens. **3.** For *Groups*, select *Specify* and enter the group name configured on the RADIUS server (*IT*). **4.** Click *OK*.

<!-- page 3980 -->

**5.** Click *OK*.

**To configure specific group matching in the CLI:**

```
config user group
    edit "RADIUS_IT"
        set member "RADIUS_NPS"
        config match
            edit 1
                set server-name "RADIUS_NPS"
                set group-name "IT"
            next
        end
    next
end
```

To change the matching back to any group, under `config match`, enter `delete 1`. Changing the `group-name` to `"Any"` will cause the FortiGate to match the Fortinet-Group-Name with the literal string, `Any`.

## Configuring RADIUS SSO authentication

A common RADIUS SSO (RSSO) topology involves a medium-sized company network of users connecting to the Internet through the FortiGate and authenticating with a RADIUS server. The following describes how to configure FortiOS for this scenario. The example makes the following assumptions:

- VDOMs are not enabled.

- The super_admin account is used for all FortiGate configuration.

- A RADIUS server is installed on a server or FortiAuthenticator and uses default attributes.

- BGP is used for any dynamic routing.

- You have configured authentication event logging under *Log & Report*.

Example.com has an office with 20 users on the internal network who need access to the Internet. The office network is protected by a FortiGate-60C with access to the Internet through the wan1 interface, the user

<!-- page 3981 -->

network on the internal interface, and all servers are on the DMZ interface. This includes an Ubuntu sever running FreeRADIUS. This example configures two users:

| **User** | **Account** |
|---|---|
| Pat Lee | plee@example.com |
| Kelly Green | kgreen@example.com |

Configuring this example consists of the following steps:

**1.** Configure RADIUS. **2.** Configure FortiGate interfaces. **3.** Configure a RSSO agent. **4.** Create a RSSO user group. **5.** Configure security policies. **6.** Test the configuration.

**To configure RADIUS:**

Configuring RADIUS includes configuring a RADIUS server such as FreeRADIUS on user's computers and configuring users in the system. In this example, Pat and Kelly belong to the exampledotcom_employees group. After completing the configuration, you must start the RADIUS daemon. The users have a RADIUS client installed on their PCs that allow them to authenticate through the RADIUS server.

For any problems installing FreeRADIUS, see the FreeRADIUS documentation.

**To configure FortiGate interfaces:**

You must define a DHCP server for the internal network, as this network type typically uses DHCP. The wan1 and dmz interfaces are assigned static IP addresses and do not need a DHCP server. The following table shows the FortiGate interfaces used in this example:

| **Interface** | **Subnet** | **Act as DHCP server** | **Devices** |
|---|---|---|---|
| wan1 | 172.20.120.141 | No | Internet service provider |
| dmz | 10.11.101.100 | No | Servers including RADIUS server |
| internal | 10.11.102.100 | Yes: x.x.x.110-250 | Internal user network |

<!-- page 3982 -->

**1.** Go to *Network > Interfaces*. **2.** Edit wan1:

| **Alias** | Internet |
|---|---|
| **Addressing Mode** | Manual |
| **IP/Network Mask** | 172.20.120.141/255.255.255.0 |
| **Administrative Access** | HTTPS, SSH |
| **Enable DHCP Server** | Not selected |
| **Comments** | Internet |
| **Administrative Status** | Up |

**3.** Click *OK*. **4.** Edit dmz:

| **Alias** | Servers |
|---|---|
| **Addressing Mode** | Manual |
| **IP/Network Mask** | 10.11.101.100/255.255.255.0 |
| **Administrative Access** | HTTPS, SSH, PING, SNMP |
| **Enable DHCP Server** | Not selected |
| **Listen for RADIUS** **Accounting Messages** | Select |
| **Comments** | Servers |
| **Administrative Status** | Up |

**5.** Click *OK*. **6.** Edit internal:

| **Alias** | Internal network |
|---|---|
| **Addressing Mode** | Manual |
| **IP/Network Mask** | 10.11.102.100/255.255.255.0 |
| **Administrative Access** | HTTPS, SSH, PING |
| **Enable DHCP Server** | Select |
| **Address Range** | 10.11.102.110 - 10.11.102.250 |
| **Netmask** | 255.255.255.0 |
| **Default Gateway** | Same as Interface IP |
| **Comments** | Internal network |
| **Administrative Status** | Up |

<!-- page 3983 -->

**To create a RADIUS SSO agent:**

**1.** Go to *Security Fabric > External Connectors*. **2.** Click *Create New*. **3.** Under *Endpoint/Identity*, select *RADIUS Single Sign-On Agent*. **4.** Enable *Use RADIUS Shared Secret*. Enter the RADIUS server's shared secret. **5.** Enable *Send RADIUS Responses*. Click *OK*.

**To create a RADIUS SSO user group:**

**1.** Go to *User & Authentication > User Groups*. **2.** Click *Create New*. **3.** For *Type*, select *RADIUS Single Sign-On (RSSO)*. **4.** In *RADIUS Attribute Value*, enter the name of the RADIUS user group that this local user group represents. **5.** Click *OK*.

### Configuring security policies

The following security policies are required for RADIUS SSO:

| **Sequence** **Number** | **From** | **To** | **Type** | **Schedule** | **Description** |
|---|---|---|---|---|---|
| 1 | internal | wan1 | RADIUS SSO | Business hours | Authenticate outgoing user traffic |
| 2 | internal | wan1 | Regular | Always | Allow essential network services and VoIP |
| 3 | dmz | wan1 | Regular | Always | Allow servers to access the Internet |
| 4 | internal | dmz | Regular | Always | Allow users to access servers |
| 5 | any | any | Deny | Always | Implicit policy denying all traffic that has not been matched |

You must place the RADIUS SSO policy at the top of the policy list so that it is matched first. The only exception to this is if you have a policy to deny access to a list of banned users. In this case, you must put that policy at the top so that the RADIUS SSO does not mistakenly match a banned user or IP address.

You must configure lists before creating security policies.

**Schedule**

You must configure a business_hours schedule. You can configure a standard Monday to Friday 8 AM to 5 PM schedule, or whatever days and hours covers standard work hours at the company.

<!-- page 3984 -->

**Address groups**

You must configure the following address groups:

| **Name** | **Interface** | **Address range included** |
|---|---|---|
| internal_network | internal | 10.11.102.110 to 10.11.102.250 |
| company_servers | dmz | 10.11.101.110 to 10.11.101.250 |

**Service groups**

You must configure the service groups. The services listed are suggestions and you may include more or less as required:

| **Name** | **Interface** | **Description of services to be** **included** |
|---|---|---|
| essential_network_services | internal | Any network protocols required for normal network operation such as DNS, NTP, BGP |
| essential_server_services | dmz | All the protocols required by the company servers such as BGP, HTTP, HTTPS, FTP, IMAP, POP3, SMTP, IKE, SQL, MYSQL, NTP, TRACEROUTE, SOCKs, and SNMP |
| user_services | internal | Any protocols required by users such as HTTP, HTTPS, FTP |

The following security policy configurations are basic and only include logging and default AV and IPS. These policies allow or deny access to non-RADIUS SSO traffic. These are essential as network services including DNS, NTP, and FortiGuard require access to the Internet.

**To configure security policies:**

**1.** Go to *Policy & Objects > Firewall Policy*. **2.** Click *Create New*. **3.** Configure the policy as follows, then click *OK*:

| **Incoming Interface** | Internal |
|---|---|
| **Source Address** | internal_network |
| **Outgoing Interface** | wan1 |
| **Destination Address** | all |
| **Schedule** | always |
| **Service** | essential_network_services |
| **Action** | ACCEPT |
| **NAT** | ON |
| **Security Profiles** | ON: AntiVirus, IPS |
| **Log Allowed Traffic** | ON |
| **Comments** | Essential network services |

<!-- page 3985 -->

**4.** Click *Create New*, and configure the new policy as follows, then click *OK*:

| **Incoming Interface** | dmz |
|---|---|
| **Source Address** | company_servers |
| **Outgoing Interface** | wan1 |
| **Destination Address** | all |
| **Schedule** | always |
| **Service** | essential_server_services |
| **Action** | ACCEPT |
| **NAT** | ON |
| **Security Profiles** | ON: AntiVirus, IPS |
| **Log Allowed Traffic** | enable |
| **Comments** | Company servers accessing the Internet |

**5.** Click *Create New*, and configure the new policy as follows, then click *OK*:

| **Incoming Interface** | Internal |
|---|---|
| **Source Address** | internal_network |
| **Outgoing Interface** | dmz |
| **Destination Address** | company_servers |
| **Schedule** | always |
| **Service** | all |
| **Action** | ACCEPT |
| **NAT** | ON |
| **Security Profiles** | ON: AntiVirus, IPS |
| **Log Allowed Traffic** | enable |
| **Comments** | Access company servers |

**6.** Click *Create New*, and configure the RADIUS SSO policy as follows, then click *OK*. This policy allows access for members of specific RADIUS groups.

<!-- page 3986 -->

| **Incoming Interface** | Internal |
|---|---|
| **Source Address** | internal_network |
| **Source User(s)** | Select the user groups that you created for RSSO. |
| **Outgoing Interface** | wan1 |
| **Destination Address** | all |
| **Schedule** | business_hours |
| **Service** | ALL |
| **Action** | ACCEPT |
| **NAT** | ON |
| **Security Profiles** | ON: AntiVirus, Web Filter, IPS, and Email Filter. In each case, select the default profile. |

**7.** Place the RSSO policy higher in the security policy list than more general policies for the same interfaces. Click *OK*.

**To test the configuration:**

Once configured, a user only needs to log in to their PC using their RADIUS account. After that, when they attempt to access the Internet, the FortiGate uses their session information to get their RADIUS information. Once the user is verified, they can access the website.

**1.** The user logs on to their PC and tries to access the Internet. **2.** The FortiGate contacts the RADIUS server for the user's information. Once confirmed, the user can access the Internet. Each step generates logs that enable you to verify that each step succeeded. **3.** If a step does not succeed, confirm that your configuration is correct.

## Trigger RADIUS authentication with DNS and ICMP queries

DNS and ICMP queries can trigger RADIUS authentication. In some situations, a RADIUS client cannot trigger authentication with only HTTP, HTTPS, or Telnet traffic, such as VoIP gateways or servers. Without RADIUS authentication there is no RADIUS accounting, which can be required in some circumstances.

In this example, a Client PC is used as a VoIP gateway.

<!-- page 3987 -->

**To configure FGT-B:**

**1.** Configure a RADIUS user:

```
config user radius
    edit "FreeRADIUS"
        set server "172.18.60.203"
        set secret **********
        set acct-interim-interval 600
        set auth-type pap
        set password-renewal disable
        config accounting-server
            edit 1
                set status enable
                set server "172.18.60.203"
                set secret **********
            next
        end
    next
end
```

**2.** Find the MAC address on the interface. In the RADIUS accounting start message it will be the *Called-* *Station-Id*.

```
# get hardware nic port10 | grep HW
Current_HWaddr
                 80:80:2c:a3:50:f3
Permanent_HWaddr 80:80:2c:a3:50:f3
```

**3.** Add the RADIUS user to a group:

```
config user group
    edit "remote-radius"
        set member "FreeRADIUS"
    next
end
```

**4.** Configure the interface:

```
config system interface
    edit "port10"
        set vdom "root"
        set ip 10.1.100.8 255.255.255.0
        set allowaccess ping https ssh http telnet
        set type physical
        set security-mode captive-portal
        set security-ip-auth-bypass enable
        set security-groups "remote-radius"
        set device-identification enable
        set snmp-index 12
        config ipv6
            set ip6-address 2008::8/64
            set ip6-allowaccess ping https http
        end
    next
end
```

<!-- page 3988 -->
**5.** Configure a policy:

```
config firewall policy
    edit 1
        set name "pol1"
        set srcintf "port10"
        set dstintf "port9"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set ssl-ssh-profile "custom-deep-inspection"
        set av-profile "default"
        set logtraffic all
        set nat enable
        set groups "remote-radius"
        set radius-ip-auth-bypass enable
    next
end
```

**To test the configuration:**

**1.** Trigger RADIUS authentication on the Client PC using the `ip-auth-bypass` feature configured on the FortiGate. This can be done by either:

- Pinging any external resource (ICMP query).

- Connecting to an external webpage using an FQDN URL in a browser with an empty cache, which requires a new DNS query. The FortiGate will use the Client PC IP address as the credentials for authentication. If successful, this will be followed by a RADIUS accounting start message. **2.** On FGT-B, check the local firewall authentication list. The RADIUS user that is used for `ip-auth-bypass` is the IP address of the Client PC. The source MAC address is the MAC address of the Client PC.

```
# diagnose firewall auth list
10.1.100.188, 10.1.100.188
        src_mac: 00:0c:29:44:be:b9
        type: fw, id: 0, duration: 16, idled: 10
        expire: 284, allow-idle: 300, max-life: 2384
        flag(14): hard radius
        server: FreeRADIUS
        packets: in 4 out 5, bytes: in 1105 out 1044
        group_id: 5
        group_name: remote-radius
----- 1 listed, 0 filtered ------
```

<!-- page 3989 -->
**3.** Check the RADIUS accounting start messages in the traffic between FGT-B and the RADIUS server. The MAC address of FGT-B is the *Called-Station-Id*, and the IP address of the Client PC is the *User-Name*.

## RSA ACE (SecurID) servers

SecurID is a two-factor system produced by the company RSA that uses one-time password (OTP) authentication. This system consists of the following:

- Portable tokens that users carry

- RSA ACE/Server

- Agent host (the FortiGate)

When using SecurID, users carry a small device or "token" that generates and displays a pseudo-random password. According to RSA, each SecurID authenticator token has a unique 64-bit symmetric key that is combined with a powerful algorithm to generate a new code every 60 seconds. The token is time-synchronized with the SecurID RSA ACE/Server.

<!-- page 3990 -->

The RSA ACE/Server is the SecurID system's management component. It stores and validates the information about the SecurID tokens allowed on your network. Alternately, the server can be an RSA SecurID 130 appliance.

The agent host is the server on your network. In this case, this is the FortiGate, which intercepts user logon attempts. The agent host gathers the user ID and password entered from the SecurID token and sends the information to the RSA ACE/Server for validation. If valid, the RSA ACE/Server returns a reply indicating that it is a valid logon and FortiOS allows the user access to the network resources specified in the associated security policy.

Configuring SecurID with FortiOS consists of the following:

**1.** Configure the RSA and RADIUS servers to work with each other. See RSA server documentation. **2.** Do one of the following: **a.** Configure the RSA SecurID 130 appliance. **b.** Configure the FortiGate as an agent host on the RSA ACE/Server. **3.** Configure the RADIUS server in FortiOS. **4.** Create a SecurID user group. **5.** Create a SecurID user. **6.** Configure authentication with SecurID.

The following instructions are based on RSA ACE/Server 5.1 and RSA SecurID 130 appliance. They assume that you have successfully completed all external RSA and RADIUS server configuration.

In this example, the RSA server is on the internal network and has an IP address of 192.168.100.102. The FortiOS internal interface address is 192.168.100.3. The RADIUS shared secret is fortinet123, and the RADIUS server is at IP address 192.168.100.202.

**To configure the RSA SecurID 130 appliance:**

**1.** Log on to the SecurID IMS console. **2.** Go to *RADIUS > RADIUS clients*, then select *Add New*.

> **RADIUS Client Basics**

| **Client Name** | FortiGate |
|---|---|
| **Associated RSA** **Agent** | FortiGate |

> **RADIUS Client Settings**

| **IP Address** | Enter the FortiOS internal interface. In this example, it is 192.168.100.3. |
|---|---|
| **Make / Model** | Select *Standard Radius*. |
| **Shared Secret** | Enter the RADIUS shared secret. In this example, it is fortinet123. |
| **Accounting** | Leave unselected. |
| **Client Status** | Leave unselected. |

**3.** Configure your FortiGate as a SecurID client: **4.** Click *Save*.

<!-- page 3991 -->

**To configure the FortiGate as an agent host on the RSA ACE/Server:**

**1.** On the RSA ACE/Server, go to *Start > Programs > RSA ACE/Server*, then *Database Administration - Host* *Mode*. **2.** From the *Agent Host* menu, select *Add Agent Host*. **3.** Configure the following:

| **Name** | FortiGate |
|---|---|
| **Network Address** | Enter the FortiOS internal interface. In this example, it is 192.168.100.3. |
| **Secondary Nodes** | You can optionally enter other IP addresses that resolve to the FortiGate. |

For more information, see the RSA ACE/Server documentation.

**To configure the RADIUS server in FortiOS:**

**1.** Go to *User & Authentication > RADIUS Servers*, then click *Create New*. **2.** Configure the following:

| **Name** | RSA |
|---|---|
| **Authentication method** | Select *Default*. |

> **Primary Server**

| **IP/Name** | 192.168.100.102. You can click *Test* to ensure the IP address is correct and that FortiOS can contact the RADIUS server. |
|---|---|
| **Secret** | fortinet123 |

**3.** Click *OK*.

**To create a SecurID user group:**

**1.** Go to *User & Authentication > User Groups*. Click *Create New*. **2.** Configure the following:

| **Name** | RSA_group |
|---|---|
| **Type** | Firewall |

**3.** In *Remote Groups*, click *Add*, then select the RSA server. **4.** Click *OK*.

**To create a SecurID user:**

**1.** Go to *User & Authentication > User Definition*. Click *Create New*. **2.** Configure the following:

| **User Type** | Remote RADIUS User |
|---|---|
| **Type** | wloman |
| **RADIUS Server** | RSA |
| **Contact Info** | (Optional) Enter email or SMS information. |
| **User Group** | RSA_group |

<!-- page 3992 -->

**3.** Click *Create*.

You can test the configuration by entering the `diagnose test authserver radius RSA auto wloman` `111111111` command. The series of 1s is the OTP that your RSA SecurID token generates that you enter for access.

### Configuring authentication with SecurID

You can use the SecurID user group in several FortiOS features that authenticate by user group:

- Security policy on page 3992

- IPsec VPN XAuth on page 3993

- PPTP VPN on page 3993

- Agentless VPN

Unless stated otherwise, the following examples use default values.

**Security policy**

The example creates a security policy that allows HTTP, FTP, and POP3 traffic from the internal interface to WAN1. If these interfaces are not available in FortiOS, substitute other similar interfaces.

**To configure a security policy with SecurID authentication:**

**1.** Go to *Policy & Objects > Firewall Policy*. **2.** Click *Create New*. **3.** Configure the following:

| **Incoming Interface** | internal |
|---|---|
| **Source Address** | all |
| **Source User(s)** | RSA_group |
| **Outgoing Interface** | wan1 |
| **Destination Address** | all |
| **Schedule** | always |
| **Service** | HTTP, FTP, POP3 |
| **Action** | ACCEPT |
| **NAT** | On |
| **Shared Shaper** | If you want to limit traffic or guarantee minimum bandwidth for traffic that uses the SecurID security policy, enable and use the default shaper, guarantee-100kbps. |
| **Log Allowed Traffic** | Enable if you want to generate usage reports on traffic that this policy has authenticated. |

<!-- page 3993 -->

**4.** Click *OK*.

**IPsec VPN XAuth**

In *VPN > IPsec Wizard*, select the SecurID user group on the *Authentication* page. The SecurID user group members must enter their SecurID code to authenticate.

**PPTP VPN**

When configuring PPTP in the CLI, set `usrgrp` to the SecurID user group.

**Agentless VPN**

You must map the SecurID user group to the portal that will serve SecurID users and include the SecurID user group in the security policy's *Source User(s)* field.

**To map the SecurID group to an Agentless VPN portal:**

**1.** Go to *VPN > Agentless VPN Settings*. **2.** Under *Authentication/Portal Mapping*, click *Create New*. **3.** Configure the following:

| **Users/Groups** | RSA_group |
|---|---|
| **Portal** | Select the desired portal. |

**4.** Click *OK*.

## Support for Okta RADIUS attributes filter-Id and class

RADIUS user group membership information can be returned in the filter-Id (11) and class (25) attributes in RADIUS Access-Accept messages. The group membership information can be used for group matching in FortiGate user groups in firewall policies and for FortiGate wildcard administrators with remote RADIUS authentication.

In this example, a FortiAuthenticator is used as the RADIUS server. A local RADIUS user on the FortiAuthenticator is configure with two groups in the filter-Id attribute: *okta-group1* and *okta-group2*.

<!-- page 3994 -->

**To create the RADIUS user and set the attribute type to override group information:**

```
config user radius
    edit "FAC193"
        set server "10.1.100.189"
        set secret **********
        set group-override-attr-type filter-Id
    next
end
```

FortiOS will only use the configured filter-Id attribute, even if the RADIUS server sends group names in both class and filter-id attributes. To return group membership information from the class attribute instead, set `group-override-attr-type` to `class`.

**To configure group match in the user group:**

**1.** Go to *User & Authentication > User Groups*. **2.** Click *Create New*. **3.** Enter a name for the group, and set *Type* to *Firewall*. **4.** In the *Remote Groups* table, click *Add*. **5.** Set *Remote Server* to the just created RADIUS server, *FAC193*. **6.** Set *Groups* to *Specify*, and enter the group name, `okta-group2`. The string must match the group name configured on the RADIUS server for the filter-Id attribute.

**7.** Click *OK*. The remote server is added to the *Remote Groups* table. **8.** Click *OK*. **9.** Add the new user group to a firewall policy and generate traffic on the client PC that requires firewall authentication, such as connecting to an external web server. **10.** After authentication, on the FortiGate, verify that traffic is authorized in the traffic log: **a.** Go to *Log & Report > Forward Traffic*. **b.** Verify that the traffic was authorized.

**To use the remote user group with group match in a system wildcard administrator configuration:**

**1.** Go to *System > Administrators*. **2.** Edit an existing administrator, or create a new one. **3.** Set *Type* to *Match all users in a remote server group*. **4.** Set *Remote User Group* to the remote server.

<!-- page 3995 -->

**5.** Configure the remaining settings as required. **6.** Click *OK*. **7.** Log in to the FortiGate using the remote user credentials on the RADIUS server. If the correct group name is returned in the filter-Id attribute, administrative access is allowed.

## Sending multiple RADIUS attribute values in a single RADIUS Access-Request

A managed FortiSwitch can be configured to send multiple RADIUS attribute values in a single RADIUS Access-Request. This option is configured per RADIUS user, and is set to `none` by default.

The available service type options are:

| login | User should be connected to a host. |
|---|---|
| framed | User use Framed Protocol. |
| callback-login | User disconnected and called back. |
| callback-framed | User disconnected and called back, then a Framed Protocol. |
| outbound | User granted access to outgoing devices. |
| administrative | User granted access to the administrative unsigned interface. |
| nas-prompt | User provided a command prompt on the NAS. |
| authenticate-only | Authentication requested, and no authentication information needs to be returned. |
| callback-nas-prompt | User disconnected and called back, then provided a command prompt. |
| call-check | Used by the NAS in an Access-Request packet, Access-Accept to answer the call. |
| callback-administrative | User disconnected and called back, granted access to the admin unsigned interface. |

<!-- page 3996 -->

**To configure a managed FortiSwitch to the RADIUS attributes login, framed, and authenticate-only all at the same time:**

```
config user radius
    edit "Radius_Server"
        set switch-controller-service-type login framed authenticate-only
        ....
    next
end
```

## Traffic shaping based on dynamic RADIUS VSAs

A FortiGate can use the WISPr-Bandwidth-Max-Down and WISPr-Bandwidth-Max-Up dynamic RADIUS VSAs (vendor-specific attributes) to control the traffic rates permitted for a certain device. The FortiGate can apply different traffic shaping to different users who authenticate with RADIUS based on the returned RADIUS VSA values. When the same user logs in from an additional device, the RADIUS server will send a CoA (change of authorization) message to update the bandwidth values to 1/*N* of the total values, where *N* is the number of logged in devices from the same user.

This feature is not supported by FortiGates with NP6, NP6Lite (SoC3), or NP6XLite (SoC4) processors. NP6 offloading is automatically disabled on the policy if this feature is enabled. This feature is supported by FortiGates with NP7 and NP7Lite (SoC5) processors.

When a user logs in to two devices through RADIUS authentication. The authentication and authorization flow is as follows:

**1.** The user logs in to a device and the authentication is sent to the FortiGate. **2.** The FortiGate sends the Access-Request message to the RADIUS server. **3.** The RADIUS server sends the Access-Accept message to the FortiGate. The server also returns the WISPr-Bandwidth-Max-Up and WISPr-Bandwidth-Max-Down VSAs. **4.** Based on the VSA values, the FortiGate applies traffic shaping for the upload and download speeds based on its IP. **5.** The user logs in to a second device and the authentication is sent to the FortiGate. **6.** The FortiGate sends the Access-Request message to the RADIUS server.

<!-- page 3997 -->

**7.** The RADIUS server sends the Access-Accept message to the FortiGate. The server also returns the WISPr-Bandwidth-Max-Up and WISPr-Bandwidth-Max-Down VSAs at half the value from the first device. **8.** Based on the VSA values, the FortiGate applies traffic shaping for the upload and download speeds on the second device based on its IP. **9.** The RADIUS server sends a CoA message and returns WISPr-Bandwidth-Max-Up and WISPr-Bandwidth-Max-Down VSAs for the first device at half the value. **10.** Based on the VSA values, the FortiGate updates traffic shaping for the upload and download speeds on the first device based on its IP.

### Example

In this example, the FortiGate is configured to dynamically shape user traffic based on the WISPr-Bandwidth-Max-Up and WISPr-Bandwidth-Max-Down VSAs returned by the RADIUS server when the user logs in through firewall authentication.

**To configure traffic shaping based on dynamic RADIUS VSAs:**

**1.** Configure the RADIUS server users file to identify WISPr-Bandwidth-Max-Up and WISPr-Bandwidth-Max-Down:

The WISPr-Bandwidth is measured in bps, and the FortiOS dynamic shaper is measured in Bps.

```
WISPr-Bandwidth-Max-Up = 1004857,
WISPr-Bandwidth-Max-Down = 504857,
```

**2.** In FortiOS, configure the RADIUS server:

```
config user radius
    edit "rad1"
        set server "172.16.200.44"
        set secret ************
        set radius-coa enable
        set acct-all-servers enable
        config accounting-server
            edit 1
                set status enable
                set server "172.16.200.44"
                set secret ************
            next
        end
    next
end
```

**3.** Configure the RADIUS user group:

<!-- page 3998 -->

```
config user group
    edit "group_radius"
        set member "rad1"
    next
end
```

**4.** Configure the firewall policy with dynamic shaping and the RADIUS group:

```
config firewall policy
    edit 2
        set srcintf "port2"
        set dstintf "wan1"
        set srcaddr "all"
        set dstaddr "all"
        set srcaddr6 "all6"
        set dstaddr6 "all6"
        set action accept
        set schedule "always"
        set service "ALL"
        set dynamic-shaping enable
        set groups "group_radius"
        set nat enable
    next
end
```

### Verification

After a client PC is authenticated by the RADIUS server, dynamic shaping is applied to the client based on the IP address.

Use the following commands to monitor the dynamic shaper:

```
# diagnose firewall shaper dynamic-shaper stats
# diagnose firewall shaper dynamic-shaper list {ip | ipv6 | user} <address or username>
```

### Use case 1

User1 is paying for rate plan A that limits their maximum bandwidth to 10 Mbps download and 5 Mbps upload. User2 is paying for rate plan B that limits their maximum bandwidth to 5 Mbps download and 5 Mbps upload. The speeds in both plans are provided by best effort, so there is no guaranteed minimum bandwidth.

User1 logs in to pc1 with RADIUS authentication and IP-based dynamic shaping is applied. User2 logs in to pc2 with RADIUS authentication and IP-based dynamic shaping is applied.

<!-- page 3999 -->

**To verify the dynamic shaping:**

**1.** On pc1, verify the bandwidth and transfer speed:

```
root@pc1:~# iperf -c 172.16.200.44 -u -t 25 -b 20M
------------------------------------------------------------
Client connecting to 172.16.200.44, UDP port 5001
Sending 1470 byte datagrams
UDP buffer size:
                  208 KByte (default)
------------------------------------------------------------
[  3] local 10.1.100.11 port 50510 connected with 172.16.200.44 port 5001
[ ID] Interval
                     Transfer
                                  Bandwidth
[  3]
       0.0-25.0 sec
                     59.6 MBytes
                                  20.0 Mbits/sec
[  3] Sent 42518 datagrams
[  3] Server Report:
[  3]
       0.0-25.3 sec
                     30.1 MBytes
                                  9.99 Mbits/sec
                                                 15.651 ms 21058/42518 (50%)
```

**2.** On pc2, verify the bandwidth and transfer speed:

```
root@pc2:~# iperf -c 172.16.200.44 -u -t 25 -b 20M
------------------------------------------------------------
Client connecting to 172.16.200.44, UDP port 5001
Sending 1470 byte datagrams
UDP buffer size:
                  208 KByte (default)
------------------------------------------------------------
[  3] local 10.1.100.22 port 52814 connected with 172.16.200.44 port 5001
[ ID] Interval
                     Transfer
                                  Bandwidth
[  3]
       0.0-25.0 sec
                     59.6 MBytes
                                  20.0 Mbits/sec
[  3] Sent 42518 datagrams
[  3] Server Report:
[  3]
       0.0-25.3 sec
                     15.1 MBytes
                                  5.03 Mbits/sec
                                                 15.652 ms 31710/42514 (75%)
```

**3.** In FortiOS, check the authentication list:

```
  # diagnose firewall auth
                           list
  10.1.100.11, test-shaper1
         src_mac: **:**:**:**:**:**
         type: fw, id: 0, duration: 38, idled: 16
         expire: 562
         flag(814): hard radius no_idle
         server: rad1
         packets: in 8207 out 3999, bytes: in 12306164 out 226963
         group_id: 3
         group_name: group_radius
  10.1.100.22, test-shaper2
         src_mac: **:**:**:**:**:**
         type: fw, id: 0, duration: 24, idled: 24
         expire: 156, max-life: 35976
         flag(814): hard radius no_idle
         server: rad1
         packets: in 0 out 5, bytes: in 0 out 300
         group_id: 3
        group_name: group_radius
----- 2 listed, 0 filtered ------
```

<!-- page 4000 -->
**4.** Check the dynamic shaper list:

```
# diagnose firewall shaper dynamic-shaper list
addr: 10.1.100.11
bandwidth(original/reply): 1250000 Bps/625000 Bps
current bandwidth(original/reply): 1237072 Bps/0 Bps
allow packets(original/reply): 38524/14
allow bytes(original/reply): 55270378/11285
drop packets(original/reply): 10136/0
drop bytes(original/reply): 13516198/0
life: 441
idle: 0/40
idle time limit: 600 s
addr: 10.1.100.22
bandwidth(original/reply): 625000 Bps/625000 Bps
current bandwidth(original/reply): 622909 Bps/0 Bps
allow packets(original/reply): 3232/3
allow bytes(original/reply): 4841536/243
drop packets(original/reply): 2753/0
drop bytes(original/reply): 4123994/0
life: 10
idle: 0/10
idle time limit: 36000 s
```

**5.** Check the session list:

```
# diagnose sys session list
session info: proto=6 proto_state=05 duration=3 expire=116 timeout=3600 flags=00000004
socktype=4 sockport=10001 av_idx=0 use=4
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/0
state=redir log local may_dirty auth dst-vis f00 dynamic_shaping
statistic(bytes/packets/allow_err): org=0/0/0 reply=638/4/1 tuples=2
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 185/1
orgin->sink: org pre->post, reply pre->post dev=20->17/17->20 gwy=172.16.200.44/0.0.0.0
hook=pre dir=org act=noop 10.1.100.22:35561->172.16.200.44:80(0.0.0.0:0)
hook=post dir=reply act=noop 172.16.200.44:80->10.1.100.22:35561(0.0.0.0:0)
pos/(before,after) 0/(0,0), 0/(0,0)
src_mac=**:**:**:**:**:**
                           dst_mac=**:**:**:**:**:**
misc=0 policy_id=2 auth_info=0 chk_client_info=0 vd=1
serial=0005994d tos=ff/ff app_list=0 app=0 url_cat=0
sdwan_mbr_seq=0 sdwan_service_id=0
rpdb_link_id=00000000 rpdb_svc_id=0 ngfwid=n/a
npu_state=0x000001 no_offload
no_ofld_reason:
                 redir-to-av auth disabled-by-policy
session info: proto=6 proto_state=05 duration=122 expire=38 timeout=3600 flags=00000000
socktype=0 sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255
user=test-shaper1 auth_server=rad1 state=log may_dirty authed f00 dynamic_shaping acct-ext
statistic(bytes/packets/allow_err): org=383611/6604/1 reply=26382470/17592/1 tuples=2
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0
orgin->sink: org pre->post, reply pre->post dev=20->17/17->20 gwy=172.16.200.44/10.2.2.1
hook=post dir=org act=snat 10.1.100.11:54140->172.16.200.44:80(172.16.200.2:54140)
hook=pre dir=reply act=dnat 172.16.200.44:80->172.16.200.2:54140(10.1.100.11:54140)
pos/(before,after) 0/(0,0), 0/(0,0)
src_mac=**:**:**:**:**:**
                           dst_mac=**:**:**:**:**:**
misc=0 policy_id=2 auth_info=3 chk_client_info=0 vd=1
serial=000598c5 tos=ff/ff app_list=0 app=0 url_cat=0
sdwan_mbr_seq=0 sdwan_service_id=0
rpdb_link_id=00000000 rpdb_svc_id=0 ngfwid=n/a
npu_state=0x000001 no_offload
no_ofld_reason:
                 disabled-by-policy
total session 2
```

<!-- page 4001 -->
**6.** Check the policy traffic:

```
# diagnose firewall iprope list 100004
policy index=2 uuid_idx=60 action=accept
flag (8052128): redir auth nat nids_raw master use_src pol_stats
flag2 (4030): fw wsso resolve_sso
flag3 (200000b0): !sp link-local best-route dynamic-shaping
schedule(always)
cos_fwd=255
             cos_rev=255
group=00100004 av=00004e20 au=00000003 split=00000000
host=1 chk_client_info=0x1 app_list=0 ips_view=0
misc=0
zone(1): 20 -> zone(1): 17
source(1): 0.0.0.0-255.255.255.255, uuid_idx=32,
dest(1): 0.0.0.0-255.255.255.255, uuid_idx=32,
user group(1): 3
service(1):
        [0:0x0:0/(0,65535)->(0,65535)] helper:auto
```

### Use case 2

A user logs in to a device (pc1, 10.1.100.11 ) and has a maximum bandwidth of 10 Mbps download and 5 Mbps upload. The same user logs in to a second device (pc2, 10.1.100.22) and the RADIUS server sends a CoA request with the WISPr-Bandwidth-Max to pc1. The maximum bandwidth on pc1 changes to 5 Mbps download and 2.5Mbps upload. On pc2, the maximum bandwidth is also 5 Mbps download and 2.5Mbps upload.

When the user logs out from pc1, the RADIUS server sends CoA request with the new WISPr-Bandwidth-Max for pc2. The FortiGate updates the authentication user list and dynamic shaper for pc2. The maximum bandwidth on pc2 changes to 10 Mbps download and 5 Mbps upload.

<!-- page 4002 -->

**To verify the dynamic shaping:**

**1.** Check the dynamic shaper list after the user logs in to pc1:

```
# diagnose firewall shaper dynamic-shaper list
addr: 10.1.100.11
bandwidth(original/reply): 1250000 Bps/625000 Bps
current bandwidth(original/reply): 0 Bps/0 Bps
allow packets(original/reply): 0/3
allow bytes(original/reply): 0/243
drop packets(original/reply): 0/0
drop bytes(original/reply): 0/0
life: 491
idle: 4/4
idle time limit: 86400 s
```

**2.** Check the dynamic shaper list after the user logs in to pc2:

```
# diagnose firewall shaper dynamic-shaper list
addr: 10.1.100.11
bandwidth(original/reply): 625000 Bps/312500 Bps
current bandwidth(original/reply): 0 Bps/0 Bps
allow packets(original/reply): 0/0
allow bytes(original/reply): 0/0
drop packets(original/reply): 0/0
drop bytes(original/reply): 0/0
life: 652
idle: 5/5
idle time limit: 600 s
addr: 10.1.100.22
bandwidth(original/reply): 625000 Bps/312500 Bps
current bandwidth(original/reply): 0 Bps/0 Bps
allow packets(original/reply): 0/3
allow bytes(original/reply): 0/243
drop packets(original/reply): 0/0
drop bytes(original/reply): 0/0
life: 3
idle: 3/3
idle time limit: 86400 s
```

**3.** Check the authentication list:

```
# diagnose firewall auth list
10.1.100.11, test
        src_mac: **:**:**:**:**:**
        type: fw, id: 0, duration: 171, idled: 11
        expire: 589, max-life: 589
        flag(814): hard radius no_idle
        server: rad1
        packets: in 0 out 0, bytes: in 0 out 0
        group_id: 15
        group_name: group_radius
10.1.100.22, test
        src_mac: **:**:**:**:**:**
        type: fw, id: 0, duration: 9, idled: 9
        expire: 86391
        flag(814): hard radius no_idle
        server: rad1
        packets: in 0 out 0, bytes: in 0 out 0
        group_id: 15
        group_name: group_radius
----- 2 listed, 0 filtered ------
```

<!-- page 4003 -->
**4.** Check the dynamic shaper list after the user logs out from pc1:

```
# diagnose firewall shaper dynamic-shaper list
addr: 10.1.100.22
bandwidth(original/reply): 1250000 Bps/625000 Bps
current bandwidth(original/reply): 0 Bps/0 Bps
allow packets(original/reply): 0/0
allow bytes(original/reply): 0/0
drop packets(original/reply): 0/0
drop bytes(original/reply): 0/0
life: 414
idle: 9/9
idle time limit: 600 s
```

**5.** Check the authentication list again:

```
# diagnose firewall auth
                          list
10.1.100.22, test
        src_mac: **:**:**:**:**:**
        type: fw, id: 0, duration: 453, idled: 49
        expire: 551, max-life: 551
        flag(814): hard radius no_idle
        server: rad1
        packets: in 0 out 0, bytes: in 0 out 0
        group_id: 15
        group_name: group_radius
----- 1 listed, 0 filtered ------
```

## RADIUS Termination-Action AVP in wired and wireless scenarios

When authenticating with RADIUS in a wired or wireless scenario, the FortiGate can support proper handling of the Termination-Action AVP.

In a wired scenario, a hardware switch configured with 802.1X security authentication can read the Termination-Action attribute value from the RADIUS Access-Accept response. If the Termination-Action is 1, the FortiGate will initiate re-authentication when the session time has expired. During re-authentication, the port stays authorized. If the Termination-Action is 0, the session will be terminated.

<!-- page 4004 -->

In a wireless scenario, when a virtual AP is configured with WPA2-Enterprise security with RADIUS and has CoA enabled, it processes the RADIUS CoA request immediately upon receiving it and re-authenticates when the Termination-Action is 1.

### Wired example

This example has a FortiGate configured with a hardware switch with two ports: port3 and port5. The hardware switch is enabled with 802.1X security and assigned to a RADIUS user group. Upon a successful authentication, the RADIUS server responds with an Access-Accept containing the authentication Session-Timeout and Termination-Action attributes. In this example, the Termination-Action value is 1, which informs the client to re-authenticate when the session time expires. During this time, the FortiGate keeps the client/port authorized while it initiates the re-authentication with the RADIUS server.

The message exchange is as follows:

**To configure the RADIUS server and the FortiGate to handle the Termination-Action AVP:**

**1.** On the RADIUS server, configure the Termination-Action AVP with the value `RADIUS-Request (1)` to indicate that re-authentication should occur upon expiration of the Session-Time. **2.** On the FortiGate, configure the RADIUS server:

```
config user radius
    edit "rad1"
        set server "172.18.60.203"
        set secret ENC **********
        set radius-coa enable
        config accounting-server
            edit 1
                set status enable
                set server "172.18.60.203"
                set secret ENC **********
            next
        end
    next
end
```

<!-- page 4005 -->
**3.** Configure the RADIUS user group:

```
config user group
    edit "group_radius"
        set member "rad1"
    next
end
```

**4.** Configure the hardware switch with 802.1X enabled. **a.** Configure the virtual switch settings:

```
config system virtual-switch
    edit hw2
        set physical-switch "sw0"
        config port
            edit port3
            next
            edit port5
            next
        end
    next
end
```

**b.** Configure the interface settings:

```
config system interface
    edit hw2
        set vdom vdom1
        set ip 6.6.6.1 255.255.255.0
        set allowaccess ping https ssh
        set stp enable
        set security-mode 802.1X
        set security-groups "group_radius"
    next
end
WARNING: Changing 802.1X could interrupt network connectivity on affected interfaces.
Do you want to continue? (y/n)y
```

**5.** On the client device, initiate 802.1X authentication, then verify that the switch port shows as authorized:

```
# diagnose sys 802-1x status
Virtual switch 'hw2' (default mode) 802.1x member status:
  port3: Link up, 802.1X state: unauthorized
  port5: Link up, 802.1X state: authorized
```

**6.** After successful authentication, wait for the session to timeout.

<!-- page 4006 -->

**7.** The FortiGate will keep the 802.1X port authenticated, and initiate re-authentication with the same Acct-Session-Id to the RADIUS server. The 802.1X status of the port remains unchanged:

```
# diagnose sys 802-1x status
Virtual switch 'hw2' (default mode) 802.1x member status:
  port3: Link up, 802.1X state: unauthorized
  port5: Link up, 802.1X state: authorized
```

### Wireless example

In this example, a virtual AP is configured with WPA2-Enterprise security with RADIUS and has CoA enabled. After a wireless user authenticates and connects to the wireless SSID, the RADIUS server triggers a CoA event with AVPs Session-timeout and a Termination-Action of 1. This signals the FortiGate to trigger re-authentication of the client, which the client immediately performs to stay connected to the wireless SSID.

The message exchange is as follows:

**To configure the FortiGate to handle the Termination-Action AVP:**

**1.** Configure the RADIUS server:

```
config user radius
    edit "peap"
        set server "172.16.200.55"
        set secret **********
        set radius-coa enable
    next
end
```

**2.** Configure the VAP:

<!-- page 4007 -->

```
config wireless-controller vap
    edit "wifi"
        set ssid "FWF-60F-coa"
        set security wpa2-only-enterprise
        set auth radius
        set radius-server "peap"
        set schedule "always"
    next
end
```

**3.** Verify that the wireless station connects to the SSID:

```
# diagnose wireless-controller wlac -d sta online
   vf=0 wtp=1 rId=1 wlan=wifi vlan_id=0 ip=10.10.80.2 ip6=:: mac=**:**:**:**:**:** vci=
host=wifi-qa-01 user=test1 group=group1 signal=-28 noise=-95 idle=1 bw=0 use=6 chan=149 radio_
type=11AC security=wpa2_only_enterprise mpsk= encrypt=aes cp_authed=no online=yes mimo=2
```

**4.** From the RADIUS server, manually trigger a RADIUS CoA event. **a.** RADIUS CoA sent to the FortiGate:

```
Sent CoA-Request Id 7 from 0.0.0.0:54158 to 172.16.200.201:3799 length 39
    User-Name = "test1"
    Session-Timeout = 120
    Termination-Action = RADIUS-Request
```

**b.** RADIUS CoA-ACK received from the FortiGate:

```
Received CoA-ACK Id 7 from 172.16.200.201:3799 to 0.0.0.0:0 length 44
    Event-Timestamp = "Jan
                            5 2022 14:43:12 PST"
    Message-Authenticator = 0x3311ba3b763d68da653ab34351b0308
```

**5.** On the wireless station console, verify that the re-authentication happens immediately:

```
root@wifi-qa-01:/home/wpa-test# wlan1: CTRL-EVENT-EAP-STARTED EAP authentication started
wlan1: CTRL-EVENT-EAP-PROPOSED-METHOD vendor=0 method=25
wlan1: CTRL-EVENT-EAP-METHOD EAP vendor 0 method 25 (PEAP) selected
EAP-TLV: TLV Result - Success - EAP-TLV/Phase2 Completed
wlan1: CTRL-EVENT-EAP-SUCCESS EAP authentication completed successfully
wlan1: PMKSA-CACHE-REMOVED **:**:**:**:**:** 0
wlan1: PMKSA-CACHE-ADDED **:**:**:**:**:** 0
wlan1: WPA: Key negotiation completed with **:**:**:**:**:** [PTK=CCMP GTK=CCMP]
```

## Configuring a RADSEC client

FortiOS supports RADSEC clients in order to secure the communication channel over TLS for all RADIUS traffic, including RADIUS authentication and RADIUS accounting over port 2083. A FortiGate acting as a TLS client can initiate the TLS handshake with a remote RADIUS server. Administrators can specify a client certificate, perform a server identity check (enabled by default), and verify against a particular trust anchor (CA certificate). During a TLS handshake, the SNI check will use the RADIUS server FQDN if configured.

<!-- page 4008 -->

TCP connections are also supported as an alternative to UDP, using port 1812 for authentication and port 1813 for accounting.

```
config user radius
    edit <name>
        set transport-protocol {udp | tcp | tls}
        set ca-cert <string>
        set client-cert <string>
        set tls-min-proto-version {default | SSLv3 | TLSv1 | TLSv1-1 | TLSv1-2}
        set server-identity-check {enable | disable}
    next
end
```

| `transport-protocol {udp \|` `tcp \| tls}` | Set the type of transport protocol to use: • `udp`: use UDP (default) • `tcp`: use TCP, but no TLS security • `tls`: use TLS over TCP |
|---|---|
| `ca-cert <string>` | Set the CA certificate of server to trust under TLS. |
| `client-cert <string>` | Set the client certificate to use under TLS. |
| `tls-min-proto-version` `{default \| SSLv3 \|` `TLSv1 \| TLSv1-1 \|` `TLSv1-2}` | Set the minimum supported protocol version for TLS connections: • `default`: follow the system global setting • `SSLv3`: use SSLv3 • `TLSv1`: use TLSv1 • `TLSv1-1`: use TLSv1.1 • `TLSv1-2`: use TLSv1.2 |
| `server-identity-check` `{enable \| disable}` | Enable/disable RADIUS server identity check, which verifies the server domain name/IP address against the server certificate (default = enable). |

For RADSEC over TLS, `config user radius` also accepts `set pqc-policy {enable | disable}`. This setting controls whether post-quantum cryptography is used for the TLS connection. The default is `enable`. The setting applies to TLS transports and is hidden when `transport-protocol` is set to `udp`.

When `pqc-policy` is enabled (the default), the TLS connection offers the hybrid post-quantum key exchange X25519MLKEM768 (X25519 with ML-KEM-768) in the TLS 1.3 Client Hello, alongside classical x25519. If the server supports TLS 1.3 and X25519MLKEM768, that group is negotiated. Some legacy servers fail the handshake when the Client Hello includes post-quantum key shares. Set `pqc-policy disable` to omit post-quantum groups from the Client Hello.

It is best practice to enable RadSec over TLS whenever the FortiGate and RADIUS connection must pass through unencrypted transport. When using TCP and UDP transport modes, it is recommended to ensure the FortiGate and RADIUS connection passes through a trusted network or the connection passes through an encrypted tunnel over untrusted networks.

### Examples

The following topology is used to demonstrate configurations using RADSEC over TLS and RADIUS over TCP.

<!-- page 4009 -->

### Example 1: RADSEC over TLS

When using TLS, FortiOS uses port 2083 for RADIUS authentication and RADIUS accounting. There is no need to configure the RADIUS accounting separately.

Before configuring RADSEC over TLS, make sure that the CA certificate (which issues the remote RADIUS server certificate) is imported into the FortiGate trusted root store. If a customized local FortiGate client certificate is used, both the certificate and private key are imported into local FortiGate certificate store.

**To configure RADSEC over TLS:**

**1.** Configure the RADIUS server:

```
config user radius
    edit "radius-tls"
        set server "10.1.100.41"
        set secret ********
        set acct-interim-interval 600
        set radius-port 2083
        set auth-type pap
        set transport-protocol tls
        set ca-cert "CA_Cert_2"
        set client-cert "portal.fortinet-fsso"
        config accounting-server
            edit 1
                set status enable
                set server "10.1.100.41"
                set secret ********
            next
        end
    next
end
```

**2.** Enable fnbamd debug messages on the FortiGate to verify the RADIUS authentication triggered by client traffic requesting access to external networks, which requires user authentication by the firewall policy. Note the highlighted initial RADSEC TLS authentication, successfully completed TLS handshake, and RADIUS accounting using TLS over port 2083:

```
# diagnose debug application fnbamd -1
Debug messages will be on for 30 minutes.
# diagnose debug enable
...
[629] __fnbamd_cfg_add_radius_by_user-
[1726] fnbamd_match_and_update_auth_user-Found a matching user in CMDB 'test1'
[462] fnbamd_rad_get-vfid=0, name='radius-tls'
[635] __fnbamd_cfg_add_radius_by_user-Loaded RADIUS server 'radius-tls' for user 'test1'
(16777236)
[905] fnbamd_cfg_get_radius_list-Total rad servers to try: 1
...
[806] __fnbamd_rad_get_next_addr-Next available address of rad 'radius-tls': 10.1.100.41:2083.
[981] __auth_ctx_start-Connection starts radius-tls:10.1.100.41, addr 10.1.100.41:2083 proto:
TCP over TLS
[449] __rad_tcps_open-vfid 0, addr 10.1.100.41, src_ip (null), ssl_opt 1284
...
[618] create_auth_session-Total 1 server(s) to try
[1772] handle_req-r=4
[418] __rad_tcps_connect-tcps_connect(10.1.100.41) is established.
[716] __rad_rxtx-fd 10, state 1(Auth)
...
[565] fnbamd_rad_make_access_request-
[329] __create_access_request-Compose RADIUS request
[549] __create_access_request-Created RADIUS Access-Request. Len: 139.
...
[963] __auth_ctx_svr_push-Added addr 10.1.100.41:2083 from rad 'radius-tls'
[806] __fnbamd_rad_get_next_addr-Next available address of rad 'radius-tls': 10.1.100.41:2083.
[981] __auth_ctx_start-Connection starts radius-tls:10.1.100.41, addr 10.1.100.41:2083 proto:
TCP over TLS
[449] __rad_tcps_open-vfid 0, addr 10.1.100.41, src_ip (null), ssl_opt 1284
[481] __rad_tcps_open-Server identity check is enabled.
[495] __rad_tcps_open-Still connecting 10.1.100.41.
...
[1393] create_acct_session-Acct type 6 session created, 0x9827960
[418] __rad_tcps_connect-tcps_connect(10.1.100.41) is established.
[716] __rad_rxtx-fd 10, state 4(Acct)
...
[956] fnbamd_rad_make_acct_request-
[905] __create_acct_request-Compose RADIUS request
[944] __create_acct_request-Created RADIUS Acct-Request. Len: 129.
[572] __rad_tcps_send-Sent 129/129.
[574] __rad_tcps_send-Sent all. Total 129.
[749] __rad_rxtx-Sent radius req to server 'radius-tls': fd=10, IP=10.1.100.41
(10.1.100.41:2083) code=4 id=33 len=123
[758] __rad_rxtx-Start rad conn timer.
...
```

<!-- page 4010 -->
### Example 2: RADIUS over TCP

When using TCP, the default RADIUS ports remain same as with UDP: 1812 for authentication and 1813 for accounting.

<!-- page 4011 -->

**To configure RADIUS over TCP:**

**1.** Configure the RADIUS server:

```
config user radius
    edit "radius-tcp"
        set server "10.1.100.41"
        set secret ********
        set acct-interim-interval 600
        set transport-protocol tcp
        config accounting-server
            edit 1
                set status enable
                set server "10.1.100.41"
                set secret ********
            next
        end
    next
end
```

**2.** Enable fnbamd debug messages on the FortiGate to verify the RADIUS authentication triggered by client traffic requesting access to external networks, which requires user authentication by the firewall policy. Note the highlighted initial RADIUS authentication over TCP: 1812 and initial RADIUS accounting over TCP: 1813:

```
# diagnose debug application fnbamd -1
Debug messages will be on for 30 minutes.
# diagnose debug enable
...
[806] __fnbamd_rad_get_next_addr-Next available address of rad 'radius-tcp': 10.1.100.41:1812.
[981] __auth_ctx_start-Connection starts radius-tcp:10.1.100.41, addr 10.1.100.41:1812 proto:
TCP
[449] __rad_tcps_open-vfid 0, addr 10.1.100.41, src_ip (null), ssl_opt 0
...
[1772] handle_req-r=4
[418] __rad_tcps_connect-tcps_connect(10.1.100.41) is established.
[716] __rad_rxtx-fd 10, state 1(Auth)
...
[565] fnbamd_rad_make_access_request-
[329] __create_access_request-Compose RADIUS request
[549] __create_access_request-Created RADIUS Access-Request. Len: 139.
[572] __rad_tcps_send-Sent 139/139.
[574] __rad_tcps_send-Sent all. Total 139.
[749] __rad_rxtx-Sent radius req to server 'radius-tcp': fd=10, IP=10.1.100.41
(10.1.100.41:1812) code=1 id=40 len=139
[758] __rad_rxtx-Start rad conn timer.
...
[806] __fnbamd_rad_get_next_addr-Next available address of rad 'radius-tcp': 10.1.100.41:1813.
[981] __auth_ctx_start-Connection starts radius-tcp:10.1.100.41, addr 10.1.100.41:1813 proto:
TCP
[449] __rad_tcps_open-vfid 0, addr 10.1.100.41, src_ip (null), ssl_opt 0
...
[1393] create_acct_session-Acct type 6 session created, 0x982b280
[418] __rad_tcps_connect-tcps_connect(10.1.100.41) is established.
[716] __rad_rxtx-fd 10, state 4(Acct)
...
[574] __rad_tcps_send-Sent all. Total 129.
[749] __rad_rxtx-Sent radius req to server 'radius-tcp': fd=10, IP=10.1.100.41
(10.1.100.41:1813) code=4 id=41 len=123
[758] __rad_rxtx-Start rad conn timer.
...
```

<!-- page 4012 -->
## RADIUS integrated certificate authentication for Agentless VPN

Secure connections to Agentless VPNs can be established using certificate-based authentication. Access can be granted to the user by using the content inside the Subject Alternative Name (SAN) of the user certificate to authenticate to the RADIUS server. An extra layer of security is added by ensuring that only users with valid certificates can access the VPN.

Certificate-based authentication with RADIUS supports UserPrincipalName (UPN), RFC822 Name (corporate email address) defined in the SAN extension of the certificate, the DNS defined in the user certificate as the unique identifier in the SAN field for peer user certificates, and the Subject Common Name (CN) defined in the certificate.

```
config user radius
    edit <name>
        set account-key-processing {same | strip}
        set account-key-cert-field {othername | rfc822name | dnsname | cn}
    next
end
```

| `account-key-processing {same` `\| strip}` | Account key processing operation. The FortiGate will keep either the whole domain or strip the domain from the subject identity. • `same`: Same as subject identity field (default). • `strip`: Strip domain string from subject identity field. |
|---|---|
| `account-key-cert-field` `{othername \|` `rfc822name \| dnsname}` | Define subject identity field in certificate for user access right checking. • `othername`: match to UPN in SAN (default). • `rfc822name`: match to RFC822 email address in SAN. • `dnsname`: match to DNS name in SAN. • `cn`: match to CN in subject. |

The RADIUS server configurations are applied to the user peer configuration when the PKI user is configured.

```
config user peer
    edit <name>
        set ca <string>
        set subject <string>
        set cn <string>
        set mfa-mode subject-identity
        set mfa-server <string>
    next
end
```

<!-- page 4013 -->
When a user authenticates to FortiGate over Agentless VPN, the user presents a user certificate signed by a trusted CA to FortiGate. This CA should also be trusted by the FortiGate. See CA certificate on page 4451 for more information about importing a CA certificate to FortiGate trusted CA store. The following sequence of events occurs as the FortiGate processes the certificate for authentication:

**1.** The FortiGate checks whether the certificate is issued by a trusted CA. If the CA is not a public CA, FortiGate ensures that the CA certificate is uploaded and trusted by the FortiGate, and applies it to the user peer configurations (`set ca <string>`). **2.** The FortiGate verifies that the CN field of the certificate matches the CN specified in the user peer configurations (`set cn <string>`). **3.** If the user peer configuration has `mfa-mode` set to `subject-identity` and the `mfa-server` is configured, then the FortiGate uses a unique identifier in the certificate to authenticate against the RADIUS server.

- If `account-key-cert-field` is set to `othername` (the default setting), then the FortiGate uses the UPN in the certificate's SAN field to authenticate against RADIUS.

- If `account-key-cert-field` is set to `rfc822name`, then the FortiGate uses the RFC822 Name in the certificate's SAN field to authenticate against RADIUS.

- If `account-key-cert-field` is set to `dnsname`, then the FortiGate uses the DNS name in the certificate's SAN field to authenticate against RADIUS.

- If `account-key-cert-field` is set to `cn`, then the FortiGate uses the CN in the certificate's subject to authenticate against RADIUS.

Some RADIUS servers do not require a password in an Access Request, while others need a valid password to return an ACCESS ACCEPT. If your RADIUS server requires a valid password to return an ACCESS ACCEPT, then you can configure an MFA password for each peer user using the `set` `mfa-password` command. When you configure a user MFA password in a user peer, you must need to have a user peer configuration on the FortiGate for each user with `cn=USER`.

### Example

In this example, a user certificate is issued to a user by a customer’s CA. The certificate is used to authenticate the user to the Agentless VPN web portal. The administrator uses the RFC822 Name in the SAN field to authenticate against their corporate RADIUS. The Active Directory mail attribute is used to check against the RFC822 Name field.

The configuration used in this example assumes the following:

- The CA certificate has already been uploaded to the FortiGate.

- Agentless VPN has already been configured, pending the assignment of the PKI user group.

<!-- page 4014 -->

**To configure the authentication settings:**

**1.** Configure the RADIUS server:

```
config user radius
    edit "NPS-MFA"
        set server "172.18.60.214"
        set secret
                    XXXXXXXXXX
        set auth-type pap
        set password-encoding ISO-8859-1
        set account-key-processing strip
        set account-key-cert-field rfc822name
    next
end
```

**2.** Configure the local peer user:

```
config user peer
    edit "peer2"
        set ca "CA_Cert_1"
        set subject "L = Burnaby"
        set cn "test2"
        set mfa-mode subject-identity
        set mfa-server "NPS-MFA"
    next
end
```

**3.** Configure the firewall user group for Agentless VPN authentication:

```
config user group
    edit "sslvpn-mfa"
        set member
                    "peer2"
    next
end
```

**4.** Apply the user group to the Agentless VPN configuration and firewall policy.

**To verify the configuration:**

When a user authenticates to Agentless VPN using their browser, the FortiOS fnbamd daemon first validates the certificate supplied by the user. If the certificate check is successful, the information in the SAN field of the user certificate is used to find a matching user record on the RADIUS server. See Agentless VPN on page 3788 for information about configuring Agentless VPN.

<!-- page 4015 -->
