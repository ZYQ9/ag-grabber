---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Fortinet Security Fabric"
title: "Endpoint/Identity connectors"
pages: [5283, 5299]
---

# Endpoint/Identity connectors

<!-- page 5283 -->

SSO fabric connectors integrate SSO authentication into the network. This allows users to enter their credentials only once, and have those credentials reused when accessing other network resources through the FortiGate.

The following fabric connectors are available:

- Fortinet single sign-on agent on page 5283

- Poll Active Directory server on page 5284

- Symantec endpoint connector on page 5285

- RADIUS single sign-on agent on page 5292

- Exchange Server connector on page 5295

## Fortinet single sign-on agent

**To create an FSSO agent connector in the GUI:**

**1.** Go to *Security Fabric > External Connectors*. **2.** Click *Create New*.

<!-- page 5284 -->

**3.** In the *Endpoint/Identity* section, click *FSSO Agent on Windows AD*.

**4.** Fill in the *Name*, and *Primary FSSO Agent* server IP address or name and *Password*. **5.** Optionally, add more FSSO agents by clicking the plus icon. **6.** Optionally, enable *Trusted SSL certificate* and select or import a certificate. **7.** Select the *User group source*:

- *Collector Agent*: User groups will be pushed to the FortiGate from the collector agent. Click *Apply &* *Refresh* to fetch group filters from the collector agent.

- *Local*: User groups will be specified in the FortiGate unit's configuration. Select the LDAP server from the list, then click *Edit* to select the *Users*, *Groups*, and *Organizational Units*. Optionally, enable *Proactively retrieve from LDAP server* and configure the *Search filter* and *Interval*. **8.** Click *OK*.

## Poll Active Directory server

The FortiGate unit can authenticate users and allow them network access based on groups membership in Windows Active Directory (AD).

**To create an AD server connector in the GUI:**

**1.** Go to *Security Fabric > External Connectors*. **2.** Click *Create New*.

<!-- page 5285 -->

**3.** In the *Endpoint/Identity* section, click *Poll Active Directory Server*.

**4.** Fill in the *Server IP/Name*, *User*, and *Password* for the AD server. **5.** Select the LDAP server from the list. **6.** If necessary, disable *Enable Polling*. This can be used to temporarily stop the FortiGate from polling security event logs on the Windows logon server, for troubleshooting purposes. **7.** Click *OK*.

## Symantec endpoint connector

With the Fabric connector for Symantec Endpoint Protection Manager (SEPM), you can use the client IP information from SEPM to assign to dynamic IP addresses on FortiOS.

When communication between FortiGate and SEPM is established, FortiGate polls every minute for updates via TLS over port 8446. You can use the CLI to change the default one minute polling interval.

For example, you can create a dynamic Fabric Connector IP address subtype and use it in firewall policies as the source address. The dynamic IP address contains all IP addresses sent by SEPM.

This example shows a dynamic IP address with SEPM and one client PC managed by SEPM using FortiGate as the default gateway.

**To configure SEPM on a managed client PC:**

**1.** In SEPM, create client packages for client hosts and group them into SEPM groups. You can install packages locally on clients or download them directly from SEPM.

<!-- page 5286 -->

**2.** When a package is installed on the client host, the host is considered managed by SEPM. Even if the host has multiple interfaces, only one IP per host is displayed.

**To configure Symantec endpoint connector on FortiGate in the GUI:**

**1.** Go to *Security Fabric > External Connectors* and click *Create New*: **a.** In the *Endpoint/Identity* section, click *Symantec Endpoint Protection*. **b.** Fill in the *Name*, and set the *Status* and *Update Interval*. **c.** Set *Server* to the SEPM IP address. **d.** Enter the *Username* and *Password* for the server. **e.** To limit the domain or group that is monitored, enter them in the requisite fields.

**f.** Click *OK*. When the connection is established, you can see a green up arrow in the bottom right of the card. You might need to refresh your browser to see the established connection. **2.** Go to *Policy & Objects > Addresses* and select *Address*. **3.** Click *Create new*: **a.** Fill in the address *Name*. **b.** Set *Type* to *Dynamic*. **c.** Set *Sub Type* to *Fabric Connector Address*.

<!-- page 5287 -->

**d.** Set *SDN Connector* to the fabric connector that you just created. **e.** Add *Filters* as needed.

**f.** Click *OK*.

Filter options are only available for active computers that are configured and registered in SEPM. Free-form filters can be created manually by clicking *Create* and entering the filter, in the format: `filter_type=value`. Possible manual filter types are: `GroupName`, `GroupID`, `ComputerName`, `ComputerUUID`, and `OSName`. For example: `GroupName=MyGroup`.

**4.** Go to *Policy & Objects > Addresses* and hover the cursor over the name of the new address to see the resolved IP addresses of the host.

**5.** Go to *Policy & Objects > Firewall Policy*, click *Create New*, and add a policy that uses the dynamic IP address.

<!-- page 5288 -->

**To verify the configuration:**

**1.** On the client PC, check that it is managed by SEPM to access the Internet.

<!-- page 5289 -->

**2.** On the FortiGate, you can check in *Dashboard > FortiView Sources* and *Log & Report > Forward Traffic*.

Because this traffic is not authenticated traffic but is based on source IP address only, it is not shown in the GUI firewall monitor or in the `diagnose firewall auth list` CLI command.

**To configure Symantec endpoint connector on FortiGate in the CLI:**

**1.** Create the fabric connector:

```
config system sdn-connector
    edit "sepm-217"
        set type sepm
        set server "172.18.60.217"
        set username "admin"
        set password *********
        set status enable
    next
end
```

**2.** Create the dynamic IP address:

```
config firewall address
    edit "sepm-ip"
        set type dynamic
        set sdn "sepm-217"
        set filter "ComputerName=win10-1"
        config list
            edit "10.1.100.187"
            next
            edit "10.6.30.187"
            next
            edit "172.16.200.187"
            next
        end
    next
end
```

<!-- page 5290 -->
**3.** Add the dynamic IP address to the firewall policy:

```
config firewall policy
    edit 1
        set name "pol1"
        set srcintf "port2"
        set dstintf "port1"
        set srcaddr "sepm-ip"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set ssl-ssh-profile "certificate-inspection"
        set av-profile "default"
        set logtraffic all
        set fsso disable
        set nat enable
    next
end
```

**To troubleshoot Symantec SD connector in the CLI:**

```
# diagnose debug application sepmd -1
Output is sent every minute (default). All IPv4 learned from SEPM. IPv6 also sent but not yet
supported.
2019-09-09 12:01:09 sepmd sdn connector sepm-217 start updating IP addresses
2019-09-09 12:01:09 sepmd checking firewall address object sepm-ip, vd 0
2019-09-09 12:01:09 sepmd sdn connector sepm-217 finish updating IP addresses
2019-09-09 12:01:09 sepmd reap child pid: 18079
2019-09-09 12:02:09 sepmd sdn connector sepm-217 prepare to update
2019-09-09 12:02:09 sepmd sdn connector sepm-217 start updating
2019-09-09 12:02:09 sepm-217 sdn connector will retrieve token after 9526 secs
2019-09-09 12:02:09 sym_new_ip_addr ComputerName win10-1
    ComputerUuid AC894D56-BD86-A786-7DDB-7FD98B718AE0, OsName Windows 10
    IP 172.16.200.187
    GroupName My Company\Windows-desktops, GroupId E61FDEA2AC10C80E46D0B31BB58D7CB3
    DomainName Default, DomainId 6C507580AC10C80E5F3CAED5B1711A8E
2019-09-09 12:02:09 sym_new_ip_addr ComputerName win10-1
    ComputerUuid AC894D56-BD86-A786-7DDB-7FD98B718AE0, OsName Windows 10
    IP 10.6.30.187
    GroupName My Company\Windows-desktops, GroupId E61FDEA2AC10C80E46D0B31BB58D7CB3
    DomainName Default, DomainId 6C507580AC10C80E5F3CAED5B1711A8E
2019-09-09 12:02:09 sym_new_ip_addr ComputerName win10-1
    ComputerUuid AC894D56-BD86-A786-7DDB-7FD98B718AE0, OsName Windows 10
    IP 10.1.100.187
    GroupName My Company\Windows-desktops, GroupId E61FDEA2AC10C80E46D0B31BB58D7CB3
    DomainName Default, DomainId 6C507580AC10C80E5F3CAED5B1711A8E
2019-09-09 12:02:09 2001:0000:0000:0000:0000:0000:0000:0187 is not in IPv4 presentation format
2019-09-09 12:02:09 sepmd sdn connector sepm-217 start updating IP addresses
2019-09-09 12:02:09 sepmd checking firewall address object sepm-ip, vd 0
2019-09-09 12:02:09 sepmd sdn connector sepm-217 finish updating IP addresses
2019-09-09 12:02:09 sepmd reap child pid: 18089
2019-09-09 12:03:09 sepmd sdn connector sepm-217 prepare to update
2019-09-09 12:03:09 sepmd sdn connector sepm-217 start updating
2019-09-09 12:03:09 sepm-217 sdn connector will retrieve token after 9466 secs
2019-09-09 12:03:09 sym_new_ip_addr ComputerName win10-1
    ComputerUuid AC894D56-BD86-A786-7DDB-7FD98B718AE0, OsName Windows 10
    IP 172.16.200.187
    GroupName My Company\Windows-desktops, GroupId E61FDEA2AC10C80E46D0B31BB58D7CB3
    DomainName Default, DomainId 6C507580AC10C80E5F3CAED5B1711A8E
2019-09-09 12:03:09 sym_new_ip_addr ComputerName win10-1
    ComputerUuid AC894D56-BD86-A786-7DDB-7FD98B718AE0, OsName Windows 10
    IP 10.6.30.187
    GroupName My Company\Windows-desktops, GroupId E61FDEA2AC10C80E46D0B31BB58D7CB3
    DomainName Default, DomainId 6C507580AC10C80E5F3CAED5B1711A8E
2019-09-09 12:03:09 sym_new_ip_addr ComputerName win10-1
    ComputerUuid AC894D56-BD86-A786-7DDB-7FD98B718AE0, OsName Windows 10
    IP 10.1.100.187
    GroupName My Company\Windows-desktops, GroupId E61FDEA2AC10C80E46D0B31BB58D7CB3
    DomainName Default, DomainId 6C507580AC10C80E5F3CAED5B1711A8E
2019-09-09 12:03:09 2001:0000:0000:0000:0000:0000:0000:0187 is not in IPv4 presentation format
```

<!-- page 5291 -->
**To list the SEPM daemon SDN connectors:**

```
# diagnose test application sepmd 1
sepm SDN connector list:
  name: sepm-217, status: enabled, updater_interval: 60
```

**To list the SEPM daemon SDN filters:**

```
# diagnose test application sepmd 2
sepm SDN connector sepm-217 filter list:
  name: sepm-ip, vd 0, filter 'ComputerName=win10-1'
```

### Using a self-signed certificate

Users can explicitly specify a certificate or series of certificates for FortiGate to trust during the connection to the Symantec Endpoint Protection Manager (SEPM) server. For example, a self-signed certificate without proper SAN.

<!-- page 5292 -->

The following new options are added in SEPM `sdn-connector`:

| **Option** | **Description** |
|---|---|
| `server-cert` | Trust servers that contain this certificate only. |
| `server-ca-cert` | Trust only those servers whose certificate is directly or indirectly signed by this certificate. |

When these options are enabled, only the specified certificate or series of certificates will be allowed for SEPM server connection ensuring some level of security by blocking off all unspecified certificates.

**To specify SEPM certificates:**

```
config system sdn-connector
    edit "sepm-217"
        set type sepm
        set server "172.18.60.217"
        set username "admin"
        set password *********
        set status enable
        set server-cert "REMOTE_Cert_1”
        set server-ca-cert "REMOTE_Cert_2”
    next
end
```

The `server-cert` and `server-ca-cert` options are independent of each other and can be set separately. However, when both options are set, both constraints are applied.

## RADIUS single sign-on agent

With RADIUS single sign-on (RSSO), a FortiGate can authenticate users who have authenticated on a remote RADIUS server. Based on which user group the user belongs to, the security policy applies the appropriate UTM profiles.

The FortiGate does not interact with the remote RADIUS server; it only monitors RADIUS accounting records that the server forwards (originating from the RADIUS client). These records include the user IP address and user group. The remote RADIUS server sends the following accounting messages to the FortiGate:

| **Message** | **Action** |
|---|---|
| Start | If the information in the start message matches the RSSO configuration on the FortiGate, the user is added to the local list of authenticated firewall users. |
| Stop | The user is removed from the local list of authenticated firewall users because the user session no longer exists on the RADIUS server. |

You can configure an RSSO agent connector using the FortiOS GUI; however, in most cases, you will need to use the CLI. There are some default options you may need to modify that can only be done in the CLI.

<!-- page 5293 -->

```
config user radius
    edit <name>
        set rsso enable
        set rsso-radius-response enable
        set rsso-secret <password>
        set rsso-endpoint-attribute <attribute>
        set sso-attribute <attribute>
        set delimiter {plus | comma}
    next
end
```

**To configure an RSSO agent connector:**

**1.** Create the new connector: **a.** Go to *Security Fabric > External Connectors*. **b.** Click *Create New*. **c.** In the *Endpoint/Identity* section, click *RADIUS Single Sign-On Agent*. The *New Fabric Connector* pane opens. **d.** Enter the connector name. **e.** Enable *Use RADIUS Shared Secret*.

The value entered in *Use RADIUS Shared Secret* must be identical to what the remote RADIUS server uses to authenticate when it sends RADIUS accounting messages to the FortiGate.

**f.** Enable *Send RADIUS Responses*.

You should enable *Send RADIUS Responses* because some RADIUS servers continue to send the same RADIUS accounting message several times if there is no response.

**g.** Click *OK*. **2.** Edit the network interface: **a.** Go to *Network > Interfaces*. **b.** Double-click the interface that will receive the RADIUS accounting messages. The *Edit Interface* pane opens. **c.** In the *Administrative Access* section, select the *RADIUS Accounting* checkbox. This will open listening for port 1813 on this interface. The FortiGate will then be ready to receive RADIUS accounting messages.

<!-- page 5294 -->

**d.** Click *OK*. **3.** Create a local RSSO user group: **a.** Go to *User & Authentication > User Groups*. **b.** Click *Create New*. **c.** Enter the group name. **d.** For the *Type* field, click *RADIUS Single-Sign-ON (RSSO)*. **e.** Enter a value for *RADIUS Attribute Value*. This value by default is the class attribute. The FortiGate uses the content of this attribute in RADIUS accounting start messages to map a user to a FortiGate group, which then can be used in firewall policies. In this example configuration, the FortiGate will only add a remote RADIUS user to the local firewall user list if the class attribute in the RADIUS accounting START message contains the value group1.

If your users are in multiple groups, you will need to add multiple local RSSO user group.

If the RADIUS attribute value used to map users to a local RSSO group is different than the RADIUS attribute in the RADIUS accounting messages forwarded by the server, you must change it in the CLI.

**f.** Click *OK*. **4.** Edit the local RSSO agent to modify default options using the CLI. For example, the default value for `rsso-endpoint-attribute` might work in common remote access scenarios where users are identified by their unique `Calling-Station-Id`, but in other scenarios the user name might be in a different attribute.

```
config user radius
    edit "Local RSSO Agent"
        set rsso-endpoint-attribute <attribute>
        set sso-attribute <attribute>
    next
end
```

**5.** Add the local RSSO user group to a firewall policy.

### Verifying the RSSO configuration

Verification requires a working remote RADIUS server configured for RADIUS accounting forwarding and wireless or wired clients that use RADIUS for user authentication.

For a quick test, you can use one of the publicly available RADIUS test tools to send RADIUS accounting start and stop messages to the FortiGate. You can also use radclient.

<!-- page 5295 -->

**To verify the RSSO configuration:**

**1.** In radclient, enter the RADIUS attributes. These attributes are then executed with the FortiGate IP parameters (sends accounting messages to port 1813) and shared password you configured. `-x` is used for verbose output:

```
root@ControlPC:~# echo "Acct-Status-Type =Start,Framed-Ip-Address=10.1.100.185,User-
Name=test2,Acct-Session-Id=0211a4ef,Class=group1,Calling-Station-Id=00-0c-29-44-BE-B8" |
radclient -x 10.1.100.1 acct 123456
Sending Accounting-Request of id 180 to 10.1.100.1 port 1813
        Acct-Status-Type = Start
        Framed-IP-Address = 10.1.100.185
        User-Name = "test2"
        Acct-Session-Id = "0211a4ef"
        Class = 0x67726f757031
        Calling-Station-Id = "00-0c-29-44-BE-B8"
rad_recv: Accounting-Response packet from host 10.1.100.1 port 1813, id=180, length=20
root@ControlPC:~#
```

**2.** Verify that the user is in the local firewall user list with the correct type (`rsso`) and local firewall group (`rsso-group1`):

```
# diagnose firewall auth l
10.1.100.185, test2
        type: rsso, id: 0, duration: 5, idled: 5
        flag(10): radius
        server: vdom1
        packets: in 0 out 0, bytes: in 0 out 0
        group_id: 3
        group_name: rsso-group-1
----- 1 listed, 0 filtered ------
```

## Exchange Server connector

FortiGate can collect additional information about authenticated users from corporate Microsoft Exchange Servers. After a user logs in, the additional information can be viewed in various parts of the GUI.

The Exchange connector must be mapped to the LDAP server that is used for authentication.

The following attributes are retrieved:

USER_INFO_FULL_NAME USER_INFO_COMPANY USER_INFO_CITY USER_INFO_FIRST_NAME USER_INFO_DEPARTMENT USER_INFO_STATE USER_INFO_LAST_NAME USER_INFO_GROUP USER_INFO_POSTAL_CODE USER_INFO_LOGON_NAME USER_INFO_TITLE USER_INFO_COUNTRY USER_INFO_TELEPHONE USER_INFO_MANAGER USER_INFO_ACCOUNT_EXPIRES USER_INFO_EMAIL USER_INFO_STREET USER_INFO_USER_PHOTO USER_INFO_POST_OFFICE_BOX

<!-- page 5296 -->

Kerberos Key Distribution Center (KDC) automatic discovery is enabled by default. The FortiGate must be able to use DNS to resolve the KDC IP addresses, otherwise the FortiGate will be unable to retrieve additional user information from the Exchange Server.

KDC automatic discovery can be disabled, and one or more internal IP addresses that the FortiGate can reach can be configured for KDC.

The Override server IP address is enabled when the IP address of the Exchange server cannot be resolved by DNS and must be entered manually.

**To configure an Exchange connector in the GUI:**

**1.** Go to *Security Fabric > External Connectors* and click *Create New*. **2.** In the *Endpoint/Identity* section, click *Exchange Server*. **3.** Set *Name* to *exchange140*. **4.** Set *Exchange account* to *Administrator@W2K8-SERV1.FORTINET-FSSO.COM*. *Administrator* is the username, *W2K8-SERV1* is the exchange server name, and *FORTINET-FSSO.COM* is the domain name. **5.** Set *Password* to the password. **6.** Enable *Override server IP address* and set it to *10.1.100.140*. **7.** Ensure that *Auto-discover KDC* is enabled.

If *Auto-discover KDC* is disabled, one or more KDC IP addresses can be manually entered. **8.** Click *OK*.

**To link the connector to the LDAP server in the GUI:**

**1.** Go to *User & Authentication > LDAP Servers*. **2.** Edit an existing LDAP server, or click *Create New* to create a new one. **3.** Enable *Exchange server*, and select the connector from the list. **4.** Configure the remaining settings as required.

<!-- page 5297 -->

**5.** Click *OK*.

**To configure an Exchange connector with automatic KDC discovery in the CLI:**

```
config user exchange
    edit "exchange140"
        set server-name "W2K8-SERV1"
        set domain-name "FORTINET-FSSO.COM"
        set username "Administrator"
        set password **********
        set ip 10.1.100.140
        set auto-discover-kdc enable
    next
end
```

**To link the connector to the LDAP server in the CLI:**

```
config user ldap
    edit "openldap"
        set server "172.18.60.213"
        set cnid "cn"
        set dn "dc=fortinet-fsso,dc=com"
        set type regular
        set username "cn=Manager,dc=fortinet-fsso,dc=com"
        set password **********
        set group-member-check group-object
        set group-object-filter "(&(objectclass=groupofnames)(member=*))"
        set member-attr "member"
        set user-info-exchange-server "exchange140"
    next
end
```

### Verification

**To verify that KDC auto-discovery is working:**

```
# diagnose wad debug enable category all
# diagnose wad debug enable level verbose
# diagnose debug enable
# diagnose wad user exchange test-auto-discover
wad_diag_session_acceptor(3115): diag socket 20 accepted.
__wad_fmem_open(557): fmem=0x12490bd8, fmem_name='cmem 9188 bucket', elm_sz=9188, block_sz=73728,
overhead=0, type=advanced
Starting auto-discover test for all configured user-exchanges.
[NOTE]: If any errors are returned, try manually configuring IPs for the reported errors.
wad_rpc_nspi_test_autodiscover_kdc(1835): Starting DNS SRV request for srv(0x7f938e052050) query(_
kerberos._udp.FORTINET-FSSO.COM)
wad_dns_send_srv_query(705): 1:0: sending DNS SRV request for remote peer _kerberos._udp.FORTINET-
FSSO.COM id=0
1: DNS response received for remote host _kerberos._udp.FORTINET-FSSO.COM req-id=0
wad_dns_parse_srv_resp(409): _kerberos._udp.FORTINET-FSSO.COM: resp_type(SUCCESS)
  srv[0]: name(w2k12-serv1.fortinet-fsso.com) port(88) priority(0) weight(100)
    addr[0]: 10.1.100.131
    addr[1]: 10.6.30.131
    addr[2]: 172.16.200.131
    addr[3]: 2003::131
    addr[4]: 2001::131
  srv[1]: name(fsso-core-DC.Fortinet-FSSO.COM) port(88) priority(0) weight(100)
    addr[0]: 10.6.30.16
    addr[1]: 172.16.200.16
  srv[2]: name(w2k12-serv1.Fortinet-FSSO.COM) port(88) priority(0) weight(100)
    addr[0]: 10.1.100.131
    addr[1]: 172.16.200.131
    addr[2]: 10.6.30.131
    addr[3]: 2001::131
    addr[4]: 2003::131
wad_rpc_nspi_dns_on_discover_kdc_done(1787): Received response for DNS autodiscover req
(0x7f938dfe8050) query(_kerberos._udp.FORTINET-FSSO.COM) n_rsp(3)
Completed auto-discover test for all configured user-exchanges.
```

<!-- page 5298 -->
**To check the collected information after the user has been authenticated:**

**1.** In the GUI, go to *Dashboard > Assets & Identities*, expand the *Firewall Users* widget, and hover over the user name. **2.** In the CLI, run the following diagnose command:

```
# diagnose wad user info 20 test1
'username' = 'test1'
'sourceip' = '10.1.100.185'
'vdom' = 'root'
'cn' = 'test1'
'givenName' = 'test1'
'sn' = 'test101'
'userPrincipalName' = 'test1@Fortinet-FSSO.COM'
'telephoneNumber' = '604-123456'
'mail' = 'test1@fortinet-fsso.com'
'thumbnailPhoto' = '/tmp/wad/user_info/76665fff62ffffffffffffffffffff75ff68fffffffffa'
'company' = 'Fortinet'
'department' = 'Release QA'
'memberOf' = 'CN=group321,OU=Testing,DC=Fortinet-FSSO,DC=COM'
'memberOf' = 'CN=g1,OU=Testing,DC=Fortinet-FSSO,DC=COM'
'memberOf' = 'CN=group21,OU=Testing,DC=Fortinet-FSSO,DC=COM'
'memberOf' = 'CN=group1,OU=Testing,DC=Fortinet-FSSO,DC=COM'
'manager' = 'CN=test6,OU=Testing,DC=Fortinet-FSSO,DC=COM'
'streetAddress' = 'One Backend Street 1901'
'l' = 'Burnaby'
'st' = 'BC'
'postalCode' = '4711'
'co' = 'Canada'
'accountExpires' = '9223372036854
```

<!-- page 5299 -->
If the results are not as expected, verify what information FortiGate can collect from the Exchanger Server:

```
# diagnose test application wad 2500
# diagnose test application wad 162
```
