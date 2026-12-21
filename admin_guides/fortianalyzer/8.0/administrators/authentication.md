---
product: "FortiAnalyzer"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/96349350-e847-11f1-831c-8acd96f18539/FortiAnalyzer-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/8.0.3/administration-guide"
chapter: "Administrators"
title: "Authentication"
pages: [634, 649]
---

# Authentication

<!-- page 634 -->

The FortiAnalyzer system supports authentication of administrators locally, remotely with RADIUS, LDAP, or TACACS+ servers, and using PKI. Remote authentication servers can also be added to authentication groups that administrators can use for authentication.

Security Assertion Markup Language (SAML) authentication can be enabled across all Security Fabric devices, enabling smooth movement between devices for the administrator. FortiAnalyzer can play the role of the identity provider (IdP) or the service provider (SP) when an external identity provider is available. See SAML admin authentication on page 643.

To use PKI authentication, you must configure the authentication before you create the administrator accounts. See Public Key Infrastructure on page 634 for more information.

To use remote authentication servers, you must configure the appropriate server entries in the FortiAnalyzer unit for each authentication server in your network. New LDAP remote authentication servers can be added and linked to all ADOMs or specific ADOMs. See LDAP servers on page 637, RADIUS servers on page 639, TACACS+ servers on page 641, and Remote authentication server groups on page 642 for more information.

If authentication fails, the FortiAnalyzer provides a generic error message indicating that there was an authentication error, and does not disclose which field contains the error.

## Public Key Infrastructure

Public Key Infrastructure (PKI) authentication uses X.509 certificate authentication library that takes a list of peers, peer groups, and user groups and returns authentication successful or denied notifications. Administrators only need a valid X.509 certificate for successful authentication; no username or password is necessary.

To use PKI authentication for an administrator, you must configure the authentication before you create the administrator accounts. You will also need the following certificates:

- an X.509 certificate for the FortiManager administrator (administrator certificate)

- an X.509 certificate from the Certificate Authority (CA) which has signed the administrator’s certificate (CA Certificate)

For more information on the CSR generation process, see Local certificates on page 568.

**To get the CA certificate:**

**1.** Log into your FortiAuthenticator. **2.** Go to *Certificate Management > Certificate Authorities > Local CAs*. **3.** Select the certificate and select *Export* in the toolbar to save the `ca_fortinet.com` CA certificate to your management computer. The saved CA certificate’s filename is `ca_fortinet.com.crt`.

<!-- page 635 -->

**To get the administrator certificate:**

**1.** Log into your FortiAuthenticator. **2.** Go to *Certificate Management > End Entities > Users.* **3.** Select the certificate and select *Export* in the toolbar to save the administrator certificate to your management computer. The saved CA certificate’s filename is `admin_fortinet.com.p12`. This PCKS#12 file is password protected. You must enter a password on export.

**To import the administrator certificate into your browser:**

**1.** In Mozilla Firefox, go to *Options > Advanced > Certificates > View Certificates > Import*. **2.** Select the file `admin_fortinet.com.p12` and enter the password used in the previous step.

**To import the CA certificate into the FortiAnalyzer:**

**1.** Log into your FortiAnalyzer. **2.** Go to *System Settings > Certificates*. **3.** Click *Create New/Import > CA Certificate*, and browse for the `ca_fortinet.com.crt` file you saved to your management computer, or drag and drop the file onto the dialog box. The certificate is displayed as *CA_* *Cert_1*.

**To create a new PKI administrator account:**

**1.** Go to *System Settings > Administrators*. **2.** Click *Create New*. The *Create New Administrator* pane opens. See Creating administrators on page 617 for more information. **3.** Select *PKI* for the *Admin Type*. **4.** Enter a comment in the *Subject* field for the PKI administrator. **5.** Select the CA certificate from the dropdown list in the *CA* field. **6.** Click *OK* to create the new administrator account.

PKI authentication must be enabled via the FortiAnalyzer CLI with the following commands:

```
config system global
   set clt-cert-req enable
end
```

When connecting to the FortiAnalyzer GUI, you must use HTTPS when using PKI certificate authentication.

When `clt-cert-req` is set to optional, the user can use certificate authentication or user credentials for GUI login.

<!-- page 636 -->

## Managing remote authentication servers

The FortiAnalyzer system supports remote authentication of administrators using LDAP, RADIUS, and TACACS+ remote servers. To use this feature, you must configure the appropriate server entries for each authentication server in your network, see LDAP servers on page 637, RADIUS servers on page 639, and TACACS+ servers on page 641 for more information.

Remote authentication servers can be added, edited, deleted, and added to authentication groups (CLI only).

Go to *System Settings > Remote Authentication Server* to manage remote authentication servers.

The following options are available:

| **Create New** | Add an LDAP, RADIUS, or TACACS+ remote authentication server. See LDAP servers on page 637, RADIUS servers on page 639, and TACACS+ servers on page 641. |
|---|---|
| **Edit** | Edit the selected remote authentication server. See Editing remote authentication servers on page 636. |
| **Delete** | Delete the selected remote authentication server or servers. See Deleting remote authentication servers on page 637. |
| **More** | Includes the following additional options: • Edit in CLI |

The following information is displayed:

| **Name** | The name of the server. |
|---|---|
| **Type** | The server type: *LDAP*, *RADIUS*, or *TACACS+*. |
| **ADOM** | The administrative domain(s) which are linked to the remote authentication server. |
| **Details** | Details about the server, such as the IP address. |

### Editing remote authentication servers

To edit a remote authentication server, you must be logged in to an account with sufficient privileges, or as a super user administrator. The server's name cannot be edited.

<!-- page 637 -->

**To edit a remote authentication server:**

**1.** Go to *System Settings > Remote Authentication Server*. **2.** Double-click on a server, right-click on a server and then select *Edit* from the menu, or select the server then click *Edit* in the toolbar. The *Edit Server* pane for that server type opens. **3.** Edit the settings as required, and then select *OK* to apply the changes. See LDAP servers on page 637, RADIUS servers on page 639, and TACACS+ servers on page 641 for more information.

### Deleting remote authentication servers

To delete a remote authentication server or servers, you must be logged in to an account with sufficient privileges, or as a super user administrator.

**To delete a remote authentication server or servers:**

**1.** Go to *System Settings > Remote Authentication Server*. **2.** Select the server or servers you need to delete. **3.** Click *Delete* in the toolbar, or right-click and select *Delete*. **4.** Select *OK* in the confirmation box to delete the server or servers.

## LDAP servers

Lightweight Directory Access Protocol (LDAP) is an Internet protocol used to maintain authentication data that may include departments, people, groups of people, passwords, email addresses, and printers. LDAP consists of a data-representation scheme, a set of defined operations, and a request/response network.

If you have configured LDAP support and an administrator is required to authenticate using an LDAP server, the FortiAnalyzer unit sends the administrator’s credentials to the LDAP server for authentication. If the LDAP server can authenticate the administrator, they are successfully authenticated with the FortiAnalyzer unit. If the LDAP server cannot authenticate the administrator, the FortiAnalyzer unit refuses the connection.

When configuring an LDAP connection to an Active Directory server, an administrator must provide Active Directory user credentials.

- To secure this connection, use LDAPS on both the Active Directory server and FortiAnalyzer.

- Apply the principle of least privilege. For the LDAP regular bind operation, do not use credentials that provide full administrative access to the Windows server when using credentials.

To use an LDAP server to authenticate administrators, you must configure the server before configuring the administrator accounts that will use it.

<!-- page 638 -->

**To add an LDAP server:**

**1.** Go to *System Settings > Remote Authentication Server*. **2.** Select *Create New > LDAP Server* from the toolbar. The *New LDAP Server* pane opens.

**3.** Configure the following settings, and then click *OK* to add the LDAP server.

| **Name** | Enter a name to identify the LDAP server. |
|---|---|
| **Server Name/IP** | Enter the IP address or fully qualified domain name of the LDAP server. |
| **Port** | Enter the port for LDAP traffic. The default port is 389. |
| **Common Name Identifier** | The common name identifier for the LDAP server. Most LDAP servers use `cn`. However, some servers use other common name identifiers such as `UID`. |
| **Distinguished Name** | The distinguished name is used to look up entries on the LDAP server. The distinguished name reflects the hierarchy of LDAP database object classes above the common name identifier. Clicking the *query* *distinguished name* icon will query the LDAP server for the name and open the *LDAP Distinguished Name Query* window to display the results. |
| **Bind Type** | Select the type of binding for LDAP authentication: *Simple*, *Anonymous*, or *Regular*. |

| **User DN** | When the *Bind Type* is set to *Regular*, enter the user DN. |
|---|---|
| **Password** | When the *Bind Type* is set to *Regular*, enter the password. |

| **Secure Connection** | Select to use a secure LDAP server connection for authentication. When configuring LDAP settings with a secure connection, certificates signed using the sha1RSA algorithm are not accepted; use supported algorithms such as sha256RSA instead. |
|---|---|

> When configuring LDAP settings with a secure connection, certificates signed using the sha1RSA algorithm are not accepted; use supported algorithms such as sha256RSA instead.

<!-- page 639 -->

| **Protocol** | When *Secure Connection* is enabled, select either LDAPS or STARTTLS. |
|---|---|
| **Certificate** | When *Secure Connection* is enabled, select the certificate from the dropdown list. |

| **ADOM** | Choose the ADOMs that this server will be linked to for reporting: *All* *ADOMs* (default), or *Specify* for specific ADOMs. |
|---|---|
| **Advanced Options** |  |

| **adom-attr** | Specify an attribute for the ADOM. |
|---|---|
| **attributes** | Specify the attributes such as *member*, *uniquemember*, or *memberuid*. |
| **filter** | Specify the filter in the format `(objectclass=*)` |
| **group** | Specify the name of the LDAP group. |
| **memberof-attr** | Specify the value for this attribute. This value must match the attribute of the group in LDAP Server. All users part of the LDAP group with the attribute matching the *memberof-attr* will inherit the administrative permissions specified for this group. |
| **profile-attr** | Specify the attribute for this profile. |
| **secondary-server** | Specify a secondary server. |
| **ssl-protocol** | Set the lowest SSL protocol version for connection to LDAP server. By default, this will follow the global SSL protocol, which is configured in the CLI using the following command: `config system global` `set global-ssl-protocol {sslv3 \| tlsv1.0 \| tlsv1.1 \| tlsv1.2` `\| tlsv1.3}` `end` For more information, see the FortiAnalyzer CLI Reference. |
| **tertiary-server** | Specify a tertiary server. |

**Match FortiAnalyzer users from the LDAP server**

You can create a remote administrator on FortiAnalyzer with the *Match all users on remote server* option enabled to automatically add all users from a LDAP server. All users specified in the *Distinguished Name* field in the LDAP server will be added as FortiManager users with the specified Admin Profile. See Creating administrators on page 617

## RADIUS servers

Remote Authentication Dial-in User (RADIUS) is a user authentication and network-usage accounting system. When users connect to a server they type a user name and password. This information is passed to a RADIUS server, which authenticates the user and authorizes access to the network.

<!-- page 640 -->

You can create or edit RADIUS server entries in the server list to support authentication of administrators. When an administrator account’s type is set to RADIUS, the FortiAnalyzer unit uses the RADIUS server to verify the administrator password at log on. The password is not stored on the FortiAnalyzer unit.

To use a RADIUS server to authenticate administrators, you must configure the server before configuring the administrator accounts that will use it.

**To add a RADIUS server:**

**1.** Go to *System Settings > Remote Authentication Server*. **2.** Select *Create New > RADIUS Server* from the toolbar. The *New RADIUS Server* pane opens.

**3.** Configure the following settings, and then click *OK* to add the RADIUS server.

| **Name** | Enter a name to identify the RADIUS server. |
|---|---|
| **Server Name/IP** | Enter the IP address or fully qualified domain name of the RADIUS server. |
| **Port** | Enter the port for RADIUS traffic. The default port is 1812. Some RADIUS servers use port 1645. |
| **Server Secret** | Enter the RADIUS server secret. Click the eye icon to Show or Hide the server secret. |
| **Test Connectivity** | Click *Test Connectivity* to test the connectivity with the RADIUS server. Shows success or failure. |
| **Test User Credentials** | Click *Test User Credentials* to test the user credentials. Shows success or failure. |
| **Secondary Server Name/IP** | Enter the IP address or fully qualified domain name of the secondary RADIUS server. |
| **Secondary Server Secret** | Enter the secondary RADIUS server secret. |
| **Authentication Type** | Select the authentication type the RADIUS server requires. If you select the default *ANY*, FortiAnalyzer tries all authentication types. |

<!-- page 641 -->

> **Advanced Options**

| nas-ip | nas-ip | Specify the IP address for the Network Attached Storage (NAS). |
|---|---|---|

## TACACS+ servers

Terminal Access Controller Access-Control System (TACACS+) is a remote authentication protocol that provides access control for routers, network access servers, and other network computing devices via one or more centralized servers. It allows a client to accept a user name and password and send a query to a TACACS authentication server. The server host determines whether to accept or deny the request and sends a response back that allows or denies network access to the user. The default TCP port for a TACACS+ server is 49.

If you have configured TACACS+ support and an administrator is required to authenticate using a TACACS+ server, the FortiAnalyzer unit contacts the TACACS+ server for authentication. If the TACACS+ server can authenticate the administrator, they are successfully authenticated with the FortiAnalyzer unit. If the TACACS+ server cannot authenticate the administrator, the connection is refused by the FortiAnalyzer unit.

To use a TACACS+ server to authenticate administrators, you must configure the server before configuring the administrator accounts that will use it.

**To add a TACACS+ server:**

**1.** Go to *System Settings > Remote Authentication Server*. **2.** Select *Create New > TACACS+ Server* from the toolbar. The *New TACACS+ Server* pane opens.

**3.** Configure the following settings, and then click *OK* to add the TACACS+ server.

| **Name** | Enter a name to identify the TACACS+ server. |
|---|---|
| **Server Name/IP** | Enter the IP address or fully qualified domain name of the TACACS+ server. |
| **Port** | Enter the port for TACACS+ traffic. The default port is 49. |
| **Server Key** | Enter the key to access the TACACS+ server. The server key can be a maximum of 16 characters in length. |
| **Authentication Type** | Select the authentication type the TACACS+ server requires. If you select the default *ANY*, FortiAnalyzer tries all authentication types. |

<!-- page 642 -->

## Remote authentication server groups

Remote authentication server groups can be used to extend wildcard administrator access. Normally, a wildcard administrator can only be created for a single server. If multiple servers of different types are grouped, a wildcard administrator can be applied to all of the servers in the group.

Multiple servers of the same type can be grouped to act as backups - if one server fails, the administrator can still be authenticated by another server in the group.

To use a server group to authenticate administrators, you must configure the group before configuring the administrator accounts that will use it.

Remote authentication server groups can only be managed using the CLI. For more information, see the *FortiAnalyzer CLI Reference*.

**To create a new remote authentication server group:**

**1.** Open the admin group command shell:

```
config system admin group
```

**2.** Create a new group, or edit an already create group:

```
edit <group name>
```

**3.** Add remote authentication servers to the group:

```
set member <server name> <server name> ...
```

**4.** Apply your changes:

```
end
```

**To edit the servers in a group:**

**1.** Enter the following CLI commands:

```
config system admin group
   edit <group name>
         set member <server name> <server name> ...
   end
```

Only the servers listed in the command will be in the group.

**To remove all the servers from the group:**

**1.** Enter the following CLI commands:

```
config system admin group
   edit <group name>
      unset member
   end
```

All of the servers in the group will be removed.

**To delete a group:**

**1.** Enter the following CLI commands:

```
config system admin group
   delete <group name>
end
```

<!-- page 643 -->
## SAML admin authentication

SAML single sign-on (SSO) enables administrators to authenticate once and access multiple devices without re-entering their credentials.

FortiAnalyzer can be configured as either:

- An Identity Provider (IdP) that authenticates administrators and provides SAML assertions to other devices.

- A Service Provider (SP) that relies on an external IdP or another Fortinet device acting as the IdP for administrator authentication.

To use SAML authentication, the admin user must be created on both the IdP and SP, otherwise you will see an error message stating that the admin doesn't exist. Alternatively, you can configure the ADOM and profile names in the SP to match the IdP. When this is done, you can create one SAML SSO wildcard admin user on the SP to match all users on the IdP server.

When FortiAnalyzer is registered to FortiCloud, you can enable *Allow admins to login with FortiCloud*. This feature allows administrators to log in to FortiAnalyzer using their FortiCloud SSO account credentials. See FortiCloud SSO admin authentication on page 647.

**Asymmetric cryptographic algorithms**

The IdP and SP can use different cryptographic algorithms for the *Signature Algorithm* and *Digest* *Method* settings. For example, if the IdP uses SHA-256 as the *Signature Algorithm* and *Digest* *Method*, the SP can use SHA-256 or SHA-512.

### FortiAnalyzer as the IdP

When FortiAnalyzer is configured as the IdP, administrators authenticate directly with that FortiAnalyzer. Other devices configured as SPs can then be accessed through the *Quick Access* menu in the banner without additional authentication. The currently selected device is marked with an asterisk.

**FortiGate Quick Access**

When accessing FortiGate from the *Quick Access* menu, if FortiGate is set up to use the default login page with SSO options, you must select the *via Single Sign-On* button to be automatically authenticated.

**To configure FortiAnalyzer as the identity provider:**

**1.** Go to *System Settings > SAML SSO*. **2.** Configure the following information:

| **Server Address** | Use the browser-accessible address of this device for single sign-on redirection. |
|---|---|
| **Allow admins to login with** **FortiCloud** | Enable to allow admins to log in using their FortiCloud account. The FortiCloud account must be registered to this device. This feature is unavailable if this device is not registered to FortiCare. See FortiCloud |
|  | SSO admin authentication on page 647. |
| **Single Sign-On Mode** | Select *Identity Provider (IdP)*. |
| **IdP Certificate** | Choose a certificate in the dropdown menu, and click the *Download* button to get the IdP certificate, used later to configure SPs. |

| **Signature** **Algorithm** | Select a signature algorithm from RSA-SHA256 to RSA-SHA512. |
|---|---|
| **Digest Method** | Select a digest method of SHA256 or SHA512. |

| **Login Page Template** | (Optional) A custom login page can be created by moving the *Login Page* *Template* toggle to the *On* position and selecting *Customize*. |
|---|---|

<!-- page 644 -->

**3.** In the *SP Settings* table, select *Create New* to add a service provider. **4.** In the *Create Service Provider* window, configure the following information:

| **Name** | Enter a name for the service provider. |
|---|---|
| **IdP Prefix** | Copy the IdP prefix. This will be required when configuring your service providers. |
| **SP Type** | Select *Fortinet* as the *SP Type*. If the SP is not a Fortinet product, select *Custom* as the *SP Type* and copy the *SP Entity ID*, *SP ACS (Login) URL*, and *SP SLS (Logout) URL* from your SPs configuration page. |
| **SP Address** | Enter the IP address of the service provider. |
| **SAML Attributes** | SAML attributes can be added to a service provider to specify ADOM and/or profile names. FortiAnalyzer acting as IdP supports the following SAML attributes: • Type: *Username*, Attribute: *username* • Type: *Profile Name*, Attribute: *profilename* • Type: *ADOM*, Attribute: *adoms* • Type: *Group Match*, Attribute: *groupmatch* **SAML SSO Wildcard users** As long as the SP has the same user profile and ADOM names as the IdP, you do not need to re-create each user from the IdP on the SP. Instead, you can create one SAML SSO wildcard admin user on the SP with the *Match all users on* *remote server* setting enabled to match all users on the IdP server. When logging in as an SSO user on the SP, the user is assigned the same profile and ADOMs as are configured on the IdP. See Creating administrators on page 617. |

> **SAML SSO Wildcard users** As long as the SP has the same user profile and ADOM names as the IdP, you do not need to re-create each user from the IdP on the SP. Instead, you can create one SAML SSO wildcard admin user on the SP with the *Match all users on* *remote server* setting enabled to match all users on the IdP server. When logging in as an SSO user on the SP, the user is assigned the same profile and ADOMs as are configured on the IdP. See Creating administrators on page 617.
> **Using the groupmatch attribute for SSO users** You can specify that an SSO user must match a specific user group on the IdP by configuring the `ext-auth-group-match` setting for the SSO user. See Creating administrators on page 617. When an SSO user has a group configured using the `ext-` `auth-group-match` setting, the login will be granted when the IdP user and SSO user have the same group value, and the group exists on the IdP. If the IdP user and SP SSO user have different group values, the login will fail.
> **Using the groupmatch attribute for SSO users** You can specify that an SSO user must match a specific user group on the IdP by configuring the `ext-auth-group-match` setting for the SSO user. See Creating administrators on page 617. When an SSO user has a group configured using the `ext-` `auth-group-match` setting, the login will be granted when the IdP user and SSO user have the same group value, and the group exists on the IdP. If the IdP user and SP SSO user have different group values, the login will fail.

<!-- page 645 -->

**5.** Select *OK* to save changes to the service provider. **6.** Click *Apply* to save the IdP configuration.

### FortiAnalyzer as an SP

When FortiAnalyzer is configured as an SP, the administrators will be redirected to the configured IdP for authentication. By default, it is a Fortinet login page. After successful authentication, the administrator can access other trusted SP devices from the same browser session without logging in again.

**FortiAnalyzer as a Fabric SP**

When FortiGate is acting as the IdP in a Security Fabric, FortiAnalyzer can be configured to automatically connect as a Fabric SP, allowing for easy setup of SAML authentication. See Enabling SAML authentication in a Security Fabric on page 221.

**To configure FortiAnalyzer as a service provider:**

**1.** Go to *System Settings* > *SAML SSO*. **2.** Configure the following information:

| **Server Address** | Enter the which is the browser accessible address for this device. |
|---|---|
| **Single Sign-On Mode** | Select *Service Provider (SP)*. |
| **Custom SP Entity ID** | Optionally, enable this setting to manually customize the SP Entity ID. |
| **SP Certificate** | Select an SP certificate. |

| **Signature** **Algorithm** | Select a signature algorithm from RSA-SHA256 to RSA-SHA512. |
|---|---|
| **Digest Method** | Select a digest method of SHA256 or SHA512. |

| **Default Login Page** | Select one of the following options: • *Normal*: User sees a normal login page with an SSO option. • *Single-Sign On*: Automatically redirects the user to the IdP's SSO login page. |
|---|---|

<!-- page 646 -->

| **Auto Create Admin** | Select one of the following options: • *Enable*: Automatically create SSO admins if they do not exist. • *Disable*: SSO admins must be predefined. |
|---|---|

**3.** Optionally, configure the Signing Options:

| **Authentication Request** **Signed** | Enable this setting to require that all authentication requests sent by the FortiAnalyzer service provider are signed. A valid SP certificate is required to enable this option. |
|---|---|
| **Logout Request Signed** | FortiAnalyzer as SP will sign the SAML Request during logout. A valid SP certificate is required to enable this option. |
| **Require Assertions Signed** **from IdP** | Enable this setting to require that all assertions received from the IdP are signed. |
| **Require Logout Response** **Signed** | FortiAnalyzer as SP will require the SAML Response to be signed by IdP during logout. |

**4.** Configure the IdP Settings:

| **IdP Type** | Select the IdP type as *Fortinet* or *Custom*. |
|---|---|
| **IdP Address** | Enter the *IdP Address* that you obtained while configuring the Fortinet IdP device. This option is only for the Fortinet IdP type. |
| **Prefix** | Enter the *Prefix* that you obtained while configuring the Fortinet IdP device. This option is only for the Fortinet IdP type. |
| **IdP Entity ID** | Enter the IdP entity ID obtained from your custom IdP. This option is only for the Custom IdP type. |
| **IdP Login URL** | Enter the IdP login URL obtained from your custom IdP. This option is only for the Custom IdP type. |
| **IdP Logout URL** | Enter the IdP logout URL obtained from your custom IdP. This option is only for the Custom IdP type. |
| **IdP Certificate** | Select the IdP certificate. If this is a first-time set up, you can import the IdP certificate that you downloaded while configuring the IdP device. |

**5.** Confirm that the information is correct and select *Apply*. **6.** Repeat the steps for each FortiAnalyzer that is to be set as a service provider.

For information on configuring FortiAnalyzer as an SP in a Security Fabric, see: Enabling SAML authentication in a Security Fabric on page 221.

### Supported SAML attribute overrides

The following SAML attributes are accepted by FortiAnalyzer SAML service provider.

<!-- page 647 -->

| **SAML Attribute** | **Description** |
|---|---|
| username | The username of the local/SSO user. This attribute is mandatory. Example: `<Attribute Name="username">` `<AttributeValue>user1</AttributeValue>` `</Attribute>` |
| profilename | The *Profile* assigned to the user. If a matching profile exists on the FortiAnalyzer, it will be assigned to the user. This attribute is optional. Example: `<Attribute Name="profilename">` `<AttributeValue>SSOPROFILE</AttributeValue>` `</Attribute>` |
| adoms | The *ADOM(s)* to which the user will have access. Multiple ADOMs can be specified in the SAML assertion if supported by the IdP. This attribute is optional. Example: `<Attribute Name="adoms">` `<AttributeValue>ADOM1</AttributeValue>` `<AttributeValue>ADOM2</AttributeValue>` `</Attribute>` |

You can use the following command in the CLI to verify the correct adoption of the SAML attributes by FortiAnalyzer.

```
diagnose system admin-session list
```

For example:

```
diagnose system admin-session list
*** entry 0 ***
    session_id: 57410 (seq: 0)
    username: user1
    admin template: SSO
    from: SSO(192.168.50.188) (type 7)
    profile: SSOPROFILE
    adom: adom1
    session length: 3 (seconds)
```

## FortiCloud SSO admin authentication

When FortiAnalyzer is registered to FortiCloud, you can enable login to FortiAnalyzer using your FortiCloud SSO account.

By default, only the FortiCloud account ID which the FortiAnalyzer is registered to can be used to log into FortiAnalyzer. Additional SSO users can be configured as IAM users in FortiCloud. See IAM user account login on page 649.

<!-- page 648 -->

**To enable login with FortiCloud:**

**1.** Before enabling this feature, FortiAnalyzer must be registered to FortiCloud, and a FortiCloud account must be configured. You can check your FortiCloud registration status in *Dashboards > Status* in the *License Information* widget.

**2.** Go to *System Settings > SAML SSO*, and enable *Allow admins to login with FortiCloud*.

**3.** Sign out of FortiAnalyzer to return to the sign in screen. An option to *Login with FortiCloud* is now visible on the FortiAnalyzer login page.

**4.** Click *Login with FortiCloud.* Enter your login credentials from FortiCloud and click *LOGIN*.

You are signed in with your FortiCloud user account.

<!-- page 649 -->

### IAM user account login

FortiCloud supports the creation of additional users called IAM users. Once created, you can use the IAM user account to sign in to FortiAnalyzer.

**To sign in using a FortiCloud IAM user:**

**1.** In FortiCloud, create one or more additional IAM user accounts. See Identity and Access Management (IAM).

The IAM users must have the following portal included in their *Permission Profile*:

- *FortiOS SSO*

- *Access* = enabled

- *Access Type* = *Admin*

**2.** In FortiAnalyzer, enable *Allow admins to login with FortiCloud* in *System Settings > SAML SSO*. **3.** Sign out of FortiAnalyzer, return to the FortiAnalyzer sign on page, and click *Login with FortiCloud*. **4.** At the bottom of the FortiCloud login portal, click *Sign in as IAM user*.

**5.** Enter your IAM user credentials. You are signed in using your FortiCloud IAM account.
