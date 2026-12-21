---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "System"
title: "Administrators"
pages: [4162, 4199]
---

# Administrators

<!-- page 4162 -->

By default, FortiGate has an administrator account with the username *admin* and no password. To prevent unauthorized access to the FortiGate, this account must be protected with a password. Additional administrators can be added for various functions, each with a unique username, password, and set of access privileges.

The following topics provide information about administrators:

- Local authentication on page 4163

- Remote authentication for administrators on page 4165

- Administrator account options on page 4168

- REST API administrator on page 4174

- SSO administrators on page 4176

- FortiCloud SSO on page 4177

- Allowing the FortiGate to override FortiCloud SSO administrator user permissions on page 4178

- Password policy on page 4183

- Public key SSH access on page 4187

- Separating the SSHD host key from the administration server certificate on page 4190

- Restricting SSH and Telnet jump host capabilities on page 4191

- Restricting local administrator logins through the console on page 4192

- Remote administrators with TACACS+ VSA attributes on page 4194

- Administrator access hardening on page 4198

<!-- page 4163 -->

## Local authentication

By default, FortiGate has one super admin named `admin`. You can create more administrator accounts with different privileges.

**To create an administrator account in the GUI:**

**1.** Go to *System > Administrators*. **2.** Select *Create New > Administrator*. **3.** Specify the *Username*.

- Usernames can include lower and upper case letters (a-z, A-Z), numbers (0-9), underscores (_), and dashes (-)

- Usernames cannot start with a dash (-)

- Usernames can end with dollar symbol ($)

- Usernames must not use the following characters: `< > ( ) # " '`. Using these characters in an administrator username might have a cross site scripting (XSS) vulnerability.

**4.** Set *Type* to *Local User*. **5.** Set the password. **6.** Set *Administrator profile* to a profile. **7.** Set other fields as needed. **8.** Click *OK*. The *Enter your administrative password to proceed* dialog box displays.

. **9.** Enter your password and click *OK*.

**To create an administrator account in the CLI:**

```
config system admin
    edit <admin_name>
        set accprofile <profile_name>
        set vdom <vdom_name>
        set password <password for this admin>
        Please enter current administrator password: <your password>
    next
end
```

### Administrative authentication and session monitoring

A `http_authd` daemon performs all administrative authentication, enhancing the efficiency and centralization of authentication processes.

<!-- page 4164 -->

The `diagnose http_authd` command is available to monitor session entries, providing improved oversight and management of authentication activities.

| **Command** | **Description** |
|---|---|
| `http_authd session list` | List all HTTP authentication database entries. |
| `http_authd saml-dump clean` | Run a manual SAML dump clean up. |

The following example demonstrates reviewing HTTP authentication session entries:

```
# diagnose
            http_authd
                        session
                                 list
http_authd session list
[
  {
    "login_context":{
      "admin_name":"Local_Process_Access",
      "login_name":"Local_Process_Access",
      "admin_profile":"LOCAL_PROCESS_PROFILE",
      "gui_custom_prof":{
        "name":"LOCAL_PROCESS_PROFILE",
        "global":true,
        "admintimeout_override":0,
        "cli_diagnose":true,
        "cli_get":false,
        "cli_show":false,
        "cli_exec":false,
        "exec_ssh":false,
        "exec_telnet":false,
        "accgrp":{
          "secfabgrp":"read",
          "ftviewgrp":"read",
          "netgrp":"read",
          "sysgrp":"read",
          "fwgrp":"read",
          "utmgrp":"read",
          "vpngrp":"read",
          "authgrp":"read",
          "wifi":"read",
          "loggrp":"read"
        }
      },
      "userfrom":"Node.js",
      "login_method":"https",
      "is_remote_auth":"false",
      "radius_vdom_override_sz":0
    },
    "request_source":"local",
    "remote_vdom":"root",
    "source_addr":"",
    "destination_addr":"",
    "auth_method":"Fabric trusted access",
    "login_type":"none",
    "timeout":1750981662,
    "login_time":1750981362
  },
....
```

<!-- page 4165 -->
## Remote authentication for administrators

Administrators can use remote authentication, such as LDAP, RADIUS, and TACACS+ to connect to the FortiGate.

Configuring remote authentication with an LDAP server is shown. For more information about configuring LDAP, see Configuring an LDAP server on page 3949.

For information about configuring RADIUS or TACACS+ servers, see Configuring a RADIUS server on page 3968 and TACACS+ servers on page 4061. To use a RADIUS or TACACS+ server for remote authentication, configure the server, and then add it to the user group instead of the LDAP server.

Local logins can also be restricted when remote authentication servers are available, see Restricting logins from local administrator accounts when remote servers are available on page 4168.

Configuring remote authentication for administrators using LDAP includes the following steps:

**1.** Configuring the LDAP server on page 4165 **2.** Adding the LDAP server to a user group on page 4166 **3.** Configuring the administrator account on page 4166

### Configuring the LDAP server

**To configure the LDAP server in the GUI:**

**1.** Go to *User & Authentication > LDAP Servers* and click *Create New*. **2.** Enter the server *Name* and *Server IP/Name*. **3.** Enter the *Common Name Identifier* and *Distinguished Name*. **4.** Set the *Bind Type* to *Regular* and enter the *Username* and *Password*. **5.** Click *OK*.

**To configure the LDAP server in the CLI:**

```
config user ldap
    edit <name>
        set server <server_ip>
        set cnid "cn"
        set dn "dc=XYZ,dc=fortinet,dc=COM"
        set type regular
        set username "cn=Administrator,dc=XYA, dc=COM"
        set password <password>
    next
end
```

<!-- page 4166 -->
### Adding the LDAP server to a user group

After configuring the LDAP server, create a user group that includes that LDAP server.

**To create a user group in the GUI:**

**1.** Go to *User & Authentication > User Groups* and click *Create New*. **2.** Enter a *Name* for the group. **3.** In the *Remote groups* section, select *Create New*. **4.** Select the *Remote Server* from the dropdown list. **5.** Click *OK*.

**To create a user group in the CLI:**

```
config user group
    edit <name>
        set member <ldap_server_name>
    next
end
```

### Configuring the administrator account

After configuring the LDAP server and adding it to a user group, create a new administrator. For this administrator, instead of entering a password, use the new user group for authentication.

A remote authentication server can allow authentication of either a single user or any user from a specified group.

When using remote authentication, FortiOS checks for an exact match admin account first and then falls back to wildcard accounts, with the global wildcard always taking precedence. For this reason, you should configure either one global wildcard administrator or one wildcard administrator per VDOM, but never both. Creating multiple wildcard accounts within the same VDOM or multiple global wildcard accounts can lead to unintended authentication behavior.

Public key infrastructure (PKI) administrator authentication requires a PKI user instead of a remote server. For information about creating a PKI user, see Configuring a PKI user on page 4105.

**To create an administrator to match a single user in the GUI:**

**1.** Go to *System > Administrators* and click *Create New > Administrator*. **2.** Specify the *Username*. This username is used when the administrator logs in, and is what FortiOS sends to the remote authentication server for authorization. **3.** Set *Type* to *Match a user on a remote server group*. **4.** In *Remote User Group*, select the user group that you created. **5.** Select an *Administrator Profile*.

<!-- page 4167 -->

**6.** Enter a *Backup Password*, to be used if the remote authentication server is unreachable. **7.** Click *OK*.

**To create an administrator match a single user in the CLI:**

```
config system admin
    edit <name>
        set remote-auth enable
        set accprofile super_admin
        set remote-group <ldap_group_name>
        set password **********
    next
end
```

**To create an administrator to match all users in a remote server group in the GUI:**

**1.** Go to *System > Administrators* and click *Create New > Administrator*. **2.** Specify the *Username*. This username is only used to identify this administrator group. Administrators can log in with any username in the remote user group. **3.** Set *Type* to *Match all users in a remote server group*. **4.** In *Remote User Group*, select the user group that you created. **5.** Select an *Administrator Profile*. **6.** Click *OK*.

**To create an administrator to match all users in a remote server group in the CLI:**

```
config system admin
    edit <name>
        set remote-auth enable
        set accprofile super_admin
        set wildcard enable
        set remote-group <ldap_group_name>
    next
end
```

**To create an administrator that uses a PKI group in the GUI:**

**1.** Go to *System > Administrators* and click *Create New > Administrator*. **2.** Specify the *Username*. **3.** Set *Type* to *Use public key infrastructure (PKI) group*. **4.** In *Remote User Group*, select the user group that you created. **5.** Select an *Administrator Profile*. **6.** Click *OK*.

<!-- page 4168 -->

**To create an administrator that uses a PKI group in the CLI:**

```
config system admin
    edit <name>
        set remote-auth enable
        set accprofile super_admin
        set peer-group <pki_group_name>
    next
end
```

### Restricting logins from local administrator accounts when remote servers are available

Logins from local administrator accounts can be restricted when remote servers are available. When enabled, FortiOS will check if all of the remote servers used by administrators are down before allowing a local administrator to log in. This option is applied globally, and is disabled by default.

**To restrict local administrator authentication when a remote authentication server available:**

```
config system global
    set admin-restrict-local enable
end
```

## Administrator account options

Options to further define the access and abilities of an administrator account include:

- Multi-factor authentication on page 4168

- Restricting logins to trusted hosts on page 4170

- Restricting administrators to guest account provisioning on page 4171

- Global and VDOM administrators on page 4171

- Using FortiAuthenticator and FortiToken for 2FA on page 4171

### Multi-factor authentication

Multi-factor authentication (MFA) requires authenticating administrators to supply more than one factor to identify themselves in addition to their password, such as a FortiToken.

Before enabling MFA, it is recommended that you create second administrator account that is configured to guarantee administrator access to the FortiGate if you are unable to authenticate on the main account for any reason.

Multi-factor authentication options include:

<!-- page 4169 -->

- FortiToken

- FortiIdentity Cloud

- Email

- SMS

### FortiToken

**To associate a FortiToken to an administrator account using the GUI:**

**1.** Ensure that you have successfully added your FortiToken serial number to FortiOS and that its status is *Available*. **2.** Go to *System > Administrators*. Edit the admin account. This example assumes that the account is fully configured except forMFA. **3.** Enable *Two-factor Authentication* and for *Authentication Type*, select *FortiToken*. **4.** From the *Token* dropdown list, select the FortiToken serial number. **5.** In the *Email Address* field, enter the administrator's email address. **6.** Click *OK*.

For a mobile token, click *Send Activation Code* to send the activation code to the configured email address. The admin uses this code to activate their mobile token. You must have configured an email service in *System > Settings > General* to send the activation code.

**To associate a FortiToken to an administrator account using the CLI:**

```
config system admin
    edit <username>
        set password "myPassword"
        set two-factor fortitoken
        set fortitoken <serial_number>
        set email-to "username@example.com"
    next
end
```

The `fortitoken` keyword is not visible until you select `fortitoken` for the `two-factor` option.

Before you can use a new FortiToken, you may need to synchronize it due to clock drift.

### FortiIdentity Cloud

FortiIdentity Cloud (formerly FortiToken Cloud) is an Identity and Access Management as a Service (IDaaS) cloud service provided by Fortinet. It enables FortiGate and FortiAuthenticator customers to add MFA for their users using Mobile or Hard tokens.

For more information, see Getting started—FGT-FTC users in the FortiIdentity Cloud Administration Guide.

<!-- page 4170 -->

### Email

Enter an email address to send an MFA code to that address.

### SMS

Enable *SMS* then select the *Country Dial Code* and enter the *Phone Number* (`sms-phone` in the CLI) to send an MFA code to.

SMS messages can also be sent to the FortiGuard SMS server or a custom server.

```
config system admin
    edit "admin"
        ...
        set sms-server {fortiguard | custom}
        set sms-server-custom <string>
        ...
    next
end
```

### Restricting logins to trusted hosts

Administrator accounts can be configured to only be accessible to a user using a trusted host. You can set a specific IP address for the trusted host, or use a subnet. Up to ten trusted hosts can be specified for an administrator.

When trusted hosts are defined for all of the administrators on the FortiGate, the administrative access on each interface will be restricted to the trusted hosts that are defined for the administrator, except for ping. If ping is enabled on an interface, it works regardless of the trusted hosts.

### Configuring a trusted host for SSO administrator accounts

Trusted Hosts can only be configured for local and REST API administrator accounts. It is not possible to directly configure trusted hosts on SAML-based SSO administrator accounts, but an SSO administrator account must be able to access the FortiGate GUI in order to login.

A scenario could arise where local administrators all have trusted hosts defined for a particular management subnet and an SSO administrator needs to log in from a different subnet but is unable to define a trusted host.

Instead, create another local administrator account that has trusted hosts configured but no actual administrative access to anything (that is, a dummy account). The general steps to do this are:

**1.** Create an administrator profile in *System > Admin Profile* called *no-access* that has all of its permissions set to *None*. **2.** Create a dummy local administrator account in *System > Administrator* and assign it the *no-access* administrator profile. Give the administrator a long, random password to secure the account, even though this account does not have access to anything. **3.** Configure trusted hosts (enable *Restrict login to trusted hosts*) and add the source subnets/addresses that the SSO administrator will access the FortiGate from. **4.** Save the configuration.

<!-- page 4171 -->

### Restricting administrators to guest account provisioning

To simplify guest account creation, an administrator account can be created exclusively for guest user management. This allows new accounts to be created without requiring full administrative access to FortiOS.

When enabling this option, a guest group must be specified for the administrator to provision new accounts to. See Configuring guest user groups on page 3933 for information about creating such a group.

### Global and VDOM administrators

When a FortiGate is in multi-VDOM mode, it can be managed by either global or per-VDOM administrators. Each type of administrator will have a different view of the GUI that corresponds to their role. For more information, see Administrator roles and views on page 4309.

For information about configuring per-VDOM administrators, see Create per-VDOM administrators on page 4315.

### Using FortiAuthenticator and FortiToken for 2FA

FortiAuthenticator can be used to centralize identity and access management and to enforce 2FA with FortiTokens.

In this example, FortiAuthenticator has local users configured with a FortiToken applied to each user. A remote user group is configured on the FortiGate to connect to the FortiAuthenticator via MSCHAPv2. This user group is applied to the Administrator account.

If you encounter the error *No Message-Authenticator attribute* when you test your RADIUS connection, ensure that your FortiAuthenticator is running a version that resolves CVE-2024-3596. See RADIUS Connection on page 3971 for details.

**To configure the FortiAuthenticator:**

**1.** Go to *Authentication > User Management > Local Users* to define a *Local User*. **2.** Enable *One-Time Password (OTP) authentication*.

**3.** Save the user.

<!-- page 4172 -->

**4.** Go to *Authentication > RADIUS Service > Clients* to create a new client: **a.** Enter the IP of the connecting FortiGate. **b.** Create a Secret. **c.** Save the client. **5.** Go to *Authentication > RADIUS Service > Policies* to create a new policy: **a.** Select the newly created *RADIUS Client*. **b.** Set *Identity Source* to *local* for *Local Users*. **c.** Save the policy.

**To configure the FortiGate:**

**1.** Add a RADIUS server: **a.** Go to *User & Authentication > RADIUS Servers* and click *Create New*. **b.** Optionally, specify your *Authentication method*. For example, specify *MS-CHAP-v2*. **c.** For the *Primary Server*, set *IP/Name* to the IP address of the FortiAuthenticator and enter the *Secret*. **d.** Click *OK*. **2.** Create a user group: **a.** Go to *User & Authentication > User Groups* and click *Create New*. **b.** In the *Remote Groups* table, click *Add*. **c.** Add the *Remote Server* that was just created and click *OK*. **d.** Click *OK*. **3.** Create a new admin user: **a.** Go to *System > Administrators* and click *Create New > Administrator*. **b.** Set *Type* to *Match all users in a remote server group*. **c.** Choose an *Administrator profile*. **d.** Set *Remote User Group* to the new group that was just created. **e.** Click *OK*. **4.** Log out and then back into the FortiGate. **5.** When prompted, enter the user credentials for the FAC users. **6.** If the password is correct, you will be prompted for the FortiToken key.

**7.** Enter the key or approve the push notification. You are now logged into the FortiGate. **8.** Go to *Log & Events > System Events* and find the user logs indicating the remote user has logged in successfully.

<!-- page 4173 -->

```
FGT-Corp $ execute log filter category event
 FGT-Corp $ execute log display
 1028 logs found.
 10 logs returned.
 1: date=2025-12-11 time=19:38:34 eventtime=1765510714165848638 tz="-0800" logid="0100032001"
type="event" subtype="system" level="information" vd="root" logdesc="Admin login successful"
sn="1765510714" user="jsmith" ui="jsconsole(172.16.7.254)" method="jsconsole"
srcip=172.16.7.254 dstip=172.16.7.1 action="login" status="success" reason="none"
profile="prof_admin" msg="Administrator jsmith logged in successfully from jsconsole
(172.16.7.254)"
```

When using MSCHAP or MSCHAPv2, the FortiToken must be managed by the FortiAuthenticator. It will not function when using FortiTokens managed by FortiIdentity Cloud. When the token code is entered by the user, this code is encoded into the MSCHAP message as it is sent to FortiAuthenticator. FortiAuthenticator cannot decode the original code, but it can perform a comparison by calculating the hash from the FortiToken seed that resides on the FortiAuthenticator. To work with FortiIdentity Cloud, PAP must be used, preferably with RadSec.

### Changing your remote user password after expiry

When a user password expires on the FortiAuthenticator, the FortiGate can force the admin user to change their password. To support this feature, the FortiGate must use MSCHAP or MSCHAPv2 to communicate with the FortiAuthenticator.

<!-- page 4174 -->

When a password is expired and an administrator logs into the FortiGate, after passing authentication and 2FA, they will be prompted to change their password.

On the FortiAuthenticator, find the logs for the password change in *Logging > Log Access > Logs*.

## REST API administrator

REST API administrator accounts are used for automated configuration, backup creation, and monitoring of the FortiGate.

<!-- page 4175 -->

For more information about the REST API, see the Fortinet KYC Network (FKYC). Note that an account is required to access the FKYC.

Only an administrator with the *super_admin* profile can create a REST API administrator by using the GUI or CLI.

**To create a REST API administrator in the GUI:**

**1.** Go to *System > Administrators*. **2.** Select *Create New > REST API Admin*. **3.** Configure the administrator:

| *Username* | The username of the administrator. Do not use the characters `< > ( ) # " '` in the administrator username. Using these characters in an administrator username might have a cross site scripting (XSS) vulnerability. |
|---|---|
| *Administrator Profile* | Where permissions for the REST API administrator are defined. A REST API administrator should have the minimum permissions required to complete the request. |
| *PKI Group* | Certificate matching is supported as an extra layer of security. Both the client certificate and token must match to be granted access to the API. |
| *CORS Allow Origin* | Cross Origin Resource Sharing (CORS) allows third-party web apps to make API requests to the FortiGate using the token. |
| *Trusted Hosts* | The following can be used to restrict access to FortiGate API: • Multiple trusted hosts/subnets can be configured • IPv6 hosts are supported • Allow all (0.0.0.0/0) is not allowed You need your *Source Address* to create the trusted host. |

**4.** Click *OK*. An API token is generated. Make note of the token, as it is only shown once.

**To create a REST API administrator in the CLI:**

**1.** Create the REST API administrator:

```
config system api-user
    edit "api-admin"
        set comments <string>
        set api-key ************
        set accprofile "API profile"
        set vdom "root"
        set peer-auth enable
        set peer-group <group>
        config trusthost
            edit 1
                set ipv4-trusthost <class_ip&net_netmask>
            next
            ...
        end
    next
end
```

<!-- page 4176 -->
**2.** Generate the API token:

```
# execute api-user generate-key <API username> [expiry in minutes]
```

Make note of the token, as it is only shown once.

It is highly recommended to apply the principle of least privilege to the REST API administrator account and avoid using the generic *super_admin* profile for permissions. The profiles *admin_no_* *access* or *super_admin_readonly* can be used for generic read-only access. However, consider defining a new administrator profile with the required permissions for the account. For example, you could use a specific API user to query the FortiGate for just their own status. In that case, the profile would be configured as read-only.

## SSO administrators

SSO administrators are automatically created when the FortiGate acts as a SAML service provider (SP) with *SAML Single Sign-On* enabled in the Security Fabric settings.

On the system login page, an administrator can log in with their username and password against the root FortiGate acting as the identity provider (IdP) in the Security Fabric. After the first successful log in, this user is added to the administrators table (*System > Administrators* under *Single Sign-On Administrator*). The default profile selected is based on the SP settings (*Default admin profile*). See Configuring a downstream FortiGate as an SP on page 5047 for more information.

SSO administrators can be manually configured in FortiOS.

**To manually configure an SSO administrator in the GUI:**

**1.** Go to *System > Administrators* and click *Create New > SSO Admin*. **2.** Enter the username. **3.** Select an administrator profile. **4.** Click *OK*.

**To manually configure an SSO administrator in the CLI:**

```
config system sso-admin
    edit <name>
        set accprofile <profile>
        set vdom <vdom>
    next
end
```

<!-- page 4177 -->
## FortiCloud SSO

FortiGate can be configured to allow administrators to log in using FortiCloud single sign-on. Both IAM and non-IAM users on the FortiCloud support portal are supported. Non-IAM users must be the FortiCloud account that the FortiGate is registered to.

It is recommended to only allow administrative access through a non-public facing interface. In addition, use the principle of least privileges when determining user permissions. If a public interface must be used, apply local-in policy to allow only trusted hosts.

**To configure an IAM user in FortiCloud:**

**1.** Log in to your FortiCloud account at support.fortinet.com. **2.** Select *Services > IAM*. **3.** See the FortiCloud Identity & Access Management (IAM) guide for more information.

**To manually enable FortiCloud single sign-on in the GUI:**

**1.** Log in to the FortiGate and go to *System > Settings > Access*. **2.** In the *Administration Settings* section, enable *Allow administrative login using FortiCloud SSO*. **3.** Click *Apply*.

**To manually enable FortiCloud single sign-on in the CLI:**

```
config system global
    set admin-forticloud-sso-login {enable | disable}
end
```

**To log in to the FortiGate with the FortiCloud user:**

**1.** Go to the FortiGate log in screen.

**2.** Click *Sign in with FortiCloud*. The FortiCloud log in page opens. **3.** Enter the FortiCloud account credentials and click *Login*. You are logged in to the FortiOS GUI. The SSO username is shown in the top right corner of the GUI.

<!-- page 4178 -->

## Allowing the FortiGate to override FortiCloud SSO administrator user permissions

The FortiGate can allow single sign-on (SSO) from FortiCloud and FortiCloud IAM users with administrator profiles inherited from FortiCloud or overridden locally by the FortiGate. Similarly, users accessing the FortiGate remotely from FortiGate Cloud can have their permissions inherited or overridden by the FortiGate.

It is recommended to only allow administrative access through a non-public facing interface. In addition, use the principle of least privileges when determining user permissions. If a public interface must be used, apply local-in policy to allow only trusted hosts.

**To enable FortiCloud SSO in the GUI:**

**1.** Go to *System > Settings > Access*. **2.** In the *Single Sign-On* section, enable *FortiCloud SSO*. **3.** Set the default *Administrator profile* to assign: *Inherit from FortiCloud*, or *Specify* and select a profile from the dropdown.

**4.** Click *Apply*.

**To enable FortiCloud SSO in the CLI:**

```
config system global
    set admin-forticloud-sso-login enable
    set admin-forticloud-sso-default-profile <profile>
end
```

<!-- page 4179 -->
The following administrator profiles are assigned based on the inherited or overwritten permissions:

| **User type** | **Inherited from FortiCloud/FortiGate Cloud** | **Specify** |
|---|---|---|
| FortiCloud | Uses the super_admin profile. | Local user profile |
| FortiCloud IAM | Is based on the IAM permission profile's FortiOS SSO portal settings: • If *Access* is disabled = no access • If *Access* is enabled and the *Access Type* is set to *SuperAdmin* = super_admin profile • If *Access* is enabled and the *Access Type* is set to *Read Only*= super_admin_readonly profile | Local user profile |
| FortiGate Cloud subscription tier | Uses the super_admin profile. | Local user profile |
| FortiGate Cloud free tier | Has read-only access. | Cannot override |

This topic includes four use case examples:

- Example 1: specifying permissions for a FortiCloud SSO user

- Example 2: inheriting FortiCloud permissions for a FortiCloud SSO user

- Example 3: specifying a local user profile for a FortiCloud IAM user

- Example 4: accessing a FortiGate remotely from FortiGate Cloud

### Example 1: specifying permissions for a FortiCloud SSO user

In this example, a FortiCloud SSO user is configured to override permissions and use the modified prof_admin profile that has been changed from a read-write to a read-only profile.

**To configure the FortiCloud SSO user:**

**1.** Go to *System > Settings > Access*. **2.** In the *Single Sign-On* section, enable *FortiCloud SSO*. **3.** Set *Administrator profile* to *Specify*, and select *prof_admin*. The FortiCloud SSO user will be created upon the first login. **4.** Get the user to log in to the FortiGate: **a.** On the FortiOS login screen, click *Sign in with FortiCloud*. The FortiCloud log in page opens. **b.** Click *Email Login*. **c.** Enter the FortiCloud account credentials and click *Log In*. The new SSO user is created.

<!-- page 4180 -->

Since the profile has read-only access, the SSO user can only view items (such as interfaces) and cannot edit them.

### Example 2: inheriting FortiCloud permissions for a FortiCloud SSO user

In this example, a local administrator changes the permissions of an existing FortiCloud SSO user (created in the previous example) to *Inherit from FortiCloud*, which means the super_admin profile will be used.

**To configure the existing SSO user:**

**1.** Go to *System > Administrators* and edit the user in the *FortiCloud SSO Administrator* section (*********@gmail.com*). **2.** Set *Administrator profile* to *Inherit from FortiCloud*.

**3.** Click *OK*. **4.** Get the user to log in to the FortiGate. Since the profile changed to super_admin, they can modify items (such as interfaces).

<!-- page 4181 -->

### Example 3: specifying a local user profile for a FortiCloud IAM user

In this example, a FortiCloud IAM user is configured to have read-only SSO access based on the settings in the FortiOS SSO portal. Once the FortiCloud IAM user logs in, an administrator with super_admin access changes the permission of the IAM user to have super_admin access.

This example assumes the *FortiOS SSO* portal has already been added to the IAM permission profile. See Creating a permission profile and Managing permission profiles in the Identity & Access Management (IAM) Guide for more information about configuring permission profiles in FortiCloud.

**To configure the FortiCloud IAM user:**

**1.** In FortiCloud, configure the permission profile: **a.** Go to *Services > IAM*, then click *Permission Profiles*. **b.** Select a profile and click *Edit*. **c.** In the *FortiOS SSO* portal, enable *Access*. Set the *Access Type* to *Read Only*.

**d.** Click *Update*. **2.** Get the user to log in to the FortiGate: **a.** On the FortiOS login screen, click *Sign in with FortiCloud*. The FortiCloud log in page opens. **b.** Click *IAM Login*. **c.** Enter the IAM account credentials and click *Log In*. The new SSO user is created with a super_admin_readonly profile.

<!-- page 4182 -->

**3.** Update the IAM user permission to have super_admin access: **a.** Log in to the FortiGate with a super_admin administrator account. **b.** Go to *System > Administrators* and edit the IAM user (*2022*). **c.** Set *Administrator profile* to *Specify* and select *super_admin*. **d.** Click *OK*. **4.** Get the user to log in to the FortiGate again. Since the profile changed to super_admin, they can modify items.

### Example 4: accessing a FortiGate remotely from FortiGate Cloud

In this example, a FortiGate Cloud user with a paid subscription accesses the FortiGate remotely from FortiGate Cloud. When the user logs in with SSO, the profile has super_admin access. After the FortiGate Cloud user logs in, an administrator with super_admin access changes the permission of the FortiGate Cloud user to have prof_ admin access that is modified to provide read-only access.

FortiGate Cloud must be accessed from a FortiGate Cloud 2.0 portal (also called FortiGate Cloud Premium) in order to have remote access using the FortiGate Cloud proxy. See Getting started with FortiGate Cloud 2.0 for more details.

**To access a FortiGate remotely from FortiGate Cloud:**

**1.** Log in to the FortiGate Cloud 2.0 portal. **2.** Go to *Inventory > Asset List*. Select the desired FortiGate, then click *Remote Access*. FortiGate Cloud accesses the FortiGate using the FortiGate Cloud proxy and creates a super_admin user. The FortiOS interface is displayed in the current browser window. **3.** Log out of FortiGate Cloud. **4.** Update the FortiGate Cloud user permission to have prof_admin access: **a.** Log in to the FortiGate with a super_admin administrator account. **b.** Go to *System > Administrators* and edit the user in the *FortiGate Cloud SSO Administrator* section (*********@gmail.com*). **c.** Set *Administrator profile* to *Specify* and select *prof_admin*. **d.** Click *OK*. **5.** Log in to the FortiGate Cloud 2.0 portal and access the FortiGate remotely again. Since the profile changed to prof_admin, they can only view items (such as interfaces).

<!-- page 4183 -->

## Password policy

Brute force password software can launch more than just dictionary attacks. It can discover common passwords where a letter is replaced by a number. For example, if `p4ssw0rd` is used as a password, it can be cracked.

Using secure passwords is vital for preventing unauthorized access to your FortiGate. Starting in FortiOS 7.6.5, the password policy is enabled by default and enforced. Your password must meet the following requirements before you can log in to FortiOS:

- 1 uppercase letter

- 1 lowercase letter

- 1 special character

- 1 number (0-9)

- A minimum length of 12 characters

If your password meets the requirements, you can log in to FortiOS after upgrade.

During upgrade to FortiOS 7.6.5 or later, any pre-shared secrets (`psksecret`) for VPN remote gateways are retained, even when they fail to meet the password policy length requirements. This allows FortiOS to retain the IPsec configuration during upgrade.

If your password does not meet the requirements, you must change your password before you can log in to the GUI or CLI.

When changing the password, consider the following to ensure better security:

- Do not use passwords that are obvious, such as the company name, administrator names, or other obvious words or phrases.

- Use numbers in place of letters, for example: `passw0rd`.

<!-- page 4184 -->

- Administrator passwords can be up to 64 characters.

- Include a mixture of numbers, symbols, and upper and lower case letters.

- Use multiple words together, or possibly even a sentence, for example: `correcthorsebatterystaple`.

- Use a password generator.

- Change the password regularly and always make the new password unique and not a variation of the existing password. For example, do not change from `password` to `password1`.

- Limit the number of passwords that can be reused.

- Make note of the password and store it in a safe place away from the management computer, in case you forget it; or ensure at least two people know the password in the event one person becomes unavailable. Alternatively, have two different admin logins.

FortiGate allows you to create a password policy for administrators and IPsec pre-shared keys. With this policy, you can enforce regular changes and specific criteria for a password policy.

If you add a password policy or change the requirements on an existing policy, the next time that administrator logs in to the FortiGate, the administrator is prompted to update the password to meet the new requirements before proceeding to log in.

For information about setting passwords, see Default administrator password on page 4277.

Although not recommended, you can disable the password policy.

**To disable the password policy in the GUI:**

**1.** Go to *System > Settings > Access*. **2.** In the *Security* section, set *Password scope* to *Off*. **3.** Click *Apply*.

**To disable a system password policy in the CLI:**

```
config system password-policy
    set status disable
end
```

**To create or edit a system password policy the GUI:**

**1.** Go to *System > Settings > Access*. **2.** In the *Security* section, configure the options:

| Password history threshold | Global maximum number of previous passwords saved for each local user and system administrator. |
|---|---|
| Password scope | Where the password policy applies: • *Off* - Password policy is disabled. • *Admin* - Password policy applies to administrators. • *IPsec* - Password policy applies to IPsec pre-shared keys. • *Both* - Password policy applies to both administrators and IPsec pre- shared keys. |
| Minimum length | The minimum length, between 12 and 128 characters. |
| Character requirements | Enable to specify character requirements for the password: • *Upper case* - If the password must contain uppercase (A, B, C) characters. • *Lower case* - If the password must contain lowercase (a, b, c) characters. • *Numbers (0 - 9)* - If the password must contain numbers (1, 2, 3). • *Special* - If the password must contain special or non-alphanumeric characters: !, @, #, $, %, ^, &, *, (, and ) |
| Allow password reuse | Applies only to administrators. Available when *Password scope* set to *Admin* or *Both*. Disable for unlimited password reuse. Enable to specify the number of passwords that can be reused. Choose from: • *No limit* - Allow unlimited password reuse. • *Specify* - Specify how many times a password can be reused. Must be lower than the *Password history threshold*. Password history is visible in the backup configuration. |
| Password expiration | Enable to specify the duration of the password before a new one must be entered. |

<!-- page 4185 -->

**3.** Click *Apply*.

**To create or edit a system password policy the CLI:**

The password policy applies to all administrator accounts when enabled, including the built-in admin account named *admin*. If an existing system administrator account fails to comply with the enabled password policy, the administrator is forced to change passwords on next login.

**1.** Configure a global history password limit. In this example, the global policy is to save three passwords for each local user and system administrator.

<!-- page 4186 -->

```
config system global
    set user-history-password-threshold 3
end
```

**2.** Configure a password policy for system administrators: **a.** Enable the password policy.

```
config system password-policy
    set status enable
end
```

**b.** Enable password expiration:

```
config system password-policy
    set expire-status enable
end
```

**c.** Set the number of days after which passwords expire, the password criteria, and password reuse limit. In this example, the `reuse-password-limit` is set to `1`, which means one of the globally-set three saved passwords can be reused.

```
config system password-policy
    set apply-to {admin-password | ipsec-preshared-key}
    set minimum-length <12-128>
    set min-lower-case-letter <0-128>
    set min-upper-case-letter <0-128>
    set min-non-alphanumeric <0-128>
    set min-number <0-128>
    set expire-day 90
    set reuse-password enable
    set reuse-password-limit 1
end
```

**To create a password policy for a local user in the CLI:**

Multiple password policies can be created and applied to different local user accounts.

**1.** Configure a global password history limit. In this example, the global policy is to save three passwords for each local user and system administrator.

```
config system global
    set user-history-password-threshold 3
end
```

**2.** Configure a password policy for local users: **a.** Before you can configure the password limit, enable `expire-status` and `reuse-password`.

```
  config user password-policy
     edit 1
         set expire-status enable
         set reuse-password enable
    next
end
```

<!-- page 4187 -->
**b.** Specify the maximum number of times a user can reuse a password. In this example, the `reuse-password-limit` is set to `1`, which means one of the globally-set three saved passwords can be reused.

```
config user password-policy
    edit 1
        set reuse-password-limit 1
    next
end
```

**3.** Assign the password policy to a local user. In this example, password policy `1` is assigned to local user `local2`.

```
config user local
    edit "local2"
        set type password
        set passwd-policy "1"
        set passwd ********
    next
end
```

**4.** Add the local user to a firewall policy, an Agentless VPN policy, or to FortiGate user groups used in policies.

Before the password for the local user expires, the FortiOS GUI provides the option to change the password during login or skip the password change.

If the password for the local user has expired, the FortiOS GUI provides the option to change the password during login. When the local user enters a password that adheres to the policy, the login continues. If the new password has been used too many times before, a warning message is displayed.

## Public key SSH access

Public-private key pairs can be used to authenticate administrators connecting to the CLI using an SSH client. These keys can be RSA, ECDSA, or EdDSA.

Weigh the pros and cons of using key-pair authentication, versus passwords, when considering their use:

|  | **Key-pair** | **Password** |
|---|---|---|
| **Pros** | More secure (higher complexity) | Easy to remember |

| Restricts logon to hosts that have the private key | Easy to update |
|---|---|
| Never sent to the FortiGate | Can log in from any system |
| Can add a password in addition to the key |  |

<!-- page 4188 -->

|  | **Key-pair** | **Password** |
|---|---|---|
| **Cons** | More complex to implement | Might be guessable or brute forced |

| The private key is only as secure as the system storing it | Could be reused and compromised on another system |
|---|---|
| More complicated to train users and administrators to use keys | Might be stored in plain text on an authenticating device (This does not apply to FortiGates) |
|  | Can be phished or observed if written down |

Key-pair authentication is often implemented when connecting to the FortiGate without any human interaction, such as when using a script. The script can leverage existing mechanisms to secure private keys, instead of trying to develop a way to securely store a username and password.

### Generating the key pair

Key pairs can be generated and added in multiple different ways. This example shows generating a key pair using *PuTTY Key Generator* and adding the private key to the endpoint using *PuTTY Pageant*.

**To create the key pair using PuTTY:**

**1.** Download and install PuTTY. **2.** Run *PuTTYgen.exe*. **3.** Set *Type of key to generate* to *RSA*, *ECDSA*, or *EdDSA*. **4.** Click *Generate*, then move the mouse cursor around in the blank space to generate randomness while the keys are generated. **5.** Save both the public and private keys. Optionally, a key passphrase can be entered to protect the private key. This passphrase will be requested during login.

**To add the public key to the FortiGate:**

**1.** Ensure that you have configured an appropriate admin account profile for this new user, that only has the permissions that this admin will use to satisfy the rule of least privileges. **2.** Delete the *Key comment*, then copy the public key from the *PuTTY Key Generator*. Conversely, you can also open the saved public key in Notepad, remove the line breaks from the key, then remove extraneous lines:

```
---- BEGIN SSH2 PUBLIC KEY ----
Comment: "rsa-key-2022XXXX"
---- END SSH2 PUBLIC KEY ----
```

**3.** Add the key to the FortiGate:

<!-- page 4189 -->

```
config system admin
    edit <admin>
        set vdom <vdom>
        set accprofile <profile>
        set ssh-public-key1 "<key_type> <key_value>"
        set password <password>
    next
end
```

Where `<key_value>` is the copied key, and `<key_type>` depends on the type of key that was generated:

| RSA | ssh-rsa |
|---|---|
| ECDSA | ecdsa-sha2-nistp256 ecdsa-sha2-nistp384 ecdsa-sha2-nistp521 |
| EdDSA | ssh-ed25519 |

**To add the private key to the endpoint:**

**1.** Open *PuTTY Pageant*. **2.** Click *Add Key* or *Add Key (encrypted)* and select the previously saved private key. **3.** Click *Close*.

When creating the user, several requirements must be met:

- When multi-vdom mode is enabled, a VDOM must be specified.

- An admin account profile must be selected. Use the rule of least privileges.

- A password must be set for backup. Since the objective is to login with a private key, you may want to assign a long random string as the password.

- The administrator must enter its own password to verify its credentials.

You can now log in to the FortiGate on an SSH connection without using a password.

If using PuTTY, the username can be entered under *Connection > Data* in the *Auto-login username* field. The key can be applied under *Connection > SSH > Auth > Credentials*.

If a key passphrase was specified during key creation, then the SSH session will require the user to enter the passphrase during login:

```
Using username "ssh-user".
Authenticating with public key "rsa-key-20251215"
Passphrase for key "rsa-key-20251215": <enter the passphrase here>
FGDocs $
```

<!-- page 4190 -->
The generated keys can also be used in a certificate to authenticate with the FortiGate. See Administrative access using certificates on page 4466 for information about generating and using certificates for administrative authentication.

## Separating the SSHD host key from the administration server certificate

Separating the SSHD host key from the administration server certificate addresses the issue where the administration server key tends to overwrite one of the key files, which can lead to complications. This resolves the problem where the SSH module regenerates the host key files after a factory reset. This action previously prompted a warning message when an older SSH client attempted to log in to the FortiGate using SSH.

```
config system global
    set ssh-hostkey-override {enable | disable}
    set ssh-hostkey-password <password>
    set ssh-hostkey <encrypted_private_key>
end
```

The `ssh-hostkey-algo` option under `config system global` supports ECDSA 384 and ECDSA 256, allowing the SSHD to accommodate the most commonly used host key algorithms.

**To configure SSH host key override in SSHD:**

**1.** Using the ssh-keygen tool, generate the host key (ecdsa-sha2-nistp384 is used in this example). **2.** Configure the SSH host key override settings:

```
config system global
    set ssh-hostkey-override enable
    set ssh-hostkey-algo ecdsa-sha2-nistp384
    set ssh-hostkey-password **********
    set ssh-hostkey <encrypted_private_key>
end
```

**3.** On a PC, attempt to log in to the FortiGate with the defined ecdsa-sha2-nistp384 algorithm:

```
root@PC05:~# ssh admin@172.16.200.1
The authenticity of host '172.16.200.1 (172.16.200.1)' can't be established.
ECDSA key fingerprint is SHA256:mcrMXSjtN/YjY3zQgZpxk77ezxPVGGGOL/GUOG8Oijs.
Are you sure you want to continue connecting (yes/no)? yes
Warning: Permanently added '172.16.200.1' (ECDSA) to the list of known hosts.
```

**4.** Verify the server host key algorithms:

```
root@PC05:~# nmap -sV --script ssh2-enum-algos 172.16.200.1
Starting Nmap 7.01 ( https://nmap.org ) at 2023-11-07 15:47 PST
Nmap scan report for FGT_A (172.16.200.1)
Host is up (0.00013s latency).
Not shown: 995 filtered ports
PORT
        STATE
               SERVICE
                            VERSION
22/tcp
        open
               ssh
                            (protocol 2.0)
| ssh2-enum-algos:
|
    kex_algorithms: (8)
|
        diffie-hellman-group14-sha256
|
        diffie-hellman-group16-sha512
|
        diffie-hellman-group18-sha512
|
        diffie-hellman-group-exchange-sha256
|
        curve25519-sha256@libssh.org
|
        ecdh-sha2-nistp256
|
        ecdh-sha2-nistp384
|
        ecdh-sha2-nistp521
|
    server_host_key_algorithms: (1)
|
        ecdsa-sha2-nistp384
|
    encryption_algorithms: (3)
```

<!-- page 4191 -->
## Restricting SSH and Telnet jump host capabilities

Jump hosts are used to access devices in separate security zones, such as the internet and an internal network. Administrator access profiles can be configured to prevent administrators from using the FortiGate as a jump host for SSH and Telnet connections.

**To configure permission to execute SSH or Telnet commands in an access profile:**

```
config system accprofile
    edit <name>
        set system-execute-ssh {enable | disable}
        set system-execute-telnet {enable | disable}
    next
end
```

**To block SSH and Telnet connections for an administrator:**

**1.** Disable permission to execute SSH or Telnet commands in an administrator access profile:

```
config system accprofile
    edit "test_accprofile"
        set system-execute-ssh disable
        set system-execute-telnet disable
    next
end
```

**2.** Configure an administrator in the profile:

```
config system admin
    edit "admin1"
        set accprofile "test_accprofile"
        set vdom "root"
        set password **********
    next
end
```

<!-- page 4192 -->
**3.** Log in as the new administrator, and attempt to connect to another host using SSH or Telnet:

```
# execute ssh root@172.16.200.55
You are not entitled to run the command.
Command fail. Return code -37
# execute ssh6 root@2000:172:16:200::55
You are not entitled to run the command.
Command fail. Return code -37
# execute telnet 172.16.200.55
You are not entitled to run the command.
Command fail. Return code -37
```

## Restricting local administrator logins through the console

FortiOS can now restrict local administrator logins using the console when FortiGate can reach the remote authentication server. This enhancement provides more control over local administrator logins to improve system security.

```
config system global
    set admin-restrict-local {all | non-console-only | disable}
end
```

| **Command** | **Description** |
|---|---|
| `admin-restrict-local {all \|` `non-console-only \|` `disable}` | Restrict local administrator logins when the remote authentication server is reachable. • `all`: Enable local administrator authentication restriction, including the console. • `non-console-only`: Enable local administrator authentication restriction, excluding the console. • `disable`: Disable local administrator authentication restriction. |

### Example 1

In this example, the local administrator restriction is set to `non-console-only`. As a result, local administrators cannot use non-console methods, such as SSH, to log in to FortiGate when the remote authentication server is reachable. However, local administrators can use the console to log in to FortiGate.

<!-- page 4193 -->

**To exclude the console from local administrator login restrictions:**

**1.** In FortiOS, set the administrator restriction to `non-console-only`:

```
config system global
    set admin-restrict-local non-console-only
end
```

**2.** Using SSH and the local administrator account, log in to FortiOS. Login is denied:

```
ssh admin@<ip address>
admin@<ip address>'s password:
Permission denied, please try again.
```

The login failure is captured in the logs:

```
1: date=2024-04-01 time=15:42:08 eventtime=1712011328452918375 tz="-0700" logid="0100032002"
type="event" subtype="system" level="alert" vd="root" logdesc="Admin login failed" sn="0"
user="admin" ui="ssh(172.16.200.100)" method="ssh" srcip=172.16.200.100 dstip=172.16.200.1
action="login" status="failed" reason="none" msg="Administrator admin login failed from ssh
(172.16.200.100)"
```

**3.** Using the FortiGate console and the local administrator account, log in to FortiOS. Login is allowed:

```
FGT login: admin
Password:
Welcome!
```

The successful login is captured in the logs:

```
1: date=2024-04-01 time=15:43:36 eventtime=1712011415358013250 tz="-0700" logid="0100032001"
type="event" subtype="system" level="information" vd="root" logdesc="Admin login successful"
sn="1712011415" user="admin" ui="console" method="console" srcip=0.0.0.0 dstip=0.0.0.0
action="login" status="success" reason="none" profile="super_admin" msg="Administrator admin
logged in successfully from console"
```

### Example 2

In this example, the local administrator restriction is set to `all`. As a result, local administrators cannot use any method to log in to FortiGate when the remote authentication server is reachable.

**To restrict all local administrator logins:**

**1.** In FortiOS, set the local administrator restriction to `all`:

```
config system global
    set admin-restrict-local all
end
```

**2.** Using SSH and the local administrator account, log in to FortiOS.

<!-- page 4194 -->

Login is denied and the failure is captured in the logs. **3.** Using the FortiGate console and the local administrator account, log in to FortiOS. Login is denied, and the failure is captured in the logs:

```
2: date=2024-04-01 time=16:26:56 eventtime=1712014017124846849 tz="-0700" logid="0100032002"
type="event" subtype="system" level="alert" vd="root" logdesc="Admin login failed" sn="0"
user="admin" ui="console" method="console" srcip=0.0.0.0 dstip=0.0.0.0 action="login"
status="failed" reason="none" msg="Administrator admin login failed from console"
```

## Remote administrators with TACACS+ VSA attributes

Vendor-Specific Attributes (VSAs) can be used with TACACS+ authentication and authorization in wildcard system administrator access to FortiGates from browsers and SSH. The `memberof` VSA can be used in remote TACACS+ user group for group matching. The `vdom` VSA returned from TACACS+ can be used to overwrite the VDOM in the `system admin` settings. The `admin_prof` VSA returned from TACACS+ can be used to overwrite the `accprofile` in the `system admin` settings.

### Example

In this example, a FortiGate is configured with multiple VDOMs, and the root acts as the management VDOM. Administrators attempt to log in with SSH or HTTPS through each VDOM.

Using the VSA values for the `vdom` and `admin_prof` attributes returned from the TACACS+ server, the FortiGate can allow access only to the VDOMs returned with the permissions from the corresponding administrator profile. If no VSA values are returned from TACACS+ , then the FortiGate uses the default values under the `config` `system admin` settings.

The TACACS+ server settings are configured as follows:

```
user = admin-all-vdom {
    default service = permit
    member = sys_admin_all_vdom
    …
}
user = admin-vdom1 {
    default service = permit
    member = sys_admin_vdom1
    …
}
group = sys_admin_all_vdom {
default service = permit
    service = fortigate {
        memberof = group3
        admin_prof = admin_all_vdom
    }
}
group = sys_admin_vdom1 {
default service = permit
    service = fortigate {
        memberof = group3
        admin_prof = admin_vdom1
        vdom = vdom1
    }
}
```

<!-- page 4195 -->
For multiple VDOMs, each VDOM must be specified in a separate field. For example, for access to vdom1 and vdom2:

```
vdom = vdom1
vdom = vdom2
```

Some TACACS+ servers, such as Linux TACACS+ servers, may only return the last VDOM specified.

The authentication process is as follows:

**Authentication for admin-all-vdom:**

**1.** The administrator attempts to log in to the FortiGate over the remote TACACS+ user group, `remote-tacacs`. **2.** The FortiGate sends an authorization request to the TACACS+ server. **3.** TACACS+ authenticates the admin-all-vdom user. The user matches the `sys_admin_all_vdom` TACACS+ group. TACACS+ returns following VSA values:

- `memberof = group3`

- `admin_prof = admin_all_vdom` **4.** The FortiGate authenticates and authorizes the user based on the returned `memberof` group. The admin_ prof value overwrites the `accprofile` setting configured under `system admin`. Since no other VDOM VSA is returned, the FortiGate matches the user to the default VDOM configured under `system admin`, which is `admin_no_access`.

**Authentication for admin-vdom1:**

**1.** The administrator attempts to log in to the FortiGate over the remote TACACS+ user group, `remote-tacacs`. **2.** vdom1 forwards the request to the management VDOM, which is the root. **3.** The FortiGate sends an authorization request to the TACACS+ server through the management VDOM. **4.** TACACS+ authenticates the admin-vdom1 user. The user matches the `sys_admin_vdom1` TACACS+ group. TACACS+ returns following VSA values:

- `memberof = group3`

- `admin_prof = admin_vdom1`

- `vdom = vdom1`

<!-- page 4196 -->

**5.** The FortiGate authenticates and authorizes the user based on the returned `memberof` group. The other VSA values overwrite the `accprofile` and VDOM settings configured under `system admin`. The user is only allowed to access vdom1 with the administrative permissions allowed for admin_vdom1.

**To configure the FortiGate:**

**1.** Create two system administrator profiles. **a.** Configure admin_vdom1 who has read-write access to vdom1 (except for firewall policies) and is redistricted from using diagnose commands in the CLI:

```
config system accprofile
    edit "admin_vdom1"
        set secfabgrp read-write
        set ftviewgrp read-write
        set authgrp read-write
        set fwgrp custom
        set cli-diagnose disable
        config fwgrp-permission
            set policy read
            set address read
            set service read
            set schedule read
            set others read
        end
    next
end
```

**b.** Configure admin_all_vdom who has read-write access to all VDOMs, but not with super_admin permissions:

```
config system accprofile
    edit "admin_all_vdom"
        set secfabgrp read-write
        set ftviewgrp read-write
        set authgrp read-write
        set sysgrp read
        set netgrp read-write
        set loggrp read-write
        set fwgrp read-write
        set vpngrp read
        set utmgrp read
        set wanoptgrp read
        set wifi read
    next
end
```

**2.** Configure the TACACS+ server:

```
config user tacacs+
    edit "tac1"
        set server "10.1.100.34"
        set key XXXXXXXXXXXX
        set authorization enable
    next
end
```

<!-- page 4197 -->
**3.** Configure the remote TACACS+ group with group matching:

```
config user group
    edit "remote-tacacs"
        set member "tac1"
        config match
            edit 1
                set server-name "tac1"
                set group-name "group3"
            next
        end
    next
end
```

**4.** Configure the wildcard administrative user assigned to the remote TACACS+ group:

```
config system admin
    edit "remote-admin"
        set remote-auth enable
        set accprofile "admin_no_access"
        set vdom "root" "vdom1"
        set wildcard enable
        set remote-group "remote-tacacs"
        set accprofile-override enable
        set vdom-override enable
    next
end
```

**To verify the configuration:**

**1.** Log in as admin-vdom1 using a browser and SSH. The following behavior is expected:

- The user can only access vdom1 (returned by TACACS+ in the `vdom` VSA).

- The user can view firewall policies, but they cannot not create new policies.

- The user cannot run `diagnose debug application` commands in the PuTTY SSH session.

**2.** Log in as admin_all_vdom using a browser and SSH. The following behavior is expected:

- The user has no VSA VDOM configured on the TACACS+ server, so the default setting in the `system` `admin` configuration should apply. The user can access the root and vdom1 VDOMs.

- The user has no access to `system global` in the CLI, and the prompt symbol is a `$` instead of a `#`.

<!-- page 4198 -->

## Administrator access hardening

The `disallowed-login-methods` configuration setting allows administrators to explicitly block specific access methods for logging into the FortiGate, such as console, GUI, SSH, or Telnet. Specifying the GUI access method will prohibit the ability of the administrator to log into the FortiGate through HTTP and HTTPS.

This feature introduces granular control over login channels, enhancing security by enabling organizations to disable unwanted or less secure access methods.

### CLI syntax

The following command can be implemented to block login access through specific methods:

```
config sys admin
    edit <administrator>
        set disallowed-login-methods {console | gui | ssh | telnet}
    next
end
```

**To enable administrator access hardening:**

**1.** Configure the administrator and block access to SSH login attempts:

```
config sys admin
    edit "admin1"
        set disallowed-login-methods ssh
        set accprofile "prof_admin"
        set vdom "root"
        set password ENC xxxxxxxx
    next
end
```

<!-- page 4199 -->
**2.** Enter the current administrator password when prompted. **3.** Attempt to log into the FortiGate by SSH as the administrator. The login attempt is blocked. **4.** Review the logs:

```
# execute log display
9: date=2025-07-21 time=14:26:59 eventtime=1753133219677192147 tz="-0700" logid="0100032002"
type="event" subtype="system" level="alert" vd="root" logdesc="Admin login failed" sn="0"
user="admin1" ui="ssh(172.16.200.55)" method="ssh" srcip=172.16.200.55 dstip=172.16.200.1
action="login" status="failed" reason="none" msg="Administrator admin1 login failed from ssh
(172.16.200.55)"
```
