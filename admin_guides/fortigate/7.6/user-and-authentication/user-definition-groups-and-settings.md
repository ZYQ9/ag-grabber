---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "User & Authentication"
title: "User definition, groups, and settings"
pages: [3343, 3365]
---

# User definition, groups, and settings

<!-- page 3343 -->

FortiGate authentication controls system access by user groups. By assigning individual users to the appropriate user groups, this controls each user’s access to network resources. The user groups members are user accounts, of which there are several types. Local and peer users are defined in FortiOS. User accounts can also be defined on remote authentication servers.

This section contains information about configuring the following:

- Users on page 3343

- User groups on page 3345

- Authentication settings on page 3353

- Retail environment guest access on page 3358

- Customizing complexity options for the local user password policy on page 3360

For information about configuring authentication servers, see the LDAP servers on page 3367, RADIUS servers on page 3385, TACACS+ servers on page 3478, and SAML on page 3432 sections.

## Users

A user is a user account consisting of a username, password, and sometimes other information, that is configured in FortiOS or on an external authentication server. There are several types of user accounts with slightly different methods of authentication.

| **User type** | **Authentication method** |
|---|---|
| Local | The username and password must match a user account stored in FortiOS. Authentication is done by a firewall policy. |
| Remote | Remote users consist of usernames defined in FortiOS that are authenticated by a remote server. For example, RADIUS, TACACS+, LDAP, or FortiNAC. The server must be configured in FortiOS before creating a user. |
| FSSO | Users on a Microsoft Windows, Citrix, or Novell network can use their network authentication to access resources through the FortiGate. Access is controlled through FSSO user groups, which contain Windows, Citrix, or Novell user groups as members. The FSSO agent must be configured in FortiOS before creating a user (see FSSO on page 3533). |
| PKI or peer | A PKI or peer user is a digital certificate holder that authenticates using a client certificate. No password is required, unless two-factor authentication is enabled. In the GUI, the *User & Authentication > PKI* menu is only available after a PKI user is configured in the CLI (see Configuring a PKI user on page 3525). |
| SAML | Local entries for SAML users, usable in firewall policies and agentless VPNs. See Local entries for SAML users on page 3468 for more information. A working SAML IdP connection must already be configured. See SAML on page 3432 for more information. |

<!-- page 3344 -->

Some user types have an option to enable multi-factor authentication using FortiToken or FortiIdentity Cloud. In some cases, the user must be defined first, and then can be edited to add multi-factor authentication. See FortiTokens on page 3493 for more information.

**To create a user:**

**1.** Go to User *Authentication > User Definition* and click *Create New*. The *Users/Groups Creation Wizard* appears. **2.** Select a *User Type* and click *Next*. **3.** The remaining wizard steps depend on the user type:

- *Local User*: **i.** Enter a *Username* and *Password*, then click *Next*. **ii.** Optionally, enable *Two-factor Authentication* and configure the following:

| **Authentication Type** | Select *FortiToken Cloud* or *FortiToken*. |
|---|---|
| **Token** | If using FortiToken to authenticate, select a token. |
| **Email Address** | Enter an email address. |
| **SMS** | Enable to send an SMS message to activate the token. |
| **Country Dial Code** | Select the country code. |
| **Phone Number** | Enter a phone number. |

**iii.** Click *Next* **iv.** Set the *User Account Status* and, optionally, add the user to one or more user groups. **v.** Click *Submit*.

- *Remote RADIUS User*, *Remote TACACS+ User*, and *SAML User*: **i.** Enter a *Username* and select the server. **ii.** Click *Next*. **iii.** Optionally, enable *Two-factor Authentication* and configure the settings as needed. **iv.** Click *Next* **v.** Set the *User Account Status* and, optionally, add the user to one or more user groups. **vi.** Click *Submit*.

- *Remote LDAP User*: **i.** Select an *LDAP Server*, then click *Next*. **ii.** Select the users to add from the LDAP server. If the user ID matches an existing configured username, it cannot be added.

<!-- page 3345 -->

**iii.** Click *Submit*.

- *FSSO*: **i.** Select an *FSSO Agent*, click the *+* to add *AD Groups*, then click *Next*. **ii.** Select an FSSO group to add the *AD Groups* to. If an FSSO group already exists (see Configuring FSSO user groups on page 3351), click *Choose Existing* and select the group. Otherwise, click *Create New*, enter a name, and click *OK*. **iii.** Click *Next* **iv.** Set the *User Account Status* and, optionally, add the user to one or more user groups. **v.** Click *Submit*.

## User groups

A user group is a list of user identities. A user identity can be a:

- Local user account (username/password) stored on the FortiGate

- Remote user account (password stored on a RADIUS, LDAP, or TACACS+ server)

- PKI user account with a digital client authentication certificate stored on the FortiGate

- RADIUS, LDAP, or TACACS+ server, optionally specifying particular user groups on that server

- User group defined on an FSSO server

User groups provide the ability to combine users that require the same permissions so they can be referenced at once, which enables consistency in configurations. User groups allow for remote servers to be referenced by leveraging the pre-existing user accounts, instead of redefining them on the FortiGate.

<!-- page 3346 -->

For example, when a new employee joins a department, they can be added to their respective group, whether in the remote authentication server or local group, and be subject to the same access as their colleagues in the same department. In FortiOS, user groups can be used when configuring firewall policies, traffic shaping policies, proxy policies, Agentless VPN portals, IPsec VPN XAUTH, ZTNA, wireless networks (SSIDs), web filtering profiles, identity-based routing, and system administrators with remote authentication.

In most cases, the FortiGate authenticates users by requesting their username and password. The FortiGate checks local user accounts first. If a match is not found, the FortiGate checks the RADIUS, LDAP, or TACACS+ servers that belong to the user group. Authentication succeeds when a matching username and password are found. If the user belongs to multiple groups on a server, those groups will also be matched.

Four types of user groups can be configured:

- Firewall

- FSSO

- RSSO

- Guest

### Configuring firewall user groups

Firewall user groups are used locally as part of authentication. For example, when a firewall policy allows access only to specified user groups, users must authenticate before matching the policy. If the user authenticates successfully and is a member of one of the permitted groups, the policy is applied to the user. A firewall user group may contain local users (defined locally or authenticated remotely), PKI users, or authentication servers.

There are two options to add users in a firewall group configuration: members or remote groups. Members are the individual users who have been defined in FortiOS. Remote groups are remote server that users may authenticate to. One or more user groups can be specified within that server to limit which users can authenticate to the firewall user group. Both options may be used at the same time. The FortiGate attempts to authenticate users in the members list first, and then the remote groups if the initial authentication does not succeed.

When adding remote groups to user groups, FortiTokens cannot be applied to the users. To use remote authentication servers and FortiToken for multi-factor authentication, a remote user type must be created and then added as a user group member.

The following user group configuration examples have local members and a remote authentication server user group. There are two LDAP users, but the principle applies to other remote authentication server types.

Both LDAP users (shudson and tflenderson) belong to the primary group, Domain Users. The user, shudson belongs to the Sales group; tflenderson belongs to the HR group.

<!-- page 3347 -->

### Example 1: Adding multiple remote groups to a user group

In this example, two remote groups (HR and Sales) are added to a firewall group called SSL_VPN_ACCESS.

**To add multiple remote groups to a user group:**

**1.** Go to *User & Authentication > User Groups* and click *Create New*. *Firewall* is selected as the default *Type*. **2.** Enter the group name, *SSL_VPN_ACCESS*. **3.** In the *Remote Groups Section*, click *Add*. **4.** Set *Remote Server* to the LDAP server (*ldap*). **5.** In the *Groups* table, select *Sales*, then right-click and select *Add Selected*. **6.** Select *HR*, then right-click and select *Add Selected*.

<!-- page 3348 -->

**7.** Click *OK*. Both user group paths are specified under the *Group Name*.

**8.** Click *OK*. In this configuration, shudson and tflenderson would be able to authenticate to this group.

<!-- page 3349 -->

### Example 2: combining remote groups and local users in a user group

In this example, the firewall group (SSL_VPN_ACCESS) is configured to contain the HR remote group and a local LDAP user (shudson) with multi-factor authentication.

**To combine remote groups and local users in a user group:**

**1.** Go to *User & Authentication > User Groups* and click *Create New*. *Firewall* is selected as the default *Type*. **2.** Enter the group name, *SSL_VPN_ACCESS*. **3.** In the *Remote Groups Section*, click *Add*. **4.** Set *Remote Server* to the LDAP server (*ldap*). **5.** In the *Groups* table, select *HR*, then right-click and select *Add Selected*. **6.** Click *OK*. **7.** In the *Members* field, click the *+* and add *shudson*.

**8.** Click *OK*. In this configuration, shudson, tflenderson, and any members of the HR LDAP group would be able to authenticate to the user group. Other users in the Sales group are not allowed.

### Example 3: adding a user as a member and their group as a remote groups

This example uses a combination of the previous examples. The HR and Sales groups are added as remote groups similar to example 1. The local LDAP user, shudson (using a FortiToken), from example 2 is added as a group member.

This example is for demonstration only. It may cause unwanted results, so this configuration is not advised.

<!-- page 3350 -->

**To add a user as a member and their group as a remote groups:**

**1.** Refer to example 1 to configure the two remote groups. **2.** In the *Members* field, click the *+* and add *shudson*.

**3.** Click *OK*.

One unwanted scenario from this configuration is that a user might be able to bypass multi-factor authentication on LDAP by changing the username case (see the related PSIRT advisory). By default, the username of the remote LDAP user is case sensitive. This means the username has to match what is configured (shudson). If a user types `sHudson`, for example, this will not match the user shudson, so it falls through to remote group authentication. It will match the Sales group in this example. To prevent this, disable username case sensitivity (see Agentless VPN for remote users with MFA and user sensitivity on page 3263 for more details).

**To disable case sensitivity on the remote user:**

```
config user local
    edit <name>
        set type ldap
        set two-factor fortitoken
        set fortitoken "FTKMOBxxxxxxxxxx"
        set email-to <email_address>
        set username-sensitivity disable
        set ldap-server <server_name>
    next
end
```

There is another unwanted scenario from this configuration than can occur to bypass multi-factor authentication. The LDAP server, ldap, has a user named shudson. Another LDAP server, ldap2, also has a user named shudson, but with a different password. If the ldap and ldap2 servers are added to the user group in addition to the remote shudson user, if a user tries to log in using `shudson` and the password on the ldap2 server, they would be able to bypass multi-factor authentication.

<!-- page 3351 -->

### Configuring FSSO user groups

FSSO user groups contain only Windows, Citrix, and Novell network users. Information about these user groups and their member logon activities are provided by the corresponding FSSO connector. See the FSSO on page 3533 section for more information.

### Configuring RSSO user groups

RADIUS single sign-on user groups leverage a RADIUS server to authenticate connecting users. This requires users to log in to their computer using their RADIUS account. The FortiGate does not interact with the remote RADIUS server. It only monitors RADIUS accounting records that the server forwards (originating from the RADIUS client). These records include the user IP address and user group. See RADIUS single sign-on agent on page 4537 for more information.

### Configuring guest user groups

In some scenarios, an administrator might need to create temporary user accounts with a defined expiry time to access network resources. For example, if there is a large conference and may attendees require temporary network access for a few days. *Guest Management* can be used to combine many guest users into a group. Many guest accounts can be created at once using randomly-generated user IDs and passwords.

A guest group must be configured first. The guest user account user ID can be an email address, a randomly generated string, or an ID that the assigned by the administrator. The password can be assigned by the administrator or randomly generated. The guest group configuration determines the fields that are provided when creating guest user accounts in *Guest Management*.

**To create a guest user group:**

**1.** Go to *User & User & Authentication > User Groups* and click *Create New*. **2.** Enter a name, and set the *Type* to *Guest*. **3.** Configure the following:

| **Batch Guest Account** **Creation** | Create multiple accounts automatically. When enabled: • The user ID and password are automatically generated. • The accounts only have user ID, password, and expiration fields. The expiration field is editable in the GUI in the *Start Countdown* and *Time* settings. • An administrator can print the account information. • Users do not receive an email or SMS notification. |
|---|---|
| **User ID** | Select one of the following: • *Email*: use the user's email address • *Auto Generate*: FortiOS creates a random user ID • *Specify*: the administrator assigns a user ID |
| **Maximum Accounts** | Enable to set a maximum number of guest accounts that can be created for this group (disabled = unlimited). |

> **Guest Details**

| **Enable Name** | If enabled, the user form has a field to enter a name. |
|---|---|
| **Enable Email** | If enabled, the user is notified by email. |
| **Enable SMS** | If enabled, the user is notified by SMS. |
| **Password** | Select one of the following: • *Auto Generate*: FortiOS creates a random password • *Specify*: the administrator assigns a password If the setting is disabled, no password is used. |
| **Sponsor** | If enabled, the user form has a field to enter a sponsor (*Optional*). Select *Required* if the sponsor field is mandatory. |
| **Company** | If enabled, the user form has a field to enter a company (*Optional*). Select *Required* if the company field is mandatory. |

> **Expiration**

| **Start Countdown** | Select one of the following: • *On Account Creation*: the countdown starts from the time the account is created • *After First Login*: the countdown starts from the time the first time the user logs in |
|---|---|
| **Time** | Set the expiry time. There are fields to enter values for *Days*, *Hours*, *Minutes*, and *Seconds*. |

<!-- page 3352 -->

**4.** Click *OK*.

**To manually create a guest user account:**

**1.** Go to *User & User & Authentication > Guest Management*. **2.** If more than one guest user group is configured, select the group from the dropdown beside the search box.

**3.** Click *Create New* and enter the information in the *Create User* pane. The fields are based on the guest group configuration. Optional fields can be left blank, such as *Sponsor* in this example.

<!-- page 3353 -->

**4.** Click *OK*.

**To automatically create multiple guest user accounts:**

**1.** Go to *User & User & Authentication > Guest Management*. **2.** If more than one guest user group is configured, select the group from the dropdown beside the search box. The group must have *Batch Guest Account Creation* enabled. **3.** Click *Create New > Multiple Users* and enter the *Number of Accounts*. **4.** Optionally, edit the *Expiration* date and time.

**5.** Click *OK*.

## Authentication settings

General authentication settings include:

- Timeout on page 3354

- Preserve authentication sessions after reboot on page 3355

- Protocols on page 3355

- Certificates on page 3356

- Lockouts on page 3356

- Authentication policy extensions on page 3357

Only some of the settings can be configured in the GUI.

**To configure authentication settings in the GUI:**

**1.** Go to *User & Authentication > Authentication Settings*. **2.** Configure the following settings:

<!-- page 3354 -->

| **Setting** | **Description** |
|---|---|
| Authentication Timeout | Enter the desired timeout, in minutes, from 1 to 1440 (24 hours). The default time is 5 minutes. Only idle timeout can be configured in the GUI. |
| Protocol support | Select the protocols to challenge during firewall user authentication. |
| HTTP redirect | Redirect HTTP challenge to a secure channel (HTTPS). This option is only available if *HTTP* is selected in the *Protocol Support* options. |
| Certificate | Select the local certificate to use for authentication. |

**3.** Click *OK*.

### Timeout

Authenticated users and user groups can have timeout values per user or group, in addition to FortiGate-wide timeouts. Three types of user timeouts can be configured:

| **Timeout type** | **Description** |
|---|---|
| Idle | The idle timer starts when a user initiates a session. As long as data are transferred in this session, the timer continually resets. If the data flow stops, the timer is allowed to advance until it reaches its limit. When the user has been idle for too long, they must re-authenticate before traffic is allowed to continue in that session. This is the default setting. It can be configured in the GUI and CLI. |
| Hard | The hard timer starts when a user initiates a session. When the timeout is reached, all the sessions for that user must be re-authenticated. This timeout is not affected by any events. This setting can be configured in the CLI. |
| Session | The session timer starts when a user initiates a session. When the timeout is reached, existing sessions may continue. New sessions are not allowed until the user re-authenticates. This timeout is not affected by any events. This setting can be configured in the CLI. |

The authentication timeout time is configured in minutes. The default is five minutes. If VDOMs are enabled, the global level `auth-timeout` user setting is the default that all VDOMs inherit. If the timeout time is set to zero,

**To configure timeout for authenticated users:**

```
config user setting
    set auth-timeout-type {idle-timeout | hard-timeout | new-session}
    set auth-timeout <integer>
end
```

<!-- page 3355 -->
**To configure the authentication timeout for a user group:**

```
config user group
    edit <name>
        set authtimeout <integer>
    next
end
```

If the group timeout time is zero (the default) or the user belongs to multiple RADIUS groups, then the user group timeout values are ignored and the global user timeout value is used.

### Preserve authentication sessions after reboot

FortiGate models with a log disk can preserve authentication sessions a firewall reboot. This eliminates the need to reauthenticate after rebooting.

When session authentication backup is enabled, authenticated sessions are backed up at the configured interval. By default, session authentication backup is disabled.

```
config system global
    set auth-session-auto-backup {enable | disable}
    set auth-session-auto-backup-interval {1min | 5min | 15min | 30min | 1hr}
end
```

**To configure authentication session backup:**

**1.** Enable authentication backup and specify a backup interval. In this example, authentication backup runs every minute.

```
config system global
    set auth-session-auto-backup enable
    set auth-session-auto-backup-interval 1min
end
```

### Protocols

When you enable user authentication within a security policy, the authentication challenge is normally issued for any of four protocols, depending on the connection protocol:

- HTTP (you can set this to redirect to HTTPS)

- HTTPS

- FTP

- Telnet

The selected protocols control which protocols support the authentication challenge. Users must connect with a supported protocol first so that they can subsequently connect with other protocols. If HTTPS is selected as a protocol support method, it allows the user to authenticate with a customized local certificate.

When you enable user authentication within a security policy, FortiOS challenges the security policy user to authenticate. For user ID and password authentication, the user must provide their username and password. For

<!-- page 3356 -->

certificate authentication (HTTPS, or HTTP redirected to HTTPS only), you can install customized certificates on the unit and the user can also install customized certificates on their browser. Otherwise, users see a warning message and must accept a default Fortinet certificate. The network user's web browser may deem the default certificate invalid.

Enable `auth-secure-http` to redirect HTTP challenges to a secure channel. Enable `auth-ssl-allow-renegotiation` to allow SSL re-negotiation for HTTPS authentication.

Enable `auth-http-basic` to use HTTP basic authentication for identity-based firewall policies. HTTP basic authentication usually causes a browser to display a pop-up authentication window instead of an authentication web page. Some basic web browsers, such as those on older mobile devices, may only support HTTP basic authentication.

FTP and Telnet authentication replacement messages cannot be customized.

**To configure the protocols to challenge during firewall user authentication:**

```
config user setting
    set auth-type {http https ftp telnet}
    set auth-secure-http {enable | disable}
    set auth-http-basic {enable | disable}
    set auth-ssl-allow-renegotiation
                                      {enable | disable}
end
```

### Certificates

Configure the HTTPS certificate and CA certificate to use for policy authentication.

**To configure certificates for policy authentication:**

```
config user setting
    set auth-cert <certificate>
    set auth-ca-cert <CA certificate>
end
```

### Lockouts

Failed log in attempts can indicate malicious attempts to gain access to your network. To prevent this security risk, you can limit the number of failed log in attempts. After the configured maximum number of failed log in attempts is reached (1 - 10, default = 3), access to the account is blocked for the configured lockout duration (0 - 4294967295 seconds, default = 0)

**To configure the maximum failed log in attempts and the lockout duration:**

```
config user setting
    set auth-lockout-threshold <integer>
    set auth-lockout-duration <integer>
end
```

<!-- page 3357 -->
### Authentication policy extensions

By default, unauthenticated traffic is permitted to fall to the next policy. This means that unauthenticated users are only forced to authenticate against a policy when there are no other matching policies. To avoid this, you can force authentication to always take place.

**To set that authentication requirement:**

```
config user setting
    set auth-on-demand {always | implicitly}
end
```

Where:

| `always` | Always trigger firewall authentication on demand. |
|---|---|
| `implicitly` | Implicitly trigger firewall authentication on demand. This is the default setting (and the behavior in FortiOS 6.0 and earlier). |

In the following example, authentication is required; traffic that would otherwise be allowed by the second policy is instead blocked by the first policy.

**To use forced authentication:**

```
config user setting
    set auth-on-demand always
end
config firewall policy
    edit 1
        set name "QA to Database"
        set srcintf "port10"
        set dstintf "port9"
        set srcaddr "QA_subnet"
        set dstaddr "Database"
        set action accept
        set schedule "always"
        set service "ALL"
        set fsso disable
        set groups "qa_group"
        set nat enable
    next
    edit 2
        set name "QA to Internet"
        set srcintf "port10"
        set dstintf "port9"
        set srcaddr "QA_subnet"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set fsso disable
        set nat enable
    next
end
```

<!-- page 3358 -->
## Retail environment guest access

Businesses such as coffee shops provide free Internet access for customers. In this scenario, you do not need to configure guest management, as customers can access the WiFi access point without logon credentials.

However, consider that the business wants to contact customers with promotional offers to encourage future patronage. You can configure an email collection portal to collect customer email addresses for this purpose. You can configure a firewall policy to grant network access only to users who provide a valid email address. The first time a customer’s device attempts WiFi connection, FortiOS requests an email address, which it validates. The customers' subsequent connections go directly to the Internet without interruption.

This configuration consists of the following steps:

**1.** Creating an email collection portal on page 3358 **2.** Creating a firewall policy on page 3359 **3.** Checking for collected emails on page 3359

### Creating an email collection portal

The customer’s first contact with your network is a captive portal that presents a webpage requesting an email address. When FortiOS has validated the email address, the customer’s device MAC address is added to the collected emails device group.

This example modifies the freewifi WiFi interface to present an email collection captive portal.

**To configure the freewifi SSID to use an email collection portal in the GUI:**

**1.** Enable email collection: **a.** Go to *System > Feature Visibility*. **b.** In the *Additional Features* section, enable *Email Collection*. **c.** Click *Apply*. **2.** Edit the freewifi SSID: **a.** Go to *WiFi & Switch Controller > SSIDs* and edit the *freewifi* SSID. **b.** In the *Security Mode Settings* section, set the *Security mode* to *Captive Portal*. **c.** Set the *Portal type* to *Email Collection*. **d.** Click *OK*.

**To configure the freewifi SSID to use an email collection portal in the CLI:**

```
config wireless-controller vap
    edit freewifi
        set security captive-portal
        set portal-type email-collect
    next
end
```

<!-- page 3359 -->
### Creating a firewall policy

You must configure a firewall policy that allows traffic to flow from the WiFi SSID to the internet interface only for members of the collected emails device group. This policy must be listed first. Unknown devices are not members of the collected emails device group, so they do not match the policy.

**To create a firewall policy:**

```
config firewall policy
    edit 3
        set srcintf "freewifi"
        set dstintf "wan1"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set nat enable
        set email-collect enable
    next
end
```

### Checking for collected emails

When a WiFi user connects to the freewifi SSID, they are presented with a captive portal to enter their email address.

<!-- page 3360 -->

Once the user enters their email and clicks *Continue*, they will have access to the Internet. The collected emails can be verified in FortiOS.

**To check for collected emails in the GUI:**

**1.** Go to *Dashboard > Assets & Identities* and click *Add Widget*. **2.** In the *User & Authentication* section, select *Collected Email* and click *Add Widget*. **3.** Click *Close*. **4.** Click the *Collected Email* to expand to full view. The list of emails is displayed.

**5.** Optionally, click *Export* to export the data as a CSV or JSON file.

**To check for collected emails in the CLI:**

```
# diagnose firewall auth mac list
72:4d:e1:**:**:**, admin@fortinet.com
        type: email, id: 0, duration: 937, idled: 19
        expire: 863980, allow-idle: 864000
        flag(1000): src_idle
        packets: in 4753 out 4592, bytes: in 2662403 out 2458644
----- 1 listed, 0 filtered ------
```

## Customizing complexity options for the local user password policy

The local firewall user password policy can be customized with various settings, such as minimum length, character types, and password reuse. These settings are similar to the ones available for the system administrator password policy, which offer more security and flexibility than the previous local user password policy.

```
config user password-policy
    edit <name>
        set minimum-length <integer>
        set min-lower-case-letter <integer>
        set min-upper-case-letter <integer>
        set min-non-alphanumeric <integer>
        set min-number <integer>
        set min-change-characters <integer>
        set expire-status {enable | disable}
        set reuse-password {enable | disable}
    next
end
```

<!-- page 3361 -->
| **Command** | **Description** |
|---|---|
| `minimum-length <integer>` | Set the minimum password length (8 - 128, default = 8). |
| `min-lower-case-letter` `<integer>` | Set the minimum number of lowercase characters in the password (0 - 128, default = 0). |
| `min-upper-case-letter` `<integer>` | Set the minimum number of uppercase characters in the password (0 - 128, default = 0). |
| `min-non-alphanumeric` `<integer>` | Set the minimum number of non-alphanumeric in the password (0 - 128, default = 0). |
| `min-number <integer>` | Set the minimum number of numeric characters in the password (0 - 128, default = 0). |
| `min-change-characters` `<integer>` | Set the minimum number of unique characters in new password, which do not exist in the old password (0 - 128, default = 0). This attribute overrides `reuse-password` if both are enabled. |
| `expire-status {enable \|` `disable}` | Enable/disable password expiration (default = disable). |
| `reuse-password {enable \|` `disable}` | Enable/disable password reuse (default = enable. If both `reuse-password` and `min-change-characters` are enabled, `min-change-characters` overrides it. |

After upgrading to 7.4.1 from 7.4.0, users must activate the user password policy using the CLI. The previous password policy settings will remain valid, but they will not be effective unless the password policy password expiration is enabled (`expire-status`). If the password policy password expiration is not enabled, the `expire-days <integer>` option will not force users to change their password after number of specified days.

### Example

The following user password policy is configured before upgrading to 7.4.1:

```
config user password-policy
    edit "1"
        set expire-days 1
        set warn-days 1
        set expired-password-renewal enable
    next
end
```

<!-- page 3362 -->
**To configure the user password policy options:**

**1.** Check the user password policy settings after the upgrade:

```
config user password-policy
    edit 1
        get
            name
                                : 1
            expire-days
                                : 1
            warn-days
                                : 1
            expired-password-renewal: enable
            minimum-length
                                : 8
            min-lower-case-letter: 0
            min-upper-case-letter: 0
            min-non-alphanumeric: 0
            min-number
                                : 0
            min-change-characters: 0
            expire-status
                                : disable
            reuse-password
                                : enable
    next
end
```

**2.** Edit the user password policy settings, including enabling password expiration:

```
config user password-policy
    edit "1"
        set expire-days 1
        set warn-days 1
        set expired-password-renewal enable
        set min-lower-case-letter 1
        set min-upper-case-letter 1
        set min-non-alphanumeric 3
        set min-number 3
        set min-change-characters 2
        set expire-status enable
        set reuse-password disable
    next
end
```

**3.** Change a password for a local user. **a.** In the CLI when the password meets the criteria:

```
config user local
    edit pwd-test1
        set passwd CCbcset123!!!
    next
end
```

**b.** In the CLI when the password does not meet the criteria (only two numbers, so an error message appears):

```
config user local
    edit pwd-test1
        set passwd CCbXsetp23!!!
New password must conform to the password policy enforced on this user:
Password must:
        Be a minimum length of 8
        Include at least 1 lower case letter(s) (a-z)
        Include at least 1 upper case letter(s) (A-Z)
        Include at least 3 non-alphanumeric character(s)
        Include at least 3 number(s) (0-9)
        Have at least 2 unique character(s) which don't exist in the old password
        Not be same as last two passwords
node_check_object fail! for passwd CCbXsetp23!!!
value parse error before 'CCbXsetp23!!!'
Command fail. Return code -49
```

<!-- page 3363 -->
**c.** In the GUI: **i.** Go to *User & Authentication > User Definition* and edit a local user. **ii.** Click *Change Password*. **iii.** Enter the *New Password*. **iv.** Enter the password again (*Confirm Password*). A warning will appear when the password does not match the criteria and indicates which parameters must be fixed. In this example, there are less than three numbers used.

**v.** Click *OK*.

<!-- page 3364 -->

**Sample prompt when a local user needs to update their password for firewall authentication:**

**Sample prompt when a local user needs to update their password for SSL VPN portal access:**

<!-- page 3365 -->
