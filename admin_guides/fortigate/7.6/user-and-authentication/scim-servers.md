---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "User & Authentication"
title: "SCIM servers"
pages: [3480, 3491]
---

# SCIM servers

<!-- page 3480 -->

System for Cross-domain Identity Management (SCIM) is an open-standard protocol that facilitates the exchange of identity data between platforms. See the following RFCs for more information:

- See RFC 7642 for information about definitions, overview, concepts, and requirements.

- See RFC 7643 for information about the core schema.

- See RFC 7644 for information about the protocol.

SCIM is based on a client-server model where the client is usually an identity provider (IdP) that maintains a directory of user identities, and the server is typically a service provider (SP). The client sends user and group information to the server, enabling automatic provisioning of users and groups between the SP and IdP.

With SCIM servers, FortiGate can communicate with an Identity Provider (IdP) using the SCIM 2.0 protocol, which facilitates the automatic provisioning of users and groups on FortiGate. Once users and groups are provisioned on FortiGate, they can be used with SAML to provide user authentication.

The `config system global` command includes SCIM settings:

```
config system global
    set scim-http-port <integer>
    set scim-https-port <integer>
    set scim-server-cert <string>
    set scim-db-fz-limit <integer>
end
```

<!-- page 3481 -->
| **Option** | **Description** |
|---|---|
| `scim-http-port <integer>` | Specify the port on which the SCIM server will listen for HTTP requests (default = 44558). |
| `scim-https-port <integer>` | Specify the port on which the SCIM server will listen for HTTPS requests (default = 44559). |
| `scim-server-cert <string>` | Specify the certificate that will be used if the HTTPS protocol is being used to communicate with the SCIM client. The certificate used by FortiGate must be trusted by the SCIM client. |
| `scim-db-fz-limit <integer>` | Limit of each scim db file size (Mbytes, range = 16-1024, default = 256). |

**To allow SCIM access in the GUI:**

**1.** Go to *Network > Interfaces*. **2.** Create or edit an interface. **3.** In the *Administrative Access* section, select *SCIM*. **4.** Click *OK*.

**To allow SCIM access in the CLI:**

For IPv4:

```
config system interface
    edit <name>
        append allowaccess scim
    next
end
```

For IPv6:

```
config system interface
    edit <name>
        ...
        config ipv6
            append ip6-allowaccess scim
        end
    next
end
```

**To specify the SCIM server certificate and HTTP(S) port in the GUI:**

**1.** Go to *System > Settings*. **2.** In the *SCIM Settings* section, configure the *HTTP port*, *HTTPS port*, and *Server certificate* as required. **3.** Click *Apply*.

<!-- page 3482 -->

**To specify the SCIM server certificate and HTTP(S) port in the CLI:**

```
config system global
    set scim-http-port <port>
    set scim-https-port <port>
    set scim-server-cert <certificate>
end
```

**To specify the SCIM database file size limit in the CLI:**

The SCIM database file grows with the number of provisioned users and groups. If the database exceeds the file size limit, the write is truncated and HA sync of the SCIM database fails on the secondary units. Increase the limit for large SCIM deployments.

```
config system global
    set scim-db-fz-limit <Mbytes>
end
```

**To configure SCIM clients in the GUI:**

**1.** Go to *User & Authentication > SCIM Clients*, and click *Create New*. **2.** Set *Status* to *Enabled*, enter a *Name*, then configure the remaining settings as needed. **3.** Click *OK*.

**To configure SCIM clients in the CLI:**

```
config user scim
    edit <name>
        set status {enable| disable}
        set base-url <string>
        set authe-method {token | base}
        set token-certificate <name>
        set secret <passwd>
        set certificate <name>
        set client-identity-check {enable| disable}
        set cascade {enable | disable}
    next
end
```

| `status {enable\| disable}` | Enable/disable System for Cross-domain Identity Management (SCIM). |
|---|---|
| `base-url <string>` | Server URL to receive SCIM create, read, update, delete (CRUD) requests. |
| `auth-method {token \| base}` | TLS client authentication methods (default = bearer token). |
| `token-certificate <name>` | Certificate for token verification. |
| `secret <passwd>` | Secret for token verification or base authentication. |
| `certificate <name>` | Certificate for client verification during TLS handshake. |
| `client-identity-check` `{enable\| disable}` | Enable/disable client identity check. |
| `cascade {enable \| disable}` | Enable/disable to follow SCIM users/groups changes in IDP. |

<!-- page 3483 -->

**To add a SCIM client to SAML server configuration in the GUI:**

**1.** Go to *User & Authentication > Single Sign-On* and edit an existing entry or click *Create New* to create a new single sign-on. **2.** In the *Additional SAML Attributes* section, enable *SCIM client* and select a SCIM client. **3.** Click *OK*.

**To add a SCIM client to SAML server configuration in the CLI:**

```
config user saml
    edit <name>
        set scim-client <name>
        set scim-group-attr-type {display-name | external-id}
    next
end
```

## FortiGate as SCIM server and FAC as SCIM client

In this example, FortiGate is configured as the SCIM server (SP), and FortiAuthenticator is configured as the SCIM client (IdP). Two groups are configured on FortiAuthenticator: `IT` and `Pochiya clan`. The groups contain the following users:

- The `IT` group contains three users: `admin`, `sk`, and `sy`.

- The `Pochiya clan` group contains two users: `naynay` and `kiki`.

Upon successful configuration, users and groups are provisioned on FortiGate. This setup can leverage SAML to provide access to authenticated users.

**To configure FortiGate as an SCIM server in the GUI:**

**1.** Allow SCIM access on an interface: **a.** Go to *Network > Interfaces* and edit the interface. **b.** In the *Administrative Access* section, select *SCIM*.

<!-- page 3484 -->

**c.** Click *OK*. **2.** Specify the SCIM server certificate: **a.** Go to *System > Settings*. **b.** In the *SCIM Settings* section, set *Server certificate*.

**c.** Click *Apply*. **3.** Configure SCIM client entries: **a.** Go to *User & Authentication > SCIM Clients*, and click *Create New*. **b.** Set *Status* to *Enabled*, enter a *Name*, then configure the remaining settings as needed.

**c.** Click *OK*.

**To configure FortiGate as an SCIM server in the CLI:**

**1.** Allow SCIM access on an interface: In IPv4:

```
config system interface
    edit port2
        append allowaccess scim
    next
end
```

<!-- page 3485 -->
In IPv6:

```
config system interface
    edit port2
        ...
        config ipv6
            append ip6-allowaccess scim
        end
    next
end
```

**2.** Specify the SCIM server certificate:

```
config system global
    set scim-server-cert SCIM-Demo-CA-SSL
end
```

**3.** Configure SCIM client entries:

```
config user scim
    edit "SCIM-server-to-FAC"
        set status enable
        set base-url https://10.88.0.254/scim/v2
        set auth-method base
        set secret **********
        set certificate REMOTE_Cert_2
        set client-identity-check enable
    next
end
```

**To configure FortiAuthenticator as an SCIM client:**

**1.** On FortiAuthenticator, use your admin account to log in. **2.** Click *Authentication > SCIM > Service Provider*. **3.** Click *Create New*, and configure the following settings:

| **Name** | Test-SCIM |
|---|---|
| **SCIM endpoint** | https://10.88.0.254:44559/scim/v2 |
| **Access token** | ********** |

**4.** Configure the remaining settings as required, and click *Save*. **5.** Once the setting is saved, double-click the newly created entry to open the settings pane, and click *Sync* to automatically add existing users to the SCIM server.

See Service providers for more information

<!-- page 3486 -->

The SCIM endpoint and access token must match the `base-url` and `secret` respectively, as configured on the FortiGate. Furthermore, an initial synchronization is necessary to commence provisioning for the first time. However, when alterations to identities occur in the IdP, including creation, updating, and deletion, these changes are automatically synchronized with SP in accordance with the SCIM protocol.

**To verify whether users and groups are provisioned on FortiGate:**

```
# diagnose test scim list-clients
There are 1 clients in vdom.
id:1 name:SCIM-server-to-FAC
# diagnose test scim list-groups SCIM-server-to-FAC
IT
pochiya clan
total:2
# diagnose test scim list-users SCIM-server-to-FAC
admin
kiki
naynay
sk
sy
```

**To add a SCIM client to SAML server configuration in the GUI:**

**1.** Go to *User & Authentication > Single Sign-On* and edit an existing entry or click *Create New* to create a new single sign-on. **2.** In the *Additional SAML Attributes* section, enable *SCIM client* and select the SCIM client.

**3.** Click *OK*.

<!-- page 3487 -->

**To add the SCIM group to a SAML server configuration in the CLI:**

```
config user saml
    edit "SCIM-SAML"
        set scim-client "SCIM-server-to-FAC"
        set scim-group-attr-type {display-name | external-id}
    next
end
```

### Modify the SAML user group used in the firewall policy

The configuration in this topic incorporates all the SCIM groups configured on FortiAuthenticator and enables all users to authenticate. However, if you want to limit authentication to users who belong to specific groups, such as the IT group, the following additional configuration is necessary:

**To modify the SAML user group used in the firewall policy in the GUI:**

**1.** Go to *User & Authentication > User Groups* and click *Create New*. *Firewall* is selected as the default *Type*. **2.** Enter the group name, such as *saml-scim*. **3.** In the *Remote Groups* section, click *Add*. **4.** Set *Remote Server* to the SAML user, *SCIM-SAML*. **5.** For the *Groups*, select *Specify*, then click the text box to see the groups pulled from SCIM client as *Suggestions*.

**6.** Select the required group then click *OK*.

**To modify the SAML user group used in the firewall policy in the CLI:**

```
config user group
    edit saml-scim
        set member "SCIM-SAML"
        config match
            edit 1
                set server-name "SCIM-SAML"
                set group-name "IT"
            next
        end
    next
end
```

<!-- page 3488 -->
For brevity, only the commands relevant to this enhancement are included. See SAML on page 3432 for more information about configuring SP and IdP.

## Using SAML with a SCIM group in a firewall policy

SCIM groups can now be used in firewall policies, eliminating the need for local group mapping and simplifying identity-based access control.

In this scenario, the user authenticates to the FortiGate using SAML, and SCIM is used to synchronize user and group information from the IdP through FortiAuthenticator (FAC) to the FortiGate. Because the SCIM group is referenced in the firewall policy, FortiGate knows which SCIM group the user belongs to after authentication. As a result, access decisions are enforced based on group membership received from SCIM, without needing any local group mapping or additional identity processing. This makes configuration simpler and more intuitive, as policies can directly reflect IdP-defined groups.

The `config user group` command includes SCIM settings:

```
config user group
    edit <id>
        set group-type scim
        set scim-group-attr-type {display-name | external-id}
        set scim-groups <string>
        set scim-user-attr-type {user-name | display-name | external-id | email}
        set scim-users <string>
    next
end
```

| **Option** | **Description** |
|---|---|
| `group-type {scim}` | Set the `group-type` to `scim` to access additional SCIM options. |
| `scim-group-attr-type` `{display-name \| external-` `id}` | Group attribute type used to match SCIM groups (default = display-name): • `display-name`: Display name. • `external-id`: External ID. |
| `scim_groups <string>` | Names of the SCIM groups. |
| `scim-user-attr-type {user-` `name \| display-name \|` `external-id \| email}` | User attribute type used to match SCIM users (default = user-name): • `user-name`: User name. • `display-name`: Display name. • `external-id`: External ID. • `email`: Email. |
| `scim_users <string>` | Names of SCIM users. |

<!-- page 3489 -->

**To configure:**

**1.** On FortiGate, enable and configure SCIM: The `base-url` defines the root path of the SAML service API. User information pushed by FortiAuthenticator is sent to this URL.

```
config user scim
    edit "scim_test"
        set id 2
        set status enable
        set base-url "https://10.1.100.64/scim/v2"
        set auth-method base
        set secret *
        set client-identity-check disable
        set cascade enable
    next
end
```

**2.** View user information pushed by SCIM:

```
# diagnose test scim list-users scim_test
userName
                displayName
                                externalId
                                                email
                                                       active
local1
        NULL
                local7
                        NULL
                                True
test1
        NULL
                local6
                        test1@fortinet.com
                                                True
```

**3.** Configure SAML IdP:

```
config user saml
    edit "FAC_IdP"
        set entity-id "https://10.1.100.64:1003/remote/saml/metadata"
        set single-sign-on-url "https://10.1.100.64:1003/remote/saml/login/"
        set idp-entity-id "https://10.1.100.101/saml-idp/fgtvm/metadata/"
        set idp-single-sign-on-url "https://10.1.100.101/saml-idp/fgtvm/login/"
        set idp-single-logout-url "https://10.1.100.101/saml-idp/fgtvm/logout/"
        set idp-cert "REMOTE_Cert_1"
        set scim-client "scim_test"
        set user-name "username"
        set group-name "group"
        set digest-method sha256
    next
end
```

**4.** Configure a SCIM group:

```
config user group
    edit "scim_group"
        set group-type scim
        set member "FAC_IdP"
        set scim-user-attr-type user-name
        set scim-group-attr-type display-name
        set scim-users "local1"
    next
end
```

<!-- page 3490 -->
**5.** Add the SCIM group to the firewall policy:

```
config firewall policy
    edit 2
        set uuid 46a03322-4e50-51f1-059d-4e05169f3f21
        set srcintf "port2"
        set dstintf "port3"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set nat enable
        set groups "scim_group"
    next
end
```

**6.** After the user completes SAML authentication, check the firewall authentication list on FortiGate:

```
# diagnose firewall auth list
10.1.100.99, local1
        src_mac: 00:0c:29:3b:e1:12
        type: fw, id: 0, duration: 277, idled: 0
        expire: 300, allow-idle: 300
        server: FAC_IdP
        packets: in 11527 out 4983, bytes: in 12268358 out 1873022
        group_id: 3
        group_name: scim_group
----- 1 listed, 0 filtered ------
```

**7.** Check the log to verify that the traffic to the internet has used the correct firewall policy and user group:

```
1: date=2026-06-01 time=11:52:37 eventtime=1780339956990025702 tz="-0700" logid="0000000013"
type="traffic" subtype="forward" level="notice" vd="root" srcip=10.1.100.99 srcport=7624
srcintf="port2" srcintfrole="undefined" dstip=131.253.33.203 dstport=443 dstintf="port3"
dstintfrole="undefined" srccountry="Reserved" dstcountry="United States" sessionid=953 proto=6
action="server-rst" policyid=2 policytype="policy" poluuid="46a03322-4e50-51f1-059d-
4e05169f3f21" user="local1" group="scim_group" authserver="FAC_IdP" service="HTTPS"
trandisp="snat" transip=172.16.200.64 transport=7624 appcat="unscanned" duration=133
sentbyte=4399 rcvdbyte=10246 sentpkt=14 rcvdpkt=21 fctuid="2F30CF98569149CC9254544BE472ABA7"
unauthusersource="forticlient" srcdomain="fosqa.local" srcremote=0.0.0.0 sentdelta=0
rcvddelta=40 durationdelta=5 sentpktdelta=0 rcvdpktdelta=1
```

<!-- page 3491 -->
