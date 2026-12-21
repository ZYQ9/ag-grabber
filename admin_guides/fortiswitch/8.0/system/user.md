---
product: "FortiSwitchOS"
version: "8.0.2"
guide: "FortiSwitchOS Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8593316c-d48a-11f1-8c5a-8e4c95ff11ac/FortiSwitchOS-8.0.2-Administration_Guide%E2%80%94Standalone_Mode.pdf"
source_page: "https://docs.fortinet.com/document/fortiswitch/8.0.2/fortiswitchos-administration-guide"
chapter: "System"
title: "User"
pages: [107, 112]
---

# User

<!-- page 107 -->

The FortiSwitch unit provides authentication mechanisms to control user access to the system (based on the user group associated with the user). The members of user groups are user accounts. Local users and peer users are defined on the FortiSwitch unit. User accounts can also be defined on remote authentication servers.

This section describes how to configure local users, peer users and user groups. For information about configuring the authentication servers, see RADIUS on page 112.

This section covers the following topics:

- User definition on page 107

- Encrypting user passwords on page 108

- Peer user on page 109

- User groups on page 111

## User definition

A user account consists of a user name, password, and potentially other information, configured in a local user database or on an external authentication server.

Users can access resources that require authentication only if they are members of an allowed user group.

Using the GUI:

1. Go to System > User > Definition. 2. Click Add User. 3. Enter the user name. 4. Select Enable to make the user account active. 5. Enter the password for the user account. Passwords can be up to 64 characters in length. 6. Click Add.

Using the CLI:

```
config user local
   edit <user_name>
      set ldap-server <server_name>
      set passwd <password_string>
      set radius-server <server_name>
      set tacacs+-server <server_name>
      set status {enable | disable}
      set type <auth-type>
   end
```

<!-- page 108 -->
| Field | Description |
|---|---|
| user_name | Identifies the user |
| password_string | A password for the local user. Passwords can be up to 64 characters in length. |
| ldap-server <server_name> | To authenticate this user using a password stored on a remote authentication server, select the type of server and then select the server from the list. You can select only a server that has already been added to the FortiSwitch configuration. |
| radius-server <server_name> | To authenticate this user using a password stored on a remote authentication server, select the type of server and then select the server from the list. You can select only a server that has already been added to the FortiSwitch configuration. |
| tacacs+-server <server_name> | To authenticate this user using a password stored on a remote authentication server, select the type of server and then select the server from the list. You can select only a server that has already been added to the FortiSwitch configuration. |
| status | Enable or disable this user. |

## Encrypting user passwords

You can use the CLI to enable encryption for non-administrator passwords by specifying a private data encryption key.

Prior to FortiSwitchOS 7.6.2, the command for enabling and disabling private data encryption (`set private-data-encryption {enable | disable}`) was under the `config system global` command.

If you configured the private data encryption key prior to FortiSwitchOS 7.6.2, the key is retained when upgrading to FortiSwitchOS 7.6.2 and later.

To enable private data encryption:

```
execute system private-data-encryption set <32-digit hexadecimal number>
```

To disable private data encryption:

```
execute system private-data-encryption clear
```

To check whether private data encryption is enabled:

```
get system status
```

For example:

<!-- page 109 -->

```
S124EN4N17002351 # get system status
Version: FortiSwitch-124E v7.6.2,build1071,250326 (Interim)
Serial-Number: S124EN4N17002351
Firmware Signature: invalid
Boot: Warmboot
BIOS version: 04000006
System Part-Number: P21383-01
Burn in MAC: 70:4c:a5:76:0e:4a
Hostname: S124EN4N17002351
Security mode: none
Security level: high
Distribution: International
Branch point: 1071
System time: Mon Apr 7 11:13:29 2025
Private Data Encryption : Disabled
```

## Peer user

A peer user is a digital certificate holder that authenticates using a client certificate.

Using the GUI:

1. Go to System > User > Peer. 2. Click Add Peer. 3. In the Name field, enter the name of the peer user. 4. In the Subject field, enter any limitations on the peer certificate name. 5. Select the type of common name for the peer certificate from the Common Type dropdown list. You can select Fully Qualified Domain Name, Email, IPv4, IPv6, or String. 6. In the Common Name field, enter the common name for the peer certificate. 7. Select which certificate authority (CA) certificate to use from the Certificate dropdown list. 8. Select the Mandatory Verify checkbox for mandatory CA verification. 9. Select the Two-Factor checkbox for two-factor authentication. When two-factor authentication is selected, the certificate and password are required. 10. If you selected the Two-Factor checkbox, enter a password to use in the Password field. 11. If you want to use an LDAP server to check access permission: a. Select the server name from the Server dropdown list. If no server name is available, go to System > Authentication > LDAP to add an LDAP server. b. Select the authentication mode from the Mode dropdown list, either Username and Password or Principal Name. c. If you selected Username and Password, enter the user name in the Username field and enter the password in the Password field. 12. Click Add.

Using the CLI:

```
config user peer
   edit <peer_name>
      set ca {Entrust_802.1x_CA | Entrust_802.1x_G2_CA | Entrust_802.1x_L1K_CA | Fortinet_CA |
           Fortinet_CA2}
      set cn <string>
      set cn-type {FQDN | email | ipv4 | ipv6 | string}
      set ldap-mode {password | principal-name}
      set ldap-password <password>
      set ldap-server <string>
      set ldap-username <string>
      set mandatory-ca-verify {enable | disable}
      set passwd <password>
      set subject <string>
      set two-factor {enable |disable}
   next
end
```

<!-- page 110 -->
The following table describes the parameters:

| Variable | Description | Default |
|---|---|---|
| <peer_name> | Enter the name of the peer user. | No default |
| ca {Entrust_802.1x_CA \| Entrust_802.1x_G2_CA \| Entrust_802.1x_L1K_CA \| Fortinet_CA \| Fortinet_CA2} | Select a certificate authority (CA) for the peer certificate. | No default |
| cn <string> | Enter the common name for the peer certificate. | No default |
| cn-type {FQDN \| email \| ipv4 \| ipv6 \| string} | Enter the type of common name for the peer certificate: fully qualified domain name, email address, IPv4 address, IPv6 address, or a text description. | string |
| ldap-mode {password \| principal- name} | Select whether the peer LDAP requires a password or an email address. The password is specified with the `set ldap-` `password` command. | password |
| ldap-password <password> | Enter the password for the peer LDAP. This option is available only when the `ldap-mode` is set to `password`. | No default |
| ldap-server <string> | Enter the name of the LDAP server used for checking access permission. | No default |
| ldap-username <string> | Enter the user name for the LDAP server. | No default |
| mandatory-ca-verify {enable \| disable} | Enable or disable whether there is mandatory CA verification. | disable |
| passwd <password> | Enter the user password for two-factor authentication. This option is available only when `two-factor` is enabled. | No default |
| subject <string> | Enter any limitations on the peer certificate name. | No default |
| two-factor {enable \|disable} | Enable or disable two-factor authentication. When this option is enabled, the certificate and password are required. Specify the password in the `set passwd` command. | disable |

<!-- page 111 -->

## User groups

A user group contains a list of local and remote users.

Security policies allow access to specified user groups only. This restricted access enforces Role Based Access Control (RBAC) to your organization’s network and its resources. Users must be in a group and that group must be part of the security policy.

Using the GUI:

1. Go to System > User > Group. 2. Click Add Group. 3. Enter the group name. 4. Select which available users will be members of the new user group. 5. Enable to make the user account active. 6. If you want to use an authentication server, select Add Server.

- Select the server name. If no server name is available, go to System > Authentication to add an authentication server.

- Enter a group name or select Any. 7. Click Add.

Using the CLI:

```
config user group
   edit <groupname>
      set authtimeout <timeout>
      set group-type <grp_type>
      set http-digest-realm <attribute>
      set member <names>
      config match
         edit <match_id>
            set group-name <gname_str>
            set server-name <srvname_str>
      end
   end
```

The following table describes the parameters:

| Field | Description |
|---|---|
| groupname | Identifies the user group. |
| authtimeout <timeout> | Sets the authentication timeout for the user group. The range is 1 to 480 minutes. If this field is set to 0, the global authentication timeout value is used. |
| Field | Description |
| group-type <grp_type> | Enter the group type. <grp_type> determines the type of users and is one of the following: • `firewall`—FortiSwitch users defined in user local, user ldap, or user radius • `fsso-service`—Directory Service users |
| http-digest-realm <attribute> | Enter the realm attribute for MD5-digest authentication. |
| member <names> | Enter the names of users, peers, LDAP servers, or RADIUS servers to add to the user group. Separate the names with spaces. To add or remove names from the group, you must re-enter the whole list with the additions or deletions required. |

> config match fields

| <match_id> | Enter an ID for the entry. |
|---|---|
| group-name <gname_str> | Identifies the matching group on the remote authentication server. |
| server-name <srvname_str> | Specifies the remote authentication server. |

<!-- page 112 -->
