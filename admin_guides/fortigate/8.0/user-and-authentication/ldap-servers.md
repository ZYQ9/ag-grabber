---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "User & Authentication"
title: "LDAP servers"
pages: [3949, 3967]
---

# LDAP servers

<!-- page 3949 -->

The following topics provide information about LDAP servers:

- Configuring an LDAP server on page 3949

- Enabling Active Directory recursive search on page 3953

- Configuring LDAP dial-in using a member attribute on page 3954

- Configuring wildcard admin accounts on page 3955

- Configuring least privileges for LDAP admin account authentication in Active Directory on page 3957

- Tracking users in each Active Directory LDAP group on page 3958

- Tracking rolling historical records of LDAP user logins on page 3961

- Configuring client certificate authentication on the LDAP server on page 3964

## Configuring an LDAP server

FortiOS can be configured to use an LDAP server for authentication.

<!-- page 3950 -->

When configuring an LDAP connection to an Active Directory server, an administrator must provide Active Directory user credentials.

- To secure this connection, use LDAPS on both the Active Directory server and FortiGate. See relevant LDAPS information in this topic and Configuring client certificate authentication on the LDAP server on page 3964.

- Apply the principle of least privilege. For the LDAP regular bind operation, do not use credentials that provide full administrative access to the Windows server when using credentials. See Configuring least privileges for LDAP admin account authentication in Active Directory on page 3957.

**To configure an LDAP server on the FortiGate:**

**1.** Go to *User & Authentication > LDAP Servers*. **2.** Click *Create New*. **3.** Configure the following:

| **Name** | This connection name is for reference within the FortiGate only. |
|---|---|
| **Server IP/Name** | LDAP server IP address or FQDN resolvable by the FortiGate. |
| **Server Port** | By default, LDAP uses port 389 and LDAPS uses 636. Use this field to specify a custom port if necessary. |
| **Common Name Identifier** | Attribute field of the object in LDAP that the FortiGate uses to identify the connecting user. The identifier is case sensitive. Common attributes are: • *cn* (Common Name) • *sAMAccountName* (SAMAccountName) • *uid* (User ID) |
| **Distinguished Name** | Used to look up user account entries on the LDAP server. It reflects the hierarchy of LDAP database object classes above the CN identifier in which you are doing the lookup. Enter *dc=COMPANY,dc=com* to specify the root of the domain to include all objects. Enter *ou=VPN-Users,dc=COMPANY,dc=com* to look up users under a specific organization unit. |
| **Exchange server** | Enable to specify the exchange server connector to collect information about authenticated users from a corporate exchange server. See Exchange Server connector on page 5295 for more details. |
| **Bind Type** | Select one of the following options: • *Simple*: bind using simple password authentication using the client name. The LDAP server only looks up against the distinguished name (DN), but does not search on the subtree. • *Anonymous*: bind using an anonymous user, and search starting from the DN and recurse over the subtrees. Many LDAP servers do not allow this. |
|  | • *Regular*: bind using the username and password provided, and search starting from the DN and recurse over the subtrees. |
| **Username** | If using regular bind, enter a username with sufficient privileges to access the LDAP server. The following formats are supported: • *username\administrator* • *administrator@domain* • *cn=administrator,cn=users,dc=domain,dc=com* |
| **Password** | If using regular bind, enter the password associated with the username. |
| **Protocol** | Select *STARTTLS* (default) or *LDAPS*. Selecting *STARTTLS* sets the port to 389 and selecting *LDAPS* sets the port to 636. Secure connection can be disabled in the CLI. |
| **Certificate** | Enable and select the root CA certificate so that the FortiGate will only accept a certificate from the LDAP server that is signed by this CA. The root CA certificate should be in the Remote CA Certificate store on the FortiGate. If this setting is not enabled (meaning that no certificate is chosen), the server certificate validation will not be performed. If the wrong certificate is chosen, which is not the issuing CA for the server certificate, then the LDAP connection will fail. |
| **Server identity check** | This check verifies the server domain or IP address against the server certificate. This option is enabled by default when *Certificate* is chosen and it is recommended to leave it enabled for a secure configuration. |

<!-- page 3951 -->

When specifying a secure connection, there are some considerations for the certificate used by LDAP to secure the connection. The FortiGate checks the certificate presented by the LDAP server for the IP address or FQDN as specified in the *Server IP/Name* field with the following logic:

- If there is a Subject Alternative Name (SAN), it will ignore any Common Name (CN) value and look for a match in any of the SAN fields.

- If there is no SAN, it will check the CN for a match.

**4.** Optionally, click *Test User Credentials* to ensure that the account has sufficient access rights. **5.** Click *OK*. The FortiGate checks the connection and updates the *Connection Status*.

**To configure a secure connection to the LDAP server in the GUI:**

**1.** Go to *User & Authentication > LDAP Servers*. **2.** Click *Create New*. **3.** Configure the following:

| **Name** | LDAP-fortiad |
|---|---|
| **Server IP/Name** | 10.88.0.1 |
| **Server Port** | 636 |
| **Common Name Identifier** | sAMAccountName |
| **Distinguished Name** | dc=fortiad,dc=info |
| **Exchange server** | Disabled |
| **Bind Type** | Regular Enter the *Username* and *Password* for LDAP binding and lookup. |
| **Protocol** | LDAPS |
| **Certificate** | Enable and select the CA certificate to validate the server certificate. |
| **Server identity check** | Enable to verify the domain name or IP address against the server certificate. |

<!-- page 3952 -->

**4.** Click *Test Connectivity* to verify the connection to the server. **5.** Click *OK*.

**To configure a secure connection to the LDAP server in the CLI:**

```
  config user ldap
     edit "LDAP-fortiad"
         set server "10.88.0.1"
         set cnid "sAMAccountName"
         set dn "dc=fortiad,dc=info"
         set type regular
         set username "fortiad\\Administrator"
         set password <password>
         set secure ldaps
         set ca-cert "CA_Cert_1"
         set port 636
    next
end
```

<!-- page 3953 -->
When the LDAP server connection uses TLS (STARTTLS or LDAPS), `config user ldap` also accepts `set pqc-policy {enable | disable}`. This setting controls whether post-quantum cryptography is used for the TLS connection. The default is `enable`. The setting is hidden when the LDAP connection does not use TLS (`set` `secure disable`).

When `pqc-policy` is enabled (the default), the TLS connection offers the hybrid post-quantum key exchange X25519MLKEM768 (X25519 with ML-KEM-768) in the TLS 1.3 Client Hello, alongside classical x25519. If the server supports TLS 1.3 and X25519MLKEM768, that group is negotiated. Some legacy servers fail the handshake when the Client Hello includes post-quantum key shares. Set `pqc-policy disable` to omit post-quantum groups from the Client Hello.

To account for dynamic IP address changes, such as those governed by SD-WAN rules, interface names can be used to define the source IP addresses in RADIUS, LDAP, and DNS configurations using the `source-ip-interface` command. See Implement the interface name as the source IP address in RADIUS, LDAP, and DNS configurations on page 426.

## Enabling Active Directory recursive search

By default, nested groups (groups that are members or other groups) are not searched in Windows Active Directory (AD) LDAP servers because this can slow down the group membership search. There is an option in FortiOS to enable the searching of nested groups for user group memberships on AD LDAP servers.

This option is not available for other LDAP servers, such as OpenLDAP-based servers.

The default behavior does not include nested groups:

```
config user ldap
    edit "ldap-ad"
        set server "10.1.100.131"
        set cnid "cn"
        set dn "dc=fortinet-fsso,dc=com"
        set type regular
        set username "cn=Administrator,cn=users,dc=fortinet-fsso,dc=com"
        set password XXXXXXXXXXXXXXXXXXXXXXXX
    next
end
```

The default search results only show groups that have the user as member, and no groups that have groups as members:

```
diagnose test authserver ldap ldap-ad nuser nuser
    authenticate 'nuser' against 'ldap-ad' succeeded!
    Group membership(s) - CN=nested3,OU=Testing,DC=Fortinet-FSSO,DC=COM
                          CN=Domain Users,CN=Users,DC=Fortinet-FSSO,DC=COM
```

<!-- page 3954 -->
**To enable recursive search to include nested groups in the results:**

```
config user ldap
    edit "ldap-ad"
        set server "10.1.100.131"
        set cnid "cn"
        set dn "dc=fortinet-fsso,dc=com"
        set type regular
        set username "cn=Administrator,cn=users,dc=fortinet-fsso,dc=com"
        set password XXXXXXXXXXXXXXXXXXXXXXXX
        set search-type recursive
    next
end
```

The search results now include groups that have other groups as members:

```
diagnose test authserver ldap ldap-ad nuser nuser
    authenticate 'nuser' against 'ldap-ad' succeeded!
    Group membership(s) - CN=nested3,OU=Testing,DC=Fortinet-FSSO,DC=COM
                          CN=Domain Users,CN=Users,DC=Fortinet-FSSO,DC=COM
                          CN=nested2,OU=Testing,DC=Fortinet-FSSO,DC=COM
                          CN=nested1,OU=Testing,DC=Fortinet-FSSO,DC=COM
```

The group nested3 is a member of the group nested2, which is a member of the group nested1.

## Configuring LDAP dial-in using a member attribute

In this configuration, users defined in Microsoft AD can set up a VPN connection based on an attribute that is set to `TRUE`, instead of their user group. You can activate the *Allow Dialin* property in AD user properties, which sets the `msNPAllowDialin` attribute to *TRUE*. You can use this procedure for other member attributes as your system requires.

This configuration consists of the following steps:

**1.** Ensure that the AD server has the `msNPAllowDialin` attribute set to *TRUE* for the desired users. **2.** Configure user LDAP member attribute settings. **3.** Configure LDAP group settings. **4.** Ensure that you configured the settings correctly.

**To configure user LDAP member attribute settings:**

```
config user ldap
    edit "ldap_server"
        set server "192.168.201.3"
        set cnid "sAMAccountName"
        set dn "DC=fortilabanz,DC=com,DC=au"
        set type regular
        set username "fortigate@sample.com"
        set password ******
        set member-attr "msNPAllowDialin"
    next
end
```

<!-- page 3955 -->
**To configure LDAP group settings:**

```
config user group
    edit "ldap_grp"
        set member "ldap_server"
        config match
            edit 1
                set server-name "ldap_server"
                set group-name "TRUE"
            next
        end
    next
end
```

**To ensure that you configured the settings correctly:**

Users that are members of the `ldap_grp` user group should be able to authenticate. The following shows sample `diagnose debug` output when the `Allow Dial-in` attribute is set to `TRUE`:

```
get_member_of_groups-Get the memberOf groups.
get_member_of_groups- attr='msNPAllowDialin', found 1 values
get_member_of_groups-val[0]='TRUE'
fnbamd_ldap_get_result-Auth accepted
fnbamd_ldap_get_result-Going to DONE state res=0
fnbamd_auth_poll_ldap-Result for ldap svr 192.168.201.3 is SUCCESS
fnbamd_auth_poll_ldap-Passed group matching
```

If the attribute is not set to `TRUE` but is expected, you may see the following output:

```
get_member_of_groups-Get the memberOf groups.
get_member_of_groups- attr='msNPAllowDialin', found 1 values
get_member_of_groups-val[0]='FALSE'
fnbamd_ldap_get_result-Auth accepted
fnbamd_ldap_get_result-Going to DONE state res=0
fnbamd_auth_poll_ldap-Result for ldap svr 192.168.201.3 is SUCCESS
fnbamd_auth_poll_ldap-Failed group matching
```

The difference between the two outputs is the last line, which shows passed or failed depending on whether the member attribute is set to the expected value.

## Configuring wildcard admin accounts

To avoid setting up individual admin accounts in FortiOS, you can configure an admin account with the wildcard option enabled, allowing multiple remote admin accounts to match one local admin account. This way, multiple LDAP admin accounts can use one FortiOS admin account.

<!-- page 3956 -->

You can create one global wildcard system admin account or one wildcard system admin account for each VDOM but not both.

Benefits include:

- Fast configuration of the FortiOS admin account to work with your LDAP network, saving effort and avoiding potential errors incurred when setting up multiple admin accounts

- Reduced ongoing maintenance. As long as LDAP users belong to the same group and you do not modify the wildcard admin account in FortiOS, you do not need to configure changes on the LDAP accounts. If you add or remove a user from the LDAP group, you do not need to perform changes in FortiOS.

Potential issues include:

- Multiple users may be logged in to the same account simultaneously. This may cause issues if both users make changes simultaneously.

- Security is reduced since multiple users have login access to the same account, as opposed to an account for each user.

Wildcard admin configuration also applies to RADIUS. If configuring for RADIUS, configure the RADIUS server and RADIUS user group instead of LDAP. When using the GUI, wildcard admin is the only remote admin account that does not require you to enter a password on account creation. That password is normally used when the remote authentication server is unavailable during authentication.

This example uses default values where possible. If a specific value is not mentioned, the example sets it to its default value.

When configuring an LDAP connection to an Active Directory server, an administrator must provide Active Directory user credentials. To secure this connection, use LDAPS on both the Active Directory server and FortiGate. See Configuring an LDAP server on page 3949 and Configuring client certificate authentication on the LDAP server on page 3964. To secure RADIUS connections, consider using RADSEC over TLS. See Configuring a RADSEC client on page 4007.

You can configure an admin account in Active Directory for LDAP authentication to allow an admin to perform lookups and reset passwords without being a member of the Account Operators or Domain Administrators built-in groups. See Configuring least privileges for LDAP admin account authentication in Active Directory on page 3957.

**To configure the LDAP server:**

The important parts of this configuration are the username and group lines. The username is the domain administrator account. The group binding allows only the GRP group access.

This example uses an example domain name. Configure as appropriate for your own network.

```
config user ldap
    edit "ldap_server"
        set server "192.168.201.3"
        set cnid "sAMAccountName"
        set dn "DC=example,DC=com,DC=au"
        set type regular
        set username "CN=Administrator,CN=Users,DC=example,DC=COM”
        set password *
        set group-member-check group-object
        set group-object-filter (&amp;
(objectcategory=group)member="CN=GRP,OU=training,DC=example,DC=COM"))
    next
end
```

<!-- page 3957 -->
**To configure the user group and add the LDAP server:**

```
config user group
    edit "ldap_grp"
        set member "ldap_server"
            config match
                edit 1
                    set server-name "ldap_server"
                    set group-name "CN=GRP,OU=training,DC=example,DC=COM"
                next
            end
        end
    end
end
```

**To configure the wildcard admin account:**

```
config system admin
    edit "test"
        set remote-auth enable
        set accprofile "super_admin"
        set wildcard enable
        set remote-group "ldap_grp"
    next
end
```

## Configuring least privileges for LDAP admin account authentication in Active ...

An administrator should only have sufficient privileges for their role. In the case of LDAP admin bind, you can configure an admin account in Active Directory for LDAP authentication to allow an admin to perform lookups and reset passwords without being a member of the Account Operators or Domain Administrators built-in groups.

For information about Active Directory, see the product documentation.

<!-- page 3958 -->

**To configure account privileges for LDAP authentication in Active Directory:**

**1.** In the *Active Directory Users and Computers* administrative console, right-click the Organizational Unit (OU) or the top-level domain you want to configure and select *Delegate Control*. **2.** In the *Delegation of Control Wizard* dialog, click *Next*. **3.** In the *Users or Groups* dialog, click *Add...* and search Active Directory for the users or groups. **4.** Click *OK* and then click *Next*. **5.** In the *Tasks to Delegate* dialog, select *Create a custom task to delegate* and click *Next*. **6.** Select *Only the following objects in the folder* and scroll to the bottom of the list. Select *User objects* and click *Next*. **7.** In the *Permissions* dialog, select *General*. **8.** From the *Permissions* list, select the following:

- *Change password*

- *Reset password* **9.** Clear the *General* checkbox and select *Property-specific*. **10.** From the *Permissions* list, select the following:

- *Write lockoutTime*

- *Read lockoutTime*

- *Write pwdLastSet*

- *Read pwdLastSet*

- *Write UserAccountControl*

- *Read UserAccountControl* **11.** Click *Next* then click *Finish*.

## Tracking users in each Active Directory LDAP group

When LDAP users log on through firewall authentication, the active users per Active Directory LDAP group is counted and displayed in the *Firewall Users* widget and the CLI.

### Example

<!-- page 3959 -->

The Active Directory LDAP server, FORTINET-FSSO.com, is configured with two groups that contain two users each: group1 consists of users test1 and test3; group2 consists of users test2 and test4.

**To configure AD LDAP user groups in the GUI:**

**1.** Configure the Active Directory LDAP server, FORTINET-FSSO: **a.** Go to *User & Authentication > LDAP Servers* and click *Create New*. **b.** Enter the following:

| **Name** | *FORTINET-FSSO* |
|---|---|
| **Server IP/Name** | *10.1.100.131* |
| **Distinguished Name** | *dc=FORTINET-FSSO,dc=com* |
| **Bind Type** | *Regular* |
| **Username** | *cn=administrator,cn=users,dc=FORTINET-FSSO,dc=com* |
| **Password** | Enter the password. |

**c.** Click *OK*. **2.** Configure the LDAP user groups: **a.** Go to *User & Authentication > User Groups* and click *Create New*. **b.** Enter the name, *ldap1*. **c.** In the *Remote Groups* table, click *Add*. The *Add Group Match* pane opens. **d.** For *Remote Server*, select *FORTINET-FSSO*. **e.** In the search box, enter *group1*, and select the result in the table. **f.** Click *OK*.

**g.** Repeat these steps to configure *ldap2* with the FORTINET-FSSO *group2*. **h.** Click *OK*. **3.** Configure a firewall policy with both LDAP groups:

<!-- page 3960 -->

**a.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **b.** For *Source*, select *ldap1* and *ldap2*. **c.** Configure the other settings as needed. **d.** Click *OK*. **4.** Get users test1 and test2 to log in. **5.** In FortiOS, go to *Dashboard > Assets & Identities* and click the *Firewall Users* widget to expand to full screen view. Hover over a group in the *User Group* donut chart to view how many users are logged on from that group, and the number of users as a percentage of all logged on users. The chart shows that two users are logged in.

**6.** Get users test3 and test4 to log in, and refresh the *Firewall Users* widget. Each LDAP group has two users logged in, with a total of four active users.

**7.** Get user test2 to log out, and refresh the *Firewall Users* widget. There is a total of three active users, and the ldap2 group only has one user that is logged in.

<!-- page 3961 -->

**To verify the user group count in the CLI:**

```
# diagnose user-device-store user-count list <integer>
# diagnose user-device-store user-count query <FQDN of AD group>
```

## Tracking rolling historical records of LDAP user logins

Authenticated LDAP users can be tracked by logging the users' group memberships, logon timestamps, and logout timestamps into local files on a log disk over a rolling four-week period. The historical records can be queried from the CLI. This feature is only enabled on FortiGate models with a log disk.

**To view active user logged information:**

```
# diagnose user-device-store user-stats query <yyyy-mm-dd> <range_in_days>
```

### Example

In this example, the FortiGate is configured with an explicit web proxy and an LDAP server. When an LDAP user is authenticated by an IP-based authentication method in WAD, the WAD user is considered to be in an active logon status. This WAD user is listed in the `diagnose wad user list` output. If the user is removed from WAD as an authenticated, such as when the IP-based authentication expires, then the user is considered to become inactive (logout status). The user is no longer listed in the `diagnose wad user list` output.

The WAD user's group membership information and their logon and logout timestamps are written into local files on the FortiGate's disk. There is one log file for each day, and the FortiGate can maintain up to 28 log files over a rolling period of 28 days (four weeks). This means after 28 days with 28 files stored, on the 29th day, the first file will be removed and a new file will be created for the 29th day.

<!-- page 3962 -->

This feature works on other configurations such as firewall authentication, transparent web proxy, ZTNA, and Agentless VPN where an LDAP server is used.

**To configure the FortiGate:**

**1.** Enable the explicit web proxy on port1:

```
config system interface
    edit "port1"
        set explicit-web-proxy enable
        set explicit-ftp-proxy enable
        set snmp-index 3
    next
end
```

**2.** Configure the LDAP server:

```
config user ldap
    edit "ldap-test"
        set server "172.16.200.98"
        set cnid "cn"
        set dn "dc=fortinetqa,dc=local"
        set type regular
        set username "CN=root,CN=Users,DC=fortinetqa,DC=local"
        set password **********
    next
end
```

**3.** Configure the authentication scheme:

```
config authentication scheme
    edit "basic-ldap"
        set method basic
        set user-database "ldap-test"
    next
end
```

**4.** Configure the authentication rule:

```
config authentication rule
    edit "basic-ldap"
        set srcaddr "all"
        set active-auth-method "basic-ldap"
        set web-portal disable
    next
end
```

<!-- page 3963 -->
**5.** Configure the user group:

```
config user group
    edit "ldap-group"
        set member "ldap" "ldap-test"
    next
end
```

**6.** Configure the proxy policy:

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
        set groups "ldap-group"
        set utm-status enable
        set ssl-ssh-profile "deep-custom"
        set av-profile "av"
    next
end
```

When users pass through the explicit proxy and log in and out through LDAP, their login and logout records will be logged to the disk.

In this example, there are two LDAP users, test1 and test3, with the following activity:

**1.** test3 logs on at 22:30:22 on February 23, 2022, then logs out at 22:31:09 on the same day. **2.** test1 logs on at 23:55:02 on February 23, 2022, then logs out at 00:05:02 on February 24, 2022. **3.** test3 logs on at 16:29:44 on February 24, 2022, then logs out at 16:39:44 on the same day.

The logon and logout timestamp information, and the group membership information for users test1 and test3 will be logged into two local files on the log disk.

**To view the active user logged information for two days back from February 24, 2022:**

```
# diagnose user-device-store user-stats query 2022-02-24 2
Record #0:
        'username' = 'test3'
        'groupname' = 'CN=Domain Admins,CN=Users,DC=FORTINETQA,DC=local'
        'groupname' = 'CN=FSSO,OU=QA,DC=FORTINETQA,DC=local'
        'logon' = '2022-02-23 22:30:22'
        'logout' = '2022-02-23 22:31:09'
Record #1:
        'username' = 'test1'
        'groupname' = 'CN=Domain Admins,CN=Users,DC=FORTINETQA,DC=local'
        'groupname' = 'CN=FSSO,OU=QA,DC=FORTINETQA,DC=local'
        'groupname' = 'CN=mytest-grp,OU=QA,DC=FORTINETQA,DC=local'
        'logon' = '2022-02-23 23:55:02'
Record #2:
        'username' = 'test1'
        'groupname' = 'CN=Domain Admins,CN=Users,DC=FORTINETQA,DC=local'
        'groupname' = 'CN=FSSO,OU=QA,DC=FORTINETQA,DC=local'
        'groupname' = 'CN=mytest-grp,OU=QA,DC=FORTINETQA,DC=local'
        'logon' = '2022-02-23 23:55:02'
        'logout' = '2022-02-24 00:05:02'
Record #3:
        'username' = 'test3'
        'groupname' = 'CN=Domain Admins,CN=Users,DC=FORTINETQA,DC=local'
        'groupname' = 'CN=FSSO,OU=QA,DC=FORTINETQA,DC=local'
        'logon' = '2022-02-24 16:29:44'
        'logout' = '2022-02-24 16:39:44'
Returned 4 records.
```

<!-- page 3964 -->
There is one record (`logon`) for test1 on `2022-02-23` because they remained active after midnight (until 00:05:02). There is another record for `2022-02-24` with logon and logout timestamps for test1.

## Configuring client certificate authentication on the LDAP server

Administrators can configure a FortiGate client certificate in the LDAP server configuration when the FortiGate connects to an LDAPS server that requires client certificate authentication.

```
config user ldap
    edit <ldap_server>
        set client-cert-auth {enable | disable}
        set client-cert <source>
    next
end
```

### Example

In this example, the FortiGate is configured as an explicit web proxy. It connects to the Windows AD server through LDAPS, where the Windows server requires a client certificate to connect. The client certificate is configured in the CLI.

The endpoint PC connecting to the web server will first need to authenticate to the explicit web proxy before accessing the server.

<!-- page 3965 -->

While this example demonstrates an LDAP client certificate for an explicit proxy configuration, LDAP client certificates can be used in firewall authentication, transparent proxy, ZTNA, and where ever LDAP configurations are used on the FortiGate.

**To configure a client certificate on the LDAP server:**

**1.** Enable the explicit web proxy on port2:

```
config system interface
    edit "port2"
        set explicit-web-proxy enable
    next
end
```

**2.** Upload the client certificate to the FortiGate:

```
config vpn certificate local
    edit "Zach"
        set password **********
        set private-key <private key>
        set certificate <certificate>
    next
end
```

**3.** Configure the LDAP server settings:

```
config user ldap
    edit "ldaps"
        set server "172.16.200.57"
        set server-identity-check disable
        set cnid "CN"
        set dn "CN=Users,DC=ftnt,DC=com"
        set secure ldaps
        set port 636
        set client-cert-auth enable
        set client-cert "Zach"
    next
end
```

<!-- page 3966 -->
To ensure the proper operation of LDAPS authentication, make sure that the CA that signed the server certificate for the LDAPS server, typically a private CA, is trusted by the FortiGate by uploading the private CA certificate. This is especially important for an existing configuration where this was not previously done to ensure proper operation after upgrades. See CA certificate on page 4451.

**4.** Configure the authentication scheme:

```
config authentication scheme
    edit "1"
        set method basic
        set user-database "ldaps"
    next
end
```

**5.** Configure the authentication rule:

```
config authentication rule
    edit "1"
        set srcintf "port2"
        set srcaddr "all"
        set dstaddr "all"
        set active-auth-method "1"
    next
end
```

**6.** Configure the user group:

```
config user group
    edit "test"
        set member "ldaps"
    next
end
```

**7.** Configure the proxy policy with the user group:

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
         set srcaddr6 "all"
         set dstaddr6 "all"
         set groups "test"
         set utm-status enable
         set ssl-ssh-profile "deep-inspection-clone"
         set av-profile "av"
    next
end
```

<!-- page 3967 -->
### Testing and verification

When traffic from the endpoint PC matches a policy and triggers authentication, the FortiGate starts the LDAPS TLS connection handshake with the Windows AD. The LDAPS server requests a client certificate to identify the FortiGate as a client. The FortiGate provides a configured client certificate, issued to zach.com, to the LDAPS server.

The following communication between the FortiGate and the LDAPS server shows the client certificate is sent by the FortiGate:
