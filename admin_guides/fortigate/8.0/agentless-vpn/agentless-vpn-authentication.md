---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Agentless VPN"
title: "Agentless VPN authentication"
pages: [3819, 3912]
---

# Agentless VPN authentication

<!-- page 3819 -->

The following topics provide instructions on configuring Agentless VPN authentication:

<!-- page 3820 -->

- Agentless VPN with LDAP user authentication on page 3820

- Agentless VPN with LDAP user password renew on page 3826

- Agentless VPN with certificate authentication on page 3832

- Agentless VPN with LDAP-integrated certificate authentication on page 3838

- Agentless VPN for remote users with MFA and user sensitivity on page 3845

- Agentless VPN with FortiToken mobile push authentication on page 3853

- Agentless VPN with RADIUS on FortiAuthenticator on page 3859

- Agentless VPN with RADIUS and FortiToken mobile push on FortiAuthenticator on page 3865

- Agentless VPN with RADIUS password renew on FortiAuthenticator on page 3870

- Agentless VPN with RADIUS on Windows NPS on page 3875

- Agentless VPN with multiple RADIUS servers on page 3881

- Agentless VPN with local user password policy on page 3892

- Agentless VPN multi-realm on page 3898

- NAS-IP support per Agentless VPN realm on page 3904

- Agentless VPN with Okta as SAML IdP on page 3906

- Agentless VPN with Microsoft Entra SSO integration on page 3912

## Agentless VPN with LDAP user authentication

This is a sample configuration of Agentless VPN for LDAP users. In this example, the LDAP server is a Windows 2012 AD server. A user *ldu1* is configured on Windows 2012 AD server.

You must have generated and exported a CA certificate from the AD server and then have imported it as an external CA certificate into the FortiGate.

### Sample topology

### Sample configuration

WAN interface is the interface connected to ISP. This example shows static mode. You can also use DHCP or PPPoE mode. The Agentless VPN connection is established over the WAN interface.

<!-- page 3821 -->

**To configure Agentless VPN using the GUI:**

**1.** Configure the interface and firewall address. The port1 interface connects to the internal network: **a.** Go to *Network > Interfaces* and edit the *wan1* interface. **b.** Set *IP/Network Mask* to *172.20.120.123/255.255.255.0*. **c.** Edit *port1* interface and set *IP/Network Mask* to *192.168.1.99/255.255.255.0*. **d.** Click *OK*. **e.** Go to *Policy & Objects > Address* and create an address for internet subnet *192.168.1.0*. **2.** Import CA certificate into FortiGate: **a.** Go to *System > Features Visibility* and ensure *Certificates* is enabled. **b.** Go to *System > Certificates* and select *Import > CA Certificate*. **c.** Select *Local PC* and then select the certificate file. The CA certificate now appears in the list of *External CA Certificates*. In this example, it is called *CA_* *Cert_1*. **d.** If you want, you can use CLI commands to rename the system-generated *CA_Cert_1* to be more descriptive:

```
config vpn certificate ca
    rename CA_Cert_1 to LDAPS-CA
end
```

**3.** Configure the LDAP user: **a.** Go to *User & Authentication > LDAP Servers* and click *Create New*. **b.** Specify *Name* and *Server IP/Name*. **c.** Specify *Common Name Identifier* and *Distinguished Name*. **d.** Set *Bind Type* to *Regular*. **e.** Specify *Username* and *Password*. **f.** Set *Protocol* to *LDAPS*. **g.** Enable *Certificate* and select *LDAPS-CA* from the list. **4.** Configure user group: **a.** Go to *User & Authentication > User Groups* to create a user group. **b.** Enter a *Name*. **c.** In *Remote Groups*, click *Add* to add *ldaps-server*. **5.** Configure Agentless VPN portals. **a.** Go to *VPN > Agentless VPN Portals*, and click *Create New*. **b.** Enter a name, such as *agentless-portal*. **c.** Under *Predefined Bookmarks*, click *Create New*, and enter the following details:

| **Field** | **Value** |
|---|---|
| Name | Windows Server |
| Type | RDP |
| Host | 192.168.1.114 |
| **Field** | **Value** |
| Port | 3389 |
| Single Sign-On | Disable |
| Username | Set the username to log in to Windows Server. |
| Password | Set the password to log in to Windows Server. |
| Port | 3389 |

<!-- page 3822 -->

**d.** Click *OK* to save the predefined bookmark. **e.** Click *OK* to save the portal settings. **f.** Create another Agentless VPN portal and name it *portal-access-disabled*. **g.** Click *OK* to save the portal settings. **h.** Disable Agentless VPN for the newly created portal (that is, *portal-access-disabled*) using CLI:

```
config vpn ssl web portal
    edit "portal-access-disabled"
        set web-mode disable
    next
end
```

**6.** Configure Agentless VPN settings. **a.** Go to *VPN > Agentless VPN Settings*. **b.** Set *Agentless VPN* status to *Enable*. **c.** Set *Listen on Interface(s)* to *wan1*. **d.** Set *Listen on Port* to *10443*. **e.** Choose a certificate for *Server Certificate*. The default is *Fortinet_Factory*. **f.** In *Authentication/Portal Mapping*, select *All Other Users/Groups*, and click *Edit*. **g.** Use *Portal* dropdown to select *portal-access-disabled*. **h.** Click *OK*. **i.** In *Authentication/Portal Mapping*, click *Create New*. **i.** Set *Users/Groups* to *ldaps-server*. **ii.** Set *Portal* to *agentless-portal*. **iii.** Click *OK*. **j.** Click *Apply* to save the Agentless VPN settings. **7.** Configure Agentless VPN firewall policy. **a.** Go to *Policy & Objects > Firewall Policy*, and click *Create New*. **b.** Set *Name* to *Agentless VPN firewall policy*. **c.** Set *Schedule* to *always* and *Action* to *Accept*. **d.** Set *Incoming interface* to *Agentless VPN interface (ssl.root)*. **e.** Choose an *Outgoing Interface*. This example uses *port1*. **f.** Set the *Source* to *all* and *User/group* to *ldaps-group*. **g.** In this example, the *Destination* is the internal, protected subnet *192.168.1.0*. **h.** Set *Service* to *ALL*. **i.** Enable *NAT*.

<!-- page 3823 -->

**j.** Configure any remaining firewall and security options as desired. **k.** Click *OK*.

**To configure Agentless VPN using the CLI:**

**1.** Configure the interface and firewall address:

```
config system interface
    edit "wan1"
        set vdom "root"
        set ip 172.20.120.123 255.255.255.0
    next
end
```

**2.** Configure internal interface and protected subnet, then connect the port1 interface to the internal network:

```
config system interface
    edit "port1"
        set vdom "root"
        set ip 192.168.1.99 255.255.255.0
    next
end
config firewall address
    edit "192.168.1.0"
        set subnet 192.168.1.0 255.255.255.0
    next
end
```

**3.** Import CA certificate into FortiGate: **a.** Go to *System > Features Visibility* and ensure *Certificates* is enabled. **b.** Go to *System > Certificates* and select *Import > CA Certificate*. **c.** Select *Local PC* and then select the certificate file. The CA certificate now appears in the list of *External CA Certificates*. In the example, it is called *CA_* *Cert_1*. **d.** If you want, you can use CLI commands to rename the system-generated *CA_Cert_1* to be more descriptive:

```
config vpn certificate ca
    rename CA_Cert_1 to LDAPS-CA
end
```

**4.** Configure the LDAP server:

```
config user ldap
    edit "ldaps-server"
        set server "172.20.120.161"
        set cnid "cn"
        set dn "cn=Users,dc=qa,dc=fortinet,dc=com"
        set type regular
        set username "CN=Administrator,cn=users,DC=qa,DC=fortinet,DC=com"
        set password **********
        set group-member-check group-object
        set secure ldaps
        set ca-cert "LDAPS-CA"
        set port 636
    next
end
```

<!-- page 3824 -->
**5.** Configure user group:

```
config user group
    edit "ldaps-group"
        set member "ldaps-server"
    next
end
```

**6.** Configure Agentless VPN portal and predefine RDP bookmark for windows server.

```
config vpn ssl web portal
    edit "agentless-portal"
        set web-mode enable
        config bookmark-group
            edit "gui-bookmarks"
                config bookmarks
                    edit "Windows Server"
                        set apptype rdp
                        set host "192.168.1.114"
                        set port 3389
                        set logon-user "your-windows-server-user-name"
                        set logon-password your-windows-server-password
                    next
                end
            next
        end
    next
end
```

**7.** Configure another Agentless VPN portal and disable Agentless VPN on it.

```
config vpn ssl web portal
    edit "portal-access-disabled"
        set web-mode disable
    next
end
```

**8.** Configure Agentless VPN settings:

```
config vpn ssl settings
    set banned-cipher SHA1 SHA256 SHA384
    set servercert "server_certificate"
    set port 1443
    set source-interface "wan1"
    set source-address "all"
    set default-portal "portal-access-disabled"
    config authentication-rule
        edit 1
            set groups "ldaps-group"
            set portal "agentless-portal"
        next
    end
end
```

<!-- page 3825 -->
**9.** Configure one Agentless VPN firewall policy to allow remote user to access the internal network. The policy does not allow traffic initiated from internal network to remote client:

```
config firewall policy
    edit 1
        set name "Agentless VPN firewall policy"
        set srcintf "ssl.root"
        set dstintf "port1"
        set srcaddr "all"
        set dstaddr "192.168.1.0"
        set action accept
        set schedule "always"
        set service "ALL"
        set nat enable
        set groups "ldaps-group"
    next
end
```

**To see the results of Agentless VPN portal access:**

**1.** From a remote device, use a web browser to log into the Agentless VPN portal *http://172.20.120.123:10443*. **2.** Enter the *ldu1* user credentials, then click *Login*. **3.** On FortiGate, go to *Dashboard > Agentless VPN Monitor* to verify the list of Agentless VPN users. If the Agentless VPN Monitor is hidden, click *+* under the *Dashboard*, search for *Agentless VPN Monitor*, and add it to the display. **4.** Go to *Log & Report > System Events*, and use the dropdown to select *VPN Events* to view VPN logs.

**To check the Agentless VPN portal login using the FortiOS CLI:**

```
# get vpn ssl monitor
Agentless VPN Login Users:
 Index
         User
                 Auth Type
                              Timeout
                                         From
                                                       HTTP in/out
                                                                    HTTPS in/out
 0
         ldu1
                 1(1)
                              229
                                         10.1.100.254
                                                       0/0
                                                                    0/0
Agentless VPN sessions:
 Index
         User
                 Source IP
                                Duration
                                                I/O Bytes
                                                               Tunnel/Dest IP
```

<!-- page 3826 -->
## Agentless VPN with LDAP user password renew

This is a sample configuration of Agentless VPN for LDAP users with *Force Password Change on next logon*. In this example, the LDAP server is a Windows 2012 AD server. A user *ldu1* is configured on Windows 2012 AD server with *Force password change on next logon*.

The LDAP renewal method is designed to replace (reset) the user password, meaning that the Active Directory password policy will not be enforced. For example, users can reuse the same password or use old ones.

You must have generated and exported a CA certificate from the AD server and then have imported it as an external CA certificate into the FortiGate.

### Sample topology

### Sample configuration

WAN interface is the interface connected to ISP. This example shows static mode. You can also use DHCP or PPPoE mode. The Agentless VPN connection is established over the WAN interface.

**To configure Agentless VPN using the GUI:**

**1.** Configure the interface and firewall address. The port1 interface connects to the internal network. **a.** Go to *Network > Interfaces* and edit the *wan1* interface. **b.** Set *IP/Network Mask* to *172.20.120.123/255.255.255.0*. **c.** Edit *port1* interface and set *IP/Network Mask* to *192.168.1.99/255.255.255.0*. **d.** Click *OK*. **e.** Go to *Policy & Objects > Address* and create an address for internet subnet *192.168.1.0*. **2.** Import CA certificate into FortiGate: **a.** Go to *System > Features Visibility* and ensure *Certificates* is enabled. **b.** Go to *System > Certificates* and select *Import > CA Certificate*. **c.** Select *Local PC* and then select the certificate file. The CA certificate now appears in the list of *External CA Certificates*. In this example, it is called *CA_* *Cert_1*.

<!-- page 3827 -->

**d.** If you want, you can use CLI commands to rename the system-generated *CA_Cert_1* to be more descriptive:

```
config vpn certificate ca
    rename CA_Cert_1 to LDAPS-CA
end
```

**3.** Configure the LDAP user:

The LDAP user must either be an administrator, or have the proper permissions delegated to it, to be able to change passwords of other registered users on the LDAP server.

**a.** Go to *User & Authentication > LDAP Servers* and click *Create New*. **b.** Specify *Name* and *Server IP/Name*. **c.** Specify *Common Name Identifier* and *Distinguished Name*. **d.** Set *Bind Type* to *Regular*. **e.** Specify *Username* and *Password*. **f.** Set *Protocol* to *LDAPS*. **g.** Enable *Certificate* and select *LDAPS-CA* from the list. **h.** To enable the `password-renew` option, use these CLI commands.

```
config user ldap
    edit "ldaps-server"
        set password-expiry-warning enable
        set password-renewal enable
    next
end
```

**4.** Configure user group: **a.** Go to *User & Authentication > User Groups* to create a user group. **b.** Enter a *Name*. **c.** In *Remote Groups*, click *Add* to add *ldaps-server*. **5.** Configure Agentless VPN portals. **a.** Go to *VPN > Agentless VPN Portals*, and click *Create New*. **b.** Enter a name, such as *agentless-portal*. **c.** Under *Predefined Bookmarks*, click *Create New*, and enter the following details:

| **Field** | **Value** |
|---|---|
| Name | Windows Server |
| Type | RDP |
| Host | 192.168.1.114 |
| Port | 3389 |
| Single Sign-On | Disable |
| Username | Set the username to log in to Windows Server. |
| **Field** | **Value** |
| Password | Set the password to log in to Windows Server. |
| Port | 3389 |

<!-- page 3828 -->

**d.** Click *OK* to save the predefined bookmark. **e.** Click *OK* to save the portal settings. **f.** Create another Agentless VPN portal and name it *portal-access-disabled*. **g.** Click *OK* to save the portal settings. **h.** Disable Agentless VPN for the newly created portal (that is, *portal-access-disabled*) using CLI:

```
config vpn ssl web portal
    edit "portal-access-disabled"
        set web-mode disable
    next
end
```

**6.** Configure Agentless VPN settings. **a.** Go to *VPN > Agentless VPN Settings*. **b.** Set *Agentless VPN* status to *Enable*. **c.** Set *Listen on Interface(s)* to *wan1*. **d.** Set *Listen on Port* to *10443*. **e.** Choose a certificate for *Server Certificate*. The default is *Fortinet_Factory*. **f.** In *Authentication/Portal Mapping*, select *All Other Users/Groups*, and click *Edit*. **g.** Use *Portal* dropdown to select *portal-access-disabled*. **h.** Click *OK*. **i.** In *Authentication/Portal Mapping*, click *Create New*. **i.** Set *Users/Groups* to *ldaps-group*. **ii.** Set *Portal* to *agentless-portal*. **iii.** Click *OK*. **j.** Click *Apply* to save the Agentless VPN settings. **7.** Configure Agentless VPN firewall policy: **a.** Go to *Policy & Objects > Firewall Policy*, and click *Create New*. **b.** Set *Name* to *Agentless VPN firewall policy*. **c.** Set *Schedule* to *always* and *Action* to *Accept*. **d.** Set *Incoming interface* to *Agentless VPN interface (ssl.root)*. **e.** Choose an *Outgoing Interface*. This example uses *port1*. **f.** Set the *Source* to *all* and *User/group* to *ldaps-group*. **g.** Set *Destination Address*. In this example, the destination is the internal, protected subnet *192.168.1.0*. **h.** Set *Service* to *ALL*. **i.** Click *OK*.

<!-- page 3829 -->

**To configure Agentless VPN using the CLI:**

**1.** Configure the interface and firewall address:

```
config system interface
    edit "wan1"
        set vdom "root"
        set ip 172.20.120.123 255.255.255.0
    next
end
```

**2.** Configure internal interface and protected subnet, then connect the port1 interface to the internal network:

```
config system interface
    edit "port1"
        set vdom "root"
        set ip 192.168.1.99 255.255.255.0
    next
end
config firewall address
    edit "192.168.1.0"
        set subnet 192.168.1.0 255.255.255.0
    next
end
```

**3.** Import CA certificate into FortiGate: **a.** Go to *System > Features Visibility* and ensure *Certificates* is enabled. **b.** Go to *System > Certificates* and select *Import > CA Certificate*. **c.** Select *Local PC* and then select the certificate file. The CA certificate now appears in the list of *External CA Certificates*. In the example, it is called *CA_* *Cert_1*. **d.** If you want, you can use CLI commands to rename the system-generated *CA_Cert_1* to be more descriptive:

```
config vpn certificate ca
    rename CA_Cert_1 to LDAPS-CA
end
```

**4.** Configure the LDAP server:

The LDAP user must either be an administrator, or have the proper permissions delegated to it, to be able to change passwords of other registered users on the LDAP server.

```
config user ldap
    edit "ldaps-server"
        set server "172.20.120.161"
        set cnid "cn"
        set dn "cn=Users,dc=qa,dc=fortinet,dc=com"
        set type regular
        set username "CN=Administrator,cn=users,DC=qa,DC=fortinet,DC=com"
        set password **********
        set group-member-check group-object
        set secure ldaps
        set ca-cert "LDAPS-CA"
        set port 636
        set password-expiry-warning enable
        set password-renewal enable
    next
end
```

<!-- page 3830 -->
**5.** Configure user group:

```
config user group
    edit "ldaps-group"
        set member "ldaps-server"
    next
end
```

**6.** Configure Agentless VPN portal and predefine RDP bookmark for windows server.

```
config vpn ssl web portal
    edit "agentless-portal"
        set web-mode enable
        config bookmark-group
            edit "gui-bookmarks"
                config bookmarks
                    edit "Windows Server"
                        set apptype rdp
                        set host "192.168.1.114"
                        set port 3389
                        set logon-user "your-windows-server-user-name"
                        set logon-password your-windows-server-password
                    next
                end
            next
        end
    next
end
```

**7.** Configure another Agentless VPN portal and disable Agentless VPN on it.

```
config vpn ssl web portal
    edit "portal-access-disabled"
        set web-mode disable
    next
end
```

**8.** Configure Agentless VPN settings:

```
config vpn ssl settings
    set servercert "server_certificate"
    set source-interface "wan1"
    set source-address "all"
    set default-portal "portal-access-disable"
    config authentication-rule
        edit 1
            set groups "ldaps-group"
            set portal "agentless-portal"
        next
    end
end
```

<!-- page 3831 -->
**9.** Configure one Agentless VPN firewall policy to allow remote user to access the internal network. This policy does not allow traffic initiated from internal network to remote client.

```
config firewall policy
    edit 1
        set name "Agentless VPN firewall policy"
        set srcintf "ssl.root"
        set dstintf "port1"
        set srcaddr "all"
        set dstaddr "192.168.1.0"
        set action accept
        set schedule "always"
        set service "ALL"
        set nat enable
        set groups "ldaps-group"
    next
end
```

**To see the results of web portal:**

**1.** From a remote device, use a web browser to log into the Agentless VPN web portal *http://172.20.120.123:10443*. **2.** Log in using the *ldu1* credentials. Use a user that is configured on FortiAuthenticator with *Force password change on next logon*. **3.** Click *Login*. You are prompted to enter a new password. The prompt will timeout after 90 seconds. **4.** On FortiGate, go to *Dashboard > Agentless VPN Monitor* to verify the list of Agentless VPN users. If the Agentless VPN Monitor is hidden, click *+* under the *Dashboard*, search for *Agentless VPN Monitor*, and add it to the display. **5.** Go to *Log & Report > System Events*, and use the dropdown to select *VPN Events* to view VPN logs.

**To check the web portal login using the FortiOS CLI:**

```
# get vpn ssl monitor
Agentless VPN Login Users:
 Index
         User
                 Auth Type
                              Timeout
                                         From
                                                       HTTP in/out
                                                                    HTTPS in/out
 0
         ldu1
                 1(1)
                              229
                                         10.1.100.254
                                                       0/0
                                                                    0/0
Agentless VPN sessions:
 Index
         User
                 Source IP
                                Duration
                                                I/O Bytes
                                                               Tunnel/Dest IP
```

<!-- page 3832 -->
## Agentless VPN with certificate authentication

This is an example configuration of Agentless VPN that requires users to authenticate using a client certificate. The client certificate is issued by the company Certificate Authority (CA). Each user is issued a certificate with their username in the subject.

There are two ways to configure certificate authentication:

**1.** Using PKI users **2.** Configuring Agentless VPN settings to require a client certificate

In this example, the server and client certificates are signed by the same Certificate Authority (CA).

Self-signed certificates are provided by default to simplify initial installation and testing. It is **HIGHLY** recommended that you acquire a signed certificate for your installation. Continuing to use these certificates can result in your connection being compromised, allowing attackers to steal your information, such as credit card details. For more information, please review the Use a non-factory SSL certificate for the Agentless VPN portal on page 3815 and learn how to Procuring and importing a signed SSL certificate on page 4459.

### Using PKI users

When using PKI users, the FortiGate authenticates the user based on there identity in the subject or the common name on the certificate. The certificate must be signed by a CA that is known by the FortiGate, either through the default CA certificates or through importing a CA certificate.

The user can either match a static subject or common name defined in the PKI user settings, or match an LDAP user in the LDAP server defined in the PKI user settings. Multi-factor authentication can also be enabled with the password as the second factor.

### Configuring Agentless VPN settings to require a client certificate

Using this method, the user is authenticated based on their regular username and password, but Agentless VPN will still require an additional certificate check. The client certificate only needs to be signed by a known CA in order to pass authentication.

This method can be configured by enabling *Require Client Certificate* (`reqclientcert`) in the Agentless VPN settings.

<!-- page 3833 -->

### Configuration

In the following example, Agentless VPN users are authenticated using the first method. A PKI user is configured with multi-factor authentication

Pre-requisites:

- The CA has already issued a client certificate to the user.

- The CA has issued a server certificate for the FortiGate’s Agentless VPN portal.

- The CA certificate is available to be imported on the FortiGate.

**To configure Agentless VPN in the GUI:**

**1.** Install the server certificate. The server certificate allows the clients to authenticate the server and to encrypt the Agentless VPN traffic. **a.** Go to *System > Feature Visibility* and ensure *Certificates* is enabled. **b.** Go to *System > Certificates* and select *Import > Local Certificate*.

- Set *Type* to *Certificate*.

- Choose the *Certificate file* and the *Key file* for your certificate, and enter the *Password*.

- If required, you can change the *Certificate Name*. The server certificate now appears in the list of *Certificates*. **2.** Install the CA certificate. The CA certificate is the certificate that signed both the server certificate and the user certificate. In this example, it is used to authenticate Agentless VPN users. **a.** Go to *System > Certificates* and select *Import > CA Certificate*. **b.** Select *Local PC* and then select the certificate file. The CA certificate now appears in the list of *External CA Certificates*. In this example, it is called *CA_Cert_1*. **3.** Configure PKI users and a user group. To use certificate authentication, use the CLI to create PKI users.

```
config user peer
    edit pki01
        set ca CA_Cert_1
        set subject "CN=User01"
    next
end
```

Ensure that the subject matches the name of the user certificate. In this example, *User01*. **4.** After you have create a PKI user, a new menu is added to the GUI: **a.** Go to *User & Authentication > PKI* to see the new user. **b.** Edit the user account. **c.** Enable *Two-factor authentication* and set a password for the account. **d.** Go to *User & Authentication > User Groups* and create a group called *agentlessvpngroup*. **e.** Add the PKI user *pki01* to the group. **5.** Configure Agentless VPN portals. **a.** Go to *VPN > Agentless VPN Portals*, and click *Create New*. **b.** Enter a name, such as *agentless-portal*.

<!-- page 3834 -->

**c.** Under *Predefined Bookmarks*, click *Create New*, and enter the following details:

| **Field** | **Value** |
|---|---|
| Name | Windows Server |
| Type | RDP |
| Host | 192.168.1.114 |
| Port | 3389 |
| Single Sign-On | Disable |
| Username | Set the username to log in to Windows Server. |
| Password | Set the password to log in to Windows Server. |
| Port | 3389 |

**d.** Click *OK* to save the predefined bookmark. **e.** Click *OK* to save the portal settings. **f.** Create another Agentless VPN portal and name it *portal-access-disabled*. **g.** Click *OK* to save the portal settings. **h.** Disable Agentless VPN for the newly created portal (that is, *portal-access-disabled*) using CLI:

```
config vpn ssl web portal
    edit "portal-access-disabled"
        set web-mode disable
    next
end
```

**6.** Configure Agentless VPN settings. **a.** Go to *VPN > Agentless VPN Settings* and enable Agentless VPN. **b.** Set the *Listen on Interface(s)* to *wan1*. **c.** Set *Listen on Port* to *10443*. **d.** Set *Server Certificate* to the local certificate that was imported. **e.** Enable *Require Client Certificate*. **f.** Under *Authentication/Portal Mapping*, set select *All Other Users/Groups*, and click *Edit*. **g.** Use *Portal* dropdown to select *portal-access-disabled*. **h.** Click *OK*. **i.** In *Authentication/Portal Mapping*, click *Create New*. **i.** Set *Users/Groups* to *agentlessvpngroup*. **ii.** Set *Portal* to *agentless-portal*. **iii.** Click *OK*. **j.** Click *Apply* to save the Agentless VPN settings. **7.** Configure Agentless VPN firewall policy. **a.** Go to *Policy & Objects > Firewall Policy*, and click *Create New*. **b.** Set *Name* to *Agentless VPN firewall policy*. **c.** Set *Schedule* to *always* and *Action* to *Accept*. **d.** Set *Incoming interface* to *Agentless VPN interface (ssl.root)*.

<!-- page 3835 -->

**e.** Choose an *Outgoing Interface*. This example uses *port1*. **f.** Set the *Source* to *all* and *User/group* to *agentlessvpngroup*. **g.** In this example, the *Destination* is the internal, protected subnet *192.168.1.0*. **h.** Set *Service* to *ALL*. **i.** Click *OK*.

**To configure Agentless VPN in the CLI:**

**1.** Configure the protected subnet:

```
config firewall address
    edit "192.168.1.0"
        set subnet 192.168.1.0 255.255.255.0
    next
end
```

**2.** Install the server certificate: The server certificate allows the clients to authenticate the server and to encrypt the Agentless VPN traffic. While it is easier to install the server certificate in the GUI, the CLI can be used to import a p12 certificate from a TFTP server. To import a p12 certificate, put the certificate *server_certificate.p12* on your TFTP server, then run following command on the FortiGate:

```
execute vpn certificate local import tftp server_certificate.p12 <your tftp_server> p12 <your
password for PKCS12 file>
```

To check that the server certificate is installed:

```
show vpn certificate local server_certificate
```

**3.** Install the CA certificate: The CA certificate is the certificate that signed both the server certificate and the user certificate. In this example, it is used to authenticate Agentless VPN users. While it is easier to install the CA certificate from GUI, the CLI can be used to import a CA certificates from a TFTP server. To import a CA certificate, put the CA certificate on your TFTP server, then run following command on the FortiGate:

```
execute vpn certificate ca import tftp <your CA certificate name> <your tftp server>
```

To check that a new CA certificate is installed:

```
show vpn certificate ca
```

**4.** Configure PKI users and a user group:

```
config user peer
    edit pki01
        set ca CA_Cert_1
        set subject "CN=User01"
        set two-factor enable
        set passwd **********
    next
end
config user group
    edit "agentlessvpngroup"
        set member "pki01"
    next
end
```

<!-- page 3836 -->
**5.** Configure Agentless VPN portal and predefine RDP bookmark for windows server.

```
config vpn ssl web portal
    edit "agentless-portal"
        set web-mode enable
        config bookmark-group
            edit "gui-bookmarks"
                config bookmarks
                    edit "Windows Server"
                        set apptype rdp
                        set host "192.168.1.114"
                        set port 3389
                        set logon-user "your-windows-server-user-name"
                        set logon-password your-windows-server-password
                    next
                end
            next
        end
    next
end
```

**6.** Configure another Agentless VPN portal and disable Agentless VPN on it.

```
config vpn ssl web portal
    edit "portal-access-disabled"
        set web-mode disable
    next
end
```

**7.** Configure Agentless VPN settings:

```
config vpn ssl settings
    set reqclientcert enable
    set banned-cipher SHA1 SHA256 SHA384
    set servercert "server_certificate"
    set source-interface "wan1"
    set source-address "all"
    set default-portal "portal-access-disabled"
    config authentication-rule
        edit 1
            set groups "agentlessvpngroup"
            set portal "agentless-portal"
        next
    end
end
```

<!-- page 3837 -->
**8.** Configure one Agentless VPN firewall policy to allow remote user to access the internal network. This policy does not allow traffic initiated from internal network to remote client.

```
config firewall policy
    edit 1
        set name "Agentless VPN firewall policy"
        set srcintf "ssl.root"
        set dstintf "port1"
        set srcaddr "all"
        set dstaddr "192.168.1.0"
        set action accept
        set schedule "always"
        set service "ALL"
        set nat enable
        set groups "agentlessvpngroup"
    next
end
```

### Installation

To use the user certificate, you must first install it on the user’s PC. When the user tries to authenticate, the user certificate is checked against the CA certificate to verify that they match.

Every user should have a unique user certificate. This allows you to distinguish each user and revoke a specific user’s certificate, such as if a user no longer has VPN access.

**To install the user certificate on Windows 7, 8, and 10:**

**1.** Double-click the certificate file to open the *Import Wizard*. **2.** Use the *Import Wizard* to import the certificate into the *Personal store* of the current user.

**To install the user certificate on Mac OS X:**

**1.** Open the certificate file, to open *Keychain Access*. **2.** Double-click the certificate. **3.** Expand *Trust* and select *Always Trust*.

**To see the results of Agentless VPN web portal:**

**1.** In a web browser, log into the portal *http://172.20.120.123:10443*. A message requests a certificate for authentication. **2.** Select the user certificate. **3.** Enter your user credentials. If the certificate is correct, you can connect to the Agentless VPN web portal.

<!-- page 3838 -->

**To check the Agentless VPN connection using the GUI:**

**1.** On FortiGate, go to *Dashboard > Agentless VPN Monitor* to verify the list of Agentless VPN users. If the Agentless VPN Monitor is hidden, click *+* under the *Dashboard*, search for *Agentless VPN Monitor*, and add it to the display. **2.** Go to *Log & Report > System Events*, and use the dropdown to select *VPN Events* to view VPN logs.

**To check the Agentless VPN connection using the CLI:**

```
get vpn ssl monitor
Agentless VPN Login Users:
 Index
         User
                 Auth Type
                                Timeout
                                                From
                                                        HTTP in/out
                                                                       HTTPS in/out
 0
         pki01,cn=User01
                                  1(1)
                                                 229
                                                         10.1.100.254
                                                                        0/0
                                                                                0/0
 1
         pki01,cn=User01
                                  1(1)
                                                 291
                                                         10.1.100.254
                                                                        0/0
                                                                                0/0
Agentless VPN sessions:
 Index
         User
                 Source IP
                                Duration
                                                I/O Bytes
                                                               Tunnel/Dest IP
 0
         pki01,cn=User01
                                  10.1.100.254
                                                 9
                                                         22099/43228
                                                                        10.212.134.200
```

## Agentless VPN with LDAP-integrated certificate authentication

This is a sample configuration of Agentless VPN that requires users to authenticate using a certificate with LDAP `UserPrincipalName` checking.

This sample uses Windows 2012R2 Active Directory acting as both the user certificate issuer, the certificate authority, and the LDAP server.

When configuring an LDAP connection to an Active Directory server, an administrator must provide Active Directory user credentials.

- To secure this connection, use LDAPS on both the Active Directory server and FortiGate. See Configuring an LDAP server on page 3949 and Configuring client certificate authentication on the LDAP server on page 3964.

- Apply the principle of least privilege. For the LDAP regular bind operation, do not use credentials that provide full administrative access to the Windows server when using credentials. See Configuring least privileges for LDAP admin account authentication in Active Directory on page 3957.

<!-- page 3839 -->

### Sample topology

### Sample configuration

WAN interface is the interface connected to ISP. This example shows static mode. You can also use DHCP or PPPoE mode. The Agentless VPN connection is established over the WAN interface.

In this sample, the *User Principal Name* is included in the subject name of the issued certificate. This is the user field we use to search LDAP in the connection attempt.

To use the user certificate, you must first install it on the user’s PC. When the user tries to authenticate, the user certificate is checked against the CA certificate to verify that they match.

Every user should have a unique user certificate. This allows you to distinguish each user and revoke a specific user’s certificate, such as if a user no longer has VPN access.

**To install the server certificate:**

The server certificate is used for authentication and for encrypting Agentless VPN traffic.

**1.** Go to *System > Feature Visibility* and ensure *Certificates* is enabled. **2.** Go to *System > Certificates* and select *Import > Local Certificate*. **3.** Set *Type* to *Certificate*. **4.** Choose the *Certificate file* and the *Key file* for your certificate, and enter the *Password*. **5.** If required, change the *Certificate Name*. The server certificate now appears in the list of *Certificates*.

**To install the CA certificate:**

The CA certificate is the certificate that signed both the server certificate and the user certificate. In this example, it is used to authenticate Agentless VPN users.

**1.** Go to *System > Certificates* and select *Import > CA Certificate*. **2.** Select *Local PC* and then select the certificate file. The CA certificate now appears in the list of *External CA Certificates*. In this example, it is called *CA_Cert_1*.

<!-- page 3840 -->

**To configure Agentless VPN using the GUI:**

**1.** Configure the interface and firewall address. The port1 interface connects to the internal network. **a.** Go to *Network > Interfaces* and edit the *wan1* interface. **b.** Set *IP/Network Mask* to *172.20.120.123/255.255.255.0*. **c.** Edit *port1* interface and set *IP/Network Mask* to *192.168.1.99/255.255.255.0*. **d.** Click *OK*. **e.** Go to *Policy & Objects > Address* and create an address for internet subnet *192.168.1.0*. **2.** Configure the LDAP server: **a.** Go to *User & Authentication > LDAP Servers* and click *Create New*. **b.** Specify *Name* and *Server IP/Name*. **c.** Set *Distinguished Name* to *dc=fortinet-fsso,dc=com*. **d.** Set *Bind Type* to *Regular*. **e.** Set *Username* to *cn=admin,ou=testing,dc=fortinet-fsso,dc=com*. **f.** Set *Password*. **g.** Click *OK*. **3.** Configure PKI users and a user group: To use certificate authentication, use the CLI to create PKI users.

```
config user peer
    edit user1
        set ca CA_Cert_1
        set mfa-server "ldap-AD"
        set mfa-mode subject-identity
    next
end
```

When you have create a PKI user, a new menu is added to the GUI: **a.** Go to *User & Authentication > PKI* to see the new user. **b.** Go to *User & Authentication > User > User Groups* and create a group *agentlessvpn-group*. **c.** Add the PKI peer object you created as a local member of the group. **d.** Add a remote group on the LDAP server and select the group of interest. You need these users to be members using the LDAP browser window. **4.** Configure Agentless VPN portals. **a.** Go to *VPN > Agentless VPN Portals*, and click *Create New*. **b.** Enter a name, such as *agentless-portal*. **c.** Under *Predefined Bookmarks*, click *Create New*, and enter the following details:

| **Field** | **Value** |
|---|---|
| Name | Windows Server |
| Type | RDP |
| Host | 192.168.1.114 |
| Port | 3389 |
| **Field** | **Value** |
| Single Sign-On | Disable |
| Username | Set the username to log in to Windows Server. |
| Password | Set the password to log in to Windows Server. |
| Port | 3389 |

<!-- page 3841 -->

**d.** Click *OK* to save the predefined bookmark. **e.** Click *OK* to save the portal settings. **f.** Create another Agentless VPN portal and name it *portal-access-disabled*. **g.** Click *OK* to save the portal settings. **h.** Disable Agentless VPN for the newly created portal (that is, *portal-access-disabled*) using CLI:

```
config vpn ssl web portal
    edit "portal-access-disabled"
        set web-mode disable
    next
end
```

**5.** Configure Agentless VPN settings: **a.** Go to *VPN > Agentless VPN Settings*. **b.** Select the *Listen on Interface(s)*, in this example, *wan1*. **c.** Set *Listen on Port* to *10443*. **d.** Set *Server Certificate* to the authentication certificate. **i.** In *Authentication/Portal Mapping*, select *All Other Users/Groups*, and click *Edit*. **ii.** Use *Portal* dropdown to select *portal-access-disabled*. **iii.** Click *OK*. **e.** In *Authentication/Portal Mapping*, click *Create New*. **i.** Set *Users/Groups* to *agentlessvpn-group*. **ii.** Set *Portal* to *agentless-portal*. **iii.** Click *OK*. **f.** Click *Apply* to save the Agentless VPN settings. **6.** Configure Agentless VPN firewall policy. **a.** Go to *Policy & Objects > Firewall Policy*, and click *Create New*. **b.** Set *Name* to *Agentless VPN firewall policy*. **c.** Set *Schedule* to *always* and *Action* to *Accept*. **d.** Set *Incoming interface* to *Agentless VPN interface (ssl.root)*. **e.** Choose an *Outgoing Interface*. This example uses *port1*. **f.** Set the *Source* to *all* and *User/group* to *agentlessvpngroup*. **g.** In this example, the *Destination* is the internal, protected subnet *192.168.1.0*. **h.** Set *Service* to *ALL*. **i.** Click *OK*.

<!-- page 3842 -->

**To configure Agentless VPN using the CLI:**

**1.** Configure the interface and firewall address:

```
config system interface
    edit "wan1"
        set vdom "root"
        set ip 172.20.120.123 255.255.255.0
    next
end
```

**2.** Configure internal interface and protected subnet, then connect the port1 interface to the internal network:

```
config system interface
    edit "port1"
        set vdom "root"
        set ip 192.168.1.99 255.255.255.0
    next
end
config firewall address
    edit "192.168.1.0"
        set subnet 192.168.1.0 255.255.255.0
    next
end
```

**3.** Configure the LDAP server:

```
config user ldap
    edit "ldap-AD"
        set server "172.18.60.206"
        set cnid "cn"
        set dn "dc=fortinet-fsso,dc=com"
        set type regular
        set username "cn=admin,ou=testing,dc=fortinet-fsso,dc=com"
        set password ldap-server-password
    next
end
```

**4.** Configure PKI users and a user group:

```
config user peer
    edit user1
        set ca CA_Cert_1
        set mfa-server "ldap-AD"
        set mfa-mode subject-identity
    next
end
config user group
    edit "agentlessvpn-group"
        set member "ldap-AD" "user1"
        config match
            edit 1
                set server-name "ldap-AD"
                set group-name "CN=group3,OU=Testing,DC=Fortinet-FSSO,DC=COM"
            next
        end
    next
end
```

<!-- page 3843 -->
**5.** Configure Agentless VPN portal and predefine RDP bookmark for windows server.

```
config vpn ssl web portal
    edit "agentless-portal"
        set web-mode enable
        config bookmark-group
            edit "gui-bookmarks"
                config bookmarks
                    edit "Windows Server"
                        set apptype rdp
                        set host "192.168.1.114"
                        set port 3389
                        set logon-user "your-windows-server-user-name"
                        set logon-password your-windows-server-password
                    next
                end
            next
        end
    next
end
```

**6.** Configure another Agentless VPN portal and disable Agentless VPN on it.

```
config vpn ssl web portal
    edit "portal-access-disabled"
        set web-mode disable
    next
end
```

**7.** Configure Agentless VPN settings:

```
config vpn ssl settings
    set servercert "server_certificate"
    set source-interface "wan1"
    set source-address "all"
    set default-portal "agentless-portal"
    config authentication-rule
        edit 1
            set groups "agentlessvpn-group"
            set portal "agentless-portal"
        next
    end
end
```

<!-- page 3844 -->
**8.** Configure one Agentless VPN firewall policy to allow remote user to access the internal network. This policy does not allow traffic initiated from internal network to remote client.

```
config firewall policy
    edit 1
        set name "Agentless VPN firewall policy"
        set srcintf "ssl.root"
        set dstintf "port1"
        set srcaddr "all"
        set dstaddr "192.168.1.0"
        set action accept
        set schedule "always"
        set service "ALL"
        set nat enable
        set groups "agentlessvpngroup"
    next
end
```

**To see the results of Agentless VPN portal:**

**1.** In a web browser, log into the portal *http://172.20.120.123:10443*. A message requests a certificate for authentication. **2.** Select the user certificate. It does not require username and password. You can connect to the Agentless VPN web portal.

**To check the Agentless VPN connection using the GUI:**

**1.** On FortiGate, go to *Dashboard > Agentless VPN Monitor* to verify the list of Agentless VPN users. If the Agentless VPN Monitor is hidden, click *+* under the *Dashboard*, search for *Agentless VPN Monitor*, and add it to the display. **2.** Go to *Log & Report > System Events*, and use the dropdown to select *VPN Events* to view VPN logs.

**To check the Agentless VPN connection using the CLI:**

```
get vpn ssl monitor
Agentless VPN Login Users:
 Index
         User
                 Auth Type
                                Timeout
                                                From
                                                        HTTP in/out
                                                                       HTTPS in/out
 0
         test3
                        1(1)
                                        229
                                                10.1.100.254
                                                              0/0
                                                                      0/0
Agentless VPN sessions:
 Index
         User
                 Source IP
                                Duration
                                                I/O Bytes
                                                               Tunnel/Dest IP
```

**To check the real-time authentication debug logs using the CLI:**

Below is a sample output of `diagnose debug application fnbamd -1` while the user connects. This is a shortened output sample of a few locations to show the important parts. This sample shows lookups to find the group memberships (three groups total) of the user and that the correct group being found results in a match.

```
[1148] fnbamd_ldap_recv-Response len: 16, svr: 172.18.60.206
[829] fnbamd_ldap_parse_response-Got one MESSAGE. ID:4, type:search-result
[864] fnbamd_ldap_parse_response-ret=0
[1386] __fnbamd_ldap_primary_grp_next-Auth accepted
[910] __ldap_rxtx-Change state to 'Done'
[843] __ldap_rxtx-state 23(Done)
[925] fnbamd_ldap_send-sending 7 bytes to 172.18.60.206
[937] fnbamd_ldap_send-Request is sent. ID 5
[753] __ldap_stop-svr 'ldap-AD'
[53] ldap_dn_list_del_all-Del CN=test3,OU=Testing,DC=Fortinet-FSSO,DC=COM
[399] ldap_copy_grp_list-copied CN=group3,OU=Testing,DC=Fortinet-FSSO,DC=COM
[399] ldap_copy_grp_list-copied CN=Domain Users,CN=Users,DC=Fortinet-FSSO,DC=COM
[2088] fnbamd_auth_cert_check-Matching group 'agentlessvpn-group'
[2007] __match_ldap_group-Matching server 'ldap-AD' - 'ldap-AD'
[2015] __match_ldap_group-Matching group 'CN=group3,OU=Testing,DC=Fortinet-FSSO,DC=COM' -
'CN=group3,OU=Testing,DC=Fortinet-FSSO,DC=COM'
[2091] fnbamd_auth_cert_check-Group 'agentlessvpn-group' matched
[2120] fnbamd_auth_cert_result-Result for ldap svr[0] 'ldap-AD' is SUCCESS
[2126] fnbamd_auth_cert_result-matched user 'test3', matched group 'agentlessvpn-group'
```

<!-- page 3845 -->
You can also use `diagnose firewall auth list` to validate that a firewall user entry exists for the Agentless VPN user and is part of the right groups.

## Agentless VPN for remote users with MFA and user sensitivity

By default, remote LDAP and RADIUS user names are case sensitive. When a remote user object is applied to Agentless VPN authentication, the user must type the exact case that is used in the user definition on the FortiGate.

Case sensitivity and accents can be ignored by disabling the `username-sensitivity` CLI command, allowing the remote user object to match any case or accents that the end user types in.

In this example, a remote user is configured with multi-factor authentication (MFA). The user group includes the LDAP user and server and is applied to Agentless VPN authentication and the policy.

### Topology

<!-- page 3846 -->

### Example configuration

**To configure the LDAP server:**

**1.** Generate and export a CA certificate from the AD server . **2.** Import the CA certificate into FortiGate: **a.** Go to *System > Features Visibility* and ensure *Certificates* is enabled. **b.** Go to *System > Certificates* and select *Import > CA Certificate*. **c.** Select *Local PC* and then select the certificate file. The CA certificate now appears in the list of *External CA Certificates*. In this example, it is called *CA_* *Cert_1*. **d.** If you want, you can use CLI commands to rename the system-generated *CA_Cert_1* to be more descriptive:

```
config vpn certificate ca
    rename CA_Cert_1 to LDAPS-CA
end
```

**3.** Configure the LDAP user: **a.** Go to *User & Authentication > LDAP Servers* and click *Create New*. **b.** Configure the following options for this example:

| **Name** | WIN2K16-KLHOME |
|---|---|
| **Server IP/Name** | 192.168.20.6 |
| **Server Port** | 636 |
| **Common Name Identifier** | sAMAccountName |
| **Distinguished Name** | dc=KLHOME,dc=local |
| **Bind Type** | Regular |
| **Username** | KLHOME\\Administrator |
| **Password** | ********* |
| **Protocol** | LDAPS |
| **Certificate** | CA_Cert_1 This is the CA certificate that you imported in step 2. |

<!-- page 3847 -->

**c.** Click *OK*.

**To configure an LDAP user with MFA:**

**1.** Go to *User & Authentication > User Definition* and click *Create New*. **2.** Select *Remote LDAP User*, then click *Next*. **3.** Select the just created LDAP server, then click *Next*.

**4.** Right click to add the selected user, then click *Submit*. **5.** Edit the user that you just created. The username will be pulled from the LDAP server with the same case as it has on the server. **6.** Set the *Email Address* to the address that FortiGate will send the FortiToken to. **7.** Enable *Two-factor Authentication*. **8.** Set *Authentication Type* to *FortiToken*. **9.** Set *Token* to a FortiToken device. See for more information.

**10.** Click *OK*.

<!-- page 3848 -->

**To disable case and accent sensitivity on the remote user:**

This can only be configured in the CLI.

```
config user local
    edit "fgdocs"
        set type ldap
        set two-factor fortitoken
        set fortitoken "FTKMOBxxxxxxxxxx"
        set email-to "fgdocs@fortinet.com"
        set username-sensitivity disable
        set ldap-server "WIN2K16-KLHOME"
    next
end
```

**To configure a user group with the remote user and the LDAP server:**

**1.** Go to *User & Authentication > User Groups* and click *Create New*. **2.** Set the *Name* to *LDAP-USERGRP*. **3.** Set *Members* to the just created remote user. **4.** In the *Remote Groups* table, click *Add*: **a.** Set *Remote Server* to the LDAP server. **b.** Set the group or groups that apply, and right click to add them. **c.** Click *OK*.

**5.** Click *OK*.

**To configure Agentless VPN Portal:**

**1.** Go to *VPN > Agentless VPN Portals*, and click *Create New*. **2.** Enter a *Name*, such as *agentless-portal*. **3.** Under *Predefined Bookmarks*, click *Create New*, and enter following details:

| **Field** | **Value** |
|---|---|
| Name | Windows Server |
| Type | RDP |
| **Field** | **Value** |
| Host | 192.168.1.114 |
| Port | 3389 |
| Single Sign-On | Disable |
| Username | Set the username to login to Windows Server |
| Password | Set the password to login to Windows Server |
| Port | 3389 |

<!-- page 3849 -->

**4.** Click *OK* to save the predefined bookmark. **5.** Click *OK* to save the portal settings. **6.** Create another Agentless VPN Portal and name it as *portal-access-disabled*. **7.** Click *OK* to save the portal settings. **8.** Disable Agentless VPN for the newly created portal (that is, `portal-access-disabled`) using CLI:

```
config vpn ssl web portal
    edit "portal-access-disabled"
        set web-mode disable
    next
end
```

**To configure Agentless VPN settings and apply the user group to the Agentless VPN portal:**

**1.** Go to *VPN > Agentless VPN Settings*. **2.** Set *Agentless VPN* status to *Enable*. **3.** For *Listen on Interface(s)*, select *wan1*. **4.** Set *Listen on Port* to *10443*. **5.** Choose a certificate for *Server Certificate*. The default is *Fortinet_Factory*. **6.** In *Authentication/Portal Mapping*, select *All Other Users/Groups*, and click *Edit*. **7.** Use *Portal* dropdown to select *portal-access-disabled*. **8.** Click *OK*. **9.** In *Authentication/Portal Mapping*, click *Create New*. **a.** Set *Users/Groups* to *LDAP-USERGRP*. **b.** Set *Portal* to *agentless-portal*. **c.** Click *OK*. **10.** Click *Apply* to save the Agentless VPN settings.

**To apply the user group to Agentless VPN firewall policy:**

**1.** Go to *Policy & Objects > Firewall Policy*, and click *Create New*. **2.** Set *Name* as *Agentless VPN firewall policy*. **3.** Set *Schedule* to *always* and *Action* to *Accept*. **4.** Set *Incoming interface* to *Agentless VPN interface (ssl.root)*. **5.** Choose an *Outgoing Interface*. This example uses *port1*.

<!-- page 3850 -->

**6.** Set the *Source* to *all* and *User/group* to *LDAP-USERGRP*. **7.** In this example, the *Destination* is the internal, protected subnet 192.168.1.0. **8.** Set *Service* to *ALL*. **9.** Click *OK*.

**To configure this example in the CLI:**

**1.** Configure the LDAP server:

```
config user ldap
    edit "WIN2K16-KLHOME"
        set server "192.168.20.6"
        set cnid "sAMAccountName"
        set dn "dc=KLHOME,dc=local"
        set type regular
        set username "KLHOME\\Administrator"
        set password *********
        set secure ldaps
        set ca-cert "CA_Cert_1"
        set port 636
    next
end
```

**2.** Configure an LDAP user with MFA and disable case and accent sensitivity on the remote user:

```
config user local
    edit "fgdocs"
        set type ldap
        set two-factor fortitoken
        set fortitoken "FTKMOBxxxxxxxxxx"
        set email-to "fgdocs@fortinet.com"
        set username-sensitivity disable
        set ldap-server "WIN2K16-KLHOME"
    next
end
```

**3.** Configure a user group with the remote user and the LDAP server:

```
config user group
    edit "LDAP-USERGRP"
        set member "fgdocs" "WIN2K16-KLHOME"
    next
end
```

**4.** Configure Agentless VPN portal and predefine RDP bookmark for windows server.

```
config vpn ssl web portal
    edit "agentless-portal"
        set web-mode enable
        config bookmark-group
            edit "gui-bookmarks"
                config bookmarks
                    edit "Windows Server"
                        set apptype rdp
                        set host "192.168.1.114"
                        set port 3389
                        set logon-user "your-windows-server-user-name"
                        set logon-password your-windows-server-password
                    next
                end
            next
        end
    next
end
```

<!-- page 3851 -->
**5.** Configure another Agentless VPN portal and disable Agentless VPN on it.

```
config vpn ssl web portal
    edit "portal-access-disabled"
        set web-mode disable
    next
end
```

**6.** Apply the user group to the Agentless VPN portal:

```
config vpn ssl settings
    set servercert "Fortinet_Factory"
    set source-interface "wan1"
    set source-address "all"
    set default-portal "portal-access-disabled"
    config authentication-rule
        edit 1
            set groups "LDAP-USERGRP"
            set portal "agentless-portal"
        next
    end
end
```

**7.** Configure one Agentless VPN firewall policy to allow the remote user to access the internal network. This policy does not allow traffic initiated from internal network to remote client:

```
  config firewall policy
     edit 1
         set name "Agentless VPN firewall policy"
         set srcintf "ssl.root"
         set dstintf "port1"
         set action accept
         set srcaddr "all"
         set dstaddr "192.168.1.0"
         set schedule "always"
         set service "ALL"
         set nat enable
         set groups "LDAP-USERGRP"
    next
end
```

<!-- page 3852 -->
### Verification

**To test the connection with case sensitivity disabled:**

**1.** From a remote device, use a web browser to log in to the Agentless VPN web portal *https://172.20.120.123:10443*. **2.** Connect to the Agentless VPN: **a.** Log in to the tunnel with the username, using the same case that it is on the FortiGate. **b.** When prompted, enter your FortiToken code. You should now be connected. **3.** Check the web portal log in using the CLI:

```
# get vpn ssl monitor
Agentless VPN Login Users:
 Index
         User
                 Group
                         Auth Type
                                        Timeout
                                                       From
                                                                HTTP in/out
                                                                              HTTPS in/out
 0
         fgdocs
                         LDAP-USERGRP
                                         16(1)
                                                        289
                                                                192.168.2.202 0/0
                                                                                       0/0
Agentless VPN sessions:
 Index
         User
                 Group
                         Source IP
                                        Duration
                                                       I/O Bytes
                                                                       Tunnel/Dest IP
```

**4.** Log out from the Agentless VPN portal. **5.** Reconnect to the Agentless VPN portal: **a.** Log in to the Agentless VPN portal with the username, using a different case than on the FortiGate. **b.** When prompted, enter your FortiToken code. You should now be connected. **6.** Check the web portal log in using the CLI:

```
# get vpn ssl monitor
Agentless VPN Login Users:
 Index
         User
                 Group
                         Auth Type
                                        Timeout
                                                       From
                                                                HTTP in/out
                                                                              HTTPS in/out
 0
         FGDOCS
                         LDAP-USERGRP
                                         16(1)
                                                        289
                                                                192.168.2.202 0/0
                                                                                       0/0
Agentless VPN sessions:
 Index
         User
                 Group
                         Source IP
                                        Duration
                                                       I/O Bytes
                                                                       Tunnel/Dest IP
```

In both cases, the remote user is matched against the remote LDAP user object and prompted for multi-factor authentication.

**To test the connection with case and accent sensitivity enabled:**

**1.** Enable case and accent sensitivity for the user:

```
config user local
    edit "fgdocs"
        set username-sensitivity enable
    next
end
```

<!-- page 3853 -->
**2.** Connect to the Agentless VPN portal: **a.** Log in to the Agentless VPN portal with the username, using the same case that it is on the FortiGate. **b.** When prompted, enter your FortiToken code. You should now be connected. **3.** Check the web portal log in using the CLI:

```
# get vpn ssl monitor
Agentless VPN Login Users:
 Index
         User
                 Group
                         Auth Type
                                        Timeout
                                                       From
                                                                HTTP in/out
                                                                              HTTPS in/out
 0
         fgdocs
                         LDAP-USERGRP
                                         16(1)
                                                        289
                                                                192.168.2.202 0/0
                                                                                       0/0
Agentless VPN sessions:
 Index
         User
                 Group
                         Source IP
                                        Duration
                                                       I/O Bytes
                                                                       Tunnel/Dest IP
 0
         fgdocs
                         LDAP-USERGRP
                                         192.168.2.202
                                                        45
                                                                99883/5572
                                                                              10.212.134.200
```

**4.** Log out from Agentless VPN portal. **5.** Reconnect to the Agentless VPN portal: **a.** Log in to the Agentless VPN portal with the username, using a different case than on the FortiGate. You will not be prompted for your FortiToken code. You should now be connected. **6.** Check the web portal log in using the CLI:

```
# get vpn ssl monitor
Agentless VPN Login Users:
 Index
         User
                 Group
                         Auth Type
                                        Timeout
                                                       From
                                                                HTTP in/out
                                                                              HTTPS in/out
 0
         FGdocs
                         LDAP-USERGRP
                                         16(1)
                                                        289
                                                                192.168.2.202 0/0
                                                                                       0/0
Agentless VPN sessions:
 Index
         User
                 Group
                         Source IP
                                        Duration
                                                       I/O Bytes
                                                                       Tunnel/Dest IP
```

In this case, the user is allowed to log in without a FortiToken code because the entered user name did not match the name defined on the remote LDAP user object. Authentication continues to be evaluated against the LDAP server though, which is not case sensitive.

## Agentless VPN with FortiToken mobile push authentication

This is a sample configuration of Agentless VPN that uses FortiToken mobile push two-factor authentication. If you enable push notifications, users can accept or deny the authentication request.

<!-- page 3854 -->

### Sample topology

### Sample configuration

WAN interface is the interface connected to ISP. This example shows static mode. You can also use DHCP or PPPoE mode. The Agentless VPN connection is established over the WAN interface.

**To configure Agentless VPN using the GUI:**

**1.** Configure the interface and firewall address. The port1 interface connects to the internal network. **a.** Go to *Network > Interfaces* and edit the *wan1* interface. **b.** Set *IP/Network Mask* to *172.20.120.123/255.255.255.0*. **c.** Edit *port1* interface and set *IP/Network Mask* to *192.168.1.99/255.255.255.0*. **d.** Click *OK*. **e.** Go to *Policy & Objects > Address* and create an address for internet subnet *192.168.1.0*. **2.** Register FortiGate for FortiCare Support: To add or download a mobile token on FortiGate, FortiGate must be registered for FortiCare Support. If your FortiGate is registered, skip this step. **a.** Go to *Dashboard > Licenses*. **b.** Hover the pointer on *Support* to check if FortiCare registered. If not, click it and select *Register*. **3.** Add FortiToken mobile to FortiGate: If your FortiGate has FortiToken installed, skip this step. **a.** Go to *User & Authentication > FortiTokens* and click *Create New*. **b.** Select *Mobile Token* and type in *Activation Code*. **c.** Every FortiGate has two free mobile tokens. Go to *User & Authentication > FortiTokens* and click *Import* *Free Trial Tokens*. **4.** Enable FortiToken mobile push: To use FTM-push authentication, use CLI to enable FTM-Push on the FortiGate. **a.** Ensure `server` is reachable from the Internet and enter the following CLI commands:

```
config system ftm-push
    set server 172.20.120.123
    set status enable
end
```

**b.** Go to *Network > Interfaces*. **c.** Edit the *wan1* interface. **d.** Under *Administrative Access > IPv4*, select *FTM*. **e.** Click *OK*. **5.** Configure user and user group:

<!-- page 3855 -->

**a.** Go to *User & Authentication > User Definition* to create a local user *agentlessvpnuser1*. **b.** Enter the user's *Email Address*. **c.** Enable *Two-factor Authentication* and select one mobile *Token* from the list, **d.** Enable *Send Activation Code* and select *Email*. **e.** Click *Next* and click *Submit*. **f.** Go to *User & Authentication > User Groups* to create a group *agentlessvpngroup* with the member *agentlessvpnuser1*. **6.** Activate the mobile token: **a.** When the user *agentlessvpnuser1* is created, an email is sent to the user's email address. Follow the instructions to install your FortiToken mobile application on your device and activate your token. **7.** Configure Agentless VPN portals. **a.** Go to *VPN > Agentless VPN Portals*, and click *Create New*. **b.** Enter a name, such as *agentless-portal*. **c.** Under *Predefined Bookmarks*, click *Create New*, and enter the following details:

| **Field** | **Value** |
|---|---|
| Name | Windows Server |
| Type | RDP |
| Host | 192.168.1.114 |
| Port | 3389 |
| Single Sign-On | Disable |
| Username | Set the username to log in to Windows Server. |
| Password | Set the password to log in to Windows Server. |
| Port | 3389 |

**d.** Click *OK* to save the predefined bookmark. **e.** Click *OK* to save the portal settings. **f.** Create another Agentless VPN portal and name it *portal-access-disabled*. **g.** Click *OK* to save the portal settings. **h.** Disable Agentless VPN for the newly created portal (that is, *portal-access-disabled*) using CLI:

```
config vpn ssl web portal
    edit "portal-access-disabled"
        set web-mode disable
    next
end
```

**8.** Configure Agentless VPN settings. **a.** Go to *VPN > Agentless VPN Settings*. **b.** Set Agentless VPN to *Enable*. **c.** Set the *Listen on Interface(s)* to *wan1*. **d.** Set *Listen on Port* to *10443*. **e.** Choose a certificate for *Server Certificate*. The default is *Fortinet_Factory*.

<!-- page 3856 -->

**f.** Under *Authentication/Portal Mapping*, set select *All Other Users/Groups*, and click *Edit*. **g.** Use *Portal* dropdown to select *portal-access-disabled*. **h.** Click *OK*. **i.** In *Authentication/Portal Mapping*, click *Create New*. **i.** Set *Users/Groups* to *agentlessvpngroup*. **ii.** Set *Portal* to *agentless-portal*. **iii.** Click *OK*. **j.** Click *Apply* to save the Agentless VPN settings. **9.** Configure Agentless VPN firewall policy: **a.** Go to *Policy & Objects > Firewall Policy*, and click *Create New*. **b.** Set *Name* to *Agentless VPN firewall policy*. **c.** Set *Schedule* to *always* and *Action* to *Accept*. **d.** Set *Incoming interface* to *Agentless VPN tunnel interface(ssl.root)*. **e.** Choose an *Outgoing Interface*. This example uses *port1*. **f.** Set the *Source* to *all* and *User/group* to *agentlessvpngroup*. **g.** Set *Destination Address*. In this example, the destination is the internal, protected subnet *192.168.1.0*. **h.** Set *Service* to *ALL*. **i.** Click *OK*.

**To configure Agentless VPN using the CLI:**

**1.** Configure the interface and firewall address.

```
config system interface
    edit "wan1"
        set vdom "root"
        set ip 172.20.120.123 255.255.255.0
    next
end
```

**2.** Configure internal interface and protected subnet, then connect the port1 interface to the internal network.

```
config system interface
    edit "port1"
        set vdom "root"
        set ip 192.168.1.99 255.255.255.0
    next
end
config firewall address
    edit "192.168.1.0"
        set subnet 192.168.1.0 255.255.255.0
    next
end
```

**3.** Register FortiGate for FortiCare Support. To add or download a mobile token on FortiGate, FortiGate must be registered for FortiCare Support. If your FortiGate is registered, skip this step.

<!-- page 3857 -->

```
diagnose forticare direct-registration product-registration -a "your account@xxx.com" -p "your
password" -T "Your Country/Region" -R "Your Reseller" -e 1
```

**4.** Add FortiToken mobile to FortiGate:

```
execute fortitoken-mobile import <your FTM code>
```

If your FortiGate has FortiToken installed, skip this step. Every FortiGate has two free mobile Tokens. You can download the free token.

```
execute fortitoken-mobile import 0000-0000-0000-0000-0000
```

**5.** Enable FortiToken mobile push: **a.** To use FTM-push authentication, ensure `server` is reachable from the Internet and enable FTM-push in the FortiGate:

```
config system ftm-push
    set server 172.20.120.123
    set status enable
end
```

**b.** Enable FTM service on WAN interface:

```
config system interface
    edit "wan1"
        append allowaccess ftm
    next
end
```

**6.** Configure user and user group:

```
config user local
    edit "agentlessvpnuser1"
        set type password
        set two-factor fortitoken
        set fortitoken <select mobile token for the option list>
        set email-to <user's email address>
        set passwd <user's password>
    next
end
config user group
    edit "agentlessvpngroup"
        set member "agentlessvpnuser1"
    next
end
```

**7.** Activate the mobile token. When the user *agentlessvpnuser1* is created, an email is sent to the user's email address. Follow the instructions to install your FortiToken mobile application on your device and activate your token. **8.** Configure Agentless VPN portal and predefine RDP bookmark for windows server.

<!-- page 3858 -->

```
config vpn ssl web portal
    edit "agentless-portal"
        set web-mode enable
        config bookmark-group
            edit "gui-bookmarks"
                config bookmarks
                    edit "Windows Server"
                        set apptype rdp
                        set host "192.168.1.114"
                        set port 3389
                        set logon-user "your-windows-server-user-name"
                        set logon-password your-windows-server-password
                    next
                end
            next
        end
    next
end
```

**9.** Configure another Agentless VPN portal and disable Agentless VPN on it.

```
config vpn ssl web portal
    edit "portal-access-disabled"
        set web-mode disable
    next
end
```

**10.** Configure Agentless VPN settings:

```
config vpn ssl settings
    set servercert "Fortinet_Factory"
    set source-interface "wan1"
    set source-address "all"
    set default-portal "portal-access-disabled"
    config authentication-rule
        edit 1
            set groups "agentlessvpngroup"
            set portal "agentless-portal"
        next
    end
end
```

**11.** Configure one Agentless VPN firewall policy to allow remote user to access the internal network. This policy does not allow traffic initiated from internal network to remote client.

```
config firewall policy
    edit 1
        set name "sslvpn web mode access"
        set srcintf "ssl.root"
        set dstintf "port1"
        set srcaddr "all"
        set dstaddr "192.168.1.0"
        set groups “sslvpngroup”
        set action accept
        set schedule "always"
        set service "ALL"
        set nat enable
    next
end
```

<!-- page 3859 -->
**To see the results of web portal:**

**1.** From a remote device, use a web browser to log into the Agentless VPN web portal *http://172.20.120.123:10443*. **2.** Log in using the *agentlessvpnuser1* credentials. The FortiGate pushes a login request notification through the FortiToken mobile application. **3.** Check your mobile device and select *Approve*. When the authentication is approved, *agentlessvpnuser1* is logged into the Agentless VPN portal.

**To check the Agentless VPN connection using the GUI:**

**1.** On FortiGate, go to *Dashboard > Agentless VPN Monitor* to verify the list of Agentless VPN users. If the Agentless VPN Monitor is hidden, click *+* under the *Dashboard*, search for *Agentless VPN Monitor*, and add it to the display. **2.** Go to *Log & Report > System Events*, and use the dropdown to select *VPN Events* to view VPN logs.

**To check the web portal login using the CLI:**

```
get vpn ssl monitor
Agentless VPN Login Users:
 Index
         User
                        Auth Type
                                     Timeout
                                               From
                                                             HTTP in/out
                                                                           HTTPS in/out
 0
         agentlessvpnuser1
                              1(1)
                                           229
                                                    10.1.100.254
                                                                   0/0
                                                                                 0/0
Agentless VPN sessions:
 Index
         User
                 Source IP
                                Duration
                                                I/O Bytes
                                                               Tunnel/Dest IP
```

## Agentless VPN with RADIUS on FortiAuthenticator

This is a sample configuration of Agentless VPN that uses FortiAuthenticator as a RADIUS authentication server.

<!-- page 3860 -->

### Sample topology

### Sample configuration

WAN interface is the interface connected to ISP. This example shows static mode. You can also use DHCP or PPPoE mode. The Agentless VPN connection is established over the WAN interface.

**To configure FortiAuthenticator using the GUI:**

**1.** Create a user on the FortiAuthenticator. **a.** On the FortiAuthenticator, go to *Authentication > User Management > Local Users* to create a user *agentlessvpnuser1*. **b.** Enable *Allow RADIUS authentication* and click *OK* to access additional settings. **c.** Go to *Authentication > User Management > User Groups* to create a group *agentlessvpngroup*. **d.** Add *agentlessvpnuser1* to the group by moving the user from *Available users* to *Selected users*. **2.** Create the RADIUS client (FortiGate) on the FortiAuthenticator. **a.** On the FortiAuthenticator, go to *Authentication > RADIUS Service > Clients* to add the FortiGate as a RADIUS client *OfficeServer*). **b.** Enter the FortiGate IP address and set a *Secret*. The secret is a pre-shared secure password that the FortiGate uses to authenticate to the FortiAuthenticator. **c.** Set *Realms* to *local | Local users*.

**To configure Agentless VPN using the GUI:**

**1.** Configure the interface and firewall address. The port1 interface connects to the internal network. **a.** Go to *Network > Interfaces* and edit the *wan1* interface. **b.** Set *IP/Network Mask* to *172.20.120.123/255.255.255.0*. **c.** Edit *port1* interface and set *IP/Network Mask* to *192.168.1.99/255.255.255.0*. **d.** Click *OK*. **e.** Go to *Policy & Objects > Addresses* and create an address for internal subnet *192.168.1.0*. **2.** Create a RADIUS user and user group . **a.** On the FortiGate, go to *User & Authentication > RADIUS Servers* to create a user to connect to the RADIUS server (FortiAuthenticator). **b.** For *Name*, use *FAC-RADIUS*. **c.** Enter the IP address of the FortiAuthenticator, and enter the *Secret* created above.

<!-- page 3861 -->

**d.** Click *Test Connectivity* to ensure you can connect to the RADIUS server. **e.** Select *Test User Credentials* and enter the credentials for *sslvpnuser1*. The FortiGate can now connect to the FortiAuthenticator as the RADIUS client. **f.** Go to *User & Authentication > User Groups* and click *Create New* to map authenticated remote users to a user group on the FortiGate. **g.** For *Name*, use *AgentlessVPNGroup*. **h.** In *Remote Groups*, click *Add*. **i.** In the *Remote Server* dropdown list, select *FAC-RADIUS*. **j.** Leave the *Groups* field blank. **3.** Configure Agentless VPN portals. **a.** Go to *VPN > Agentless VPN Portals*, and click *Create New*. **b.** Enter a name, such as *agentless-portal*. **c.** Under *Predefined Bookmarks*, click *Create New*, and enter the following details:

| **Field** | **Value** |
|---|---|
| Name | Windows Server |
| Type | RDP |
| Host | 192.168.1.114 |
| Port | 3389 |
| Single Sign-On | Disable |
| Username | Set the username to log in to Windows Server. |
| Password | Set the password to log in to Windows Server. |
| Port | 3389 |

**d.** Click *OK* to save the predefined bookmark. **e.** Click *OK* to save the portal settings. **f.** Create another Agentless VPN portal and name it *portal-access-disabled*. **g.** Click *OK* to save the portal settings. **h.** Disable Agentless VPN for the newly created portal (that is, *portal-access-disabled*) using CLI:

```
config vpn ssl web portal
    edit "portal-access-disabled"
        set web-mode disable
    next
end
```

**4.** Configure Agentless VPN settings. **a.** Go to *VPN > Agentless VPN Settings*. **b.** Set *Agentless VPN* status to *Enable*. **c.** Set *Listen on Interface(s)* to *wan1*. **d.** Set *Listen on Port* to *10443*. **e.** Choose a certificate for *Server Certificate*. The default is *Fortinet_Factory*. **f.** In *Authentication/Portal Mapping*, select *All Other Users/Groups*, and click *Edit*.

<!-- page 3862 -->

**g.** Use *Portal* dropdown to select *portal-access-disabled*. **h.** Click *OK*. **i.** In *Authentication/Portal Mapping*, click *Create New*. **i.** Set *Users/Groups* to *AgentlessvpnGroup*. **ii.** Set *Portal* to *agentless-portal*. **iii.** Click *OK*. **j.** Click *Apply* to save the Agentless VPN settings. **5.** Configure Agentless VPN firewall policy. **a.** Go to *Policy & Objects > Firewall Policy*, and click *Create New*. **b.** Set *Name* to *Agentless VPN firewall policy*. **c.** Set *Schedule* to *always* and *Action* to *Accept*. **d.** Set *Incoming interface* to *Agentless VPN interface (ssl.root)*. **e.** Choose an *Outgoing Interface*. This example uses *port1*. **f.** Set the *Source* to *all* and *User/group* to *AgentlessVPNGroup*. **g.** In this example, the *Destination* is the internal, protected subnet *192.168.1.0*. **h.** Set *Service* to *ALL*. **i.** Enable *NAT*. **j.** Configure the remaining options as required. **k.** Click *OK*.

**To configure Agentless VPN using the CLI:**

**1.** Configure the interface and firewall address.

```
config system interface
    edit "wan1"
        set vdom "root"
        set ip 172.20.120.123 255.255.255.0
    next
end
```

**2.** Configure internal interface and protected subnet, then connect the port1 interface to the internal network.

```
config system interface
    edit "port1"
        set vdom "root"
        set ip 192.168.1.99 255.255.255.0
    next
end
config firewall address
    edit "192.168.1.0"
        set subnet 192.168.1.0 255.255.255.0
    next
end
```

**3.** Create a RADIUS user and user group.

<!-- page 3863 -->

```
config user radius
    edit "FAC-RADIUS"
        set server "172.20.120.161"
        set secret <FAC client secret>
    next
end
config user group
    edit "sslvpngroup"
        set member "FAC-RADIUS"
    next
end
```

**4.** Configure Agentless VPN portal and predefine RDP bookmark for windows server.

```
config vpn ssl web portal
    edit "agentless-portal"
        set web-mode enable
        config bookmark-group
            edit "gui-bookmarks"
                config bookmarks
                    edit "Windows Server"
                        set apptype rdp
                        set host "192.168.1.114"
                        set port 3389
                        set logon-user "your-windows-server-user-name"
                        set logon-password your-windows-server-password
                    next
                end
            next
        end
    next
end
```

**5.** Configure another Agentless VPN portal and disable Agentless VPN on it.

```
config vpn ssl web portal
    edit "portal-access-disabled"
        set web-mode disable
    next
end
```

**6.** Configure Agentless VPN settings.

```
config vpn ssl settings
    set banned-cipher SHA1 SHA256 SHA384
    set servercert "server_certificate"
    set port 1443
    set source-interface "wan1"
    set source-address "all"
    set default-portal "portal-access-disabled"
    config authentication-rule
        edit 1
            set groups "agentlessvpngroup"
            set portal "agentless-portal"
        next
    end
end
```

<!-- page 3864 -->
**7.** Configure one Agentless VPN firewall policy to allow remote users to access the internal network. This policy does not allow traffic initiated from internal network to remote client.

```
config firewall policy
    edit 1
        set name "Agentless VPN firewall policy"
        set srcintf "ssl.root"
        set dstintf "port1"
        set srcaddr "all"
        set dstaddr "192.168.1.0"
        set action accept
        seet schedule "always"
        set service "ALL"
        set nat enable
        set groups "agentlessvpngroup"
    next
end
```

**To see the results of web portal:**

**1.** From a remote device, use a web browser to log into the Agentless VPN web portal *http://172.20.120.123:10443*. **2.** Log in using the *agentlessvpnuser1* credentials.

**To check the Agentless VPN connection using the GUI:**

**1.** On FortiGate, go to *Dashboard > Agentless VPN Monitor* to verify the list of Agentless VPN users. If the Agentless VPN Monitor is hidden, click *+* under the *Dashboard*, search for *Agentless VPN Monitor*, and add it to the display. **2.** Go to *Log & Report > System Events*, and use the dropdown to select *VPN Events* to view VPN logs.

**To check the web portal login using the CLI:**

```
get vpn ssl monitor
Agentless VPN Login Users:
 Index
         User
                       Auth Type
                                    Timeout
                                               From
                                                             HTTP in/out
                                                                          HTTPS in/out
 0
         agentlessvpnuser1
                             1(1)
                                          229
                                                    10.1.100.254
                                                                   0/0
                                                                                0/0
Agentless VPN sessions:
 Index
         User
                 Source IP
                                Duration
                                                I/O Bytes
                                                               Tunnel/Dest IP
```

<!-- page 3865 -->
## Agentless VPN with RADIUS and FortiToken mobile push on FortiAuthenticator

This is a sample configuration of Agentless VPN that uses FortiAuthenticator as a RADIUS authentication server and FortiToken mobile push two-factor authentication. If you enable push notifications, users can accept or deny the authentication request.

### Sample topology

### Sample configuration

WAN interface is the interface connected to ISP. This example shows static mode. You can also use DHCP or PPPoE mode. The Agentless VPN connection is established over the WAN interface.

**To configure FortiAuthenticator using the GUI:**

**1.** On the FortiAuthenticator, go to *System > Administration > System Access* and configure a *Public IP/FQDN* *for FortiToken Mobile*. If the FortiAuthenticator is behind a firewall, the public IP/FQDN will be an IP/port forwarding rule directed to one of the FortiAuthenticator interfaces. The interface that receives the approve/deny FTM push responses must have the *FortiToken Mobile API* service enabled. **2.** Add a FortiToken mobile license on the FortiAuthenticator: **a.** Go to *Authentication > User Management > FortiTokens*. **b.** Click *Create New*. **c.** Set *Token type* to *FortiToken Mobile* and enter the *FortiToken Activation codes*. **3.** Create the RADIUS client (FortiGate) on the FortiAuthenticator: **a.** Go to *Authentication > RADIUS Service > Clients* to add the FortiGate as a RADIUS client *OfficeServer*). **b.** Enter the FortiGate IP address and set a *Secret*. The secret is a pre-shared secure password that the FortiGate uses to authenticate to the FortiAuthenticator. **c.** Set *Authentication method* to *Enforce two-factor authentication*. **d.** Select *Enable FortiToken Mobile push notifications authentication*. **e.** Set *Realms* to *local | Local users*. **4.** Create a user and assign FortiToken mobile to the user on the FortiAuthenticator:

<!-- page 3866 -->

**a.** Go to *Authentication > User Management > Local Users* to create a user *agentlessvpnuser1*. **b.** Enable *Allow RADIUS authentication* and click *OK* to access additional settings. **c.** Enable *Token-based authentication* and select to deliver the token code by *FortiToken*. **d.** Select the FortiToken added from the FortiToken Mobile dropdown menu. **e.** Set *Delivery method* to *Email* and fill in the *User Information* section. **f.** Go to *Authentication > User Management > User Groups* to create a group *agentlessvpngroup*. **g.** Add *agentlessvpnuser1* to the group by moving the user from *Available users* to *Selected users*. **5.** Install the FortiToken mobile application on your Android or iOS smartphone. The FortiAuthenticator sends the FortiToken mobile activation to the user’s email address. **6.** Activate the FortiToken mobile through the FortiToken mobile application by entering the activation code or scanning the QR code.

**To configure Agentless VPN using the GUI:**

**1.** Configure the interface and firewall address. The port1 interface connects to the internal network. **a.** Go to *Network > Interfaces* and edit the *wan1* interface. **b.** Set *IP/Network Mask* to *172.20.120.123/255.255.255.0*. **c.** Edit *port1* interface and set *IP/Network Mask* to *192.168.1.99/255.255.255.0*. **d.** Click *OK*. **e.** Go to *Policy & Objects > Address* and create an address for internet subnet *192.168.1.0*. **2.** Create a RADIUS user and user group: **a.** On the FortiGate, go to *User & Authentication > RADIUS Servers* to create a user to connect to the RADIUS server (FortiAuthenticator). **b.** For *Name*, use *FAC-RADIUS*. **c.** Enter the IP address of the FortiAuthenticator, and enter the *Secret* created above. **d.** Click *Test Connectivity* to ensure you can connect to the RADIUS server. **e.** Select *Test User Credentials* and enter the credentials for *agentlessvpnuser1*. The FortiGate can now connect to the FortiAuthenticator as the RADIUS client. **f.** Go to *User & Authentication > User Groups* and click *Create New* to map authenticated remote users to a user group on the FortiGate. **g.** For *Name*, use *AgentlessVPNGroup*. **h.** In *Remote Groups*, click *Add*. **i.** In the *Remote Server* dropdown list, select *FAC-RADIUS*. **j.** Leave the *Groups* field blank. **3.** Configure Agentless VPN portals. **a.** Go to *VPN > Agentless VPN Portals*, and click *Create New*. **b.** Enter a name, such as *agentless-portal*. **c.** Under *Predefined Bookmarks*, click *Create New*, and enter the following details:

| **Field** | **Value** |
|---|---|
| Name | Windows Server |
| Type | RDP |
| **Field** | **Value** |
| Host | 192.168.1.114 |
| Port | 3389 |
| Single Sign-On | Disable |
| Username | Set the username to log in to Windows Server. |
| Password | Set the password to log in to Windows Server. |
| Port | 3389 |

<!-- page 3867 -->

**d.** Click *OK* to save the predefined bookmark. **e.** Click *OK* to save the portal settings. **f.** Create another Agentless VPN portal and name it *portal-access-disabled*. **g.** Click *OK* to save the portal settings. **h.** Disable Agentless VPN for the newly created portal (that is, *portal-access-disabled*) using CLI:

```
config vpn ssl web portal
    edit "portal-access-disabled"
        set web-mode disable
    next
end
```

**4.** Configure Agentless VPN settings: **a.** Go to *VPN > Agentless VPN Settings*. **b.** Set *Agentless VPN status* to *Enable*. **c.** Set *Listen on Interface(s)* to *wan1*. **d.** Set *Listen on Port* to *10443*. **e.** Choose a certificate for *Server Certificate*. The default is *Fortinet_Factory*. **f.** In *Authentication/Portal Mapping*, select *All Other Users/Groups*, and click *Edit*. **g.** Use *Portal* dropdown to select *portal-access-disabled*. **h.** Click *OK*. **i.** In *Authentication/Portal Mapping*, click *Create New*. **i.** Set *Users/Groups* to *AgentlessVPNgroup*. **ii.** Set *Portal* to *agentless-portal*. **iii.** Click *OK*. **j.** Click *Apply* to save the Agentless VPN settings. **5.** Configure Agentless VPN firewall policy. **a.** Go to *Policy & Objects > Firewall Policy*, and click *Create New*. **b.** Set *Name* to *Agentless VPN firewall policy*. **c.** Set *Schedule* to *always* and *Action* to *Accept*. **d.** Set *Incoming interface* to *Agentless VPN interface (ssl.root)*. **e.** Choose an *Outgoing Interface*. This example uses *port1*. **f.** Set the *Source* to *all* and *User/group* to *AgentlessVPNGroup*. **g.** In this example, the *Destination* is the internal, protected subnet *192.168.1.0*.

<!-- page 3868 -->

**h.** Set *Service* to *ALL*. **i.** Enable *NAT*. **j.** Configure any remaining firewall and security options as desired. **k.** Click *OK*.

**To configure Agentless VPN using the CLI:**

**1.** Configure the interface and firewall address:

```
config system interface
    edit "wan1"
        set vdom "root"
        set ip 172.20.120.123 255.255.255.0
    next
end
```

**2.** Configure internal interface and protected subnet, then connect the port1 interface to the internal network:

```
config system interface
    edit "port1"
        set vdom "root"
        set ip 192.168.1.99 255.255.255.0
    next
end
config firewall address
    edit "192.168.1.0"
        set subnet 192.168.1.0 255.255.255.0
    next
end
```

**3.** Create a RADIUS user and user group:

```
config user radius
    edit "FAC-RADIUS"
        set server "172.20.120.161"
        set secret <FAC client secret>
    next
end
config user group
    edit "sslvpngroup"
        set member "FAC-RADIUS"
    next
end
```

**4.** Configure Agentless VPN portal and predefine RDP bookmark for windows server.

```
config vpn ssl web portal
    edit "agentless-portal"
        set web-mode enable
        config bookmark-group
            edit "gui-bookmarks"
                config bookmarks
                    edit "Windows Server"
                        set apptype rdp
                        set host "192.168.1.114"
                        set port 3389
                        set logon-user "your-windows-server-user-name"
                        set logon-password your-windows-server-password
                    next
                end
            next
        end
    next
end
```

<!-- page 3869 -->
**5.** Configure another Agentless VPN portal and disable Agentless VPN on it.

```
config vpn ssl web portal
    edit "portal-access-disabled"
        set web-mode disable
    next
end
```

**6.** Configure Agentless VPN settings:

```
config vpn ssl settings
    set banned-cipher SHA1 SHA256 SHA384
    set servercert "server_certificate"
    set port 1443
    set source-interface "wan1"
    set source-address "all"
    set default-portal "portal-access-disabled"
    config authentication-rule
        edit 1
            set groups "agentlessvpngroup"
            set portal "agentless-portal"
        next
    end
end
```

**7.** Configure one Agentless VPN firewall policy to allow remote user to access the internal network:

```
config firewall policy
    edit 1
        set name "Agentless VPN firewall policy"
        set srcintf "ssl.root"
        set dstintf "port1"
        set srcaddr "all"
        set dstaddr "192.168.1.0"
        set action accept
        set schedule "always"
        set service "ALL"
        set nat enable
        set groups “agentlessvpngroup”
    next
end
```

<!-- page 3870 -->
**To see the results of web portal:**

**1.** From a remote device, use a web browser to log into the Agentless VPN web portal *http://172.20.120.123:10443*. **2.** Log in using the *agentlessvpnuser1* credentials. The FortiAuthenticator pushes a login request notification through the FortiToken Mobile application. **3.** Check your mobile device and select *Approve*. When the authentication is approved, *agentlessvpnuser1* is logged into the Agentless VPN portal.

**To check the Agentless VPN connection using the GUI:**

**1.** On FortiGate, go to *Dashboard > Agentless VPN Monitor* to verify the list of Agentless VPN users. If the Agentless VPN Monitor is hidden, click *+* under the *Dashboard*, search for *Agentless VPN Monitor*, and add it to the display. **2.** Go to *Log & Report > System Events*, and use the dropdown to select *VPN Events* to view VPN logs.

**To check the Agentless VPN portal login using the CLI:**

```
get vpn ssl monitor
Agentless VPN Login Users:
 Index
         User
                       Auth Type
                                   Timeout
                                             From
                                                           HTTP in/out
                                                                         HTTPS in/out
 0
         agentlessvpnuser1
                             1(1)
                                         229
                                                  10.1.100.254
                                                                 0/0
                                                                               0/0
Agentless VPN sessions:
 Index
         User
                 Source IP
                                Duration
                                                I/O Bytes
                                                               Tunnel/Dest IP
```

## Agentless VPN with RADIUS password renew on FortiAuthenticator

This is a sample configuration of Agentless VPN for RADIUS users with *Force Password Change on next logon*. In this example, the RADIUS server is a FortiAuthenticator. A user *test1* is configured on FortiAuthenticator with *Force password change on next logon*.

<!-- page 3871 -->

### Sample topology

### Sample configuration

WAN interface is the interface connected to ISP. This example shows static mode. You can also use DHCP or PPPoE mode. The Agentless VPN connection is established over the WAN interface.

**To configure Agentless VPN using the GUI:**

**1.** Configure the interface and firewall address. The port1 interface connects to the internal network. **a.** Go to *Network > Interfaces* and edit the *wan1* interface. **b.** Set *IP/Network Mask* to *172.20.120.123/255.255.255.0*. **c.** Edit *port1* interface and set *IP/Network Mask* to *192.168.1.99/255.255.255.0*. **d.** Click *OK*. **e.** Go to *Policy & Objects > Address* and create an address for internet subnet *192.168.1.0*. **2.** Create a RADIUS user. **a.** Go to *User & Authentication > RADIUS Servers* to create a user. **b.** Set *Authentication method* to *MS-CHAP-v2*. **c.** Enter the *IP/Name* and *Secret*. **d.** Click *Create*. Password renewal only works with the MS-CHAP-v2 authentication method. **e.** To enable the `password-renew` option, use these CLI commands.

```
config user radius
    edit "fac"
        set server "172.20.120.161"
        set secret <fac radius password>
        set auth-type ms_chap_v2
        set password-renewal enable
    next
end
```

**3.** Configure user group. **a.** Go to *User & Authentication > User Groups* to create a user group. **b.** For the *Name*, enter *fac-group*. **c.** In *Remote Groups*, click *Add* to add *Remote Server* you just created.

<!-- page 3872 -->

**4.** Configure Agentless VPN portal and predefine RDP bookmark for windows server.

```
config vpn ssl web portal
    edit "agentless-portal"
        set web-mode enable
        config bookmark-group
            edit "gui-bookmarks"
                config bookmarks
                    edit "Windows Server"
                        set apptype rdp
                        set host "192.168.1.114"
                        set port 3389
                        set logon-user "your-windows-server-user-name"
                        set logon-password your-windows-server-password
                    next
                end
            next
        end
    next
end
```

**5.** Configure another Agentless VPN portal and disable Agentless VPN on it.

```
config vpn ssl web portal
    edit "portal-access-disabled"
        set web-mode disable
    next
end
```

**6.** Configure Agentless VPN settings. **a.** Go to *VPN > Agentless VPN Settings*. **b.** Set *Agentless VPN* status to *Enable*. **c.** Set *Listen on Interface(s)* to *wan1*. **d.** Set *Listen on Port* to *10443*. **e.** Choose a certificate for *Server Certificate*. The default is *Fortinet_Factory*. **f.** In *Authentication/Portal Mapping*, select *All Other Users/Groups*, and click *Edit*. **g.** Use *Portal* dropdown to select *portal-access-disabled*. **h.** Click *OK*. **i.** In *Authentication/Portal Mapping*, click *Create New*. **i.** Set *Users/Groups* to *fac-group*. **ii.** Set *Portal* to *agentless-portal*. **iii.** Click *OK*. **j.** Click *Apply* to save the Agentless VPN settings. **7.** Configure Agentless VPN firewall policy. **a.** Go to *Policy & Objects > Firewall Policy*, and click *Create New*. **b.** Set *Name* to *Agentless VPN firewall policy*. **c.** Set *Schedule* to *always* and *Action* to *Accept*. **d.** Set *Incoming interface* to *Agentless VPN interface (ssl.root)*. **e.** Choose an *Outgoing Interface*. This example uses *port1*.

<!-- page 3873 -->

**f.** Set the *Source* to *all* and *User/group* to *fac-group*. **g.** In this example, the *Destination* is the internal, protected subnet *192.168.1.0*. **h.** Set *Service* to *ALL*. **i.** Click *OK*.

**To configure Agentless VPN using the CLI:**

**1.** Configure the interface and firewall address.

```
config system interface
    edit "wan1"
        set vdom "root"
        set ip 172.20.120.123 255.255.255.0
    next
end
```

**2.** Configure internal interface and protected subnet, then connect the port1 interface to the internal network.

```
config system interface
    edit "port1"
        set vdom "root"
        set ip 192.168.1.99 255.255.255.0
    next
end
config firewall address
    edit "192.168.1.0"
        set subnet 192.168.1.0 255.255.255.0
    next
end
```

**3.** Configure the RADIUS server.

```
config user radius
    edit "fac"
        set server "172.18.58.107"
        set secret <fac radius password>
        set auth-type ms_chap_v2
        set password-renewal enable
    next
end
```

**4.** Configure user group.

```
config user group
    edit "fac-group"
        set member "fac"
    next
end
```

**5.** Configure Agentless VPN portal and predefine RDP bookmark for windows server.

<!-- page 3874 -->

```
config vpn ssl web portal
    edit "agentless-portal"
        set web-mode enable
        config bookmark-group
            edit "gui-bookmarks"
                config bookmarks
                    edit "Windows Server"
                        set apptype rdp
                        set host "192.168.1.114"
                        set port 3389
                        set logon-user "your-windows-server-user-name"
                        set logon-password your-windows-server-password
                    next
                end
            next
        end
    next
end
```

**6.** Configure another Agentless VPN portal and disable Agentless VPN on it.

```
config vpn ssl web portal
    edit "portal-access-disabled"
        set web-mode disable
    next
end
```

**7.** Configure Agentless VPN settings.

```
config vpn ssl settings
    set servercert "server_certificate"
    set source-interface "wan1"
    set source-address "all"
    set default-portal "portal-access-disabled"
    config authentication-rule
        edit 1
            set groups "fac-group"
            set portal "agentless-portal"
        next
    end
end
```

**8.** Configure one Agentless VPN firewall policy to allow remote users to access the internal network. This policy does not allow traffic initiated from internal network to remote client.

```
config firewall policy
    edit 1
        set name "Agentless VPN firewall policy"
        set srcintf "ssl.root"
        set dstintf "port1"
        set srcaddr "all"
        set dstaddr "192.168.1.0"
        set action accept
        set schedule "always"
        set service "ALL"
        set nat enable
        set groups “fac-group”
    next
end
```

<!-- page 3875 -->
**To see the results of web portal:**

**1.** From a remote device, use a web browser to log into the Agentless VPN web portal *http://172.20.120.123:10443*. **2.** Log in using the *test1* credentials. Use a user which is configured on FortiAuthenticator with *Force password change on next logon*. **3.** Click *Login*. You are prompted to enter a new password. **4.** On the FortiGate, go to Agentless VPN dashboard to verify the user’s connection. See Adding an Agentless VPN dashboard on page 214.

**To check the Agentless VPN connection using the GUI:**

**1.** On FortiGate, go to *Dashboard > Agentless VPN Monitor* to verify the list of Agentless VPN users. If the Agentless VPN Monitor is hidden, click *+* under the *Dashboard*, search for *Agentless VPN Monitor*, and add it to the display. **2.** Go to *Log & Report > System Events*, and use the dropdown to select *VPN Events* to view VPN logs.

**To check the Agentless VPN portal login using the CLI:**

```
get vpn ssl monitor
Agentless VPN Login Users:
 Index
         User
                 Auth Type
                              Timeout
                                         From
                                                       HTTP in/out
                                                                     HTTPS in/out
 0
         test1
                 1(1)
                              229
                                         10.1.100.254
                                                       0/0
                                                                     0/0
Agentless VPN sessions:
 Index
         User
                 Source IP
                                Duration
                                                I/O Bytes
                                                               Tunnel/Dest IP
```

## Agentless VPN with RADIUS on Windows NPS

This is an example configuration of Agentless VPN that uses Windows Network Policy Server (NPS) as a RADIUS authentication server.

The NPS must already be configured to accept the FortiGate as a RADIUS client and the choice of authentication method, such as MS-CHAPv2. A shared key must also have been created.

<!-- page 3876 -->

### Example

The user is connecting from their PC to the FortiGate's port1 interface. RADIUS authentication occurs between the FortiGate and the Windows NPS, and the Agentless VPN connection is established once the authentication is successful.

### Configure Agentless VPN with RADIUS on Windows NPS in the GUI

**To configure the internal and external interfaces:**

**1.** Go to *Network > Interfaces* **2.** Edit the *port1* interface and set *IP/Network Mask* to *192.168.2.5/24*. **3.** Edit the *port2* interface and set *IP/Network Mask* to *192.168.20.5/24*. **4.** Click *OK*.

**To create a firewall address:**

**1.** Go to *Policy & Objects > Addresses* and select *Address*. **2.** Click *Create new*. **3.** Set *Name* to *192.168.20.0*. **4.** Leave *Type* as *Subnet* **5.** Set *IP/Netmask* to *192.168.20.0/24*. **6.** Click *OK*.

**To add the RADIUS server:**

**1.** Go to *User & Authentication > RADIUS Servers* and click *Create New*. **2.** Set *Name* to *rad-server*. **3.** Leave *Authentication method* set to *Default*. The PAP, MS-CHAPv2, and CHAP methods will be tried in order. **4.** Under *Primary Server*, set *IP/Name* to *192.168.20.6* and *Secret* to the shared secret configured on the RADIUS server. **5.** Click *Test Connectivity* to test the connection to the server, and ensure that *Connection status* is *Successful*. **6.** Optionally, click *Test User Credentials* to test user credentials. Testing from the GUI is limited to PAP.

<!-- page 3877 -->

**7.** Click *OK*.

**To configure a user group:**

**1.** Go to *User & Authentication > User Groups* and click *Create New*. **2.** Set *Name* to *rad-group*. **3.** Under *Remote Groups*, click *Add* and add the *rad-server*. **4.** Click *OK*.

**To configure Agentless VPN portals:**

**1.** Configure Agentless VPN portals. **a.** Go to *VPN > Agentless VPN Portals*, and click *Create New*. **b.** Enter a name, such as *agentless-portal*. **c.** Under *Predefined Bookmarks*, click *Create New*, and enter the following details:

| **Field** | **Value** |
|---|---|
| Name | Windows Server |
| Type | RDP |
| Host | 192.168.1.114 |
| Port | 3389 |
| Single Sign-On | Disable |
| Username | Set the username to log in to Windows Server. |
| Password | Set the password to log in to Windows Server. |
| Port | 3389 |

**d.** Click *OK* to save the predefined bookmark. **e.** Click *OK* to save the portal settings. **f.** Create another Agentless VPN portal and name it *portal-access-disabled*. **g.** Click *OK* to save the portal settings. **h.** Disable Agentless VPN for the newly created portal (that is, *portal-access-disabled*) using CLI:

<!-- page 3878 -->

```
config vpn ssl web portal
    edit "portal-access-disabled"
        set web-mode disable
    next
end
```

**To configure Agentless VPN settings:**

**1.** Go to *VPN > Agentless VPN Settings*. **2.** Set Agentless VPN to *Enable*. **3.** Set the *Listen on Interface(s)* to *wan1*. **4.** Set *Listen on Port* to *10443*. **5.** Set *Server Certificate* to the authentication certificate. **6.** In *Authentication/Portal Mapping*, select *All Other Users/Groups*, and click *Edit*. **7.** Use *Portal* dropdown to select *portal-access-disabled*. **8.** In *Authentication/Portal Mapping*, click *Create New*. **a.** Set *Users/Groups* to *rad-group*. **b.** Set *Portal* to *agentless-portal*. **c.** Click *OK*. **9.** Click *Apply* to save the Agentless VPN settings.

**To configure an Agentless VPN firewall policy:**

**1.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **2.** Set *Name* as *Agentless VPN firewall policy*. **3.** Set *Schedule* to *always* and *Action* to *Accept*. **4.** Set *Incoming Interface* to *Agentless VPN tunnel interface (ssl.root)*. **5.** Choose an *Outgoing Interface*. This example uses *port1*. **6.** Set *Source* to *all* and *User/group* to *rad-group*. **7.** In this example, the *Destination* is the internal, protected subnet *192.168.20.0*. **8.** Set *Service* to *ALL*. **9.** Click *OK*.

### Configure Agentless VPN with RADIUS on Windows NPS in the CLI

**To configure Agentless VPN using the CLI:**

**1.** Configure the internal and external interfaces:

```
config system interface
    edit "port1"
        set vdom "root"
        set ip 192.168.2.5 255.255.255.0
        set alias internal
    next
    edit "port2"
        set vdom "root"
        set ip 192.168.20.5 255.255.255.0
        set alias external
    next
end
```

<!-- page 3879 -->
**2.** Configure the firewall address:

```
config firewall address
    edit "192.168.20.0"
        set subnet 192.168.20.0 255.255.255.0
    next
end
```

**3.** Add the RADIUS server:

```
config user radius
    edit "rad-server"
        set server "192.168.20.6"
        set secret *********
    next
end
```

**4.** Create a user group and add the RADIUS server to it:.

```
config user group
    edit "rad-group"
        set member "rad-server"
    next
end
```

**5.** Configure Agentless VPN portal and predefine RDP bookmark for windows server.

```
config vpn ssl web portal
    edit "agentless-portal"
        set web-mode enable
        config bookmark-group
            edit "gui-bookmarks"
                config bookmarks
                    edit "Windows Server"
                        set apptype rdp
                        set host "192.168.1.114"
                        set port 3389
                        set logon-user "your-windows-server-user-name"
                        set logon-password your-windows-server-password
                    next
                end
            next
        end
    next
end
```

**6.** Configure another Agentless VPN portal and disable Agentless VPN on it.

<!-- page 3880 -->

```
config vpn ssl web portal
    edit "portal-access-disabled"
        set web-mode disable
    next
end
```

**7.** Configure Agentless VPN settings:

```
config vpn ssl settings
    set servercert "server_certificate"
    set source-interface "wan1"
    set source-address "all"
    set default-portal "portal-access-disabled"
    config authentication-rule
        edit 1
            set groups "rad-group"
            set portal "agentless-portal"
        next
    end
end
```

**8.** Configure Agentless VPN firewall policy to allow remote user to access the internal network. . This policy does not allow traffic initiated from internal network to remote client.

```
config firewall policy
   edit 1
        set name "Agentless VPN firewall policy"
        set srcintf "ssl.root"
        set dstintf "port1"
        set srcaddr "all"
        set dstaddr "192.168.1.0"
        set action accept
        set schedule "always"
        set service "ALL"
        set nat enable
        set groups “rad-group”
    next
end
```

### Results

**To check the Agentless VPN connection using the GUI:**

**1.** On FortiGate, go to *Dashboard > Agentless VPN Monitor* to verify the list of Agentless VPN users. If the Agentless VPN Monitor is hidden, click *+* under the *Dashboard*, search for *Agentless VPN Monitor*, and add it to the display. **2.** Go to *Log & Report > System Events*, and use the dropdown to select *VPN Events* to view VPN logs.

<!-- page 3881 -->

**To check Agentless VPN connection using the CLI:**

```
# get vpn ssl monitor
Agentless VPN Login Users:
 Index
         User
                 Group
                         Auth Type
                                        Timeout
                                                       From
                                                                HTTP in/out
                                                                               HTTPS in/out
 0
         radkeith
                         rad-group
                                          2(1)
                                                         295
                                                                 192.168.2.202
                                                                                0/0
                                                                                        0/0
Agentless VPN sessions:
 Index
         User
                 Group
                         Source IP
                                        Duration
                                                       I/O Bytes
                                                                       Tunnel/Dest IP
```

## Agentless VPN with multiple RADIUS servers

When configuring two or more RADIUS servers, you can configure a Primary and Secondary server within the same RADIUS server configurations for backup purposes. You can also configure multiple RADIUS servers within the same User Group to service the access request at the same time.

A tertiary server can be configured in the CLI.

### Sample topology

### Sample configurations

- Configure a Primary and Secondary server for backup on page 3881

- Authenticating to two RADIUS servers concurrently on page 3887

### Configure a Primary and Secondary server for backup

When you define a Primary and Secondary RADIUS server, the access request will always be sent to the Primary server first. If the request is denied with an Access-Reject, then the user authentication fails. However, if there is no response from the Primary server after another attempt, the access request will be sent to the Secondary server.

In this example, you will use a Windows NPS server as the Primary server and a FortiAuthenticator as the Secondary server. It is assumed that users are synchronized between the two servers.

<!-- page 3882 -->

**To configure the internal and external interfaces:**

**1.** Go to *Network > Interfaces*. **2.** Edit the *port1* interface and set *IP/Network Mask* to *192.168.2.5/24*. **3.** Edit the *port2* interface and set *IP/Network Mask* to *192.168.20.5/24*. **4.** Click *OK*.

**To create a firewall address:**

**1.** Go to *Policy & Objects > Addresses* and select *Address*. **2.** Click *Create new*. **3.** Set *Name* to *192.168.20.0*. **4.** Leave *Type* as *Subnet* **5.** Set IP/*Netmask* to *192.168.20.0/24*. **6.** Click *OK*.

**To add the RADIUS servers:**

**1.** Go to *User & Authentication > RADIUS Servers* and click *Create New*. **2.** Set *Name* to *PrimarySecondary*. **3.** Leave *Authentication method* set to *Default*. The PAP, MS-CHAPv2, and CHAP methods will be tried in order. **4.** Under *Primary Server*, set *IP/Name* to *192.168.20.6* and *Secret* to the shared secret configured on the RADIUS server. **5.** Click *Test Connectivity* to test the connection to the server, and ensure that *Connection status* is *Successful*. **6.** Under *Secondary Server*, set *IP/Name* to *192.168.2.71* and *Secret* to the shared secret configured on the RADIUS server. **7.** Click *Test Connectivity* to test the connection to the server, and ensure that *Connection status* is *Successful*. **8.** *Click OK.*

**To configure the user group:**

**1.** Go to *User & Authentication > User Groups* and click *Create New*. **2.** In the *Name* field, enter *PrimarySecondaryGroup*. **3.** In the *Remote Groups* area, click *Add*, and from the *Remote Server* dropdown, select *PrimarySecondary*. **4.** Click *OK*, and then click *OK* again.

**To configure Agentless VPN portal:**

**1.** Go to *VPN > Agentless VPN Portals*, and click *Create New*. **2.** Enter a *Name*, such as *agentless-portal*. **3.** Under *Predefined Bookmarks*, click *Create New*, and enter following details:

<!-- page 3883 -->

| **Field** | **Value** |
|---|---|
| Name | Windows Server |
| Type | RDP |
| Host | 192.168.1.114 |
| Port | 3389 |
| Single Sign-On | Disable |
| Username | Set the username to login to Windows Server |
| Password | Set the password to login to Windows Server |
| Port | 3389 |
| Single Sign-On | Disable |

**4.** Click *OK* to save the predefined bookmark. **5.** Click *OK* to save the portal settings. **6.** Create another Agentless VPN Portal and name it as *portal-access-disabled*. **7.** Click *OK*. **8.** Disable Agentless VPN for the newly created portal (that is, `portal-access-disabled`) using CLI:

```
config vpn ssl web portal
    edit "portal-access-disabled"
        set web-mode disable
    next
end
```

**To configure the Agentless VPN settings:**

**1.** Go to *VPN > Agentless VPN Settings*. **2.** Set Agentless VPN to *Enable*. **3.** Set the *Listen on Interface(s)* to *wan1*. **4.** Set *Listen on Port* to *10443*. **5.** Set *Server Certificate* to the authentication certificate. **6.** In *Authentication/Portal Mapping*, select *All Other Users/Groups*, and click *Edit*. **7.** Use *Portal* dropdown to select *portal-access-disabled*. **8.** In *Authentication/Portal Mapping*, click *Create New*. **a.** Set *Users/Groups* to *PrimarySecondaryGroup*. **b.** Set *Portal* to *agentless-portal*. **c.** Click *OK*. **9.** Click *Apply* to save the Agentless VPN settings.

**To configure Agentless VPN firewall policy:**

**1.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **2.** Set *Name* as *Agentless VPN firewall policy*.

<!-- page 3884 -->

**3.** Set *Schedule* to *always* and *Action* to *Accept*. **4.** Set *Incoming interface* to *Agentless VPN interface (ssl.root)*. **5.** Choose an *Outgoing Interface*. This example uses *port1*. **6.** Set the *Source* to *all* and *User/group* to *PrimarySecondaryGroup*. **7.** In this example, the *Destination* is the internal, protected subnet *192.168.1.0*. **8.** Set *Service* to *ALL*. **9.** Click *OK*.

**To configure Agentless VPN using the CLI:**

**1.** Configure the internal interface and firewall address:

```
config system interface
    edit "port3"
        set vdom "root"
        set ip 192.168.20.5 255.255.255.0
        set alias "internal"
    next
                <p class="CLI_0">end
                <p class="CLI_0">config firewall address
    edit "192.168.20.0"
        set uuid cc41eec2-9645-51ea-d481-5c5317f865d0
        set subnet 192.168.20.0 255.255.255.0
    next
end
```

**2.** Configure the RADIUS server:

```
config user radius
    edit "PrimarySecondary"
        set server "192.168.20.6"
        set secret <secret>
        set secondary-server "192.168.2.71"
        set secondary-secret <secret>
    next
end
```

**3.** Add the RADIUS user to the user group:

```
config user group
    edit "PrimarySecondaryGroup"
        set member "PrimarySecondary "
    next
end
```

**4.** Configure Agentless VPN portal and predefine RDP bookmark for windows server.

```
config vpn ssl web portal
    edit "agentless-portal"
        set web-mode enable
        config bookmark-group
            edit "gui-bookmarks"
                config bookmarks
                    edit "Windows Server"
                        set apptype rdp
                        set host "192.168.1.114"
                        set port 3389
                        set logon-user "your-windows-server-user-name"
                        set logon-password your-windows-server-password
                    next
                end
            next
        end
    next
end
```

<!-- page 3885 -->
**5.** Configure another Agentless VPN portal and disable Agentless VPN on it.

```
config vpn ssl web portal
    edit "portal-access-disabled"
        set web-mode disable
    next
end
```

**6.** Configure Agentless VPN settings:

```
config vpn ssl settings
    set servercert "server_certificate"
    set source-interface "wan1"
    set source-address "all"
    set default-portal "portal-access-disabled"
    config authentication-rule
        edit 1
            set groups "PrimarySecondaryGroup"
            set portal "agentless-portal"
        next
    end
end
```

**7.** Configure one Agentless VPN firewall policy to allow remote users to access the internal network. This policy does not allow traffic initiated from internal network to remote client.

```
config firewall policy
    edit 1
        set name "Agentless VPN firewall policy"
        set srcintf "ssl.root"
        set dstintf "port1"
        set srcaddr "all"
        set dstaddr "192.168.1.0"
        set action accept
        set schedule "always"
        set service "ALL"
        set nat enable
        set groups “PrimarySecondaryGroup”
    next
end
```

<!-- page 3886 -->
**To verify the connection:**

User *radkeith* is a member of both the NPS server and the FAC server.

When the Primary server is up, the user successfully connects to Agentless VPN.

```
# diagnose sniffer packet any 'port 1812' 4 0 l
interfaces=[any]
filters=[port 1812]
2020-05-15 16:26:50.838453 port3 out 192.168.20.5.2374 -> 192.168.20.6.1812: udp 118
2020-05-15 16:26:50.883166 port3 in 192.168.20.6.1812 -> 192.168.20.5.2374: udp 20
2020-05-15 16:26:50.883374 port3 out 192.168.20.5.2374 -> 192.168.20.6.1812: udp 182
2020-05-15 16:26:50.884683 port3 in 192.168.20.6.1812 -> 192.168.20.5.2374: udp 228
```

The access request is sent to the Primary NPS server 192.168.20.6, and the connection is successful.

```
# get vpn ssl monitor
Agentless VPN Login Users:
Index
        User
                        Group
                                                Auth Type
                                                              Timeout
                                                                              From
                                                                                       HTTP
in/out
          HTTPS in/out
0
        radkeith
                       PrimarySecondaryGroup
                                               2(1)
                                                              285
                                                                      192.168.2.202
                                                                                             0/0
   0/0
Agentless VPN sessions:
Index
        User
                   Group
                                           Source IP
                                                         Duration
                                                                         I/O Bytes
Tunnel/Dest IP
```

When the Primary server is down, and the Secondary server is up, the user successfully connects to Agentless VPN again:

```
# diagnose sniffer packet any 'port 1812' 4 0 l
interfaces=[any]
filters=[port 1812]
2020-05-15 16:31:23.016875 port3 out 192.168.20.5.7989 -> 192.168.20.6.1812: udp 118
2020-05-15 16:31:28.019470 port3 out 192.168.20.5.7989 -> 192.168.20.6.1812: udp 118
2020-05-15 16:31:30.011874 port1 out 192.168.2.5.23848 -> 192.168.2.71.1812: udp 118
2020-05-15 16:31:30.087564 port1 in 192.168.2.71.1812 -> 192.168.2.5.23848: udp 20
```

Access request is sent to the Primary NPS server 192.168.20.6, but there was no response. RADIUS authentication falls through to the Secondary FortiAuthenticator 192.168.2.71, and the authentication was accepted. The Agentless VPN connection is established.

```
  # get vpn ssl monitor
  Agentless VPN Login Users:
  Index
         User
                         Group
                                                Auth Type
                                                               Timeout
                                                                               From
                                                                                        HTTP in/out
    HTTPS in/out
  0
         radkeith
                         PrimarySecondaryGroup
                                                 2(1)
                                                                 287
                                                                         192.168.2.202
                                                                                              0/0
      0/0
  Agentless VPN sessions:
Index
        User
                        Group
                                                Source IP
                                                               Duration
                                                                               I/O Bytes
Tunnel/Dest IP
```

<!-- page 3887 -->
### Authenticating to two RADIUS servers concurrently

There are times where users are located on separate RADIUS servers. This may be the case when migrating from an old server to a new one for example. In this scenario, a Windows NPS server and a FortiAuthenticator are configured in the same User Group. The access-request is sent to both servers concurrently. If FortiGate receives an access-accept from either server, authentication is successful.

**To configure the internal and external interfaces:**

**1.** Go to *Network > Interfaces*. **2.** Edit the *port1* interface and set *IP/Network Mask* to *192.168.2.5/24*. **3.** Edit the *port2* interface and set *IP/Network Mask* to *192.168.20.5/24*. **4.** Click *OK*.

**To create a firewall address:**

**1.** Go to *Policy & Objects > Addresses* and select *Address*. **2.** Click *Create new*. **3.** Set *Name* to *192.168.20.0*. **4.** Leave *Type* as *Subnet* **5.** Set IP/*Netmask* to *192.168.20.0/24*. **6.** Click *OK*.

**To configure the first RADIUS server:**

**1.** Go to *User & Authentication > RADIUS Servers* and click *Create New*. **2.** Set *Name* to *win2k16*. **3.** Leave *Authentication method* set to *Default*. The PAP, MS-CHAPv2, and CHAP methods will be tried in order. **4.** Under *Primary Server*, set *IP/Name* to *192.168.20.6* and *Secret* to the shared secret configured on the RADIUS server. **5.** Click *Test Connectivity* to test the connection to the server, and ensure that *Connection status* is *Successful*. **6.** Click *OK*.

**To configure the second RADIUS server:**

**1.** Go to *User & Authentication > RADIUS Servers* and click *Create New*. **2.** Set *Name* to *fac*. **3.** Leave *Authentication method* set to *Default*. The PAP, MS-CHAPv2, and CHAP methods will be tried in order.

<!-- page 3888 -->

**4.** Under *Primary Server*, set *IP/Name* to *192.168.2.71* and *Secret* to the shared secret configured on the RADIUS server. **5.** Click *Test Connectivity* to test the connection to the server, and ensure that *Connection status* is *Successful*. **6.** Click *OK*.

**To configure the user group:**

**1.** Go to *User & Authentication > User Groups* and click *Create New*. **2.** In the *Name* field, enter *dualPrimaryGroup.*. **3.** In the *Remote Groups* area, click *Add*, and from the *Remote Server* dropdown, select *fac*. **4.** Click *Add* again. From the *Remote Server* dropdown select *win2k16* and click *OK*. **5.** Click *OK*, and then click *OK* again.

**To configure Agentless VPN portals:**

**1.** Go to *VPN > Agentless VPN Portals*, and click *Create New*. **2.** Enter a *Name*, such as *agentless-portal*. **3.** Under *Predefined Bookmarks*, click *Create New*, and enter following details:

| **Field** | **Value** |
|---|---|
| Name | Windows Server |
| Type | RDP |
| Host | 192.168.1.114 |
| Port | 3389 |
| Single Sign-On | Disable |
| Username | Set the username to login to Windows Server |
| Password | Set the password to login to Windows Server |
| Port | 3389 |
| Single Sign-On | Disable |

**4.** Click *OK* to save the predefined bookmark. **5.** Click *OK* to save the portal settings. **6.** Create another Agentless VPN Portal and name it as *portal-access-disabled*. **7.** Click *OK*. **8.** Disable Agentless VPN for the newly created portal (that is, `portal-access-disabled`) using CLI:

```
config vpn ssl web portal
    edit "portal-access-disabled"
        set web-mode disable
    next
end
```

<!-- page 3889 -->
**To configure the Agentless VPN settings:**

**1.** Go to *VPN > Agentless VPN Settings*. **2.** Set Agentless VPN to *Enable*. **3.** Set the *Listen on Interface(s)* to *wan1*. **4.** Set *Listen on Port* to *10443*. **5.** Set *Server Certificate* to the authentication certificate. **6.** In *Authentication/Portal Mapping*, select *All Other Users/Groups*, and click *Edit*. **7.** Use *Portal* dropdown to select *portal-access-disabled*. **8.** In *Authentication/Portal Mapping*, click *Create New*. **a.** Set *Users/Groups* to *dualPrimaryGroup*. **b.** Set *Portal* to *agentless-portal*. **c.** Click *OK*. **9.** Click *Apply* to save the Agentless VPN settings.

**To configure Agentless VPN firewall policy:**

**1.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **2.** Set *Name* as *Agentless VPN firewall policy*. **3.** Set *Schedule* to *always* and *Action* to *Accept*. **4.** Set *Incoming Interface* to *Agentless VPN tunnel interface(ssl.root)*. **5.** Choose an *Outgoing Interface*. This example uses *port1*. **6.** Set *Source* to *all* and *User/group* to *dualPrimaryGroup*. **7.** In this example, the *Destination* is the internal, protected subnet *192.168.10.0*. **8.** Set *Service* to *ALL*. **9.** Click *OK*.

**To configure Agentless VPN using the CLI:**

**1.** Configure the internal interface and firewall address:

```
config system interface
    edit "port2"
        set vdom "root"
        set ip 192.168.20.5 255.255.255.0
        set alias "internal"
    next
end
config firewall address
    edit "192.168.20.0"
        set uuid cc41eec2-9645-51ea-d481-5c5317f865d0
        set subnet 192.168.20.0 255.255.255.0
    next
end
```

**2.** Configure the RADIUS server:

<!-- page 3890 -->

```
config user radius
    edit "win2k16"
        set server "192.168.20.6"
        set secret <secret>
    next
    edit "fac"
        set server "192.168.2.71"
        set secret <secret>
    next
end
```

**3.** Add the RADIUS user to the user group:

```
config user group
    edit "dualPrimaryGroup"
        set member "win2k16" “fac”
    next
end
```

**4.** Configure Agentless VPN portal and predefine RDP bookmark for windows server.

```
config vpn ssl web portal
    edit "agentless-portal"
        set web-mode enable
        config bookmark-group
            edit "gui-bookmarks"
                config bookmarks
                    edit "Windows Server"
                        set apptype rdp
                        set host "192.168.1.114"
                        set port 3389
                        set logon-user "your-windows-server-user-name"
                        set logon-password your-windows-server-password
                    next
                end
            next
        end
    next
end
```

**5.** Configure another Agentless VPN portal and disable Agentless VPN on it.

```
config vpn ssl web portal
    edit "portal-access-disabled"
        set web-mode disable
    next
end
```

**6.** Configure Agentless VPN settings:

```
config vpn ssl settings
    set servercert "server_certificate"
    set source-interface "wan1"
    set source-address "all"
    set default-portal "portal-access-disabled"
    config authentication-rule
        edit 1
            set groups "dualPrimaryGroup"
            set portal "agentless-portal"
        next
    end
end
```

<!-- page 3891 -->
**7.** Configure one Agentless VPN firewall policy to allow remote users to access the internal network. This policy does not allow traffic initiated from internal network to remote client.

```
config firewall policy
   edit 1
        set name "Agentless VPN firewall policy"
        set srcintf "ssl.root"
        set dstintf "port1"
        set srcaddr "all"
        set dstaddr "192.168.1.0"
        set action accept
        set schedule "always"
        set service "ALL"
        set nat enable
        set groups “dualPrimaryGroup”
    next
end
```

**To verify the connection:**

User *fackeith* is a member of the FortiAuthenticator server only. User *radkeith* is a member of both the NPS server and the FortiAuthenticator server, but has different passwords on each server.

### Case 1: Connect to the Agentless VPN web portal using a web browser and authentication with user FacAdmin:

```
  # diagnose sniffer packet any 'port 1812' 4 0 l
  interfaces=[any]
  filters=[port 1812]
  2020-05-15 17:21:31.217985 port3 out 192.168.20.5.11490 -> 192.168.20.6.1812: udp 118
  2020-05-15 17:21:31.218091 port1 out 192.168.2.5.11490 -> 192.168.2.71.1812: udp 118
  2020-05-15 17:21:31.219314 port3 in 192.168.20.6.1812 -> 192.168.20.5.11490: udp 20 <--
  access-reject
  2020-05-15 17:21:31.219519 port3 out 192.168.20.5.11490 -> 192.168.20.6.1812: udp 182
  2020-05-15 17:21:31.220219 port3 in 192.168.20.6.1812 -> 192.168.20.5.11490: udp 42
  2020-05-15 17:21:31.220325 port3 out 192.168.20.5.11490 -> 192.168.20.6.1812: udp 119
  2020-05-15 17:21:31.220801 port3 in 192.168.20.6.1812 -> 192.168.20.5.11490: udp 20
2020-05-15 17:21:31.236009 port1 in 192.168.2.71.1812 -> 192.168.2.5.11490: udp 20 <--access-
accept
```

<!-- page 3892 -->
Access is denied by the NPS server because the user does not exist. However, access is accepted by FortiAuthenticator. The end result is the authentication is successful.

```
# get vpn ssl monitor
Agentless VPN Login Users:
Index
        User
                   Group
                                     Auth Type
                                                   Timeout
                                                                   From
                                                                              HTTP in/out
HTTPS in/out
0
        fackeith
                  dualPrimaryGroup
                                     2(1)
                                                    292
                                                               192.168.2.202
                                                                                  0/0
0/0
Agentless VPN sessions:
Index
        User
                   Group
                                          Source IP
                                                        Duration
                                                                        I/O Bytes
Tunnel/Dest IP
```

### Case 2: Connect to the Agentless VPN web portal using a web browser and authenticate with user radkeith:

```
# diagnose sniffer packet any 'port 1812' 4 0 l
interfaces=[any]
filters=[port 1812]
2020-05-15 17:26:07.335791 port1 out 192.168.2.5.17988 -> 192.168.2.71.1812: udp 118
2020-05-15 17:26:07.335911 port3 out 192.168.20.5.17988 -> 192.168.20.6.1812: udp 118
2020-05-15 17:26:07.337659 port3 in 192.168.20.6.1812 -> 192.168.20.5.17988: udp 20 <--access-
accept
2020-05-15 17:26:07.337914 port3 out 192.168.20.5.17988 -> 192.168.20.6.1812: udp 182
2020-05-15 17:26:07.339451 port3 in 192.168.20.6.1812 -> 192.168.20.5.17988: udp 228
2020-05-15 17:26:08.352597 port1 in 192.168.2.71.1812 -> 192.168.2.5.17988: udp 20 <--access-
reject
```

There is a password mismatch for this user on the Secondary RADIUS server. However, even though the authentication was rejected by FortiAuthenticator, it was accepted by Windows NPS. Therefore, the end result is authentication successful.

```
# get vpn ssl monitor
Agentless VPN Login Users:
Index
        User
                   Group
                                    Auth Type
                                                  Timeout
                                                                  From
                                                                              HTTP in/out
HTTPS in/out
0
        radkeith
                  dualPrimaryGroup
                                     2(1)
                                                    290
                                                               192.168.2.202
                                                                                0/0
0/0
Agentless VPN sessions:
Index
        User
                  Group
                                      Source IP
                                                    Duration
                                                                    I/O Bytes
Tunnel/Dest IP
```

## Agentless VPN with local user password policy

This is a sample configuration of Agentless VPN for users with passwords that expire after two days. Users are warned after one day about the password expiring. The password policy can be applied to any local user

<!-- page 3893 -->

password. The password policy cannot be applied to a user group or a local remote user such as LDAP/RADIUS/TACACS+.

In FortiOS 6.2, users are warned after one day about the password expiring and have one day to renew it. If the password expires, the user cannot renew the password and must contact the administrator for assistance.

In FortiOS 6.0/5.6, users are warned after one day about the password expiring and have to renew it. If the password expires, the user can still renew the password.

### Sample topology

### Sample configuration

WAN interface is the interface connected to ISP. This example shows static mode. You can also use DHCP or PPPoE mode. The Agentless VPN connection is established over the WAN interface.

**To configure Agentless VPN using the GUI:**

**1.** Configure the interface and firewall address. The port1 interface connects to the internal network. **a.** Go to *Network > Interfaces* and edit the *wan1* interface. **b.** Set *IP/Network Mask* to *172.20.120.123/255.255.255.0*. **c.** Edit *port1* interface and set *IP/Network Mask* to *192.168.1.99/255.255.255.0*. **d.** Click *OK*. **e.** Go to *Policy & Objects > Address* and create an address for internet subnet *192.168.1.0*. **2.** Configure user and user group. **a.** Go to *User & Authentication > User Definition* to create a local user named agentlessvpnuser1. **b.** Go to *User & Authentication > User Groups* to create a user group named agentlessvpngroup, and add that local user to it. **3.** Configure and assign the password policy using the CLI. **a.** Configure a password policy that includes an expiry date and warning time. The default start time for the password is the time the user was created.

<!-- page 3894 -->

```
config user password-policy
    edit "pwpolicy1"
        set expire-days 2
        set warn-days 1
    next
end
```

**b.** Assign the password policy to the user you just created.

```
config user local
    edit "agentlessvpnuser1"
        set type password
        set passwd-policy "pwpolicy1"
    next
end
```

**4.** Configure Agentless VPN portals. **a.** Go to *VPN > Agentless VPN Portals*, and click *Create New*. **b.** Enter a name, such as *agentless-portal*. **c.** Under *Predefined Bookmarks*, click *Create New*, and enter the following details:

| **Field** | **Value** |
|---|---|
| Name | Windows Server |
| Type | RDP |
| Host | 192.168.1.114 |
| Port | 3389 |
| Single Sign-On | Disable |
| Username | Set the username to log in to Windows Server. |
| Password | Set the password to log in to Windows Server. |
| Port | 3389 |

**d.** Click *OK* to save the predefined bookmark. **e.** Click *OK* to save the portal settings. **f.** Create another Agentless VPN portal and name it *portal-access-disabled*. **g.** Click *OK* to save the portal settings. **h.** Disable Agentless VPN for the newly created portal (that is, *portal-access-disabled*) using CLI:

```
config vpn ssl web portal
    edit "portal-access-disabled"
        set web-mode disable
    next
end
```

**5.** Configure Agentless VPN settings. **a.** Set Agentless VPN to *Enable*. **b.** Set the *Listen on Interface(s)* to *wan1*.

<!-- page 3895 -->

**c.** Set *Listen on Port* to *10443*. **d.** Choose a certificate for *Server Certificate*. The default is *Fortinet_Factory*. **e.** In *Authentication/Portal Mapping*, select *All Other Users/Groups*, and click *Edit*. **f.** Use *Portal* dropdown to select *portal-access-disabled*. **g.** Click *OK*. **h.** In *Authentication/Portal Mapping*, click *Create New*. **i.** Set *Users/Groups* to *agentlessvpngroup*. **ii.** Set *Portal* to *agentless-portal*. **iii.** Click *OK*. **i.** Click *Apply* to save the Agentless VPN settings. **6.** Configure Agentless VPN firewall policy. **a.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **b.** Set *Name* as *Agentless VPN firewall policy*. **c.** Set *Schedule* to *always* and *Action* to *Accept*. **d.** Set *Incoming Interface* to *Agentless VPN tunnel interface(ssl.root)*. **e.** Choose an *Outgoing Interface*. This example uses *port1*. **f.** Set *Source* to *all* and *User/group* to *agentlessvpngroup*. **g.** In this example, the *Destination* is the internal, protected subnet *192.168.10.0*. **h.** Set *Service* to *ALL*. **i.** Click *OK*.

**To configure Agentless VPN using the CLI:**

**1.** Configure the interface and firewall address.

```
config system interface
    edit "wan1"
        set vdom "root"
        set ip 172.20.120.123 255.255.255.0
    next
end
```

**2.** Configure internal interface and protected subnet, then connect the port1 interface to the internal network.

```
config system interface
    edit "port1"
        set vdom "root"
        set ip 192.168.1.99 255.255.255.0
    next
end
config firewall address
    edit "192.168.1.0"
        set subnet 192.168.1.0 255.255.255.0
    next
end
```

**3.** Configure user and user group.

<!-- page 3896 -->

```
config user local
    edit "agentlessvpnuser1"
        set type password
        set passwd your-password
    next
end
config user group
    edit "agentlessvpngroup"
        set member "agentlessvpnuser1"
    next
end
```

**4.** Configure and assign the password policy. **a.** Configure a password policy that includes an expiry date and warning time. The default start time for the password is the time the user was created.

```
config user password-policy
    edit "pwpolicy1"
        set expire-days 2
        set warn-days 1
    next
end
```

**b.** Assign the password policy to the user you just created.

```
config user local
    edit "sslvpnuser1"
        set type password
        set passwd-policy "pwpolicy1"
    next
end
```

**5.** Configure Agentless VPN portal and predefine RDP bookmark for windows server.

```
config vpn ssl web portal
    edit "agentless-portal"
        set web-mode enable
        config bookmark-group
            edit "gui-bookmarks"
                config bookmarks
                    edit "Windows Server"
                        set apptype rdp
                        set host "192.168.1.114"
                        set port 3389
                        set logon-user "your-windows-server-user-name"
                        set logon-password your-windows-server-password
                    next
                end
            next
        end
    next
end
```

<!-- page 3897 -->
**6.** Configure another Agentless VPN portal and disable Agentless VPN on it.

```
config vpn ssl web portal
    edit "portal-access-disabled"
        set web-mode disable
    next
end
```

**7.** Apply the user group to the Agentless VPN portal.

```
config vpn ssl settings
    set servercert "Fortinet_Factory"
    set source-interface "wan1"
    set source-address "all"
    set default-portal "portal-access-disabled"
    config authentication-rule
        edit 1
            set groups "agentlessvpngroup"
            set portal "agentless-portal"
        next
    end
end
```

**8.** Configure one Agentless VPN firewall policy to allow remote user to access the internal network. This policy does not allow traffic initiated from internal network to remote client.

```
config firewall policy
    edit 1
        set name "Agentless VPN firewall policy"
        set srcintf "ssl.root"
        set dstintf "port1"
        set action accept
        set srcaddr "all"
        set dstaddr "192.168.1.0"
        set schedule "always"
        set service "ALL"
        set nat enable
        set groups "LDAP-USERGRP"
    next
end
```

**To see the results of web portal:**

**1.** From a remote device, use a web browser to log into the Agentless VPN web portal *http://172.20.120.123:10443*. **2.** Log in using the *agentlessvpnuser1* credentials. When the warning time is reached, the user is prompted to enter a new password. In FortiOS 6.2, when the password expires, the user cannot renew the password and must contact the administrator. In FortiOS 6.0/5.6, when the password expires, the user can still renew the password.

<!-- page 3898 -->

**To check the Agentless VPN connection using the GUI:**

**1.** On FortiGate, go to *Dashboard > Agentless VPN Monitor* to verify the list of Agentless VPN users. If the Agentless VPN Monitor is hidden, click *+* under the *Dashboard*, search for *Agentless VPN Monitor*, and add it to the display. **2.** Go to *Log & Report > System Events*, and use the dropdown to select *VPN Events* to view VPN logs.

**To check that login failed due to password expired on GUI:**

**1.** Go to *Log & Report > System Events* and select the *VPN Events* card to see the Agentless VPN alert labeled `ssl-login-fail`. **2.** Click *Details* to see the log details about the *Reason*`sslvpn_login_password_expired`.

**To check the Agentless web portal login using the CLI:**

```
get vpn ssl monitor
Agentless VPN Login Users:
 Index
         User
                      Auth Type
                                  Timeout
                                             From
                                                           HTTP in/out
                                                                         HTTPS in/out
 0
         agentlessvpnuser1
                            1(1)
                                        229
                                                  10.1.100.254
                                                                 0/0
                                                                               0/0
Agentless VPN sessions:
 Index
         User
                 Source IP
                                Duration
                                                I/O Bytes
                                                               Tunnel/Dest IP
```

**To check the FortiOS login password expired event log:**

```
FG201E4Q17901354 # execute log
                                filter category event
FG201E4Q17901354 # execute log
                                filter field subtype vpn
FG201E4Q17901354 # execute log
                                filter field action ssl-login-fail
FG201E4Q17901354 # execute log
                                display
1: date=2019-02-15 time=10:57:56 logid="0101039426" type="event" subtype="vpn" level="alert"
vd="root" eventtime=1550257076 logdesc="SSL VPN login fail" action="ssl-login-fail"
tunneltype="ssl-web" tunnelid=0 remip=10.1.100.254 user="u1" group="g1" dst_host="N/A"
reason="sslvpn_login_password_expired" msg="SSL user failed to logged in"
```

## Agentless VPN multi-realm

This sample shows how to create a multi-realm Agentless VPN that provides different portals for different user groups.

<!-- page 3899 -->

### Sample topology

### Sample configuration

WAN interface is the interface connected to ISP. This example shows static mode. You can also use DHCP or PPPoE mode. The Agentless VPN connection is established over the WAN interface.

**To configure Agentless VPN using the GUI:**

**1.** Configure the interface and firewall address. The port1 interface connects to the internal network. **a.** Go to *Network > Interfaces* and edit the *wan1* interface. **b.** Set *IP/Network Mask* to *172.20.120.123/255.255.255.0*. **c.** Edit *port1* interface and set *IP/Network Mask* to *192.168.1.99/255.255.255.0*. **d.** Click *OK*. **e.** Go to *Policy & Objects > Address* and create an address for internet *QA_subnet* with subnet *192.168.1.0/24* and *HR_subnet* with subnet *10.1.100.0/24*. **2.** Configure user and user group. **a.** Go to *User & Authentication > User Definition* to create local users *qa-user1* and *hr-user1*. **b.** Go to *User & Authentication > User Groups* to create separate user groups for web-only and full-access portals:

- *QA_group* with member *qa-user1*.

- *HR_group* with the member *hr-user1*. **3.** Configure Agentless VPN portal. **a.** Go to *VPN > Agentless VPN Portals* to create portal *qa-tunnel*, and complete other configurations, such as Bookmarks, as required. **b.** Create another portal named *hr-web* with its own bookmark configuration. **c.** Create another portal named *portal-access-disabled*, and disable Agentless VPN on it using CLI:

```
config vpn ssl web portal
    edit "portal-access-disabled"
        set web-mode disable
    next
end
```

**4.** Configure Agentless VPN realms. **a.** Go to *System > Feature Visibility* to enable *Agentless VPN Realms*. **b.** Go to *VPN > Agentless VPN Realms* to create realms for *qa* and *hr*.

<!-- page 3900 -->

**c.** (Optional) To access each realm with FQDN instead of the default URLs *https://172.20.120.123:10443/hr* and *https://172.20.120.123:10443/qa*, you can configure a virtual-host for the realm in the CLI.

```
config vpn ssl web realm
    edit hr
        set virtual-host hr.mydomain.com
    next
    edit qa
        set virtual-host qa.mydomain.com
    next
end
```

Where `mydomain.com` is the name of your domain. Ensure FQDN resolves to the FortiGate wan1 interface and that your certificate is a wildcard certificate. **5.** Configure Agentless VPN settings. **a.** Go to *VPN > Agentless VPN Settings*. **b.** Enable *Agentless VPN* status. **c.** For *Listen on Interface(s)*, select *wan1*. **d.** Set *Listen on Port* to *10443*. **e.** Choose a certificate for *Server Certificate*. The default is *Fortinet_Factory*. **f.** In *Authentication/Portal Mapping All Other Users/Groups*, set the *Portal* to *portal-access-disabled*. **g.** Create new *Authentication/Portal Mapping* for group *QA_group* mapping portal *qa-tunnel*. **h.** Specify the realm *qa*. **i.** Add another entry for group *HR_group* mapping portal *hr-web*. **j.** Specify the realm *hr*. **6.** Configure Agentless VPN firewall policy. **a.** Go to *Policy & Objects > Firewall Policy*. **b.** Create a firewall policy for QA access. **c.** Fill in the firewall policy name. In this example, *QA agentlessvpn access*. **d.** Incoming interface must be *Agentless VPN tunnel interface (ssl.root)*. **e.** Choose an *Outgoing Interface*. In this example, *port1*. **f.** Set the *Source* to *all* and *User/group* to *QA_group*. **g.** In this example, the *Destination* is the internal protected subnet *QA_subnet*. **h.** Set *Schedule* to *always*, *Service* to *ALL*, and *Action* to *Accept*. **i.** Click *OK*. **j.** Create a firewall policy for HR access. **k.** Fill in the firewall policy name. In this example, *HR agentlessvpn access*. **l.** Incoming interface must be *Agentless VPN tunnel interface (ssl.root)*. **m.** Choose an *Outgoing Interface*. In this example, *port1*. **n.** Set the *Source* to *all* and *User/group* to *HR_group*. **o.** In this example, the *Destination* is the internal protected subnet *HR_subnet*. **p.** Set *Schedule* to *always*, *Service* to *ALL*, and *Action* to *Accept*. **q.** Click *OK*.

<!-- page 3901 -->

**To configure Agentless VPN using the CLI:**

**1.** Configure the interface and firewall address.

```
config system interface
    edit "wan1"
        set vdom "root"
        set ip 172.20.120.123 255.255.255.0
    next
end
```

**2.** Configure internal interface and protected subnet, then connect the port1 interface to the internal network.

```
config system interface
    edit "port1"
        set vdom "root"
        set ip 192.168.1.99 255.255.255.0
    next
end
config firewall address
    edit "QA_subnet"
        set subnet 192.168.1.0 255.255.255.0
    next
    edit "HR_subnet"
        set subnet 10.1.100.0 255.255.255.0
    next
end
```

**3.** Configure user and user group.

```
config user local
    edit "qa_user1"
        set type password
        set passwd your-password
    next
end
config user group
    edit "QA_group"
        set member "qa_user1"
    next
end
config user local
    edit "hr_user1"
        set type password
        set passwd your-password
    next
end
config user group
    edit "HR_group"
        set member "hr_user1"
    next
end
```

<!-- page 3902 -->
**4.** Configure Agentless VPN web portal each for HR and QA. Create another portal with Agentless VPN disabled.

```
config vpn ssl web portal
    edit "portal-access-disabled"
        set web-mode disable
    next
    edit "qa-portal"
        set web-mode enable
        config bookmark-group
            edit "gui-bookmarks"
                       config bookmarks
                       ...
            next
        end
    next
    edit "hr-portal"
        set web-mode enable
        config bookmark-group
            edit "gui-bookmarks"
                       config bookmarks
                       ...
            next
        end
    next
end
```

**5.** Configure Agentless VPN realms.

```
config vpn ssl web realm
    edit hr
        set virtual-host hr.mydomain.com
    next
    edit qa
        set virtual-host qa.mydomain.com
    next
end
```

The set virtual-host setting is optional. For example:

```
config vpn ssl web realm
    edit hr
    next
    edit qa
    next
end
```

**6.** Configure Agentless VPN settings.

<!-- page 3903 -->

```
config vpn ssl settings
    set banned-cipher SHA1 SHA256 SHA384
    set servercert "Fortinet_Factory"
    set login-attempt-limit 0
    set port 10443
    set source-interface "port1"
    set source-address "all"
    set default-portal "portal-access-disabled"
    config authentication-rule
        edit 1
            set groups "HR_group"
            set portal "hr-portal"
            set realm "hr"
        next
        edit 2
            set groups "QA_group"
            set portal "qa-portal"
            set realm "qa"
        next
    end
end
```

**7.** Configure two Agentless VPN firewall policies to allow remote QA user to access internal QA bookmark network and HR user to access HR bookmark network.

```
config firewall policy
    edit 1
        set name "QA sslvnpn access"
        set srcintf "ssl.root"
        set dstintf "port1"
        set srcaddr "all"
        set dstaddr "QA_subnet"
        set action accept
        set schedule "always"
        set service "ALL"
        set groups “QA_group”
    next
    edit 2
        set name "HR sslvpn access"
        set srcintf "ssl.root"
        set dstintf "port1"
        set srcaddr "all"
        set dstaddr "HR_subnet"
        set action accept
        set schedule "always"
        set service "ALL"
        set groups “HR_group”
    next
end
```

<!-- page 3904 -->
**To see the results for HR and QA users:**

**1.** In a web browser, log in to the portal https://172.20.120.123:10443/hr and https://172.20.120.123:10443/qa using the credentials you've set up. **2.** Alternatively, if a virtual-host is specified, use the FQDN defined for the realm (hr.mydomain.com or qa.mydomain.com).

**To check the Agentless VPN connection using the GUI:**

**1.** On FortiGate, go to *Dashboard > Agentless VPN Monitor* to verify the list of Agentless VPN users. If the Agentless VPN Monitor is hidden, click *+* under the *Dashboard*, search for *Agentless VPN Monitor*, and add it to the display. **2.** Go to *Log & Report > System Events*, and use the dropdown to select *VPN Events* to view VPN logs.

## NAS-IP support per Agentless VPN realm

For RADIUS authentication and authorization, the RADIUS client (the FortiGate) passes the username, password, and NAS-IP to the RADIUS server in its access request. The RADIUS server authenticates and authorizes based on this information. Each RADIUS server can be configured with multiple NAS-IPs for authenticating different groups and NAS clients.

On the FortiGate, configuring the NAS-IP in the realm settings overrides the RADIUS server setting, allowing multiple NAS-IPs to be mapped to the same RADIUS server.

In this example, the user wants to present one FortiGate VDOM with different NAS-IPs to a single RADIUS server based on specific rules.

**To configure Agentless VPN to use NAS-IP in the realm settings:**

**1.** Configure a RADIUS user and add it to a group:

```
config user radius
    edit "fac150"
        set server "172.16.200.150"
        set secret ********
        set nas-ip 172.16.200.2
        config accounting-server
            edit 1
                set status enable
                set server "172.16.200.150"
                set secret ********
            next
        end
    next
end
config user group
    edit "radgrp"
        set member "fac150"
    next
end
```

<!-- page 3905 -->
**2.** Configure a realm for the user with a different NAS-IP:

```
config vpn ssl web realm
    edit "realm1"
        set login-page '.......'
        set radius-server "fac150"
        set nas-ip 10.1.100.2
    next
end
```

**3.** Configure Agentless VPN with an authentication rule that includes the user group and the realm:

```
config vpn ssl settings
    ...
    config authentication-rule
        edit 1
            set groupd "radgrp"
            set portal "testportal1"
            set realm "realm1"
        next
    end
end
```

**4.** Create a firewall policy:

```
config firewall policy
    edit 1
        set name "sslvpn1"
        ...
        set srcintf "ssl.vdom1"
        set groups "radgrp"
    next
end
```

Because the RADIUS server and NAS-IP are specified in realm1, its NAS-IP is used for authentication.

<!-- page 3906 -->

## Agentless VPN with Okta as SAML IdP

In this configuration, the FortiGate acts as a SAML service provider (SP) requesting authentication from Okta, which acts as a SAML identity provider (IdP). The following shows the topology in this configuration:

The authentication process is as follows in this deployment:

**1.** The user initiates an Agentless VPN request to the FortiGate using its web browser. **2.** The FortiGate sends the browser POST redirect to web browser. **3.** User's web browser redirects the SAML authentication request to Okta. **4.** The user authenticates with Okta using their credentials. **5.** Okta sends a SAML assertion that contains the user and group authentication in a POST redirect to the Agentless VPN login page. **6.** User's browser sends the redirected Okta request that contains the SAML assertion to the FortiGate. **7.** The FortiGate consumes the assertion and provides the user with access to resources based on the defined firewall security policy.

The example assumes that you already have an Okta account. This example uses users locally defined within the Okta directory and does not include LDAP mapping. The instructions describe the steps that you take if using the free Okta developer edition.

The following certificates are used:

<!-- page 3907 -->

| **Certificate** | **Description** |
|---|---|
| SP certificate | This is the certificate used to sign the SAML messages originating from the SP to the IdP. This is configured on the FortiGate by the following CLI setting: `config user saml` `edit <profile>` `set cert <local certificate>` `next` `end` The certificate will be used by the SAML IdP (Okta) to verify the SP connection, so the certificate must be uploaded into Okta. |
| IdP certificate | This is the certificate used to sign the SAML response originating from the IdP. This must be trusted by the SP in order to verify the identity of the messages from the IdP. In this example, the certificate is provided by Okta. To upload this remote certificate into the FortiGate, follow the instructions in Remote certificate on page 4452. To use the certificate in your SAML SSO settings: `config user saml` `edit <profile>` `set idp-cert <Okta certificate>` `next` `end` |
| Agentless VPN server certificate | This certificate identifies the Agentless VPN portal when a remote client connects to the FortiGate using its browser. This is configured in the CLI as follows: `config vpn ssl settings` `set servercert <server certificate>` `end` When this is not specified, then the Fortinet factory self-signed certificate is used. |

**To configure Okta for Agentless VPN with FortiOS:**

**1.** Log in to the Okta portal as the registered admin user. **2.** Add the FortiGate application: **a.** Go to *Applications*. **b.** Click *Applications*, then click *Create App Integration*. **c.** Click *SAML 2.0*, then *Next*. **d.** Configure SAML settings:

<!-- page 3908 -->

**i.** Proceed through the application creation wizard. In the *Single sign on URL* field, enter https://<FortiGate IP address>:<port>/remote/saml/login/. In this example, it is https://10.0.3.254:10443/remote/saml/login/. **ii.** Enable *Use this for Recipient URL and Destination URL*. **iii.** In the *Audience URI (SP Entity ID)* field, enter the https://<FortiGate IP address>:<port>/remote/saml/metadata/. In this example, it is https://10.0.3.254:10443/remote/saml/metadata/. **iv.** Click *Download Okta Certificate* to download the Okta certificate to your machine. You will provide this certificate to the FortiGate. **v.** Click *Show Advanced Settings*. From the *Response* dropdown list, select *Signed*. **vi.** From the *Assertion Signature* dropdown list, select *Signed*. **vii.** In the *Single Logout URL* field, enter https://<FortiGate IP address>:<port>/remote/saml/logout/. In this example, it is https://10.0.3.254:10443/remote/saml/logout/. **viii.** In the *SP Issuer* field, enter https://<FortiGate IP address>:<port>/remote/saml/metadata/. In this example, it is https://10.0.3.254:10443/remote/saml/metadata/. **ix.** In the *Signature Certificate* field, first download the Fortinet_Factory certificate by logging into FortiOS, going to *System > Local Certificate*, then browsing to and uploading the FortiGate certificate. Okta uses this to authenticate the SAML SP.

**e.** Under *ATTRIBUTE STATEMENTS* and *GROUP ATTRIBUTE STATEMENTS*, define attribute mappings for Okta to use in SAML assertion. In this example, the following is entered as a attribute statement and a group attribute statement, respectively:

- username, with value user.login

- group, with *Matches regex* filter

<!-- page 3909 -->

**f.** On the *Feedback* step, select *I'm an Okta customer adding an internal app*. **g.** Select *This is an internal app that we have created*. **h.** Click *Finish*. **3.** Go to *Directory > People*. **4.** Click *Add Person*. **5.** Enter the person's details as desired. Click *Save*.

**6.** Add a group: **a.** Go to *Directory > Groups*. **b.** Click *Add Group*. **c.** Enter the desired name, then click *Add Group*. In this example, the name is corporate-saml. **d.** Select the newly added group, then click *Assign People*. **e.** Add the person that you created as a member of the new group. Click *Save*. **7.** Assign the group to the FortiGate application:

<!-- page 3910 -->

**a.** Go to *Applications > FortiGate application > Assignments*. **b.** From the *Assign* dropdown list, select *Assign to Groups*. **c.** Assign the group that you created to the FortiGate application. **8.** To view the SAML setup instructions, do the following: **a.** Click the newly created application's name. **b.** Click *Sign On*. **c.** Go to *View SAML Setup Instructions*. Note down the *Identity Provider Single Sign-On URL*, *Identity* *Provider Single Logout URL*, and *Identity Provider Issuer* values. **9.** Download the Okta certificate and upload it to FortiOS: **a.** From *View SAML Setup Instructions*, download the certificate. **b.** In FortiOS, go to *System > Certificates*. **c.** From the *Create/Import* dropdown list, select *Remote Certificate*. **d.** Click *Upload* and upload the downloaded Okta certificate.

**To configure the FortiGate:**

**1.** Configure the FortiGate SP to be a SAML user:

```
config user saml
    edit "okta-idp"
        set cert "Fortinet_Factory"
        set entity-id "https://10.0.3.254:10443/remote/saml/metadata/"
        set single-sign-on-url "https://10.0.3.254:10443/remote/saml/login"
        set single-logout-url "https://10.0.3.254:10443/remote/saml/logout"
        set idp-entity-id "http://www.okta.com/exk103foxaa8gk5qy4x7"
        set idp-single-sign-on-url "https://fortinet01.okta.com/app/fortinetorg878484_
fortigate_1/exk103foxaa8gk5qy4x7/sso/saml"
        set idp-single-logout-url "https://fortinet01.okta.com/app/fortinetorg878484_
fortigate_1/exk103foxaa8gk5qy4x7/slo/saml"
        set idp-cert "Okta-IDP_Certificate"
        set user-name "username"
        set group-name "group"
    next
end
```

**2.** Configure user group assertion on Okta as part of the SAML assertion attributes. It is important that the group attribute value received is locally matched with the `group-name` value:

```
config user group
    edit "corporate-saml"
        set member "okta-idp"
        config match
            edit 1
                set server-name "okta-idp"
                set group-name "corporate-saml"
            next
        end
    next
end
```

<!-- page 3911 -->
**3.** Go to *VPN > Agentless VPN Settings*. Configure VPN settings as desired.

**4.** Configure a local or RADIUS user as a backup. This setting also provides a login web user with a choice of local or SSO login. **5.** Go to *Policy and Objects > Firewall Policies*. Configure a policy as desired. **6.** Increase the global authentication timeout period to allow users to fill in their credentials in time. The default timeout is five seconds:

```
config system global
    set remoteauthtimeout 60
end
```

**To test the configuration:**

**1.** Install the SAML-tracer plugin to Firefox browser. **2.** In Firefox, go to the FortiOS Agentless VPN login page. In this example, this is https://10.0.3.254:10443. **3.** Open the SAML tracer. **4.** The browser redirects to the Okta SAML login page. Enter the Okta credentials, then click *Sign in*. **5.** Upon successful authentication, the browser redirects to the authenticated Agentless VPN page. If authentication does not succeed, review the SAML tracer to confirm the SAML assertion attributes that are passed during the authentication session. Select the POST message with the SAML information. On the SAML tab, confirm the username and group attributes.

<!-- page 3912 -->

**To troubleshoot the configuration:**

You can view FortiOS event logs in *Log & Report > Events* to verify successful authentication and user group allocation.

You can also run the `diagnose debug application samld -1` command to verify that the SAML IdP sent the correct information. The following shows example output for this scenario:

## Agentless VPN with Microsoft Entra SSO integration

You can use SAML single sign-on to authenticate Agentless VPN users against Microsoft Entra ID, using similar SSL VPN web mode configuration. See:

- Configuring SAML SSO login for SSL VPN with Entra ID acting as SAML IdP

- Tutorial: Microsoft Entra SSO integration with FortiGate SSL VPN
